import math, os, random, struct, sys, wave

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 26.12
N = int(round(DUR * SR))
buf = [0.0] * N
rng = random.Random(1220)

def add(t0, samples, gain=1.0):
    i0 = int(round(t0 * SR))
    for k, s in enumerate(samples):
        idx = i0 + k
        if 0 <= idx < N:
            buf[idx] += s * gain

def soft_cotton(dur=0.26, f0=420.0, f1=210.0):
    # Soft freshly-folded cotton towel sweep (identical at 0.00s and end for seamless loop)
    n = int(dur * SR)
    out = []
    lp = 0.0
    r = random.Random(13)
    for i in range(n):
        u = i / n
        env = math.sin(math.pi * u) ** 1.35
        noise = r.uniform(-1.0, 1.0)
        fc = f0 + (f1 - f0) * u
        alpha = 1.0 - math.exp(-2.0 * math.pi * fc / SR)
        lp += alpha * (noise - lp)
        tone = 0.22 * math.sin(2 * math.pi * (240 + 55 * math.sin(math.pi * u)) * (i / SR))
        out.append((lp * 2.1 + tone) * env * 0.26)
    return out

def pizz(freq, dur=0.22, gain=0.16):
    n = int(dur * SR)
    out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-12.0 * t) * min(1.0, t / 0.004)
        s = math.sin(2 * math.pi * freq * t) + 0.35 * math.sin(4 * math.pi * freq * t) * math.exp(-10 * t)
        out.append(s * env * gain)
    return out

def marimba(freq, dur=0.28, gain=0.14):
    n = int(dur * SR)
    out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-9.5 * t) * min(1.0, t / 0.003)
        s = math.sin(2 * math.pi * freq * t) + 0.2 * math.sin(2 * math.pi * freq * 3.98 * t) * math.exp(-25 * t)
        out.append(s * env * gain)
    return out

def whoosh(dur=0.22, f0=320.0, f1=900.0, gain=0.24):
    n = int(dur * SR)
    out = []
    lp = 0.0
    for i in range(n):
        u = i / n
        env = math.sin(math.pi * u) ** 1.3
        fc = f0 + (f1 - f0) * u
        alpha = 1.0 - math.exp(-2.0 * math.pi * fc / SR)
        lp += alpha * (rng.uniform(-1, 1) - lp)
        out.append(lp * 2.0 * env * gain)
    return out

def boing_jump(f0=220.0, f1=540.0, dur=0.24, gain=0.24):
    n = int(dur * SR)
    out = []
    phase = 0.0
    for i in range(n):
        u = i / n
        f = f0 + (f1 - f0) * (u ** 0.7)
        phase += 2 * math.pi * f / SR
        env = math.sin(math.pi * u) ** 0.8 * math.exp(-2.5 * u)
        out.append(math.sin(phase) * env * gain)
    return out

def sock_plop(dur=0.14, gain=0.28):
    n = int(dur * SR)
    out = []
    phase = 0.0
    for i in range(n):
        u = i / n
        f = 340.0 * math.exp(-4.0 * u) + 110.0
        phase += 2 * math.pi * f / SR
        env = math.exp(-14.0 * u) * min(1.0, u * 18.0)
        out.append(math.sin(phase) * env * gain)
    return out

def bell_ting(dur=0.60, f=2637.0):
    n = int(dur * SR)
    out = []
    for i in range(n):
        t = i / SR
        env = math.exp(-6.8 * t) * min(1.0, t / 0.003)
        s = (math.sin(2 * math.pi * f * t)
             + 0.45 * math.sin(2 * math.pi * f * 2.01 * t) * math.exp(-5 * t)
             + 0.22 * math.sin(2 * math.pi * f * 3.03 * t) * math.exp(-9 * t))
        out.append(s * env * 0.30)
    return out

def hair_spring(dur=0.42, gain=0.28):
    n = int(dur * SR)
    out = []
    phase = 0.0
    for i in range(n):
        u = i / n
        f = 190.0 + 520.0 * (u ** 0.65) + 45.0 * math.sin(2 * math.pi * 18 * u)
        phase += 2 * math.pi * f / SR
        env = min(1.0, u * 12.0) * math.exp(-3.5 * u)
        out.append((math.sin(phase) + 0.3 * math.sin(2 * phase)) * env * gain)
    return out

def sparkle_chord(freqs, dur=0.75, gain=0.14):
    n = int(dur * SR)
    out = [0.0] * n
    for idx, f in enumerate(freqs):
        delay = int(idx * 0.055 * SR)
        for i in range(n - delay):
            t = i / SR
            env = math.exp(-4.2 * t) * min(1.0, t / 0.006)
            out[delay + i] += (math.sin(2 * math.pi * f * t) + 0.25 * math.sin(4 * math.pi * f * t) * math.exp(-8 * t)) * env * gain
    return out

def footstep(gain=0.13):
    n = int(0.08 * SR)
    out = []
    lp = 0.0
    for i in range(n):
        u = i / n
        lp += 0.08 * (rng.uniform(-1, 1) - lp)
        thump = math.sin(2 * math.pi * (120 - 50 * u) * (i / SR))
        env = math.exp(-16 * u) * min(1.0, u * 15)
        out.append((lp * 1.4 + thump * 0.7) * env * gain)
    return out

# 0.00s Loop start cotton sweep
add(0.00, soft_cotton(), 1.0)

# Gentle 115 BPM (beat = 0.5217s) upbeat comedy pizzicato & marimba (0.2s–14.8s, stops cleanly before 15.00s silent freeze!)
BEAT = 60.0 / 115.0
C_MAJ = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33, 659.25]
melody_a = [
    (0.20, 523.25), (0.72, 659.25), (1.24, 587.33), (1.76, 523.25),
    (2.28, 392.00), (2.80, 440.00), (3.32, 523.25),
    (4.00, 523.25), (4.35, 587.33), (4.70, 659.25), (5.05, 783.99),
    (5.55, 659.25), (5.90, 783.99), (6.25, 880.00), (6.75, 783.99),
    (7.20, 659.25), (7.60, 587.33),
    (8.20, 392.00), (8.95, 196.00), # low deadpan bassoon-ish note for Bori
    (10.10, 329.63), (10.65, 392.00), (11.20, 329.63),
    (13.20, 392.00), (13.72, 440.00), (14.24, 493.88),
]
for t, f in melody_a:
    add(t, marimba(f, 0.24, 0.11 if t < 4.0 else 0.14))
    add(t, pizz(f / 2.0, 0.18, 0.08))

# Shot A foley: mom pats laundry & footsteps out (1.4-3.2s)
for ft in [1.45, 1.95, 2.45, 2.95]:
    add(ft, footstep(0.14))
# Minho dives & tosses laundry (4.2-7.5s)
add(4.20, whoosh(0.24, 280, 880, 0.24))
add(4.95, boing_jump(240, 560, 0.24, 0.24))
add(5.75, whoosh(0.22, 340, 960, 0.24))
add(6.45, whoosh(0.24, 300, 1020, 0.26))
add(7.15, boing_jump(280, 640, 0.22, 0.22))
# Blue sock lands on Bori (8.25s) + deadpan low note (9.00s)
add(8.25, sock_plop(0.15, 0.30))
add(9.00, pizz(146.83, 0.35, 0.24))

# Shot B (10.04s - 20.08s)
# Mochi silver bell 'ting' right on the glint (B 2.0s = 12.04s)
add(12.04, bell_ting(0.65, 2637.0), 1.0)
# Mom walks back in (B 3.5-4.8s = 13.54-14.84s)
for ft in [13.55, 14.05, 14.55]:
    add(ft, footstep(0.13))

# *** COMPLETE SILENT FREEZE 15.00s - 15.65s (1-beat silent freeze before Mom's reaction!) ***
# Zero out 15.00s - 15.65s strictly so it is crisp dead silence
i_s0 = int(15.00 * SR)
i_s1 = int(15.65 * SR)
for i in range(i_s0, min(i_s1, N)):
    buf[i] = 0.0

# 15.68s Hair springs up + 16.65s yellow sock lands on Mom's head + shock chord
add(15.68, hair_spring(0.45, 0.30))
add(16.65, sock_plop(0.16, 0.34))
add(16.70, pizz(185.0, 0.45, 0.22))
add(16.74, pizz(138.59, 0.50, 0.20))

# 18.95s Proud superhero Minho mini fanfare (B 8.9-10.0s)
add(18.95, sparkle_chord([523.25, 659.25, 783.99, 1046.5], 0.75, 0.14))

# Shot C (20.08s - 26.12s): Warm melting moment & hug
add(20.60, sparkle_chord([523.25, 659.25, 783.99], 0.85, 0.13))
add(22.20, sparkle_chord([440.00, 523.25, 659.25, 880.00], 1.15, 0.14))
add(23.60, sparkle_chord([392.00, 493.88, 587.33, 783.99], 1.25, 0.14))
add(24.75, sparkle_chord([523.25, 659.25, 783.99, 1046.5], 1.00, 0.12))

# Loop end cotton sweep (matches 0.00s identically)
add(max(0.0, DUR - 0.28), soft_cotton(), 1.0)

# Write 16-bit PCM WAV
out_path = os.environ.get("SOUND_OUT", "ep13_sound_raw.wav")
peak = max((abs(x) for x in buf), default=1.0)
scale = 0.88 / max(peak, 1e-6)
with wave.open(out_path, "w") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SR)
    frames = bytearray()
    for s in buf:
        v = max(-32767, min(32767, int(round(s * scale * 32767))))
        frames += struct.pack("<h", v)
    wf.writeframes(frames)
print(f"Wrote {out_path} ({DUR:.2f}s)")
