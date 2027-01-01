#!/usr/bin/env bash
# EP6 조립 템플릿 (EP5 방식). 컷 지점은 PLAN 값 — 프레임 시트 보고 수정 후 실행.
# 사용: bash assets/assemble.sh   (shots/A.mp4, B.mp4, C.mp4 필요, 720x1280 24fps 가정)
set -euo pipefail
cd episodes/ep06
A_END=${A_END:-10.70}     # A 사용 끝 (11.0 문 앞 코기 복제 회피, 휩 겹침 0.25 포함)
XF=${XF:-10.45}           # A→B hblur 휩 시작
B_IN=${B_IN:-0.00}; B_OUT=${B_OUT:-11.04}
C_IN=${C_IN:-0.00}; C_OUT=${C_OUT:-3.60}  # 별 렌즈 2.93, 3.6초 사용
V="scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p"
ffmpeg -y -hide_banner -loglevel error \
  -i shots/A.mp4 -i shots/B.mp4 -i shots/C.mp4 -filter_complex "
[0:v]trim=0:${A_END},setpts=PTS-STARTPTS,${V}[a];
[1:v]trim=${B_IN}:${B_OUT},setpts=PTS-STARTPTS,${V}[b];
[2:v]trim=${C_IN}:${C_OUT},setpts=PTS-STARTPTS,crop=iw:trunc(iw*16/9/2)*2,${V}[c];
[a][b]xfade=transition=hblur:duration=0.25:offset=${XF}[ab];
[ab][c]concat=n=2:v=1:a=0[v]" -map "[v]" -an -c:v libx264 -profile:v high -crf 18 -pix_fmt yuv420p video_only.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_only.mp4)
python3 assets/make_sound.py "$DUR"
# 2패스 loudnorm (-14 LUFS, TP -1.5)
M=$(ffmpeg -hide_banner -i assets/ep06_sound_raw.wav -af "volume=8dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -hide_banner -loglevel error -i assets/ep06_sound_raw.wav -af "volume=8dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 assets/ep06_sound.wav
ffmpeg -y -hide_banner -loglevel error -i video_only.mp4 -i assets/ep06_sound.wav -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart ep06_final.mp4
ffmpeg -hide_banner -i ep06_final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
# contact sheet 1fps + 4fps 검수
ffmpeg -y -hide_banner -loglevel error -i ep06_final.mp4 -vf "fps=1,scale=216:384,tile=9x3" -frames:v 1 contact_sheet.jpg
ffmpeg -y -hide_banner -loglevel error -i ep06_final.mp4 -vf "fps=4,scale=180:320,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.5,tile=10x11" -frames:v 1 frames/final_4fps.jpg || true
rm -f video_only.mp4
