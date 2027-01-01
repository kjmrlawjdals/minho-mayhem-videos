#!/usr/bin/env bash
# EP37 assembly: shots/A.mp4 + shots/B.mp4 + shots/C.mp4 -> ep37_final.mp4 (1080x1920, 30fps, -14 LUFS) + contact_sheet.jpg (1fps)
# Optional trims in seconds, after inspecting each shot for dissolve/ghost frames:
#   A_START A_END B_START B_END C_START C_END      e.g.  B_END=8.6 bash assets/assemble.sh
#   B_SKIP_START B_SKIP_END   cut out a dissolve inside Shot B (e.g. around the hard cut to Minho)
set -euo pipefail
cd /workspace/minho-series/ep37
mkdir -p assets

for f in shots/A.mp4 shots/B.mp4 shots/C.mp4; do
  [ -f "$f" ] || { echo "missing $f"; exit 1; }
done

dur_of() { ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$1"; }
DA=$(dur_of shots/A.mp4); DB=$(dur_of shots/B.mp4); DC=$(dur_of shots/C.mp4)
A_START=${A_START:-0}; A_END=${A_END:-$DA}
B_START=${B_START:-0}; B_END=${B_END:-$DB}
C_START=${C_START:-0}; C_END=${C_END:-$DC}
B_SKIP_START=${B_SKIP_START:-}; B_SKIP_END=${B_SKIP_END:-}
C_SKIP_START=${C_SKIP_START:-}; C_SKIP_END=${C_SKIP_END:-}
C_SKIP2_START=${C_SKIP2_START:-}; C_SKIP2_END=${C_SKIP2_END:-}

NORM="fps=30,scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS-STARTPTS"
FC="[0:v]trim=start=$A_START:end=$A_END,$NORM[v0];"
CONCAT="[v0]"
NSEG=1
if [ -n "$B_SKIP_START" ] && [ -n "$B_SKIP_END" ]; then
  FC="$FC
[1:v]trim=start=$B_START:end=$B_SKIP_START,$NORM[v1a];
[1:v]trim=start=$B_SKIP_END:end=$B_END,$NORM[v1b];"
  CONCAT="$CONCAT[v1a][v1b]"
  NSEG=$((NSEG+2))
else
  FC="$FC
[1:v]trim=start=$B_START:end=$B_END,$NORM[v1];"
  CONCAT="$CONCAT[v1]"
  NSEG=$((NSEG+1))
fi
if [ -n "$C_SKIP_START" ] && [ -n "$C_SKIP_END" ] && [ -n "$C_SKIP2_START" ] && [ -n "$C_SKIP2_END" ]; then
  FC="$FC
[2:v]trim=start=$C_START:end=$C_SKIP_START,$NORM[v2a];
[2:v]trim=start=$C_SKIP_END:end=$C_SKIP2_START,$NORM[v2b];
[2:v]trim=start=$C_SKIP2_END:end=$C_END,$NORM[v2c];"
  CONCAT="$CONCAT[v2a][v2b][v2c]"
  NSEG=$((NSEG+3))
elif [ -n "$C_SKIP_START" ] && [ -n "$C_SKIP_END" ]; then
  FC="$FC
[2:v]trim=start=$C_START:end=$C_SKIP_START,$NORM[v2a];
[2:v]trim=start=$C_SKIP_END:end=$C_END,$NORM[v2b];"
  CONCAT="$CONCAT[v2a][v2b]"
  NSEG=$((NSEG+2))
else
  FC="$FC
[2:v]trim=start=$C_START:end=$C_END,$NORM[v2];"
  CONCAT="$CONCAT[v2]"
  NSEG=$((NSEG+1))
fi
FC=$(printf "%b
%sconcat=n=%d:v=1:a=0[vout]" "$FC" "$CONCAT" "$NSEG")

ffmpeg -y -i shots/A.mp4 -i shots/B.mp4 -i shots/C.mp4 -filter_complex "$FC" -map "[vout]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p assets/ep37_video_only.mp4 -loglevel error

DUR=$(dur_of assets/ep37_video_only.mp4)
ADUR=$(python3 -c "print(round($A_END - $A_START, 3))")
if [ -n "$B_SKIP_START" ] && [ -n "$B_SKIP_END" ]; then
  BDUR=$(python3 -c "print(round(($B_SKIP_START - $B_START) + ($B_END - $B_SKIP_END), 3))")
else
  BDUR=$(python3 -c "print(round($B_END - $B_START, 3))")
fi
AB=$(python3 -c "print(round($ADUR + $BDUR, 3))")
python3 assets/make_sound.py "$DUR" "$ADUR" "$AB"

# Two-pass loudnorm to hit -14 LUFS accurately
LN=$(ffmpeg -hide_banner -i assets/ep37_sound_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
MI=$(echo "$LN" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['input_i'])")
MT=$(echo "$LN" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['input_tp'])")
ML=$(echo "$LN" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['input_lra'])")
MH=$(echo "$LN" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['input_thresh'])")
MO=$(echo "$LN" | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['target_offset'])")
ffmpeg -y -i assets/ep37_sound_raw.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$MI:measured_TP=$MT:measured_LRA=$ML:measured_thresh=$MH:offset=$MO:linear=true" -ar 48000 -ac 1 assets/ep37_sound.wav -loglevel error

# Correction pass: if still below -14 LUFS, raise gain under a -1.5 dBTP limiter
CUR=$(ffmpeg -hide_banner -i assets/ep37_sound.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
GAIN=$(python3 -c "c=float('$CUR'); print(round(max(0.0, -14.0 - c), 2))")
if python3 -c "import sys; sys.exit(0 if float('$GAIN') > 0.2 else 1)"; then
  ffmpeg -y -i assets/ep37_sound.wav -af "volume=${GAIN}dB,alimiter=limit=0.60:level=disabled:attack=1:release=50" -ar 48000 -ac 1 assets/ep37_sound_corr.wav -loglevel error
  mv assets/ep37_sound_corr.wav assets/ep37_sound.wav
fi

ffmpeg -y -i assets/ep37_video_only.mp4 -i assets/ep37_sound.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -ar 48000 -ac 1 -shortest -movflags +faststart ep37_final.mp4 -loglevel error

ffmpeg -y -i ep37_final.mp4 -vf "fps=1,scale=180:320,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x5" contact_sheet.jpg -loglevel error

ffprobe -v error -show_entries stream=codec_name,codec_type,width,height,r_frame_rate,sample_rate,channels -show_entries format=duration -of compact ep37_final.mp4
ffmpeg -hide_banner -i ep37_final.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 || true
