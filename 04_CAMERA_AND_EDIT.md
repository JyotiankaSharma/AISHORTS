# 04 · Camera and Edit

How the camera moves and how shots join. Measured data comes from `reference_kit/03_CAMERA_GRAMMAR.md` (frame-by-frame study of Ancient Jar, Perfect Railroads and Storm Oil) plus my own checks on all 11 reference videos.

---

## 1. The measured numbers

| Measure | Jar | Railroads | Storm Oil | **Mean** |
|---|---|---|---|---|
| True hard cuts | 1 | 1 | 1 | **1 per video** |
| Hidden cuts (whip, foreground wipe) | 0 | 2 | 0 | 0.7 |
| Short cross-dissolves (3–6 frames) | 17 | 11 | 11 | **13** |
| Average shot length (between edits) | 3.4 s | 4.3 s | 5.0 s | **4.2 s** |
| Camera moving > 10% of frame/s | 74% | 83% | 73% | **77% of the time** |
| Any drift > 2%/s | 96% | 96% | 99.8% | **97%** |
| Fast moves > 60%/s | 19% | 49% | 28% | 32% |
| Distinct moves | 32 | 25 | 29 | **one every 2.2 s** |
| Median move length | 1.1 s | 1.3 s | 1.5 s | **1.3 s** |
| Median hold between moves | 0.37 s | 0.43 s | 0.45 s | **0.4 s** |
| Velocity peak position | 40% | 41% | 43% | **about 40% into the move** |

On all 11 videos, my scene-change check found 0–1 hard cuts in 9 of them (only "Instinct That" had 6).

**Types of move:** push-in **53%** · pull-back **22%** · tilt or crane **13%** · pan, truck or arc **12%**.

## 2. Rules

1. **Travel, don't cut.** One camera runs 3.4–5 s and visits several subjects. It is almost never still (moving 77% of the time, drifting 97% of the time).
2. **Push-in is the default.** It lands **on the narration word**: the camera reaches the dragon head on "ball in", the boss's face on "purple".
3. **A pull-back is a reveal.** It is often fast and whip-like, and swings onto the next subject (dragon head → whole throne room).
4. **Subject to subject** = a push or pull combined with an arc or pan, never a cut.
5. **Follow the action:** tilt down with the poured oil to the splash, then pan or pull to the next ship.
6. **Easing:** ramp up over about 0.3 s, peak at about 40% of the move, then settle slowly. No linear moves and no hard stops. Fast moves get motion blur.
7. **Holds are short (about 0.4 s)** and the camera still creeps in during them.
8. **Edits** are 3–6 frame cross-dissolves, placed only at a **location or time change** ("next morning", "Meanwhile", inside the jar).
9. **One hard cut per video at most,** for a reaction or a mood switch.
10. **Hidden cuts** (a whip through the sky, an object passing the lens) are used only to hide a staging jump.
11. **Shot length:** aim for about 4 s between edits, with a new move every 1–2.5 s.

## 3. Shot sizes and angles

| Size | Use it for |
|---|---|
| ECU / CU | The hero object (jar, bell, card), a face at a peak emotion |
| MCU | A character delivering a line or reacting; the most common size |
| MS | Two characters talking or doing a gesture |
| FS | A full body with the action (walking, pushing, falling) |
| WS / EWS | Establishing shots: a city from above, a ship on the sea, a canyon |

Angles seen in the references:
- **low angle** on the hero or the boss (power)
- **top-down** for objects (paint can, coffin, open jar)
- **track-level** for rails and floors
- **through-foreground** (prison bars, a door frame)
- **3/4 two-shots** for conversations
- **cutaway diagrams** for explanations

## 4. Example sequences (from the reference study)

1. **Ancient Jar, 0.0–3.1 s:** emperor MS for 0.7 s, then a fast push-in and pan onto the golden dragon head on "ball in", a slow creep, then a whip pull-back with tilt up to the wide throne room on "told the emperor", then a hard cut to the emperor's reaction. **One camera, three subjects, 3 s.**
2. **Railroads, 14.4–18.2 s:** low-angle CU of the boss, a quick pull-back reveals the worker on "every", the camera keeps pulling and arcs right, then pushes in to MCU on "face" and holds with a creep while the face turns purple. No cut.
3. **Storm Oil, 0.0–5.1 s:** the chef pours, the camera tilts down with the oil stream to the splash, pans and pulls back to the pirate ship, then makes a long fast push-in to the ship's crew. **One take, more than 5 s, 4 moves.**
4. **Railroads, 0–12 s** (my dense frames): the worker saws the rail, the camera cuts in to the face, then flies along the canyon wall, dives into the canyon, flies over the desert and lands at the station banner.
5. **Grave Bell, 20–32 s** (my dense frames): porch group, then the doctor dragged through the snow, then a dissolve to the house exterior, then a push-in through the window into the dark room where the wife sits.

## 5. Camera beat sheet per script beat

| Script beat (`01_SCRIPT_WORKFLOW.md`) | Camera |
|---|---|
| Hook | Open on a push-in to the hero object or action, then a fast reveal pull-back on the stake word |
| Setting ("You see,") | A fly-through or wide establishing shot, then a push to the characters |
| Doubt | Low-angle CU on the doubter, pull-back to show the hero, push-in on the insult word |
| Rival wins | A lateral truck or arc across both sides, or a dissolve to the rival |
| Time ladder | Dissolves between time steps, with a slow creep-in on the changing detail |
| Snap | Fast push or whip, kick, flash, debris |
| Explanation | Cutaway or diagram, then a slow push with the mechanism shown step by step |
| Payoff and loop | Push-in on the final face or object. Frame the last shot so it can match the first one. |

## 6. How to write it in the engine (`takes.ts`)

```ts
// K(atSeconds, subject(s), size, azimuthDeg, elevationDeg, fovDeg, options)
K(R.hook, 'youngman', 'MCU', -12, 2, 40, {push: 1.1, settle: [0.08, 0.4]})
K(T('hook', 'he'), ['youngman', 'youngwoman'], 'MS', 12, 5, 42, {move: 'arc', lead: 0.2, dur: 0.7, push: 1.06})
```

| Parameter | Meaning |
|---|---|
| `at` | Real time (seconds). Use `R.<shot>` for a shot start or `T('<shot>', '<word>')` to land on a word. |
| subject | A character id · `arms:<id>` (head + hands, for gestures) · `hand:<id>` · `cart:N` · `prop:<name>` (defined in `PROPS`) · `pos:x,y,z,r` |
| size | `ECU` `CU` `MCU` `MS` `FS` `WS` `EWS` |
| az | 0 = camera on the +z side looking −z. 180 = from the other side. Keep it within ±20° inside a narrow aisle. |
| el | Camera elevation in degrees. A negative value gives a low angle. |
| fov | Vertical field of view, usually 36–48. |
| `push` | Subject scale at the end of the key (1.1 = 10% closer). This is the creep. |
| `settle` | A quick ease-out push at the cut, `[deficit, seconds]`. Shots should open on a short push. |
| `move` | How the camera travels into this key: `arc` · `pullpush` · `pan` · `dolly` · `whip` |
| `lead` / `dur` | Start the move earlier by `lead` s, and make it last `dur` s (0.6–1.0 s for ordinary moves) |
| `pan: true` | Keep the position and only re-aim |
| `ecu: true` | Intentional crop (exempt from the CROP gate) |

- **Each take is one continuous camera.** A new take means an edit.
- `KICKS: [{t, a, z}]` adds camera shake on hits. `FLASHES: [{t, a}]` adds a white flash. `WHIPS: [{t, s}]` adds a whip pan with blur.

## 7. Known gaps in the engine (from the kit's own notes and my builds)
- **No cross-dissolves yet.** Takes join with hard cuts. The reference uses 3–6 frame dissolves, which need a two-scene blend. Until that exists, keep the number of takes small and travel inside them.
- Our camera moves about 50% of the time; the reference moves 77%. Add more keys with `push` and `move` per take.
- Cutting between takes with different staging makes characters pop. Keep positions continuous across takes.
- Front walls are not solid for the camera checker unless you add them to `solids.ts`. I added a front-wall and back-wall box in `04_boys_vs_girls`.
