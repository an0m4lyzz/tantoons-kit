# stage.py: only the acting. A still side camera (and a front one), no effects, no captions: python3 stage.py out.jpg <width> <cols> side|front|34 a b fps [a b fps ...]
import sys,cv2,numpy as np
from multiprocessing import Pool
VW=sys.argv[4] if len(sys.argv)>4 else 'side'
def one(t):
    import show,post
    from show import A
    if not hasattr(show,'_s0'):
        show._s0=show.shot
        def sh(t):
            S=show._s0(t);X=[show.wb(n,S[n])['hip'] for n in'KV' if S[n] is not None];c=np.mean(X,0) if X else A([0,0,1]);z0=-1.4 if S['zone']=='S' else 0
            d=dict(side=A([0,-5.2,.15]),front=A([5.2,-1.2,.15]),back=A([-5.2,-1.2,.15]),far=A([0,5.2,.15]))[VW];d['34'==VW and 0 or 0]+=0
            S['cam']=(A([c[0],c[1],1.0])+d,A([c[0],c[1],.92]),23);S['roll']=0.;S['shk']=0.;S['fx']=lambda *a:None;S['ink']=0.;S['ground']='';S['lt']={};return S
        show.shot=sh
    im=show.frame(t+1e-6,900,640,2).copy();cv2.putText(im,f'{t:.2f}',(9,34),0,1.,(255,60,60),2);return im
if __name__=='__main__':
    q=sys.argv[5:];T=[]
    for i in range(0,len(q),3):a,b,f=map(float,q[i:i+3]);T+=[a+k/f for k in range(int(round((b-a)*f)))]
    with Pool(2) as p:L=p.map(one,T,2)
    w=int(sys.argv[2]);L=[cv2.resize(x,(w,int(x.shape[0]*w/x.shape[1])),interpolation=cv2.INTER_AREA) for x in L];c=int(sys.argv[3])
    while len(L)%c:L.append(np.zeros_like(L[0]))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)])[...,::-1],[1,92])
