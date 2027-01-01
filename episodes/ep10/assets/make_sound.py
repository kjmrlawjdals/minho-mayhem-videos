# EP10 "혼자 다 입었어요" 사운드 — ep09/assets/make_sound.py 복사(공용 함수 그대로), 큐만 EP10 실제 클립 기준으로 교체 (2026-12-17 저녁)

import numpy as np, wave
SR=44100
import sys
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 25.15; N=int(SR*DUR)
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


def whir():   # 휘릭: 회전하며 렌즈로 날아오는 귤 (LOOP SOUND: 첫 소리 = 끝 소리, 같은 샘플) — EP7/8 샘플 그대로
    n=int(0.42*SR); t=np.arange(n)/SR
    x=noise(0.42); band=lp(x-lp(x,0.06),0.35)
    am=0.55+0.45*np.sin(2*np.pi*(14+22*t/0.42)*t)
    rise=np.minimum(1,t/0.30)**1.5*np.minimum(1,(0.42-t)/0.04)
    tonal=sweep(380,1250,0.42,((1,1),(2,0.3)))*0.18
    return (band*am*0.9+tonal)*rise
WHIR=whir()
def peel(g=1.0):    # 귤껍질 '뾱': 짧은 끽(스퀵) + 팝
    n=int(0.16*SR); t=np.arange(n)/SR
    sq=sweep(700,1500,0.07,((1,1),(2,0.35)))*0.35
    pop=np.sin(2*np.pi*np.cumsum(900*np.exp(-t/0.03)+350)/SR)*np.exp(-t/0.035)*0.6
    x=noise(0.16); pop+=(x-lp(x,0.4))*np.exp(-t/0.008)*0.5
    pop*=np.minimum(1,t/0.003)   # 3ms 어택(AAC 오버슈트 방지)
    out=np.zeros(n+len(sq)); out[:len(sq)]+=sq; out[int(0.05*SR):int(0.05*SR)+n]+=pop
    return out*g
def plop(g=1.0):   # 껍질 모자 '착'
    n=int(0.15*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*(260+200*np.exp(-t/0.015))*t)*np.exp(-t/0.04)+lp(noise(0.15),0.3)*np.exp(-t/0.02)*0.5)*0.6*g
def twinkle(g=0.2): return tone(3200,0.6,0.25,((1,1),(2,0.3)),0.001)*g
def gasp(): n=int(0.3*SR); return lp(noise(0.3),0.25)*np.linspace(0.6,0.1,n)*env(n,0.01,0.12)*0.8

# ===== EP10 큐 (최종 타임라인 초). 편집: 최종 = 원본(0~6.80), 원본-0.45(7.25~12.04) — 장면 전환 검출(scene>0.2)로 확인: 최종 2.53 와이드 / 6.80 엄마 / 7.57 푸시인 / 7.73 클로즈업 / 8.77 투샷
# 시트 근거: 0~0.58 장갑 렌즈(0.46 화면 가득 빨강) / 0.88 모자 '뽁' 눌러씀 / 1.0~2.5 목도리 휙휙 / 2.54 와이드 컷 /
#   2.9~4.5 모자 날아와 쌓임(바구니 속 모찌·보리 보임, 모찌는 0초·2.6~5.7초 화면에 있음) / 5.0~5.5 털실 공 완성 / 5.5~6.76 털실 공 렌즈로 뒤뚱 /
#   (최종 6.80) 엄마 아치 와이드 정지 / (최종 7.57 푸시인, 7.73) 클로즈업 입 O → 7.73~7.85 포니테일 쭈뼛 / (최종 8.77) 투샷 — 엄마 목도리 들고 옴(패딩은 화면 밖, 떨어뜨리는 장면 없음 → 낙하음 없음) /
#   (최종 9.30) 무릎 꿇고 목도리 감기 / (최종 9.8~10.9) 뺨 맞대기, 10.55 셔츠 별 반짝 / (최종 11.15) 장갑 던짐 → 11.25~ 렌즈로, 끝 펀치 줌 화면 가득 빨강
import os
def E(name,default): return float(os.environ.get(name,default))
CUE=dict(LOOP0=0.0, HAT=0.88, SCARF1=1.22, SCARF2=1.80, WIDE=2.54, POP0=2.91, MOCHI=3.17, BALL=5.20, WADDLE0=5.72,
         CUT=6.80, STOP=7.15, FACE=7.73, PONY=7.75, TWO=8.77, SWING=8.97, KNEEL=9.30, CHEEK=9.82, STAR=10.55, TOSS=11.15)
for k in list(CUE): CUE[k]=E('CUE_'+k,CUE[k])
C=lambda k: CUE[k]
SIL0=C('STOP'); SIL1=C('FACE')   # 엄마 반응 직전 완전 무음 (~0.58초 ≈ 1박)
# --- music (115 BPM, 겨울 방울 오프비트)
groove5(0.0,SIL0+0.05,1.0)
groove5(C('FACE')+0.25,C('TWO'),0.5,tiptoe=True)
groove5(C('TWO'),DUR,0.8)
# --- sfx
add(sfx,C('LOOP0'),WHIR,0,1.0)                                   # LOOP 휘릭: 렌즈로 날아오는 장갑(첫 소리)
add(sfx,C('HAT'),peel(0.8),0,0.9)                                # 니트 모자 '뽁' 눌러쓰기
add(sfx,C('SCARF1'),whoosh(0.28),-0.3,0.45); add(sfx,C('SCARF2'),whoosh(0.28),0.3,0.45)   # 목도리 휙휙
add(sfx,C('WIDE')-0.08,whoosh(0.3),0,0.6)                         # 와이드 컷
for i,t in enumerate(np.arange(C('POP0'),C('BALL')-0.3,B)): add(sfx,t,plop(0.9),0.4*np.sin(i*1.7),0.8)       # 모자 쌓이며 뽁뽁(박자)
for i,t in enumerate(np.arange(C('POP0')+B/2,C('BALL')-0.3,B)): add(sfx,t,whoosh(0.18),0.5*np.sin(i),0.3)    # 날아다니는 니트 휙
add(sfx,C('MOCHI'),bell(),0.35,0.85)                              # 모찌 '팅' (바구니 속 하얀 방울 모자 모찌가 화면에 보이는 구간)
add(sfx,C('BALL'),towel(),0,0.7); add(sfx,C('BALL')+0.05,boing(150),0,0.35)   # 털실 공 완성 '푹신'
for i in range(3): add(sfx,C('WADDLE0')+i*B,step()*0.6+lp(noise(0.08),0.03)*env(int(0.08*SR),0.004,0.03)*0.8,0.2*(-1)**i,0.5)  # 뒤뚱 푹신 걸음
add(sfx,C('CUT')-0.12,whoosh(0.3),0,0.55)                          # 털실 공 → 엄마 컷
add(sfx,C('FACE')+0.01,gasp(),0,0.7)                              # 헉 (입 O)
add(sfx,C('PONY'),boing(330),0,0.6); add(sfx,C('PONY')+0.15,twinkle(0.15),0,1.0)   # 포니테일 쭈뼛 '보잉'
add(sfx,C('SWING'),whoosh(0.3),0,0.45)                            # 엄마 목도리 펼침
for m in (60,64,67,72): add(mus,C('KNEEL'),marimba(midi(m),1.4),0,0.22)   # 무릎 꿇고 목도리 — 따뜻한 화음
for m in (48,55,64): add(mus,C('KNEEL'),tone(midi(m),1.8,1.0,((1,1),(2,0.15)),0.15),0,0.18)
add(sfx,C('KNEEL')+0.05,towel(),0,0.45)                           # 목도리 사락
for i,m in enumerate([72,76,79]): add(sfx,C('CHEEK')+i*0.15,glock(midi(m)),0,0.22)   # 뺨 맞대기 도미솔
add(sfx,C('STAR'),twinkle(0.2),0.1,1.0)                           # 셔츠 별 반짝
add(sfx,C('TOSS'),whoosh(0.2),0,0.35)                             # 팔 휘두름
add(sfx,DUR-len(WHIR)/SR,WHIR,0,1.0)                              # LOOP 휘릭(같은 샘플): 끝 장갑이 화면을 덮을 때 정점 → 0초 휘릭으로 이어짐
i0=int(SIL0*SR); i1=int(SIL1*SR)
mus[i0:i1]=0; sfx[i0:i1]=0                                        # 엄마 반응 직전 완전 무음 1박
mix=mus*0.8+sfx
mix[:int(0.01*SR)]*=np.linspace(0,1,int(0.01*SR))[:,None]
mix[-int(0.005*SR):]*=np.linspace(1,0,int(0.005*SR))[:,None]
mix/=np.max(np.abs(mix))*1.05
OUT=os.environ.get('SOUND_OUT','episodes/ep10/assets/ep10_sound_raw.wav')
with wave.open(OUT,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype('<i2').tobytes())
print('ok', OUT, 'DUR=%.2f SIL=%.2f-%.2f MOCHI=%.2f'%(DUR,SIL0,SIL1,C('MOCHI')))
