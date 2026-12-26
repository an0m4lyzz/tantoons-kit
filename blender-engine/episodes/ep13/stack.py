import cv2,sys,numpy as np,os
o,f=sys.argv[1],int(sys.argv[2]);a,b=[cv2.imread(f'{o}/s{f:04d}{h}.png') for h in'ab'];i=np.vstack([a,b]);h,w=i.shape[:2];s=max(3,int(w*.017))
P=np.array([[0,h//2-s+int(w*.030)],[w,h//2-s-int(w*.030)],[w,h//2+s-int(w*.030)],[0,h//2+s+int(w*.030)]]);cv2.fillPoly(i,[P],(13,11,11),cv2.LINE_AA);cv2.imwrite(f'{o}/f{f:04d}.png',i);os.remove(f'{o}/s{f:04d}a.png');os.remove(f'{o}/s{f:04d}b.png')
