# HIS SECOND HIT CAME LATE, version 2: directed shot by shot. The camera is inside the fight.
KF_,VF_=LY_+.12,RY_-.12
def put(p,t,x,y=0.,z=0.,R=0.,**k):return fig(p,t,(x,y,z),R,**{**dict(wind=(.05,.05,.02)),**k})
GDL=V_(GD,hip=(0,.0,-.24),bend=.32);VGD=V_(VST,hip=(.02,-.02,-.16),bend=.16)
# ================================================================ 1. the fist comes at us
KDN=V_(KDK,hip=(0,.08,-.60),bend=.86,twist=-.22,hp=-.40,hy=.10,HL=(.16,-.30,.04),HR=(-.16,-.24,.02))
VLK=V_(VRX,twist=.40,hyaw=.45,bend=.20,hip=(.03,-.14,-.14),hp=.16,hy=-.30,HR=(-.16,-.46,-.02))
C1a=((.80,-.60,1.42),(-1.2,-.02,1.38),74,-5.)
KLO=V_(LGW,hip=(.04,.06,-.36),bend=.44,twist=.50,hp=-.20,hy=-.30,HL=(.38,.04,-.30))
YK=.45
KSL0=V_(GD,hip=(0,.0,-.18),bend=.28,HL=(.12,-.36,-.02),HR=(-.15,-.30,-.02))
KSL1=V_(KDN,side=.26,hip=(.05,.10,-.56),bend=.80,hp=-.44,HL=(.15,-.30,.06),HR=(-.16,-.25,.05))   # under the fist, eyes stay on him
KSL2=V_(KDN,side=-.12,hip=(-.04,.02,-.50),bend=.66,twist=.12,hp=-.36,hy=-.05,HL=(.22,-.24,-.06),HR=(-.15,-.27,.05))
KCO=V_(LHW,hip=(.05,.10,-.36),bend=.38,twist=.60,hyaw=.40,side=-.06,hp=-.16,hy=-.44,HL=(.42,.06,-.20),fL=(-.05,-.8,.45),eL=(1.,.6,-.1),HR=(-.14,-.29,.02),FL=(.22,-.34,0),FR=(-.22,.34,0),fpR=.4)   # wound up like a spring, weight on the front leg
KH1=V_(LHH,hip=(-.01,-.10,-.26),bend=.24,twist=-.10,hyaw=-.12,hy=.20,HL=(.36,-.36,-.02),eL=(1.,.2,.2),HR=(-.16,-.24,.0),hp=-.14)
KH2=V_(LHH,hip=(-.04,-.20,-.24),bend=.26,twist=-.36,hyaw=-.40,hy=.52,HL=(.18,-.50,.02),hp=-.10)
VS0=V_(VRX,twist=.36,hyaw=.40,bend=.20,HR=(-.08,-.46,.06),hy=-.50)
VS1=V_(VRX,twist=.62,hyaw=.60,bend=.28,hip=(.03,-.26,-.20),HR=(-.02,-.60,.02),hy=-.72)   # all of him is behind it
VS2=V_(VRX,twist=.84,hyaw=.66,bend=.50,side=-.14,hip=(.05,-.30,-.24),HR=(.20,-.52,-.16),HL=(.28,.04,-.16),hy=-.56,hp=-.06,FR=(-.12,-.36,0),FL=(.20,.34,0))   # it meets nothing and pulls him forward
VS3=V_(VRX,twist=.62,hyaw=.44,bend=.52,side=-.18,hip=(.04,-.22,-.24),HR=(.12,-.40,-.34),HL=(.32,-.10,-.10),hy=-.20,hp=-.16,FR=(-.12,-.36,0),FL=(.20,.30,0))   # he looks for him, down there
VS4=V_(VST,twist=.10,hyaw=.10,bend=.10,side=.06,hip=(.02,.10,-.16),HR=(-.14,-.34,-.06),HL=(.22,-.30,.02),hy=-.02,hp=-.12)
VS5=V_(VST,twist=-.26,hyaw=-.10,bend=-.10,side=.10,hip=(.02,.16,-.14),HR=(-.20,-.24,-.02),HL=(.18,-.34,.10),hy=.20,hp=.06)   # leaning out of the hook, chin back, and he is smiling
TG1=A([.26,-.16,1.40]);X1C=lambda:_c1.setdefault('x',stand('V',VCC,VF_,'R',TG1,.97));_c1={};_r={}
def s1(t,S):
    shoot(S,t,[(0,*C1a),(.05,(.80,-.72,1.40),(-1.1,-.02,1.38),74,-6.),(.24,(.66,-1.95,.92),(-.05,.0,1.14),57,5.,'o'),(1.0,(.34,-2.32,.84),(-.26,.0,1.08),56,1.)]);S['ink']=1.
    xc=X1C();S['V']=go(put(flow(t,[(-.07,VCL),(.13,VCC,'i'),(.20,VCD),(.27,VCD),(.50,VCB),(.72,V_(VGU,hp=-.26,hy=.30,bend=.10)),(1.0,VS5)]),t,float(glide(t,[(-.07,xc-.22),(.04,xc-.12),(.13,xc),(.20,xc+.06),(.30,xc+.06),(.50,xc-.06),(.75,-.78),(1.0,-.92)])),0.,R=VF_,wind=(-.35*math.exp(-t*3)-.05,.05,.03)))
    fist(S,'V','R',t,-.07,.13,TG1,D=.10,Tr=.24,Td=.10,key='o1')
    S['K']=go(put(flow(t,[(0,KSL0),(.17,KSL1),(.38,KSL2),(.66,KCO),(.84,V_(KCO,hip=(.02,.02,-.33),twist=.44,hyaw=.24,HL=(.44,-.06,-.12))),(1.0,KH1)]),t,float(glide(t,[(0,.26),(.17,.36),(.38,.42),(.66,.46),(1.0,.30)])),float(glide(t,[(0,.04),(.17,.10),(.40,-.02),(1.0,-.02)])),R=KF_,wind=(.05+.7*pulse(t,.15,4),.10*pulse(t,.15,3),.03)));S['ground']='K'
    def fx(GK,GV,S):
        f=GV['R']['knuck']
        if t<.34:trail([f+A([-1.0*q-.05,-.30*q*sm(t,.1,.25),-.02*q]) for q in np.linspace(1,0,14)],.022,WH,.95*(1-sm(t,.18,.34)));lines(t,(1,0,0),A([.1,0,1.3]),40,a=.95*(1-sm(t,.16,.32)),seed=2,deep=.3)
        if .88<t<=1.0:h=GK['L']['knuck'];trail([h+A([.34*q,-.10*q,-.10*q]) for q in np.linspace(1,0,10)],.016,WH,.8*sm(t,.88,.95))
        puffd((.3,.05,.03),t,.10,8,.10,.6,.9,.2,(0,0,0),7,'rd');puffd((.25,-.1,.03),t,.70,6,.08,.5,.7,.15,(0,0,0),8,'rd')
    S['fx']=fx
# ================================================================ 2. the ink gets up in front of us
KFO=V_(KRB,hip=(0,.16,-.34),bend=.86,side=.62,twist=-.34,hp=.10,hy=.24,FL=(.22,-.30,.22),FR=(-.16,.10,0),fpL=.5,HL=(.16,-.24,-.26),HR=(-.34,.08,-.02),kR='open')
KFH=V_(KNEEL,hip=(.02,.06,-.50),bend=.88,side=.34,twist=-.30,hp=-.30,hy=.24,HL=(.10,-.20,-.36),HR=(-.34,-.40,-.62),kR='claw',fR=(-.1,-.3,-1.),FL=(.22,-.30,0),FR=(-.22,.42,0))
jl('K',1.25,(.42,.36,-.30),(.55,-.30,.35),(.26,.10,.16),(-.30,.16,.24),(0,.0,-.04),8.5,4.4)
KB0=V_(LHH,hip=(-.02,-.06,-.30),bend=.40,twist=-.30,hyaw=-.26,side=.10,hy=.10,hp=-.02,HL=(.22,-.46,.0),HR=(-.22,-.30,.04))
KB1=V_(FLY,hip=(0,.26,-.10),hyaw=-.10,hpit=.30,bend=1.02,twist=-.20,side=.16,hp=.18,hy=.10,HL=(.20,-.56,-.02),HR=(-.24,-.52,.02),fL=None,fR=None,nL=None,nR=None,kL='open',kR='open',FL=(.17,-.56,.20),FR=(-.16,-.40,.08),fpL=-.10,fpR=.10,cen=.95)   # folded round the fist: the hips leave first, hands and feet are left behind
KB2=V_(LAND,hip=(0,.10,-.26),bend=.78,twist=-.12,side=.10,hp=-.10,hy=.10,FL=(.22,-.50,0),FR=(-.22,.22,0),fpL=-.15,HL=(.12,-.30,-.26),HR=(-.44,-.16,-.08),kL='claw',kR='open')
KB3=V_(LAND,hip=(0,.08,-.32),bend=.94,twist=.10,side=.12,hp=-.16,hy=.05,FL=(.22,-.44,0),FR=(-.22,.36,0),HL=(.04,-.24,-.32),HR=(-.36,-.30,-.30),kL='claw',kR='open')
KB4=V_(KNEEL,hip=(.02,.06,-.50),bend=.90,side=.26,twist=-.16,hp=-.10,hy=.18,HL=(.06,-.22,-.34),kL='claw',HR=(-.34,-.40,-.62),kR='claw',fR=(-.1,-.3,-1.),FL=(.22,-.30,0),FR=(-.22,.42,0))
KB5=V_(KB4,bend=.74,hip=(.02,.06,-.48),side=.18,hp=-.44,hy=.26)
K2V,K2Z,K2L=2.55,1.75,1.25+2*1.75/9.81   # thrown back with 2.55 m/s and up with 1.75 m/s: 0.36 s in the air, and then friction
def k2(t):
    a=max(0.,t-1.25)
    if a<=0:return float(glide(t,[(1.0,.30),(1.20,.16),(1.25,.20)])),0.
    ta=K2L-1.25;x=.20+K2V*min(a,ta);z=max(0.,K2Z*a-4.905*a*a)
    if a>ta:b=min(a-ta,.26);x+=K2V*.82*(b-b*b/(2*.26))   # .26 s until he stands still
    return x,z
KBh=V_(KRB,hip=(0,.17,-.26),bend=.92,side=.22,twist=-.24,hp=-.02,hy=.10,HL=(.20,-.52,-.06),HR=(-.22,-.50,-.04),FL=(.20,-.42,0),FR=(-.20,.12,0),fpL=-.12,fpR=.2,fL=None,fR=None,nL=None,nR=None)   # the ribs give way round the fist, feet still on the ground
KFl=V_(KB1,bend=1.10,hpit=.22,hip=(0,.22,-.12),HL=(.18,-.58,-.06),HR=(-.20,-.56,-.02),FL=(.17,-.60,.16),FR=(-.15,-.46,.08),hp=.26,twist=-.10,side=.08)   # in the air: a folded sheet, everything light is left behind
KFm=V_(KFl,bend=1.0,hpit=.12,hip=(0,.10,-.22),FL=(.23,-.44,.05),FR=(-.22,.20,.07),HL=(.28,-.26,-.34),HR=(-.32,-.36,-.36),hp=.04)   # he looks for the ground with his feet
KLa=V_(LAND,hip=(0,.10,-.30),bend=.95,twist=-.18,side=.16,hp=.0,hy=.12,FL=(.24,-.41,0),FR=(-.24,.34,0),fpL=-.10,fpR=.40,HL=(.22,-.24,-.32),HR=(-.34,-.42,-.50))
KLb=V_(KNEEL,hip=(.02,.02,-.56),bend=1.02,side=.24,twist=-.20,hp=.06,hy=.16,HL=(.10,-.22,-.34),HR=(-.34,-.44,-.66),fR=(-.1,-.3,-1.),kR='claw',FL=(.25,-.42,0),FR=(-.24,.38,0),fpR=.75)   # the whole weight goes into the legs and one hand
KLc=V_(KLb,hip=(.02,.03,-.52),bend=.92,hp=-.10)
KLd=V_(KLb,hip=(.02,.04,-.51),bend=.86,hp=-.44,hy=.24)
def s2(t,S):
    a=max(0,t-1.25);shoot(S,t,[(1.0,(-.62,-1.78,.13),(-.20,.05,1.00),68,4.),(1.25,(-.58,-1.78,.13),(-.06,.04,.98),66,4.),(1.36,(-.46,-1.80,.13),(.34,.04,.88),66,-4.,'o'),(1.55,(-.24,-1.82,.13),(.86,.02,.80),63,-3.),(1.9,(-.06,-1.78,.12),(1.18,.0,.66),58,-2.)]);S['ink']=1.;S['inklag']=.28
    S['V']=put(flow(t,[(1.0,VS5),(1.10,V_(VS5,bend=-.20,side=.16,hip=(.03,.22,-.15),HL=(.22,-.30,.02),HR=(-.24,-.18,-.10),hy=.12)),(1.22,V_(VS5,bend=-.06,side=.04,twist=-.10,hip=(.04,.12,-.10),HL=(.24,-.22,-.12),HR=(-.25,-.14,-.22),hy=.0)),(1.36,V_(VST,twist=-.05,bend=.0,hip=(.04,.06,-.08),HL=(.20,-.30,-.06),HR=(-.22,-.20,-.12),hp=-.04)),(1.6,V_(VTA,HR=(-.27,-.04,-.52),HL=(.26,-.10,-.48),kR=RLX,hy=.10)),(1.9,V_(VTA,HR=(-.27,.0,-.55),HL=(.27,-.02,-.54),kR=RLX,hroll=.02,hy=-.05))]),t,float(glide(t,[(1.0,-.95),(1.4,-1.02),(1.9,-1.05)])),.02,R=VF_,wind=(-.05,.04,.02));S['ground']='V'
    x,z=k2(t);p=flow(t,[(1.0,KH1),(1.15,KH2),(1.25,KB0,'i'),(1.285,KBh),(1.36,KFl),(1.50,KFm),(K2L,KLa),(K2L+.075,KLb),(K2L+.15,KLc),(1.9,KLd)])
    S['K']=put(p,t,x,-.02+.02*min(1,a*4),z,R=KF_+.18*sm(t,1.25,1.5),wind=(.05+.8*pulse(t,1.25,3),.05,.05));S['ground']+='K' if t>K2L else ''
    if t<1.25:S['K']=go(S['K'])
    if t>=K2L-.02:h=wb('K',S['K'])['R']['h'];hit_(S['K'],'K','R',A([h[0],h[1],.065]),sm(t,K2L-.02,K2L+.07))
    if 1.25<=t<1.42:dent(S,'K',R2(),(1,0,.25),.10*(1-sm(t,1.30,1.42)),.17)
    def fx(GK,GV,S):
        rib=GK['cp'](.03,-.11,.03)
        if t<1.25:h=GK['L']['knuck'];trail([h+A([.36*q*(2-q)*.6,-.26*q,-.04*q]) for q in np.linspace(1,0,12)],.018,WH,.85*(1-sm(t,1.16,1.25)))
        if t<1.78:
            b=A([-.50,-.10,.02]);up=eo(t,1.0,1.17,2.);st=ei(t,1.15,1.25,2.);re=sm(t,1.46,1.74);r=R2();tip=lp(b+A([-.10,.0,1.70]),r+A([-.16,-.02,0]),st);shadowarm(b,lp(b+A([-.55,.0,.95]),b+A([-.20,.0,1.05]),st),tip,up*(1-re),t,.30,(.21,.10),1,.25,roll=1.)
        heavy(t,1.25,R2(),(1,0,.35),3,11,VIL,0.,((x-.1,.0),))
        puffd((x-.1,.0,.03),t,1.27,12,.12,.8,1.3,.3,(1.2,0,0),3,'rd');puffd((1.10,.0,.03),t,K2L,16,.14,.8,1.3,.24,(1.6,0,0),4,'rd');puffd((1.45,.0,.03),t,K2L+.10,10,.11,.6,.9,.18,(1.0,0,0),14,'rd');skid((1.08,1.16),(max(1.08,x-.40),max(1.16,x+.30)),(-.16,.14),K2L,K2L+.26,t,'#ffffff') if t>K2L else None;chunk(CH1b,t-1.25);cracks((.38,.0,0),.6,sm(t,1.25,1.36),9,5,.018)
        if 1.25<=t<1.55:lines(t,(1,0,0),R2(),46,a=.9*(1-(t-1.25)/.3),seed=9,deep=.35)
    S['fx']=fx
def _at(tag,t0,nm,g):   # a point on a body at one moment, looked up once
    if tag not in _r:_r[tag]=A([0,0,1.]);S2=newS(max(0.,t0));([f for a,f in SHOTS if t0>=a-1e-7] or [SHOTS[0][1]])[-1](t0,S2);_r[tag]=g(wb(nm,S2[nm]))
    return _r[tag]
R2=lambda:_at('r2',1.249,'K',lambda b:b['pt'][3]+b['CM']@A([.05,-.13,.02]))
CH1b=stoneburst(18,3,(-.45,-.05,.03),(.5,.1,1.),2.4,(.02,.09))
# ================================================================ 3. he is almost bored
VTA=V_(VST,hip=(.05,-.02,-.05),hroll=.06,bend=-.02,twist=.10,hyaw=-.10,hy=.05,hp=-.10,hr=.10,HL=(.24,-.08,-.44),fL=(.0,-.2,-1.),kL=RLX,HR=(-.16,-.38,-.04),fR=(.35,-.3,.9),kR=(1.2,1.5,1.7,1.9),eR=(-1.,.3,-.6),FL=(.15,-.14,0),FR=(-.17,.16,0),fyL=.15,fyR=-.45,fpR=0.)
TWO=(.10,.10,2.6,2.6)
def s3(t,S):   # he strolls in and counts it out for him: two
    shoot(S,t,[(1.9,(2.95,.62,.62),(-.62,.02,1.02),37,-4.),(2.75,(2.70,.42,.66),(-.40,.02,1.14),36,-1.)]);S['ink']=1.;S['ground']='K'
    HIPH=(.24,-.06,-.44);LOW=V_(VTA,hip=(.0,.0,.035),hroll=0.,twist=.0,hyaw=.0,side=0.,bend=.02,hy=.0,hr=.0,HL=(.25,-.03,-.60),HR=(-.25,-.03,-.60),fL=None,nL=None,fR=None,nR=None,kR=RLX,kL=RLX,eR=(-.8,.8,-.3));W2=dict(fR=(-.05,-.10,1.),nR=(0.,-1.,.1),kR=TWO,eR=(-1.,-.1,-.7))
    b=flow(t,[(1.9,LOW),(2.18,V_(LOW,HR=(-.25,-.10,-.56),hp=-.06)),(2.29,V_(LOW,HR=(-.24,-.26,-.30),HL=(.25,.0,-.52),hr=-.06,hp=.04,side=-.04)),(2.44,V_(LOW,HL=HIPH,HR=(-.19,-.33,.16),hip=(.055,.0,.02),hroll=.09,side=-.09,hr=.14,hp=-.02,twist=.08,**W2)),(2.52,V_(LOW,HL=HIPH,HR=(-.19,-.37,.11),hip=(.06,.0,.015),hroll=.10,side=-.10,hr=.12,hp=.02,twist=.06,**W2)),(2.63,V_(LOW,HL=HIPH,HR=(-.24,-.44,.17),hip=(.055,-.01,.02),hroll=.10,side=-.10,hr=.16,hp=-.08,twist=.04,**W2)),(2.75,V_(LOW,HL=HIPH,HR=(-.15,-.46,.08),hip=(.06,-.02,.015),hroll=.10,side=-.09,hr=.15,hp=-.12,twist=.02,**W2))])
    ph=float(glide(t,[(1.9,.10),(2.20,1.0),(2.46,1.62),(2.56,1.68),(2.75,1.68)]));ph=float(np.interp(t,[1.9,2.32],[.15,1.55])) if t<2.32 else 1.55+.45*(1-(1-min(1,(t-2.32)/.20))**2)
    S['V']=walk('V',b,t,ph,-1.60,.05,RY_+.10,.54,sw=.9*(1-sm(t,2.30,2.50)),off='armR' if t>2.2 else '',wind=(-.14*(1-sm(t,2.3,2.7))-.04,.05,.03));S['lt']=dict(shade='#a2aed2',rimk=1.3)
    S['K']=put(flow(t,[(1.9,V_(KFH,HR=(-.30,-.30,-.40),bend=.90)),(2.12,V_(KNEEL,bend=.52,hp=-.16,hip=(0,.05,-.44))),(2.34,V_(KNEEL,bend=.70,hp=-.28,hip=(.01,.06,-.47))),(2.56,V_(KNEEL,bend=.46,hp=-.06,hip=(0,.03,-.43))),(2.75,V_(KNEEL,bend=.36,hp=.02,hip=(0,.02,-.40)))]),t,1.16,-.36,R=LY_+.20);S['live']['K']=('strain',1.1)
    S['fx']=lambda GK,GV,S:chunk(CH1b,t-1.25)
# ================================================================ 4. from above: the arm goes out like a light
def s4(t,S):   # from above: he throws two easy punches at the air, and only the shadow comes closer
    shoot(S,t,[(2.75,(-.10,-1.85,5.4),(-.12,-1.16,0),50,-14.),(3.25,(.0,-1.72,5.2),(.02,-1.12,0),50,-6.)]);S['ink']=1.;S['inklag']=.0;S['ground']='V'
    A0=V_(VPA,twist=.34,hyaw=.14,hip=(.05,.05,-.12),HL=(.30,-.06,-.10));A1=V_(VPT,twist=-.16,hyaw=-.12,hip=(.08,-.10,-.14),side=-.10,HL=(.66,.06,.0));A2=V_(VPA,twist=.22,hyaw=.06,HL=(.34,-.14,-.12))
    S['V']=go(put(flow(t,[(2.75,A0),(2.86,V_(A0,twist=.44,hyaw=.22,HL=(.30,.04,-.08))),(2.98,A1,'i'),(3.25,V_(A1,twist=-.22,hip=(.09,-.12,-.15)))]),t,-1.0+.12*sm(t,2.84,2.98),-1.88,R=RY_-.30,wind=(-.06,.05,.02)))
    S['K']=put(flow(t,[(2.75,V_(KNEEL,bend=.60,hy=-.20)),(2.98,V_(KNEEL,bend=.60,hy=.0)),(3.10,V_(KNEEL,bend=.70,hy=.30,hip=(0,.10,-.46),HR=(-.34,-.30,-.34))),(3.25,V_(KNEEL,bend=.62,hy=.34,hip=(0,.08,-.44),HR=(-.34,-.30,-.34)))]),t,1.00,-.42,R=LY_+.55);S['ground']+='K'
    def fx(GK,GV,S):
        h=GV['L']['h'];e=GV['L']['el'];q=lambda P:A([P[0]+W.SUX*P[2],P[1]+W.SUY*P[2]]);d=q(h)-q(e);shfist(h,math.atan2(d[1],d[0]),.17)
        for t0 in(2.98,):
            a=t-t0
            if 0<=a<.18:x=A([*q(h),.05]);star(x,.24*(1-a/.18),VIL,8,.3,.3,1,0,.03,int(t0*9));star(x,.12*(1-a/.18),WH,7,.1,.3,1,0,.05,3)
        cracks((.38,.0,0),.6,1.,9,5,.018)
    S['fx']=fx
def shfist(h,ang,s_=.15):
    x,y=h[0]+W.SUX*h[2],h[1]+W.SUY*h[2];c,n=math.cos(ang),math.sin(ang);q=lambda P,k:np.stack([x+(P[:,0]*c-P[:,1]*n)*k,y+(P[:,0]*n+P[:,1]*c)*k],1)
    if shapely.contains_xy(W.SHADE.buffer(.10),x,y):return False
    for k,z,col in((s_*1.16,.016,VIL),(s_,.018,INKC)):V=q(FST,k);C.F.put(np.c_[np.r_[[V.mean(0)],V],np.full(len(V)+1,z)],np.r_[col,1.],[(0,1+i,1+(i+1)%len(V)) for i in range(len(V))]+[(0,1+(i+1)%len(V),1+i) for i in range(len(V))],0)
    return True
# ================================================================ 5. he sees it
def face_(S,nm,d,off=(0,0),fov=26,roll=0.):   # a camera that sits right in front of a face
    b=wb(nm,S[nm]);H=b['HM'];f=-H[:,1];e=b['hc']+f*.10+H[:,2]*(.010+off[1])+H[:,0]*off[0];S['cam']=(e+nz(f)*d,e,fov);S['roll']=roll;S['shk']=.25;return e
def s5(t,S):   # he understands: a breath in, the chin comes down, and the head already leans into the start
    S['K']=put(flow(t,[(3.25,V_(KNEEL,bend=.52,hy=.10,hp=-.06,hr=.05)),(3.38,V_(KNEEL,bend=.46,hy=-.02,hp=-.16,hr=.0)),(3.52,V_(KNEEL,bend=.52,hy=.0,hp=-.04,hr=-.03)),(3.65,V_(KNEEL,bend=.74,hip=(0,-.04,-.44),hy=.0,hp=-.10,hr=-.05))]),t,1.28,-.35,R=LY_+.55);S['ground']='K';face_(S,'K',.60-.15*sm(t,3.25,3.65),(.0,.004),27,-7.+4*sm(t,3.4,3.65));S['lt']=dict(shade='#a7b0d2')
    S['fx']=lambda GK,GV,S:None
# ================================================================ 6. inside the jab
VBR=V_(VRB,hip=(0,.24,-.28),bend=.56,side=-.30,twist=-.16,hp=.02,HL=(.34,-.34,-.06),HR=(-.30,-.30,-.24),kL='open',kR='claw')
jl('V',4.35,(.44,-.34,.24),(.60,.22,-.28),(.26,.12,.26),(-.18,.20,.20),(0,.05,-.03),8.,4.0)
V6A=V_(VST,hip=(.02,-.02,-.12),bend=.14,HL=(.15,-.36,-.06),HR=(-.18,-.24,-.08))
V6W=V_(VGU,hip=(-.02,.10,-.17),HL=(.12,-.24,.02),hyaw=-.20,twist=.02,hy=.18)
V6J=V_(VGU,hip=(.0,-.16,-.20),hyaw=-.42,twist=-.50,hy=.84,hp=-.10,HL=(.10,-.58,.08),fL=None,nL=None,eL=(1.,.2,-.3),HR=(-.13,-.20,.06),bend=.18,FL=(.18,-.44,0),fpR=.5)
V6B=V_(VST,hip=(.02,.08,-.14),twist=-.02,HL=(.16,-.30,-.04),HR=(-.16,-.30,-.02),bend=.04,hp=.20,hy=.10)   # the jab comes home, and he sees where the other one went
V6H=V_(VRB,bend=.48,hip=(0,.10,-.10),hyaw=-.05,twist=-.24,HL=(.20,-.40,-.10),HR=(-.24,-.36,-.06),hp=-.10,FL=(.18,-.34,0),FR=(-.18,.24,0))
V6F=V_(VRB,bend=1.02,hip=(0,.30,-.16),side=-.24,twist=-.16,hp=.10,HL=(.26,-.44,-.10),HR=(-.26,-.42,-.12),kL='open',kR='open',fL=None,fR=None,nL=None,nR=None,FL=(.17,-.40,0),FR=(-.18,.18,0))
V6S=V_(VRB,bend=.92,hip=(0,.12,-.15),side=-.22,hp=-.16,HL=(.05,-.20,-.34),HR=(-.26,-.34,-.18),FL=(.17,-.26,0),FR=(-.19,.26,0))
V6E=V_(VRB,bend=.58,hip=(0,.04,-.13),side=-.12,hp=-.24,HL=(.05,-.20,-.34),HR=(-.24,-.32,-.10),FL=(.17,-.26,0),FR=(-.19,.26,0))
K6D=V_(KIN,hip=(.05,-.02,-.44),bend=.60,side=.24,twist=.24,HL=(.30,-.20,-.20),HR=(-.14,-.28,.06))
K6C=V_(KIN,hip=(.04,.06,-.50),bend=.50,side=.06,twist=.62,hyaw=.36,HL=(.40,.06,-.32))
K6P=V_(KHK,twist=-.92,hyaw=-.74,HL=(-.12,-.44,-.12),bend=.30)
K6G=V_(GDL,twist=-.10,HL=(.16,-.34,-.04),bend=.24,hip=(0,.06,-.18))
TG6J=A([.05,.10,1.40]);TG6=lambda:R6()+A([.085,-.015,-.005])
def s6(t,S):
    kx=float(glide(t,[(3.65,2.42),(4.00,.67),(4.10,.29),(4.22,.13),(4.35,.05),(4.46,-.02),(4.62,.10),(4.80,.24),(5.0,.34)]))
    if t<4.0:kx=2.42-5.0*(t-3.65)
    vx=float(glide(t,[(3.65,-1.00),(3.86,-.98),(4.00,-.84),(4.18,-.80),(4.35,-.72),(4.46,-.88),(4.66,-1.18),(4.84,-1.36),(5.0,-1.38)]))
    mx=(kx+vx)/2;m2=lp(mx,-.42,sm(t,4.0,4.35));m2=lp(m2,mx-.05,sm(t,4.4,4.8));cx=float(glide(t,[(3.65,1.70),(4.0,.60),(4.35,-.55),(4.62,-.36),(5.0,.10)]))
    S['cam']=(A([cx,float(glide(t,[(3.65,-3.15),(4.0,-2.50),(4.35,-2.14),(5.0,-2.35)])),float(glide(t,[(3.65,.50),(4.35,.86),(5.0,.78)]))]),A([float(m2),.0,float(glide(t,[(3.65,.94),(4.35,1.02),(5.0,.94)]))]),float(glide(t,[(3.65,54),(4.0,55),(4.35,54),(5.0,54)])));S['roll']=float(glide(t,[(3.65,6.),(4.0,5.),(4.35,-6.),(4.62,2.),(5.0,1.)]));S['ink']=1.;S['keep']='KV'
    S['V']=go(put(flow(t,[(3.65,V6A),(3.80,V6W),(4.00,V6J,'i'),(4.18,V6B),(4.27,V_(V6B,hp=.26,hip=(.02,.12,-.12),bend=-.04)),(4.35,V6H,'i'),(4.45,V6F),(4.64,V6S),(4.84,V_(V6S,bend=.98,hip=(0,.10,-.19),hp=-.06)),(5.0,V6E)]),t,vx,.0,R=VF_-.10,wind=(-.12-.6*pulse(t,4.35,3),.05,.04)))
    ph=.95+(t-3.65)*11.8
    k=sprint(ph,1.15) if t<4.0 else flow(t,[(4.0,sprint(.95+.35*11.8,1.15)),(4.10,K6D),(4.22,K6C),(4.35,KHK,'i'),(4.45,K6P),(4.62,K6G),(5.0,GDL)])
    S['K']=put(k,t,kx,-.02+.06*win(t,4.0,4.12,4.2,4.4),.05*win(t,4.62,4.70,4.72,4.82),R=KF_,wind=(.5*(1-sm(t,3.95,4.2))+.05,.05,.03),flo=.25*(1-sm(t,3.95,4.15)))
    S['V']['skid']=.75*win(t,4.35,4.37,4.46,4.56)
    if t>=4.0:S['K']=go(S['K'])
    fist(S,'V','L',t,3.86,4.00,TG6J,D=.05,Tr=.16,Td=.04,pw=2.6)
    fist(S,'K','L',t,4.19,4.35,TG6(),D=.12,Tr=.30,Td=.07,arc=(.02,-.13,-.04),palm=(.2,0,-1),dv=(-1,.10,.06))
    if 4.35<=t<4.60:dent(S,'V',R6()+A([.02,0,0]),(-1,.1,.05),.075*(1-sm(t,4.40,4.60)),.15)
    def fx(GK,GV,S):
        r=R6();h=GK['L']['knuck']
        if t<4.05:lines(t,(-1,0,0),GK['ch'],34,a=.75*(1-sm(t,3.9,4.05)),seed=5,deep=.2)
        if 4.24<t<4.40:trail([h+A([.42*q,-.34*q*(2-q),-.10*q]) for q in np.linspace(1,0,12)],.018,WH,.9)
        heavy(t,4.35,r,(-1,.05,.12),2,21,LIM,floor=0.,feet=(GK['R']['sole'],GV['L']['sole']))
        if 4.36<t<4.95:   # the air goes out of him
            a=(t-4.36)/.59;q=np.random.RandomState(6);h_=GV['hc'];d=nz(A([.55,-.35,-.35]));u=np.linspace(.25,1,6);P_=h_+d*.15+d*(.42*(1-(1-a)**2)*u)[:,None]+q.normal(0,.02,(6,3));lobes(P_,.05*u*(1-a)**.7+.003,np.tile(d,(6,1)),'rd',.85,3,1.8)
        puffd((.50,.05,.03),t,4.08,10,.11,.7,1.1,.25,(-.8,0,0),4,'rd');puffd((-.95,.05,.03),t,4.50,9,.10,.6,1.,.2,(-.9,0,0),5,'rd');puffd((-1.35,.05,.03),t,4.72,7,.08,.5,.8,.15,(-.7,0,0),15,'rd');cracks((.38,.0,0),.6,1.,9,5,.018)
        if 4.35<=t<4.6:lines(t,(-1,0,0),r,40,a=.85*(1-(t-4.35)/.25),seed=12,deep=.35)
    S['fx']=fx
R6=lambda:_at('r6',4.349,'V',lambda b:b['pt'][3]+b['CM']@A([-.10,-.17,-.02]))
# ================================================================ 7. down onto the guard
KSM=V_(KGU,HL=(.02,-.17,.16),HR=(-.02,-.15,.12),bend=-.10,hp=-.34,hip=(.02,.18,-.30),twist=.10)
jl('K',5.35,(-.26,.10,.16),(-.50,.20,.16),(.06,.16,.08),(-.10,.14,.06),(0,.06,-.03),9.,5.)
V7W=V_(LHW,hip=(.04,.16,-.05),hyaw=.40,twist=.66,bend=-.18,side=-.16,hy=-.66,hp=.06,HL=(.30,.16,.42),fL=(-.2,.1,1.),eL=(1.,.5,.5),HR=(-.16,-.50,-.20),fR=None,nR=None,FL=(.20,-.26,0),FR=(-.22,.36,0),fpR=.1)   # the whole left side goes back, the elbow climbs, the right hand aims
V7H=V_(VLH,bend=.56,twist=-.70,hip=(-.03,-.24,-.34),HL=(.02,-.54,.02),FL=(.20,-.46,0),FR=(-.22,.30,0),hp=-.10)
V7F=V_(VLH,bend=.74,twist=-.88,hip=(-.04,-.20,-.36),HL=(-.10,-.40,-.24),FL=(.20,-.42,0),FR=(-.22,.28,0),hy=.70)
V7R=V_(VST,hip=(.03,.02,-.06),bend=.06,twist=-.10,HL=(.29,-.12,-.50),HR=(-.29,-.08,-.51),fL=None,fR=None,nL=None,nR=None,kL=RLX,kR=RLX,hy=.06,hp=.02,hr=.08)
K7R=V_(KGU,hip=(.02,.02,-.22),bend=.22,HL=(-.01,-.36,.14),HR=(.03,-.32,.12),hp=.02)
K7H=V_(KGU,hip=(.02,.02,-.30),bend=.18,HL=(-.02,-.32,.17),HR=(.02,-.28,.15),hp=.10)
K7S=V_(KSM,hip=(.02,.16,-.33),bend=.30,HL=(.02,-.20,.12),HR=(-.02,-.18,.10),hp=.24,twist=.06)
K7B=V_(KGU,hip=(.02,.14,-.34),bend=.44,HL=(.04,-.26,.06),HR=(-.06,-.24,.06),hp=-.02,twist=.04)
TG7=lambda:_at('tg7',5.349,'K',mid4)+A([-.14,-.02,.06])
def s7(t,S):   # low, from the far side: the fist comes down on us
    shoot(S,t,[(5.0,(1.95,1.42,.50),(-.30,.0,1.04),50,-5.),(5.35,(1.80,1.40,.40),(-.02,.0,1.12),50,-3.),(5.44,(1.82,1.46,.38),(.14,.0,1.04),52,6.,'o'),(5.8,(2.02,1.44,.42),(.20,.0,1.0),51,2.)]);S['ink']=1.;S['keep']='KV'
    xc=_c1.get('x7')
    if xc is None:xc=_c1['x7']=stand('V',VOC,VF_,'R',TG7(),.95)
    vx=float(glide(t,[(5.0,xc-.36),(5.12,xc-.38),(5.22,xc-.22),(5.35,xc),(5.42,xc+.10),(5.50,xc+.11),(5.66,xc-.06),(5.8,xc-.10)]))
    S['V']=go(put(flow(t,[(5.0,V_(V6E,bend=.40,HR=(-.24,-.10,.0))),(5.08,V_(VOL,hip=(-.02,.10,-.14),bend=.06)),(5.15,VOL),(5.35,VOC,'i'),(5.42,VOD),(5.50,VOD),(5.66,VCB),(5.8,V7R)]),t,vx,.0,R=VF_,wind=(-.12-.3*pulse(t,5.35,4),.05,.03)))
    a=max(0,t-5.35);kx=float(glide(t,[(5.0,.36),(5.2,.44),(5.35,.42)])) if a<=0 else .42+.56*(1-math.exp(-a*6.));S['K']=go(put(flow(t,[(5.0,V_(GDL,hip=(.02,.0,-.20))),(5.14,K7R),(5.27,V_(K7H,hip=(.02,.0,-.26))),(5.35,K7H),(5.42,K7S,'o'),(5.56,K7B),(5.70,V_(KGU,hip=(.02,.04,-.24),bend=.26)),(5.8,V_(KGU,hip=(-.01,.04,-.27),bend=.28,hy=.10))]),t,kx,-.02,R=KF_,wind=(.05+.4*pulse(t,5.35,4),.05,.03)))
    S['K']['skid']=.92*win(t,5.35,5.36,5.56,5.72)
    fist(S,'V','R',t,5.15,5.35,TG7(),D=.13,Tr=.24,Td=.08,arc=(0,0,.10))
    def fx(GK,GV,S):
        g=TG7()+A([.08,0,-.01]);v=GV['R']['knuck']
        if 5.26<t<5.36:trail([v+A([-.46*q,.0*q,.30*q*(2-q)]) for q in np.linspace(1,0,12)],.020,WH,.9)
        heavy(t,5.35,g,(1,0,-.35),2,31,floor=0.,feet=(GV['R']['sole'],GK['R']['sole']));puffd((.60,.0,.03),t,5.37,12,.12,.8,1.2,.2,(.8,0,0),6,'rd');cracks((.38,.0,0),.6,1.,9,5,.018)
        if 5.35<=t<5.6:lines(t,(.7,0,-.7),g,40,a=.8*(1-(t-5.35)/.25),seed=53,deep=.25)
    S['fx']=fx
def mid4(b):return (b['L']['h']+b['R']['h']+b['L']['el']+b['R']['el'])/4
# ================================================================ 8. from the side he cannot see
KSP=V_(GD,hip=(0,-.04,-.30),bend=.52,side=-.30,twist=-.60,hyaw=-.30,hp=.10,hy=-.30,HL=(.40,.02,.02),HR=(-.42,-.10,.10),kL='open',kR='open')
KCT=V_(KNEEL,hip=(0,.02,-.46),bend=.72,twist=.30,hp=-.24,hy=-.40,HR=(-.36,-.42,-.52),fR=(-.1,-.3,-1.),kR='claw',HL=(.28,-.24,-.10))
jl('K',5.95,(.34,-.30,-.36),(.42,-.46,-.30),(.24,-.10,.24),(-.28,.10,.26),(0,-.05,-.03),8.,4.2)
KS1=V_(GD,hip=(-.03,.0,-.30),bend=.48,side=.46,twist=-.42,hyaw=-.20,hp=-.10,hy=.40,hr=.30,HL=(.34,-.16,-.30),HR=(-.10,-.36,-.16),kL=RLX,kR=RLX)
KS2=V_(GD,hip=(.0,-.06,-.40),bend=.74,side=.20,twist=-.10,hyaw=-.10,hp=-.24,hy=.20,HL=(.40,-.18,-.24),HR=(-.24,-.34,-.40),kL=RLX,kR='claw')
V8R=V_(V7R,hip=(.05,.0,.0),hroll=.07,side=-.05,HL=(.28,.02,-.56),HR=(-.28,.02,-.56),fL=None,nL=None,fR=None,nR=None,FL=(.15,-.14,0),FR=(-.17,.16,0),fpR=0.,bend=.04,twist=.06)   # he only watches: hands down, weight on one leg
K8G=V_(KGU,hip=(-.01,.04,-.26),bend=.28,hy=.10)
K8H=V_(K8G,hip=(.05,.02,-.24),bend=.36,side=.34,twist=-.30,hyaw=-.16,hp=.02,hy=.10,hr=.26,HL=(.26,-.30,-.10),HR=(-.20,-.40,-.08),kL='open',kR='open')
K8A=V_(GD,hip=(.10,.02,-.26),bend=.52,side=.50,twist=-.26,hyaw=-.10,hp=.10,hy=.16,hr=.24,HL=(.46,-.16,-.10),HR=(-.06,-.40,-.24),kL='open',kR='open',fL=None,fR=None,nL=None,nR=None)
K8B=V_(GD,hip=(.02,-.02,-.34),bend=.80,side=.30,twist=.02,hp=.16,hy=.10,HL=(.44,-.18,-.30),HR=(-.16,-.36,-.36),kL='open',kR='claw',fL=None,fR=None,nL=None,nR=None)
K8C=V_(KNEEL,hip=(0,.02,-.46),bend=.98,side=.16,twist=.16,hp=.12,hy=-.10,HR=(-.30,-.44,-.50),fR=(-.1,-.3,-1.),kR='claw',HL=(.10,-.24,-.32),kL='claw')
K8D=V_(K8C,bend=.80,hip=(0,.03,-.45),hp=-.34,hy=-.42)
def s8(t,S):   # over the shoulder of the man who only watches
    shoot(S,t,[(5.8,(-.78,-2.05,2.20),(.24,.02,.96),52,4.),(5.95,(-.74,-2.05,2.15),(.26,.0,.96),52,4.),(6.05,(-.70,-2.20,2.10),(.40,-.16,.82),55,-7.,'o'),(6.45,(-.60,-2.40,2.00),(.50,-.40,.72),53,-3.)]);S['keep']='KV';S['ink']=1.
    a=max(0,t-5.95);S['V']=go(put(flow(t,[(5.8,V_(V8R,HL=(.30,-.10,-.52),HR=(-.30,-.06,-.53),hy=-.04)),(5.87,V_(V8R,HR=(-.27,-.36,-.26),fR=(-.1,-.7,.7),nR=(.3,-.3,-1.),hy=-.06,hp=-.06,twist=.12)),(5.95,V_(V8R,HR=(-.24,-.42,-.42),fR=(.1,-.8,-.5),nR=(.3,-.3,-1.),hy=-.10,hp=.06,twist=.02),'i'),(6.12,V_(V8R,hr=.16,hip=(.06,.02,.0),bend=.0,hy=-.12)),(6.28,V_(V8R,hr=.04,hip=(.0,.04,-.02),hroll=.0,bend=.10,hp=.06,twist=-.16,HR=(-.29,.06,-.50))),(6.45,V_(V8R,hr=.02,hip=(-.03,.02,-.03),hroll=-.03,bend=.04,hp=.02,twist=-.30,HR=(-.30,.02,-.40),HL=(.27,-.16,-.46)))]),t,-.62-.22*sm(t,6.12,6.45),.05,R=VF_));S['ground']='V'
    e=1-math.exp(-a*3.6);kx=.90+.30*e;ky=-.02-1.02*e;S['K']=go(put(flow(t,[(5.8,K8G),(5.89,V_(K8G,hip=(.0,.02,-.23),hy=-.10)),(5.94,V_(K8G,hy=-.62,twist=-.06)),(6.00,K8H,'i'),(6.10,K8A),(6.24,K8B),(6.36,K8C),(6.45,K8D)]),t,kx,ky,R=KF_-.75*eo(t,5.95,6.32,2.),wind=(.1*pulse(t,5.95,3),-.7*pulse(t,5.95,3),.04)))
    if t>6.24:h=wb('K',S['K'])['R']['h'];hit_(S['K'],'K','R',A([h[0],h[1],.07]),sm(t,6.24,6.36))
    def fx(GK,GV,S):
        if t<6.35:
            b=A([.10,.62,.02]);up=eo(t,5.78,5.90,2.);st=ei(t,5.86,5.95,2.);re=sm(t,6.05,6.30);r=R8();shadowarm(b,lp(b+A([.55,.5,1.1]),b+A([.75,.35,1.05]),st),lp(b+A([.40,.10,1.75]),r+A([.02,.22,.02]),st),up*(1-re),t,.27,(.18,.085),2,.2,roll=-1.)
        impact(R8(),t,5.95,.36,(0,-1,.3),33,VIL);spk(R8(),t,5.95,28,(.1,-.9,.5),.8,(2,6),.38,8);puffd((.96,-.2,.03),t,6.0,12,.12,.8,1.3,.25,(.2,-1.,0),9,'rd');puffd((1.15,-.80,.03),t,6.34,9,.10,.6,.9,.2,(0,-.4,0),10,'rd');cracks((.38,.0,0),.6,1.,9,5,.018)
        if 5.95<=t<6.2:lines(t,(.1,-1.,0),R8(),40,a=.85*(1-(t-5.95)/.25),seed=59,deep=.2)
    S['fx']=fx
R8=lambda:_at('r8',5.949,'K',lambda b:b['R']['sh'])
# ================================================================ 9. two black shapes and a third
KBR2=V_(KGU,hip=(.02,.04,-.40),bend=.34,hp=-.12,HL=(-.02,-.30,.20),HR=(.03,-.27,.16))
V9A=V_(V8R,twist=.10,HR=(-.28,-.06,-.52),HL=(.28,-.10,-.50),bend=.06,hip=(.02,.0,-.03))
V9W=V_(VOW,hip=(-.04,.16,-.14),hyaw=-.36,hroll=0.,twist=-.62,bend=-.12,side=.16,hy=.62,hp=.06,HR=(-.30,.16,.36),fR=(.15,.1,1.),nR=None,eR=(-1.,.3,.5),HL=(.12,-.50,-.22),fL=None,nL=None,FL=(.18,-.30,0),FR=(-.20,.34,0),kR='fist',kL='open')   # everything behind the ear, the free hand aims
V9H=V_(VGU,hip=(.05,-.22,-.60),hyaw=.50,hpit=.12,twist=.44,bend=1.04,side=.10,hy=-.60,hp=-.62,FL=(.24,-.62,0),FR=(-.18,.30,0),fyL=.10,fyR=-.10,fpR=1.05,knL=(.35,-1,.1),knR=(-.25,-1,-.2),HR=(-.10,-.40,-.40),fR=None,nR=None,eR=(-1.,.4,.1),HL=(.26,-.26,-.28),fL=(-.2,-.8,-.3),nL=(-.2,.3,-1.),eL=(1.,.5,.2))
V9F=V_(V9H,hip=(.05,-.22,-.62),bend=1.10,hp=-.70)   # one knee down, the fist in the deck, and he looks up at him
K9A=V_(KNEEL,bend=.72,twist=-.10,hp=-.18,HR=(-.28,-.34,-.50))
K9B=V_(KNEEL,hip=(.02,-.04,-.36),bend=.60,hp=-.20,HL=(.20,-.30,-.26),HR=(-.26,-.28,-.30))
K9C=V_(KGU,hip=(.02,.06,-.30),bend=.32,hp=.02,HL=(-.02,-.32,.08),HR=(.03,-.29,.05))
K9U=V_(KGU,hip=(.02,.14,-.28),bend=.12,hp=-.46,HL=(.08,-.32,.12),HR=(-.10,-.28,.12))
TG9=A([-.38,-.03,.155])
def s9(t,S):   # two black shapes, and a third that stands up behind them
    shoot(S,t,[(6.45,(.10,-3.05,1.02),(-.10,-.05,1.14),56,-4.),(6.84,(.02,-2.95,.90),(-.02,-.05,1.12),56,-2.),(7.05,(-.02,-2.95,.74),(-.06,.05,1.50),64,3.)]);S['ink']=1.;S['lt']=dict(shade='#4a5c92',keyc=lin('#fffaf0')*1.2,rimk=1.5,rim2k=.0);S['keep']='KV'
    vx=float(glide(t,[(6.45,-1.02),(6.62,-1.10),(6.84,-.92),(6.94,-.90),(7.05,-.90)]))
    S['V']=go(put(flow(t,[(6.45,V9A),(6.52,V_(V9A,twist=-.10,HR=(-.28,-.02,-.30))),(6.64,V9W),(6.76,mixp(V9W,V9H,.22)),(6.84,V9H,'i'),(6.91,V9F),(7.05,V9F)]),t,vx,.0,R=VF_,wind=(-.12-.4*pulse(t,6.84,4),.05,.05)))
    fist(S,'V','R',t,6.64,6.84,TG9,D=.0,Tr=9.,Td=.07,arc=(.05,0,.14))
    S['K']=go(put(flow(t,[(6.45,K9A),(6.62,K9B),(6.78,K9C),(6.88,V_(K9C,hip=(.02,.08,-.32),hp=-.10)),(6.98,K9U),(7.05,V_(K9U,hip=(.02,.16,-.30),bend=.10,hp=-.50))]),t,float(glide(t,[(6.45,.96),(6.70,.86),(6.88,.80),(7.05,.88)])),-.05,R=KF_))
    def fx(GK,GV,S):
        v=GV['R']['knuck']
        if 6.76<t<6.86:trail([v+A([-.22*q,0,.70*q*(2-q)]) for q in np.linspace(1,0,14)],.026,WH,.95*(1-sm(t,6.86,6.91)))
        if t>6.84:b=A([-.42,1.05,.02]);shadowarm(b,b+A([-.40,.25,1.5]),b+A([.22,.15,3.05]),eo(t,6.84,7.03,2.),t,.62,(.46,.20),3,1.,roll=-1.)
        heavy(t,6.84,TG9+A([.02,0,-.10]),(0,0,-1),3,34,VIL,floor=0.);cracks((TG9[0],TG9[1],0),.55,sm(t,6.84,6.90),9,77,.020);puffd((-.40,.0,.03),t,6.85,12,.12,.8,1.2,.3,(.3,0,0),13,'rd')
    S['fx']=fx
# ================================================================ 10. we fly back with him
def k10(t):a=max(0.,t-7.25);return A([.60+(0 if a<=0 else .25*min(1,a/.03)+9.6*a*(1-.12*a)),-.03-.35*a,(2.5*a-4.2*a*a) if a>0 else 0.])
KBL=V_(FLY,hip=(0,0,0),hyaw=0.,hpit=.0,bend=1.02,twist=.0,side=.0,hp=-.62,hy=.0,HL=(.22,-.56,.04),HR=(-.22,-.58,-.04),fL=None,fR=None,nL=None,nR=None,kL=RLX,kR=RLX,FL=(.17,-.66,.50),FR=(-.15,-.60,.38),fpL=.5,fpR=.7,knL=(.3,-1,.5),knR=(-.3,-1,.5),eL=(1.,.1,-.3),eR=(-1.,.1,-.3),cen=.95)   # hit in the middle: the hips go first, arms and legs are left behind
KTB=V_(KTM,bend=.94,hp=-.55,HL=(.18,-.40,-.10),HR=(-.18,-.40,-.12),FL=(.14,-.46,.50),FR=(-.14,-.38,.44),twist=.0,side=.0)   # tucked, for the roll
KBL=V_(KJP,bend=.74,hpit=.20,hp=.30,HL=(.44,-.34,.16),HR=(-.44,-.30,.12),fL=(.3,-.6,.6),fR=(-.3,-.6,.6),nL=None,nR=None,kL='open',kR='open',FL=(.20,-.56,.34),FR=(-.18,-.44,.22),eL=(1.,.5,-.1),eR=(-1.,.5,-.1))
jl('K',7.25,(.50,.0,-.16),(.80,.10,.10),(.18,-.10,.22),(-.18,-.10,.22),(0,.10,0),7.,3.)
def doorglass(t):   # the closed door from inside: sun in the wired glass, and a shape in it that gets too big too fast
    X=-1.822;y0,y1,z0,z1=-.44,.44,.95,1.98;q=lambda a,b,c,d,x,col:C.F.put(A([(x,a,c),(x,b,c),(x,b,d),(x,a,d)]),np.r_[lin(col),1.],[(0,1,2),(0,2,3)],0)
    q(y0-.05,y1+.05,z0-.05,z1+.05,X,'#2a1a14');q(y0,y1,z0,z1,X+.003,'#fff6df')
    k=.30+1.35*max(0.,(t-7.58)/.18)**2.2;c=A([.02,1.46]);h_=[(-90,.60),(-62,.44),(-40,.36),(-22,.44),(-9,.60),(-2,.62),(3,.50),(9,.26),(16,.15),(26,.17),(36,.31),(43,.21),(53,.37),(60,.25),(69,.41),(77,.28),(86,.44),(90,.33)];H=h_+[(180-a,b*(1.06 if a<20 else .98)) for a,b in h_[::-1][1:-1]]
    an=np.radians([a for a,_ in H]);rr=A([b for _,b in H]);P=np.stack([c[0]+rr*np.cos(an)*k,c[1]+rr*np.sin(an)*k],1)
    d=P-c;s=np.ones(len(P))
    for i,(l,h) in enumerate(((y0,y1),(z0,z1))):s=np.minimum(s,np.where(d[:,i]>0,(h-c[i])/np.maximum(d[:,i],1e-6),(l-c[i])/np.minimum(d[:,i],-1e-6)))
    P=c+d*np.minimum(1,s)[:,None];n=len(P);C.F.put(np.c_[np.full(n+1,X+.006),np.r_[[c],P]],np.r_[lin('#3a1c22'),1.],[(0,1+i,1+(i+1)%n) for i in range(n)],0)
    for z in np.arange(z0+.10,z1,.14):q(y0,y1,z,z+.010,X+.009,'#8a5a3a')
    for y in np.arange(y0+.08,y1,.14):q(y,y+.010,z0,z1,X+.009,'#8a5a3a')
    q(-.50,.50,.42,.50,X+.012,'#b98a4a');q(-.50,.50,.42,.436,X+.014,'#6b4320')   # the push bar
V10A=V9F;V10B=V_(VRX,FL=(.18,-.36,0),FR=(-.20,.30,0),fyL=.1,fyR=-.5,fpL=0.,fpR=.4,knL=(.3,-1,0),knR=(-.5,-1,0),bend=.34,twist=.40,hyaw=.30,hip=(.03,-.10,-.16),HR=(.0,-.34,-.40),HL=(.30,.04,-.30),hy=-.30,hp=-.24)
V10C=V_(V8R,bend=.0,twist=.16,hp=-.06,hr=.10)
K10B=V_(KGU,hip=(.02,.18,-.24),bend=.04,hp=-.52,HL=(.12,-.34,.04),HR=(-.14,-.30,.04))
K10D=V_(KGU,hip=(.02,.10,-.54),bend=.44,hp=-.16,HL=(-.02,-.26,.22),HR=(.03,-.23,.19),FL=(.24,-.38,0),FR=(-.26,.44,0))
KFA=V_(KBL,bend=.86,hpit=.30,HL=(.40,-.50,.10),HR=(-.36,-.54,.02),FL=(.20,-.66,.30),FR=(-.18,-.56,.12),hp=.36,twist=.14)
KFB=V_(KBL,bend=.30,hpit=.06,twist=-.24,side=.12,HL=(.52,-.12,.24),HR=(-.54,-.06,.10),FL=(.24,-.46,.20),FR=(-.18,-.20,.10),hp=-.20,hy=.20)
KFC=V_(KBL,bend=.52,hpit=.12,twist=.10,side=.05,HL=(.44,-.30,.16),HR=(-.46,-.24,.02),FL=(.20,-.50,.34),FR=(-.18,-.28,.22),hp=.05)
def s10(t,S):
    if t<7.60:   # the camera stays where it is, he does not
        q=k10(t);a=max(0,t-7.25);S['ink']=1.;S['gust']=1.6*pulse(t,7.25,2.)
        shoot(S,t,[(7.05,(3.05,-2.55,.56),(-.40,-.02,1.62),58,4.),(7.25,(2.95,-2.50,.54),(-.14,-.02,1.32),58,2.),(7.33,(3.10,-2.55,.52),(.16,-.02,1.26),59,-9.,'o'),(7.45,(3.45,-2.75,.50),(.62,-.05,1.30),62,-5.),(7.60,(3.50,-2.75,.50),(.72,-.08,1.26),63,-3.)])
        S['V']=go(put(flow(t,[(7.05,V9F),(7.34,V9F),(7.60,V_(V9F,bend=.92,hip=(.05,-.18,-.52),hp=-.60))]),t,-.90,.0,R=VF_,wind=(-.5*pulse(t,7.25,2)-.1,.05,.05)))
        p=flow(t,[(7.05,K10B),(7.15,V_(K10B,hip=(.02,.15,-.36),bend=.16,hp=-.42,HL=(.05,-.30,.16),HR=(-.06,-.27,.15))),(7.25,K10D,'i'),(7.30,KFA,'o'),(7.60,V_(KFA,bend=.70))])
        if a<=0:S['K']=go(put(p,t,.60,-.03,R=KF_,wind=(.05,.05,.03)))
        else:u=sm(t,7.25,7.31);S['K']=put(p,t,q[0],q[1],.80*(1-u)+(.86+q[2])*u,R=RZ(KF_)@RX(-.20*u-2.6*a),wind=(-1.0*u,.05,.1),flo=.4*u,c=(0,0,.80*(1-u)+.95*u))
        def fx(GK,GV,S):
            g=_at('g10',7.249,'K',mid4)+A([-.12,0,.04])
            if t<7.75:
                b=A([-.62,.95,.02]);st=ei(t,7.05,7.25,2.0);re=sm(t,7.42,7.72);shadowarm(b,lp(b+A([-.45,0,2.0]),b+A([.10,0,1.9]),st),lp(b+A([.35,0,3.0]),g+A([-.30,0,.05]),st),1-re,t,.52,(.40,.18),3,1.,roll=-1.)
            impact(g,t,7.25,.60,(1,0,.2),41,VIL);spk(g,t,7.25,46,(1.,0,.4),1.,(3,10),.5,9);ring(g,t,7.25,.8,(1,0,.1),.2,.05);shockwave((.3,0,.03),t,7.25,2.4,.45,.24,WH,1.,40,4);puffd((.7,0,.03),t,7.26,18,.17,1.,2.1,.5,(2.4,0,0),12,'rd');cracks((.38,.0,0),.6,1.,9,5,.018);cracks((-.30,-.02,0),1.1,sm(t,7.25,7.36),13,8,.026);chunk(CH5,t-7.25)
            if t>=7.25:lines(t,(1,0,0),GK['hip'],60,a=.95*(1-.5*sm(t,7.45,7.60)),seed=19,deep=.5)
        S['fx']=fx
    else:   # through the wired glass, over our heads
        a=t-7.76;x=float(kf(t,[(7.60,-4.2),(7.76,-2.15,'l'),(8.2,1.75,'l')]));shoot(S,t,[(7.60,(1.75,-.55,.34),(-1.9,.02,1.12),50,5.),(7.76,(1.70,-.55,.34),(-1.9,.02,1.12),50,5.),(7.90,(1.92,-.57,.30),(-1.2,.0,1.10),54,-6.,'o'),(8.2,(2.05,-.58,.28),(.55,.0,.98),64,-2.)]);S['gz']=0.;S['cool']=0.
        S['K']=put(flow(t,[(7.60,KFA),(7.76,V_(KFA,bend=.70)),(7.90,KFB),(8.06,KFC),(8.2,KTB)]),t,x,.0,1.18+.4*max(0,a)-2.9*max(0,a)**2,R=RZ(KF_)@RX(-.80-3.86*max(0,a))@RY(.30*sm(t,7.76,7.95)*(1-sm(t,8.02,8.2))),wind=(-.9,.05,.1),flo=.4,c=(0,0,.95))
        def fx(GK,GV,S):
            c=A([-1.85,0,1.25])
            for ch in GL6:
                if t>=7.76:C.fr.add(ch.mesh(t-7.76))
            if t>=7.76:C.fr.add(BR6.mesh(t-7.76))
            else:b=Build();W.wdoor(b,-1.88);C.fr.add(b.mesh());doorglass(t)
            impact(c,t,7.76,.5,(1,0,0),61,L_('#e9f7ff'));spk(c,t,7.76,40,(1,0,.2),.9,(3,9),.5,14);lines(t,(1,0,0),c,50,a=.8,seed=80,deep=.3)
        S['fx']=fx
GL6=[Shards(56,3,(-1.8,0,1.40),(.05,.42,.60),(1.,0,.20),4.2),Shards(30,4,(-1.8,0,1.30),(.05,.40,.50),(1.,-.10,.34),5.4,(.04,.16)),Shards(16,5,(-1.8,0,1.1),(.05,.4,.7),(1.,.1,.1),3.2,(.16,.40),m='sdoor')]
BR6=stoneburst(16,7,(-1.8,0,.6),(1.,0,.5),2.8,(.03,.10),(.05,.4,.5),'wood2');CH5=stoneburst(40,13,(-.05,.05,.03),(.4,-.1,1.),3.2,(.03,.14),(.35,.3,.03))
SHOTS=[(0,s1),(1.0,s2),(1.9,s3),(2.75,s4),(3.25,s5),(3.65,s6),(5.0,s7),(5.8,s8),(6.45,s9),(7.05,s10)]
FK['K']+=[(0,'focus'),(.10,'shock'),(.34,'strain'),(1.0,'focus'),(1.20,'shock'),(1.25,'strain'),(2.75,'strain'),(3.25,'focus',(.55,.35)),(3.40,'focus',(-.35,.55)),(3.50,'angry',(-.30,.45)),(3.65,'angry'),(4.30,'yell'),(4.6,'focus'),(5.35,'strain'),(5.62,'angry'),(5.93,'shock'),(6.02,'strain'),(6.45,'angry'),(7.05,'focus'),(7.22,'shock'),(7.36,'strain'),(7.60,'strain')]
FK['V']+=[(0,'yell'),(.40,'smirk'),(1.0,'laugh'),(1.9,'smirk'),(2.75,'smirk'),(3.65,'smirk'),(3.92,'angry'),(4.35,'shock'),(4.50,'strain'),(5.0,'angry'),(5.32,'yell'),(5.8,'smirk'),(6.45,'yell'),(7.05,'yell'),(7.5,'laugh')]
LOOSE=(2.3,2.6,2.8,2.9)   # a hand nobody is holding closed: curled, never flat
def flw(t,K):return flow(t,[(k[0],k[1]) if len(k)<3 or k[2] not in('i','h') else k for k in K])   # every pose on one curve. Only strikes keep their snap
# ================================================================ 11. from the bottom of the stairs, looking up
KFL=V_(FLY,hip=(0,0,0),bend=.44,hpit=.10,twist=.10,side=.10,hp=-.20,hy=.10,HL=(.46,-.16,.20),HR=(-.44,-.20,.14),fL=(.4,-.4,.7),fR=(-.4,-.4,.7),nL=None,nR=None,kL='fist',kR='fist',FL=(.18,-.50,.42),FR=(-.18,-.30,.26),cen=.95)
KTU=V_(KTM,bend=.74,twist=-.10,HL=(.16,-.30,-.06),HR=(-.20,-.26,-.02),FL=(.16,-.42,.46),FR=(-.16,-.16,.34),hp=-.24)
VJM=V_(LEAPE,FL=(.20,-.34,.40),FR=(-.18,.30,.24),fpL=.3,fpR=.9,HL=(.52,.0,.12),HR=(-.52,.04,.16),fR=None,fL=None,nR=None,kL='fist',kR='fist',eR=(-.8,.6,.1),twist=.1,bend=.20,hp=-.05)
KSK=V_(LAND,hip=(0,.10,-.50),bend=.60,hp=-.02,hy=.0,HL=(.36,-.14,-.30),HR=(-.30,-.40,-.44),kR='claw',kL=LOOSE,FL=(.22,-.36,0),FR=(-.24,.34,0))
KJ0=V_(LAND,hip=(0,.12,-.46),bend=.72,hp=.06,HL=(.34,.16,-.36),HR=(-.34,.16,-.36))
KJ1=V_(FLY,hip=(0,0,0),hyaw=0.,hpit=-.10,bend=.06,twist=.06,side=.0,hp=.02,hy=.0,HL=(.42,-.30,.24),HR=(-.42,-.24,.20),fL=None,fR=None,nL=None,nR=None,kL='fist',kR='fist',FL=(.14,-.22,.02),FR=(-.13,-.02,-.02),fpL=.9,fpR=1.,knL=(.3,-1,.2),knR=(-.3,-1,.1),eL=(1.,.4,-.2),eR=(-1.,.4,-.2),cen=.95)
T11=8.98
def k11(t):   # hips: roll along the landing, skid, then a real jump: 9.8 m/s2 all the way down
    if t<8.98:return kf(t,[(8.2,(-1.15,.0,.62)),(8.40,(-.35,.0,.40)),(8.56,(.10,.0,.46)),(8.72,(.32,.0,.46),'o'),(8.98,(.40,.0,.74),'a')])
    a=t-8.98;return A([.40+3.9*a,-.22*a,.74+2.75*a-4.9*a*a])
KRE=V_(KTB,bend=.70,FL=(.20,-.40,.42),FR=(-.22,.10,.42),HL=(.34,-.20,-.10),HR=(-.32,-.36,-.20));K11=[(8.62,KRE),(8.76,KSK),(8.90,KJ0),(8.98,V_(KJ0,hip=(0,.0,-.16),bend=.30,HL=(.40,-.20,.0),HR=(-.40,-.20,.0),fpL=.6,fpR=.7),'s'),(9.14,KJ1,'o'),(9.44,V_(KTU,bend=.52,HL=(.30,-.26,.02),HR=(-.32,-.10,.0))),(9.7,V_(KTU,bend=.34,HL=(.10,-.48,-.16),HR=(-.36,.05,.10),FL=(.18,-.40,.26),FR=(-.18,-.02,.16)))]
def s11(t,S):   # he uses the throw: rolls, looks back, jumps
    shoot(S,t,[(8.2,(3.35,-.42,.62),(-.50,.0,.52),50,-6.),(8.72,(3.55,-.42,.50),(-.55,.0,.66),48,-2.),(9.06,(4.25,-.44,-.30),(.35,.0,.70),52,3.),(9.7,(5.05,-.52,-1.18),(2.75,-.10,.35),62,8.)]);S['ink']=0.;S['gz']=0.;S['cool']=.0;S['ground']='K' if 8.62<t<8.96 else ''
    x,y,z=k11(t)
    if t<8.62:th=float(kf(t,[(8.2,-1.0-3.4*.44),(8.52,-2*pi+.30,'l'),(8.62,-2*pi+.02,'o')]));S['K']=put(flw(t,[(8.2,KTB),(8.44,KTB),(8.62,V_(KTB,bend=.70,FL=(.20,-.40,.42),FR=(-.22,.10,.42),HL=(.34,-.20,-.10),HR=(-.32,-.36,-.20)))]),t,x,y,z,R=RZ(KF_)@RX(th),wind=(-.35,.05,.2),flo=.3,c=(0,0,.93))
    elif t<8.98:
        q0=put(KRE,8.62,*k11(8.62),R=RZ(KF_)@RX(-2*pi+.02),c=(0,0,.93));q1=put(KRE,8.62,x,y,0.,R=KF_+.05);d0=wb('K',q0)['hip']-wb('K',q1)['hip']   # out of the roll without a jump
        q=put(flw(t,K11),t,x,y,0.,R=KF_+.05,wind=(.35*(1-sm(t,8.7,8.85))+.04,.05,.05));q['xf']=(q['xf'][0],q['xf'][1]+d0*(1-sm(t,8.62,8.76)));S['K']=go(q) if t>8.76 else q
        if t<8.84:h=wb('K',S['K'])['R']['h'];hit_(S['K'],'K','R',A([h[0]-.05,h[1],.06]),1-sm(t,8.76,8.84))
    else:
        tw=sm(t,9.16,9.62);S['K']=put(flw(t,K11),t,x,y,z,R=RZ(KF_+.05+2.35*tw)@RX(-.16*sm(t,8.98,9.12)*(1-tw)+.06*tw),wind=(-.30,.05,.12+.5*sm(t,9.25,9.7)),flo=.3*sm(t,8.98,9.1),c=(0,0,.74));S['live']['K']=('air',.45*sm(t,9.05,9.2))
    if t>=8.46:
        vx=float(kf(t,[(8.46,-3.5),(9.22,.36,'l'),(9.7,2.05,'l')]));a=t-9.22;ph=(t-8.46)*12.2
        S['V']=put(run(ph,.80) if t<9.16 else flw(t,[(9.16,run(.70*12.2,.80)),(9.34,V_(VJM,HR=(-.42,.16,.22),kR='fist',twist=-.50,HL=(.20,-.46,.10)),'o'),(9.7,V_(VJM,HR=(-.38,.10,.30),kR='fist',twist=-.60,HL=(.16,-.50,.06),bend=.30))]),t,vx,.06,0. if a<0 else 2.6*a-4.9*a*a,R=VF_,wind=(-.5,.05,.12),flo=.3)
    S['lt']=dict(keyc=lin('#ffd2a4')*.95,shade='#a05a34',rimc='#fff3d8',rimk=1.3)
    def fx(GK,GV,S):
        for ch in GL6:C.fr.add(ch.mesh(t-7.76))
        C.fr.add(BR6.mesh(t-7.76));skid((.05,-.05),(GK['L']['sole'][0],GK['R']['sole'][0]) if t<8.98 else (.42,.30),(GK['L']['sole'][1],GK['R']['sole'][1]) if t<8.98 else (-.2,.2),8.58,8.80,t,'#ffe3c2') if 8.58<t<8.97 else None
        puffd((-.60,.0,.03),t,8.28,9,.11,.6,.9,.2,(1.4,0,0),5,'sd');puffd((.20,.0,.03),t,8.62,12,.12,.7,1.,.2,(1.4,0,0),6,'sd');puffd((.36,.0,.03),t,8.99,12,.13,.7,1.2,.3,(-.9,0,0),7,'sd');puffd((.30,.06,.03),t,9.22,9,.11,.6,1.,.25,(-.9,0,0),8,'sd')
        if t>9.0:lines(t,(.8,0,-.6),A([x,0,z]),34,a=.55*sm(t,9.05,9.3),seed=88,deep=.2)
    S['fx']=fx
# ================================================================ 12. straight down: the rail
KVB=V_(FLY,hip=(0,0,0),hyaw=0.,hpit=.10,bend=.40,twist=-.20,side=-.55,hp=-.10,hy=-.30,HL=(.26,-.16,-.52),fL=(.1,-.2,-1.),nL=(.1,1.,0),kL='claw',HR=(-.46,-.10,.22),fR=(-.4,-.4,.7),kR='fist',FL=(.20,-.62,.60),FR=(-.10,-.70,.52),fpL=.5,fpR=.6,knL=(.3,-1,.6),knR=(-.3,-1,.6),eL=(.7,.9,.1),eR=(-1.,.3,.1),cen=.95)
# low sideways brake: he slides with his left side first, one leg long in front, the bare hand on the ground behind
KAK=P(hip=(-.06,.06,-.52),hyaw=0.,bend=.34,twist=.10,side=.42,hp=-.02,hy=.95,FL=(.66,-.06,0),FR=(-.24,.02,0),fyL=.75,fyR=-.35,fpL=-.08,fpR=.0,knL=(.5,-1,.3),knR=(-.6,-1,0),HL=(.42,-.22,.02),HR=(-.40,-.10,-.50),fL=(.5,-.5,.5),kL='fist',fR=(-.2,-.2,-1.),kR='claw',eL=(.7,.7,-.4),eR=(-.9,.5,.1))
def s12(t,S):   # from the lower landing: one hand on the rail, the legs go over
    z1=W.SZ1;S['bend']=eo(t,10.0,10.12,2.)*(1-.12*math.exp(-max(0,t-10.12)*9)*math.sin(max(0,t-10.12)*50)) if t>10.0 else 0.;S['shake']=pulse(t,10.02,5)*math.sin(t*90);S['door']=1.35*bk(t,10.50,10.68) if t>10.50 else 0.;S['cool']=float(sm(t,10.2,10.8))*.5;S['gz']=z1
    a=t-9.7;pos=A(kf(t,[(9.7,(3.20,-.16,.02)),(10.0,(4.16,-.44,-.42),'l'),(10.16,(4.62,-.84,-.36)),(10.44,(5.45,-1.16,z1+.42),'l'),(10.66,(6.55,-1.06,z1+.44),'l'),(10.80,(7.35,-.70,z1+.46),'l')]))
    shoot(S,t,[(9.7,(6.05,-2.15,-1.10),(3.45,-.35,-.20),50,-6.),(10.02,(6.00,-2.20,-1.16),(4.20,-.60,-.36),52,4.,'o'),(10.16,(5.96,-2.40,-1.18),(4.60,-.84,-.14),64,2.),(10.44,(5.50,-2.52,-1.15),(5.45,-1.10,-1.05),66,-4.),(10.8,(5.00,-2.44,-1.10),(7.10,-.72,-1.05),54,-9.)])
    yaw=float(kf(t,[(9.7,KF_+2.10),(10.0,KF_+1.75),(10.16,KF_+2.5),(10.44,KF_+pi+.75),(10.8,KF_+pi+1.10)]))
    p=put(flw(t,[(9.7,V_(KTU,bend=.34,HL=(.10,-.48,-.16),HR=(-.36,.05,.10),FL=(.18,-.40,.26),FR=(-.18,-.02,.16))),(10.0,V_(KVB,side=-.30,FL=(.20,-.44,.30),FR=(-.16,-.30,.22)),'o'),(10.16,KVB,'o'),(10.36,V_(KAK,hip=(0,.0,-.30))),(10.48,KAK,'o'),(10.8,V_(KAK,bend=.50,hip=(-.04,.06,-.56)))]),t,*pos,R=yaw,wind=(-.55,.05,.12),flo=.35,c=(0,0,lp(.80,.44,sm(t,10.2,10.44))))
    grip=A([4.40,-.82,z1+.93-.24*S['bend']]);k=win(t,9.90,10.0,10.16,10.28)
    if k>0:hit_(p,'K','L',grip+A([0,0,.02]),k)
    if t>10.40:h=wb('K',p)['R']['h'];hit_(p,'K','R',A([h[0],h[1],z1+.06]),sm(t,10.40,10.48))
    S['K']=p
    if t>9.7:
        b_=t-9.7;S['V']=put(flw(t,[(9.7,V_(VJM,HR=(-.38,.10,.30),kR='fist',twist=-.60,HL=(.16,-.50,.06),bend=.30)),(10.0,V_(VJM,HR=(-.10,-.52,-.10),kR='fist',twist=.50,bend=.50),'i'),(10.30,V_(LAND,hip=(0,.02,-.30))),(10.42,LAND,'o'),(10.8,V_(LAND,hip=(0,.02,-.36),bend=.40))]),t,*kf(t,[(9.7,(1.55,.20,-.25)),(10.32,(3.75,.20,z1),'a'),(10.8,(3.85,.2,z1))]),R=VF_,wind=(-.3,.05,.2),flo=.3)
    def fx(GK,GV,S):
        impact(grip+A([0,0,.06]),t,10.0,.24,(0,0,1),101,L_('#FFB347'));spk(grip,t,10.0,26,(.4,-.6,.5),.9,(1,5),.4,17)
        if t>=10.44:puffd((5.3,-1.1,z1+.03),t,10.44,14,.13,.7,1.,.18,(2.4,0,0),6,'sd',z1);skid((5.3,5.1),(GK['L']['sole'][0],GK['R']['sole'][0]),(GK['L']['sole'][1],GK['R']['sole'][1]),10.44,10.62,t,'#ffe3c2',z1+.013)
        puffd((3.75,.2,z1+.03),t,10.32,10,.12,.7,1.1,.2,(0,0,0),9,'sd',z1)
        if t>=10.56:C.F.put(A([(W.SEX+.1,-.95,z1+.02),(W.SEX+.1,.95,z1+.02),(W.SEX-1.9,.75,z1+.02),(W.SEX-1.9,-1.35,z1+.02)]),np.r_[lin('#9dbbdc'),.85*sm(t,10.56,10.72)],[(0,1,2),(0,2,3)],0)
        chunk(CR12,t-10.02)
    S['fx']=fx
CR12=stoneburst(16,44,(4.35,-.82,-.85),(.2,-.6,.5),1.8,(.01,.04),(.3,.03,.03),'rust')
# ================================================================ TUNNEL
def dark(S,**k):S['lt']={**DARK,**k}
def doorlight(a=1.):   # the doors he came through, bright behind him
    x=8.86;C.F.put(A([(x,-1.,0),(x,1.,0),(x,1.,2.25),(x,-1.,2.25)]),np.r_[lin('#ffe9c4'),1.],[(0,1,2),(0,2,3),(2,1,0),(3,2,0)],0);C.F.put(A([(x,-1.05,.014),(x,1.05,.014),(x-5.6,2.0,.014),(x-5.6,-2.0,.014)]),np.r_[lin('#ffd9a0')*.34*a,1.],[(0,1,2),(0,2,3),(2,1,0),(3,2,0)],1)
def gratelight(a=1.):   # daylight through the bars, a pale pool on the floor. The beam stands behind the people: never a pane of glass across a face
    g=A([W.USK[0],W.USK[1],3.5]);v_=g-A([0,0,2.2])-C.cam['pos'];a_=a*(sm(math.hypot(v_[0],v_[1])/np.linalg.norm(v_),.45,.85));v_=v_*A([1,1,0]);v_=nz(v_)*min(.85,np.linalg.norm(v_));shaft(g+v_*.75,A([g[0]+.10,g[1],.02])+v_,.62,.98,'#9db6da',.075*a_);disc_((g[0]+.10,g[1],.016),.98,.80,lin('#a9bedb'),.45*a)
def s13(t,S):   # the brake, the turn, the stance
    xk=float(kf(t,[(10.8,7.2),(11.62,2.10,'o'),(12.6,1.55)]));tu=sm(t,11.42,11.76);yaw=KF_+pi/2*0+(pi+.10-KF_-2*pi*0)*(1-tu) if 0 else float(kf(t,[(10.8,pi+.05),(11.40,pi-.05),(11.78,3*pi/2+.12,'o')]))
    S['cam']=(A([float(kf(t,[(10.8,4.9),(11.62,-.10,'o'),(12.6,-.36)])),float(kf(t,[(10.8,-.62),(11.62,-.52),(12.6,-.34)])),float(kf(t,[(10.8,.30),(11.62,.20),(12.6,.34)]))]),A([float(xk),-.02,float(kf(t,[(10.8,.55),(11.60,.72),(12.0,1.02),(12.6,1.12)]))]),float(kf(t,[(10.8,54),(11.62,50),(12.6,44)])));S['roll']=float(kf(t,[(10.8,-9.),(11.62,-3.),(11.8,3.,'o'),(12.6,0.)]));S['keep']='K'
    k=sm(t,10.9,11.9);dark(S,rim=nz(A([.92,.12,.35])),rimc='#ffe2b0',rimk=1.8,key=nz(A([-.62,-.35,.55])),keyc=lin('#a9bddc')*(.80-.12*k),shade='#3a4867');S['ground']='K'
    p=flw(t,[(10.8,KAK),(11.10,V_(KAK,side=.52,bend=.44,HL=(.40,-.16,.10))),(11.38,V_(KAK,side=.34,hip=(-.02,.08,-.48))),(11.62,V_(LAND,hip=(0,.10,-.44),hp=-.10,HL=(.38,-.10,-.10),HR=(-.34,.02,-.20))),(11.80,V_(GDL,hip=(0,.08,-.40),bend=.46,hp=.0,HL=(.32,-.18,-.24),HR=(-.32,-.04,-.24)),'o'),(12.12,V_(GD,hip=(.02,.0,-.10),bend=.06,hp=.02,side=.05,hr=.10,HL=(.26,-.16,-.34),HR=(-.26,-.08,-.38),kR=LOOSE)),(12.36,V_(GD,hip=(-.02,-.02,-.14),bend=.10,hr=-.08,HL=(.22,-.38,-.20),HR=(-.24,-.12,-.32),kR=LOOSE),'o'),(12.6,V_(GDL,hip=(0,.0,-.18),bend=.20,HL=(.22,-.36,-.18)))])
    S['K']=put(p,t,xk,.0,R=yaw,wind=(.60*(1-sm(t,11.3,11.8))+.02-.6*pulse(t,11.72,5),.25*pulse(t,11.60,4)+.04,.03),flo=.25*(1-sm(t,11.4,11.9)))
    if t>11.66:S['K']=go(S['K'])
    if t<11.52:h=wb('K',S['K'])['R']['h'];hit_(S['K'],'K','R',A([h[0],h[1],.06]),1-sm(t,11.36,11.50))
    S['live']['K']=('guard',.8*sm(t,11.95,12.2))
    def fx(GK,GV,S):
        doorlight(1.);x2=lambda q:float(kf(q,[(10.8,7.2),(11.62,2.10,'o'),(12.6,1.55)]))
        skid((7.6,7.4),(min(7.5,GK['L']['sole'][0]),min(7.5,GK['R']['sole'][0])) if t<11.55 else (1.55,2.40),(-.02,.06),10.5,10.9,t,'#dfe8f3',w=.022)
        if t<11.62:stream((GK['L']['sole'][0]+.05,GK['L']['sole'][1],.03),(.9,-.2,.5),t,34,(1,3.6),.6,.4,5,.008,SPK)
        for i,q in enumerate((10.86,10.98,11.10,11.22,11.34,11.46,11.58)):puffd((x2(q)+.10,.02,.03),t,q,6,.085,.5,.8,.14,(-1.2,0,0),60+i,'ud')
        if t<11.6:lines(t,(1,0,0),GK['ch'],36,a=.6*(1-sm(t,11.2,11.6)),seed=5,deep=.2)
    S['fx']=fx
# ================================================================ 14. two small shapes in a very big dark
def s14(t,S):
    S['cam']=(A([float(kf(t,[(12.6,-.18),(13.4,.10)])),-7.3,.62]),A([0,4.,1.95]),62);S['ground']='K'+('V' if t>=12.70 else '');dark(S,fog=(9,34,.5),shade='#3c4a6a')
    z=max(0.,1.9*(1-((t-12.42)/.28)**2)) if t<12.70 else 0.;S['live']['K']=('guard',1.)
    S['V']=put(flw(t,[(12.6,VJM),(12.70,V_(LAND,hip=(0,.02,-.30))),(12.84,LAND,'o'),(13.12,V_(LAND,hip=(0,.02,-.40))),(13.4,V_(VST,bend=.14))]),t,-1.55,0,z,R=VF_,wind=(-.04,.05,.5*(1-sm(t,12.7,13.0))+.02),flo=.3*(1-sm(t,12.7,13.)))
    S['K']=go(put(flw(t,[(12.6,V_(GDL,hip=(0,.0,-.18),bend=.20,HL=(.22,-.36,-.18))),(12.86,V_(GDL,hip=(0,.04,-.30),bend=.34)),(13.04,V_(GDL,hip=(.04,.0,-.14),bend=.10,HL=(.12,-.54,-.04),kL=PALM,fL=(0,-.7,.5),nL=(0,.4,1.)),'o'),(13.24,V_(GDL,hip=(.04,.0,-.16),bend=.12,HL=(.12,-.44,.06),kL=RLX,fL=(0,-.3,1.),nL=(0,1.,.2))),(13.4,V_(GDL,hip=(.02,.0,-.16),bend=.12,HL=(.12,-.42,.06),kL=RLX,fL=(0,-.3,1.),nL=(0,1.,.2)))]),t,1.55,0,R=KF_))
    def fx(GK,GV,S):gratelight(1.3);puffd((-1.55,.0,.03),t,12.70,16,.16,.9,1.6,.25,(0,0,0),7,'ud');[shaft((x,18.,3.0),(x*.6,2.,.1),.8,1.8,'#c5d8ee',.05) for x in(-4.6,.9,6.2)]
    S['fx']=fx
# ================================================================ 15. half his face
def s15(t,S):
    shoot(S,t,[(13.4,(.30,-.46,1.16),(1.50,.0,1.20),46,-4.),(14.3,(.42,-.40,1.17),(1.50,.0,1.22),43,-3.)]);S['live']['K']=('guard',.7);S['ground']='K';dark(S,key=nz(A([-.2,.95,.45])),keyc=lin('#cfe0f7')*.95,shade='#27344f',rimk=.9)
    tap=lambda q:math.exp(-((t-q)/.045)**2);d=.06*(1-min(1,tap(13.98)));p=flw(t,[(13.4,GDL),(13.80,V_(KTP,hip=(0,-.02,-.22),bend=.24),'o'),(14.12,V_(KTP,hip=(0,-.02,-.22),bend=.24)),(14.3,GDL)]);p['HL']=A(p['HL'])+A([0,0,d+.02]);p['HR']=A(p['HR'])+A([0,0,.02]);S['K']=put(p,t,1.55,.0,R=KF_)
    S['fx']=lambda GK,GV,S:[shaft((x,18.,3.0),(x*.6,2.,.1),.8,1.8,'#c5d8ee',.05) for x in(-4.6,.9,6.2)] and None
# ================================================================ 16. long shot: round them once, and wait
TG16=A([.03,-.14,1.38])
def s16(t,S):   # he parries, springs back, and both wait for a blow that does not come
    shoot(S,t,[(14.3,(-3.05,-1.95,1.42),(-.30,.0,1.12),50,5.),(14.84,(-.95,-2.45,1.20),(-.10,.0,1.14),50,1.),(15.0,(-.45,-2.40,1.12),(-.02,.0,1.18),50,0.),(15.10,(-.30,-2.40,1.06),(.02,.0,1.16),50,-4.,'o'),(15.70,(.35,-2.60,.34),(.10,.0,.86),52,1.),(16.6,(.62,-2.50,.26),(.10,.0,.84),50,2.)]);S['keep']='KV';S['fill']=.80;dark(S,keyc=lin('#a3b6d6')*.80)
    x=float(kf(t,[(14.3,-2.6),(14.80,-1.24,'l'),(15.0,-.85,'o'),(15.5,-.74),(16.6,-.70)]));ph=(t-14.3)*12.4+.6;SNP=V_(VTA,HR=(-.28,-.34,-.20),fR=(-.1,-.7,.7),nR=(.6,-.3,.6),kR=(1.4,.5,1.8,2.0),eR=(-1.,.1,-.5),twist=.12,hp=-.06)
    v=run(ph,.62) if t<14.70 else flw(t,[(14.70,run(.40*12.4+.6,.62)),(14.82,VCL),(15.0,VCC,'i'),(15.07,V_(VCD,side=.12)),(15.16,V_(VCD,side=.14,twist=.62)),(15.36,VCB),(15.62,V_(VTA,HR=(-.24,-.28,-.26),hp=-.16,twist=.06)),(15.80,SNP,'o'),(15.86,V_(SNP,HR=(-.28,-.42,-.26),kR=(1.9,1.9,1.9,2.0),hp=.04),'o'),(16.08,V_(SNP,HR=(-.27,-.30,-.18),hp=.02)),(16.20,V_(SNP,HR=(-.27,-.47,-.26),kR=(1.9,1.9,1.9,2.0),bend=.16,hp=.10),'o'),(16.42,V_(SNP,HR=(-.20,-.40,-.24),kR=(1.9,1.9,1.9,2.0),bend=.16,hp=.30,hy=-.30)),(16.6,V_(VST,HR=(-.22,-.34,-.16),hp=.24,hy=-.20))]);S['V']=put(v,t,x,0,R=VF_,wind=(-.55*(1-sm(t,14.8,15.2))-.03,.05,.03),flo=.25*(1-sm(t,14.8,15.1)))
    if t>=14.70:S['V']=go(S['V'])
    kx=float(kf(t,[(14.3,.62),(14.90,.52),(15.12,.50),(15.46,1.02,'o'),(16.6,.98)]));lo=V_(GDL,hip=(0,.06,-.34),bend=.40,HL=(.24,-.32,-.20),HR=(-.24,-.26,-.18))
    S['K']=go(put(flw(t,[(14.3,GDL),(14.80,V_(GDL,bend=.36)),(14.94,V_(KPA,HL=(.16,-.34,-.06),twist=-.10),'o'),(15.0,V_(KPA,HL=(.12,-.40,.06)),'i'),(15.12,KPA,'o'),(15.28,V_(KPA,bend=.06,hip=(.02,.14,-.14),HL=(.20,-.34,.02))),(15.48,V_(lo,hip=(0,.08,-.42)),'o'),(15.74,V_(lo,hy=.62,hp=.24,twist=.10)),(16.02,V_(lo,hy=-.66,hp=.26,twist=-.22)),(16.30,V_(lo,hy=.10,hp=.12,hip=(0,.02,-.24),bend=.24)),(16.6,V_(GDL,hy=.05,hp=-.02,hip=(0,.0,-.14),bend=.12))]),t,kx,0,R=KF_));S['live']['K']=('guard',.6*sm(t,15.4,15.8)+.4*(1-sm(t,14.7,14.9)))
    fist(S,'V','R',t,14.82,15.0,TG16,D=.12,Tr=.26,Td=.09)
    b=wb('V',S['V']);w_=b['R']['h']-nz(b['R']['h']-b['R']['el'])*.05;hit_(S['K'],'K','L',w_+A([.045,.03,-.03]),win(t,14.92,15.0,15.08,15.24))
    def fx(GK,GV,S):
        v=GV['R']['knuck'];c=GK['L']['palm'];gratelight(.8*sm(t,14.3,15.0))
        if 14.86<t<15.06:trail([v+A([-.60*q,.0,-.05*q]) for q in np.linspace(1,0,12)],.016,WH,.9*(1-sm(t,15.0,15.06)))
        impact(_at('g16',15.001,'K',lambda b:b['L']['h']),t,15.0,.24,(0,0,1),71,SLA);spk(_at('g16',15.001,'K',lambda b:b['L']['h']),t,15.0,18,(.1,-.4,1),.8,(1.5,4),.3,21,.008);puffd((.7,.0,.03),t,15.02,8,.10,.6,.9,.16,(.4,0,0),4,'ud');puffd((1.05,.0,.03),t,15.44,9,.10,.6,1.,.16,(.8,0,0),5,'ud')
        for t0 in(15.86,16.20):
            a=t-t0
            if 0<=a<.16:h=GV['R']['h']+A([.03,-.04,.03]);darts(np.repeat(h[None],7,0)+A([[math.cos(q)*.10,-.02,math.sin(q)*.10] for q in np.linspace(.2,2.9,7)])*(.6+a*5),A([[math.cos(q),0,math.sin(q)] for q in np.linspace(.2,2.9,7)]),np.full(7,.06*(1-a/.16)),np.full(7,.007),WH,1.,0,.3)
    S['fx']=fx
KPA=V_(GD,hip=(.02,.02,-.26),bend=.20,twist=-.34,hyaw=-.10,hy=.38,HL=(.10,-.38,.14),fL=(-.2,-.2,1.),nL=(-.3,-.9,.1),kL='fist',HR=(-.16,-.26,-.08),eL=(.9,.2,-.7))
# ================================================================ 17, 18, 19. he looks for it
def vq(t):return flw(t,[(16.6,V_(VST,hip=(.02,-.02,-.08),bend=.08,HR=(-.24,-.30,-.24),hy=-.05)),(17.06,V_(VST,hip=(.02,-.02,-.08),bend=.08,HR=(-.24,-.30,-.24),hy=-.05)),(17.30,V_(VST,hip=(.02,-.02,-.10),bend=.16,HR=(-.22,-.32,-.26),hy=-.02,hp=.17),'o'),(17.6,V_(VST,hip=(.02,-.02,-.10),bend=.16,HR=(-.20,-.36,-.22),hy=-.02,hp=.19)),(18.3,V_(VST,hip=(.02,-.02,-.10),bend=.10,HL=(.30,-.06,-.42),HR=(-.30,-.08,-.40),kL=LOOSE,kR=LOOSE,hy=.0,hp=.10)),(18.50,V_(VST,hip=(.02,.02,-.08),bend=-.06,HL=(.34,-.04,-.36),HR=(-.34,-.06,-.34),kL=LOOSE,kR=LOOSE,hy=.06,hp=-.86),'o'),(18.72,V_(VST,hip=(.02,.02,-.08),bend=-.04,HL=(.34,-.04,-.36),HR=(-.34,-.06,-.34),kL=LOOSE,kR=LOOSE,hy=-.26,hp=-.80)),(18.90,V_(VST,hip=(.02,-.04,-.16),bend=.20,HL=(.26,-.24,-.24),HR=(-.26,-.24,-.24),kL=FS,kR=FS,hy=-.10,hp=.06),'o'),(19.05,V_(VST,hip=(.02,-.04,-.18),bend=.22,HL=(.22,-.30,-.14),HR=(-.24,-.28,-.12),kL=FS,kR=FS,hy=.0,hp=.0))])
def s17(t,S):
    S['V']=put(vq(t),t,-.62,0,R=VF_,wind=(-.04-.2*pulse(t,17.2,4),.04,.02));S['live']['V']=('guard',.35);S['ground']='V';dark(S,key=nz(A([.62,-.62,.42])),keyc=lin('#b9cbe6')*.80)
    e=A([-.50,-.06,1.49]);d=float(kf(t,[(16.6,1.35),(17.6,.98)]));S['cam']=(e+nz(A([.95,-.30,.07]))*d,e-A([0,0,.0+.03*sm(t,17.1,17.4)]),38);S['roll']=float(kf(t,[(16.6,0.),(17.6,-5.)]));S['fx']=lambda GK,GV,S:None
def s18(t,S):   # his own eyes
    S['hide']='V';S['V']=put(V_(vq(t),hp=.0,hy=.0,bend=.20),t,-.62,0,R=VF_,wind=(-.02,.02,.01));b=wb('V',S['V']);e=b['hc']+A([.12,0,.03]);h=e+A([.44,-.06+.05*math.sin(t*3),-.30]);S['V']['HL']=A([.30,.05,-.40]);k=sm(t,17.55,17.80);reach(S['V'],'R',lp(e+A([.30,-.30,-.62]),h,k));a=pi*sm(t,17.80,18.12);aim(S['V'],'R',(.55,.45,.35),(math.sin(a)*-.6,math.sin(a)*.5,-math.cos(a)));u_=sm(t,18.10,18.26);S['V']['kR']=tuple(lp(a_,4.2,u_) for a_ in(.25,.22,.22,.28))   # nothing there. The hand closes on it
    S['cam']=(e+A([.02,.0,.0]),e+A([.72,-.02-.10*math.sin((t-17.6)*3.),-.66]),66);S['roll']=float(kf(t,[(17.6,-4.),(18.3,5.)]));S['shk']=.35;dark(S,keyc=lin('#b9cbe6')*.85);S['fx']=lambda GK,GV,S:None
def s19(t,S):   # from right under the bars: he looks up for the sun
    shoot(S,t,[(18.3,(.50,-.16,3.10),(-.60,.0,1.40),44,-12.),(19.05,(.40,-.20,2.78),(-.60,-.02,1.40),44,-2.)]);S['V']=put(vq(t),t,-.62,0,R=VF_,wind=(-.04,.04,.02));S['live']['V']=('guard',.5);S['ground']='V';dark(S,rimk=1.2,keyc=lin('#dbe8fb')*1.0,key=nz(A([.15,.25,1.])));S['fx']=lambda GK,GV,S:gratelight(.9)
# ================================================================ 20. long shot: jab, cross, liver
KLV=V_(LGH,FL=(.22,-.54,0),HL=(.00,-.48,-.16),twist=-.62,hyaw=-.60,hip=(-.03,-.20,-.36),bend=.38,fpL=.85,fyL=-.45,HR=(-.13,-.20,.08));KRC=V_(RXH,HR=(-.08,-.58,.10))
KGR=V_(GD,hip=(.02,.03,-.20),hyaw=-.24,twist=-.14,bend=.22,hy=.36,HL=(.10,-.35,.0),HR=(-.13,-.20,.02),fyR=-.7,fpR=.12)
KJL=V_(KGR,hip=(-.01,.08,-.22),hyaw=-.14,twist=-.02,HL=(.12,-.24,.0),hy=.14)
KCL=V_(KGR,hip=(-.03,.11,-.26),hyaw=-.42,twist=-.36,hy=.72,bend=.26,HR=(-.18,-.12,.0),eR=(-.7,.75,-.55),HL=(.10,-.42,.02))
KCC=V_(KGR,hip=(.03,-.17,-.24),hyaw=.50,twist=.46,hy=-.80,hp=-.16,bend=.28,HL=(.15,-.20,.04),HR=(-.10,-.52,.06),fR=None,nR=None,eR=(-1.,.2,-.35),fpR=.92,fyR=-.10,knR=(-.1,-1.,0))
KCD=V_(KCC,hip=(.03,-.22,-.25),hyaw=.58,twist=.54)
KLL=V_(LGW,hip=(.06,.03,-.46),bend=.56,twist=.50,hyaw=.34,hy=-.60,hp=-.36,side=.12,HL=(.26,-.02,-.34),HR=(-.13,-.22,.06))
KLD=V_(KLV,twist=-.72,hyaw=-.70,hip=(-.03,-.24,-.34))
VO1=V_(VUP,HL=(.26,-.30,.24),HR=(-.12,-.24,.10),hp=-.12,bend=-.08,hip=(.02,.12,-.18),twist=.14)
VO3=V_(VUP,HL=(.18,-.12,.12),HR=(-.26,-.14,.06),twist=.44,hyaw=.16,hp=-.10,hr=.16,bend=.0,hip=(.02,.14,-.20))
VKN=V_(KNEEL,hip=(0,.06,-.50),bend=.66,side=-.14,hp=-.06,HL=(.18,-.26,-.26),HR=(-.20,-.26,-.30),kL=LOOSE,kR=LOOSE,FL=(.20,-.30,0),FR=(-.20,.36,0))
jl('V',19.40,(-.24,.08,.10),(-.46,.16,.14),(.08,.14,.12),(-.06,.12,.08),(0,.07,-.03),10.,6.)
jl('V',19.90,(-.14,.18,.30),(-.30,.44,.28),(.10,.08,-.04),(-.12,.10,-.08),(0,.09,-.03),9.,5.)
jl('V',20.45,(.40,-.30,.18),(.40,.12,-.20),(.14,.08,.14),(-.12,.12,.16),(0,.05,-.03),7.,3.6)
KJ2=V_(KJB,hip=(.0,-.14,-.18),bend=.16,HL=(.06,-.58,.10),FL=(.18,-.42,0),FR=(-.20,.22,0));KR2=V_(KRC,hip=(.03,-.18,-.19),bend=.18,FL=(.20,-.36,0),FR=(-.20,.16,0))
VU2=V_(VUP,HL=(-.02,-.36,.06),HR=(.04,-.32,.0))
gd_=lambda b:(b['L']['h']+b['R']['h'])/2
TG20=(lambda:_at('t20a',19.399,'V',gd_)+A([.10,-.02,.0]),lambda:_at('t20b',19.899,'V',gd_)+A([.025,-.02,.03]),lambda:_at('t20c',20.449,'V',lambda b:b['pt'][3]+b['CM']@A([-.04,-.15,-.02]))+A([.085,-.01,0]))
def s20(t,S):
    az=float(kf(t,[(19.05,.95),(19.40,.72),(19.90,.10),(20.45,-.50),(21.2,-.86)]));r=float(kf(t,[(19.05,2.5),(19.9,2.45),(20.45,2.30),(21.2,2.45)]));kk=.10*(pulse(t,19.40,9)*.6+pulse(t,19.90,9)*.8+pulse(t,20.45,8)*1.4)
    vx=float(kf(t,[(19.05,-.62),(19.40,-.62),(19.55,-.76,'o'),(19.90,-.78),(20.06,-.96,'o'),(20.45,-.98),(20.75,-1.36,'o'),(21.2,-1.44)]));kx=float(kf(t,[(19.05,.86),(19.24,.70),(19.40,.58,'l'),(19.66,.54),(19.80,.47),(19.90,.395,'l'),(20.16,.12),(20.45,-.18,'i'),(20.8,-.16),(21.2,-.10)]));c=A([(vx+kx)/2,0,0])
    S['cam']=(orbit(c+A([-kk,0,0]),r,az,float(kf(t,[(19.05,1.50),(19.9,1.10),(20.45,.76),(21.2,.60)]))),c+A([0,0,float(kf(t,[(19.05,1.18),(20.45,1.0),(21.2,.86)]))]),float(kf(t,[(19.05,48),(20.45,48),(21.2,48)])));S['keep']='KV';S['fill']=.83;S['roll']=float(kf(t,[(19.05,-5.),(19.9,3.),(20.45,-6.),(20.6,4.,'o'),(21.2,2.)]));dark(S,keyc=lin('#a3b6d6')*.82)
    S['V']=go(put(flw(t,[(19.05,VGD),(19.28,VU2,'o'),(19.40,VU2),(19.48,V_(VO1,HL=(.20,-.26,.16)),'o'),(19.74,V_(VU2,bend=.20)),(19.90,VU2),(19.98,V_(VO3,hr=.30,hy=.50,HL=(.20,-.30,-.02),HR=(-.26,-.22,-.06)),'o'),(20.34,V_(VUP,HL=(.18,-.30,.0),HR=(-.22,-.26,-.02))),(20.45,V_(VRB,bend=.34)),(20.55,V_(VRB,bend=1.0,hip=(0,.20,-.24),hp=-.60,HL=(.20,-.46,-.20),HR=(-.24,-.46,-.10)),'o'),(20.80,V_(VRB,bend=.86,hip=(0,.10,-.32),HL=(.06,-.22,-.34),HR=(-.06,-.24,-.30),hp=-.30)),(21.04,V_(VKN,bend=.86,HL=(.06,-.24,-.34)),'a'),(21.2,V_(VKN,hip=(0,.06,-.54),bend=.80,HL=(.06,-.24,-.34),hp=-.36))]),t,vx,0,R=VF_,wind=(-.06-.4*pulse(t,20.45,2.2),.05,.04)))
    S['K']=go(put(flow(t,[(19.05,GDL),(19.22,KJL),(19.40,KJ2,'i'),(19.46,V_(KJ2,hip=(.0,-.18,-.19))),(19.62,KCL),(19.72,V_(KCL,hyaw=-.48,twist=-.42)),(19.90,KCC,'i'),(19.97,KCD),(20.16,V_(KLL,bend=.44,hip=(.05,.03,-.38))),(20.27,KLL),(20.45,KLV,'i'),(20.52,KLD),(20.64,KLD),(20.92,V_(GDL,twist=-.10,hip=(0,.04,-.20),bend=.20)),(21.2,V_(GDL,hip=(0,.0,-.24)))]),t,kx,-.02,R=KF_,wind=(.06,.05,.03)));S['live']['K']=('guard',.8*sm(t,20.8,20.95))
    gd=lambda b:(b['L']['h']+b['R']['h'])/2
    fist(S,'K','L',t,19.25,19.40,TG20[0]() ,D=.07,Tr=.18,Td=.05,pw=2.6);fist(S,'K','R',t,19.72,19.90,TG20[1](),D=.11,Tr=.20,Td=.07);fist(S,'K','L',t,20.27,20.45,TG20[2](),D=.12,Tr=.30,Td=.08,arc=(.0,-.12,-.05),palm=(.3,0,-1),dv=(-1,.10,.12))
    if 20.45<=t<20.8:dent(S,'V',TG20[2]()+A([-.05,0,0]),(-1,0,.12),.10*(1-sm(t,20.52,20.8)),.16)
    def fx(GK,GV,S):
        gratelight(.8);g1=_at('g1',19.399,'V',gd)+A([.06,-.02,.0]);g2=_at('g2',19.899,'V',gd)+A([.06,-.02,.0]);c=_at('g3',20.449,'V',lambda b:b['pt'][3]+b['CM']@A([-.04,-.17,-.02]));l=GK['L']['knuck'];r_=GK['R']['knuck']
        for a,b,h in((19.28,19.43,l),(19.78,19.93,r_),(20.32,20.48,l)):
            if a<t<b:trail([h+A([.55*q,.12*q*(2-q),-.04*q]) for q in np.linspace(1,0,12)],.016,WH,.9)
        heavy(t,19.40,g1,(-1,0,.1),1,121);heavy(t,19.90,g2,(-1,0,.1),2,122,SLA,0.,(GK['R']['sole'],GV['L']['sole']));heavy(t,20.45,c,(-1,0,.15),3,123,LIM,0.,(GK['R']['sole'],GV['R']['sole']));cracks((GK['L']['sole'][0],GK['L']['sole'][1],0),.40,sm(t,20.45,20.50),8,87,.014,0.,.016,'gapu')
        puffd((-.95,.0,.03),t,20.50,13,.13,.8,1.1,.2,(-1.2,0,0),11,'ud');puffd((-1.44,.0,.03),t,21.03,9,.10,.6,.9,.16,(0,0,0),12,'ud')
        for t0,q,a in((19.40,g1,.5),(19.90,g2,.7),(20.45,c,.95)):
            if t0<=t<t0+.22:lines(t,(-1,0,0),q,40,a=a*(1-(t-t0)/.22),seed=int(t0*10),deep=.25)
    S['fx']=fx
# ================================================================ 21. the pillar
PXF=W.UPX+.30;PY=W.UPY
VP0=V_(VRB,hip=(0,.10,-.20),bend=.20,FL=(.18,-.30,0),FR=(-.18,-.05,0),fpL=0.,fpR=0.,hp=.0,HL=(.40,-.16,-.10),HR=(-.40,-.12,-.10),kL='fist',kR='fist')
VPS=V_(VPL,hip=(0,.02,-.34),bend=.10,hp=-.20,HL=(.40,.02,-.36),HR=(-.40,.02,-.36),FL=(.20,-.52,0),FR=(-.18,-.34,0),hy=.0)
jl('V',21.40,(-.26,.0,.10),(-.46,.10,.0),(.20,.16,.30),(-.20,.16,.30),(0,.0,-.05),8.,5.)
VPF=V_(VRB,hip=(0,.16,-.16),bend=.62,FL=(.16,-.34,.06),FR=(-.16,-.24,.02),fpL=.2,fpR=.1,hp=-.30,HL=(.30,-.46,.0),HR=(-.30,-.46,-.04),kL='fist',kR='fist',fL=None,fR=None,nL=None,nR=None)
def s21(t,S):   # his back goes into the concrete, and he screams at him for it
    x=float(kf(t,[(21.2,-1.20),(21.40,PXF+.22,'l'),(21.52,PXF+.26,'o'),(22.05,PXF+.24),(22.35,PXF+.62,'a')]))
    shoot(S,t,[(21.2,(-.80,PY-1.62,.92),(-1.55,PY-.02,1.14),54,-8.),(21.40,(-.80,PY-1.60,.92),(-1.98,PY-.02,1.16),54,-8.),(21.50,(-.76,PY-1.50,.94),(-1.98,PY,1.10),54,-2.,'o'),(22.35,(-.66,PY-1.36,1.02),(-1.84,PY,1.14),50,-6.)]);S['keep']={'V':('hc',)};S['ground']='V' if t>21.44 else '';dark(S,keyc=lin('#c9d9f0')*1.0,key=nz(A([.6,-.6,.4])))
    S['V']=put(flw(t,[(21.2,VPF),(21.38,V_(VPF,bend=.40)),(21.40,V_(VPS,hip=(0,.0,-.14),HL=(.32,-.40,-.05),HR=(-.32,-.40,-.05))),(21.48,V_(VPS,hip=(0,.02,-.22),bend=-.12,hp=-.55,HL=(.46,.0,-.16),HR=(-.46,.0,-.16)),'o'),(21.66,V_(VPS,bend=.44,hp=-.06,hy=-.50,HL=(.34,-.16,-.40),HR=(-.34,-.16,-.40))),(21.84,V_(VPS,hip=(0,.02,-.26),bend=.30,hp=-.02,hy=-.56,HL=(.34,-.12,-.36),HR=(-.34,-.12,-.36))),(22.08,V_(VPS,hip=(0,-.04,-.22),bend=.52,hp=-.22,hy=-.40,twist=.20,HL=(.40,-.10,-.20),HR=(-.36,-.04,-.24),kL='fist',kR='fist'),'o'),(22.35,V_(VPC,hip=(0,.04,-.36),bend=.56,twist=-.60,FL=(.18,-.30,.0),HL=(.10,-.40,-.05),HR=(-.40,.10,-.05)))]),t,x,PY,R=RY_-.10,wind=(.5*(1-sm(t,21.38,21.5))+.03,.05,.05));S['live']['V']=('strain',.8*sm(t,21.6,21.75))
    def fx(GK,GV,S):
        c=A([PXF,PY,1.25]);impact(c+A([.04,-.05,-.12])-nz(C.cam['pos']-c)*.38,t,21.40,.62,(1,-.2,0),131,SLA);chunk(CH13,t-21.40);puffd((PXF+.1,PY-.2,1.2),t,21.40,8,.10,.7,1.2,-.6,(.1,-.2,-1.),13,'ud');spk(c,t,21.40,24,(.8,-.4,.4),.8,(1,6),.4,41);wallcracks(t)
        if 21.4<=t<21.7:lines(t,(-1,0,0),c,44,a=.85*(1-(t-21.4)/.3),seed=33,deep=.2)
    S['fx']=fx
CH13=stoneburst(36,23,(PXF+.04,PY-.1,1.28),(.9,-.6,.5),2.6,(.03,.14),(.06,.2,.25))
def wallcracks(t,n=9):   # they race over the concrete, towards us
    k=eo(t,21.40,21.62,2.)
    if k<=0:return
    q=np.random.RandomState(4)
    for i in range(n):
        a=q.uniform(-.6,.6)+(pi if i%2 else 0)*0+2*pi*i/n;p=[A([0.,1.25])]
        for j in range(8):a+=q.uniform(-.5,.5);p.append(p[-1]+A([math.cos(a),math.sin(a)])*q.uniform(.05,.13))
        m=2+int(k*(len(p)-2));P_=[(PXF+.006,PY+max(-.29,min(.29,y)),z) for y,z in p[:m+1]]
        if len(P_)>2:ribbon(P_,.011*np.linspace(1,.2,len(P_)),INKC,1.,0,N=A([1.,0,0]))
# ================================================================ 22. the world spins, he does not
def spin(t):return float(kf(t,[(22.35,0.),(22.72,-4.62,'l'),(23.0,-2*pi,'o')])) if t<23.5 else -2*pi
def v22(t):return kf(t,[(22.35,(PXF+.42,PY,.02)),(22.52,(-1.35,.40,.24),'l'),(22.70,(-.62,.10,.06),'l'),(23.0,(-.62,.08,0.)),(24.2,(-.66,.05,0.))])
def vsp(t):return flw(t,[(22.35,VPC),(22.50,V_(VEW,FL=(.16,-.30,.16),FR=(-.16,.30,.12)),'o'),(22.62,VEW),(22.70,VEH,'i'),(23.0,VE2,'o'),(24.2,V_(VE2,bend=.32,hip=(.02,-.06,-.28)))])
def s22(t,S):   # he comes off the wall spinning, straight at us
    yw_=RY_-.10+spin(t);pv=v22(t);S['V']=put(vsp(t),t,*pv,R=yw_,wind=(-.3,.06,.05),flo=.35)
    shoot(S,t,[(22.35,(-.10,-1.60,1.02),(-1.62,.50,1.10),46,-8.),(22.7,(.02,-1.42,1.12),(-.50,.10,1.20),54,10.)]);S['keep']={'V':('hc',)};S['shk']=.5;dark(S,keyc=lin('#b9cbe6')*.9,key=nz(A([.4,-.7,.4])))
    S['K']=put(V_(GDL,hy=.0,hp=-.02,hip=(0,.10*sm(t,22.5,22.7),-.24)),t,.10,.02,R=KF_)
    def fx(GK,GV,S):
        e=GV['R']['el'];lines(t,(math.cos(yw_),math.sin(yw_),0),pv+A([0,0,1.2]),40,a=.6,seed=43,deep=.2);chunk(CH13,t-21.4);gratelight(.6);puffd((-1.6,.5,.03),t,22.42,9,.11,.7,1.1,.2,(-.8,.3,0),14,'ud')
    S['fx']=fx
# ================================================================ 23. it clips him
jl('K',22.72,(-.16,.22,-.40),(-.24,-.55,.34),(.12,.06,.04),(-.04,.12,-.10),(0,.05,-.02),8.,4.)
def s23(t,S):
    a=max(0,t-22.72);kx=.10+.40*(1-math.exp(-a*5));shoot(S,t,[(22.7,(-.36,-.74,1.30),(.16,.04,1.30),50,-9.),(22.80,(-.30,-.78,1.30),(.34,.02,1.28),52,5.,'o'),(23.4,(-.16,-.92,1.26),(.52,.0,1.22),50,2.)]);dark(S,keyc=lin('#a9bddc')*.8)
    S['V']=put(vsp(t),t,*v22(t),R=RY_-.10+spin(t),wind=(-.3*(1-sm(t,22.8,23.1)),.06,.05));k=win(t,22.40,22.71,22.76,23.1);S['K']=go(put(flw(t,[(22.7,KEV),(22.80,KEH,'o'),(23.1,V_(KEV,hy=-.05)),(23.4,V_(GDL,hy=.05,hp=-.05))]),t,kx,.02+.10*(1-math.exp(-a*5)),R=KF_+.10,wind=(.6*pulse(t,22.72,3)+.04,.05,.05)))
    if k>0:c=wb('K',S['K'])['R']['sh'];e=wb('V',S['V'])['R']['el'];S['V']['xf']=(S['V']['xf'][0],S['V']['xf'][1]+(c+A([-.10,-.06,.05])-e)*A([1,1,.6])*k)
    def fx(GK,GV,S):
        c=_at('g23',22.719,'K',lambda b:b['R']['sh'])+A([-.04,-.10,.04]);impact(c+A([0,0,-.06]),t,22.72,.10,(1,0,.3),134);spk(c,t,22.72,22,(.8,-.2,.5),.8,(2,6),.35,42,.008);gratelight(.6)
        if 22.72<=t<22.95:lines(t,(1,0,0),c,34,a=.8*(1-(t-22.72)/.23),seed=71,deep=.2)
    S['fx']=fx
KEH=V_(KEV,hy=-.70,hr=.24,hp=-.16,hip=(0,.16,-.24),bend=-.04,twist=.10)
# ================================================================ 24. he looks at the sleeve, then up
def s24(t,S):   # a look at the scuffed sleeve, then back up at him
    B=V_(GD,hip=(0,.0,-.12),bend=.10,twist=.16,HR=(-.20,-.34,-.12),HL=(.20,-.26,-.12))
    S['K']=put(flw(t,[(23.4,V_(B,hy=-.40,hp=.12)),(23.54,V_(B,hy=-.78,hp=.34,side=-.06),'o'),(23.70,V_(B,hy=-.80,hp=.36,side=-.12,HR=(-.26,-.30,-.08))),(23.92,V_(B,bend=.06,twist=.10,hy=.0,hp=-.02,side=.06),'o'),(24.1,V_(B,bend=.06,twist=.10,hy=.02,hp=-.06))]),t,.50,.12,R=KF_+.10);S['ground']='K';b=wb('K',S['K']);sl=lp(b['R']['sh'],b['R']['el'],.35);u=sm(t,23.62,23.94);l=lp(lp(sl,b['hc'],.42),b['hc']+A([-.02,0,-.02]),u);S['cam']=(lp(l+A([-.80,.98,.10]),b['hc']+A([-.80,.44,-.12]),u),l,36);S['roll']=float(kf(t,[(23.4,7.),(24.1,-3.)]));S['shk']=.4;dark(S,keyc=lin('#c3d4ec')*.95,key=nz(A([-.5,.6,.6])));S['fx']=lambda GK,GV,S:None
# ================================================================ 25. the fist stops shaking
def s25(t,S):   # he drops low, furious. The fist shakes. Then one breath, and it stops. From here on he is calm
    S['ground']='K';S['live']['K']=('strain',.35*(1-sm(t,25.45,25.7)));dark(S,key=nz(A([-.45,-.30,.9])),keyc=lin('#dbe8fb')*.95,shade='#3a4867',rimk=.8)
    q_=(1-sm(t,25.40,25.66))*sm(t,24.9,25.1);sh=q_*A([.0012*math.sin(t*2*pi*11),0,.0016*math.sin(t*2*pi*13+1)])
    F_=dict(fL=(-.15,-.45,.88),nL=(-.80,.45,.20),eL=(.7,.4,-.9))
    p=flw(t,[(24.1,V_(GD,hip=(.03,.0,-.12),bend=.10,side=.12,twist=.10,HL=(.24,-.26,-.20),HR=(-.26,-.16,-.16),hp=.08)),(24.28,V_(GD,hip=(-.03,.0,-.14),bend=.12,side=-.12,twist=-.20,HL=(.28,-.22,-.26),HR=(-.24,-.26,-.26),hp=.10,hr=.10)),(24.50,V_(GD,hip=(0,.02,-.07),bend=-.02,side=.04,HL=(.28,-.18,-.32),HR=(-.26,-.16,-.30),hp=-.14)),(24.74,V_(GD,hip=(0,.0,-.16),bend=.12,FL=(.20,-.30,.14),fpL=-.2,HL=(.26,-.28,-.16),HR=(-.20,-.30,-.08),hp=.04)),(24.90,V_(KCH,HL=(.24,-.36,-.10),kL=FS,twist=.0,HR=(-.12,-.34,.04),hp=-.02,hip=(0,.05,-.45),**F_)),(25.16,V_(KCH,HL=(.12,-.42,-.03),kL=FS,twist=-.10,hp=-.02,HR=(-.25,-.18,-.20),**F_)),(25.50,V_(KCH,HL=(.12,-.43,-.03),kL=FS,twist=-.10,hp=-.05,hip=(0,.05,-.38),HR=(-.25,-.18,-.20),**F_)),(25.78,V_(KCH,HL=(.13,-.42,-.10),kL=(2.6,2.7,2.8,2.8),twist=-.07,hip=(0,.05,-.43),hp=.06,HR=(-.25,-.17,-.24),**F_)),(26.02,V_(KCH,HL=(.13,-.42,-.08),kL=FS,twist=-.07,hip=(0,.05,-.45),hp=.0,HR=(-.25,-.18,-.23),**F_)),(26.2,V_(KCH,HL=(.13,-.42,-.07),kL=FS,twist=-.07,hip=(0,.05,-.45),hp=-.03,HR=(-.25,-.18,-.22),**F_))]);p['HL']=A(p['HL'],float)+sh;S['K']=put(p,t,.52,.08,R=KF_+.25)
    if t<25.14:shoot(S,t,[(24.1,(-1.10,-1.30,1.02),(.46,.06,1.18),44,4.),(24.74,(-1.05,-1.32,.80),(.46,.06,1.10),44,2.),(24.90,(-1.02,-1.34,.62),(.46,.04,.86),46,-3.,'o'),(25.14,(-.98,-1.30,.60),(.46,.02,.86),46,-2.)])
    else:   # the fist near the lens, his face behind it
        h=A([.06,-.26,.80]);f=A([.42,.04,1.18]);u=sm(t,25.4,26.1);S['cam']=(A([-.70+.06*u,-.40,.94+.02*u]),lp(h,f,.60+.12*u)+A([.02,0,0]),54-4*u);S['roll']=-4.+5*u;S['shk']=.35
    def fx(GK,GV,S):
        gratelight(1.2)
        if 24.46<=t<25.1:
            a=(t-24.46)/.64;h=GK['hc'];d=nz(A([-1.,-.15,-.20]));q=np.random.RandomState(5);u=np.linspace(.2,1,6);P_=h+d*.17+A([0,0,-.05])+d*(.34*(1-(1-a)**2)*u)[:,None]+q.normal(0,.02,(6,3));lobes(P_,.055*u*(1-a)**.7+.004,np.tile(d,(6,1)),'ud',.9,3,1.8)
        puffd((.36,.05,.03),t,24.88,14,.12,.7,1.2,.16,(-.6,0,0),16,'ud');cracks((.30,.06,0),.45,sm(t,24.88,24.94),9,31,.014,0.,.016,'gapu')
    S['fx']=fx
# ================================================================ 26. he comes out of the dark
def sprint(ph,lean=.95,**k):   # a real sprint: elbows tight, knees high, the chest in front of the feet
    c_=math.cos(ph);b=run(ph,lean,HL=(.20,-.10-.30*c_,-.20+.13*max(0,c_)-.05*max(0,-c_)),HR=(-.20,-.10+.30*c_,-.20+.13*max(0,-c_)-.05*max(0,c_)),eL=(.25,1.,-.35),eR=(-.25,1.,-.35),twist=.34*c_,hp=lean*-.62);b.update(k);return b
def s26(t,S):   # out of the dark, through three pools of light, into the lens
    x=float(kf(t,[(26.2,-8.4),(27.7,-1.30,'l')]));cx=float(kf(t,[(26.2,.10),(27.7,.62)]));S['cam']=(A([cx,-.95,.62]),A([-7.,-.10,1.12]),38);S['roll']=float(kf(t,[(26.2,-4.),(27.7,5.)]));S['shk']=.7;S['keep']={'V':('hc',)};b=max(0,math.cos((x+7.6)*2.6))**1.5;dark(S,key=nz(A([.35,-.25,.9])),keyc=lin('#e6f0ff')*(.62+.26*b),shade='#2c3a5a',rimk=.70+.15*b,fog=(9,24,.7))
    ph=(t-26.2)*11.6;w=sm(t,27.42,27.66);p=sprint(ph)
    if w>0:p=mixp(p,V_(p,HR=(-.42,.20,.10),fR=(.1,-.3,.95),kR='fist',twist=-.60,HL=(.14,-.46,.04),eR=(-.9,.7,.2)),w)
    S['V']=put(p,t,x,-.10,R=RY_-.03,wind=(-.6,.05,.05),flo=.28)
    def fx(GK,GV,S):
        for i in range(4):xx=-7.6+2.417*i;disc_((xx,-.1,.016),.62,.55,lin('#b9cdea'),.45)
        for i in range(6):
            tt=26.2+.271*i+.05;puffd((-8.4+4.733*(tt-26.2)-.1,-.10,.03),t,tt,6,.09,.5,.8,.18,(-1.4,0,0),70+i,'ud')
        if t>27.1:lines(t,(-1,0,0),A([x,-.1,1.1]),30,a=.6*sm(t,27.1,27.6),seed=27,deep=.3)
    S['fx']=fx
# ================================================================ 27. behind the fist
VH1W=V_(VRW,hip=(-.02,.04,-.16),bend=.14,HR=(-.42,.08,.06));VH1=V_(VRX,twist=.98,bend=.30,side=-.10,HR=(.06,-.50,.00),HL=(.26,.04,-.24),hy=-.86,hip=(.03,-.24,-.16))
VH2W=V_(VLW,hip=(.03,.04,-.16),bend=.16,HL=(.44,.06,.04));VH2=V_(VLH,twist=-.98,bend=.32,HL=(-.08,-.48,.00),HR=(-.28,.04,-.24),hy=.90,hip=(-.04,-.24,-.16))
VH3W=V_(VRW,hip=(-.02,.08,-.10),bend=-.02,HR=(-.36,.06,.38),fR=(.1,-.1,1.),HL=(.12,-.44,.10));VH3=V_(VOH,bend=.72,HR=(-.02,-.46,-.16),twist=.84,HL=(.28,.06,-.30))
SLL=V_(GD,hip=(.10,.06,-.36),bend=.34,side=.44,twist=-.10,hp=-.02,hr=-.22,hy=.0,HL=(.30,-.20,-.34),kL='fist',fL=(-.05,-1.,.15),nL=(-.2,.3,1.),HR=(-.14,-.30,.02),eL=(.9,.9,-.1))
SLR=V_(SLL,hip=(-.10,.06,-.36),side=-.44,hr=.22,twist=.16);SLB=V_(SLL,hip=(0,.24,-.22),bend=-.16,side=.0,hr=.0,hp=.10,twist=.06)
TG27a=A([.30,-.20,1.43]);TG27b=A([.42,-.04,1.26])
def s27(t,S):   # two swings with everything he has. Kova only takes his head away, once to the side, once back
    vx=float(glide(t,[(27.7,-1.36),(27.80,-1.12),(27.95,-.60),(28.03,-.50),(28.12,-.49),(28.50,-.60),(28.64,-.62),(28.80,-.42),(28.88,-.32),(29.0,-.30),(29.2,-.34)]));kx=float(glide(t,[(27.7,.42),(27.95,.42),(28.20,.44),(28.50,.52),(28.70,.56),(28.88,.92),(29.2,.98)]));mx=(vx+kx)/2
    shoot(S,t,[(27.7,(-1.90,-2.05,1.42),(-.40,.0,1.16),50,6.),(28.0,(-1.20,-2.40,1.24),(-.05,.0,1.16),48,-3.,'o'),(28.60,(.40,-2.55,.96),(.14,.0,1.08),48,3.),(28.85,(1.20,-2.38,.74),(.50,.0,.98),50,-4.),(29.2,(1.45,-2.28,.68),(.56,.0,1.0),48,0.)]);S['keep']='KV';S['fill']=.83;dark(S,keyc=lin('#a3b6d6')*.85)
    S['V']=go(put(flow(t,[(27.7,VCL),(27.76,V_(VCL,hyaw=-.50,twist=-.44,hip=(-.03,.15,-.22))),(27.95,VCC,'i'),(28.02,VCD),(28.12,VCD),(28.34,VCB),(28.50,VOL),(28.60,V_(VOL,twist=-.52,hip=(-.03,.17,-.08))),(28.80,VOC,'i'),(28.88,VOD),(28.98,VOD),(29.2,V_(VCB,bend=.30,hip=(.02,-.02,-.24)))]),t,vx,.0,R=VF_,wind=(-.30,.05,.05)))
    S['K']=go(put(flow(t,[(27.7,V_(KCH,HL=(.30,-.30,-.32))),(27.88,V_(KCH,HL=(.30,-.28,-.32),twist=.06)),(27.98,SLL),(28.16,SLL),(28.44,V_(SLL,side=.06,hip=(.02,.06,-.28),bend=.24,hr=.0)),(28.72,V_(SLL,side=.0,hip=(.0,.08,-.26),bend=.16,hr=.0)),(28.86,SLB),(29.0,SLB),(29.2,V_(GD,hip=(0,.0,-.18),bend=.18,HL=(.30,-.20,-.36),kL='fist',fL=(-.05,-1.,.15),nL=(-.2,.3,1.),eL=(.9,.9,-.1)))]),t,kx,.02,R=KF_,wind=(.05+.4*pulse(t,27.95,5)+.6*pulse(t,28.80,5),.05,.04)))
    fist(S,'V','R',t,27.76,27.95,TG27a,D=.12,Tr=.24,Td=.08);fist(S,'V','R',t,28.60,28.80,TG27b,D=.12,Tr=.26,Td=.08,arc=(0,0,.10))
    def fx(GK,GV,S):
        gratelight(.5);R_=GV['R']['knuck']
        for a,b,h,d in((27.86,28.04,R_,(-.4,-.5,0)),(28.71,28.90,R_,(-.35,0,.55))):
            if a<t<b:trail([h+A(d)*q*(1.5-.5*q) for q in np.linspace(1,0,12)],.022,WH,.92*(1-sm(t,b-.08,b)))
        for t0,x_ in((27.95,.4),(28.80,.9)):
            if t0<=t<t0+.20:lines(t,(1,0,0),A([x_,0,1.4]),28,a=.55*(1-(t-t0)/.20),seed=int(t0*10),deep=.2)
        puffd((-.62,.0,.03),t,27.92,12,.13,.8,1.2,.2,(.8,0,0),17,'ud');puffd((-.10,.0,.03),t,28.79,13,.13,.8,1.2,.2,(.8,0,0),18,'ud');puffd((.95,.0,.03),t,28.90,8,.10,.6,.9,.16,(1.,0,0),19,'ud')
    S['fx']=fx
# ================================================================ 28. the first shot again
def s28(t,S):   # the first shot of the film again: same fist, same slip, no light
    shoot(S,t,[(29.2,(.96,-.72,1.42),(-1.2,-.02,1.36),66,-3.),(29.62,(.84,-.62,1.42),(-1.2,-.02,1.38),72,-5.),(29.69,(.80,-.72,1.40),(-1.1,-.02,1.38),74,-6.),(29.88,(.62,-1.86,.92),(-.12,.0,1.16),56,5.,'o'),(30.4,(.52,-1.94,.88),(-.14,.0,1.10),54,3.)]);dark(S,keyc=lin('#c3d4ec')*1.05,key=nz(A([.55,-.6,.5])))
    if t>29.80:S['keep']={'V':('hc',)}
    xc=X1C()+.02;vx=float(glide(t,[(29.2,-1.30),(29.42,-1.02),(29.56,xc-.30),(29.64,xc-.20),(29.75,xc),(29.83,xc+.07),(29.95,xc+.07),(30.20,xc-.02),(30.4,-.46)]))
    S['V']=go(put(flow(t,[(29.2,V_(VCB,bend=.34,hip=(.02,-.02,-.24))),(29.42,VCL),(29.56,V_(VCL,hyaw=-.50,twist=-.44,hip=(-.03,.15,-.23))),(29.75,VCC,'i'),(29.83,VCD),(29.96,VCD),(30.20,VCB),(30.4,V_(VLK,twist=.76,bend=.30,HR=(.04,-.38,-.18),hy=-.60,hp=-.10))]),t,vx,0,R=VF_,wind=(-.35*pulse(t,29.75,3)-.05,.05,.03)))
    fist(S,'V','R',t,29.56,29.75,TG1,D=.11,Tr=.26,Td=.09)
    S['K']=go(put(flw(t,[(29.2,V_(GD,hip=(0,.0,-.18),bend=.22,HL=(.30,-.20,-.36),kL='fist',fL=(-.05,-1.,.15),nL=(-.2,.3,1.),eL=(.9,.9,-.1))),(29.64,V_(GD,hip=(0,.0,-.24),bend=.30,HL=(.30,-.20,-.36),kL='fist',fL=(-.05,-1.,.15),nL=(-.2,.3,1.),eL=(.9,.9,-.1))),(29.82,V_(KD2,hip=(.04,.08,-.58),bend=.80,side=.26,hp=-.30,HR=(-.18,-.19,-.10)),'o'),(30.06,V_(KD2,hip=(-.04,.04,-.56),bend=.70,side=-.14,hp=-.14,HR=(-.18,-.18,-.12))),(30.4,V_(KD2,hip=(0,.04,-.52),bend=.62,hp=-.16))]),t,.22,.06,R=KF_,wind=(.05+.7*pulse(t,29.77,4),.05,.03)));S['ground']='K';S['live']['K']=('guard',1.3*(1-sm(t,29.5,29.66))+.0001)
    def fx(GK,GV,S):
        f=GV['R']['knuck']
        if 29.64<t<30.02:trail([f+A([-.36*q-.05,-.18*q*sm(t,29.72,29.87),-.02*q]) for q in np.linspace(1,0,14)],.022,WH,.95*(1-sm(t,29.84,30.02)));lines(t,(1,0,0),A([.1,0,1.3]),40,a=.95*(1-sm(t,29.80,29.96)),seed=2,deep=.3)
        gratelight(.7);puffd((-.55,.0,.03),t,29.74,9,.10,.6,1.,.16,(.8,0,0),20,'ud')
    S['fx']=fx
# ================================================================ 29. where it should have come from
SNPV=V_(VTA,HR=(-.36,-.36,.06),fR=(-.1,-.8,-.4),nR=(.0,.4,-1.),kR=(1.4,.5,1.8,2.0),eR=(-1.,.3,.1),twist=.10,hp=.20,hy=-.10,bend=.14)
def s29(t,S):   # the clue from above once more. This time the floor stays empty, and he knows where to look
    shoot(S,t,[(30.4,(.10,-1.10,3.02),(-.16,.10,.42),56,-24.),(31.8,(-.04,-.78,2.92),(-.22,.12,.46),54,-6.)]);dark(S,keyc=lin('#c9d9f0')*1.0,key=nz(A([.2,-.3,.9])));S['ground']='VK'
    S['V']=go(put(flw(t,[(30.4,V_(VRX,twist=.98,bend=.34,HR=(.10,-.42,-.10),HL=(.26,.08,-.22),hy=-.70)),(30.72,V_(VST,twist=.30,bend=.16,HR=(-.18,-.40,-.12),hy=-.30,hp=.16)),(30.98,V_(SNPV,HR=(-.40,-.26,.16)),'o'),(31.08,V_(SNPV,HR=(-.36,-.42,-.20),bend=.26,hp=.26),'i'),(31.34,V_(VST,twist=-.40,bend=.30,HR=(-.32,-.20,-.24),HL=(.32,-.20,-.24),hy=-.62,hp=.34)),(31.58,V_(VST,twist=.30,bend=.34,HR=(-.34,-.16,-.22),HL=(.34,-.14,-.22),hy=.60,hp=.34)),(31.8,V_(VST,twist=.10,bend=.34,HR=(-.32,-.18,-.26),HL=(.32,-.18,-.26),hy=.20,hp=.34))]),t,float(kf(t,[(30.4,-.46),(30.80,-.62),(31.3,-.64),(31.8,-.58)])),0,R=VF_,wind=(-.04,.04,.02)))
    S['K']=go(put(flw(t,[(30.4,V_(KD2,hip=(0,.04,-.52),bend=.62,hp=-.16)),(30.9,V_(KD2,hip=(.02,.04,-.54),bend=.62,hp=-.22,hy=.10,HL=(.38,-.16,-.30))),(31.4,V_(KD2,hip=(-.02,.02,-.50),bend=.54,hp=-.26,HL=(.34,-.26,-.30),twist=.40)),(31.8,V_(KD2,hip=(0,.0,-.48),bend=.50,hp=-.24,HL=(.30,-.28,-.30),twist=.44))]),t,float(kf(t,[(30.4,.22),(31.0,.30),(31.8,.22)])),.05,R=KF_));S['live']['K']=('strain',.8)
    def fx(GK,GV,S):
        gratelight(.9);P_=A([-.12,-.66,0])
        a=t-31.08
        if 0<=a<.14:star(GV['R']['h']+GV['R']['f']*.085+A([0,0,.05]),.13*(1-a/.14),WH,8,.2,.25,1,0,.03,4)
    S['fx']=fx
# ================================================================ 30. long shot: from his feet to the other one's eyes
LOOSE=(2.3,2.6,2.8,2.9)   # a hand nobody is holding closed any more: curled, never flat
KPM=V_(KPM,kL='fist',fL=(.02,-.14,1.),nL=(.1,1.,.1),HR=(-.13,-.34,.0),fR=(.20,-.35,.9),nR=(.9,.3,-.1),kR='fist',eR=(-.7,.4,-.9))
VHT,VUPF,VLP=[V_(q_,kL=LOOSE,kR=LOOSE) for q_ in(VHT,VUPF,VLP)]
# the last punch, in the order a body fires: weight, foot, hip, rib cage, elbow, fist. The fist turns round one axis only: palm up at the hip, palm to himself at the top
KU0=V_(GD,hip=(.05,.03,-.47),hyaw=.22,hpit=.06,bend=.42,twist=.46,side=.16,hy=-.52,hp=-.14,hr=.06,FL=(.20,-.36,0),FR=(-.22,.40,0),fyL=.10,fyR=-.55,fpL=0.,fpR=.55,HL=(.27,-.06,-.44),fL=(-.10,-1.,-.10),nL=(-.15,-.1,1.),kL='fist',eL=(.45,.9,-.6),HR=(-.12,-.36,.02),fR=(.20,-.35,.9),nR=(.9,.3,-.1),kR='fist',eR=(-.7,.4,-.9))
KU1=V_(KU0,hip=(.03,-.06,-.40),hyaw=-.12,twist=.40,bend=.34,side=.12,HL=(.26,-.14,-.42),fpR=.80,fyR=-.30,hy=-.18)
KU2=V_(KU1,hip=(.0,-.14,-.27),hyaw=-.44,twist=.02,bend=.18,side=.0,hy=.20,hp=-.22,HL=(.20,-.37,-.26),fL=(-.05,-.72,.70),nL=(.0,.70,.72),eL=(.35,.45,-1.),HR=(-.17,-.30,-.02),fpR=.95)
KU3=V_(KU2,hip=(.0,-.17,-.17),hyaw=-.55,twist=-.38,bend=.04,side=-.08,hy=.44,hp=-.26,HL=(.10,-.36,.16),fL=(.0,-.22,1.),nL=(.05,1.,.22),eL=(.75,-.1,-.8),HR=(-.24,-.18,-.14))
def s30(t,S):   # nothing follows. Under the arm that missed, a palm turns up
    dark(S,keyc=lin('#b5c8e6')*.88,key=nz(A([.35,-.75,.5])));S['ground']='VK';vb=V_(VST,HL=(.30,-.16,-.28),HR=(-.30,-.18,-.26),kL=RLX,kR=RLX)
    K0=V_(KD2,hip=(0,.0,-.48),bend=.50,hp=-.02,HL=(.30,-.28,-.30),HR=(-.26,-.22,-.26),twist=.44,kL=LOOSE)
    if t<33.0:   # low behind his boots: the bare floor between them, and that grin
        shoot(S,t,[(31.8,(-1.95,-.92,.16),(.05,.02,.62),44,-7.),(33.0,(-1.62,-1.12,.20),(.10,.02,.80),42,1.)]);S['keep']={'K':('hc',)}
        S['V']=go(put(flow(t,[(31.8,V_(vb,twist=.10,bend=.34,hy=.20,hp=.34)),(32.12,V_(vb,twist=.34,bend=.36,hy=.72,hp=.34,HL=(.36,-.10,-.20))),(32.46,V_(vb,twist=-.30,bend=.30,hy=-.66,hp=.34,HR=(-.38,-.10,-.18))),(32.80,V_(vb,twist=.0,bend=.16,hy=.0,hp=.20)),(33.0,V_(vb,bend=.10,hp=.12))]),t,float(kf(t,[(31.8,-.58),(32.12,-.66),(32.46,-.60),(33.0,-.62)])),.0,R=VF_,wind=(-.05,.06,.02)))
        S['K']=go(put(flow(t,[(31.8,K0),(32.20,V_(K0,hip=(.02,.0,-.52),hp=.22,hr=-.06,HL=(.36,-.24,-.30))),(32.60,V_(K0,hip=(-.02,-.04,-.46),hp=-.10,hr=.08,HL=(.30,-.34,-.24),nL=(-.1,.2,1.),twist=.30)),(33.0,V_(K0,hip=(0,-.06,-.42),hp=-.16,hr=.10,HL=(.24,-.38,-.18),nL=(-.1,.1,1.),twist=.16))]),t,.26,.0,R=KF_));S['live']['K']=('strain',.6)
    else:   # close on him. He breathes out, the shoulders come down, the smirk goes. Nothing is left in that face
        S['ground']='K';S['V']=None;dark(S,keyc=lin('#b5c8e6')*.95,key=nz(A([-.75,-.60,.55])),rimk=.35,rim2k=.12)
        S['K']=go(put(flow(t,[(33.0,V_(KU0,hip=(.02,-.01,-.40),bend=.34,twist=.26,hp=-.06,hy=-.20,side=.05,HL=(.27,-.14,-.38),hr=.0)),(33.12,V_(KU0,hip=(.02,-.01,-.385),bend=.29,twist=.27,hp=-.10,hy=-.20,side=.05,HL=(.28,-.13,-.37),hr=.01)),(33.32,V_(KU0,hip=(.03,.01,-.435),bend=.44,twist=.34,hp=.10,hy=-.28,side=.09,HL=(.27,-.10,-.42),hr=.05)),(33.42,V_(KU0,hip=(.035,.015,-.44),bend=.46,twist=.36,hp=.12,hy=-.30,side=.10,hr=.06))]),t,.30,YK-.10,R=KF_,wind=(.05,.04,.03)))
        h=wb('K',S['K'])['hc'] if 0 else A([.10,YK-.12,1.12]);shoot(S,t,[(33.0,(-.86,-.62,1.02),tuple(h+A([.0,.0,-.02])),36,4.),(33.42,(-.80,-.56,.98),tuple(h+A([.0,.0,-.07])),35,2.)]);S['shk']=.10
    def fx(GK,GV,S):
        gratelight(.8)
    S['fx']=fx
# ================================================================ 30c. the fist closes, one finger at a time. No shaking: he is not angry
def grip(t,t0=33.46):return tuple(lp(o_,4.3,sm(t,t0+.045*(3-i_),t0+.045*(3-i_)+.13)) for i_,o_ in enumerate((1.0,1.15,1.35,1.6)))
def sfist(t,S):
    S['ground']='K';dark(S,keyc=lin('#b5c8e6')*.95,key=nz(A([-.35,-.85,.45])),rimc='#E11D2E',rimk=.3+1.1*sm(t,33.60,33.74));sq=pulse(t,33.70,9.)*sm(t,33.66,33.70)
    S['K']=put(flow(t,[(33.42,V_(KU0,HL=(.27,-.13,-.40))),(33.60,V_(KU0,HL=(.27,-.11,-.41))),(33.78,V_(KU0,HL=(.27,-.06,-.44),hip=(.05,.05,-.49)))]),t,.30,YK-.10,R=KF_,wind=(.05,.04,.04));S['K']['kL']=grip(t)
    b=wb('K',S['K']);h=b['L']['h'];e=h+A([-.06,0,.0]);d=glide(t,[(33.42,A([-.50,-.62,.34])),(33.78,A([-.44,-.52,.26]))]);S['cam']=(e+d,e,30-1.2*sq);S['roll']=-6.;S['shk']=.12+.9*sq;S['amb']=.3
    def fx(GK,GV,S):
        h=GK['L']['h']+GK['L']['f']*.03;n=nz(C.cam['pos']-h);k=sm(t,33.58,33.70)
        if k>0:
            q=np.random.RandomState(int(t*15)*7+1);R=C.cam['R']
            for i in range(5):
                a=2*pi*(i+q.uniform(-.4,.4))/5;b=a+q.uniform(.7,1.3)*(1 if i%2 else -1);D=lambda a,r:(R[:,0]*math.cos(a)+R[:,1]*math.sin(a))*r;bolt(h+D(a,.046)+n*.07,h+D(b,.054+.030*k*q.random())+n*.07,.0024,300+i,t,.01,k,1,.42)
    S['fx']=fx
# ================================================================ 30d. foot, hip, shoulder. Loose, almost lazy, and much too late for Vane
def sdrive(t,S):
    vb=V_(VST,HL=(.30,-.16,-.28),HR=(-.30,-.18,-.26),kL='fist',kR='fist')
    dark(S,keyc=lin('#b5c8e6')*.90,key=nz(A([-.30,-.80,.5])));S['ground']='VK'
    S['V']=go(put(flow(t,[(33.78,V_(vb,bend=.12,hp=.22,hy=-.10,hr=.05)),(33.92,V_(vb,bend=.06,hp=.24,hip=(.0,.05,-.10),HL=(.30,-.18,-.26),HR=(-.32,-.18,-.26))),(34.2,V_(vb,bend=-.10,hp=.12,hip=(.0,.15,-.12),HL=(.26,-.28,-.14),HR=(-.32,-.22,-.18)))]),t,float(glide(t,[(33.78,-.54),(33.92,-.55),(34.2,-.61)])),YK,R=VF_-.20,wind=(-.05,.04,.04+.3*sm(t,33.9,34.2))))
    S['K']=go(put(flow(t,[(33.78,V_(KU0,hip=(.05,.05,-.50),HL=(.27,-.05,-.45))),(33.90,KU1),(34.04,KU2),(34.2,V_(KU2,hip=(.0,-.15,-.23),hyaw=-.50,twist=-.14,bend=.13,hy=.28,HL=(.16,-.39,-.10),fL=(-.04,-.50,.86),nL=(.0,.86,.50)))]),t,float(glide(t,[(33.78,.30),(34.2,.21)])),YK-.10,R=KF_,wind=(.05,.04,.03+.25*sm(t,33.9,34.1))))
    shoot(S,t,[(33.78,(.22,-1.50,.24),(.0,YK,.74),58,-8.),(33.95,(-.10,-1.48,.30),(-.08,YK,.90),58,-4.),(34.2,(-.42,-1.32,.44),(-.18,YK,1.14),58,3.)]);S['keep']={'K':('hc','Lh')}
    def fx(GK,GV,S):
        gratelight(.8);puffd((GK['R']['an'][0]+.02,GK['R']['an'][1],.03),t,33.84,7,.07,.5,.8,.3,(.6,.1,.1),23,'ud')
        if t>33.93:
            P=[_at('gdr',u,'K',lambda b:b['L']['h']) for u in np.linspace(max(33.92,t-.10),t,7)]
            if np.linalg.norm(P[0]-P[-1])>.02:trail([p_ for p_ in P],.030,WH,.55)
    S['fx']=fx
# ================================================================ 31. silence. He sees it. Then a hand's width, and the whole world holds still
def s31(t,S):
    S['ground']='V';S['V']=put(V_(VRX,twist=.50,bend=.10,hip=(.03,-.16,-.14),hy=-.10,hp=.0,HL=(.26,-.02,-.20)),t,-.52,0,R=RY_-.80,wind=(-.03,.02,.01));face_(S,'V',.40-.05*(t-34.2)/.4,(.030,.004),25,4.);S['shk']=0.;S['amb']=.3;S['fx']=lambda GK,GV,S:None
JW=A([.058,-.086,-.050]);UPD=nz(A([-.66,.12,.70]))   # the corner of the jaw, and the way the fist travels
def jaw(b):return b['hc']+b['HM']@JW
def closein(p,nm,L,h,k=.965):   # he steps in until the arm can reach it without stretching
    sh=wb(nm,p)[L]['sh'];c=CFG[nm];l=(c['ua']+c['fa'])*k;v=A(h,float)-sh;q=math.hypot(v[0],v[1]);m=math.sqrt(max(.01,l*l-v[2]*v[2]))
    if q>m:R,T=p['xf'];p['xf']=(R,T+A([v[0],v[1],0])*(1-m/q))
def upfist(S,b,gap):   # Kova's left fist, this far below the jaw. Palm to himself
    p=S['K'];h=jaw(b)-UPD*(.088+gap);closein(p,'K','L',jaw(b)-UPD*.076);hit_(p,'K','L',h,1.);aim(p,'L',UPD,(.79,.05,.60));return h
def ride(S,b,gap,u=1.):   # low and close, looking along the knuckles at the face they are travelling to
    m=lp(jaw(b)-UPD*(.10+gap*.80),b['hc'],.42);S['cam']=(jaw(b)+A([.30,-.475,-.29])-UPD*gap*.55,m,44);S['roll']=-8.+5*u
def sride(t,S):   # no sound. Thirty centimetres, twenty, ten. He sees it, and he is much too late
    S['ground']='K';dark(S,keyc=lin('#c3d3ec')*.95,key=nz(A([.45,-.80,.25])),rimc='#E11D2E',rimk=1.3);S['shk']=0.;S['amb']=.25;u=(t-34.34)/.26;g=.30*(1-u)**1.15
    S['V']=put(V_(VHT,hip=(0,.0,-.07),HL=(.32,.02+.10*u,-.46+.14*(1-u)),HR=(-.32,.02,-.48+.10*(1-u)),hp=.30-.36*u,bend=.06-.13*u,hpit=-.04,hy=-.14),t,-.52,YK,.0,R=VY,wind=(-.04,.04,.10+.10*u));S['V']['front']=0.
    S['K']=put(flow(t,[(34.34,V_(KU2,hip=(.0,-.14,-.31),hyaw=-.46,twist=-.06,bend=.18)),(34.6,V_(KU3,hip=(0,-.14,-.10),twist=-.30,bend=.03,fpR=.45))]),t,.16,YK-.10,R=KF_,wind=(.04,.04,.25))
    S['nohead']='K';b=wb('V',S['V']);h=upfist(S,b,g+.030*u);ride(S,b,g,u)
    def fx(GK,GV,S):
        f=GK['L']['h']+GK['L']['f']*.05;n=nz(C.cam['pos']-f);R=C.cam['R'];q=np.random.RandomState(int(t*26)*7+1)
        for i in range(7):   # it is already there, crawling over his knuckles. It has not gone off yet
            a=2*pi*(i+q.uniform(-.4,.4))/7;b_=a+q.uniform(.6,1.3)*(1 if i%2 else -1);D=lambda a,r_:(R[:,0]*math.cos(a)+R[:,1]*math.sin(a))*r_;bolt(f+D(a,.052)+n*.05,f+D(b_,.062+(.02+.045*u)*q.random())+n*.05,.0014+.0008*u,600+i,t,.01,1.,1,.42)
        for i in range(9):   # the air in front of it folds: thin arcs that slide back over the fist
            v=((i/9+u*1.6)%1.);c=f+A([-.03,0,.10-.24*v]);r_=.035+.10*v**.7;aa=np.linspace(.3,2.8,10)+(i%3)*.5;ribbon(c+np.stack([np.cos(aa)*r_,np.sin(aa)*r_*-1.,np.zeros(10)],1),.0010*np.sin(np.linspace(.1,3.,10))*(1-v)*2,WH,.55*(1-v),0)
    S['fx']=fx
def snear(t,S):   # his fist, a hand's width under the chin. Only the hair knows how fast it is
    S['ground']='K';dark(S,keyc=lin('#c3d3ec')*.95,key=nz(A([-.25,-.85,.35])),rimc='#dfe9f8',rimk=.8);S['shk']=0.;S['amb']=.2;u=(t-34.42)/.18
    S['V']=put(V_(VHT,HL=(.32,.12,-.48),HR=(-.32,.10,-.50),hp=.02-.03*u,bend=-.08,hpit=-.04),t,-.52,YK,.02,R=VY,wind=(-.04,.04,.12));S['V']['front']=0.
    S['K']=put(V_(KU3,hip=(0,-.13,-.25),twist=-.22,bend=.10),t,.16,YK-.10,R=KF_,wind=(.04,.04,.35))
    b=wb('V',S['V']);ch=b['hc']+b['HM']@A([.0,-.06,-.135]);hit_(S['K'],'K','L',ch+A([.060,-.01,-.150+.070*u]),1.);e=ch+A([.03,0,-.07]);S['cam']=(e+A([.16,-.95+.05*u,-.10]),e+A([0,0,.02]),33);S['roll']=3.
    S['fx']=lambda GK,GV,S:None
# ================================================================ 32. the palm
GOLDH='#facc15'
def z32(t):return float(kf(t,[(34.6,0.),(34.68,.05),(34.98,.50,'l'),(35.36,1.70,'l'),(35.60,4.8,'l')]))
jl('V',34.78,(-.10,.0,.03),(-.18,.0,.05),(.05,.03,.02),(-.05,.03,.02),(0,-.06,.02),6.,2.6)
def s32a(t,S):
    shoot(S,t,[(34.6,(.02,-1.06,1.16),(-.42,YK,1.53),56,-10.),(34.72,(.00,-1.10,1.14),(-.42,YK,1.54),56,-8.),(34.98,(-.04,-1.18,1.04),(-.40,YK,1.86),60,3.,'i')]);gk=1-sm(t,34.74,34.92);dark(S,keyc=lin('#fff0c8')*(.35+.80*gk)+lin('#a9bddc')*.55*(1-gk),key=nz(A([.5,-.8,-.1])),rim=nz(A([.3,.4,-.5])),rimc=GOLDH,rimk=2.2);S['ground']='K';z=z32(t)
    S['V']=put(pk(t,[(34.6,V_(VHT,HL=(.40,.02,-.30),HR=(-.40,.02,-.30))),(34.74,V_(VHT,hpit=-.10,hp=-.62,HL=(.44,-.04,-.20),HR=(-.42,-.04,-.22)),'o'),(34.98,V_(VUPF,hp=-.60))]),t,-.52+.10*sm(t,34.6,35.3),YK,z,R=VY,wind=(-.04,.04,-.9*sm(t,34.64,34.8)));S['V']['front']=0.
    S['K']=put(pk(t,[(34.6,KPM),(34.98,V_(KPM,HL=(.04,-.22,.50),hip=(0,-.16,-.10),FR=(-.24,.38,0)))]),t,.16,YK-.10,R=KF_,wind=(.04+.3*pulse(t,34.6,3),.04,.7*pulse(t,34.6,3)))
    hd=wb('V',S['V']);ch=hd['hc']+hd['HM']@A([.0,-.06,-.135]);hit_(S['K'],'K','L',ch+A([.0,-.03,-.10]),1-sm(t,34.66,34.80))
    def fx(GK,GV,S):
        c=_at('g32a',34.6005,'K',lambda b:b['L']['h'])+A([-.02,-.02,.07]);n=nz(C.cam['pos']-c);r=eo(t,34.60,34.70,2.)
        if t<34.80:
            f=1-sm(t,34.70,34.80);b=c-n*.95;star(b,(1.25+.35*r)*(.35+.65*f),GLD,22,.42,.3,.95*f,0,.0,5);star(b,(.80+.25*r)*f,WH,18,.40,.3,.95*f,0,.01,8)
        spk(c-n*.30,t,34.60,60,(0,-.1,1.),1.1,(3,11),.5,51);sparks(c-n*.2,t,34.60,44,(0,-.1,1.),1.1,(2,9),.5,52,7.,.014,(GLD,WH,GLD));ring(c-n*.3,t,34.61,.9,(0,-.2,1.),.24,.06,GLD);ring(c-n*.3,t,34.65,1.2,(0,-.2,1.),.28,.03,WH);lines(t,(0,0,1),c,70,a=1.-.5*sm(t,34.75,34.98),seed=36,deep=.4)
    S['fx']=fx
VU3=V_(VUPF,bend=.30,hp=.10,HL=(.24,-.10,-.50),HR=(-.24,-.06,-.50),FL=(.12,.02,-.10),FR=(-.13,.16,.0))   # going up fast: everything loose is dragged down
# ================================================================ 32b. black flash: the palm lands, nothing, and then the hit arrives. Black lightning, crimson edge
CRM=L_('#E11D2E',1.05);CRD=L_('#7F0F1D');BKC=lin('#07060a');HOTW=A([1.,.93,.92])
def ft(t):   # after the cutscene everything happens .82 s later. The end of the rise and the slow drift give that time back
    return t-.82 if t<37.12 else 36.6+(t-37.12)*(1.5/.98)
def _jag(a,b,q,rough=.20,lv=5):   # a torn line from a to b
    P=[A(a,float),A(b,float)]
    R=C.cam['R'];s=np.linalg.norm(P[1]-P[0])*rough
    for _ in range(lv):
        Q=[P[0]]
        for u,v in zip(P,P[1:]):
            m=(u+v)/2+R[:,0]*q.normal()*s*.55+R[:,1]*q.normal()*s*.55;Q+=[m,v]
        P=Q;s*=.52
    return A(P)
def _stroke(P,w,col,z,a=1.):   # sharp corners kept, thick where it starts, needle at the end
    R=C.cam['R'];P=P+R[:,2]*z;n=len(P);T=np.gradient(P,axis=0);S=np.cross(R[:,2],T);S/=np.linalg.norm(S,axis=1)[:,None]+1e-9;u=np.linspace(0,1,n);ww=(w*(1-u)**.7*(.75+.5*np.abs(np.sin(u*47.))))[:,None]
    V=np.concatenate([P-S*ww,P+S*ww]);C.F.put(V,np.r_[col,a],[(i,i+n,i+n+1) for i in range(n-1)]+[(i,i+n+1,i+1) for i in range(n-1)],0)
def bolt(a,b,w,seed,t,z=.02,k=1.,br=3,rough=.20,hz=15):   # one black bolt with a crimson edge. It jumps to a new shape hz times a second
    if k<=.02:return
    q=np.random.RandomState((seed*7919+int(t*hz)*104729)%2**31);a=A(a,float);b=a+(A(b,float)-a)*k;P=_jag(a,b,q,rough);L=[(P,w)]
    for _ in range(br):
        i=q.randint(5,len(P)-6);d=P[-1]-P[0];R=C.cam['R'];an=q.uniform(.35,.95)*(1 if q.random()<.5 else -1);x,y=d@R[:,0],d@R[:,1];D=R[:,0]*(x*math.cos(an)-y*math.sin(an))+R[:,1]*(x*math.sin(an)+y*math.cos(an));L.append((_jag(P[i],P[i]+D*q.uniform(.22,.46),q,rough,4),w*.52))
    for P_,w_ in L:_stroke(P_,w_*2.5,CRM,z)
    for P_,w_ in L:_stroke(P_,w_*1.55,HOTW,z+.004) if w_>.012 else None
    for P_,w_ in L:_stroke(P_,w_*1.22,BKC,z+.008)
def burst(c,t,k,R0,R1,n,w,seed,z=.02,skip=(),**kw):   # bolts out of one point, in the plane of the picture
    Rm=C.cam['R'];q=np.random.RandomState(seed)
    for i in range(n):
        an=2*pi*(i+q.uniform(-.25,.25))/n
        if any(a0<(an%(2*pi))<a1 for a0,a1 in skip):continue
        D=Rm[:,0]*math.cos(an)+Rm[:,1]*math.sin(an);bolt(A(c)+D*R0,A(c)+D*R1*q.uniform(.75,1.15),w*q.uniform(.7,1.25),seed*31+i,t,z,k,**kw)
def void(t,c,far,k=1.,red=1.):   # the place disappears: near-black, with torn crimson light running out from the blow
    R=C.cam['R'];p=C.cam['pos'];h=math.tan(C.cam['fov']/2)*far*1.5;o=p-R[:,2]*far;C.F.put(A([o+R[:,0]*x*h+R[:,1]*y*h for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]),np.r_[lin('#12060b'),k],[(0,1,2),(0,2,3)],0)
    v=A(c)-p;zc=-(v@R[:,2]);oc=p+v*(far*.985/zc);q=np.random.RandomState(47);n=26
    for i in range(n):
        an=2*pi*(i+q.uniform(-.4,.4))/n;D=R[:,0]*math.cos(an)+R[:,1]*math.sin(an);S=-R[:,0]*math.sin(an)+R[:,1]*math.cos(an);r0=h*q.uniform(.10,.30)*(1.15-.5*sm(t,34.78,35.4));w=h*q.uniform(.012,.055);col=CRM if i%3==0 else CRD
        C.F.put(A([oc+D*r0,oc+D*h*1.8-S*w*2.2,oc+D*h*1.8+S*w*2.2]),np.r_[col,.95*red],[(0,1,2)],0)
def cinder(c,t,t0,n,seed,v=(2,7),life=.45):sparks(c,t,t0,n,(0,0,1.),1.3,v,life,seed,2.,.013,(CRM,BKC,HOTW,CRM))
def redlight(S,k=1.,**q):dark(S,keyc=lin('#fff2ee')*1.02,key=nz(A([.35,-.8,.25])),shade='#4a1420',rim=nz(A([.2,.5,.3])),rimc='#E11D2E',rimk=2.2,rim2k=.9,rim2c='#E11D2E',**q)
BA,BB,BC,BD,BE=34.78,35.06,35.24,35.46,35.80   # it goes off, his eyes, the fist, the wide one, the launch
def bfpose(t,S):   # contact, nothing, then one long drive from the floor to the fist
    z=.0+.50*float(glide(t,[(34.6,0.),(BA,.0),(34.87,.05),(BB,.08),(BC,.12),(BD,.30),(BE,1.)]))
    S['V']=put(flow(t,[(34.6,V_(VHT,hip=(0,.0,-.07),HL=(.32,.12,-.48),HR=(-.32,.10,-.50),hp=-.24,hpit=-.05,bend=-.10)),(BA,V_(VHT,hip=(0,.0,-.065),HL=(.33,.12,-.47),HR=(-.33,.10,-.49),hp=-.29,hpit=-.06,bend=-.11),'h'),(34.87,V_(VHT,hpit=-.14,hp=-.40,hr=.34,hy=-.50,bend=-.30,hip=(0,-.05,-.02),HL=(.38,.12,-.44),HR=(-.38,.10,-.46),FL=(.15,-.08,.05),FR=(-.15,.06,.04))),(BB,V_(VHT,hpit=-.13,hp=-.34,hr=.36,hy=-.54,bend=-.28,HL=(.42,.14,-.42),HR=(-.42,.12,-.44),FL=(.16,-.12,.03),FR=(-.16,.04,.02))),(BC,V_(VHT,hpit=-.15,hp=-.46,hr=.40,hy=-.50,bend=-.32,HL=(.40,.18,-.44),HR=(-.40,.16,-.46),FL=(.16,-.16,.0),FR=(-.16,.02,.0))),(BD,V_(VHT,hpit=-.16,hp=-.50,hr=.36,hy=-.40,bend=-.32,HL=(.38,.20,-.45),HR=(-.38,.18,-.47),FL=(.14,-.12,-.02),FR=(-.15,.06,.02))),(BE,V_(VUPF,hp=-.60,HL=(.36,.22,-.46),HR=(-.36,.20,-.48)))]),t,-.52+.045*sm(t,BA,BE),YK,z,R=VY,wind=(-.04,.04,-.7*pulse(t,BA,4)-.3*sm(t,34.8,35.2)));S['V']['front']=0.
    S['K']=put(flow(t,[(34.6,V_(KU3,hip=(0,-.14,-.10),twist=-.30,bend=.03,fpR=.45)),(BA,V_(KU3,hip=(0,-.145,-.09),twist=-.33,bend=.02,fpR=.48),'h'),(34.88,V_(KU3,hip=(0,-.18,-.05),twist=-.46,bend=-.01,fpR=.55)),(BB,V_(KU3,hip=(0,-.17,-.055),twist=-.45,bend=.0,fpR=.55)),(BC,V_(KU3,fpR=.65,hip=(0,-.18,-.03),twist=-.50,bend=-.03,HL=(.08,-.32,.26))),(BD,V_(KU3,fpR=.8,hip=(0,-.18,-.01),twist=-.56,bend=-.06,HL=(.07,-.28,.38),fpL=.25)),(BE,V_(KU3,HL=(.07,-.20,.50),hip=(0,-.16,.0),twist=-.64,bend=-.08,FR=(-.22,.34,.0),fpL=.50,fpR=1.0,HR=(-.28,-.06,-.24),hp=-.10,hy=.30))]),t,.16,YK-.10,R=KF_,wind=(.04,.04,.6*pulse(t,BA,3)+.35*sm(t,BA,35.0)))
    hd=wb('V',S['V']);w_=1-sm(t,35.56,35.76);ch=jaw(hd)-UPD*.070;x0_=S['K']['xf'];closein(S['K'],'K','L',ch);x1_=S['K']['xf'];S['K']['xf']=(x0_[0],x0_[1]*(1-w_)+x1_[1]*w_);hit_(S['K'],'K','L',ch,w_)
    if w_>.5:aim(S['K'],'L',UPD,(.79,.05,.60))
    return ch
def bfstar(c,n,t,s,k=1.):star(c-n*.5,1.05*s*k,CRM,19,.3,.36,1,0,.0,int(t*10)+3);star(c-n*.5,.84*s*k,BKC,19,.3,.36,1,0,.01,int(t*10)+3);star(c-n*.5,.38*s*k,HOTW,12,.1,.30,1,0,.02,int(t*10)+9)
def bfhit(t,S):   # knuckles into the jaw. The bone gives, the head goes with it, and for a moment that is all
    S['ground']='K';h=bfpose(t,S);b=wb('V',S['V']);k=sm(t,34.60,34.70);S['nohead']='K';upfist(S,b,.030-.018*k);ride(S,b,0.,1.);p_,l_,f_=S['cam'];S['cam']=(p_,l_,f_-7.*sm(t,34.60,34.76));S['shk']=.5;S['amb']=0.;dark(S,keyc=lin('#dfe9f8')*.98,key=nz(A([.45,-.80,.25])),rimc='#E11D2E',rimk=1.6+1.4*sm(t,34.70,34.78))
    dent(S,'V',jaw(b),UPD,.012+.028*k,.070)
    def fx(GK,GV,S):
        f=GK['L']['h']+GK['L']['f']*.07;n=nz(C.cam['pos']-f);te=FTE(34.6);R=C.cam['R']
        q=np.random.RandomState(8);m=16;a=te-34.6;V=(A([-.2,-.25,.35])+q.normal(0,.5,(m,3)))*q.uniform(.5,1.5,m)[:,None];X_=GV['hc']+A([.09,-.05,-.07])+V*a*.8;l=np.clip(1-a/.5,0,1);darts(X_,V/np.linalg.norm(V,axis=1)[:,None],.022*l,.0016,WH,.95,0,.65)
        if a<.09:c_=jaw(wb('V',C.S['V']))-UPD*.01;star(c_+n*.05,.115*(1-a/.12),INKC,9,.2,.25,1,0,.02,4);star(c_+n*.05,.085*(1-a/.12),WH,9,.2,.25,1,0,.03,4)
        k2_=sm(t,34.66,34.78)
        for i in range(6):   # red light starts to leak out from between the knuckles
            an=2*pi*i/6+.4;bolt(f+n*.03,f+n*.03+(R[:,0]*math.cos(an)+R[:,1]*math.sin(an))*(.06+.10*k2_),.0020*k2_+.0003,640+i,t,.02,k2_,1,.34)
    S['fx']=fx
def bfface(t,S):   # what it does to him: half an eye shut, half an eye white, the breath knocked out, the whole head going round
    bfpose(t,S);S['only']=('K','L',.24);u=(t-BB)/(BC-BB);V=S['V'];V['hp']=lp(-.20,-.44,u)*1.;V['hr']=float(lp(.30,.52,u));V['hy']=float(lp(-.26,-.62,u));redlight(S);S['amb']=0.;S['shk']=.5
    b=wb('V',V);H=b['HM'];f=-H[:,1];e=b['hc']+H[:,2]*-.012;e_=e+H[:,0]*.045-H[:,2]*.012;S['cam']=(e_+nz(f*.92+H[:,0]*.10+A([.06,-.30,-.10]))*.62,e_,35-3*u);S['roll']=8.+10*u;j=jaw(b);dj=nz(H@A([-.90,.40,.17]));closein(S['K'],'K','L',j-dj*.09);hit_(S['K'],'K','L',j-dj*(.088+.05*u*u),1.);aim(S['K'],'L',dj,H@A([.5,.5,.6]));dent(S,'V',j,dj,.040*(1-.5*u),.080)
    def fx(GK,GV,S):
        c=GV['hc'];R=C.cam['R'];n=R[:,2];void(t,c,2.4);te=FTE(BB);a=te-BB;q=np.random.RandomState(18);m=26;mo=c+GV['HM']@A([.0,-.13,-.075]);V=(GV['HM']@A([-.35,-.9,.10])*1.0+q.normal(0,.42,(m,3)))*q.uniform(.5,2.1,m)[:,None];X_=mo+V*(a*.30+.02)+A([0,0,-.9*a*a]);l=q.uniform(.5,1.,m);ok=np.linalg.norm(X_-C.cam['pos'],axis=1)>.36;darts(X_[ok],(V/np.linalg.norm(V,axis=1)[:,None])[ok],(.016*l)[ok],(.0021*l)[ok],WH,.97,0,.62)   # spit and sweat, hanging in the red
        p=j;[bolt(p+n*.10,p+n*.10+(R[:,0]*math.cos(an)+R[:,1]*math.sin(an))*r_,w_,680+i,t,.02,1.,1,.15) for i,(an,r_,w_) in enumerate(((-2.1,.24,.0011),(-.7,.30,.0014),(.12,.32,.0013),(-1.4,.24,.0010),(1.15,.30,.0010)))]
        lines(t,R[:,0],c,40,col=CRM,a=.8,seed=44,deep=.35)
    S['fx']=fx
def bfa(t,S):   # it goes off
    S['ground']='K';bfpose(t,S);shoot(S,t,[(BA,(.40,-1.22,1.16),(-.30,YK,1.46),50,-8.),(34.86,(.44,-1.34,1.06),(-.28,YK,1.44),60,-12.,'o'),(BB,(.46,-1.40,1.02),(-.28,YK,1.46),58,-13.)]);S['shk']=.4+1.1*win(t,34.77,34.79,34.88,BB);S['amb']=0.
    if t<BA:dark(S,keyc=lin('#a9bddc')*.95,rimc=GOLDH,rimk=1.2)
    else:redlight(S)
    def fx(GK,GV,S):
        c=lp(GK['L']['h'],GV['hc'],.40);n=nz(C.cam['pos']-c)
        if t<BA-1:star(GK['L']['h']+GK['L']['f']*.10+A([-.05,0,.02])+n*.10,.10*(1-(t-34.6)/.18)+.012,WH,8,.2,.25,1,0,.03,4);return
        void(t,c,3.4);k=eo(t,BA,34.85,2.);bfstar(c+n*.15,n,t,.95+.25*math.sin(t*30)*.3,.6+.4*k)
        burst(c-n*.30,t,k,.10,1.9,7,.036,41,.03,br=2);burst(c+n*.16,t,k,.12,.95,4,.017,57,.02,skip=((1.7,3.7),),br=1)
        A0,B0=GK['L']['h'],GK['L']['el'];[bolt(A0+n*.10+A([0,0,.03*j]),B0+n*.14+A([.10,0,-.05*j]),.013,70+j,t,.02,1.,2,.30) for j in(-1,0,1)]   # it crawls down his arm
        cinder(c,t,BA,60,61);lines(t,(0,0,1),c,60,col=CRM,a=.9,seed=36,deep=.4)
    S['fx']=fx
def bfb(t,S):   # his eyes. Half closed. He has already let go of it
    bfpose(t,S);S['V']=None;S['ground']='K';face_(S,'K',.60-.05*sm(t,BC,BD),(.0,-.010),25,7.);S['shk']=.35;redlight(S);S['amb']=0.
    def fx(GK,GV,S):
        c=GK['hc'];R=C.cam['R'];n=R[:,2];void(t,c+R[:,0]*.4-R[:,1]*.3,2.6)
        for j,(x0,y0,x1,y1,w) in enumerate(((-.30,.34,.34,.29,.0045),(.34,-.16,-.06,-.33,.0040),(-.34,-.18,-.16,-.33,.0034))):bolt(c+n*.17+R[:,0]*x0+R[:,1]*y0,c+n*.17+R[:,0]*x1+R[:,1]*y1,w,90+j,t,.02,1.,3,.22)
    S['fx']=fx
def bfd(t,S):   # from above: the fist comes up at us, big, and behind it a face that does not care
    bfpose(t,S);S['V']=None;S['ground']='K';b_=wb('K',S['K']);h=b_['L']['h'];e=lp(h,b_['hc'],.50);u=(t-BC)/(BD-BC);S['cam']=(h+A([-.215+.03*u,-.205,.415-.06*u]),e,66);S['roll']=-16.+7*u;S['shk']=.6;S['amb']=0.;redlight(S)
    def fx(GK,GV,S):
        c=GK['L']['h']+GK['L']['f']*.03;n=nz(C.cam['pos']-c);void(t,c,2.9);C.F.put(A([(-7,-6,.012),(7,-6,.012),(7,7,.012),(-7,7,.012)]),np.r_[lin('#1c0a10'),1.],[(0,1,2),(0,2,3)],0);k=eo(t,BC,BC+.06,2.);R=C.cam['R'];v_=GK['hc']-c;af=math.atan2(v_@R[:,1],v_@R[:,0]);star(c-n*.12,.30*k,CRM,17,.3,.34,1,0,.0,int(t*10)+3);star(c-n*.12,.24*k,BKC,17,.3,.34,1,0,.01,int(t*10)+3);star(c-n*.12,.15,HOTW,11,.1,.30,1,0,.02,int(t*10)+9)
        burst(c-n*.14,t,k,.10,1.3,15,.016,143,.03,skip=((af-.62,af+.62),));A0,B0=GK['L']['h'],GK['L']['el'];bolt(A0+n*.07-A([0,0,.05]),B0+n*.10,.006,171,t,.02,1.,2,.30);cinder(c,t,BC,40,66,(1,5),.4);lines(t,(0,0,1),c,60,col=CRM,a=.9,seed=39,deep=.5)
    S['fx']=fx
def bfc(t,S):   # wide and low: it tears straight up through both of them
    bfpose(t,S);S['ground']='K';shoot(S,t,[(BD,(.30,-2.60,.22),(-.16,YK,1.12),62,7.),(35.66,(.26,-2.40,.18),(-.18,YK,1.24),62,9.),(BE,(.22,-2.25,.16),(-.18,YK,1.40),64,10.)]);S['shk']=1.1;S['amb']=0.;redlight(S);S['lt'].update(keyc=lin('#fff2ee')*.62,shade='#2a0c14',rimk=3.0)
    def fx(GK,GV,S):
        c=lp(GK['L']['h'],GV['hc'],.4);n=nz(C.cam['pos']-c);void(t,c,4.4);C.F.put(A([(-7,-6,.012),(7,-6,.012),(7,7,.012),(-7,7,.012)]),np.r_[lin('#1c0a10'),1.],[(0,1,2),(0,2,3)],0);C.F.put(A([(-7,-1.6,2.62),(7,-1.6,2.62),(7,7,2.62),(-7,7,2.62)]),np.r_[lin('#12060b'),1.],[(0,1,2),(0,2,3)],0);k=eo(t,BD,BD+.07,2.);s_=1+.25*sm(t,35.6,BE)
        bfstar(c,n,t,1.12*s_,.5+.5*k);burst(c-n*.55,t,k,.2,3.4,8,.058,43,.03,br=2);top=c+A([.0,.0,3.6])
        for j in(-1,0,1):bolt(c+A([.05*j,0,.1])-n*.1,top+A([.55*j,0,0]),.055 if j==0 else .034,120+j,t,.02,k,4,.15);bolt(c+A([.05*j,0,-.1])+n*.12,A([.10+.75*j,YK-.35,.02]),.026,130+j,t,.02,k,3,.22)
        cinder(c,t,BD,90,63,(3,10),.5);cracks((.16,YK-.10,0),1.6,sm(t,BD,BD+.10),13,19,.028,0.,.016,'gapu');chunk(CH19,t-BD);lines(t,(0,0,1),c,70,col=CRM,a=.95,seed=37,deep=.45)
    S['fx']=fx
def residue(t,GK,GV,a):   # what is left of it: small black sparks that let go of him one after another
    if a<=0:return
    q=np.random.RandomState(int(t*15)*17+3);R=C.cam['R']
    for G_,n_ in((GV,5),(GK,2)):
        if G_ is None:continue
        o=G_['ch'] if G_ is GV else G_['L']['h']
        for j in range(n_):
            if q.random()>a:continue
            d=R[:,0]*q.uniform(-.24,.24)+R[:,1]*q.uniform(-1,1)*(.42 if G_ is GV else .12);e=nz(R[:,0]*q.normal()+R[:,1]*q.normal());bolt(o+d+R[:,2]*.16,o+d+R[:,2]*.16+e*q.uniform(.16,.34),.013,200+j,t,.02,1.,2,.30)
def s32(t,S):
    shoot(S,t,[(34.98,(-1.05,-1.30,.12),(-.20,YK,1.55),66,6.),(35.30,(-1.0,-1.22,.12),(-.34,YK,2.45),72,2.),(35.6,(-1.0,-1.18,.12),(-.38,YK,2.7),74,0.)]);S['torn']=t>=35.36;dark(S,keyc=lin('#a9bddc')*.95);S['ground']='K';z=z32(t)
    if t<35.58:
        S['V']=put(flow(t,[(34.98,V_(VUPF,hp=-.60,HL=(.36,.22,-.46),HR=(-.36,.20,-.48))),(35.20,V_(VU3,hp=-.30)),(35.36,VU3),(35.6,V_(VU3,bend=.50,hp=.30))]),t,-.52+.10*sm(t,34.6,35.3),YK,z,R=RZ(VY+.9*sm(t,34.98,35.6))@RX(.10*sm(t,35.0,35.4)),wind=(-.04,.04,-1.2));S['V']['front']=0.
    KE=V_(KU3,HL=(.07,-.20,.50),hip=(0,-.16,.0),twist=-.64,bend=-.08,FR=(-.22,.34,.0),fpL=.50,fpR=1.0,HR=(-.28,-.06,-.24),hp=-.10,hy=.30)
    S['K']=put(flow(t,[(34.98,KE),(35.12,V_(KE,HL=(.10,-.28,.44),twist=-.66,hip=(0,-.15,-.01),fpL=.35,hp=.0,hy=.10,eL=(.9,.1,-.6))),(35.30,V_(KE,HL=(.20,-.44,.02),fL=(.0,-.75,.65),nL=(-.2,.65,.7),twist=-.46,hyaw=-.42,bend=.04,hip=(0,-.11,-.05),fpL=.08,fpR=.80,hp=.12,hy=-.14,HR=(-.27,-.04,-.38),fR=(.05,-.2,-1.),nR=(.9,.2,0),eL=(.7,.4,-1.))),(35.6,V_(KE,HL=(.27,-.18,-.44),fL=(-.05,-.5,-.86),nL=(-.9,-.1,.1),twist=-.20,hyaw=-.24,bend=.10,hip=(.02,-.04,-.07),fpL=0.,fpR=.45,hp=.22,hy=-.40,hr=-.06,HR=(-.26,.0,-.52),fR=(.05,-.1,-1.),nR=(.9,.2,0),eL=(.7,.8,-.4)))]),t,.16,YK-.10,R=KF_,wind=(.05,.05,.35*(1-sm(t,35.1,35.5))+.04))
    def fx(GK,GV,S):
        cracks((.16,YK-.10,0),1.2,1.,13,19,.026,0.,.016,'gapu');chunk(CH19,t-34.64);puffd((.16,YK,.03),t,34.62,16,.14,.9,1.9,.35,(0,.6,0),19,'ud')
        if GV is not None:trail([GV['ch']+A([.0,0,-1.5*u-.5]) for u in np.linspace(1,0,12)],.10,GLD,.95*(1-sm(t,35.25,35.40)));trail([GV['ch']+A([.0,-.02,-1.4*u-.45]) for u in np.linspace(1,0,12)],.045,WH,.95*(1-sm(t,35.25,35.40)));lines(t,(0,0,1),GV['ch'],50,a=.9*(1-sm(t,35.2,35.4)),seed=37,deep=.3)
        residue(t,GK,GV,1-sm(t,35.0,35.5));g=A([W.USK[0],W.USK[1],W.UH-.02]);k=sm(t,35.36,35.46);gratelight(.8+.8*k)
        if t>=35.36:impact(g+A([0,0,-.05]),t,35.36,.7,(0,0,1),192,L_('#fff8e2'));chunk(CH19b,t-35.36);puffd((g[0],g[1],g[2]-.1),t,35.36,18,.16,1.1,1.4,-.7,(0,-.2,-1.6),20,'ud');spk(g,t,35.36,40,(0,-.2,-1.),.9,(2,8),.5,53)
    S['fx']=fx
CH19=stoneburst(30,29,(.16,YK-.1,.03),(0,.3,1.),2.4,(.02,.10),(.4,.3,.03));CH19b=stoneburst(40,31,(W.USK[0],W.USK[1],W.UH-.1),(0,-.1,-1.),2.2,(.03,.12),(.5,.4,.03))
# ================================================================ 33. on the roof, right above it
SK=A([W.SKY0[0],W.SKY0[1],0.])
VLP2=V_(VLP,cen=0.)
import rag,pickle,hashlib
BT,THIT=36.57,39.02;UP=8.0;VEND=A([-.68,-.38,.12]);TL=(UP+math.sqrt(UP*UP-2*9.81*.12))/9.81   # he leaves the hole with 8 m/s, so he has 1.6 s in the air. Nothing about that is negotiable
def touch():   # the physical moment his back meets the deck
    if 'c' not in _LMP:q=limp();_LMP['c']=RAG0+next(i for i,(X,_) in enumerate(q.R) if i>200 and (X[:7,2]-rag.RAD[:7]).min()<.004)/240
    return _LMP['c']
def tau(t):return float(np.interp(t,[BT-1,BT,37.12,38.1,THIT,42.],[-1.,0.,.55,1.05,touch(),touch()+1.25*(42-THIT)]))   # story -> physical seconds. pace.py makes the last fall and the landing run in real time
def vb(a):return A([SK[0]+(VEND[0]-SK[0])*a/TL,SK[1]-.1+(VEND[1]-SK[1]+.1)*a/TL,UP*a-4.905*a*a-.93])   # his hips leave the hole at 0
RAG0=.06
def rb(a):return RZ(1.20)@RX(-.15-.62*min(a,RAG0))
def limp():
    if 'q' in _LMP:return _LMP['q']
    fn=HERE+'/limp.pkl';key=hashlib.md5((open(HERE+'/rag.py').read()+repr((UP,RAG0,SPIN,TWI,tuple(VEND)))).encode()).hexdigest()
    if os.path.exists(fn):
        k,q=pickle.load(open(fn,'rb'))
        if k==key:_LMP['q']=q;return q
    p0=V_(VLP2,bend=-.42,hp=-.45,HL=(.24,.10,-.44),HR=(-.27,.16,-.44),FL=(.12,.16,.05),FR=(-.13,.32,.14));q0=put(p0,0.,*vb(RAG0),R=rb(RAG0));b=wb('V',q0);P0=rag.points(b);h=1e-3;v=(vb(RAG0+h)-vb(RAG0-h))/(2*h);cm=(P0*rag.M[:,None]).sum(0)/rag.M.sum();w=-SPIN*nz(P0[1]-P0[2])+TWI*A([0,0,1.]);V0=v+np.cross(np.broadcast_to(w,P0.shape),P0-cm);V0[:,2]+=0.;q=rag.Limp(rig,CFG['V'],p0,P0,V0,2.9,solid=.75);q.rig=None;pickle.dump((key,q),open(fn,'wb'));_LMP['q']=q;return q
_LMP={};SPIN,TWI=1.05,.20
def limpfig(t,wind=(.05,.05,.02)):
    p=limp().pose(tau(t)-RAG0);R,T=p['xf'];p.update(wt=clock(t)*13.,wind=R.T@wnd(t,wind),grav=R.T@A([0,0,-1.]),flo=0.,limp=True);return p
def v33(t):return vb(tau(t+.82))
def r33(t):return rb(max(0.,tau(t+.82)))
def s33(t,S):
    shoot(S,t,[(35.6,(SK[0]-.25,SK[1]-.95,3.5),(SK[0],SK[1]-.05,.0),50,-10.),(35.75,(SK[0]-.25,SK[1]-.95,3.6),(SK[0],SK[1]-.05,.0),52,-10.),(36.00,(SK[0]-.55,SK[1]-2.25,2.5),(SK[0],SK[1]-.10,1.9),58,6.,'o'),(36.6,(SK[0]-.80,SK[1]-2.7,2.3),(SK[0],SK[1]-.45,3.3),56,12.)]);S['keep']={'V':('hc',)} if t>35.98 else None;S['torn']=t>=35.75;S['gust']=1.4*pulse(t,35.75,1.5);S['shk']=1.+.8*win(t,35.6,35.68,35.75,35.78)
    a=t-35.75
    if a>-.02:S['V']=limpfig(t+.82,(.05,.05,-1.1*(1-sm(t,36.0,36.5)))) if tau(t+.82)>RAG0 else put(V_(VLP2,bend=-.42,hp=-.45,HL=(.24,.10,-.44),HR=(-.27,.16,-.44),FL=(.12,.16,.05),FR=(-.13,.32,.14)),t,*vb(max(0.,tau(t+.82))),R=rb(max(0.,tau(t+.82))),wind=(.05,.05,-1.1))
    def fx(GK,GV,S):
        bul=sm(t,35.6,35.75)
        if t<35.75:spk(SK+A([0,0,.25]),t,35.62,16,(0,0,1.),.8,(1,4),.3,60);lines(t,(0,0,1),SK,30,a=.7*bul,seed=81,deep=.2)
        impact(SK+A([0,-.1,.4]),t,35.75,.8,(0,0,1),193,L_('#fff8e2'));chunk(CH20,t-35.75);chunk(CH20b,t-35.75);puffd((SK[0],SK[1],.35),t,35.76,22,.22,1.2,2.0,1.6,(0,0,1.4),21,'rd');spk(SK+A([0,0,.3]),t,35.75,50,(0,0,1.),.8,(4,12),.55,61)
        residue(t,None,dict(GV,ch=GV['ch']-A([0,0,.45])),.45*(1-sm(t,35.9,36.5))) if t>35.8 and GV is not None else None
        if t>35.8 and GV is not None:lines(t,(0,0,1),GV['ch'],36,a=.7*(1-sm(t,36.2,36.6)),seed=82,deep=.2)
        cracks((.38,.0,0),.6,1.,9,5,.018);cracks((-.30,-.02,0),1.1,1.,13,8,.026)
    S['fx']=fx
CH20=stoneburst(44,37,(SK[0],SK[1],.2),(0,-.05,1.),6.0,(.03,.15),(.4,.4,.05));CH20b=stoneburst(20,38,(SK[0],SK[1],.3),(0,-.05,1.),7.0,(.05,.16),(.4,.4,.05),'rust')
# ================================================================ 34. high up, everything slow. 35. his own shadow is waiting
def v34(t):return limp().pose(tau(t)-RAG0)['xf'][1]
VFALL=V_(VLP2,bend=.62,hp=.10,hy=.0,HL=(.26,-.56,.02),HR=(-.30,-.52,.08),fL=None,fR=None,FL=(.16,-.62,.30),FR=(-.15,-.44,.12),fpL=.8,fpR=.9,knL=(.3,-1,.5),knR=(-.3,-1,.4))   # back first, hips lead, everything else still wants to stay up
_qs=lambda R_:(lambda w:w)(R_)
def slerpR(A0,B0,u):
    D=A0.T@B0;c_=max(-1,min(1,(np.trace(D)-1)/2));th=math.acos(c_)
    if th<1e-5:return B0
    w=A([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]])/(2*math.sin(th));return A0@rot(w,th*u)
def rv(t):   # one slow back somersault, then flat on his back
    r0=r33(36.5999);r1=r0@RX(-1.25)
    if t<37.7:return r0@RX(-1.25*(t-36.6)/1.1)
    return slerpR(r1,RLY,sm(t,37.7,38.95))
RLY=RZ(1.08)@A([[0,0,-1.],[1.,0,0],[0,-1.,0]])
def s34(tt,S):
    t=ft(tt);p=v34(tt);S['V']=limpfig(tt,(.05,.05,lp(-.25,.5,sm(t,37.5,38.1))));S['ink']=0.;S['torn']=True
    c0=p+A([0,0,.05]);d_=kf(t,[(36.6,(1.35,-1.55,-.35)),(37.3,(1.10,-1.65,.80)),(38.1,(.55,-1.25,1.95))]);S['cam']=(c0+d_*1.12,c0,46);S['roll']=float(kf(t,[(36.6,-6.),(37.3,-34.),(38.1,-52.)]));S['shk']=.3;S['keep']={'V':('hc','hip')}
    def fx(GK,GV,S):
        cracks((.38,.0,0),.6,1.,9,5,.018);cracks((-.30,-.02,0),1.1,1.,13,8,.026);q=np.random.RandomState(4)
        for i in range(14):
            o=p+(q.random(3)*2-1)*A([1.2,1.2,.9])+A([0,0,.5*(t-36.6)*q.uniform(-.6,.6)]);R_=rotv(A([nz(q.normal(size=3))]),A([t*q.uniform(1,3)]))[0]
            v_=nz(o-C.cam['pos']);h_=GV['hc']-C.cam['pos']
            if np.linalg.norm(o-C.cam['pos'])>1.3 and np.linalg.norm(o-p)>.8 and np.linalg.norm(h_-v_*(h_@v_))>.34:   # no stone in front of his face
                C.fr.add(W.move(BITS[i%6],R_,o))
        if t>=37.30:
            a=t-37.30;h=v34(37.12+.7*.98/1.5)+A([.10,-.45,-.05]);lanternmesh(h+A([.35*a,-.42*a,.45*a-.95*a*a]),RZ(a*2.5)@RX(a*3.))
            if a<.14:star(h,.20*(1-a/.14),WH,8,.2,.2,1,0,.03,5)
    S['fx']=fx
BITS=[W.rock(50+i,.05+.02*(i%3),(1,.8,.7),'rub' if i%2 else 'rust') for i in range(6)]
def rest(t):   # after the slam: the body jumps once, a hand's width, and dies
    a=t-THIT;b=.17*math.sin(pi*cl(a/.24)) if a<.24 else .035*math.sin(pi*cl((a-.24)/.13)) if a<.37 else 0.;return VEND+A([.05*min(1,a/.3),-.02*min(1,a/.3),b])
def s35(t,S):
    S['torn']=True;S['ink']=1.;S['inklag']=0.
    p=v34(t);S['V']=limpfig(t,(.05,.05,(.47*sm(t,38.1,38.5) if t<THIT else .47*math.exp(-(t-THIT)*11))+.02));S['V']['flo']=.55*(1-sm(t,THIT,THIT+.25));S['sunk']=.10+.10*sm(t,38.6,39.0) if t<THIT else .20*(1-sm(t,39.0,39.1))
    if t<38.50:   # we stay up there. He gets smaller, his shadow gets bigger
        p0=v34(38.1);u=(t-38.1)/.68;ue=u*u*(3-2*u);S['cam']=(p0+A([.616,-1.40,2.234-1.35*u*u]),lp(p+A([0,0,.05]),A([VEND[0],VEND[1],1.2]),.40*ue),46+6*ue);S['roll']=-52.+40*ue;S['shk']=.3+.3*ue;S['keep']={'V':('hc','hip')}
    else:   # on the deck, looking at the place where he is going to be
        shoot(S,t,[(38.50,(.62,-1.80,.15),(LPT()[0]+.30,LPT()[1],1.55),70,-7.),(38.90,(.52,-1.72,.14),(LPT()[0]+.30,LPT()[1],.80),68,-6.),(39.02,(.52,-1.72,.14),(LPT()[0]+.32,LPT()[1],.40),66,-5.),(39.10,(.50,-1.70,.13),(LPT()[0]+.32,LPT()[1],.32),64,4.,'o'),(39.6,(.36,-1.52,.16),(LPT()[0]+.30,LPT()[1],.24),60,1.)])
    def fx(GK,GV,S):
        cracks((.38,.0,0),.6,1.,9,5,.018);cracks((-.30,-.02,0),1.1,1.,13,8,.026);cracks((LPT()[0],LPT()[1],0),1.7,sm(t,THIT,THIT+.06),16,14,.030);lanternmesh(A([.62,-.86,.025]),RZ(.5)@RY(1.50)) if t>39.3 else None
        if t<THIT:lines(t,(0,0,1),p,52,a=.9*sm(t,38.2,38.5),seed=91,deep=.3)
        else:lines(t,(0,0,-1),LPT()+A([0,0,.8]),30,a=.7*(1-sm(t,39.02,39.2)),seed=92,deep=.2)
        if t>=THIT:heavy(t,THIT,LPT()+A([0,0,.02]),(0,0,1),3,194,SLA,0.);shockwave((LPT()[0],LPT()[1],.03),FTE(THIT),THIT,2.1,.50,.26,WH,1.,54,5);chunk(CH35_(),t-THIT)
        puffd((LPT()[0],LPT()[1],.03),FTE(THIT),THIT,26,.17,.95,3.1,.42,(-.3,.9,0),22,'rd')
        if t>=39.10:
            a=t-39.10;h=A([.10,-.35,.02])   # the lantern comes down after him
            if a<.20:lanternmesh(A([.62,-.86,.025+3.2*(1-a/.20)*(.6+.4*(1-a/.2))]),RZ(a*6)@RX(a*9))
            else:puffd((.62,-.86,.03),t,39.30,5,.05,.4,.6,.1,(0,0,0),25,'rd')
    S['fx']=fx
LPT=lambda:_LMP.setdefault('l',limp().R[int((touch()-RAG0)*240)][0][[0,3]].mean(0)*A([1,1,0]))
CH35_=lambda:_LMP.setdefault('ch',stoneburst(46,47,(LPT()[0],LPT()[1],.03),(0,-.1,1.),2.6,(.02,.11),(.5,.35,.03)))
# ================================================================ 36. a taped hand on the edge
def lies():p=dict(limp().pose(9.));R,T=p['xf'];p.update(wt=0.,wind=R.T@A([.05,.04,.0]),grav=R.T@A([0,0,-1.]),flo=0.,limp=True);return p
def s36(t,S):   # a taped hand on the edge, then all of him
    shoot(S,t,[(39.6,(1.95,1.02,.40),(.10,1.72,.42),46,-4.),(40.2,(1.92,.92,.44),(.10,1.60,.62),46,-2.),(40.7,(1.86,.72,.52),(.02,1.35,.86),48,1.)]);S['keep']={'K':('hc',)} if t>39.98 else None;S['torn']=True;S['ink']=1.;S['inklag']=0.;S['V']=lies()
    e=A([SK[0]-.10,SK[1]-.82,.33]);T0=39.66   # the near edge of the hole
    k=kf(t,[(39.6,(SK[0]+.06,SK[1]-.42,-1.62)),(39.80,(SK[0]+.06,SK[1]-.42,-1.44)),(39.92,(SK[0]+.06,SK[1]-.42,-1.50)),(40.22,(SK[0]+.08,SK[1]-.46,-.10),'s'),(40.42,(SK[0]+.12,SK[1]-.88,.22),'s'),(40.58,(SK[0]+.16,SK[1]-1.20,.0),'a'),(40.7,(SK[0]+.16,SK[1]-1.24,0.))])
    S['K']=put(flw(t,[(39.6,V_(KTM,HL=(.20,-.30,.50),HR=(-.20,.02,.36),bend=.10,twist=.0,side=.0,FL=(.18,.04,.10),FR=(-.16,.12,.08))),(39.92,V_(KTM,HL=(.20,-.30,.50),HR=(-.24,-.26,.50),bend=.16,twist=.0,side=.0,FL=(.18,.04,.10),FR=(-.16,.12,.08))),(40.08,V_(KTM,HL=(.24,-.28,.0),HR=(-.25,-.25,.0),bend=.44,twist=.0,side=-.06,FL=(.20,-.02,.70),FR=(-.17,.12,.20))),(40.24,V_(KTM,HL=(.26,-.24,-.40),HR=(-.26,-.24,-.40),bend=.56,twist=.0,side=-.10,FL=(.20,-.30,.66),FR=(-.18,.06,.30))),(40.42,V_(KTM,HL=(.32,-.10,-.42),HR=(-.32,-.24,-.40),bend=.60,twist=.10,side=.0,FL=(.20,-.44,.36),FR=(-.18,.02,.62))),(40.58,V_(LAND,hip=(0,.0,-.40))),(40.7,V_(LAND,hip=(0,0,-.34),bend=.44,hp=.10))]),t,*k,R=.10,wind=(.05,.05,.2));hk=1-sm(t,40.30,40.46)
    if hk>0:
        f1=sm(t,39.62,39.70);f2=sm(t,39.86,39.94);reach(S['K'],'L',lp(wb('K',S['K'])['L']['h'],e+A([.24,.035,.050+.30*(1-f1)]),hk));reach(S['K'],'R',lp(wb('K',S['K'])['R']['h'],e+A([-.14,.055,.050+.25*(1-f2)]),hk*sm(t,39.78,39.86)))
        for L_,f_ in(('L',f1),('R',f2)):   # fingers over the rim, palm on top: he pulls himself up on them
            q_=wb('K',S['K'])[L_];w_=hk*f_;v_=nz(q_['h']-q_['el']);aim(S['K'],L_,nz(v_*(1-w_)+A([0,-1.,-.30])*w_),A([0,-.25,-1.]));S['K']['k'+L_]=tuple(4.0*(1-w_)+c_*w_ for c_ in(1.7,1.6,1.7,1.9))
    def fx(GK,GV,S):
        lanternmesh(A([.62,-.86,.025]),RZ(.5)@RY(1.50));cracks((.38,.0,0),.6,1.,9,5,.018);cracks((-.30,-.02,0),1.1,1.,13,8,.026);cracks((LPT()[0],LPT()[1],0),1.7,1.,16,14,.030)
        spk(e+A([.24,0,.05]),t,39.70,12,(0,-.5,1.),.8,(1,3),.3,62,.007);puffd((e[0]+.24,e[1],.36),t,39.70,6,.05,.4,.6,.1,(0,-.2,0),26,'rd');spk(e+A([-.14,0,.05]),t,39.94,10,(0,-.5,1.),.8,(1,3),.3,64,.007);puffd((SK[0]+.16,SK[1]-1.2,.03),t,40.58,10,.11,.6,1.,.2,(0,0,0),24,'rd')
        for i in range(3):u=((t*.5+i/3)%1);lobes(A([SK+A([.1*math.sin(i*3+t)+.3,.1,.35+1.0*u])]),A([.16*math.sin(pi*u)]),A([[.2,0,1.]]),'rd',.75,i,1.4)
    S['fx']=fx
# ================================================================ 37. back to the first place
def s37(t,S):   # he looks down, tests the hand, looks at us. Black cloth, and we are back at the first frame
    if t<41.84:shoot(S,t,[(40.7,(-.62,-1.95,.42),(.10,.02,.92),50,4.),(41.20,(-.74,-1.72,.88),(.12,.04,1.20),44,1.),(41.84,(-.84,-1.40,1.14),(.14,.05,1.34),40,-2.)]);S['keep']='K'
    else:S['cam']=(A(C1a[0]),A(C1a[1]),C1a[2]);S['roll']=C1a[3]
    S['torn']=True;S['ink']=1.;S['inklag']=0.;S['gust']=1.4*sm(t,41.4,41.7);S['ground']='K'
    S['V']=lies();sh=.0*math.sin((t-41.0)*2*pi*7.5)*win(t,40.94,41.0,41.14,41.24)
    B0=V_(GD,hip=(0,0,-.06),bend=.04,HL=(.24,-.14,-.36),kL=LOOSE,HR=(-.24,-.10,-.40),kR=LOOSE,hy=.05,hp=.36)
    p=flw(t,[(40.7,V_(B0,hip=(0,.04,-.16),bend=.24,hp=.40)),(40.92,V_(B0,HL=(.18,-.34,-.16),hp=.38)),(41.22,V_(B0,HL=(.18,-.36,-.10),kL=FS,hp=.22)),(41.40,V_(B0,HL=(.20,-.32,-.16),kL=FS,hp=.04,hy=.42,hr=.08,twist=.14),'o'),(42.,V_(B0,HL=(.20,-.30,-.18),kL=FS,hp=.02,hy=.46,hr=.06,twist=.16))]) if t<41.84 else V_(GD,hip=(0,.0,-.16),bend=.24)
    p['HL']=A(p['HL'])+A([sh,0,sh*.6]);S['K']=put(p,t,float(kf(t,[(40.7,.30),(41.0,.18),(42,.18)])) if t<41.84 else .20,.06,R=KF_,wind=(.05+.5*sm(t,41.45,41.75),.05,.03));S['live']['K']=('guard',.6*(1-sm(t,41.7,41.84)))
    if t<41.84:S['K']=go(S['K'])
    def fx(GK,GV,S):
        lanternmesh(A([.62,-.86,.025]),RZ(.5)@RY(1.50));cracks((.38,.0,0),.6,1.,9,5,.018);cracks((-.30,-.02,0),1.1,1.,13,8,.026);cracks((LPT()[0],LPT()[1],0),1.7,1.,16,14,.030)
        if t>41.42:
            k=t-41.42;R_=C.cam['R'];o=C.cam['pos']-R_[:,2]*1.2
            for i in range(18):
                q=np.random.RandomState(300+i);x=-1.6+(k-q.uniform(0,.30))*q.uniform(5.,9.)
                if -1.5<x<1.8:h=q.uniform(-1.,1.);L_n=q.uniform(.3,.8);ribbon([o+R_[:,0]*(x-L_n*u)+R_[:,1]*(h+.03*math.sin(u*4+i)) for u in np.linspace(1,0,10)],q.uniform(.004,.009)*np.sin(np.linspace(0,pi*.95,10)),WH,.9,0)
            u=(t-41.72)/.28
            if 0<u<1:   # black cloth goes across the lens, edge to edge
                n=26;Y=np.linspace(-1.2,1.2,n);hw=.5*math.tan(C.cam['fov']/2)*9/16;o2=C.cam['pos']-R_[:,2]*.5;xl=-hw*1.5+hw*2.45*u;xr=xl-hw*14;ed=lambda s_:.10*hw*np.sin(Y*5+s_-u*7)+.16*hw*(np.floor((Y+2)*4.5)%2)
                V_1=np.concatenate([o2+R_[:,0]*(xl+ed(0.))[:,None]+R_[:,1]*(Y*hw*2)[:,None],o2+R_[:,0]*(xr+ed(2.))[:,None]+R_[:,1]*(Y*hw*2)[:,None]]);C.F.put(V_1,np.r_[lin('#101014'),1.],[(i,i+1,n+1+i) for i in range(n-1)]+[(i,n+1+i,n+i) for i in range(n-1)]+[(n+1+i,i+1,i) for i in range(n-1)]+[(n+i,n+1+i,i) for i in range(n-1)],0)
    S['fx']=fx
SHOTS+=[(8.2,s11),(9.7,s12),(10.8,s13),(12.6,s14),(13.4,s15),(14.3,s16),(16.6,s17),(17.6,s18),(18.3,s19),(19.05,s20),(21.2,s21),(22.35,s22),(22.7,s23),(23.4,s24),(24.1,s25),(25.14,s25),(26.2,s26),(27.7,s27),(29.2,s28),(30.4,s29),(31.8,s30),(33.0,s30),(33.42,sfist),(33.78,sdrive),(34.2,s31),(34.34,sride),(34.6,bfhit),(34.78,bfa),(BB,bfface),(BC,bfb),(BD,bfc),(BE,lambda t,S:s32(ft(t),S)),(36.42,lambda t,S:s33(ft(t),S)),(37.12,s34),(38.1,s35),(38.50,s35),(39.6,s36),(40.7,s37)]
SHOTS.sort(key=lambda q:q[0])
FK['K']+=[(8.2,'strain'),(8.9,'focus'),(9.12,'grin'),(9.7,'focus'),(10.0,'strain'),(10.8,'strain'),(11.9,'focus'),(12.3,'smirk'),(12.6,'smirk'),(14.15,'smirk'),(14.3,'focus'),(14.98,'strain'),(15.35,'focus',(0,.3)),(15.9,'smirk'),(19.05,'smirk'),(19.22,'angry'),(20.38,'yell'),(20.66,'focus'),(22.35,'focus'),(22.68,'shock'),(22.82,'strain'),(23.2,'strain'),(23.4,'strain'),(23.60,'focus',(-.15,.4)),(23.92,'angry'),(24.1,'angry'),(24.46,'sigh'),(24.80,'strain'),(25.14,'strain'),(25.52,'sigh'),(25.92,'cold'),(27.7,'cold'),(29.2,'cold'),(30.4,'cold'),(31.8,'focus',(0,-.2)),(32.06,'focus',(-.35,.7)),(32.50,'smirk',(0,-.2)),(32.9,'calm'),(33.12,'sigh'),(33.34,'calm',(-.1,.5)),(33.78,'cold'),(34.6,'cold'),(35.06,'cold'),(35.24,'calm'),(35.46,'cold'),(35.8,'cold'),(36.0,'calm',(-.3,.5)),(36.26,'sigh'),(39.4,'strain'),(40.6,'focus'),(40.7,'focus'),(41.16,'smirk'),(41.8,'focus')]
FK['V']+=[(8.2,'angry'),(10.2,'angry'),(12.6,'focus'),(13.3,'smirk'),(14.3,'yell'),(15.16,'smirk'),(15.95,'focus'),(16.6,'smirk'),(16.80,'focus',(0,1.)),(17.05,'shock',(0,1.)),(17.6,'dread',(0,1.)),(18.3,'dread',(0,.8)),(18.56,'dread',(-.5,.6)),(18.92,'angry'),(19.05,'angry'),(19.40,'strain'),(19.90,'shock'),(20.45,'shock'),(20.64,'strain'),(21.2,'strain'),(21.40,'yell'),(22.12,'angry'),(22.5,'yell'),(22.95,'angry'),(26.2,'yell'),(27.7,'angry'),(29.2,'angry'),(29.66,'yell'),(30.05,'smirk'),(30.4,'smirk'),(31.8,'angry'),(33.2,'focus',(.2,.4)),(33.78,'angry',(.2,.6)),(33.92,'shock',(.2,.9)),(34.10,'dread',(.2,.9)),(34.2,'dread',(.0,.6)),(34.34,'dread',(.1,1.)),(34.6,'crit'),(35.46,'gone'),(36.3,'out')]
