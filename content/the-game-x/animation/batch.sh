#!/usr/bin/env bash
# Render a batch: ./batch.sh 1 10  -> TGX-001..TGX-010 + review contact sheets in out/sheets/
set -euo pipefail
cd "$(dirname "$0")"
export REMOTION_CHROME=${REMOTION_CHROME:-/opt/pw-browsers/chromium-1243/chrome-linux64/chrome}
ids=$(for i in $(seq "$1" "$2"); do printf 'TGX-%03d ' "$i"; done)
todo=""
for id in $ids; do [ -f "out/$id.mp4" ] && [ -z "${FORCE:-}" ] || todo="$todo $id"; done
if [ -n "$todo" ]; then
  node render.mjs $todo
  for id in $todo; do  # loudness for social feeds
    ffmpeg -v error -y -i "out/$id.mp4" -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a aac -b:a 192k "out/$id.norm.mp4" && mv "out/$id.norm.mp4" "out/$id.mp4"
  done
fi
mkdir -p out/sheets
for id in $ids; do
  ffmpeg -v error -y -i "out/$id.mp4" -vf "fps=1/2.5,scale=240:-1,tile=8x2" -frames:v 1 "out/sheets/$id.jpg"
done
echo "BATCH $1-$2 DONE"
