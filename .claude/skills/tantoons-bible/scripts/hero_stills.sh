#!/usr/bin/env bash
# Tantoons hero-moment stills: full-size frames at 0.5 s, 2.0 s, the twist reveal and the final frame.
# usage: hero_stills.sh <video.mp4> <twist_seconds> [out_dir=qa_out]
set -euo pipefail
IN=${1:?usage: hero_stills.sh <video.mp4> <twist_seconds> [out_dir]}
TW=${2:?give the twist reveal time in seconds (from the script timestamps)}
OUT=${3:-qa_out}
[ -f "$IN" ] || { echo "hero_stills: no such file: $IN" >&2; exit 1; }
mkdir -p "$OUT"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
grab() { ffmpeg -hide_banner -loglevel error -y -ss "$2" -i "$IN" -frames:v 1 "$OUT/hero_$1.png"; echo "  hero_$1.png  @ ${2}s"; }
echo "hero_stills: $IN (${DUR}s)"
grab 1_hook_0.5s 0.5
grab 2_hook_2.0s 2.0
grab 3_twist "$TW"
# final frame: read the last frame (seek near the end, keep the last decoded one)
ffmpeg -hide_banner -loglevel error -y -sseof -0.5 -i "$IN" -update 1 -q:v 1 "$OUT/hero_4_final.png"; echo "  hero_4_final.png  @ end"
echo "Inspect all four at full size: faces, props, hands, captions, safe zone."
