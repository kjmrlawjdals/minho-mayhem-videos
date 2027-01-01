
import numpy as np, wave
SR=44100; DUR=749/30; N=int(SR*DUR)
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
# ===== EP5 "거품 산이 생겼다" — 실제 영상 프레임 확인 타이밍 (2026-12-11)
# 최종 타임라인: A.mp4 0–13.04 → 12.80에서 0.25s hblur 휩 → B.mp4 0–11.30 (O=12.80, 끝 24.10)
#               → 펀치인 하드컷 24.10 → B.mp4 13.15–14.04 중앙 크롭 (C, 24.10–24.97)
def towel(): n=int(0.6*SR); return lp(noise(0.6),0.1)*np.hanning(n)*0.35   # from EP4
def arp_up(t0):   # from EP4 (crane)
    for i,m in enumerate([60,64,67,72,76,79,84]): add(mus,t0+i*0.3,glock(midi(m)),0,0.16)
O=12.80; C0=24.10; CB=13.1667        # C segment: final = B time + (C0-CB)
def bpop():  # soap-bubble pop (LOOP SOUND: first and last, same sample)
    n=int(0.22*SR); t=np.arange(n)/SR
    x=noise(0.22); hi=x-lp(x,0.35)
    crack=hi*np.exp(-t/0.006)*1.4
    blip=np.sin(2*np.pi*np.cumsum(1500*np.exp(-t/0.05)+600)/SR)*np.exp(-t/0.045)*0.8
    thump=np.sin(2*np.pi*(160+120*np.exp(-t/0.02))*t)*np.exp(-t/0.05)*0.5
    return crack+blip+thump
BPOP=bpop()   # one fixed sample reused for the loop
def tok(): return bpop()[:int(0.12*SR)]*0.7   # small pop on mom's head (different gain/length, not the loop cue)
def squeeze(dur=0.45):   # 꾸욱: plastic bottle squeeze
    n=int(dur*SR); t=np.arange(n)/SR
    f=180+90*np.sin(2*np.pi*3*t)+np.linspace(0,140,n)
    s=np.sin(2*np.pi*np.cumsum(f)/SR)*(0.6+0.4*np.sign(np.sin(2*np.pi*31*t)))
    return (s*0.3+lp(noise(dur),0.2)*0.25)*np.hanning(n)
def bubbling(dur=0.9,dens=14,base=500):  # 뽀글뽀글
    x=np.zeros(int(dur*SR))
    for _ in range(int(dens*dur)):
        f=base*rng.uniform(1,2.6); i=rng.integers(0,len(x)-int(0.07*SR))
        b=sweep(f,f*1.8,0.06,((1,1),))*np.exp(-np.arange(int(0.06*SR))/SR/0.02)
        x[i:i+len(b)]+=b*rng.uniform(0.15,0.35)
    return x
def foam_swish(dur=0.8): n=int(dur*SR); x=noise(dur); y=x-lp(x,0.15); return lp(y,0.5)*np.hanning(n)*0.35
def float_trill(t0,dur=0.8):  # 방울 둥실
    for i,m in enumerate([84,88,91,88,93,96]): add(sfx,t0+i*dur/6,tone(midi(m),0.35,0.2,((1,1),(2,0.15)),0.02)*0.18,0.2*np.sin(i))
def duck(): # 고무오리 삑
    n=int(0.22*SR); t=np.arange(n)/SR; f=1150+250*np.sin(2*np.pi*4*t)
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.5+np.sin(2*np.pi*np.cumsum(f*2)/SR)*0.3
    return lp(s,0.35)*np.minimum(1,t/0.01)*np.minimum(1,(0.22-t)/0.04)*0.35
def brrr(dur=0.7):  # 부르르르 (dog shake)
    n=int(dur*SR); t=np.arange(n)/SR
    return lp(noise(dur),0.12)*(0.5+0.5*np.sign(np.sin(2*np.pi*26*t)))*np.hanning(n)*0.7
def blow(dur=0.7):  # 후~
    n=int(dur*SR); x=noise(dur); y=lp(x-lp(x,0.08),0.4)
    return y*np.minimum(1,np.arange(n)/(0.12*SR))*np.linspace(1,0.6,n)*np.minimum(1,(n-np.arange(n))/(0.1*SR))*0.5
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
STOP=O+2.75                 # mom's foot comes down and she freezes (B 2.73-2.8) -> hard stop
groove5(0.0,STOP)
g0=int((STOP-0.02)*SR); g1=int(STOP*SR)
mus[g0:g1]*=np.linspace(1,0,g1-g0)[:,None]; mus[g1:]=0          # '딱' 정지 -> silent beat
groove5(O+5.80,O+8.70,0.6,tiptoe=True)   # sneaky groove under foam-beard peek & Bori shake
groove5(O+8.70,DUR,0.8)                    # full groove back for duck gift / hug / ending
# --- A
add(sfx,0.58,BPOP,0,1.0)                   # LOOP 뽁: lens bubble fills frame & bursts (A 0.55-0.65)
add(sfx,1.75,slide(900,420,0.45),0.2,0.7)  # foam hat slides on Bori (A 1.5-2.1)
add(sfx,2.12,glock(midi(84)),0,0.35); add(sfx,2.18,boing(392),0,0.32)   # idea: Minho hair spikes (A 2.2)
add(sfx,3.80,squeeze(0.5),0,0.9)            # 꾸욱 top-down bottle squeeze (A 3.7-4.2)
add(sfx,4.15,bubbling(1.0,18,450),-0.1,0.9) # 뽀글뽀글 foam overflow (A 4.2-5.1)
add(sfx,4.55,bubbling(0.6,14,700),0.2,0.6)
add(sfx,5.05,whoosh(0.4),0,1.0)             # whip/tilt to wide (A 5.15-5.45)
arp_up(5.30)                                 # rising arpeggio: crane reveal of the foam mountain
add(sfx,5.95,glock(midi(91))*0.3,0.2)        # Minho arms up (A 5.9-)
add(sfx,7.62,bell(),-0.3,0.85)                # Mochi '팅' (first frame in window, A 7.63)
add(sfx,8.10,tone(1800,0.3,0.1)*0.1,-0.3)
add(sfx,10.55,foam_swish(0.7),0,0.7)         # foam pouring out of the door (A 10.6-10.8)
add(sfx,10.80,bubbling(0.8,10,380),0,0.5)
add(sfx,11.55,squeaky()*0.6,0.2,0.6)         # Minho & Bori peek (A 11.5-12.0)
for t in np.arange(11.9,O,B/2): add(sfx,t,step(),0.6,0.35)   # 발소리 예고: mom approaching
add(sfx,O-0.15,whoosh(0.4),0,0.9)            # A->B whip (12.80-13.05)
# --- B (final = O + B time)
for t in np.arange(O+0.1,O+2.0,B/2): add(sfx,t,step(),0.15,0.5)   # mom footsteps
mom_hum(O+0.15)                               # humming marimba
add(sfx,O+1.95,foam_swish(0.8),0,0.8)         # foam wave reaches her toes (B 1.9-2.3)
add(sfx,O+2.38,towel()*0.7,0.2,0.6)           # towel drops into foam (B 2.35-2.45)
# STOP at O+2.75: silent beat (only a faint foam fizz)
add(sfx,O+3.25,crackle(0.5)*0.15,0,0.6)
float_trill(O+3.88,0.85)                      # bubble floats up (sock close-up B 3.88-4.7)
add(sfx,O+4.98,tok(),0,1.0); add(sfx,O+5.02,boing(330),0,0.6)    # 톡 + ponytail spikes (B 4.97-5.05)
add(sfx,O+5.85,squeaky(),0.3,0.9); add(sfx,O+6.25,squeaky()*0.8,-0.2,0.8)   # foam-beard peek 삑삑 (B 5.8-6.7)
add(sfx,O+7.08,brrr(0.75),0,1.0)              # Bori shakes, foam flies (B 7.1-7.7)
add(sfx,O+8.85,duck(),0.1,1.0); add(sfx,O+9.25,duck(),0.1,0.8)   # crown rubber duck gift (B 8.8-9.3)
add(sfx,O+10.40,lp(noise(0.4),0.3)*env(int(0.4*SR),0.002,0.12)*0.5,0)  # towel wrap hug (B 10.4-10.5)
for m in (60,64,67,72): add(mus,O+10.40,marimba(midi(m),1.4),0,0.22)   # hug chord
for i,m in enumerate([72,76,79]): add(sfx,O+10.85+i*0.15,glock(midi(m)),0,0.22)   # 도-미-솔 into close-up
add(sfx,C0-0.06,whoosh(0.15),0,0.4)          # punch-in cut 24.10
add(sfx,C0+0.03,tone(3200,0.6,0.25,((1,1),(2,0.3)),0.001)*0.2,0.2)   # 별 반짝 (star tee, eyes to camera)
add(sfx,C0+0.08,blow(0.65),0,0.4)            # 후~ bubble grows (B 13.2-13.9)
add(sfx,24.80,BPOP,0,1.0)                    # LOOP 뽁: bubble covers the lens (same sample as 0.58)
mix=mus*0.8+sfx
mix[:int(0.01*SR)]*=np.linspace(0,1,int(0.01*SR))[:,None]
mix[-int(0.03*SR):]*=np.linspace(1,0,int(0.03*SR))[:,None]
mix/=np.max(np.abs(mix))*1.05
with wave.open('episodes/ep05/assets/ep05_sound_raw.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype('<i2').tobytes())
print('ok')
