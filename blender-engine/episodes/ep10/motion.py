from story import *
CUT=[4.75,8.36,12.95,17.22,17.66,18.5,22.02,22.52,22.92,23.4,23.86,25.42,27.62,29.5,33.97,37.36,41.02,41.8,42.22,46.92,51.22]
seg=lambda t:sum(t>=c-1e-9 for c in CUT);prev={};J=[];LOW=[];ST=[];SL=[]
for f in range(1680):
    t=f/30+1e-6;s=scene(t)
    for nm,c,k in(('K',rig.K,'K'),('T',rig.T,'T')):
        p=s[k]
        if p is None:prev.pop(nm,None);continue
        p=dict(p);rig.STR.clear()
        if nm=='T':
            worldan(p)
            if p['anchor'] is None:prev.pop(nm,None);continue
            c_,ax,sd=rig.anchorM(p['anchor']);p['wL']=c_+ax*p['anchor'][3][0];p['wR']=c_+ax*p['anchor'][3][1]
        G=rig.body(c,p);st=max(rig.STR,default=1)
        if st>1.12:ST.append((round(t,2),nm,round(st,2)))
        q={'hL':G['L']['h'],'hR':G['R']['h'],'head':G['hc'],'fL':G['L']['sole'],'fR':G['R']['sole'],'eL':G['L']['el'],'eR':G['R']['el'],'kL':G['L']['kn'],'kR':G['R']['kn']};root=p['root']
        if nm in prev and prev[nm][0]==seg(t):
            for j,v in q.items():
                d=np.linalg.norm((v-root)-(prev[nm][1][j]-prev[nm][2]))
                if d>.27:J.append((round(t,2),nm,j,round(float(d),2)))
            for j in('fL','fR'):
                if v is not None and q[j][2]<.03 and prev[nm][1][j][2]<.03:
                    d=np.linalg.norm(q[j]-prev[nm][1][j])
                    if d>.06:SL.append((round(t,2),nm,j,round(float(d),2)))
        m=min(G['L']['sole'][2],G['R']['sole'][2],G['hc'][2]-c['head'])
        if m<-.05:LOW.append((round(t,2),nm,round(float(m),2)))
        prev[nm]=(seg(t),q,root)
print('JUMPS',len(J));print(J[:70]);print('STRETCH',len(ST),ST[::4][:40]);print('BELOW FLOOR',len(LOW),LOW[::5][:30]);print('SLIDES',len(SL),SL[::3][:50])
