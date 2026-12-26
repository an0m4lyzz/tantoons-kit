import cv2,numpy as np,sys,os
a,b,s,c=map(int,sys.argv[1:5]);T=[]
for f in range(a,b,s):
    p=f'/home/claude/ep14/{sys.argv[6] if len(sys.argv)>6 else "out"}/f{f:04d}.png';i=cv2.imread(p) if os.path.exists(p) else None
    if i is None:continue
    t=cv2.resize(i,(270,480),interpolation=cv2.INTER_AREA);cv2.putText(t,f'{f/30:.2f}',(4,16),0,.5,(0,255,255),1);T.append(t)
while len(T)%c:T.append(T[0]*0)
cv2.imwrite(sys.argv[5],np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,85])
