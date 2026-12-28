# THE RAIL GRIND. shot(t) -> who stands where, camera, light, state of the ring, effects. Pure time in, picture out.
# Screen direction never changes: Vexia left, Kael right, the camera stays on the -x side, so the beam always climbs from lower left to upper right.
import json,os,sys,random
from plasma import *;import fx,plasma
from world import *;import world as W_
from cast import KAEL,VEX;import cast
from visage import atlas,E as EX,mixf
from fps import FPS,DUR,NF
rig=cast.rig;P=rig.pose;PI=math.pi;RX,RY,RZ=rig.RX,rig.RY,rig.RZ
fr_=lambda n:n/60.
CUTS=[1.40,2.30,3.30,fr_(290),6.50,8.50,10.20,12.00,14.80,16.00,18.00,18.65,21.40,24.00,26.70,28.55,29.00,31.70,33.60,34.00,34.75,35.60,37.10,38.45]
# world clock for wind, sparks and plasma: slows down in the slow-motion beats
RT0=[(0,1.),(1.56,1.),(1.62,.65),(2.08,.65),(2.14,1.),(11.9,1.),(12.0,.15),(17.98,.15),(18.0,1.25),(24.0,1.2),(28.9,1.05),(29.0,1.15),(31.6,1.),(31.72,.2),(33.58,.2),(33.6,.05),(33.99,.05),(34.0,1.),(41,1.)]
_ts=np.arange(0,DUR+1,1/480);_cw=np.cumsum(np.interp(_ts,[a for a,_ in RT0],[b for _,b in RT0]))/480;clock=lambda t:float(np.interp(t,_ts,_cw));rate=lambda t:float(np.interp(t,[a for a,_ in RT0],[b for _,b in RT0]))
SHK=[(0.,.16),(1.65,.05),(3.0,.26),(3.62,.07),(6.60,.32),(8.50,.46),(18.30,.40),(24.45,.16),(29.06,.14),(34.05,.55),(34.7833,.50),(35.6333,.50),(37.62,.16)]
nse=lambda t,s:math.sin(t*37.1+s)*.6+math.sin(t*61.7+s*2.3)*.4
def shake(t):
    if 33.6<=t<34.0:return A([0,0,0.]),0.
    a=sum(k*pulse(t,q,6.5) for q,k in SHK);a+=.050*sm(t,7.65,8.5)*(t<8.5)+.022*(8.5<=t<12)+.012*(18.3<=t<29.);h=.012;return A([nse(t,1)*a+h*math.sin(t*2.3),nse(t,2)*a*.5,nse(t,3)*a+h*math.sin(t*1.9+2)]),nse(t,4)*a*8+.3*math.sin(t*1.3)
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
CU=(.5,.45,.5,.6)
# ---- the beam: from her palms, 44 degrees up towards -y
EL=math.radians(44);BD=A([0,-math.cos(EL),math.sin(EL)]);BU=A([0,math.sin(EL),math.cos(EL)]);SR=np.stack([A([-1.,0,0]),BD,BU],1)
vy=lambda t:.55*eo(t,24.80,25.55,2.2)
OB=lambda t:A([.02,vy(t)-.70,1.12])
def BR(t):return kf(t,[(8.5,.50),(12.,.50),(12.01,.38),(24.4,.38),(25.2,.47),(28.5,.44),(29.4,.40),(30.3,.24),(31.6,.10)])*1.
KS=lambda t:float(kf(t,[(18.0,17.4),(18.30,17.0,'l'),(21.4,14.4,'l'),(24.0,13.2,'l'),(26.7,12.2,'l'),(28.55,3.6,'a'),(29.0,2.3,'l')]))
ORB=A([0,-.50,.376]);OR=.30;KP0=OB(0)+BD*17.4+BU*.6   # where he hangs in the air
def on_beam(t,s,phi=0.,lift=0.,back=.20):   # board frame on the crust: rotation, contact point, orb centre
    M=rot(BD,phi)@SR;R=BR(t);c=OB(t)+BD*s+M[:,2]*(R*1.13+lift);return M@RX(-back),c,c+M@ORB
def SURF(**k):   # low crouch, both palms on top of the orb, boots tucked eighteen inches clear of the crust
    b=dict(hip=(0,.07,-.270),hyaw=.10,hpit=.20,bend=.56,twist=-.12,side=.06,hp=-.42,hy=-.16,FL=(.27,-.06,.50),FR=(-.26,.30,.54),fpL=.10,fpR=.42,fyL=.40,fyR=-.55,knL=(.70,-1.,.25),knR=(-.80,-.9,.15),kL=CU,kR=CU,eL=(1.,.45,.15),eR=(-1.,.45,.15));b.update(k);return P(**b)
def surf(t,s,phi=0.,lift=0.,roll=0.,q=None,wind=(.10,-.55,.42)):
    R,c,o=on_beam(t,s,phi,lift);R=R@RY(roll);p=fig(q or SURF(),t,o,R,wind,ORB+A([0,0,0]));X,Y,Z=R[:,0],R[:,1],R[:,2]
    for L,sg in(('L',1),('R',-1)):reach(p,L,o+X*sg*.118+Y*(.02 if sg>0 else -.035)+Z*(OR*.93+.055));aim(p,L,-Y*.80-X*sg*.18-Z*.45,-Z-Y*.05)
    return p,o,(X,Y,Z)
# ---- light
def light(cam,side=-1,key=1.,keyc='#f6f2ff',shade='#b9b2e4',rk=.85,r2k=.55,r2='#7C3AED',fog=(16,75,.55),focus=None,sh=6.,pts=(),up=.45):
    M=cam['R'];r,u,b=M[:,0],M[:,1],M[:,2];return dict(key=r*.50*side+A([0,0,1.])*up+u*.14+b*.74,keyc=lin(keyc)*key,shade=shade,rim=r*.78*side+A([0,0,1.])*.42-b*.45,rimc='#b9a6ff',rimk=rk,rim2=-r*.75*side-A([0,0,1.])*.10-b*.45,rim2c=r2,rim2k=r2k,foglo='#2E1065',foghi='#0E0A1F',fog=fog,focus=cam['look'] if focus is None else focus,shadow=sh,pts=list(pts),inkw=.0046,inkb=.0004)
# ---- faces: expression keys, blinks, gaze, mouths from the recorded voices
FK=dict(K=[(0,'focus'),(18.0,'angry'),(18.65,'focus'),(26.7,'focus'),(29.0,'strain'),(30.2,'focus'),(34.0,'angry'),(35.6,'focus'),(38.9,'focus'),(39.45,'smirk')],
        V=[(0,'smug'),(3.30,'laugh'),(4.10,'smug'),(5.0,'smug'),(7.2,'angry'),(8.5,'yell'),(10.2,'angry'),(18.0,'angry'),(21.40,'smug'),(21.62,'shock'),(24.0,'strain'),(24.4,'angry'),(28.5,'shock'),(30.0,'shock'),(33.0,'shock'),(34.0,'strain')])
BLK=dict(K=[5.7,13.05,27.9,38.7],V=[7.9,23.75,25.0])
LN=[('N','Never fire a straight line',9,117),('V',"Run all you want you're trapped",141,261),('V','Zero footing Try dodging in midair',330,459),('N','No ground No cover Pure lethal mass',546,699),('N','Wait He is not blocking the beam',744,888),('N','He matches polarity Plasma turns solid',918,1050),('N','Her own beam becomes his rail',1125,1257),('V',"No way he's riding my blast",1293,1419),('V','Push back Burn him down',1464,1572),('K','Too slow Closing the gap',1617,1722),('N','Straight over her own guard',1761,1875),('K','Point blank Checkmate',1923,1992),('N','She broke one rule',2307,2388)]
_PH=dict(pointblank='P OY N T B L AE NG K',run='R AH N',all='AO L',you='Y UW',want='W AA N T',youre='Y AO R',trapped='T R AE P T',zero='Z IY R OW',footing='F UH T IH NG',**{'try':'T R AY','in':'IH N'},dodging='D AA JH IH NG',midair='M IH D EH R',no='N OW',way='W EY',hes='HH IY Z',riding='R AY D IH NG',my='M AY',blast='B L AE S T',push='P UH SH',back='B AE K',burn='B ER N',him='HH IH M',down='D AW N',too='T UW',slow='S L OW',closing='K L OW Z IH NG',the='DH AH',gap='G AE P',point='P OY N T',blank='B L AE NG K',checkmate='CH EH K M EY T')
_SH=dict(M=(.62,0,0),B=(.62,0,0),P=(.60,0,0),F=(.66,.12,1),S=(.86,.22,1),Z=(.84,.22,1),T=(.80,.22,0),D=(.76,.24,0),N=(.74,.20,0),NG=(.74,.24,0),G=(.74,.28,0),K=(.78,.32,0),DH=(.70,.22,0),R=(.50,.30,0),L=(.74,.34,0),W=(.36,.18,0),Y=(.80,.24,0),HH=(.70,.34,0),SH=(.52,.24,1),CH=(.56,.24,1),JH=(.58,.26,1),IH=(.88,.42,0),IY=(1.0,.32,0),EH=(.86,.56,0),EY=(1.0,.46,0),AE=(.98,.66,0),AA=(.76,.74,0),AH=(.74,.52,0),AO=(.52,.66,0),AY=(.86,.70,0),AW=(.80,.72,0),OW=(.44,.60,0),OY=(.46,.58,0),UW=(.36,.32,0),UH=(.48,.34,0),ER=(.52,.36,0))
_VOW=set('IH IY EH EY AE AA AH AO AY AW OW OY UW UH ER'.split());VIS=dict(K=[],V=[]);STR=dict(K=[],V=[])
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
def facep(w,t,bias=None):
    K=FK[w];i=max(j for j,(a,_) in enumerate(K) if t>=a);f=dict(EX[w][K[i][1]])
    if i and t-K[i][0]<.12 and min(abs(K[i][0]-c) for c in CUTS)>.02:f=mixf(EX[w][K[i-1][1]],f,sm(t,K[i][0],K[i][0]+.12))
    for b in BLK[w]:
        d=abs(t-b)
        if d<.075:f['bl']=max(f['bl'],1-(d/.075)**1.5)
    if w=='K' and 39.28<t<39.95:f['lz']=min(1.,(t-39.28)/.10)
    f['lk']=f['lk']+.06*math.sin(t*.9);v=viseme(w,t)
    if v:
        (mw,mo,te),k=v;m=f['mouth'];cx=(m[0]+m[2])/2*.6;sc=1. if w=='K' else 1.12;h=(.085+.115*mw)*sc;y=.665-.03*mo;tilt=(m[3]-m[1])*.4
        # clenched teeth only when an actual s, z, sh or f is spoken
        n=A([cx-h,y-tilt/2,cx+h,y+tilt/2,y-.012-.060*mo,y+.004+.215*mo*(.78 if w=='K' else 1.),.25,1. if te>.5 and mo>.08 else 0.]);q=m*(1-k)+n*k;q[7]=n[7] if k>.4 else 0.
        if mo<.03 and k>.5:q[4]=q[5]=y
        f['mouth']=q;f['cr']=f['cr']*(1-k)
    c=accent(w,t)
    if c>0:f['brow']=f['brow']+A([[0,.022*c]]*7);f['fu']=min(1.,f['fu']+.3*c)
    return f
exec(open(HERE+'/shots_a.py',encoding='utf-8').read());exec(open(HERE+'/shots_b.py',encoding='utf-8').read())
def shot(t):
    S=dict(K=None,V=None,cam=None,fx=lambda *a:None,roll=0.,light={},side=-1,m1=min(9.,.30+t),notch=t>=35.6,tr=0. if t<34.75 else 1.,blow=0.,wk=1.,shk=1.,amb=1.,skip=False)
    [f for a,f in SHOTS if t>=a-1e-7][-1](t,S);return S
def chunk(c,t,near=1.7):   # flying stone, minus the pieces that would block the lens
    m=c.mesh(t);X=np.asarray(m.P).reshape(-1,8,3);k=X.mean(1);d=k-C.cam['pos'];z=-(d@C.cam['R'][:,2]);r=np.linalg.norm(X-k[:,None],axis=2).max(1);bad=(np.linalg.norm(d,axis=1)<near+r*3)&(z>-r*2);X=X.copy();X[bad]=k[bad][:,None];m.P=X.reshape(-1,3).astype(np.asarray(m.P).dtype);C.fr.add(m)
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
def fissures(t):   # the crimson spiderweb under her stance: opens with the stomp and never goes away
    if t>=6.60:k=eo(t,6.60,6.92,2);cracks((0,.02),2.3,k,13,4,.040,hot=min(1.,.62+.38*math.sin(t*3.1)+pulse(t,6.6,3)+.4*sm(t,7.6,8.5)*(t<12)),z=.014)
def setf(t):
    real=t;t=hold(t);C.t=t;C.real=real;fr=Frame();C.fr=fr;C.F=fr.fx;HEADS[:]=[];S=shot(t);w=clock(t);pos,look,fov=S['cam'];pos=A(pos,float);look=A(look,float);d=np.linalg.norm(look-pos);sh,rs=shake(t);k=min(1.6,d/4)*S['shk'];cp=pos+sh*k;cp[2]=max(cp[2],min(pos[2],.12));cam=camera(cp,look+sh*k*.75,fov,S['roll']+rs*S['shk']);C.cam=cam
    world(fr,cam,w,S['m1'],S['notch'],S['tr'],S['blow'],S['skip']);G={'K':None,'V':None}
    if S['K'] is not None:
        p=S['K'];ac_=accent('K',t);p['hp']=p['hp']-.05*ac_
        if S.get('ground'):plant(p,cast.KA)
        sockets(p,cast.KA);G['K'],L=KAEL[int(real>=1.66)].pose(p);[fr.add(m) for m in L]
    if S['V'] is not None:
        p=S['V'];ac_=accent('V',t);p['hp']=p['hp']-.10*ac_;p['hy']=p['hy']+.04*ac_;gone=real>=2041/60-1e-4
        if not S.get('vair'):plant(p,cast.VX)
        sockets(p,cast.VX);G['V'],L=VEX[(0,1) if gone else (1,0)].pose(p);[fr.add(m) for m in L]
    for g in G.values():
        if g is None:continue
        for L in'LR':   # contact shadows
            q=g[L]['sole']
            if -.1<q[2]<.5 and np.hypot(q[0],q[1])<12.5:r=.17*(1-max(0,q[2])/.7);C.F.put(A([(q[0]+r*1.2*math.cos(a),q[1]+r*math.sin(a),.022) for a in np.linspace(0,2*pi,17)[:-1]]),np.r_[INKC*.35,.55],[(0,i,i+1) for i in range(1,15)],0)
    HEADS[:]=[g['hc'] for g in G.values() if g is not None];fissures(t);am=S['amb']
    if am>0:
        c0=look*.6+pos*.4;e=min(4.,max(1.,d*.8));embers(w,c0+A([0,0,.3]),(e,e,e*.85),int(46*S['wk']*am),.014,.8,3);embers(w*1.2+5,look+A([0,0,.6]),(e*1.7,e*1.7,e),int(40*am),.016,1.,8);ash(w,look*.5+pos*.5,(e,e,e*.7),int(18*am));chips(w,look*.55+pos*.45,(e,e,e*.7),int(12*am))
    S['fx'](G['K'],G['V'],S);lt=light(cam,S['side'],**S['light']);tex=atlas(facep('K',t),facep('V',t),0,int(real>=34.05));return fr,cam,lt,tex,S,G
def frame(t,W=1080,H=1920,ss=2):fr,cam,lt,tex,S,G=setf(t);return draw(fr,cam,lt,tex,W,H,ss)
