"""Mix voice + music + sfx with automatic gains, then master to -14 LUFS (two-pass loudnorm), no hiss above 15.5 kHz.
usage: mix_master.py <voice.wav> <music.wav> <sfx.wav> <out final_mix.wav> [--music-db 13] [--sfx-db 11]
  --music-db / --sfx-db = how many dB the voice should sit ABOVE the music / sfx (integrated loudness)."""
import subprocess, re, json, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument('voice'); ap.add_argument('music'); ap.add_argument('sfx'); ap.add_argument('out')
ap.add_argument('--music-db', type=float, default=13.0); ap.add_argument('--sfx-db', type=float, default=11.0); a = ap.parse_args()
def lufs(p):
    o = subprocess.run(['ffmpeg', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
v, m, s = lufs(a.voice), lufs(a.music), lufs(a.sfx)
gm, gs = (v - a.music_db) - m, (v - a.sfx_db) - s
pre = a.out.replace('.wav', '_premix.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.voice, '-i', a.music, '-i', a.sfx, '-filter_complex',
  f'[1]volume={gm:.2f}dB[m];[2]volume={gs:.2f}dB[s];[0][m][s]amix=inputs=3:duration=first:normalize=0,lowpass=f=15500[x]', '-map', '[x]', '-ar', '48000', '-ac', '1', pre], check=True)
o = subprocess.run(['ffmpeg', '-i', pre, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
d = json.loads(o[o.rindex('{'):o.rindex('}') + 1])
mi = f"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', f'loudnorm=I=-14:TP=-1.5:LRA=11:{mi}:linear=true', '-ar', '48000', '-ac', '2', a.out], check=True)
print(f'voice {v:.1f} LUFS | music gain {gm:+.1f} dB | sfx gain {gs:+.1f} dB | out {lufs(a.out):.1f} LUFS')
print(f'--music-gain-db {gm:.2f} --sfx-gain-db {gs:.2f}')
