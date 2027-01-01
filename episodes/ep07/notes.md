# EP7 박스 기차 출발합니다 (The Cardboard Box Train): 제작 노트 (2026-12-14 월 저녁, KST)

## 현재 상태: 조립·패키징 완료 (2026-12-14 월 19:45 KST) — YT 업로드·IG 게시 대기
- 최종본: ep07/ep07_final.mp4 — 1080x1920, 30fps, 24.87s, H.264 + AAC 48kHz, -13.8 LUFS integrated, TP -3.8 dBFS, LRA 2.9 LU. ops/next_reel/에 복사 완료(ready.json posted:false, publish_date 2026-12-15).
- 소스: 생성은 정민 님 쪽에서 진행(A_start/B_start/C_start 양호, A 12.04s / B 11.04s / C 5.04s, 480x848 24fps). 실행기 추가 생성 0.
- 실행 명령(재현용):
  `A_END=10.40 XF=10.15 B_OUT=9.65 C_OUT=5.04 CUE_LOOP0=0.0 CUE_WHEEL1=0.7 CUE_IDEA=3.55 CUE_DRAG1=5.3 CUE_CRANE=5.45 CUE_MOCHI=0.25 CUE_WHIP2=1.4 CUE_DOOR=2.3 CUE_STOP=4.45 CUE_DROP=5.6 CUE_PONY=5.8 CUE_BORI=6.8 CUE_WHIP3=8.1 CUE_HAT=9.5 CUE_HUG=9.65 CUE_SPARK=1.0 CUE_LOOP1=3.9 bash assets/assemble.sh`
- 컷 지점(최종 타임라인): A 0–10.40 → 10.15–10.40 hblur 휩 → B 0–9.65 (최종 10.15–19.80) → 하드컷 → C 0–5.04 (최종 19.80–24.87).
- 사운드 큐(최종 초): 루프 휘릭 첫 0.00(접시가 렌즈 덮는 A 0.25 근처 정점) / 끝 23.40 시작→23.70 정점(C 3.9 접시가 화면 덮음) · 모찌 '팅' 10.40(휩 끝, 모찌 보이는 첫 순간) · 현관 삐걱 12.45 · 음악 정지 14.60(엄마 'O'입 컷 B 4.50 = 최종 14.65 직전) → 완전 무음 14.60–15.15(측정 -inf dB) · 상자 '쿵' 15.75 · 포니테일 15.95 · 보리 삑 16.95 · 휩 18.25 · 모자 사락 19.65 · 포옹 화음 19.80 · 별 반짝 20.80.
- 모찌 등장(고정 댓글 정답용): 최종 약 10.3~11.5초(B 0~1.3s 옆집 창 안 흰 고양이). 정답 = **10초**(11초 답도 정답 처리 권장).
- 검수(frames/A_4fps.jpg·B_4fps.jpg·C_4fps.jpg, _test/insp/*, contact_sheet.jpg, frames/final_4fps.jpg):
  - A 복제: 10.75s부터 민호·보리 복제 시작(10.625는 1명/1마리) → A_END 10.40(휩 겹침 포함, 마지막 A 프레임은 민호 1명 옆모습).
  - A 탑다운 5.5~8.0s: 0.125s 간격으로 전 프레임 확인, 코기 항상 1마리 → 자르지 않음. 단 탑다운 구간에 민호가 안 보임(생성 결과, 컷으로 해결 불가, 원경 크레인 컷이라 수용).
  - **모자 연속성 문제(처리)**: B 9.67s~ 엄마가 모자를 민호에게 씌우는데, C는 엄마가 모자를 쓰고 있고 민호는 맨머리(대본·캡션은 '엄마한테 차장 모자 쏙'). 하드컷에서 모자가 머리를 건너뛰는 모순 → B_OUT 11.00→9.65로 당겨 민호가 빨간 모자를 들고 엄마에게 달려가는 데서 끊고, C(엄마 모자 + 포옹)로 연결. 대가: B의 모자 씌우기·첫 포옹 1.35s 손실, 총 길이 24.87s(목표 25~27s 대비 -0.13s; C는 이미 끝까지 사용, A는 복제 때문에 연장 불가).
  - 대안(모자 장면 유지판, 연속성 모순 감수): `B_OUT=11.00 C_OUT=4.50 CUE_HAT=9.7 CUE_HUG=10.25` 나머지 동일 → 약 25.7s. 필요하면 정민 님 판단으로 교체.
  - 택배 상자 → 기차 마지막 칸(B 5.1~6.6) 연속 양호, 빨간 양말·가슴 별 유지, A→B 휩·B→C 컷 프레임 확인.
- 아직 안 함: YT 예약 업로드(2026-12-15 화 10:00 KST, upload_package.md 그대로) → ready.json youtube_link 채우기, IG 게시 + 고정 첫 댓글, world_bible.md 'EP7 추가', insights.md 기록(정민 님이 마지막에 작성).
- 세계관: 현관·복도 세트 첫 등장 → world_bible.md에 'EP7 추가'(현관 레퍼런스 = B 2.0~4.0s 프레임, 러닝 개그 진행: 보리 무표정 7회, 쭈뼛 머리 4회, 모찌 원경 컷 방식) 기록할 것.
- 참고: 기존 ops/next_reel의 EP6 ready.json(posted:true, reel_url 등)은 ep06/ready_posted.json으로 보관 후 next_reel 교체.

## 생성 후 순서
1. 이미지 3장 생성 → assets/A_start.jpg, assets/B_start.jpg, assets/C_start.jpg (9:16). 레퍼런스는 script_final.md '레퍼런스 파일' 표 그대로.
   - 시작 프레임 검수: 빨간 양말 양쪽 / 가슴 별 1개 / 정수리 한 가닥 / 보리 반다나 / 상자·접시·모자에 글자 없음 / A: 민호 얼굴이 접시에 안 가림 / B: 모찌가 화면 폭 10% 이하 + 옆집 창 '안쪽' / C: 정확히 2명, 개 없음, 엄마 머리 위 빨간 모자.
2. 영상 3개 생성 → shots/A.mp4(12s, IMAGE_0=A_start), shots/B.mp4(11s, IMAGE_0=B_start), shots/C.mp4(5s, IMAGE_0=C_start). 모두 9:16. 리롤은 샷당 최대 1회.
3. 4fps 타임코드 시트로 컷 지점 확인:
   `for s in A B C; do ffmpeg -y -loglevel error -i shots/$s.mp4 -vf "fps=4,scale=180:320,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.5,tile=8x6" -frames:v 1 frames/${s}_4fps.jpg; done`
   - A: 10.5초 전 복제(코기 2마리 등) 시작점 있으면 A_END를 그 앞으로, XF = A_END − 0.25.
   - B: 모찌 컷이 크게/우리 창 밖으로 나오면 `MOCHI_STILL=1`(B 앞 1.5초를 B_start 스틸 푸시인으로 교체, MOCHI_DUR로 길이 조절).
   - C: 접시가 화면을 덮는 순간 → CUE_LOOP1, 그 +0.6초 → C_OUT.
4. 사운드 큐를 실제 프레임에 맞춰 환경변수로 지정 후 실행 (A 큐는 절대초, B 큐는 B 시작 기준, C 큐는 C 시작 기준):
   `A_END=.. XF=.. B_OUT=.. C_OUT=.. CUE_WHEEL1=.. CUE_CRANE=.. CUE_HANDLE=.. CUE_MOCHI=.. CUE_DOOR=.. CUE_STOP=.. CUE_DROP=.. CUE_PONY=.. CUE_BORI=.. CUE_HAT=.. CUE_LOOP1=.. bash assets/assemble.sh`
   (전체 큐 목록: assets/make_sound.py의 CUE dict. 무음 길이는 SILENCE=0.55)
   → ep07_final.mp4, contact_sheet.jpg, frames/final_4fps.jpg 생성. 총 길이 25~27초인지 확인(짧으면 C_OUT/B_OUT 소폭 연장).
5. contact_sheet / final_4fps로 복제·연속성 점검(모자 위치, 택배 상자 → 마지막 칸, 빨간 양말) → 모찌 실제 등장 초 기록(고정 댓글 정답용).
6. YT 업로드: upload_package.md 그대로(아동용 아님, AI 공개 예, 예약 2026-12-15 화 10:00 KST). next_reel 교체(caption_draft.txt → caption.txt, 고정 첫 댓글 문구 포함). insights.md에 기록 + 실험 확인 일정(+24h/+48h) 적기.
