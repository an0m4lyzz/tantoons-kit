import cv2,numpy as np,post,sys
from show import *
f=int(sys.argv[1]);a=frame(f/60+1e-6)[:,:,::-1];b=cv2.imread(f'hero/f{f:04d}.png');d=cv2.absdiff(a,b);print('mean diff',d.mean(),'share >24:',(d.max(2)>24).mean())
cv2.imwrite('cmp.jpg',cv2.resize(np.hstack([a,b,cv2.convertScaleAbs(d,alpha=3)]),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
