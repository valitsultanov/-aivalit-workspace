#!/usr/bin/env bash
# stdin: "<n> <url>" per line -> public/vo/TGX-<nnn>.mp3
cd "$(dirname "$0")/.."
while read n u; do f=$(printf 'public/vo/TGX-%03d.mp3' "$n"); curl -sS --retry 3 -o "$f" "$u" && echo "$f $(stat -c%s "$f")"; done
