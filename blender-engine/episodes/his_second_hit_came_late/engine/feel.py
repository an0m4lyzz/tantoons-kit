# feel.py: does it move like a body? python3 feel.py [a b]  Per fighter, measured on every frame:
#  STATUE  all joints nearly still for longer than .12 s in a fight       HANG    a striking hand left stretched out after the blow
#  TIP     the weight is outside the feet while nothing is falling         SKATE   a planted foot slides
#  MARCH   a foot goes up and comes down almost where it was               SNAP    a hand, elbow, knee or head changes speed in one frame harder than muscles can
import sys,numpy as np
from multiprocessing import Pool
from show import *
import show,post
W8={'hip':.30,'ch':.30,'hc':.08,'kn':.12,'sole':.05,'h':.03,'el':.03}
def one(f):
    t=f/FPS+1e-6;S,G=show.setf(t)[4:];o={}
    for nm in'KV':
        g=G[nm]
        if g is None or S[nm] is None:continue
        j={'hip':g['hip'],'ch':g['ch'],'hc':g['hc']}
        for L in'LR':
            for k in('h','el','kn','sole','sh'):j[k+L]=g[L][k]
        o[nm]={k:np.array(v,float) for k,v in j.items()}
    return f,o
if __name__=='__main__':
    a,b=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (0,8.2);F=range(int(a*60),int(b*60))
    with Pool(2) as p:R=dict(p.map(one,F,20))
    seg=lambda f:sum(f/FPS+1e-6>=c for c in FCUTS);out=[]
    for nm in'KV':
        fs=[f for f in F if nm in R[f]];run=0;V={};hang={'L':0,'R':0}
        def end(f,run,kind,x=''):out.append((round((f-run)/60,2),round(f/60,2),nm,kind,x))
        for f in fs:
            if f-1 not in R or nm not in R[f-1] or seg(f)!=seg(f-1) or f in post.INKF or f-1 in post.INKF:
                if run>=8:end(f,run,'STATUE')
                run=0;continue
            p,q=R[f-1][nm],R[f][nm];keys=[k for k in q if k[:-1] in('h','el','kn') or k in('hc','ch','hip')]
            v={k:(q[k]-p[k])*60 for k in q};V[f]=v;sp=np.mean([np.linalg.norm(v[k]) for k in keys])
            if sp<.34:run+=1
            else:
                if run>=8:end(f,run,'STATUE')
                run=0
            for L in'LR':
                r=np.linalg.norm(q['h'+L]-q['sh'+L]);rv=np.linalg.norm(v['h'+L]-v['sh'+L])
                if r>.50 and rv<.5 and abs(q['h'+L][2]-q['sh'+L][2])<.22:hang[L]+=1
                else:
                    if hang[L]>=6:end(f,hang[L],'HANG','arm '+L)
                    hang[L]=0
                if q['sole'+L][2]<.03 and p['sole'+L][2]<.03 and np.linalg.norm(v['sole'+L][:2])>1.2:out.append((round(f/60,2),round(f/60,2),nm,'SKATE',L+' %.1f'%np.linalg.norm(v['sole'+L][:2])))
            if f-1 in V:
                for k in keys:
                    ac=np.linalg.norm(V[f][k]-V[f-1][k])*60
                    if ac>620:out.append((round(f/60,2),round(f/60,2),nm,'SNAP',f'{k} {ac:.0f}'))
        if run>=8:end(fs[-1],run,'STATUE')
        for f in fs:   # balance: two feet or one on the floor, hips not falling
            q=R[f][nm];com=sum(q[k]*w for k,w in W8.items() if k in q)+sum((q[k+'L']+q[k+'R'])/2*w for k,w in W8.items() if k+'L' in q);G_=[q['sole'+L] for L in'LR' if q['sole'+L][2]<.06]
            if not G_ or f not in V:continue
            c=com[:2]/sum(W8.values());A0=G_[0][:2];B0=G_[-1][:2];d=B0-A0;u=np.clip((c-A0)@d/(d@d+1e-9),0,1);e=np.linalg.norm(c-(A0+u*d))
            if e>.26 and np.linalg.norm(V[f]['hip'])<.8:out.append((round(f/60,2),round(f/60,2),nm,'TIP','%.2f m'%e))
        for L in'LR':   # steps that go nowhere
            up=None
            for f in fs:
                z=R[f][nm]['sole'+L][2]
                if up is None and z>.035 and f-1 in R and nm in R[f-1] and seg(f)==seg(f-1):up=f-1
                elif up is not None and (z<.02 or seg(f)!=seg(up)):
                    if seg(f)==seg(up):
                        d=np.linalg.norm((R[f][nm]['sole'+L]-R[up][nm]['sole'+L])[:2])
                        if d<.16:out.append((round(up/60,2),round(f/60,2),nm,'MARCH',L+' %.2f m'%d))
                    up=None
    m=[]
    for x in sorted(out,key=lambda x:(x[2],x[3],x[0])):
        if m and m[-1][2:4]==x[2:4] and x[0]-m[-1][1]<=.05 and x[3] in('TIP','SKATE','SNAP'):m[-1]=(m[-1][0],x[1],x[2],x[3],m[-1][4])
        else:m.append(x)
    for x in sorted(m):print('%.2f-%.2f'%x[:2],*x[2:])
    n={};[n.__setitem__(x[3],n.get(x[3],0)+1) for x in m];print('TOTAL',n)
