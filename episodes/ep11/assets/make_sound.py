# EP11 "엄마가 3시간 걸려 만든 크리스마스 케이크" 사운드 (2026-12-18 KST)
import numpy as np, wave, sys, os
SR = 44100
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 26.42
N = int(SR * DUR)
rng = np.random.default_rng(11)
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2))

def add(buf, t, sig, pan=0.0, g=1.0):
    i = int(t * SR)
    if i < 0 or i >= N: return
    s = sig[:max(0, min(len(sig), N - i))] * g
    l = np.sqrt((1 - pan) / 2); r = np.sqrt((1 + pan) / 2)
    buf[i:i+len(s), 0] += s * l; buf[i:i+len(s), 1] += s * r

def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def tone(f, dur, d=0.3, harm=((1, 1),), a=0.004):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(g * np.sin(2 * np.pi * f * h * t) for h, g in harm)
    return s * env(n, a, d)

def marimba(f, dur=0.5): return tone(f, dur, 0.18, ((1, 1), (4, 0.25), (10, 0.05)))
def pizz(f, dur=0.35): return tone(f, dur, 0.09, ((1, 1), (2, 0.5), (3, 0.25)))
def uke(f, dur=0.4): return tone(f, dur, 0.15, ((1, 1), (2, 0.6), (3, 0.3), (5, 0.1)))
def glock(f, dur=1.2): return tone(f, dur, 0.5, ((1, 1), (2.76, 0.3), (5.4, 0.1)), 0.002)
def noise(dur): return rng.standard_normal(int(dur * SR))
def lp(x, a):
    y = np.copy(x)
    for i in range(1, len(y)): y[i] = y[i-1] + a * (x[i] - y[i-1])
    return y
def sweep(f0, f1, dur, shape=((1, 1),)):
    n = int(dur * SR); f = np.geomspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(g * np.sin(h * ph) for h, g in shape)
    e = np.minimum(1, np.arange(n) / (0.01 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.03 * SR))
    return s * e
def midi(m): return 440 * 2 ** ((m - 69) / 12)

def sleigh():
    x = noise(0.16); y = x - lp(x, 0.6); n = len(y); t = np.arange(n) / SR
    return y * np.exp(-t / 0.05) * (1 + 0.5 * np.sin(2 * np.pi * 55 * t)) * 0.14

B = 60 / 115
prog = [(48, [60, 64, 67]), (53, [60, 65, 69]), (55, [59, 62, 67]), (48, [60, 64, 67])]
def groove5(t0, t1, g=1.0, tiptoe=False, bells=True):
    t = t0; k = 0
    while t < t1 - 0.05:
        bar = int(k / 8) % 4; root, ch = prog[bar]; beat = k % 8
        if beat in (0, 4): add(mus, t, pizz(midi(root - 12), 0.4), 0, 0.52 * g)
        if beat in (2, 6): add(mus, t, pizz(midi(root - 5), 0.35), 0, 0.38 * g)
        if not tiptoe:
            if beat in (1, 3, 5, 7): add(mus, t, uke(midi(ch[0]), 0.3) + uke(midi(ch[1]), 0.3) + uke(midi(ch[2]), 0.3), 0.3, 0.11 * g)
            mel = [ch[2]+12, ch[1]+12, ch[2]+12, ch[0]+24 if beat == 6 else ch[1]+12][beat % 4]
            if beat in (0, 3, 4, 6): add(mus, t, marimba(midi(mel), 0.5), -0.3, 0.24 * g)
        else:
            add(mus, t, marimba(midi(ch[beat % 3] + 12), 0.25), -0.2, 0.16 * g)
        t += B / 2; k += 1
    if bells and not tiptoe:
        t = t0 + B / 2
        while t < t1 - 0.05: add(mus, t, sleigh(), 0.35, g); t += B

def bpop():
    n = int(0.20 * SR); t = np.arange(n) / SR
    x = noise(0.20); hi = x - lp(x, 0.35)
    crack = hi * np.exp(-t / 0.006) * 1.1
    blip = np.sin(2 * np.pi * np.cumsum(1400 * np.exp(-t / 0.05) + 550) / SR) * np.exp(-t / 0.045) * 0.75
    thump = np.sin(2 * np.pi * (160 + 110 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.05) * 0.45
    return (crack + blip + thump) * np.minimum(1, t / 0.003)

def loop_sparkle():
    p = bpop() * 0.6; t = tone(2800, 0.35, 0.18, ((1, 1), (2, 0.25)), 0.002) * 0.22
    out = np.zeros(max(len(p), len(t))); out[:len(p)] += p; out[:len(t)] += t
    return out

def whoosh(dur=0.35):
    n = int(dur * SR); x = lp(noise(dur), 0.08); return x * np.hanning(n) * 0.85

def plop(g=1.0):
    n = int(0.15 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * (240 + 220 * np.exp(-t / 0.015)) * t) * np.exp(-t / 0.04) + lp(noise(0.15), 0.3) * np.exp(-t / 0.02) * 0.5) * 0.65 * g

def bell():
    return tone(2600, 0.9, 0.35, ((1, 1), (2.4, 0.4), (4.1, 0.2)), 0.001) * 0.32

def boing(f=230):
    n = int(0.45 * SR); t = np.arange(n) / SR
    fm = f * (1 + 0.35 * np.sin(2 * np.pi * 14 * t) * np.exp(-t / 0.2))
    return np.sin(2 * np.pi * np.cumsum(fm) / SR) * env(n, 0.003, 0.15) * 0.55

def gasp():
    n = int(0.30 * SR)
    return lp(noise(0.30), 0.25) * np.linspace(0.6, 0.1, n) * env(n, 0.01, 0.12) * 0.85

def step():
    return lp(noise(0.08), 0.05) * env(int(0.08 * SR), 0.002, 0.02) * 1.1

def tuba_hum(f, dur):
    return tone(f, dur, dur, ((1, 1), (2, 0.5), (3, 0.3)), 0.02) * 0.25

def twinkle(g=0.22):
    return tone(3200, 0.6, 0.25, ((1, 1), (2, 0.3)), 0.001) * g

def arp_up(t0):
    for i, m in enumerate([60, 64, 67, 72, 76, 79, 84]):
        add(mus, t0 + i * 0.18, glock(midi(m)), 0, 0.18)

LOOP_SND = loop_sparkle()

# --- 1. Shot A (0.00 - 10.04s)
add(sfx, 0.02, LOOP_SND, 0.0, 0.9)                    # Loop start sparkle
groove5(0.20, 2.75, g=0.75, bells=True)               # Mom proud of 3h cake
add(sfx, 2.75, whoosh(0.32), 0.2, 0.8)                # Whip pan to Minho
groove5(3.00, 7.80, g=1.05, bells=True)               # Minho + piping bag chaos
add(sfx, 3.10, bpop(), -0.2, 0.8)                     # Minho pops up
add(sfx, 4.95, whoosh(0.55), 0.0, 0.7)                # Whipped cream tornado starts
for k, t_p in enumerate([5.25, 5.65, 6.05, 6.45, 6.85, 7.20]):
    add(sfx, t_p, plop(0.85), -0.3 + 0.12 * k, 0.85)  # Cream & strawberry splatters
add(sfx, 7.80, whoosh(0.30), -0.2, 0.8)               # Cut to Bori
add(sfx, 8.35, plop(0.9), 0.1, 0.9)                   # Cream lands on Bori's nose
add(mus, 8.75, tuba_hum(midi(43), 0.55), 0.0, 0.8)    # Deadpan Bori comic beat
add(mus, 9.35, tuba_hum(midi(41), 0.55), 0.0, 0.7)

# --- 2. Shot B (10.04 - 20.38s; trimmed 9.15-9.85 out of B)
groove5(10.05, 12.80, g=0.90, bells=True)             # High-angle wide kitchen
add(sfx, 11.50, bell(), -0.35, 1.0)                   # MOCHI silver bell '팅' (clearly visible in bowl)
add(sfx, 12.80, whoosh(0.32), 0.3, 0.85)              # Whip pan to Mom at arch
groove5(13.10, 15.35, g=0.65, tiptoe=True, bells=False)
for t_s in [13.25, 13.75, 14.25, 14.75]:
    add(sfx, t_s, step(), 0.2, 0.7)                   # Mom walking in

# --- SILENT 1-BEAT FREEZE: 15.45 - 16.05s (total silence before reaction!)
# (zeroed explicitly below)

add(sfx, 16.08, gasp(), 0.0, 1.0)                     # Mom eyes wide, mouth O
add(sfx, 16.25, boing(240), 0.0, 0.95)                # Ponytail shoots straight up!
add(sfx, 17.55, plop(1.0), 0.0, 1.0)                  # Tiny cream dollop plops on Mom's nose!
add(sfx, 19.15, whoosh(0.28), -0.2, 0.8)              # Cut to proud Minho
groove5(19.25, 20.30, g=0.95, bells=True)

# --- 3. Shot C (20.38 - 26.42s)
groove5(20.40, 25.50, g=0.80, bells=True)             # Warm reversal & hug
add(sfx, 21.85, plop(0.75), 0.0, 0.75)                # Mom dabs cream on Minho's nose
arp_up(22.60)                                         # Warm heartwarming glockenspiel arpeggio
add(sfx, 23.65, twinkle(0.28), 0.1, 1.0)              # Magical star sparkle on hug
add(sfx, 24.15, twinkle(0.22), -0.1, 0.9)
add(sfx, max(0.0, DUR - 0.35), LOOP_SND, 0.0, 0.9)    # Loop end sparkle (same sample as 0.02!)

# Enforce strict silence during freeze window 15.45 - 16.05s
i0, i1 = int(15.45 * SR), int(16.05 * SR)
mus[i0:i1] = 0.0; sfx[i0:i1] = 0.0

mix = mus * 0.55 + sfx * 0.85
peak = np.max(np.abs(mix)) + 1e-9
if peak > 0.92: mix = mix / peak * 0.92

out_path = os.environ.get("SOUND_OUT", "episodes/ep11/assets/ep11_sound_raw.wav")
with wave.open(out_path, "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes())
print(f"Wrote {out_path} ({DUR:.2f}s)")
