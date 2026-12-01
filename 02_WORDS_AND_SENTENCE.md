# 02 · Words and Sentences (how Ricks Clips scripts are built, word by word)

Use this together with `01_SCRIPT_WORKFLOW.md`. File 01 gives the structure (beats, hook, loop). This file gives the **sentence shapes, the words, the tone and the emotion**.

Data: all 23 story scripts (39–67 s, 5.4M–35.9M views) in `transcript/dataset_youtube-scraper_2026-12-01_02-01-17-493.json`. That's 329 sentences and 4,853 words. Every script was read in full, and the counts come from `tools/analyze_words.py`. Quotes are short examples taken from those scripts and are for study only; never reuse them as-is.

---

## 1. Sentence length: they are NOT the same size

| Words per sentence | Sentences | Share |
|---|---|---|
| 1–4 (punch) | 24 | 7% |
| 5–9 (short) | 76 | 23% |
| 10–14 (medium) | 70 | 21% |
| 15–19 (long) | 72 | 22% |
| 20–29 (run-on) | 71 | 22% |
| 30+ (big run-on) | 16 | 5% |

- The average is 15 words, but the standard deviation is **7.8 words**, so length changes all the time. Every size class is used.
- A typical 60 s script has about 1 punch, 3 short, 3 medium, 3 long, 3 run-ons and 1 big run-on.
- **Rhythm rule:** never put three sentences of the same size class in a row. After one or two long sentences, drop a short or punch line (this happens 20 times in the data).
- **Long sentences carry action and short sentences carry reaction.** A run-on stacks several actions with "and" or commas. A punch line lands the turn.

> Long, then punch: *"…the scientist asks the skinniest guard there to arm wrestle him, and the guard slams his hand down in 2 seconds. Wait, what?"*

### Where each size goes
| Size | Use it for |
|---|---|
| 1–4 words | Reactions, turns and callbacks: "Then another." · "Then nobody moved." · "That's insane." · "Completely insane." · "Not really." · "See?" |
| 5–9 words | Hook halves, setups, single facts: "Gambling is illegal in Japan." · "Yet the crashes double." · "His gaps start shrinking." |
| 10–19 words | Normal story lines: one actor, one action, one detail |
| 20–30+ words | Chain action and escalation: three or four verbs joined by "and" or commas, often ending on a twist tag |

## 2. Sentence shapes (templates with real examples)

| # | Shape | Template | Example from data |
|---|---|---|---|
| 1 | **Strange-action hook** | He/They + past verb + odd object + specific detail | "He drilled 82 holes into the wood…" |
| 2 | **Paradox pair** | Short fact. "Yet," + contradiction. | "Gambling is illegal in Japan. Yet, there's a gambling hall on almost every street." |
| 3 | **"If you" claim** | If you + ordinary act, + absurd result. | "If you plant a tree beside an empty road, cars will steer right into it." |
| 4 | **Time-fronted line** | Time phrase, + present-tense action. | "The next morning, the town lines up at the rival's perfect circle…" |
| 5 | **Action chain** | Subject + verb, verb, and verb + twist tag. | "He blows his entire severance check on a huge stack, spreads them across his apartment floor, and stares until something jumps out." |
| 6 | **List of three with a twist tag** | A, B, and C, + tag that undercuts it. | "…a boat, a mansion, and a whole new set of friends, at least in his head." |
| 7 | **Counter line** | But / Yet / Instead + short clause. | "But he doesn't even look up." · "Instead, you can pick cookies…" |
| 8 | **Consequence line** | So, + result. | "So, they call the police." · "So, he waits." |
| 9 | **Accelerating triple** | X. Then Y. Then Z at once. | "Then, one night, a ball dropped. Then another. Then all eight at once." |
| 10 | **Ladder line** | At/By [time], state. At/By [time], worse state. | "At 15 minutes, he's sitting quietly. At 20, he's pacing." |
| 11 | **Self Q&A** | Short question. Short answer. | "Does he know what he's doing? Not really." · "So, what does he do? He calls the lottery." |
| 12 | **Absurd comparison joke** | He'd / That [thing] + loses to something silly + topper. | "Pal, that horse lost a race to the milk cart and it was pulling the milk cart." |
| 13 | **Reveal line** | You see, + plain mechanism. / Well, it's called + term. | "Well, it's called target fixation." · "You see, it's called salting." |
| 14 | **Everyday analogy** | Think about / Ever + daily moment? + what happens. | "Ever blown on a bowl of soup? The broth ripples, but the oily spots stay perfectly smooth…" |
| 15 | **Callback punch** | Repeat a word from earlier, flipped. | "…by the time it spells out nine nobody's laughing anymore." |
| 16 | **Inner-voice line** (no "he said") | A character's thought dropped straight into the narration | "Barbie's going to love it in here." · "One drop gets in there and we're all dead." |

## 3. Openings: the first words of every sentence

The most common sentence starters across 329 sentences: **So** (37), **He** (28), **The** (28), **But** (25), **You** (23), **And** (18), **Then** (16), **His** (8), **A** (8), **If** (7), **They** (6), **Well** (5), **Yet** (4), **Now** (3), **Imagine** (3), **Wait** (3).

- Start about 1 in 3 sentences with a connector (So / But / And / Then / Yet / Well / Now). That is what makes it sound like spoken storytelling.
- Use a comma after the connector when the voice should pause: "So, he waits." · "But, it's too late."
- **First word of the whole script:** He (9), If (4), A (3), They (2), It's, Gambling, The, When, Look (1 each).

## 4. Hooks: the word level

| Hook style | Count | Word pattern | Examples |
|---|---|---|---|
| Strange action | 14 | `He/They/A [person] + vivid past verb + concrete object + number/stake` | sawed gaps · poured cooking oil · buried a man alive · bent the loop · painted the jail cell pink · loaded the shotgun with gold · bet his life savings |
| If you | 4 | `If you + everyday verb, + you'd / cars will / there's a way…` | fall asleep holding two steel balls · plant a tree · got hit by a cannonball · ever fake a number |
| Paradox | 3 | `[Rule]. Yet/But + [visible contradiction].` | illegal… yet on every street · impossible to get fired… but something way worse · one rule, never draw first |
| Direct challenge | 2 | `Look at… / When humans… + shocking claim` | Look at these two scratch cards · billions of people will die and nobody will even notice |

**Hook verbs used:** put, sawed, poured, buried, bent, painted, scanned, snuck, drilled, loaded, sold, dropped, bet, slammed. All of them are physical, past tense and one or two syllables.
**Hook add-ons that raise the stakes:** "and told the emperor if this ever falls out, run" · "and it cost him everything" · "and not just any pink" · "so close behind them he could hear the pirates laughing".

## 5. Questions (19 in 329 sentences, about 1 per script)

Questions are used as **quick self-questions that are answered at once**, or as a mocking line from a character. They are never a lecture.

| Type | Examples |
|---|---|
| Disbelief beat | "Wait, what?" · "Wait, practiced?" · "Wait, what's a mirror going to do?" |
| Narrator self Q&A | "But how?" · "How is that possible?" · "So how does this keep happening?" · "So, what does he do?" · "Does he know what he's doing?" |
| Mocking character | "We're about to get boarded, and you're making soup?" · "are we fighting them or grating cheese?" · "So, we're shooting gold into a gold mine?" |
| Analogy opener | "Ever blown on a bowl of soup?" |
| Joke aside | "…nobody notices because who measures their couch?" · "Why waste a cannonball when the storm will do it for free?" |
| Final question (only once in the data) | "So be honest, would you still step inside?" |

## 6. Dialogue

- Use 0–3 quoted lines per script, each **2–12 words**.
- **Speech tags:** "goes" (8) is the most common, then says (5), laughs (3), asks (3), swore (2), nods (2), shrugs, yells, screams, swears. "Goes" is the signature: *"His captain grabs him by the collar and goes, '…'"*.
- **Kinds of line:**
  - **Sarcastic doubter:** "Hey, it's the toy guy. Did your frogs get hungry again?" · "Hey mirror man, maybe try wiping it."
  - **Deadpan hero:** "Steer into the storm." · "Trust the oil." · "After you."
  - **Fake politeness (bait):** "Wow, congratulations! Just wait right here."
  - **Pass-the-blame crowd:** "You go check. No, you go check."
  - **Dry official:** "Sir, that's impossible." · "Sir, this is your fifth neck injury this year."
  - **Comic excuse:** "Yeah, I've got a really weak neck."
- Many lines appear **without a tag**, as inner voice: "Barbie's going to love it in here."

## 7. Vocabulary level

| Measure | Value | Rule |
|---|---|---|
| Average word length | 4.14 letters | keep words short |
| Words of 6 letters or fewer | 87% | |
| One-syllable words | 75% | prefer the one-syllable word |
| Words of 3+ syllables | 5% | only for the strange thing itself or the term being revealed |
| Contractions | 51 like can't / doesn't / you're / he'd, plus 79 words ending in 's (it's, he's, that's, and possessives) | always contract: "he's", never "he is" |
| Technical words per script | 0–2, each explained in the same sentence | "langrage, which is a fancy word for literal garbage" · "a strange halfway state called hypnagogia" |

**Word swaps (formal → their style):**

| Don't write | Write |
|---|---|
| a person, an individual, a man | a guy, his buddy, pal, some kid |
| money, dollars | bucks, cash, a nice fat check |
| however | But |
| therefore, as a result | So |
| subsequently, after that | Then / The next morning / Eventually |
| he said | he goes |
| extremely, very | way, so, dead (dead straight), right (right into it) |
| very large / very small | giant, huge, biggest / tiny, little |
| approximately | about, almost |
| he became angry | his face goes purple |
| the explanation is | You see, / Well, it's called… / That's because… |
| it is surprising that | here's the weird part |
| everybody laughed | the whole room is laughing at him |

## 8. Full word lists by job

### 8.1 Connectors and turns (the skeleton)
- **Consequence:** So (57 incl. "so close"), So, (comma pause), That's when, That's because, Which means
- **Contrast:** but (45), until (11), still (9), instead (5), yet (4), except (2), even when, no matter
- **Sequence:** then (24), the next morning (6), finally (5), the second (4), later (4), eventually (3), one night (3), by the end (3), within a year (2), by the time (2), that night, weeks later, at first, meanwhile
- **Spoken fillers:** You see, (19), Well, (5), Now, here's the weird part, Okay, so, Wait, Of course, Sure enough, Apparently

### 8.2 Intensifiers and size words (210 uses in 4,853 words, about 1 in 23)
just (33) · right (19, as in "right into it", "right over the hill") · way (16, as in "way worse", "way too fast", "way more") · whole (12) · even (11) · little (9) · still (9) · single (8, as in "every single thing", "not a single one") · really (5) · straight (5) · giant (5) · biggest (4) · tiny (4) · exactly (3) · perfectly (2) · actually (2) · entire (2) · completely (2) · huge · totally · dead (as in "dead straight")

### 8.3 Absolute words that make stakes big
every · every single · nobody (12) · never (12) · ever (12) · everyone (7) · anyone (7) · nothing (9) · whole (the whole street, the whole court, the whole fort) · all eight at once · not a single one · half the town · billions

### 8.4 Casual people words
guy (26, the most common noun in the whole data set) · buddy (5) · man (6) · pal · kid · the regulars · the rich guy · the quiet guy · the tow truck guy · the toy guy · mirror man

### 8.5 Physical action verbs (show, don't tell)
fired (6) · grab/grabs (8) · dropped (4) · slams/slammed (4) · crash/crashes (5) · buried (3) · bolt (3) · slides (3) · smash/smashes (4) · drags · bent · beats · cranks · snap · yank · chops · plow · kicks · burst · tore · shoveled · punched · spat · clangs · curls · tosses · rips off · swirls · sneaks · stares · lock onto

### 8.6 Emotion words (few, about 35 in total; emotion is shown by action, not named)
laughing/laughs (9) · weird (3) · strange (2) · worst (2) · suspicious (2) · thrilled (2, used sarcastically) · insane (2) · happier (2) · scared · terrified · frightened · furious · terrifying · miserable · losing his mind · feels bad · smiling · smiles · love

**Emotion as action (the preferred way):** "his face goes purple" · "laughed him all the way back up the hill" · "elbow-deep in the trash can" · "he's trying to rip the bench out of the floor" · "climbs out furious, grabs an axe" · "the dad camps out on the couch with a baseball bat"

### 8.7 Reveal markers (where the explanation begins)
You see, (19) · it's called / called (6) · which is (3) · That's because · in real life · technically · apparently · which means · Well, nobody can explain it · Because the machine never moved anyone

### 8.8 Similes (one or two per script, always a concrete object)
like a soda can · like a twig · like a lighthouse · like a snake · like a giant lantern · like a firecracker · like a human umbrella · like that elevator · like the worst nap ever · like he's on vacation · like a normal person · like it's been his all along · like they want to get out

### 8.9 Idioms and spoken phrases
sure enough · of course · story of my life · at least in his head · out of nowhere · by a nose · clean them out · skip town · bolt for bolt · dead straight · elbow-deep · a nice fat check · way worse · any sane person · like a normal person · pretty sure · couldn't be happier · for free · not to be outdone · every which way · so far behind it's practically in the parking lot

### 8.10 Numbers (they appear in 19 of 23 scripts)
Use exact, odd-looking numbers: 39 feet · 82 holes · 1 inch · one pint into a gallon · 15 minutes · 300 lb · 2 seconds · 10,000 soldiers · 50 yards · 5 bucks · 90% · $2 million · 19 floors · horse nine · 3:00 a.m. · 2:00 in the morning.
Write the numbers as the voice should say them. Captions show the digits.

## 9. Tone

| Tone | How it sounds | Where |
|---|---|---|
| **Friend telling a story** (base tone, 23/23) | casual, contractions, "guy", "You see," | everywhere |
| **Deadpan** | flat statements of crazy facts: "Then nobody moved." · "He picks them carefully." | turns and punches |
| **Sarcasm** | doubters mock the hero, and the narrator is mildly ironic ("The guards are thrilled.") | doubt beat |
| **Hyperbole humour** | silly topper exaggerations: "lost a race to the milk cart and it was pulling the milk cart" | in the middle, to relieve tension |
| **Dark irony** | calm narration of a grim twist (Grave bell, Teleportation, Cashier) | ending |
| **Never** | preachy, formal, scared, hype ("INSANE!!"), sad-violin | — |

The narrator **never judges**. He reports and lets the twist do the judging.

## 10. Emotion arc (what the viewer feels)

| Script | Arc |
|---|---|
| Ancient Jar | mockery → loneliness → dread → vindication + awe |
| Perfect Railroads | mockery → losing → creeping unease → disaster (the rival is punished) |
| Job in Japan | curiosity → "paradise" → isolation → dread (open, unfair, relatable) |
| Storm Oil | panic → suspense → clever relief → revenge on the pirates |
| Grave Bell | suspense → comic crowd → dark twist (the wife wins) |
| Roller Coaster | pressure → sabotage → suspense → justice |
| Pink Prison | jokey → wonder → creeping horror (cut ending) |
| Cashier Lottery | greed → fantasy → bait → caught (karma) |
| Burglar | creepy mystery → frustration → clever-villain reveal |
| Cart Army | mockery → secrecy → siege tension → triumph |
| Teleportation | wonder → glitch → existential horror → question to the viewer |
| Mirror Horse Race | mockery → patience → triumph (the laughers go silent) |
| Dashcam | greed → routine → caught (karma) |

**The 5 emotional payoffs that work:**
1. **The laughers are proven wrong:** Jar, Railroads, Cart army, Mirror race, Roller coaster
2. **The cheater is caught (karma):** Cashier, Dashcam
3. **The clever villain wins:** Burglar, Grave bell, Mine salting, Spear vs shield
4. **Unsettling truth:** Teleportation, Job in Japan, Pink prison, Time test
5. **"Your brain does this too":** Tree crash, Second draw, Random numbers, Idea zone

Pick one payoff before writing, and make every sentence push toward it.

## 11. CTA (call to action)

- **Zero explicit CTA in all 23 scripts.** Counts: subscribe 0, comment 0, like 0, share 0, "part 2" 0, link 0. The JSON shows no hashtags either.
- **One soft engagement question** appears in 1 of 23 scripts: Teleportation ends with "So be honest, would you still step inside?" It got 2,502 comments, against a median of about 700 for the others.
- The most-commented video (Job in Japan, 11,746 comments) has **no question at all**. It got comments because the topic is relatable and feels unfair.
- **Rule for us:**
  - No subscribe, like or "follow for more" lines in the narration. The loop ending is the CTA, because it makes people rewatch.
  - Use a closing "would you…?" question only on what-if or moral-dilemma topics, and at most once in every 5 videos.
  - Put any channel CTA in the pinned comment or description, never in the voice.

## 12. Titles: word choice

- Length: 4–8 words, median 6. Title Case, no emoji. The question mark appears once (the "What If" title).
- **First words:** The (9) · Why (6) · How (3) · What (2) · An / He / Levels / Your / This (1 each)
- **Power words:** Secret · Really · Always · Keep · Only · Nobody · Perfect · Insane · Saved · Breaks · Warned · Rigged · Stopped · Entire · Unstoppable · Unbreakable
- **Pattern words:** That / Who (relative clause hiding the reason), Can't / Don't (negation of the obvious)
- **Full list (23):** The Ancient Jar That Warned an Empire · Why Perfect Railroads Don't Work · The Job Nobody Wants in Japan · Why Sailors Carried Storm Oil · Your Brain's Secret Idea Zone · The Window That Breaks Japan's Gambling Law · What the Grave Bell Really Meant · This Shape Saved Roller Coasters · The Instinct That Makes You Crash · The Pink Prison Cell Experiment · Why Cashiers Keep Winning The Lottery · The Burglar Who Only Moved Furniture · How One Cart Stopped an Entire Army · Levels of Pirate Cannonballs · Why the Second Draw Always Wins · Why Humans Can't Pick Random Numbers · An Unstoppable Spear vs an Unbreakable Shield · How Mine Salting Worked · What If Humans Invented Teleportation? · He Could Spot Winning Tickets Just by Looking · The Scientist's Insane Time Test · How a Mirror Rigged a Horse Race · Why Drivers Started Filming The Road

## 13. Sentence-by-sentence checklist

For every sentence you write, check these:
- [ ] Can it be drawn as one shot?
- [ ] Is it a different size class from the two sentences before it?
- [ ] Is it present tense? (Only the hook is past tense.)
- [ ] Is there a physical verb rather than "is / has / feels"?
- [ ] Is any number exact?
- [ ] Is the formal word swapped for the spoken one (§7)?
- [ ] Is emotion shown by an action rather than named?
- [ ] Does a connector (So / But / Then / Yet / Well) start it, about 1 in 3 times?
- [ ] Is the line no longer than 30 words?

For the whole script:
- [ ] 1–2 punch lines (1–4 words) and 1–2 run-ons (25+ words)
- [ ] One "You see," (or "Well, it's called…")
- [ ] One simile with a concrete object
- [ ] 0–2 self-questions answered at once
- [ ] 0–3 dialogue lines, using "goes" at least once if there is dialogue
- [ ] No CTA in the voice
- [ ] The emotional payoff (§10) is chosen and reached
