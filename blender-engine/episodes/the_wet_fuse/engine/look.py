# character check: look.py heads | turn | hands -> still/look_<mode>.jpg
import sys,time,numpy as np,cv2
from geo import *;from cast import *;import cast,rig
from visage import atlas,E,AT
def lt(**k):
    l=dict(key=(-.45,-.75,.70),keyc='#ffffff',shade='#ffffff',rim=(.8,.5,.4),rimc='#ffffff',rimk=.6,rim2=(-.8,.4,-.2),rim2c='#D8C7FF',rim2k=.3,foglo='#dfe4ea',foghi='#dfe4ea',fog=(50,90,0),focus=(0,0,1),shadow=2.2,pts=[]);l.update(k);return l
base=dict(HL=(.32,-.045,-.52),HR=(-.32,-.045,-.52),nL=(-1.,.25,0),nR=(1.,.25,0),kL='relax',kR='relax',FL=(.17,0,0),FR=(-.17,0,0),fyL=.30,fyR=-.30,eL=(.45,1.,-.2),eR=(-.45,1.,-.2),wt=1.)
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'turn';R=[]
    if mode=='heads':
        for F_ in(COLE[0],ZARA[0,0]):
            for i,k in enumerate(('focus','smirk','laugh','shock','angry','focus','focus','focus')):
                f=Frame();y=(.0,.45,-.45,0.,.0,.9,-1.4,PI)[i];p=rig.pose(**base,yaw=y,wind=A([0,0,0.]));p['front']=1. if abs(y)<1.2 else 0.;G,L=F_.pose(p);[f.add(m) for m in L];z=G['hc'][2];R.append(draw(f,camera((0,-6,z+.02),(0,0,z-.02),6.2),lt(focus=(0,0,z),shadow=.6),AT(k),480,600))
        n=4
    elif mode=='hands':
        for kd in((.25,1.75,3.4,3.6,1.),(.35,4.2,4.2,4.2,.45),'fist','open'):
            f=Frame();p=rig.pose(**{**base,**dict(HR=(-.10,-.42,.05),fR=(.1,-.2,1.),nR=(.9,-.4,.1),kR=kd)},yaw=.5,wind=A([0,0,0.]));G,L=ZARA[0,0].pose(p);[f.add(m) for m in L];h=G['R']['h'];R.append(draw(f,camera(h+A([-.5,-3.,.2]),h,9),lt(focus=h,shadow=.6),AT('focus'),480,600))
        n=4
    else:
        for F_ in(COLE[0],ZARA[0,0]):
            for y in(0,-PI/2,PI,-.7):f=Frame();G,L=F_.pose(rig.pose(**base,yaw=y,wind=A([0,.0,0])));[f.add(m) for m in L];R.append(draw(f,camera((0,-9,.98),(0,0,.96),13.6),lt(),AT('focus'),560,1000))
        n=8
    cv2.imwrite(f'still/look_{mode}.jpg',np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)])[:,:,::-1],[1,93])
