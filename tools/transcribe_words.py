"""Word timings from a voice file. usage: transcribe_words.py <voice.wav> <words.json> [model=small.en]"""
import sys, json
from faster_whisper import WhisperModel
wav, out = sys.argv[1], sys.argv[2]; model = sys.argv[3] if len(sys.argv) > 3 else 'small.en'
m = WhisperModel(model, device='cpu', compute_type='int8')
segs, info = m.transcribe(wav, word_timestamps=True, language='en', beam_size=5, vad_filter=False)
W = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3), 'p': round(w.probability, 3)} for s in segs for w in s.words]
json.dump(W, open(out, 'w'), indent=0)
print(len(W), 'words, last ends at', W[-1]['e'])
