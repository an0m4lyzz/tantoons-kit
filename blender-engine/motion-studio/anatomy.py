#!/usr/bin/env python3
"""anatomy.py: is this a human body? Measures every joint of every fighter in every frame.

    python3 anatomy.py ../episodes/<name>            whole film
    python3 anatomy.py ../episodes/<name> --from 8 --to 12

Joint limits are the ordinary range of a fit adult plus a little, because anime pushes a pose but never breaks a bone:
elbow and knee fold, elbow and knee facing, shoulder reach-back, wrist bend and roll, ankle, neck, waist,
arms or legs inside the own body or inside the other fighter, balance on the deck, twitches (a limb that flips direction frame by frame).
Ink hit-stop frames are skipped."""
import sys,os,argparse,math
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('ep');ap.add_argument('--from',dest='a',type=float,default=0);ap.add_argument('--to',dest='b',type=float,default=1e9);ap.add_argument('--step',type=int,default=1);O=ap.parse_args()
__file__=os.path.abspath(__file__);E=os.path.abspath(O.ep);E=E if os.path.exists(E+'/show.py') else E+'/engine';os.chdir(E);sys.path.insert(0,E)
import show,post,rig;from fps import FPS,NF
from show import CUTS
sys.path.insert(1,os.path.dirname(os.path.abspath(__file__)))
from human import hinge,wristparts,sgn
from multiprocessing import Pool
show.BARE=1   # no scenery needed for measuring
nz=lambda v:v/(np.linalg.norm(v)+1e-9);D=math.degrees
ang=lambda a,b:D(math.acos(max(-1,min(1,float(nz(a)@nz(b))))))
def segd(a,b,c,d):   # closest distance between two segments
    u,v,w=b-a,d-c,a-c;A,B,C_,D_,E_=u@u,u@v,v@v,u@w,v@w;den=A*C_-B*B;s=np.clip((B*E_-C_*D_)/den,0,1) if den>1e-9 else 0.;t=np.clip((B*s+E_)/(C_+1e-9),0,1);s=np.clip((B*t-D_)/(A+1e-9),0,1);return float(np.linalg.norm(a+u*s-c-v*t))
def swing(u0,u):   # smallest turn that brings u0 onto u
    c=float(u0@u);k=np.cross(u0,u);s=np.linalg.norm(k)
    if s<1e-6:return np.eye(3)
    return rig_rot(k/s,math.atan2(s,c))
def rig_rot(a,t):K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def joints(G,p):
    o={};CM=G['CM'];HR=G['HMx'];X=CM.T@G['HM'];o['neck turn']=abs(D(math.atan2(-X[0,1],X[1,1])));o['neck nod']=D(math.asin(max(-1,min(1,X[2,1]))));o['neck tilt']=abs(D(math.atan2(-X[2,0],X[2,2])))
    Y=HR.T@CM;o['waist turn']=abs(D(math.atan2(-Y[0,1],Y[1,1])));o['waist bend']=D(math.asin(max(-1,min(1,Y[2,1]))));o['waist side']=abs(D(math.atan2(-Y[2,0],Y[2,2])))
    for s,L in((1,'L'),(-1,'R')):
        g=G[L];u=nz(g['el']-g['sh']);v=nz(g['h']-g['el']);fold=ang(u,v);o['elbow fold '+L]=fold
        ul=CM.T@u;vl=CM.T@v;o['shoulder back '+L]=D(math.asin(max(-1,min(1,ul[1])))) if ul[2]<.5 else 0.;o['elbow across '+L]=D(math.asin(max(-1,min(1,-s*ul[0]))))
        m,f0,q=hinge(CM,u,v,s);ro,fl,si=wristparts(v,g['f'],g['n'],m);o['forearm roll '+L]=abs(D(ro));o['wrist '+L]=abs(D(fl));o['wrist side '+L]=abs(D(si))
        if fold>25:w=nz(v-u*(u@v));o['shoulder roll '+L]=D(sgn(CM.T@f0,CM.T@w,ul)*s)
        th=nz(g['kn']-g['hj']);sh=nz(g['an']-g['kn']);o['knee fold '+L]=ang(th,sh);tl=HR.T@th;o['hip back '+L]=D(math.atan2(tl[1],-tl[2])) if tl[2]<0 else (0. if tl[1]<0 else 90.);o['hip lift '+L]=ang(tl,np.array([0,0,-1.]));o['hip out '+L]=D(math.asin(max(-1,min(1,s*tl[0]))))
        F=g['FM'];toe=F@np.array([0,-1.,0]);up=F@np.array([0,0,1.]);o['ankle '+L]=ang(toe,-sh)-90;o['ankle roll '+L]=abs(D(math.asin(max(-1,min(1,float(F[:,0]@sh))))))
        if o['knee fold '+L]>25:
            k=nz(g['kn']-(g['hj']+g['an'])/2);h=toe-sh*(toe@sh);k=k-sh*(k@sh);o['knee vs toes '+L]=ang(k,h) if np.linalg.norm(h)>.35 else 0.
    return o
LIM={'neck turn':(0,82),'neck nod':(-60,58),'neck tilt':(0,45),'waist turn':(0,62),'waist bend':(-45,80),'waist side':(0,38),'elbow fold':(0,150),'shoulder back':(-91,65),'elbow across':(-91,52),'shoulder roll':(-130,130),'forearm roll':(0,105),'wrist':(0,72),'wrist side':(0,35),'knee fold':(0,152),'hip back':(-181,40),'hip lift':(0,132),'hip out':(-35,62),'ankle':(-38,68),'ankle roll':(0,48),'knee vs toes':(0,65)}
def caps_(G,c):
    r={'body':(G['hip'],G['ch']-G['CM']@np.array([0,0,.06]),.125),'head':(G['hc']-G['HM']@np.array([0,0,.03]),G['hc']+G['HM']@np.array([0,0,.05]),.100)}
    for L in'LR':
        g=G[L];r['forearm'+L]=(g['el']+(g['h']-g['el'])*.35,g['h'],.042);r['hand'+L]=(g['h'],g['h']+nz(g['f'])*.09,.040);r['upperarm'+L]=(g['sh'],g['el'],.045);r['thigh'+L]=(g['hj']+(g['kn']-g['hj'])*.35,g['kn'],.070);r['shin'+L]=(g['kn'],g['an'],.050)
    return r
OWN=[(a+L,b) for L in'LR' for a in('forearm','hand') for b in('body','head')]+[(a+'L',b+'R') for a in('forearm','hand') for b in('forearm','hand')]+[('shinL','shinR'),('thighL','thighR'),('forearmL','upperarmR'),('forearmR','upperarmL'),('handL','upperarmR'),('handR','upperarmL')]+[(a+L,b+M) for L in'LR' for M in'LR' for a in('forearm','hand') for b in('thigh','shin')]
def one(f):
    t=f/FPS+1e-6;S,G=show.setf(t)[4:];o={}
    P={}
    for nm in'CZ':
        if G.get(nm) is None or S.get(nm) is None:continue
        g=G[nm];j=joints(g,S[nm]);c=caps_(g,show.CFG[nm]);P[nm]=c;hit=[]
        for a,b in OWN:
            d=c[a][2]+c[b][2]-segd(c[a][0],c[a][1],c[b][0],c[b][1]);lim={'body':.055,'head':.05}.get(b,.045)
            if 'thigh' in a+b and 'thigh' in a:lim=.075
            if d>lim:hit.append((f'{a} in own {b}',round(d,3)))
        q=.50*(g['hip']+g['ch'])/2+.08*g['hc']+sum(.05*(g[L]['sh']+g[L]['h'])/2+.16*(g[L]['kn']) for L in'LR');q=q/.92
        fe=[g[L]['sole'] for L in'LR'];o[nm]=dict(gr=nm in S['ground'],j=j,hit=hit,com=q,feet=fe,pt={k+L:np.array(g[L][k]) for L in'LR' for k in('h','el','kn','an')}|{'head':np.array(g['hc']),'chest':np.array(g['ch']),'hip':np.array(g['hip'])})
    if len(P)==2:
        x=[]
        for a,A_ in P['C'].items():
            for b,B_ in P['Z'].items():
                d=A_[2]+B_[2]-segd(A_[0],A_[1],B_[0],B_[1]);soft='hand' in a+b or 'forearm' in a+b
                if d>(.085 if soft else .10):x.append((f'Cole {a} in Zara {b}',round(d,3)))
        o['X']=x
    return f,o
seg=lambda f:sum(f/FPS+1e-6>=c-1e-6 for c in CUTS)
def group(L):   # (frame, who, what, size) -> stretches of time
    M={}
    for f,w,k,v in L:M.setdefault((w,k),[]).append((f,v))
    R=[]
    for (w,k),q in M.items():
        a=b=q[0][0];m=q[0][1]
        for f,v in q[1:]+[(10**9,0)]:
            if f-b>5*O.step or seg(f if f<1e9 else b)!=seg(b):R.append((a,b,w,k,m));a=f;m=v
            else:m=max(m,v,key=abs)
            b=f
    return sorted(R)
if __name__=='__main__':
    F=[f for f in range(max(0,round(O.a*FPS)),min(NF,round(min(O.b,1e6)*FPS)),O.step) if f not in post.INKF]
    with Pool() as p:R=p.map(one,F,20)
    B=[];H=[];X=[];T=[];BAL=[];N={'C':'Cole','Z':'Zara'};d=dict(R)
    for f,o in R:
        for nm in o:
            if nm=='X':X+=[(f,'both',a,v) for a,v in o['X']];continue
            for k,v in o[nm]['j'].items():
                kk=k[:-2] if k[-2:] in(' L',' R') else k;lo,hi=LIM[kk]
                if v<lo or v>hi:B.append((f,N[nm],k,round(v)))
            H+=[(f,N[nm],a,v) for a,v in o[nm]['hit']]
            fe=o[nm]['feet']
            if o[nm]['gr'] and max(q[2] for q in fe)<.04 and min(q[2] for q in fe)>-.1:
                xs=[q[0] for q in fe];c=o[nm]['com'][0];off=max(min(xs)-.16-c,c-max(xs)-.16)
                if off>.10:BAL.append((f,N[nm],'off balance',round(off,2)))
            if O.step==1 and all((f+i) in d and nm in d[f+i] and seg(f+i)==seg(f) for i in(-2,-1,1)):   # twitch: direction flips twice in a row
                for k,q in o[nm]['pt'].items():
                    bs=lambda i:d[f+i][nm]['pt'][k]-(d[f+i][nm]['pt']['chest'] if k not in('chest','hip') else 0);a,b,c=bs(-1)-bs(-2),bs(0)-bs(-1),bs(1)-bs(0);la,lb,lc=map(np.linalg.norm,(a,b,c))
                    if min(la,lb,lc)>.018 and a@b<-.5*la*lb and b@c<-.5*lb*lc:T.append((f,N[nm],'twitch '+k,round(float(lb),3)))
    for f,o in R:   # an elbow or knee that jumps while its hand or foot hardly moves: the joint flipped over
        if O.step!=1 or f-1 not in d or seg(f)!=seg(f-1):continue
        for nm in'CZ':
            if nm not in o or nm not in d[f-1]:continue
            for a,b in(('el','h'),('kn','an')):
                for S_ in'LR':
                    q=lambda k,i:d[i][nm]['pt'][k+S_]-d[i][nm]['pt']['hip'];u_=np.linalg.norm(q(a,f)-q(a,f-1));w_=np.linalg.norm(q(b,f)-q(b,f-1))
                    if u_>.07 and u_>1.8*w_+.03:T.append((f,N[nm],{'el':'elbow','kn':'knee'}[a]+' flips '+S_,round(float(u_),3)))
    n=0
    for ti,L in(('JOINT PAST ITS LIMIT (degrees)',B),('LIMB INSIDE OWN BODY (metres)',H),('BODIES INSIDE EACH OTHER (metres)',X),('OFF BALANCE',BAL),('TWITCH',T)):
        g=group(L);n+=len(g);print(f'\n{ti}: {len(g)}')
        for a,b,w,k,m in g:print(f'   {a/FPS:6.2f}-{b/FPS:5.2f}  shot {seg(a)+1 if CUTS[0]>0 else seg(a):2d}  {w:5s} {k:24s} {m}')
    print(f'\n{len(F)} frames, {n} findings.')
