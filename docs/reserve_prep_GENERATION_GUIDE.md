# EP20~EP25 생성 가이드 (기준 레퍼런스 첨부표)

## 기준 캐릭터 레퍼런스 (확인한 파일)
- 엄마 지원 얼굴·머리·가디건: episodes/ep17/assets/A_start.jpg
- 엄마 + 민호 얼굴·의상: episodes/ep17/assets/C_start.jpg
- 민호 + 보리 + 거실 세트: episodes/ep19/assets/A_start.jpg
- 민호 추가 고정: refs/ep01_refs/minho_a.jpg
- 보리·모찌: 별도 단독 레퍼런스 파일은 없음. 위 ep19/assets/A_start.jpg (보리)와 episodes/ep19/assets/C_start.jpg (보리 + 바구니 속 모찌)에 함께 들어 있음.
- 문 앞 엄마 중간 바스트업 구도(Shot B 시작 이미지용): episodes/ep18/assets/B_v3_start.jpg, episodes/ep19/assets/B_v2_start.jpg
- 엄마 얼굴 보조: episodes/ep18/assets/ref_mom_A2s.jpg

## 샷별 첨부
| 생성물 | 시작 이미지 | 첨부 레퍼런스 |
|---|---|---|
| assets/A_start.jpg | - | ep17 A_start, ep17 C_start, ep19 A_start, ep01 minho_a |
| shots/A.mp4 | assets/A_start.jpg | 위와 동일 |
| assets/B_start.jpg | - | ep18 B_v3_start, ep19 B_v2_start, ep17 A_start, ep17 C_start + 해당 편 Shot A 마지막 프레임 |
| shots/B.mp4 | assets/B_start.jpg | 해당 편 B_start, ep18 B_v3_start, ep17 A_start, ep17 C_start, ep19 A_start |
| assets/C_start.jpg | - | ep17 C_start, ep19 C_start, ep17 A_start, ep19 A_start + 해당 편 Shot B 마지막 프레임 |
| shots/C.mp4 | assets/C_start.jpg | 위와 동일 |

마지막 프레임 추출: ffmpeg -sseof -0.1 -i shots/A.mp4 -frames:v 1 -update 1 frames/A_last.jpg

## 길이
- 프롬프트는 Shot A 9초, B 9초, C 8초(합계 26초)로 작성.
- 참고: EP18·EP19 실제 생성 클립은 A 10.04초, B 10.04초, C 6.04초였음. 생성기가 길이를 그렇게 고정하면 합계 약 26.1초로 EP18과 같게 나옴. 25~26초를 맞추려면 조립 시 트림 변수 사용:
  예) A_END=9 B_END=9 C_END=8 bash assets/assemble.sh
  Shot B 안 디졸브 제거: B_SKIP_START=.. B_SKIP_END=.. bash assets/assemble.sh

## 조립
bash assets/assemble.sh → epNN_final.mp4 (1080x1920, 30fps, 약 -14 LUFS) + contact_sheet.jpg (1fps)
EP19 샷을 임시로 넣어 6편 모두 시험 조립 완료(테스트 폴더는 삭제함).
