"""Noise-free SFX + pad helpers (every sound is built from sines / shaped tones: no hiss in the mix). Used by scripts 12-15 and later."""
import numpy as np
from synth import SR, tt, env, lp, hp, midi, place, silence, pluck, bass, glock, brass, kick, woodblock, metal, ding, thud, creak, chirp, laugh, crickets
def mix(*parts):
    """sum (array, gain) pairs of different lengths"""
    n = max(len(a) for a, g in parts); out = np.zeros(n)
    for a, g in parts: out[:len(a)] += a * g
    return out
def sweep(f0, f1, dur, amp=0.4, shape='sin'):
    """a pitch glide (the tonal 'whoosh' / 'air puff' / 'swoosh')"""
    t = tt(dur); f = f0 + (f1 - f0) * (t / dur); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) if shape == 'sin' else np.tanh(2.5 * np.sin(ph))
    return lp(x, 3000) * np.sin(np.linspace(0, np.pi, len(t))) ** 1.5 * amp
def beep(f=1200, dur=0.08, amp=0.35): t = tt(dur); return np.sin(2 * np.pi * f * t) * env(len(t), 0.003, dur * 0.6, sus=0.6, hold=dur * 0.4) * amp
def pop(f=900): return mix((woodblock(f, 0.05), 1), (kick(0.08), 0.4))
def tick(f=2600): return woodblock(f, 0.03) * 0.6
def key(): return mix((woodblock(3000, 0.03), 0.5), (woodblock(1700, 0.04), 0.3))
def sparkle(base=84, n=4, gap=0.06, dur=0.7):
    out = silence(gap * n + dur)
    for i, s in enumerate([0, 4, 7, 12, 16, 19][:n]): place(out, glock(midi(base + s), dur), i * gap, 0.5)
    return out
def stamp(): return mix((thud(), 0.8), (woodblock(700, 0.06), 0.5))
def kaching():
    out = silence(1.2); place(out, metal(0.25, 2100), 0, 0.5); place(out, ding(2637, 1.0), 0.12, 0.6); place(out, ding(3136, 0.9), 0.2, 0.4); return out
def sadtrom():
    out = silence(2.2)
    for i, n in enumerate([62, 61, 60, 59]): place(out, brass(midi(n), 0.45 if i < 3 else 1.0), i * 0.42, 0.5)
    return out
def fanfare(base=60):
    out = silence(1.6)
    for i, (n, d) in enumerate([(0, 0.16), (4, 0.16), (7, 0.16), (12, 0.7)]): place(out, brass(midi(base + n), d), i * 0.15, 0.5)
    return out
def bubble(f=600): return sweep(f, f * 1.8, 0.09, 0.5)
def chainrattle(dur=0.6, rate=22):
    out = silence(dur); k = 0.0; i = 0
    while k < dur - 0.03: place(out, metal(0.05, 2600 + 400 * np.sin(i * 1.7)), k, 0.25); k += 1 / rate; i += 1
    return out
def motor(dur=2.0, f=42, rev=0.0, amp=0.5):
    """a two-stroke engine made of a buzzing pulse train (tonal), optional rev-up"""
    t = tt(dur); fr = f * (1 + rev * np.minimum(1, t / max(0.01, dur * 0.4))); ph = np.cumsum(fr) / SR
    x = np.tanh(4 * np.sin(2 * np.pi * ph)) * (0.7 + 0.3 * np.sin(2 * np.pi * ph * 0.5))
    return lp(x, 900) * env(len(t), 0.08, 0.3, sus=1.0, hold=dur - 0.4) * amp
def cheer(dur=1.2, voices=6):
    """a happy crowd 'yay': rising voiced vowels from several voices"""
    out = silence(dur); rg = np.random.default_rng(7)
    for v in range(voices):
        f0 = 180 + 160 * rg.random(); d = dur * (0.6 + 0.3 * rg.random()); t = tt(d); f = f0 * (1 + 0.25 * np.minimum(1, t / 0.2))
        src = np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f) / SR)); place(out, lp(hp(src, 300), 2200) * env(len(t), 0.05, d * 0.5, sus=0.6, hold=d * 0.3), rg.random() * 0.1, 0.18)
    return out
def grumble(dur=0.9, voices=3):
    out = silence(dur); rg = np.random.default_rng(3)
    for v in range(voices):
        f0 = 110 + 40 * rg.random(); k = rg.random() * 0.1
        while k < dur - 0.2:
            d = 0.16; t = tt(d); src = np.tanh(2 * np.sin(2 * np.pi * f0 * (1 - 0.15 * t / d) * t)); place(out, lp(src, 900) * np.sin(np.pi * t / d) ** 2, k, 0.3); k += 0.2 + 0.08 * rg.random()
    return out
def pad(freqs, dur, amp=0.12, att=0.6, rel=0.8):
    """a soft sustained chord (sines + a quiet octave), slow attack and release"""
    t = tt(dur); x = sum(np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t + 0.3) for f in freqs) / max(1, len(freqs))
    a, r = int(att * SR), int(rel * SR); e = np.ones(len(t)); e[:a] = np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r)
    return x * e * amp
def bell(f=220, dur=3.0, amp=0.4):
    t = tt(dur); x = sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * (1.2 + 1.5 * r)) * w for r, w in ((1, 1), (2.0, 0.5), (2.76, 0.3), (5.4, 0.12)))
    return x * amp
def clock_tick(n=6, gap=0.5):
    out = silence(n * gap + 0.1)
    for i in range(n): place(out, woodblock(2200 if i % 2 else 1700, 0.03), i * gap, 0.4)
    return out
def splat(): return lp(thud(), 500)
def boing(f0=200, f1=500, dur=0.35):
    t = tt(dur); f = f0 + (f1 - f0) * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t) * np.exp(-t * 6)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.005, dur * 0.8) * 0.5
