# EP6 별 스티커 대소동 (The Star Sticker Spree): 제작 노트 (2026-12-12 토 저녁, KST)

## 현재 상태: 사전 제작 완료, 이미지·영상 생성 전
- 이번 실행은 실행기(executor)에서 돌았고, 실행기에는 이미지·영상 생성 도구가 없음(insights 2026-12-10 교훈과 같음). 그래서 생성 0, 리롤 0.
- 완료: script_final.md(대본 + 이미지 3 + 영상 3 프롬프트, 자체 검수), assets/make_sound.py(PLAN 타이밍, 실행 확인), assets/assemble.sh(조립·2패스 loudnorm·contact sheet; 더미 클립으로 1080x1920 26.2s / -13.9 LUFS 확인), upload_package.md, caption_draft.txt.
- 아직 안 함: A_start/B_start/C_start 이미지, A(12s)/B(11s)/C(4~5s) 영상, 최종본, 프레임 검수, ops/next_reel 교체, insights 기록.

## 생성 후 순서
1. 루틴 본체에서 A_start, B_start 생성(→ assets/), 레퍼런스: minho_a, jiwon_a, bori_sheet, mochi_sheet(A), room_plate / hall_plate. 시작 프레임 검수: 빨간 양말 양쪽, 별 1개, 별이 눈·코 안 가림, 글자 없음.
2. 영상 A, B 생성(→ shots/A.mp4, B.mp4). B 끝 2초에 깨끗한 2인 프레임이 있으면 그 프레임을 C 시작 이미지로, 없으면 C_start 생성. 그다음 C 생성(→ shots/C.mp4).
3. 4fps 타임코드 시트로 컷 지점 확인 → assemble.sh 환경변수(A_END, XF, B_IN/B_OUT, C_IN/C_OUT) 지정, make_sound.py 큐 타이밍(O, C0, STOP, 모찌 팅, 톡, LOOP1)을 프레임에 맞춤 → 실행.
4. contact_sheet / final_4fps로 복제·연속성 점검 → next_reel 교체 → insights 기록.

## 2026-12-12 (토) 19:35~19:40 KST — 최종 조립 완료
- 소스: A 12.04s(480x848), B 11.04s(480x848), C 5.04s(400x736 → 9:16 세로 크롭 후 1080x1920). 이미지 3·영상 3, 리롤 0.
- 컷: A 0–10.70 (모찌 창 8.83–10.70; 10.96 문 컷 이후 코기 2마리 → 제외) → 10.45 hblur 휩 0.25 → B 0–11.04 전체 (O=10.45) → 21.49 하드컷 → C 0–3.60 (별 렌즈 덮음 2.93).
- 사운드 큐(make_sound.py, 계획본은 assets/make_sound_plan_backup.py): LOOP 착 0.04 / 24.42 (같은 샘플), 음악 STOP O+2.90(엄마 문간 정지), 별 낙하 O+4.45, 톡 O+5.05, 쭈뼛 O+5.92, 보리 띵 O+7.2, 휩 O+9.0, 훈장 착 O+10.3, 모찌 팅 8.95.
- 결과: ep06_final.mp4 25.10s, -13.9 LUFS, TP -4.2 dBFS. contact_sheet.jpg / frames/final_4fps.jpg 점검: 복제 없음, 루프(별로 렌즈 덮음 → 보리 이마 별) 자연스러움.
- 남은 작은 문제: B→C 하드컷에서 구도 점프(와이드 뒷모습 포옹 → 정면 클로즈업 포옹), 문 열림 전 발소리 미리듣기 비트는 A 컷으로 빠짐. YT 설명의 '창문 너머 멀리 하얀 고양이'는 실제 화면(모찌 크게)과 안 맞음 → 업로드 전 '멀리' 삭제 권장.
