# 05 · Build, Audio, Render, QA

How to turn a finished script (`01`/`02`) into a rendered short with the engine in `animated-shorts-kit/code/`. This covers the files you edit, the audio pipeline, the checks, the render step, and the lessons from the builds so far.

---

## 1. Engine layout

```
animated-shorts-kit/code/
├── render.command          Mac double-click: pick video → checks → light (Lite/Full/Both) → size → render to out/
├── remotion.config.ts      VIDEO env var picks src/videos/<VIDEO>; REMOTION_LOOK=full swaps in chars_full/
├── public/<video_id>/      audio files (voice.wav, bed.wav) used via staticFile()
├── out/                    renders (never delete old versions)
└── src/
    ├── engine/             shared engine. Improvements go HERE so every next video gets them.
    │   ├── chars/          characters (charparts.ts: LOOKS, SHAPES, EXPR), rig.tsx (poses, walk, grip, gaze, mouth)
    │   ├── chars_full/     Full-light versions of the same
    │   ├── kits/grocery/   store, cart, baskets, extras
    │   ├── kits/downtown/  town, street, cars, meters, street clock
    │   ├── look/           light and colour (look.ts, premium.ts), ink outlines (ink.ts), procedural textures (draw.ts)
    │   ├── camera/         framing solver and continuous takes
    │   ├── core/           clock (shots and words → frames), staging helpers
    │   ├── check/          logic and framing checkers, hard gates
    │   ├── render/Video.tsx   lights, post chain, captions, audio
    │   └── tools/          timeline.py, sheet.py, align.py, sbs.py, stills.sh
    └── videos/<id>/        ONE folder per video (copy _template)
```

## 2. The 6 files of a video

| File | What goes in it |
|---|---|
| `timeline.ts` | `WORDS` [word, start, end] · `CAPS` (caption groups) · `SHOT_REAL` / `SHOT_START` (shot names and start times) · `END_REAL` / `VOICE_END` (sets the video length) · any story constants (e.g. `CRASH` time) |
| `stage.ts` | Who stands where and does what in each shot: `PersonP {who, p, act, expr, gaze, hold, sweat, sit, talk…}`, plus carts, cars, meters and things. Use `seq(lf, [[frame, act, expr], …])` for action changes within a shot. |
| `takes.ts` | Camera takes and keys (`04_CAMERA_AND_EDIT.md` §6), `PROPS` (named camera targets), `KICKS`, `FLASHES`, `WHIPS` |
| `set.tsx` | `AUDIO {voice, bed}` paths under `public/` · `SetBefore` (kits + carts) · `SetAfter` (story props such as cards and falling cans) |
| `look.ts` | `TOD` (time of day per second: day, golden, workshop, indoor), `MOOD(f)` 0–1 night blend, `INTERIOR` lamp |
| `solids.ts` | Boxes `[x0, x1, y0, y1, z0, z1, name]` the camera must not enter or see through (walls, shelves), plus gate waivers with a reason |

Shot names in `timeline.ts`, `stage.ts` (switch cases) and `takes.ts` (take names) must match.

## 3. Pipeline, step by step

| # | Step | Output |
|---|---|---|
| 1 | Script with `01` and `02`. Mark each beat with `[shotname]` before its first word. | `script.txt`, script JSON |
| 2 | **Voice:** generate it with TTS or record it. Trim the silence and loudness-normalise it. | `public/<id>/voice.wav` |
| 3 | **Word timings:** `workflow/tools/.venv/bin/python workflow/tools/transcribe_words.py <voice.wav> <words.json>` (faster-whisper small.en, installed in `workflow/tools/.venv`). Compare the result with the script, fix misheard words in a `words_fixed.json` copy, and keep the audio as it is. | `words.json` |
| 4 | **Timeline:** `python3 src/engine/tools/timeline.py script.txt words.json public/<id>/voice.wav src/videos/<id>/timeline.ts` | `timeline.ts` |
| 5 | **Plan:** cast (`03` §4.6), sets (`03` §5), shot list per beat (`04` §5) | plan table |
| 6 | **Build:** copy `src/videos/_template`, then edit stage, takes, set, look and solids | video folder |
| 7 | **Gates:** `VIDEO=<id> npx tsx --tsconfig src/videos/<id>/tsconfig.json src/engine/check/gates.ts` must print `GATES: PASS hard=0` | pass |
| 8 | **Preview:** `VIDEO=<id> npx remotion render src/index.ts Preview out/<id>_v1_preview.mp4 --codec h264 --concurrency=4` | 540×960 mp4 |
| 9 | **Watch the whole video:** `python3 src/engine/tools/sheet.py out/<file>.mp4 review/ 0.5` and look at every sheet, plus `motion.txt` for CUT, POP and FREEZE | contact sheets |
| 10 | **Fix the biggest problem, render v2, compare.** Repeat. Keep every version. | v2, v3… |
| 11 | **Final:** composition `Video` (1080×1920), Lite or Full | final mp4 |

Measured speed on this Mac: a 20 s preview (600 frames at 540×960) renders in about 90 s.

## 4. Audio

### 4.1 Targets (from the kit references)
| Item | Value |
|---|---|
| Master loudness | **−14 LUFS**, true peak ≤ −1.5 dBTP. The kit's IMPROVEMENTS.md says −15; use −14, which is YouTube's normalisation level. |
| Narrator | one voice, steady, 3.3–3.8 words/s, the longest pause about 0.4 s, no dead air over 0.25–0.4 s |
| Music bed | never stops; 10–15 dB under the voice |
| SFX | tucked under the voice: hits, whooshes on fast moves, ambience (wind, sea, crowd) |
| Voice start | within the first 0.2 s (frame 1) |
| End | 0.1–0.5 s after the last word, cut for the loop |

### 4.2 What went wrong in the 20 s test (04_boys_vs_girls)
- The voice was macOS `say` ("Reed"). It sounds robotic, and it was generated sentence by sentence with fixed 0.22 s gaps, so the pacing is uneven.
- **Word timings were estimated** from letter counts, not measured, so captions drift up to about 0.3 s from the voice.
- There was no music or SFX bed.
- Fix: a natural TTS voice (or a recorded one) as **one continuous take**, then faster-whisper word timings, then `timeline.py`, then add a music and SFX bed and master to −14 LUFS. The detailed audio workflow will be a separate file (`06_AUDIO_WORKFLOW.md`, still to be written).

## 5. Checks (all automatic; `06_CHECKS.md`, `check/gates.ts`)

**Hard gates (no render until 0):**
| Gate | Fails when |
|---|---|
| LOGIC | A person goes through a person, car, wall, shelf, table or meter |
| FLOOR | A standing person, cart or car is not on the floor (`sit` and `inCar` are exempt) |
| CAMIN | The camera is inside set geometry, a car, a cart or under the floor |
| CAMFACE | The camera is closer than 0.5 m to a head in view |
| CROP | The subject's face is cut by the frame (unless `ecu`) |
| OCCL | The subject is hidden behind geometry or a person for 5+ frames |
| FGBLOCK | A non-subject in the foreground covers the subject |

**Warnings** (fix them when a viewer would notice): EDGE (a non-subject face cut at the edge), OFFC, SIZE, HANDS, FEET, HEADROOM, CAPT (face under the caption), SIGN, MISS.

**Video-level checks after rendering:**
- no black or frozen frames (`sheet.py` motion.txt)
- something moves in about 90% of frames
- duration matches the plan
- audio stream present, at −14 LUFS
- captions in sync with the voice (spot-check 5 words)
- the loop seam: last frame against first frame

## 6. Lessons from the builds so far

| # | Problem found | Fix / rule |
|---|---|---|
| 1 | `02_magical_cart` and `03_time_capsule`: carts invisible | The engine does NOT draw carts. Render `st.carts` with `<Cart>` in `SetBefore`. |
| 2 | Same two videos used expressions that don't exist ("curious", "amazed", "confident", "frustrated") | TypeScript is not strict here, so it compiles but shows the wrong face. Use only the 16 in `03` §4.4. |
| 3 | Same two videos used one static FS camera per shot | Use 2+ keys per take, with push and settle (`04`). |
| 4 | The earlier 38 s render (`out/frame_analysis.json`) had black frames inside the first 3 s, and its audio check found no volume at all | Always run the black-frame and contact-sheet check before showing anything. |
| 5 | v1 of 04: the sister's card covered her face in the CU, and the camera got too close | Hold props below the chin (y about 0.6 m) and offset toward the partner. Frame the CU on the prop only. |
| 6 | v1 of 04: the race shot came from behind, showing the backs of heads | Shoot running action from the front (az about 180) so faces lead the frame. |
| 7 | The cans pyramid was hidden behind a shelf | Add shelves to `solids.ts` so OCCL catches it, and keep az small in narrow aisles. |
| 8 | Caption "89%." showed an extra period | Caption text comes from `WORDS`. Clean the punctuation when the caption word differs from the spoken words. |
| 9 | A shot key landed on the wrong word ("see" in "You see" instead of "See? Better!") | When a word repeats, look it up by time (`after=`) or by occurrence (`T(shot, word, n)`). |
| 10 | `IMPROVEMENTS.md` asks for "4–7 cuts in first 3 s" and "4–7 caption words" | **These conflict with the measured Ricks Clips data** (1 hard cut per video, 1–3 caption words). Follow the measured data. The tools that file names (`hook_analyzer.py`, `captions.py`, `npm run timeline`) don't exist. |
| 11 | `CHARACTERS.md` lists 20 characters, but only 13 are in code | Build the missing ones before casting them (`03` §4.6). |

## 7. Version and review rules
- Never delete a version: `out/<id>_v1_preview.mp4`, `_v2_`… and bump `src/videos/<id>/VERSION`.
- Compare versions with numbers, always at the same moment (before and after the same frame).
- Fix only the biggest difference each round. When a problem keeps coming back, find the **cause** first.
- Claude must watch the **whole** preview (contact sheets every 0.5 s) before calling it done.
- The user is the final judge. Cartoon magic is allowed; fix only what a viewer would notice.

## 8. Agent team (optional, for bigger videos; `reference_kit/05_AGENT_TEAM.md`)
Use one agent per problem: characters, world, light, logic (staging) and camera/director. Each agent edits only its own files. A **judge** agent scores characters, world, light, camera, logic and overall from 1 to 10 against the reference every round. Use the strongest model for the director and the judge.
