-- C3: Server-side input limits, rate limiting, storage bucket restrictions, and teacher audit log.
-- Apply once in Supabase. Safe to re-run (idempotent).

-- ============================================================================
-- 1. Server-side length & payload size constraints (defense-in-depth for forms)
-- ============================================================================
alter table public.submissions drop constraint if exists submissions_response_text_len;
alter table public.submissions add constraint submissions_response_text_len
  check (response_text is null or char_length(response_text) <= 50000) not valid;

alter table public.submissions drop constraint if exists submissions_teacher_note_len;
alter table public.submissions add constraint submissions_teacher_note_len
  check (teacher_note is null or char_length(teacher_note) <= 2000) not valid;

alter table public.submissions drop constraint if exists submissions_prompt_len;
alter table public.submissions add constraint submissions_prompt_len
  check (prompt is null or char_length(prompt) <= 4000) not valid;

alter table public.progress drop constraint if exists progress_state_size_limit;
alter table public.progress add constraint progress_state_size_limit
  check (state is null or octet_length(state::text) <= 2000000) not valid;

-- ============================================================================
-- 2. Storage bucket restrictions (25 MB max + audio MIME whitelist on server)
-- ============================================================================
update storage.buckets
set file_size_limit = 26214400,
    allowed_mime_types = array[
      'audio/webm', 'audio/mp4', 'audio/ogg', 'audio/mpeg',
      'audio/wav', 'audio/aac', 'audio/x-m4a', 'video/webm'
    ]
where id = 'recordings';

-- ============================================================================
-- 3. Rate limiting: student submissions (max 30 per 10 minutes) & ai_save brute-force lockout
-- ============================================================================
create or replace function public.enforce_submission_rate_limit()
returns trigger
language plpgsql
security invoker
set search_path = public
as $$
declare recent_count int;
begin
  if auth.uid() is not null and not public.is_teacher() then
    select count(*) into recent_count
    from public.submissions
    where user_id = auth.uid()
      and created_at > now() - interval '10 minutes';
    if recent_count >= 30 then
      raise exception 'Too many submissions in a short period. Please wait a few minutes and try again.';
    end if;
  end if;
  return new;
end $$;

drop trigger if exists submissions_rate_limit on public.submissions;
create trigger submissions_rate_limit
  before insert on public.submissions
  for each row execute function public.enforce_submission_rate_limit();

-- Brute-force lockout table for public.ai_save (not accessible to anon or authenticated)
create table if not exists public.ai_save_attempts (
  id int primary key check (id = 1),
  failed_count int not null default 0,
  locked_until timestamptz
);
alter table public.ai_save_attempts enable row level security;
revoke all on public.ai_save_attempts from public, anon, authenticated;
insert into public.ai_save_attempts (id, failed_count, locked_until)
values (1, 0, null)
on conflict (id) do nothing;

create or replace function public.ai_save(
  p_secret text,
  p_id bigint,
  p_result text,
  p_score numeric,
  p_band text,
  p_feedback jsonb default null
)
returns boolean
language plpgsql
security definer
set search_path = public, extensions
as $$
declare
  n int;
  v_fails int;
  v_lock timestamptz;
begin
  select failed_count, locked_until into v_fails, v_lock
  from public.ai_save_attempts
  where id = 1
  for update;

  if v_lock is not null and v_lock > now() then
    raise exception 'temporarily locked due to repeated invalid attempts';
  end if;

  if encode(extensions.digest(coalesce(p_secret,''), 'sha256'), 'hex')
     is distinct from (select secret_hash from public.scoring_config where scoring_config.id = 1) then
    v_fails := coalesce(v_fails, 0) + 1;
    update public.ai_save_attempts
      set failed_count = v_fails,
          locked_until = case when v_fails >= 10 then now() + interval '15 minutes' else null end
      where id = 1;
    raise exception 'unauthorized';
  end if;

  if coalesce(v_fails, 0) > 0 or v_lock is not null then
    update public.ai_save_attempts set failed_count = 0, locked_until = null where id = 1;
  end if;

  update public.submissions
     set ai_result = p_result, ai_score = p_score, ai_band = p_band, ai_feedback = p_feedback
   where id = p_id and ai_result is null;
  get diagnostics n = row_count;
  return n = 1;
end $$;

-- ============================================================================
-- 4. Immutable Teacher Audit Log (public.audit_log)
-- ============================================================================
create table if not exists public.audit_log (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  actor_id uuid,
  action text not null,
  target_id text,
  details jsonb
);
alter table public.audit_log enable row level security;
revoke all on public.audit_log from public, anon;
grant select on public.audit_log to authenticated;

drop policy if exists "teacher reads audit log" on public.audit_log;
create policy "teacher reads audit log" on public.audit_log
  for select to authenticated
  using (public.is_teacher());

-- Log student removals inside remove_student
create or replace function public.remove_student(p_user uuid)
returns void
language plpgsql
security definer
set search_path = public, auth
as $$
declare
  v_email text;
  v_name text;
begin
  if not public.is_teacher() then raise exception 'Only a teacher can remove students.'; end if;
  if p_user = auth.uid() then raise exception 'You cannot remove your own account.'; end if;
  select email, full_name into v_email, v_name
    from public.profiles where id = p_user and role = 'student';
  if not found then
    raise exception 'That account is not a student.';
  end if;
  insert into public.audit_log (actor_id, action, target_id, details)
  values (auth.uid(), 'remove_student', p_user::text, jsonb_build_object('email', v_email, 'full_name', v_name));
  delete from auth.users where id = p_user;
end $$;
revoke all on function public.remove_student(uuid) from public, anon;
grant execute on function public.remove_student(uuid) to authenticated;

-- Log teacher score changes on submissions
create or replace function public.audit_submission_score()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if public.is_teacher() and (
    new.teacher_score is distinct from old.teacher_score
    or new.teacher_note is distinct from old.teacher_note
    or new.teacher_rubric is distinct from old.teacher_rubric
  ) then
    insert into public.audit_log (actor_id, action, target_id, details)
    values (
      auth.uid(),
      'teacher_score',
      new.id::text,
      jsonb_build_object(
        'student_id', new.user_id,
        'old_score', old.teacher_score,
        'new_score', new.teacher_score
      )
    );
  end if;
  return new;
end $$;

drop trigger if exists submissions_audit_score on public.submissions;
create trigger submissions_audit_score
  after update on public.submissions
  for each row execute function public.audit_submission_score();

-- Log app_settings changes (module / simulator access)
create or replace function public.audit_app_settings()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if public.is_teacher() then
    insert into public.audit_log (actor_id, action, target_id, details)
    values (auth.uid(), 'app_settings', new.key, jsonb_build_object('op', TG_OP));
  end if;
  return new;
end $$;

drop trigger if exists app_settings_audit on public.app_settings;
create trigger app_settings_audit
  after insert or update on public.app_settings
  for each row execute function public.audit_app_settings();

-- Log unlock_grants changes
create or replace function public.audit_unlock_grants()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
begin
  if public.is_teacher() then
    if TG_OP = 'DELETE' then
      insert into public.audit_log (actor_id, action, target_id, details)
      values (auth.uid(), 'unlock_revoke', old.user_id::text, jsonb_build_object('section', old.section, 'scope', old.scope));
      return old;
    else
      insert into public.audit_log (actor_id, action, target_id, details)
      values (auth.uid(), 'unlock_grant', new.user_id::text, jsonb_build_object('section', new.section, 'scope', new.scope));
      return new;
    end if;
  end if;
  return coalesce(new, old);
end $$;

drop trigger if exists unlock_grants_audit on public.unlock_grants;
create trigger unlock_grants_audit
  after insert or delete on public.unlock_grants
  for each row execute function public.audit_unlock_grants();
