import cv2,numpy as np,glob,sys,re
F=sorted(glob.glob(sys.argv[1]));w=int(sys.argv[3]);c=int(sys.argv[4]);T=[]
for f in F:
    i=cv2.imread(f);h=int(w*i.shape[0]/i.shape[1]);t=cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA);n=int(re.findall(r'(\d+)\.\w+$',f)[0]);cv2.putText(t,f'{n/30:.2f}',(3,13),0,.42,(0,0,0),3);cv2.putText(t,f'{n/30:.2f}',(3,13),0,.42,(0,255,255),1);T.append(t)
while len(T)%c:T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]),[1,90])
