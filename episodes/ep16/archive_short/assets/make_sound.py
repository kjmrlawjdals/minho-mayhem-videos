import math, os, random, struct, sys, wave
SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 11.38
N = int(round(DUR * SR))
buf = [0.0] * N
rng = random.Random(1623)

def add(t0, samples, gain=1.0):
    i0 = int(round(t0 * SR))
    for k, s in enumerate(samples):
        idx = i0 + k
        if 0 <= idx < N:
            buf[idx] += s * gain

def bowl_pat(dur=0.16, gain=0.45):
    # ceramic bowl '톡' pat (identical at start and end for loop)
    n = int(dur * SR); out = []; r = random.Random(5); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.3 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*540*t)*math.exp(-32*t) + 0.5*math.sin(2*math.pi*1280*t)*math.exp(-50*t) + lp*0.5*math.exp(-60*t)
        out.append(s * gain)
    return out

def pop(gain=0.25, f=900.0):
    n = int(0.05 * SR); out = []; r = random.Random(int(f)); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.5 * (r.uniform(-1, 1) - lp)
        out.append((lp*1.2 + math.sin(2*math.pi*f*t)*0.6) * math.exp(-90*t) * gain)
    return out

def burst(dur=0.9, gain=0.5):
    # popcorn fountain: rising whoosh + crackle pops
    n = int(dur * SR); out = [0.0]*n; lp = 0.0
    for i in range(n):
        u = i / n
        lp += 0.12 * (rng.uniform(-1, 1) - lp)
        out[i] = lp * math.sin(math.pi*u)**1.2 * gain
    r2 = random.Random(99)
    for k in range(26):
        st = int(r2.uniform(0.05, dur-0.05) * SR)
        f = r2.uniform(700, 1800)
        for i in range(int(0.04*SR)):
            if st + i < n:
                t = i / SR
                out[st+i] += math.sin(2*math.pi*f*t) * math.exp(-110*t) * 0.22 * gain
    return out

def rain(dur=1.2, gain=0.35):
    n = int(dur * SR); out = [0.0]*n
    r2 = random.Random(77)
    for k in range(40):
        st = int(r2.uniform(0, dur-0.05) * SR)
        f = r2.uniform(500, 1400)
        for i in range(int(0.035*SR)):
            if st + i < n:
                t = i / SR
                out[st+i] += (math.sin(2*math.pi*f*t)) * math.exp(-120*t) * 0.25 * gain * (1 - st/n*0.6)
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

def boing(f=240, dur=0.3, gain=0.25):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        fm = f * (1 + 0.32 * math.sin(2 * math.pi * 15 * t) * math.exp(-t / 0.18))
        out.append(math.sin(2 * math.pi * fm * t) * math.exp(-9*t) * min(1, t/0.004) * gain)
    return out

# final edit: source 0-6.46 kept, 6.46-7.12 dissolve removed, 7.12-12.04 -> minus 0.66
add(0.00, bowl_pat(), 1.0)
for t, f in [(0.20, 523.25), (0.60, 659.25), (1.00, 587.33), (1.40, 523.25), (1.80, 659.25)]:
    add(t, marimba(f, 0.24, 0.11)); add(t, pizz(f/2, 0.18, 0.08))
add(2.25, boing(260, 0.28, 0.22))           # Minho bounces up
add(2.85, pop(0.3, 1100))                    # grabs one popcorn
add(3.00, burst(0.9, 0.55))                  # popcorn fountain bursts
for tt, fq in [(3.1, 659.25), (3.4, 783.99), (3.7, 987.77)]:
    add(tt, marimba(fq, 0.2, 0.12))
add(3.95, rain(1.3, 0.5))                    # popcorn rains down
add(5.05, pop(0.28, 800)); add(5.25, pop(0.22, 950))   # pieces land on Bori
add(5.55, pizz(146.83, 0.35, 0.24))          # Bori deadpan
add(5.30, bell_ting(), 0.9)                 # Mochi on bookshelf
# silent freeze 6.10-6.46 (before reaction)
add(6.50, hair_spring(0.45, 0.30))           # close-up: ponytail shoots up, mouth O (source 7.15)
add(7.05, pop(0.35, 700))                    # popcorn lands on mom's head (source ~7.7)
add(7.10, pizz(185.0, 0.45, 0.22)); add(7.14, pizz(138.59, 0.50, 0.20))
add(8.55, sparkle_chord([523.25, 659.25, 783.99], 0.85, 0.13))   # Minho offers popcorn
add(9.20, sparkle_chord([440.00, 523.25, 659.25, 880.00], 1.1, 0.14))  # hug
add(10.55, bowl_pat(gain=0.5), 1.0)
add(max(0.0, DUR - 0.16), bowl_pat(), 1.0)

i_s0 = int(6.10 * SR); i_s1 = int(6.46 * SR)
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
