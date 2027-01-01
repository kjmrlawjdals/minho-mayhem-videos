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
    if t >= 13.8:
        break
    f = notes[step % len(notes)]
    add(t, pizz(f, 0.22, 0.13))
    if step % 2 == 0:
        add(t + 0.20, marimba(f * 0.5, 0.26, 0.11))

# EP19 beats
add(0.6, paper_rustle(1.2, 0.16, 7))     # yarn ball rolling across floor
add(2.9, swish(0.22, 400, 760, 0.22))    # Minho dashes with yarn
add(3.9, swish(0.22, 460, 840, 0.22))
add(5.2, swish(0.24, 380, 820, 0.24))    # yarn strands fly across room
add(6.0, swish(0.22, 520, 900, 0.22))
add(6.6, paper_rustle(0.9, 0.22, 21))    # wrapping Bori in wool
add(8.5, boop(380, 560, 0.16, 0.28))     # Bori yarn burrito deadpan
add(9.3, bell_ting(0.45, 2093.0, 0.16))  # Minho arms-up sparkle
add(10.95, boop(300, 420, 0.12, 0.26))   # yarn ball bumps Mom's slipper
add(11.55, swish(0.22, 420, 820, 0.24))  # whip-pan to yarn fort
add(12.5, boop(380, 560, 0.16, 0.28))    # yarn-burrito Bori
add(12.95, bell_ting(0.65, 2637.0, 0.32))# Mochi's silver bell in the basket
add(14.0, swish(0.22, 820, 420, 0.24))   # whip back to Mom
# silent freeze 14.3 - 15.9
add(16.3, boop(320, 680, 0.18, 0.32))    # Mom's shocked push-in
add(17.6, boop(580, 880, 0.14, 0.30))    # yarn strand tickles nose
add(18.9, bell_ting(0.35, 1760.0, 0.22)) # cut to proud Minho with bracelet
add(19.8, warm_chord([261.63, 329.63, 392.00, 523.25], 2.5, 0.16))
add(21.2, warm_chord([293.66, 369.99, 440.00, 587.33], 2.8, 0.18))  # hug swell
add(21.8, bell_ting(0.55, 2093.0, 0.20))
add(22.6, bell_ting(0.55, 2637.0, 0.22))
add(23.7, paper_rustle(1.4, 0.16, 8))    # yarn ball rolling to camera
add(max(0.0, DUR - 0.22), box_tuk(), 1.0)  # loop end 'tok' = start

# Normalize raw softly
peak = max((abs(x) for x in buf), default=1.0) or 1.0
scale = 0.88 / peak if peak > 0.88 else 1.0
out_path = "episodes/ep19/assets/ep19_sound_raw.wav"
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
