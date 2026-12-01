# Workflow: Ricks Clips-style animated story shorts (all in one place)

Start here. Each file covers one stage. Read them in order the first time; after that, jump to the one you need.

| File | Stage | What's inside |
|---|---|---|
| `01_SCRIPT_WORKFLOW.md` | Story and script | Numbers from 23 hit scripts, duration → word count, topic rules, title patterns, 8-beat and 6-beat structures, hooks, retention and open loops, ending and loop, variation matrix, QA checklist, script JSON format |
| `02_WORDS_AND_SENTENCE.md` | Sentence level | Sentence-length mix, 16 sentence shapes, sentence starters, hook wording, questions, dialogue, vocabulary level, word swaps, full word lists, tone, emotion arcs, CTA, titles |
| `03_VISUAL_STYLE.md` | Look | Measured brightness and saturation of the 11 reference videos, palette, character shape, face and line rules, 16 expressions, 21 actions, the 13 built characters, sets in the kit, light tiers, captions spec, effects |
| `04_CAMERA_AND_EDIT.md` | Camera | Measured camera grammar (1 hard cut per video, moving 77% of the time, push-in 53%), rules, shot sizes, example sequences, camera per script beat, how to write `takes.ts` |
| `05_BUILD_RENDER_QA.md` | Production | Engine layout, the 6 files of a video, the 11-step pipeline, audio targets, gates and checks, lessons from our builds, version rules |
| `06_AUDIO_WORKFLOW.md` | Audio | *Still to come (the user will describe the audio workflow).* |
| `reference_kit/` | Originals | Unchanged copies of the kit docs: 01_WORKFLOW, 02_STORY_FORMULA, 03_CAMERA_GRAMMAR, 04_SHAPE_GUIDE, 05_AGENT_TEAM, 06_CHECKS, 07_BASIC_LIGHT, 08_PREMIUM_LIGHT, CHARACTERS, ENVIRONMENTS, characters.json |
| `tools/` | Scripts | `analyze_scripts.py` and `analyze_words.py` (script stats from a scraper JSON), `script_stats.json`, `sheet.py` (contact sheets and motion check for a render) |

## The whole process on one page

1. **Topic:** pick one strange action with a real reason (`01` §3).
2. **Script:** fill the beat sheet, then write the narration using the word rules (`01` §5–9, `02`). Run the QA checklist.
3. **Voice:** one continuous take, then word timings, then `timeline.py` (`05` §3–4, and `06` when it exists).
4. **Plan:** cast, sets and a shot list per beat (`03` §4–5, `04` §5).
5. **Build:** in `animated-shorts-kit/code/src/videos/<id>/`, edit timeline, stage, takes, set, look and solids (`05` §2).
6. **Gates:** `GATES: PASS hard=0` (`05` §5).
7. **Preview render, then watch every 0.5 s** on contact sheets (`05` §3).
8. **Measure against the reference, fix the biggest gap,** and render the next version (`03` §6.3, `05` §7).
9. **Final render** at 1080×1920, then the loop and audio checks.

## Where the source data lives
- Reference videos: `../../VIDEO IDEA/*.mp4` (11 shorts, 360×640)
- Scripts, titles and view counts: `../../transcript/dataset_youtube-scraper_2026-12-01_02-01-17-493.json` (32 Ricks Clips videos)
- Engine and kit: `../animated-shorts-kit/` (the code is the source of truth for characters, sets, light and captions)
- Test video: `../animated-shorts-kit/code/out/04_v2_preview.mp4` (20 s, "Why Boys Are Better Than Girls")

## Conflicts I found, and which side to follow
| Topic | Kit says | Measured data says | Follow |
|---|---|---|---|
| Cuts | IMPROVEMENTS.md: 4–7 cuts in the first 3 s | about 1 hard cut per video, travel and dissolves instead | measured |
| Captions | IMPROVEMENTS.md: 4–7 words | 1–3 words (the engine already does this) | measured |
| Hook examples | IMPROVEMENTS.md: YouTube-tips hooks ("Stop using transitions") | strange action, If you, paradox (`01` §6) | measured |
| Loudness | −15 LUFS (IMPROVEMENTS) vs −14 LUFS (STORY_FORMULA) | — | −14 LUFS |
| Cast size | CHARACTERS.md: 20 | 13 in code | build before use |
| Questions in scripts | my first draft of 01 banned them | about 1 per script | allowed (fixed in 01) |
