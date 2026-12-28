# character check: look.py heads | turn  -> still/look_<mode>.jpg
import sys,time,numpy as np,cv2
from geo import *;from cast import *;import cast,rig
from visage import atlas,E,AT
def lt(**k):
    l=dict(key=(-.45,-.75,.70),keyc='#ffffff',shade='#ffffff',rim=(.8,.5,.4),rimc='#ffffff',rimk=.6,rim2=(-.8,.4,-.2),rim2c='#D8C7FF',rim2k=.3,foglo='#dfe4ea',foghi='#dfe4ea',fog=(50,90,0),focus=(0,0,1),shadow=2.2,pts=[]);l.update(k);return l
base=dict(HL=(.35,-.045,-.57),HR=(-.35,-.045,-.57),nL=(-1.,.25,0),nR=(1.,.25,0),kL='relax',kR='relax',FL=(.17,0,0),FR=(-.17,0,0),fyL=.30,fyR=-.30,eL=(.45,1.,-.2),eR=(-.45,1.,-.2),wt=1.)
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'turn';R=[]
    if mode=='heads':
        for i,k in enumerate(('smirk','laugh','angry','shock','talk','focus','grin','yell','strain','focus','focus','focus')):
            f=Frame();p=rig.pose(**base,yaw=(.0,.0,0.,.0,.0,0.,.35,-.35,.2,.9,-1.4,PI)[i],wind=A([0,0,0.]));G,L=BRANT[0].pose(p);[f.add(m) for m in L];z=G['hc'][2];R.append(draw(f,camera((0,-6,z+.02),(0,0,z-.02),5.6 if i<9 else 7),lt(focus=(0,0,z),shadow=.6),AT(k),480,600))
        n=6
    else:
        L_=[(BRANT[0],base)]+([(KRAG,kbase)] if 'KRAG' in globals() else [])
        for F_,b in L_:
            for y in(0,-.7,-PI/2,PI):f=Frame();G,L=F_.pose(rig.pose(**b,yaw=y,wind=A([0,.0,0])));[f.add(m) for m in L];R.append(draw(f,camera((0,-9,1.12),(0,0,1.10),15.4),lt(),AT('focus'),600,1066))
        n=4
    cv2.imwrite(f'still/look_{mode}.jpg',np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)])[:,:,::-1],[1,93])
