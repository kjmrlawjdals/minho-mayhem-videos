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

# Loop start 'tuk' (matches loop end at DUR - 0.22)
add(0.15, box_tuk(), 1.0)

# Playful pizzicato/marimba bed (0.4s - 12.6s, stops right before Mom's silent freeze!)
notes = [523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880.0, 783.99]
for step in range(30):
    t = 0.45 + step * 0.40
    if t >= 14.5:
        break
    f = notes[step % len(notes)]
    add(t, pizz(f, 0.22, 0.13))
    if step % 2 == 0:
        add(t + 0.20, marimba(f * 0.5, 0.26, 0.11))

# Shot A beats (0-10.04s)
add(1.5, paper_rustle(0.32, 0.20, 11))   # Mom tying ribbon
add(3.8, swish(0.24, 380, 720, 0.22))    # Minho pops up behind sofa
add(4.0, bell_ting(0.45, 2093.0, 0.18))  # Sparkling eyes chime
add(5.0, paper_rustle(0.42, 0.28, 22))   # Wrapping cushion
add(6.1, swish(0.22, 460, 880, 0.24))    # Flying red ribbon
add(6.8, paper_rustle(0.40, 0.28, 33))   # Wrapping furniture
add(7.4, bell_ting(0.65, 2637.0, 0.32))  # Mochi silver bell 'ting' on shelf!
add(8.4, boop(380, 560, 0.16, 0.30))     # Bori deadpan bow-tie reveal

# Shot B v3 beats (10.04s - 20.08s)
add(10.6, paper_rustle(0.20, 0.14, 5))   # Mom's step on ribbon
add(12.0, swish(0.22, 420, 820, 0.24))   # whip-pan to wrapped room
add(12.7, paper_rustle(0.42, 0.26, 44))  # ribbon roll rustle in room
add(13.4, boop(380, 560, 0.16, 0.28))    # wrapped Bori deadpan
add(14.6, swish(0.22, 820, 420, 0.24))   # whip back to Mom
# Silent freeze beat: 14.9s - 16.3s
add(16.45, boop(320, 680, 0.18, 0.32))   # Mom shocked push-in pop
add(17.95, boop(580, 880, 0.14, 0.36))   # Ribbon lands on Mom's nose
add(19.10, bell_ting(0.35, 1760.0, 0.22))# Hard cut to proud Minho

# Shot C beats (20.08s - end)
add(20.3, warm_chord([261.63, 329.63, 392.00, 523.25], 2.5, 0.16))
add(23.0, warm_chord([293.66, 369.99, 440.00, 587.33], 2.8, 0.18))
add(23.4, bell_ting(0.55, 2093.0, 0.20))
add(24.2, bell_ting(0.55, 2637.0, 0.22))
add(max(0.0, DUR - 0.22), box_tuk(), 1.0)

# Normalize raw softly
peak = max((abs(x) for x in buf), default=1.0) or 1.0
scale = 0.88 / peak if peak > 0.88 else 1.0
out_path = "episodes/ep18/assets/ep18_sound_raw.wav"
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
