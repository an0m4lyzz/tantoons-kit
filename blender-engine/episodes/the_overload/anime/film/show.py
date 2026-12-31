# THE OVERLOAD. shot(t) -> who stands where, camera, light, damage, effects. Pure time in, picture out.
# Screen direction never changes: Brant left (-x) facing right, Krag right (+x) facing left, the camera stays on the -y side.
import json,os,sys,random
from world import *;import world as W_
from fx import *;import fx
from cast import BRANT,KRAG,KRAGB;import cast
from visage import atlas,E as EX,mixf
from fps import FPS,DUR,NF
rig=cast.rig;P=rig.pose;PI=math.pi;RX,RY,RZ=rig.RX,rig.RY,rig.RZ
CUTS=[1.9,3.9,5.4,7.6,9.6,11.6,13.0,15.4,17.8,20.2,22.6,25.0,27.4,29.8,32.2,34.6,35.0,35.6,36.2,36.6,37.9,39.0]
CLK=[(0,1.),(36.15,1.),(36.2,.04),(36.58,.04),(36.6,1.),(41,1.)]
_ts=np.arange(0,DUR+1,1/480);_cw=np.cumsum(np.interp(_ts,[a for a,_ in CLK],[b for _,b in CLK]))/480;clock=lambda t:float(np.interp(t,_ts,_cw));rate=lambda t:float(np.interp(t,[a for a,_ in CLK],[b for _,b in CLK]))
BREAK=3.70
SHK=[(0.,.16),(2.70,.34),(3.70,.30),(4.27,.12),(4.90,.30),(5.72,.07),(6.12,.09),(6.52,.09),(7.02,.17),(8.30,.44),(11.20,.12),(11.8,.10),(12.3,.12),(14.6,.13),(15.1,.13),(15.7,.08),(16.1,.09),(16.5,.10),(16.9,.12),(18.5,.10),(19.6,.20),(20.4,.12),(20.7,.10),(21.1,.10),(21.5,.11),(21.9,.12),(22.3,.14),(22.8,.12),(23.3,.15),(23.8,.12),(24.4,.13),(24.8,.15),(26.6,.30),(28.7,.14),(29.1,.15),(29.5,.18),(31.5,.22),(34.4,.10),(36.65,.60),(37.4,.18),(38.0,.40),(39.1,.20)]
nse=lambda t,s:math.sin(t*37.1+s)*.6+math.sin(t*61.7+s*2.3)*.4
def shake(t):
    if 36.2<=t<36.6:return A([0,0,0.]),0.
    a=sum(k*pulse(t,q,7.) for q,k in SHK);h=.010;return A([nse(t,1)*a+h*math.sin(t*2.3),nse(t,2)*a*.5,nse(t,3)*a+h*math.sin(t*1.9+2)]),nse(t,4)*a*7+.3*math.sin(t*1.3)
# ---- easing and keys
def eo(t,a,b,p=3):return 1-(1-cl((t-a)/(b-a)))**p
def ei(t,a,b,p=3):return cl((t-a)/(b-a))**p
def bk(t,a,b,s=1.5):x=cl((t-a)/(b-a))-1;return 1+(s+1)*x**3+s*x*x
def ain(t,a,b,s=1.15):x=cl((t-a)/(b-a));return x*x*((s+1)*x-s)
EZ=dict(s=sm,o=eo,i=ain,b=bk,l=lambda t,a,b:cl((t-a)/(b-a)),h=lambda t,a,b:float(t>=b),a=ei)
def kf(t,K):   # [(time,value[,ease into this key])]
    if t<=K[0][0]:return A(K[0][1],float)
    for a,b in zip(K,K[1:]):
        if t<b[0]:u=EZ[b[2] if len(b)>2 else 's'](t,a[0],b[0]);return A(a[1],float)*(1-u)+A(b[1],float)*u
    return A(K[-1][1],float)
def mixp(a,b,u):
    if u==0:return dict(a)
    if u==1:return dict(b)
    o={}
    for k in a:x,y=a[k],b[k];num=not(isinstance(x,(str,type(None),int)) or isinstance(y,(str,type(None))));o[k]=(tuple(A(x,float)*(1-u)+A(y,float)*u) if isinstance(x,tuple) and isinstance(y,tuple) else (x if u<.5 else y)) if (not num or isinstance(x,tuple) or isinstance(y,tuple)) else x+(y-x)*u
    return o
_FT=('HL','HR','bend','twist','side','hy','hp','hr')
def pk(t,K):   # pose keys. Fast arrivals ('i') overshoot for 2-3 frames and settle: weight, not a dead stop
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
def V_(b,**k):o=dict(b);o.update({a:(A(v,float) if isinstance(v,(tuple,list)) and a not in('kL','kR') else v) for a,v in k.items()});return o
lp=lambda a,b,u:A(a,float)*(1-u)+A(b,float)*u
yw=lambda dx,dy:math.atan2(dx,-dy)
def rot(ax,a):x,y,z=nz(ax);K=A([[0,-z,y],[z,0,-x],[-y,x,0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def wnd(t,v,g=.35):w=clock(t);x,y,z=v;return A([x*(1+g*math.sin(w*9.1)+.5*g*math.sin(w*15.7+1)),y*(1+g*math.sin(w*8.3+2)),z*(1+g*math.sin(w*10.2))+.03*math.sin(w*11+.5)])
def fig(p,t,pos,R=None,wind=(.06,.10,.02),c=None):   # R: yaw angle or full rotation. wind: world space. c: body point that lands on pos
    R=RZ(R or 0.) if R is None or isinstance(R,(int,float)) else R;p=dict(p);T=A(pos,float)
    if c is not None:T=T-R@A(c,float)
    p['xf']=(R,T);p['wt']=clock(t)*13.;p['wind']=R.T@wnd(t,wind);p['grav']=R.T@A([0,0,-1.]);return p
def reach(p,L,w):R,T=p['xf'];p['w'+L]=R.T@(A(w,float)-T);return p
def aim(p,L,f,n):R,_=p['xf'];p['f'+L]=R.T@A(f,float);p['n'+L]=R.T@A(n,float);return p   # fingers point along f, palm looks along n (world)
def breathe(p,t,k=1.,sp=2.4):b=math.sin(clock(t)*sp)*.016*k;p=dict(p);p['bend']=p['bend']+b;p['hp']=p['hp']-b*.7;p['HL']=p['HL']+A([.004*k*math.sin(t*sp),0,.010*k*math.sin(t*sp+.6)]);p['HR']=p['HR']+A([-.004*k*math.sin(t*sp),0,.010*k*math.sin(t*sp+.4)]);return p
def stride(ph,A_=.50,H=.27,w=.085):
    o=[]
    for s,q in((1,ph),(-1,ph+pi)):c_,s_=math.cos(q),math.sin(q);z=H*max(0,s_)**.9+(H*.9*max(0,s_)*max(0,c_))+.22*max(0,c_);o.append((A([s*w,A_*c_-.04,z]),.9*max(0,c_)*(1 if s_>0 else .55)-.25*max(0,-c_)*max(0,s_)))
    return o
def run(ph,lean=.45,**k):
    (fl_,pl),(fr_2,pr)=stride(ph);c_=math.cos(ph);b=dict(FL=fl_,FR=fr_2,fpL=pl,fpR=pr,fyL=.08,fyR=-.08,hip=(0,-.05,-.15+.05*abs(math.sin(ph))),tilt=lean*.45,bend=lean*.5,twist=.30*c_,hy=-.05*c_,hp=-lean*.75,HL=(.29,.02-.30*c_,-.22-.05*c_),HR=(-.29,.02+.30*c_,-.22+.05*c_),kL='fist',kR='fist',eL=(.6,1.,-.3),eR=(-.6,1.,-.3),knL=(.12,-1,.1),knR=(-.12,-1,.1),root=(0,0,.115*min(1,lean/.55)));b.update(k);return P(**b)
RY_=pi/2;LY_=-pi/2   # Brant faces +x, Krag faces -x
def mir(p):   # left-right mirrored pose
    o=dict(p)
    for a,b in(('HL','HR'),('FL','FR'),('wL','wR'),('fL','fR'),('nL','nR'),('eL','eR'),('knL','knR')):
        f=lambda v:None if v is None else A(v,float)*A([-1.,1,1]);o[a],o[b]=f(p[b]),f(p[a])
    for a,b in(('kL','kR'),('fpL','fpR')):o[a],o[b]=p[b],p[a]
    o['fyL'],o['fyR']=-p['fyR'],-p['fyL'];o['hip']=A(p['hip'],float)*A([-1.,1,1])
    for k in('hyaw','hroll','side','twist','hy','hr','yaw','roll'):o[k]=-p[k]
    return o
# ---- light: high sun through the glass
def light(cam,side=-1,key=1.,keyc='#fffaf0',shade='#c6cdea',rk=.85,r2k=.45,r2='#D8C7FF',fog=(24,95,.35),focus=None,sh=5.5,pts=(),up=.80):
    M=cam['R'];r,u,b=M[:,0],M[:,1],M[:,2];return dict(key=r*.46*side+A([0,0,1.])*up+u*.08+b*.56,keyc=lin(keyc)*key,shade=shade,rim=-r*.78*side+A([0,0,1.])*.52-b*.45,rimc='#ffffff',rimk=rk,rim2=r*.75*side-b*.45,rim2c=r2,rim2k=r2k,foglo='#d7ecff',foghi='#4AA8FF',fog=fog,focus=cam['look'] if focus is None else focus,shadow=sh,pts=list(pts),inkw=.0046,inkb=.0004)
# ---- Brant's face
FKB=[(0,'yell'),(.42,'angry'),(1.12,'strain'),(1.60,'angry'),(1.85,'angry'),(2.38,'strain'),(2.70,'shock'),(3.2,'strain'),(3.9,'strain'),(4.12,'angry'),(4.5,'yell'),(5.05,'grin'),(5.5,'angry'),(5.66,'yell'),(5.86,'angry'),(6.06,'yell'),(6.26,'grin'),(6.46,'yell'),(6.70,'angry'),(6.96,'yell'),(7.2,'smirk'),(7.6,'angry'),(8.1,'yell'),(8.75,'grin'),(11.6,'angry'),(11.76,'yell'),(12.0,'grin'),(12.26,'yell'),(12.6,'grin'),(13.0,'grin'),(13.45,'strain'),(14.45,'angry'),(14.56,'yell'),(14.80,'angry'),(15.06,'yell'),(15.3,'angry'),
 (15.4,'angry'),(15.64,'yell'),(15.84,'strain'),(16.04,'yell'),(16.24,'grin'),(16.44,'yell'),(16.64,'angry'),(16.84,'yell'),(17.10,'grin'),(17.30,'shock'),(17.58,'strain'),(18.0,'strain'),(18.95,'angry'),(19.45,'yell'),(20.05,'grin'),(20.5,'angry'),(20.66,'yell'),(20.88,'angry'),(21.06,'yell'),(21.28,'strain'),(21.46,'yell'),(21.68,'angry'),(21.86,'yell'),(22.08,'strain'),(22.26,'yell'),(22.6,'angry'),(22.76,'yell'),(23.0,'strain'),(23.26,'yell'),(23.5,'angry'),(23.76,'yell'),(24.0,'strain'),(24.36,'yell'),(24.58,'angry'),(24.76,'yell'),(25.0,'yell'),(27.4,'focus'),(27.9,'angry'),(28.6,'yell'),(28.86,'strain'),(29.06,'yell'),(29.28,'strain'),(29.46,'yell'),(29.8,'grin'),(30.9,'angry'),(31.40,'yell'),(32.2,'focus'),(33.0,'angry'),(34.3,'strain'),(35.0,'focus'),(35.6,'angry'),(36.2,'angry'),(36.6,'yell'),(37.9,'angry'),(39.0,'focus'),(39.24,'grin'),(39.62,'yell')]
BLKB=[1.05,5.45,7.35,10.4,17.0,27.95,30.6,33.4,34.92]
LN=[]
_PH=dict(didnt='D IH D N T',even='IY V AH N',budge='B AH JH',eat='IY T',more='M AO R',of='AH V',this='DH IH S',found='F AW N D',your='Y AO R',limit='L IH M IH T',let='L EH T',go='G OW',**{'break':'B R EY K'},free='F R IY',faster='F AE S T ER',tear='T EH R',it='IH T',open='OW P AH N',take='T EY K',every='EH V R IY',ounce='AW N S',ive='AY V',got='G AA T',right='R AY T',there='DH EH R')
_SH=dict(M=(.62,0,0),V=(.66,.14,1),B=(.62,0,0),P=(.60,0,0),F=(.66,.12,1),S=(.86,.22,1),Z=(.84,.22,1),T=(.80,.22,0),D=(.76,.24,0),N=(.74,.20,0),NG=(.74,.24,0),G=(.74,.28,0),K=(.78,.32,0),DH=(.70,.22,0),R=(.50,.30,0),L=(.74,.34,0),W=(.36,.18,0),Y=(.80,.24,0),HH=(.70,.34,0),SH=(.52,.24,1),CH=(.56,.24,1),JH=(.58,.26,1),IH=(.88,.42,0),IY=(1.0,.32,0),EH=(.86,.56,0),EY=(1.0,.46,0),AE=(.98,.66,0),AA=(.76,.74,0),AH=(.74,.52,0),AO=(.52,.66,0),AY=(.86,.70,0),AW=(.80,.72,0),OW=(.44,.60,0),OY=(.46,.58,0),UW=(.36,.32,0),UH=(.48,.34,0),ER=(.52,.36,0))
_VOW=set('IH IY EH EY AE AA AH AO AY AW OW OY UW UH ER'.split());VIS=dict(B=[]);STR=dict(B=[])
_key=lambda w:''.join(c for c in w.lower() if c.isalpha())
def _words():
    f=HERE+'/audio/words.json'
    if os.path.exists(f):return json.load(open(f,encoding='utf-8'))
    o=[]
    for i,(who,tx,a,b) in enumerate(LN):
        ws=tx.split();n=sum(len(w)+2 for w in ws);x=a/60
        for w in ws:d=(b-a)/60*(len(w)+2)/n;o.append(dict(line=i,who=who,w=w,s=x,e=x+d*.94));x+=d
    return o
WORDS=_words()
for w_ in WORDS:
    if w_['who'] not in VIS or _key(w_['w']) not in _PH:continue
    p_=_PH[_key(w_['w'])].split();wt_=[2.4 if x in _VOW else 1. for x in p_];d_=(w_['e']-w_['s'])/sum(wt_);x0=w_['s'];big=0
    for x,q in zip(p_,wt_):
        VIS[w_['who']].append((x0+d_*q*.5,_SH[x]))
        if q>2 and not big and w_['e']-w_['s']>.22:STR[w_['who']].append(x0+d_*q*.3);big=1
        x0+=d_*q
    VIS[w_['who']].append((w_['e'],None))
def accent(w,t):return max([0.]+[min(1.,(t-a+.05)/.05)*(1 if t<a else math.exp(-(t-a)*11)) for a in STR[w] if -.05<=t-a<.6])
def viseme(w,t):
    pr=nx=None
    for a,s_ in VIS[w]:
        if a<=t:pr=(a,s_)
        else:nx=(a,s_);break
    if pr is None or nx is None or pr[1] is None:
        return (nx[1],max(0.,1-(nx[0]-t)/.07)) if nx and nx[1] and nx[0]-t<.07 else None
    a,b=pr[1],nx[1];g=nx[0]-pr[0]
    if b is None:return (a,1-sm(t,pr[0]+g*.3,nx[0]+.03))
    u=sm(t,pr[0]+g*.18,pr[0]+g*.82);return (tuple(x*(1-u)+y*u for x,y in zip(a,b)),1.)
def facep(t):
    K=FKB;i=max(j for j,(a,_) in enumerate(K) if t>=a-1e-6);f=dict(EX['K'][K[i][1]])
    if i and t-K[i][0]<.10 and min(abs(K[i][0]-c) for c in CUTS)>.02:f=mixf(EX['K'][K[i-1][1]],f,sm(t,K[i][0],K[i][0]+.10))
    for b in BLKB:
        d=abs(t-b)
        if d<.075:f['bl']=max(f['bl'],1-(d/.075)**1.5)
    f['lk']=f['lk']+.05*math.sin(t*.9);v=viseme('B',t)
    if v:
        (mw,mo,te),k=v;m=f['mouth'];cx=(m[0]+m[2])/2*.6;loud=1.16 if not 34.9<t<36.1 else .72;h=.090+.120*mw;y=.645-.03*mo;tilt=(m[3]-m[1])*.4
        n=A([cx-h,y-tilt/2,cx+h,y+tilt/2,y-.012-.060*mo*loud,y+.004+.205*mo*loud,.30,1. if te>.5 and mo>.08 else 0.]);q=m*(1-k)+n*k;q[7]=n[7] if k>.4 else 0.
        if mo<.03 and k>.5:q[4]=q[5]=y
        f['mouth']=q;f['cr']=f['cr']*(1-k)
    c=accent('B',t)
    if c>0:f['brow']=f['brow']+A([[0,.022*c]]*7);f['fu']=min(1.,f['fu']+.3*c)
    return f
# ---- Krag's visor: (angry, tall, orange, flicker)
VZ=[(0,(0,0,0,0)),(1.05,(0,0,0,0)),(1.15,(.35,0,0,0)),(2.4,(.7,0,0,0)),(4.89,(.7,0,0,0)),(4.95,(.0,.7,0,0)),(5.3,(.3,.2,0,0)),(5.5,(1.,0,0,0)),(7.0,(1.,0,0,0)),(7.06,(0,.8,1,0)),(7.45,(.4,.1,1,0)),(7.65,(1.,0,1,0)),(8.3,(1.,0,1,0)),(8.36,(.2,.5,1,0)),(9.0,(.9,0,1,0)),(10.1,(.7,0,1,0)),(10.22,(0,1.,1,0)),(11.1,(.1,.8,1,0)),(11.6,(.9,0,1,0)),(13.0,(1,0,1,0)),(14.6,(.3,.5,1,0)),(15.4,(1,0,1,0)),(17.2,(1,0,1,0)),(19.5,(1,0,1,0)),(19.62,(0,1,1,0)),(20.7,(.2,.8,1,0)),(22.6,(.3,.6,1,0)),(25.3,(.3,.4,1,0)),(25.42,(0,1.,1,0)),(26.55,(.4,.6,1,0)),(26.62,(0,1.,1,0)),(27.8,(.2,.8,1,0)),(29.8,(.1,.9,1,0)),(33.8,(.4,.3,1,0)),(33.95,(1,0,1,0)),(34.6,(.9,0,1,0)),(36.15,(.2,.4,1,0)),(36.24,(0,1.25,1,0)),(41,(0,1.2,1,0))]
def visor(t):
    for a,b in zip(VZ,VZ[1:]):
        if t<b[0]:u=sm(t,a[0],b[0]);v=[x*(1-u)+y*u for x,y in zip(a[1],b[1])];break
    v[2]=1. if t>=7.0 else 0.;f=0.
    if 10.05<t<11.:f=.7*(math.sin(t*46)>.2)*(1-sm(t,10.7,11.))
    if 33.55<t<33.95 or 25.0<t<25.4:f=max(f,.75*(math.sin(t*58)>0))
    if t>28 and t<36.2:f=max(f,.45*(math.sin(t*31)>.75))
    v[3]=f;return tuple(v)
# ---- damage that never heals: overload level of the shell
CKK=[(7.0,0.),(7.05,.06),(8.30,.06),(8.38,.11),(11.20,.12),(11.30,.25),(12.3,.26),(12.36,.29),(14.6,.29),(14.66,.33),(15.1,.33),(15.16,.36),(15.7,.36),(16.95,.43),(19.6,.44),(20.7,.47),(22.4,.53),(22.8,.54),(24.9,.72),(26.6,.73),(26.7,.79),(28.7,.81),(29.6,.87),(29.95,.90),(31.5,.95),(31.7,1.),(41,1.)]
HT=[(7.,.35),(7.6,.15),(11.2,.40),(11.8,.18),(20.4,.22),(22.6,.30),(27.62,.34),(27.74,.95),(28.5,.62),(29.8,.85),(31.5,1.),(41,1.)]
def heat(t):return float(np.interp(t,[a for a,_ in HT],[b for _,b in HT]))*(1+.10*math.sin(t*19))
def crk(t):return 0. if t<7. else float(np.interp(t,[a for a,_ in CKK],[b for _,b in CKK]))
HITS=[]   # (time, chest x, chest z, strength) filled in by the shots
def dents(t):   # early on the shell drinks punches like rubber; once it is cracked it no longer gives
    o=[]
    for h,x,z,k in HITS:
        a=t-h
        if -1e-6<=a<.9:
            if h<1.:dep=.090*(1-sm(a,.15,.80));o.append((x,z,dep,a*16.))
            else:
                soft=1-sm(h,5.4,20.);dep=(.030+.045*soft)*k*math.exp(-a*(9-4*soft));
                if dep>.002:o.append((x,z,dep,a*26.))
    return tuple(o)
def jolt(t,K=None):   # how every landed punch shakes the big body: snaps back, then recovers
    b=tw=y=0.
    for h,x,z,k in HITS:
        a=t-h
        if 0<=a<.6 and h>1.:g=k*math.exp(-a*8)*min(1.,a*30);b+=g;tw+=g*(1 if x>0 else -1)*(.4+abs(x)*2);y+=g
    return b,tw,y
def hitB(p,GK,L,xz,w,sink=.0,up=0.,cap=1.):   # land this fist on the chest point: wrist placed so that the knuckles touch the shell
    if w<=0 or GK is None:return
    R,T=p['xf'];G=rig.body(cast.BR,dict(p));g=G[L];h0=R@g['h']+T;c=GK['cp'](xz[0],xz[1],-sink);n=nz(GK['cM']@A([0,-1.,0]));f=nz(nz(c-(R@g['sh']+T))*.62-n*.48+A([0,0,up]));h=c-f*.112;m=h0*(1-w)+h*w;p['w'+L]=R.T@(m-T)
    if w>.5:s_=1 if L=='L' else -1;p['f'+L]=R.T@f;p['n'+L]=R.T@nz(np.cross(f,A([0,0,1.]))*(-s_)*.35+A([0,0,-1.])*.9 if up<.4 else -n*.8+A([0,0,.2]))
exec(open(HERE+'/poses.py',encoding='utf-8').read());exec(open(HERE+'/shots.py',encoding='utf-8').read())
def shot(t):
    S=dict(B=None,K=None,cam=None,fx=lambda *a:None,post=None,roll=0.,light={},side=-1,shk=1.,amb=1.,ground=1,kair=0,beams=1.)
    [f for a,f in SHOTS if t>=a-1e-7][-1](t,S);return S
def chunk(c,t,near=1.4):   # flying pieces, minus the ones that would block the lens
    if t<0:return
    m=c.mesh(t);X=np.asarray(m.P).reshape(-1,getattr(c,'nv',8),3);k=X.mean(1);d=k-C.cam['pos'];z=-(d@C.cam['R'][:,2]);r=np.linalg.norm(X-k[:,None],axis=2).max(1);bad=((np.linalg.norm(d,axis=1)<near+r*3)&(z>-r*2))|~clear_(k,.24);X=X.copy();X[bad]=k[bad][:,None];m.P=X.reshape(-1,3).astype(np.asarray(m.P).dtype);C.fr.add(m)
HOLD=()   # filled in by post.py: the picture freezes inside every hit-stop
def hold(t):
    for a,b in HOLD:
        if a<=t+1e-6<b:return a
    return t
def plant(p,c):   # no foot ever sinks into the stone
    R,T=p['xf'];G=rig.body(c,dict(p))
    for L in'LR':
        d=-.012-(R@G[L]['sole']+T)[2]
        if d>0:p['F'+L]=A(p['F'+L],float)+R.T@A([0,0,d])
def sockets(p,c):   # arms keep their real length: a hand that cannot get there simply reaches less far
    R,T=p['xf'];G=rig.body(c,dict(p));m=(c['ua']+c['fa'])*1.05
    for L in'LR':
        sh=G[L]['sh'];h=G[L]['h'];v=h-sh;l=np.linalg.norm(v)
        if l>m:
            if p.get('w'+L) is None:p['H'+L]=A(p['H'+L],float)-G['CM'].T@(v*(1-m/l))
            else:p['w'+L]=h-v*(1-m/l)
def permanent(t):   # what stays broken
    cracks((KX1,.0),1.15,eo(t,-.12,.35),11,4,.030,z=.012)
    if t>=5.0:cracks((-2.5,-.1),.9,eo(t,4.95,5.3),9,9,.024,z=.011)
    if t>=8.3:cracks((-1.35,.0),1.7,eo(t,8.3,8.7),13,6,.036,z=.013)
    if t>=12.7:cracks((1.0,.1),.9,eo(t,12.7,13.),9,12,.026,z=.012)
    if t>=20.4:cracks((.35,-.05),.9,eo(t,20.4,20.7),9,15,.026,z=.012)
    if t>=28.7:cracks((2.5,.0),1.1,eo(t,28.7,29.6),12,18,.032,z=.013)
    if t>=36.6:cracks((4.2,.0),2.3,eo(t,36.6,37.),15,21,.042,z=.014)
    if t>=39.1:cracks((4.05,-.05),1.1,eo(t,39.1,39.4),10,25,.030,z=.016)
def trails(t):   # his heels score the maple
    if t<3.40:return
    u=eo(t,3.40,3.70,1.2)
    for y,x0 in((-.13,-3.75),(.16,-3.60)):
        x1=x0+(-4.95-x0)*u;n=max(3,int((x0-x1)*6));X=np.linspace(x0,x1,n);w=.030*np.minimum(1,np.minimum((x0-X)*4+.2,(X-x1)*4+.25));Y=y+.012*np.sin(X*7)
        for k,c_,z in((1.,'#a87c48',.014),(.45,'#fff3d8',.016)):V=np.concatenate([np.c_[X,Y-w*k,np.full(n,z)],np.c_[X,Y+w*k,np.full(n,z)]]);C.F.put(V,np.r_[lin(c_),1.],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
    if t>=22.8:   # and Krag's boots, driven backwards down the lane
        x0=KX(22.8)+.30;x1=KX(t)+.15
        if x1-x0>.05:
            for y in(-.42,.42):
                n=max(3,int((x1-x0)*6));X=np.linspace(x0,x1,n);w=.060*np.minimum(1,np.minimum((X-x0)*4+.2,(x1-X)*4+.25))
                for k,c_,z in((1.,'#8a5f33',.014),(.35,'#5e3d1e',.016)):V=np.concatenate([np.c_[X,y-w*k,np.full(n,z)],np.c_[X,y+w*k,np.full(n,z)]]);C.F.put(V,np.r_[lin(c_),1.],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
BEAM=[(-7.5,1.2,2.6),(-2.6,3.4,2.2),(2.8,2.6,2.8),(8.2,3.6,2.4)];SUN=nz(A([-.42,.55,-1.]))
def sunbeams(k):   # crisp shafts from the skylights, and their patches on the floor. Always behind the fighters
    if k<=0:return
    for i,(x,y,w) in enumerate(BEAM):
        g=A([x,y,.02]);t_=g-SUN*13.;e=A([w*.5,0,0]);C.F.put(A([g-e,g+e,t_+e*.8,t_-e*.8]),np.r_[1.,.97,.86,.115*k],[(0,1,2),(0,2,3)],0);q=[g+A([-w*.5,-.55,0]),g+A([w*.5,-.55,0]),g+A([w*.5+.5,.75,0]),g+A([-w*.5+.5,.75,0])];C.F.put(A(q),np.r_[1.,.98,.88,.34*k],[(0,1,2),(0,2,3)],0)
HOLEP={(i,k) for i in(5,6,7) for k in range(4,12)}
def panes(t):   # skylight glass: faint, with a few bright glints. Broken ones stay gone, jagged teeth left in the frame
    gone={(4,10),(5,11)} if t>=9.1 else set()
    if t>=38.0:gone=gone|HOLEP
    for i,k in PANES:
        V=pane(i,k)
        if (i,k) in gone:
            if (i,k) in HOLEP and i==6 and 4<k<11:continue
            q=np.random.RandomState(i*13+k);cm=V.mean(0)
            for a,b in zip(V,V[[1,2,3,0]]):
                n=5
                for m in range(n):
                    if q.random()<.25:continue
                    u0,u1=m/n,(m+1)/n;p,r_=a+(b-a)*u0,a+(b-a)*u1;tp=(p+r_)/2+(cm-(p+r_)/2)*q.uniform(.14,.42);C.F.put(A([p,r_,tp]),np.r_[lin('#EAF7FF'),.92],[(0,1,2)],0);C.F.put(A([p+(r_-p)*.55,r_,tp]),np.r_[lin('#8FCBF5'),.95],[(0,1,2)],0)
            continue
        C.F.put(V,np.r_[1.,1.,1.,.13],[(0,1,2),(0,2,3)],0)
        if (i*3+k*5)%7<2:q=lambda u,v:V[0]*(1-u)*(1-v)+V[1]*u*(1-v)+V[2]*u*v+V[3]*(1-u)*v;a=.15+.2*((i+k)%3);C.F.put(A([q(a,0),q(a+.16,0),q(a+.34,1),q(a+.18,1)]),np.r_[1.,1.,1.,.34],[(0,1,2),(0,2,3)],0)
def motes(w,c,e,n):   # gold dust drifting in the sun
    q=np.random.RandomState(3);u=q.random((n,3));X=np.stack([c[k]+(((u[:,k]+w*(.02,.015,.03)[k]*q.uniform(.4,1.6,n)*(1 if k<2 else -1))%1)*2-1)*e[k] for k in range(3)],1);d=np.linalg.norm(X-C.cam['pos'],axis=1);m=(d>.9)&clear_(X,.24);s=np.clip(d[m]/3,.4,1.7)*q.uniform(.006,.014,n)[m];darts(X[m]-A([0,0,1.])*s[:,None],A([0,0,1.]),s*2,s*.8,np.where((np.arange(n)[m]%3==0)[:,None],WH,MOTE),.95,0,.5)
def setf(t):
    real=t;t=hold(t);C.t=t;C.real=real;fr=Frame();C.fr=fr;C.F=fr.fx;HEADS[:]=[];S=shot(t);w=clock(t);pos,look,fov=S['cam'];pos=A(pos,float);look=A(look,float);d=np.linalg.norm(look-pos);sh,rs=shake(t);k=min(1.4,d/4)*S['shk'];cp_=pos+sh*k;cp_[2]=max(cp_[2],min(pos[2],.12));cam=camera(cp_,look+sh*k*.75,fov,S['roll']+rs*S['shk']);C.cam=cam
    world(fr,cam,w,real>=BREAK,hole=real>=38.);G={'B':None,'K':None}
    if S['K'] is not None:
        p=S['K'];p.setdefault('crk',crk(t));p.setdefault('heat',heat(t));p.setdefault('vz',visor(t));p['dent']=dents(t)
        if not S['kair']:plant(p,cast.KG)
        sockets(p,cast.KG);G['K'],L=(KRAGB if S.get('kb') else KRAG).pose(p);[fr.add(m) for m in L]
    if S['B'] is not None:
        p=S['B'];ac_=accent('B',t);p['hp']=p['hp']-.05*ac_
        if S['post']:S['post'](G['K'],p)
        if S['ground']:plant(p,cast.BR)
        sockets(p,cast.BR);g_=rig.body(cast.BR,dict(p));R_,T_=p['xf'];vd=nz(cam['pos']-(R_@g_['hc']+T_));p['front']=float(np.clip((-(R_@g_['HM'])[:,1]@vd-.42)/.3,0.,1.))
        G['B'],L=BRANT[int(real>=BREAK)].pose(p);[fr.add(m) for m in L]
    HEADS[:]=[g['hc'] for g in G.values() if g is not None]
    for nm,g in G.items():
        if g is None:continue
        for L in'LR':   # contact shadows
            q=g[L]['sole']
            if -.1<q[2]<.5:r=(.15 if nm=='B' else .26)*(1-max(0,q[2])/.7);C.F.put(A([(q[0]+r*1.3*math.cos(a),q[1]+r*math.sin(a),.018) for a in np.linspace(0,2*pi,17)[:-1]]),np.r_[lin('#6b4522'),.50],[(0,i,i+1) for i in range(1,15)],0)
    permanent(t);trails(t);sunbeams(S['beams']);panes(t)
    if S['amb']>0:e=min(4.,max(1.2,d*.9));motes(w,look*.6+pos*.4,(e,e,e*.9),int(46*S['amb']))
    GK=G['K']
    if GK is not None and crk(t)>.05 and 'core' in GK and not S.get('noglow'):   # sharp glints on the overload seams, pulsing
        c=GK['core'];n=nz(GK['cM']@A([0,-1.,0]))
        if nz(C.cam['pos']-c)@n>.30:z=crk(t);pu=.55+.45*math.sin(t*(9+10*z));star(c+n*.03,(.05+.17*z)*(.7+.3*pu),EM,4,.35,.12,1,0,.03,2,.1);star(c+n*.03,(.03+.11*z)*(.7+.3*pu),WH,4,.35,.14,1,0,.045,2,.1)
    S['fx'](G['B'],G['K'],S);lt=light(cam,S['side'],**S['light']);tex=atlas(facep(t),None,int(real>=BREAK),0);return fr,cam,lt,tex,S,G
def frame(t,W=1080,H=1920,ss=2):fr,cam,lt,tex,S,G=setf(t);return draw(fr,cam,lt,tex,W,H,ss)
