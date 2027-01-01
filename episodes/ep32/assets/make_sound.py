import math, random, struct, sys, wave

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 26.0
N = int(round(DUR * SR))
buf = [0.0] * N

def add(t0, samples, gain=1.0):
    i0 = int(round(t0 * SR))
    for k, s in enumerate(samples):
        idx = i0 + k
        if 0 <= idx < N:
            buf[idx] += s * gain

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

def paper_rustle(dur=0.38, gain=0.26, seed=42):
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; prev = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.28 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        env = math.sin(math.pi * min(1.0, t / dur)) * math.exp(-2.0 * t)
        out.append((hp * 2.4 + lp * 0.4) * env * gain)
    return out

def swish(dur=0.22, f0=420, f1=780, gain=0.22):
    n = int(dur * SR); out = []; r = random.Random(99); lp = 0.0
    for i in range(n):
        t = i / SR; frac = t / dur
        lp += 0.18 * (r.uniform(-1, 1) - lp)
        f = f0 + (f1 - f0) * frac
        env = math.sin(math.pi * frac)
        out.append((lp * 0.85 + 0.25 * math.sin(2*math.pi*f*t)) * env * gain)
    return out

def boop(f0=480, f1=760, dur=0.14, gain=0.34):
    n = int(dur * SR); out = []; phase = 0.0
    for i in range(n):
        t = i / SR; frac = t / dur
        f = f0 + (f1 - f0) * frac
        phase += 2 * math.pi * f / SR
        out.append(math.sin(phase) * math.sin(math.pi * frac) * gain)
    return out

def warm_chord(freqs, dur=2.2, gain=0.12):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = min(1.0, t / 0.25) * math.exp(-0.9 * max(0.0, t - 0.5))
        s = sum(math.sin(2*math.pi*f*t) + 0.2*math.sin(4*math.pi*f*t) for f in freqs) / len(freqs)
        out.append(s * env * gain)
    return out

def poof(dur=0.20, gain=0.46):
    n = int(dur * SR); out = []; r = random.Random(19); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.10 * (r.uniform(-1, 1) - lp)
        s = lp * 1.4 + 0.35 * math.sin(2*math.pi*125*t) * math.exp(-20*t)
        out.append(s * math.sin(math.pi * min(1.0, t / dur)) * gain)
    return out

def clink(dur=0.16, gain=0.50):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-26 * t) * min(1.0, t / 0.002)
        s = math.sin(2*math.pi*1680*t) + 0.55*math.sin(2*math.pi*2720*t)*math.exp(-12*t)
        out.append(s * env * gain)
    return out

def peel_zip(dur=0.22, gain=0.42, seed=11):
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; prev = 0.0
    for i in range(n):
        t = i / SR; frac = t / dur
        lp += 0.45 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        env = math.sin(math.pi * frac)
        out.append((hp * 2.2 + 0.15 * math.sin(2*math.pi*(600+500*frac)*t)) * env * gain)
    return out

def lid_pop(dur=0.15, gain=0.55):
    n = int(dur * SR); out = []; phase = 0.0
    for i in range(n):
        t = i / SR
        f = 260 + 540 * math.exp(-18 * t)
        phase += 2 * math.pi * f / SR
        env = min(1.0, t / 0.005) * math.exp(-22 * t)
        out.append(math.sin(phase) * env * gain)
    return out

def pop_cascade(dur=0.50, gain=0.36, seed=7):
    n = int(dur * SR); out = [0.0] * n; r = random.Random(seed)
    for _ in range(max(2, int(dur * 14))):
        start = int(r.uniform(0.0, max(0.01, dur - 0.06)) * SR)
        f0 = r.uniform(320, 680)
        for k in range(int(0.05 * SR)):
            if start + k < n:
                t = k / SR
                out[start + k] += math.sin(2*math.pi*f0*t) * math.exp(-48*t) * gain * 0.7
    return out

def spritz(dur=0.26, gain=0.38, seed=12):
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; prev = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.65 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        env = min(1.0, t / 0.02) * math.exp(-9.0 * t)
        out.append(hp * 2.5 * env * gain)
    return out

def thump_roll(dur=0.24, gain=0.50):
    n = int(dur * SR); out = []; r = random.Random(31); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.09 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*110*t)*math.exp(-18*t) + lp * 1.1 * math.sin(math.pi * min(1.0, t/dur))
        out.append(s * gain)
    return out

def clatter(dur=0.50, gain=0.36, seed=5):
    n = int(dur * SR); out = [0.0] * n; r = random.Random(seed)
    for _ in range(10):
        start = int(r.uniform(0.0, max(0.01, dur - 0.08)) * SR)
        f = r.uniform(280, 920)
        for k in range(int(0.07 * SR)):
            if start + k < n:
                t = k / SR
                out[start + k] += (math.sin(2*math.pi*f*t) + 0.4*r.uniform(-1,1)) * math.exp(-38*t) * gain * 0.55
    return out

def cloth_whoosh(dur=0.32, gain=0.38, seed=14):
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0
    for i in range(n):
        t = i / SR; frac = t / dur
        lp += 0.14 * (r.uniform(-1, 1) - lp)
        out.append(lp * 1.9 * math.sin(math.pi * frac) * gain)
    return out

def foil_crinkle(dur=0.32, gain=0.40, seed=15):
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; prev = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.72 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        burst = 1.0 if math.sin(2*math.pi*42*t) > -0.15 else 0.2
        out.append(hp * 2.6 * burst * math.sin(math.pi * min(1.0, t / dur)) * gain)
    return out

def mat_flap(dur=0.26, gain=0.50):
    n = int(dur * SR); out = []; r = random.Random(27); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.15 * (r.uniform(-1, 1) - lp)
        out.append((math.sin(2*math.pi*140*t)*math.exp(-16*t) + lp * 1.3 * math.exp(-14*t)) * gain)
    return out

def boing(dur=0.26, gain=0.34):
    n = int(dur * SR); out = []; phase = 0.0
    for i in range(n):
        t = i / SR
        f = 190 + 110 * math.sin(2*math.pi*12*t) * math.exp(-5*t)
        phase += 2 * math.pi * f / SR
        out.append(math.sin(phase) * math.exp(-6*t) * gain)
    return out

def wood_clack(dur=0.10, gain=0.58):
    n = int(dur * SR); out = []; r = random.Random(41); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.35 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*880*t)*math.exp(-52*t) + 0.6*math.sin(2*math.pi*1420*t)*math.exp(-70*t) + lp*0.5*math.exp(-80*t)
        out.append(s * gain)
    return out

def pat_pat(dur=0.24, gain=0.48):
    n = int(dur * SR); out = [0.0] * n
    for off in (0.0, 0.11):
        s0 = int(off * SR)
        for k in range(int(0.09 * SR)):
            if s0 + k < n:
                t = k / SR
                out[s0 + k] += math.sin(2*math.pi*165*t) * math.exp(-32*t) * gain
    return out

def cup_tock(dur=0.14, gain=0.54):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        out.append((math.sin(2*math.pi*410*t)*math.exp(-34*t) + 0.45*math.sin(2*math.pi*960*t)*math.exp(-55*t)) * gain)
    return out

def guitar_strum(dur=0.55, gain=0.28):
    n = int(dur * SR); out = [0.0] * n
    for idx, f in enumerate([196.0, 246.94, 293.66, 392.0, 493.88]):
        s0 = int(idx * 0.022 * SR)
        for k in range(n - s0):
            t = k / SR
            out[s0 + k] += (math.sin(2*math.pi*f*t) + 0.35*math.sin(4*math.pi*f*t)) * math.exp(-5.5*t) * gain * 0.35
    return out

# Timing is relative to the real shot boundaries (passed by assemble.sh), so beats follow trims.
A = float(sys.argv[2]) if len(sys.argv) > 2 else DUR * 9.0 / 26.0
AB = float(sys.argv[3]) if len(sys.argv) > 3 else DUR * 18.0 / 26.0
B = AB - A
C0 = AB

LOOP = lambda: cloth_whoosh(0.32, 0.40, 14)

# Loop start (matches loop end)
add(0.15, LOOP(), 1.0)

# Playful pizzicato/marimba bed through Shot A, stops right before Mom's silent freeze in Shot B
notes = [523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880.0, 783.99]
freeze_start = A + B * 0.22
step = 0
t = 0.45
while t < freeze_start - 0.1:
    f = notes[step % len(notes)]
    add(t, pizz(f, 0.22, 0.13))
    if step % 2 == 0:
        add(t + 0.20, marimba(f * 0.5, 0.26, 0.11))
    step += 1
    t += 0.40

# Shot A episode-matched foley beats
add(A*0.28, cloth_whoosh(0.36, 0.26, 3))
add(A*0.46, cloth_whoosh(0.36, 0.24, 6))
add(A*0.62, poof(0.22, 0.24))
add(A * 0.36, swish(0.22, 400, 760, 0.22))
add(A * 0.78, boop(380, 560, 0.16, 0.26))
add(A * 0.90, bell_ting(0.45, 2093.0, 0.16))
add(A * 0.94, bell_ting(0.65, 2637.0, 0.28))

# Shot B beats (Mom's reaction only)
add(A + B * 0.12, boop(300, 420, 0.12, 0.22))
# silent freeze A+B*0.22 .. A+B*0.35
add(A + B * 0.40, boop(320, 680, 0.18, 0.32))
add(A + B * 0.56, boop(580, 880, 0.14, 0.28))
add(A + B * 0.68, swish(0.20, 760, 420, 0.20))

# Shot C beats (ending-matched)
add(C0 + 0.8, cloth_whoosh(0.32, 0.26, 21))
add(C0 + 2.5, pizz(587.33, 0.20, 0.16))
add(C0 + 2.85, pizz(698.46, 0.20, 0.16))
add(C0 + 3.2, pizz(880.00, 0.22, 0.18))
add(C0 + 3.8, warm_chord([261.63, 329.63, 392.00, 523.25], 2.4, 0.16))
add(C0 + 5.0, bell_ting(0.50, 2093.0, 0.20))
add(max(0.0, DUR - 0.22), LOOP(), 1.0)  # loop end = start

# Normalize raw softly
peak = max((abs(x) for x in buf), default=1.0) or 1.0
scale = 0.88 / peak if peak > 0.88 else 1.0
out_path = "/workspace/minho-series/ep32/assets/ep32_sound_raw.wav"
with wave.open(out_path, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    raw = bytearray()
    for s in buf:
        v = max(-32767, min(32767, int(round(s * scale * 32767))))
        raw.extend(struct.pack("<h", v))
    wf.writeframes(raw)
print("Wrote", out_path, "dur=", round(DUR, 2))
