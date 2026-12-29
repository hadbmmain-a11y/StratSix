-- C2: Defense-in-depth hardening for score-guard triggers (apply once in Supabase).
-- Upgrades submissions_guard_scores and final_evaluations_guard_scores from BEFORE INSERT
-- to BEFORE INSERT OR UPDATE so non-teachers can never overwrite teacher or AI scores even
-- if an UPDATE policy exists on submissions or final_evaluations.

create or replace function public.guard_submission_scores()
returns trigger
language plpgsql
security invoker
set search_path = public
as $$
begin
  if auth.uid() is not null and not public.is_teacher() then
    if TG_OP = 'UPDATE' then
      new.teacher_score  := old.teacher_score;
      new.teacher_note   := old.teacher_note;
      new.teacher_rubric := old.teacher_rubric;
      new.ai_result      := old.ai_result;
      new.ai_score       := old.ai_score;
      new.ai_band        := old.ai_band;
      new.ai_doc_url     := old.ai_doc_url;
      new.ai_feedback    := old.ai_feedback;
    else
      new.teacher_score  := null;
      new.teacher_note   := null;
      new.teacher_rubric := null;
      new.ai_result      := null;
      new.ai_score       := null;
      new.ai_band        := null;
      new.ai_doc_url     := null;
      new.ai_feedback    := null;
    end if;
  end if;
  return new;
end $$;

drop trigger if exists submissions_guard_scores on public.submissions;
create trigger submissions_guard_scores
  before insert or update on public.submissions
  for each row execute function public.guard_submission_scores();

create or replace function public.guard_final_scores()
returns trigger
language plpgsql
security invoker
set search_path = public
as $$
begin
  if auth.uid() is not null and not public.is_teacher() then
    if TG_OP = 'UPDATE' then
      new.teacher_band := old.teacher_band;
      new.teacher_note := old.teacher_note;
      new.ai_band      := old.ai_band;
      new.ai_score     := old.ai_score;
    else
      new.teacher_band := null;
      new.teacher_note := null;
      new.ai_band      := null;
      new.ai_score     := null;
    end if;
  end if;
  return new;
end $$;

drop trigger if exists final_evaluations_guard_scores on public.final_evaluations;
create trigger final_evaluations_guard_scores
  before insert or update on public.final_evaluations
  for each row execute function public.guard_final_scores();
