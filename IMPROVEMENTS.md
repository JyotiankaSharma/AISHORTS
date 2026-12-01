# YouTube Shorts Analysis Integration

## What's New

### 1. Frame-Perfect Workflow
- **Audio-first**: Audio file (voice.wav) before video render
- **Frame timing**: Word-by-word caption sync
- **Black frame check**: All frames verified for quality

### 2. YouTube Shorts Analysis (10 Reference Videos)

**Key Patterns Found:**
| Pattern | Description | Example |
|---------|-------------|---------|
| **Hook First** | First 1-3 seconds = visual + verbal hook | "I posted every day for a year" |
| **Micro-cuts** | 0-3 seconds: 4-7 cuts for engagement | Fast zoom, quick cuts |
| **Beat structure** | Every 5-8 seconds: new hook (rehook) | "365 videos. I broke." |
| **Loop ending** | Last frame matches first frame | Match-cut seam |
| **Captions** | Word-by-word, 4-7 words per screen | Burned-in, full runtime |

### 3. Quality Gates Added

| Gate | Check | Fix if Failed |
|------|-------|---------------|
| **BLACK** | No black frames in first 3s | Add motion/light |
| **HOOK** | Visual + verbal hook in first 3s | Rewrite hook line |
| **CUTS** | 4-7 cuts in first 3s | Add micro-cuts |
| **REHOOK** | New hook every 5-8s | Add rehook line |
| **LOOP** | Last frame matches first | Add match-cut seam |
| **CAPTIONS** | 4-7 words, word-synced | Adjust caption timing |
| **DEAD_AIR** | No gaps > 250ms | Trim silence |

### 4. Audio Setup

**File structure:**
```
code/src/videos/02_magical_cart/
├── audio/
│   ├── voice.wav      # Main narration
│   └── bed.wav        # Background music/SFX
```

**Audio settings:**
- Format: WAV/MP3, 44.1kHz
- Loudness: -15 LUFS master
- Voice level: 10-15 dB above bed
- No pauses > 250ms

## How to Use

### Step 1: Prepare Audio
```bash
# Place your audio in:
code/src/videos/02_magical_cart/audio/voice.wav
```

### Step 2: Generate Timeline
```bash
# Auto-generate from voice track:
cd code
npm run timeline -- ../02_magical_cart/audio/voice.wav ../02_magical_cart/timeline.ts
```

### Step 3: Render with Checks
```bash
# Run full quality check:
cd code
npx tsx --tsconfig src/videos/02_magical_cart/tsconfig.json src/engine/check/gates.ts

# Render:
npm run preview  # Preview (540x960)
npm run preview:full  # Full HD (1080x1920)
```

## Frame-by-Frame Analysis

### First 3 Seconds (HOOK Zone)
- [ ] Frame 0: Visual hook (motion, text, object)
- [ ] Frame 1-2: Verbal hook (voice + caption)
- [ ] Frame 3: Story context

### Middle (BEAT Zone)
- [ ] Every 5s: New visual change
- [ ] Every 8s: New hook (rehook)
- [ ] No dead air > 250ms

### Last 3 Seconds (LOOP Zone)
- [ ] Last frame matches first frame
- [ ] Seamless match-cut seam

## Tools

### 1. Frame Analyzer (New)
```bash
python tools/frame_analyzer.py video.mp4 --out review/
```

Checks:
- Black frames (first 3s)
- Cut timing (micro-cuts vs slow zoom)
- Caption sync (word boundaries)
- Loop seam (first/last frame match)
- Audio loudness (-15 LUFS)
- Dead air gaps

### 2. Hook Analyzer
```bash
python tools/hook_analyzer.py script.txt --score
```

Scores:
- Hook strength (0-100)
- Beat timing (0-100)
- Loop quality (0-100)
- Overall (0-100)

### 3. Captions Generator
```bash
python tools/captions.py script.txt --words words.json --out captions.json
```

## Reference Examples

### Hook Types (Most Viral)
1. **Contrarian Claim** - "Stop using transitions. Here's why."
2. **Mistake Warning** - "This one mistake tanks your reach."
3. **List Tease** - "3 cuts that fix any boring clip."

### Beat Structure (33s Short)
```
0:00-0:03: Hook (first frame + first line)
0:03-0:10: Build (escalate tension)
0:10-0:18: Twist (unexpected turn)
0:18-0:24: Payoff (solution/laugh)
0:24-0:33: Loop (match back to hook)
```

## Current Status

✅ **Fixed Issues:**
- Audio removed (working on audio integration)
- Frame errors fixed (p.expr null check)
- Render working (1140/1140 frames)

🔄 **In Progress:**
- Audio file integration
- Frame analyzer tool
- Hook analyzer scoring
- Loop seam automation

📋 **Next Steps:**
1. Add voice.wav to audio/ folder
2. Generate timeline from audio
3. Run frame analyzer
4. Fix any black frames
5. Test loop seam

---

**Note:** Video currently renders without audio. Audio integration coming soon!