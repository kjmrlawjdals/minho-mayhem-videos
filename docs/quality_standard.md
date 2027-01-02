# 민호네 난리법석 — 비주얼 퀄리티 기준 (v1, 2026-12-09)

> 계기: 정민 님이 공유한 레퍼런스 @rar2028 "디즈니풍 공주 영화 오프닝" (https://x.com/rar2028/status/2130577717804548110, "이것도 참고 이정도 되게해").
> 레퍼런스 파일: refs/rar2028_princess.mp4 (1280×704, 15초, 24fps) · 작가 프롬프트 원문: refs/rar2028_prompt.txt
> 프레임: refs/frames/ (sec_XX = 1초 간격, o_XX = 시간순 조밀 시트 ref_dense.jpg, q_XX = EP1 시간순 시트 ep01_dense.jpg)

## 1. 레퍼런스가 고급스러워 보이는 이유

**① 빛: 방향이 있는 따뜻한 역광 + 깊은 그림자 + 공기 속 입자**
- 거의 모든 샷에서 한쪽(뒤/옆)에서 황금빛 햇살이 들어와요. 머리카락 가장자리에 림라이트, 바닥에 긴 빛줄기, 공중에 떠다니는 먼지·반짝임이 보여요.
- 그림자가 깊어서 인물이 배경에서 떠 보여요(명암 폭이 큼). 색 채도가 높고 웜톤(구리·호박·에메랄드) 위주.
- 측정값(샘플 프레임): 평균 밝기 0.24~0.30, 채도 0.53~0.76. 창문·문 너머는 살짝 날아가는 하이라이트 + 따뜻한 렌즈 플레어.

**② 카메라: 매 샷 다른 앵글 + 끊임없이 움직이는 카메라**
- 오프닝: 해돋이 성 전경을 내려다보는 스윕 크레인 → 높은 창문을 통과해 침실로 들어가는 연속 이동.
- 복도 질주는 뒤에서 따라가는 트래킹, 하녀·집사 통과는 로우 앵글, 계단 난간 미끄러짐은 카메라가 함께 나선형으로 내려옴.
- 엔딩: 성문이 열리며 왕국이 드러나고, 카메라가 뒤로 빠지며 성 위로 솟아오르는 크레인 → 처음의 성 전경과 수미상관.
- 전경(기둥, 문틀, 냄비)으로 프레임을 감싸 깊이감을 만들어요. 랙 포커스·얕은 심도.

**③ 움직임: 과장된 애니메이션 문법**
- 빠른 동작에 강한 모션 블러, 스미어 프레임, 스쿼시 앤 스트레치. 머리카락·이불·망토가 크게 휘날리는 2차 동작.
- 표정 과장이 큼: 입이 크게 벌어진 한입, 눈이 번쩍 뜨임.
- 모든 움직임이 음악 비트에 맞춰 통통 튕김(뮤지컬 오프닝 리듬).

**④ 샷 리듬: 15초에 약 9~10개의 비트**
- 작가 샷 리스트 9개(1~2초 단위). 실제 영상은 휩팬·모션 블러로 이어져 하드컷이 거의 없어요(장면 감지 0.2 기준 하드컷 1회, 12.1초). 컷이 안 보이는 연속 이동이 영화처럼 보이게 해요.
- 배경이 계속 바뀌어요: 성 전경 → 침실 → 복도 → 주방 → 복도 → 나선형 계단 → 드레싱룸 → 대청 → 성문 → 성 전경.

**⑤ 연속성**
- 공주는 처음부터 끝까지 같은 얼굴·머리. 의상 변화(나이트가운→드레스)는 이야기상 한 번뿐이고, 그 뒤로는 고정.

**⑥ 프롬프트 구조 (작가 댓글)**
1) 한 줄 콘셉트(길이·장르) + 스타일 태그 묶음 2) 과장 키워드(스쿼시·스미어·스피드 라인·코미디 타이밍·비트) 3) "촬영:" 카메라 언어 목록 + 컷 리듬 + 텍스트 없음 4) "주인공 (끝까지 동일):" 고정 디자인 5) 조연 6) 배경 목록 7) "[0–1.5초] …" 시간 블록 샷 리스트(각 블록에 카메라 + 동작 + 표정).
→ 핵심은 **"카메라 언어를 따로 모아 선언"**하고 **"샷마다 카메라+동작을 한 줄로 같이 적는 것"**, 그리고 **"빛·공기 입자·머리카락 광택 같은 렌더 디테일을 스타일 블록에 넣는 것"**이에요.

## 2. EP1(뽁뽁이 박물관)과의 차이

| 항목 | 레퍼런스 | EP1 | 격차 |
|---|---|---|---|
| 조명 | 방향성 있는 황금 역광, 림라이트, 깊은 그림자, 먼지 입자, 플레어 | 밝고 고른 확산광, 그림자 얕음, 입자 없음 | **큼** — EP1 평균 밝기 0.51~0.63, 채도 0.40~0.49 (레퍼런스 0.24~0.30 / 0.53~0.76) |
| 색 | 구리·호박·에메랄드 등 진한 색 대비 | 베이지·오트밀 위주의 저채도 파스텔 | 큼 — 세트 자체가 베이지라 밋밋함 |
| 카메라 | 크레인, 트래킹, 로우 히어로, 나선형, 휩팬, 문 통과 | 대부분 눈높이 고정 와이드(Cam A), 느린 돌리 약간 | **큼** |
| 구도 | 전경 프레임(기둥·문틀), 원근 깊은 복도, 크기 대비 | 방 정면 와이드, 깊이 레이어 적음 | 중간 |
| 움직임 | 스미어·모션 블러·머리카락 휘날림·과장 표정 | 부드럽고 차분한 동작, 표정은 좋음 | 중간 |
| 샷 수/길이 | 15초에 9비트 (≈1.5초/비트) | 27초에 6~7샷 (≈4초/샷), 5샷은 편집에서 1.2~1.3배속 | 중간 — 우리 개그는 '보는 시간'이 필요해 무조건 빠르게 할 필요는 없음 |
| 캐릭터 디테일 | 머리카락 가닥 광택, 피부 SSS | 민호 얼굴·표정·의상은 좋은 편, 머리카락은 덩어리감 | 작음 |
| 연속성 | 안정적 | 샷4 망토가 민호에게, 샷5A 민호 사라짐, 여분의 화분 (notes.md) | 중간 — 레퍼런스와 별개로 고쳐야 할 부분 |

참고: 파일럿 레퍼런스(ep01/refs/minho_a~c.jpg, jiwon_a.jpg)는 창가 역광·밀가루 입자·따뜻한 그림자가 있어서 EP1보다 레퍼런스에 가까워요. 즉 **캐릭터 자체는 이미 수준이 되고, 문제는 샷 조명·카메라 연출**이에요.

세로 9:16 차이: 레퍼런스는 가로 16:9라 좌우로 넓은 풍경·트래킹이 잘 살아요. 우리는 세로라서 **위아래 크레인, 로우 앵글, 전경-중경-후경 세로 깊이, 문/아치로 감싸는 프레임**이 더 효과적이에요.

## 3. 앞으로의 기준 (EP2부터)

1. **빛**: 매 샷 "햇빛이 어느 쪽에서 들어오는지" 한 문장으로 지정. 역광/사이드라이트 + 머리카락·어깨 림라이트 + 공중 먼지 입자 + 따뜻한 플레어. 그림자 쪽은 어둡게 두되 얼굴은 읽히게.
2. **색**: 세트는 유지하되 소품·사고 소재로 진한 포인트 색 1~2개(예: 빨간 리본, 뽁뽁이 투명 반짝임, 민트 티셔츠)를 살리고, 전체적으로 웜톤 골든아워 그레이딩.
3. **카메라**: 한 샷에 카메라 무브 하나 + 앵글 하나를 반드시 지정. 에피소드 안에서 앵글이 겹치지 않게: 로우 히어로 / 바닥 높이 / 위에서 내려다보기 / 문·아치 프레임 / 트래킹 / 크레인.
4. **오프닝·엔딩 수미상관**: 첫 샷과 끝 샷에 같은 카메라 무브(또는 같은 구도)로 루프를 강화. (EP1의 첫/끝 '뽁' 소리 루프와 같은 원리)
5. **움직임**: 빠른 동작 샷에는 "모션 블러, 스미어, 머리카락·옷 휘날림, 스쿼시 앤 스트레치", 리액션 샷에는 "과장된 표정, 한 박자 멈춤". 비트(115 BPM 기준 약 0.52초)에 맞춰 동작 타이밍을 적기.
6. **리듬**: 훅(0~3초)은 카메라가 움직이는 강한 이미지로. 난리 구간은 2~3초 단위 비트. 단, 와이드 결과·엔딩 버튼은 2~3초 머물게(개그 이해 시간).
7. **연속성**: 이전 샷 마지막 프레임을 다음 샷 시작 프레임의 레퍼런스로 사용(EP1 방식 유지). 소품 위치·망토 주인을 샷 시작 상태에 명시.

## 4. 재사용 샷 프롬프트 템플릿 (레퍼런스 구조 적용)

> 사용법: 아래 [ ] 부분만 채워요. 영어 프롬프트로 생성기에 넣어요(생성기가 영어 카메라 용어를 더 잘 따름). 한국어 설명은 // 뒤.

### 4-1. 에피소드 공통 블록 (모든 샷 맨 앞에 붙임)
```
[EP CONCEPT] [길이]s vertical 9:16 cinematic 3D animated family-comedy short, original characters only, no dialogue, no text.
STYLE: premium feature-film-quality stylized 3D animation, soft rounded character design, big sparkling expressive eyes, glossy detailed hair strands, warm subsurface-scattering skin, rich material detail (wood grain, knit fabric, glossy plastic), cinematic golden-hour sunlight streaming from [창/방향], warm rim light on hair and shoulders, visible floating dust motes and sparkles in the light beams, deep soft shadows with readable faces, warm lens flare, shallow depth of field, subtle filmic contrast, saturated warm palette with [포인트 색 1~2개].
ANIMATION ENERGY: exaggerated squash and stretch, smears and motion blur on fast moves, playful comedy timing, secondary motion in hair, cloth and props, every move bounces on the music beat ([BPM] BPM).
CAMERA LANGUAGE: sweeping vertical crane, swooping dolly, tracking shot, low hero angle, high bird's-eye angle, whip pan, rack focus, foreground framing through doorways/arches. Every shot uses a different angle and one clear camera move.
CONSISTENCY: keep characters, outfits and the apartment exactly as in the reference sheets. No text, letters, numbers, logos, brands, subtitles or watermark. Nothing scary or dangerous; nobody gets hurt.
```

### 4-2. 캐릭터 고정 앵커 (등장하는 인물만)
```
MINHO (same throughout): a cute 4-to-5-year-old Korean boy, toddler proportions (large head, short limbs), chubby round face, rosy cheeks, big dark-brown eyes, thick messy black hair with one small cowlick tuft on top, mint-green crew-neck t-shirt with ONE yellow five-pointed star on the chest, navy-blue shorts, red socks, no shoes indoors.
JIWON / MOM (same throughout): warm Korean woman in her early thirties, soft oval face, large expressive dark-brown eyes, dark-brown hair in a low loose ponytail with face-framing strands, open cream knit cardigan over a light-blue top, beige trousers, beige house socks.
SEUNGWOO / DAD (same throughout): tall Korean man in his mid-thirties, slightly soft belly, round black-rimmed glasses, short neat black hair, terracotta-orange quarter-zip knit sweater, dark-gray jeans, brown house slippers.
BORI / CORGI (same throughout): chubby Pembroke Welsh corgi, golden-tan fur, white chest, belly and paws, big upright ears, short legs, plain red triangle bandana.
GRANDMA YOUNGSOOK (same throughout): petite Korean woman in her late sixties, short silver-gray tightly permed hair, small round gold-rimmed glasses, lavender knit vest, big patchwork canvas tote bag.
```
// 바이블 3장의 영문 블록과 동일. 레퍼런스 이미지: ep01/refs/minho_a~c.jpg, jiwon_a~b.jpg, ep01/assets/bori_sheet.jpg

### 4-3. 세트 블록
바이블 4장의 세트 영문 블록을 그대로 쓰되, 끝에 빛 방향 한 문장을 추가:
```
LIGHTING FOR THIS SET: late-afternoon golden sun enters from the tall left window, long warm light shafts across the oak floor, floating dust motes in the beams, soft warm bounce on faces, slightly darker cozy corners.
```

### 4-4. 샷별 시작 프레임 (이미지) 템플릿
```
[공통 블록] + [캐릭터 앵커] + [세트 블록]
STATE AT START OF SHOT: [이전 샷 끝 상태 — 소품 위치, 사고 소재 양, 누가 무엇을 입고/들고 있는지]
FRAMING: [샷 크기: extreme close-up / medium / wide] · [앵글: low hero angle from floor level / high angle / eye level] · [전경 요소: 문틀/아치/가구 모서리로 프레임 감싸기] · 9:16 vertical, subject in the vertical center-third, keep headroom and bottom area clear for platform UI.
LIGHT: [광원 방향] backlight/side light, rim light on hair, dust motes, warm flare.
MOMENT: [동작 직전의 정지 순간 + 표정]
```

### 4-5. 샷별 영상 (모션) 템플릿 — 레퍼런스의 시간 블록 방식
```
[0.0–X.Xs] CAMERA: [무브 하나: slow crane up / push-in / tracking alongside / whip pan to ...]. ACTION: [민호의 동작 하나, 과장되게]. SECONDARY: [머리카락·옷·소품 휘날림, 먼지 입자 반짝임]. EXPRESSION: [표정 변화].
[X.X–Y.Ys] CAMERA: [...]. ACTION: [...]. BEAT: [효과음이 들어갈 순간].
END FRAME: [다음 샷 시작과 이어질 상태].
Keep everyone and the room exactly consistent with the start frame. One main action per time block. No new objects appearing. 9:16 vertical. Silent (sound added in post).
```

### 4-6. 27초 에피소드 카메라 플랜 예시 (바이블 6장 구조에 카메라 입히기)
| 비트 | 시간 | 카메라 (세로에 맞춤) | 빛 |
|---|---|---|---|
| 훅 | 0–3초 | 바닥 높이 익스트림 클로즈업 → 위로 크레인하며 민호 얼굴로 | 역광 + 입자 + 플레어 |
| 난리 1 | 3–7초 | 민호를 따라가는 낮은 측면 트래킹 | 사이드라이트, 바닥 빛줄기 |
| 난리 2 | 7–11초 | 위에서 내려다보는 버즈아이 또는 아치 문틀로 감싼 구도 | 위에서 들어오는 빛 |
| 결과 와이드 | 11–16초 | 천천히 뒤로 빠지는 돌리/크레인으로 난리 전체 공개 | 골든 역광으로 소재가 반짝 |
| 어른 등장 | 16–22초 | 어른 쪽 로우 앵글 → 리액션 때 빠른 푸시인 | 문 쪽 역광 |
| 버튼 | 22–27초 | 민호 얼굴로 느린 푸시인, 마지막은 첫 샷과 같은 구도로 | 별 반짝 = 작은 빛 효과 |

## 5. 비용 규칙과 첫 시도 성공 원칙
- 영상 1편 ≈ 주간 사용량의 3%, 샷당 리롤 최대 1회. 그래서 템플릿은 **한 번에 맞는 것**을 목표로 해요.
  1. 한 시간 블록에 **동작 하나 + 카메라 무브 하나**. 복잡한 샷은 EP1 5샷처럼 A/B로 나누기.
  2. 시작 프레임(이미지)을 먼저 확정 → 조명·구도·캐릭터를 이미지 단계에서 고치고, 영상은 그 이미지를 움직이기만.
  3. 캐릭터 시트 + 세트 클린 플레이트 + 이전 샷 마지막 프레임을 레퍼런스로 항상 첨부.
  4. 의상 변화·마법 변신처럼 실패하기 쉬운 요소는 넣지 않기(레퍼런스의 드레스 변신은 우리 시리즈에 불필요).
  5. 생성 전 체크: 노란 별 1개, 빨간 양말, 정수리 한 가닥, 보리 반다나, 글자·로고 없음, 빛 방향 명시, 세로 9:16.

## 6. 지키는 규칙
- 오리지널 캐릭터만. 디즈니·픽사·기존 작품의 캐릭터·디자인·성을 베끼지 않음. 프롬프트에 브랜드명("Disney", "Pixar")은 넣지 않고 "premium feature-film-quality stylized 3D animation"처럼 묘사로 대체(작가 프롬프트에는 "디즈니 퀄리티"가 있지만 우리 바이블 5장 규칙에 맞춰 뺌).
- 대사·자막·화면 글자 없음. 세로 9:16. 24~28초.
- 위험한 행동 금지, 아이·동물 얼굴을 비닐·천이 덮지 않음.
- 유튜브는 항상 '아동용 아님' + AI 공개 '예'. 레퍼런스 같은 동화풍 오프닝 연출을 가져오더라도 공주·동화 성 같은 '유아용'으로 읽히는 소재는 쓰지 않고, 가족 시트콤 톤(어른 리액션 개그)을 유지.

## 7. 테스트 스틸 (이미지 2장, 영상 생성 없음)
레퍼런스 이미지: ep01/refs/minho_a.jpg, minho_c.jpg · 세로 9:16 · 상황: 민호가 뽁뽁이 롤을 밟으려 하이니 행진

| 파일 | 프롬프트 | 밝기 | 채도 | 결과 |
|---|---|---|---|---|
| refs/test_minho_quality_v1.jpg | 4-1 공통 블록 그대로 | 0.52 | 0.44 | 먼지 입자·창가 빛은 생겼지만 여전히 밝고 파스텔. **빨간 양말이 빠짐(맨발)**, 뽁뽁이가 흰색 부직포처럼 보임. |
| refs/test_minho_quality_v2.jpg | 조명 강화: "dramatic low-key golden-hour lighting, strong warm backlight from a large window directly behind the boy, glowing rim light, volumetric light rays, deep amber shadows, rich saturated warm colors" + "RED SOCKS on both feet" 두 번 명시 | 0.49 | 0.57 | 역광 림라이트·빛줄기·입자·긴 그림자·따뜻한 색감이 확실히 살아남. 빨간 양말 양쪽 OK, 별 1개 OK. 로우 앵글은 약하게만 반영. 뽁뽁이는 여전히 불투명한 흰색. |

비교 기준: 레퍼런스 공주 영상 샘플 프레임 밝기 0.25 / 채도 0.76, EP1 샘플 프레임 밝기 0.63 / 채도 0.40.

## 8. 테스트에서 얻은 교훈 (템플릿에 반영)
1. 조명 문구는 약하게 쓰면 기본 밝은 룩으로 돌아가요. **"dramatic low-key", "strong backlight directly behind", "volumetric light rays", "deep amber shadows"**처럼 강하게 써야 레퍼런스 쪽 빛이 나와요. → 4-1 STYLE의 조명 문장을 아래처럼 교체.
2. **고정 포인트(빨간 양말)는 캐릭터 앵커와 별도로 한 번 더** "both feet"까지 적어야 지켜져요. 시작 프레임 검수 때 양말부터 확인.
3. 뽁뽁이 같은 소재는 "clear transparent bubble wrap with visible air bubbles, glossy reflections"처럼 재질을 구체적으로. (두 테스트 모두 흰색 롤로 나옴)
4. 세로 화면에서 '로우 히어로 앵글'은 "camera on the floor, looking up, ceiling visible at top"처럼 카메라 위치를 물리적으로 적기.
5. 거실 세트가 베이지라 레퍼런스만큼 어두워지지는 않아요. 목표: 밝기 0.45~0.55, 채도 0.55 이상, 역광 림라이트 + 입자 보임.

### 4-1 STYLE 조명 문장 교체안 (v2 성공 문구)
```
STYLE: premium feature-film-quality stylized 3D animation, soft rounded character design, big sparkling expressive eyes, glossy detailed hair strands, warm subsurface-scattering skin, rich material detail. Dramatic low-key golden-hour lighting: strong warm backlight from [광원] directly behind the subject creating a glowing rim light around hair and shoulders, visible volumetric light rays and floating dust motes sparkling in the beams, warm lens flare, deep amber shadows in the corners, filmic contrast, rich saturated warm colors (amber, honey oak, [포인트 색]).
```

## 2026-12-10 update (after 정민: "어제 보내준 엑스 영상처럼 되지는 않나보네??")
EP2 vs reference: character render and light are close; the gap is motion and editing. EP2 = 7 stitched 4s image-to-video clips, camera mostly static per clip, bright/flat tone.
From EP3: try generating one long continuous clip (text-to-video, as long as the tool allows, ~10-15s) with the whole multi-beat timed prompt inside it, with whip-pan / motion-blur transitions written into the prompt like refs/rar2028_prompt.txt, darker high-contrast cinematic lighting, and big moves through space. Combine 2 such long clips to reach ~27s if needed. Compare the result against the stitched method on a frame sheet and post whichever is better; log the result in insights.md.


## 2026-12-13 추가 규칙 (주간 리뷰)
- 오프닝 샷은 'flying solid-color object toward the lens + Minho's face in frame' 를 기본 템플릿으로.
- 12초 클립의 마지막 컷 전환 이후는 복제 고위험 → 10.5초 이전에 끊거나 3블록(엔딩 분리 클립) 구성.
- 모찌는 별도 원경 컷(화면 10% 이하, 길 건너 창 속)으로 시작 이미지에서 고정.


## 2026-12-20 (일) 주간 분석 반영 — 캡션·고정 댓글·편성 규칙
- **캡션**: 한/영 3줄 이내 간결 구성 + 해시태그 5개 이하(공감 1줄 + 민호 1인칭 1줄 + 영어 1줄).
- **고정 댓글**: 외부 응답 0이던 '모찌 몇 초?' 숫자 퀴즈 대신, 누구나 1초 만에 답할 수 있는 한/영 보편 공감 질문으로 전환(모찌는 장면 속 자연스러운 은방울 '팅' 이스터에그로 유지).
- **길이**: 25초 내외 스토리 편과 10~13초 초단편 개그 루프 편을 번갈아 제작해 완시청률·공유율 극대화.

## 2026-12-26 추가 규칙 (정민 님 피드백: 캐릭터 얼굴 일관성 필수 검수)
- 정민 님 지적: "영상이 민호랑 엄마랑 얼굴이 계속 바뀌내 이번에 계시한건 앞으로는 거런것도 체크해" (EP16·EP17의 Shot A/B/C 구간 간 엄마·민호 얼굴/머리/그림체 변동 확인).
- 제작 시: 모든 컷(Shot A, B, C)의 시작 이미지 및 영상 생성 시 기준 캐릭터 레퍼런스 이미지를 반드시 유지해 컷 간 얼굴·머리 모양·그림체가 바뀌지 않게 고정한다.
- 검수 시: 완성 영상의 콘택트 시트에서 도입(0~7초)·중반(10~19초)·결말(20~25초)의 민호와 엄마 얼굴을 반드시 나란히 교차 비교한다. 얼굴이나 머리 모양이 다른 사람처럼 바뀐 컷은 통과시키지 않고 수정·재생성한다.


## 5. 얼굴·머리 일관성 보호 규칙 (2026-12-27 주간 분석 업데이트)
- **극단적 매크로 얼굴 클로즈업 금지**: EP17·EP18 콘택트 시트 검수 결과, 엄마 지원의 놀라는 장면을 얼굴만 꽉 차는 극단적 클로즈업으로 연출할 때 영상 생성 모델이 눈 비율·앞머리·머리 묶음(단일 로우 포니테일→양갈래/생머리)을 변형하는 현상이 반복됨.
- **해결 규칙**: 어른 반응 샷은 반드시 **중간 바스트업(가슴~어깨, 크림 니트 가디건, 단일 웨이브 로우 포니테일, 문틀/거실 배경이 함께 보이는 구도)**으로 연출하고, 모든 컷(A/B/C) 시작 이미지·영상 생성에 기준 레퍼런스(`ep17/assets/A_start.jpg`, `C_start.jpg`)를 고정 첨부함.
- **전환 규칙**: 샷 내 컷 전환 시 디졸브(겹침 잔상) 금지 — 깔끔한 하드컷만 허용.


---

## 9. 오프닝 훅 질문 자막 + 엔딩 클로즈업 줌 규칙 (2027-01-02 추가, 필수)
EP24부터 모든 민호네 릴스는 기본 조립(`assemble.sh`) 완료 후, 반드시 **오프닝 훅 질문 자막 + 엔딩 클로즈업 줌** 후처리(`ops/hook_edit/add_hook.py`)를 거쳐 최종본(`epNN_final.mp4`)을 완성한다. (AI 영상 생성 단계에서는 여전히 화면 속 글자/로고 금지 — 자막은 후처리 편집으로만 넣는다.)

1. **오프닝 훅 질문 자막 (0.00초 ~ 약 2.05초)**
   - 형식: 편마다 다른 짧은 한국어 질문형 문구 (1~2줄, 한 줄 최대 ~14자, **이모지 금지**).
   - 스타일: 굵은 한글 고딕(`GothicA1-Black.ttf`), 흰 글씨 + 두꺼운 검은 외곽선 및 은은한 그림자.
   - 위치: 릴스 UI(상단 상태바·하단 캡션·우측 버튼)와 캐릭터 얼굴을 피한 상단 중앙 안전영역(`y ≈ 20~21%`, 가로 중앙).
   - 타이밍: `0.00초`부터 바로 선명하게 표시(프레임 0 썸네일에도 훅이 보이도록), `1.75초 → 2.05초`에 부드럽게 페이드아웃.
2. **엔딩 클로즈업 줌 (마지막 2.0~2.8초)**
   - 결말 컷의 가장 웃기거나 귀여운 포인트(보리 변신, 민호 표정, 엄마 리액션, 모찌 등)를 중심으로 `1.0x → 1.18~1.45x` 부드러운 코사인 이징 펀치인 줌.
   - ffmpeg `scale=trunc(iw*Z/2)*2:trunc(ih*Z/2)*2:eval=frame:flags=lanczos,crop=1080:1920:...` 방식으로 지터·검은 테두리·얼굴 잘림 없이 렌더링.
3. **보존 및 검수**
   - 원본 오디오는 `-c:a copy` 로 무손실 유지, 길이 `≥22초`(원본 대비 `±0.2초` 이내).
   - 후처리 전 원본은 `epNN_final_v1_nohook.mp4` 로 백업.
   - 6프레임 QA 스트립(`t=0.5s, 1.5s, 2.2s, end-2.8s, end-1.4s, end-0.15s`)과 1fps `contact_sheet.jpg` 를 생성해 텍스트 가독성·얼굴 겹침 여부·페이드아웃·줌 프레이밍을 눈으로 확인한 뒤 예약한다.
