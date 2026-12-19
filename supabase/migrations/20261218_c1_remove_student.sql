-- Teacher can remove a student: deletes the account and, through the existing ON DELETE CASCADE
-- foreign keys, the profile, progress, submissions, final evaluations and unlock grants.
-- Recording files are removed from storage by the app first (needs the delete policy below).
create or replace function public.remove_student(p_user uuid)
returns void
language plpgsql
security definer
set search_path = public, auth
as $$
begin
  if not public.is_teacher() then raise exception 'Only a teacher can remove students.'; end if;
  if p_user = auth.uid() then raise exception 'You cannot remove your own account.'; end if;
  if not exists (select 1 from public.profiles where id = p_user and role = 'student') then
    raise exception 'That account is not a student.';
  end if;
  delete from auth.users where id = p_user;
end $$;
revoke all on function public.remove_student(uuid) from public, anon;
grant execute on function public.remove_student(uuid) to authenticated;

drop policy if exists "teacher deletes recordings" on storage.objects;
create policy "teacher deletes recordings" on storage.objects for delete to authenticated
  using (bucket_id = 'recordings' and public.is_teacher());
