# Effects: sharp sparks, angular chips, flat two-tone dust, manga lines, the kinetic cable. No rings, no soft blobs.
from geo import *;from world import Chunks,rocks_,RT,rotv,PB,PA,S0
import rig,random
from rig import tube
L_=lambda h,k=1.:lin(h)*k
EM,EH,VI,VC,WH,CR,AM=L_('#FF5500',1.2),L_('#FFAE00',1.3),L_('#8B5CF6',1.15),L_('#DDD6FE'),A([1.,1,1]),L_('#F0302a'),L_('#FF9E00',1.2);INKC=L_('#0D0D12');DUST=L_('#443936');ASH=L_('#6e6460')
mat('du1','#4a4042','#2a2428',rim=.5,recv=0);mat('du2','#5d4f4c','#342b2d',rim=.5,recv=0);mat('du3','#2f2a30','#1b181d',rim=.5,recv=0);MN['rubl']=len(MT);MT.append([*MT[MN['rub']]]);MT[-1][9]=0
mat('deb','#24232d','#111117',rim=.45,recv=0);mat('deb2','#32303c','#17161e',rim=.45,recv=0);mat('deb3','#1a1922','#0d0c12',rim=.45,recv=0);mat('cabc','#DDD6FE',em=1,k=1.15,fog=.2);mat('cabv','#8B5CF6',em=1,k=1.2,fog=.2);mat('cabh','#ffffff',em=1,fog=.1)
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
    V=V[m];L=L[m];P=A(c,float)+V*a*(1-.25*a)+A([0,0,-.5*g*a*a]);W=V+A([0,0,-g*a]);sp_=np.linalg.norm(W,axis=1);k=1-a/L;dist=np.linalg.norm(P-C.cam['pos'],axis=1);ok=dist>.25;c_=A([col[i%len(col)] for i in range(n)])[m];darts(P[ok],-W[ok]/sp_[ok][:,None],(.03+sp_[ok]*.030)*(.35+.65*k[ok]),w*np.clip(dist[ok]/3,.35,1.6)*(.3+.7*k[ok]),c_[ok],1.,add,.25)
def stream(c,d,t,n=70,v=(2,7),sp=.35,life=.45,seed=2,w=.010,col=(EH,WH,EM),rate=1.,g=6.):   # endless grinding sparks
    q=np.random.RandomState(seed);L=life*q.uniform(.4,1,n);ph=q.random(n);a=((t*rate/L+ph)%1)*L;it=np.floor(t*rate/L+ph);q2=np.random.RandomState(7);D=nz(d)+np.sin(it[:,None]*A([12.9,78.2,37.7])+ph[:,None]*A([311.,177,93]))*sp;D/=np.linalg.norm(D,axis=1)[:,None];V=D*q.uniform(*v,n)[:,None];P=A(c,float)+V*a[:,None]+A([0,0,-.5*g])*(a*a)[:,None];W=V+A([0,0,-g])*a[:,None];s_=np.linalg.norm(W,axis=1);k=1-a/L;dist=np.linalg.norm(P-C.cam['pos'],axis=1);darts(P,-W/s_[:,None],(.02+s_*.026)*(.3+.7*k),w*np.clip(dist/3,.3,1.6)*(.3+.7*k),A([col[i%len(col)] for i in range(n)]),1.,0,.25)
def lines(t,d,c,n=30,ext=(2.,2.),L=(.6,2.),w=.008,col=WH,a=.8,seed=0,spd=9.,span=6.,add=0,clear=.0):   # razor speed lines running along d around c
    q=np.random.RandomState(seed);d=nz(d);R=C.cam['R'];s=nz(np.cross(d,R[:,2]));u=np.cross(d,s);x=q.uniform(-1,1,n)*ext[0];y=q.uniform(-1,1,n)*ext[1];x=np.where(abs(x)<clear,np.sign(x)*(clear+.1),x);z=((q.random(n)+t*spd/span)%1-.5)*span;P=A(c,float)+s*x[:,None]+u*y[:,None]+d*z[:,None];dd=np.linalg.norm(P-C.cam['pos'],axis=1);m=dd>.7;darts(P[m],-d[None].repeat(m.sum(),0),q.uniform(*L,n)[m],w*np.clip(dd[m]/3,.4,2),col,a,add,.2)
def slash(c,x,y,R,a0,a1,w,k=1.,col=VI,core=VC,sq=1.,n=30,tail=1.3):   # crescent: solid colour, bright edge, sharp ends. a1 is the leading end
    if k<=0 or abs(a1-a0)<.02:return
    x=nz(x);y=nz(y);N=np.cross(x,y);a=np.linspace(a0,a1,n);u=np.linspace(0,1,n);pr=(u**.75*(1-u)**.42*1.75)*k;rim=lambda r:A(c,float)+np.cos(a)[:,None]*x*r[:,None]+np.sin(a)[:,None]*y*r[:,None]*sq
    for (o,i,cl_,al,ad) in((1.02,-1.25,col*.55,.45,0),(1.,-.85,col,1.,0),(1.,-.34,core,1.,0)):
        O=rim(R*o*np.ones(n));I=rim(R*o+w*i*pr);V=np.concatenate([O,I]);j=np.arange(n-1);C.F.put(V,np.r_[cl_,al],np.concatenate([np.stack([j,j+n,j+n+1],1),np.stack([j,j+n+1,j+1],1)]),ad)
PUF=dict(du1=(L_('#3b3033'),L_('#5c4c4a')),du2=(L_('#453939'),L_('#6b5a55')),du3=(L_('#251f26'),L_('#3d3338')))
_pa=np.linspace(0,2*pi,29)[:-1]
def puffs(P,r,m='du1',k=None,seed=0):   # painted anime dust: lobed two-tone shapes facing the lens, thinning into wisps
    P=np.atleast_2d(P);n=len(P);r=np.broadcast_to(r,(n,));k=np.zeros(n) if k is None else np.broadcast_to(k,(n,));d=np.linalg.norm(P-C.cam['pos'],axis=1);r=np.minimum(r,np.maximum(0,(d-.4)*.34));ok=(r>.006)&clear_(P,.16)
    o=np.argsort(-d);R=C.cam['R'];X,Y=R[:,0],R[:,1];dk,lt_=PUF[m];T0=A([(0,1+i,1+(i+1)%28) for i in range(28)]);Vs=[];Cs=[];Ts=[];c=0
    for i in o:
        if not ok[i]:continue
        q=np.random.RandomState(i*13+seed);n1=q.randint(4,7);ph=q.uniform(0,6.28);sq=q.uniform(.72,1.);L=1.+.20*np.abs(np.sin(_pa*n1/2+ph))-.10+.05*np.sin(_pa*3+ph*2);x=np.cos(_pa)*L;y=np.sin(_pa)*L*sq;al=.92*(1-k[i])**.45
        for sc,dx,dy,cl_,a in((1.,0,0,dk,al),(.70,-.13,.20,lt_,al),(.30,.42,.34,lt_,al*.8)):
            c0=P[i]+(X*dx+Y*dy)*r[i]+R[:,2]*(.004*sc);e=c0+(X*x[:,None]+Y*y[:,None])*r[i]*sc;Vs.append(np.concatenate([c0[None],e]));Cs.append(np.tile(np.r_[cl_,a],(29,1)));Ts.append(T0+c);c+=29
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
        b=2*pi*(i+q.uniform(-.3,.3))/n;D=nz(A([math.cos(b),math.sin(b),q.uniform(.15,.9)*h]));o=A(c,float)+A([math.cos(b),math.sin(b),0])*R*(.10+.45*e);L=R*q.uniform(.5,1.1)*(.35+.65*e);T_=nz(np.cross(D,view(o)));W=R*q.uniform(.025,.065)*w;poly([o-T_*W,o+D*L*.45-T_*W*.75,o+D*L,o+D*L*.40+T_*W*.8,o+T_*W],col*(1. if i%3 else .55),1.)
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
def lensdebris(u,seed=5):   # full-screen wall of jagged basalt and charcoal dust, left to right. u 0..1
    if not 0<=u<=1:return
    R=C.cam['R'];dz=.60;h=math.tan(C.cam['fov']/2)*dz;w=h*1080/1920;c0=C.cam['pos']-R[:,2]*dz;q=np.random.RandomState(seed);x0=(-4.6+9.2*u)*w*1.02   # centre of the wall in screen units
    at=lambda x,y,z=0.:c0+R[:,0]*x+R[:,1]*y+R[:,2]*z
    # back sheet: overlapping torn slabs cover every pixel at the centre
    for lay,(m,z,sx) in enumerate((('deb3',-.10,2.62),('deb',-.05,2.45))):
        ny,nx=9,6
        for i in range(ny):
            for j in range(nx):
                cy=(-1.2+2.4*i/(ny-1)+q.uniform(-.05,.05))*h;cx=x0+(-sx+2*sx*j/(nx-1)+.42*(i%2)*w/h*0+q.uniform(-.12,.12))*w;n=q.randint(5,8);a=np.sort(q.uniform(0,2*pi,n)+0);a=np.linspace(0,2*pi,n+1)[:-1]+q.uniform(-.25,.25,n);r=q.uniform(.80,1.15,n);P=[at(cx+math.cos(b)*r_*w*.86,cy+math.sin(b)*r_*h*.25,z+q.uniform(-.012,.012)) for b,r_ in zip(a,r)];pk=at(cx+q.uniform(-.2,.2)*w,cy+q.uniform(-.08,.08)*h,z+.05);C.fr.poly(P+[pk],[(k,(k+1)%n,n) for k in range(n)],m if (i+j)%3 else 'deb2',.9)
    n=34;P=np.stack([at(x0+q.uniform(-2.6,2.6)*w,q.uniform(-1.05,1.05)*h,q.uniform(.02,.10)) for _ in range(n)]);S=q.uniform(.03,.105,n)**1.*h/.27;B=rocks_(n,seed+3,(1,.8,1.1))*S[:,None,None];Rm=rotv(q.normal(size=(n,3)),u*q.uniform(2,6,n)+q.uniform(0,6,n));V=np.einsum('nij,nkj->nki',Rm,B)+P[:,None]
    for k,m in enumerate(('deb','deb2','rubl')):s=np.arange(n)%3==k;C.fr.add(Mesh(V[s].reshape(-1,3),(RT[None]+np.arange(s.sum())[:,None,None]*8).reshape(-1,3),m,1.,True,cast=False))
    n=26;Pd=np.stack([at(x0+s_*q.uniform(1.9,3.3)*w,q.uniform(-1.1,1.1)*h,q.uniform(-.06,.03)) for s_ in ([-1,1]*(n//2))]);rd=q.uniform(.10,.24,n)*h;v,f=rig.sphere((0,0,0),1.,n=6,m=9);T=tris(f);W=(v[None]*rd[:,None,None]+Pd[:,None]);C.fr.add(Mesh(W.reshape(-1,3),(T[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3),'du3',.9,False,cast=False))
    n=60;P=np.stack([at(x0+q.uniform(-3.4,3.4)*w,q.uniform(-1,1)*h,.13) for _ in range(n)]);darts(P,-R[:,0]+R[:,1]*q.uniform(-.12,.12,n)[:,None],q.uniform(.02,.09,n),q.uniform(.0008,.0022,n),np.where((np.arange(n)%2)[:,None]==0,EH,EM),1.,0)
