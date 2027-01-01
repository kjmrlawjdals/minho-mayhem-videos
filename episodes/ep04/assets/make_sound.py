
import numpy as np, wave
SR=44100; DUR=26.84; N=int(SR*DUR)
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
# ===== EP4 "쿠션 성" — 실제 영상(A.mp4 13.04s + B_v2.mp4 14.04s, 12.79에서 0.25s hblur 휩) 프레임 확인 타이밍 (2026-12-10)
def poof():  # cushion landing (LOOP SOUND: first and last, same sample)
    n=int(0.32*SR); t=np.arange(n)/SR
    body=lp(noise(0.32),0.06)*np.exp(-t/0.07)*2.2
    thump=np.sin(2*np.pi*(90+60*np.exp(-t/0.03))*t)*np.exp(-t/0.09)*0.9
    return body+thump
POOF=poof()   # one fixed sample reused for the loop
def towel(): n=int(0.6*SR); return lp(noise(0.6),0.1)*np.hanning(n)*0.35
def arp_up(t0):
    for i,m in enumerate([60,64,67,72,76,79,84]): add(mus,t0+i*0.3,glock(midi(m)),0,0.25)
O=12.79                     # B_v2 starts here in the final timeline
STOP=O+1.80                 # mom stops at the arch (B 1.6-1.75) -> music cut right after
groove(0.0,STOP)
hum(O+0.15)
g0=int((STOP-0.03)*SR); g1=int(STOP*SR)
mus[g0:g1]*=np.linspace(1,0,g1-g0)[:,None]; mus[g1:]=0     # hard stop (silent beat)
groove(O+5.0,O+8.0,0.45,tiptoe=True)   # soft tiptoe under mom's laugh in the fort
groove(O+8.0,26.84,0.8)                # full groove back for gift/hug/ending
# --- A
add(sfx,0.20,POOF,0,1.1)          # loop poof: pink cushion lands on arch (A 0.2-0.25)
add(sfx,0.35,tone(2400,1.0,0.4,((1,1),(1.5,0.3)),0.05)*0.12,0.3)
add(sfx,1.70,squeaky(),0.3,0.6)   # Bori ears between pink cushions (A 1.5-)
add(sfx,2.50,glock(midi(84)),0,0.6); add(sfx,2.55,boing(392),0,0.5)   # Minho idea + cowlick
for t in (3.9,4.6,5.2): add(sfx,t,POOF,np.random.uniform(-0.3,0.3),0.7)  # carrying sofa cushions
for t in np.arange(3.5,5.5,B/2): add(sfx,t,step()*0.5,0.2,0.4)
add(sfx,5.45,whoosh(0.4),0,1.0)   # whip into castle (A 5.5-5.75)
arp_up(5.85)                       # crane up to finished castle
add(sfx,7.50,glock(midi(88))*0.6,0.2)
add(sfx,9.05,bell(),-0.4,1.2)     # Mochi '팅' (window, A 9.0)
add(sfx,9.6,tone(1800,0.3,0.1)*0.1,-0.4)
add(sfx,11.35,tone(3000,0.8,0.4,((1,1),(2.2,0.3)),0.05)*0.10,0.3)  # star lamp glow at entrance
add(sfx,11.90,squeaky()*0.6,0.3,0.6)  # Minho/Bori peek, Bori ears
for t in np.arange(12.0,O,B/2): add(sfx,t,step(),0.6,0.35)   # footsteps approaching
add(sfx,O-0.15,whoosh(0.4),0,0.9) # whip into B
# --- B
for t in np.arange(O+0.1,O+1.6,B/2): add(sfx,t,step(),0.15,0.5)
add(sfx,O+2.00,towel(),0.2,0.8)   # towel drops (B 2.0-2.4), inside the silent beat
add(sfx,O+2.85,inhale()*0.3,0,0.5)  # close-up gasp 'O' (B 3.0)
add(sfx,O+3.75,slide(600,200,0.7),0,0.8)    # into the fort
add(sfx,O+4.40,rumble(0.6),0,0.9); add(sfx,O+4.45,boing(110),0,0.7)  # sits on fort sofa (B 4.5)
add(sfx,O+5.0,flutter(1.2),0.3,0.8)         # towels flying while she laughs
add(sfx,O+7.30,squeaky(),0.3,1.0)           # Minho & Bori peek (B 7.25)
add(sfx,O+7.70,glock(midi(79))*0.5,0)
add(sfx,O+9.00,glock(midi(76))*0.5,0); add(sfx,O+9.15,glock(midi(81))*0.5,0)  # gift pink cushion
add(sfx,O+11.05,lp(noise(0.4),0.3)*env(int(0.4*SR),0.002,0.12)*0.6,0)   # hug (B 11.0-11.25)
for m in (60,64,67,72): add(mus,O+11.05,marimba(midi(m),1.4),0,0.22)  # hug chord
for i,m in enumerate([72,76,79]): add(sfx,O+12.10+i*0.17,glock(midi(m)),0,0.4)  # do-mi-sol: three under star lamp
add(sfx,O+13.15,tone(3200,0.6,0.25,((1,1),(2,0.3)),0.001)*0.2,0.2)     # star twinkle as Minho eyes camera
add(sfx,O+13.60,whoosh(0.25),0,0.6)         # pink cushion flies at lens (B 13.83)
add(sfx,O+13.85,POOF,0,1.1)                 # loop poof (same sample as 0.20)
mix=mus*0.8+sfx
mix[:int(0.01*SR)]*=np.linspace(0,1,int(0.01*SR))[:,None]
mix[-int(0.03*SR):]*=np.linspace(1,0,int(0.03*SR))[:,None]
mix/=np.max(np.abs(mix))*1.05
with wave.open('episodes/ep04/assets/ep04_sound_raw.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype('<i2').tobytes())
print('ok')
