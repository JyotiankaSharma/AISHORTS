# 03 · Visual Style: world, characters, colour, light, captions

Everything needed to make a frame look like a Ricks Clips short. The numbers come from three places:
- the kit's measured references, now in `reference_kit/04_SHAPE_GUIDE.md` and `08_PREMIUM_LIGHT.md`
- the engine code in `animated-shorts-kit/code/src/engine`
- my own measurements of the 11 reference videos in `VIDEO IDEA/`

---

## 1. The look in one paragraph

**Flat 2D cut-out characters living inside a colourful 3D toon world.** Characters have white ball heads, tiny high-contrast faces, thin stick limbs and a costume that tells you who they are. The world is low-poly 3D with flat toon materials, painted textures and dark warm ink outlines on everything. The light is warm sun with cool shadows, rich but never burnt. The main story object is always the brightest and most detailed thing in the frame. The camera almost never stops moving (see `04_CAMERA_AND_EDIT.md`).

## 2. Reference videos: measured picture data

These are the 11 MP4s in `VIDEO IDEA/` (downloaded at 360×640, 30 fps; the originals are 1080×1920).

| Video | Length | Brightness /255 | Saturation | Hard cuts (scene > 0.3) |
|---|---|---|---|---|
| Ancient Jar | 64.9 s | 113 | 23 | 1 |
| Instinct That | 59.5 s | 115 | 15 | 6 |
| Job Nobody | 60.6 s | 130 | 28 | 0 |
| Pink Prison | 65.3 s | 132 | 25 | 1 |
| Window That | 45.1 s | 90 | 22 | 0 |
| This Shape Saved | 63.2 s | 108 | 26 | 1 |
| What the Grave | 59.6 s | 106 | 31 | 0 |
| Why Cashiers | 57.8 s | 130 | 29 | 0 |
| Perfect Railroads | 65.2 s | 115 | 30 | 1 |
| Sailors | 64.6 s | 106 | 42 | 0 |
| Brain's Secret | 39.1 s | 73 | 15 | 0 |
| **Average** | | **111** | **26** | **≈1** |

- Medium brightness: average 111/255 (about 44%), range 73–132. Night and indoor-dark stories sit at 73–106. Day stories sit at 113–132.
- The kit's own comparison (`08_PREMIUM_LIGHT.md`) found reference brightness 62/100, **shadow area 23%** of the frame, and saturation about 45%.

## 3. Colour palette

Base palette (from `ENVIRONMENTS.md`). Ink is used on all outlines and faces stay white.

| Use | Colours |
|---|---|
| Ink (all outlines) | `#241726` (warm brown-black, never pure black) |
| Faces and heads | `#fdf9f6`. Cel shade band `#ebe7ee`. The reference measures `#fcf7f4`. |
| Warm oranges and reds | `#d0532f` `#c8432a` `#b2391f` `#f2992a` `#f2b234` |
| Teals and blues | `#2f6f73` `#3f9a8c` `#3f8a86` `#2a5f9a` `#5b7fb5` `#3d4a66` |
| Creams and neutrals | `#f4ead6` `#f2e3c0` `#fbf3e0` `#e8d8b0` `#efe0c0` |
| Browns and wood | `#7a3b22` `#8a5a32` `#6b5240` `#4a2418` |

Colour rules:
1. Use a **complementary warm and cool scheme**: orange canyon against blue sky, a blue snowy night against yellow windows, teal tiles against mustard clothes.
2. Never crush the blacks. The darkest value is the ink colour.
3. Sunny areas keep their colour: brick stays red, wood stays orange, and sign text stays readable.
4. Each story picks one dominant mood colour (pink prison, blue night snow, orange canyon). That makes the video recognisable from its thumbnail.

## 4. Characters

### 4.1 Body and shape (from `04_SHAPE_GUIDE.md`, measured against head width, HW)
| Part | Rule |
|---|---|
| Head | White ball or egg. h:w 0.95–1.08. Widest just below the centre (cheeks and jaw). Often sheared or tilted 3–8°. **No nose.** |
| Head vs body | The head is about 1.15–1.25× the body width. Body height is 1.3–1.9 head heights. No neck; the head overlaps the body. |
| Torso | One sack per outfit: suit = trapezoid with firm shoulders, dress = A-line with a flared hem, overalls = broad barrel, vest = long capsule, kid = round pod. Slight lean. |
| Legs and arms | Thin dark sticks, about 5% HW, tapering to the hands and feet. Legs are about 0.8 head heights. Hands reach the hip line. |
| Hands and feet | Ball hands, about 12% HW. Feet are small wedges with a square heel and a tapered, upturned toe. |
| Hair | Helmet or bowl shapes, a sharp off-centre part notch, pointed locks. Never round scallops. |
| Hats | Oversized and tilted 5–15°. Brims have pointed upturned tips. Crowns taper. |
| Asymmetry | At most 3 asymmetric cues per character (for example head shear + hat tilt + side part). Cops and preachers stay upright. |
| Shape signature | Every character has a head family: dumpling, egg, square jaw, pear, long bean or round. Two characters next to each other in a shot must not share the same family. |

### 4.2 Face
| Feature | Rule |
|---|---|
| Eyes | The default is "lid": a tall black oval with a flat upper lid bar cutting off the top third, tilted down toward the centre. That is the deadpan look. Eyes with whites appear only for surprise and shock. Spacing is about 0.3 HW. |
| Brows | **Always drawn.** Heavy wedges, about 5–6% HW thick at the inner end, tapering to a point, about 22% HW long, sitting close to the eyes. The brow angle carries the emotion. |
| Mouth | Small (10–15% HW), off-level and asymmetric. Teeth grids and big open mouths appear only at peak emotion (rage, fake, shock, grin). |
| Gaze | Faces are never dead-front. They take a resting 3/4 turn plus a small head roll. They look at the scene partner, and look at the camera only when talking to the viewer. |

### 4.3 Line weight (it makes the "hand-inked" look)
| Line | Thin | Thick | Where it's thick |
|---|---|---|---|
| Head and body outline | 2% HW | 5% HW | **lower and right (shadow) side**, under hat brims, at the belly of curves (34 of 38 reference heads) |
| Hat brim | 1.5% | 4.5% | lower edge |
| Brows | 0.5% at the tip | 3% at the inner third | blunt start, pointed end |
| Eyelids and mouth | 0.4% | 2.4% | the belly, about 40% along |
| Clothes folds and buttons | 0.6% | 1.2% | thin, tapered |
| Limbs | almost uniform | | slight taper only |

Rule: never use a uniform "vector" line on big shapes. The outline colour is the warm ink `#241726`.

### 4.4 Expressions (16, in code `EXPR`)
| Group | Expressions |
|---|---|
| Everyday (small mouth) | neutral (deadpan, the default), happy, sad, smirk, worried, surprised, closed, wink, angry, smug, tired, proud |
| Peak only (teeth or open mouth) | rage, grin, shock, fake |

Emotion is carried by **brow angle + eye shape + a small mouth**. In the reference, the big reactions are short peaks (a face turning purple, red rage cracks, sweat drops).

### 4.5 Body actions (21, in code `ActName`)
idle · walk · tiredWalk · talk · push · pull · point · cross (arms crossed) · flex · shrug · slump · bounce · cheer · tired · wink · lookSide · think · present (show an object) · proud · eureka · wave

Extras on a person: `sweat`, `basket` (carry a basket), `hold` (both hands on a cart), `sit`, `talk` (mouth visemes), `gaze`.

### 4.6 Cast that exists in code
**13 characters are built** (`Who` type in `charparts.ts`):

| id | Look | Use it for |
|---|---|---|
| goldman | fedora, round glasses, navy suit, apron, red tie | inventor or shop owner hero |
| woman | teal cloche, orange dotted dress | mother or shopper |
| man | flat cap, overalls, big arms, mustache | worker or strongman |
| grandma | white bun, glasses, purple lace dress | old woman |
| youngman | straw boater, slick hair, mustard vest | young hero or show-off |
| youngwoman | wavy blond hair, teal dotted dress | sister or smart young woman |
| shopper | orange cloche, blue dotted dress | tired woman |
| shopper2 | grey fedora, brick-red suit, mustache | rich man or rival |
| kid | teal cap, mustard shirt, shorts (scale 0.64) | child |
| magee | tan fedora, grey hair, glasses, mustache | old inventor or scientist |
| preacher | black fedora, black suit, white collar | stern authority |
| rancher | wide tan hat, brown vest, mustache | cowboy or farmer |
| cop | navy cap and uniform, gold buttons | police, guard or official |

`reference_kit/CHARACTERS.md` lists 7 more (nurse, teacher, banker, oldman, paperboy, mechanic, baker), but **they are described only and not built in the code**. To use one, copy a LOOKS + SHAPES entry and change the hat (fedora, cloche, cap, boater), hairStyle (part, bob, bun, slick, kid, wave), outfit (suit, vest, overalls, dress, kid), colours, glasses, mustache, apron, dots and scale.

### 4.7 Characters seen in the references (to build next)
These come from the reference frames: king or emperor with a crown, guard with a helmet, chef with a toque, ship captain with a bicorne, prisoner in stripes, prison guard, engineer with a striped cap, Victorian lady, Edison-type gentleman, doctor, sheriff and tow-truck guy.
Same rules apply: white ball head, costume = identity, one shape family each.

## 5. World and sets

### 5.1 What the kit has in code
| Kit | Contents |
|---|---|
| **Grocery 1930s** (`kits/grocery/store.tsx`) | Interior x −4…4, z −14…4 (front door at z = 4). Centre aisle between shelf gondolas at x = ±1.3 from z −11.85 to −2.25. Checkout counter with cash register at (−2.4, 1.6). Can pyramids at (±2.2, −1.4). Pendant lamps, wallpaper, teal and cream checker floor, chalkboard, barrel, produce crates. A façade with awning and GROCERY sign. A **workshop corner at x = 12** (pegboard, workbench, tools). Props: shopping cart, wire baskets, coins, idea bulb, calendar ("DAY 1/2/3"), tumbleweed. |
| **Downtown 1930s** (`kits/downtown/*`) | A full block with 28 shopfronts (bakery, cinema RIALTO, bank, diner, barber…), street, sidewalks, lamp posts, hydrants, mailbox, a street clock with settable hours, **cars** (colour, door, driver, wheel spin) and **parking meters** (coin, flag, rise), table and chairs, placards. |
| Light modes | `day`, `golden` (sunset), `workshop`, `indoor`, plus a `MOOD` 0–1 that blends toward blue night. |

### 5.2 Worlds seen in the references (none are built yet)
Medieval castle and throne room · pirate ship and stormy sea · prison block and pink cell · desert canyon railroad and station · snowy night town and porch · dark stage with a spotlight (brain) · Japanese pachinko street · roller-coaster park · western street · gold mine · highway.

### 5.3 Set rules
1. Use low-poly shapes with flat toon materials and procedural painted textures (brick, tiles, wallpaper, wood, signs: `look/draw.ts`). The ink pass outlines everything.
2. **The hero object is the most detailed and brightest thing** (the bronze jar, the pink cell, the grave bell).
3. Extra text lives inside the world: newspaper headlines ("THE CLICKETY CLACK LINE!"), banners ("FIRST LINE IN GETS IT ALL!"), labels ("STORM OIL"), signs and cards. There is no floating graphic text apart from the captions.
4. Shapes have attitude: posts taper, bases flare, vehicles lean forward. Change the silhouette instead of adding parts.
5. Use depth: foreground framing (railings, doors, bars), a lit middle ground, and a hazy far background.
6. Cutaway diagrams are allowed for explanations: grave cross-section, earth layers, inside the jar, brain in a glass head.

## 6. Light

### 6.1 Basic rules (`07_BASIC_LIGHT.md`)
- One key light (the sun) from the front side, about 40° up, **in the same direction in every shot**.
- A warm key and a cool fill, so shadows read slightly blue or violet.
- Medium brightness and readable white faces. The hero object gets the most light.
- Indoors: a softer key through the windows plus practical lamps.

### 6.2 Premium light tiers (in code; choose one at render time)
| Tier | What it adds |
|---|---|
| **Lite** (default) | Sun shadows across the whole frame (bottom of the frame in shade, middle lit like a stage), darker mids, soft highlight roll-off, no milky bloom, colours that don't burn out, rich sunsets, no purple AO on faces |
| **Full** | Lite plus ball-shaped face shading that follows the sun every frame (soft chin, hat-brim shadow, warm-grey shade), brush line weight (thick at the bottom right), wedge brows, solid black glasses |

Recommendation: render both tiers for v1 and pick one. Full works best for character-heavy stories with close-ups.

### 6.3 Light fixes that mattered (summary of `08_PREMIUM_LIGHT.md`)
1. **Shadows over the whole frame.** About 23% of the frame should be in shadow; the kit started at 8%.
2. **Only real lights glow** (lamps, windows). No haze over the whole image.
3. **Faces look like balls:** white in the middle, a soft warm-grey falloff to the chin, on the side away from the sun. Never a painted-on crescent, and never purple.
4. **Sunsets are deep orange and dark violet,** never pastel pink.
5. Method: **measure → compare → fix the biggest gap → measure again.** Never ask "what's missing?"

### 6.4 Mood lighting seen in the references
| Story mood | Light |
|---|---|
| Throne or royal | warm gold candlelight, red drapes, light beams |
| Storm and sea | deep blue night, white foam, a lightning flash, the ship lantern as a warm point |
| Night snow town | blue ambient, warm yellow windows, snow particles |
| Brain or spooky | a single hanging bulb spotlight on dark, concentric floor rings |
| Desert | hot orange rock against a deep blue sky, long shadows |
| Prison | cool grey-teal base, then a pink cell that glows |

## 7. Captions (measured, already in `render/Video.tsx`)

| Property | Value |
|---|---|
| Words on screen | 1–3 (mostly 1–2), hard swap with no animation |
| Case | lowercase in the kit (the reference uses sentence case; both read fine) |
| Font | Archivo Black (Impact as fallback) |
| Size | 74 px at 1080 width (about 3% of frame height) |
| Colour | white, 11 px black stroke, a small drop shadow |
| Position | centred horizontally, **70% down the frame** |
| Breaks | after punctuation or a pause > 0.25 s, at most 3 words |
| Hold | 0.6 s after the last word, or until the next caption |

Keep faces and the hero object above the caption line, which means framing the action in the top 65% of the frame.

## 8. Effects vocabulary (seen in the references)
Motion blur on fast moves · a white flash on impacts (3–4 frames) · camera kick on hits · dust and debris bursts · sweat drops · red rage cracks · speed lines · glow on magical or important objects · snow and rain particles · smoke columns · cross-section cutaways.
In the engine: `KICKS` (shake), `FLASHES` (white flash), `WHIPS` (whip pan with blur), the `dust` option on carts, `sweat` on people.
