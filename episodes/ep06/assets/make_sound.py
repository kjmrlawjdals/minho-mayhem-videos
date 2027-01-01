
import numpy as np, wave
SR=44100
import sys
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 26.2; N=int(SR*DUR)
rng=np.random.default_rng(2)
mus=np.zeros((N,2)); sfx=np.zeros((N,2))
def add(buf,t,sig,pan=0.0,g=1.0):
    i=int(t*SR); s=sig[:max(0,min(len(sig),N-i))]*g
    l=np.sqrt((1-pan)/2); r=np.sqrt((1+pan)/2)
    buf[i:i+len(s),0]+=s*l; buf[i:i+len(s),1]+=s*r
def env(n,a=0.005,d=0.3):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/d); return e
def tone(f,dur,d=0.3,harm=((1,1),),a=0.004):
    n=int(dur*SR); t=np.arange(n)/SR
    s=sum(g*np.sin(2*np.pi*f*h*t) for h,g in harm); return s*env(n,a,d)
def marimba(f,dur=0.5): return tone(f,dur,0.18,((1,1),(4,0.25),(10,0.05)))
def pizz(f,dur=0.35): return tone(f,dur,0.09,((1,1),(2,0.5),(3,0.25)))
def uke(f,dur=0.4): return tone(f,dur,0.15,((1,1),(2,0.6),(3,0.3),(5,0.1)))
def glock(f,dur=1.2): return tone(f,dur,0.5,((1,1),(2.76,0.3),(5.4,0.1)),0.002)
def noise(dur): return rng.standard_normal(int(dur*SR))
def lp(x,a): 
    y=np.copy(x)
    for i in range(1,len(y)): y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y
def sweep(f0,f1,dur,shape=((1,1),),d=None):
    n=int(dur*SR); f=np.geomspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    s=sum(g*np.sin(h*ph) for h,g in shape)
    e=np.minimum(1,np.arange(n)/(0.01*SR))*np.minimum(1,(n-np.arange(n))/(0.03*SR))
    return s*e
def midi(m): return 440*2**((m-69)/12)
# --- sfx primitives
def fwip():  # pump stroke squeak (loop sound)
    a=sweep(300,900,0.16,((1,1),(2,0.4)))*0.5
    b=lp(noise(0.16),0.3)*env(int(0.16*SR),0.01,0.06)*0.3
    return a+b
def stretch(): return sweep(500,1400,0.35,((1,1),(3,0.2)))*0.18*np.hanning(int(0.35*SR))
def boing(f=220): 
    n=int(0.45*SR); t=np.arange(n)/SR; fm=f*(1+0.35*np.sin(2*np.pi*14*t)*np.exp(-t/0.2))
    return np.sin(2*np.pi*np.cumsum(fm)/SR)*env(n,0.003,0.15)*0.5
def zipup(): return (sweep(200,2400,0.7,((1,1),(2,0.3)))*0.25 + lp(noise(0.7),0.15)*0.25)*np.linspace(1,0.2,int(0.7*SR))
def whoosh(dur=0.45): 
    n=int(dur*SR); x=lp(noise(dur),0.08); return x*np.hanning(n)*0.9
def bell(): return tone(2600,0.9,0.35,((1,1),(2.4,0.4),(4.1,0.2)),0.001)*0.25
def click(): return lp(noise(0.03),0.6)*env(int(0.03*SR),0.0005,0.006)*0.8
def step(): return lp(noise(0.08),0.05)*env(int(0.08*SR),0.002,0.02)*1.2
def inhale(): n=int(0.45*SR); return lp(noise(0.45),0.2)*np.linspace(0.05,0.5,n)*0.4
def rumble(dur=2.2):
    n=int(dur*SR); x=lp(noise(dur),0.02)*3; return x*np.minimum(1,np.arange(n)/(0.1*SR))*np.exp(-np.arange(n)/SR/1.2)*0.6
def flutter(dur=0.8):
    n=int(dur*SR); t=np.arange(n)/SR; return lp(noise(dur),0.25)*(0.5+0.5*np.sin(2*np.pi*18*t))*np.hanning(n)*0.25
def crackle(dur=2.0):
    x=np.zeros(int(dur*SR))
    for _ in range(90): 
        i=rng.integers(0,len(x)-200); x[i:i+120]+=rng.standard_normal(120)*np.exp(-np.arange(120)/20)*rng.uniform(0.2,0.7)
    return x*np.linspace(0.3,1,len(x))*0.5
def slide(f0,f1,dur): n=int(dur*SR); return sweep(f0,f1,dur,((1,1),(2,0.08)))*0.22*np.minimum(1,np.arange(n)/(0.05*SR))
def squeaky(): return np.concatenate([sweep(900,1300,0.12,((1,1),(2,0.5))),sweep(1300,800,0.14,((1,1),(2,0.5)))])*0.35
def tuba_hum(f,dur): return tone(f,dur,dur,((1,1),(2,0.5),(3,0.3)),0.02)*0.25
# --- music: 115 BPM groove, sections
B=60/115
prog=[(48,[60,64,67]),(53,[60,65,69]),(55,[59,62,67]),(48,[60,64,67])]
def groove(t0,t1,g=1.0,tiptoe=False):
    t=t0; k=0
    while t<t1-0.05:
        bar=int(k/8)%4; root,ch=prog[bar]; beat=k%8
        if beat in (0,4): add(mus,t,pizz(midi(root-12),0.4),0,0.55*g)
        if beat in (2,6): add(mus,t,pizz(midi(root-5),0.35),0,0.4*g)
        if not tiptoe:
            if beat in (1,3,5,7): add(mus,t,uke(midi(ch[0]),0.3)+uke(midi(ch[1]),0.3)+uke(midi(ch[2]),0.3),0.3,0.12*g)
            mel=[ch[2]+12,ch[1]+12,ch[2]+12,ch[0]+12+12 if beat==6 else ch[1]+12][beat%4]
            if beat in (0,3,4,6): add(mus,t,marimba(midi(mel),0.5),-0.3,0.25*g)
        else:
            add(mus,t,marimba(midi(ch[beat%3]+12),0.25),-0.2,0.18*g)
        t+=B/2; k+=1

def tak(): 
    n=int(0.18*SR); t=np.arange(n)/SR
    ring=(np.sin(2*np.pi*1850*t)+0.6*np.sin(2*np.pi*3120*t)+0.3*np.sin(2*np.pi*4700*t))*np.exp(-t/0.05)*0.35
    return ring+click()[:n].sum()*0+np.pad(click(),(0,max(0,n-len(click()))))[:n]
def jingle():
    x=noise(0.12); y=x-lp(x,0.5); return y*env(len(y),0.002,0.04)*0.25
def rustle(dur=0.3):
    n=int(dur*SR); x=noise(dur); y=x-lp(x,0.3)
    return y*np.abs(np.sin(np.linspace(0,np.pi*5,n)))*np.hanning(n)*0.35
def fanwhir(dur):
    n=int(dur*SR); t=np.arange(n)/SR; x=lp(noise(dur),0.05)*2*(0.7+0.3*np.sin(2*np.pi*22*t))
    return x*np.minimum(1,t/0.6)*np.minimum(1,(dur-t)/0.4)*0.5
def sneeze():
    a=inhale()*1.2
    b=lp(noise(0.5),0.4)*env(int(0.5*SR),0.002,0.12)*1.2
    return np.concatenate([a,np.zeros(int(0.12*SR)),b])
def roll(dur=1.4):
    n=int(dur*SR); t=np.arange(n)/SR; x=lp(noise(dur),0.03)*(0.6+0.4*np.sin(2*np.pi*9*t))*np.exp(-t/0.9)
    return x*0.9
def hum(t0):
    for i,m in enumerate([67,69,71,72,71,69]): add(mus,t0+i*B/2,tone(midi(m),0.3,0.25,((1,1),(2,0.2)),0.03),0,0.18)

# ----- reused from EP5
def towel(): n=int(0.6*SR); return lp(noise(0.6),0.1)*np.hanning(n)*0.35   # from EP4
def arp_up(t0):   # from EP4 (crane)
    for i,m in enumerate([60,64,67,72,76,79,84]): add(mus,t0+i*0.3,glock(midi(m)),0,0.16)
def bpop():  # soap-bubble pop (LOOP SOUND: first and last, same sample)
    n=int(0.22*SR); t=np.arange(n)/SR
    x=noise(0.22); hi=x-lp(x,0.35)
    crack=hi*np.exp(-t/0.006)*1.4
    blip=np.sin(2*np.pi*np.cumsum(1500*np.exp(-t/0.05)+600)/SR)*np.exp(-t/0.045)*0.8
    thump=np.sin(2*np.pi*(160+120*np.exp(-t/0.02))*t)*np.exp(-t/0.05)*0.5
    return crack+blip+thump
def float_trill(t0,dur=0.8):  # 방울 둥실
    for i,m in enumerate([84,88,91,88,93,96]): add(sfx,t0+i*dur/6,tone(midi(m),0.35,0.2,((1,1),(2,0.15)),0.02)*0.18,0.2*np.sin(i))
def sleigh(): # 겨울 방울 (offbeat)
    x=noise(0.16); y=x-lp(x,0.6); n=len(y); t=np.arange(n)/SR
    return y*np.exp(-t/0.05)*(1+0.5*np.sin(2*np.pi*55*t))*0.16
def groove5(t0,t1,g=1.0,tiptoe=False,bells=True):
    groove(t0,t1,g,tiptoe)
    if bells and not tiptoe:
        t=t0+B/2
        while t<t1-0.05: add(mus,t,sleigh(),0.35,g); t+=B
def mom_hum(t0):   # 콧노래 마림바
    for i,m in enumerate([72,74,76,79,76,74,72,74]): add(mus,t0+i*B/2,marimba(midi(m),0.45),-0.1,0.26)
def blow(dur=0.7):  # 후~
    n=int(dur*SR); x=noise(dur); y=lp(x-lp(x,0.08),0.4)
    return y*np.minimum(1,np.arange(n)/(0.12*SR))*np.linspace(1,0.6,n)*np.minimum(1,(n-np.arange(n))/(0.1*SR))*0.5
def duck(): # 고무오리 삑
    n=int(0.22*SR); t=np.arange(n)/SR; f=1150+250*np.sin(2*np.pi*4*t)
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.5+np.sin(2*np.pi*np.cumsum(f*2)/SR)*0.3
    return lp(s,0.35)*np.minimum(1,t/0.01)*np.minimum(1,(0.22-t)/0.04)*0.35

# ===== EP6 "별 스티커 대소동" — 실제 프레임 기준 큐 (2026-12-12 19:4x KST 확정)
# 타임라인: A 0–10.70 → 10.45 hblur 휩(0.25) → B 0–11.04 (O=10.45, 끝 21.49) → C 하드컷 21.49 → C 0–3.60 (끝 25.09)
# A 컷: 2.21 민호 등 붙이기 / 3.5 별 램프 아이디어 / 4.21 벽 / 5.95~6.15 휩 / 6.25 크레인 탑뷰 / 8.83 모찌 창
# B 컷: 0–2.25 복도 / 2.25 문 열림, 엄마 ~2.9 정지 / 4.375 클로즈업, 별 4.48 낙하→5.05 이마 / 5.95 포니테일 / 6.9 보리, 7.15 반짝 / 9.05 휩→민호 별 / 10.3 훈장 포옹
# C: 별 렌즈 덮음 2.93
O=10.45; C0=21.49
def peel(dur=0.16):   # 찌익: sticker peel
    n=int(dur*SR); x=noise(dur); y=x-lp(x,0.4); t=np.arange(n)/SR
    return y*(0.6+0.4*np.sin(2*np.pi*90*t))*np.linspace(0.3,1,n)*np.minimum(1,(n-np.arange(n))/(0.01*SR))*0.35
def pat(g=1.0):        # 톡: palm pat on sticker
    n=int(0.12*SR); t=np.arange(n)/SR
    thump=np.sin(2*np.pi*(180+140*np.exp(-t/0.015))*t)*np.exp(-t/0.035)
    return (thump*0.8+click()[:n].sum()*0+np.pad(click(),(0,max(0,n-len(click()))))[:n]*0.6)*g
def chak():            # 착 = 짧은 찌익 + 톡 (LOOP SOUND: first and last, same sample)
    a=peel(0.09); b=pat(1.0); out=np.zeros(len(a)+len(b)-int(0.02*SR)); out[:len(a)]+=a; out[len(a)-int(0.02*SR):]+=b
    sp=tone(3400,0.35,0.12,((1,1),(2.1,0.3)),0.001)*0.18; out2=np.zeros(max(len(out),len(a)+len(sp))); out2[:len(out)]+=out; out2[len(a):len(a)+len(sp)]+=sp
    return out2
CHAK=chak()
def twinkle(g=0.2): return tone(3200,0.6,0.25,((1,1),(2,0.3)),0.001)*g
def creak(dur=0.5):
    n=int(dur*SR); t=np.arange(n)/SR; f=220+60*np.sin(2*np.pi*2*t)
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(np.sin(2*np.pi*31*t)>0)
    return lp(s,0.2)*np.hanning(n)*0.12
LOOP0=0.04; LOOP1=C0+2.93
groove5(0.0,O+2.95,1.0,bells=True)          # STOP: mom stops in doorway (B ~2.9) -> hard stop
STOP=O+2.90
g0=int((STOP-0.02)*SR); mus[g0:]=0
groove5(O+3.55,O+9.05,0.55,tiptoe=True)     # sneaky groove under close-ups / Bori
groove5(O+9.05,DUR,0.8)
# --- A
add(sfx,LOOP0,CHAK,0,1.0)                   # LOOP 착: star on Bori's forehead (frame 0 finger press)
add(sfx,LOOP0+0.12,boing(520)*0.5,0,0.5)    # ears spring back
for i,t in enumerate(np.arange(2.55,3.5,B/2)): add(sfx,t,peel(0.1),0.3*np.sin(i),0.7); add(sfx,t+0.1,pat(0.7),0.3*np.sin(i),0.8)
add(sfx,3.5,glock(midi(84)),0,0.35); add(sfx,3.55,boing(392),0,0.3)   # star-lamp idea
add(sfx,4.05,whoosh(0.4),0,0.8)             # jump / cut to wall
for t in np.arange(4.35,5.9,B/2): add(sfx,t,pat(0.8),0.4*np.sin(t*3),0.9)
add(sfx,5.92,whoosh(0.35),0,0.9); arp_up(6.25)  # whip -> crane up reveal
for t in np.arange(6.6,8.8,0.23): add(sfx,t,twinkle(0.08),float(rng.uniform(-.6,.6)),1.0)
add(sfx,8.95,bell(),-0.3,0.85)               # Mochi '팅' (window cut 8.83)
add(sfx,O-0.15,whoosh(0.4),0,0.9)            # A->B whip
# --- B
for t in np.arange(O+0.1,O+2.2,B/2): add(sfx,t,step(),0.15,0.5)
mom_hum(O+0.15)
add(sfx,O+2.25,creak(0.5),0,0.8)             # door opens
for t in np.arange(O+2.45,O+2.9,B/2): add(sfx,t,step(),0.0,0.45)
# silence from STOP (O+2.90) ~0.65s
add(sfx,O+4.45,flutter(0.6),0.2,0.8)         # star flutters down (closeup 4.375)
add(sfx,O+5.05,pat(0.6),0,0.9)               # 톡 on forehead
add(sfx,O+5.92,boing(330),0,0.6)             # ponytail shoots up
add(sfx,O+6.1,twinkle(0.15),0,1.0)
add(sfx,O+7.2,glock(midi(96))*0.25,0,1.0)    # Bori forehead star glint 띵
add(sfx,O+9.0,whoosh(0.3),0,0.6)             # whip to Minho
add(sfx,O+10.3,CHAK*0.6,0,1.0)               # medal star pressed (smaller)
for m in (60,64,67,72): add(mus,O+10.45,marimba(midi(m),1.4),0,0.22)   # hug chord
for i,m in enumerate([72,76,79]): add(sfx,C0-0.45+i*0.15,glock(midi(m)),0,0.22)
# --- C
add(sfx,C0+0.85,twinkle(0.22),0.1,1.0)       # shirt star sparkle (C 0.8~1.0)
add(sfx,LOOP1,CHAK,0,1.0)                    # LOOP 착: star on the lens (same sample as LOOP0)
mix=mus*0.8+sfx
mix[:int(0.01*SR)]*=np.linspace(0,1,int(0.01*SR))[:,None]
mix[-int(0.03*SR):]*=np.linspace(1,0,int(0.03*SR))[:,None]
mix/=np.max(np.abs(mix))*1.05
with wave.open('episodes/ep06/assets/ep06_sound_raw.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype('<i2').tobytes())
print('ok')
