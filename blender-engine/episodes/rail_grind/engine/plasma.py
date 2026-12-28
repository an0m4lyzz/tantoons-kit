# Beams, lances, the polarized core, cannon, arcs, smoke. Flat colour bands with torn edges: no blur, no haze.
from fx import *
mat('corer','#0284C7',em=1,fog=0);mat('coreb','#38BDF8',em=1,fog=0,k=1.05);mat('corew','#FFFFFF',em=1,fog=0)
RED=(L_('#A3E635',1.05),L_('#FF1E42',1.05),L_('#ff7d92'),WH);BLU=(L_('#0284C7'),L_('#38BDF8',1.05),L_('#a5e4ff'),WH)
_J=np.random.RandomState(4).random((8,1024))
def teeth(x,k,sharp=1.):   # row of torn, one-sided teeth
    i=np.floor(x).astype(int);u=x-i;return _J[k%8][i%1024]*(1-u)**sharp
def smooth_(x,k):i=np.floor(x).astype(int);u=x-i;u=u*u*(3-2*u);a=_J[k%8];return a[i%1024]*(1-u)+a[(i+1)%1024]*u
def band(P,a,b,col,al=1.,add=0,S=None):   # from -a to +b across the line of points P, square to the lens
    n=len(P);T=np.gradient(P,axis=0)
    if S is None:S=np.cross(T,view(P));S/=np.linalg.norm(S,axis=1)[:,None]+1e-9
    V=np.concatenate([P-S*np.broadcast_to(a,(n,))[:,None],P+S*np.broadcast_to(b,(n,))[:,None]]);i=np.arange(n-1);C.F.put(V,np.r_[A(col,float),al],np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)]),add)
def beam(O,d,L,R,w,pal=RED,head=1,seed=0,jag=1.,v=16.,taper_=0.,arcs=10,near=None,muzzle=.10,k=1.,burst=1.):
    # torn lime crust, crimson body, white core. w: world clock, v: how fast the plasma streams, k: overall thickness 0..1
    if L<=.05 or k<=.01:return
    O=A(O,float);d=nz(d);cr,bo,mid,wh=pal;s=np.arange(0,L,.045 if L<18 else .08);s=np.append(s,L);P=O+d*s[:,None];R=R*k
    g=np.clip(muzzle+s/(R*2.6+1e-6),0,1)**.62*(1-taper_*(s/L)**2.);pu=1+.035*np.sin(s*2.1-w*22)+.02*np.sin(s*5.3-w*37);r=R*g*pu;f=1/(R*.62);x=s*f-w*v*f
    for q in(0,1):   # each side gets its own edge
        t=lambda k_,a,fr=1.,sh=1.:a*teeth(x*fr+k_*3.7+q*11.3,seed+k_+q*3,sh)*jag
        for (c_,e,ed) in((cr,1.0,t(0,.30)+t(1,.12,2.3)),(bo,.80,t(2,.13,1.4)),(mid,.47,t(3,.17,.8)),(wh,.34,.10*smooth_(x*.7+q*5,seed+4)+t(5,.10,1.1))):w_=r*(e-.03+ed);band(P,w_ if q else 0.,0. if q else w_,c_)
    rq=random.Random(int(w*30)*31+seed);S=np.cross(d,view(P[len(P)//2]));S=nz(S);N=np.cross(S,d)
    for i in range(int(arcs)):   # containment lightning crawling over the body
        a=rq.uniform(.02,.95)*L;l=R*rq.uniform(1.4,3.4);b=min(L,a+l);u0,u1=rq.uniform(-.85,.85),rq.uniform(-.85,.85);gg=min(1,muzzle+a/(R*2.2));z=zig(O+d*a+S*R*u0*gg+N*R*.2,O+d*b+S*R*u1*gg+N*R*.2,rq.randrange(9999),R*.16,8);ribbon(z,R*A([.0,.035,.05,.03,.055,.04,.03,.0]),cr if i%3 else wh,1.,0)
    for i in range(int(arcs*1.2)):   # spikes tearing off the crust
        a=rq.uniform(.04,1.)*L;sg=rq.choice((-1,1));p=O+d*a+S*sg*R*.98*min(1,muzzle+a/(R*2.2));D=nz(S*sg+d*rq.uniform(.7,2.2));darts(p,D,R*rq.uniform(.35,1.1),R*rq.uniform(.05,.11),cr,1.,0,.3)
    if muzzle<.9:
        q_=int(w*24)
        for sc,c_,n_ in((.80,cr,11),(.56,bo,10),(.32,wh,9)):star(O+d*R*.10,R*sc*burst*(1+.10*math.sin(w*70)),c_,n_,w*4+sc,.55,1.,0,.03+.01*sc,seed+q_%4+int(sc*10),.40)
    if head:
        e=O+d*L;q_=int(w*24)
        for sc,c_,n_,rr in((1.75,cr,13,.50),(1.32,bo,12,.62),(.92,mid,11,.66),(.72,wh,11,.70)):star(e,R*sc*head*(1-taper_*.6),c_,n_,w*3+sc,rr,1.,0,.02+.01*sc,seed+q_%5+int(sc*10),.32)
def lance(a,b,t,t0,t1,r=.075,seed=0,w=None):   # ruler-straight laser: on in two frames, off as a thinning needle
    if not t0<=t<t1+.12:return
    k=min(1.,(t-t0)*60/2+.5)*(1 if t<t1 else 1-(t-t1)/.12);a,b=A(a,float),A(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;n=int(min(260,L*9));P=a+(b-a)*np.linspace(0,1,n)[:,None];dist=np.linalg.norm(P-C.cam['pos'],axis=1);rr=np.maximum(r,dist*math.tan(C.cam['fov']/2)*.0050)*k*(1+.10*math.sin(t*160+seed));x=np.linspace(0,L*7,n)-t*90
    for q in(0,1):
        for c_,e,j in((RED[0],1.0,.50),(RED[1],.74,.10),(WH,.32,.05)):w_=rr*(e+j*teeth(x+q*7.7,seed+q,1.2));band(P,w_ if q else 0.,0. if q else w_,c_)
def disc_(c,r,m,off,n=(18,28)):
    v,f=rig.sphere(A(c,float)+nz(C.cam['pos']-c)*off,(r,)*3,np.eye(3),*n);C.fr.add(Mesh(np.asarray(v,np.float32),tris(f),m,0,False,cast=False))
def core(c,r,w,k=1.,rays_=1.,spin=9.,up=None):   # the polarized kinetic core: dense, spinning, hard-edged
    c=A(c,float);disc_(c,r,'corer',0);disc_(c,r*.90,'coreb',r*.16);disc_(c,r*.60,'corew',r*.62);R=C.cam['R'];V=nz(C.cam['pos']-c);o=c+V*r*1.05;X,Y=R[:,0],R[:,1]
    for i in range(5):   # current swirling across the face of the ball
        a=w*spin*(1 if i%2 else -.8)+i*1.3;q=r*(.70+.045*i);slash(o,X*math.cos(a)+Y*math.sin(a),-X*math.sin(a)+Y*math.cos(a),q,0,1.5+.35*math.sin(w*5+i),r*.085,1.,CY if i%2 else CD,WH,.96,16)
    if rays_>0:
        q=random.Random(int(w*24)*13)
        for i in range(int(9*rays_)):b=q.uniform(0,2*pi);D=X*math.cos(b)+Y*math.sin(b);darts(c+D*r*1.0-V*.01,D,r*q.uniform(.12,.42)*k,r*.045,CY if i%3 else WH,1.,0,.25)
def rings(c,n,r,w,lock=1.,k=1.,m=3,gap=.07):   # flat polarity rings between core and crust. lock 0: dashes slip past each other, 1: in step
    n=nz(n);X=nz(np.cross(n,A([.3,.2,1.])));Y=np.cross(n,X)
    for i in range(m):
        R=r*(1-.16*i)*k;o=A(c,float)+n*(i-(m-1)/2)*gap;sp=w*(5.+3*i*(-1)**i)*(1-lock)+w*2.2*lock;nd=10
        for j in range(nd):
            a0=2*pi*j/nd+sp;a=np.linspace(a0,a0+2*pi/nd*.74,9);P=o+(X*np.cos(a)[:,None]+Y*np.sin(a)[:,None])*R
            for e,c_ in((1.,CD),(.62,CY),(.24,WH)):z=.013*e*np.sin(np.linspace(.35,pi-.35,9))*(r/.3);V=np.concatenate([o+(P-o)*(1-z[:,None]/R),o+(P-o)*(1+z[:,None]/R)]);q=np.arange(8);C.F.put(V,np.r_[c_,1.],np.concatenate([np.stack([q,q+9,q+10],1),np.stack([q,q+10,q+1],1)]),0)
def arcsb(a,b,w,n=3,amp=.06,r=.006,cols=(CY,WH),seed=0,fps=24):   # little lightning between two points
    q=random.Random(int(w*fps)*17+seed);L=np.linalg.norm(A(a,float)-A(b,float))
    for i in range(n):z=zig(a,b,q.randrange(9999),amp*(.5+q.random())*min(1,L*2),7);ribbon(z,r*A([.4,1.,.8,1.1,.7,.9,.2]),cols[i%len(cols)],1.,0)
def coil(a,b,r,w,cols=(LI,CR),n=3,seed=0,wd=.007):   # plasma hoops running along a limb
    a,b=A(a,float),A(b,float);d=nz(b-a);X=nz(np.cross(d,A([.2,.1,1.])));Y=np.cross(d,X);q=random.Random(int(w*24)*5+seed)
    for i in range(n):
        u=(w*1.9+i/n)%1;c=a+(b-a)*u;th=np.linspace(0,2*pi*.82,16)+w*11+i*2;j=r*(1.+.16*np.sin(th*7+w*60+i));P=c+(X*np.cos(th)[:,None]+Y*np.sin(th)[:,None])*j[:,None]+d*(.04*np.sin(th*2))[:,None];ribbon(P,wd*np.sin(np.linspace(.15,pi-.15,16)),cols[i%len(cols)],1.,0)
def off_face(P,r=.17):   # 1 in the open, fading to 0 before anything touches a head
    k=np.ones(len(P))
    for h in HEADS:
        v=h-C.cam['pos'];d=np.linalg.norm(v);E=P-C.cam['pos'];z=np.maximum(E@v/d,1e-3);q=np.linalg.norm(E*(d/z)[:,None]-v,axis=1);k=np.minimum(k,np.clip((q-r)/.07,0,1))
    return k
def wisp(p,w,L=.55,r=.028,n=2,col=None,wind=(.0,.0,0.),seed=0,al=.80):   # thin cel smoke curling off something hot
    col=L_('#cfd2e4') if col is None else col
    for i in range(n):
        u=np.linspace(0,1,18);ph=seed+i*2.4;P=A(p,float)+A([0,0,1.])*(L*(1-.22*i)*u)[:,None]+A(wind,float)*(u**1.6)[:,None]+C.cam['R'][:,0]*(.085*np.sin(u*6.-w*3.2+ph)*u**.7)[:,None];ribbon(P,r*(.5+.9*u)*np.sin(np.clip(1.0-u,0,1)*pi*.55)*(1+.3*np.sin(u*9-w*5+ph))*np.minimum.accumulate(off_face(P)),col,al,0)
def aura(P0,w,h=.5,n=16,cols=(CY,VC,WH),seed=0,r=.02,sp=1.,al=.92):   # flame-like slivers rising off a set of points
    P0=np.atleast_2d(P0);q=np.random.RandomState(seed);i=q.randint(0,len(P0),n);ph=(q.random(n)+w*sp*q.uniform(.8,1.4,n))%1;o=P0[i]+q.normal(0,.045,(n,3))+A([0,0,1.])*(ph*h)[:,None];s=np.sin(pi*np.clip(ph*1.04,0,1));D=A([0,0,1.])+np.stack([np.sin(w*4+i),np.cos(w*3+i),0*ph],1)*.16;D/=np.linalg.norm(D,axis=1)[:,None];darts(o,D,h*.42*s+.002,r*s,A([cols[k%len(cols)] for k in range(n)]),al,0,.3)
def shards(c,t,t0,seed=3,n=20,v=(4.,9.),bias=(0,1.2,.3),rate=1.,m='vgaunt',s=(.05,.13)):   # rigid armour plates thrown outwards, tumbling
    a=(t-t0)*rate
    if a<0:return
    q=np.random.RandomState(seed);D=q.normal(size=(n,3))+A(bias,float);D/=np.linalg.norm(D,axis=1)[:,None];V=D*q.uniform(*v,n)[:,None];P=A(c,float)+D*.12+V*a+A([0,0,-3.6*a*a]);B=rocks_(n,seed+2,(1.,.72,.20))*q.uniform(*s,n)[:,None,None];R=rotv(q.normal(size=(n,3)),q.uniform(6,17,n)*a+q.uniform(0,6,n));X=np.einsum('nij,nkj->nki',R,B)+P[:,None];C.fr.add(Mesh(X.reshape(-1,3),(RT[None]+np.arange(n)[:,None,None]*8).reshape(-1,3),m,.8,True))
def ringburst(c,N,t,t0,R=2.4,life=.36,cols=(CY,WH),rate=1.,n=64):   # torn shock-front in needles
    a=(t-t0)*rate/life
    if not 0<=a<1:return
    e=1-(1-a)**2.6;N=nz(N);X=nz(np.cross(N,A([.31,.2,.9])));Y=np.cross(N,X);q=np.random.RandomState(int(t0*60));b=np.arange(n)*2*pi/n+q.uniform(-.04,.04,n);D=X*np.cos(b)[:,None]+Y*np.sin(b)[:,None];r=R*e*q.uniform(.86,1.06,n);darts(A(c,float)+D*r[:,None],-D+N*.15,R*.30*q.uniform(.4,1.3,n)*(1-a)**.6,R*.020*q.uniform(.6,1.4,n)*(1-a)**.4,A([cols[i%len(cols)] for i in range(n)]),1.,0,.2)
