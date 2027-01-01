# EP23 대본 — 엄마의 케이크 토핑, 민호의 생크림 미용실 (Mom's Cake Topping — Minho's Whipped-Cream Salon)
- 길이: 약 26초 (Shot A 9s + Shot B 9s + Shot C 8s), 9:16 세로, 무대사, 화면 속 글자·숫자·로고 없음
- 예정 게시: 2027-01-02 (토) 10:00 KST, 인스타그램 릴스 (원본 비율, AI 라벨 ON, 페이스북 공유 OFF) — 정민 님 확인 후 게시
- 핵심 출연진: 민호(3~4살, 덥수룩한 검은 머리 + 삐친 한 가닥, 민트 티셔츠에 노란 별 하나, 남색 반바지, 빨간 양말), 엄마 지원(짙은 갈색 단일 낮은 웨이브 포니테일 + 옆 앞머리, 크림 니트 가디건, 슬레이트 블루 상의, 어두운 바지), 보리(통통한 웰시코기, 빨간 반다나), 옆집 고양이 모찌(모찌: 오른쪽 낮은 나무 선반 위, 딸기 바구니 옆에 자연스럽게 앉음 + 은방울 '팅')
- 소품: a big glass bowl of fluffy white whipped cream, a small bowl of fresh red strawberries, a piping bag, a plain round sponge cake with no writing
- 반영 규칙:
  1. 0~1.3초 즉각적 시각 훅: 엄마가 나가는 순간 소품 하나가 떨어지며 사건이 시작됨.
  2. 보리 직접 변신 코미디(좋아요율 최상위 패턴).
  3. 엄마 리액션 얼굴 일관성: Shot B는 '문 앞에 선 엄마' 중간 바스트업 시작 이미지로 시작, 극단적 얼굴 클로즈업 금지, 샷 안 전환은 디졸브 없는 하드컷.
  4. 낮은 아이 눈높이에서 엄마가 안아 올리는 시점 전환으로 따뜻한 해소.
  5. 2지선다 초간단 밸런스 고정 댓글.
  6. 루프 사운드: 딸기 하나가 테이블에서 '톡' 굴러떨어지는 소리 (처음과 끝 동일).

## 샷 구성
- **Shot A (0~9초)** — 시작 이미지 assets/A_start.jpg
  - [0.0-1.3s] Starting from the first frame: Jiwon walks out through the arched doorway; one red strawberry rolls off the table edge and lands on the floor with a soft 'tok'.
  - [1.3-4.0s] Snappy whip-pan: Minho pops up from behind the sofa with sparkling eyes, grabs the piping bag and squeezes whipped cream in swirls all over the coffee table, the cake and the rug edge (squash and stretch, fast 1-2 second beats).
  - [4.0-6.8s] Escalation: the coffee table is covered in fluffy white whipped-cream swirls and scattered strawberries; Minho scoops a big fluffy cloud of whipped cream onto the top of Bori's head like a puffy cream crown, turning the chubby corgi into a salon customer; Bori sits completely deadpan and blinks once, his face and red bandana clean.
  - [6.8-9.0s] Low kid-eye-level tracking shot: Minho, a dab of cream on his nose, raises both arms triumphantly; MOCHI the white cat sits naturally on the low wooden shelf at the right, sitting naturally beside a small basket of strawberries, blinks slowly deadpan, tiny silver bell glinting.
- **Shot B (9~18초)** — 시작 이미지 assets/B_start.jpg (문 앞에 선 엄마, 중간 바스트업)
  - [0.0-2.0s] 첫 프레임 그대로: 문 앞에 선 엄마가 거실 쪽을 보다가 난장판을 발견하고 눈이 커짐.
  - [2.0-3.0s] 한 박자 정지(FREEZE BEAT): 엄마가 문 앞에서 완전히 얼음.
  - [3.0-5.8s] 중간 바스트업 유지한 채 살짝 푸시인(얼굴만 꽉 차는 클로즈업 금지): 어이없는 표정, a small dollop of whipped cream drops from above and lands gently on the tip of her nose.
  - [5.8-9.0s] 깔끔한 하드컷: 민호가 holding out one shiny red strawberry in both hands with a huge innocent beaming smile; Bori, with the fluffy whipped-cream cloud crown on his head, sits deadpan beside him.
- **Shot C (18~26초)** — 시작 이미지 assets/C_start.jpg
  - [0.0-2.2s] Starting from the first frame: Jiwon takes the strawberry, bursts into a warm laugh, and opens her arms.
  - [2.2-5.6s] Camera rises smoothly from kid-eye-level as Jiwon hugs Minho close and lifts him into a joyful warm hug, golden sunlight rim-lighting their hair and floating dust motes; Bori licks a bit of cream from his nose happily and Mochi watches deadpan on the low wooden shelf at the right, sitting naturally beside a small basket of strawberries.
  - [5.6-8.0s] Smooth tilt down to the wooden floor beside the coffee table: one red strawberry rolls softly and settles with a gentle 'tok', looping seamlessly back to the opening frame.

## 생성 순서
1. A_start.jpg: prompts/A_start.txt + 기준 레퍼런스
2. shots/A.mp4: assets/A_start.jpg + prompts/A.txt + 기준 레퍼런스
3. B_start.jpg: prompts/B_start.txt + 문 앞 엄마 레퍼런스 + Shot A 마지막 프레임
4. shots/B.mp4: assets/B_start.jpg + prompts/B.txt + 기준 레퍼런스
5. C_start.jpg: prompts/C_start.txt + 기준 레퍼런스 + Shot B 마지막 프레임
6. shots/C.mp4: assets/C_start.jpg + prompts/C.txt + 기준 레퍼런스
7. bash assets/assemble.sh 로 ep23_final.mp4 + contact_sheet.jpg 생성
8. 콘택트 시트에서 도입·중반·결말의 민호·엄마 얼굴/머리 교차 비교 (얼굴 일관성 검수 규칙)
