# pv.py out.jpg cols width t0,t1,... | a-b:step   quick contact sheet from the fast engine
import sys,cv2,numpy as np,traceback
from show import *
out,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=[]
for p in sys.argv[4].split(','):
    if ':' in p:a,s=p.split(':');a,b=a.split('-');T+=list(np.arange(float(a),float(b)-1e-6,float(s)))
    else:T.append(float(p))
R=[];h=w*16//9
for t in T:
    try:i=frame(t+1e-5,w,h,2)[:,:,::-1].copy()
    except Exception as e:print('ERR',round(t,2));print(traceback.format_exc(limit=-2)[-420:]);i=np.zeros((h,w,3),np.uint8)
    cv2.rectangle(i,(int(w*.08),int(h*.14)),(int(w*.84),int(h*.78)),(90,90,90),1) if '--safe' in sys.argv else 0
    cv2.putText(i,f'{t:.2f}',(4,15),0,.5,(0,0,0),3);cv2.putText(i,f'{t:.2f}',(4,15),0,.5,(0,255,255),1);R.append(i)
while len(R)%c:R.append(np.zeros((h,w,3),np.uint8))
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),[1,88])
