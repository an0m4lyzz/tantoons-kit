# quick look: sheet.py out.jpg <w> <cols> frame frame ...   (fast engine, no captions)
import sys,time,cv2,numpy as np,traceback
from show import *
import show
def cell(f,w):
    t=f/FPS+1e-6
    try:im=frame(t,w*2,w*2*16//9,1)
    except Exception:traceback.print_exc();im=np.zeros((w*2*16//9,w*2,3),np.uint8)
    im=cv2.resize(im,(w,w*16//9),interpolation=cv2.INTER_AREA).copy();cv2.putText(im,f'F{f:04d} {f/60:.2f}',(6,18),0,.5,(0,0,0),3);cv2.putText(im,f'F{f:04d} {f/60:.2f}',(6,18),0,.5,(255,255,255),1);return im
if __name__=='__main__':
    out,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);z=time.time();L=[cell(int(f),w) for f in sys.argv[4:]]
    while len(L)%c:L.append(np.zeros_like(L[0]))
    cv2.imwrite(out,np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)])[:,:,::-1],[1,92]);print(out,round(time.time()-z,1),'s')
