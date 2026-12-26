from fxl import *
import sys;which=sys.argv[1];P=rig.pose;r.resolution_x,r.resolution_y,r.resolution_percentage=int(sys.argv[2]) if len(sys.argv)>2 else 1500,900,100
mood('noon');tl(key=(-.44,-.60,.68),keyc='#fffaf0',shade='#b0a4c4',rim=(.6,.7,.3),rimc='#fff0c8')
cfg,mt,fn=(rig.RJ,rig.RM,rig.renji) if which=='r' else (rig.KZ,rig.KZM,rig.kazen)
for i,(x,yw) in enumerate(((-1.15,0),(0,1.45),(1.15,pi))):
    c2=dict(cfg,name=cfg['name']+str(i));k=Show(c2,mt,fn);k.set(P(root=(x,0,0),yaw=yw,face=0 if which=='r' else 6,HL=(.33,-.03,-.545),HR=(-.33,-.03,-.545),FL=(.17,0,0),FR=(-.17,0,0)),.0042)
cam((.0,-6.2,1.0),(.0,0,.93),20);cambasis()
for x in(-1.15,0,1.15):blob(x,0,.30,.012)
for y_ in Y.values():y_.flush()
S.cycles.samples=10;shoot(f'/tmp/t_{which}.png')
cam((-1.0,-3.0,1.62),(-1.15,0,1.60),11);cambasis();r.resolution_x=760;r.resolution_y=640;shoot(f'/tmp/h_{which}.png')
cam((1.9,-2.6,1.75),(0,0,1.60),11);shoot(f'/tmp/h2_{which}.png')
