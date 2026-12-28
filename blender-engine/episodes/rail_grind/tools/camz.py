import sys;sys.path.insert(0,'.')
import show,numpy as np
A=np.array;o=[]
for f in range(290,2400):
    t=show.hold(f/60)
    try:S=show.shot(t)
    except Exception as e:print('skip',f,e);break
    pos,look,_=S['cam'];pos=A(pos,float);d=np.linalg.norm(A(look,float)-pos);sh,_r=show.shake(t);z=(pos+sh*min(1.6,d/4)*S['shk'])[2]
    if z<.12:o.append((f,round(float(pos[2]),2),round(float(z),2)))
print(len(o),'frames below 0.12 m:',o)
