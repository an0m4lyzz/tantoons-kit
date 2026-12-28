# side by side with the user's expression sheet -> still/cmp.jpg   (top: sheet, bottom: ours)
from look import *
U=r'../refs/4dc66b5e-image.jpg'
def run(out='still/cmp.jpg',cols=((0,0,'smirk',-.22),(0,3,'shock',0.),(0,5,'focus',0.),(1,0,'smug',-.22),(1,3,'shock',0.),(1,5,'focus',0.))):
    S=cv2.imread(U)[:,:,::-1];h,w=S.shape[:2];sx=w/2576;T=[];B=[]
    for who,i,k,y in cols:
        cx=(256,670,1085,1492,1905,2320)[i] if who==0 else (262,680,1085,1495,1915,2320)[i];y0,y1=(215,695) if who==0 else (830,1330);c=S[int(y0*sx):int(y1*sx),int((cx-190)*sx):int((cx+190)*sx)];T.append(cv2.resize(c,(480,620),interpolation=cv2.INTER_AREA))
        F_,b=((KAEL[0],base),(VEX[1,0],vb))[who];f=Frame();p=rig.pose(**b,yaw=y,wind=A([0,0,0.]));G,L=F_.pose(p);[f.add(m) for m in L];z=G['hc'][2]
        B.append(draw(f,camera((0,-6,z+.02),(0,0,z-.01),5.7),lt(focus=(0,0,z),shadow=.6),AT(k),480,620))
    cv2.imwrite(out,np.vstack([np.hstack(T),np.hstack(B)])[:,:,::-1],[1,94])
if __name__=='__main__':run()
