def flashstar(c,t,t0,s,col=EM,life=.05,seed=0):   # two bright frames, local, never the whole screen
    if 0<=t-t0<life:star(c,s*1.2,L_('#d9581a'),10,seed,.32,1,0,.05,seed,.5);star(c,s,col,10,seed,.32,1,0,.06,seed,.5);star(c,s*.62,WH,9,seed+.3,.38,1,0,.07,seed+1,.4)
def embers_(c,t,t0,n,d,s=1.,seed=0,life=.5):sparks(c,t,t0,n,d,.8,(1.5*s,6.*s),life,seed,5.,.0095*s,(EM,EH,WH))
def impact(c,t,t0,s,d,seed=0,wet=False):   # the bite of a hit: ink star, white burst, short dart lines
    a=t-t0
    if a<-1e-6 or a>.32:return
    n=nz(C.cam['pos']-A(c,float));c=A(c,float)+n*.12
    if a<.085:star(c,s*1.3*(1-a/.13),INKC,10,.3,.30,1,0,.02,seed);star(c,s*(1-a/.13),CYL if wet else GO,10,.1,.28,1,0,.03,seed+1);star(c,s*.68*(1-a/.13),WH,9,.2,.30,1,0,.04,seed+2)
    if a<.24:
        q=np.random.RandomState(seed+3);m=14;b=q.uniform(0,2*pi,m);R=C.cam['R'];D=R[:,0]*np.cos(b)[:,None]+R[:,1]*np.sin(b)[:,None];e=1-(1-a/.24)**2.2;X=c+D*(.25+.75*e*q.uniform(.6,1.1,m))[:,None]*s;l_=.40*s*(1-a/.24)*q.uniform(.6,1.2,m);ok=clear_(X,.2)&clear_(X+D*l_[:,None],.2);darts(X[ok],D[ok],l_[ok],.018*s,np.where((np.arange(m)%3==0)[:,None],INKC,WH)[ok],1.,0,.3)
def woodburst(n,seed,c,d,v,size=(.05,.34),ext=(.3,.3,.1),m='wood1',floor=0.,g=9.8):return Chunks(n,seed,lambda q,n:A(c)+q.normal(0,1,(n,3))*A(ext),lambda q,n,p:q.normal(0,1,(n,3))*v*.45+A(d)*v*q.uniform(.4,1.2,n)[:,None],size,m,g,floor,.8,(.32,1.8,.20))
def fx_ribbon(X,w,col,a=1.):fx.ribbon(X,w,col,a,0)
def steamy(c,t,t0,n=5,s=1.,life=.8,m='gr'):   # thin smoke from burnt cloth or dead brass
    for k in range(n):
        b=t-t0-k*.09
        if 0<b<life:lobes((c+A([.04*math.sin(b*7+k*2)-.10*b,0,.04+.42*b]))[None],.034*s*(1-b/life)**.6*(.5+.7*min(1,b*5)),None,m,.92,k)
def splashring(c,t,t0,R=1.,life=.8):   # foam rings spreading on the sea
    a=(t-t0)/life
    if not 0<=a<1:return
    for k,(r,w) in enumerate(((R*(.25+.75*a),.16*R*(1-a)),(R*(.12+.5*a),.10*R*(1-a)))):arcband(c,A([1.,0,0]),A([0,1.,0]),r,k,k+4.2,w,WH,30);arcband(c,A([1.,0,0]),A([0,1.,0]),r*.96,k+4.4,k+6.,w*.8,WH,20)
def craterfx(c,t,t0,R,seed=0):   # the blast punches a white bowl into the sea
    a=t-t0
    if not 0<=a<1.5:return
    e=1-(1-min(1,a/.35))**2.5;k=max(0.,1-a/1.5);X,Y,Z=A([1.,0,0]),A([0,1.,0]),A([0,0,1.]);q=np.random.RandomState(seed);n=22
    b=np.linspace(0,2*pi,2*n+1)[:-1];r=R*e*np.where(np.arange(2*n)%2==0,q.uniform(.92,1.2,2*n),q.uniform(.66,.84,2*n))*(.35+.65*k);V=c+np.cos(b)[:,None]*X*r[:,None]+np.sin(b)[:,None]*Y*r[:,None];C.F.put(np.concatenate([c[None],V]),np.r_[WH,1.],[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)],0)
    r2=r*.62;V=c+Z*.02+np.cos(b)[:,None]*X*r2[:,None]+np.sin(b)[:,None]*Y*r2[:,None];C.F.put(np.concatenate([(c+Z*.02)[None],V]),np.r_[L_('#7fe0ee'),1.],[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)],0);r3=r*.36;V=c+Z*.04+np.cos(b+.1)[:,None]*X*r3[:,None]+np.sin(b+.1)[:,None]*Y*r3[:,None];C.F.put(np.concatenate([(c+Z*.04)[None],V]),np.r_[L_('#0E9DBE'),1.],[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)],0)
    m=30;g=q.uniform(0,2*pi,m);D=np.cos(g)[:,None]*X+np.sin(g)[:,None]*Y+Z*q.uniform(.7,1.6,m)[:,None];D/=np.linalg.norm(D,axis=1)[:,None];h=R*e*q.uniform(.5,1.1,m)*max(0,1-a/.8);P_=c+D*(R*.75*e);darts(P_,D,h+.001,h*.13+.001,WH,1.,0,.35);drops(c,t,t0,50,(0,0,1),.8,(3,8),(.03,.09),1.1,9.8,seed+3,(R*.4,R*.4,0),.1,WZ)
def bubcol(t,t0,top,bot,R,n,seed,v=1.0,r=(.03,.13),x=0.,face=.2):   # the white cylinder of air dragged down behind them
    q=np.random.RandomState(seed);a=t-t0;u=q.random(n);z=bot+(top-bot)*u;zz=z+v*a*q.uniform(.3,1.,n)*sm(a,.35,1.1);th=q.uniform(0,6.28,n)+a*q.uniform(-1.5,1.5,n);rr=R*q.uniform(.55,1.05,n)*(1+.35*sm(a,.2,1.2))*(.6+.4*u);P_=np.stack([x+rr*np.cos(th)+.05*np.sin(a*6+u*20),rr*np.sin(th)*.8,zz],1);sz=(q.uniform(0,1,n)**1.7*(r[1]-r[0])+r[0])*(1-.75*sm(a,.5+0*1,1.9))*np.clip((z-bot+.15)*4,.2,1);m=(zz<top-.02)&(sz>.004);bubs(P_[m],sz[m],face)
def slack(cu,t,L=1.2,dx=.2,seed=0.):   # loose chain hanging in the water
    n=9;u=np.linspace(0,1,n);X=np.stack([cu[0]+dx*u+.13*np.sin(u*5.5-clock(t)*2.2+seed)*u,cu[1]-.05*u+.08*np.cos(u*4.5-clock(t)*1.7+seed)*u,cu[2]-L*u*(1-.10*np.sin(clock(t)*1.3+seed))],1);links(X)
def fizz(c,t,t0,seed=0,s=1.):   # a drowned spark: weak steam puffs, a few dead orange flecks, bubbles
    a=t-t0
    if a<0:return
    if a<.22:sparks(c,t,t0,9,(0,0,1),1.2,(.4*s,1.3*s),.20,seed,.0,.0085*s,(EM,EH,L_('#a65a24')))
    if a<.05:star(c,.085*s,EH,6,.3,.3,1,0,.05,seed)
    for k in range(6):
        b=a-.03-k*.05
        if 0<b<.75:lobes((c+A([.10*math.sin(k*2.4+seed)*b*2,0,.05+.30*b]))[None],.050*s*(1-b/.75)**.7*(.4+.8*min(1,b*5)),None,'st',.95,k+seed)
    rise(c,t,t0+.02,16,(.006,.022),(.04,.04,.04),(.5,1.),(0,0,.5),2.,1.5,seed,.05,.08)
def fistwrap(G,k,L='R'):   # the chain wound tight round fist and forearm. k: 0..1
    if k<=.02:return None
    g=G[L];H=g['h'];d=nz(g['h']-g['el']);f=nz(g['f']);u=nz(-g['n']-f*(-g['n']@f));v=np.cross(f,u);n=110;s=np.linspace(0,1,n);a=2*pi*4.6*s;c0=H-d*.13;c1=H+f*.105;m=H+f*.0
    Cn=np.where((s<.55)[:,None],c0+(m-c0)*(s/.55)[:,None],m+(c1-m)*((s-.55)/.45)[:,None]);r=np.interp(s,[0,.35,.55,.75,1],[.052,.045,.050,.068,.060]);X=Cn+(np.cos(a)*r)[:,None]*u+(np.sin(a)*r*.92)[:,None]*v;e=max(4,int(n*k));links(X[:e],False,.80,f,sm_=False);return X[0],X[e-1]
def geyser(t,t0,c,H=12.2,R=1.25):   # a towering column of cel water: scalloped blades round a white core, crown breaking outwards
    a=t-t0
    if a<0:return
    h=H*(1-math.exp(-3.4*a))*(1-.50*sm(a,1.25,2.35));X,Y=C.cam['R'][:,0],A([0,0,1.]);V=nz((C.cam['pos']-c)*A([1,1,0]));q=np.random.RandomState(7)
    for k,(rk,hk,col,z) in enumerate(((1.30,1.0,SPR[0]*.78,0.),(1.12,1.03,SPR[0],.10),(.80,1.05,WH,.20))):
        n=64;s_=np.linspace(0,1,n);w=R*rk*(1.15-.62*s_+.34*s_**4)*(1+.55*np.exp(-s_*16));sc=lambda ph,sg:1+.20*np.abs(np.sin(s_*11-a*13+ph+k*.7))**.75+.05*np.sin(s_*27-a*23+ph);L=c-X*(w*sc(0,-1))[:,None]+Y*(h*hk*s_)[:,None]+V*z;Rr=c+X*(w*sc(2.3,1))[:,None]+Y*(h*hk*s_)[:,None]+V*z;i=np.arange(n-1);C.F.put(np.concatenate([L,Rr]),np.r_[col,1.],np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)]),0)
        m=9;g=np.linspace(-1.,1.,m);top=c+Y*(h*hk)+V*z   # crown tongues
        for j in range(m):D=nz(X*(g[j]*1.15)+Y*(1.05-.55*abs(g[j])));l=R*rk*(1.1+.5*math.sin(j*2.1+a*7+k))*min(1,a*3);p=top+X*g[j]*w[-1]*.80;S_=np.cross(D,V);poly([p-S_*.26*R,p+D*l*.55-S_*.20*R,p+D*l,p+D*l*.5+S_*.20*R,p+S_*.26*R],col,1.)
    for j in range(16):   # arcs of water folding over and falling back
        b=a*1.05-.16-.085*(j//2)
        if b<=0:continue
        sg=1 if j%2 else -1;q2=np.random.RandomState(j+31);vx=sg*q2.uniform(.9,3.0);vz=q2.uniform(1.6,5.2);p0=c+Y*h*q2.uniform(.55,1.0)+X*sg*R*.30+V*(.26 if j%3 else -.1);L=min(b,.62);u=np.linspace(max(0,b-L),b,22);P_=p0+X*(vx*u)[:,None]+Y*(vz*u-4.9*u*u)[:,None];ok_=P_[:,2]>WZ+.1
        if ok_.sum()<5:continue
        P_=P_[ok_]-V*.45;n_=len(P_);w=q2.uniform(.16,.34)*np.sin(np.linspace(.12,pi*.96,n_))**.8*min(1,b*3);fx_ribbon(P_,w*1.45,SPR[0]);fx_ribbon(P_+V*.03,w,WH)
    for j in range(11):   # streaks rushing up inside
        u=(a*(1.6+.5*q.random())+q.random())%1.;x=q.uniform(-.75,.75);l=.10+.10*q.random();s_=np.linspace(u*.95,min(1.,u*.95+l),8);w=R*(1.0-.55*s_);P_=c+X*(x*w)[:,None]+Y*(h*s_)[:,None]+V*.34;fx_ribbon(P_,.055*np.sin(np.linspace(.05,pi*.95,8)),SPR[0])
    for j in range(4):drops(c+Y*h*(.55+.12*j)+V*.3,t,t0+.35+.38*j,46,(0,-.15,1.),.85,(2.5,7.),(.03,.11),1.4,9.8,j+4,(R*.8,.2,.6),.12,WZ)
    base=c+V*.5
    for j in range(3):b=(a*.9+j/3)%1.;puffs_=12;g=np.linspace(0,2*pi,puffs_+1)[:-1]+j;lobes(base+np.stack([np.cos(g)*R*(1.1+1.3*b),np.sin(g)*R*(.7+.8*b),.15+.75*math.sin(b*pi)+0*g],1),np.full(puffs_,.42*(1-b)**.6*min(1,a*5)),None,'wa',.98,j)
def spraysheet(t,t0,x0,x1,H,seed,y=-.35,dur=.6):   # a long torn curtain of sea water racing right to left over the deck
    a=(t-t0)/dur
    if not 0<=a<1:return
    e=1-(1-a)**1.5;hd=x0+(x1-x0)*e;tl=x0+(x1-x0)*max(0.,e*1.25-.62);n=40;s_=np.linspace(0,1,n);X=np.stack([tl+(hd-tl)*s_,np.full(n,y),.04+.30*H*np.sin(s_*pi)**1.0*s_],1);sheet_(X,H*np.sin(np.clip(s_*1.02,0,1)*pi*.86+.10)**.8*(1-a)**.35,t,seed,frill=.62);drops(A([hd,y-.05,.25*H]),t,t0,1,(-1,0,.5),.5,(1,2),(.01,.02),.1)
def belt(G,**k):W=waist(G,**k);links(W,False,1.,G['HMx']@A([0,0,1.]),sm_=False);return W
def waist(G,rx=.168,ry=.140,z=.075,n=30):c=G['hip']+G['HMx']@A([0,0,z]);return A([c+G['HMx']@A([rx*np.sign(math.cos(a))*abs(math.cos(a))**.85,ry*math.sin(a),0]) for a in np.linspace(0,2*pi,n)])
B0=[woodburst(34,1,(-.1,.1,.1),(-.8,-.1,.9),3.2),woodburst(26,2,(-.3,.5,.1),(-.7,.3,1.),3.4,m='wood2')];B1=[woodburst(30,3,(-.7,.0,.1),(-.8,-.2,.9),3.0),woodburst(20,4,(-.6,.4,.1),(-.7,.3,1.),3.2,m='wood2')]
BH=[[woodburst(60,20+k,(x,y,.05),(-.15,-.1,1.),6.4,(.06,.50),(.35,.40,.1)),woodburst(44,40+k,(x,y,.05),(-.1,-.2,1.),5.4,(.05,.40),(.35,.40,.1),'wood2')] for k,(x,y,_,_) in enumerate(HOLES)]
SPN=Chunks(46,71,lambda q,n:q.uniform(-1,1,(n,3))*A([1.5,1.2,1.7])+A([-.35,.5,3.1]),lambda q,n,p:(p-A([-.35,.5,2.4]))*.20+q.normal(0,.10,(n,3))+A([0,0,.25]),(.05,.40),'wood1',.35,None,.8,(.28,1.7,.18),(.4,2.0));SPN2=Chunks(30,72,lambda q,n:q.uniform(-1,1,(n,3))*A([1.4,1.0,1.6])+A([-.35,.6,3.1]),lambda q,n,p:(p-A([-.35,.5,2.4]))*.2+q.normal(0,.12,(n,3))+A([0,0,.25]),(.04,.30),'wood2',.35,None,.8,(.28,1.6,.18),(.4,2.2))
CONC=Chunks(38,91,lambda q,n:A([PR-PRd-.03,0,1.95])+q.normal(0,1,(n,3))*A([.03,.16,.28]),lambda q,n,p:q.normal(0,.9,(n,3))+A([-2.2,-.3,.5]),(.03,.17),'rub',.55,None,.8,(1,.8,.7),(1.,4.));CONC2=Chunks(24,92,lambda q,n:A([PR-PRd-.03,0,1.95])+q.normal(0,1,(n,3))*A([.03,.16,.28]),lambda q,n,p:q.normal(0,1.2,(n,3))+A([-1.6,-.3,.7]),(.02,.10),'rub2',.5,None,.7,(1,.8,.7),(1.,5.))
CHP=Chunks(26,95,lambda q,n:A([1.28,-.10,BT+.02])+q.normal(0,1,(n,3))*A([.22,.12,.01]),lambda q,n,p:q.normal(0,.6,(n,3))+A([-.2,-.7,1.5]),(.02,.075),'rub',.6,None,.8,(1,.8,.6),(1.,5.))