#!/usr/bin/env bash
# EP9 "귤은 내가 다 까 놨어요" 조립 (EP8 assemble.sh 복사; 코기 펀치인 PUNCH는 기본 꺼짐 PUNCH=0). 컷 지점은 PLAN 값 — 4fps 프레임 시트 보고 환경변수로 수정 후 실행.
# 사용: bash assets/assemble.sh   (shots/A.mp4, B.mp4, C.mp4 필요. 해상도·fps 무관: 9:16 중앙 크롭 → 1080x1920 30fps)
# 예)   A_END=10.3 XF=10.05 B_OUT=11.0 C_OUT=4.7 CUE_LOOP1=4.2 bash assets/assemble.sh
#       MOCHI_STILL=1 bash assets/assemble.sh   # B의 모찌 컷이 망가졌을 때: B 앞 MOCHI_DUR초를 assets/B_start.jpg 슬로 푸시인 스틸로 교체(생성 0)
set -euo pipefail
EP=${EP_DIR:-episodes/ep09}
cd "$EP"
A_END=${A_END:-10.30}     # A 사용 끝 (10.5부터 민호 뒤통수/옆모습 → 버림, 휩 겹침 0.25 포함)
XF=${XF:-9.929}           # A→B hblur 휩 시작 (= 사운드 O) = A 조립 길이 - 0.25 (TOPFIX=1: 6.75+2.14*1.35+0.54-0.25)
B_IN=${B_IN:-0.00}; B_OUT=${B_OUT:-11.00}
C_IN=${C_IN:-0.00}; C_OUT=${C_OUT:-4.95}   # 귤이 렌즈를 덮는 순간 ~4.25 (CUE_LOOP1), ~0.7초 주황 홀드(26초 맞춤)
PUNCH=${PUNCH:-0}; TOPFIX=${TOPFIX:-1}; A1_END=${A1_END:-6.75}; TOP_IN=${TOP_IN:-7.60}; TOP_OUT=${TOP_OUT:-9.74}; TOP_SLOW=${TOP_SLOW:-1.35}; TOP_CROP=${TOP_CROP:-310:551:170:190}; DOOR_IN=${DOOR_IN:-9.76}
 PUNCH0=${PUNCH0:-0.55}; PUNCH1=${PUNCH1:-1.25}; PZ=${PZ:-1.7}; PY=${PY:-120}   # A 0.6~1.2s 코기 2마리 순간 → 민호 상반신 펀치인
MOCHI_STILL=${MOCHI_STILL:-0}; MOCHI_DUR=${MOCHI_DUR:-1.50}
OUT=${OUT:-ep09_final.mp4}
mkdir -p frames
V="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,format=yuv420p,settb=1/30"
if [ "$PUNCH" = "1" ]; then
  ASRC="[0:v]trim=0:${A_END},setpts=PTS-STARTPTS,${V},split[a0][a1];
[a1]trim=${PUNCH0}:${PUNCH1},setpts=PTS-STARTPTS,crop=iw/${PZ}:ih/${PZ}:(iw-iw/${PZ})/2:${PY},scale=1080:1920:flags=lanczos,setsar=1[ap];
[a0]trim=0:${PUNCH0},setpts=PTS-STARTPTS[ah];
[0:v]trim=${PUNCH1}:${A_END},setpts=PTS-STARTPTS,${V}[at];
[ah][ap][at]concat=n=3:v=1:a=0,fps=30,format=yuv420p,setsar=1,settb=1/30[a];"
elif [ "$TOPFIX" = "1" ]; then
  # EP9: A 6.75~7.4 크레인 전환에서 코기 2~3마리, 7.6~9.74 탑다운 귤 해님에서 코기 2마리(민호 양옆) → 크레인 구간 버리고
  # 탑다운은 왼쪽 코기를 잘라낸 크롭(민호 왼쪽 1/3, 오른쪽 보리 1마리) + 1.35배 슬로(거의 정지 화면이라 티 안 남), 문 앞 컷은 그대로
  ASRC="[0:v]trim=0:${A1_END},setpts=PTS-STARTPTS,${V}[a1];
[0:v]trim=${TOP_IN}:${TOP_OUT},setpts=(PTS-STARTPTS)*${TOP_SLOW},crop=${TOP_CROP},${V}[a2];
[0:v]trim=${DOOR_IN}:${A_END},setpts=PTS-STARTPTS,${V}[a3];
[a1][a2][a3]concat=n=3:v=1:a=0,fps=30,format=yuv420p,setsar=1,settb=1/30[a];"
else
  ASRC="[0:v]trim=0:${A_END},setpts=PTS-STARTPTS,${V}[a];"
fi
if [ "$MOCHI_STILL" = "1" ]; then
  # 스틸 1.5초(45프레임) 느린 푸시인 + B는 MOCHI_DUR 이후부터
  BSRC="[3:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='min(1+0.0018*on,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$(python3 -c "print(round(${MOCHI_DUR}*30))"):s=1080x1920:fps=30,setsar=1,format=yuv420p,settb=1/30[ms];
[1:v]trim=$(python3 -c "print(${B_IN}+${MOCHI_DUR})"):${B_OUT},setpts=PTS-STARTPTS,${V}[bb];
[ms][bb]concat=n=2:v=1:a=0,settb=1/30[b];"
  EXTRA=(-i assets/B_start.jpg)
else
  BSRC="[1:v]trim=${B_IN}:${B_OUT},setpts=PTS-STARTPTS,${V}[b];"
  EXTRA=()
fi
ffmpeg -y -hide_banner -loglevel error \
  -i shots/A.mp4 -i shots/${BSRC_FILE:-B.mp4} -i shots/C.mp4 "${EXTRA[@]}" -filter_complex "
${ASRC}
${BSRC}
[2:v]trim=${C_IN}:${C_OUT},setpts=PTS-STARTPTS,${V}[c];
[a][b]xfade=transition=hblur:duration=0.25:offset=${XF}[ab];
[ab][c]concat=n=2:v=1:a=0[v]" -map "[v]" -an -c:v libx264 -profile:v high -crf 18 -pix_fmt yuv420p video_only.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_only.mp4)
# 사운드 큐 기준점: O = B 시작(휩), C0 = C 시작(하드컷)
export O=$XF
export C0=$(python3 -c "print(${XF}+${B_OUT}-${B_IN})")
export SOUND_OUT=$EP/assets/ep09_sound_raw.wav
python3 assets/make_sound.py "$DUR"
# 2패스 loudnorm (-14 LUFS, TP -1.5)
M=$(ffmpeg -hide_banner -i assets/ep09_sound_raw.wav -af "volume=8dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -hide_banner -loglevel error -i assets/ep09_sound_raw.wav -af "volume=8dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 assets/ep09_sound.wav
ffmpeg -y -hide_banner -loglevel error -i video_only.mp4 -i assets/ep09_sound.wav -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$OUT"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -show_entries format=duration -of compact "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
# contact sheet 1fps + 4fps 타임코드 검수
ffmpeg -y -hide_banner -loglevel error -i "$OUT" -vf "fps=1,scale=216:384,tile=9x3" -frames:v 1 contact_sheet.jpg
ffmpeg -y -hide_banner -loglevel error -i "$OUT" -vf "fps=4,scale=180:320,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.5,tile=10x11" -frames:v 1 frames/final_4fps.jpg || true
rm -f video_only.mp4
