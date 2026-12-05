#!/usr/bin/env bash
# Собирает ролик: три клипа по 10 с подряд, приводит к 1080x1920, накладывает титры и музыку.
# Использование: bash build.sh <папка с clip1.mp4 clip2.mp4 clip3.mp4 music.mp3> [выходной файл]
set -euo pipefail
SRC=${1:?папка с клипами}
OUT=${2:-$SRC/baby-3-6-months.mp4}
HERE=$(cd "$(dirname "$0")" && pwd)

V="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,trim=duration=10,setpts=PTS-STARTPTS"
ffmpeg -loglevel error -y \
  -i "$SRC/clip1.mp4" -i "$SRC/clip2.mp4" -i "$SRC/clip3.mp4" -i "$SRC/music.mp3" \
  -filter_complex "\
[0:v]$V[a];[1:v]$V[b];[2:v]$V[c];\
[a][b]xfade=transition=fade:duration=0.4:offset=9.6[ab];\
[ab][c]xfade=transition=fade:duration=0.4:offset=19.2[v0];\
[v0]tpad=stop_mode=clone:stop_duration=1,trim=duration=30,ass='$HERE/captions.ass',format=yuv420p[v];\
[3:a]atrim=duration=30,afade=t=in:d=0.5,afade=t=out:st=28.5:d=1.5,loudnorm=I=-14:TP=-1.5[aud]" \
  -map "[v]" -map "[aud]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "$OUT"
