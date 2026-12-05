#!/usr/bin/env bash
# Usage: bash build.sh <dir with v1 v2 v3 v5 v6 .mp4, film.mp4 (anatomy), music.mp3> [out.mp4]
# v1,v2,v5: MAGI-2 9:16; v3: MAGI-2 3:4 transition; v6h: MAGI-2 16:9 (9:16 was flagged), shown as a square card; film.mp4: anatomy skill film 1080x1350.
set -euo pipefail
S="$1"; OUT="${2:-tummy-time-combo.mp4}"; HERE="$(cd "$(dirname "$0")" && pwd)"
V='fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p'
BOX='[b]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.12[bg];[f]scale=1080:1350[fg];[bg][fg]overlay=0:285,fps=30,setsar=1,format=yuv420p'
ffmpeg -y -loglevel error \
  -i "$S/v1.mp4" -i "$S/v2.mp4" -i "$S/v3.mp4" -i "$S/film.mp4" -i "$S/v5.mp4" -i "$S/v6h.mp4" -i "$S/music.mp3" \
  -filter_complex "\
[0:v]trim=0:4.5,setpts=PTS-STARTPTS,$V[c1];\
[1:v]trim=0:3.5,setpts=PTS-STARTPTS,$V[c2];\
[2:v]trim=0.5:5.0,setpts=PTS-STARTPTS,split[b3][f3];[b3]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.12[bg3];[f3]scale=1080:1440[fg3];[bg3][fg3]overlay=0:240,fps=30,setsar=1,format=yuv420p[c3];\
[3:v]trim=1.5:8.5,setpts=PTS-STARTPTS,split[b][f];$BOX[c4];\
[3:v]trim=17.5:21.5,setpts=PTS-STARTPTS,split[b2][f2];[b2]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.12[bg2];[f2]scale=1080:1350[fg2];[bg2][fg2]overlay=0:285,fps=30,setsar=1,format=yuv420p[c5];\
[4:v]trim=0:5.5,setpts=PTS-STARTPTS,$V[c6];\
[5:v]trim=0:4,setpts=PTS-STARTPTS,split[b7][f7];[b7]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.05[bg7];[f7]crop=1080:1080:520:0[fg7];[bg7][fg7]overlay=0:480,fps=30,setsar=1,format=yuv420p[c7];\
[c1][c2][c3][c4][c5][c6][c7]concat=n=7:v=1:a=0,ass=$HERE/captions.ass[vout];\
[0:a]atrim=0:4.5,asetpts=PTS-STARTPTS,volume=0.7,afade=t=out:st=3.9:d=0.6[a1];\
[3:a]atrim=1.5:8.5,asetpts=PTS-STARTPTS,volume=0.35[a4];\
[3:a]atrim=17.5:21.5,asetpts=PTS-STARTPTS,volume=0.35[a5];\
[5:a]atrim=0:4,asetpts=PTS-STARTPTS,volume=0.8[a7];\
[a1]apad=whole_dur=12.5[p1];[a4]adelay=12500:all=1[d4];[a5]adelay=19500:all=1[d5];[a7]adelay=29000:all=1[d7];\
[6:a]atrim=0:33,volume=0.55,afade=t=in:d=0.3,afade=t=out:st=31.5:d=1.5[m];\
[p1][d4][d5][d7][m]amix=inputs=5:normalize=0:duration=longest,atrim=0:33,loudnorm=I=-14:TP=-1.5[aout]" \
  -map "[vout]" -map "[aout]" -c:v libx264 -preset medium -crf 19 -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "wrote $OUT"
