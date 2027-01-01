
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
# --- music
O=12.8
groove(0.0,O+1.9)
for t in np.arange(0.0,O+1.8,B): add(sfx,t+B/2,jingle(),0.5,0.9)
groove(O+7.0,26.84,0.8)
for t in np.arange(O+7.0,26.8,B): add(sfx,t+B/2,jingle(),0.5,0.7)
O=12.8
# --- A
for t in (0.15,0.45,0.95,1.25): add(sfx,t,tak(),-0.1,1.0)
add(sfx,0.2,tone(2400,1.2,0.4,((1,1),(1.5,0.3)),0.05)*0.15,0.3)
add(sfx,1.55,squeaky(),0.3,0.7)   # flake on Bori's nose
add(sfx,1.9,whoosh(0.4),0,0.7)
add(sfx,2.3,slide(500,250,0.6),0,0.7)  # sad
add(sfx,3.9,glock(midi(84)),0,0.6); add(sfx,3.95,boing(392),0,0.5)  # idea ding + cowlick
for t in np.arange(4.4,6.3,B/2): add(sfx,t,rustle(0.25),np.random.uniform(-0.4,0.4),0.9)
add(sfx,5.3,whoosh(1.0),0,1.0)
add(sfx,5.85,whoosh(0.35),0,0.8)
add(sfx,6.05,click(),0,1.0)
add(sfx,6.1,fanwhir(2.6),0,1.0)
add(sfx,6.4,whoosh(1.4),-0.3,0.9)
add(sfx,8.0,squeaky(),0.3,0.6)
add(sfx,9.0,whoosh(0.3),0,0.6)
add(sfx,9.8,bell(),0.4,1.2)   # Mochi
add(sfx,10.5,tone(1800,0.3,0.1)*0.1,0.4)
for t in (11.4,11.9,12.4): add(sfx,t,lp(noise(0.35),0.12)*np.hanning(int(0.35*SR))*0.5,0,0.8)  # angel swish
add(sfx,12.0,glock(midi(88))*0.6,0.2)
add(sfx,12.7,whoosh(0.4),0,1.0)  # whip into B
# --- B
for t in np.arange(O+0.1,O+1.9,B): add(sfx,t,step(),0.15,0.5)
hum(O+0.2)
add(sfx,O+1.9,inhale()*0.3,0,0.5)
add(sfx,O+2.0,roll(1.5),0.2,0.8)
add(sfx,O+3.45,whoosh(0.2),0,0.6)
add(sfx,O+4.45,whoosh(0.2),0,0.6)
add(sfx,O+3.4,sneeze(),0,1.3)    # "에취" -> poof
add(sfx,O+4.0,rumble(0.9),0,0.8)
add(sfx,O+5.9,boing(110),0,0.6)
add(sfx,O+6.6,squeaky(),0.3,1.0)  # Bori looks at camera
add(sfx,O+7.1,glock(midi(79))*0.5,0)
add(sfx,O+8.5,lp(noise(0.5),0.3)*env(int(0.5*SR),0.002,0.15)*0.8,0)  # hug poof
for m in (60,64,67,72): add(mus,O+8.5,marimba(midi(m),1.4),0,0.22)
add(sfx,O+9.85,whoosh(0.35),0,0.8)
add(sfx,O+10.1,tone(3000,1.5,0.6,((1,1),(2.2,0.3)),0.2)*0.12,0.4)
add(sfx,O+10.5,bell(),0.4,1.0)
for i,m in enumerate([72,76,79]): add(sfx,O+12.0+i*0.17,glock(midi(m)),0,0.4)
add(sfx,O+12.6,tone(3200,0.6,0.25,((1,1),(2,0.3)),0.001)*0.2,0.2)
for t in (O+13.3,O+13.6): add(sfx,t,tak(),-0.1,1.0)
mix=mus*0.8+sfx
mix[:int(0.01*SR)]*=np.linspace(0,1,int(0.01*SR))[:,None]
mix/=np.max(np.abs(mix))*1.05
with wave.open('episodes/ep03/assets/ep03_sound_raw.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype('<i2').tobytes())
print('ok')
