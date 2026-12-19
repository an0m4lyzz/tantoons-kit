#!/bin/bash
# Ep7 renderer, resumable 75-frame chunks. usage: render_ep7.sh <Preview|Video> <outdir> [alt]
cd /home/claude/kit/animated-shorts-kit/code
V=08_boothb; COMP=$1; OUT=$2; ALT=$3; mkdir -p $OUT
B=${BUNDLE:-/tmp/bundle_ep7r}; [ -d $B ] || VIDEO=$V npx remotion bundle src/index.ts --out-dir $B >/dev/null 2>&1
if [ "$ALT" = alt ]; then RANGES="954-1026 1653-1703"; PROPS='{"alt":true}'; else RANGES=""; for ((a=0; a<1950; a+=75)); do b=$((a+74)); [ $b -ge 1950 ] && b=1949; RANGES="$RANGES $a-$b"; done; PROPS='{}'; fi
for r in $RANGES; do a=${r%-*}; f=$OUT/c_$(printf %04d $a).mp4; [ -s $f ] && continue
  s=$(date +%s); VIDEO=$V npx remotion render $B $COMP $f.tmp.mp4 --frames=$r --props="$PROPS" --concurrency=2 --muted --codec h264 --crf 16 --timeout=300000 > /tmp/ep7_last.log 2>&1 && mv $f.tmp.mp4 $f && echo "chunk $r done in $(( $(date +%s)-s ))s" || { echo "chunk $r FAILED"; tail -5 /tmp/ep7_last.log; exit 1; }
done
echo ALLDONE
