# character check: look.py turn | heads  -> still/look_<mode>.jpg
import sys,time,numpy as np,cv2
from geo import *;from cast import *;import cast,rig
from visage import atlas,E,AT
def lt(**k):
    l=dict(key=(-.45,-.75,.70),keyc='#ffffff',shade='#ffffff',rim=(-.8,.5,.4),rimc='#c9b8ff',rimk=.55,rim2=(.8,.4,-.2),rim2c='#8B5CF6',rim2k=0,foglo='#dfe4ea',foghi='#dfe4ea',fog=(50,90,0),focus=(0,0,1),shadow=2.2,pts=[]);l.update(k);return l
base=dict(HL=(.285,-.045,-.548),HR=(-.285,-.045,-.548),nL=(-1.,.25,0),nR=(1.,.25,0),kL=(.40,.50,.60,.75),kR=(.40,.50,.60,.75),FL=(.15,0,0),FR=(-.15,0,0),fyL=.30,fyR=-.30,eL=(.45,1.,-.2),eR=(-.45,1.,-.2),wt=1.)
vb=dict(base,HL=(.235,-.045,-.500),HR=(-.235,-.045,-.500),FL=(.14,0,0),FR=(-.14,0,0))
if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'turn';R=[]
    if mode=='turn':
        for F_,b in((KAEL[0],base),(VEX[1,0],vb)):
            for y in(0,-PI/2,PI):
                f=Frame();p=rig.pose(**b,yaw=y,wind=A([0,.0,0]));t=time.time();G,L=F_.pose(p);[f.add(m) for m in L];t1=time.time();im=draw(f,camera((0,-9,1.02),(0,0,1.0),13.6),lt(),AT('focus','smug'),720,1280);R.append(im);print(F_.cfg['name'],round(t1-t,3),round(time.time()-t1,3),sum(len(m.T) for m in L),'hip-to-crown',np.round(G['hc'][2]+F_.cfg['head'],3))
    else:
        for F_,b,ks,w in((KAEL[0],base,('smirk','laugh','angry','shock','talk','focus'),0),(VEX[1,0],vb,('smug','laugh','angry','shock','yell','focus'),1)):
            for i,k in enumerate(ks):
                f=Frame();p=rig.pose(**b,yaw=(-.30,.25,0.,.12,.38,0.)[i],wind=A([0,0,0.]));G,L=F_.pose(p);[f.add(m) for m in L];z=G['hc'][2];R.append(draw(f,camera((0,-6,z+.02),(0,0,z-.01),6.6),lt(focus=(0,0,z),shadow=.6),AT(k),480,640))
    n=len(R)//2;cv2.imwrite(f'still/look_{mode}.jpg',np.vstack([np.hstack(R[:n]),np.hstack(R[n:])])[:,:,::-1],[1,93])
