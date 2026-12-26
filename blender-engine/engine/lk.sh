cd "$(dirname "$0")"; rm -f look/*.png; HD=1 SPP=4 ${BPY:-python3} look.py turn head 2>&1 | grep -v "^Fra\|Saved\|Time\|^$" | tail -8
python3 -c "
import cv2,numpy as np
r=lambda n:cv2.resize(cv2.imread(f'look/{n}.png'),(360,640),interpolation=cv2.INTER_AREA)
cv2.imwrite('/tmp/l1.jpg',np.vstack([np.hstack([r(f'k{i}') for i in range(3)]+[r(f's{i}') for i in range(3)]),np.hstack([r(f'kh{i}') for i in range(3)]+[r(f'sh{i}') for i in range(3)])]))"
