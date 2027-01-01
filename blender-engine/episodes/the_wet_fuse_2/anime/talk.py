CLK=[(0,1.),(34.15,1.),(34.2,.0),(34.58,.0),(34.6,1.),(43,1.)]
_ts=np.arange(0,DUR+1,1/480);_cw=np.cumsum(np.interp(_ts,[a for a,_ in CLK],[b for _,b in CLK]))/480;clock=lambda t:float(np.interp(t,_ts,_cw));rate=lambda t:float(np.interp(t,[a for a,_ in CLK],[b for _,b in CLK]))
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
def light(cam,side=-1,key=1.,keyc=None,shade=None,rk=.85,r2k=.45,r2='#cfeeff',fog=None,focus=None,sh=5.0,pts=(),up=.80,wet=False):
    M=cam['R'];r,u,b=M[:,0],M[:,1],M[:,2]
    if wet:return dict(key=r*.34*side+A([0,0,1.])*.95+u*.08+b*.50,keyc=lin(keyc or '#f6ffff')*key,shade=shade or '#a9dcef',rim=-r*.60*side+A([0,0,1.])*.75-b*.35,rimc='#ffffff',rimk=rk,rim2=r*.75*side-b*.45,rim2c='#9FF3FF',rim2k=r2k+.1,fog=fog or (3.5,20,.90),focus=cam['look'] if focus is None else focus,shadow=sh,pts=list(pts),inkw=.0046,inkb=.0004,**SEAW)
    return dict(key=r*.46*side+A([0,0,1.])*up+u*.08+b*.56,keyc=lin(keyc or '#fffaf0')*key,shade=shade or '#c6cdea',rim=-r*.78*side+A([0,0,1.])*.52-b*.45,rimc='#ffffff',rimk=rk,rim2=r*.75*side-b*.45,rim2c=r2,rim2k=r2k,fog=fog or (40,190,.40),focus=cam['look'] if focus is None else focus,shadow=sh,pts=list(pts),inkw=.0046,inkb=.0004,**DAY)
FK=dict(C=[],Z=[]);BLK=dict(C=[2.9,7.9,12.42,20.3,24.0,28.9,32.0,39.9],Z=[2.0,3.5,12.2,18.9,20.6,28.0,31.8,38.0])   # filled in by shots.py
LN=[]
from importlib.util import spec_from_file_location as _sp,module_from_spec as _ms
_q=_sp('lines_',HERE+'/audio/lines.py');_m=_ms(_q);_q.loader.exec_module(_m);LN=[(w,tx,a,b) for _,w,a,b,tx,_c in _m.L]
_PH=dict(try_='T R AY',dodging='D AA JH IH NG',this='DH IH S',one='W AH N',are='AA R',you='Y UW',crazy='K R EY Z IY',let='L EH T',go='G OW',time='T AY M',a='AH',swim='S W IH M',**{'try':'T R AY','for':'F AO R'})
_SH=dict(M=(.62,0,0),V=(.66,.14,1),B=(.62,0,0),P=(.60,0,0),F=(.66,.12,1),S=(.86,.22,1),Z=(.84,.22,1),T=(.80,.22,0),D=(.76,.24,0),N=(.74,.20,0),NG=(.74,.24,0),G=(.74,.28,0),K=(.78,.32,0),DH=(.70,.22,0),R=(.50,.30,0),L=(.74,.34,0),W=(.36,.18,0),Y=(.80,.24,0),HH=(.70,.34,0),SH=(.52,.24,1),CH=(.56,.24,1),JH=(.58,.26,1),IH=(.88,.42,0),IY=(1.0,.32,0),EH=(.86,.56,0),EY=(1.0,.46,0),AE=(.98,.66,0),AA=(.76,.74,0),AH=(.74,.52,0),AO=(.52,.66,0),AY=(.86,.70,0),AW=(.80,.72,0),OW=(.44,.60,0),OY=(.46,.58,0),UW=(.36,.32,0),UH=(.48,.34,0),ER=(.52,.36,0))
_VOW=set('IH IY EH EY AE AA AH AO AY AW OW OY UW UH ER'.split());VIS=dict(C=[],Z=[]);STR=dict(C=[],Z=[])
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
def facep(w,t):
    K=FK[w];ex=EX['K' if w=='C' else 'V'];i=max([0]+[j for j,q in enumerate(K) if t>=q[0]-1e-6]);f=dict(ex[K[i][1]])
    if i and t-K[i][0]<.10 and min(abs(K[i][0]-c) for c in CUTS)>.02:f=mixf(ex[K[i-1][1]],f,sm(t,K[i][0],K[i][0]+.10))
    for b in BLK[w]:
        d=abs(t-b)
        if d<.075:f['bl']=max(f['bl'],1-(d/.075)**1.5)
    if len(K[i])>2:q=1. if i and min(abs(K[i][0]-c) for c in CUTS)<.02 else sm(t,K[i][0],K[i][0]+.09);f['lk']=f['lk']+K[i][2][0]*q;f['ly']=f['ly']+K[i][2][1]*q
    f['lk']=f['lk']+.05*math.sin(clock(t)*.9);v=viseme(w,t)
    if v:
        (mw,mo,te),k=v;m=f['mouth'];cx=(m[0]+m[2])/2*.6;loud=1.10;h=.080+.110*mw;y=.652-.03*mo;tilt=(m[3]-m[1])*.4
        n=A([cx-h,y-tilt/2,cx+h,y+tilt/2,y-.012-.060*mo*loud,y+.004+.205*mo*loud,.30,1. if te>.5 and mo>.08 else 0.]);q=m*(1-k)+n*k;q[7]=n[7] if k>.4 else 0.
        if mo<.03 and k>.5:q[4]=q[5]=y
        f['mouth']=q;f['cr']=f['cr']*(1-k)
    c=accent(w,t)
    if c>0:f['brow']=f['brow']+A([[0,.022*c]]*7);f['fu']=min(1.,f['fu']+.3*c)
    if w=='Z' and 34.2<=t<34.6:f['lz']=sm(t,34.2,34.5)*.99+.01
    return f
def chunk(c,t,near=1.4):   # flying pieces, minus the ones that would block the lens
    if t<0:return
    m=c.mesh(t);X=np.asarray(m.P).reshape(-1,getattr(c,'nv',8),3);k=X.mean(1);d=k-C.cam['pos'];z=-(d@C.cam['R'][:,2]);r=np.linalg.norm(X-k[:,None],axis=2).max(1);bad=((np.linalg.norm(d,axis=1)<near+r*3)&(z>-r*2))|~clear_(k,.24);X=X.copy();X[bad]=k[bad][:,None];m.P=X.reshape(-1,3).astype(np.asarray(m.P).dtype);C.fr.add(m)
HOLD=()   # filled in by post.py: the picture freezes inside every hit-stop
def shafts(w,k=1.):   # crisp sun shafts leaning through the water, always behind the fighters
    q=np.random.RandomState(5)
    for i in range(11):
        x=-8.5+i*1.75+.35*math.sin(w*.55+i*1.7);y=2.2+q.uniform(0,5.);wd=q.uniform(.25,.75)*(1+.18*math.sin(w*.8+i*2.3));a=q.uniform(.10,.19)*k*(.8+.2*math.sin(w*1.1+i));d=A([-.34,0,-1.]);p=A([x+2.,y,SURF]);e=p+d*(SURF+.4);X=A([1.,0,0]);C.F.put(A([p-X*wd*.5,p+X*wd*.5,e+X*wd*.75,e-X*wd*.75]),np.r_[1.,1.,1.,a],[(0,1,2),(0,2,3)],0)
def specks(w,c,e,n,wet):   # drifting motes: sea spray glints above, tiny bubbles below
    q=np.random.RandomState(3);u=q.random((n,3));X=np.stack([c[k]+(((u[:,k]+w*(.03,.015,.06 if wet else -.03)[k]*q.uniform(.4,1.6,n))%1)*2-1)*e[k] for k in range(3)],1);d=np.linalg.norm(X-C.cam['pos'],axis=1);m=(d>.9)&clear_(X,.24);X,d=X[m],d[m]
    if wet:bubs(X[X[:,2]<SURF-.1],(np.clip(d/3,.4,1.5)*q.uniform(.004,.013,n)[m])[X[:,2]<SURF-.1])
    else:s=np.clip(d/3,.4,1.7)*q.uniform(.005,.012,n)[m];darts(X-A([0,0,1.])*s[:,None],A([0,0,1.]),s*2,s*.8,WH,.95,0,.5)
def emberk(t):   # how hot the vents burn. The sea puts them out for good
    return float(np.interp(t,[0,16.4,18.4,19.70,19.76,20.05,20.45,43],[1.,1.,.72,.72,1.,.45,0.,0.]))*(1.-.06*math.sin(t*23)*(t<16.4))
