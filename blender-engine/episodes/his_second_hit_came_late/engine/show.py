# HIS SECOND HIT CAME LATE. shot(t) -> who stands where, camera, light, damage, effects. Pure time in, picture out.
# K = Kova (right, faces -x), V = Vane (left, faces +x). Zones: R roof, S stairs, U underpass.
import json,os,sys,random
from world import *;import world as W_
from fx import *;import fx
from cast import KOVA,VANE;import cast
from visage import atlas,E as EX,mixf
from fps import FPS,NF,EP,SDUR as DUR,SNF;from fps import DUR as FDUR
from pace import F as film,story
from human import human
from alive import alive
rig=cast.rig;P=rig.pose;PI=math.pi;RX,RY,RZ=rig.RX,rig.RY,rig.RZ
CUTS=EP['story_cuts'];FCUTS=EP['cuts']   # story moments, and where they fall on screen
def zone(t):return 'R' if t<7.60 or t>=36.42 else 'S' if t<10.8 else 'U'
CLK=[(0,1.),(34.15,1.),(34.2,.0),(34.58,.0),(34.6,1.),(34.78,1.),(34.80,.45),(35.74,.45),(35.8,1.),(43,1.)]
_ts=np.arange(0,DUR+1,1/480);_cw=np.cumsum(np.interp(_ts,[a for a,_ in CLK],[b for _,b in CLK]))/480;_clock=lambda t:float(np.interp(t,_ts,_cw))
def clock(t):   # wind and dust keep living while a hit is held
    T=film(t);R=getattr(C,'film',None);return _clock(t)+((R-T) if R is not None and abs(R-T)<.6 else 0.)
rate=lambda t:float(np.interp(t,[a for a,_ in CLK],[b for _,b in CLK]))
SHK=[(1.25,.34),(4.35,.24),(5.35,.18),(5.95,.24),(7.25,.50),(7.76,.40),(9.20,.10),(10.02,.20),(12.70,.05),(15.0,.12),(19.40,.12),(19.90,.18),(20.45,.28),(21.40,.34),(22.72,.20),(34.62,.30),(34.78,.60),(33.70,.05),(35.46,.22),(36.18,.40),(36.57,.40),(39.02,.60),(39.70,.08),(40.58,.10)]
nse=lambda t,s:math.sin(t*37.1+s)*.6+math.sin(t*61.7+s*2.3)*.4
def shake(t):   # the camera stands still until a blow moves it. One hard kick in one direction, gone in a quarter of a second
    if 34.2<=t<34.6:return A([0,0,0.]),0.
    T=getattr(C,'film',film(t));o=A([0.,0,0]);ro=0.
    for q,k in SHK:
        d=T-film(q)
        if 0<=d<.45:e=k*math.exp(-d*11.)*math.cos(d*46.);sg=1 if int(q*100)%2 else -1;o=o+A([.55*sg*e,.15*e,-.75*e]);ro+=3.*sg*e
    h=.004;return o+A([h*math.sin(T*1.1),0,h*math.sin(T*.9+2)]),ro+.12*math.sin(T*.7)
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
def pk0(t,K):   # pose keys. Fast arrivals ('i') overshoot for 2-3 frames and settle: weight, not a dead stop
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
_LAG=((('bend','twist','side'),1.2),(('HL','HR','fL','fR'),2.6),(('hy','hp','hr'),3.2))
def pk(t,K):   # overlap: the hips lead, the chest answers a frame later, hands and head follow. The delay melts away just before a strike ('i'), so the fist whips in and still lands on its frame
    o=pk0(t,K);w=1.
    for k in K:
        if len(k)>2 and k[2]=='i':
            d=k[0]-t
            if 0<=d<.13:w=min(w,d/.13)
            elif -.16<d<0:w=min(w,sm(-d,.05,.16))
    if w<=0 or t-K[0][0]<1e-6:return o
    w*=sm(t,K[0][0],K[0][0]+.12)
    for ch,f in _LAG:
        q=pk0(t-w*f/60,K)
        for c in ch:
            if c in o and o[c] is not None and q.get(c) is not None:o[c]=q[c]
    return o
def V_(b,**k):o=dict(b);o.update({a:(A(v,float) if isinstance(v,(tuple,list)) and a not in('kL','kR') else v) for a,v in k.items()});return o
lp=lambda a,b,u:A(a,float)*(1-u)+A(b,float)*u
yw=lambda dx,dy:math.atan2(dx,-dy)
def rot(ax,a):x,y,z=nz(ax);K=A([[0,-z,y],[z,0,-x],[-y,x,0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def wnd(t,v,g=.35):w=clock(t);x,y,z=v;return A([x*(1+g*math.sin(w*9.1)+.5*g*math.sin(w*15.7+1)),y*(1+g*math.sin(w*8.3+2)),z*(1+g*math.sin(w*10.2))+.03*math.sin(w*11+.5)])
def fig(p,t,pos,R=None,wind=(.06,.10,.02),c=None,grav=(0,0,-1.),flo=0.):   # R: yaw angle or full rotation. wind: world space. c: body point that lands on pos
    R=RZ(R or 0.) if R is None or isinstance(R,(int,float)) else R;p=dict(p);T=A(pos,float)
    if c is not None:T=T-R@A(c,float)
    p['xf']=(R,T);p['wt']=clock(t)*13.;p['wind']=R.T@wnd(t,wind);p['grav']=R.T@A(grav,float);p['flo']=flo;return p
def reach(p,L,w):R,T=p['xf'];p['w'+L]=R.T@(A(w,float)-T);return p
def aim(p,L,f,n):R,_=p['xf'];p['f'+L]=R.T@A(f,float);p['n'+L]=R.T@A(n,float);return p   # fingers point along f, palm looks along n (world)
def breathe(p,t,k=1.,sp=2.4):b=math.sin(clock(t)*sp)*.016*k;p=dict(p);p['bend']=p['bend']+b;p['hp']=p['hp']-b*.7;p['HL']=p['HL']+A([.004*k*math.sin(t*sp),0,.010*k*math.sin(t*sp+.6)]);p['HR']=p['HR']+A([-.004*k*math.sin(t*sp),0,.010*k*math.sin(t*sp+.4)]);return p
def stride(ph,A_=.50,H=.27,w=.085):
    o=[]
    for s,q in((1,ph),(-1,ph+pi)):c_,s_=math.cos(q),math.sin(q);r_=q%(2*pi);yc=c_ if r_<pi else -1+2*(r_-pi)/pi;z=H*max(0,s_)**.9+(H*.9*max(0,s_)*max(0,c_))+.22*max(0,c_);o.append((A([s*w,A_*yc-.04,z]),.9*max(0,c_)*(1 if s_>0 else .55)-.25*max(0,-c_)*max(0,s_)))
    return o
def run(ph,lean=.45,**k):
    (fl_,pl),(fr_2,pr)=stride(ph);c_=math.cos(ph);b=dict(FL=fl_,FR=fr_2,fpL=pl,fpR=pr,fyL=.08,fyR=-.08,hip=(0,-.05,-.15+.04*math.sin(ph)**2),tilt=lean*.45,bend=lean*.5,twist=.30*c_,hy=-.05*c_,hp=-lean*.75,HL=(.29,.02-.30*c_,-.22-.05*c_),HR=(-.29,.02+.30*c_,-.22+.05*c_),kL='fist',kR='fist',eL=(.6,1.,-.3),eR=(-.6,1.,-.3),knL=(.12,-1,.1),knR=(-.12,-1,.1),root=(0,0,.115*min(1,lean/.55)));b.update(k);return P(**b)
RY_=pi/2;LY_=-pi/2   # Vane faces +x, Kova faces -x
def mir(p):   # left-right mirrored pose
    o=dict(p)
    for a,b in(('HL','HR'),('FL','FR'),('wL','wR'),('fL','fR'),('nL','nR'),('eL','eR'),('knL','knR')):
        f=lambda v:None if v is None else A(v,float)*A([-1.,1,1]);o[a],o[b]=f(p[b]),f(p[a])
    for a,b in(('kL','kR'),('fpL','fpR')):o[a],o[b]=p[b],p[a]
    o['fyL'],o['fyR']=-p['fyR'],-p['fyL'];o['hip']=A(p['hip'],float)*A([-1.,1,1])
    for k in('hyaw','hroll','side','twist','hy','hr','yaw','roll'):o[k]=-p[k]
    return o
# ---- light: one key per place, and it never changes sides across a cut
def light(cam,zn,rk=.85,r2k=.42,sh=5.0,pts=(),focus=None,cool=0.,key=1.):
    M=cam['R'];r,u,b=M[:,0],M[:,1],M[:,2];f=cam['look'] if focus is None else focus;o=dict(focus=f,pts=list(pts),inkw=.0046,inkb=.0004,rimk=rk,rim2k=r2k)
    if zn=='R':return dict(key=W_.SUN,keyc=lin('#fffaf0')*key,shade='#c2cbe6',rim=nz(-W_.SUN*A([1,1,-.6])),rimc='#ffffff',rim2=r*.75-b*.45,rim2c='#cfeeff',fog=(40,190,.40),shadow=sh,foglo='#c4ebfd',foghi='#38BDF8',**o)
    if zn=='S':m=lambda a,c:lin(a)*(1-cool)+lin(c)*cool;return dict(key=nz(A([-.35,-.45,.85])),keyc=m('#ffc58a','#c9d6ea'),shade=m('#c98a6a','#8c9cba'),rim=nz(A([.3,.9,.4])),rimc=m('#FFB347','#dfeaf8'),rim2=-r*.75-b*.4,rim2c='#8fb4dc',fog=(9,30,.3),shadow=sh,foglo='#d78a50',foghi='#EA580C',**{**o,'rim2k':.5})
    return dict(key=nz(A([-.15,-.55,.80])),keyc=lin('#e9f0fb')*key,shade='#b6c2da',rim=nz(A([-.4,.7,.6])),rimc='#d6e4f4',rim2=r*.75-b*.45,rim2c='#94A3B8',fog=(7,30,.55),shadow=0.,foglo='#9fb6cf',foghi='#6f87a6',**{**o,'rim2k':.7})
FK=dict(K=[],V=[]);BLK=dict(K=[4.7,14.1,24.3,37.,41.2],V=[2.2,13.0,17.2,23.9])   # filled in by shots.py
LN=[]
from importlib.util import spec_from_file_location as _sp,module_from_spec as _ms
_q=_sp('lines_',HERE+'/audio/lines.py');_m=_ms(_q);_q.loader.exec_module(_m);LN=[(w,tx,a,b) for _,w,a,b,tx,_c in _m.L]
_PH=dict(you='Y UW',cannot='K AE N AA T',dodge='D AA JH',twice='T W AY S',stand='S T AE N D',still='S T IH L',hitting='HH IH T IH NG',me='M IY',down='D AW N',here='HH IH R',**{'try':'T R AY'})
_SH=dict(M=(.62,0,0),V=(.66,.14,1),B=(.62,0,0),P=(.60,0,0),F=(.66,.12,1),S=(.86,.22,1),Z=(.84,.22,1),T=(.80,.22,0),D=(.76,.24,0),N=(.74,.20,0),NG=(.74,.24,0),G=(.74,.28,0),K=(.78,.32,0),DH=(.70,.22,0),R=(.50,.30,0),L=(.74,.34,0),W=(.36,.18,0),Y=(.80,.24,0),HH=(.70,.34,0),SH=(.52,.24,1),CH=(.56,.24,1),JH=(.58,.26,1),IH=(.88,.42,0),IY=(1.0,.32,0),EH=(.86,.56,0),EY=(1.0,.46,0),AE=(.98,.66,0),AA=(.76,.74,0),AH=(.74,.52,0),AO=(.52,.66,0),AY=(.86,.70,0),AW=(.80,.72,0),OW=(.44,.60,0),OY=(.46,.58,0),UW=(.36,.32,0),UH=(.48,.34,0),ER=(.52,.36,0))
_VOW=set('IH IY EH EY AE AA AH AO AY AW OW OY UW UH ER'.split());VIS=dict(K=[],V=[]);STR=dict(K=[],V=[])
_key=lambda w:''.join(c for c in w.lower() if c.isalpha())
def _words():
    f=HERE+'/audio/words.json'
    o=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else [];have={w['line'] for w in o}   # a line without a take yet keeps its slot, so the mouth still moves
    for i,(who,tx,a,b) in enumerate(LN):
        if i in have:continue
        ws=tx.split();n=sum(len(w)+2 for w in ws);x=a/60
        for w in ws:d=(b-a)/60*(len(w)+2)/n;o.append(dict(line=i,who=who,w=w,s=x,e=x+d*.94));x+=d
    return sorted(o,key=lambda w:w['s'])
WORDS=_words()
for w_ in WORDS:
    if w_['who'] not in VIS or _key(w_['w']) not in _PH:continue
    p_=_PH[_key(w_['w'])].split();wt_=[2.4 if x in _VOW else 1. for x in p_];d_=(w_['e']-w_['s'])/sum(wt_);x0=w_['s'];big=0
    for x,q in zip(p_,wt_):
        VIS[w_['who']].append((x0+d_*q*.5,_SH[x]))
        if q>2 and not big and w_['e']-w_['s']>.22:STR[w_['who']].append(x0+d_*q*.3);big=1
        x0+=d_*q
    VIS[w_['who']].append((w_['e'],None))
def accent(w,t):t=getattr(C,'film',film(t));return max([0.]+[min(1.,(t-a+.05)/.05)*(1 if t<a else math.exp(-(t-a)*11)) for a in STR[w] if -.05<=t-a<.6])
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
def facep(w,t):
    K=FK[w];ex=EX[w];i=max([0]+[j for j,q in enumerate(K) if t>=q[0]-1e-6]);f=dict(ex[K[i][1]])
    if i and t-K[i][0]<.10 and min(abs(K[i][0]-c) for c in CUTS)>.02:f=mixf(ex[K[i-1][1]],f,sm(t,K[i][0],K[i][0]+.10))
    for b in BLK[w]:
        d=abs(t-b)
        if d<.075:f['bl']=max(f['bl'],1-(d/.075)**1.5)
    if len(K[i])>2:q=1. if i and min(abs(K[i][0]-c) for c in CUTS)<.02 else sm(t,K[i][0],K[i][0]+.09);f['lk']=f['lk']+K[i][2][0]*q;f['ly']=f['ly']+K[i][2][1]*q
    f['lk']=f['lk']+.05*math.sin(clock(t)*.9);v=viseme(w,getattr(C,'film',film(t)))   # the lips follow the recording, not the choreography
    if v:
        (mw,mo,te),k=v;m=f['mouth'];cx=(m[0]+m[2])/2*.6;loud=1.10;h=.080+.110*mw;y=.652-.03*mo;tilt=(m[3]-m[1])*.4
        n=A([cx-h,y-tilt/2,cx+h,y+tilt/2,y-.012-.060*mo*loud,y+.004+.205*mo*loud,.30,1. if te>.5 and mo>.08 else 0.]);q=m*(1-k)+n*k;q[7]=n[7] if k>.4 else 0.
        if mo<.03 and k>.5:q[4]=q[5]=y
        f['mouth']=q;f['cr']=f['cr']*(1-k)
    c=accent(w,t)
    if c>0:f['brow']=f['brow']+A([[0,.022*c]]*7);f['fu']=min(1.,f['fu']+.3*c)
    if w=='V' and 34.2<=t<34.34:f['lz']=sm(t,34.2,34.32)*.99+.01
    return f
HITS=[]   # (time,x,z,strength): moments that freeze for two frames
exec(open(HERE+'/poses.py',encoding='utf-8').read());exec(open(HERE+'/tools2.py',encoding='utf-8').read());exec(open(HERE+'/poses2.py',encoding='utf-8').read());exec(open(HERE+'/body2.py',encoding='utf-8').read());exec(open(HERE+'/force.py',encoding='utf-8').read());exec(open(HERE+'/shots.py',encoding='utf-8').read())
def newS(t):return dict(K=None,V=None,cam=None,fx=lambda *a:None,roll=0.,light={},shk=1.,amb=1.,ground='',zone=zone(t),torn=False,crk=t>=21.42,bend=0.,door=0.,shake=0.,gust=0.,ink=0.,inklag=.30,cool=0.,live={})
def shot(t):
    S=newS(t);i=max(j for j,q in enumerate(SHOTS) if t>=q[0]-1e-7);SHOTS[i][1](t,S);operate(t,S,SHOTS[i][1],SHOTS[i][0],SHOTS[i+1][0] if i+1<len(SHOTS) else DUR);return S
def chunk(c,t,near=1.4):   # flying pieces, minus the ones that would block the lens
    if t<0:return
    m=c.mesh(t);X=np.asarray(m.P).reshape(-1,getattr(c,'nv',8),3);k=X.mean(1);d=k-C.cam['pos'];z=-(d@C.cam['R'][:,2]);r=np.linalg.norm(X-k[:,None],axis=2).max(1);bad=((np.linalg.norm(d,axis=1)<near+r*3)&(z>-r*2))|~clear_(k,.24);X=X.copy();X[bad]=k[bad][:,None];m.P=X.reshape(-1,3).astype(np.asarray(m.P).dtype);C.fr.add(m)
HOLD=()   # filled in by post.py: the picture freezes inside every hit-stop
def hold(t):
    for a,b in HOLD:
        if a<=t+1e-6<b:return a
    return t
CFG=dict(K=cast.KO,V=cast.VA);FIGS=dict(K=lambda t:KOVA[int(t>=22.7)],V=lambda t:VANE[int(t<37.577)])
def wb(w,p):   # where every joint of this pose is, in the world
    G=rig.body(CFG[w],dict(p));R,T=p['xf'];o={k:R@A(G[k],float)+T for k in('ch','nk','hc','hip')}
    for L in'LR':o[L]={k:R@A(G[L][k],float)+T for k in('sh','el','h','hj','kn','an','sole')}
    o['HM']=R@G['HM'];o['CM']=R@G['CM'];o['pt']=[R@a+T for a,_ in G['SP']];return o
def plant(p,c,z=0.):   # no foot ever sinks into the deck
    R,T=p['xf'];G=rig.body(c,dict(p))
    for L in'LR':
        d=z-.012-(R@G[L]['sole']+T)[2]
        if d>0:p['F'+L]=A(p['F'+L],float)+R.T@A([0,0,d])
def sockets(p,c):   # arms keep their real length: a hand that cannot get there simply reaches less far
    R,T=p['xf'];G=rig.body(c,dict(p));m=(c['ua']+c['fa'])*1.0
    for L in'LR':
        sh=G[L]['sh'];h=G[L]['h'];v=h-sh;l=np.linalg.norm(v)
        if l>m:
            if p.get('w'+L) is None:p['H'+L]=A(p['H'+L],float)-G['CM'].T@(v*(1-m/l))
            else:p['w'+L]=h-v*(1-m/l)
def specks(w,c,e,n,col=WH):   # drifting motes: bright dust in the sun, slow grey dust below
    q=np.random.RandomState(3);u=q.random((n,3));X=np.stack([c[k]+(((u[:,k]+w*(.03,.015,-.03)[k]*q.uniform(.4,1.6,n))%1)*2-1)*e[k] for k in range(3)],1);d=np.linalg.norm(X-C.cam['pos'],axis=1);m=(d>.9)&clear_(X,.24)&(X[:,2]>.05);X,d=X[m],d[m];s=np.clip(d/3,.4,1.7)*q.uniform(.004,.010,n)[m];darts(X-A([0,0,1.])*s[:,None],A([0,0,1.]),s*2,s*.8,col,.9,0,.5)
BARE=0   # 1: only fighters and effects, for the ink panels
OPENH=dict(V=((1.6,3.65),(15.55,16.62),(17.55,18.31),(30.85,31.22)),K=((12.85,13.42),(33.40,33.79),(39.60,40.44)))   # the only moments a hand is open: two fingers, a snap, looking for his shadow, "come here", the fist that closes
def closeh(nm,t,p):
    if any(a<=t<b for a,b in OPENH[nm]):return p
    p=dict(p)
    for k in('kL','kR'):
        v=p.get(k)
        if (isinstance(v,str) and v in('open','relax','claw')) or (isinstance(v,(tuple,list,np.ndarray)) and np.mean(v)<3.4):p[k]=(2.3,2.6,2.8,2.9) if nm=='V' and t>=34.78 else (3.6,3.8,3.9,4.0)   # half open looks limp. Only a man who is out has loose hands
    return p
def dress(nm,t,p,S,smooth=True):   # the last steps for every pose: life, feet, arms, joints
    if p.get('limp'):return p   # nobody is at home: the simulation has the last word
    p=closeh(nm,t,p)
    z=S.get('gz',0.);p=alive(nm,t,p,S.get('live',{}).get(nm,()));p=jolt(nm,t,p);p=autofeet(nm,t,p,S)
    if nm in S['ground']:plant(p,CFG[nm],z)
    sockets(p,CFG[nm]);p['hp']=p['hp']-.05*accent(nm,t)
    if smooth:human(p,CFG[nm],z if nm in S['ground'] else None,(nm,min(SNF-1.,max(0.,t*60))))
    return p
def trim(L,out):   # leave away every triangle that lies completely inside out()
    import copy;o=[]
    for m in L:
        b=out(np.asarray(m.P));T=np.asarray(m.T);k=~b[T].all(1)
        if k.all():o.append(m);continue
        if k.any():q=copy.copy(m);q.T=T[k];q.M=np.asarray(m.M)[k];q.FL=np.asarray(m.FL)[k];o.append(q)
    return o
def setf(T):   # T: film seconds. Everything below lives on the story clock
    T=min(max(T,0.),FDUR-1e-6);C.film=T;t=hold(story(T));C.t=t;C.real=t;real=t;fr=Frame();C.fr=fr;C.F=fr.fx;HEADS[:]=[];S=shot(t);C.S=S;w=clock(t);zn=S['zone'];pos,look,fov=S['cam'];pos=A(pos,float);look=A(look,float);d=np.linalg.norm(look-pos);sh,rs=shake(t);k=min(1.4,d/4)*S['shk'];cp_=pos+sh*k
    if zn!='S':cp_[2]=max(cp_[2],min(pos[2],.14))
    cam=camera(cp_,look+sh*k*.75,fov,S['roll']+rs*S['shk']);C.cam=cam
    if not BARE:
        if zn=='R':W_.roofset(fr,cam,w,t,S['torn'],None,S['gust'])
        elif zn=='S':W_.stairset(fr,cam,w,t,S['bend'],S['door'],S['shake'])
        else:W_.underset(fr,cam,w,t,S['crk'],S['torn'])
    G={}
    for nm in'KV':
        p=S[nm]
        if p is None:G[nm]=None;continue
        p=S[nm]=dress(nm,t,p,S);g_=rig.body(CFG[nm],dict(p));R_,T_=p['xf'];vd=nz(cam['pos']-(R_@g_['hc']+T_));p['front']=float(np.clip((-(R_@g_['HM'])[:,1]@vd-.42)/.3,0.,1.));
        if nm=='V' and G.get('K') is not None:g2=G['K'];q_=lambda x:R_.T@(A(x,float)-T_);p['legs2']=[(q_(g2[l_][a_]),q_(g2[l_][b_]),.118,1) for l_ in'LR' for a_,b_ in(('hj','kn'),('kn','an')) if min(np.linalg.norm(q_(g2[l_][a_])[:2]),np.linalg.norm(q_(g2[l_][b_])[:2]))<.75]   # the coat also hangs in front of the other man's legs
        G[nm],L=FIGS[nm](real).pose(p)
        if S.get('hide')==nm:hc=g_['hc'];hw=R_@hc+T_;L=[m for m in L if np.linalg.norm(np.asarray(m.P).mean(0)-hw)>.34]
        if S.get('nohead')==nm:hw=R_@g_['hc']+T_;hh=np.asarray(G[nm]['L']['h']);L=[m for m in L if np.linalg.norm(np.asarray(m.P).mean(0)-hw)>.22 or np.ptp(np.asarray(m.P)[:,2])<.2 or np.ptp(np.asarray(m.P)[:,2])>.42];L=trim(L,lambda X:(np.linalg.norm(X-hw,axis=1)<.175)&(np.linalg.norm(X-hh,axis=1)>.115))   # the lens sits where his own hair would be
        if S.get('only') and S['only'][0]==nm:hw=np.asarray(G[nm][S['only'][1]]['h']);L=trim(L,lambda X:np.linalg.norm(X-hw,axis=1)>S['only'][2])
        if nm=='V' and zn=='R' and S['ink']>0:
            for m in L:m.FL=m.FL|4   # his own shadow does not follow the sun: it is drawn by inkfloor()
        if S.get('dent',{}).get(nm):L=dented(list(L),S['dent'][nm])
        [fr.add(m) for m in L]
    HEADS[:]=[g['hc'] for g in G.values() if g is not None]
    if zn!='R':
        for nm,g in G.items():   # a breath of contact under the soles, never a cast shadow
            if g is None:continue
            for L in'LR':
                q=g[L]['sole'];zf=W_.stz(q[0]) if zn=='S' else 0.;h=q[2]-zf
                if -.1<h<.4:r=.13*(1-max(0,h)/.5);C.F.put(A([(q[0]+r*1.35*math.cos(a),q[1]+r*.9*math.sin(a),zf+.014) for a in np.linspace(0,2*pi,17)[:-1]]),np.r_[lin('#7a4326' if zn=='S' else '#4d5c74'),.42],[(0,i,i+1) for i in range(1,15)],0)
    if S['amb']>0 and not BARE:e=min(4.,max(1.2,d*.9));specks(w,look*.6+pos*.4,(e,e,e*.9),int(34*S['amb']),WH if zn=='R' else lin('#FFD9A0') if zn=='S' else lin('#b9c8dd'))
    if S['ink']>0 and zn!='U':inkfloor(t,S)
    S['fx'](G['K'],G['V'],S);lt=light(cam,zn,cool=S['cool'],**S['light']);lt.update(S.get('lt',{}));tex=atlas(facep('K',t),facep('V',t),0,0);return fr,cam,lt,tex,S,G
def frame(t,W=1080,H=1920,ss=2):fr,cam,lt,tex,S,G=setf(t);return draw(fr,cam,lt,tex,W,H,ss)
