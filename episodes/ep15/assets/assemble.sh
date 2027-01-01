#!/usr/bin/env bash
set -euo pipefail
EP=episodes/ep15
cd "$EP"
OUT=ep15_final.mp4
mkdir -p frames
V="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,format=yuv420p,settb=1/30"
# A 0-8.12 + 8.40-10.04 (8.12-8.40 dissolve ghost trimmed), B full, C 0-4.62 + 5.27-6.04 (4.62-5.27 dissolve ghost trimmed)
ffmpeg -y -hide_banner -loglevel error -i shots/A.mp4 -i shots/B.mp4 -i shots/C.mp4 \
  -filter_complex "[0:v]trim=0:8.12,setpts=PTS-STARTPTS,$V[a1];[0:v]trim=8.40:10.041667,setpts=PTS-STARTPTS,$V[a2];[1:v]trim=0:10.041667,setpts=PTS-STARTPTS,$V[b];[2:v]trim=0:4.62,setpts=PTS-STARTPTS,$V[c1];[2:v]trim=5.27:6.041667,setpts=PTS-STARTPTS,$V[c2];[a1][a2][b][c1][c2]concat=n=5:v=1:a=0,fps=30,format=yuv420p,setsar=1[v]" \
  -map "[v]" -an -c:v libx264 -profile:v high -crf 18 -pix_fmt yuv420p video_only.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video_only.mp4)
export SOUND_OUT=$EP/assets/ep15_sound_raw.wav
python3 assets/make_sound.py "$DUR"
M=$(ffmpeg -hide_banner -i assets/ep15_sound_raw.wav -af "volume=9dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -y -hide_banner -loglevel error -i assets/ep15_sound_raw.wav \
  -af "volume=9dB,alimiter=limit=0.6,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" \
  -ar 48000 assets/ep15_sound.wav
ffmpeg -y -hide_banner -loglevel error -i video_only.mp4 -i assets/ep15_sound.wav \
  -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$OUT"
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels -show_entries format=duration -of compact "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -y -hide_banner -loglevel error -i "$OUT" -vf "fps=1,scale=216:384,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black@0.5,tile=7x4" -frames:v 1 contact_sheet.jpg
rm -f video_only.mp4
