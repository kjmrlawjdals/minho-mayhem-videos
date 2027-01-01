# EP14 "방금 물걸레질 끝낸 바닥 (Mom JUST Mopped the Floor)" 사운드
import numpy as np, wave, sys, os
SR = 44100
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 11.67
N = int(SR * DUR)
rng = np.random.default_rng(14)
mus = np.zeros((N, 2))
sfx = np.zeros((N, 2))
def add(buf, t, sig, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= N: return
    if i < 0:
        sig = sig[-i:]
        i = 0
    s = sig[:max(0, min(len(sig), N - i))] * g
    l = np.sqrt((1 - pan) / 2)
    r = np.sqrt((1 + pan) / 2)
    buf[i:i+len(s), 0] += s * l
    buf[i:i+len(s), 1] += s * r
def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)
def tone(f, dur, d=0.3, harm=((1, 1),), a=0.004):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = sum(g * np.sin(2 * np.pi * f * h * t) for h, g in harm)
    return s * env(n, a, d)
def marimba(f, dur=0.45): return tone(f, dur, 0.16, ((1, 1), (4, 0.22), (10, 0.04)))
def pizz(f, dur=0.32): return tone(f, dur, 0.08, ((1, 1), (2, 0.45), (3, 0.2)))
def uke(f, dur=0.5): return tone(f, dur, 0.20, ((1, 1), (2, 0.55), (3, 0.25), (5, 0.08)))
def glock(f, dur=1.0): return tone(f, dur, 0.42, ((1, 1), (2.76, 0.28), (5.4, 0.08)), 0.002)
def noise(dur): return rng.standard_normal(int(dur * SR))
def lp(x, a):
    y = np.copy(x)
    for i in range(1, len(y)): y[i] = y[i-1] + a * (x[i] - y[i-1])
    return y
def sweep(f0, f1, dur, shape=((1, 1),)):
    n = int(dur * SR)
    f = np.geomspace(f0, f1, n)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = sum(g * np.sin(h * ph) for h, g in shape)
    e = np.minimum(1, np.arange(n) / (0.01 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.03 * SR))
    return s * e
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def mop_swish(dur=0.55):
    n = int(dur * SR)
    x = lp(noise(dur), 0.14) - lp(noise(dur), 0.03)
    w = np.sin(np.pi * np.arange(n) / n) ** 1.3
    squeak = sweep(680, 920, dur, ((1, 0.08),)) * w
    return (x * w * 0.85 + squeak)
def wet_slide(dur=0.65):
    n = int(dur * SR)
    x = lp(noise(dur), 0.18) - lp(noise(dur), 0.04)
    w = np.sin(np.pi * np.arange(n) / n)
    gl = sweep(340, 1150, dur, ((1, 0.22), (2, 0.06))) * w
    return x * w * 0.75 + gl
def sparkle(f=2400): return tone(f, 0.45, 0.14, ((1, 1), (2.5, 0.35)), 0.002) * 0.22
def bell(): return tone(2750, 0.85, 0.32, ((1, 1), (2.4, 0.38), (4.1, 0.18)), 0.001) * 0.32
def step(): return lp(noise(0.07), 0.06) * env(int(0.07 * SR), 0.002, 0.018) * 1.1
def gasp():
    n = int(0.32 * SR)
    return (lp(noise(0.32), 0.22) - lp(noise(0.32), 0.05)) * np.linspace(0.1, 0.9, n) * np.exp(-np.arange(n)/(0.18*SR)) * 0.55
def boing(f=240):
    n = int(0.42 * SR)
    t = np.arange(n) / SR
    fm = f * (1 + 0.32 * np.sin(2 * np.pi * 15 * t) * np.exp(-t / 0.18))
    return np.sin(2 * np.pi * np.cumsum(fm) / SR) * env(n, 0.003, 0.14) * 0.42
def tuba_hum(f, dur): return tone(f, dur, dur * 0.8, ((1, 1), (2, 0.45), (3, 0.25)), 0.015) * 0.28
MOP_SAMPLE = mop_swish(0.65)
add(sfx, 0.00, MOP_SAMPLE, pan=-0.1, g=0.85)
add(sfx, 0.72, mop_swish(0.50), pan=0.1, g=0.65)
add(sfx, 0.35, sparkle(2200), pan=0.2, g=0.6)
add(sfx, 1.15, sparkle(2600), pan=-0.15, g=0.6)
for t, m in [(0.15, 72), (0.45, 76), (0.75, 79), (1.05, 84), (1.35, 79)]: add(mus, t, pizz(midi(m)), pan=0.05, g=0.22)
for t, p in [(1.70, -0.2), (1.92, 0.15), (2.12, -0.1)]: add(sfx, t, step(), pan=p, g=0.65)
add(sfx, 2.28, wet_slide(0.85), pan=0.1, g=0.85)
add(sfx, 3.15, wet_slide(0.60), pan=-0.15, g=0.75)
add(sfx, 2.65, sparkle(2500), pan=0.25, g=0.55)
add(sfx, 3.35, sparkle(2900), pan=-0.2, g=0.55)
for t, m in [(1.68, 72), (1.90, 74), (2.12, 76), (2.34, 79), (2.56, 81), (2.80, 84), (3.08, 79), (3.36, 84), (3.60, 88)]: add(mus, t, marimba(midi(m), 0.32), pan=-0.05, g=0.28)
add(sfx, 3.92, wet_slide(0.70), pan=0.15, g=0.70)
add(sfx, 4.22, bell(), pan=-0.45, g=1.0)
for t, m in [(3.88, 79), (4.16, 84), (4.44, 86), (4.68, 88)]: add(mus, t, marimba(midi(m), 0.25), pan=0.05, g=0.25)
add(sfx, 5.38, gasp(), pan=0.0, g=0.95)
add(sfx, 5.46, boing(260), pan=0.0, g=0.80)
add(sfx, 5.82, sparkle(2800), pan=-0.1, g=0.65)
add(sfx, 6.02, bell(), pan=-0.35, g=0.45)
add(sfx, 6.40, wet_slide(0.72), pan=0.2, g=0.72)
add(mus, 6.45, tuba_hum(midi(48), 0.45), pan=0.1, g=0.55)
add(mus, 6.92, tuba_hum(midi(43), 0.40), pan=-0.1, g=0.50)
add(sfx, 7.25, sparkle(2300), pan=0.0, g=0.65)
add(sfx, 7.25, marimba(midi(76), 0.35), pan=0.0, g=0.30)
add(sfx, 7.45, marimba(midi(79), 0.35), pan=0.0, g=0.30)
for t, chord in [(7.75, [60, 64, 67, 72]), (8.45, [65, 69, 72, 77]), (9.15, [67, 71, 74, 79]), (9.65, [60, 64, 67, 72])]:
    for idx, m in enumerate(chord): add(mus, t + idx * 0.035, uke(midi(m), 0.75), pan=(idx - 1.5) * 0.12, g=0.22)
add(mus, 8.95, glock(midi(84), 0.8), pan=0.15, g=0.26)
add(mus, 9.35, glock(midi(88), 0.8), pan=-0.15, g=0.28)
add(mus, 9.75, glock(midi(91), 0.9), pan=0.0, g=0.28)
add(sfx, 9.45, sparkle(2600), pan=0.1, g=0.55)
add(sfx, 10.35, mop_swish(0.55), pan=-0.1, g=0.70)
add(sfx, DUR - 0.62, MOP_SAMPLE, pan=-0.1, g=0.85)
add(sfx, 10.90, sparkle(2400), pan=0.15, g=0.55)
mix = mus * 0.75 + sfx * 0.95
s0, s1 = int(4.86 * SR), int(5.37 * SR)
fade = int(0.015 * SR)
mix[s0-fade:s0] *= np.linspace(1, 0, fade)[:, None]
mix[s0:s1] = 0.0
mix[s1:s1+fade] *= np.linspace(0, 1, fade)[:, None]
peak = np.max(np.abs(mix)) + 1e-9
mix = np.clip(mix / max(peak, 0.95) * 0.9, -1, 1)
out_path = os.environ.get("SOUND_OUT", "assets/ep14_sound_raw.wav")
with wave.open(out_path, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
print(f"Wrote {out_path} ({DUR:.2f}s, silence 4.86-5.37s)")
