import math, os, random, struct, sys, wave

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 26.12
N = int(round(DUR * SR))
buf = [0.0] * N

def add(t0, samples, gain=1.0):
    i0 = int(round(t0 * SR))
    for k, s in enumerate(samples):
        idx = i0 + k
        if 0 <= idx < N:
            buf[idx] += s * gain

def lipstick_tok(dur=0.11, gain=0.55):
    # Crisp vanity 'tok' when placing the lipstick upright (identical at start & end for loop)
    n = int(dur * SR); out = []; r = random.Random(17); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.32 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*920*t)*math.exp(-60*t) + 0.55*math.sin(2*math.pi*1840*t)*math.exp(-90*t) + lp*0.7*math.exp(-95*t)
        out.append(s * gain)
    return out

def pizz(freq, dur=0.22, gain=0.15):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-11.5 * t) * min(1.0, t / 0.004)
        s = math.sin(2*math.pi*freq*t) + 0.35*math.sin(4*math.pi*freq*t)*math.exp(-10*t)
        out.append(s * env * gain)
    return out

def marimba(freq, dur=0.30, gain=0.15):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-8.5 * t) * min(1.0, t / 0.003)
        s = math.sin(2*math.pi*freq*t) + 0.22*math.sin(2*math.pi*freq*3.98*t)*math.exp(-24*t)
        out.append(s * env * gain)
    return out

def bell_ting(dur=0.65, f=2637.0, gain=0.30):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-6.5 * t) * min(1.0, t / 0.002)
        s = math.sin(2*math.pi*f*t) + 0.45*math.sin(2*math.pi*f*2.02*t)*math.exp(-11*t) + 0.2*math.sin(2*math.pi*f*3.01*t)*math.exp(-16*t)
        out.append(s * env * gain)
    return out

def poof(dur=0.55, gain=0.34):
    # Soft airy blush powder cloud burst
    n = int(dur * SR); out = []; r = random.Random(42); lp = 0.0; lp2 = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.14 * (r.uniform(-1, 1) - lp)
        lp2 += 0.08 * (lp - lp2)
        env = math.sin(math.pi * min(1.0, t / dur)) * math.exp(-3.2 * t)
        thump = math.sin(2*math.pi*(140 - 60*t)*t) * math.exp(-18*t) * 0.4
        out.append((lp2 * 2.2 + thump) * env * gain)
    return out

def swish(dur=0.22, f0=420, f1=760, gain=0.20):
    n = int(dur * SR); out = []; r = random.Random(99); lp = 0.0
    for i in range(n):
        t = i / SR
        frac = t / dur
        lp += 0.18 * (r.uniform(-1, 1) - lp)
        f = f0 + (f1 - f0) * frac
        env = math.sin(math.pi * frac)
        s = lp * 0.9 + 0.25 * math.sin(2*math.pi*f*t)
        out.append(s * env * gain)
    return out

def boop(f0=520, f1=780, dur=0.14, gain=0.32):
    n = int(dur * SR); out = []; phase = 0.0
    for i in range(n):
        t = i / SR
        frac = t / dur
        f = f0 + (f1 - f0) * math.sin(math.pi * 0.5 * frac)
        phase += 2 * math.pi * f / SR
        env = math.exp(-14 * t) * min(1.0, t / 0.005)
        out.append(math.sin(phase) * env * gain)
    return out

def ponytail_boing(dur=0.45, gain=0.38):
    # Comedic springy upward zwoop as ponytail shoots up
    n = int(dur * SR); out = []; phase = 0.0
    for i in range(n):
        t = i / SR
        frac = t / dur
        f = 220 + 680 * (frac ** 0.7) + 45 * math.sin(2*math.pi*18*t) * math.exp(-4*t)
        phase += 2 * math.pi * f / SR
        env = min(1.0, t / 0.015) * math.exp(-4.5 * t)
        out.append((math.sin(phase) + 0.25*math.sin(2*phase)) * env * gain)
    return out

def warm_chord(t0, freqs, dur=1.6, gain=0.09):
    for f in freqs:
        n = int(dur * SR); out = []
        for i in range(n):
            t = i / SR
            env = min(1.0, t / 0.08) * math.exp(-2.1 * t)
            s = math.sin(2*math.pi*f*t) + 0.2*math.sin(4*math.pi*f*t)*math.exp(-4*t)
            out.append(s * env * gain)
        add(t0, out, 1.0)

# 0.0-3.2s: Mom places lipstick & smiles warmly
add(0.55, lipstick_tok(0.11, 0.55))
for t, f in [(0.15, 523.25), (0.65, 659.25), (1.15, 783.99), (1.65, 659.25), (2.15, 587.33), (2.65, 659.25)]:
    add(t, marimba(f, 0.28, 0.13))

# 3.5-5.0s: Minho tiptoes in
for t, f in [(3.55, 392.0), (3.85, 440.0), (4.15, 493.88), (4.45, 523.25), (4.75, 587.33)]:
    add(t, pizz(f, 0.18, 0.16))

# 5.0-7.7s: Pink blush cloud + lipstick mirror drawing + cheek dabs
add(5.05, poof(0.58, 0.36))
add(5.55, poof(0.45, 0.26))
for t in [5.85, 6.20, 6.55, 6.90]:
    add(t, swish(0.22, 440, 780, 0.22))
add(7.20, boop(540, 820, 0.13, 0.28))
add(7.50, boop(600, 900, 0.13, 0.28))

# 8.0-9.9s: Pearl clip on Bori + deadpan low notes
add(8.05, boop(1100, 1550, 0.09, 0.26))
add(8.45, pizz(196.0, 0.28, 0.22))
add(9.05, pizz(174.61, 0.32, 0.24))

# 10.04-12.5s: Wide reveal + Mochi blinks at 12.0s
for t, f in [(10.10, 523.25), (10.45, 659.25), (10.80, 783.99), (11.20, 880.0)]:
    add(t, pizz(f, 0.20, 0.14))
add(12.00, bell_ting(0.70, 2637.0, 0.34))

# 13.0-14.5s: Mom walks in, soft footsteps + rolling puff
for t in [13.10, 13.50, 13.90]:
    add(t, lipstick_tok(0.08, 0.22))
add(14.15, swish(0.28, 260, 180, 0.14))

# 14.55-15.40s: COMPLETE SILENCE FREEZE-BEAT! (nothing added)

# 15.8-17.8s: Ponytail shoots up + pink powder puff boop on nose
add(15.85, ponytail_boing(0.46, 0.40))
add(17.42, boop(480, 880, 0.15, 0.36))

# 18.04-20.0s: Proud Minho fanfare
for t, f in [(18.10, 523.25), (18.35, 659.25), (18.60, 783.99), (18.90, 1046.5), (19.35, 783.99), (19.65, 1046.5)]:
    add(t, marimba(f, 0.26, 0.16))

# 20.1-24.2s: Gift & warm hug swell
warm_chord(20.15, [261.63, 329.63, 392.0, 523.25], 1.7, 0.085)
warm_chord(21.75, [293.66, 369.99, 440.0, 587.33], 1.8, 0.085)
warm_chord(23.10, [261.63, 329.63, 392.0, 523.25], 1.5, 0.08)
for t, f in [(20.50, 1046.5), (21.20, 1174.66), (22.10, 1318.51), (22.80, 1567.98)]:
    add(t, bell_ting(0.40, f, 0.10))

# 24.85s: Loop ending lipstick 'tok' identical to 0.55s!
add(24.95, lipstick_tok(0.11, 0.55))

# Soft fade out last 0.15s
fade_n = int(0.15 * SR)
for i in range(fade_n):
    buf[N - 1 - i] *= i / fade_n

out_path = os.environ.get("SOUND_OUT", "ep17_sound_raw.wav")
peak = max(1e-6, max(abs(x) for x in buf))
scale = 0.85 / peak
with wave.open(out_path, "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(struct.pack("<" + "h"*N, *(max(-32767, min(32767, int(x * scale * 32767))) for x in buf)))
print("Wrote", out_path, "dur=", DUR)
