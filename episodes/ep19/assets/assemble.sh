#!/usr/bin/env bash
set -euo pipefail
cd episodes/ep19

# Trim Shot B cleanly: 3.20-9.25s (Mom enters, freezes, close-up ribbon boop) + 9.60-10.04s (proud Minho)
# Skipping 0-3.20s (pre-entry continuity) and 9.25-9.60s (dissolve ghost frame)
ffmpeg -y -i shots/A.mp4 -i shots/B.mp4 -i shots/C.mp4 -filter_complex "
[0:v]fps=30,scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[v0];
[1:v]trim=start=0:end=8.85,setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v1a];
[1:v]trim=start=9.30,setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v1b];
[2:v]fps=30,scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[v2];
[v0][v1a][v1b][v2]concat=n=4:v=1:a=0[vout]
" -map "[vout]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p assets/ep19_video_only.mp4 -loglevel error

DUR=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 assets/ep19_video_only.mp4)
python3 assets/make_sound.py "$DUR"

ffmpeg -y -i assets/ep19_sound_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 1 assets/ep19_sound.wav -loglevel error

ffmpeg -y -i assets/ep19_video_only.mp4 -i assets/ep19_sound.wav   -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -ar 48000 -ac 1 -shortest -movflags +faststart   ep19_final.mp4 -loglevel error

ffmpeg -y -i ep19_final.mp4 -vf "fps=1,scale=180:320,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x5" contact_sheet.jpg -loglevel error

ffprobe -v error -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,sample_rate,channels -show_entries format=duration -of compact ep19_final.mp4
