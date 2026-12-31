# THE LOW LIE, 5 shots on the roof from Episode 18. Kova (red, right) shows a hook to the ribs. Vane (blue, left) covers. The real punch comes over the top.
# Story seconds. Runs after shots.py and replaces its shots; tools (flow, fist, heavy, stand ...) come from there.
# cuts: 0.98 1.95 2.45 3.35
JOLT.clear();SHK[:]=[(.16,.22),(2.85,.55),(3.78,.16)];BLK.update(K=[1.02],V=[.78]);_r.clear();_c1.clear()
TB,TH=.16,2.85   # the two contacts
VIN=V_(VST,hip=(.02,.02,-.10),bend=.06,twist=-.16,hy=.06,hp=.02,HL=(.15,-.36,-.02),HR=(-.17,-.24,-.02),FL=(.16,-.34,0),FR=(-.20,.30,0),fyL=.05,fyR=-.75,fpL=0.,fpR=.12)
KRD=V_(KGU,hip=(.02,.03,-.26),bend=.28,HL=(.08,-.36,.02),HR=(-.12,-.24,.02),hy=.12)
KDP=V_(KLL,hip=(.06,.02,-.42),bend=.50,side=.16,twist=.46,hyaw=.30,HL=(.34,.02,-.30),HR=(-.14,-.24,.05),hp=-.30)                  # dips, left fist cocked at the hip, eyes on the ribs
KLI=V_(KLV,hip=(.0,-.06,-.40),bend=.46,twist=-.22,hyaw=-.16,HL=(.08,-.50,.06),fL=None,nL=(-.3,.4,-.8),eL=(1.,.3,-.3),hy=.10,hp=-.22,fpL=.2,FL=(.22,-.44,0),HR=(-.17,-.16,.06))   # the hook starts, and stops half way
KUP=V_(KCL,hip=(-.03,.02,-.24),bend=.16,twist=-.44,HR=(-.26,.04,.16),fR=(.1,-.3,.95),nR=(.8,.3,0),eR=(-1.,.4,.15),HL=(.12,-.34,.0),hp=-.06)
KOV=V_(KCC,hip=(.03,-.20,-.20),bend=.28,HR=(-.10,-.54,.10),hp=-.10);KOD=V_(KOV,hip=(.03,-.26,-.24),bend=.42,twist=.66,hyaw=.62,HR=(-.02,-.52,-.02))
KEN=V_(GDL,hip=(.03,.0,-.07),hroll=.04,bend=.03,twist=.08,HR=(-.25,-.08,-.42),HL=(.25,-.10,-.40),fL=(.05,-.3,-1.),fR=(-.05,-.3,-1.),nL=None,nR=None,eL=(.8,.8,-.2),eR=(-.8,.8,-.2),hy=-.04,hp=-.10,FL=(.17,-.22,0),FR=(-.18,.18,0))
VDR=V_(VUP,hip=(.02,.05,-.24),bend=.36,side=-.12,twist=.10,HL=(.12,-.30,-.26),HR=(-.08,-.26,-.18),fL=(-.6,-.5,-.3),fR=None,nL=None,nR=None,hy=-.04,hp=-.34)   # both arms down over the ribs, eyes follow
VHI=V_(VDR,hp=-.10,hy=-.06,bend=.30)
VKO=V_(VDR,hip=(.0,.14,-.16),bend=-.06,side=.10,twist=-.46,hyaw=-.24,hy=-.52,hr=.24,hp=.16,HL=(.30,-.30,-.20),HR=(-.30,-.16,-.24),fL=None,fpL=-.1)
VST1=V_(VKO,hip=(.0,.12,-.24),bend=.34,twist=-.56,hy=-.46,hp=-.10,HL=(.32,-.24,-.30),HR=(-.32,-.10,-.32))
VKD=V_(VKN,hip=(0,.05,-.50),bend=.62,twist=-.10,hy=-.14,hp=-.36,HL=(.20,-.28,-.36),HR=(-.24,-.24,-.40))
jl('K',TB,(-.18,.06,.10),(-.34,.10,.10),(.04,.12,.06),(-.06,.10,.04),(0,.05,-.02),9.,5.);jl('V',TH,(-.10,.10,-.16),(-.10,.18,-.12),(.08,.10,-.06),(-.08,.12,-.06),(0,.05,-.02),8.,4.4)
TGB=lambda:_c1.setdefault('tgb',mid4(wb('K',kpose(TB-.001)))+A([-.14,-.02,.05]));CHK=lambda b:b['hc']+b['HM']@A([-.050,-.092,-.078])   # his right cheek, the side the camera sees
HDIR=nz(A([-1.,-.16,-.10]))
JW1=lambda:_c1.setdefault('jw',CHK(wb('V',vpose(TH-.001))))
def XV():return _c1.setdefault('xv',stand('V',VCC,VF_,'R',TGB(),.955))
def XK():return _c1.setdefault('xk',stand('K',KOV,KF_,'R',JW1()-HDIR*.10,.95,-.02))
VX=lambda t:float(glide(t,[(-.05,XV()-.16),(.06,XV()-.08),(TB,XV()),(.24,XV()+.07),(.36,XV()+.06),(.62,XV()-.14),(1.10,XV()-.20),(1.95,XV()-.22),(2.45,XV()-.24),(TH,XV()-.24)])) if t<TH else XV()-.24-.52*(1-math.exp(-(t-TH)*3.6))
def KX(t):
    if t<TB:return .42
    s=.42+.36*(1-math.exp(-(t-TB)*6.5))
    return s if t<.80 else float(glide(t,[(.80,s),(1.10,.76),(1.42,.60),(1.70,.50),(1.95,.48),(2.40,.46),(2.62,.40),(TH,XK()),(2.95,XK()-.07),(3.15,XK()-.07),(3.6,XK()+.02),(4.6,XK()+.04)]))
def vpose(t):return go(put(flow(t,[(-.05,VCL),(TB,VCC,'i'),(.23,VCD),(.32,VCD),(.55,VCB),(.80,VIN),(1.55,V_(VIN,hp=-.04)),(1.95,V_(VIN,hp=-.14)),(2.17,VDR,'o'),(2.45,V_(VDR,bend=.40,hip=(.02,.05,-.26))),(2.70,VHI),(TH,VHI),(2.915,VKO,'o'),(3.02,V_(VKO,bend=.06,hip=(.0,.16,-.18))),(3.25,VST1),(3.55,V_(VST1,bend=.52,hip=(.0,.06,-.36))),(3.80,VKD,'o'),(4.6,V_(VKD,bend=.68,hp=-.42))]),t,VX(t),.0,R=VF_-.30*sm(t,TH,3.3),wind=(-.10-.4*pulse(t,TH,2.5),.05,.03)))
def kpose(t):return go(put(flow(t,[(0,K7H),(TB,K7H),(.24,K7S,'o'),(.42,K7B),(.80,KRD),(1.12,V_(KRD,hip=(.0,.06,-.24))),(1.34,KDP,'o'),(1.62,V_(KDP,twist=.52)),(1.78,KLI,'o'),(2.05,KLI),(2.30,V_(KLI,HL=(.20,-.34,-.18),hip=(.0,-.02,-.34))),(2.56,KUP),(2.66,V_(KUP,twist=-.50,hyaw=-.48)),(TH,KOV,'i'),(2.93,KOD),(3.12,KOD),(3.40,V_(GDL,hip=(.02,.0,-.16),bend=.16,twist=.16)),(3.80,KEN),(3.98,KEN),(4.52,V_(KEN,twist=.34,hyaw=.16,hy=.70,hp=-.02,hr=-.04,hip=(.05,.0,-.07)))]),t,KX(t),-.02,R=KF_,wind=(.05+.4*pulse(t,TB,4),.05,.03)))
def both(t,S):
    S['V']=vpose(t);S['K']=kpose(t)
    S['K']['skid']=.92*win(t,TB,TB+.01,.38,.55);S['V']['skid']=.55*win(t,TH,TH+.01,3.05,3.2);S['live']['K']=('guard',.7*sm(t,.8,.95)*(1-sm(t,1.2,1.35)));S['live']['V']=('guard',.7*sm(t,.7,.85)*(1-sm(t,1.6,1.8)))
    fist(S,'V','R',t,-.05,TB,TGB(),D=.09,Tr=.26,Td=.10,key='f1');fist(S,'K','R',t,2.67,TH,JW1()-HDIR*.10,D=.12,Tr=.36,Td=.09,arc=(.0,.0,.08),palm=(0,0,-1.),dv=HDIR)
def fxall(GK,GV,S):
    t=C.t
    if t<.24:h=GV['R']['knuck'];trail([h+A([-.44*q,-.05*q,-.02*q]) for q in np.linspace(1,0,12)],.018,WH,.9*(1-sm(t,.16,.24)))
    heavy(t,TB,TGB()+A([.08,0,0]),(1,0,-.05),2,31,floor=0.,feet=(GK['R']['sole'],));puffd((.70,.0,.03),t,.20,11,.12,.8,1.2,.2,(.8,0,0),6,'rd')
    puffd((GK['L']['sole'][0],GK['L']['sole'][1],.03),t,1.40,7,.08,.5,.8,.15,(-.5,0,0),8,'rd')
    if 2.74<t<2.90:h=GK['R']['knuck'];trail([h+A([.48*q,-.02*q,.22*q*(2-q)]) for q in np.linspace(1,0,12)],.020,WH,.95)
    heavy(t,TH,JW1()-HDIR*.03,HDIR,2,57,GLD,0.,(GK['R']['sole'],));spk(JW1(),FTE(TH),TH,22,HDIR*.8+A([0,0,.5]),.8,(3,8),.4,61,.011)
    if TH<=t<3.1:lines(t,(-1,0,0),JW1(),40,a=.85*(1-(t-TH)/.25),seed=12,deep=.3)
    puffd((GV['L']['sole'][0],0.,.03),t,3.02,9,.10,.6,1.,.2,(-1.,0,0),5,'rd');puffd((GV['L']['sole'][0]+.1,-.1,.03),t,3.76,11,.11,.7,1.,.2,(-.2,0,0),15,'rd')
def orb(S,t,K):   # camera keys: (time, x it circles, distance, angle, height, height it looks at, lens, roll[, ease])   angle below 0: from Vane's side, above 0: from Kova's side
    v=kf(t,[(k[0],A(k[1:8],float),*k[8:]) for k in K]);x,r,az,z,lz,f,ro=map(float,v);S['cam']=(orbit(A([x,0,0]),r,az,z),A([x,0,lz]),f);S['roll']=ro;S['keep']='KV';S['fill']=.82;S['ground']='KV';S['fx']=fxall
def f1(t,S):both(t,S);orb(S,t,[(0,.0,1.95,.50,.74,1.06,50,-5.),(TB,.02,1.90,.50,.76,1.06,50,-4.),(.40,.12,1.95,.54,.92,1.00,50,2.,'o'),(1.10,.12,1.95,.58,1.10,.98,48,1.)])
def f2(t,S):both(t,S);k=KX(t);orb(S,t,[(.98,.58,1.75,-.20,.72,.92,50,-2.),(1.95,.20,1.62,-.06,.72,.92,50,-4.)]);S['keep']={'K':('hc','hip','Lh')}   # the trick has to be seen: his left fist faces the lens
def f3(t,S):both(t,S);orb(S,t,[(1.95,VX(1.95)+.12,1.62,.52,.92,1.08,46,3.),(2.45,VX(2.45)+.12,1.50,.46,.90,1.04,46,2.)]);S['keep']={'V':('hc','hip','Lh','Rh')}   # his arms go down in front of us
def f4(t,S):both(t,S);orb(S,t,[(2.45,.02,2.05,.58,1.02,1.04,50,4.),(TH,-.10,2.0,.50,.66,1.12,50,-4.),(2.96,-.26,1.95,.44,.58,1.10,50,4.,'o'),(3.35,-.42,2.05,.36,.60,1.04,50,1.)])
def f5(t,S):both(t,S);orb(S,t,[(3.35,-.36,2.1,.60,.98,.84,46,3.),(4.6,-.30,1.95,.76,1.04,.86,46,1.)])
SHOTS[:]=[(0,f1),(.98,f2),(1.95,f3),(2.45,f4),(3.35,f5)]
FK['K']=[(0,'strain'),(.50,'focus'),(1.10,'focus'),(1.30,'angry',(0,.7)),(2.40,'angry'),(2.62,'yell'),(3.15,'focus'),(3.70,'cold')]
FK['V']=[(0,'yell'),(.40,'smirk'),(1.90,'shock',(0,.5)),(2.12,'smirk',(0,.9)),(2.62,'shock',(0,-.2)),(TH,'crit'),(3.30,'strain'),(4.0,'dread',(0,.5))]
