# the character sheet: python model.py out.jpg
import sys,cv2,numpy as np,math
from geo import *;from cast import *;import cast,rig
from visage import AT
from look import lt,base
P=rig.pose
def mir(q):
    o=dict(q)
    for a,b in(('HL','HR'),('fL','fR'),('nL','nR'),('eL','eR')):
        f=lambda v:None if v is None else A(v,float)*A([-1,1,1]);o[a],o[b]=f(q[b]),f(q[a])
    for k in('twist','hyaw','side','hy','hr'):o[k]=-q[k]
    o['hip']=A(q['hip'],float)*A([-1,1,1]);return o
src=open('poses.py',encoding='utf-8').read().split('\n');exec('\n'.join(l for l in src[:60]))
W,H=520,900;R=[]
def full(F_,p,face,yaw,wind=(0,0,0),fov=13.2,z=.93,front=None,sh=0.):
    f=Frame();q=dict(p);q['yaw']=yaw;q['wind']=A(wind,float);q['wt']=1.;q['front']=front if front is not None else (1. if abs(yaw)<1.2 else 0.);G,L=F_.pose(q);[f.add(m) for m in L];lo=min(m.P[:,2].min() for m in L)
    return draw(f,camera((sh,-9,z+lo),(sh,0,z+lo),fov),lt(focus=(0,0,1)),AT(face),W,H,2)
def head(F_,k,y):
    f=Frame();q=rig.pose(**base,yaw=y,wind=A([0,0,0.]));q['front']=1.;G,L=F_.pose(q);[f.add(m) for m in L];z=G['hc'][2];return draw(f,camera((0,-6,z+.01),(0,0,z-.03),5.2),lt(focus=(0,0,z),shadow=.6),AT(k),W,560,2)
B=P(**base);row=[]
for F_,act in((KOVA[0],((GD,'focus',-.55,(.0,.10,0),0.),(LHH,'angry',-1.0,(.10,.12,0),-.28))),(VANE[1],((GD,'smirk',.75,(-.05,.14,0),0.),(RXH,'angry',1.15,(-.12,.16,.02),.08)))):
    row.append(np.hstack([full(F_,B,'focus',y) for y in(0,.75,PI/2,PI)]+[full(F_,p,fc,y,w,17.6,.80,None,sh) for p,fc,y,w,sh in act]))
fac=[np.hstack([head(F_,k,y) for k,y in(('focus',0),('smirk',.35),('laugh',-.3),('shock',0),('angry',.25),('yell',-.35))]) for F_ in(KOVA[0],VANE[1])]
im=np.vstack([row[0],fac[0],row[1],fac[1]])[:,:,::-1].copy()
for t,y in(('KOVA',60),('VANE',60+H+560)):cv2.putText(im,t,(24,y),cv2.FONT_HERSHEY_DUPLEX,1.6,(18,13,13),3,cv2.LINE_AA)
cv2.imwrite(sys.argv[1],im,[1,93]);print(im.shape)
