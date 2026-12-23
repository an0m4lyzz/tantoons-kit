#!/usr/bin/env bash
# Renders a Tantoons episode. Run inside the kit's code folder.
#   bash render_episode.sh <story> hybrid|fast [draft|final]
# hybrid = first HOOK_FRAMES frames from Blender, rest from the fast engine.  fast = everything from the fast engine.
# hybrid needs: pip install bpy numpy opencv-python-headless     env: PY (python with bpy), BROWSER, GL, PCT (75), SPP (8)
set -euo pipefail
S=${1:?story}; MODE=${2:?hybrid or fast}; Q=${3:-draft}; PY=${PY:-python3}; GL=${GL:-swangle}; export VIDEO=$S
COMP=TantoonsPreview; [ "$Q" = final ] && COMP=Tantoons
BR=(); [ -n "${BROWSER:-}" ] && BR=(--browser-executable="$BROWSER"); W=out/$S; mkdir -p "$W" "public/$S/hook"
R=(--gl="$GL" --timeout=280000 "${BR[@]}")
npx tsx --tsconfig src/videos/$S/tsconfig.json tools/check_grips.ts
HF=$(grep -oE "HOOK_FRAMES = [0-9]+" src/videos/$S/episode.ts | grep -oE "[0-9]+"); L=$((HF-1))
if [ "$MODE" = hybrid ]; then
  npx tsx --tsconfig src/videos/$S/tsconfig.json src/tantoons/hybrid/plan_export.ts "$W/plan.json"
  N=$($PY -c "import json;print(len(json.load(open('$W/plan.json'))['frames'][0]['people']))"); mkdir -p "$W/cards"
  npx remotion bundle src/index.ts --out-dir "$W/bundle" >/dev/null
  for ((i=0;i<N;i++)); do npx remotion render "$W/bundle" HookCard "$W/cards/r$i" --sequence --image-format=png --frames=0-$L --props="{\"person\":$i}" "${R[@]}"
    $PY - "$W/cards" $i <<'P'
import sys,glob,os,re
d,i=sys.argv[1:]
for f in glob.glob(f'{d}/r{i}/*.png'): os.replace(f,f"{d}/p{i}_{int(re.findall(r'(\d+)\.png',f)[0]):04d}.png")
P
  done
  FONT=${FONT:-} PCT=${PCT:-75} SPP=${SPP:-8} $PY tools/blender/harbor_hook.py "$W/plan.json" "$W/cards" "$W/hook_raw" 0-$L
  npx remotion still "$W/bundle" TantoonsPreview "$W/cut.png" --image-format=png --frame=$L --props='{"mode":"fast","nocap":true}' "${R[@]}"
  $PY tools/match_hook.py "$W/hook_raw" "$W/cut.png" "public/$S/hook" $L
fi
npx remotion render src/index.ts $COMP "$W/${S}_${MODE}_${Q}.mp4" --props="{\"mode\":\"$MODE\"}" --crf=16 "${R[@]}"
bash .claude/skills/tantoons-bible/scripts/qa_sheet.sh "$W/${S}_${MODE}_${Q}.mp4" "$W/qa"
$PY .claude/skills/tantoons-bible/scripts/qa_motion.py "$W/${S}_${MODE}_${Q}.mp4" || echo "Motion check found something to fix (see above)."
echo "done: $W/${S}_${MODE}_${Q}.mp4"
