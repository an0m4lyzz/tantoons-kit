import sys,time,numpy as np,cv2
from geo import *;from cast import *;import cast,rig
def lt(**k):
    l=dict(key=(.45,-.7,.75),keyc='#ffffff',shade='#ffffff',rim=(-.8,.5,.2),rimc='#ff7a1e',rimk=.0,rim2=(.8,.4,-.2),rim2c='#8B5CF6',rim2k=0,foglo='#5a5f6c',foghi='#8b90a0',fog=(50,90,0),focus=(0,0,1),shadow=2.2,pts=[]);l.update(k);return l
base=dict(HL=(.30,-.06,-.44),HR=(-.30,-.06,-.44),FL=(.13,0,0),FR=(-.13,0,0),eL=(.45,1.,-.2),eR=(-.45,1.,-.2),wt=1.)
if __name__=='__main__':
    try:from faces import facetex
    except Exception:facetex=None
    tex=facetex() if facetex else np.full((1050,720,3),(242,210,189),np.uint8);R=[];mode=sys.argv[1] if len(sys.argv)>1 else 'turn'
    for who in('R','V'):
        for y in((0,-1.25,PI) if mode=='turn' else (0,.5,-.7)):
            f=Frame();p=rig.pose(**(base if who=='R' else dict(base,HL=(.46,-.08,-.60),HR=(-.46,-.08,-.60),FL=(.20,0,0),FR=(-.20,0,0))),yaw=y,wind=A([.05,.12,0]) if y==0 else A([0,.12,0]));t=time.time();G,L=(RIV[0,0] if who=='R' else VAR[0]).pose(p);[f.add(m) for m in L];t1=time.time()
            c=camera((0,-7,1.05 if mode=='turn' else (1.62 if who=='R' else 2.02)),(0,0,.95 if mode=='turn' and who=='R' else 1.2 if mode=='turn' else (1.60 if who=='R' else 2.0)),(17 if who=='R' else 22) if mode=='turn' else 5.4 if who=='R' else 8);im=draw(f,c,lt(),tex,720,1280);R.append(im);print(who,round(t1-t,3),round(time.time()-t1,3),sum(len(m.T) for m in L))
    cv2.imwrite('look.jpg',np.vstack([np.hstack(R[:3]),np.hstack(R[3:])])[:,:,::-1])
