import math, os, random, struct, sys, wave
SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 25.2
N = int(round(DUR * SR))
buf = [0.0] * N
rng = random.Random(1523)

def add(t0, samples, gain=1.0):
    i0 = int(round(t0 * SR))
    for k, s in enumerate(samples):
        idx = i0 + k
        if 0 <= idx < N:
            buf[idx] += s * gain

def domino_place(dur=0.12, gain=0.5):
    # wooden 'tok' of a domino set upright (identical at start and end for loop)
    n = int(dur * SR); out = []; r = random.Random(7); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.35 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*820*t)*math.exp(-55*t) + 0.6*math.sin(2*math.pi*1650*t)*math.exp(-80*t) + lp*0.8*math.exp(-90*t)
        out.append(s * gain)
    return out

def clack(f=1400.0, gain=0.3):
    n = int(0.07 * SR); out = []
    for i in range(n):
        t = i / SR
        s = math.sin(2*math.pi*f*t)*math.exp(-70*t) + 0.5*math.sin(2*math.pi*f*2.3*t)*math.exp(-110*t)
        out.append(s * gain)
    return out

def pizz(freq, dur=0.22, gain=0.16):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-12.0 * t) * min(1.0, t / 0.004)
        s = math.sin(2 * math.pi * freq * t) + 0.35 * math.sin(4 * math.pi * freq * t) * math.exp(-10 * t)
        out.append(s * env * gain)
    return out

def marimba(freq, dur=0.28, gain=0.14):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-9.5 * t) * min(1.0, t / 0.003)
        s = math.sin(2 * math.pi * freq * t) + 0.2 * math.sin(2 * math.pi * freq * 3.98 * t) * math.exp(-25 * t)
        out.append(s * env * gain)
    return out

def bell_ting(dur=0.60, f=2637.0):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-6.8 * t) * min(1.0, t / 0.003)
        s = (math.sin(2 * math.pi * f * t) + 0.45 * math.sin(2 * math.pi * f * 2.01 * t) * math.exp(-5 * t)
             + 0.22 * math.sin(2 * math.pi * f * 3.03 * t) * math.exp(-9 * t))
        out.append(s * env * 0.30)
    return out

def hair_spring(dur=0.42, gain=0.28):
    n = int(dur * SR); out = []; phase = 0.0
    for i in range(n):
        u = i / n
        f = 190.0 + 520.0 * (u ** 0.65) + 45.0 * math.sin(2 * math.pi * 18 * u)
        phase += 2 * math.pi * f / SR
        env = min(1.0, u * 12.0) * math.exp(-3.5 * u)
        out.append((math.sin(phase) + 0.3 * math.sin(2 * phase)) * env * gain)
    return out

def sparkle_chord(freqs, dur=0.75, gain=0.14):
    n = int(dur * SR); out = [0.0] * n
    for idx, f in enumerate(freqs):
        delay = int(idx * 0.055 * SR)
        for i in range(n - delay):
            t = i / SR
            env = math.exp(-4.2 * t) * min(1.0, t / 0.006)
            out[delay + i] += (math.sin(2 * math.pi * f * t) + 0.25 * math.sin(4 * math.pi * f * t) * math.exp(-8 * t)) * env * gain
    return out

def footstep(gain=0.13):
    n = int(0.08 * SR); out = []; lp = 0.0
    for i in range(n):
        u = i / n
        lp += 0.08 * (rng.uniform(-1, 1) - lp)
        thump = math.sin(2 * math.pi * (120 - 50 * u) * (i / SR))
        env = math.exp(-16 * u) * min(1.0, u * 15)
        out.append((lp * 1.4 + thump * 0.7) * env * gain)
    return out

def plop(gain=0.3):
    n = int(0.14 * SR); out = []; phase = 0.0
    for i in range(n):
        u = i / n
        f = 340.0 * math.exp(-4.0 * u) + 110.0
        phase += 2 * math.pi * f / SR
        env = math.exp(-14.0 * u) * min(1.0, u * 18.0)
        out.append(math.sin(phase) * env * gain)
    return out

# ---- timeline (final edit) ----
# A: 0-8.12 + 8.40-10.04  -> A ends 9.76 ; B 9.76-19.80 ; C 19.80-25.20
add(0.00, domino_place(), 1.0)          # mom places last domino
add(0.55, domino_place(gain=0.25), 1.0)
# music: calm proud
for t, f in [(0.25, 523.25), (0.77, 659.25), (1.29, 587.33), (1.81, 523.25)]:
    add(t, marimba(f, 0.24, 0.11)); add(t, pizz(f/2, 0.18, 0.08))
for ft in [2.05, 2.45, 2.85, 3.25, 3.65]:   # mom walks out
    add(ft, footstep(0.13))
for ft in [4.05, 4.35, 4.65]:               # Minho tiptoes in
    add(ft, footstep(0.10))
add(5.15, clack(1500, 0.35))                # finger poke
# chain reaction accelerating 5.6 -> 8.1
t = 5.60; gap = 0.20; f = 1200.0
while t < 8.05:
    add(t, clack(f, 0.22 + 0.12 * (t - 5.6) / 2.5))
    t += gap; gap = max(0.055, gap * 0.86); f += 35
for tt, fq in [(5.6, 523.25), (6.1, 587.33), (6.5, 659.25), (6.9, 783.99), (7.3, 880.0), (7.7, 987.77)]:
    add(tt, marimba(fq, 0.22, 0.12))
# dominoes land on Bori's head ~8.35-8.6, deadpan
add(8.40, plop(0.30)); add(8.62, plop(0.24))
add(9.05, pizz(146.83, 0.35, 0.24))

# B
for tt, fq in [(9.9, 659.25), (10.3, 783.99), (10.7, 659.25)]:
    add(tt, marimba(fq, 0.22, 0.11))
add(11.30, bell_ting(), 1.0)               # Mochi on window sill blink
for ft in [13.75, 14.15, 14.50]:           # mom walks back in
    add(ft, footstep(0.13))
# silent freeze beat 14.95 - 15.50
add(15.55, hair_spring(0.45, 0.30))        # ponytail shoots up, mouth O
add(16.35, clack(1300, 0.30))              # lone domino tips in front of mom
add(16.40, pizz(185.0, 0.45, 0.22)); add(16.44, pizz(138.59, 0.50, 0.20))
add(18.95, sparkle_chord([523.25, 659.25, 783.99, 1046.5], 0.75, 0.14))  # proud Minho

# C warm
add(20.40, sparkle_chord([523.25, 659.25, 783.99], 0.85, 0.13))
add(22.00, sparkle_chord([440.00, 523.25, 659.25, 880.00], 1.15, 0.14))
add(23.30, sparkle_chord([392.00, 493.88, 587.33, 783.99], 1.25, 0.14))
add(24.55, domino_place(gain=0.6), 1.0)    # hand sets dominoes upright
add(max(0.0, DUR - 0.12 - 0.02), domino_place(), 1.0)

i_s0 = int(14.95 * SR); i_s1 = int(15.50 * SR)
fade = int(0.012 * SR)
for i in range(max(0, i_s0 - fade), i_s0):
    buf[i] *= (i_s0 - i) / fade
for i in range(i_s0, min(i_s1, N)):
    buf[i] = 0.0
for i in range(i_s1, min(i_s1 + fade, N)):
    buf[i] *= (i - i_s1) / fade

out_path = os.environ.get("SOUND_OUT", "ep15_sound_raw.wav")
peak = max((abs(x) for x in buf), default=1.0)
scale = 0.88 / max(peak, 1e-6)
with wave.open(out_path, "w") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    frames = bytearray()
    for s in buf:
        v = max(-32767, min(32767, int(round(s * scale * 32767))))
        frames += struct.pack("<h", v)
    wf.writeframes(frames)
print(f"Wrote {out_path} ({DUR:.2f}s)")
