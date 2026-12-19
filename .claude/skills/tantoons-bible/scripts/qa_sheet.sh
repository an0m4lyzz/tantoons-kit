#!/usr/bin/env bash
# Tantoons visual QA: contact sheets of a video for frame-by-frame inspection.
# usage: qa_sheet.sh <video.mp4> [out_dir=qa_out] [fps=0.5]
#   fps 0.5 = one frame every 2 s (default). Use 2 for a dense pass over action beats.
# Output: <out_dir>/sheet_01.png, sheet_02.png ... (4x4 tiles, 360x640 each, MM:SS stamp top-left)
set -euo pipefail
IN=${1:?usage: qa_sheet.sh <video.mp4> [out_dir] [fps]}
OUT=${2:-qa_out}
FPS=${3:-0.5}
[ -f "$IN" ] || { echo "qa_sheet: no such file: $IN" >&2; exit 1; }
command -v ffmpeg >/dev/null || { echo "qa_sheet: ffmpeg not found" >&2; exit 1; }
mkdir -p "$OUT"
rm -f "$OUT"/sheet_*.png

BASE="fps=${FPS},scale=360:640:force_original_aspect_ratio=decrease,pad=360:640:(ow-iw)/2:(oh-ih)/2"
# MM:SS of the sampled frame's own time (t is in seconds of the output stream = source time for fps filter)
STAMP="drawtext=text='%{eif\:trunc(t/60)\:d\:2}\:%{eif\:mod(trunc(t)\,60)\:d\:2}':x=8:y=8:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.65:boxborderw=6"
TILE="tile=4x4:padding=4:margin=4:color=0x202020"

FILTERS=$(ffmpeg -hide_banner -filters 2>/dev/null || true)
if grep -qw "drawtext" <<<"$FILTERS" && ffmpeg -hide_banner -loglevel error -f lavfi -i color=c=black:s=64x64:d=0.1 -vf "drawtext=text=x" -frames:v 1 -f null - 2>/dev/null; then
  VF="${BASE},${STAMP},${TILE}"
else
  echo "qa_sheet: drawtext (libfreetype) unavailable - sheets have no timestamps; tile k (0-based) on sheet n is at $(( 16 ))*(n-1)+k times 1/${FPS} s" >&2
  VF="${BASE},${TILE}"
fi

ffmpeg -hide_banner -loglevel error -y -i "$IN" -vf "$VF" -fps_mode vfr -start_number 1 "$OUT/sheet_%02d.png"

N=$(ls "$OUT"/sheet_*.png 2>/dev/null | wc -l)
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN" 2>/dev/null || echo "?")
echo "qa_sheet: $N sheet(s) in $OUT  (video ${DUR}s, ${FPS} fps sampling, 16 frames per sheet)"
echo "Now open EVERY sheet and check it against the Tantoons Bible (props parented, no clipping, z-order, cast, faces, clocks, captions)."
