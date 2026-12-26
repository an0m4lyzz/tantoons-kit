# THE HEAVY CROWN. shot(t) -> who stands where, camera, light, state of the vault, effects. Pure time in, picture out: any frame rate works.
import json,os,sys
from fx import *;import fx
from world import *
from cast import *;import cast
from faces import facetex,E as EX,mixf
from fps import FPS,DUR,NF
rig=cast.rig;P=rig.pose
TALK=json.load(open(HERE+'/audio/talk.json')) if os.path.exists(HERE+'/audio/talk.json') else None
CUTS=[2.47,2.95,3.62,4.90,6.05,8.10,9.50,10.65,12.62,15.00,18.50,20.00,21.55,22.25,23.50,25.02,26.90,28.00,30.40,32.40,34.00,37.15,40.00,41.15,43.60,46.00,49.40,52.00,53.10,54.52,56.55,57.60,57.80,58.00,58.46,58.82,59.25,60.35,63.00,65.55]
# world clock for wind, sparks and plume: slows down in the slow-motion beats
RT_=[(0,1.),(.06,1.),(.12,.16),(1.74,.16),(1.84,1.),(2.54,1.2),(2.58,.1),(2.64,1.2),(18.42,1.1),(18.52,.15),(19.9,.15),(20.05,.5),(21.4,.5),(21.5,1.),(41.1,1.2),(41.2,.22),(43.2,.22),(43.6,1.),(54.5,1.),(54.95,.8),(55.0,.2),(56.4,.2),(56.55,1.),(57.6,1.),(57.61,.0),(58.0,.0),(58.01,1.4),(59.19,1.4),(59.2,.0),(59.25,.0),(59.27,1.),(60.45,1.),(60.55,.35),(61.6,.35),(61.9,1.),(68,1.)]
_ts=np.arange(0,DUR+1,1/480);_cw=np.cumsum(np.interp(_ts,[a for a,_ in RT_],[b for _,b in RT_]))/480;clock=lambda t:float(np.interp(t,_ts,_cw));rate=lambda t:float(np.interp(t,[a for a,_ in RT_],[b for _,b in RT_]))
SHK=[(0.,.14),(2.60,.22),(3.66,.36),(5.28,.05),(5.66,.05),(7.30,.55),(8.62,.05),(9.10,.05),(11.02,.06),(18.5,.12),(21.5,.14),(23.78,.14),(24.20,.14),(24.62,.40),(29.5,.10),(30.98,.10),(32.80,.10),(33.42,.12),(34.95,.34),(42.25,.12),(44.2,.07),(44.75,.08),(45.3,.09),(52.45,.18),(55.0,.18),(58.02,.42),(59.25,.60),(60.45,.62),(61.42,.16)]
nse=lambda t,s:math.sin(t*37.1+s)*.6+math.sin(t*61.7+s*2.3)*.4
def shake(t):
    if 57.6<=t<58.0:return A([0,0,0.]),0.
    a=sum(k*pulse(t,q,6.5) for q,k in SHK);h=.015;return A([nse(t,1)*a+h*math.sin(t*2.3)+h*.5*math.sin(t*5.1+1),nse(t,2)*a*.5,nse(t,3)*a+h*math.sin(t*1.9+2)+h*.4*math.sin(t*4.3)]),nse(t,4)*a*9+.45*math.sin(t*1.3)+.12*math.sin(t*3.7+1)
# ---- easing and keys
def eo(t,a,b,p=3):return 1-(1-cl((t-a)/(b-a)))**p
def ei(t,a,b,p=3):return cl((t-a)/(b-a))**p
def bk(t,a,b,s=1.5):x=cl((t-a)/(b-a))-1;return 1+(s+1)*x**3+s*x*x
def smr(t,a,b):x=cl((t-a)/(b-a));return x*x*x*(x*(6*x-15)+10)
def ain(t,a,b,s=1.15):x=cl((t-a)/(b-a));return x*x*((s+1)*x-s)   # strike: dips back a little first, then snaps
EZ=dict(s=sm,r=smr,o=eo,i=ain,b=bk,l=lambda t,a,b:cl((t-a)/(b-a)),h=lambda t,a,b:float(t>=b))
def kf(t,K):   # [(time,value[,ease into this key])]
    if t<=K[0][0]:return A(K[0][1],float)
    for a,b in zip(K,K[1:]):
        if t<b[0]:u=EZ[b[2] if len(b)>2 else 's'](t,a[0],b[0]);return A(a[1],float)*(1-u)+A(b[1],float)*u
    return A(K[-1][1],float)
def mixp(a,b,u):   # like rig.mix, but lets the ease overshoot a little
    if u==0:return dict(a)
    if u==1:return dict(b)
    o={}
    for k in a:x,y=a[k],b[k];o[k]=(x if u<.5 else y) if isinstance(x,(str,type(None),int)) or isinstance(y,(str,type(None))) else x+(y-x)*u
    return o
_FT=('HL','HR','bend','twist','side','hy','hp','hr')
def pk(t,K):   # pose keys. Every fast arrival ('i') carries its speed into a 2-3 frame overshoot that settles: weight, not a dead stop
    if t<=K[0][0]:return dict(K[0][1])
    for i,(a,b) in enumerate(zip(K,K[1:])):
        if t<b[0]:o=mixp(a[1],b[1],EZ[b[2] if len(b)>2 else 's'](t,a[0],b[0]));break
    else:o=dict(K[-1][1]);i=len(K)-1
    for j in range(max(1,i-1),min(len(K),i+2)):
        if len(K[j])>2 and K[j][2]=='i':
            dt=t-K[j][0]
            if 0<=dt<.34:
                g=min(20.,4.15/(K[j][0]-K[j-1][0]))*math.exp(-dt*17)*math.sin(dt*38)/38
                for f in _FT:o[f]=o[f]+(K[j][1][f]-K[j-1][1][f])*g
    return o
def V_(b,**k):o=dict(b);o.update({a:(A(v,float) if isinstance(v,(tuple,list)) else v) for a,v in k.items()});return o
lp=lambda a,b,u:A(a,float)*(1-u)+A(b,float)*u
yw=lambda dx,dy:math.atan2(dx,-dy)
def wnd(t,x,y,z,g=.35):w=clock(t);return A([x*(1+g*math.sin(w*9.1)+.5*g*math.sin(w*15.7+1)),y*(1+g*math.sin(w*8.3+2)),z+.05*math.sin(w*11+.5)])
def fig(p,t,pos,yaw=0.,M=None,wind=(.06,.10,.02),c=None):   # yaw: he looks towards (sin yaw,-cos yaw). M: extra turn about the body centre c, which then sits at pos
    R=RZ(yaw) if M is None else M@RZ(yaw);p=dict(p);T=A(pos,float)
    if c is not None:T=T-R@A(c,float)
    p['xf']=(R,T);p['wt']=clock(t)*13.;p['wind']=R.T@wnd(t,*wind);return p
def reach(p,L,w):R,T=p['xf'];p['w'+L]=R.T@(A(w,float)-T);return p   # wrist at a point in the world
def grip(p,L,b,f):   # fist closed round a shaft; b: world direction of the thumb, f: where the fingers point
    R,_=p['xf'];b=nz(R.T@A(b,float));f=nz(R.T@A(f,float));f=nz(f-b*(f@b));p['f'+L]=f;p['n'+L]=np.cross(b,f) if L=='L' else np.cross(f,b);return p
from scipy.spatial.transform import Rotation as _Ro,Slerp as _Sl
def blendx(a,b,u,c=(0,0,.98)):   # glide from one placement to another, turning about the body centre: no pops
    if u<=0:return a
    if u>=1:return b
    c=A(c,float);R=_Sl([0,1],_Ro.from_matrix(np.stack([a[0],b[0]])))(u).as_matrix();return R,lp(a[0]@c+a[1],b[0]@c+b[1],u)-R@c
def breathe(p,t,k=1.,sp=2.4):b=math.sin(t*sp)*.016*k;p=dict(p);p['bend']=p['bend']+b;p['hp']=p['hp']-b*.7;p['HL']=p['HL']+A([.004*k*math.sin(t*sp),0,.010*k*math.sin(t*sp+.6)]);p['HR']=p['HR']+A([-.004*k*math.sin(t*sp),0,.010*k*math.sin(t*sp+.4)]);p['hip']=p['hip']+A([.006*k*math.sin(t*sp*.5),0,-.006*k*math.sin(t*sp)]);return p
def stride(ph,A_=.50,H=.27,w=.085):   # one leg pair of a run; ph grows by pi per step
    o=[]
    for s,q in((1,ph),(-1,ph+pi)):c_,s_=math.cos(q),math.sin(q);z=H*max(0,s_)**.9+(H*.9*max(0,s_)*max(0,c_))+(.22*max(0,c_) if w<.15 else .02*max(0,c_));o.append((A([s*w,A_*c_-.04,z]),.9*max(0,c_)*(1 if s_>0 else .55)-.25*max(0,-c_)*max(0,s_)))
    return o
def run(ph,lean=.45,**k):
    (fl_,pl),(fr_,pr)=stride(ph);c_=math.cos(ph);b=dict(FL=fl_,FR=fr_,fpL=pl,fpR=pr,fyL=.08,fyR=-.08,hip=(0,-.05,-.15+.05*abs(math.sin(ph))),tilt=lean*.45,bend=lean*.5,twist=.30*c_,hy=-.05*c_,hp=-lean*.75,HL=(.27,.02-.30*c_,-.22-.05*c_),HR=(-.27,.02+.30*c_,-.22+.05*c_),kL='fist',kR='fist',eL=(.6,1.,-.3),eR=(-.6,1.,-.3),knL=(.12,-1,.1),knR=(-.12,-1,.1),root=(0,0,.115*min(1,lean/.55)));b.update(k);return P(**b)
def walk(ph,A_=.36,H=.16,**k):   # the warden's walk: slow, heavy, weight rolling from hip to hip
    (fl_,pl),(fr_,pr)=stride(ph,A_,H,.20);c_,s_=math.cos(ph),math.sin(ph);b=dict(FL=fl_,FR=fr_,fpL=pl*.6,fpR=pr*.6,fyL=.22,fyR=-.22,hip=(-.05*s_,0,-.11+.03*abs(s_)),hroll=.05*s_,bend=.10,side=-.06*s_,twist=.20*c_,hy=-.10*c_,hp=.08,HL=(.50,-.04+.16*c_,-.50),HR=(-.50,-.04-.16*c_,-.50),kL='fist',kR='fist',eL=(1.,.6,-.2),eR=(-1.,.6,-.2),knL=(.22,-1,0),knR=(-.22,-1,0));b.update(k);return P(**b)
# ---- stock poses. Never square to the lens: hips shifted, shoulders turned, head leading
R_GUARD=P(FL=(.15,-.32,0),FR=(-.17,.30,0),fyL=.10,fyR=-.60,fpR=.35,hip=(.02,0,-.17),hroll=.05,bend=.24,twist=-.42,side=.05,hy=.34,hp=-.16,HL=(.15,-.40,-.06),HR=(-.30,-.16,-.20),kL='fist',kR='fist',eL=(.8,.5,-.9),eR=(-.9,.7,-.4),knL=(.30,-1,0),knR=(-.55,-1,0),dgL=1,dgR=1)
R_KNEEL=P(FL=(.20,-.34,0),FR=(-.17,.36,.02),fpR=1.0,fyL=.10,fyR=-.10,hip=(-.02,.03,-.46),hroll=-.05,bend=.52,twist=.16,side=.08,hp=-.12,hy=-.12,HL=(.32,-.28,-.36),HR=(-.36,-.18,-.44),kL='fist',kR='fist',eL=(.9,.5,.1),eR=(-.9,.5,.1),knL=(.35,-1,.3),knR=(-.25,-1,-.5),dgL=1,dgR=1)
R_FOURS=P(FL=(.20,-.10,.0),FR=(-.18,.50,.03),fpL=.5,fpR=1.1,hip=(.02,.20,-.40),hpit=.80,bend=.75,twist=.16,side=.08,hp=-.80,hy=.08,HL=(.24,-.28,-.40),HR=(-.26,-.22,-.42),kL='fist',kR='fist',eL=(1.,.4,.2),eR=(-1.,.4,.2),knL=(.55,-1,.2),knR=(-.35,-1,-.6))
R_THROWN=P(FL=(.20,-.50,.14),FR=(-.16,-.26,.36),hip=(0,.10,-.10),bend=.62,twist=.18,side=.10,hp=.18,hr=.12,HL=(.40,-.44,.10),HR=(-.42,-.34,.20),kL='claw',kR='claw',fpL=-.3,fpR=.4,knL=(.4,-1,.3),knR=(-.4,-1,.3),eL=(1.,.5,-.2),eR=(-1.,.5,-.2))
def flail(q,t,k=1.):
    q=dict(q);w=t;q['HL']=q['HL']+A([.04*math.sin(w*17),.06*math.sin(w*13),.08*math.sin(w*15)])*k;q['HR']=q['HR']+A([.04*math.sin(w*16+2),.06*math.sin(w*14+1),.08*math.sin(w*15+2)])*k;q['FL']=q['FL']+A([0,.05*math.sin(w*12),.06*math.sin(w*13)])*k;q['FR']=q['FR']-A([0,.05*math.sin(w*12),.06*math.sin(w*13)])*k;return q
W_STAND=P(FL=(.24,-.14,0),FR=(-.24,.16,0),fyL=.28,fyR=-.42,hip=(-.05,0,-.075),hroll=-.045,bend=.04,twist=-.24,side=.07,hy=.18,hp=.10,HL=(.50,-.06,-.52),HR=(-.50,-.08,-.52),kL='fist',kR='fist',eL=(1.,.6,-.2),eR=(-1.,.6,-.2),knL=(.3,-1,0),knR=(-.4,-1,0))
W_BRAWL=P(FL=(.26,-.38,0),FR=(-.28,.36,0),fyL=.12,fyR=-.62,fpR=.12,hip=(.03,-.02,-.20),hroll=.05,bend=.24,twist=-.46,side=.05,hy=.38,hp=.02,HL=(.22,-.56,-.08),HR=(-.36,-.34,-.10),kL='fist',kR='fist',eL=(1.,.3,-.9),eR=(-1.,.4,-.8),knL=(.30,-1,0),knR=(-.55,-1,0))
# ---- light
def light(cam,side=-1,key=1.,rim='#ff7a1e',rk=.95,r2='#ff5a10',r2k=.55,shade='#ffffff',lo='#8a3c16',hi='#17151e',fog=(6,30,.88),focus=None,sh=5.,pts=(),keyc='#ffffff',up=.42):
    M=cam['R'];r,u,b=M[:,0],M[:,1],M[:,2];return dict(key=r*.46*side+A([0,0,1.])*up+u*.12+b*.80,keyc=lin(keyc)*key,shade=shade,rim=-r*.75*side+A([0,0,1.])*.30-b*.55,rimc=rim,rimk=rk,rim2=r*.55*side-A([0,0,1.])*.55-b*.45,rim2c=r2,rim2k=r2k,foglo=lo,foghi=hi,fog=fog,focus=cam['look'] if focus is None else focus,shadow=sh,pts=list(pts),inkw=.0046,inkb=.0004)
# ---- Riven's face: expression keys, blinks, look, mouth from the recorded voice
FK=[(0,'angry'),(1.86,'shock'),(2.40,'shock'),(2.60,'pain'),(4.5,'pain'),(5.05,'strain'),(6.0,'pant'),(8.2,'shock'),(9.6,'strain'),(12.4,'focus'),(12.72,'snarl'),(14.42,'focus'),(14.9,'angry'),(18.46,'shock'),(20.0,'shock'),(20.6,'strain'),(21.5,'shock'),(22.5,'strain'),(23.3,'pain'),(24.95,'pant'),(25.12,'snarl'),(27.50,'focus'),(27.9,'smirk'),(28.2,'angry'),(31.6,'focus'),(32.5,'strain'),(33.6,'angry'),(36.4,'focus'),(38.0,'angry'),(41.0,'strain'),(42.6,'focus'),(46.2,'pant'),(48.05,'cocky'),(51.95,'focus'),(52.2,'strain'),(53.0,'angry'),(54.6,'focus'),(58.2,'shock'),(60.0,'focus'),(65.5,'exhale'),(66.7,'cocky')]
BLK=[6.95,12.55,13.9,26.2,33.1,38.9,47.4,49.75,65.9,66.8]
# ---- lip-sync: every phoneme of Riven's lines has its own mouth, timed inside the recorded word
_PH=dict(big='B IH G',mistake='M IH S T EY K',tin='T IH N',can='K AE N',fine='F AY N',then='DH EH N',i='AY',wont='W OW N T',use='Y UW Z',mine='M AY N',you='Y UW',dropped='D R AA P T',this='DH IH S')
_SH=dict(M=(.58,0,0),B=(.58,0,0),P=(.56,0,0),F=(.66,.12,1),V=(.66,.12,1),S=(.86,.24,1),Z=(.84,.24,1),T=(.80,.22,1),D=(.76,.24,1),N=(.74,.20,0),G=(.74,.28,0),K=(.78,.32,0),DH=(.70,.22,0),R=(.50,.30,0),W=(.36,.18,0),Y=(.80,.24,0),IH=(.88,.44,0),EH=(.86,.56,0),EY=(1.0,.46,0),AE=(.96,.60,0),AA=(.74,.72,0),AY=(.86,.70,0),OW=(.44,.62,0),UW=(.36,.34,0))
VIS=[];STR=[]
if os.path.exists(HERE+'/audio/words.json'):
    for w_ in json.load(open(HERE+'/audio/words.json')):
        if w_['seg'] not in('tin','mine','this'):continue
        k=''.join(c for c in w_['w'].lower() if c.isalpha());p_=_PH[k].split();wt_=[2.6 if x in('AY','AE','AA','OW','EY') else 2. if x in('IH','EH','UW') else 1. for x in p_];d_=(w_['e']-w_['s'])/sum(wt_);x0=w_['s']
        for x,q in zip(p_,wt_):
            VIS.append((x0+d_*q*.5,_SH[x]))
            if x=='AY':VIS.append((x0+d_*q*.88,(.98,.40,0)))
            if k in('tin','can','mine','dropped') and q>=2:STR.append(x0+d_*q*.30)
            x0+=d_*q
        VIS.append((w_['e'],None))
def accent(t):   # sharp little nod and brow drop on the stressed words
    return max([0.]+[min(1.,(t-a+.05)/.05)*(1 if t<a else math.exp(-(t-a)*11)) for a in STR if t>=a-.05])
def viseme(t):
    pr=nx=None
    for a,s_ in VIS:
        if a<=t:pr=(a,s_)
        else:nx=(a,s_);break
    if pr is None or nx is None:
        return None if not (nx and nx[1] and nx[0]-t<.07) else (nx[1],1-(nx[0]-t)/.07)
    a,b=pr[1],nx[1];g=nx[0]-pr[0]
    if a is None:return (b,max(0.,1-(nx[0]-t)/.07)) if b and nx[0]-t<.07 else None
    if b is None:return (a,1-sm(t,pr[0],min(nx[0]+.02,pr[0]+max(.09,g))))
    u=sm(t,pr[0]+g*.18,pr[0]+g*.82);return (tuple(x*(1-u)+y*u for x,y in zip(a,b)),1.)
def facep(t):
    i=max(j for j,(a,_) in enumerate(FK) if t>=a);f=dict(EX[FK[i][1]])
    if i and t-FK[i][0]<.14:f=mixf(EX[FK[i-1][1]],f,sm(t,FK[i][0],FK[i][0]+.14))
    for b in BLK:
        d=abs(t-b)
        if d<.075:f['eo']*=max(.0,(d/.075)**1.5)
    f['lk']+=.12*math.sin(t*.9)*(1 if f['eo']<1 else .3);v=viseme(t);n=min(int(t*FPS),len(TALK['env'])-1)
    if v:
        (mw,mo,te),k=v;e=.70+.42*TALK['env'][n];mo=mo*e if mo>.03 else 0.;f['mw']=f['mw']*(1-k)+(.30*f['mw']+.70*mw)*k;f['mo']=f['mo']*(1-k)+mo*k;f['te']=te if k>.5 else f['te'];f['cr']=f['cr']*(1-.55*k);f['cl']-=.12*k;f['sk']=f['sk']*(1-.4*k)
    c=accent(t)
    if c>0:f['by']+=.40*c;f['ba']+=.35*c;f['sq']+=.25*c;f['eo']*=1-.22*c;f['fu']=max(f['fu'],c);f['mo']*=1+.12*c
    if f['mo']<=.12 and not v and f['te']>.5 and f['mo']<.05:f['te']=0
    return f
def dmgR(t):return 0 if t<3.66 else 1 if t<46 else 2   # clean, soot after the pillar, heavy dust and loose hair in the last act
def soot(t):return 0 if t<3.66 else 1 if t<24.62 else 2 if t<46 else 3
SWA=-.36;SWZ=.98   # the planted greatsword: flat side to the lens, sunk to the hilt side of the blade
exec(open(HERE+'/shots_a.py').read());exec(open(HERE+'/shots_b.py').read());exec(open(HERE+'/shots_c.py').read())
def shot(t):
    S=dict(R=None,V=None,pa='whole' if t<3.66 else 'broken',pb='whole' if t<24.62 else 'cracked',th='whole' if t<60.45 else 'broken',sword=None,fx=lambda *a:None,roll=0.,skip=(),light={},torn=int(t>=21.55),dR=dmgR(t),dV=int(t>=45.9),side=-1,wk=1.,dim=0.)
    (part1 if t<28. else part2)(t,S);return S
def wedge(t):return None
HOLD=()   # filled in by post.py: the picture freezes inside every hit-stop
def hold(t):
    for a,b in HOLD:
        if a<=t+1e-6<b:return a
    return t
def plant(p,c):   # no foot ever sinks into the stone: lift the ankle by exactly what it is short
    if p is None:return
    R,T=p['xf'];G=rig.body(c,dict(p))
    for L in'LR':
        d=-.015-(R@G[L]['sole']+T)[2]
        if d>0:p['F'+L]=A(p['F'+L],float)+R.T@A([0,0,d])
def sockets(p,c,air):   # arms keep their real length: pinned hands pull the whole body in, free hands simply reach less far
    if p is None:return
    R,T=p['xf'];G=rig.body(c,dict(p));m=(c['ua']+c['fa'])*1.05;mv=A([0,0,0.]);n=0
    for L in'LR':
        sh=G[L]['sh'];h=G[L]['h'];v=h-sh;l=np.linalg.norm(v)
        if l<=m:continue
        if p.get('w'+L) is None:p['H'+L]=A(p['H'+L],float)-G['CM'].T@(v*(1-m/l))
        else:
            d=R@(v*(1-m/l))
            if np.linalg.norm(d)>np.linalg.norm(mv):mv=d
    if np.linalg.norm(mv)>1e-4:
        if not air:mv=mv*A([1.15,1.15,1. if mv[2]<0 else 0.])
        for L in'LR':
            if p.get('w'+L) is not None:p['w'+L]=A(p['w'+L],float)-R.T@mv
        p['xf']=(R,T+mv)
def fix(S,t):
    for nm,c in(('R',cast.RV),('V',cast.VK)):
        air=(nm=='R' and (t<2.1 or 22.75<t<23.5));sockets(S[nm],c,air);sockets(S[nm],c,air);plant(S[nm],c)
def setf(t):
    t=hold(t);C.t=t
    fr=Frame();C.fr=fr;C.F=fr.fx;S=shot(t);fix(S,t);pos,look,fov=S['cam'];pos=A(pos,float);look=A(look,float);d=np.linalg.norm(look-pos);sh,rs=shake(t);k=min(1.4,d/4)*S.get('shk',1.);cam=camera(pos+sh*k,look+sh*k*.75,fov,S['roll']+rs*S.get('shk',1.));C.cam=cam;world(fr,S['pa'],S['pb'],S['th'],S['skip']);G={'R':None,'V':None};w=clock(t)
    for nm_,(hot_,dm_) in zip(('eye','eyec'),_EY):MT[MN[nm_]][:3]=hot_*(1-S['dim'])+dm_*S['dim']
    if S['R'] is not None:
        p=S['R'];ac_=accent(t)
        if ac_>0:p['hp']=p['hp']-.12*ac_;p['hy']=p['hy']+.05*ac_
        GR,L=RIV[S['torn'],S['dR']].pose(p);G['R']=GR
        if not S.get('hideR'):
            for m in L:fr.add(m)
            for s in'LR':
                k_=int(p['dg'+s]);kind='half' if s=='R' and t>=21.5 else 'full'
                if k_:g=GR[s];M=fistframe(g);z=nz(M[:,2]*.80*k_+nz(g['f'])*S.get('dgf',.62));x=nz(M[:,0]-z*(M[:,0]@z));M=np.stack([x,np.cross(z,x),z],1);fr.add(place(DAG[kind],M,g['h']+nz(g['f'])*.030));GR[s]['tip']=g['h']+nz(g['f'])*.03+z*(cast.DL if kind=='full' else .165);GR[s]['bdir']=z
    if S['V'] is not None:
        GV,L=VAR[S['dV']].pose(S['V']);G['V']=GV
        if not S.get('hideV'):[fr.add(m) for m in L]
    sw=S['sword']
    if sw=='plant':sw=(RZ(SWA),SWP)
    if callable(sw):sw=sw(G)
    if sw is not None:fr.add(place(SWORD,*sw));S['swx']=sw
    for g in G.values():   # contact shadows: one flat dark shape under each figure
        if g is not None:
            for L in'LR':
                q=g[L]['sole']
                if -.1<q[2]-S.get('gz',0)<.5:r=(.17 if g is G['R'] else .27)*(1-max(0,q[2])/.7);C.F.put(A([(q[0]+r*1.2*math.cos(a),q[1]+r*math.sin(a),S.get('gz',0)+.022) for a in np.linspace(0,2*pi,17)[:-1]]),np.r_[INKC*.35,.55],[(0,i,i+1) for i in range(1,15)],0)
    HEADS[:]=[g['hc'] for g in G.values() if g is not None]
    embers(w,look*.6+pos*.4+A([0,0,.3]),(2.6,2.6,2.2),int(70*S['wk']),.015,.9,3);embers(w*1.2+5,look+A([0,0,.6]),(4.5,4.5,2.6),70,.017,1.1,8);ash(w,look*.5+pos*.5,(2.6,2.6,1.8),24);chips(w,look*.55+pos*.45+A([0,0,.2]),(2.4,2.4,1.6),12)
    S['fx'](G['R'],G['V'],S);lt=light(cam,S['side'],**S['light']);return fr,cam,lt,facetex(facep(t),soot(t)),S,G
SWP=A([S0[0],S0[1],SWZ])
_EY=[(lin('#FF9E00',1.25),lin('#a04e06')),(lin('#FFE7A0',1.3),lin('#e08a1a'))]
def frame(t,W=1080,H=1920,ss=2):fr,cam,lt,tex,S,G=setf(t);return draw(fr,cam,lt,tex,W,H,ss)
