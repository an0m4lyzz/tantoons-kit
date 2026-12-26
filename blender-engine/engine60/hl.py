# head turntable under the film light: hl.py out.jpg [R|V] [face] [dmg]
import sys,cv2
from show import *
o,who=sys.argv[1],sys.argv[2];fc=sys.argv[3] if len(sys.argv)>3 else 'smirk';dm=int(sys.argv[4]) if len(sys.argv)>4 else 1;R=[]
for y in(0,.55,1.2,-.55,-1.2,pi):
    fr=Frame();C.fr=fr;C.F=fr.fx;p=fig(P(HL=(.30,-.06,-.44),HR=(-.30,-.06,-.44)) if who=='R' else W_STAND,0.,(0,0,0),y,wind=(.05,.08,.02));G,L=(RIV[0,min(dm,2)] if who=='R' else VAR[0]).pose(p);[fr.add(m) for m in L]
    z=G['hc'][2];cam=camera((0,-3.,z-.12),(0,0,z-.10),16 if who=='R' else 24);C.cam=cam;R.append(draw(fr,cam,light(cam,sh=0),facetex(EX[fc],dm),420,560,2))
cv2.imwrite(o,np.vstack([np.hstack(R[:3]),np.hstack(R[3:])])[:,:,::-1])
