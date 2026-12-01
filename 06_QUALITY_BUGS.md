# 06 · Quality Bugs: what breaks this style, how to catch it, and the rule that prevents it

Source: a creator's honest breakdown of trying to copy Ricks Clips (transcript shared by the user, about 7 min), plus every bug found in our own videos 04, 05 and 06. The creator's main lesson: **write down every bug, and turn each fix into a rule.** This file is that list.

## 1. The five reasons it is hard (from the video) and what we do about each

| # | Reason | Our countermeasure |
|---|---|---|
| 1 | **The AI can't watch or hear its own video.** It sees stills and guesses the motion. It can't hear at all; the creator did 5 rounds of sound fixes and threw the video away. | Contact sheets every 0.5 s of the **whole** render, plus `sheet.py` motion.txt (CUT, POP, FREEZE). Audio is checked by numbers with `tools/audio_qa.py`. **A human watches the motion once and listens once before upload. This is a gate, not optional.** |
| 2 | **2D characters in a 3D world is a trick, and tricks break.** The seam shows when a hand grabs a real object or a body turns. | Seam-hiding rules (§3): avoid grabs, frame the hand out or behind the object, never turn a card side-on to the camera. |
| 3 | **The flying camera has nowhere to hide.** In a 15 s glide, every stiff arm and empty corner stays on screen. | World-density rules (§4). Every key must show something worth looking at. Use a dissolve to leave a weak set early. |
| 4 | **It isn't one skill, it's six:** script, voice, world, character acting, camera, sound. | One checklist per skill (files 01–05). Each file is the "judgment" for its skill. |
| 5 | **150 videos of practice.** Their process has been corrected 150 times; a downloaded prompt, zero times. | `07_BUG_LOG.md`: every video adds its bugs and the rule that fixes them. The engine gets the fix so the next video starts better. |

**The creator's advice:**
- Use Ricks Clips as a **reference, not a target**. Take the lessons (first-sentence hook, a camera that never stops, one word on screen) and leave the costume.
- Build our own style on what we already do well.
- Expect it to take weeks. A tutorial that promises "90% replicated" is selling the afternoon.
- The tutorials' own shorts have low views. That is the honest scoreboard.

## 2. Bug catalogue

Status: **AUTO** = caught by `gates.ts` (STRICT=1 where noted) · **SHEET** = caught only by watching contact sheets · **HUMAN** = needs a person.

| Bug (seen in the video, or found by us) | Why it hurts | How we catch it | Rule |
|---|---|---|---|
| **Hand passes through the thing it holds** | The viewer feels something is off and swipes | SHEET (look at every held prop at 0.5 s) | R1 |
| **Prop floats next to the character instead of in his grip.** We had this: the birdcage beside Skinner (videos 05 and 05-street) and the card in 04. | Breaks the illusion in long takes | SHEET | R1 |
| **Hat or head cut off at the top of the frame** | Looks amateur | AUTO: HEADROOM (hard in STRICT) | R2 |
| **Character slides sideways while facing the camera ("on ice")** | Very visible in glides | AUTO: SLIDE (STRICT), meaning moving more than 1 cm a frame without walk, push or pull | R3 |
| **Textures flicker** (z-fighting of planes laid on top of each other) | Shimmer reads as a glitch | SHEET at full res, plus a code rule | R4 |
| **Caption sitting on a face** | The face is the story | AUTO: CAPT (hard in STRICT) for CU and MCU | R5 |
| **Extra people who were never in the script** | Confuses the story | AUTO: EXTRA (STRICT) when the story exports a `CAST` list | R6 |
| **The world feels emptier than the reference.** We had this: the fogged-out sea in 05, the cockpit in a black void, sky above the workshop. | Long takes expose empty corners | SHEET, plus §4 density rules | R7 |
| **Characters feel stiff** (limited acting) | Lower emotional pull | SHEET (count action changes per beat) | R8 |
| **The light is flatter than the reference** | Looks cheap | Measure brightness, shadow area and saturation against reference frames (`03` §2, `08_PREMIUM_LIGHT`) | R9 |
| **A character stands where there is no floor.** We had this: tourists inside the damper pit in 06 v1. | Physically wrong | SHEET (FLOOR only checks height, not support) | R10 |
| **A foreground object or prop hides the face.** We had this: the pigeon over Skinner in the 05 hook, and the card over the sister in 04 v1. | The face carries the emotion | AUTO partly (FGBLOCK, OCCL); props are SHEET | R11 |
| **The audio was never heard.** We had this: video 04 used robotic TTS with estimated word timings. | Sound is half the video | `audio_qa.py` plus HUMAN | R12 |
| **The camera clips into a wall** | Instant glitch | AUTO: CAMIN (with walls listed in `solids.ts`) | — |
| **An over-exposed character** (pale cut-out under a practical lamp). We had this: the white pigeon in the 05 lab. | Reads as a mistake | SHEET; compare against reference brightness | R9 |

## 3. Rules

- **R1 · Props live in the hand or on a surface, never in between.** A carried prop must be positioned from the character's hand point (`charPts(...).hand`), not from the body centre plus an offset. If that's not possible, carry it on a surface (cart, tray, table) or frame the hand out of the shot.
- **R2 · Head room.** In MCU and closer, the hat top must stay below 95% of the frame height. Use STRICT=1 for every final render.
- **R3 · Things only move when they walk.** Any position change needs `walk`, `tiredWalk`, `push` or `pull`. To reposition someone between beats, do it during a dissolve or off-screen, never in view.
- **R4 · No co-planar layers.** Labels, screens and decals sit at least 5 mm in front of their backing. Use 0.005 world units, not 0.001.
- **R5 · Caption band is sacred.** Captions sit at 70% of the frame height. In CU and MCU, eyes and mouth stay above 60%. Frame faces in the top 60% (`04` §3).
- **R6 · The cast is declared.** Every story exports `CAST` from `stage.ts`. Anyone else on screen fails STRICT.
- **R7 · Density beats size.** See §4.
- **R8 · Every beat gets one acting change** per character on screen (an action or expression via `seq`). A deadpan hold is fine if it's chosen for a joke ("Nobody claps").
- **R9 · Light by numbers.** For every new set, compare the mean brightness and saturation of its frames with the reference table in `03` §2 before the final render.
- **R10 · Feet need floor.** When a set has holes (pits, water, roofs), list the walkable areas in the plan, and check every person position against them.
- **R11 · The face wins.** No prop or foreground object may cover more than 20% of a speaking or reacting face. Reposition the prop, or cut to a separate prop insert.
- **R12 · Two ears, then upload.** Run `audio_qa.py` (all OK), then a person listens on a phone speaker and on headphones.

## 4. Long takes: world-density and seam-hiding rules

- Before a glide, list what the camera passes. Every 1–2 s of travel needs a new readable thing: a prop, a sign, a person reacting, a light.
- **No voids.** Every set gets a back wall or backdrop, a ceiling or sky, and a floor that reaches beyond the frame. The fog must never be the subject.
- Fill the middle ground: 2–3 background props per shot (tables, plants, signs, crates). The hero object stays the brightest and most detailed.
- **Hide the 2D/3D seam:**
  - Shoot cut-out characters front-on or 3/4, never edge-on.
  - Keep grabs off-screen, or behind the prop.
  - Do turns during cuts or dissolves.
  - Keep hands below the prop's silhouette.
- If a set is weak, leave it fast: shorten the take and dissolve to a stronger one.

## 5. Commands

```bash
# hard gates + STRICT bug checks (CAPT, HEADROOM, SLIDE, EXTRA)
STRICT=1 VIDEO=<id> npx tsx --tsconfig src/videos/<id>/tsconfig.json src/engine/check/gates.ts
# audio by numbers
workflow/tools/.venv/bin/python workflow/tools/audio_qa.py <final_mix.wav> --voice <voice.wav> --music <music.wav> --sfx <sfx.wav> --music-gain-db -2 --sfx-gain-db -2.5
# watch the whole render
python3 src/engine/tools/sheet.py out/<file>.mp4 review/ 0.5
```
