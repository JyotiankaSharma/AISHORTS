"""Small numpy synth library for story shorts: comedy music beds and cartoon SFX (all original, no samples).
Import it from a story's audio script:  sys.path.insert(0, 'workflow/tools'); from synth import *"""
import numpy as np, wave

SR = 48000
rng = np.random.default_rng(7)

def silence(sec): return np.zeros(int(sec * SR))
def tt(sec): return np.arange(int(sec * SR)) / SR
def env(n, a=0.005, r=0.2, sus=0.0, hold=0.0):
    """attack a s, optional hold at 1, exponential release r s (to -60 dB)"""
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4))
    rel = np.where(t > a + hold, np.exp(-(t - a - hold) * 6.9 / max(r, 1e-3)), 1)
    return e * np.maximum(rel, sus)
def lp(x, fc):
    """one-pole low-pass; fc may be an array (sweeps)"""
    fc = np.broadcast_to(np.asarray(fc, float), x.shape)
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y
def hp(x, fc): return x - lp(x, fc)
def bp(x, lo, hi): return hp(lp(x, hi), lo)
def noise(sec): return rng.standard_normal(int(sec * SR))
def norm(x, peak=1.0): m = np.max(np.abs(x)) or 1; return x / m * peak
def place(buf, x, at, gain=1.0):
    i = int(at * SR)
    if i >= len(buf) or i + len(x) <= 0: return
    j0 = max(0, -i); x = x[j0:]; i = max(0, i); n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n] * gain
def write_wav(path, x, stereo=False):
    x = np.clip(x, -1, 1); d = (x * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

# ---------- instruments ----------
def pluck(f, dur=0.35, bright=0.5):
    t = tt(dur); x = sum((bright ** (k - 1)) / k * np.sin(2 * np.pi * f * k * t) for k in range(1, 6))
    return x * env(len(t), 0.003, dur * 0.9)
def pizz(f, dur=0.18): return pluck(f, dur, 0.35)
def bass(f, dur=0.4):
    t = tt(dur); x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t)
    return x * env(len(t), 0.004, dur * 0.8)
def glock(f, dur=0.6):
    t = tt(dur); x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 12) + 0.2 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 20)
    return x * env(len(t), 0.002, dur)
def brass(f, dur=0.5):
    t = tt(dur); vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t)
    x = sum((0.75 ** k) * np.sin(2 * np.pi * f * (k + 1) * vib * t) for k in range(7))
    return lp(x * env(len(t), 0.03, dur * 0.6, sus=0.5, hold=dur * 0.4), 2600)
def brush(dur=0.12): return hp(noise(dur), 3000) * env(int(dur * SR), 0.002, dur * 0.8) * 0.5
def kick(dur=0.25):
    t = tt(dur); f = 120 * np.exp(-t * 18) + 45; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.001, dur * 0.7)
def snare(dur=0.18): return 0.6 * bp(noise(dur), 900, 6000) * env(int(dur * SR), 0.001, dur * 0.6) + 0.4 * pluck(190, dur, 0.2)
def woodblock(f=2100, dur=0.05): t = tt(dur); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.6 * t)) * np.exp(-t * 90)

# ---------- SFX ----------
def coo(dur=0.45, f0=420):
    t = tt(dur); f = f0 * (1 - 0.22 * t / dur) * (1 + 0.05 * np.sin(2 * np.pi * 11 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return lp(x * env(len(t), 0.05, dur * 0.8, sus=0.3, hold=dur * 0.3), 1800)
def whoosh(dur=0.5, up=True):
    n = int(dur * SR); u = np.linspace(0, 1, n); fc = 300 + 4200 * (u if up else 1 - u) ** 1.5
    return lp(noise(dur), fc) * np.sin(np.pi * u) ** 1.5 * 2.2
def whistle(dur, f0=1900, f1=650):
    t = tt(dur); f = f0 + (f1 - f0) * (t / dur) ** 1.4; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t * 10) * 0.6
def splash(dur=1.2):
    n = int(dur * SR); x = lp(noise(dur), np.linspace(5000, 700, n)) * env(n, 0.004, dur * 0.85) * 1.8
    k = kick(0.3); x[:len(k)] += k * 0.6; return x
def drone(dur, f=88):
    t = tt(dur); x = sum(np.sin(2 * np.pi * f * k * (1 + 0.003 * j) * t) / k for k in range(1, 7) for j in (0, 1))
    return lp(x, 900) * 0.35
def waves(dur):
    t = tt(dur); m = 0.55 + 0.45 * np.sin(2 * np.pi * 0.23 * t) ** 2; return lp(noise(dur), 700) * m * 1.4
def wind(dur):
    t = tt(dur); fc = 500 + 400 * np.sin(2 * np.pi * 0.4 * t); return lp(noise(dur), fc) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.31 * t)) * 1.3
def step(): return lp(noise(0.08), 900) * env(int(0.08 * SR), 0.002, 0.06) * 1.6
def clunk(): return 0.8 * kick(0.2) + 0.5 * metal(0.4, 1240)[:int(0.2 * SR)]
def metal(dur=0.5, f=1300):
    t = tt(dur); x = sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * (8 + 6 * r)) for r in (1, 1.47, 2.09, 2.76, 3.4)); return x * 0.5
def ding(f=1568, dur=1.0): return glock(f, dur)
def paper(dur=0.6): return bp(noise(dur), 1500, 7000) * np.sin(np.linspace(0, np.pi, int(dur * SR))) * 0.6
def creak(dur=0.5):
    t = tt(dur); f = 140 + 60 * np.sin(2 * np.pi * 3 * t); ph = np.cumsum(f) / SR
    return lp(np.sign(np.sin(2 * np.pi * ph)) * (0.5 + 0.5 * np.sin(2 * np.pi * 37 * t)), 2400) * env(len(t), 0.02, dur * 0.8, sus=0.4, hold=dur * 0.4) * 0.5
def cloth(dur=0.25): return whoosh(dur) * 0.8
def crickets(dur):
    out = silence(dur); k = 0.0
    while k < dur - 0.1:
        for c in range(3): place(out, np.sin(2 * np.pi * 4600 * tt(0.018)) * np.hanning(int(0.018 * SR)), k + c * 0.045, 0.5)
        k += 0.42 + rng.random() * 0.1
    return out
def flip(dur=0.3): return bp(noise(dur), 2000, 8000) * env(int(dur * SR), 0.005, dur * 0.7) * 0.7
def thud():
    x = 1.4 * kick(0.35); n = int(0.12 * SR); x[:n] += 0.6 * lp(noise(0.12), 1200) * env(n, 0.001, 0.1); return x
def chirp():
    t = tt(0.09); f = 3200 + 1800 * np.sin(np.pi * t / 0.09); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(len(t)) * 0.5
def applause(dur, density=180):
    out = silence(dur); n = int(dur * density)
    for _ in range(n):
        c = bp(noise(0.012), 800, 5000) * np.hanning(int(0.012 * SR)); place(out, c, rng.random() * dur, 0.6 + 0.4 * rng.random())
    u = np.linspace(0, 1, len(out)); return out * np.minimum(1, u * 6) * np.minimum(1, (1 - u) * 4)
def laugh(dur, voices=4):
    """cartoon crowd 'ha-ha': short formant-filtered vowel pulses from several voices"""
    out = silence(dur)
    for v in range(voices):
        f0 = 150 + 70 * rng.random(); k = rng.random() * 0.15
        while k < dur - 0.15:
            d = 0.11; t = tt(d); src = np.sign(np.sin(2 * np.pi * f0 * (1 + 0.1 * rng.random()) * t))
            syl = bp(src, 500, 1300) * np.sin(np.pi * t / d) ** 2; place(out, syl, k, 0.35); k += 0.17 + 0.05 * rng.random()
    return lp(out, 3000)
def rimshot(): return snare(0.2) + 0.5 * pluck(320, 0.2, 0.3)
