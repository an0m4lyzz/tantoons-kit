# motion check on every frame of the film: limb jumps inside a shot, over-stretched limbs, feet under the floor, sliding planted feet, punches that miss
import sys
from show import *
import show,post
from multiprocessing import Pool
seg=lambda t:sum(t>=c-1e-6 for c in CUTS)
def one(f):
    t=f/FPS+1e-6;rig.STR.clear();S=show.setf(t)[4:];S,G=S;o={}
    for nm in'KV':
        g=G[nm]
        if g is None or S[nm] is None:continue
        rig.STR.clear();rig.body(show.CFG[nm],dict(S[nm]));st=max(rig.STR,default=1)
        o[nm]=(float(st),{k+L:np.array(g[L][k],float) for L in'LR' for k in('h','el','kn','sole')}|{'head':np.array(g['hc'],float),'hip':np.array(g['hip'],float)})
    return f,o
def grp(L):
    o={};r=[]
    for t,b,k,d in L:
        q=o.get((b,k))
        if q and t-q[1]<.06:q[1]=t;q[4]=max(q[4],d,key=abs)
        else:q=o[(b,k)]=[t,t,b,k,d];r.append(q)
    return [f'{a:.2f}-{c:.2f} {b} {k} {d}' for a,c,b,k,d in sorted(r)]
if __name__=='__main__':
    with Pool(2) as p:R=p.map(one,(range(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else range(NF)),30)
    J=[];ST=[];LO=[];SL=[];prev=None
    for f,o in R:
        t=round(f/FPS,2)
        if f in post.INKF:continue
        for nm,(st,k) in o.items():
            if st>1.10:ST.append((t,nm,'reach',round(st,2)))
            lo=min(k['soleL'][2],k['soleR'][2])
            if lo<-.05 and not(8<=t<11 or 36.7<t<40.5) :LO.append((t,nm,'floor',round(float(lo),2)))
            if prev and nm in prev[1] and seg(f/FPS)==seg(prev[0]/FPS) and f-prev[0]==1:
                p=prev[1][nm][1];lim=.17;db=k['hip']-p['hip']
                if np.linalg.norm(db)>.30:J.append((t,nm,'BODY',round(float(np.linalg.norm(db)),2)))
                for j in k:
                    d=float(np.linalg.norm(k[j]-p[j]-db))
                    if d>lim:J.append((t,nm,j,round(d,2)))
                for L in'LR':
                    a,b=k['sole'+L],p['sole'+L]
                    if a[2]<.03 and b[2]<.03 and not(8.0<=t<11.95) and np.linalg.norm((a-b)[:2])>.030:SL.append((t,nm,'slide'+L,round(float(np.linalg.norm((a-b)[:2])),3)))
        prev=(f,o)
    for n,L in(('JUMPS',J),('STRETCH',ST),('LOW',LO),('SLIDE',SL)):
        g=grp(L);print(n,len(L));[print('   ',x) for x in g]
