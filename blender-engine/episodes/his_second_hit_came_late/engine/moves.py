# movement review by numbers, every 2nd frame: heads out of frame, frozen bodies, punches that miss, planted feet that slide in view
# python moves.py [a b]      WHO tells per shot who must be visible
import sys,json,numpy as np
from multiprocessing import Pool
from show import *
import show
WHO=json.load(open('who.json'))   # {"start of shot": "KV"}: whose head has to stay in the picture
HITP=json.load(open('contacts.json'))   # [time, attacker, hand joint, victim, victim point, max distance]
def proj(P):
    R,o=C.cam['R'],C.cam['pos'];d=R.T@(A(P,float)-o);z=-d[2];k=1/math.tan(C.cam['fov']/2)
    return None if z<.05 else (d[0]/z*k*16/9,d[1]/z*k)
def one(f):
    t=f/60+1e-6;global S_;S,G=show.setf(t)[4:];S_=S;o={}
    for nm in'KV':
        g=G[nm]
        if g is None or S[nm] is None:continue
        J=np.array([g['hc'],g['ch'],g['hip'],g['L']['h'],g['R']['h'],g['L']['el'],g['R']['el'],g['L']['kn'],g['R']['kn'],g['L']['sole'],g['R']['sole']],float);o[nm]=(J,[proj(p) for p in J])
    return f,o
if __name__=='__main__':
    a,b=(float(x) for x in (sys.argv[1:3] if len(sys.argv)>2 else (0,42)))
    with Pool(2) as p:R=dict(p.map(one,range(int(a*60),int(b*60),2),15))
    c=[0]+json.load(open('episode.json'))['cuts']+[42]
    for x,y in zip(c,c[1:]):
        if y<=a or x>=b:continue
        F=[f for f in sorted(R) if x-1e-6<=f/60<y-1e-6];who=WHO.get(f'{x:g}','')
        for nm in'KV':
            X=[(f,R[f][nm]) for f in F if nm in R[f]]
            if not X:
                if nm in who:print(f'{x:5.2f} {nm} NOT THERE')
                continue
            if nm in who:
                bad=[f/60 for f,(J,q) in X if q[0] is None or abs(q[0][0])>.98 or abs(q[0][1])>1.0]
                if bad:print(f'{x:5.2f} {nm} head out of frame {bad[0]:.2f}..{bad[-1]:.2f} ({len(bad)*2} frames)')
            v=[(f1/60,float(np.linalg.norm(A1[0]-A0[0],axis=1).max()*30)) for (f0,A0),(f1,A1) in zip(X,X[1:]) if f1-f0==2]
            best=st=0;cur=0;s0=0
            for t_,z in v:
                if z<.33:
                    if not cur:s0=t_
                    cur+=1
                    if cur>best:best,st=cur,s0
                else:cur=0
            if best/30>.42:print(f'{x:5.2f} {nm} still for {best/30:.2f} s from {st:.2f}')
    for t0,w,j,u,pt,mx in HITP:
        if not a<=t0<b:continue
        _,o=one(int(round(t0*60)));S,G=show.setf(t0+1e-6)[4:]
        h=A(G[w][j[0]][j[1:]] if j[0] in'LR' else G[w][j]);k=A(eval(pt,dict(g=G[u],A=A,np=np)));print(f'hit {t0:5.2f}: {np.linalg.norm(h-k):.2f} m',' ' if np.linalg.norm(h-k)<=mx else ' MISS')
