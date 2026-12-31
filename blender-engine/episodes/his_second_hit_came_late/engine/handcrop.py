# handcrop.py out.jpg width cols  K|V  t t t ...  or  a-b/fps : zooms in on both hands of one fighter from where the film camera stands. One picture per hand.
import sys,os
from multiprocessing import Pool
import numpy as np
def one(a):
    n,L,t,w=a;import show,math,cv2;from geo import camera
    fr,cam,lt,tex,S,G=show.setf(t+1e-5);g=G.get(n);im=np.full((w,w,3),60,np.uint8)
    if g is not None:
        q=g[L];c=np.asarray(q['h'])*.6+np.asarray(q['el'])*.4;d=float(np.linalg.norm(cam['pos']-c));b=cam['pos']-c;r=math.degrees(2*math.atan(.24/d));C=camera(cam['pos'],c,r,0.);C['R']=C['R'];im=np.ascontiguousarray(show.draw(fr,C,lt,tex,w,w,2)[...,:3])
    im=im[...,::-1].copy();cv2.putText(im,f'{n}{L} {t:.2f}',(4,16),0,.5,(0,0,255),1,cv2.LINE_AA);return im
if __name__=='__main__':
    import cv2;out,w,co,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];T=[]
    for x in sys.argv[5:]:
        if '/' in x:ab,f=x.split('/');a,b=map(float,ab.split('-'));T+=list(np.arange(a,b,1/float(f)))
        else:T.append(float(x))
    with Pool(2) as p:F=p.map(one,[(n,L,t,w) for t in T for L in 'LR'],2)
    W=[np.concatenate(F[i:i+2],0) for i in range(0,len(F),2)];
    while len(W)%co:W.append(np.zeros_like(W[0]))
    cv2.imwrite(out,np.concatenate([np.concatenate(W[i:i+co],1) for i in range(0,len(W),co)],0),[1,90])
