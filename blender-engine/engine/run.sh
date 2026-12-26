cd "$(dirname "$0")"
HD=1 SPP=4 TH=2 SAFE=1 ${BPY:-python3} main.py out 0-2339
HD=1 SPP=4 TH=2 SAFE=1 SIDE=1 ${BPY:-python3} main.py outB 1755-1835
echo ALLDONE
