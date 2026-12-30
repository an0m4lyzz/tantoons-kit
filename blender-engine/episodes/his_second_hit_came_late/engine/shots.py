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
# ================================================================ 1. he dodges the punch, not the shadow
SHX=.50
def s1(t,S):
    S['cam']=((.02,-5.05,.74),(.05,0,1.05),40);S['ground']='KV';S['ink']=1.
    a=max(0,t-1.10);x=.34+.44*(1-math.exp(-a*5.5))
    S['V']=Vf(pk(t,[(0,V_(VRX,twist=.48,hip=(.03,-.17,-.16))),(.16,VRX,'o'),(.62,V_(VRX,bend=.22,HR=(-.12,-.54,.02))),(1.0,V_(VST,hip=(.02,-.06,-.15),twist=.05,hy=-.10)),(1.8,VST)]),t,-.60,0,wind=(-.10-.30*math.exp(-t*4),.05,.03))
    stp('V',S['V'],t,VY,[(.50,VRX,-.60),(1.02,V_(VST,hip=(.02,-.06,-.15),twist=.05,hy=-.10),-.60)])
    hit_(S['V'],'V','R',A([.30,-.05,1.475+.10*sm(t,.55,.75)]),1-sm(t,.66,.92))
    S['K']=Kf(pk(t,[(0,V_(KDK,hip=(0,.06,-.40))),(.18,KDK,'o'),(.84,V_(KDK,bend=.72,hip=(0,.06,-.49),hp=-.24)),(1.02,V_(KDK,bend=.60,hip=(0,.05,-.44),hp=-.16,HL=(.18,-.30,-.02))),(1.10,V_(KRB,bend=.50,hip=(0,.12,-.30)),'i'),(1.20,KRB,'o'),(1.8,V_(KRB,bend=.52,hip=(0,.14,-.36),hp=-.34))]),t,x,.0,wind=(.05+.55*pulse(t,1.10,4),.05,.04))
    S['gust']=pulse(t,1.10,3)
    def fx(GK,GV,S):
        f=GV['R']['knuck']
        if t<.42:   # the real punch: over his head
            trail([f+A([-.85*u,0.02,.02*math.sin(u*5)]) for u in np.linspace(1,0,14)],.020,WH,.95*(1-t/.42));lines(t,(1,0,0),f,34,a=.8*(1-t/.42),seed=2,deep=.2)
        rib=GK['cp'](.03,-.10,.03)
        if .70<=t<1.62:
            b=shadowfist(max(t,.78)) if t<1.02 else shadowfist(1.02);b=b*A([1,0,0])+A([-.10,-.34,.02]);b[0]=min(b[0],-.02);r=wbrib(1.10)
            up=sm(t,.75,.98);st=ei(t,1.0,1.10,2.);re=sm(t,1.34,1.60);tip0=b+A([-.16,.02,.80]);tip=lp(tip0,r+A([-.20,-.08,-.02]),st);ctl=lp(b+A([-.44,-.02,.46]),b+A([-.36,.0,.30]),st);shadowarm(b,ctl,tip,up*(1-re),t,.235,(.150,.078),1,roll=-1.)
        impact(rib,t,1.10,.40,(1,0,.2),11,VIL);spk(rib,t,1.10,26,(.8,-.4,.5),.8,(2,6),.35,5)
        puffd((x+.18,.05,.03),t,1.10,10,.11,.7,1.2,.25,(.8,0,0),3,'rd');puffd((x+.05,.0,.03),t,.05,7,.09,.5,.7,.18,(0,0,0),7,'rd')
        skid((.50,.68),(.92,1.10),(-.16,.20),1.10,1.65,t,'#aab6c9')
        cracks((.62,.10,0),.55,sm(t,1.10,1.22),9,5,.018)
        if 1.10<=t<1.45:lines(t,(1,0,0),rib,44,a=.9*(1-(t-1.1)/.35),seed=9,deep=.35)
        chunk(CH1,t-1.10)
    S['fx']=fx
_wr={}
def wbrib(t0):   # where his ribs are at the moment of the blow
    if t0 not in _wr:S2=newS(t0);[f for a,f in SHOTS if t0>=a-1e-7][-1](t0,S2);p=dress('K',t0,S2['K'],S2,False);b=wb('K',p);_wr[t0]=b['pt'][3]+b['CM']@A([.02,-.13,.02])
    return _wr[t0]
CH1=stoneburst(16,3,(.60,.05,.03),(.5,-.1,1.),1.9,(.02,.08))
# ================================================================ 2. the clue
VTK=V_(VST,hip=(.03,.0,-.06),hroll=.04,twist=.06,hyaw=.0,bend=.02,HL=(.24,-.18,-.34),HR=(-.26,-.06,-.44),fL=(.05,-.4,-.8),nL=(-.9,.1,0),kL=RLX,kR=RLX,fR=(.1,-.7,.3),hy=.18,hp=.02,FL=(.17,-.20,0),FR=(-.18,.18,0),fyL=.10,fyR=-.55,fpR=.05,eL=(.8,.8,-.3),eR=(-.8,.6,-.5))
VPA=V_(VTK,HL=(.33,-.17,-.12),fL=(.8,-.4,.1),nL=(0,.2,-1.),kL='fist',hip=(.03,-.03,-.10),bend=.06,hy=-.30,eL=(1.,.3,-.3))
VPT=V_(VTK,HL=(.60,-.06,.02),fL=(1.,-.1,.05),nL=(0,.2,-1.),kL='fist',twist=.10,side=-.05,hip=(.06,-.03,-.10),hy=-.30,eL=(.3,1.,-.3))
V2=(-.98,-1.85)
def shfist(h,ang,s_=.15):   # his shadow's fist on the floor, drawn like a real fist so the eye can follow it
    x,y=h[0]+W.SUX*h[2],h[1]+W.SUY*h[2];c,n=math.cos(ang),math.sin(ang);q=lambda P,k:np.stack([x+(P[:,0]*c-P[:,1]*n)*k,y+(P[:,0]*n+P[:,1]*c)*k],1)
    if shapely.contains_xy(W.SHADE.buffer(.10),x,y):return False
    for k,z,col in((s_*1.16,.016,VIL),(s_,.018,INKC)):V=q(FST,k);C.F.put(np.c_[np.r_[[V.mean(0)],V],np.full(len(V)+1,z)],np.r_[col,1.],[(0,1+i,1+(i+1)%len(V)) for i in range(len(V))]+[(0,1+(i+1)%len(V),1+i) for i in range(len(V))],0)
    for L in FLN:P_=q(A(L),s_);ribbon(np.c_[P_,np.full(len(P_),.022)],np.full(len(P_),.008),VIL,1.,0)
    return True
def s2(t,S):
    S['cam']=kc(t,[(1.8,((-.22,-1.66,.64),4.60,.04,.34,40)),(3.6,((-.19,-1.68,.66),4.42,.035,.335,40))]);S['ground']='V';S['ink']=1.;S['inklag']=.0;R=RY_-.34
    S['V']=fig(breathe(pk(t,[(1.8,V_(VTK,HR=(-.20,-.30,-.10),fR=(.2,-.6,.6),kR=FS)),(2.02,VPA,'o'),(2.22,VPA),(2.36,VPT,'o'),(2.74,V_(VPT,HL=(.58,-.10,.0))),(2.90,VPA,'o'),(3.20,V_(VPA,hy=-.24)),(3.6,V_(VPA,HL=(.34,-.16,-.16),hy=-.18))]),t,.6),t,(*V2,0),R,wind=(-.10,.05,.03))
    steps('V',S['V'],t,R,[(1.8,V_(VTK,FL=(.17,-.08,0)),V2[0]),(1.86,V_(VTK,FL=(.17,-.08,0)),V2[0]),(2.12,VTK,V2[0])],V2[1])
    S['K']=fig(breathe(pk(t,[(1.8,V_(CRDK,hy=.04)),(2.45,V_(CRDK,hy=.02)),(2.66,V_(CRDK,hy=.04,hp=-.06),'o'),(2.90,V_(CRDK,hy=.04,hp=-.08)),(3.14,V_(CRDK,hy=.74,hp=-.24,twist=.06),'o'),(3.6,V_(CRDK,hy=.80,hp=-.24,twist=.08))]),t,.8),t,(.35,-4.16,-.29),KY+.12,wind=(.05,.04,.02))
    def fx(GK,GV,S):
        h=GV['L']['h'];e=GV['L']['el'];q=lambda P:A([P[0]+W.SUX*P[2],P[1]+W.SUY*P[2]]);d=q(h)-q(e);shfist(h,math.atan2(d[1],d[0]))
        for t0 in(2.30,2.85):   # it goes out on the edge of the shade, and snaps back on it
            a=t-t0
            if 0<=a<.18:x=A([*q(h),.05]);star(x,.17*(1-a/.18),VIL,8,.3,.3,1,0,.03,int(t0*9));star(x,.09*(1-a/.18),WH,7,.1,.3,1,0,.05,3)
        cracks((.62,.10,0),.55,1.,9,5,.018)
    S['fx']=fx
CRDK=V_(GD,hip=(0,.0,-.24),bend=.30,twist=-.14,hp=-.14,hy=.20)
# ================================================================ 3. inside the jab
VJW=V_(VST,hip=(.0,.04,-.16),HL=(.16,-.26,-.06),twist=-.10)
VJB=V_(GD,hip=(.0,-.16,-.18),bend=.16,twist=-.50,hyaw=-.36,hy=.62,HL=(.10,-.56,.06),fL=None,nL=(-.4,.1,-.9),HR=(-.18,-.20,-.10),fyL=-.05,FL=(.18,-.46,0),FR=(-.22,.30,0),fpR=.5,eL=(1.,.1,.1))
KIN=V_(GD,hip=(.02,.02,-.40),bend=.44,twist=.42,hyaw=.26,hy=-.36,hp=-.30,side=-.10,HL=(.34,-.06,-.32),fL=(-.05,-.8,.1),eL=(.9,.8,-.2),HR=(-.13,-.28,.02),fR=(.1,-.3,.95))
KHK=V_(LGH,hip=(-.02,-.16,-.30),bend=.34,twist=-.60,hyaw=-.52,hy=.62,hp=-.26,HL=(.02,-.50,-.18),fL=None,nL=(-.2,.6,-.7),eL=(1.,.3,-.2))
def s3(t,S):
    S['cam']=kc(t,[(3.6,((.0,0,1.00),4.75,.16,-.12,39)),(4.30,((-.06,0,1.00),4.6,.14,-.12,39)),(4.6,((-.26,0,1.00),4.5,.13,-.12,39),'o'),(5.0,((-.30,0,1.00),4.45,.12,-.12,39))]);S['roll']=8.;S['ground']='KV';S['ink']=1.
    vx=float(kf(t,[(3.6,-.92),(3.92,-.62,'o'),(4.30,-.60),(4.62,-.92,'o'),(5.0,-.95)]))
    S['V']=Vf(pk(t,[(3.6,VST),(3.76,VJW,'o'),(3.96,VJB,'i'),(4.24,V_(VJB,HL=(.12,-.50,.02),twist=-.36)),(4.30,V_(VRB,bend=.40,hip=(0,.04,-.18))),(4.42,VRB,'o'),(5.0,V_(VRB,bend=.54,hp=-.22,HR=(-.24,-.30,-.20)))]),t,vx,0,wind=(-.08-.45*pulse(t,4.30,4),.05,.04))
    stp('V',S['V'],t,VY,[(3.6,VST,-.92),(3.98,VJB,-.62)])
    hit_(S['V'],'V','L',A([vx+.80,-.06,1.44]),win(t,3.86,3.96,4.12,4.28))
    kx=float(kf(t,[(3.6,.72),(3.86,.66),(4.12,.36,'o'),(4.30,.24,'i'),(5.0,.26)]))
    p=pk(t,[(3.6,GD),(3.84,V_(KDK,hip=(0,.02,-.40),side=.18)),(4.10,KIN,'o'),(4.30,KHK,'i'),(4.72,V_(KHK,HL=(.04,-.48,-.16),hip=(-.02,-.14,-.30))),(5.0,V_(KHK,twist=-.40,HL=(.08,-.44,-.12)))]);p=Kf(p,t,kx,-.02,wind=(.05-.2*pulse(t,4.30,5),.05,.03))
    steps('K',p,t,KY,[(3.6,GD,.72),(3.84,GD,.70),(4.14,V_(KIN,FL=GD['FL'],FR=GD['FR']),.36),(4.28,V_(KHK,FL=GD['FL'],FR=(-.24,.28,0)),.24)],-.02)
    b=wb('V',S['V']);rb=b['pt'][3]+b['CM']@A([-.06,-.155,-.02]);k=win(t,4.22,4.30,4.72,4.92);S['K']=hit_(p,'K','L',rb+A([.075,-.01,0]),k)
    def fx(GK,GV,S):
        h=GK['L']['knuck'];j=GV['L']['knuck']
        if 3.90<t<4.16:trail([j+A([-.62*u,.0,.0]) for u in np.linspace(1,0,12)],.015,WH,.9*(1-sm(t,4.02,4.16)))
        impact(rb,t,4.30,.38,(-1,0,.1),21,LIM);spk(rb,t,4.30,26,(-.8,-.5,.4),.8,(2,6),.35,6)
        puffd((kx+.30,.12,.03),t,4.20,8,.09,.55,.9,.2,(.3,0,0),4,'rd');puffd((vx-.2,.1,.03),t,4.34,8,.10,.6,1.,.2,(-.7,0,0),5,'rd')
        skid((-.52,-.80),(-.92,-1.24),(-.12,.20),4.32,4.62,t,'#aab6c9')
        cracks((.62,.10,0),.55,1.,9,5,.018)
        if 4.30<=t<4.62:lines(t,(-1,0,0),rb,44,a=.9*(1-(t-4.3)/.32),seed=12,deep=.35)
    S['fx']=fx
# ================================================================ 4. blow one, blow two
VLW=V_(LHW,HL=(.40,.02,-.10));VLH=V_(LHH,hip=(-.03,-.20,-.18),bend=.22,HL=(.04,-.54,.02),FL=(.20,-.44,0),FR=(-.22,.30,0),fpR=.5)
KGU=V_(BLOCK,hip=(.02,.08,-.30),bend=.30,FL=(.20,-.36,0),FR=(-.24,.38,0),fyL=.10,fyR=-.80,fpL=0.,fpR=.24,knL=(.32,-1,0),knR=(-.70,-.9,0),twist=-.10,hyaw=-.06,hy=.14)
KG2=V_(KGU,hip=(.02,.22,-.28),bend=.10,twist=-.34,hy=-.22,hp=-.08,side=-.10,hr=-.10,HL=(.06,-.32,.02),FL=(.20,-.30,0),FR=(-.24,.46,0))
def s4(t,S):
    S['cam']=kc(t,[(5.0,((-.24,0,1.14),4.6,-.34,.02,40)),(5.9,((.04,0,1.14),4.45,-.33,.02,40)),(6.4,((.20,0,1.12),4.5,-.32,.02,40))]);S['ground']='KV';S['ink']=1.
    vx=float(kf(t,[(5.0,-.86),(5.16,-.88),(5.35,-.62,'i'),(5.62,-.60),(6.4,-.42)]));kx=float(kf(t,[(5.0,.34),(5.35,.36),(5.50,.48,'o'),(5.90,.50),(6.18,.84,'o'),(6.4,.88)]))
    S['V']=Vf(pk(t,[(5.0,V_(VRB,bend=.40)),(5.14,V_(VLW,bend=.30),'o'),(5.35,VLH,'i'),(5.56,V_(VLH,HL=(.08,-.44,-.02))),(5.84,V_(VST,HL=(.14,-.38,-.06),twist=.10)),(6.4,V_(VRW,twist=-.20))]),t,vx,0,wind=(-.12-.3*pulse(t,5.35,4),.05,.03))
    K=pk(t,[(5.0,V_(KHK,twist=-.20)),(5.22,KGU,'o'),(5.35,V_(KGU,bend=.34,hip=(.02,.06,-.32))),(5.42,V_(KGU,bend=.16,hip=(.02,.16,-.30)),'o'),(5.70,KGU),(5.90,V_(KGU,twist=-.16)),(5.98,KG2,'o'),(6.4,V_(KG2,twist=-.20,hy=.0))]);S['K']=Kf(K,t,kx,0,wind=(.05+.35*pulse(t,5.35,5)+.45*pulse(t,5.90,4),.05,.03))
    stp('V',S['V'],t,VY,[(5.0,V_(VRB,bend=.40),-.86),(5.35,VLH,-.62)]);stp('V',S['V'],t,VY,[(5.60,VLH,-.60),(5.98,V_(VST,HL=(.14,-.38,-.06),twist=.10),-.545),(6.4,V_(VRW,twist=-.20),-.42)])
    b=wb('K',S['K']);g=(b['L']['h']+b['R']['h']+b['L']['el']+b['R']['el'])/4;hit_(S['V'],'V','L',g+A([-.10,-.05,.04]),win(t,5.26,5.35,5.50,5.66))
    def fx(GK,GV,S):
        g=(GK['L']['h']+GK['R']['h']+GK['L']['el']+GK['R']['el'])/4+A([-.05,-.10,.02]);sl=GK['L']['sh']+A([-.10,-.08,.0]);v=GV['L']['knuck']
        if 5.24<t<5.36:trail([v+A([-.55*u,.10*u,.02]) for u in np.linspace(1,0,12)],.015,WH,.9)
        impact(g,t,5.35,.24,(1,0,0),31);spk(g,t,5.35,16,(.6,-.5,.5),.8,(2,5),.3,7,.008)
        if 5.56<=t<6.30:
            b=A([.02,.12,.02]);up=sm(t,5.58,5.80);st=ei(t,5.80,5.90,2.);re=sm(t,6.04,6.26);tip=lp(b+A([-.22,-.10,1.05]),SH4()+A([-.20,-.10,.0]),st);shadowarm(b,lp(b+A([-.46,-.05,.60]),b+A([-.34,-.12,.62]),st),tip,up*(1-re),t,.205,(.145,.070),2,roll=-1.)
        impact(sl,t,5.90,.32,(1,0,.3),33);spk(sl,t,5.90,22,(.8,-.3,.6),.8,(2,6),.35,8)
        puffd((kx+.25,.1,.03),t,5.36,7,.09,.5,.8,.2,(.6,0,0),6,'rd');puffd((kx+.25,.1,.03),t,5.92,11,.11,.7,1.2,.25,(.9,0,0),9,'rd')
        cracks((.62,.10,0),.55,1.,9,5,.018)
        for t0,p_ in((5.35,g),(5.90,sl)):
            if t0<=t<t0+.26:lines(t,(1,0,0),p_,36,a=.7*(1-(t-t0)/.26),seed=int(t0*10),deep=.2)
    S['fx']=fx
_s4={}
def SH4():
    if 0 not in _s4:S2=newS(5.899);s4(5.899,S2);p=dress('K',5.899,S2['K'],S2,False);_s4[0]=wb('K',p)['L']['sh']
    return _s4[0]
# ================================================================ 5. blow three: the loudest
VOW=V_(VRW,hip=(-.02,.10,-.34),bend=.34,HR=(-.42,.12,.16),fR=(.1,-.3,.95),FL=(.20,-.42,0),FR=(-.24,.40,0),fyL=.05,fyR=-.8,fpL=0.,fpR=.2,knL=(.3,-1,0),knR=(-.7,-.8,0),eR=(-.9,.5,.5))
VOH=V_(VRX,hip=(.03,-.22,-.30),bend=.26,twist=.70,hp=-.10,hy=-.78,HR=(-.06,-.54,.08),side=.10)
KJP=V_(FLY,hip=(0,.10,-.06),bend=.60,hpit=.30,HL=(.14,-.38,.02),HR=(-.12,-.34,-.02),fL=(-.35,-.1,.95),fR=(.35,-.1,.95),nL=(0,.9,.2),nR=(0,.9,.2),FL=(.17,-.40,.36),FR=(-.15,-.24,.28),fpL=.2,fpR=.5,knL=(.4,-1,.6),knR=(-.35,-1,.5),eL=(1.,0,-.6),eR=(-1.,0,-.6),cen=.95)
def k5(t):
    a=max(0.,t-7.20);return A([.58+.55*min(a,.12)/.12*.4+(9.5*max(0,a-.05)**1.55),0,.0+1.5*a-1.0*a*a if a>0 else 0.])
def s5(t,S):
    S['cam']=(A([-1.35,-4.62,.34]),A([.02,.05,1.02]),42);S['ground']='V' if t>=7.2 else 'KV';S['ink']=1.
    vx=float(kf(t,[(6.4,-.72),(6.62,-.74),(6.85,-.52,'i'),(8.0,-.50)]))
    S['V']=Vf(pk(t,[(6.4,V_(VRW,twist=-.30,FL=VOW['FL'],FR=VOW['FR'],fyL=.05,fyR=-.8,fpL=0.,fpR=.2,knL=VOW['knL'],knR=VOW['knR'])),(6.66,VOW,'o'),(6.85,VOH,'i'),(7.12,V_(VOH,bend=.50)),(7.5,V_(VOH,bend=.38,hp=-.10,hip=(.03,-.24,-.32),HR=(-.10,-.46,-.12))),(8.0,V_(VRX,bend=.20,HR=(-.18,-.36,-.10)))]),t,vx,0,wind=(-.12-.35*pulse(t,6.85,4)-.6*pulse(t,7.2,3),.05,.04))
    stp('V',S['V'],t,VY,[(6.56,VOW,-.737),(6.85,VOH,-.52)])
    hit_(S['V'],'V','R',A([.46,-.30,1.50]),win(t,6.74,6.85,7.24,7.46))
    pos=k5(t);K=pk(t,[(6.4,V_(KG2,twist=-.20)),(6.70,KGU,'o'),(6.83,V_(KGU,side=.16,hip=(.04,.10,-.50),bend=.52,hr=.10,hp=-.20),'o'),(7.04,V_(KGU,hip=(.02,.06,-.46),bend=.46,hp=-.18)),(7.20,V_(KGU,hip=(.02,.06,-.34))),(7.34,KJP,'o'),(8.0,V_(KJP,twist=.2))])
    if t<7.2:S['K']=Kf(K,t,pos[0],0,wind=(.05,.05,.03))
    else:S['K']=fig(K,t,pos,RZ(KY)@RX(-.30*sm(t,7.2,7.6)),wind=(-.55,.05,.1),flo=.4)
    S['gust']=1.6*pulse(t,7.2,2.)
    def fx(GK,GV,S):
        g=(GK['L']['h']+GK['R']['h']+GK['L']['el']+GK['R']['el'])/4+A([-.06,-.06,0]);v=GV['R']['knuck']
        if 6.74<t<7.0:trail([v+A([-.50*u-.05,.0,.55*u]) for u in np.linspace(1,0,14)],.020,WH,.95*(1-sm(t,6.90,7.0)))
        if 6.88<=t<7.75:
            b=A([.02,.10,.02]);up=sm(t,6.90,7.08);st=ei(t,7.08,7.20,2.);re=sm(t,7.44,7.72);tip=lp(b+A([-.55,-.10,1.75]),G5()+A([-.33,-.08,.02]),st);shadowarm(b,lp(b+A([-.80,-.05,.80]),b+A([-.52,-.10,.95]),st),tip,up*(1-re),t,.33,(.24,.12),3,.9,-1.)
        impact(g if t<7.5 else G5(),t,7.20,.46,(1,0,.2),41,VIL);spk(G5(),t,7.20,40,(.9,-.3,.5),.9,(3,9),.45,9);ring(G5(),t,7.20,.62,(1,-.3,.1),.18,.04)
        puffd((.45,.1,.03),t,7.20,16,.15,.9,1.9,.45,(1.0,0,0),12,'rd');shockwave((.2,.1,.03),t,7.20,2.2,.42,.22,WH,1.,40,4)
        cracks((.62,.10,0),.55,1.,9,5,.018);cracks((-.30,-.02,0),.95,sm(t,7.20,7.30),12,8,.024);chunk(CH5,t-7.20)
        if 7.20<=t<7.62:lines(t,(1,0,0),G5(),60,a=.95*(1-(t-7.2)/.42),seed=19,deep=.5)
    S['fx']=fx
_s5={}
def G5():
    if 0 not in _s5:S2=newS(7.199);s5(7.199,S2);p=dress('K',7.199,S2['K'],S2,False);b=wb('K',p);_s5[0]=(b['L']['h']+b['R']['h']+b['L']['el']+b['R']['el'])/4
    return _s5[0]
CH5=stoneburst(40,13,(-.05,.05,.03),(.4,-.1,1.),3.0,(.03,.14),(.35,.3,.03))
SHOTS=[(0,s1),(1.8,s2),(3.6,s3),(5.0,s4),(6.4,s5)]
FK['K']+=[(0,'strain'),(.35,'focus'),(1.02,'shock'),(1.10,'strain'),(1.8,'focus'),(2.45,'focus',(0,1.)),(2.65,'angry',(0,1.)),(2.90,'focus',(.6,.1)),(3.6,'focus'),(4.10,'angry'),(4.5,'grin'),(5.0,'focus'),(5.35,'strain'),(5.62,'focus'),(5.90,'strain'),(6.4,'focus'),(6.85,'focus'),(7.20,'strain'),(7.42,'grin')]
FK['V']+=[(0,'angry'),(.55,'smirk'),(1.10,'laugh'),(1.8,'smirk'),(3.1,'smirk'),(3.6,'smirk'),(3.90,'angry'),(4.30,'shock'),(4.52,'strain'),(5.0,'angry'),(6.4,'angry'),(7.20,'laugh'),(7.6,'smirk')]
# ================================================================ 6. through the door, on purpose
KTM=V_(FLY,hip=(0,0,0),bend=.70,hpit=.20,twist=.30,side=.16,HL=(.20,-.34,.10),HR=(-.24,-.28,-.10),fL=(-.3,-.3,.9),nL=(0,.9,.2),FL=(.16,-.42,.40),FR=(-.15,-.10,.30),fpL=.5,fpR=.8,cen=.95)
VSP=lambda ph:run(ph,.52)
VKK=P(hip=(0,-.04,.0),hyaw=-.50,hroll=.10,hpit=-.10,bend=.10,twist=.40,side=.24,hp=-.02,hy=.10,FL=(.10,-.10,.44),FR=(-.05,-.86,.70),fpL=.9,fpR=-1.10,fyL=.3,fyR=-.1,knL=(.5,-1,-.2),knR=(-.3,-.6,1.),HL=(.34,.02,-.18),HR=(-.32,.10,-.22),kL='fist',kR='fist',fL=(-.1,-.7,.3),fR=(.1,-.6,.2),eL=(.9,.6,-.3),eR=(-.9,.7,-.2),cen=1.0)
KBK=V_(FLY,hip=(0,.10,-.10),bend=.44,hpit=.10,twist=-.05,hp=-.18,hy=-.10,HL=(.02,-.36,.02),HR=(-.05,-.30,-.02),fL=(-.55,-.15,.85),fR=(.55,-.15,.85),nL=(0,.9,.2),nR=(0,.9,.2),kL='fist',kR='fist',FL=(.17,-.42,.36),FR=(-.16,-.14,.24),fpL=.1,fpR=.6,knL=(.4,-1,.5),knR=(-.35,-1,.3),eL=(1.,-.1,-.5),eR=(-1.,-.1,-.5),cen=.95)
def k6(t):
    if t<8.70:return kf(t,[(8.0,(-3.3,0,.34)),(8.12,(-1.95,0,.36),'l'),(8.48,(-.05,0,.38),'o'),(8.70,(.14,0,.34))])
    a=t-8.70;return A([.14+.25*min(a,.10)*2+7.4*max(0,a-.08)**1.5,0,.34+1.1*a-3.6*a*a])
def s6(t,S):
    S['cam']=kc(t,[(8.0,((-1.06,0,1.18),4.7,.10,-.03,40)),(8.16,((-1.02,0,1.18),4.65,.10,-.03,40)),(8.48,((-.24,0,1.10),4.75,.02,-.03,40),'o'),(8.70,((-.16,0,1.08),4.7,.0,-.03,40)),(9.5,((.34,0,1.00),4.6,-.04,-.02,40))]);S['ink']=.9;S['gz']=0.;S['thin']=.9
    pos=k6(t);S['K']=fig(pk(t,[(8.0,KTM),(8.20,V_(KTM,bend=.86,HL=(.10,-.36,.12),HR=(-.12,-.30,.06)),'o'),(8.50,V_(KBK,bend=.54),'o'),(8.70,KBK),(8.80,V_(KBK,bend=.66,hip=(0,.22,-.06)),'o'),(9.5,V_(KTM,twist=-.1,bend=.40))]),t,pos,RZ(KY)@RX(-.22*(1-sm(t,8.2,8.5))-.30*sm(t,8.72,9.2)),wind=(-.40-.3*pulse(t,8.7,3),.05,.12),flo=.4)
    if t>=8.04:
        vp=kf(t,[(8.04,(-3.5,.04,0)),(8.38,(-1.55,.04,0),'l'),(8.58,(-.90,.03,.30),'o'),(8.70,(-.66,.02,.34),'l'),(8.96,(-.44,.02,.30)),(9.22,(-.34,.02,0.),'a'),(9.5,(-.25,.02,0))]);ph=(t-8.04)*17.+1.1
        if t<8.38:P_=VSP(ph)
        else:P_=pk(t,[(8.38,VSP(.34*17+1.1)),(8.54,V_(VKK,FR=(-.12,-.30,.40),fpR=-.2,hyaw=-.2),'o'),(8.70,VKK,'i'),(8.92,V_(VKK,bend=.20)),(9.22,LAND,'s'),(9.5,V_(LAND,bend=.44,hip=(0,0,-.34)))])
        S['V']=Vf(P_,t,*vp,R=RY_-.30,wind=(-.55,.05,.05),flo=.3)
        b=wb('K',S['K']);g=(b['L']['h']+b['R']['h']+b['L']['el']+b['R']['el'])/4;k=win(t,8.60,8.70,8.74,8.86)
        if k>0 and 8.55<t<9.:at_(S['V'],'V','R','sole',g+A([-.09,-.03,-.02]),k)
    S['ground']='V' if t<8.38 or t>=9.22 else ''
    def fx(GK,GV,S):
        c=A([-1.85,0,1.25])
        for ch in GL6:
            if t>=8.12:C.fr.add(ch.mesh(t-8.12))
        if t>=8.12:C.fr.add(BR6.mesh(t-8.12))
        else:
            b=Build();W.wdoor(b,-1.88);C.fr.add(b.mesh())
        impact(c,t,8.12,.34,(1,0,0),61,L_('#e9f7ff'));spk(c,t,8.12,30,(1,-.2,.3),.8,(2,7),.4,14)
        if GV is not None and t>8.6:
            g=(GK['L']['h']+GK['R']['h']+GK['L']['el']+GK['R']['el'])/4+A([-.05,-.08,0]) if t<8.74 else G6();impact(g,t,8.70,.30,(1,0,0),62,L_('#FFB347'));spk(g,t,8.70,20,(.8,-.4,.4),.8,(2,6),.35,15)
            if 8.44<t<8.74:h=GV['R']['sole'];trail([h+A([-.62*u,.02,-.16*u*u]) for u in np.linspace(1,0,12)],.018,WH,.9)
        puffd((-1.7,.0,.03),t,8.22,10,.12,.7,1.2,.4,(.8,0,0),5,'sd');puffd((-.34,.05,.03),t,9.22,9,.10,.6,1.,.2,(.3,0,0),6,'sd')
        for t0,q in((8.12,c),(8.70,G6())):
            if t0<=t<t0+.30:lines(t,(1,0,0),q,40,a=.8*(1-(t-t0)/.30),seed=int(t0*10),deep=.25)
    S['fx']=fx
_s6={}
def G6():
    if 0 not in _s6:
        S2=newS(8.699);s6(8.699,S2);p=dress('K',8.699,S2['K'],S2,False);b=wb('K',p);_s6[0]=(b['L']['h']+b['R']['h']+b['L']['el']+b['R']['el'])/4+A([-.05,-.08,0])
    return _s6[0]
class Shards:   # wired glass: thin angular panes that tumble, fall and stay on the floor
    def __init__(s,n,seed,c,ext,d,v,size=(.05,.22),floor=.012,m='glassc'):
        q=np.random.RandomState(seed);s.n=n;s.p=A(c)+q.uniform(-1,1,(n,3))*A(ext);s.v=q.normal(0,1,(n,3))*v*.28+A(d)*v*q.uniform(.45,1.25,n)[:,None];z=q.uniform(size[0],size[1],n);k=5;a=np.sort(q.uniform(0,2*pi,(n,k)),1);r=q.uniform(.55,1.,(n,k))*z[:,None]*.5;T=np.stack([np.cos(a)*r,np.sin(a)*r,np.zeros((n,k))],-1);s.B=np.concatenate([T+A([0,0,.004]),T-A([0,0,.004])],1);s.ax=q.normal(size=(n,3));s.ax/=np.linalg.norm(s.ax,axis=1)[:,None];s.w=q.uniform(5,16,n)*np.where(q.random(n)<.5,1,-1);s.a0=q.uniform(0,6,n);s.fl=floor;h=s.p[:,2]-floor;s.t1=(s.v[:,2]+np.sqrt(np.maximum(0,s.v[:,2]**2+19.6*np.maximum(h,0))))/9.8;s.m=m;F=[(0,i,i+1) for i in range(1,k-1)]+[(k,k+i+1,k+i) for i in range(1,k-1)]+[(i,k+i,k+(i+1)%k) for i in range(k)]+[(i,k+(i+1)%k,(i+1)%k) for i in range(k)];s.T=(np.asarray(F)[None]+np.arange(n)[:,None,None]*2*k).reshape(-1,3).astype(np.int32)
    def mesh(s,t):
        a=np.minimum(t,s.t1);P=s.p+s.v*a[:,None]*(1-.12*a)[:,None]+A([0,0,-4.9])*(a*a)[:,None];P[:,2]=np.maximum(P[:,2],s.fl);R=rotv(s.ax,s.a0+s.w*a);d=t>=s.t1;c,n_=np.cos(s.a0),np.sin(s.a0);Z=np.zeros(s.n);O=np.ones(s.n);Rz=np.stack([np.stack([c,-n_,Z],1),np.stack([n_,c,Z],1),np.stack([Z,Z,O],1)],1);R=np.where(d[:,None,None],Rz,R);V=np.einsum('nij,nkj->nki',R,s.B)+P[:,None];return Mesh(V.reshape(-1,3),s.T,s.m,.6,True)
GL6=[Shards(46,3,(-1.8,0,1.40),(.05,.42,.50),(1.,0,.22),3.6),Shards(26,4,(-1.8,-.1,1.30),(.05,.40,.50),(1.,-.55,.30),4.2,(.04,.14)),Shards(14,5,(-1.8,0,1.1),(.05,.4,.7),(1.,.1,.1),2.6,(.16,.40),m='sdoor')]
BR6=stoneburst(16,7,(-1.8,0,.6),(1.,0,.5),2.4,(.03,.10),(.05,.4,.5),'wood2')
# ================================================================ 7. over the rail
RLX_=4.35
KVA=P(hip=(0,0,0),hyaw=.0,hroll=.0,bend=.30,twist=.10,side=-.42,hp=-.10,hy=-.10,HL=(.28,-.18,-.50),fL=(.1,-.2,-1.),nL=(.1,1.,0),kL='claw',HR=(-.40,-.10,.10),fR=(-.4,-.4,.7),kR='fist',FL=(.12,-.52,.62),FR=(-.18,-.60,.70),fpL=.2,fpR=.3,knL=(.3,-1,.6),knR=(-.3,-1,.6),eL=(.7,.9,.1),eR=(-1.,.3,.1),cen=.95)
KSL=V_(SKID,hip=(0,.16,-.58),hpit=.55,bend=.36,HL=(.40,.06,-.42),fL=(.3,-.2,-.9),kL='claw',HR=(-.30,-.34,-.02),FL=(.20,-.66,.03),FR=(-.16,-.44,.0),fpL=-.20,fpR=.0,knL=(.4,-1,.6),knR=(-.4,-1,.8))
def s7(t,S):
    z1=W.SZ1;S['bend']=eo(t,10.02,10.12,2.)*(1-.12*math.exp(-max(0,t-10.12)*9)*math.sin(max(0,t-10.12)*50)) if t>10.02 else 0.;S['shake']=pulse(t,10.10,5)*math.sin(t*90);S['door']=1.35*bk(t,10.70,10.92) if t>10.70 else 0.;S['cool']=float(sm(t,9.8,10.9))*.75
    S['cam']=kc(t,[(9.5,((2.95,0,.45),4.75,-.10,-.02,42)),(10.06,((4.20,0,-.72),4.65,-.06,-.03,42)),(10.50,((5.10,0,-.90),4.75,-.10,-.02,42)),(10.82,((6.15,0,-.94),4.85,-.26,.0,42)),(11.0,((6.30,0,-.94),4.85,-.28,.0,42))]);S['ink']=.4;S['gz']=z1;S['thin']=1.+2.6*sm(t,10.4,11.)
    pos=kf(t,[(9.5,(2.35,.10,-.10)),(9.80,(3.35,.05,-.55),'l'),(10.02,(4.12,-.28,-.92),'l'),(10.16,(4.40,-.62,-.86)),(10.34,(4.75,-1.12,-1.10),'l'),(10.48,(5.20,-1.20,z1),'a'),(11.0,(8.0,-.55,z1),'l')]);RT=RZ(KY-.1)
    p=fig(pk(t,[(9.5,V_(KTM,twist=.4)),(9.80,V_(KTM,bend=.50,HL=(.24,-.30,-.30))),(10.02,V_(KVA,bend=.40),'o'),(10.20,KVA),(10.36,V_(KSL,FL=(.20,-.60,.20),FR=(-.16,-.40,.16),hip=(0,.10,-.40))),(10.50,KSL,'o'),(11.0,KSL)]),t,pos,RT,wind=(-.50,.05,.08),flo=.35)
    grip=A([RLX_,-.82,z1+.93-.24*S['bend']]);k=win(t,9.94,10.02,10.20,10.32)
    if k>0:at_(p,'K','L','h',grip+A([0,0,.02]),k*.75);hit_(p,'K','L',grip+A([0,0,.02]),k);aim(p,'L',(.3,-.25,-.9),(0,.4,-1.)) if k>.5 else None
    S['K']=p if pos[0]<7.9 else None
    vp=kf(t,[(9.5,(2.0,.15,.5)),(9.80,(2.0,.15,.5)),(10.42,(4.84,.20,z1),'a'),(11.0,(4.98,.20,z1))])
    if t>=9.80:
        S['V']=Vf(pk(t,[(9.80,V_(LEAPE,HL=(.36,.02,-.10),HR=(-.36,.04,-.10),fR=None,fL=None,nR=None,eR=(-.8,.6,.1))),(10.40,V_(LAND,hip=(0,.02,-.30))),(10.50,LAND,'o'),(11.0,V_(VST,bend=.24,hip=(0,0,-.20)))]),t,*vp,wind=(-.30+.2*sm(t,10.4,10.8),.05,.20-.18*sm(t,10.4,10.6)),flo=.3*(t<10.5))
        S['ground']='V' if t>=10.42 else ''
    if t>=10.48:S['ground']+='K'
    def fx(GK,GV,S):
        spk(grip,t,10.04,18,(.2,-.6,.4),.8,(1,4),.35,17)
        q=np.random.RandomState(2)
        for i in range(16):   # rust flakes off the bent bar
            a=t-10.06-.02*i
            if 0<a<.9:c=grip+A([q.uniform(-.4,.4),-.02,-.02])+A([q.uniform(-.3,.3),-q.uniform(.1,.5),q.uniform(.2,.9)])*a-A([0,0,4.6*a*a]);
            else:continue
            if c[2]>z1:star(c,.022,L_('#a24f2a'),5,a*9+i,.55,1,0,.01,i,.2)
        if t>=10.48:puffd((pos[0]-.3,-1.2,z1+.03),t,10.48,12,.11,.6,.9,.18,(2.6,0,0),6,'sd',z1);spk((min(pos[0],7)-.1,-1.25,z1+.03),t,10.5,14,(-1,-.2,.4),.6,(1,3),.3,18)
        puffd((4.84,.2,z1+.03),t,10.42,12,.12,.7,1.3,.2,(0,0,0),7,'sd',z1)
        if t<10.0:lines(t,(1,.0,-.5),pos,34,a=.7,seed=21,deep=.1)
        if t>=10.72:C.F.put(A([(W.SEX+.1,-.95,z1+.02),(W.SEX+.1,.95,z1+.02),(W.SEX-1.9,.75,z1+.02),(W.SEX-1.9,-1.35,z1+.02)]),np.r_[lin('#9dbbdc'),.85*sm(t,10.72,10.92)],[(0,1,2),(0,2,3)],0)
    S['fx']=fx
# ================================================================ 8. he brakes where no sun reaches
KBR=V_(GD,hip=(0,.10,-.42),hpit=.14,bend=.40,twist=-.26,FL=(.22,-.52,0),FR=(-.26,.36,0),fpL=-.12,fpR=.30,HL=(.30,-.32,-.16),HR=(-.34,-.10,-.26),hp=-.36)
def s8(t,S):
    S['cam']=kc(t,[(11.0,((.02,0,1.02),4.65,.10,-.15,40)),(12.0,((.30,0,1.04),4.55,.05,-.15,40),'o'),(12.6,((.36,0,1.05),4.45,.04,-.15,40))]);S['ground']='K'
    x=float(kf(t,[(11.0,-1.05),(11.92,.52,'o'),(12.6,.54)]))
    S['K']=Kf(pk(t,[(11.0,KSL),(11.34,V_(KBR,hip=(0,.16,-.52),hpit=.34)),(11.80,KBR),(12.16,V_(GD,hip=(0,.0,-.26)),'o'),(12.6,GD)]),t,x,0,wind=(-.50*(1-sm(t,11.5,11.95))+.35*pulse(t,11.92,4)*1.+.02,.04,.03),flo=.25*(1-sm(t,11.4,11.9)))
    def fx(GK,GV,S):
        skid((-2.2,-2.5),(x+.10 if t<11.92 else .62,x-.42 if t<11.92 else .10),(-.16,.24),10.4,10.9,t,'#dfe8f3',w=.026)
        if t<11.95:puffd((x-.35,.05,.03),t,11.30,14,.12,.7,.9,.2,(1.6,0,0),6,'ud');stream((x-.30,-.10,.03),(-1,-.2,.35),t,26,(1,3.4),.4,.35,5,.008,SPK)
        puffd((x-.1,.05,.03),t,11.86,12,.12,.8,1.2,.25,(-.8,0,0),8,'ud')
        if t<11.7:lines(t,(1,0,0),GK['ch'],30,a=.6*(1-sm(t,11.3,11.7)),seed=5,deep=.1)
    S['fx']=fx
# ================================================================ 9. the only wide shot
KTP=V_(GD,hip=(0,-.02,-.12),bend=.10,twist=-.06,hy=.16,hp=.02,HL=(.05,-.36,-.10),fL=(-.75,-.45,.2),nL=(.2,.6,-.7),kL=(1.0,1.2,1.4,1.6),HR=(-.09,-.34,-.13),fR=(.75,-.4,.1),nR=(0,-.3,1.),kR='open',eL=(1.,.2,-.5),eR=(-1.,.2,-.5))
def s9(t,S):
    S['cam']=((.0,-7.0,1.02),(0,0,1.52),44);S['ground']='KV' if t>=12.68 else 'K';tap=lambda q:math.exp(-((t-q)/.045)**2)
    hop=.022*abs(math.sin((t-12.6)*7.))*(1-sm(t,13.7,13.95));d=.055*(1-min(1,tap(12.92)+tap(13.20)+tap(13.48)))
    p=pk(t,[(12.6,GD),(12.84,KTP,'o'),(13.56,KTP),(13.8,GD)]);p['hip']=A(p['hip'])+A([0,0,hop]);p['HL']=A(p['HL'])+A([0,0,d]);S['K']=Kf(p,t,1.18,0)
    z=max(0.,1.35*(1-((t-12.42)/.26)**2)) if t<12.68 else 0.
    S['V']=Vf(pk(t,[(12.6,V_(LEAPE,FL=(.18,-.20,.10),FR=(-.16,-.06,.04),fpL=.3,fpR=.4,HL=(.40,.0,.0),HR=(-.40,.02,.0),fR=None,fL=None,nR=None,eR=(-.8,.6,.1),twist=.1,bend=.24)),(12.68,V_(LAND,hip=(0,.02,-.30))),(12.80,LAND,'o'),(13.06,V_(LAND,hip=(0,.02,-.40))),(13.44,V_(VST,bend=.10)),(14.0,VST)]),t,-1.18,0,z,wind=(-.04,.05,.45*(1-sm(t,12.68,12.95))+.02),flo=.3*(1-sm(t,12.7,13.0)))
    def fx(GK,GV,S):skid((-3.4,-3.6),(.62+.6,.10+.6),(-.16,.24),10.4,10.9,t,'#dfe8f3',w=.026);puffd((-1.18,.05,.03),t,12.68,12,.13,.7,1.3,.2,(0,0,0),7,'ud')
    S['fx']=fx
# ================================================================ 10. nothing comes
VJP=V_(VRX,HR=(-.10,-.56,.04),hip=(.03,-.24,-.16));KPA=V_(GD,hip=(.02,.02,-.26),bend=.20,twist=-.34,hyaw=-.10,hy=.38,HL=(.10,-.38,.14),fL=(-.2,-.2,1.),nL=(-.3,-.9,.1),kL='open',HR=(-.16,-.26,-.08),eL=(.9,.2,-.7))
def s10(t,S):
    S['cam']=kc(t,[(14.0,((-.62,0,1.10),5.0,-.18,-.02,39)),(14.9,((-.10,0,1.12),4.45,-.10,-.02,38)),(16.4,((-.10,0,1.10),4.25,.0,-.03,38))]);S['ground']='KV'
    x=float(kf(t,[(14.0,-1.95),(14.84,-.82,'l'),(15.0,-.66,'o'),(15.3,-.64),(16.4,-.66)]));ph=(t-14.0)*15.5+.6
    v=VSP(ph) if t<14.72 else pk(t,[(14.72,VSP(.72*15.5+.6)),(14.85,V_(VRW,hip=(-.02,.0,-.20)),'o'),(15.0,VJP,'i'),(15.12,V_(VJP,HR=(-.16,-.50,.24),side=.06),'o'),(15.60,V_(VJP,HR=(-.18,-.48,.20),hy=-.60)),(16.4,V_(VJP,HR=(-.20,-.42,.12),bend=.20,hy=-.50,twist=.46))])
    S['V']=Vf(v,t,x,0,wind=(-.55*(1-sm(t,14.8,15.2))-.03,.05,.03),flo=.25*(1-sm(t,14.8,15.1)))
    S['K']=Kf(pk(t,[(14.0,GD),(14.80,V_(GD,hip=(0,.02,-.26),bend=.32)),(14.90,V_(KPA,HL=(.16,-.34,-.06),twist=-.10),'o'),(15.0,V_(KPA,HL=(.12,-.40,.06)),'i'),(15.12,KPA,'o'),(16.4,V_(KPA,bend=.16,hy=.34))]),t,.42,0)
    b=wb('V',S['V']);w_=b['R']['h']-nz(b['R']['h']-b['R']['el'])*.05;hit_(S['K'],'K','L',w_+A([.045,.03,-.03]),win(t,14.90,15.0,15.16,15.5))
    def fx(GK,GV,S):
        v=GV['R']['knuck'];c=GK['L']['palm']
        if 14.88<t<15.06:trail([v+A([-.66*u,.0,-.05*u]) for u in np.linspace(1,0,12)],.016,WH,.9*(1-sm(t,15.0,15.06)))
        impact(c,t,15.0,.20,(0,0,1),71,SLA);spk(c,t,15.0,14,(.1,-.4,1),.8,(1.5,4),.3,21,.008);puffd((.62,.1,.03),t,15.0,7,.09,.5,.8,.16,(.4,0,0),4,'ud')
        if 14.98<=t<15.22:lines(t,(1,0,0),c,30,a=.6*(1-(t-15.)/.22),seed=23,deep=.1)
    S['fx']=fx
# ================================================================ 11. he looks for it
def s11(t,S):
    S['cam']=kc(t,[(16.4,((-.62,-.05,1.52),2.05,.16,.02,34)),(17.1,((-.62,-.05,1.52),1.95,.15,.02,34)),(17.35,((-.62,-.06,1.47),1.92,.15,.05,34)),(18.6,((-.60,-.06,1.50),1.80,.13,.04,34))]);S['ground']='V'
    B=V_(VST,twist=.0,hyaw=0.,bend=.08,hip=(.02,-.02,-.08),HR=(-.20,-.30,-.14),hy=-.10)
    S['V']=fig(breathe(pk(t,[(16.4,V_(B,hy=-.16)),(17.02,V_(B,hy=-.14)),(17.24,V_(B,hp=.40,hy=.0,bend=.20,side=.02),'o'),(17.62,V_(B,hp=.38,hy=.02,bend=.20)),(17.80,V_(B,hp=.44,hy=-.42,hr=-.08,bend=.22,side=-.05),'o'),(18.02,V_(B,hp=.42,hy=-.40,hr=-.08,bend=.22,side=-.05)),(18.22,V_(B,hp=.0,hy=-.34,bend=.12,kR=FS),'o'),(18.6,V_(B,hp=.0,hy=-.36,bend=.14,kR=FS))]),t,.8),t,(-.62,0,0),RY_-.70,wind=(-.04-.18*pulse(t,17.22,4)-.2*pulse(t,18.2,4),.04,.02))
    def fx(GK,GV,S):
        q=np.random.RandomState(4);n=18;u=q.random((n,3));P=A([-.62,-.2,1.5])+(u*2-1)*A([.9,.5,.8]);P[:,2]-=((t-16.4)*.07)%.4;ok=clear_(P,.26);s_=q.uniform(.003,.007,n);darts(P[ok]-A([0,0,1.])*s_[ok][:,None],A([0,0,1.]),s_[ok]*2.2,s_[ok],L_('#d5e0ee'),.9,0,.5)
    S['fx']=fx
SHOTS+=[(8.0,s6),(9.5,s7),(11.0,s8),(12.6,s9),(14.0,s10),(16.4,s11)]
FK['K']+=[(8.0,'strain'),(8.50,'focus'),(8.76,'grin'),(8.98,'smirk'),(9.5,'focus'),(10.0,'strain'),(10.4,'focus'),(11.0,'strain'),(11.9,'focus'),(12.4,'smirk'),(12.6,'smirk'),(13.75,'smirk'),(14.0,'focus'),(14.98,'strain'),(15.35,'focus'),(15.75,'smirk')]
FK['V']+=[(8.0,'angry'),(9.2,'strain'),(9.5,'angry'),(10.4,'strain'),(10.7,'angry'),(12.6,'focus'),(13.3,'smirk'),(14.0,'angry'),(15.16,'smirk'),(15.95,'focus'),(16.4,'smirk'),(16.70,'focus',(0,1.)),(16.95,'shock',(0,1.)),(17.6,'dread',(0,1.)),(17.78,'dread',(.5,.9)),(18.10,'angry',(-.7,0)),(18.6,'angry')]
# ================================================================ 12. his own three blows
KJB=V_(GD,hip=(.0,-.18,-.24),bend=.24,twist=-.52,hyaw=-.40,hy=.66,HL=(.08,-.56,.10),fL=None,nL=(-.4,.1,-.9),HR=(-.17,-.20,-.04),fpR=.5,eL=(1.,.1,.1))
KRC=V_(RXH,HR=(-.08,-.58,.10));KLV=V_(LGH,HL=(.00,-.52,-.20),twist=-.66,hyaw=-.58)
VUP=V_(BLOCK,hip=(.02,.06,-.20),bend=.10,twist=-.12,FL=(.18,-.34,0),FR=(-.22,.38,0),fyL=.10,fyR=-.8,fpL=0.,fpR=.24,knL=(.32,-1,0),knR=(-.7,-.9,0),HL=(-.02,-.34,.14),HR=(.03,-.30,.08))
VOP=V_(VUP,HL=(.14,-.36,.20),HR=(-.10,-.28,.14),hp=.12,bend=.0,hip=(.02,.12,-.18));VO2=V_(VUP,HL=(.24,-.20,.16),HR=(-.24,-.14,.10),twist=.24,hp=.10,hr=.10,bend=-.02,hip=(.02,.16,-.18))
def mid4(b):return (b['L']['h']+b['R']['h']+b['L']['el']+b['R']['el'])/4
def s12(t,S):
    S['cam']=kc(t,[(18.6,((-.02,0,1.12),4.55,.12,-.05,39)),(19.85,((-.12,0,1.12),4.3,.10,-.05,39)),(20.40,((-.24,0,1.08),4.2,.08,-.05,39)),(20.75,((-.74,0,1.04),4.65,.06,-.05,39),'o'),(21.2,((-.86,0,1.04),4.7,.06,-.05,39))]);S['ground']='KV'
    vx=float(kf(t,[(18.6,-.58),(19.30,-.60),(19.44,-.70,'o'),(19.85,-.70),(20.0,-.82,'o'),(20.40,-.80),(20.95,-1.50,'o'),(21.2,-1.53)]));kx=float(kf(t,[(18.6,.64),(19.08,.62),(19.30,.40,'i'),(19.62,.38),(19.85,.28,'i'),(20.16,.16),(20.40,-.02,'i'),(20.7,-.04),(21.2,-.18)]))
    S['V']=Vf(pk(t,[(18.6,V_(VST,hy=-.24)),(19.05,VST),(19.24,VUP,'o'),(19.30,VUP),(19.38,VOP,'o'),(19.70,VUP,'s'),(19.85,VUP),(19.94,VO2,'o'),(20.30,V_(VO2,HL=(.26,-.28,.04),bend=.06)),(20.40,V_(VRB,bend=.46)),(20.52,VRB,'o'),(21.2,V_(VRB,bend=.58,hp=-.18))]),t,vx,0,wind=(-.06-.4*pulse(t,20.4,2.2),.05,.04))
    S['K']=Kf(pk(t,[(18.6,GD),(18.98,V_(GD,hip=(.05,-.06,-.30),bend=.34,hroll=.04)),(19.16,V_(GD,HL=(.16,-.30,-.02),twist=-.12)),(19.30,KJB,'i'),(19.46,V_(KJB,HL=(.12,-.40,.0))),(19.66,V_(RXW,HR=(-.32,-.04,-.08)),'o'),(19.85,KRC,'i'),(20.0,V_(KRC,HR=(-.14,-.46,.02))),(20.22,V_(LGW,hip=(.03,.04,-.42)),'o'),(20.40,KLV,'i'),(20.72,V_(KLV,HL=(.03,-.48,-.18))),(21.2,V_(GD,twist=-.36))]),t,kx,-.02,wind=(.06,.05,.03))
    for a,b_,x0,x1 in((19.02,19.30,.62,.40),(19.60,19.85,.38,.28),(19.98,20.40,.22,-.02),(20.74,21.2,-.04,-.18)):stp('K',S['K'],t,KY,[(a,GD,x0),(b_,GD,x1)],-.02)
    g=mid4(wb('V',S['V']));hit_(S['K'],'K','L',g+A([.08,-.03,.05]),win(t,19.22,19.30,19.36,19.46));hit_(S['K'],'K','R',g+A([.08,-.04,.03]),win(t,19.77,19.85,19.92,20.04));b=wb('V',S['V']);rb=b['pt'][3]+b['CM']@A([-.04,-.15,-.02]);hit_(S['K'],'K','L',rb+A([.075,-.01,0]),win(t,20.32,20.40,20.50,20.66))
    def fx(GK,GV,S):
        g=(GV['L']['h']+GV['R']['h'])/2+A([.10,-.08,-.04]);l=GK['L']['knuck'];r=GK['R']['knuck']
        for a,b,h in((19.18,19.32,l),(19.73,19.87,r),(20.28,20.42,l)):
            if a<t<b:trail([h+A([.55*u,.0,-.04*u]) for u in np.linspace(1,0,12)],.015,WH,.9)
        impact(g,t,19.30,.18,(-1,0,.2),121);spk(g,t,19.30,12,(-.5,-.4,.7),.8,(2,5),.28,31,.008);impact(g,t,19.85,.24,(-1,0,.2),122);spk(g,t,19.85,18,(-.6,-.4,.6),.8,(2,6),.30,32,.009);c=rb if t<20.45 else R12();impact(c,t,20.40,.36,(-1,0,.1),123,SLA);spk(c,t,20.40,28,(-.8,-.5,.4),.8,(2,7),.36,33);ring(c,t,20.40,.40,(-1,-.3,0),.16,.03)
        puffd((-.75,.1,.03),t,20.44,12,.12,.7,1.0,.2,(-1.3,0,0),11,'ud');puffd((-1.45,.1,.03),t,20.68,9,.11,.6,.8,.2,(-.5,0,0),12,'ud');skid((-.66,-.96),(-1.60,-1.92),(-.14,.22),20.44,20.95,t,'#dfe8f3',w=.026)
        if t>20.42:   # dust shaken off the pipe above
            for i in range(5):puffd((-1.1+.55*i,.7,3.0-1.2*(t-20.42)),t,20.44+.03*i,4,.07,.7,.3,-.4,(0,0,-.5),60+i,'ud')
        for t0,q,a in((19.30,g,.5),(19.85,g,.65),(20.40,c,.9)):
            if t0<=t<t0+.26:lines(t,(-1,0,0),q,38,a=a*(1-(t-t0)/.26),seed=int(t0*10),deep=.25)
    S['fx']=fx
_s12={}
def R12():
    if 0 not in _s12:S2=newS(20.40);s12(20.40,S2);p=dress('V',20.40,S2['V'],S2,False);b=wb('V',p);_s12[0]=b['pt'][3]+b['CM']@A([-.04,-.15,-.02])
    return _s12[0]
# ================================================================ 13. the pillar and the elbow
VPL=V_(CRASH,hip=(0,.02,-.22),hpit=-.06,bend=.16,FL=(.20,-.44,0),FR=(-.18,-.24,0),fpL=0.,fpR=0.,hp=-.12,HL=(.36,-.10,-.26),HR=(-.36,-.06,-.26),kL='claw',kR='claw',hy=-.34)
VPC=V_(LAND,hip=(0,.10,-.38),bend=.50,HL=(.24,-.34,-.12),HR=(-.30,-.20,-.10),FR=(-.16,.44,.42),fpR=.9,knR=(-.3,-1,.2),FL=(.18,-.22,0),hy=-.10,hp=-.10)
VEW=V_(VRW,twist=.70,hyaw=.45,hip=(0,-.04,-.20),HR=(.16,-.24,.04),fR=(.6,.4,.1),HL=(.22,-.20,-.12),FL=(.18,-.34,0),FR=(-.18,.30,0),fyR=-.7,fpR=.4,hy=-.6,eR=(-1.,-.4,.4))
VEH=V_(VEW,twist=-.16,hyaw=-.10,hip=(0,.0,-.36),bend=.06,side=.14,HR=(-.06,-.24,.04),fR=(.9,-.3,.1),eR=(-1.,.15,.25),HL=(.20,-.26,-.06),hy=-.75,hp=-.05)
VE2=V_(VST,hip=(.02,-.08,-.24),bend=.26,twist=-.10,HR=(-.24,-.18,-.16),hp=-.04)
KEV=V_(GD,hip=(0,.10,-.24),bend=.02,twist=.30,hyaw=.20,hy=-.26,hp=-.08,HR=(-.14,-.34,.10),HL=(.18,-.20,-.10),side=.06);KEH=V_(KEV,hy=-.62,hr=.24,hp=-.16,hip=(0,.16,-.24),bend=-.04,twist=.10)
PX=UPX_=W.UPX;PF=W.UPY-.30
_e13={}
def s13(t,S):
    S['cam']=kc(t,[(21.2,((-1.95,0,1.12),4.45,.10,-.09,39)),(21.6,((-1.98,0,1.12),4.25,.10,-.09,39)),(22.15,((-1.82,0,1.14),4.25,.08,-.09,39)),(22.44,((-1.22,0,1.14),4.35,.04,-.09,40)),(22.70,((-.56,0,1.12),4.35,.0,-.09,40)),(22.96,((-.40,0,1.12),4.25,-.02,-.09,39)),(23.8,((-.36,0,1.14),4.05,-.04,-.08,39))])
    pos=kf(t,[(21.2,(-1.80,.0,0)),(21.40,(-2.40,.10,0),'a'),(22.05,(-2.40,.10,0)),(22.24,(-2.32,.06,0)),(22.46,(-1.55,.0,.22),'l'),(22.62,(-1.15,-.02,.16),'l'),(22.70,(-.98,-.02,.12),'l'),(22.90,(-.94,-.02,0),'o'),(23.0,(-.92,-.02,0)),(23.8,(-.88,-.02,0))]);spin=float(kf(t,[(22.36,0.),(22.70,-4.62,'l'),(23.0,-2*pi-.12,'o'),(23.8,-2*pi)])) if t>22.36 else 0.
    S['ground']='K'+('V' if t<22.06 or t>=22.90 else '')
    ry=float(kf(t,[(21.2,VY),(21.40,VY-.35),(22.24,VY-.35),(22.46,VY)]))
    S['V']=fig(pk(t,[(21.2,V_(VRB,bend=.30)),(21.40,VPL,'i'),(21.95,V_(VPL,bend=.26,hp=-.10)),(22.22,VPC,'s'),(22.44,V_(VEW,FL=(.16,-.30,.16),FR=(-.16,.30,.12)),'o'),(22.60,VEW),(22.70,VEH,'i'),(23.04,VE2,'o'),(23.8,V_(VE2,bend=.32,hip=(.02,-.06,-.28)))]),t,pos,ry+spin,wind=(-.05-.3*win(t,22.3,22.45,22.7,23.0),.06,.05),flo=.35*win(t,22.36,22.46,22.72,23.0))
    kx=float(kf(t,[(21.2,-.02),(21.8,-.10),(22.5,-.12),(22.70,-.02,'i'),(22.84,.10,'o'),(23.8,.12)]))
    S['K']=fig(pk(t,[(21.2,GD),(22.42,V_(GD,twist=-.20)),(22.68,KEV,'o'),(22.76,KEH,'o'),(23.25,V_(KEV,hy=-.10,hp=-.02)),(23.8,V_(GD,twist=-.14))]),t,(kx,.02,0),KY+.36,wind=(.05+.4*pulse(t,22.7,4),.05,.03))
    if t==22.70 and 'v' not in _e13:c=wb('K',S['K'])['R']['sh'];_e13['v']=(c+A([-.10,-.08,.04])-wb('V',S['V'])['R']['el'])*A([1,1,0]);_e13['z']=c[2]
    if 22.40<t<23.0:
        if 'v' not in _e13:s13(22.70,newS(22.70))
        S['V']['xf']=(S['V']['xf'][0],S['V']['xf'][1]+_e13['v']*win(t,22.40,22.68,22.76,23.0))   # the whole turn is aimed, so the elbow arrives on his shoulder and the body never jumps
    def fx(GK,GV,S):
        c=A([PX+.18,PF-.05,1.25])
        impact(c,t,21.40,.40,(1,-.4,0),131,SLA);chunk(CH13,t-21.40);puffd((PX+.2,PF-.1,1.1),t,21.40,14,.13,.9,1.2,-.4,(.4,-.5,-.6),13,'ud');spk(c,t,21.40,18,(.7,-.7,.4),.8,(1,5),.35,41)
        if 21.4<=t<21.7:lines(t,(-1,0,0),c,40,a=.85*(1-(t-21.4)/.3),seed=33,deep=.2)
        chunk(CH13b,t-22.26);puffd((PX+.36,PF,.6),t,22.26,7,.10,.6,1.,.1,(.8,-.2,-.2),14,'ud')
        s_=GK['R']['sh']+A([-.04,-.10,.02])
        if 22.58<t<22.735:e=GV['R']['el'];trail([e+A([-.35*math.sin(u*1.4),-.30*(1-math.cos(u*1.4)),-.02]) for u in np.linspace(1,0,14)],.018,WH,.9)
        impact(s_,t,22.70,.22,(1,0,.3),132);spk(s_,t,22.70,14,(.8,-.3,.5),.7,(2,5),.3,42,.008)
        if t>=22.70:
            q=np.random.RandomState(8)
            for i in range(9):   # threads and grit torn off the sleeve
                a=t-22.70;P_=s12c()+A([q.uniform(.6,2.2),q.uniform(-1.2,-.2),q.uniform(.3,1.8)])*a-A([0,0,3.2*a*a])
                if P_[2]>.02:star(P_,q.uniform(.012,.028),lin('#94A3B8') if i%2 else WH,5,a*8+i,.5,1,0,.01,i,.3)
    S['fx']=fx
_s13={}
def s12c():
    if 0 not in _s13:S2=newS(22.70);s13(22.70,S2);p=dress('K',22.70,S2['K'],S2,False);_s13[0]=wb('K',p)['R']['sh']
    return _s13[0]
CH13=stoneburst(30,23,(PX+.24,PF-.04,1.28),(.8,-.8,.5),2.4,(.03,.13),(.06,.06,.25));CH13b=stoneburst(12,24,(PX+.32,PF,.55),(1.,-.3,.4),2.0,(.02,.07),(.03,.1,.1))
# ================================================================ 14. he loads one palm
KCH=V_(GD,hip=(.0,.05,-.40),bend=.36,twist=.34,hyaw=.16,hy=-.12,hp=-.10,HL=(.36,-.12,-.30),fL=(-.05,-1.,.25),nL=(-.2,.3,1.),kL=PALM,HR=(-.12,-.32,.0),eL=(.9,.9,-.1),FL=(.24,-.30,0),FR=(-.26,.30,0))
def s14(t,S):
    S['cam']=kc(t,[(23.8,((.24,-.10,1.00),3.35,-.42,-.17,39)),(25.2,((.34,-.10,.92),3.15,-.40,-.15,39)),(26.2,((.40,-.10,.88),3.0,-.39,-.14,39))]);S['ground']='KV'
    kR=KY+.72
    p=pk(t,[(23.8,V_(KEV,hy=-.10,HR=(-.24,-.28,-.06),HL=(.24,-.26,-.10))),(24.12,V_(GD,hip=(0,.0,-.14),bend=.06,twist=.0,HL=(.22,-.30,-.10),hy=.0,hp=.02),'o'),(24.48,V_(GD,hip=(0,.0,-.12),bend=.04,twist=.0,HL=(.22,-.30,-.12),hy=.0,hp=.04)),(24.86,V_(KCH,HL=(.22,-.30,-.10),kL=FS,twist=.0,HR=(-.12,-.34,.06),hp=-.18),'o'),(25.20,V_(KCH,HL=(.26,-.24,-.18),kL=FS,twist=.06)),(25.60,KCH,'o'),(26.2,V_(KCH,hip=(0,.05,-.42)))])
    S['K']=fig(breathe(p,t,1.3),t,(.42,.0,0),kR,wind=(.05,.04,.02))
    S['V']=fig(breathe(V_(VST,HR=(-.24,-.10,-.30),HL=(.22,-.14,-.30),bend=.20),t,1.6),t,(float(kf(t,[(23.8,-.72),(26.2,-.56)])),-1.05,0),RY_+.45,wind=(-.05,.04,.02))
    def fx(GK,GV,S):
        if 24.46<=t<25.1:   # one short breath
            a=(t-24.46)/.64;h=GK['hc'];d=nz(A([-.75,-.65,-.18]));q=np.random.RandomState(5);n=6;u=np.linspace(.2,1,n);P_=h+d*.17+A([0,0,-.05])+d*(.34*(1-(1-a)**2)*u)[:,None]+q.normal(0,.02,(n,3));lobes(P_,.055*u*(1-a)**.7+.004,np.tile(d,(n,1)),'ud',.9,3,1.8)
        puffd((.42,.0,.03),t,24.12,9,.09,.6,.9,.14,(0,0,0),15,'ud');puffd((.42,.0,.03),t,24.86,8,.08,.5,.8,.12,(0,0,0),16,'ud')
        if 25.55<t<25.85:h=GK['L']['h'];star(h+nz(C.cam['pos']-h)*.12,.13*(1-(t-25.55)/.3),WH,8,.2,.2,1,0,.05,4)
    S['fx']=fx
# ================================================================ 15. the same wind-up
YB=.45
VW2=V_(VRW,twist=-.44,hyaw=-.20,hip=(-.02,.14,-.26),bend=.16,HR=(-.38,-.02,.13),fR=(.15,-.35,.95),eR=(-1.,.55,.35),hy=.40)
def s15(t,S):
    S['cam']=kc(t,[(26.2,((-.92,.35,.92),6.9,-.13,.36,42)),(27.3,((-.42,.38,.92),5.8,-.12,.38,41)),(28.8,((-.22,.40,.96),5.25,-.10,.38,39))]);t0=27.62;v=2.05/(t0-26.2)
    x=-2.45+v*(t-26.2)*.80 if t<t0 else float(kf(t,[(t0,-2.45+2.05*.80),(27.84,-.68,'o'),(28.8,-.68)]));ph=(t-26.2)*14.2+.3
    p=run(ph,.62) if t<t0 else pk(t,[(t0,run((t0-26.2)*14.2+.3,.62)),(27.84,V_(VW2,HR=(-.40,-.02,.02),twist=-.30),'o'),(28.30,VW2),(28.8,V_(VW2,twist=-.52,HR=(-.39,.01,.15)))])
    S['ground']='K'+('V' if t>=27.84 else '');S['V']=Vf(p,t,x,YB,wind=(-.55*(1-sm(t,27.6,28.0))-.05,.04,.03),flo=.28*(1-sm(t,27.6,27.9)))
    S['K']=Kf(breathe(pk(t,[(26.2,KCH),(27.5,V_(KCH,hip=(0,.05,-.42))),(28.8,V_(KCH,hip=(0,.06,-.46),hp=-.06))]),t,.8),t,.46,YB,R=KY+.10)
    def fx(GK,GV,S):
        for i in range(8):   # grit off his heels
            tt=26.2+.221*i+.05
            if tt<t0+.05:puffd((-2.45+v*(tt-26.2)*.80-.1,YB,.03),t,tt,5,.08,.45,.8,.18,(-1.2,0,0),70+i,'ud')
        puffd((-.52,YB-.1,.03),t,27.80,11,.12,.7,1.1,.2,(.7,0,0),17,'ud')
        if t<27.7:lines(t,(1,0,0),GV['ch'],30,a=.65*(1-sm(t,27.4,27.7)),seed=35,deep=.15)
        if t>28.0:
            h=GV['R']['h'];a=(t-28.0)
            for i in range(5):u=((a*1.9+i/5)%1);d=A([math.cos(i*2.4),math.sin(i*2.4)*.4,math.sin(i*1.7)]);ribbon([h+d*(.42-.28*u),h+d*(.34-.26*u),h+d*(.26-.22*u)],.008*math.sin(pi*u)*A([.2,1,.3]),WH,.8,0)
    S['fx']=fx
# ================================================================ 16. the mirror of the first picture, and an empty floor
KD2=V_(KDK,HL=(.32,-.06,-.36),fL=(-.05,-1.,.15),nL=(-.2,.3,1.),kL=PALM,eL=(.9,.9,-.1),twist=.30,hyaw=.12,hy=-.10,HR=(-.13,-.30,.04),hp=-.22)
def s16(t,S):
    S['cam']=kc(t,[(28.8,((-.24,YB,1.06),5.1,-.02,-.03,40)),(29.66,((-.22,YB,1.06),4.95,-.02,-.03,40)),(29.86,((-.10,YB,1.06),4.75,-.02,-.03,40)),(30.42,((-.06,YB,1.05),4.5,-.02,-.02,40)),(30.74,((-.02,YB-.35,.40),3.85,-.06,.15,40)),(31.6,((.0,YB-.35,.37),3.65,-.06,.16,40))]);S['ground']='KV'
    S['V']=Vf(pk(t,[(28.8,V_(VW2,twist=-.52,HR=(-.39,.01,.15))),(29.62,V_(VW2,twist=-.60,HR=(-.41,.05,.15),hip=(-.02,.17,-.28))),(29.80,V_(VRX,hip=(.03,-.24,-.14)),'i'),(30.2,V_(VRX,twist=.82,bend=.24,hip=(.03,-.28,-.18))),(31.6,V_(VRX,twist=.86,bend=.26,hip=(.03,-.29,-.19)))]),t,float(kf(t,[(28.8,-.68),(29.62,-.68),(29.80,-.56,'i'),(31.6,-.54)])),YB,wind=(-.08-.4*pulse(t,29.8,3),.05,.03))
    stp('V',S['V'],t,VY,[(29.56,VW2,-.68),(29.80,V_(VRX,hip=(.03,-.24,-.14)),-.56)],YB)
    hit_(S['V'],'V','R',A([.36,YB-.05,1.47]),sm(t,29.74,29.80)*(1-.55*sm(t,30.0,31.)))
    S['K']=Kf(pk(t,[(28.8,V_(KCH,hip=(0,.06,-.46))),(29.60,V_(KCH,hip=(0,.05,-.44))),(29.78,KD2,'o'),(31.6,V_(KD2,hip=(0,.05,-.52)))]),t,.38,YB-.02,R=KY+.10,wind=(.06+.3*pulse(t,29.8,4),.05,.03))
    def fx(GK,GV,S):
        f=GV['R']['knuck']
        if 29.72<t<30.15:trail([f+A([-.95*u,.02,.02*math.sin(u*5)]) for u in np.linspace(1,0,14)],.020,WH,.95*(1-sm(t,29.95,30.15)));lines(t,(1,0,0),f,40,a=.9*(1-sm(t,29.9,30.15)),seed=2,deep=.2)
        if t>30.46:   # where the second hit should have come: one thin violet ring looks for it and finds nothing
            q=np.random.RandomState(3)
            for i in range(5):a=(t-30.5)*.5+i;c=A([-.02+.35*math.sin(i*2.1),YB-.42+.12*math.cos(i*3.),.02+.10*((a*.6)%1)]);darts(c[None],A([[0,0,1.]]),A([.02]),A([.006]),lin('#b9c8dd'),.9*math.sin(pi*((a*.6)%1)),0,.5)
    S['fx']=fx
# ================================================================ 17. inside his range, nothing left
def s17(t,S):
    S['cam']=kc(t,[(31.6,((-.05,YB,1.14),3.95,-.12,-.05,38)),(34.2,((-.02,YB,1.20),2.95,-.09,-.04,38))]);S['ground']='V';lift=sm(t,33.0,34.2)
    A_0=V_(VRX,twist=.18,hyaw=.22,bend=.24,hip=(.03,-.24,-.16),HR=(-.14,-.50,.06),hy=-.95,hp=.0,HL=(.26,-.02,-.20),FL=(.20,.30,0),FR=(-.18,-.38,0))
    S['V']=Vf(pk(t,[(31.6,A_0),(32.52,A_0),(32.72,V_(A_0,hp=.16,hy=-.98,bend=.24),'o'),(33.6,V_(A_0,hp=.18,hy=-.98,bend=.20)),(34.2,V_(A_0,hp=.14,hy=-.98,bend=.14,hip=(.03,-.18,-.14)))]),t,-.52,YB,wind=(-.05,.04,.02))
    hit_(S['V'],'V','R',A([.42,YB+.10,1.46]),.55)
    S['K']=Kf(breathe(pk(t,[(31.6,KD2),(33.0,V_(KD2,hip=(0,.0,-.54))),(34.2,V_(KD2,hip=(0,-.06,-.46),hyaw=-.06,twist=.12,fpR=.7,HL=(.24,-.16,-.30),hp=-.02))]),t,.5),t,.24,YB-.10,R=KY+.10,wind=(.05,.04,.02))
    S['ground']+='K'
    S['fx']=lambda GK,GV,S:None
# ================================================================ 18. silence
def s18(t,S):
    S['ground']='V';A_0=V_(VRX,twist=.50,bend=.10,hip=(.03,-.16,-.14),HR=(-.10,-.50,.06),hy=-.10,hp=-.26,HL=(.26,-.02,-.20));S['V']=fig(A_0,t,(-.52,YB,0),RY_-.80,wind=(-.03,.02,.01));b=wb('V',S['V']);H=b['HM'];hc=b['hc'];f=-H[:,1];eye=hc+f*.10+H[:,2]*.012;d=.74-.04*(t-34.2)/.4;S['cam']=(eye+nz(f+A([.10,-.12,.02]))*d,eye+H[:,0]*.018-H[:,2]*.012,26);S['shk']=0.;S['amb']=.4;S['K']=None
    S['fx']=lambda GK,GV,S:None
# ================================================================ 19. the palm
KPM=V_(GD,hip=(0,-.16,-.16),bend=-.02,twist=-.52,hyaw=-.50,side=-.10,hp=-.34,hy=.46,FL=(.20,-.40,0),FR=(-.24,.46,0),fyL=-.10,fyR=-.55,fpL=0.,fpR=.85,HL=(.04,-.30,.42),fL=(0,.25,1.),nL=(0,-1.,.6),kL=PALM,eL=(.8,-.2,-.8),HR=(-.28,-.02,-.18),fR=(.1,-.6,.3),eR=(-.9,.8,-.2))
VHT=V_(VRX,hip=(0,.06,.02),hpit=-.12,bend=-.22,twist=.10,hyaw=.10,hp=-.40,hy=-.62,HR=(-.44,-.04,-.16),HL=(.42,-.14,-.02),fL=None,fR=None,kL=RLX,kR=RLX,FL=(.16,-.10,.0),FR=(-.16,.06,.0),fyL=.1,fyR=-.1,fpL=.6,fpR=.7)
VUPF=V_(FLY,hip=(0,0,0),hyaw=0.,hpit=-.16,bend=-.20,twist=.06,hp=-.46,hy=.0,HL=(.30,-.02,-.44),HR=(-.32,-.02,-.42),fL=(.1,.0,-1.),fR=(-.1,0,-1.),nL=(-1.,0,0),nR=(1.,0,0),kL=RLX,kR=RLX,FL=(.12,-.06,-.02),FR=(-.13,.12,.06),fpL=1.0,fpR=1.1,knL=(.2,-1,0),knR=(-.2,-1,0),cen=0.)
def zv(t):return float(kf(t,[(34.6,0.),(34.68,.05),(35.44,1.66,'l'),(35.66,4.6,'l')]))
def s19(t,S):
    S['cam']=(A([.02,-4.65,.42]),A([-.04,YB,1.42]),49);S['ground']='K';S['torn']=t>=35.44
    z=zv(t)
    if t<35.66:
        S['V']=fig(pk(t,[(34.6,VHT),(34.74,V_(VHT,hpit=-.10,FL=(.14,-.12,.02),FR=(-.14,.06,.06)),'o'),(35.0,VUPF),(35.8,V_(VUPF,twist=.5,hpit=-.3))]),t,(-.52+.10*sm(t,34.6,35.3),YB,z),VY,wind=(-.04,.04,-.9*sm(t,34.66,34.9)),flo=0.)
        S['V']['front']=0.
    K=pk(t,[(34.6,KPM),(35.0,V_(KPM,HL=(.04,-.24,.46))),(35.6,V_(KPM,HL=(.04,-.24,.44),hp=-.50)),(36.3,V_(GD,hip=(0,0,-.10),bend=.04,twist=.02,HL=(.20,-.30,-.16),kL=RLX,HR=(-.22,-.18,-.24),hp=-.46,hy=.30)),(36.8,V_(GD,hip=(0,0,-.10),bend=.04,twist=.02,HL=(.22,-.28,-.22),kL=RLX,HR=(-.24,-.16,-.28),hp=-.48,hy=.30))]);S['K']=Kf(breathe(K,t,1.6*sm(t,35.6,36.2)),t,.16,YB-.10,R=KY+.10,wind=(.04+.2*pulse(t,34.6,3),.04,.5*pulse(t,34.6,3)))
    if t<34.75 and S['V'] is not None:hd=wb('V',S['V']);ch=hd['hc']+hd['HM']@A([.0,-.06,-.135]);hit_(S['K'],'K','L',ch+A([.0,-.03,-.10]),1-sm(t,34.64,34.75))
    def fx(GK,GV,S):
        c=PM()
        impact(c-nz(C.cam['pos']-c)*.42,t,34.60,.40,(0,0,1),191,GLD);spk(c-nz(C.cam['pos']-c)*.35,t,34.60,40,(-.1,-.3,1.),.9,(3,9),.5,51)
        if t<35.1:n=nz(C.cam['pos']-c);ring(c,t,34.62,.62,(0,-.35,1.),.22,.045,GLD);ring(c,t,34.66,.9,(0,-.35,1.),.26,.03,WH);sparks(c-nz(C.cam['pos']-c)*.35,t,34.60,26,(0,-.3,1.),.9,(2,7),.5,52,7.,.014,(GLD,WH,GLD))
        cracks((.22,YB-.10,0),1.15,sm(t,34.60,34.72),13,19,.026,0.,.016,'gapu');shockwave((.2,YB,.03),t,34.62,2.0,.42,.20,WH,1.,40,6);puffd((.2,YB,.03),t,34.62,16,.14,.9,1.9,.35,(0,0,0),19,'ud');chunk(CH19,t-34.62)
        if 34.60<=t<35.5:
            v=GV['ch'] if GV is not None else c;lines(t,(0,0,1),v,46,a=.9*(1-sm(t,35.2,35.5)),seed=37,deep=.3)
            if t>34.7:trail([v+A([.0,0,-1.5*u-.5]) for u in np.linspace(1,0,12)],.05,WH,.85*(1-sm(t,35.3,35.5)))
        g=A([W.USK[0],W.USK[1],W.UH-.02])
        if t>=35.44:
            impact(g+A([0,-.4,-.05]),t,35.44,.55,(0,0,1),192,L_('#e9f7ff'));chunk(CH19b,t-35.44);puffd((g[0],g[1],g[2]-.1),t,35.44,18,.16,1.1,1.4,-.7,(0,-.2,-1.2),20,'ud');spk(g,t,35.44,34,(0,-.4,-1.),.9,(2,7),.5,53)
            k=sm(t,35.44,35.55)   # daylight falls in through the hole
            C.F.put(A([(g[0]-.55,g[1]+.3,3.5),(g[0]+.55,g[1]+.3,3.5),(g[0]+1.0,g[1]+.3,.02),(g[0]-.8,g[1]+.3,.02)]),np.r_[lin('#6f86a8')*.55,.8*k],[(0,1,2),(0,2,3)],1);disc_((.1+g[0],YB,.02),.95,.50,lin('#c9d8ec'),.55*k)
    S['fx']=fx
def disc_(c,rx,ry,col,a):C.F.put(A([(c[0]+rx*math.cos(q),c[1]+ry*math.sin(q),c[2]) for q in np.linspace(0,2*pi,33)[:-1]]),np.r_[col,a],[(0,i,i+1) for i in range(1,31)],0)
_s19={}
def PM():
    if 0 not in _s19:S2=newS(34.601);s19(34.601,S2);p=dress('K',34.601,S2['K'],S2,False);_s19[0]=wb('K',p)['L']['h']+A([-.02,-.06,.07])
    return _s19[0]
CH19=stoneburst(30,29,(.22,YB-.1,.03),(0,-.2,1.),2.4,(.02,.10),(.4,.3,.03));CH19b=stoneburst(34,31,(W.USK[0],W.USK[1],W.UH-.1),(0,-.3,-1.),2.2,(.03,.12),(.5,.4,.03))
# ================================================================ 20. back into the sun, already asleep
SK=A([W.SKY0[0],W.SKY0[1],0.])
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
VLP=V_(FLY,hip=(0,0,0),hyaw=0.,hpit=.0,bend=-.16,twist=.10,hp=-.40,hy=.20,HL=(.44,-.10,.16),HR=(-.46,-.02,.10),fL=None,fR=None,nL=(-.4,-.6,-.6),nR=(.4,-.6,-.6),kL=RLX,kR=RLX,eL=(.7,.9,-.2),eR=(-.7,.9,-.2),FL=(.15,-.16,.06),FR=(-.15,.18,.12),fpL=.9,fpR=1.,knL=(.3,-1,0),knR=(-.3,-1,0),cen=.95)
def v20(t):
    a=t-36.62;return A([SK[0]-.10-.26*a,SK[1]-1.0*a,-.9+5.6*a-1.78*a*a])
def s20(t,S):
    S['cam']=kc(t,[(36.8,((.0,1.6,1.70),5.2,.05,-.12,54)),(37.6,((-.12,1.4,2.10),5.5,.05,-.20,54),'o'),(38.4,((-.20,1.2,2.10),5.4,.04,-.20,54)),(39.2,((-.28,.9,1.65),5.0,.03,-.13,54))]);S['torn']=True;S['ink']=1.;S['inklag']=0.;S['sunk']=.20
    a=t-36.8;S['V']=fig(pk(t,[(36.8,V_(VUPF,cen=.95)),(37.3,VLP),(39.2,V_(VLP,HL=(.40,-.20,.24),HR=(-.42,-.16,.22),FL=(.15,-.30,.10)))]),t,v20(t),RZ(.35)@RY(-.5*sm(t,36.8,37.6)-1.0*sm(t,37.4,39.1))@RX(.75*sm(t,36.9,38.8)),c=(0,0,.95),wind=(.05,.05,-.7+1.3*sm(t,37.7,38.4)),flo=0.)
    S['gust']=1.2*pulse(t,36.8,1.5)
    def fx(GK,GV,S):
        chunk(CH20,t-36.74);chunk(CH20b,t-36.74);puffd((SK[0],SK[1]-.2,.35),t,36.76,18,.20,1.2,1.8,1.4,(0,0,1.),21,'rd');spk(SK+A([0,-.2,.3]),t,36.78,40,(0,-.1,1.),.7,(4,11),.55,61)
        if t<37.35:lines(t,(0,0,1),GV['ch'],46,a=.85*(1-sm(t,37.0,37.35)),seed=41,deep=.3)
        cracks((.62,.10,0),.55,1.,9,5,.018);cracks((-.30,-.02,0),.95,1.,12,8,.024)
        if t>=37.60:
            o,M=lan(t);lanternmesh(o,M)
            if t<37.72:star(o0()+nz(C.cam['pos']-o0())*.1,.20*(1-(t-37.6)/.12),WH,8,.2,.2,1,0,.03,5)
            for t1,x in((LT1,LPOS1),(LT2,LPOS2)):spk(x,t,t1,10,(0,-.2,1.),.8,(1,3),.3,62,.007)
    S['fx']=fx
_ln={}
def o0():
    if 0 not in _ln:S2=newS(37.60);s20(37.60,S2);p=dress('V',37.60,S2['V'],S2,False);_ln[0]=wb('V',p)['hip']+A([.12,-.18,-.05])
    return _ln[0]
LT1,LT2=38.42,38.66;LPOS1,LPOS2=A([.16,-.15,.06]),A([.04,-.62,.05]);LREST=RZ(.35)@RY(1.50)
def lan(t):   # falls, bounces once, lies there cracked
    if t<LT1:u=(t-37.6)/(LT1-37.6);p0=o0();T_=LT1-37.6;g=9.8;vz=(LPOS1[2]-p0[2]+.5*g*T_*T_)/T_;a=t-37.6;o=lp(p0,LPOS1,u);o[2]=p0[2]+vz*a-.5*g*a*a;return o,RZ(a*5)@RX(a*7.5)@RY(a*2)
    if t<LT2:u=(t-LT1)/(LT2-LT1);o=lp(LPOS1,LPOS2,u);o[2]+=4*.10*u*(1-u);M=RZ(.35+1.6*(1-u))@RY(1.50+2.2*(1-u));return o,M
    return LPOS2,LREST
CH20=stoneburst(40,37,(SK[0],SK[1],.2),(0,-.15,1.),5.2,(.03,.15),(.4,.4,.05));CH20b=stoneburst(16,38,(SK[0],SK[1],.3),(0,-.2,1.),6.0,(.05,.16),(.4,.4,.05),'rust')
# ================================================================ 21. the first picture again: he is the one standing
VLY=V_(VLP,hip=(0,0,0),hpit=0.,bend=-.05,twist=.08,hp=-.05,hy=-1.05,HL=(.46,-.02,.02),HR=(-.42,-.02,-.26),FL=(.20,-.10,.10),FR=(-.14,.02,.0),fpL=.5,fpR=.7,fyL=.5,fyR=-.5,cen=0.)
LYD=pi/2+.62   # direction of his head on the floor
def s21(t,S):
    S['cam']=((.02,-5.05,.74),(.05,0,1.05),40);S['ground']='';S['ink']=1.;S['torn']=True;S['inklag']=0.
    k=ei(t,39.2,39.40,1.5);z=1.9*(1-k)+.16;b=.10*math.sin(pi*cl((t-39.40)/.20)) if t<39.60 else 0.;a=t-39.40
    M=RZ(1.08)@A([[0,0,-1.],[1.,0,0],[0,-1.,0]])   # on his back: head to frame left, face to the sky
    S['V']=fig(pk(t,[(39.2,V_(VLP,bend=-.10)),(39.40,V_(VLY,HL=(.46,-.16,.10),HR=(-.42,-.18,-.10),FL=(.20,-.24,.12))),(39.56,V_(VLY,HL=(.44,-.10,.06),HR=(-.42,-.08,-.20)),'o'),(39.74,VLY,'a'),(42.,VLY)]),t,(-.20,.18,z+b),M@RX(-.35*(1-k)),c=(0,0,.95),wind=(.05,.04,.5*(1-k)),flo=0.,grav=(0,0,-1.))
    if t>=39.84:
        kp=kf(t,[(39.84,(.15,2.34,-1.95)),(40.04,(.18,2.15,.05),'l'),(40.24,(.32,1.55,.98),'o'),(40.58,(.74,-.05,0.),'a'),(42.,(.74,-.05,0))]);sh=.030*math.sin((t-41.0)*2*pi*7.5)*win(t,40.98,41.04,41.24,41.36);G2=V_(GD,hy=.06,hp=-.14)
        S['K']=Kf(pk(t,[(39.84,V_(KTM,HL=(.26,-.20,-.40),HR=(-.26,-.20,-.40))),(40.24,V_(KTM,bend=.50)),(40.54,V_(LAND,FL=(.20,-.36,.05),FR=(-.24,.34,.05),hip=(0,.0,-.24),bend=.34),'o'),(40.66,V_(DUCK,hy=.10,hp=-.30),'o'),(40.94,G2),(41.06,V_(G2,HL=(.22,-.34,-.16),kL=RLX)),(41.24,V_(G2,HL=(.22,-.34,-.16),kL=RLX)),(41.44,V_(G2,hip=(0,.02,-.26))),(42.,V_(KDK,hip=(0,.05,-.34),bend=.46))]),t,*kp,wind=(.05+.5*sm(t,41.45,41.75),.05,.35*(1-sm(t,40.5,40.7))),flo=.2*(t<40.58));S['K']['HL']=A(S['K']['HL'])+A([sh,0,sh*.6])
        if t>=40.56:S['ground']='K'
    S['gust']=1.4*sm(t,41.45,41.7)
    def fx(GK,GV,S):
        lanternmesh(LPOS2,LREST);cracks((.62,.10,0),.55,1.,9,5,.018);cracks((-.30,-.02,0),.95,1.,12,8,.024);cracks((-.55,.15,0),.9,sm(t,39.40,39.5),12,14,.022)
        impact((-.42,-.15,.18),t,39.40,.42,(0,0,1),211);puffd((-.45,.05,.03),t,39.40,20,.17,1.1,2.0,.5,(0,0,0),22,'rd');chunk(CH21,t-39.40);shockwave((-.4,.1,.03),t,39.40,1.8,.4,.18,WH,1.,36,7)
        for i in range(3):   # the hole still smokes
            u=((t*.5+i/3)%1);lobes(A([SK+A([.1*math.sin(i*3+t),-.2,.35+1.0*u])]),A([.16*math.sin(pi*u)]),A([[.2,0,1.]]),'rd',.75,i,1.4)
        puffd((.74,-.05,.03),t,40.60,12,.12,.7,1.3,.22,(0,0,0),23,'rd')
        if t>41.42:   # the gust runs left to right, straight into the first punch
            k=t-41.42
            for i in range(26):
                q=np.random.RandomState(300+i);x=-2.4+(k-q.uniform(0,.30))*q.uniform(7.,12.)
                if x>-2.3 and x<2.6:h=q.uniform(.05,1.7);y=q.uniform(-1.6,-.6);L=q.uniform(.4,1.1);ribbon([A([x-L*u,y,h+.05*math.sin(u*4+i)]) for u in np.linspace(1,0,10)],q.uniform(.006,.016)*np.sin(np.linspace(0,pi*.95,10)),WH,.95,0)
            for i in range(9):q=np.random.RandomState(400+i);puffd((-1.6+.30*i,q.uniform(-1.2,-.5),.03),t,41.46+.035*i,6,.13,.6,.7,.25,(4.5,0,.1),80+i,'rd')
            u=(t-41.64)/.36
            if u>0:   # the torn tail of his coat whips past, left to right
                n=26;X=np.linspace(0,1,n);c0=-1.7+4.3*u;P_=A([[c0-1.25*x_,-1.9,.50+.22*u+.16*math.sin(x_*5.5-u*9)*(.3+x_)] for x_ in X]);T_=np.gradient(P_,axis=0);N_=np.stack([-T_[:,2],T_[:,0]*0,T_[:,0]],1);N_/=np.linalg.norm(N_,axis=1)[:,None]+1e-9;w=.060*np.minimum(1,X/.35)**.9*(1-X)**.6*(1+.45*(np.floor(X*11)%2)*X)
                for k,e,col in((1,.012,lin('#8794a8')),(2,0.,lin('#18181B'))):V=np.concatenate([P_+N_*(w+e)[:,None],P_-N_*(w+e)[:,None]])+A([0,-.004*k,0]);C.F.put(V,np.r_[col,1.],[(i,i+1,n+1+i) for i in range(n-1)]+[(i,n+1+i,n+i) for i in range(n-1)],0)
    S['fx']=fx
CH21=stoneburst(24,41,(-.45,.05,.03),(0,-.1,1.),2.4,(.02,.09),(.6,.3,.03))
SHOTS+=[(18.6,s12),(21.2,s13),(23.8,s14),(26.2,s15),(28.8,s16),(31.6,s17),(34.2,s18),(34.6,s19),(36.8,s20),(39.2,s21)]
FK['K']+=[(18.6,'smirk'),(18.95,'grin'),(19.22,'angry'),(19.80,'angry'),(20.34,'yell'),(20.62,'focus'),(21.2,'focus'),(22.60,'shock'),(22.72,'strain'),(23.2,'focus'),(23.8,'strain'),(24.16,'focus'),(24.46,'talk'),(24.80,'focus',(-.4,0)),(25.0,'angry',(-.4,0)),(26.2,'focus'),(28.8,'focus'),(29.8,'focus'),(30.2,'smirk'),(31.6,'focus'),(33.0,'angry'),(34.6,'yell'),(35.3,'focus',(0,-.5)),(36.1,'smirk',(0,-.5)),(39.2,'focus'),(40.75,'focus'),(41.02,'smirk'),(41.8,'focus')]
FK['V']+=[(18.6,'angry'),(19.30,'strain'),(19.85,'shock'),(20.40,'shock'),(20.60,'strain'),(21.2,'strain'),(21.40,'yell'),(22.10,'angry'),(22.66,'yell'),(22.95,'angry'),(23.8,'angry'),(26.2,'yell'),(27.7,'angry'),(28.8,'angry'),(29.76,'yell'),(30.1,'smirk'),(30.45,'focus',(0,.6)),(31.6,'angry'),(32.10,'focus',(.2,.4)),(32.30,'shock',(.2,.7)),(32.6,'dread',(.2,.9)),(34.2,'dread'),(34.6,'shock'),(36.8,'out'),(39.2,'out')]
