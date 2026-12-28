# ---------------------------------------------------------------- BRANT. Body axes: +x own left, -y forward, hands relative to the chest top
CUF=(3.9,4.1,4.2,4.3)
ST=dict(FL=(.20,-.36,0),FR=(-.24,.38,0),fyL=.10,fyR=-.80,fpR=.24,knL=(.32,-1,0),knR=(-.70,-.9,0),hip=(0,-.02,-.20))
GD=P(**{**ST,**dict(bend=.26,twist=-.30,hyaw=-.10,side=.03,hy=.34,hp=-.10,HL=(.12,-.40,-.05),HR=(-.17,-.27,-.10),fL=(-.15,-.35,.95),fR=(.10,-.30,.95),nL=(-.95,.25,-.05),nR=(.95,.25,-.05),kL='fist',kR='fist',eL=(.75,.35,-.9),eR=(-.75,.35,-.9))})
def V_(b,**k):o=dict(b);o.update({a:(A(v,float) if isinstance(v,(tuple,list)) and a not in('kL','kR') else v) for a,v in k.items()});return o
_n=dict(fL=None,fR=None)
RXW=V_(GD,twist=-.72,hyaw=-.46,hip=(-.03,.13,-.28),bend=.26,hy=.62,HR=(-.36,.00,-.12),fR=(.05,-.75,.55),HL=(.10,-.42,-.03),eR=(-.8,.8,-.3))
RXH=V_(GD,twist=.58,hyaw=.62,hip=(.03,-.24,-.24),bend=.30,hy=-.86,fpR=.95,fyR=-.25,HR=(-.12,-.58,-.02),HL=(.20,-.14,-.16),fL=(-.2,-.4,.9),eR=(-1.,.15,-.1),nR=(.3,0,-1.),fR=None)
LHW=V_(GD,twist=.50,hyaw=.42,hip=(.04,.10,-.28),bend=.26,hy=-.42,HL=(.44,-.06,-.14),fL=(-.1,-.8,.4),eL=(1.,.5,.0),HR=(-.15,-.27,-.06))
LHH=V_(GD,twist=-.58,hyaw=-.58,hip=(-.04,-.20,-.24),bend=.30,hy=.80,fyL=-.45,fpL=.35,HL=(.06,-.52,-.04),eL=(1.,.1,.25),fL=None,nL=(-.4,.1,-.9),HR=(-.18,-.22,-.08))
RHW=mir(LHW);RHH=mir(LHH)
for q in(RHW,RHH):
    for k in('FL','FR','fyL','fpL','knL','knR'):q[k]=GD[k]
RHW['fyR'],RHW['fpR']=GD['fyR'],GD['fpR'];RHH['fyR'],RHH['fpR']=-.25,.95
LGW=V_(GD,twist=.40,hyaw=.20,hip=(.03,.05,-.36),bend=.50,hy=-.36,hp=-.34,HL=(.36,-.02,-.40),fL=(-.05,-.8,-.1),eL=(.9,.9,-.2),HR=(-.14,-.30,-.02))
LGH=V_(GD,twist=-.56,hyaw=-.52,hip=(-.02,-.14,-.33),bend=.44,hy=.58,hp=-.36,HL=(.06,-.52,-.20),eL=(.9,.4,-.7),fL=None,HR=(-.17,-.25,-.02))
RUW=V_(GD,twist=-.56,hyaw=-.42,hip=(-.03,.07,-.46),bend=.52,hy=.50,hp=-.40,HR=(-.30,.02,-.44),fR=(.0,-.8,-.2),eR=(-.8,.9,-.2),HL=(.12,-.36,-.02))
RUH=V_(GD,twist=.56,hyaw=.58,hip=(.02,-.16,-.16),bend=.12,hy=-.62,hp=-.18,fpR=.6,HR=(-.10,-.50,-.06),eR=(-.6,.5,-1.),nR=(0,.9,.3),fR=None,HL=(.20,-.12,-.16))
LUW=mir(RUW);LUH=mir(RUH)
for q in(LUW,LUH):
    for k in('FL','FR','fyL','fyR','fpL','knL','knR'):q[k]=GD[k]
KIND=dict(RX=(RXW,RXH,'R',(.05,.00),1.,.0),LH=(LHW,LHH,'L',(-.17,-.03),.85,.0),RH=(RHW,RHH,'R',(.24,-.05),.9,.0),LG=(LGW,LGH,'L',(-.04,-.27),.85,.25),RU=(RUW,RUH,'R',(.10,-.24),1.,.55),LU=(LUW,LUH,'L',(-.08,-.24),1.,.55))
def combo(t,t0,hits,base=GD,end=None):   # chains punches with real wind-ups; returns the pose and the fists that are touching
    K=[(t0,base)];act=[];lt_=t0
    for h,kd in hits:
        W_,H_,L,xz,k,up=KIND[kd] if isinstance(kd,str) else kd;K+=[(max(lt_+.05,h-.13),W_,'s'),(h,H_,'i'),(h+.075,H_)];lt_=h+.075;w=sm(t,h-.055,h)*(1-sm(t,h+.075,h+.17))
        if w>0:act.append((L,xz,w,up))
    K.append((lt_+.26,end or base));return pk(t,K),act
def touch(act,lung=1.,lim=.62):   # step in or out so the arm meets the shell at its natural length, then lock the knuckles on it
    def f(GK,p):
        for L,xz,w,up in act:
            R,T=p['xf'];G=rig.body(cast.BR,dict(p));sh=R@G[L]['sh']+T;c=GK['cp'](*xz);v_=c-sh;fl_=max(.08,.625**2-v_[1]**2-v_[2]**2)**.5;e=(v_[0]-fl_)*w*lung;p['xf']=(R,T+A([max(-lim,min(lim,e)),0,0]));hitB(p,GK,L,xz,w,up=up)
    return f
def reg(hits):
    for h,kd in hits:_,_,_,xz,k,_u=KIND[kd] if isinstance(kd,str) else kd;HITS.append((h,xz[0],xz[1],k))
LUNGE=P(hip=(.0,-.06,-.22),hyaw=.30,hpit=.08,bend=.22,twist=.36,side=-.04,hy=-.58,hp=-.10,FL=(.30,.44,0),FR=(-.16,-.50,0),fyL=.95,fyR=.10,fpL=.30,knL=(.8,-.7,0),knR=(-.2,-1.,0),HL=(.22,-.14,-.20),HR=(-.12,-.60,.00),fL=(-.2,-.5,.8),nL=(-1.,.2,0),nR=(.3,0,-1.),kL='fist',kR='fist',eL=(.9,.7,-.6),eR=(-1.,.2,-.1))
SHOCKED=V_(GD,hip=(.0,.10,-.32),bend=.36,twist=-.30,hyaw=-.12,hy=.30,hp=-.24,HL=(.14,-.38,.02),HR=(-.20,-.20,-.02),FL=(.22,-.40,0),FR=(-.24,.42,0))   # stunned, but still in a low fighting guard
BLOCK=V_(LUNGE,twist=.0,hyaw=.10,hip=(.02,.06,-.30),bend=.34,hy=.0,hp=.02,HL=(-.03,-.34,.06),HR=(.03,-.30,.00),fL=(-.22,-.10,1.),fR=(.22,-.10,1.),nL=(.1,1.,.1),nR=(-.1,1.,.1),eL=(1.,-.1,-.7),eR=(-1.,-.1,-.7))
FLY=P(hip=(0,.20,-.20),hyaw=.16,hpit=.30,bend=.72,twist=.16,hp=-.52,hy=-.16,side=-.06,FL=(.19,-.46,.16),FR=(-.16,-.20,.02),fyL=.12,fyR=-.12,fpL=-.55,fpR=-.25,knL=(.45,-1,.7),knR=(-.35,-1,.6),HL=(.30,-.42,.06),HR=(-.26,-.46,-.10),fL=(-.1,-.7,.6),fR=(.1,-.7,.5),nL=(.1,1.,.1),nR=(-.1,1.,.1),kL='fist',kR='fist',eL=(1.,.2,-.4),eR=(-1.,.2,-.4))
SKID=V_(FLY,hip=(0,.10,-.50),hpit=.42,bend=.50,twist=-.24,hyaw=.10,hy=.10,hp=-.72,side=-.04,FL=(.24,-.56,0),FR=(-.26,.34,0),fpL=-.12,fpR=.55,fyL=.30,fyR=-.45,HL=(.36,-.34,-.06),HR=(-.24,-.30,-.60),fR=(-.1,-.5,-.9),kR='claw',knL=(.5,-1,.3),knR=(-.5,-1,-.1),eR=(-1.,.3,.2))
CRASH=V_(FLY,hip=(0,.12,-.42),hpit=-.1,bend=.40,hp=-.05,hr=.12,side=.10,FL=(.24,-.56,.04),FR=(-.20,-.42,.10),HL=(.46,-.10,-.18),HR=(-.48,-.02,-.16),kL='relax',kR='relax',fL=None,fR=None,nL=(-.4,-.6,-.6),nR=(.4,-.6,-.6),eL=(.9,.8,-.2),eR=(-.9,.8,-.2))
KNEEL=P(hip=(0,.04,-.46),hyaw=-.12,bend=.60,twist=-.20,hp=-.44,hy=.20,FL=(.20,-.34,0),FR=(-.20,.40,0),fyL=.12,fyR=-.35,fpR=.85,knL=(.3,-1,0),knR=(-.3,-.8,-.6),HL=(.22,-.34,-.40),HR=(-.30,-.22,-.44),kL='fist',kR='fist',fL=(-.1,-.7,-.4),fR=(.1,-.7,-.4),eL=(.9,.5,-.1),eR=(-.9,.6,-.1))
STOMP=V_(KNEEL,hip=(-.02,-.02,-.36),FR=(-.18,-.40,.18),fpR=-.10,fyR=-.10,FL=(.22,.26,0),fyL=.70,fpL=.35,bend=.50,twist=.24,hy=-.16,hp=-.34,HL=(.32,-.20,-.24),HR=(-.40,.10,-.24),knL=(.7,-.8,0),knR=(-.3,-1,.2))
STOMPU=V_(STOMP,FR=(-.18,-.34,.46),hip=(.02,.04,-.30))
LEAPE=P(hip=(0,0,-.02),hyaw=.30,hpit=.10,bend=.18,twist=.60,side=-.10,hy=-.55,hp=-.12,FL=(.18,.42,.26),FR=(-.14,-.20,.44),fpL=1.0,fpR=.55,fyL=.3,fyR=-.05,knL=(.3,-1,-.2),knR=(-.2,-1,.4),HL=(.30,.02,-.22),HR=(.06,-.20,.02),kL='fist',kR='fist',fL=(-.1,-.7,.4),fR=(.75,.45,.30),nR=(.2,.3,-1.),eL=(.8,.9,-.2),eR=(-.75,-1.,.35))
LEAPW=V_(LEAPE,twist=-.35,hyaw=-.15,hy=.30,HR=(-.30,-.06,.05),fR=(.3,-.4,.8),eR=(-.9,.4,.2),HL=(.20,-.42,.02),bend=.06,FR=(-.14,-.34,.50))
LAND=P(hip=(0,.02,-.44),hyaw=-.10,bend=.58,twist=-.18,hp=-.42,hy=.18,FL=(.30,-.30,0),FR=(-.28,.30,0),fyL=.25,fyR=-.7,fpR=.35,knL=(.5,-1,0),knR=(-.8,-.8,0),HL=(.26,-.32,-.34),HR=(-.36,.04,-.30),kL='fist',kR='fist',fL=(-.1,-.7,.3),fR=(.1,-.6,.1),eL=(.9,.5,-.3),eR=(-.8,.9,-.2))
DUCK=V_(GD,hip=(0,.05,-.50),bend=.66,twist=-.20,hp=-.46,HL=(.13,-.33,.05),HR=(-.14,-.27,.03),side=.10)
HANGP=P(hip=(0,0,0),hyaw=.0,hpit=-.05,bend=.16,twist=-.20,side=-.14,hp=.0,hy=.15,HL=(.24,-.16,.33),HR=(-.36,-.16,-.24),kL='relax',kR='fist',fL=(-.1,0,1.),nL=(0,-1.,0),fR=(.1,-.6,.5),eL=(1.,.1,-.5),eR=(-.9,.6,-.4),FL=(.17,-.34,.40),FR=(-.16,-.10,.34),fpL=.35,fpR=.75,knL=(.4,-1,.4),knR=(-.4,-1,.3),cen=1.0)
HANGK=V_(HANGP,FL=(.18,-.40,.50),FR=(-.17,-.26,.42),bend=.34,side=-.08,hp=-.12)
HANGW=V_(HANGP,twist=-.74,HR=(-.52,.12,.02),bend=.10,fR=(.1,-.4,.9),FL=(.18,-.30,.46),FR=(-.17,.02,.36),hy=.50)
HANGH=V_(HANGP,twist=.42,side=-.20,HR=(-.16,-.46,.30),bend=.18,FL=(.17,-.38,.46),FR=(-.16,-.06,.44),hy=-.05,hp=-.30,hr=.14,eR=(-1.,-.6,-.35),fR=(.35,-.5,.8))
SHOVEW=V_(GD,twist=.0,hyaw=.0,hip=(0,.08,-.34),bend=.40,hy=.0,hp=-.22,HL=(.20,-.16,-.16),HR=(-.20,-.16,-.16),kL='open',kR='open',fL=(0,-.35,1.),fR=(0,-.35,1.),nL=(0,-1.,-.2),nR=(0,-1.,-.2),eL=(.9,.7,-.5),eR=(-.9,.7,-.5))
SHOVEH=V_(SHOVEW,hip=(0,-.20,-.22),bend=.34,HL=(.15,-.56,-.02),HR=(-.15,-.56,-.02),fpR=.6,eL=(1.,.2,-.5),eR=(-1.,.2,-.5))
COIL=P(hip=(-.04,.12,-.42),hyaw=-.35,hpit=.05,bend=.40,twist=-.62,side=.10,hp=-.24,hy=.46,FL=(.22,-.52,0),FR=(-.26,.40,0),fyL=.05,fyR=-.95,fpR=.20,knL=(.25,-1,0),knR=(-.9,-.6,0),HL=(.10,-.42,-.10),HR=(-.42,.18,-.10),kL='fist',kR='fist',fL=(-.15,-.4,.9),fR=(.0,-.75,.5),nL=(-1.,.2,0),nR=(1.,.2,0),eL=(.8,.4,-.8),eR=(-.7,1.,-.1))
COILD=V_(COIL,hip=(-.04,.14,-.56),bend=.62,hp=-.44,HR=(-.38,.10,-.34),fR=(.05,-.8,-.1),HL=(.12,-.36,-.06))
RISE=P(hip=(0,-.06,-.16),hyaw=.10,bend=.20,twist=.20,hp=-.52,hy=-.18,FL=(.22,-.40,0),FR=(-.22,.34,0),fyL=.10,fyR=-.75,fpR=.50,knL=(.3,-1,0),knR=(-.7,-.9,0),HL=(.26,-.06,-.24),HR=(-.08,-.42,.06),kL='fist',kR='fist',fR=(.05,-.25,1.),nR=(0,1.,.2),fL=(-.1,-.5,.7),eL=(.9,.8,-.2),eR=(-.5,-.3,-1.))
UPCUT=P(hip=(0,-.04,.02),hyaw=.45,hpit=-.05,bend=-.10,twist=.62,side=.10,hp=-.42,hy=-.60,FL=(.16,-.12,.30),FR=(-.15,.34,.02),fpL=.55,fpR=1.05,fyL=.1,fyR=-.3,knL=(.25,-1,.3),knR=(-.3,-1,0),HL=(.32,.06,-.26),HR=(-.06,-.24,.50),kL='fist',kR='fist',fR=(.04,-.12,1.),nR=(.1,1.,.1),fL=(-.1,-.6,.3),eL=(.8,.9,-.2),eR=(-1.,-.2,-.2))
def stride(ph,A_=.46,H=.25,w=.09):
    o=[]
    for s,q in((1,ph),(-1,ph+pi)):c_,s_=math.cos(q),math.sin(q);z=H*max(0,s_)**.9+(H*.7*max(0,s_)*max(0,c_));o.append((A([s*w,A_*c_-.04,z]),.9*max(0,c_)*(1 if s_>0 else .3)-.25*max(0,-c_)*max(0,s_)))
    return o
def run(ph,lean=.42,**k):
    (fl_,pl_),(fr_2,pr)=stride(ph);c_=math.cos(ph);b=dict(FL=fl_,FR=fr_2,fpL=pl_,fpR=pr,fyL=.08,fyR=-.08,hip=(0,-.05,-.17+.05*abs(math.sin(ph))),tilt=lean*.35,bend=lean*.6,twist=.32*c_,hy=-.20*c_,hp=-lean*.75,HL=(.29,.02-.32*c_,-.22-.05*c_),HR=(-.29,.02+.32*c_,-.22+.05*c_),kL='fist',kR='fist',fL=(-.1,-.6,.5),fR=(.1,-.6,.5),eL=(.6,1.,-.3),eR=(-.6,1.,-.3),knL=(.15,-1,.1),knR=(-.15,-1,.1));b.update(k);return P(**b)
# ---------------------------------------------------------------- KRAG
KF_=dict(FL=(.46,-.26,0),FR=(-.46,.28,0),fyL=.30,fyR=-.60,knL=(.55,-1,0),knR=(-.8,-.8,0),hip=(0,.02,-.18),cen=1.15)
K0=P(**{**KF_,**dict(bend=.32,twist=.10,hyaw=.02,hp=.02,hy=-.08,HL=(.80,.16,-.56),HR=(-.62,-.24,-.58),kL='fist',kR='fist',fL=(-.10,-.65,-.55),fR=(.10,-.65,-.55),nL=(-1.,.15,0),nR=(1.,.15,0),eL=(.9,.6,-.1),eR=(-.9,.6,-.1))})
KLOOK=V_(K0,hp=.30,bend=.30)
KPULL=V_(K0,hp=.22,bend=.14,hip=(0,.05,-.14),HL=(.76,.30,-.52),HR=(-.66,.04,-.58),hr=.05)
KBW=V_(K0,bend=.26,twist=.62,hyaw=.25,hy=-.50,hp=.16,hip=(.02,.06,-.22),HL=(-.16,-.46,.10),fL=(-.95,-.1,.25),nL=(0,1.,0),eL=(.7,-.6,-.2),HR=(-.70,.10,-.44))
KBH=V_(K0,bend=.38,twist=-.66,hyaw=-.34,hy=.62,hp=.10,hip=(0,-.16,-.22),HL=(.16,-.80,-.10),fL=(-.30,-.95,.0),nL=(-1.,.35,0),eL=(1.,.1,.1),HR=(-.70,.18,-.36))
KBF=V_(KBH,HL=(.74,-.44,-.02),fL=(.55,-.80,.1),nL=(-.8,-.5,0))
KWK=lambda ph,**k:V_(K0,FL=(.40,-.34*math.cos(ph),.16*max(0,math.sin(ph))),FR=(-.40,.34*math.cos(ph),.16*max(0,-math.sin(ph))),fyL=.2,fyR=-.2,twist=.22*math.cos(ph),side=.05*math.sin(ph),hip=(0,0,-.16+.03*abs(math.sin(ph))),HL=(.62,-.24-.20*math.cos(ph),-.50),HR=(-.62,-.24+.20*math.cos(ph),-.50),**k)
KSH=V_(K0,bend=.22,twist=.74,hyaw=.40,side=-.22,hy=-.30,hr=-.20,hp=-.10,hip=(-.04,.14,-.18),HL=(.78,.30,-.42),HR=(-.56,-.50,-.36),kL='relax',eL=(.9,.4,-.3))
KSW=V_(K0,bend=.52,twist=.46,hyaw=.20,hy=-.36,hip=(0,-.02,-.30),HR=(-.40,-.62,-.44),fR=(.4,-.85,-.35),nR=(.8,.3,-.4),HL=(.62,.06,-.50))
KSWF=V_(KSW,twist=.82,HR=(.24,-.66,-.36),fR=(.9,-.45,-.1),hy=-.55)
KFL=V_(K0,bend=.10,twist=.02,hp=-.16,hip=(0,.14,-.16),HL=(.90,.06,-.26),HR=(-.70,-.10,-.34),kL='claw',kR='claw',hr=.08)
KROAR=V_(K0,bend=.02,hp=-.34,hip=(0,.08,-.20),HL=(.78,-.10,-.20),HR=(-.78,-.10,-.20),fL=(.35,-.55,.6),fR=(-.35,-.55,.6))
KSLW=V_(K0,bend=-.10,hp=-.10,hip=(0,.10,-.10),HL=(.17,-.16,.76),HR=(-.17,-.10,.76),fL=(-.25,.35,.9),fR=(.25,.35,.9),nL=(-1.,-.2,0),nR=(1.,-.2,0),eL=(1.,-.3,.2),eR=(-1.,-.3,.2),twist=0.,hyaw=0.,hy=0.)
KSL=V_(KSLW,bend=.26,hp=.10,hip=(0,-.04,-.24),HL=(.13,-.74,.34),HR=(-.13,-.74,.34),fL=(-.10,-.90,-.35),fR=(.10,-.90,-.35),eL=(1.,.1,.2),eR=(-1.,.1,.2))
KREC=V_(KSL,bend=.10,hip=(0,.14,-.20),HL=(.40,-.64,.22),HR=(-.36,-.66,.18),hp=-.20,FR=(-.50,.40,0))
KST=V_(K0,bend=.06,hip=(0,.16,-.16),hp=-.12,twist=.12,HL=(.86,.08,-.28),HR=(-.72,-.10,-.36),FR=(-.44,.44,0),fL=(.1,-.8,-.1),fR=(-.1,-.8,-.1),kL='claw',kR='claw')
KSOW=V_(K0,twist=-.60,hyaw=-.2,bend=.10,hy=.42,HR=(-.80,.10,.26),fR=(-.2,-.2,1.),nR=(.8,-.6,0),eR=(-1.,.4,0),hip=(0,.04,-.16))
KSO=V_(K0,twist=.52,hyaw=.25,bend=.34,hy=-.30,HR=(-.02,-.82,.26),fR=(.6,-.8,.05),nR=(.5,.2,-.9),eR=(-1.,.0,.5),hip=(0,-.08,-.24))
KSOF=V_(KSO,twist=.86,HR=(.50,-.60,.12),fR=(1.,-.2,-.1),hy=-.55,side=.12)
KCOV=V_(K0,bend=.24,hip=(0,.06,-.22),HL=(.84,.04,-.44),HR=(-.34,-.52,-.34),fL=(-.6,-.5,.5),fR=(.6,-.5,.5),kL='claw',kR='claw',hp=.10)
KGRW=V_(K0,bend=.10,hip=(0,.08,-.16),HL=(.74,-.18,.02),HR=(-.74,-.18,.02),fL=(.1,-.7,.6),fR=(-.1,-.7,.6),nL=(-.3,-1.,0),nR=(.3,-1.,0),kL='open',kR='open',hp=-.10)
KGR=V_(K0,bend=.26,hip=(0,-.10,-.22),HL=(.66,-.58,.04),HR=(-.66,-.58,.04),fL=(-.25,-1.,.1),fR=(.25,-1.,.1),nL=(-1.,-.1,-.1),nR=(1.,-.1,-.1),kL='claw',kR='claw',hp=-.12,eL=(1.,.1,.3),eR=(-1.,.1,.3))
KHOLD=V_(K0,bend=.24,twist=.30,hyaw=.12,hy=-.18,hip=(0,-.02,-.20),HR=(-.26,-.76,.10),fR=(-.1,-.6,.8),nR=(.1,-1.,-.2),kR=.82,eR=(-1.,.0,-.4),HL=(.70,-.02,-.40),hp=-.04)
KHOIST=V_(KHOLD,bend=.04,twist=.40,hy=-.26,hp=-.30,HR=(-.20,-.80,.38),fR=(-.05,-.35,.95),HL=(.76,.06,-.26))
KLET=V_(KHOIST,bend=-.02,twist=.05,HR=(-.52,-.40,.44),fR=(-.4,.1,.9),kR='open',hip=(0,.12,-.18),hp=-.22,HL=(.74,-.06,-.20),kL='claw')
KPIS=V_(K0,bend=.06,hip=(0,.12,-.20),HL=(.90,.06,-.30),HR=(-.72,-.22,-.38),kL='claw',kR='claw',hp=-.06,twist=0.,hyaw=0.,hy=0.,fL=(.0,-.8,-.2),fR=(.0,-.8,-.2))
KGUW=V_(K0,bend=.20,twist=0.,hyaw=0.,hy=0.,hip=(0,.08,-.22),HL=(.60,-.44,-.10),HR=(-.60,-.44,-.10),fL=(-.2,-.2,1.),fR=(.2,-.2,1.),nL=(0,1.,0),nR=(0,1.,0),eL=(1.,-.1,-.6),eR=(-1.,-.1,-.6))
KGU=V_(KGUW,bend=.30,HL=(-.10,-.62,-.20),HR=(.10,-.50,-.22),fL=(-.42,-.05,1.),fR=(.42,-.05,1.),hp=.12,eL=(1.,-.3,-.5),eR=(-1.,-.3,-.5))
KGB=V_(KGUW,bend=-.06,HL=(.90,-.14,.16),HR=(-.90,-.12,.10),fL=(.5,-.1,.8),fR=(-.5,-.1,.8),hip=(0,.20,-.18),hp=-.36,kL='claw',kR='claw',eL=(1.,.4,.0),eR=(-1.,.4,0))
KBU=V_(KPIS,hip=(0,.06,-.50),bend=.40,hp=.16,knL=(.2,-1,0),knR=(-.3,-1,0),HL=(.88,.02,-.40),HR=(-.72,-.20,-.46),fyR=-.35)
KBU2=V_(KBU,hip=(0,.10,-.02),bend=-.10,hp=-.46,fpL=.70,fpR=.80,HL=(.92,.06,-.20),HR=(-.82,-.12,-.26))
KOPEN=V_(K0,bend=-.12,twist=0.,hyaw=0.,hy=0.,hip=(0,.16,-.24),hp=-.26,HL=(.92,-.06,-.12),HR=(-.92,-.04,-.16),kL='claw',kR='claw',fL=(.6,-.5,.2),fR=(-.6,-.5,.2),FL=(.52,-.18,0),FR=(-.52,.22,0),eL=(.9,.6,0),eR=(-.9,.6,0))
KHW=V_(K0,bend=.12,twist=-.76,hyaw=-.35,hy=.52,hp=.02,hip=(-.03,.08,-.22),HR=(-.76,.30,.06),fR=(-.2,-.3,.9),eR=(-.8,.9,.1),HL=(.86,.10,-.40))
KHA=V_(K0,bend=.34,twist=.22,hyaw=.12,hy=-.10,hp=.06,hip=(0,-.14,-.26),HR=(-.16,-.92,-.06),fR=(.25,-.95,-.10),nR=(.6,.2,-.8),eR=(-1.,.1,.4),HL=(.72,.12,-.36))
KHF=V_(KHA,twist=.62,HR=(.34,-.74,-.06),fR=(.95,-.4,-.05),hy=-.70,side=.10,bend=.34)
KUP=P(FL=(.34,-.40,.30),FR=(-.32,-.06,.10),fpL=.7,fpR=.9,fyL=.3,fyR=-.3,knL=(.4,-1,.3),knR=(-.4,-1,.2),hip=(0,.0,0),bend=-.42,twist=.18,hp=-.70,hr=.12,HL=(.70,-.44,-.16),HR=(-.74,-.34,.02),kL='claw',kR='claw',fL=(.3,-.8,-.4),fR=(-.3,-.8,-.2),nL=(-.5,-.2,-.8),nR=(.5,-.2,-.8),eL=(.9,.5,.2),eR=(-.9,.5,.2),cen=1.2)
def jk(p,t,k=1.):   # every landed punch snaps him: torso first, then the head whips after it. From 0:20.4 the shell no longer soaks it up
    b,tw,y=jolt(t);b2,_,_=jolt(t-.045);w=1. if t<20.4 else 2.2;p=dict(p);b=b*k*w;p['bend']=p['bend']-.24*b;p['twist']=p['twist']-.22*tw*k*min(w,1.6);p['hip']=A(p['hip'],float)+A([0,.075*b,-.045*b]);p['hp']=p['hp']-.26*b2*k*w;p['hr']=p['hr']+.10*tw*k*(w-1);p['HL']=A(p['HL'],float)+A([.03*b,-.05*b,.05*b]);p['HR']=A(p['HR'],float)+A([-.03*b,-.05*b,.05*b]);return p
def heave(p,t,k=1.,sp=3.):b=math.sin(t*sp)*k;p=dict(p);p['bend']=p['bend']+.022*b;p['HL']=A(p['HL'],float)+A([.010*b,0,.014*b]);p['HR']=A(p['HR'],float)+A([-.010*b,0,.014*math.sin(t*sp+.5)*k]);p['hip']=A(p['hip'],float)+A([0,0,-.008*b]);return p

DIVE=P(hip=(0,.02,-.02),hyaw=.18,hpit=.04,bend=-.02,twist=.55,side=-.06,hp=-.62,hy=-.34,FL=(.15,.16,.10),FR=(-.15,.36,.34),fpL=1.0,fpR=1.0,fyL=.1,fyR=-.1,knL=(.25,-1,.1),knR=(-.3,-1,.2),HL=(.34,.06,-.26),HR=(-.20,-.12,.22),kL='fist',kR='fist',fL=(-.1,-.7,.2),fR=(.55,.35,-.5),nR=(.6,.4,.3),eL=(.8,.9,-.2),eR=(-.5,-1.1,1.))
TUCK=P(hip=(0,.08,-.05),hpit=.20,bend=.95,twist=.05,hp=.42,FL=(.17,-.46,.46),FR=(-.17,-.40,.52),fpL=.4,fpR=.5,knL=(.35,-1,.5),knR=(-.35,-1,.5),HL=(.34,-.42,-.20),HR=(-.36,-.34,-.24),kL='claw',kR='claw',fL=(-.1,-.7,.3),fR=(.1,-.7,.3),eL=(1.,.2,-.2),eR=(-1.,.2,-.2))
def swat(p,L,t,K,ex=.215):   # drive one giant fist through world points: K=[(t,(x,y,z)),..]. The point is the middle of the fist
    c=kf(t,[(a,b,'l') for a,b in K]);c0=kf(t-.012,[(a,b,'l') for a,b in K]);R,T=p['xf'];sh=R@rig.body(cast.KG,dict(p))[L]['sh']+T;f=nz(c-sh);p['w'+L]=R.T@(c-f*ex-T);p['f'+L]=R.T@f;v=c-c0;p['n'+L]=R.T@nz(np.cross(f,A([0,0,1.])) if np.linalg.norm(v)<1e-5 else v);return p
def headof(p):R,T=p['xf'];return R@rig.body(cast.BR,dict(p))['hc']+T
