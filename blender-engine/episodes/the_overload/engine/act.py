# action-pose and mood check -> still/look_act.jpg, still/look_krag.jpg
import sys
from look import *;from rig import sphere,tube
mat('t_floor','#E8C38E','#c79a63',rim=0)
def M_(vf,m,ink=0.,cast=False):v,f=vf;return Mesh(np.asarray(v,np.float32),tris(f),m,ink,False,None,cast=cast)
day=lambda **k:lt(**{**dict(key=(-.45,-.60,.85),keyc='#fff8ec',shade='#c9cdea',rim=(.75,.55,.55),rimc='#ffffff',rimk=.8,rim2=(-.8,.45,-.1),rim2c='#D8C7FF',rim2k=.5,foglo='#dcebf8',foghi='#8fc6ff',fog=(19,60,.2),shadow=3.),**k})
floor=lambda:M_(([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]),'t_floor')
PUNCH=dict(hip=(.0,-.06,-.22),hyaw=.42,hpit=.06,bend=.20,twist=.62,side=-.04,hy=-.55,hp=-.06,FL=(.30,.42,0),FR=(-.16,-.52,0),fyL=.95,fyR=.10,knL=(.8,-.7,0),knR=(-.2,-1.,0),HL=(.16,-.20,-.22),HR=(-.14,-.66,-.03),fL=(-.1,-.6,.7),fR=None,nL=(-1.,0,0),nR=(.1,0,-1.),kL='fist',kR='fist',eL=(.9,.6,-.6),eR=(-1.,.2,-.1),wind=(.06,.20,.03),wt=1.)
KSW=dict(hip=(0,.0,-.26),hyaw=-.15,hpit=.10,bend=.34,twist=-.15,hp=-.12,hy=.05,FL=(.52,-.22,0),FR=(-.50,.18,0),fyL=.45,fyR=-.75,knL=(.7,-1.,0),knR=(-.9,-.8,0),HL=(.52,-.30,.42),HR=(-.62,-.30,-.52),fL=(.1,-.3,1.),nL=(0,-1.,.1),nR=(1.,.1,0),kL='fist',kR='fist',eL=(1.,.5,-.2),eR=(-.9,.7,-.3),wt=1.,cen=1.1)
if __name__=='__main__':
    R=[]
    for F_,p,cam,fc,kw in((BRANT[0],PUNCH,((-1.6,-3.4,1.0),(0,-.25,.92),36,-3),'grin',{}),(BRANT[0],PUNCH,((2.6,-2.4,.7),(0,-.25,.95),36,3),'angry',{}),(KRAG,KSW,((-1.5,-4.6,.9),(0,-.1,1.25),38,3),'focus',dict(crk=.45,vz=(1.,0,1,0))),(KRAG,KSW,((3.2,-3.6,1.7),(0,-.1,1.2),38,-3),'focus',dict(crk=.9,vz=(0,1.,1,0)))):
        f=Frame();G,L=F_.pose({**rig.pose(**p),**kw});[f.add(m) for m in L];f.add(floor());R.append(draw(f,camera(*cam),day(focus=(0,0,1)),AT(fc),640,1138))
    cv2.imwrite('still/look_act.jpg',np.hstack(R)[:,:,::-1],[1,93]);R=[]
    for ck,vz,dn in((.06,(0,0,0,0),()),(.22,(.8,0,0,0),()),(.50,(1,0,1,0),()),(1.,(.0,1,1,0),())):
        f=Frame();G,L=KRAG.pose({**rig.pose(**kbase),'crk':ck,'vz':vz,'dent':dn});[f.add(m) for m in L];z=G['ch'][2];R.append(draw(f,camera((-.7,-6,z-.2),(0,0,z-.12),17),day(focus=(0,0,z)),AT('focus'),640,760))
    f=Frame();G,L=KRAG.pose({**rig.pose(**kbase),'dent':((0.,-.05,.085,2.),)});[f.add(m) for m in L];R.append(draw(f,camera((-2.2,-4.6,z-.2),(0,0,z-.15),18),day(focus=(0,0,z)),AT('focus'),640,760))
    cv2.imwrite('still/look_krag.jpg',np.hstack(R)[:,:,::-1],[1,93])
