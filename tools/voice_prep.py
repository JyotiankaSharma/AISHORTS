"""Clean a raw voice recording for a short: denoise (no hiss), gentle gate, trim the start, shorten long pauses, loudnorm.
usage: voice_prep.py <raw.wav> <out voice.wav> [--max-pause 0.42]
Pauses longer than --max-pause (detected at -42 dB) are shortened to --max-pause with 15 ms fades, so the narration keeps
the Ricks Clips pace (longest pause about 0.4 s)."""
import subprocess, re, sys, argparse, wave, numpy as np
ap = argparse.ArgumentParser(); ap.add_argument('raw'); ap.add_argument('out'); ap.add_argument('--max-pause', type=float, default=0.42); a = ap.parse_args()
SR = 48000
tmp = a.out.replace('.wav', '_clean_tmp.wav')
chain = ('highpass=f=75,lowpass=f=14000,afftdn=nr=14:nf=-42:tn=1,'
         'agate=threshold=0.01:ratio=2.5:attack=5:release=140:range=0.2,'
         'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,'
         'loudnorm=I=-15:TP=-1.5:LRA=11')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.raw, '-af', chain, '-ar', str(SR), '-ac', '1', tmp], check=True)
with wave.open(tmp) as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
o = subprocess.run(['ffmpeg', '-nostats', '-i', tmp, '-af', 'silencedetect=n=-42dB:d=0.2', '-f', 'null', '-'], capture_output=True, text=True).stderr
st = [float(v) for v in re.findall(r'silence_start: (-?[\d.]+)', o)]; en = [float(v) for v in re.findall(r'silence_end: ([\d.]+)', o)]
if len(en) < len(st): en.append(len(x) / SR)
keep, cur, fade = [], 0, int(0.015 * SR)
lead = 0.05; first = True
for s, e in zip(st, en):
    s = max(0.0, s)
    if first and s <= 0.01:      # leading silence: keep only `lead` seconds
        cur = max(0, int((e - lead) * SR)); first = False; continue
    first = False
    if e >= len(x) / SR - 0.01:  # trailing silence: keep 0.3 s
        keep.append(x[cur:int((s + 0.3) * SR)]); cur = len(x); break
    if e - s > a.max_pause:
        half = a.max_pause / 2
        keep.append(x[cur:int((s + half) * SR)]); cur = int((e - half) * SR)
keep.append(x[cur:])
for i in range(len(keep) - 1):   # short fades at each joint
    if len(keep[i]) > fade: keep[i][-fade:] *= np.linspace(1, 0, fade) ** 0.5
    if len(keep[i + 1]) > fade: keep[i + 1][:fade] *= np.linspace(0, 1, fade) ** 0.5
y = np.concatenate(keep) if keep else x
d = (np.clip(y, -1, 1) * 32767).astype('<i2')
with wave.open(a.out, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
import os; os.remove(tmp)
print(f'{a.raw}: {len(x) / SR:.2f} s -> {len(y) / SR:.2f} s')
