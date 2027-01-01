
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))  # 저장소 루트

STYLE = ("Cinematic stylized 3D animated comedy short, premium feature-film-quality stylized 3D animation, vertical 9:16, "
 "no dialogue, no text, no subtitles, no letters, no numbers, no logos. Soft rounded character design, big sparkling expressive eyes, "
 "glossy hair strands, warm subsurface skin, cozy sunlit Korean apartment living room. Dramatic warm golden-hour afternoon backlight "
 "from the tall left window, glowing rim light, volumetric sunbeams, floating dust motes, deep amber shadows, filmic contrast. "
 "Exaggerated animation with squash and stretch, smear frames on fast moves, snappy comedic timing.")

CHARS = """CHARACTERS (identical from start to end, identical to the reference images):
- JIWON (mother): warm Korean mom in her early 30s, soft rounded face, large expressive dark-brown eyes, dark brown wavy hair tied in a SINGLE low wavy ponytail at the nape with soft side bangs (never a braid, never over the shoulder, never loose, never a bun), cream knit cardigan over slate-blue top, dark pants.
- MINHO (3-4-year-old Korean boy): toddler proportions, chubby round face, rosy cheeks, messy dark hair with one standing cowlick, mint-green t-shirt with ONE small yellow star on chest, navy shorts, RED SOCKS on both feet. RED SOCKS on both feet, always.
- BORI: chubby Welsh Corgi with golden-tan and white fur and a red bandana, deadpan stare; stays the same small corgi size relative to Minho throughout; his face and red bandana stay uncovered.
- MOCHI: fluffy white cat with green collar and tiny silver bell, deadpan; exactly one Mochi, placed naturally inside the scene."""

REF_BASE = ("REFERENCE IMAGES (attach all): episodes/ep17/assets/A_start.jpg (Jiwon exact face/hair/cardigan), "
 "episodes/ep17/assets/C_start.jpg (Jiwon + Minho exact faces/outfits), "
 "episodes/ep19/assets/A_start.jpg (Minho + Bori + living-room set), "
 "refs/ep01_refs/minho_a.jpg (Minho extra lock).")
REF_B_START = ("REFERENCE IMAGES (attach all): episodes/ep18/assets/B_v3_start.jpg (composition: Jiwon standing at the doorway, medium bust-up), "
 "episodes/ep19/assets/B_v2_start.jpg (Jiwon standing in the doorway, full figure), "
 "episodes/ep17/assets/A_start.jpg (Jiwon exact face/hair/cardigan), "
 "episodes/ep17/assets/C_start.jpg (Jiwon exact face/outfit), "
 "plus this episode's LAST FRAME of Shot A (for the mess and props visible in the living room).")
REF_B = ("REFERENCE IMAGES (attach all): this episode's assets/B_start.jpg (first frame), "
 "episodes/ep18/assets/B_v3_start.jpg (Jiwon doorway medium bust-up lock), "
 "episodes/ep17/assets/A_start.jpg (Jiwon exact face/hair/cardigan), "
 "episodes/ep17/assets/C_start.jpg (Jiwon + Minho exact faces/outfits), "
 "episodes/ep19/assets/A_start.jpg (Minho + Bori).")
REF_C = ("REFERENCE IMAGES (attach all): episodes/ep17/assets/C_start.jpg (Jiwon + Minho exact faces/outfits), "
 "episodes/ep19/assets/C_start.jpg (Jiwon kneeling + Minho + Bori + Mochi composition), "
 "episodes/ep17/assets/A_start.jpg (Jiwon exact face/hair/cardigan), "
 "episodes/ep19/assets/A_start.jpg (Minho + Bori), "
 "plus this episode's LAST FRAME of Shot B.")

SET = ("SET: Minho's family living room in a modern Korean apartment (warm light-oak floor, round cream wool rug, beige oatmeal sofa with sage-green and dusty-pink cushions, "
 "low round wooden coffee table, tall window on the left with white sheer curtains, large potted plant, slim floor lamp, low wooden shelf, white arched doorway on the right leading to the hallway).")

EPS = json.load(open(ROOT + "/ops/reserve_prep/episodes.json", encoding="utf-8"))
FENCE = chr(96) * 3

def fmt(s, e):
    return s.replace("{mochi}", e["mochi"])

def script_md(e):
    n = e["n"]
    beats_a = "\n".join("  - " + fmt(b, e) for b in e["a_beats"])
    beats_c = "\n".join("  - " + fmt(b, e) for b in e["c_beats"])
    return f"""# EP{n} 대본 — {e['title']}
- 길이: 약 26초 (Shot A 9s + Shot B 9s + Shot C 8s), 9:16 세로, 무대사, 화면 속 글자·숫자·로고 없음
- 예정 게시: {e['date']} ({e['dow']}) 10:00 KST, 인스타그램 릴스 (원본 비율, AI 라벨 ON, 페이스북 공유 OFF) — 정민 님 확인 후 게시
- 핵심 출연진: 민호(3~4살, 덥수룩한 검은 머리 + 삐친 한 가닥, 민트 티셔츠에 노란 별 하나, 남색 반바지, 빨간 양말), 엄마 지원(짙은 갈색 단일 낮은 웨이브 포니테일 + 옆 앞머리, 크림 니트 가디건, 슬레이트 블루 상의, 어두운 바지), 보리(통통한 웰시코기, 빨간 반다나), 옆집 고양이 모찌({e['cast_note']})
- 소품: {e['props']}
- 반영 규칙:
  1. 0~1.3초 즉각적 시각 훅: 엄마가 나가는 순간 소품 하나가 떨어지며 사건이 시작됨.
  2. 보리 직접 변신 코미디(좋아요율 최상위 패턴).
  3. 엄마 리액션 얼굴 일관성: Shot B는 '문 앞에 선 엄마' 중간 바스트업 시작 이미지로 시작, 극단적 얼굴 클로즈업 금지, 샷 안 전환은 디졸브 없는 하드컷.
  4. 낮은 아이 눈높이에서 엄마가 안아 올리는 시점 전환으로 따뜻한 해소.
  5. 2지선다 초간단 밸런스 고정 댓글.
  6. 루프 사운드: {e['loop']} (처음과 끝 동일).

## 샷 구성
- **Shot A (0~9초)** — 시작 이미지 assets/A_start.jpg
{beats_a}
- **Shot B (9~18초)** — 시작 이미지 assets/B_start.jpg (문 앞에 선 엄마, 중간 바스트업)
  - [0.0-2.0s] 첫 프레임 그대로: 문 앞에 선 엄마가 거실 쪽을 보다가 난장판을 발견하고 눈이 커짐.
  - [2.0-3.0s] 한 박자 정지(FREEZE BEAT): 엄마가 문 앞에서 완전히 얼음.
  - [3.0-5.8s] 중간 바스트업 유지한 채 살짝 푸시인(얼굴만 꽉 차는 클로즈업 금지): 어이없는 표정, {e['b_react']}.
  - [5.8-9.0s] 깔끔한 하드컷: 민호가 {e['b_offer']}.
- **Shot C (18~26초)** — 시작 이미지 assets/C_start.jpg
{beats_c}

## 생성 순서
1. A_start.jpg: prompts/A_start.txt + 기준 레퍼런스
2. shots/A.mp4: assets/A_start.jpg + prompts/A.txt + 기준 레퍼런스
3. B_start.jpg: prompts/B_start.txt + 문 앞 엄마 레퍼런스 + Shot A 마지막 프레임
4. shots/B.mp4: assets/B_start.jpg + prompts/B.txt + 기준 레퍼런스
5. C_start.jpg: prompts/C_start.txt + 기준 레퍼런스 + Shot B 마지막 프레임
6. shots/C.mp4: assets/C_start.jpg + prompts/C.txt + 기준 레퍼런스
7. bash assets/assemble.sh 로 ep{n}_final.mp4 + contact_sheet.jpg 생성
8. 콘택트 시트에서 도입·중반·결말의 민호·엄마 얼굴/머리 교차 비교 (얼굴 일관성 검수 규칙)
"""

def prompts(e):
    head = STYLE + "\n"
    a_start = head + REF_BASE + "\n" + CHARS + "\n" + SET + " New props for this episode: " + e["props"] + ".\nWarm sunlit living room opening frame: " + e["a_start"] + "\n"
    a = (head + REF_BASE + "\n" + CHARS + " 9 seconds.\n"
         "CAMERA LANGUAGE: intimate low shot on the falling prop, snappy whip-pan to Minho popping up behind the sofa, fast energetic tracking shot around the furniture, low kid-eye-level hero shot.\n"
         "SHOT TIMELINE:\n" + "\n".join(fmt(b, e) for b in e["a_beats"]) + "\n"
         "Exactly one mother (only at the start, leaving), one boy, one corgi, one white cat. All faces and heads always fully visible. No text anywhere.\n")
    b_start = head + REF_B_START + "\n" + CHARS + "\n" + SET + "\n" + e["b_start"] + "\n"
    b = (head + REF_B + "\n" + CHARS + " 9 seconds.\n"
         "CAMERA LANGUAGE: the shot STARTS on Jiwon standing in the doorway (medium bust-up, exactly as the first frame), holds a freeze beat, a gentle slow push-in that STAYS a MEDIUM BUST-UP "
         "(NO extreme macro face-only close-up; keep chest, shoulders, cream cardigan, the single low ponytail and the doorway background visible so her face and hair stay 100% locked to the references), "
         "then ONE clean hard cut (no dissolve, no crossfade, no ghosting) to Minho. Jiwon stays standing in the doorway the whole time before the cut; she never sits and never re-enters.\n"
         "SHOT TIMELINE:\n"
         "[0.0-2.0s] Starting from the first frame: Jiwon stands in the arched doorway holding " + e["b_prop"] + ", looks into the living room and notices the mess; her eyes begin to widen.\n"
         "[2.0-3.0s] FREEZE BEAT: Jiwon holds completely still in the doorway, frozen in comic disbelief.\n"
         "[3.0-5.8s] Gentle push-in that stays a MEDIUM BUST-UP of Jiwon (chest, shoulders, cream knit cardigan, single dark brown low wavy ponytail at the nape, doorway visible, exact same face and hair as the references): eyes widen in comic shock, mouth opens slightly, and " + e["b_react"] + ".\n"
         "[5.8-9.0s] Clean hard cut (no dissolve) to Minho " + e["b_offer"] + ". MOCHI the white cat is visible naturally " + e["mochi"] + ".\n"
         "Exactly one mother, one boy, one corgi, one white cat, never duplicated. No text anywhere.\n")
    c_start = head + REF_C + "\n" + CHARS + "\n" + SET + "\n" + fmt(e["c_start"], e) + "\n"
    c = (head + REF_C + "\n" + CHARS + " 8 seconds. Warm heartwarming finale that loops cleanly.\n"
         "CAMERA LANGUAGE: starts from low kid-eye-level and rises smoothly upward as Jiwon hugs Minho, then smooth tilt down to the floor for the loop. Medium shots only, no extreme face close-up; Jiwon's single low ponytail and hair color stay exactly as in the references, her head never cropped.\n"
         "SHOT TIMELINE:\n" + "\n".join(fmt(b, e) for b in e["c_beats"]) + "\n"
         "Exactly one mother, one boy, one corgi, one white cat. All faces and heads always fully visible. No text anywhere.\n")
    return {"A_start.txt": a_start, "A.txt": a, "B_start.txt": b_start, "B.txt": b, "C_start.txt": c_start, "C.txt": c}

def upload_md(e):
    n = e["n"]
    return (f"# EP{n} 업로드 패키지 — {e['title']} · 스토리 편\n"
      f"- 파일: episodes/ep{n}/ep{n}_final.mp4 (제작 전, 조립 후 길이·콘택트 시트 검수 결과 기입)\n"
      f"- 설정: 인스타그램 릴스 단독 운영 (원본 비율, **AI 콘텐츠 라벨 ON**, 페이스북 교차 게시 OFF), 예정 슬롯 {e['date']} ({e['dow']}) 10:00 KST\n\n"
      "## 스토리 편 + 간결 3줄 한/영 캡션(해시태그 5개) + 2지선다 밸런스 고정 댓글\n\n"
      "**캡션 (KO/EN, 인스타 — 간결 3줄, 이모지 없음)**\n"
      + FENCE + "\n"
      f"{e['cap_ko']}\n{e['cap_minho']}\n{e['cap_en']}\n\n{e['tags']}\n"
      + FENCE + "\n\n"
      "**고정 첫 댓글 (이모지 없음, 2지선다 초간단 밸런스)**\n"
      + FENCE + "\n"
      f"{e['pin']}\n"
      + FENCE + "\n")

SND_LOOP = {"flour": "tap", "confetti": "paper", "blanket": "poof", "cream": "tap", "tape": "roll", "towel": "poof"}
SND_TEX = {"flour": "puff", "confetti": "flutter", "blanket": "cloth", "cream": "squirt", "tape": "rip", "towel": "cloth"}

def sound_py(e):
    n = e["n"]; kind = e["snd"]
    base = open(f"{ROOT}/episodes/ep19/assets/make_sound.py", encoding="utf-8").read()
    helpers = base.split("# Loop start 'tuk'")[0]
    tail_norm = base.split("# Normalize raw softly")[1].replace("ep19", f"ep{n}")
    extra = '''
def tap(dur=0.12, gain=0.60):
    # Small object 'tok' on floor (identical at start & end for seamless loop)
    n = int(dur * SR); out = []; r = random.Random(20); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.25 * (r.uniform(-1, 1) - lp)
        s = math.sin(2*math.pi*230*t)*math.exp(-42*t) + 0.5*math.sin(2*math.pi*560*t)*math.exp(-75*t) + lp*0.55*math.exp(-80*t)
        out.append(s * gain)
    return out

def poof(dur=0.22, gain=0.60):
    # Soft fluffy pillow/towel 'poof' (identical at start & end)
    n = int(dur * SR); out = []; r = random.Random(25); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.08 * (r.uniform(-1, 1) - lp)
        s = lp * 2.2 * math.exp(-16*t) + 0.6*math.sin(2*math.pi*120*t)*math.exp(-22*t)
        out.append(s * gain)
    return out

def roll(dur=0.55, gain=0.45):
    # Tape roll rolling on wooden floor (identical at start & end)
    n = int(dur * SR); out = []; r = random.Random(24); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.2 * (r.uniform(-1, 1) - lp)
        wob = 0.55 + 0.45*math.sin(2*math.pi*11*t)
        s = (lp*1.2 + 0.35*math.sin(2*math.pi*180*t)) * wob * math.exp(-2.2*t)
        out.append(s * gain)
    return out

def puff(dur=0.5, gain=0.22, seed=3):
    # Flour puff: airy noise burst
    n = int(dur * SR); out = []; r = random.Random(seed); lp = 0.0; prev = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.35 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        env = math.sin(math.pi * min(1.0, t / dur)) * math.exp(-3.0 * t)
        out.append((hp * 1.6 + lp * 0.8) * env * gain)
    return out

def rip(dur=0.45, gain=0.30, seed=5):
    # Tape peel/rip: stuttering crackle
    n = int(dur * SR); out = []; r = random.Random(seed); prev = 0.0; lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.5 * (r.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp
        stutter = 1.0 if math.sin(2*math.pi*38*t) > -0.2 else 0.15
        env = math.sin(math.pi * min(1.0, t / dur))
        out.append(hp * 2.2 * stutter * env * gain)
    return out

def squirt(dur=0.30, gain=0.26):
    # Whipped-cream piping 'pfft'
    n = int(dur * SR); out = []; r = random.Random(23); lp = 0.0
    for i in range(n):
        t = i / SR
        lp += 0.45 * (r.uniform(-1, 1) - lp)
        env = min(1.0, t / 0.03) * math.exp(-6.0 * t)
        out.append(lp * env * gain * 1.6)
    return out
'''
    loop_fn = {"tap": "tap()", "paper": "paper_rustle(0.30, 0.55, 11)", "poof": "poof()", "roll": "roll()"}[SND_LOOP[kind]]
    tex_lines = {
      "puff":   ["add(A*0.30, puff(0.5, 0.24, 3))", "add(A*0.42, puff(0.5, 0.22, 4))", "add(A*0.55, puff(0.45, 0.20, 6))"],
      "flutter":["add(A*0.30, paper_rustle(0.5, 0.24, 3))", "add(A*0.45, paper_rustle(0.6, 0.22, 4))", "add(A*0.62, paper_rustle(0.5, 0.20, 6))"],
      "cloth":  ["add(A*0.30, paper_rustle(0.6, 0.18, 3))", "add(A*0.48, poof(0.22, 0.30))", "add(A*0.62, paper_rustle(0.5, 0.18, 6))"],
      "squirt": ["add(A*0.30, squirt(0.3, 0.26))", "add(A*0.42, squirt(0.3, 0.24))", "add(A*0.55, squirt(0.3, 0.22))"],
      "rip":    ["add(A*0.30, rip(0.45, 0.30, 5))", "add(A*0.45, rip(0.45, 0.28, 6))", "add(A*0.60, rip(0.40, 0.26, 7))"],
    }[SND_TEX[kind]]
    body = '''
# Timing is relative to the real shot boundaries (passed by assemble.sh), so beats follow trims.
A = float(sys.argv[2]) if len(sys.argv) > 2 else DUR * 9.0 / 26.0
AB = float(sys.argv[3]) if len(sys.argv) > 3 else DUR * 18.0 / 26.0
B = AB - A
C0 = AB

LOOP = lambda: ''' + loop_fn + '''

# Loop start (matches loop end)
add(0.15, LOOP(), 1.0)

# Playful pizzicato/marimba bed through Shot A, stops before Mom's freeze in Shot B
notes = [523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880.0, 783.99]
freeze_start = A + B * 0.22
step = 0
t = 0.45
while t < freeze_start - 0.1:
    f = notes[step % len(notes)]
    add(t, pizz(f, 0.22, 0.13))
    if step % 2 == 0:
        add(t + 0.20, marimba(f * 0.5, 0.26, 0.11))
    step += 1
    t += 0.40

# Shot A beats
add(0.6, paper_rustle(0.5, 0.14, 7))
''' + "\n".join(tex_lines) + '''
add(A*0.36, swish(0.22, 400, 760, 0.22))    # Minho dashes
add(A*0.72, paper_rustle(0.8, 0.22, 21))    # Bori transformation
add(A*0.80, boop(380, 560, 0.16, 0.28))     # transformed Bori deadpan blink
add(A*0.90, bell_ting(0.45, 2093.0, 0.16))  # Minho arms-up sparkle
add(A*0.93, bell_ting(0.65, 2637.0, 0.30))  # Mochi's silver bell 'ting'

# Shot B beats (starts on Mom in the doorway)
add(A + B*0.12, boop(300, 420, 0.12, 0.22))
# silent freeze A+B*0.22 .. A+B*0.33
add(A + B*0.40, boop(320, 680, 0.18, 0.32)) # Mom's shocked push-in
add(A + B*0.56, boop(580, 880, 0.14, 0.30)) # small gag on Mom (nose/head/sleeve)
add(A + B*0.66, bell_ting(0.35, 1760.0, 0.22)) # hard cut to proud Minho

# Shot C beats
add(C0 + 0.3, warm_chord([261.63, 329.63, 392.00, 523.25], 2.5, 0.16))
add(C0 + 2.2, warm_chord([293.66, 369.99, 440.00, 587.33], 2.8, 0.18))  # hug swell
add(C0 + 2.8, bell_ting(0.55, 2093.0, 0.20))
add(C0 + 3.8, bell_ting(0.55, 2637.0, 0.22))
add(C0 + 5.8, paper_rustle(1.0, 0.14, 8))
add(max(0.0, DUR - 0.22), LOOP(), 1.0)  # loop end = start

# Normalize raw softly'''
    return helpers + extra + body + tail_norm

ASSEMBLE = r'''#!/usr/bin/env bash
# EP__N__ assembly: shots/A.mp4 + shots/B.mp4 + shots/C.mp4 -> ep__N___final.mp4 (1080x1920, 30fps, -14 LUFS) + contact_sheet.jpg (1fps)
# Optional trims in seconds, after inspecting each shot for dissolve/ghost frames:
#   A_START A_END B_START B_END C_START C_END      e.g.  B_END=8.6 bash assets/assemble.sh
#   B_SKIP_START B_SKIP_END   cut out a dissolve inside Shot B (e.g. around the hard cut to Minho)
set -euo pipefail
cd episodes/ep__N__
mkdir -p assets

for f in shots/A.mp4 shots/B.mp4 shots/C.mp4; do
  [ -f "$f" ] || { echo "missing $f"; exit 1; }
done

dur_of() { ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$1"; }
DA=$(dur_of shots/A.mp4); DB=$(dur_of shots/B.mp4); DC=$(dur_of shots/C.mp4)
A_START=${A_START:-0}; A_END=${A_END:-$DA}
B_START=${B_START:-0}; B_END=${B_END:-$DB}
C_START=${C_START:-0}; C_END=${C_END:-$DC}
B_SKIP_START=${B_SKIP_START:-}; B_SKIP_END=${B_SKIP_END:-}

NORM="fps=30,scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS-STARTPTS"
if [ -n "$B_SKIP_START" ] && [ -n "$B_SKIP_END" ]; then
  FC="[0:v]trim=start=$A_START:end=$A_END,$NORM[v0];
[1:v]trim=start=$B_START:end=$B_SKIP_START,$NORM[v1a];
[1:v]trim=start=$B_SKIP_END:end=$B_END,$NORM[v1b];
[2:v]trim=start=$C_START:end=$C_END,$NORM[v2];
[v0][v1a][v1b][v2]concat=n=4:v=1:a=0[vout]"
else
  FC="[0:v]trim=start=$A_START:end=$A_END,$NORM[v0];
[1:v]trim=start=$B_START:end=$B_END,$NORM[v1];
[2:v]trim=start=$C_START:end=$C_END,$NORM[v2];
[v0][v1][v2]concat=n=3:v=1:a=0[vout]"
fi

ffmpeg -y -i shots/A.mp4 -i shots/B.mp4 -i shots/C.mp4 -filter_complex "$FC" -map "[vout]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p assets/ep__N___video_only.mp4 -loglevel error

DUR=$(dur_of assets/ep__N___video_only.mp4)
ADUR=$(python3 -c "print(round($A_END - $A_START, 3))")
if [ -n "$B_SKIP_START" ] && [ -n "$B_SKIP_END" ]; then
  BDUR=$(python3 -c "print(round(($B_SKIP_START - $B_START) + ($B_END - $B_SKIP_END), 3))")
else
  BDUR=$(python3 -c "print(round($B_END - $B_START, 3))")
fi
AB=$(python3 -c "print(round($ADUR + $BDUR, 3))")
python3 assets/make_sound.py "$DUR" "$ADUR" "$AB"

ffmpeg -y -i assets/ep__N___sound_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 1 assets/ep__N___sound.wav -loglevel error

ffmpeg -y -i assets/ep__N___video_only.mp4 -i assets/ep__N___sound.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -ar 48000 -ac 1 -shortest -movflags +faststart ep__N___final.mp4 -loglevel error

ffmpeg -y -i ep__N___final.mp4 -vf "fps=1,scale=180:320,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x5" contact_sheet.jpg -loglevel error

ffprobe -v error -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,sample_rate,channels -show_entries format=duration -of compact ep__N___final.mp4
ffmpeg -hide_banner -i ep__N___final.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 || true
'''.replace('$', '$')

queue = {"created_at": "2026-12-28T14:30:00+09:00",
 "requested_by": "정민 님 2026-12-28 '7일분 세이브 영상 만들어놔'",
 "note": "7일분 세이브 대기열. 게시는 매일 10:00 KST 인스타 릴스, 정민 님 허락 범위 안에서만. 각 편은 콘택트 시트 얼굴 일관성 검수 통과 후 ready로 변경.",
 "episodes": []}

queue["episodes"].append({"episode": 19, "publish_date": "2026-12-29", "status": "ready",
  "title": "엄마의 뜨개질 실타래, 민호의 비밀 거미줄 요새 (Mom's Yarn Basket — Minho's Cozy Yarn Fort)",
  "video": f"{ROOT}/episodes/ep19/ep19_final.mp4", "upload_package": f"{ROOT}/episodes/ep19/upload_package.md",
  "pinned_comment": "집이 순식간에 실타래 천지가 됐을 때, 당신이라면? 1. 일단 사진부터 찍기 2. 바로 정리 시작하기"})

for e in EPS:
    n = e["n"]
    d = f"{ROOT}/episodes/ep{n}"
    for sub in ["prompts", "assets", "shots", "frames"]:
        os.makedirs(f"{d}/{sub}", exist_ok=True)
    open(f"{d}/script_final.md", "w", encoding="utf-8").write(script_md(e))
    open(f"{d}/upload_package.md", "w", encoding="utf-8").write(upload_md(e))
    for fn, txt in prompts(e).items():
        open(f"{d}/prompts/{fn}", "w", encoding="utf-8").write(txt)
    open(f"{d}/assets/make_sound.py", "w", encoding="utf-8").write(sound_py(e))
    p = f"{d}/assets/assemble.sh"
    open(p, "w", encoding="utf-8").write(ASSEMBLE.replace("__N__", str(n)))
    os.chmod(p, 0o755)
    queue["episodes"].append({"episode": n, "publish_date": e["date"], "status": "prompts_ready",
      "title": e["title"], "folder": d, "video": f"{d}/ep{n}_final.mp4",
      "upload_package": f"{d}/upload_package.md", "pinned_comment": e["pin"]})

json.dump(queue, open(f"{ROOT}/ops/reserve_queue.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("done")
