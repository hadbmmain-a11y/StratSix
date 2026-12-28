# tools/

Sources used to generate parts of `index.html` and the lesson-plan PDFs. They are not needed to run the site.

- `tutorials/`: the 24 narrated grammar tutorials (`gtd_1.py … gtd_7.py`, `gt_engine.js`, `gt.css`, `build_gt.py`, spliced between `/*GT_PATCH_START*/` and `/*GT_PATCH_END*/` in `index.html`, CSS between `/*GT_CSS_START*/` and `/*GT_CSS_END*/`) and `gen_audio.py`, which synthesizes real neural-voice MP3s and word-level timing manifests for all 36 tutorials (12 task + 24 grammar) into `audio/tutorials/`.
- `audio/`: `gen_section_audio.py` synthesizes real neural-voice MP3 day bundles and clip-offset manifests for all 17 Speaking days (`audio/speaking/`) and 17 Listening days (`audio/listening/`).
- `grammar/`: data and builders for the Writing I and II grammar clinics and the email toolkit.
- `lesson-plans/`: `content.py` (teacher notes per day) and `gen.py` (builds the PDFs in `plans/`).

The scripts were written to run from a working folder with the paths `/home/claude/...`. Change the paths at the top of each script before running them elsewhere. After rebuilding, run `bash tests/run_all.sh`.
