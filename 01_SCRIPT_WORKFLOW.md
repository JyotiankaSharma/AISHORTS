# 01 · Script Workflow (story shorts, Ricks Clips style)

Use this file every time a script is written. Follow it step by step. The goal is a **new story every time with the same style**.

Source of every number below: `transcript/dataset_youtube-scraper_2026-12-01_02-01-17-493.json`, which has 32 Ricks Clips shorts. The 23 story shorts (39–67 s) got **5.4M–35.9M views each** in about six weeks, on a channel with 222K subscribers. The 9 short comedy clips (8–15 s) are a different format and are ignored here. To recompute the numbers, run `python3 tools/analyze_scripts.py <json> tools/script_stats.json`.

---

## 1. The numbers (23 story scripts)

| Metric | Min | Median | Max | Rule for us |
|---|---|---|---|---|
| Duration | 39 s | 61 s | 67 s | 20 s (test) or 45–65 s |
| Words | 143 | 220 | 246 | see table §2 |
| Speaking speed | 3.28 | **3.67 words/s** | 4.10 | write for 3.6 words/s |
| Sentences | 9 | 14 | 21 | 1 sentence ≈ 1 picture |
| Average sentence length | 10.7 | 15.4 words | 24.2 | 8–18 words, mix short and long |
| Longest sentence | 17 | 29 words | 40 | max 30 words |
| Hook (first sentence) | 5 | 15 words | 32 | 6–20 words |
| Specific numbers | 1 | 4 | 14 | at least 2 |
| "But / Yet / Until / Instead" | in 22 of 23 scripts | median 3 | | 2–4 turns |
| "So / Then / Now" opening a sentence | in 22 of 23 scripts | median 2 | | 2–4 |
| Physical action verbs (slams, grabs, drops, snaps…) | in 18 of 23 | | | at least 2 |
| "You see," | in 17 of 23 | usually once | | once (see §6) |
| Present-tense markers vs past | 115 vs 57 | | | tell the story in present tense |

Most common sentence starters, in order: **So** (37), **He** (28), **The** (28), **But** (25), **You** (23), **And** (18), **Then** (16).
Most common first word of the whole script: **He** (9 of 23), **If** (4), **A** (3), **They** (2).

## 2. Duration → word count

Narration should end at about 97% of the video length. Leave 0.3–0.6 s of picture at the end for the loop cut.

| Video length | Words at 3.6 /s | Sentences | Beats (§5) |
|---|---|---|---|
| 20 s | 65–72 | 5–7 | compact 6-beat |
| 30 s | 100–108 | 7–9 | compact 6-beat |
| 45 s | 155–165 | 10–12 | full 8-beat |
| 60 s | 210–220 | 13–15 | full 8-beat |
| 65 s | 228–238 | 14–16 | full 8-beat |

**Voice calibration:** TTS voices do not all speak at 3.6 words/s. Generate one test paragraph, measure `words ÷ seconds`, and use `target words = seconds × measured speed × 0.97`. Never speed the audio up afterwards; cut words instead.

## 3. Choosing the topic

Every hit is **one object or one action that looks stupid, with a real physical, psychological or legal reason behind it.**

Topic families that worked (views):
- **Old invention or engineering trick:** Ancient Jar 35.9M, Perfect Railroads 32.5M, Storm Oil 17.2M, Roller-coaster loop 14.2M, 82-hole cart 10.3M
- **A country's strange rule or loophole:** Job Nobody Wants in Japan 19.3M (11,746 comments, the most of any video), Japan gambling window 16.5M
- **Brain and psychology:** Idea Zone 16.9M, Tree crash 12.8M, Second draw 10.1M, Random numbers 9.7M, Time test 6.9M
- **Scams, cons and clever crime:** Cashier lottery 11.6M, Furniture burglar 11.1M, Mine salting 7.5M, Mirror horse race 5.8M, Dashcam 5.4M
- **Old fear or custom:** Grave bell 14.2M, Pink prison cell 11.9M

The topic must pass all of these:
1. It can be said in one sentence: *"X did a weird thing, and it was secretly genius (or secretly evil)."*
2. The weird action can be **drawn** in a single frame (a bell on a grave, oil poured into the sea).
3. The reason is a cause and effect you can **show**, not just say.
4. There is someone who doubts it or laughs at it, or the story can honestly include one.
5. It is true, or clearly framed as "what if". Write down the source before writing the script.
6. It is not already a Ricks Clips video (check the JSON titles) and not a near copy of one.
7. It does not put down a group of people. Jokes land on the arrogant character, never on a whole gender, race or nation.

## 4. Title

3–7 words, Title Case, no emoji, no year. It names the strange thing and hides the reason.

| Pattern | Examples from the data | Share |
|---|---|---|
| **Why ___** | Why Perfect Railroads Don't Work · Why Sailors Carried Storm Oil · Why Cashiers Keep Winning The Lottery | 6/23 |
| **The ___ That / Who ___** | The Ancient Jar That Warned an Empire · The Burglar Who Only Moved Furniture · The Instinct That Makes You Crash · The Job Nobody Wants in Japan | 5/23 |
| **How ___** | How One Cart Stopped an Entire Army · How a Mirror Rigged a Horse Race · How Mine Salting Worked | 3/23 |
| Other (What / A vs B / What If / He Could…) | What the Grave Bell Really Meant · An Unstoppable Spear vs an Unbreakable Shield | 9/23 |

**The title asks the question, and the hook shows the strange action.** They must not say the same thing.

## 5. Structure (beat map)

### Full 8-beat (45–65 s)
| # | Beat | % of script | 60 s ≈ | What happens | Example (Perfect Railroads) |
|---|---|---|---|---|---|
| 1 | **Hook** | 0–5% | 0–3 s | The strange action, no reason given | "He sawed gaps into a railroad every 39 feet." |
| 2 | **Setting** ("You see,") | 5–15% | 3–9 s | Who, where, what is at stake | "two companies are racing to build a railroad along a canyon…" |
| 3 | **Doubt** | 15–30% | 9–18 s | Boss, king or crowd mocks the hero, with one sarcastic line | "his face goes purple. You're wrecking my railroad." |
| 4 | **Rival wins first** | 30–45% | 18–27 s | The "normal" way looks better. The hero is losing. | "The other company… finishes first… everyone switches." |
| 5 | **Time ladder** | 45–65% | 27–39 s | 2–3 time steps, each with a sharper detail | "In May, a coin. By July, barely a sheet of paper." |
| 6 | **Snap** | 65–80% | 39–48 s | The doubters' world breaks in one physical moment | "the perfect railroad kicks sideways like a snake" |
| 7 | **Explanation** ("You see," / "So,") | 70–90% | 42–54 s | The real mechanism in plain words, with one everyday comparison | pendulum → rod → jaw → ball |
| 8 | **Payoff and loop** | 90–100% | 54–60 s | The final image or fact. The last line flows back into the hook. | "…right as a train rolls onto it." |

Beats 6 and 7 can swap: either the snap comes first and is explained after (Jar, Railroads), or the explanation comes first and the snap is the final punch (Sailors, Cart army).

### Compact 6-beat (20–30 s)
| # | Beat | 20 s timing | Words |
|---|---|---|---|
| 1 | Hook | 0–2.5 s | 8–10 |
| 2 | Setup or challenge | 2.5–4.5 s | 6–8 |
| 3 | "You see," fact | 4.5–9.5 s | 15–18 |
| 4 | Turn (the result or the twist) | 9.5–12.5 s | 8–10 |
| 5 | Reaction line (one-word or two-word dialogue) | 12.5–13.5 s | 2–4 |
| 6 | Snap and loop line | 13.5–19.5 s | 18–22 |

### Two voices of narration
- **Type A, "He / They" story** (18 of 23): third person, present tense, one hero. This is the default.
- **Type B, "You" story** (5 of 23: Job in Japan, Second Draw, Teleportation, Idea Zone, Time Test): the viewer is the hero ("Imagine your boss walks you past your desk…"). These use "you" 7–21 times. Use Type B for psychology, law and "what if" topics. It got the most comments (11,746 on Job in Japan).

## 6. Hook

### Hook types, by how often they appear
1. **Strange action, past tense, no context** (14/23). *"He poured cooking oil into the sea, with a pirate ship so close behind them he could hear the pirates laughing."* *"They painted the jail cell pink, and not just any pink."*
   Template: `He/They [did odd physical thing] [to/with specific object] [optional: + a stake or number].`
2. **"If you ___, ___"** (4/23). *"If you plant a tree beside an empty road, cars will steer right into it."*
   Template: `If you [ordinary action], [absurd consequence].`
3. **Paradox** (3/23). *"Gambling is illegal in Japan. Yet, there's a gambling hall on almost every street."* *"It's impossible to get fired in Japan, but companies found something way worse."*
   Template: `[Rule/fact]. Yet/But [contradiction you can see].`
4. **Direct challenge** (2/23). *"Look at these two scratch cards. One's a winner, and one's garbage."* *"When humans invent teleportation, billions of people will die and nobody will even notice."*

### Hook rules
- The first word is the subject: He, They, A [person], If, or the paradox noun. Never "So", "Did you know", "In this video", "Once upon a time", a year or a name.
- Put a specific number or object in it: 39 feet, 82 holes, 1 inch, one pint, a bell on a finger.
- Show the action and hide the reason. The viewer must think "why would anyone do that?"
- Cap it at 20 words. A second sentence can add the stake ("and it cost him everything").
- Use past tense for the hook only ("He sawed…"). Switch to present tense from beat 2 ("His boss sees…").

## 7. Retention devices (use at least 5)

| Device | How | Found in |
|---|---|---|
| **The main open loop** | The hook asks "why?", and the answer comes at 64–90% of the script | 17/23 (where "You see" comes late or the explanation is held back) |
| **"You see," pivot** | Used once: early (4–14%) to give context, OR late (64–90%) to reveal the mechanism | 17/23 |
| **Doubter / laughter** | Someone mocks the hero, with one sarcastic quoted line | 8/23 explicit, plus bosses and captains in most of the rest |
| **The rival is winning** | The normal way is ahead until the snap | Railroads, Roller coaster, Horse race, Gun duel |
| **Time ladder** | "Weeks later… One night… The next morning" or "In May… By July…" | 11/23 |
| **Turn every 3–4 sentences** | Start a sentence with But / Yet / Until / Instead | 22/23, median 3 |
| **Escalation words** | Then / Now / So at the start of a sentence, plus "Then another. Then all eight at once." | 22/23 |
| **Rule of three with acceleration** | "a ball dropped. Then another. Then all eight at once." | Jar, Grave ("fast, then slow, then once every few minutes") |
| **Mini open loops** | "something weird happens", "nobody will tell you where he went", "and he won't close a single one" | 5/23 explicit |
| **Concrete numbers** | Distances, counts, money, time | 19/23 |
| **Physical verbs** | slams, grabs, drops, snaps, drags, yanks | 18/23 |

**The cliffhanger rule:** every 8–10 seconds, the viewer should have a new unanswered question. Example: Why the gaps? Will he lose the contract? Why are the gaps shrinking? What happens on the hottest day?

## 8. Ending and loop

- The last 1–2 sentences are a **picture**, not a moral. *"…drops straight onto the pirates' ship."* Never "And that's why you should always…".
- **Loop cut (4/23):** the narration is cut off before its obvious last word, and the video restarts. *"…it does the exact [opposite]"*, *"And that's how the dashcam was [invented]"*. Viewers rewatch to catch it.
- **Loop line (our rule):** write the final words so they read straight into the first words of the hook or into the title. Example: *"…and that's exactly why"* → *"Boys are better than girls," he told his sister.*
- The irony lands on the end: the doubters lose, the arrogant one is humbled, or the "evil" reveal flips what you thought (Grave bell: his wife lets it ring, because the debts die with him).

## 9. Language rules

- **Words:** short and everyday. Explain any technical word in the same sentence ("hypnagogia, the weird half-asleep zone"). Use at most one technical word per script.
- **Tense:** hook in past tense, everything after it in present tense.
- **Sentence length:** mix 4-word punches ("Then another.") with 20–29-word run-ons that hold several actions. Average about 15 words.
- **Dialogue:** 0–3 quoted lines, each under 12 words, sarcastic or deadpan: *"Hey, it's the toy guy. Did your frogs get hungry again?"*, *"We're about to get boarded, and you're making soup?"*
- **Voice:** a casual friend telling a story. Spoken fillers that are allowed: "You see," "So," "Well," "Okay, so," "just", "way worse", "like he's on vacation".
- **Comparisons:** one per script, concrete, inside the explanation ("kicks sideways like a snake", "sticks out like a lighthouse").
- **Questions:** 19 questions in 329 sentences, about one per script. Use them as quick self-questions that are answered at once ("Wait, what?", "But how?", "Does he know what he's doing? Not really."). Never use "Did you know". See `02_WORDS_AND_SENTENCE.md` §5.
- **Every sentence must be drawable.** If you cannot picture the shot, rewrite the sentence.
- **Banned:** "Did you know", "In this video", "Let's dive in", "Subscribe", "Fun fact", a year or date in the first 10 seconds, lists of facts, a moral at the end, put-downs of real groups.

## 10. Variation matrix (same style, different script)

Before writing, pick one item from each row. Don't repeat the previous script's combination.

| Element | Options |
|---|---|
| Hook type | strange action · If you · paradox · direct challenge |
| Narrator | Type A "He/They" · Type B "You" |
| Era and place | ancient empire · pirate age · wild west · 1800s rail and industry · 1930s town · modern office · modern Japan or another country · near-future |
| Hero | young engineer · inventor · cook · clerk · prisoner · scientist · con man · old woman · kid |
| Doubter | king · boss · captain · crowd · rival company · sibling · judge |
| Twist direction | the "stupid" one was genius · the "innocent" one was evil · the winner loses · the science is the opposite of instinct |
| Ending | cut before the last word · line that loops into the hook · final image punch |
| Time device | time ladder · countdown · single night · none (real-time chase) |

## 11. Step-by-step writing process

1. **Topic:** pick 3 candidates (§3), check them against the 7 rules, and pick one. Save 1–2 sources.
2. **Length:** choose a duration and get the word budget from §2, using your measured TTS speed.
3. **Matrix:** choose one value per row in §10.
4. **Title:** write 3 options (§4) and keep the one that hides the reason best.
5. **Beat sheet:** fill the beat table (§5) with one line per beat before writing any prose.
6. **Draft:** write the narration. One sentence ≈ one picture ≈ 2–4 s.
7. **Retention pass:** mark the devices from §7. You need at least 5. Make sure a new question opens every 8–10 s.
8. **Loop pass:** rewrite the last line so it flows into the hook (§8).
9. **Read it aloud with a timer.** Cut words until it fits. Do not speed up the voice.
10. **QA checklist (§12)**, then deliver in the output format (§13).

## 12. QA checklist (all must be yes)

- [ ] Word count is within ±5% of the §2 budget.
- [ ] The hook is ≤ 20 words, starts with a subject, has a number or concrete object, and gives no reason.
- [ ] The title and hook don't repeat each other.
- [ ] "You see," appears exactly once, either early (context) or late (mechanism).
- [ ] The main answer comes after 64% of the script.
- [ ] There are 2–4 turn words (But / Yet / Until / Instead).
- [ ] There are 2 or more specific numbers and 2 or more physical verbs.
- [ ] Everything after the hook is in present tense.
- [ ] There are 0–3 dialogue lines, each under 12 words.
- [ ] No sentence is over 30 words, and every sentence can be drawn.
- [ ] The ending is a picture or punch, and the last line loops into the hook.
- [ ] The fact is sourced, and nothing mocks a real group.
- [ ] It is not a copy of any title in the dataset.

## 13. Output format (hand this to the animation step)

```json
{
  "title": "Why Perfect Railroads Don't Work",
  "duration_s": 60,
  "voice_wps": 3.6,
  "word_count": 214,
  "hook_type": "strange action",
  "narrator": "A",
  "sources": ["https://..."],
  "beats": [
    {"beat": "hook", "text": "He sawed gaps into a railroad every 39 feet.", "visual": "MCU worker sawing a rail, canyon behind", "camera": "push-in", "sfx": "saw"},
    {"beat": "setting", "text": "You see, two companies are racing...", "visual": "fly over canyon to two crews", "camera": "fly-through", "sfx": "wind"}
  ],
  "dialogue": ["You're wrecking my railroad."],
  "loop_line": "...right as a train rolls onto it.",
  "qa": {"words_ok": true, "hook_ok": true, "loop_ok": true}
}
```

## 14. Worked example: our 20 s test (compact 6-beat)

| Beat | Text | Device |
|---|---|---|
| Hook | "Boys are better than girls," he told his sister. | Hook type 4 (direct claim). Opens the loop "is he right?" |
| Setup | So she handed him one list. | "So" escalation |
| Fact | You see, scientists counted every Darwin Award, the prize for the dumbest stunt that takes you out. | Early "You see," and the source (BMJ 2014: 88.7% of winners were male) |
| Turn | He reads it, and boys win. 89%. | Specific number. The irony is set up. |
| Reaction | "See? Better!" | Dialogue under 12 words |
| Snap and loop | Then he races a shopping cart down the aisle to celebrate, straight into the cans. And that's exactly why… | Physical verb, picture ending, line that loops into the hook |

That's 66 words, with 19.5 s of voice at 3.4 words/s.
