-- B4: teacher scores by rubric criterion (shown to the student next to the AI criteria).
-- Additive and nullable. Students still cannot write it: the guard trigger clears it for non-teachers.
alter table public.submissions add column if not exists teacher_rubric jsonb;

create or replace function public.guard_submission_scores()
 returns trigger
 language plpgsql
 set search_path to 'public'
as $function$
begin
  if auth.uid() is not null and not public.is_teacher() then
    new.teacher_score := null; new.teacher_note := null; new.teacher_rubric := null;
    new.ai_result := null; new.ai_score := null; new.ai_band := null; new.ai_doc_url := null;
    new.ai_feedback := null;
  end if;
  return new;
end $function$;
