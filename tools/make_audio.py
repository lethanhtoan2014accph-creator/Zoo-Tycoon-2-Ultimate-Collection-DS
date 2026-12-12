#!/usr/bin/env python3
"""Generates all game audio procedurally (original synthesized sounds, no external samples).
Output: data/*.bin  (raw PCM, no header). 16-bit signed for effects, 8-bit unsigned for loops.
Run:  python3 tools/make_audio.py   (needs numpy)"""
import numpy as np, os
RATE = 11025
rng = np.random.default_rng(7)
out = os.path.join(os.path.dirname(__file__), '..', 'data')
os.makedirs(out, exist_ok=True)

def t_(sec): return np.arange(int(sec * RATE)) / RATE
def env(n, a=0.01, r=0.1):
    e = np.ones(n); na = max(1, int(a * RATE)); nr = max(1, int(r * RATE))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def lp(x, k):                       # simple one-pole low-pass, k in 0..1 (higher = brighter)
    y = np.zeros_like(x); s = 0.0
    for i, v in enumerate(x): s += k * (v - s); y[i] = s
    return y
def hp(x, k): return x - lp(x, k)
def norm(x, peak=0.9): return x / (np.max(np.abs(x)) + 1e-9) * peak
def save16(name, x): open(f'{out}/{name}.bin', 'wb').write((norm(x) * 32000).astype('<i2').tobytes())
def save8(name, x):  open(f'{out}/{name}.bin', 'wb').write((norm(x) * 110 + 128).astype('u1').tobytes())
def tone(f, t, vib=0.0, vf=5.0):
    ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * vf * t))) / RATE
    return np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)

# --- animal calls (5 families; species pitch comes from playback rate in the game)
t = t_(0.9)                                           # predator roar
f = 110 - 40 * t
roar = (np.sign(np.sin(2 * np.pi * np.cumsum(f) / RATE)) * 0.5 + lp(rng.normal(size=len(t)), 0.15)) \
       * (0.6 + 0.4 * np.sin(2 * np.pi * 28 * t)) * env(len(t), 0.05, 0.4)
save16('snd_roar', lp(roar, 0.35))

t = t_(1.0)                                           # trumpet (big animals)
f = 300 + 250 * np.sin(np.pi * np.minimum(t / 0.5, 1)) - 120 * np.maximum(t - 0.5, 0)
tr = tone(f, t, 0.02, 9) * env(len(t), 0.05, 0.3)
tr += 0.3 * lp(rng.normal(size=len(t)), 0.3) * env(len(t), 0.02, 0.5)
save16('snd_trumpet', tr)

t = t_(0.45)                                          # bird chirps
f = np.where((t % 0.15) < 0.09, 2600 + 1200 * np.sin(2 * np.pi * 14 * t), 0)
ch = np.sin(2 * np.pi * np.cumsum(f) / RATE) * (f > 0) * env(len(t), 0.005, 0.08)
save16('snd_chirp', ch)

t = t_(0.7)                                           # hiss (reptiles, sharks)
hiss = hp(rng.normal(size=len(t)), 0.25) * env(len(t), 0.1, 0.3) * (1 + 0.3 * np.sin(2 * np.pi * 9 * t))
save16('snd_hiss', hiss)

t = t_(0.8)                                           # general call (hoof/grass animals)
f = 220 + 90 * np.sin(np.pi * t / 0.8)
call = (tone(f, t, 0.03, 6) + 0.15 * rng.normal(size=len(t))) * env(len(t), 0.04, 0.3)
save16('snd_call', lp(call, 0.5))

# --- interface and events
t = t_(0.25)                                          # building (hammer knock)
kn = lp(rng.normal(size=len(t)), 0.4) * np.exp(-t * 28) + np.sin(2 * np.pi * 170 * t) * np.exp(-t * 30)
save16('snd_build', kn)
t = t_(0.35)                                          # coin
coin = (np.sin(2 * np.pi * 1318 * t) * (t < 0.08) + np.sin(2 * np.pi * 1760 * t) * (t >= 0.08)) * env(len(t), 0.003, 0.2)
save16('snd_coin', coin)
t = t_(0.9)                                           # birth / success chime
notes = [523, 659, 784, 1047]
ch2 = sum(np.sin(2 * np.pi * n * t) * np.exp(-(t - i * 0.12).clip(0) * 4) * (t >= i * 0.12) for i, n in enumerate(notes))
save16('snd_chime', ch2)
t = t_(0.3)                                           # error buzz
save16('snd_error', np.sign(np.sin(2 * np.pi * 120 * t)) * env(len(t), 0.005, 0.1))
t = t_(0.12)                                          # menu click
save16('snd_click', np.sin(2 * np.pi * 900 * t) * env(len(t), 0.002, 0.05))

# --- loops (8-bit unsigned, 8 kHz-class data played at RATE_LOOP)
RL = 8000
def tl(sec): return np.arange(int(sec * RL)) / RL
t = tl(2.0)                                           # crowd murmur: filtered noise with slow swell
n = rng.normal(size=len(t)); y = np.zeros_like(n); s = 0.0
for i, v in enumerate(n): s += 0.12 * (v - s); y[i] = s
crowd = y * (0.7 + 0.3 * np.sin(2 * np.pi * 1.5 * t) * np.sin(2 * np.pi * 0.5 * t))
crowd = crowd - np.linspace(crowd[0] - crowd[-1], 0, len(crowd))   # seamless loop
open(f'{out}/loop_crowd.bin', 'wb').write((norm(crowd) * 100 + 128).astype('u1').tobytes())

# relaxing zoo tune: 16 bars, pentatonic melody over a soft bass, ~21 s loop
bpm = 90; beat = 60 / bpm; bars = 16
scale = [0, 2, 4, 7, 9]                                # major pentatonic
def midi(n): return 440 * 2 ** ((n - 69) / 12)
t = tl(bars * 4 * beat); m = np.zeros_like(t)
melody_rng = np.random.default_rng(3)
pos = 2
for b in range(bars * 2):                              # two notes per bar (half notes)
    pos = int(np.clip(pos + melody_rng.integers(-2, 3), 0, 9))
    note = 72 + scale[pos % 5] + 12 * (pos // 5) - 12
    t0 = b * 2 * beat; idx = (t >= t0) & (t < t0 + 2 * beat); tt = t[idx] - t0
    m[idx] += np.sin(2 * np.pi * midi(note) * tt) * np.exp(-tt * 1.6) * 0.5 + 0.15 * np.sin(4 * np.pi * midi(note) * tt) * np.exp(-tt * 3)
chords = [48, 45, 53, 55]                              # C A F G roots
for b in range(bars):
    r = chords[b % 4]; t0 = b * 4 * beat; idx = (t >= t0) & (t < t0 + 4 * beat); tt = t[idx] - t0
    m[idx] += 0.35 * np.sin(2 * np.pi * midi(r) * tt) * (0.6 + 0.4 * np.exp(-tt))
    for k, iv in enumerate((0, 4, 7)):
        m[idx] += 0.10 * np.sin(2 * np.pi * midi(r + 12 + iv) * tt) * (0.5 + 0.5 * np.sin(np.pi * tt / (4 * beat)))
fade = np.minimum(1, np.minimum(np.arange(len(m)) / 400, (len(m) - np.arange(len(m))) / 400))
open(f'{out}/loop_music.bin', 'wb').write((norm(m * fade) * 90 + 128).astype('u1').tobytes())
print({f: os.path.getsize(f'{out}/{f}') for f in sorted(os.listdir(out))})
