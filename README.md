# StratSix – iBT

TOEFL iBT (2026 format) preparation course: five 17-day modules (Reading, Listening, Writing I, Writing II, Speaking = 85 days), a 23-test simulator, narrated grammar tutorials, on-site speaking recording with transcripts, and AI + teacher feedback.

Live site: https://hadbmmain-a11y.github.io/StratSix/

StratSix is an independent course and is not endorsed or approved by ETS. TOEFL and TOEFL iBT are registered trademarks of ETS.

## How it is built

- One static page, `index.html` (vanilla JavaScript, no build step), served by GitHub Pages. Course content lives in `BS.sections.<module>.days[]` → stages → blocks; later "patch" scripts (grammar clinics, email toolkit, Writing II, tutorials) are spliced in between `/*..._PATCH_START*/` and `/*..._PATCH_END*/` markers.
- Backend: Supabase (Google sign-in, tables `profiles`, `progress`, `submissions`, `final_evaluations`, `app_settings`, `unlock_grants`, private storage bucket `recordings`). Library pinned to `@supabase/supabase-js@2.119.2`.
- Row-level security: students read and write only their own rows; only a teacher account (`profiles.role = 'teacher'`) writes scores, module access and unlock grants. Server changes are kept as SQL in `supabase/migrations/`.
- Saved work is keyed by day + stage id + block position (see `blkKey` in `index.html`). Do not rename a stage title without setting `sid` to the old id.
- Lesson-plan PDFs for teachers are in `plans/`.

## Checks

```
bash tests/run_all.sh
```

Needs Python 3, Playwright (`pip install playwright`) and Google Chrome. It checks JavaScript syntax, that no saved-work key was lost (`tests/key-snapshot.json`), account switching and sync (simulated server), the student and teacher dashboards, grammar tutorials, Writing I and II, and every day of the five modules.

## Content sources

`tools/` holds the scripts that generated the grammar clinics, the 24 grammar tutorials and the lesson-plan PDFs. They are kept for reference and rebuilding; see `tools/README.md`.

## Typing Check (Writing I and II)
Every Writing day (34 in total) has a required "Typing Check" placed right before the daily homework. Part 1 copies a text (60, 90 or 120 seconds) and is scored in net words per minute with edit-distance accuracy. Part 2 is free writing that grows from 1 to 10 minutes over the 34 days. Pasting is blocked. The goal line is 60+ words per minute with no upper limit; finishing both parts is what completes the day. Results go to the student's chart and, through the progress summary, to the teacher overview (copy and write speed, flag under 25 after 3 checks).
Source: `tools/typecheck/typecheck_patch.js` (spliced between `TYPECHECK_PATCH_START/END` in `index.html`). Tests: `tests/test_typing.py`.

## Score report: why this score (Writing and Speaking)
Every AI score now comes with a short explanation, for the student and for the teacher.
- **Student card (Dashboard → Your feedback):** a 0 to 5 scale with the score marked, the rubric wording for the level reached and the next level (taken from `BS.rubrics`, for the criterion that scored lowest), "What earned it" and "What held it back" with exact quotes from the student's text, and one action starting "To reach X". Quotes that are not found in the student's response are not shown. Notes without a report (older scores) show the scale and "A detailed report is not available for this score."
- **Half points:** X means level X fully met; X.5 means level X fully met and part of level X+1. The rule lives in the AI scoring task (see `claude/ai-scoring-task-v2.md` in the Project) and the card words the result as "Why 3.5 and not 3 or 4".
- **Listen and Repeat:** the app compares the sentence with what it heard (longest-common-subsequence, so one skipped word does not shift the rest) and shows "9 of 11 words (82%)" with the missed words struck through. No AI text is needed.
- **Teacher review queue:** the same report, a numeric score field in half steps (0 to 5), "Agree with AI" copies the exact AI score, an alert when your score differs from the AI by more than 1 point, and a line with the class average for that task and day and the student's last scores.
- **Students → "All results" table:** one row per submission and per auto-scored exercise with % correct (colour bar, "few data" under 5 answers), AI score, your score, AI minus you and a status; filters (Needs review, Pending your score, Low accuracy), sort (largest AI gap, lowest accuracy) and four tiles (group accuracy, AI within 0.5 of you, average AI minus you, need attention). Per-day accuracy comes from `progress.summary.ex`, which the app adds on each sync; until a student syncs again the table falls back to per-type totals.
- **Data:** `submissions.ai_feedback` (jsonb) carries `level`, `why {summary, earned{text,quote}, held_back{text,quote}}`, `criteria`, `fixes` and `next`. Format: `claude/ai-feedback-format.md`. The source of the display code is `tools/scorereport/scorereport.js` (spliced into `index.html` between `SCOREREPORT_START` and `SCOREREPORT_END`; keep both in sync).
- **Tests:** `tests/test_report.py` (registered in `tests/run_all.sh`).

## Test Simulator: manual open/close per test
Teacher panel (Module switches) has a "Test Simulator" block: each of the 15 tests cycles usual rule -> open (✓) -> closed (🔒). Stored in `app_settings.access.sim` (`{"<n>":"open"|"locked"}`), published with "Save and publish for all students". Open overrides a closed module and the day rule; closed blocks everyone; teacher preview always opens. Tests: `tests/test_simaccess.py`.

## Student sheet, heat map, alerts and 85-day timeline (teacher, Students tab)
- Group view: "Alerts and suggested actions" (`stuAlerts`, rules: not started, no activity 4+ days, a finished day under 80%, task type under 60% with 10+ answers, scores waiting 2+ days, AI vs teacher gap, falling scores, low typing, finished) with a "Copy message" button, and the student × task-type heat map (`heatmapPanel`).
- Student sheet: suggested actions, one card per section, 85-day timeline (5 sections × 17 days coloured by accuracy, next day marked) and an 8-week activity strip. Code block: `/*SHEET_START*/ … /*SHEET_END*/` in index.html.
- `progress.summary` gains `dd` (done date per day) and `da` (correct/total per day). Students who have not synced since this version are shown "in order" with a note. Tests: `tests/test_sheet.py`.

## ETS scoring guide (teacher) and scoring-guide report (student)
- Student self-assessment and Guides → Rubrics also use BS.ets (generated into BS.rubrics); ratings saved with the older ids still count (BS.rubricsLegacy).
- Review queue: for Write an Email, Academic Discussion, Interview and Listen and Repeat the teacher picks ONE overall ETS level (0 to 5: Fully, Generally, Partially, Mostly unsuccessful, Unsuccessful, No credit) with the ETS description shown; this fills the score box. Optionally the teacher marks the level of each ETS category (Email: elaboration, word choice and syntax, social conventions, accuracy; Discussion: the same without social conventions; Interview: topic and elaboration, pace and pausing, pronunciation/rhythm/intonation, grammar and vocabulary; Listen and Repeat: accuracy of repetition, intelligibility). Categories are a diagnostic: they are NOT averaged and do not change the score. A .5 in the score box is only the course's practice convention. The guide text is in `BS.ets` (paraphrased from the ETS scoring guides; links to the official PDFs). Where ETS does not describe a category at a level the text says so.
- Stored in `submissions.teacher_rubric` (`{v:2, rid, level, cats:{<category id>: n}}`); migration `supabase/migrations/20261129_b4_teacher_rubric_scores.sql` (additive; the guard trigger clears it for students). If the column does not exist yet the app falls back (TRCOL flag) and still publishes the overall score.
- "Scoring-guide report" (student feedback card and teacher student sheet): overall level for AI and teacher with the ETS name and description, then per category AI level, teacher level, description of the level reached and of the next one. AI categories are matched by id or name, so the AI task text must use the ETS ids (`claude/ai-scoring-task-v3.md`). The AI does not judge pace or pronunciation from a transcript. Tests: `tests/test_rubric.py`.

## Content ported from BandSix (Dec 2026)
Listening Extra Hard Sets Days 6–16, Listening daily vocabulary Days 2–16, optional Reading C2 extra sets Days 9–15 and simulator Tests 16–23 (Mock 3 after Day 16, Mock 4 after Day 17). Listening days finished before `HARD616_FROM` are not locked again by the new sets. Source script: `tools/bandsix_port/port.py` (run once). Tests: `tests/test_port.py`.

### Listening hard sets, Days 6–16: option rewrite
All 1,320 questions have new wrong options and written explanations (`tools/hardfix/`). `tests/test_port.py` fails if the correct option is the longest or the shortest in more than 32% of them.

## Writing I final evaluation (test 101)
90 minutes, 100 points. Build a Sentence 20 (15 min, auto), Grammar in context 20 (15 min, auto), three emails (3 x 20 min) scored by the teacher with the ETS level 0-5 x 4 each (AI estimate is provisional). Content: `tests/t101.js` (students) and `tests/g101.js` (teacher-only samples and notes). Code lives between `/*FINAL_START*/` and `/*FINALGUIDE_END*/` in `index.html`. Emails are stored as tasks `Final W1 · Email A/B/C` with the attempt id in the prompt; the report matches them by that id. Teacher guide: Teacher guide page, panel "Final evaluation · Writing I" (format, scoring, band table, ETS levels, samples, answer keys, class results). Band table is a practice model, not an official ETS conversion. Test: `tests/test_final.py`.

## Animated tutorials with real neural voices
All 36 tutorials (12 TOEFL task tutorials + 24 grammar tutorials) use pre-generated neural MP3s (`audio/tutorials/<id>.mp3`) and word-level timing manifests (`audio/tutorials/<id>.js`) with distinct voices for the tutorial guide (`Coach Maya`) and example speakers (`Speaker`, `Prof. David`). The upgraded `tutorialPlayer` in `index.html` (CSS between `/*TUT_ANIM_CSS_START*/` and `/*TUT_ANIM_CSS_END*/`) adds animated SVG presenters with live lip-sync, a reactive audio waveform, word-by-word clickable captions, a scrubbable timeline, and playback speed controls (`0.85×`–`1.25×`), falling back to browser speech synthesis if audio assets are unavailable. Generator: `tools/tutorials/gen_audio.py`. Test: `tests/test_tut_audio.py`.

## Animated Speaking & Listening audio with real neural voices
All 17 days of Speaking (`audio/speaking/d01.mp3`–`d17.mp3`), 17 days of Listening (`audio/listening/d01.mp3`–`d17.mp3`), and all 15 Listening Extra Hard Sets (`audio/listening/h02.mp3`–`h16.mp3`) use pre-generated neural MP3 day bundles and clip-offset manifests (`*.js`) with rotating natural voices and consistent multi-speaker casts for conversations. The upgraded `player()` widget in `index.html` (CSS between `/*PL_ANIM_CSS_START*/` and `/*PL_ANIM_CSS_END*/`) renders animated SVG lip-sync avatars, a live waveform visualizer, and a progress bar with **no subtitles** so exam practice integrity is preserved, falling back to browser speech synthesis when a clip is not bundled. Generator: `tools/audio/gen_section_audio.py`. Test: `tests/test_sec_audio.py`.
