from show import *
from core import xfG
seg=lambda t:sum(t>=c-1e-9 for c in CUTS);prev={};J=[];LOW=[];ST=[]
for f in range(int(DUR*30)):
    t=f/30+1e-6;s=scene(t)
    for nm,c in(('R',rig.KR),('K',rig.SB)):
        p=s[nm]
        if p is None:prev.pop(nm,None);continue
        rig.STR.clear();G=rig.body(c,dict(p));xfG(G,*p['xf']);st=max(rig.STR,default=1)
        if st>1.14:ST.append((round(t,2),nm,round(st,2)))
        q={'hL':G['L']['h'],'hR':G['R']['h'],'head':G['hc'],'fL':G['L']['sole'],'fR':G['R']['sole'],'eL':G['L']['el'],'eR':G['R']['el'],'kL':G['L']['kn'],'kR':G['R']['kn']};root=p['xf'][1]
        if nm in prev and prev[nm][0]==seg(t):
            for j,v in q.items():
                d=np.linalg.norm((v-root)-(prev[nm][1][j]-prev[nm][2]))
                if d>.34*max(rate(t),.35) and not 35.6<t<42.0:J.append((round(t,2),nm,j,round(float(d),2)))
        m=min(G['L']['sole'][2],G['R']['sole'][2])
        if m-(s['gz'] if nm=='R' else 0)<-.05:LOW.append((round(t,2),nm,round(float(m),2)))
        prev[nm]=(seg(t),q,root)
print('JUMPS',len(J),J);print('STRETCH',len(ST),ST[::3][:40]);print('LOW',len(LOW),LOW[::4][:20])
