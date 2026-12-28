# Effects: sharp sparks, angular chips, flat two-tone dust, manga lines, the kinetic cable. No rings, no soft blobs.
from geo import *;from world import Chunks,rocks_,RT,rotv
import rig,random
from rig import tube
L_=lambda h,k=1.:lin(h)*k
EM,EH,VI,VC,WH,CR,AM=L_('#FF1E42',1.15),L_('#FF9A3C',1.2),L_('#8B5CF6',1.15),L_('#DDD6FE'),A([1.,1,1]),L_('#FF1E42',1.1),L_('#FF9E00',1.2);LI,CY,CD,GO=L_('#A3E635',1.1),L_('#38BDF8',1.1),L_('#0284C7'),L_('#FACC15',1.1);INKC=L_('#0D0D12');DUST=L_('#3a3650');ASH=L_('#5f5a78')
mat('du1','#403c55','#262238',rim=.5,recv=0);mat('du2','#514c6b','#2f2b45',rim=.5,recv=0);mat('du3','#2a2740','#19172a',rim=.5,recv=0);MN['rubl']=len(MT);MT.append([*MT[MN['rub']]]);MT[-1][9]=0
mat('deb','#262633','#12121a',rim=.40,recv=0,fog=0);mat('deb2','#36364c','#1a1a28',rim=.40,recv=0,fog=0);mat('deb3','#1c1c28','#0d0d14',rim=.40,recv=0,fog=0);mat('deb4','#494766','#24223a',rim=.30,recv=0,fog=0);mat('cabc','#DDD6FE',em=1,k=1.15,fog=.2);mat('cabv','#8B5CF6',em=1,k=1.2,fog=.2);mat('cabh','#ffffff',em=1,fog=.1)
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def sm(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def pulse(t,t0,d):return math.exp(-(t-t0)*d) if t>=t0 else 0.
class Ctx:pass
C=Ctx()   # C.fr frame, C.F effects, C.cam camera, set for every frame
def view(P):v=C.cam['pos']-P;return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
QT=A([(0,1,2),(0,2,3)])
def darts(P,D,L,W,col,a=1.,add=1,mid=.35,top=False):   # n camera-facing slivers, tail at P, tip at P+D*L
    P=np.atleast_2d(P).astype(float);n=len(P)
    if not n:return
    D=np.broadcast_to(np.asarray(D,float),(n,3));L=np.broadcast_to(L,(n,))[:,None];W=np.broadcast_to(W,(n,))[:,None];S=np.cross(D,view(P));S/=np.linalg.norm(S,axis=1)[:,None]+1e-9
    V=np.stack([P,P+D*L*mid+S*W,P+D*L,P+D*L*mid-S*W],1).reshape(-1,3);c=np.empty((n,4,4));c[...,:3]=np.broadcast_to(col,(n,3))[:,None];c[...,3]=np.broadcast_to(a,(n,))[:,None];F=C.F.top if 0 else C.F;F.put(V,c.reshape(-1,4),(QT[None]+np.arange(n)[:,None,None]*4).reshape(-1,3),add)
def ribbon(Q,w,col,a=1.,add=1,N=None):   # flat camera-facing band
    Q=np.asarray(Q,float);n=len(Q);T=np.gradient(Q,axis=0);S=np.cross(T,view(Q) if N is None else np.broadcast_to(N,T.shape));S/=np.linalg.norm(S,axis=1)[:,None]+1e-9;w=np.broadcast_to(w,(n,))[:,None];V=np.concatenate([Q-S*w,Q+S*w]);c=np.empty((2*n,4));c[:,:3]=np.concatenate([np.broadcast_to(col,(n,3))]*2);c[:,3]=np.concatenate([np.broadcast_to(a,(n,))]*2);i=np.arange(n-1);C.F.put(V,c,np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)]),add)
def poly(P,col,a=1.,add=0):P=np.asarray(P,float);n=len(P);C.F.put(P,np.r_[col,a],[(0,i,i+1) for i in range(1,n-1)],add)
def cp(c,x,y,z=0.):R=C.cam['R'];return A(c,float)+R[:,0]*x+R[:,1]*y+R[:,2]*z   # point in the camera plane through c
def star(c,s,col,n=8,rot=0.,inn=.22,a=1.,add=0,z=.05,seed=0,jag=.45):   # spiky impact star
    q=random.Random(seed);P=[]
    for i in range(2*n):r=s*(q.uniform(1-jag,1.) if i%2==0 else inn*q.uniform(.8,1.2));b=rot+pi*i/n;P.append(cp(c,r*math.cos(b),r*math.sin(b),z))
    m=len(P);C.F.put(A([cp(c,0,0,z)]+P),np.r_[col,a],[(0,1+i,1+(i+1)%m) for i in range(m)],add)
def glow(p,R,col,k=.5):   # a crisp four-point glint, never a haze
    star(p,R*1.1*(.4+k),col,4,.0,.09,1,1,.03,1,0);star(p,R*.9*(.5+k),WH,4,.0,.09,1,0,.05,1,0)
HEADS=[]
def clear_(P,r=.30):   # nothing drifts across a face
    m=np.ones(len(P),bool)
    for h in HEADS:
        v=h-C.cam['pos'];d=np.linalg.norm(v);E=P-C.cam['pos'];z=E@v/d;q=np.linalg.norm(E*(d/np.maximum(z,1e-3))[:,None]-v,axis=1);m&=~((z>0)&(z<d+.1)&(q<r+.04*d/np.maximum(z,.2)))
    return m
def embers(t,c,ext,n=60,s=.016,up=.9,seed=0,k=1.,near=.35):   # sharp rising magma embers: always on
    q=np.random.RandomState(seed);u=q.random((n,3));sp=q.uniform(.5,1.5,n)*up;ph=(u[:,2]+t*sp/(2*ext[2]))%1.;P=np.stack([c[0]+(u[:,0]*2-1)*ext[0]+.16*np.sin(t*1.7+u[:,1]*40),c[1]+(u[:,1]*2-1)*ext[1]+.12*np.sin(t*1.3+u[:,0]*50),c[2]+(ph*2-1)*ext[2]],1)
    D=np.stack([.35*np.cos(t*1.7+u[:,1]*40),.25*np.cos(t*1.3+u[:,0]*50),sp],1);D/=np.linalg.norm(D,axis=1)[:,None];d=np.linalg.norm(P-C.cam['pos'],axis=1);sz=s*q.uniform(.5,1.6,n)*np.clip(d/3.,.25,1.6)*np.sin(pi*ph)**.5*(.75+.25*np.sin(t*21+u[:,0]*90));m=(d>near)&clear_(P,.20);hot=q.random(n)<.45;darts(P[m],D[m],sz[m]*3.4,sz[m]*.62,np.where(hot[m][:,None],EH,EM)*k,1.,0)
def ash(t,c,ext,n=26,s=.02,seed=5):
    q=np.random.RandomState(seed);u=q.random((n,3));ph=(u[:,2]-t*q.uniform(.05,.12,n))%1.;P=np.stack([c[0]+((u[:,0]+t*.05)%1*2-1)*ext[0],c[1]+(u[:,1]*2-1)*ext[1]+.2*np.sin(t+u[:,0]*30),c[2]+(ph*2-1)*ext[2]],1);an=t*2+u[:,0]*30;D=np.stack([np.cos(an),np.sin(an)*.4,np.sin(an*.7)],1);d=np.linalg.norm(P-C.cam['pos'],axis=1);m=(d>.6)&clear_(P);darts(P[m],D[m],s*2.2*np.clip(d[m]/3,.3,1.5),s*.6*np.clip(d[m]/3,.3,1.5),ASH,.75,0)
def chips(t,c,ext,n=16,s=(.012,.045),seed=9,v=(.3,.1,.12),m='rub'):   # angular basalt chips drifting and tumbling
    q=np.random.RandomState(seed);u=q.random((n,3));B=rocks_(n,seed)*(q.uniform(*s,n))[:,None,None];P=np.stack([c[k]+(((u[:,k]+t*v[k]*q.uniform(.5,1.4,n)/(2*ext[k]))%1)*2-1)*ext[k] for k in range(3)],1);d=np.linalg.norm(P-C.cam['pos'],axis=1);k_=np.clip((d-.6)/.9,0,1)*clear_(P,.42);R=rotv(q.normal(size=(n,3)),t*q.uniform(1,4,n)+u[:,0]*6);V=np.einsum('nij,nkj->nki',R,B*k_[:,None,None])+P[:,None];C.fr.add(Mesh(V.reshape(-1,3),(RT[None]+np.arange(n)[:,None,None]*8).reshape(-1,3),m,.6,True))
def sparks(c,t,t0,n=40,d=(0,0,1),sp=.8,v=(2,8),life=.6,seed=1,g=7.,w=.012,col=(EH,EM,WH),rate=1.,add=0):   # directional shower
    a=(t-t0)*rate
    if a<0:return
    q=np.random.RandomState(seed);L=life*q.uniform(.45,1.,n);D=nz(d)+q.normal(0,sp,(n,3))*.7;D/=np.linalg.norm(D,axis=1)[:,None];V=D*q.uniform(*v,n)[:,None];m=a<L
    if not m.any():return
    V=V[m];L=L[m];P=A(c,float)+V*a*(1-.25*a)+A([0,0,-.5*g*a*a]);W=V+A([0,0,-g*a]);sp_=np.linalg.norm(W,axis=1);k=1-a/L;dist=np.linalg.norm(P-C.cam['pos'],axis=1);ok=(dist>.25)&clear_(P,.17);c_=A([col[i%len(col)] for i in range(n)])[m];darts(P[ok],-W[ok]/sp_[ok][:,None],(.03+sp_[ok]*.030)*(.35+.65*k[ok]),w*np.clip(dist[ok]/3,.35,1.6)*(.3+.7*k[ok]),c_[ok],1.,add,.25)
def stream(c,d,t,n=70,v=(2,7),sp=.35,life=.45,seed=2,w=.010,col=(EH,WH,EM),rate=1.,g=6.):   # endless grinding sparks
    q=np.random.RandomState(seed);L=life*q.uniform(.4,1,n);ph=q.random(n);a=((t*rate/L+ph)%1)*L;it=np.floor(t*rate/L+ph);q2=np.random.RandomState(7);D=nz(d)+np.sin(it[:,None]*A([12.9,78.2,37.7])+ph[:,None]*A([311.,177,93]))*sp;D/=np.linalg.norm(D,axis=1)[:,None];V=D*q.uniform(*v,n)[:,None];P=A(c,float)+V*a[:,None]+A([0,0,-.5*g])*(a*a)[:,None];W=V+A([0,0,-g])*a[:,None];s_=np.linalg.norm(W,axis=1);k=1-a/L;dist=np.linalg.norm(P-C.cam['pos'],axis=1);k=k*clear_(P,.17);darts(P,-W/s_[:,None],(.02+s_*.026)*(.3+.7*k)*(k>0),w*np.clip(dist/3,.3,1.6)*(.3+.7*k),A([col[i%len(col)] for i in range(n)]),1.,0,.25)
def lines(t,d,c,n=30,ext=(2.,2.),L=(.6,2.),w=.008,col=WH,a=.8,seed=0,spd=9.,span=6.,add=0,clear=.0):
    # thin tapered manga lines pointing in from the edges of the frame. They never reach the middle and never touch a face
    if a<.04:return
    m=int(16+n*.42);q=np.random.RandomState((int(t*24)*7919+seed*101)%2**31);R=C.cam['R'];z=.42;h=math.tan(C.cam['fov']/2)*z;w_=h*1080/1920;b=q.uniform(0,2*pi,m);r0=q.uniform(.90,1.16,m)+.10*(q.random(m)<.5);wd=q.uniform(.0035,.0105,m);cs,sn=np.cos(b),np.sin(b);ok=np.ones(m,bool)
    for H_ in HEADS:
        v=H_-C.cam['pos'];zz=-(v@R[:,2])
        if zz>.2:hx_=(v@R[:,0])/(zz*w_/z);hy_=(v@R[:,1])/(zz*h/z);rr=.24/(zz*w_/z);ok&=~(np.hypot(cs*r0-hx_,(sn*r0-hy_)*1920/1080)<rr+.08)
    b,r0,wd=b[ok],r0[ok],wd[ok]
    if not len(b):return
    at=lambda r,g:C.cam['pos']-R[:,2]*z+R[:,0]*(np.cos(g)*r*w_)[:,None]+R[:,1]*(np.sin(g)*r*h)[:,None]
    V=np.stack([at(r0,b),at(np.full(len(b),1.75),b-wd),at(np.full(len(b),1.75),b+wd)],1).reshape(-1,3);C.F.put(V,np.r_[A(col)*1.,min(1.,a*.95)],np.arange(3*len(b)).reshape(-1,3),0)
def slash(c,x,y,R,a0,a1,w,k=1.,col=VI,core=VC,sq=1.,n=30,tail=1.3):   # crescent: solid colour, bright edge, sharp ends. a1 is the leading end
    if k<=0 or abs(a1-a0)<.02:return
    x=nz(x);y=nz(y);N=np.cross(x,y);a=np.linspace(a0,a1,n);u=np.linspace(0,1,n);pr=(u**.75*(1-u)**.42*1.75)*k;rim=lambda r:A(c,float)+np.cos(a)[:,None]*x*r[:,None]+np.sin(a)[:,None]*y*r[:,None]*sq
    for (o,i,cl_,al,ad) in((1.02,-1.25,col*.55,.45,0),(1.,-.85,col,1.,0),(1.,-.34,core,1.,0)):
        O=rim(R*o*np.ones(n));I=rim(R*o+w*i*pr);V=np.concatenate([O,I]);j=np.arange(n-1);C.F.put(V,np.r_[cl_,al],np.concatenate([np.stack([j,j+n,j+n+1],1),np.stack([j,j+n+1,j+1],1)]),ad)
PUF=dict(du1=(L_('#28243a'),L_('#454060')),du2=(L_('#332e49'),L_('#57517a')),du3=(L_('#1a1828'),L_('#2d2944')))
def puffs(P,r,m='du1',k=None,seed=0):   # cel dust as torn, sharp-edged shards of ash: no round blobs
    P=np.atleast_2d(P);n=len(P);r=np.broadcast_to(r,(n,));k=np.zeros(n) if k is None else np.broadcast_to(k,(n,));d=np.linalg.norm(P-C.cam['pos'],axis=1);r=np.minimum(r,np.maximum(0,(d-.4)*.30));ok=(r>.006)&clear_(P,.16)
    o=np.argsort(-d);R=C.cam['R'];X,Y=R[:,0],R[:,1];dk,lt_=PUF[m];Vs=[];Cs=[];Ts=[];c=0
    def add(c0,pts,col,al):
        nonlocal c
        N=len(pts);Vs.append(np.concatenate([c0[None],pts]));Cs.append(np.tile(np.r_[col,al],(N+1,1)));Ts.append(np.array([(0,1+i,1+(i+1)%N) for i in range(N)])+c);c+=N+1
    for i in o:
        if not ok[i]:continue
        q=np.random.RandomState(i*13+seed);N=q.randint(6,9);th=q.uniform(0,6.28);el=q.uniform(1.25,1.9);al=.94*(1-k[i])**.4;a_=np.linspace(0,2*pi,2*N+1)[:-1]+q.uniform(-.10,.10,2*N);L=np.where(np.arange(2*N)%2==0,q.uniform(.80,1.25,2*N),q.uniform(.42,.66,2*N));x=np.cos(a_)*L*el;y=np.sin(a_)*L*.62;ct,st=math.cos(th*.12+.25*(i%3-1)),math.sin(th*.12+.25*(i%3-1))
        f=lambda sc,dx,dy,dz:P[i]+(X*(((x*ct-y*st)*sc+dx)*r[i])[:,None]+Y*(((x*st+y*ct)*sc+dy)*r[i])[:,None])+R[:,2]*dz
        add(P[i]+0.,f(1.,0,0,0),dk,al);add(P[i]+(X*-.18+Y*.14)*r[i]+R[:,2]*.004,f(.58,-.18,.14,.004),lt_,al)
        for j in range(3):   # loose slivers torn off the edge
            b_=th+j*2.1;p=P[i]+(X*math.cos(b_)*1.55+Y*math.sin(b_)*1.0)*r[i];e=r[i]*q.uniform(.14,.30);add(p,np.stack([p+X*e*1.6,p+Y*e*.5,p-X*e*1.2,p-Y*e*.45]),dk if j%2 else lt_,al)
    if Vs:C.F.put(np.concatenate(Vs),np.concatenate(Cs),np.concatenate(Ts),0)
def dust(c,t,t0,n=12,r=.22,life=1.2,v=1.6,up=.5,d=(0,0,0),seed=0,m='du1',flat=1.,rate=1.,z0=0.):   # kicked-up dust that shrinks away to nothing
    a=(t-t0)*rate
    if a<0:return
    q=np.random.RandomState(seed);b=q.uniform(0,2*pi,n);L=life*q.uniform(.55,1,n);k=np.clip(a/L,0,1);e=1-(1-k)**2.4;s=q.uniform(.4,1,n)*v;P=A(c,float)+np.stack([np.cos(b)*s*e,np.sin(b)*s*e,q.uniform(.1,1,n)*up*e],1)+A(d,float)*(e*L)[:,None];R=r*q.uniform(.5,1.15,n)*np.minimum(1,k*7)*(1-k)**.75;P[:,2]=np.maximum(P[:,2],z0+R*.35);puffs(P[k<1],R[k<1]*1.12,m,k[k<1],seed)
def spikes(c,t,t0,R=1.,n=16,life=.34,h=.8,col=DUST,seed=0,rate=1.,flat=0):   # jagged ground burst, like brush strokes thrown out of the floor
    a=(t-t0)*rate/life
    if not 0<=a<1:return
    q=random.Random(seed);e=1-(1-a)**3;w=(1-a)**.6
    for i in range(n):
        b=2*pi*(i+q.uniform(-.3,.3))/n;D=nz(A([math.cos(b),math.sin(b),q.uniform(.15,.9)*h]));o=A(c,float)+A([math.cos(b),math.sin(b),0])*R*(.10+.45*e);L=R*q.uniform(.5,1.1)*(.35+.65*e);T_=nz(np.cross(D,view(o)));W=R*q.uniform(.025,.065)*w
        if min(np.linalg.norm(o-C.cam['pos']),np.linalg.norm(o+D*L-C.cam['pos']))<1.9:continue
        poly([o-T_*W,o+D*L*.45-T_*W*.75,o+D*L,o+D*L*.40+T_*W*.8,o+T_*W],col*(1. if i%3 else .55),1.)
def cracks(c,R,k,n=11,seed=1,w=.035,hot=0.,z=.018,m='gap',br=1):   # fractures racing outward; hot: magma shows inside
    if k<=0:return
    q=random.Random(seed);B=Build()
    for i in range(n):
        a=2*pi*(i+q.uniform(-.3,.3))/n;P=[A([0.,0])];r=0;mR=R*q.uniform(.55,1.)
        while r<mR*k:s=R*q.uniform(.07,.14);r+=s;a+=q.uniform(-.38,.38);P.append(P[-1]+A([math.cos(a),math.sin(a)])*s)
        N=len(P)
        if N<3:continue
        P=A(P);T=np.gradient(P,axis=0);S=np.stack([-T[:,1],T[:,0]],1);S/=np.linalg.norm(S,axis=1)[:,None]+1e-9;W=w*(1-np.arange(N)/(N-1))**.7*(.75+.5*((np.arange(N)*7+i)%3)/2);W[0]=w*.7
        for kk,mm,zz in(((1.,m,0.),)+(((.62,'mag',.003),(.26,'maghot',.006)) if hot>.05 else ())):
            ww=(W*kk*(1 if mm==m else min(1.,hot)))[:,None];V=np.concatenate([P-S*ww,P+S*ww]);V=np.c_[V[:,0]+c[0],V[:,1]+c[1],np.full(2*N,z+zz)];j=np.arange(N-1);B.add(V,[tuple(x) for x in np.stack([j,j+1,j+N+1,j+N],1).tolist()],mm,0,True,False)
    if B.d:C.fr.add(B.mesh())
def shockwave(c,t,t0,R=3.,life=.4,h=.35,col=DUST,rate=1.,n=40,seed=0,N=(0,0,1)):   # torn crest of dust racing over the floor (broken arcs, not a ring)
    a=(t-t0)*rate/life
    if not 0<=a<1:return
    e=1-(1-a)**2.2;q=np.random.RandomState(seed);N=nz(N);X=nz(np.cross(N,A([.3,.9,.2])));Y=np.cross(N,X);m=int(n*1.6);b=q.uniform(0,2*pi,m);D=X*np.cos(b)[:,None]+Y*np.sin(b)[:,None];r_=R*e*q.uniform(.72,1.06,m);P_=A(c,float)+D*r_[:,None]+N*(h*q.uniform(.03,.55,m)*(1-a))[:,None]
    darts(P_,-D,R*.20*q.uniform(.4,1.4,m)*(1-a)**.5,h*.055*q.uniform(.5,1.3,m)*(1-a)**.4,np.where((np.arange(m)%3==0)[:,None],A(col)*2.2,A(col)*1.25),1.,0,.18)
def flash(c,s,k,col=(WH,VI,INKC),seed=0,rot=0.):   # impact star in ink, colour and white
    if k<=0:return
    star(c,s*1.25*k,col[2],9,rot+.2,.30,1,0,.02,seed+1);star(c,s*k,col[1],9,rot,.26,1,0,.05,seed);star(c,s*.62*k,col[0],8,rot+.1,.28,1,0,.08,seed+2)
def zig(a,b,seed,amp=.05,n=7):
    q=np.random.RandomState(seed);u=np.linspace(0,1,n)[:,None];d=A(b,float)-A(a,float);return A(a,float)+d*u+q.normal(0,amp,(n,3))*np.sin(pi*u)
def cable(Q,t,ch=0.,r=.013,vib=0.,spk=1.,seed=0,sag=0.,gl=1.):   # the kinetic tether. ch: 0 violet .. 1 white-hot lavender
    Q=[A(q,float) for q in Q];P=[]
    for a,b in zip(Q,Q[1:]):
        L=np.linalg.norm(b-a);n=max(3,int(L*7));u=np.linspace(0,1,n+1)[:-1 if b is not Q[-1] else None][:,None];s=nz(np.cross(b-a,A([0,0,1.])+1e-3));env=np.sin(pi*u);P.append(a+(b-a)*u+s*env*vib*np.sin(u*pi*max(2,round(L)))*math.sin(t*170)+A([0,0,1.])*env*(vib*.8*math.cos(t*145)*np.sin(u*pi*2)-sag*L*4*.25))
    P=np.concatenate(P);d=np.linalg.norm(P-C.cam['pos'],axis=1);rr=np.maximum(r,d*math.tan(C.cam['fov']/2)*.0030);T=lambda k,m,ink:C.fr.add(Mesh(*(lambda v,f:(v,tris(f)))(*tube(P,rr*k,(0,0,1),6,False)),m,ink,False,cast=False));T(1.,'cabv',.0);ribbon(P+view(P)*(rr*1.05)[:,None],rr*(.46+.36*ch),VC*(1-ch)+WH*ch*1.0 if ch<1 else WH,1.,0);ribbon(P,rr*(1.75+.8*ch+.25*math.sin(t*40)),VI*(1-ch)+VC*ch*.8,(.34+.16*ch)*gl,1);ribbon(P,rr*(2.9+1.3*ch),VI,(.13+.08*ch)*gl,1)
    if spk>0:   # tight arcs hugging the line
        q=random.Random(int(t*30)*7+seed);n=len(P)
        for i in range(int(3*spk+7*ch)):
            j=q.randrange(max(1,n-3));k=min(n-1,j+q.randint(2,4));z=zig(P[j],P[k],q.randrange(9999),.045+.05*ch,6);ribbon(z,rr[j]*.42,VC if i%2 else VI,1.,0)
    return P
def lock(p,n,t,k=1.,s=.10):   # clamp jaws of the cable head biting on a plate
    n=nz(n);x=nz(np.cross(n,A([0,0,1.])));y=np.cross(n,x);B=Build()
    for i in range(3):
        a=2*pi*i/3+.5;d=x*math.cos(a)+y*math.sin(a);o=A(p,float)+d*s*(.55+.7*(1-k))+n*.012;w=np.cross(n,d);V=[o+d*u*s*.62+w*v*s*.26*(1-.5*(u>0))+n*z for z in(.0,.030) for u,v in((-.6,-1),(-.6,1),(1.,.6),(1.,-.6))];B.add(V,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'rhouse',.8);V=[o+d*u*s*.40+w*v*s*.10+n*.034 for u,v in((-.6,-1),(-.6,1),(1.,1),(1.,-1))];B.add(V,[(0,1,2,3)],'vglow',0)
    v,f=tube([A(p,float)-n*.005,A(p,float)+n*.05,A(p,float)+n*.085],[s*.44,s*.38,s*.14],x,8,False);B.add(v,f,'rhouse',.8);v,f=tube([A(p,float)+n*.052,A(p,float)+n*.064],[s*.385,s*.36],x,12,False);B.add(v,f,'vglow',0,False);C.fr.add(B.mesh())
def lensdebris(u,seed=5):   # full-screen wall of jagged, pitted basalt shards and dense charcoal dust, left to right. u 0..1
    if not 0<=u<=1:return
    R=C.cam['R'];dz=.60;h=math.tan(C.cam['fov']/2)*dz;w=h*1080/1920;c0=C.cam['pos']-R[:,2]*dz;q=np.random.RandomState(seed);x0=(-4.6+9.2*u)*w*1.02
    at=lambda x,y,z=0.:c0+R[:,0]*x+R[:,1]*y+R[:,2]*z;cr=[];gr=[]
    # dust wall: overlapping torn sheets of ash close every gap
    for lay,(col,z,sx) in enumerate(((L_('#15151f'),-.12,2.75),(L_('#20202d'),-.10,2.55))):
        V=[];Tt=[];k=0
        for i in range(13):
            for j in range(9):
                cy=(-1.2+2.4*i/12)*h;cx=x0+(-sx+2*sx*j/8+q.uniform(-.15,.15))*w;n=16;a=np.linspace(0,2*pi,n+1)[:-1];r=np.where(np.arange(n)%2==0,q.uniform(.95,1.35,n),q.uniform(.60,.85,n));V+=[at(cx,cy,z+q.uniform(-.004,.004))]+[at(cx+math.cos(b)*r_*w*.62,cy+math.sin(b)*r_*h*.20,z) for b,r_ in zip(a,r)];Tt+=[(k,k+1+e,k+1+(e+1)%n) for e in range(n)];k+=n+1
        C.F.put(np.array(V),np.r_[col,1.],np.array(Tt),0)
    # long, sharp shards with broken facets
    for lay,(m,z,sx,cnt,sz) in enumerate((('deb3',-.07,2.35,40,.50),('deb',-.02,2.15,34,.40),('deb2',.03,2.25,24,.27))):
        for e in range(cnt):
            cx=x0+q.uniform(-sx,sx)*w;cy=(-1.05+2.1*((e*.618)%1))*h;n=q.randint(5,8);th=q.uniform(-.9,.5)+u*q.uniform(-1.5,1.5);el=q.uniform(1.5,2.6);a=np.sort((np.arange(n)+q.uniform(-.32,.32,n))/n*2*pi);r=q.uniform(.62,1.15,n)*sz*h*q.uniform(.55,1.1);px=np.cos(a)*r*el;py=np.sin(a)*r*.72;X=cx+px*math.cos(th)-py*math.sin(th);Y=cy+px*math.sin(th)+py*math.cos(th);zz=z+q.uniform(-.012,.012);rim_=[at(x,y,zz) for x,y in zip(X,Y)];r1=r.mean();k2=max(3,n//2);pk=[at(cx+q.uniform(-.25,.25)*r1*el,cy+q.uniform(-.2,.2)*r1,zz+.045) for _ in range(2)]
            F=[(k,(k+1)%n,n+(0 if k<k2 else 1)) for k in range(n)]+[(k2,n+1,n),(0,n,n+1)];C.fr.poly(rim_+pk,F,m if e%5 else 'deb4',1.)
            for _ in range(3):   # fractures
                s_=pk[0]*.6+pk[1]*.4;t_=rim_[q.randint(n)];mm=(s_+t_)/2+R[:,1]*q.uniform(-.06,.06)*r1+R[:,0]*q.uniform(-.06,.06)*r1;cr.append((s_+R[:,2]*.006,mm+R[:,2]*.012,s_*.25+t_*.75+R[:,2]*.008))
            for _ in range(9):   # pits and chips: the grain of the stone
                f1,f2=q.random(2);p=pk[0]*(1-f1)+(rim_[q.randint(n)]*(1-f2)+rim_[q.randint(n)]*f2)*f1;gr.append((p*.92+(pk[1])*.08+R[:,2]*.014,q.uniform(.003,.011)*h/.27,q.random()))
    for a_,m_,b_ in cr:ribbon([a_,m_,b_],A([.0004,.0022,.0004]),L_('#991B1B') if len(gr)%3 else L_('#0b0a0c'),1.,0)
    V=[];Cc=[];Tt=[]
    for i,(p,e,k) in enumerate(gr):o=k*6.28;V+=[p+R[:,0]*math.cos(o+g_)*e*f_+R[:,1]*math.sin(o+g_)*e*f_ for g_,f_ in((0,1.3),(1.9,.7),(3.5,1.),(4.9,.6))];Cc+=[np.r_[L_('#141215') if k<.6 else L_('#5a5452'),1.]]*4;Tt+=[(4*i,4*i+1,4*i+2),(4*i,4*i+2,4*i+3)]
    C.F.put(np.array(V),np.array(Cc),np.array(Tt),0)
    n=150;P=np.stack([at(x0+q.uniform(-3.2,3.2)*w,q.uniform(-1.05,1.05)*h,.10) for _ in range(n)]);darts(P,-R[:,0]+R[:,1]*q.uniform(-.25,.25,n)[:,None],q.uniform(.008,.05,n),q.uniform(.0010,.0036,n),A([L_(c_) for c_ in('#33304a','#12121a','#57517a')])[np.arange(n)%3],1.,0)
    n=46;P=np.stack([at(x0+q.uniform(-3.4,3.4)*w,q.uniform(-1,1)*h,.13) for _ in range(n)]);darts(P,-R[:,0]+R[:,1]*q.uniform(-.12,.12,n)[:,None],q.uniform(.02,.08,n),q.uniform(.0007,.0018,n),np.where((np.arange(n)%2)[:,None]==0,LI,EM),1.,0)
