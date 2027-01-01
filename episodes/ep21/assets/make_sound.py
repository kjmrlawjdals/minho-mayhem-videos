import math, random, struct, sys, wave

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 22.57
N = int(round(DUR * SR))
buf = [0.0] * N

def add(t0, samples, gain=1.0):
    i0 = int(round(t0 * SR))
    for k, s in enumerate(samples):
        idx = i0 + k
        if 0 <= idx < N:
            buf[idx] += s * gain

def box_tuk(dur=0.12, gain=0.60):
    # Crisp cardboard gift-box 'tuk' on wooden table (identical at start & end for seamless loop)
    n = int(dur * SR); out = []; r = random.Random(18); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.25 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*210*t)*math.exp(-42*t) + 0.5*math.sin(2*math.pi*520*t)*math.exp(-75*t) + lp*0.55*math.exp(-80*t)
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

def paper_rustle(dur=0.38, gain=0.26, seed=42):
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; hp = 0.0; prev = 0.0
    for i in range(n):
        t = i / SR
        x = r.uniform(-1, 1)
        lp += 0.28 * (x - lp)
        hp = lp - prev
        prev = lp
        env = math.sin(math.pi * min(1.0, t / dur)) * math.exp(-2.0 * t)
        out.append((hp * 2.4 + lp * 0.4) * env * gain)
    return out

def swish(dur=0.22, f0=420, f1=780, gain=0.22):
    n = int(dur * SR); out = []; r = random.Random(99); lp = 0.0
    for i in range(n):
        t = i / SR
        frac = t / dur
        lp += 0.18 * (r.uniform(-1, 1) - lp)
        f = f0 + (f1 - f0) * frac
        env = math.sin(math.pi * frac)
        s = lp * 0.85 + 0.25 * math.sin(2*math.pi*f*t)
        out.append(s * env * gain)
    return out

def boop(f0=480, f1=760, dur=0.14, gain=0.34):
    n = int(dur * SR); out = []; phase = 0.0
    for i in range(n):
        t = i / SR
        frac = t / dur
        f = f0 + (f1 - f0) * frac
        phase += 2 * math.pi * f / SR
        env = math.sin(math.pi * frac)
        out.append(math.sin(phase) * env * gain)
    return out

def warm_chord(freqs, dur=2.2, gain=0.12):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        env = min(1.0, t / 0.25) * math.exp(-0.9 * max(0.0, t - 0.5))
        s = sum(math.sin(2*math.pi*f*t) + 0.2*math.sin(4*math.pi*f*t) for f in freqs) / len(freqs)
        out.append(s * env * gain)
    return out


def tap(dur=0.12, gain=0.60):
    # Small object 'tok' on floor (identical at start & end for seamless loop)
    n = int(dur * SR); out = []; r = random.Random(20); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.25 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*230*t)*math.exp(-42*t) + 0.5*math.sin(2*math.pi*560*t)*math.exp(-75*t) + lp*0.55*math.exp(-80*t)
        out.append(s * gain)
    return out

def poof(dur=0.22, gain=0.60):
    # Soft fluffy pillow/towel 'poof' (identical at start & end)
    n = int(dur * SR); out = []; r = random.Random(25); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.08 * (r.uniform(-1, 1) - lp)
        s = lp * 2.2 * math.exp(-16*t) + 0.6*math.sin(2*math.pi*120*t)*math.exp(-22*t)
        out.append(s * gain)
    return out

def roll(dur=0.55, gain=0.45):
    # Tape roll rolling on wooden floor (identical at start & end)
    n = int(dur * SR); out = []; r = random.Random(24); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.2 * (r.uniform(-1, 1) - lp)
        wob = 0.55 + 0.45*math.sin(2*math.pi*11*t)
        s = (lp*1.2 + 0.35*math.sin(2*math.pi*180*t)) * wob * math.exp(-2.2*t)
        out.append(s * gain)
    return out

def puff(dur=0.5, gain=0.22, seed=3):
    # Flour puff: airy noise burst
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; prev = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.35 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        env = math.sin(math.pi * min(1.0, t / dur)) * math.exp(-3.0 * t)
        out.append((hp * 1.6 + lp * 0.8) * env * gain)
    return out

def rip(dur=0.45, gain=0.30, seed=5):
    # Tape peel/rip: stuttering crackle
    n = int(dur * SR); out = []; r = random.Random(seed); prev = 0.0; lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.5 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        stutter = 1.0 if math.sin(2*math.pi*38*t) > -0.2 else 0.15
        env = math.sin(math.pi * min(1.0, t / dur))
        out.append(hp * 2.2 * stutter * env * gain)
    return out

def squirt(dur=0.30, gain=0.26):
    # Whipped-cream piping 'pfft'
    n = int(dur * SR); out = []; r = random.Random(23); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.45 * (r.uniform(-1, 1) - lp)
        env = min(1.0, t / 0.03) * math.exp(-6.0 * t)
        out.append(lp * env * gain * 1.6)
    return out

# Timing is relative to the real shot boundaries (passed by assemble.sh), so beats follow trims.
A = float(sys.argv[2]) if len(sys.argv) > 2 else DUR * 9.0 / 26.0
AB = float(sys.argv[3]) if len(sys.argv) > 3 else DUR * 18.0 / 26.0
B = AB - A
C0 = AB

LOOP = lambda: paper_rustle(0.30, 0.55, 11)

# Loop start (matches loop end)
add(0.15, LOOP(), 1.0)

# Playful pizzicato/marimba bed through Shot A, stops before Mom's freeze in Shot B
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

# Shot A beats
add(0.6, paper_rustle(0.5, 0.14, 7))
add(A*0.30, paper_rustle(0.5, 0.24, 3))
add(A*0.45, paper_rustle(0.6, 0.22, 4))
add(A*0.62, paper_rustle(0.5, 0.20, 6))
add(A*0.36, swish(0.22, 400, 760, 0.22))    # Minho dashes
add(A*0.72, paper_rustle(0.8, 0.22, 21))    # Bori transformation
add(A*0.80, boop(380, 560, 0.16, 0.28))     # transformed Bori deadpan blink
add(A*0.90, bell_ting(0.45, 2093.0, 0.16))  # Minho arms-up sparkle
add(A*0.93, bell_ting(0.65, 2637.0, 0.30))  # Mochi's silver bell 'ting'

# Shot B beats (starts on Mom in the doorway)
add(A + B*0.12, boop(300, 420, 0.12, 0.22))
# silent freeze A+B*0.22 .. A+B*0.33
add(A + B*0.40, boop(320, 680, 0.18, 0.32)) # Mom's shocked push-in
add(A + B*0.56, boop(580, 880, 0.14, 0.30)) # small gag on Mom (nose/head/sleeve)
add(A + B*0.66, bell_ting(0.35, 1760.0, 0.22)) # hard cut to proud Minho

# Shot C beats
add(C0 + 0.3, warm_chord([261.63, 329.63, 392.00, 523.25], 2.5, 0.16))
add(C0 + 2.2, warm_chord([293.66, 369.99, 440.00, 587.33], 2.8, 0.18))  # hug swell
add(C0 + 2.8, bell_ting(0.55, 2093.0, 0.20))
add(C0 + 3.8, bell_ting(0.55, 2637.0, 0.22))
add(C0 + 5.8, paper_rustle(1.0, 0.14, 8))
add(max(0.0, DUR - 0.22), LOOP(), 1.0)  # loop end = start

# Normalize raw softly
peak = max((abs(x) for x in buf), default=1.0) or 1.0
scale = 0.88 / peak if peak > 0.88 else 1.0
out_path = "episodes/ep21/assets/ep21_sound_raw.wav"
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
