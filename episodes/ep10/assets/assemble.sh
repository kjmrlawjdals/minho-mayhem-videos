#!/usr/bin/env bash
# EP10 "혼자 다 입었어요" 조립 — ep09/assets/assemble.sh를 단일 클립용으로 축소 (2026-12-17 저녁, shots/A.mp4 24fps 프레임 시트 기준)
# 사용: bash assets/assemble.sh   (shots/A.mp4 필요 → 9:16 1080x1920 30fps)
# 편집(원본 A 초):
#   SEG1 0 ~ S1_END(6.76)   : 장갑 렌즈 훅(0~0.6) → 모자·목도리 정면 → 와이드 껴입기 → 털실 공이 렌즈로 다가옴(얼굴 보이는 마지막 프레임까지)
#   [버림] 6.76 ~ 7.25      : 털실 공이 렌즈를 지나가며 얼굴이 화면 밖(얼굴 사라짐) + 엄마 와이드 앞부분
#   SEG2 7.25 ~ TAIL_IN(11.74): 엄마 아치 와이드(정지) → 8.12 클로즈업 입 O·포니테일 쭈뼛 → 9.21 투샷(목도리 함께, 뺨 맞대기) → 민호 장갑 던지기 시작
#   SEG3 11.74 ~ 12.04      : 장갑이 렌즈로 날아오는 끝 9프레임 + 펀치 줌(1→ZEND) → 화면 가득 빨강 → 0초 장갑으로 루프
# 예) S1_END=6.70 S2_IN=7.30 bash assets/assemble.sh
set -euo pipefail
EP=${EP_DIR:-episodes/ep10}
cd "$EP"
S1_END=${S1_END:-6.76}; S2_IN=${S2_IN:-7.25}; TAIL_IN=${TAIL_IN:-11.74}; A_END=${A_END:-12.04}
ZEND=${ZEND:-2.1}; ZX=${ZX:-0.40}; ZY=${ZY:-0.24}   # 끝 펀치 줌 배율·중심(장갑 위치, 화면 비율)
OUT=${OUT:-ep10_final.mp4}
mkdir -p frames
V="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,format=yuv420p,settb=1/30"
NT=$(python3 -c "print(max(1,round((${A_END}-${TAIL_IN})*30)-1))")
ffmpeg -y -hide_banner -loglevel error -i shots/A.mp4 -filter_complex "
[0:v]trim=0:${S1_END},setpts=PTS-STARTPTS,${V}[s1];
[0:v]trim=${S2_IN}:${TAIL_IN},setpts=PTS-STARTPTS,${V}[s2];
[0:v]trim=${TAIL_IN}:${A_END},setpts=PTS-STARTPTS,${V},zoompan=z='1+(${ZEND}-1)*pow(on/${NT},1.6)':x='max(0,min(iw-iw/zoom,iw*${ZX}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*${ZY}-ih/zoom/2))':d=1:s=1080x1920:fps=30,gblur=sigma='2':steps=1,setsar=1,format=yuv420p,settb=1/30[s3];
[s1][s2][s3]concat=n=3:v=1:a=0,fps=30,format=yuv420p,setsar=1[v]" -map "[v]" -an -c:v libx264 -profile:v high -crf 18 -pix_fmt yuv420p video_only.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_only.mp4)
# 사운드 큐: assets/make_sound.py CUE (최종 초; SEG1은 원본 초 그대로, SEG2·3은 원본 초 - 0.45 — 24→30fps 변환으로 SEG1이 6.80에서 끝남)
export SOUND_OUT=$EP/assets/ep10_sound_raw.wav
python3 assets/make_sound.py "$DUR"
# 2패스 loudnorm (-14 LUFS, TP -1.5)
M=$(ffmpeg -hide_banner -i assets/ep10_sound_raw.wav -af "volume=8dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -hide_banner -loglevel error -i assets/ep10_sound_raw.wav -af "volume=8dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 assets/ep10_sound.wav
ffmpeg -y -hide_banner -loglevel error -i video_only.mp4 -i assets/ep10_sound.wav -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$OUT"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,pix_fmt -show_entries format=duration -of compact "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
# contact sheet 1fps(12칸) + 4fps 타임코드 검수
ffmpeg -y -hide_banner -loglevel error -i "$OUT" -vf "fps=1,scale=216:384,tile=6x2" -frames:v 1 contact_sheet.jpg
ffmpeg -y -hide_banner -loglevel error -i "$OUT" -vf "fps=4,scale=180:320,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.5,tile=8x6" -frames:v 1 frames/final_4fps.jpg || true
rm -f video_only.mp4
