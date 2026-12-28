import cv2,glob,os,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
os.chdir('C:/tantoons/studio/rail_grind');cv2.setNumThreads(1)
def grab(p):
    n=int(os.path.basename(p)[1:4])*60;c=cv2.VideoCapture(p);o=[]
    for i in range(41):
        c.grab()
        if i in(10,40):
            f=cv2.resize(c.retrieve()[1],(270,480),interpolation=cv2.INTER_AREA);cv2.putText(f,f'F{n+i}',(6,22),0,.6,(0,0,0),4);cv2.putText(f,f'F{n+i}',(6,22),0,.6,(255,255,255),1);o.append(f)
    return o
P=[p for p in sorted(glob.glob('chunks/c???.mkv')) if int(os.path.basename(p)[1:4]) in eval(sys.argv[1])]
with ThreadPoolExecutor(3) as e:T=sum(e.map(grab,P),[])
while len(T)%7:T.append(np.zeros((480,270,3),np.uint8))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[k:k+7]) for k in range(0,len(T),7)]),[1,90]);print(len(P),'parts')
