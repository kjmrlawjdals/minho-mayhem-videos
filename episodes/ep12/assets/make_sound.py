import math, os, random, struct, sys, wave

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 26.12
N = int(round(DUR * SR))
buf = [0.0] * N
rng = random.Random(1219)

def add(t0, samples, gain=1.0):
    i0 = int(round(t0 * SR))
    for k, s in enumerate(samples):
        idx = i0 + k
        if 0 <= idx < N:
            buf[idx] += s * gain

def soft_whoosh(dur=0.28, f0=380.0, f1=190.0):
    # Soft cozy blanket sweep (used identically at start and end for seamless loop)
    n = int(dur * SR)
    out = []
    lp = 0.0
    r = random.Random(42)
    for i in range(n):
        u = i / n
        env = math.sin(math.pi * u) ** 1.4
        noise = r.uniform(-1.0, 1.0)
        fc = f0 + (f1 - f0) * u
        alpha = 1.0 - math.exp(-2.0 * math.pi * fc / SR)
        lp += alpha * (noise - lp)
        tone = 0.25 * math.sin(2 * math.pi * (220 + 60 * math.sin(math.pi * u)) * (i / SR))
        out.append((lp * 2.2 + tone) * env * 0.28)
    return out

def poof(dur=0.18, f=130.0):
    n = int(dur * SR)
    out = []
    lp = 0.0
    for i in range(n):
        u = i / n
        env = math.exp(-8.0 * u) * math.sin(min(1.0, u * 12.0) * math.pi / 2)
        noise = rng.uniform(-1.0, 1.0)
        lp += 0.06 * (noise - lp)
        thump = math.sin(2 * math.pi * f * (1.0 - 0.5 * u) * (i / SR))
        out.append((lp * 1.8 + thump * 0.55) * env * 0.34)
    return out

def bell_ting(dur=0.55, f=2637.0):
    # Mochi silver bell 'ting'
    n = int(dur * SR)
    out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-7.5 * t) * min(1.0, t / 0.004)
        s = (math.sin(2 * math.pi * f * t)
             + 0.45 * math.sin(2 * math.pi * f * 2.01 * t) * math.exp(-5 * t)
             + 0.22 * math.sin(2 * math.pi * f * 3.03 * t) * math.exp(-9 * t))
        out.append(s * env * 0.28)
    return out

def boing_shock(dur=0.45):
    # Comical hair-stand-up static boing
    n = int(dur * SR)
    out = []
    ph = 0.0
    for i in range(n):
        u = i / n
        f = 210.0 + 520.0 * (u ** 0.7) + 45.0 * math.sin(2 * math.pi * 18.0 * u)
        ph += 2 * math.pi * f / SR
        env = math.exp(-4.2 * u) * min(1.0, u * 25.0)
        out.append((math.sin(ph) + 0.3 * math.sin(2 * ph)) * env * 0.30)
    return out

def sparkle(dur=0.65, notes=(1046.5, 1318.5, 1568.0, 2093.0)):
    n = int(dur * SR)
    out = [0.0] * n
    for idx, f in enumerate(notes):
        off = int(idx * 0.07 * SR)
        for i in range(n - off):
            t = i / SR
            env = math.exp(-8.0 * t) * min(1.0, t / 0.005)
            out[off + i] += math.sin(2 * math.pi * f * t) * env * 0.14
    return out

def pluck(f, dur=0.22, gain=0.12):
    n = int(dur * SR)
    out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-10.5 * t) * min(1.0, t / 0.006)
        s = math.sin(2 * math.pi * f * t) + 0.3 * math.sin(4 * math.pi * f * t) * math.exp(-6 * t)
        out.append(s * env * gain)
    return out

# Background playful 115 BPM music (pauses during silent freeze 15.05-15.72)
BEAT = 60.0 / 115.0
# Cozy warm C major / F major / G major playful progression
melody = [
    523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880.00, 698.46,
    523.25, 659.25, 783.99, 1046.5, 783.99, 659.25, 587.33, 523.25,
]
bass = [261.63, 261.63, 196.00, 196.00, 174.61, 174.61, 196.00, 196.00]
t = 0.25
step = 0
while t < DUR - 0.35:
    # Mute music during silent 1-beat freeze before Mom's shock
    if not (14.95 <= t <= 15.80):
        # Softer during peaceful nap opening (0-2.1s) and warm hug (20.1-25.6s)
        g = 0.08 if (t < 2.1 or t > 20.1) else 0.13
        add(t, pluck(melody[step % len(melody)], 0.26, g))
        if step % 2 == 0:
            add(t, pluck(bass[(step // 2) % len(bass)], 0.32, g * 0.85))
    t += BEAT * 0.5
    step += 1

# Exact loop sound: identical cozy blanket whoosh at start and end
loop_sfx = soft_whoosh(0.28, 380.0, 190.0)
add(0.04, loop_sfx, 1.0)
add(DUR - 0.30, loop_sfx, 1.0)

# Shot A sound effects (0.0 - 10.04s)
add(2.35, poof(0.14, 180.0), 0.55)  # Minho tiptoe in
add(4.15, poof(0.18, 150.0), 0.90)  # First pillow toss
add(5.05, poof(0.20, 130.0), 1.00)  # Big duvet leap
add(5.95, poof(0.18, 145.0), 0.95)  # Pile higher
add(6.85, poof(0.22, 120.0), 1.00)  # Final mountain poof
add(8.20, soft_whoosh(0.22, 420.0, 220.0), 0.80)  # Plaid blanket flutters onto Bori
add(8.60, poof(0.16, 110.0), 0.70)  # Lands on Bori head

# Shot B sound effects (10.04 - 20.08s; raw B trimmed from 1.00s)
add(11.20, bell_ting(0.55, 2637.0), 1.0)  # Mochi silver bell 'ting' in wicker basket
# 15.10 - 15.70s: COMPLETE SILENCE (hard-zeroed below!)
add(15.76, boing_shock(0.45), 1.0)  # Hair shoots straight up!
add(17.10, sparkle(0.35, (1568.0, 2093.0)), 0.55)  # Feather lands gently on nose
add(19.15, poof(0.15, 210.0), 0.65)  # Proud Minho cut

# Shot C sound effects (20.08 - 26.12s)
add(22.15, sparkle(0.75, (783.99, 1046.5, 1318.5, 1568.0)), 0.90)  # Warm hug + star glint
add(23.50, sparkle(0.60, (1046.5, 1318.5, 1568.0)), 0.70)

# Enforce pure silence in the 1-beat freeze window (15.10s to 15.70s)
s0, s1 = int(15.10 * SR), int(15.70 * SR)
fade = int(0.03 * SR)
for i in range(fade):
    buf[s0 - fade + i] *= (fade - i) / fade
    buf[s1 + i] *= i / fade
for i in range(s0, s1):
    buf[i] = 0.0

# Soft clip and write 16-bit mono WAV
out_path = os.environ.get("SOUND_OUT", "ep12_sound_raw.wav")
with wave.open(out_path, "wb") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    frames = bytearray()
    for x in buf:
        y = max(-0.98, min(0.98, math.tanh(x * 1.15)))
        frames += struct.pack("<h", int(round(y * 32767)))
    wf.writeframes(frames)
print(f"Wrote {out_path} ({DUR:.2f}s, {N} samples)")
