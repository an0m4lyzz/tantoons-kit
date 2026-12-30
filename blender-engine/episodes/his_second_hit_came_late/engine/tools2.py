# ================================================================ helpers
W=W_
def cam_(look,d,az=0.,el=0.,fov=40):look=A(look,float);return (look+d*A([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)]),look,fov)
def kc(t,K,*r):   # camera keys: (time, (look, dist, az, el, fov), ease)
    v=kf(t,[(a[0],np.r_[A(a[1][0],float),a[1][1:]],*a[2:]) for a in K]);return cam_(v[:3],*v[3:7])
FS,RLX,CLW,PALM=(4.2,4.3,4.3,4.2),(1.1,1.4,1.6,1.8),(1.5,1.2,1.3,1.6),(.12,.05,.05,.15)
KY,VY=LY_+.46,RY_-.42
def Kf(p,t,x,y=0.,z=0.,R=None,**k):return fig(p,t,(x,y,z),KY if R is None else R,**{**dict(wind=(.05,.04,.02)),**k})
def Vf(p,t,x,y=0.,z=0.,R=None,**k):return fig(p,t,(x,y,z),VY if R is None else R,**{**dict(wind=(-.06,.04,.02)),**k})
def footw(who,p,pos,R,L):G=rig.body(CFG[who],dict(p));return (RZ(R)@G[L]['sole']+A(pos,float))
def footsteps(p,who,t,plan,h=.13):   # real footfalls: a planted shoe does not move by a hair
    Rm,T=p['xf']
    for L,Q in plan.items():
        w=A(Q[0],float);tp=None
        for a,b,c in Q[1:]:
            c=A(c,float)
            if t>=b:w=c
            elif t>a:
                u=(t-a)/(b-a);e=u*u*(3-2*u);l=np.linalg.norm(c-w);w=w+(c-w)*e+A([0,0,min(h,.05+.35*l)*math.sin(pi*u)]);tp=.75*(1-u)**1.5*min(1,u*5)-.22*u*(1-u)*4*(u>.5);break
            else:break
        if tp is not None:p['fp'+L]=tp
        elif w[2]<.03:p['fp'+L]=0.
        for _ in range(2):G=rig.body(CFG[who],dict(p));p['F'+L]=A(p['F'+L],float)+G['RT'].T@(Rm.T@(w-T)-G[L]['sole'])
    return p
def steps(who,p,t,R,K,y=0.,q=(.04,.55,.48)):   # K: [(time, pose, x)]: the feet stay where the last pose put them and step to where the next one needs them, back foot after front foot
    plan={}
    for L in'LR':
        Q=[footw(who,K[0][1],(K[0][2],y,0),R,L)]
        for i,((t0,p0,x0),(t1,p1,x1)) in enumerate(zip(K,K[1:])):
            a=footw(who,p0,(x0,y,0),R,L);b=footw(who,p1,(x1,y,0),R,L);d=t1-t0
            if np.linalg.norm(a-b)<.02:continue
            lead=(b-a)[0]*(a[0]-footw(who,p0,(x0,y,0),R,'R' if L=='L' else 'L')[0])>0;s0,s1=(t0+q[0]*d,t0+q[1]*d) if lead else (t0+q[2]*d,t1-.002);Q.append((s0,s1,b))
        plan[L]=Q
    return footsteps(p,who,t,plan)
def stp(who,p,t,R,K,y=0.,q=(.30,.88,.52)):   # real steps only inside this time window. In a lunge the front foot lands just before the fist
    return steps(who,p,t,R,K,y,q) if K[0][0]<=t<=K[-1][0] else p
def at_(p,w,L,key,tgt,k=1.):   # slide the whole figure so that this joint lands on tgt
    if k>0:b=wb(w,p);v=(A(tgt,float)-(b[L][key] if L else b[key]))*k;Rm,Tm=p['xf'];p['xf']=(Rm,Tm+v)
    return p
def hit_(p,w,L,tgt,k):   # bend the arm so that the fist lands on tgt
    if k>0:h=wb(w,p)[L]['h'];reach(p,L,h+(A(tgt,float)-h)*k)
    return p
win=lambda t,a,b,c,d:sm(t,a,b)*(1-sm(t,c,d))
def flat(p,L,k=1.):p=dict(p);return p
SLA=L_('#94A3B8');VIL=L_('#6366F1',1.05);LIM=L_('#84CC16');GLD=L_('#FACC15');SPK=(WH,L_('#e4ecf7'),WH)
PUF['rd']=(L_('#c3cee0'),WH);PUF['sd']=(L_('#d79c6c'),L_('#ffe3c2'));PUF['ud']=(L_('#93a4bc'),L_('#d5e0ee'))
DM=dict(R='rd',S='sd',U='ud')
def impact(c,t,t0,s,d=None,seed=0,col=SLA):   # the bite of a hit: ink star, accent, white core, short darts. Always smaller than the fighters
    a=t-t0
    if a<-1e-6 or a>.32:return
    n=nz(C.cam['pos']-A(c,float));c=A(c,float)+n*.12
    if a<.085:star(c,s*1.3*(1-a/.13),INKC,10,.3,.30,1,0,.02,seed);star(c,s*(1-a/.13),col,10,.1,.28,1,0,.03,seed+1);star(c,s*.68*(1-a/.13),WH,9,.2,.30,1,0,.04,seed+2)
    if a<.24:
        q=np.random.RandomState(seed+3);m=14;b=q.uniform(0,2*pi,m);R=C.cam['R'];D=R[:,0]*np.cos(b)[:,None]+R[:,1]*np.sin(b)[:,None];e=1-(1-a/.24)**2.2;X=c+D*(.25+.75*e*q.uniform(.6,1.1,m))[:,None]*s;l_=.40*s*(1-a/.24)*q.uniform(.6,1.2,m);ok=clear_(X,.2)&clear_(X+D*l_[:,None],.2);darts(X[ok],D[ok],l_[ok],.018*s,np.where((np.arange(m)%3==0)[:,None],INKC,WH)[ok],1.,0,.3)
def spk(c,t,t0,n,d,sp=.8,v=(2,6),life=.4,seed=1,w=.010):sparks(c,t,t0,n,d,sp,v,life,seed,7.,w,SPK)
def stoneburst(n,seed,c,d,v,size=(.03,.16),ext=(.2,.2,.05),m='rub',floor=0.,g=9.8):return Chunks(n,seed,lambda q,n:A(c)+q.normal(0,1,(n,3))*A(ext),lambda q,n,p:q.normal(0,1,(n,3))*v*.45+A(d)*v*q.uniform(.4,1.2,n)[:,None],size,m,g,floor,.8,(1.,.8,.6))
def skid(X0,X1,Y,t0,t1,t,col='#ffffff',z=.013,w=.030):   # chalk marks that stay. X, Y per foot
    k=eo(t,t0,t1,2.)
    if k<=0:return
    for x0,x1,y in zip(X0,X1,Y):
        X=np.linspace(x0,x0+(x1-x0)*k,14);n=14;wd=w*np.minimum(1,.25+3*np.linspace(0,1,14))*(.8+.35*np.sin(X*23+y*9))
        for o,ww in((0,1.),(.045,.35)):V=np.concatenate([np.c_[X,y+o-wd*ww,np.full(n,z)],np.c_[X,y+o+wd*ww,np.full(n,z)]]);C.F.put(V,np.r_[lin(col),.95],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
def trail(X,w,col=WH,a=.95):   # speed lines behind a fist: three thin tapered strokes along its real path, no blur
    X=A(X,float);n=len(X);u=np.linspace(0,1,n);T=np.gradient(X,axis=0);S=np.cross(T,view(X));S/=np.linalg.norm(S,axis=1)[:,None]+1e-9
    for o,k,c0 in((-.075,.7,0),(.0,1.,.15),(.080,.6,.3)):m=u>=c0;ribbon(X[m]+S[m]*o,w*k*np.sin(np.linspace(0,pi*.94,m.sum()))**1.4,col,a,0)
# ================================================================ the living shadow
mat('vink','#0D0D12',em=1,fog=0);mat('vvio','#6366F1',em=1,fog=0);mat('vghost','#0D0D12',em=1,fog=0);mat('spale','#9c5a35',em=1,fog=0);mat('spale2','#b56f47',em=1,fog=0)
def shadowpose(t,S,lag):   # what he did 0.3 s ago
    t0=max([0.]+[c for c in CUTS if c<=t+1e-6]);u=max(t0,t-lag);S2=newS(u);[f for a,f in SHOTS if u>=a-1e-7][-1](u,S2);return None if S2['V'] is None else dress('V',u,S2['V'],S2,False)
def inkfloor(t,S):   # his floor shadow: solid ink, thin violet edge, always 0.3 s behind him. The pillar's shade rubs it out
    p=shadowpose(t,S,S['inklag'])
    if p is None:return
    _,L=VANE[1].pose(p);zn=S['zone'];k=S['ink'];zf=0. if zn=='R' else S.get('gz',W.SZ1)
    P=np.concatenate([m.P for m in L]).astype(float);o=np.cumsum([0]+[len(m.P) for m in L]);T=np.concatenate([m.T+o[i] for i,m in enumerate(L)]);h=np.maximum(0,P[:,2]-zf);sx,sy=(W.SUX*S.get('sunk',1.),W.SUY*S.get('sunk',1.)) if zn=='R' else (.55*S.get('thin',1.),.10);X=np.stack([P[:,0]+sx*h,P[:,1]+sy*h],1);c=X[T].mean(1);ok=np.ones(len(T),bool)
    if zn=='R':ok&=~shapely.contains_xy(W.SHADE.buffer(.02),c[:,0],c[:,1])|(t>1e3)
    if zn=='R':ok&=~((abs(c[:,0]-W.SKY0[0])<.74)&(abs(c[:,1]-W.SKY0[1])<.74))
    T=T[ok]
    if not len(T):return
    def lay(dx,dy,z,m):C.fr.add(Mesh(np.c_[X[:,0]+dx,X[:,1]+dy,np.full(len(X),zf+z)],T,m,0,True,cast=False))
    if zn=='R':
        for a in range(6):lay(.022*math.cos(a*pi/3),.022*math.sin(a*pi/3),.0125,'vvio')
        lay(0,0,.0145,'vink')
    else:lay(0,0,.0125,'spale' if k>.5 else 'spale2')
def shadowfist(t):   # where the punching hand of the delayed shadow lies on the floor
    p=shadowpose(t,C.S,C.S['inklag']);h=wb('V',p)['R']['h'];return A([h[0]+W.SUX*h[2],h[1]+W.SUY*h[2],.02])
FST=A([(-.62,-.40),(-.20,-.52),(.22,-.58),(.56,-.52),(.76,-.34),(.80,-.06),(.78,.20),(.66,.44),(.34,.56),(.10,.50),(-.04,.66),(-.32,.64),(-.46,.44),(-.64,.38)])
FLN=[[(.77,-.30),(.50,-.30),(.26,-.24)],[(.80,-.03),(.52,-.05),(.24,-.02)],[(.77,.22),(.52,.20),(.26,.20)],[(.30,.52),(.12,.34),(-.18,.30),(-.30,.10)]]
def _fan(V,col,z=0.):c=V.mean(0)[None];n=len(V);C.F.put(np.concatenate([c,V])+C.cam['R'][:,2]*z,np.r_[col,1.],[(0,1+i,1+(i+1)%n) for i in range(n)],0)
def shadowarm(base,ctl,tip,k,t,s=.20,w=(.17,.085),seed=0,spike=0.,roll=1.):   # ink arm that peels off the floor: violet edge, torn flames, a fist with violet knuckle lines. k: how far it has come out
    if k<=.01:return
    base,ctl,tip=A(base,float),A(ctl,float),A(tip,float);n=44;u=np.linspace(0,1,n)*k;X=(1-u)[:,None]**2*base+(2*u*(1-u))[:,None]*ctl+u[:,None]**2*tip;R=C.cam['R'];T=np.gradient(X,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.cross(R[:,2],T);N/=np.linalg.norm(N,axis=1)[:,None]+1e-9;v=np.linspace(0,1,n);wd=np.interp(v,[0,.12,.6,1],[w[0]*1.9,w[0]*1.15,w[0]*.80,w[1]])*min(1.,k*2.5)
    def side(sg,ph):f=(v*7.+ph-t*2.6)%1.;jag=np.maximum(0,1-f*1.35)**1.2*np.sin(pi*np.clip(v*1.05,0,1))**.6;return wd*(1+(.62+.5*spike)*jag*(1 if sg>0 else .85))
    a,b=side(1,.13+seed*.37),side(-1,.61+seed*.21)
    def body(e,z,col):V=np.concatenate([X+N*(a+e)[:,None],X-N*(b+e)[:,None]])+R[:,2]*z;C.F.put(V,np.r_[col,1.],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
    d=T[-1];m=N[-1]*roll;c=X[-1]+d*s*.42;S_=s*(.35+.65*min(1.,k*1.6));q=lambda P,e=0.:c+d*(P[:,0]*S_*(1+e))[:,None]+m*(P[:,1]*S_*(1+e))[:,None];e_=.030
    # torn splash on the floor where it comes out
    rs=np.random.RandomState(seed+4);nn=15;an=rs.uniform(0,2*pi,nn);le=rs.uniform(.25,.85,nn)*min(1.,k*3)*(w[0]/.17);D=np.stack([np.cos(an),np.sin(an)*.8,np.zeros(nn)],1);B=base+A([0,0,.022])
    darts(B+D*.02,D,le+.05,.075*(w[0]/.17),VIL,1.,0,.12);darts(B+D*.02+A([0,0,.004]),D,le,.055*(w[0]/.17),INKC,1.,0,.12)
    body(e_*.75,.00,VIL);F0=q(FST,.13);_fan(F0,VIL,.004)
    if spike:   # iron-hard spikes on the knuckles
        for y in(-.42,-.14,.14,.40):P=A([(.62,y-.13),(1.02+.45*spike,y),(.62,y+.13)]);_fan(q(P,.10),VIL,.005);_fan(q(P),INKC,.012)
    body(0.,.008,INKC);_fan(q(FST),INKC,.014)
    for L in FLN:ribbon(q(A(L))+R[:,2]*.020,.011*S_/.2*np.sin(np.linspace(.5,pi-.3,len(L))),VIL,1.,0)
    # loose ink flakes
    m_=12;ph=(rs.random(m_)+t*rs.uniform(.6,1.4,m_))%1.;i_=(rs.random(m_)*(n-1)).astype(int);sg=np.where(rs.random(m_)<.5,1,-1);P=X[i_]+N[i_]*(sg*(wd[i_]*1.3+.16*ph))[:,None]+A([0,0,1.])*(.22*ph)[:,None];sz=.020*(1-ph)*min(1.,k*2);darts(P-T[i_]*sz[:,None],T[i_],sz*3.2,sz*.95,VIL,1.,0,.45);darts(P-T[i_]*(sz*.7)[:,None]+R[:,2]*.004,T[i_],sz*2.3,sz*.62,INKC,1.,0,.45)
# ================================================================ poses of this fight
KDK=V_(DUCK,hip=(0,.06,-.50),bend=.74,twist=-.10,hp=-.30,hy=.10,HL=(.15,-.32,.02),HR=(-.15,-.27,.02),side=.10)
KRB=V_(GD,hip=(0,.26,-.30),hyaw=-.05,hpit=-.10,bend=.74,twist=-.16,side=.12,hp=-.26,hy=.16,FL=(.19,-.44,0),FR=(-.20,.18,0),fpL=-.10,HL=(.24,-.40,-.04),HR=(-.26,-.36,-.10),fL=(-.1,-.8,.3),fR=(.1,-.7,.3),eL=(1.,.2,-.3),eR=(-1.,.2,-.3))   # folded round a blow to the ribs
VST=V_(GD,hip=(.02,-.02,-.12),bend=.12,twist=-.22,HL=(.16,-.36,-.10),HR=(-.20,-.22,-.16),hp=-.04)   # his loose upright guard
VRX=V_(RXH,hip=(.03,-.22,-.12),bend=.14,twist=.62,hyaw=.61,hy=-.70,HR=(-.12,-.56,.06),FL=(.20,.36,0),FR=(-.18,-.44,0),fyL=.9,fyR=.05,fpL=.30,fpR=0.,knL=(.7,-.8,0),knR=(-.2,-1.,0),HL=(.20,-.12,-.18))
VRW=V_(VRX,twist=-.52,hyaw=-.26,hip=(-.02,.12,-.22),HR=(-.34,.10,-.06),fR=(.05,-.6,.7),HL=(.08,-.44,-.04),hy=.44,eR=(-.8,.9,-.2))
VRB=V_(GD,hip=(0,.14,-.22),hyaw=-.10,hpit=.0,bend=.66,twist=-.30,side=-.10,hp=-.30,hy=.10,FL=(.18,-.26,0),FR=(-.20,.34,0),HL=(.24,-.34,-.24),HR=(-.26,-.36,-.14),fL=(-.2,-.7,-.2),fR=(.1,-.8,.1),kL=CLW,kR=CLW,eL=(1.,.2,-.2),eR=(-1.,.1,-.1))   # his ribs give way

class Shards:   # wired glass: thin angular panes that tumble, fall and stay on the floor
    def __init__(s,n,seed,c,ext,d,v,size=(.05,.22),floor=.012,m='glassc'):
        q=np.random.RandomState(seed);s.n=n;s.p=A(c)+q.uniform(-1,1,(n,3))*A(ext);s.v=q.normal(0,1,(n,3))*v*.28+A(d)*v*q.uniform(.45,1.25,n)[:,None];z=q.uniform(size[0],size[1],n);k=5;a=np.sort(q.uniform(0,2*pi,(n,k)),1);r=q.uniform(.55,1.,(n,k))*z[:,None]*.5;T=np.stack([np.cos(a)*r,np.sin(a)*r,np.zeros((n,k))],-1);s.B=np.concatenate([T+A([0,0,.004]),T-A([0,0,.004])],1);s.ax=q.normal(size=(n,3));s.ax/=np.linalg.norm(s.ax,axis=1)[:,None];s.w=q.uniform(5,16,n)*np.where(q.random(n)<.5,1,-1);s.a0=q.uniform(0,6,n);s.fl=floor;h=s.p[:,2]-floor;s.t1=(s.v[:,2]+np.sqrt(np.maximum(0,s.v[:,2]**2+19.6*np.maximum(h,0))))/9.8;s.m=m;F=[(0,i,i+1) for i in range(1,k-1)]+[(k,k+i+1,k+i) for i in range(1,k-1)]+[(i,k+i,k+(i+1)%k) for i in range(k)]+[(i,k+(i+1)%k,(i+1)%k) for i in range(k)];s.T=(np.asarray(F)[None]+np.arange(n)[:,None,None]*2*k).reshape(-1,3).astype(np.int32)
    def mesh(s,t):
        a=np.minimum(t,s.t1);P=s.p+s.v*a[:,None]*(1-.12*a)[:,None]+A([0,0,-4.9])*(a*a)[:,None];P[:,2]=np.maximum(P[:,2],s.fl);R=rotv(s.ax,s.a0+s.w*a);d=t>=s.t1;c,n_=np.cos(s.a0),np.sin(s.a0);Z=np.zeros(s.n);O=np.ones(s.n);Rz=np.stack([np.stack([c,-n_,Z],1),np.stack([n_,c,Z],1),np.stack([Z,Z,O],1)],1);R=np.where(d[:,None,None],Rz,R);V=np.einsum('nij,nkj->nki',R,s.B)+P[:,None];return Mesh(V.reshape(-1,3),s.T,s.m,.6,True)

class LP(dict):
    class Q:
        def __init__(s):s.b=[]
        def add(s,v,f):s.b.append((v,f))
    def __missing__(s,k):s[k]=LP.Q();return s[k]
def lanternmesh(o,M,k=1.28):   # the lantern once it has left his belt
    P_=LP();cast.lantern(P_,A(o,float),M*k);nm=dict(lant='vlant',glass='vglass',crack='vcrack')
    for q,Q in P_.items():
        b=Build()
        for v,f in Q.b:b.add(v,f,nm[q],.6,q!='crack',q=='lant')
        C.fr.add(b.mesh())

def disc_(c,rx,ry,col,a):C.F.put(A([(c[0]+rx*math.cos(q),c[1]+ry*math.sin(q),c[2]) for q in np.linspace(0,2*pi,33)[:-1]]),np.r_[col,a],[(0,i,i+1) for i in range(1,31)],0)
