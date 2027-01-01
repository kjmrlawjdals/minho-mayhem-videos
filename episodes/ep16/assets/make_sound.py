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


def roll_pat(dur=0.16, gain=0.5):
    # soft 'pof' of a toilet-paper roll patted onto the stack (identical at start and end for loop)
    n = int(dur * SR); out = []; r = random.Random(11); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.25 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*180*t)*math.exp(-28*t) + 0.5*math.sin(2*math.pi*360*t)*math.exp(-45*t) + lp*0.9*math.exp(-40*t)
        out.append(s * gain)
    return out

def paper_rustle(dur=0.30, gain=0.18, seed=3):
    n = int(dur * SR); out = []; r = random.Random(seed); hp = 0.0; prev = 0.0
    for i in range(n):
        u = i / n
        x = r.uniform(-1, 1)
        hp = 0.8 * (hp + x - prev); prev = x
        crackle = 1.0 if r.random() < 0.08 else 0.35
        env = math.sin(math.pi * u) ** 1.2
        out.append(hp * crackle * env * gain)
    return out

def roll_bounce(gain=0.22, seed=5):
    n = int(0.10 * SR); out = []; r = random.Random(seed); lp = 0.0
    for i in range(n):
        u = i / n; t = i / SR
        lp += 0.2 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*(150-40*u)*t) + lp*0.8
        out.append(s * math.exp(-22*u) * min(1.0, u*20) * gain)
    return out

def unroll_whirr(dur=1.2, gain=0.16, seed=9):
    # rolling tube whirring while paper unrolls
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; ph = 0.0
    for i in range(n):
        u = i / n
        f = 9.0 + 14.0 * u
        ph += 2*math.pi*f/SR
        lp += 0.3 * (r.uniform(-1, 1) - lp)
        flutter = 0.5 + 0.5 * math.sin(ph)
        env = min(1.0, u*8) * min(1.0, (1-u)*6)
        out.append((lp * flutter + 0.15*math.sin(2*math.pi*900*i/SR)*flutter) * env * gain)
    return out

def whoosh(dur=0.35, gain=0.18, seed=13):
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0
    for i in range(n):
        u = i / n
        lp += (0.05 + 0.5*math.sin(math.pi*u)) * (r.uniform(-1, 1) - lp)
        out.append(lp * math.sin(math.pi*u) * gain)
    return out

# ---- timeline (final edit) ----
# A 0-10.04 ; B 10.04-20.08 ; C 20.08-26.12
A0 = 0.0; B0 = 10.041667; C0 = 20.083333
add(0.00, roll_pat(), 1.0)                 # mom pats top roll
for t, f in [(0.30, 523.25), (0.82, 659.25), (1.34, 587.33), (1.86, 523.25)]:
    add(t, marimba(f, 0.24, 0.11)); add(t, pizz(f/2, 0.18, 0.08))
for ft in [2.30, 2.65, 3.00, 3.30]:        # mom walks out
    add(ft, footstep(0.13))
add(3.42, whoosh(0.25, 0.14))              # whip-pan
for ft in [3.70, 3.95, 4.20, 4.45]:        # Minho sneaks in
    add(ft, footstep(0.09))
add(4.95, paper_rustle(0.18, 0.16, 4))     # pinch the loose end
add(5.15, paper_rustle(0.25, 0.22, 6))     # tug
add(5.30, roll_bounce(0.26, 5))            # top roll tumbles
# avalanche 5.40-6.40
t = 5.40; k = 0
while t < 6.45:
    add(t, roll_bounce(0.20 + 0.06*(k % 3), 20+k)); k += 1
    t += rng.uniform(0.07, 0.13)
add(5.45, paper_rustle(0.9, 0.20, 8))
for tt, fq in [(5.5, 523.25), (5.8, 587.33), (6.05, 659.25), (6.3, 783.99)]:
    add(tt, marimba(fq, 0.22, 0.12))
add(6.10, unroll_whirr(1.3, 0.16, 9))      # rolls unrolling across the rug
add(6.60, paper_rustle(0.6, 0.16, 12))
add(7.45, unroll_whirr(0.9, 0.18, 10))     # runaway roll
add(7.90, whoosh(0.4, 0.16, 14))           # Bori spun by ribbon
add(8.20, paper_rustle(0.7, 0.22, 15))     # Bori wrapped like a mummy
add(9.05, pizz(146.83, 0.35, 0.24))        # deadpan Bori
add(9.45, pizz(110.00, 0.40, 0.20))

# B
for tt, fq in [(B0+0.05, 659.25), (B0+0.45, 783.99), (B0+0.85, 659.25)]:
    add(tt, marimba(fq, 0.22, 0.11))
add(B0+1.05, whoosh(0.3, 0.12, 16))
add(B0+1.90, bell_ting(), 1.0)             # Mochi on bookshelf blink
add(B0+2.80, whoosh(0.3, 0.16, 17))        # whip-pan to doorway
for ft in [B0+3.05, B0+3.40, B0+3.75, B0+4.10]:   # mom walks in
    add(ft, footstep(0.12))
add(B0+4.35, roll_bounce(0.20, 31))        # last roll tumbles past her feet
# silent freeze beat B0+4.55 - B0+5.10
add(B0+5.15, hair_spring(0.45, 0.30))      # ponytail shoots up, mouth O
add(B0+6.40, paper_rustle(0.45, 0.16, 18)) # ribbon flutters onto her shoulder
add(B0+6.45, pizz(185.0, 0.45, 0.22)); add(B0+6.49, pizz(138.59, 0.50, 0.20))
add(B0+7.96, whoosh(0.2, 0.12, 19))
add(B0+8.35, sparkle_chord([523.25, 659.25, 783.99, 1046.5], 0.75, 0.14))  # proud Minho

# C warm
add(C0+1.10, sparkle_chord([523.25, 659.25, 783.99], 0.85, 0.13))
add(C0+2.30, sparkle_chord([440.00, 523.25, 659.25, 880.00], 1.15, 0.14))
add(C0+3.40, sparkle_chord([392.00, 493.88, 587.33, 783.99], 1.25, 0.14))
add(C0+4.60, roll_pat(gain=0.6), 1.0)      # hand places roll on pyramid
add(C0+5.30, roll_pat(gain=0.5), 1.0)
add(max(0.0, DUR - 0.16 - 0.02), roll_pat(), 1.0)

s0 = B0 + 4.55; s1 = B0 + 5.10
i_s0 = int(s0 * SR); i_s1 = int(s1 * SR)
fade = int(0.012 * SR)
for i in range(max(0, i_s0 - fade), i_s0):
    buf[i] *= (i_s0 - i) / fade
for i in range(i_s0, min(i_s1, N)):
    buf[i] = 0.0
for i in range(i_s1, min(i_s1 + fade, N)):
    buf[i] *= (i - i_s1) / fade

out_path = os.environ.get("SOUND_OUT", "ep16_sound_raw.wav")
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
