# EP7 "박스 기차 출발합니다" (The Cardboard Box Train) — 최종 대본 + 샷 프롬프트 (2026-12-14 월 저녁 KST, 사전 제작)

로그라인: 택배 상자 하나에 빨간 종이접시 바퀴를 붙인 민호가 멈추지 못하고 상자를 줄줄이 이어 거실을 돌아 현관까지 가는 박스 기차를 만들고, 택배 상자를 안고 현관문을 연 엄마는 발끝에서 시작되는 기차 앞에서 얼음 — 손에서 미끄러진 상자가 '쿵' 하고 딱 기차의 마지막 칸이 되고 포니테일이 쭈뼛. 민호는 빨간 종이 차장 모자를 엄마 머리에 씌워 준다.

- 길이 목표 **25.15초** = 블록 A 10.5초 사용(12초 생성) + 블록 B 11.0초(11초 생성) − 휩 겹침 0.25 + 블록 C 3.9초(5초 생성). EP6 3블록 구성 그대로(엔딩 분리 클립, 시작 이미지 지정, 2인).
- 장소: 거실(EP1) + **현관·복도 첫 등장**(바이블 4장 세트: 하늘색 현관문(번호·글자 없음), 석재 타일 단차, 원목 신발장, 노란 우비 고리, 둥근 거울). = 이번 편 세계관 확장 1개.
- 출연: 민호·엄마 지원·보리 + 모찌(별도 원경 컷). 아빠·할머니 없음.
- 강한 색 1개: **광택 있는 토마토 레드 종이접시 바퀴**(크라프트 갈색 상자·꿀빛 오크 바닥 위에서 튐). 첫 프레임 = 렌즈를 향해 회전하며 날아오는 빨간 종이접시 + 그 뒤 민호 얼굴(EP4 분홍 쿠션 훅 템플릿).
- 이전 편 소재 불겹침: EP1 뽁뽁이 / EP2 풍선 / EP3 밀가루 눈 / EP4 쿠션 성 / EP5 거품 / EP6 별 스티커 → **EP7 상자 이어 붙이기(만들기)**. 주간 계획 (3) '쌓기/만들기' 계열 중 '박스 기차'. (이불 터널은 EP4 쿠션 성과 재료가 겹쳐 제외)
- 에스컬레이션(같은 행동 = 상자에 바퀴 붙여 잇기): ① 상자 1개 + 바퀴 4개 → ② 보리 칸 연결 2칸 → ③ 상자를 줄줄이 끌어와 기차가 길어짐 → ④ 거실을 한 바퀴 돌아 아치 지나 현관문까지 이어진 수십 칸 기차.
- 모찌: **B 블록 첫 컷 = 별도 원경 컷**. B_start 이미지 자체가 '거실 창틀(전경) 너머 마당 건너 옆집 건물의 작은 창 속 모찌(화면 폭 10% 이하)'. 영상 B가 모찌를 망치면 assemble.sh `MOCHI_STILL=1`로 B_start 스틸 슬로 푸시인으로 대체(추가 생성 0).
- 러닝 개그: 보리 정면 무표정 7회째(박스 칸에 앉아, 옆 바퀴가 덜덜 멈춤), 엄마 쭈뼛 머리 4회째(상자 '쿵' 직후), 엄마는 '들고 있던 걸 떨어뜨림'(바이블 3장 규칙) — 떨어진 상자가 기차 마지막 칸이 되는 시각 반전.
- 루프: 첫 소리 = 종이접시 '휘릭'(회전 바람 소리), 끝 소리 = 민호가 렌즈로 던진 종이접시 '휘릭'(같은 샘플). 그림도 빨간 접시 → 빨간 접시(끝: 화면 가득 빨간 접시 / 처음: 렌즈로 날아오는 빨간 접시).
- 안전: 민호는 바닥에 놓인 낮은 상자 안에만 앉음(가구·높은 곳 안 올라감). 보리는 뚜껑 열린 낮은 상자에 머리·가슴 내놓고 편히 앉음(갇히지 않음, 상자 날개가 얼굴 안 가림). 종이접시는 가볍고 부드러운 소품, 사람에게 안 맞음(렌즈로만). 상자 떨어짐은 기차 칸 위로 '통' 튕김, 아무도 안 맞고 안 넘어짐. 상자·접시·모자 전부 무지(글자·로고·송장·테이프 글씨 없음).
- 부재 개그 없음: 개그는 모두 보이는 것(날아오는 접시, 길어지는 기차, 발끝 기차, 마지막 칸이 된 택배 상자, 쭈뼛 머리, 차장 모자).

## 대본
### 블록 A (12s 생성, 0–10.5 사용) — 거실 → 현관 방향
| 시간 | 카메라 | 내용 | 소리 |
|---|---|---|---|
| 0–1.5 | 바닥 높이 로우, 렌즈 정면 → 휩 다운 | (진행 중) 상자에 앉은 민호가 던진 빨간 종이접시가 회전하며 렌즈로 날아와 화면을 빨갛게 덮음 → 휩 → 민호가 접시를 상자 옆면에 '퉁' 바퀴로 붙임(접시 스쿼시), 두 주먹 번쩍 | 휘릭(루프) + 퉁 + 그루브 시작 |
| 1.5–4 | 상자 주위를 도는 핸드헬드 오빗(아이 키 높이) | 민호가 바퀴 4개 퉁퉁퉁, 보리가 뒤 작은 상자에 폴짝(착지 스쿼시&스트레치) 머리·가슴 내놓고 정면 무표정. 민호 정수리 머리카락 '띵' → 아치 옆 빈 상자 더미를 봄 | 퉁퉁 · 보잉 · 띵 |
| 4–6.5 | 휩팬 → 낮은 측면 트래킹 | 민호가 까치발로 통통(스트레치) 빈 상자를 하나씩 끌어와 꼬리에 잇고 바퀴 두 개씩 퉁퉁 — 기차가 칸칸이 길어짐, 보리 졸졸 | 쓱-퉁 리듬 |
| 6.5–9 | 바닥에서 솟는 크레인 업 → 하이 탑다운 천천히 회전 | 수십 칸 박스 기차가 러그·커피 테이블·소파를 감고 흰 아치를 지나 현관 복도 끝 하늘색 현관문까지. 맨 앞 키 큰 기관차 상자(휴지심 굴뚝)에 민호, 뒤 칸에 보리, 둘이 칙칙폭폭 좌우로 흔들 | 상승 아르페지오 + 칙칙 + 뿌뿌 |
| 9–10.5 | 기차를 따라 현관문 쪽 바닥 높이 슬로 푸시인 | 현관문 손잡이가 '철컥' 돌아가고 문틈에 황금빛. 전경에 민호·보리 머리가 상자 위로 쏙 나란히 문 쪽을 봄, 보리 귀 쫑긋 | 철컥 · 음악 유지 |
| (10.5–12) | 같은 구도 홀드 | **사용 안 함**(마지막 컷 전환 뒤 복제 고위험 구간 — 프롬프트도 '새 컷 없이 홀드') | — |

### 블록 B (11s) — 모찌 원경 → 현관
| 시간 | 카메라 | 내용 | 소리 |
|---|---|---|---|
| 0–1.6 | 거실 창 너머 원경, 아주 느린 푸시인(B_start) | 전경 흰 창틀·속커튼 사이, 마당 건너 옆집 건물의 작은 창 안쪽 창턱에 작은 모찌, 천천히 한 번 깜빡 | 팅 |
| 1.6–3.4 | 빠른 휩팬 → 현관 바닥 높이, 기차 마지막 칸 뒤(전경 빨간 바퀴)에서 현관문 정면(역광) | 하늘색 현관문이 열리고 황금빛 역광 속 엄마가 무지 택배 상자를 두 손에 안고 콧노래하며 들어옴 → 발끝에서 시작되는 기차를 보고 한 발 든 채 정지. **음악 '딱' 정지(무음 0.55초)** | 문 끼익 · 콧노래 · 숨 들이쉼 · 정적 |
| 3.4–6 | 엄마 3연속 클로즈업(점점 타이트) | ① 눈 휘둥그레 ② 'O'입, 손에서 택배 상자가 미끄러져 '쿵' 하고 기차 맨 끝에 딱 얹혀 새 칸이 됨 ③ 포니테일 쭈뼛 | 쿵 · 보잉 |
| 6–7.8 | 정면 고정, 보리 눈높이 | 박스 칸에 앉은 보리, 옆 빨간 바퀴가 덜덜 돌다 멈춤, 카메라 정면 무표정 + 천천히 한 번 깜빡 | 삑 |
| 7.8–11 | 로우 히어로 → 슬로 푸시인 | 민호가 기관차에서 폴짝 나와 빨간 종이 차장 모자를 두 손으로 받들고 달려옴, 엄마가 무릎 꿇자 머리에 쏙 씌움. 엄마 웃음 터짐, 꼭 안음(보리는 뒤 칸에 작게). 새 컷 없이 포옹 홀드 | 사락 · 포옹 화음 |

### 블록 C (5s 생성, 0–3.9 사용 — 시작 이미지 C_start, 2명)
| 시간 | 카메라 | 내용 | 소리 |
|---|---|---|---|
| 0–2.2 | 투샷 클로즈업, 아주 느린 푸시인 | 빨간 종이 모자 쓴 엄마(포니테일 쭈뼛)가 눈 감고 웃으며 민호와 뺨 맞댐. 민호가 카메라 보며 한쪽 눈썹 + 씩 → 가슴 노란 별 반짝 | 도미솔 + 반짝 |
| 2.2–3.3 | 같은 축 | 민호가 빨간 종이접시를 렌즈로 휙 — 회전하며 커져 화면 가득 빨강 | 휘릭(루프, 3.3 정점) |
| 3.3–3.9 | 홀드 | 화면 가득 빨간 접시(→ 첫 프레임의 날아오는 빨간 접시로 루프) | — |

## 생성 예산
- 이미지 3: A_start, B_start(모찌 원경), C_start. 영상 3: A 12s, B 11s, C 5s (모두 9:16 세로). 리롤은 샷당 최대 1회.
- 저장: assets/A_start.jpg, assets/B_start.jpg, assets/C_start.jpg / shots/A.mp4, shots/B.mp4, shots/C.mp4

## 레퍼런스 파일 (모두 박스에 실제 존재 확인, 2026-12-14)
| 생성물 | 첨부 순서 (IMAGE_n) |
|---|---|
| A_start | 1 refs/ep01_refs/minho_a.jpg · 2 episodes/ep01/assets/bori_sheet.jpg · 3 episodes/ep01/assets/livingroom_clean_plate.jpg · 4 episodes/ep04/assets/A_start.jpg (날아오는 단색 물체 훅 구도·조명 참고) |
| B_start | 1 episodes/ep02/assets/mochi_sheet.jpg · 2 episodes/ep01/assets/livingroom_clean_plate.jpg (거실 창 참고) |
| C_start | 1 refs/ep01_refs/jiwon_a.jpg · 2 refs/ep01_refs/minho_a.jpg · 3 episodes/ep06/assets/C_start.jpg (복제 없이 성공한 2인 뺨 맞댐 구도 참고) |
| 영상 A | IMAGE_0 episodes/ep07/assets/A_start.jpg · IMAGE_1 ep01/refs/minho_a.jpg · IMAGE_2 ep01/assets/bori_sheet.jpg · IMAGE_3 ep01/assets/livingroom_clean_plate.jpg |
| 영상 B | IMAGE_0 episodes/ep07/assets/B_start.jpg · IMAGE_1 ep01/refs/jiwon_a.jpg · IMAGE_2 ep01/refs/minho_a.jpg · IMAGE_3 ep01/assets/bori_sheet.jpg · IMAGE_4 ep02/assets/mochi_sheet.jpg |
| 영상 C | IMAGE_0 episodes/ep07/assets/C_start.jpg · IMAGE_1 ep01/refs/jiwon_a.jpg · IMAGE_2 ep01/refs/minho_a.jpg |
(상대 경로는 모두 저장소 루트 기준)

---

## 이미지 프롬프트 (그대로 복사)
### A_start (9:16)
```
Vertical 9:16 frame. STYLE: premium feature-film-quality stylized 3D animation, soft rounded character design, big sparkling expressive eyes, glossy detailed hair strands, warm subsurface-scattering skin, rich material detail (corrugated cardboard texture, glossy paper, honey-oak wood grain). Dramatic low-key golden-hour lighting: strong warm backlight from the tall living-room window directly behind the boy creating a glowing rim light around his hair, shoulders and the corgi's ears, visible volumetric light rays and floating dust motes sparkling in the beams, warm lens flare, deep amber shadows in the corners, filmic contrast, rich saturated warm colors (amber, honey oak, kraft brown, TOMATO RED, mint).
CAMERA: camera low on the living-room floor, slight wide lens, frozen action moment, as if the object is about to hit the lens.
SCENE: Minho's family living room (warm light-oak herringbone floor, round cream wool rug, beige oatmeal sofa with one sage-green cushion and one dusty-pink cushion, low round wooden coffee table, tall window with white sheer curtains, white arched doorway on the right). MINHO sits inside one plain open kraft-brown cardboard box on the floor and has just flung one glossy TOMATO-RED round paper plate straight at the camera like a frisbee: the red plate is in the extreme foreground in the lower right of the frame, big, tilted, spinning toward the lens with motion blur on its rim. Minho's face stays fully visible in the upper center, not covered by the plate: throwing arm still extended toward the lens, huge excited open-mouth grin, cowlick tuft springing up, a small stack of more red paper plates in his lap. Beside his box BORI sits on the floor facing the lens with a perfectly deadpan stare. Behind them, soft focus, a pile of empty plain cardboard boxes next to the arched doorway.
Minho, a cute 4-to-5-year-old Korean boy with toddler proportions (large head, short limbs), chubby round face with rosy cheeks, big dark-brown eyes, thick messy black bowl-cut hair with one small cowlick tuft on top, wearing a mint-green crew-neck t-shirt with one yellow five-pointed star on the chest, navy-blue shorts and RED SOCKS on both feet, no shoes indoors.
Bori, a chubby Pembroke Welsh corgi, golden-tan fur with a white chest, belly and paws, big upright pointed ears, short legs, a fluffy round bottom, small black nose, dark expressive deadpan eyes, wearing a plain red triangle bandana around the neck.
Minho wears RED SOCKS on both feet. Exactly one boy and one corgi. The boxes are plain kraft cardboard with no text, no labels, no logos, no shipping stickers; the paper plates are plain glossy red with no pattern. No text anywhere.
```

### B_start (9:16) — 모찌 별도 원경 컷
```
Vertical 9:16 frame. STYLE: premium feature-film-quality stylized 3D animation, rich material detail, soft rounded design. Dramatic low-key golden-hour lighting: the late-afternoon December sun sits low behind the neighbor's building, strong warm backlight glowing around its edges and on its window glass, visible volumetric light rays and floating dust motes sparkling in the foreground air inside our room, warm lens flare, deep amber shadows on the inner window frame, filmic contrast, rich saturated warm colors (amber, honey, soft white, a touch of light blue).
CAMERA: from inside Minho's family living room looking out through the tall window, long lens. The white window frame and the edges of the white sheer curtains frame the foreground, dark and slightly out of focus; in the very bottom corner, soft focus, the edge of a plain kraft cardboard box with a glossy tomato-red paper-plate wheel sits on the floor.
SCENE: outside, across a wide courtyard gap with bare winter tree branches, the neighbor's apartment building stands far away across the gap. In ONE small window of that building, INSIDE the neighbor's window frame, on the inner windowsill behind the glass, sits MOCHI: tiny in the frame, less than one tenth of the frame width, placed in the upper-middle third, still clearly readable as a fluffy white cat with a light-blue collar, looking toward us with an unimpressed half-lidded stare. The neighbor's other windows are plain, dark, with warm reflections.
MOCHI, the neighbor's cat: a very fluffy chubby pure-white cat with a flat round face, half-lidded pale-green eyes, permanently unimpressed deadpan expression, small light-blue collar with a tiny silver bell.
Exactly one cat, small, far across the gap, inside the neighbor's window frame behind the glass; the cat is not on our side and not outside on any ledge. No people. No text, numbers or signs anywhere.
```

### C_start (9:16) — 엔딩 분리 클립용, 2인
```
Vertical 9:16 frame. STYLE: premium feature-film-quality stylized 3D animation, soft rounded character design, big sparkling expressive eyes, glossy detailed hair strands, warm subsurface-scattering skin, rich material detail. Dramatic low-key golden-hour lighting: strong warm backlight from the sunlit living-room archway at the far end of the entrance hallway directly behind them, creating a glowing rim light around both heads and the paper hat, visible volumetric light rays and floating dust motes sparkling in the beams, warm lens flare, deep amber shadows, filmic contrast, rich saturated warm colors (amber, honey oak, TOMATO RED, cream, mint).
CAMERA: intimate two-shot close-up at Minho's eye level, chest-up, both faces filling the frame.
SCENE: in the entrance hallway of the apartment (light-oak floor, round mirror on the wall), behind them in soft bokeh a long line of plain kraft cardboard boxes with glossy red paper-plate wheels. JIWON kneels and hugs MINHO cheek to cheek, eyes closed, laughing warmly; a plain folded TOMATO-RED paper conductor's hat (boat-shaped folded paper) sits on top of her head; her low ponytail sticks playfully straight up behind it. MINHO, cheek pressed to hers, looks straight into the lens with one eyebrow raised and a sly little smile; in his free hand at his side he holds one glossy tomato-red paper plate; the yellow star on his mint t-shirt glints.
Minho, a cute 4-to-5-year-old Korean boy with toddler proportions (large head, short limbs), chubby round face with rosy cheeks, big dark-brown eyes, thick messy black bowl-cut hair with one small cowlick tuft on top, wearing a mint-green crew-neck t-shirt with one yellow five-pointed star on the chest, navy-blue shorts and RED SOCKS on both feet, no shoes indoors.
Jiwon, Minho's mother, a warm Korean woman in her early thirties, soft oval face, large expressive dark-brown eyes, dark brown hair in a low loose ponytail with a few face-framing strands, wearing an open cream knit cardigan over a light-blue top, beige trousers and beige house socks, slim gentle build.
Exactly two people: one boy and one woman, no one else in the frame, no dog. Her hair is dark brown. The hat, boxes and plate are plain with no text or logos. No text anywhere.
```

## 영상 프롬프트 (그대로 복사 — 헤더 포함 완성본)
### 영상 A — 12s, 9:16, IMAGE_0 = A_start (0–10.5만 사용)
```
Cinematic stylized 3D animated comedy short, premium feature-film quality, vertical 9:16, 12 seconds, no dialogue, no text, no subtitles. Soft rounded character design, big sparkling expressive eyes, glossy hair strands, warm subsurface skin, rich material detail (corrugated cardboard, glossy paper plates, honey-oak wood grain). Dramatic low-key golden-hour lighting: strong warm backlight from the tall living-room window, glowing rim light, volumetric light rays, floating dust motes sparkling, warm lens flare, deep amber shadows, filmic contrast, rich saturated warm colors with glossy TOMATO-RED paper-plate wheels as the one strong accent color against kraft-brown cardboard. Exaggerated animation: squash and stretch, smear frames on fast moves, snappy comedic timing, every movement bouncing to an upbeat 115 BPM beat.
CAMERA LANGUAGE: a different angle and a different camera move every 1.5-3 seconds — floor-level push, handheld orbit, whip pan with motion blur into low side tracking, crane up into a slowly rotating top-down view, floor-level slow push-in. Transitions are whip pans / motion-blur moves, not slow cross-dissolves.
CHARACTERS (identical from start to end, use the reference images):
MINHO: a cute 4-to-5-year-old Korean boy with toddler proportions (large head, short limbs), chubby round face with rosy cheeks, big dark-brown eyes, thick messy black bowl-cut hair with one small cowlick tuft on top, mint-green crew-neck t-shirt with one yellow five-pointed star on the chest, navy-blue shorts and RED SOCKS on both feet, no shoes indoors.
BORI: a chubby Pembroke Welsh corgi, golden-tan fur with a white chest, belly and paws, big upright pointed ears, short legs, a fluffy round bottom, small black nose, dark deadpan eyes, plain red triangle bandana.
CONTINUITY LOCKS: exactly one boy and exactly one corgi the whole time; nobody duplicates or splits. Bori stays the same small corgi size relative to Minho. Minho keeps RED SOCKS on both feet and one yellow star on his shirt. Boxes are plain kraft cardboard with no text, labels or logos; wheels are plain glossy tomato-red paper plates. Minho only sits in low open boxes on the floor and never climbs on furniture. Bori rides calmly in an open low box with his head and chest out, never trapped, flaps never cover any face. Nobody falls.
SET: Minho's family living room — warm light-oak herringbone floor, round cream wool rug, beige oatmeal sofa with one sage-green and one dusty-pink cushion, low round wooden coffee table, tall window with white sheer curtains, white arched doorway on the right opening onto the entrance hallway with a plain pale-blue front door at its end (no numbers or text). Late-December late-afternoon sun pours through the window.
SHOT LIST:
[0-1.5s] Start exactly from the start image, floor level: the glossy red paper plate spins straight into the lens and fills the frame red for an instant, then a quick whip down with motion blur: Minho slaps a red plate onto the side of his cardboard box as a wheel, the plate squashes flat then springs back; Minho throws both fists up.
[1.5-4s] Handheld orbit around the box at child height: Minho pats four red plate wheels onto the box, pat-pat-pat to the beat. Bori hops into a second small open box behind it with a squash-and-stretch landing and sits with his head and chest out, deadpan, facing the lens. Minho's cowlick tuft springs straight up — idea! — and he looks at the pile of empty boxes by the arched doorway.
[4-6.5s] Whip pan with motion blur into a low side tracking shot: Minho bounces along on tiptoes with exaggerated stretch, dragging empty boxes one after another and lining them up nose to tail, slapping two red plate wheels onto each one; the train grows longer box by box while Bori trots after him.
[6.5-9s] Crane up from the floor into a high top-down view, slowly rotating: a long winding cardboard box train with dozens of red paper-plate wheels snakes around the cream rug, the coffee table and the sofa, then out through the white arched doorway and down the entrance hallway right up to the pale-blue front door. A tall engine box with a cardboard-tube chimney leads; Minho sits in it pulling an imaginary whistle, Bori rides in the car behind him; both sway side to side like a chugging train.
[9-10.5s] Slow push-in at floor level along the train toward the front door at the end of the hallway: the front door handle turns and warm golden light glints in the gap as if someone is coming home. In the foreground Minho and Bori pop their heads up out of their boxes side by side and both look toward the door; Bori's ears perk up.
[10.5-12s] Hold exactly this framing, nothing new happens, no new cut, no new characters.
```

### 영상 B — 11s, 9:16, IMAGE_0 = B_start
```
Cinematic stylized 3D animated comedy short, premium feature-film quality, vertical 9:16, 11 seconds, no dialogue, no text, no subtitles. Soft rounded character design, big sparkling expressive eyes, glossy hair strands, warm subsurface skin, rich material detail (corrugated cardboard, glossy paper, knit fabric, honey-oak wood). Dramatic low-key golden-hour lighting: strong warm backlight, glowing rim light, volumetric light rays, floating dust motes sparkling, warm lens flare, deep amber shadows, filmic contrast, rich saturated warm colors with glossy TOMATO-RED paper-plate wheels as the one strong accent color against kraft-brown cardboard. Exaggerated animation: squash and stretch, smear frames on fast moves, snappy comedic timing, every movement bouncing to an upbeat 115 BPM beat; a frozen beat of total stillness before the reaction.
CAMERA LANGUAGE: a different angle and a different camera move every 1.5-3 seconds — slow push-in through a window, fast whip pan with motion blur, floor-level backlit wide, three tightening close-ups, locked-off front shot, low hero angle push-in. Transitions are whip pans / motion-blur moves, not slow cross-dissolves.
CHARACTERS (identical from start to end, use the reference images):
JIWON: Minho's mother, a warm Korean woman in her early thirties, soft oval face, large expressive dark-brown eyes, dark brown hair in a low loose ponytail with a few face-framing strands, open cream knit cardigan over a light-blue top, beige trousers and beige house socks, slim gentle build.
MINHO: a cute 4-to-5-year-old Korean boy with toddler proportions (large head, short limbs), chubby round face with rosy cheeks, big dark-brown eyes, thick messy black bowl-cut hair with one small cowlick tuft on top, mint-green crew-neck t-shirt with one yellow five-pointed star on the chest, navy-blue shorts and RED SOCKS on both feet, no shoes indoors.
BORI: a chubby Pembroke Welsh corgi, golden-tan fur with a white chest, belly and paws, big upright pointed ears, short legs, a fluffy round bottom, small black nose, dark deadpan eyes, plain red triangle bandana.
MOCHI, the neighbor's cat: a very fluffy chubby pure-white cat with a flat round face, half-lidded pale-green eyes, permanently unimpressed deadpan expression, small light-blue collar with a tiny silver bell.
CONTINUITY LOCKS: exactly one woman, exactly one boy, exactly one corgi, exactly one cat; nobody duplicates or splits. Bori stays the same small corgi size relative to Minho. Minho keeps RED SOCKS on both feet and one yellow star on his shirt. Jiwon's hair stays dark brown in a low ponytail. Mochi stays only inside the neighbor's window, small in frame. Boxes, the delivery box and the paper hat are plain with no text, labels or logos; wheels are plain glossy tomato-red paper plates. Nobody gets hit and nobody falls.
SET: the entrance hallway of Minho's family apartment — a plain pale-blue front door without numbers or text, a stone-tile entry step, a wooden shoe rack with tiny kid sneakers and adult shoes, wall hooks with a yellow raincoat and a canvas bag, a round mirror, light-oak floor, a white arched doorway at the far end opening to the sunlit living room. A long train of plain kraft cardboard boxes with red paper-plate wheels runs from the living room down the hallway and ends right at the front door step.
SHOT LIST:
[0-1.6s] Start exactly from the start image: very slow push-in through the living-room window across the gap; tiny MOCHI, inside the neighbor's window frame behind the glass, slowly blinks once, unimpressed. Mochi stays small and inside the neighbor's window.
[1.6-3.4s] Fast whip pan with motion blur to the entrance hallway: floor-level camera just behind the last box car of the train, a red paper-plate wheel big in the foreground, looking at the pale-blue front door, strong golden backlight. The door swings open; Jiwon steps in humming, holding one plain kraft delivery box in both hands. She looks down at the train starting right at her toes and freezes mid-step with one foot lifted, completely still for a beat. Nothing moves.
[3.4-6s] Three quick tightening close-ups on Jiwon: (1) her eyes go huge; (2) her mouth drops into a round 'O' and the delivery box slips from her hands, drops with a soft bounce and lands perfectly on the end of the train as its newest car; (3) her low ponytail springs straight up with a bouncy boing. Her hair stays dark brown.
[6-7.8s] Locked-off front shot at corgi eye level: Bori sits in his box car with his head and chest out; the red plate wheel beside him wobbles and spins to a stop; he stares straight into the lens, perfectly deadpan, and slowly blinks once.
[7.8-11s] Low hero angle then slow push-in: Minho hops out of the engine box and runs up the hallway holding a plain folded tomato-red paper conductor's hat in both hands like a treasure. Jiwon kneels and he places the hat on her head. Jiwon bursts out laughing and hugs him tight. Bori stays small, sitting in his box car in the background. Exactly one boy, one woman, one corgi. Hold the hug to the end, no new cut.
```

### 영상 C — 5s, 9:16, IMAGE_0 = C_start (0–3.9 사용)
```
Cinematic stylized 3D animated comedy short, premium feature-film quality, vertical 9:16, 5 seconds, no dialogue, no text, no subtitles. Soft rounded character design, big sparkling expressive eyes, glossy hair strands, warm subsurface skin. Dramatic low-key golden-hour lighting: strong warm backlight from the sunlit archway behind them, glowing rim light around both heads, volumetric light rays, floating dust motes sparkling, warm lens flare, deep amber shadows, filmic contrast, rich saturated warm colors with glossy TOMATO-RED as the one strong accent color. Snappy comedic timing, squash and stretch on the throw.
CHARACTERS (identical to the start image and the reference images):
MINHO: a cute 4-to-5-year-old Korean boy with toddler proportions (large head, short limbs), chubby round face with rosy cheeks, big dark-brown eyes, thick messy black bowl-cut hair with one small cowlick tuft on top, mint-green crew-neck t-shirt with one yellow five-pointed star on the chest, navy-blue shorts and RED SOCKS on both feet.
JIWON: Minho's mother, a warm Korean woman in her early thirties, soft oval face, large expressive dark-brown eyes, dark brown hair in a low loose ponytail with a few face-framing strands, open cream knit cardigan over a light-blue top.
CONTINUITY LOCKS: exactly two people, Jiwon and Minho, cheek to cheek; no one else appears, no dog, nobody duplicates. Her hair stays dark brown; the plain red folded paper hat stays on her head. No text anywhere.
SHOT: intimate two-shot close-up in the entrance hallway, very slow push-in on one axis, no cuts.
[0-2.2s] Jiwon hugs Minho, eyes closed, laughing softly, the red paper conductor's hat on her head and her ponytail playfully up. Minho looks straight into the lens, raises one eyebrow with a sly little smile; the yellow star on his mint shirt twinkles with a sparkle.
[2.2-3.3s] Minho flicks the glossy tomato-red paper plate straight at the camera like a frisbee — it spins toward the lens, growing huge, and covers the whole frame in glossy red, glowing in the backlight.
[3.3s-end] Hold on the red plate filling the frame.
```

## 자체 검수 (bible_ep1 / world_bible / quality_standard / genre_analysis 12-13·12-14 / insights 주간 계획 대조)
- [x] 길이 25.15초(25~27 범위; 더미 테스트 25.2초), 무대사, 화면 글자·자막 없음(모든 프롬프트 "No text").
- [x] 오리지널 캐릭터 3 + 모찌(별도 원경 컷, 옆집 창 안쪽, 화면 폭 10% 이하, 시작 이미지로 고정, '팅'). 아빠·할머니 없음. 새 요소 1개 = 현관 세트 첫 등장.
- [x] EP1~6과 소재 불겹침(상자 이어 붙이기 = 만들기 계열). 주간 계획 (3) 충족.
- [x] 첫 0.5초 훅: 렌즈로 날아오는 강한 단색 물체 1개(토마토 레드 종이접시) + 민호 얼굴(얼굴 안 가림 명시), 이미 일이 벌어지는 첫 프레임(던진 직후).
- [x] 같은 행동 한 단계씩 확대 4단(상자 1 → 2칸 → 줄줄이 → 거실~현관 수십 칸).
- [x] 앵글 변경 2~4초마다: A 5 / B 5 / C 1 = 11회, 비트 1.1~3.2초. 카메라 무브 샷마다 다름(바닥 정면+휩 다운 · 오빗 · 휩+측면 트래킹 · 크레인 업+탑다운 회전 · 바닥 슬로 푸시인 / 창 너머 슬로 푸시인 · 휩+역광 와이드 · 3연속 클로즈업 · 고정 · 로우 히어로 푸시인 / 투샷 슬로 푸시인).
- [x] 어른 반응 전 무음 1박자(B 3.0초 음악 '딱' 정지, make_sound.py에서 0.55초 완전 무음 — 더미 테스트 -180 dBFS 확인), 3단 리액션(눈 → O입+상자 떨어짐 → 쭈뼛), 따뜻한 엔딩(차장 모자 선물 → 포옹 → 슬쩍 표정 + 별 반짝).
- [x] 마지막 소리 = 첫 소리 루프(종이접시 '휘릭' 같은 샘플: 0.04초 / C 3.3초 정점), 그림 루프(빨간 접시 → 빨간 접시).
- [x] 엔딩 분리 클립(C, 시작 이미지 C_start 지정, 2인, 개 없음).
- [x] 따뜻한 골든 역광/림라이트, 깊은 그림자, 떠다니는 먼지(4-1 STYLE v2 문구, 샷별 광원 방향 명시: 거실 창 / 옆집 뒤 해 / 현관문 역광 / 거실 아치 역광).
- [x] 스쿼시&스트레치(접시 바퀴, 보리 착지, 민호 까치발, 상자 '통' 튕김, 포니테일).
- [x] 캐릭터 앵커 엄격: 바이블 영문 앵커 그대로, RED SOCKS both feet 별도 반복, 별 1개, 정수리 한 가닥, 반다나, 엄마 머리색 고정. 레퍼런스 경로 지정(전부 실제 존재 확인).
- [x] 연속성: B_start에 기차 바퀴 상자를 전경에 살짝 넣어 같은 거실 연결 / B SET에 A 마지막 상태(현관까지 이어진 기차) 글로 기술 / 엄마 손 택배 상자 → 기차 끝 칸 → C 배경 기차 / 차장 모자 B 7.8초 씌움 → C 내내 머리 위 / 민호 손 빨간 접시 C_start에 미리 들고 있음.
- [x] 복제 위험 대응: A 10.5 이후 '홀드, 새 컷 없음' + 사용 안 함, B 마지막 비트 7.8초 시작 후 컷 없음, 엔딩 2인 분리, 모찌는 실패 시 스틸 대체.
- [x] 브랜드명(Disney·Pixar 등) 없음, 실존 상표·글자 없음(상자 송장·테이프 글씨 금지 명시 — EP3 밀가루 봉지 글자 교훈).
- [x] 톤: 악의 없음(민호는 '기차 만들어 주려고'), 혼내기·화내기 없음, 동물 괴로움 없음(보리는 편히 앉음, 갇힘 없음), 위험 행동 없음(높은 곳·끈·얼굴 덮기 없음, 접시는 렌즈로만).
