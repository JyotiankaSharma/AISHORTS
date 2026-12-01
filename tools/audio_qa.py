"""Audio QA by numbers (the AI cannot listen): loudness, true peak, voice vs music/SFX balance, clipping, gaps, start/end.
usage: audio_qa.py <final_mix.wav> [--voice voice.wav --music music.wav --sfx sfx.wav --music-gain-db -2 --sfx-gain-db -2.5]
Pass = every line OK. Anything WARN must be listened to by a human before upload."""
import subprocess, sys, json, re, argparse
def ebu(path, extra=''):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-af', f'ebur128=peak=true{extra}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)[-1]); return I, P
def silences(path, db=-45, d=0.45):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-af', f'silencedetect=n={db}dB:d={d}', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return [(float(a), float(b)) for a, b in zip(re.findall(r'silence_start: ([\d.]+)', o), re.findall(r'silence_end: ([\d.]+)', o))]
def dur(path): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).decode())
ap = argparse.ArgumentParser(); ap.add_argument('mix'); ap.add_argument('--voice'); ap.add_argument('--music'); ap.add_argument('--sfx')
ap.add_argument('--music-gain-db', type=float, default=0); ap.add_argument('--sfx-gain-db', type=float, default=0); a = ap.parse_args()
ok = lambda c: 'OK  ' if c else 'WARN'
I, P = ebu(a.mix); print(f'{ok(-15 <= I <= -13)} loudness {I} LUFS (target -14 +-1)'); print(f'{ok(P <= -1.0)} true peak {P} dBFS (<= -1)')
D = dur(a.mix); S = silences(a.mix); print(f'{ok(not S)} silent gaps > 0.45 s: {S if S else "none"}  (length {D:.2f} s)')
if a.voice:
    vI, _ = ebu(a.voice)
    for name, path, g in (('music', a.music, a.music_gain_db), ('sfx', a.sfx, a.sfx_gain_db)):
        if not path: continue
        mI, _ = ebu(path); diff = vI - (mI + g)
        lo, hi = (10, 16) if name == 'music' else (6, 16)
        print(f'{ok(lo <= diff <= hi)} voice is {diff:.1f} dB above the {name} (target {lo}-{hi} dB)')
print('HUMAN: listen once on a phone speaker and once on headphones before upload (pronunciation, harsh SFX, music too busy under the voice).')
