# EP22 대본 — 엄마가 개어 둔 이불, 민호의 거실 캠핑장 (Mom's Folded Blankets — Minho's Living-Room Camp)
- 길이: 약 26초 (Shot A 9s + Shot B 9s + Shot C 8s), 9:16 세로, 무대사, 화면 속 글자·숫자·로고 없음
- 예정 게시: 2027-01-01 (금) 10:00 KST, 인스타그램 릴스 (원본 비율, AI 라벨 ON, 페이스북 공유 OFF) — 정민 님 확인 후 게시
- 핵심 출연진: 민호(3~4살, 덥수룩한 검은 머리 + 삐친 한 가닥, 민트 티셔츠에 노란 별 하나, 남색 반바지, 빨간 양말), 엄마 지원(짙은 갈색 단일 낮은 웨이브 포니테일 + 옆 앞머리, 크림 니트 가디건, 슬레이트 블루 상의, 어두운 바지), 보리(통통한 웰시코기, 빨간 반다나), 옆집 고양이 모찌(모찌: 소파 옆 빨래 바구니 속 담요 위에 자연스럽게 웅크림 + 은방울 '팅')
- 소품: a tall neat stack of freshly folded fluffy blankets and quilts in cream, sage green and soft peach, two small pillows
- 반영 규칙:
  1. 0~1.3초 즉각적 시각 훅: 엄마가 나가는 순간 소품 하나가 떨어지며 사건이 시작됨.
  2. 보리 직접 변신 코미디(좋아요율 최상위 패턴).
  3. 엄마 리액션 얼굴 일관성: Shot B는 '문 앞에 선 엄마' 중간 바스트업 시작 이미지로 시작, 극단적 얼굴 클로즈업 금지, 샷 안 전환은 디졸브 없는 하드컷.
  4. 낮은 아이 눈높이에서 엄마가 안아 올리는 시점 전환으로 따뜻한 해소.
  5. 2지선다 초간단 밸런스 고정 댓글.
  6. 루프 사운드: 폭신한 쿠션 하나가 바닥에 '폭' 떨어지는 소리 (처음과 끝 동일).

## 샷 구성
- **Shot A (0~9초)** — 시작 이미지 assets/A_start.jpg
  - [0.0-1.3s] Starting from the first frame: Jiwon walks out through the arched doorway; one small pillow slides off the blanket stack and lands on the rug with a soft fluffy 'poof'.
  - [1.3-4.0s] Snappy whip-pan: Minho pops up from behind the sofa with sparkling eyes, pulls the folded blankets down and drapes a big cream quilt over the sofa back and two chairs, building a cozy living-room blanket tent (squash and stretch, fast 1-2 second beats).
  - [4.0-6.8s] Escalation: the blanket tent stands in the middle of the living room with pillows inside; Minho rolls Bori up snugly in a soft sage-green quilt like a cozy blanket sleeping bag, only Bori's deadpan face, ears and red bandana poking out; Bori blinks once, completely deadpan.
  - [6.8-9.0s] Low kid-eye-level tracking shot from the tent entrance: Minho sits at the tent opening and raises both arms triumphantly; MOCHI the white cat is curled naturally curled naturally on a folded blanket inside a laundry basket beside the sofa, blinks slowly deadpan, tiny silver bell glinting.
- **Shot B (9~18초)** — 시작 이미지 assets/B_start.jpg (문 앞에 선 엄마, 중간 바스트업)
  - [0.0-2.0s] 첫 프레임 그대로: 문 앞에 선 엄마가 거실 쪽을 보다가 난장판을 발견하고 눈이 커짐.
  - [2.0-3.0s] 한 박자 정지(FREEZE BEAT): 엄마가 문 앞에서 완전히 얼음.
  - [3.0-5.8s] 중간 바스트업 유지한 채 살짝 푸시인(얼굴만 꽉 차는 클로즈업 금지): 어이없는 표정, a corner of the blanket tent sags and a soft peach quilt slides down beside her shoulder.
  - [5.8-9.0s] 깔끔한 하드컷: 민호가 holding out a small fluffy pillow in both hands with a huge innocent beaming smile; Bori, rolled up like a cozy blanket sleeping bag, sits deadpan beside him at the tent entrance.
- **Shot C (18~26초)** — 시작 이미지 assets/C_start.jpg
  - [0.0-2.2s] Starting from the first frame: Jiwon hugs the little pillow to her chest, bursts into a warm laugh, and opens her arms.
  - [2.2-5.6s] Camera rises smoothly from kid-eye-level as Jiwon hugs Minho close in front of the blanket tent, golden sunlight rim-lighting their hair and floating dust motes; Bori wriggles happily out of his blanket roll and wags his tail, and Mochi watches deadpan curled naturally on a folded blanket inside a laundry basket beside the sofa.
  - [5.6-8.0s] Smooth tilt down to the rug at the tent entrance: one small pillow tips over and lands with a soft fluffy 'poof', looping seamlessly back to the opening frame.

## 생성 순서
1. A_start.jpg: prompts/A_start.txt + 기준 레퍼런스
2. shots/A.mp4: assets/A_start.jpg + prompts/A.txt + 기준 레퍼런스
3. B_start.jpg: prompts/B_start.txt + 문 앞 엄마 레퍼런스 + Shot A 마지막 프레임
4. shots/B.mp4: assets/B_start.jpg + prompts/B.txt + 기준 레퍼런스
5. C_start.jpg: prompts/C_start.txt + 기준 레퍼런스 + Shot B 마지막 프레임
6. shots/C.mp4: assets/C_start.jpg + prompts/C.txt + 기준 레퍼런스
7. bash assets/assemble.sh 로 ep22_final.mp4 + contact_sheet.jpg 생성
8. 콘택트 시트에서 도입·중반·결말의 민호·엄마 얼굴/머리 교차 비교 (얼굴 일관성 검수 규칙)
