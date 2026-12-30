# look at the sets from everywhere: python around.py out.jpg
import sys,math,cv2,numpy as np,show
from show import *
A=np.array
def pic(zn,pos,look,fov=60,t0=None):
    t=t0 or dict(R=2.,S=9.,U=15.)[zn]
    def s(t):
        S=show.newS(t);S['zone']=zn;S['cam']=(A(pos,float),A(look,float),fov);S['shk']=0.
        S['K']=show.Kf(show.GD,t,.64,.0,0.) if zn!='S' else None;S['V']=show.Vf(show.VST,t,-.64,.0,0.) if zn!='S' else None;return S
    show.shot=s;im=show.frame(t,360,640,2).copy();cv2.putText(im,f'{zn} {pos}',(5,20),0,.45,(255,0,0),1);return im
if __name__=='__main__':
    L=[]
    for zn in 'RU':
        for p,l in(((0,-5,1.4),(0,0,1.2)),((5,0,1.4),(0,0,1.2)),((0,5 if zn=='U' else 1.6,1.4),(0,0,1.2)),((-5,0,1.4),(0,0,1.2)),((.1,-.6,6 if zn=='R' else 3.3),(0,0,0)),((0,-.8,.2),(0,.3,3)),((3.2,3.2,.4),(0,0,1.2)),((-3.2,2.0,2.6),(0,0,.8))):L.append(pic(zn,p,l))
    for p,l in(((5,-1.,-1.4),(-1.5,0,1.2)),((-1.4,-.1,1.6),(5,0,-1.2)),((3,-.3,4),(3.4,0,-1.5)),((3,-.3,-1.6),(2.4,0,3)),((6.8,0,-1.),(2,0,-.8)),((2,.5,1.),(3,-3,-.5)),((9.5,0,-1.4),(5,0,-1.)),((0,-3,1),(2,0,0))):L.append(pic('S',p,l))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+8]) for i in range(0,24,8)])[:,:,::-1],[1,88])
