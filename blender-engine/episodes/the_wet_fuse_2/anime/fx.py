# Effects: sharp sparks, angular chips, flat two-tone dust, manga lines, the kinetic cable. No rings, no soft blobs.
from geo import *;from world import Chunks,rocks_,RT,rotv
import rig,random
from rig import tube
L_=lambda h,k=1.:lin(h)*k
EM,EH,WH,CR=L_('#FB923C',1.12),L_('#FFD29A',1.1),A([1.,1,1]),L_('#FB923C',1.1);VI,VC=L_('#FB923C',1.05),L_('#FFF1DC');GO=L_('#FACC15',1.1);INKC=L_('#0D0D12');DUST=L_('#F7F1E3');ASH=L_('#ffffff');MOTE=L_('#FFF3CE',1.05);SKY=L_('#bfe4ff');VIO=L_('#625279')
mat('du1','#e9dcc4','#c9b592',rim=.3,recv=0)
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
def lines(t,d,c,n=30,ext=(2.,2.),L=(.6,2.),w=.008,col=WH,a=.8,seed=0,spd=9.,span=6.,add=0,clear=.0,deep=0.):
    # thin tapered manga lines pointing in from the edges of the frame. They never reach the middle and never touch a face
    if a<.04:return
    m=int((16+n*.42)*(1+deep));q=np.random.RandomState((int(t*24)*7919+seed*101)%2**31);R=C.cam['R'];z=.42;h=math.tan(C.cam['fov']/2)*z;w_=h*1080/1920;b=q.uniform(0,2*pi,m);r0=q.uniform(.90-.34*deep,1.16-.10*deep,m)+.10*(q.random(m)<.5);wd=q.uniform(.0035,.0105,m)*(1+.5*deep);cs,sn=np.cos(b),np.sin(b);ok=np.ones(m,bool)
    for H_ in HEADS:
        v=H_-C.cam['pos'];zz=-(v@R[:,2])
        if zz>.2:hx_=(v@R[:,0])/(zz*w_/z);hy_=(v@R[:,1])/(zz*h/z);rr=.24/(zz*w_/z);ok&=~(np.hypot(cs*r0-hx_,(sn*r0-hy_)*1920/1080)<rr+.08)
    b,r0,wd=b[ok],r0[ok],wd[ok]
    if not len(b):return
    at=lambda r,g:C.cam['pos']-R[:,2]*z+R[:,0]*(np.cos(g)*r*w_)[:,None]+R[:,1]*(np.sin(g)*r*h)[:,None]
    V=np.stack([at(r0+.015,b+.003),at(np.full(len(b),1.75),b-wd*.4),at(np.full(len(b),1.75),b+wd*1.55)],1).reshape(-1,3);C.F.put(V,np.r_[lin('#2b2f55'),min(1.,a*.75)],np.arange(3*len(b)).reshape(-1,3),0);V=np.stack([at(r0,b),at(np.full(len(b),1.75),b-wd),at(np.full(len(b),1.75),b+wd)],1).reshape(-1,3);C.F.put(V,np.r_[A(col)*1.,min(1.,a*.95)],np.arange(3*len(b)).reshape(-1,3),0)
def slash(c,x,y,R,a0,a1,w,k=1.,col=VI,core=VC,sq=1.,n=30,tail=1.3):   # crescent: solid colour, bright edge, sharp ends. a1 is the leading end
    if k<=0 or abs(a1-a0)<.02:return
    x=nz(x);y=nz(y);N=np.cross(x,y);a=np.linspace(a0,a1,n);u=np.linspace(0,1,n);pr=(u**.75*(1-u)**.42*1.75)*k;rim=lambda r:A(c,float)+np.cos(a)[:,None]*x*r[:,None]+np.sin(a)[:,None]*y*r[:,None]*sq
    for (o,i,cl_,al,ad) in((1.02,-1.25,col*.55,.45,0),(1.,-.85,col,1.,0),(1.,-.34,core,1.,0)):
        O=rim(R*o*np.ones(n));I=rim(R*o+w*i*pr);V=np.concatenate([O,I]);j=np.arange(n-1);C.F.put(V,np.r_[cl_,al],np.concatenate([np.stack([j,j+n,j+n+1],1),np.stack([j,j+n+1,j+1],1)]),ad)
PUF=dict(st=(L_('#dfe9f5'),L_('#ffffff')),du1=(L_('#e3cfa9'),L_('#fbf3e2')),du2=(L_('#d6bd90'),L_('#f2e3c6')),du3=(L_('#c5a878'),L_('#e6d2ac')))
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
    ok=clear_(P_,.24);u1,u2=q.uniform(.4,1.4,m),q.uniform(.5,1.3,m);darts(P_[ok],-D[ok],(R*.20*u1*(1-a)**.5)[ok],(h*.055*u2*(1-a)**.4)[ok],np.where((np.arange(m)%3==0)[:,None],A(col)*2.2,A(col)*1.25)[ok],1.,0,.18)
def flash(c,s,k,col=(WH,VI,INKC),seed=0,rot=0.):   # impact star in ink, colour and white
    if k<=0:return
    star(c,s*1.25*k,col[2],9,rot+.2,.30,1,0,.02,seed+1);star(c,s*k,col[1],9,rot,.26,1,0,.05,seed);star(c,s*.62*k,col[0],8,rot+.1,.28,1,0,.08,seed+2)
def zig(a,b,seed,amp=.05,n=7):
    q=np.random.RandomState(seed);u=np.linspace(0,1,n)[:,None];d=A(b,float)-A(a,float);return A(a,float)+d*u+q.normal(0,amp,(n,3))*np.sin(pi*u)

def lobes(P,r,D=None,m='st',al=.95,seed=0,st=1.):   # rounded cel steam or dust: a scalloped cloud with a lit crown, stretched along D
    P=np.atleast_2d(P).astype(float);n=len(P);r=np.broadcast_to(r,(n,));d=np.linalg.norm(P-C.cam['pos'],axis=1);ok=(r>.004)&(d>(.5 if m=='st' else 1.5))&clear_(P,.17);r=np.minimum(r,np.maximum(0,(d-(.4 if m=='st' else 1.2))*.14));R=C.cam['R'];X,Y=R[:,0],R[:,1];dk,lt_=PUF[m];al=np.broadcast_to(al,(n,))
    for i in np.argsort(-d):
        if not ok[i]:continue
        q=np.random.RandomState(i*7+seed);x,y=X,Y
        if D is not None:e=np.broadcast_to(D,(n,3))[i];e2=X*(e@X)+Y*(e@Y);x=nz(e2) if np.linalg.norm(e2)>.05 else X;y=np.cross(R[:,2],x)
        a=np.linspace(0,2*pi,29)[:-1];k=q.randint(3,6);w=(.80+.34*np.abs(np.sin(a*k/2+q.uniform(0,3)))**.7)*(1+.12*np.sin(a+q.uniform(0,6)));f=lambda sc,dx,dy,dz:P[i]+x*((np.cos(a)*w*sc*st+dx)*r[i])[:,None]+y*((np.sin(a)*w*sc+dy)*r[i])[:,None]+R[:,2]*dz
        for sc,dx,dy,c_,dz in((1.05,0,0,dk*.78,0.),(1.,0,0,dk,.003),(.76,-.10,.16,lt_,.006)):V=f(sc,dx,dy,dz);C.F.put(np.concatenate([V.mean(0)[None],V]),np.r_[c_,al[i]],[(0,1+j,1+(j+1)%28) for j in range(28)],0)
def steam(c,d,t,t0,n=7,v=1.3,r=.10,life=.55,seed=0,sp=.35):   # a jet that puffs out of a vent and thins away
    a=t-t0
    if not 0<=a<life:return
    q=np.random.RandomState(seed);D=nz(d)+q.normal(0,sp,(n,3));L=life*q.uniform(.6,1,n);k=np.clip(a/L,0,1);e=1-(1-k)**2.6;P=A(c,float)+D*(q.uniform(.25,1.,n)*v*life)[:,None]*e[:,None]+A([0,0,.25*a]);lobes(P[k<1],(r*q.uniform(.5,1.,n)*np.minimum(1,.35+k*3)*(1-k)**.8)[k<1],nz(d),'st',.92,seed,1.35)
def puffd(c,t,t0,n=12,r=.20,life=1.,v=1.4,up=.5,d=(0,0,0),seed=0,m='du1',z0=0.):   # floor dust in the same rounded cel shapes
    a=t-t0
    if a<0:return
    q=np.random.RandomState(seed);b=q.uniform(0,2*pi,n);L=life*q.uniform(.55,1,n);k=np.clip(a/L,0,1);e=1-(1-k)**2.6;s=q.uniform(.4,1,n)*v;P=A(c,float)+np.stack([np.cos(b)*s*e,np.sin(b)*s*e*.8,q.uniform(.05,1,n)*up*e],1)+A(d,float)*(e*L)[:,None];R=r*q.uniform(.5,1.15,n)*np.minimum(1,.3+k*5)*(1-k)**.8;P[:,2]=np.maximum(P[:,2],z0+R*.4);m_=k<1;D=np.stack([np.cos(b),np.sin(b)*.4,np.full(n,.18)],1);lobes(P[m_],R[m_]*.80,D[m_],m,.95,seed,2.1)
class Glass:   # tumbling panes: flat jagged shards
    def __init__(s,n,seed,p0,v0,size=(.06,.34),g=9.8,floor=0.):
        q=np.random.RandomState(seed);s.n=n;s.p=np.asarray(p0(q,n),float);s.v=np.asarray(v0(q,n),float);sz=q.uniform(0,1,n)**2*(size[1]-size[0])+size[0];a=np.sort(q.uniform(0,2*pi,(n,4)),1)+np.array([0,.3,.6,.9]);s.B=np.stack([np.cos(a)*q.uniform(.4,1,(n,4)),np.sin(a)*q.uniform(.3,.8,(n,4)),np.zeros((n,4))],2)*sz[:,None,None];s.ax=q.normal(size=(n,3));s.w=q.uniform(2,8,n)*np.where(q.random(n)<.5,1,-1);s.a0=q.uniform(0,6,n);s.g=g;s.fl=floor;disc=s.v[:,2]**2+2*g*np.maximum(s.p[:,2]-(floor or 0),0);s.t1=(s.v[:,2]+np.sqrt(disc))/g if floor is not None else np.full(n,99.)
    def draw(s,t,near=1.2):
        if t<0:return
        a=np.minimum(t,s.t1);P=s.p+s.v*a[:,None]+A([0,0,-.5*s.g])*(a*a)[:,None];R=rotv(s.ax,s.a0+s.w*a);land=t>=s.t1;R[land]=np.eye(3);P[land,2]=(s.fl or 0)+.012;V=np.einsum('nij,nkj->nki',R,s.B)+P[:,None];d=np.linalg.norm(P-C.cam['pos'],axis=1);ok=(d>near)&clear_(P,.22);V=V[ok];n=len(V)
        if n:o=np.arange(n)[:,None,None]*4;T=np.concatenate([A([t_])+o[:,0] for t_ in((0,1,2),(0,2,3),(2,1,0),(3,2,0))]);[C.fr.add(Mesh(V.reshape(-1,3),T[(np.arange(len(T))%n)%3==k],m_,0.,True,cast=False)) for k,m_ in enumerate(('glass','glass2','glass3')) if ((np.arange(len(T))%n)%3==k).any()];sp=np.sin(s.a0+t*9)[ok]>.80;darts(P[ok][sp]-C.cam['R'][:,0]*.05,C.cam['R'][:,0],.10,.012,WH,1.,0,.5)

def ring(c,t,t0,R=.6,N=(1,0,0),life=.16,w=.030,col=WH,seg=40):   # the shock of a blow: a crown of torn slivers flying outwards. Never a closed hoop, never across a face
    a=(t-t0)/life
    if not 0<=a<1:return
    N=nz(N);X=nz(np.cross(N,A([.1,.2,1.])));Y=np.cross(N,X);e=.30+.70*(1-(1-a)**2.4);q=random.Random(int(t0*1000)+int(R*100));b=q.uniform(0,2*pi);m=7
    for k in range(m):
        b+=2*pi/m*q.uniform(.75,1.25);L=q.uniform(.14,.42)*(1-.45*a);r0=R*e*q.uniform(.82,1.16);ww=w*q.uniform(1.1,2.3)*(1-a)**.7*(R/.6);g=np.linspace(-L,L,9)+b;h=np.linspace(-1,1,9)
        D=X*np.cos(g)[:,None]+Y*np.sin(g)[:,None];V=A(c)+D*(r0*(1+.07*h*(1 if k%2 else -1)))[:,None]
        if not clear_(V,.24).all():continue
        o=np.arange(8);u=ww*(1-np.abs(h)**1.7);C.F.put(np.concatenate([V,V+D*u[:,None]]),np.r_[A(col),1.],np.concatenate([np.stack([o,o+9,o+10],1),np.stack([o,o+10,o+1],1)]),0)
class Plates:   # curved pieces of armour: each one a thick, bent, broken-edged shell plate
    nv=32
    def __init__(s,n,seed,p0,v0,size,m='shellc',g=9.8,ink=.9,spin=(3,11)):
        q=np.random.RandomState(seed);s.n=n;s.p=np.asarray(p0(q,n),float);s.v=np.asarray(v0(q,n),float);sz=q.uniform(0,1,n)**1.5*(size[1]-size[0])+size[0];s.ax=q.normal(size=(n,3));s.ax/=np.linalg.norm(s.ax,axis=1)[:,None];s.w=q.uniform(*spin,n)*np.where(q.random(n)<.5,1,-1);s.a0=q.uniform(0,6,n);s.g=g;s.m=m;s.ink=ink
        u=np.linspace(-1,1,4);U,W=np.meshgrid(u,u);B=[]
        for i in range(n):
            cu=q.uniform(.7,1.25);x=U+q.uniform(-.16,.16,(4,4))*(np.abs(U)>.9);y=W*q.uniform(.7,1.15)+q.uniform(-.20,.20,(4,4))*(np.abs(W)>.9);an=x*cu;X=np.sin(an)/cu;Z=(np.cos(an)-1)/cu;P=np.stack([X,y,Z],-1);Nn=np.stack([np.sin(an),np.zeros((4,4)),np.cos(an)],-1);B.append(np.concatenate([P.reshape(-1,3),(P-Nn*.13).reshape(-1,3)])*sz[i])
        s.B=A(B);F=[]
        for i in range(3):
            for j in range(3):a=i*4+j;F+=[(a,a+1,a+5),(a,a+5,a+4),(16+a,16+a+5,16+a+1),(16+a,16+a+4,16+a+5)]
        E=[0,1,2,3,7,11,15,14,13,12,8,4]
        for a,b in zip(E,E[1:]+E[:1]):F+=[(a,16+a,16+b),(a,16+b,b)]
        s.T=(np.asarray(F)[None]+np.arange(n)[:,None,None]*32).reshape(-1,3).astype(np.int32)
    def mesh(s,t):
        P=s.p+s.v*t+A([0,0,-.5*s.g*t*t]);R=rotv(s.ax,s.a0+s.w*t);V=np.einsum('nij,nkj->nki',R,s.B)+P[:,None];return Mesh(V.reshape(-1,3),s.T,s.m,s.ink,True)

CYA,CYL,CYD,STM=L_('#22D3EE'),L_('#c9fbff'),L_('#0E7490'),L_('#e6eef2');GRY=(L_('#9aa3ad'),L_('#c7ced6'));SPR=(L_('#a9e4f5'),L_('#ffffff'));PUF['gr']=GRY;PUF['wa']=SPR;PUF['sd']=(L_('#b9dcc0'),L_('#eef8dc'));PUF['wd']=(L_('#c79f72'),L_('#f2dcba'))
def tris_put(V,col,T,add=0):   # V (n,k,3), one colour per item
    n,k,_=V.shape
    if not n:return
    c=np.ones((n,k,4));c[...,:3]=np.broadcast_to(col,(n,3))[:,None] if np.ndim(col)<3 else col;C.F.put(V.reshape(-1,3),c.reshape(-1,4),(np.asarray(T)[None]+np.arange(n)[:,None,None]*k).reshape(-1,3),add)
_BA=np.arange(18)*2*pi/18;_BT=A([(0,i,i+1) for i in range(1,17)])
def bubs(P,r,face=.17):   # crisp cel bubbles: deep rim, white body, pale belly, one glint
    P=np.atleast_2d(np.asarray(P,float));n=len(P);r=np.broadcast_to(np.asarray(r,float),(n,))
    if not n:return
    d=np.linalg.norm(P-C.cam['pos'],axis=1);ok=(r>.0015)&(d>.5)&clear_(P,face);P,r,d=P[ok],np.minimum(r[ok],d[ok]*.10),d[ok]
    if not len(P):return
    o=np.argsort(-d);P,r=P[o],r[o];X,Y,Z=C.cam['R'].T;disc=lambda k,dx,dy,dz,sx=1.,sy=1.:P[:,None]+X*((np.cos(_BA)*k*sx+dx)*r[:,None])[...,None]+Y*((np.sin(_BA)*k*sy+dy)*r[:,None])[...,None]+Z*dz
    n=len(P);L=[(disc(1.13,0,0,0.),CYD),(disc(1.,0,0,.002),WH),(disc(.70,.13,-.15,.004),CYL),(disc(.17,-.40,.42,.006),WH)];V=np.stack([v for v,_ in L],1).reshape(n,72,3);c=np.ones((n,72,4))
    for k,(_,q) in enumerate(L):c[:,k*18:k*18+18,:3]=q
    T=np.concatenate([_BT+18*k for k in range(4)]);C.F.put(V.reshape(-1,3),c.reshape(-1,4),(T[None]+np.arange(n)[:,None,None]*72).reshape(-1,3),0)
def rise(c,t,t0,n=20,r=(.01,.05),ext=(.2,.2,.2),v=(.6,1.6),d=(0,0,0),dr=2.2,life=2.2,seed=0,sway=.05,face=.17):   # a burst of bubbles: thrown along d, braked by the water, then floating up
    a=t-t0
    if a<0:return
    q=np.random.RandomState(seed);L=life*q.uniform(.45,1,n);k=a/L;m=k<1;S=q.uniform(-1,1,(n,3))*A(ext);D=(A(d,float)+q.normal(0,.35,(n,3))*max(.3,np.linalg.norm(d)))*q.uniform(.4,1.1,n)[:,None];e=(1-math.exp(-dr*a))/dr;P=A(c,float)+S+D*e;P[:,2]+=q.uniform(*v,n)*(a-(1-math.exp(-3*a))/3);P[:,0]+=sway*np.sin(a*5+S[:,0]*40)*min(1,a*3);R=q.uniform(0,1,n)**2*(r[1]-r[0])+r[0];R=R*np.minimum(1,.4+a*9)*np.where(k>.85,np.maximum(0,(1-k)/.15),1);bubs(P[m],R[m],face)
def arcband(c,X,Y,R,a0,a1,w,col,n=26,z=0.,peak=.5):   # crescent: fattest at 'peak', needle sharp at both ends
    u=np.linspace(0,1,n);a=a0+(a1-a0)*u;h=np.where(u<peak,u/peak,(1-u)/(1-peak))**.75*w;D=np.cos(a)[:,None]*X+np.sin(a)[:,None]*Y;V=np.concatenate([A(c)+D*(R-h*.5)[:,None],A(c)+D*(R+h*.5)[:,None]])+C.cam['R'][:,2]*z;i=np.arange(n-1);C.F.put(V,np.r_[A(col),1.],np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)]),0)
def blast(c,t,t0,N=(-.8,-.6,.1),R=1.,life=.42,v=(0,0,0),seed=0,k=1.,core=1.):   # Zara's snap: a burning orange ring in crescents with star glints, as on the sheet
    a=(t-t0)/life
    if not 0<=a<1:return
    N=nz(N);X=nz(np.cross(N,A([.05,.1,1.])));Y=np.cross(N,X);c=A(c,float)+A(v,float)*(t-t0);e=.22+.78*(1-(1-a)**2.3);r=R*e;w=.17*R*k*(1-a)**.65*(.5+.5*e);q=np.random.RandomState(seed);b0=q.uniform(0,6.28)+a*.8
    for j,(u0,u1,pk_) in enumerate(((0,2.35,.42),(2.55,4.35,.6),(4.5,6.1,.45))):arcband(c,X,Y,r,b0+u0,b0+u1,w*1.35,L_('#d9581a'),z=0.,peak=pk_);arcband(c,X,Y,r,b0+u0+.03,b0+u1-.03,w,EM,z=.006,peak=pk_);arcband(c,X,Y,r*.995,b0+u0+.10,b0+u1-.10,w*.48,VC,z=.012,peak=pk_)
    arcband(c,X,Y,r*.72,b0+1.2,b0+2.9,w*.32,EH,z=.004);arcband(c,X,Y,r*.76,b0+4.3,b0+5.6,w*.26,EH,z=.004)
    for j in range(6):
        g=b0+j*1.05+q.uniform(-.2,.2);p=c+(X*math.cos(g)+Y*math.sin(g))*r
        if clear_(p[None],.20)[0]:s=R*q.uniform(.12,.24)*(1-a)**.6*k;star(p,s,EM,4,g,.13,1,0,.016,j,.15);star(p,s*.62,WH,4,g,.13,1,0,.022,j,.15)
    if core and a<.45:s=R*.42*(1-a/.45)**.6*k;star(c,s,EM,9,seed*.7,.34,1,0,.02,seed+int(a*20),.5);star(c,s*.66,EH,8,seed*.7+.2,.36,1,0,.026,seed+1,.5);star(c,s*.38,WH,8,seed*.7,.4,1,0,.032,seed+2,.4)
def jet(c,d,t,L=.5,w=.07,seed=0):   # flame of a wrist thruster: three nested blades that flicker
    d=nz(d);q=random.Random(int(t*30)*31+seed);S=nz(np.cross(d,view(A(c,float))));n=9;u=np.linspace(0,1,n)
    for k,(col,l_,w_) in enumerate(((L_('#d9581a'),1.12,1.25),(EM,1.,1.),(EH,.72,.62),(WH,.45,.34))):
        l=L*l_*q.uniform(.85,1.1);h=w*w_*np.interp(u,[0,.16,.5,1],[.62,1.,.62,0]);wob=S*(np.sin(u*7+t*50+seed)*.12*w*u)[:,None];X=A(c,float)+d*(u*l)[:,None]+wob;V=np.concatenate([X-S*h[:,None],X+S*h[:,None]])+C.cam['R'][:,2]*.004*k;i=np.arange(n-1);C.F.put(V,np.r_[col,1.],np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)]),0)
def drops(c,t,t0,n=40,d=(0,0,1),sp=.5,v=(2,6),r=(.012,.05),life=1.2,g=9.8,seed=0,ext=(.1,.1,.05),face=.17,floor=None,drag=0.):   # sea spray: bright tear-shaped drops
    a=t-t0
    if a<0:return
    q=np.random.RandomState(seed);L=life*q.uniform(.5,1,n);D=nz(d)+q.normal(0,sp,(n,3));D/=np.linalg.norm(D,axis=1)[:,None];V=D*q.uniform(*v,n)[:,None];e=a if not drag else (1-math.exp(-drag*a))/drag;P=A(c,float)+q.uniform(-1,1,(n,3))*A(ext)+V*e+A([0,0,-.5*g*a*a]);W=V*(1 if not drag else math.exp(-drag*a))+A([0,0,-g*a]);s=np.linalg.norm(W,axis=1)+1e-6;R=(q.uniform(0,1,n)**1.6*(r[1]-r[0])+r[0])*np.minimum(1,(1-np.clip(a/L,0,1))*5);m=(a<L)&(R>.001)&clear_(P,face)&(np.linalg.norm(P-C.cam['pos'],axis=1)>1.5)
    if floor is not None:m&=P[:,2]>floor
    if not m.any():return
    P,W,R=P[m],W[m]/s[m][:,None],R[m];l=R*np.clip(s[m]*.55,1.6,6.);darts(P-W*l[:,None]*1.08,W,l*2.16,R*1.28,SPR[0]*.85,1.,0,.62);darts(P-W*l[:,None],W,l*2,R,WH,1.,0,.62)
def sheet_(pts,w,t,seed=0,col=(SPR[0],WH),frill=.5):   # a ribbon of water along pts with a torn, scalloped upper edge
    X=np.asarray(pts,float);n=len(X);u=np.linspace(0,1,n);T=np.gradient(X,axis=0);S=np.cross(T,view(X));S/=np.linalg.norm(S,axis=1)[:,None]+1e-9
    if S[n//2]@A([0,0,1.])<0:S=-S
    w=np.broadcast_to(w,(n,));e=1+frill*(np.abs(np.sin(u*19+seed+t*9))**.6-.4)+frill*.5*np.sin(u*47+seed*3-t*13);i=np.arange(n-1);F=np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)])
    for k,(c_,a,b) in enumerate(((col[0]*.80,-.14,1.10),(col[0],-.10,1.03),(col[1],.02,.80))):C.F.put(np.concatenate([X+S*(w*a)[:,None],X+S*(w*b*e)[:,None]])+C.cam['R'][:,2]*.004*k,np.r_[c_,1.],F,0)
    for k in range(4):   # inner flow lines
        o=.16+.17*k;h=.010+.02*w*.5;m=slice(int(n*(.08+.07*k)),int(n*(.70+.06*k)));Y=X+S*(w*o*e**.5)[:,None];Y=Y[m];hh=(np.sin(np.linspace(0,pi,len(Y)))*h[m])[:,None]
        if len(Y)>3:j=np.arange(len(Y)-1);q=len(Y);C.F.put(np.concatenate([Y-S[m]*hh,Y+S[m]*hh])+C.cam['R'][:,2]*.014,np.r_[col[0],1.],np.concatenate([np.stack([j,j+q,j+q+1],1),np.stack([j,j+q+1,j+1],1)]),0)
# ---- the dock chain
_LA=np.arange(12)*2*pi/12;_LB=np.arange(6)*2*pi/6;_LF=np.concatenate([[(i*6+j,((i+1)%12)*6+j,((i+1)%12)*6+(j+1)%6),(i*6+j,((i+1)%12)*6+(j+1)%6,i*6+(j+1)%6)] for i in range(12) for j in range(6)])
CL,CW,CR_,CP_=.047,.0275,.0098,.0735
def smooth(P,n=90):   # Catmull-Rom through control points, evenly spaced
    P=np.asarray(P,float)
    if len(P)==2:return P[0]+(P[1]-P[0])*np.linspace(0,1,n)[:,None]
    Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):u=np.linspace(0,1,24)[:,None];a,b,c,d=Q[i-1:i+3];o.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    X=np.vstack(o);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))];g=np.linspace(0,s[-1],n);return np.stack([np.interp(g,s,X[:,k]) for k in range(3)],1)
def chain(P,hook=True,k=1.,up=(0,0,1.),m='steelc',ink=.75,sm_=True):   # links along a path. The hook end is fixed, so new links slide out of the cuff
    X=smooth(P,max(60,40*len(P))) if sm_ else np.asarray(P,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))];LN_=s[-1];n=int(LN_/(CP_*k))
    if n<1:return
    g=LN_-CP_*k*(np.arange(n)+.5);at=lambda g:np.stack([np.interp(g,s,X[:,j]) for j in range(3)],1);c=at(g);T=at(np.minimum(LN_,g+CP_*k*.45))-at(np.maximum(0,g-CP_*k*.45));T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    U=np.broadcast_to(A(up,float),T.shape);S=np.cross(T,U);l=np.linalg.norm(S,axis=1)[:,None];S=np.where(l>.12,S/(l+1e-9),np.cross(T,A([0,1.,0])));S/=np.linalg.norm(S,axis=1)[:,None]+1e-9;V_=np.cross(S,T);e=(np.arange(n)%2)[:,None];x=np.where(e==0,S*.77+V_*.64,V_*.77-S*.64);nn=np.cross(T,x)
    ca,sa=np.cos(_LA),np.sin(_LA);ax=ca*CW+np.sign(np.round(ca,6))*(CL-CW);C0=c[:,None]+T[:,None]*(ax*k)[None,:,None]+x[:,None]*(sa*CW*k)[None,:,None];O=T[:,None]*ca[None,:,None]+x[:,None]*sa[None,:,None];V=C0[:,:,None]+CR_*k*(O[:,:,None]*np.cos(_LB)[None,None,:,None]+nn[:,None,None]*np.sin(_LB)[None,None,:,None]);C.fr.add(Mesh(V.reshape(-1,3),(_LF[None]+np.arange(n)[:,None,None]*72).reshape(-1,3),m,ink))
    if hook:hook_(X[-1],T[0],x[0],k)
def hook_(p,d,x,k=1.):   # iron dock hook: eye, shank, curved point
    d=nz(d);x=nz(x-d*(x@d));a=np.linspace(-2.2,1.35,12);R=.046*k;c=p+d*(.105*k)+x*0;Q=[p+d*.005*k,p+d*.040*k]+[c+(-x*np.cos(q)+d*np.sin(q))*R for q in a[::-1]*-1][0:0]
    Q=np.vstack([[p,p+d*.030*k,p+d*.060*k-x*.004*k],[c+x*(-math.cos(q)*R)+d*(math.sin(q)*R) for q in np.linspace(-.35,3.3,11)]]);r=np.interp(np.linspace(0,1,len(Q)),[0,.2,.6,.9,1],[.013,.014,.017,.012,.002])*k;v,f=tube(Q,r,np.cross(d,x),9);B=Build();B.add(v,f,'steelc',.8,False);C.fr.add(B.mesh())
def taut(a,b,sag=.0,n=3):a,b=A(a,float),A(b,float);return [a+(b-a)*u-A([0,0,4*sag*u*(1-u)]) for u in np.linspace(0,1,n)]
