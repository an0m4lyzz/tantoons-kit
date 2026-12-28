# action-pose check in the episode's own light -> still/look_act.jpg
import sys
from look import *;from rig import sphere,tube
mat('t_floor','#262633','#161620',rim=.2);mat('t_core','#FFFFFF','#FFFFFF',em=1);mat('t_blue','#38BDF8','#38BDF8',em=1);mat('t_red','#FF1E42','#FF1E42',em=1);mat('t_lime','#A3E635','#A3E635',em=1)
def M_(vf,m,ink=0.,cast=False):v,f=vf;return Mesh(np.asarray(v,np.float32),tris(f),m,ink,False,None,cast=cast)
night=lambda **k:lt(**{**dict(key=(-.55,-.60,.70),keyc='#f4f0ff',shade='#a79fd6',rim=(-.75,.55,.55),rimc='#b9a6ff',rimk=.8,rim2=(.8,.45,-.1),rim2c='#7C3AED',rim2k=.6,foglo='#2E1065',foghi='#0E0A1F',fog=(9,60,.5),shadow=2.4),**k})
floor=lambda:M_(([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]),'t_floor')
def kael_surf():
    o=A([.02,-.50,.335]);return rig.pose(hip=(0,.20,-.46),hyaw=.10,hpit=.18,bend=.52,twist=-.10,side=.05,hp=-.34,hy=-.12,FL=(.50,-.16,0),FR=(-.46,.20,0),fyL=.55,fyR=-.75,knL=(.75,-1.,.1),knR=(-.85,-.8,.1),
        wL=o+A([.115,-.01,.375]),wR=o+A([-.115,-.03,.375]),fL=(-.15,-.75,-.45),fR=(.15,-.75,-.45),nL=(-.10,.1,-1.),nR=(.10,.1,-1.),kL=(.5,.45,.5,.6),kR=(.5,.45,.5,.6),eL=(1.,.35,.1),eR=(-1.,.35,.1),wind=A([.20,.34,.10]),wt=1.4),o
def vex_blast():
    return rig.pose(yaw=0.,hip=(0,.05,-.27),hyaw=-.25,hpit=.05,bend=.20,twist=.12,hp=-.10,hy=.10,FL=(.30,-.46,0),FR=(-.26,.52,0),fyL=.15,fyR=-1.0,knL=(.35,-1.,0),knR=(-.8,-.7,0),
        wL=A([.115,-.62,1.13]),wR=A([-.075,-.66,1.05]),fL=(.18,.12,1.),fR=(-.18,.12,1.),nL=(0,-1.,.05),nR=(0,-1.,.05),kL='open',kR='open',eL=(.7,.2,-.8),eR=(-.7,.2,-.8),wind=A([.10,.42,.06]),wt=2.2)
if __name__=='__main__':
    R=[];p,o=kael_surf()
    for cam in(camera((1.35,-3.6,.95),(.02,-.10,.62),33,-6),camera((-2.3,-2.5,1.35),(0,-.15,.62),33,5)):
        f=Frame();G,L=KAEL[0].pose(p);[f.add(m) for m in L];f.add(floor());f.add(M_(sphere(o,(.300,)*3,np.eye(3),24,36),'t_blue'));f.add(M_(sphere(o+nz(cam['pos']-o)*.10,(.235,)*3,np.eye(3),24,36),'t_core'))
        R.append(draw(f,cam,night(pts=[(o,'#38BDF8',1.3,.32)],focus=(0,0,.6)),AT('focus'),720,1280))
    p=vex_blast()
    for cam in(camera((-1.9,-3.1,.75),(0,-.15,.80),35,6),camera((1.9,-3.0,1.25),(0,-.12,.80),35,-5)):
        f=Frame();G,L=VEX[1,0].pose(p);[f.add(m) for m in L];f.add(floor());q=(G['L']['palm']+G['R']['palm'])/2
        R.append(draw(f,cam,night(pts=[(q+A([0,-.15,0]),'#FF1E42',1.1,.45)],focus=(0,0,.8)),AT('strain','yell'),720,1280))
    cv2.imwrite('still/look_act.jpg',np.hstack(R)[:,:,::-1],[1,93]);print('act ok')
