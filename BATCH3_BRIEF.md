# Batch 3 build brief (videos v12 … v23)

You are building finished YouTube Shorts (1080×1920, Ricks Clips style: 2D cartoon characters in a simple 3D world,
moving camera, big 1–3 word captions) with the Remotion + Three.js engine. The user wants: every frame clearly shows
what the narration is saying, best-fit SFX, original music, NO hiss or noise, careful camera work. Never ask the user
for approval. Do not touch any other video folder.

## Paths
- Root: `/Volumes/1TB/Users/facebook1/Documents/KIRO/VIDEO CREATION` (call it ROOT)
- Code: `ROOT/animated-shorts-kit/code` (call it CODE). Run all npx commands from CODE.
- Python venv: `ROOT/workflow/tools/.venv/bin/python` (numpy available). Audio libs: `ROOT/workflow/tools/synth.py`, `sfx_tonal.py`, `mix_master.py`, `audio_qa.py`.
- Script folder for video NN: `ROOT/scripts/NN_slug/` (SCRIPT.md = facts + visual notes, script_marked.txt = narration with [shot] markers, words_fixed.json).
- Video id = `vNN_slug` (e.g. `v12_hello_phone`). Code: `CODE/src/videos/<id>/`. Audio: `CODE/public/<id>/voice.wav` (clean voice, already done).
- `timeline.ts` is already generated (WORDS, CAPS, SHOT_REAL, END_REAL). Do NOT regenerate or edit it.
- Workflow docs (read 03, 04, 05 and 06_QUALITY_BUGS first): `ROOT/workflow/*.md`.

## Reference builds (copy their patterns; read all their files)
- `CODE/src/videos/14_chainsaw_birth/` (explainer style: rooms, diagram board, labels, crank, case, forest) — the newest and cleanest.
- `CODE/src/videos/15_ok_joke/` (newsroom, newspaper page, rally, globe, phone, trophy).
- `CODE/src/videos/12_atm_pin/` and `13_wifi_name/` (bank, ATM, radio office, billboard, studio).
- Explainer kit: `CODE/src/engine/kits/props/explainer.tsx` and `common.tsx` (Room, Label, Table, Globe, Thought, Candle, Window, cardTex, noTex, checkTex, popAt, nodAt, woodTex, brickTex, tileTex, wallpaperTex, flatM, T, TM, B, GEO, Counter, digitMats).
- Characters: only the 13 built ones in `CODE/src/engine/chars/charparts.ts` LOOKS (goldman woman man grandma youngman youngwoman shopper shopper2 kid magee preacher rancher cop skinner oldskinner general gunner daughter). Acts and expressions: only those listed in `workflow/03_VISUAL_STYLE.md` §4.4/§4.5 (check rig.tsx). Wrong names compile but look wrong.

## Structure per video (same as the references)
- `stage.ts`: TM word-time constants (seconds, from timeline WORDS), locations spaced 30 m apart on x, `locAt(t)`, people per location with `seq()`, `autoGaze`.
- `set.tsx`: `AUDIO = {voice: '<id>/final_mix.wav', bed: null}`, materials in useMemo, one component per location, `Label` cards that pop in on the word (`at=` word time − 0.15) and `nod=` on emphasis.
- `takes.ts`: PROPS boxes, one take per shot name (names must match SHOT_REAL keys), 2+ keys per take, moves (push/dolly/pan/pullpush), `DISSOLVES` at every location change, a few KICKS on punch words.
- `look.ts`, `solids.ts` as in the references (room walls in solids so the camera never goes through).
- Loop: the last shot returns to the hook set and frame.

## Clarity rules (from the last batch's review; these were the real problems)
1. Every caption-relevant object or label must be **readable on a phone**: label text at least ~6% of frame height. If a label looks small in a still, make it bigger (w/h) or frame tighter. Prefer 2-person shots over 3-person wide shots.
2. **Nothing important cut by the frame edge.** PROPS box must cover every label that appears during that key (labels to the left/right of the object too). Wide boxes in 9:16 are width-limited: check the label still fits.
3. Labels/text must not sit under the caption band (captions sit ~18% below frame centre). Aim the box centre a bit lower so content sits higher, or move labels up.
4. Canvas textures: make sure long text fits the canvas width (shrink the font) — clipped texture text ("OSTON MORNING POS") was a bug last time.
5. The picture must show what the words say at that moment (key changes on the right word). Use TM times for keys and label pops.
6. No blank/empty frames (sky only, empty wall) for more than ~0.5 s.

## Content safety (YouTube)
- v17 Coca-Cola: no powder, lines, needles or drug use. Show coca leaves, kola nuts, a glass, a 1886 pharmacy.
- v18 Fanta: NO Nazi symbols, flags, uniforms, salutes. Use a 1940s factory, a map with "GERMANY", ration card, "EMBARGO" / "BLOCKADE" stamps.
- v12 Hello: do not draw Mr. Burns or any Simpsons character; use a generic old rich man in a suit (e.g. goldman or oldskinner) and a caption card "AHOY-HOY".
- v16 Teddy: gentle; no gun pointed at the bear, no injury shown. The bear is a simple cartoon bear prop (build it from spheres/capsules like `kits/animals/*.tsx`) tied with a rope to a tree.
- v23 Listerine: "gonorrhea" may appear only as a small old-label word; prefer a card "A CURE FOR… EVERYTHING?".

## Commands
- Gates (must pass): `cd CODE && STRICT=1 VIDEO=<id> npx tsx --tsconfig src/videos/<id>/tsconfig.json src/engine/check/gates.ts < /dev/null > /tmp/g_<id>.txt 2>&1; grep -E "FAIL|GATES" /tmp/g_<id>.txt` → `GATES: PASS hard=0`. Fix warnings a viewer would notice (EDGE on the subject, CAPT).
- Still: `VIDEO=<id> npx remotion still src/index.ts Video out/05_review/<id>_<frame>.png --frame=N --props='{"exp":"nolens+nonoise+nofog"}' < /dev/null > /dev/null 2>&1`, then shrink: `ffmpeg -y -loglevel error -i in.png -vf scale=480:-1 out.png`. Combine several with `-filter_complex hstack=inputs=K`.
- Preview render (to review the whole video): `VIDEO=<id> npx remotion render src/index.ts Preview out/<id>_v1_preview.mp4 --codec h264 --concurrency=2 --props='{"exp":"nolens+nonoise+nofog"}' < /dev/null > /tmp/p_<id>.txt 2>&1`
- Contact sheets of a render: `ffmpeg -y -loglevel error -i <mp4> -vf "fps=2,scale=180:-1,tile=11x5" -frames:v 1 out/05_review/<id>_a.png < /dev/null` and the same with `-ss 27.5` for `_b.png` (and `-ss 55` for `_c.png` if longer than 55 s).
- Do NOT run `tsc --noEmit` (fails inside the engine). Do NOT render the final 1080 video (the lead does that).
- Always add `< /dev/null` to long/background commands. After writing a file, `sleep 1` before running it. Read a PNG in a separate tool call from the one that created it.
- Typescript not strict: double-check act/expression names and prop names by grepping.

## Audio (per video) — write `ROOT/scripts/NN_slug/make_audio.py`
- `sys.path.insert(0, ROOT + '/workflow/tools'); from synth import *; from sfx_tonal import *`.
- Read WORDS from the video's timeline.ts (parse the JSON array) to place SFX on words.
- **Music:** original, built from tonal instruments only (pluck, pizz, bass, glock, brass, pad, bell, kick, woodblock). Genre fits the story (e.g. ragtime/old-timey for 1800s, folksy for Texas, accordion-like/“French café” waltz for Paris, tense low pad for serious beats, upbeat pop for modern). Constant bed for the full length, phrases per scene, a small stinger on the hook/punch. Use `mix()` from sfx_tonal for summing different-length arrays.
- **SFX:** tonal only (NO noise()-based sounds: no whoosh/wind/waves/brush/snare/splash/paper/flip/applause/step from synth.py — they hiss). Use sweep (whoosh), pop, tick, key, beep, sparkle, stamp, kaching, sadtrom, fanfare, bubble, chainrattle, motor, cheer, grumble, bell, clock_tick, boing, thud, creak, chirp, ding, metal, laugh, crickets. You may write new tonal SFX in your own make_audio.py (e.g. phone ring = two sines 440+480 Hz pulsed; telegraph/Morse beeps; train whistle = chord of sines with slow pitch bend; train chug = filtered tonal pulses; gum scanner beep; fizz = many tiny high sine blips; cash register = kaching; Eiffel rivets = metal ticks). One SFX per label pop / key change, matched to the scene.
- Write `audio/music.wav`, `audio/sfx.wav` (same length as voice), then
  `python mix_master.py CODE/public/<id>/voice.wav audio/music.wav audio/sfx.wav audio/final_mix.wav --music-db 13 --sfx-db 11`
  then `python audio_qa.py audio/final_mix.wav --voice … --music … --sfx … --music-gain-db G1 --sfx-gain-db G2` (gains printed by mix_master) — all lines OK.
- Hiss check: `ffmpeg -i audio/final_mix.wav -af "highpass=f=8000,ebur128" -f null -` integrated must be ≥ 15 dB below the full mix.
- Copy `audio/final_mix.wav` to `CODE/public/<id>/final_mix.wav` and set AUDIO in set.tsx.

## Done = for each of your videos
1. Gates PASS hard=0. 2. Preview rendered and the contact sheets read; every frame clear (rules above); fixes applied and re-checked with stills.
3. final_mix.wav in public/<id>/, QA OK, hiss check OK. 4. Report: id, gates line, audio QA lines, list of shots and what each shows, any known weak spots.
