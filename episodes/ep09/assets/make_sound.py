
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


# ===== EP9 "귤은 내가 다 까 놨어요" — 큐 (2026-12-16 저녁, 실제 클립 4/8fps 시트 기준). EP8 make_sound.py 복사 후 A/B/C 효과음 교체
# 타임라인(assemble.sh 기본값, TOPFIX=1): A 0–6.75 + 탑다운 크롭 7.60–9.74(×1.35 슬로 → 최종 6.75–9.639) + 문 앞 9.76–10.30 → XF 9.929 hblur 휩(0.25) → B 0–11.00 (O=XF) → C 하드컷 C0=O+(B_OUT-B_IN) → C 0–4.95
# 큐는 환경변수로 덮어쓰기 가능: CUE_<이름>=초 (A 절대초, B는 O 기준, C는 C0 기준)
import os
def E(name,default): return float(os.environ.get(name,default))
O=E('O',9.929); C0=E('C0',O+11.0)
CUE=dict(
  # A (절대초): 0.25 귤 렌즈 가득 / 1.5 나선 껍질·주먹 / 2.5–4.2 쟁반 테이블 / 4.3 침대 이불 컷 / 4.75–6.0 껍질 휙휙 / 6.0 보리 껍질 모자 / (최종) 6.75 탑다운 귤 해님 크롭 / 9.639 문 앞 컷
  LOOP0=0.0, PEEL1=1.45, FISTS=1.75, TRAY0=2.55, TRAY1=4.2, IDEA=4.05, WHIP1=4.25, RUN0=4.6, RUN1=6.0, HAT=6.05, CRANE=6.75, DOORCUT=9.639,
  # B (O 기준): 0–1.8 모찌 / 2.0 문 와이드 / 4.28 엄마 클로즈업 / 4.9 눈 휘둥그레·입 O / 6.0 머리 쭈뼛 / 7.0 보리 / 8.75 민호 달림 / 9.6 "아~" / 10.4 이불 포옹
  MOCHI=0.4, WHIP2=1.85, DOOR=2.05, STOP=4.4, PONY=6.0, BORI=7.25, WHIP3=8.6, AH=9.6, HUG=10.35,
  # C (C0 기준): 0–2.5 이불 부리또 / 2.75 귤 던짐 / 4.25 화면 가득 주황
  NOM=1.1, TOSS=2.7, LOOP1=4.2,
)
for k in list(CUE): CUE[k]=E('CUE_'+k,CUE[k])
A=lambda k: CUE[k]; Bt=lambda k: O+CUE[k]; Ct=lambda k: C0+CUE[k]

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
def creak(dur=0.6):
    n=int(dur*SR); t=np.arange(n)/SR; f=220+60*np.sin(2*np.pi*2*t)
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(np.sin(2*np.pi*31*t)>0)
    return lp(s,0.2)*np.hanning(n)*0.14
def twinkle(g=0.2): return tone(3200,0.6,0.25,((1,1),(2,0.3)),0.001)*g
def gasp(): n=int(0.3*SR); return lp(noise(0.3),0.25)*np.linspace(0.6,0.1,n)*env(n,0.01,0.12)*0.8

LOOP0=A('LOOP0'); LOOP1=Ct('LOOP1'); STOP=Bt('STOP'); SIL=E('SILENCE',0.5)
# --- music
groove(0.0,STOP+0.05,1.0)                         # 115 BPM 메인 그루브
mus[int((STOP-0.02)*SR):]=0                       # 엄마 얼음 → 음악 '딱' 정지
groove(STOP+SIL,Bt('WHIP3'),0.55,tiptoe=True)     # 3연속 리액션·보리 살금살금
groove(Bt('WHIP3'),DUR,0.8)
# --- A
add(sfx,LOOP0,WHIR,0,1.0)                         # LOOP 휘릭: 렌즈로 날아오는 귤 (~0.3 정점)
add(sfx,A('PEEL1'),peel(1.0),0,1.0); add(sfx,A('PEEL1')+0.18,slide(600,1100,0.25),0,0.8)   # 엄지로 나선 껍질 '뾱'
add(sfx,A('FISTS'),glock(midi(84)),0,0.3)        # 두 주먹 번쩍 '띵'
for i,t in enumerate(np.arange(A('TRAY0'),A('TRAY1'),B)): add(sfx,t,peel(0.7),0.35*np.sin(i*1.7),0.8)   # 쟁반 앞 차분히 까기(박자 1)
add(sfx,A('IDEA'),boing(392),0,0.3)               # 정수리 한 가닥 쭈뼛(아이디어)
add(sfx,A('WHIP1'),whoosh(0.4),0,0.8)
for i,t in enumerate(np.arange(A('RUN0'),A('RUN1'),B/2)): add(sfx,t,peel(0.6),0.45*np.sin(i*1.3),0.75)   # 초고속 까기(반박자)
for i,t in enumerate(np.arange(A('RUN0')+B/4,A('RUN1'),B)): add(sfx,t,whoosh(0.18),0.5*np.sin(i),0.35)  # 껍질 휙휙
add(sfx,A('HAT'),plop(1.0),0.2,0.8)               # 보리 머리에 껍질 모자 '착'
add(sfx,A('CRANE')-0.1,whoosh(0.35),0,0.9); arp_up(A('CRANE'))   # 크레인 업 → 귤 해님 공개 스웰
for m in (60,64,67): add(mus,A('CRANE')+0.3,tone(midi(m),2.2,1.2,((1,1),(2,0.2)),0.4)*0.6,0,0.25)
add(sfx,A('DOORCUT'),step(),0.3,0.5); add(sfx,A('DOORCUT')+B/2,step(),0.3,0.5)   # 문 너머 발소리 예고
add(sfx,O-0.15,whoosh(0.4),0,0.9)                 # A→B 휩
# --- B
add(sfx,Bt('MOCHI'),bell(),-0.3,0.85)             # 모찌 '팅'
add(sfx,Bt('WHIP2'),whoosh(0.35),0,0.9)
add(sfx,Bt('DOOR'),creak(0.6),-0.2,1.0)           # 문 삐걱
mom_hum(Bt('DOOR')+0.4)                           # 엄마 콧노래 (빈 그릇, 떨어뜨리지 않음 → 낙하음 없음)
add(sfx,STOP-0.45,inhale(),0,0.6)                 # 숨 → STOP 부터 무음
add(sfx,STOP+SIL+0.02,gasp(),0,0.7)               # 헉 (눈 휘둥그레·입 O)
add(sfx,Bt('PONY'),boing(330),0,0.6); add(sfx,Bt('PONY')+0.15,twinkle(0.15),0,1.0)  # 머리 쭈뼛 '보잉'
add(sfx,Bt('BORI'),squeaky(),0.1,0.5)             # 보리 무표정 깜빡 (삑)
add(sfx,Bt('WHIP3'),whoosh(0.3),0,0.6)
for i in range(3): add(sfx,Bt('WHIP3')+0.15+i*B/2,step(),0.2*np.sin(i),0.4)   # 민호 달려옴
add(sfx,Bt('AH'),peel(0.5),0,0.6)                 # 귤 한 조각 '뾱'
for m in (60,64,67,72): add(mus,Bt('HUG'),marimba(midi(m),1.4),0,0.22)   # 포옹 따뜻한 화음
for m in (48,55,64): add(mus,Bt('HUG'),tone(midi(m),1.8,1.0,((1,1),(2,0.15)),0.15),0,0.18)
add(sfx,Bt('HUG')+0.05,towel(),0,0.5)             # 이불 둘둘 사락
for i,m in enumerate([72,76,79]): add(sfx,C0-0.45+i*0.15,glock(midi(m)),0,0.22)  # 도미솔
# --- C
add(sfx,Ct('NOM'),twinkle(0.2),0.1,1.0)           # 한 조각 내밀며 반짝
add(sfx,Ct('TOSS'),whoosh(0.25),0,0.4)            # 휙 던짐
add(sfx,LOOP1-0.30,WHIR,0,1.0)                    # LOOP 휘릭(같은 샘플): 귤이 렌즈를 덮는 순간(LOOP1)에 정점
i0=int((STOP-0.01)*SR); i1=int((STOP+SIL)*SR)
mus[i0:i1]=0; sfx[i0:i1]=0                        # 어른 반응 전 완전 무음
mix=mus*0.8+sfx
mix[:int(0.01*SR)]*=np.linspace(0,1,int(0.01*SR))[:,None]
mix[-int(0.03*SR):]*=np.linspace(1,0,int(0.03*SR))[:,None]
mix/=np.max(np.abs(mix))*1.05
OUT=os.environ.get('SOUND_OUT','episodes/ep09/assets/ep09_sound_raw.wav')
with wave.open(OUT,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix*32767).astype('<i2').tobytes())
print('ok', OUT, 'O=%.2f C0=%.2f LOOP0=%.2f LOOP1=%.2f STOP=%.2f SIL=%.2f'%(O,C0,LOOP0,LOOP1,STOP,SIL))
