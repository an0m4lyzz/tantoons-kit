# EXAMPLE: "the trap that bursts" (SHOT_IDEAS.md, number 7), 5.6 s with Cole and Zara from The Wet Fuse. make.py puts this at the end of show.py.
#   1  0.00-1.20  BURST  she blows the deck over him                      low, wide enough for both
#   2  1.20-3.05  HOLD   the pile, and she turns away. One plank slips     camera on the floor: the pile is a mountain
#   3  3.05-3.45  HOLD   his eyes in the gap. Total silence                as close as it gets
#   4  3.45-4.05  BURST  he comes out through the pile, fist first         camera thrown back and up, she leaves to the right
#   5  4.05-5.60  LAND   she comes in from the left and slides, he drops in   same direction as she left
import sys as _s; _s.path.append(MS)
from feel import spring,late,coil,heavy,LIGHT,BODY,HEAVY
CUTS=EP['cuts'];WET=(90.,91.);SHK=[(0.,.24),(.30,.36),(.95,.12),(2.42,.012),(3.45,.60),(4.30,.34),(4.92,.16)];HITS=[]
CLK=[(0,1.),(99,1.)];clock=lambda t:t;rate=lambda t:1.
WORDS=[];VIS=dict(C=[],Z=[]);STR=dict(C=[],Z=[]);BLK=dict(C=[5.12],Z=[1.62])
FIGS=dict(C=lambda t:COLE[0 if t<.30 else 2],Z=lambda t:ZARA[0,int(t>=3.45)])
PC_=A([-.55,.05,0.])   # where the pile stands
def _pp(q,n):
    r=.74*q.uniform(0,1,n)**.55;g=q.uniform(0,2*pi,n);z=.06+(1-r/.80)*1.02*q.uniform(.55,1.,n);return PC_+np.stack([r*np.cos(g),r*np.sin(g)*.85,z],1)
def _pv(q,n,p):
    d=p-PC_-A([0,0,-.15]);d[:,1]=np.abs(d[:,1])*.9+.10;d[:,0]+=.35*np.where(d[:,0]<.05,-1,1);d/=np.linalg.norm(d,axis=1)[:,None];return d*q.uniform(3.2,7.8,n)[:,None]*A([1.05,.75,1.])+A([.6,0,1.6])
PILE=[Chunks(78,301,_pp,_pv,(.36,.74),'wood1',9.8,.0,.9,(.30,1.75,.15),(1,5)),Chunks(52,302,_pp,_pv,(.30,.66),'wood2',9.8,.0,.9,(.30,1.75,.15),(1,5))]
BODY_=[]   # joints of whoever must stay visible
def fly(c,t):   # like chunk(), and no plank passes between the lens and a fighter
    m=c.mesh(t);X=np.asarray(m.P).reshape(-1,8,3);k=X.mean(1);e=C.cam['pos'];d=k-e;L=np.linalg.norm(X-k[:,None],axis=2).max(1);n=np.linalg.norm(d,axis=1);bad=(n<1.4+L*3)|~clear_(k,.26)
    for q in BODY_:v=q-e;lv=np.linalg.norm(v);u=v/lv;along=d@u;off=np.linalg.norm(d-along[:,None]*u,axis=1);bad|=(along<lv+.05)&(off*lv/np.maximum(along,.3)<.10+L*.75*lv/np.maximum(along,.3))
    X=X.copy();X[bad]=k[bad][:,None];m.P=X.reshape(-1,3).astype(np.asarray(m.P).dtype);C.fr.add(m)
def pile(t):   # planks rain down on him, lie, tremble, then fly
    for j,c in enumerate(PILE):
        if t>=3.45:fly(c,t-3.45);continue
        q=np.random.RandomState(40+j);n=c.n;t0=.30+.10*q.random(n)**2;tl=.84+.24*(c.p[:,2]/1.1)*q.uniform(.7,1.,n);T_=tl-t0;on=t>=t0;u=np.clip((t-t0)/T_,0,1)[:,None]
        p0=np.stack([q.uniform(-.40,.42,n),q.uniform(-.55,.65,n),np.full(n,.02)],1);h=4.9*T_*T_*1.9;an=c.a0-np.maximum(0,tl-t)*c.w*2.2;P_=p0+(c.p-p0)*u;P_[:,2]+=(4*h*.5)*(u*(1-u))[:,0];dt=np.maximum(0,tl-t)
        after=np.maximum(0,t-tl);P_[:,2]+=.05*np.exp(-after*16)*np.abs(np.sin(after*34))*(dt==0)
        k=pulse(t,2.42,9.)+.8*pulse(t,2.78,9.);P_+=q.normal(0,1,(n,3))*.010*k*math.sin(t*90)*(c.p[:,2]>.35)[:,None]
        if j==0:   # the plank that gives him away: slides down the right side and rocks on the deck
            i=int(np.argmax(c.p[:,2]+.6*c.p[:,0]-.9*c.p[:,1]));u=ei(t,2.42,2.78,1.9);P_[i]=P_[i]*(1-u)+A([.36,-.52,.075])*u+A([0,0,.10*math.sin(pi*u)]);an[i]+=1.5*u
        R=rotv(c.ax,an);V=np.einsum('nij,nkj->nki',R,c.B)+P_[:,None];V=V[on]
        if len(V):m=Mesh(V.reshape(-1,3),c.T[:len(V)*len(RT)],c.m,c.ink,True);C.fr.add(m)
# ================================================================ 1
def e1(t,S):
    S['cam']=kc(t,[(0,((.0,0,1.12),5.3,.0,-.12,42)),(.30,((.0,0,1.12),5.15,.02,-.12,42)),(.42,((-.06,0,1.10),4.95,.05,-.12,42),'o'),(1.2,((-.12,0,1.02),4.7,.09,-.11,42))]);S['ground']='CZ';S['roll']=float(kf(t,[(0,0.),(.30,-1.),(.42,-5.,'o'),(1.2,-3.5)]))
    x=float(kf(t,[(0,-.42),(.28,-.50,'o'),(.48,-.62,'o'),(1.2,-.62)]));S['ground']='CZ' if t<.80 else 'Z'
    S['C']=Cf(pk(t,[(0,CBL),(.22,CBR,'o'),(.30,CBR),(.42,V_(CBL,bend=.24,hip=(0,.16,-.40),hp=-.22),'i'),(.62,V_(CBR,hip=(0,.10,-.44),bend=.40,hp=-.20,HL=(.04,-.32,.18),HR=(-.04,-.28,.16)),'s'),(.95,V_(CBR,hip=(0,.04,-.58),bend=.80,hp=-.62,HL=(.05,-.26,.16),HR=(-.05,-.24,.14)))]),t,x,.05,-.52*sm(t,.80,1.04),wind=(-.42*math.exp(-t*2.6)-.5*pulse(t,.30,3.2)-.05,.05,.05))
    S['Z']=Zf(breathe(pk(t,[(0,ZSN),(.05,V_(ZSN,HR=(-.05,-.44,.02)),'o'),(.20,ZSW,'s'),(.30,ZSN,'i'),(.72,V_(ZSN,HR=(-.05,-.43,.02),bend=.06)),(1.2,V_(ZG,twist=.24,hyaw=.16,hy=-.30,hp=.04))]),t,.7),t,.72,.05,wind=(.20+.30*pulse(t,.30,3),.06,.06))
    def fx(GC,GZ,S):
        pile(t);h=GZ['R']['spark'];blast(h+A([-.35-.5*eo(t,0,.45),-.05,0]),t,-.05,(-.80,-.58,.10),1.10,.36,(-1.4,0,0),1,1.1);blast(h+A([-.10,-.05,-.1]),t,.30,(-.80,-.58,.10),1.35,.44,(-2.4,0,-.9),5,1.2)
        embers_(h,t,-.05,34,(-1,-.1,.2),1.,3);embers_(h,t,.30,46,(-1,-.1,.1),1.1,4)
        for c in B0:chunk(c,t+.08)
        for c in B1:chunk(c,t-.31)
        puffd((x+.10,.1,.04),t,.31,18,.18,.9,1.9,.60,(-.8,0,.3),2,'wd');puffd((x,-.1,.04),t,.86,16,.17,.9,1.5,.30,(0,0,0),7,'wd');puffd((x,-.1,.04),t,1.04,14,.15,.9,1.4,.25,(0,0,0),9,'wd')
        if t<.20 or .30<=t<.58:lines(t,(-1,0,0),(0,0,1),40,a=.8*(1-(t if t<.25 else t-.30)/.28),seed=2,deep=.15)
    S['fx']=fx
# ================================================================ 2
ZSM=V_(ZG,hip=(.07,.0,-.10),hyaw=-.12,hroll=.13,side=-.12,bend=.0,twist=-.16,hy=.10,hp=.08,hr=.07,FL=(.13,-.06,0),FR=(-.24,-.30,0),fyL=.25,fyR=-.35,fpR=.0,knL=(.15,-1,0),knR=(-.45,-1,0),HL=(.30,-.04,-.40),HR=(-.20,-.26,-.14),fR=(.25,-.55,.6),kR=RLX,eR=(-.9,.5,-.5))
def e2(t,S):
    S['cam']=kc(t,[(1.2,((.22,0,1.04),3.95,-.20,-.225,41)),(2.42,((.24,0,1.06),3.70,-.15,-.225,41)),(3.05,((.24,0,1.08),3.45,-.12,-.225,41))]);S['roll']=float(kf(t,[(1.2,3.),(3.05,1.5)]));S['ground']='Z';S['light']=dict(sh=3.4)
    look=late(lambda u:spring(u-2.46,f=1.9,d=.72),t,12);ch=late(lambda u:spring(u-2.46,**HEAVY),t,17)   # the eyes go first (FK at 2.46), the head 12 frames later, then the chest
    p=pk(t,[(1.2,V_(ZSM,HR=(-.24,-.34,.02),fR=(.1,-.5,.9),kR=SNP)),(1.50,V_(ZSM,HR=(-.27,-.26,-.04),kR=RLX,hr=.10),'s'),(1.95,V_(ZSM,HR=(-.32,-.12,-.24),fR=(.1,-.6,-.5),hy=.16,hr=.02),'s'),(2.40,V_(ZSM,HR=(-.32,-.10,-.28),fR=(.1,-.6,-.6),hr=.06,hy=.10)),(3.05,V_(ZSM,HR=(-.32,-.10,-.28),fR=(.1,-.6,-.6),hr=.0,hy=.10))])
    p['hy']=p['hy']-1.02*look;p['hp']=p['hp']-.22*look;p['twist']=p['twist']-.42*ch;p['hyaw']=p['hyaw']-.14*ch;p['HR']=p['HR']+A([.02,-.18,.20])*ch;p['HL']=p['HL']+A([.04,-.10,.10])*ch;p['hip']=p['hip']+A([.0,.03,-.05])*ch
    S['Z']=Zf(breathe(p,t,1.4),t,.62,.15,R=LY_+1.78,wind=(.10,.06,.03))
    def fx(GC,GZ,S):
        pile(t);q=PC_+A([.1,-.35,.5]);puffd(q,t,2.43,7,.07,.7,.7,.12,(.2,0,0),3,'wd');puffd((.36,-.52,.04),t,2.78,8,.07,.6,.9,.15,(0,0,0),4,'wd')
        for k in range(3):steamy(PC_+A([-.25+.24*k,-.2,.75-.1*abs(k-1)]),t,1.2+.45*k,5,1.5,1.2,'wd')
    S['fx']=fx
# ================================================================ 3
def e3(t,S):
    u=(t-3.05)/.4;p=fig(V_(CBR,hip=(0,0,-.50),bend=.55,hp=-.20,hy=.0,twist=0.,hyaw=0.,HL=(.24,-.10,-.40),HR=(-.24,-.10,-.40)),3.05,PC_,RZ(RY_-.62),(0,0,0));S['C']=p;b=wb('C',p);ey=b['hc']+b['HM']@A([0,-.09,.0]);F_=-b['HM'][:,1]
    S['cam']=(ey+nz(F_+A([.10,-.05,.02]))*(1.60-.16*u),ey+A([0,0,-.012]),13.5);S['roll']=-7.;S['light']=dict(sh=.7,key=.72,shade='#6f7690');S['amb']=0;S['shk']=0.;S['deck']=True
    def fx(GC,GZ,S):
        R=C.cam['R'];o=ey+R[:,2]*.42;b_=Build()   # planks between him and the lens, one gap left open for the eyes
        op=.004+.010*u
        for x,y,w,a,z,m in((.02,.103+op,.052,.10,.00,'wood1'),(-.02,.185+op,.050,-.16,.05,'wood2'),(.0,.255,.050,.05,.02,'wood1'),(.0,-.098-op,.050,-.13,.0,'wood2'),(.03,-.180-op,.052,.08,.05,'wood1'),(.0,-.255,.050,-.04,.02,'wood2'),(-.150,.02,.040,1.38,.08,'wood1'),(.158,-.02,.042,1.80,.08,'wood2')):
            c_,s_=math.cos(a),math.sin(a);X=R[:,0]*c_+R[:,1]*s_;Y=-R[:,0]*s_+R[:,1]*c_;c=o+R[:,0]*x+R[:,1]*y+R[:,2]*z
            V=[c+X*sx*.42+Y*sy*w*(1+.05*sx)+R[:,2]*sz*.014 for sz in(-1,1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];b_.add(V,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,.6)
        C.fr.add(b_.mesh())
    S['fx']=fx
# ================================================================ 4
def e4(t,S):
    a=t-3.45;S['cam']=kc(t,[(3.45,((-.10,0,1.62),4.3,-.06,-.20,42)),(3.62,((.02,0,1.80),4.9,-.04,-.20,45),'o'),(4.05,((.10,0,1.92),4.55,.06,-.19,45))]);S['roll']=float(kf(t,[(3.45,-9.),(3.62,-5.,'o'),(4.05,1.)]));S['light']=dict(sh=4.5)
    z0=3.5*a-4.9*a*a;cp_=mir(pk(t,[(3.45,CUP),(3.66,V_(CUP,HR=(-.06,-.16,.53),bend=-.20,hp=-.46,FL=(.17,-.02,.24),FR=(-.15,.36,.04))),(3.86,V_(CUP,twist=.36,hyaw=.20,HR=(-.12,-.18,.48),HL=(.38,.0,-.16),FL=(.18,-.22,.32),FR=(-.18,.22,.20),hp=-.48)),(4.05,V_(CUP,twist=.18,hyaw=.10,HR=(-.24,-.26,.30),HL=(.42,-.10,-.02),FL=(.19,-.32,.36),FR=(-.19,.06,.28),bend=.06,hp=-.52))]));yw_=RY_-.45
    S['C']=fig(cp_,t,PC_+A([.12+.18*min(a,.673),-.05,z0]),RZ(yw_),wind=(-.05,.03,-.55*pulse(t,3.45,3.)));
    q=fig(V_(LMP,bend=-.10,hp=-.50),t,(0,0,0),RZ(LY_+.42)@RX(.42));bz=wb('Z',q);ch_=bz['hc']+bz['HM']@A([0,-.085,-.125]);pc=fig(mir(CUP),3.45,PC_+A([.12,-.05,0]),RZ(RY_-.45),(0,0,0));bc=wb('C',pc);G_=rig.body(cast.CO,dict(pc));fi=bc['L']['h']+pc['xf'][0]@nz(G_['L']['f'])*.135
    b=max(0.,a-.045);zp_=mixp(V_(LMP,bend=-.10,hp=-.50),LMP,eo(t,3.45,3.60));dz=9.0*b-4.9*b*b*.75;dx=1.0*b+1.7*b*b
    if dz<8 and dx<3.2:
        R=RZ(LY_+.42)@RX(.42+2.6*b);S['Z']=fig(zp_,t,(0,0,0),R,wind=(-.10,.02,-.75),grav=(0,0,-1.),flo=.35);R0=RZ(LY_+.42)@RX(.42);cc=A([0,0,1.05]);S['Z']['xf']=(R,fi+A([.05+dx,.05,.02+dz])-R0@(R0.T@ch_)+R0@cc-R@cc)
    def fx(GC,GZ,S):
        BODY_[:]=[GC['hc'],GC['hip'],(GC['hc']+GC['hip'])/2]+[GC[L][k] for L in'LR' for k in('kn','h','el','an')]+([GZ['hc'],GZ['hip']] if GZ is not None and a<.35 else []);pile(t);c=GC['L']['h']+nz(GC['L']['f'])*.10 if a<.09 else fi
        impact(c,t,3.45,1.15,(0,0,1),4);ring(c,t,3.50,1.5,(.15,-.55,.9),.30,.08);ring(PC_+A([0,0,.1]),t,3.50,2.4,(0,-.30,1.),.34,.06)
        puffd(PC_+A([0,0,.05]),t,3.46,26,.24,1.2,3.0,.65,(0,0,.4),5,'wd');0
        if a<.5:lines(t,(.25,0,1),c,56,a=.95*(1-a/.5),seed=8,deep=.35)
        cu=GC['L']['cuff'];sw=.16*math.sin(t*9);chain([cu,cu+A([.05+sw*.4,.02,-.22]),cu+A([.10+sw,.05,-.44+.4*pulse(t,3.45,4)]),cu+A([.16+sw*1.5,.07,-.62+.8*pulse(t,3.45,3)])] if cu[2]>.75 else [cu,cu+A([.08,-.04,-cu[2]*.6]),A([cu[0]+.18,cu[1]-.12,.03]),A([cu[0]+.42,cu[1]-.10,.03])])
    S['fx']=fx
# ================================================================ 5
def e5(t,S):
    a=t-4.75;S['cam']=kc(t,[(4.75,((-.25,0,1.02),5.2,.08,-.10,43)),(5.0,((-.05,0,.90),5.1,.06,-.10,43)),(5.55,((.06,0,.80),4.7,.03,-.09,42)),(6.3,((.08,0,.84),4.15,-.02,-.08,42))]);S['roll']=float(kf(t,[(4.75,6.),(5.0,4.),(6.2,-1.5)]))
    zx=float(kf(t,[(4.75,-2.1),(5.0,-.55,'l'),(5.75,.40,'o'),(6.2,.42)]));zz=float(kf(t,[(4.75,2.1),(5.0,.14,'a'),(5.10,.26,'o'),(5.22,.14,'a'),(6.2,.14)]));un=nz(A([.60,-.74,.06]));rl=float(kf(t,[(4.75,-1.1),(5.0,-.1),(5.12,.0),(6.2,0.)]))
    lp=pk(t,[(4.75,LMP),(5.0,V_(ZFL,FL=(.2,-.5,.2),FR=(-.2,-.44,.30),HL=(.40,-.10,.24),HR=(-.42,-.06,.3))),(5.62,ZFL,'o'),(6.2,V_(ZFL,hy=.56))]);lp=dict(lp);lp['bend']+=.012*math.sin(t*4.)
    S['Z']=fig(lp,t,(zx,.16,zz),basis(un,A([-.10,-.34,1.]))@RX(rl),wind=(-.35*pulse(t,5.0,2.),.0,-.02),c=(0,.02,1.12),grav=(0,0,-1.));S['Z']['grav']=S['Z']['xf'][0].T@A([.25,-.1,-1.])
    cz=kf(t,[(5.25,(-2.0,.3,2.2)),(5.62,(-.60,.0,.0),'a'),(6.2,(-.58,0,0))])
    if t>=5.27:S['C']=Cf(breathe(pk(t,[(5.25,CVT),(5.52,V_(CVT,FL=(.2,-.34,.10),FR=(-.2,.20,.14),bend=.2)),(5.64,V_(LAND,hy=-.1,hp=-.5),'i'),(5.95,V_(CEN,hp=-.16),'o'),(6.2,V_(CEN,hp=-.12,hy=.02,bend=.28))]),t,1.2),t,*cz,wind=(-.05,.05,.03-.3*(t<5.6)))
    S['ground']='C' if t>5.62 else ''
    def fx(GC,GZ,S):
        k=A([zx,0,.05]);impact(A([-.50,-.10,.15]),t,5.0,.70,(1,0,.4),5);ring(A([-.5,0,.06]),t,5.02,1.6,(0,-.3,1.),.30,.05)
        puffd(A([-.45,0,.05]),t,5.0,18,.18,1.,2.2,.5,(1.2,0,.1),4,'wd')
        for i in range(6):
            t0=5.06+i*.10;x0=float(kf(t0,[(4.75,-2.1),(5.0,-.55,'l'),(5.75,.40,'o')]));puffd(A([x0,-.1,.03]),t,t0,5,.11*(1-i*.11),.6,.9,.3,(.7,0,0),20+i,'wd')
        chunk(CRA,t-5.0);chunk(CRB,t-5.0)
        u=eo(t,5.0,5.75,3.)
        if u>0:   # the splintered groove she leaves
            xa,xb=-.62,-.62+.95*u;n=18;X=np.linspace(xa,xb,n);w=.20*np.sin(np.linspace(.15,pi*.92,n))**.5*(1+.22*np.sin(X*23));V=np.concatenate([np.c_[X,-.02-w,np.full(n,.006)],np.c_[X,-.02+w,np.full(n,.006)]]);C.F.put(V,np.r_[lin('#8d6442'),.85],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
        if GC is not None:
            cu=GC['L']['cuff'];puffd(A([cz[0],0,.03]),t,5.62,14,.12,.7,1.6,.24,(0,0,0),6,'wd')
            if t<5.64:chain([cu,cu+A([-.10,.05,.30]),cu+A([-.25,.05,.62])])
            else:g=ei(t,5.66,5.92,2.);z=lambda h:h*(1-g)+.02;chain([cu,A([cu[0]+.03,cu[1]-.02,cu[2]*.5+.05]),A([cu[0]+.06,cu[1]-.05,z(cu[2]*.42)]),A([cu[0]+.22,cu[1]-.16,z(cu[2]*.25)]),A([cu[0]+.08,cu[1]-.30,z(cu[2]*.2)]),A([cu[0]-.16,cu[1]-.26,z(cu[2]*.3)])])
        if t<5.02 or 5.0<=t<5.4:lines(t,(1,-0.,-.35 if t<5. else 0),(0,0,1),44,a=.85 if t<5. else .85*(1-(t-5.)/.4),seed=2,deep=.15)
    S['fx']=fx
CRA=woodburst(34,311,(-.45,.0,.1),(.7,-.1,.9),3.4);CRB=woodburst(24,312,(-.35,.2,.1),(.6,.2,1.),3.2,m='wood2')
SHOTS=[(0,e1),(1.20,e2),(3.05,e3),(3.45,e4),(4.05,lambda t,S:e5(t+.70,S))]
FK=dict(C=[(0,'strain'),(.32,'shock'),(.52,'strain'),(3.05,'grin'),(3.45,'yell'),(3.90,'angry'),(4.05,'focus'),(4.94,'strain'),(5.18,'smirk')],Z=[(0,'laugh'),(.95,'smirk'),(1.2,'smirk',(.0,.0)),(2.52,'focus',(.75,-.25)),(2.74,'shock',(.30,-.2)),(3.45,'strain')])
