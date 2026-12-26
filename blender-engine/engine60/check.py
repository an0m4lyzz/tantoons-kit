# motion check on every frame of the film: limb jumps inside a shot, over-stretched limbs, feet under the floor, cameras inside a pillar
from show import *
import show
J=[];ST2=[];ST=[];LO=[];CAMB=[];prev={};seg=lambda t:sum(t>=c-1e-6 for c in CUTS);faces=[]
for f in range(NF):
    t=hold(f/FPS+1e-6);S=dict();
    C.fr=Frame();C.F=C.fr.fx;S=shot(t);show.fix(S,t);p=A(S['cam'][0],float);sk=S['skip'];C.cam=camera(p,S['cam'][1],S['cam'][2],S['roll'])
    for (s,y) in PIL:
        if (s,y) in sk or (s==-1 and y==2.3 and t>3.7 and p[2]>1.3):continue
        if abs(p[0]-s*3.8)<.62 and abs(p[1]-y)<.62:CAMB.append(round(t,2))
    for nm,cfg in(('R',cast.RV),('V',cast.VK)):
        q=S[nm]
        if q is None:prev.pop(nm,None);continue
        if S.get('hide'+nm):continue
        rig.STR.clear();G=rig.body(cfg,dict(q));R_,T_=q['xf'];w=lambda v:R_@v+T_;st=max(rig.STR,default=1)
        if st>1.10:(ST if nm=='R' else ST2).append((round(t,2),nm,round(st,2)))
        k={'hL':w(G['L']['h']),'hR':w(G['R']['h']),'head':w(G['hc']),'fL':w(G['L']['sole']),'fR':w(G['R']['sole']),'eL':w(G['L']['el']),'eR':w(G['R']['el']),'kL':w(G['L']['kn']),'kR':w(G['R']['kn'])};root=k['head']*0+w(G['hip'])
        if nm in prev and prev[nm][0]==seg(t):
            for j,v in k.items():
                d=np.linalg.norm((v-root)-(prev[nm][1][j]-prev[nm][2]))
                if d>.17:J.append((round(t,2),nm,j,round(float(d),2)))
            d=np.linalg.norm(root-prev[nm][2])
            if d>.30:J.append((round(t,2),nm,'BODY',round(float(d),2)))
        m=min(k['fL'][2],k['fR'][2]);fl=0 if (nm=='R' or t<60.45) else .70
        if m<fl-.06 and not(nm=='V' and t>60.4):LO.append((round(t,2),nm,round(float(m),2)))
        prev[nm]=(seg(t),k,root)
def grp(L):
    o=[]
    for x in L:
        if o and x[1]==o[-1][1] and x[0]-o[-1][2]<.06:o[-1][2]=x[0];o[-1][3]=o[-1][3] if isinstance(x[-1],str) else max(o[-1][3],x[-1],key=abs)
        else:o.append([x[0],x[1],x[0],x[-1],x[2] if len(x)>3 else ''])
    return [f'{a:.2f}-{c:.2f} {b} {k} {d}' for a,b,c,d,k in o]
print('JUMPS',len(J),grp(J));print('STRETCH',grp(ST),grp(ST2));print('LOW',len(LO),grp(LO));print('CAM IN PILLAR',CAMB[:6],len(CAMB))
