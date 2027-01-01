import cv2,sys,numpy as np
# hitsheet.py out.jpg src step n t0,t1,...   one row per hit, consecutive frames of the finished film
out,src,step,n=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);R=[]
for s in sys.argv[5].split(','):
    t0=float(s);row=[]
    for k in range(n):
        t=t0+k*step
        if src=='p':i=int(t/3.5+1e-6);f='full/c%d.mp4'%i;u=t-i*3.5
        else:f=src;u=t
        c=cv2.VideoCapture(f);c.set(1,int(round(u*60)));ok,im=c.read();im=cv2.resize(im,(190,338),interpolation=3);cv2.putText(im,'%.2f'%t,(3,16),0,.5,(0,0,255),2);row.append(im)
    R.append(np.hstack(row))
cv2.imwrite(out,np.vstack(R))
