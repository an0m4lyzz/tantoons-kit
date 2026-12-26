import cv2,numpy as np
c=cv2.VideoCapture('deliver/The Equalizer.mp4');W=[];i=0;S=[];P={}
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA)
    if g.mean()>250:W.append(i)
    b,gg,r=[g[...,k].astype(int) for k in range(3)];red=((r>120)&(gg<100)&(b<110)).mean()
    if 135<i<160 and red>.9:P[i]=round(red,3)
    if i%10==0:
        s=cv2.resize(f,(180,320),interpolation=cv2.INTER_AREA);cv2.putText(s,f'{i/30:.2f}',(3,12),0,.4,(0,255,255),1);S.append(s)
    i+=1
print('white',W,'ruby',P)
for k in range(0,len(S),78):
    q=S[k:k+78];q+=[np.zeros_like(S[0])]*(78-len(q));cv2.imwrite(f'look/v{k//78}.jpg',np.vstack([np.hstack(q[j:j+13]) for j in range(0,78,13)]))
