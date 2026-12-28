# Krag's four overload stages, the visor's moods, and the undersuit under the shell -> still/stages.jpg
from look import *;from cast import KRAGB
R=[]
for F_,ck,ht,vz in((KRAG,0,0,(.3,0,0,0)),(KRAG,.06,.3,(0,1,1,0)),(KRAG,.36,.3,(1,0,1,0)),(KRAG,.70,.35,(.3,.5,1,0)),(KRAG,.80,.75,(0,1,1,0)),(KRAG,1.,1.,(0,1.2,1,0)),(KRAGB,1.,1.,(0,1.2,1,0))):
    for w in(0,):
        f=Frame();G,L=F_.pose({**rig.pose(**kbase,yaw=-.35),'crk':ck,'heat':ht,'vz':vz});[f.add(m) for m in L];z=G['ch'][2];R.append(draw(f,camera((0,-9,z+.0),(0,0,z-.10),12),lt(focus=(0,0,z),shadow=1.6),AT('focus'),370,740))
cv2.imwrite('still/stages.jpg',np.hstack(R)[:,:,::-1],[1,93])
