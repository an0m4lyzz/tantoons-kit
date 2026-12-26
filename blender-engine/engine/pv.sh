# pv.sh <ranges> <out.jpg> <cols> <pct> <errlines>
cd "$(dirname "$0")"; rm -rf pv; SAFE=1 SPP=2 PCT=${4:-28} ${BPY:-python3} main.py pv "$1" 2>&1 | grep -v "^Fra\|Saved\|Time\|^$\|cycles\|Deprec\|use_nodes\|^FR" | head -${5:-40}
python3 sheet.py 'pv/f*.png' "$2" 250 ${3:-9}
