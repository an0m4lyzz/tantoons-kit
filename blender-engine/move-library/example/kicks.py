# GIVE HIM SPACE: a fight beat where Kova's dodge, both kicks and Vane's fall come from the move library. Vane's punch and the folding are our own poses.
# Runs after shots.py of Episode 18 and replaces its shots. Story seconds.
# cuts: 0.80 1.78 2.72
# hits: 1.37,1.12,1.20,1.5,.15,1.10 2.30,2.04,2.12,1.4,.28,1.20
# inks: 1.37,2,#94A3B8,.50,.52 2.30,3,#FACC15,.44,.42
# seconds: 3.95
import movelib as ml
JOLT.clear();SHK[:]=[(1.37,.36),(2.30,.55),(3.12,.26)];BLK.update(K=[.95],V=[]);_r.clear();_c1.clear();T1,T2=1.37,2.30
def lib(nm,n,ct,x,R,k=1.,y=0.,mirror=False,to=None,u=0.,wind=(.05,.05,.03),flo=0.):   # a library move on the roof. x, y: where he stands, k: how much of its travel counts, to/u: blend towards one of our poses
    p=ml.move(n,ct,CFG[nm],mirror);v=RZ(R)@A(p.pop('walk'))*k
    if to is not None and u>0:p=mixp(p,{**p,**to},u)
    p=put(p,C.t if hasattr(C,'t') else 0.,x+v[0],y+v[1],0.,R=R,wind=wind,flo=flo);p['limp']=True;return p   # limp: the clip has the last word, no automatic feet or joints
KDN_=dict(HL=A([.27,-.10,-.42]),HR=A([-.27,-.06,-.44]),eL=A([.8,.8,-.2]),eR=A([-.8,.8,-.2]),fL=A([.05,-.3,-1.]),fR=A([-.05,-.3,-1.]),nL=A([-.9,.1,0]),nR=A([.9,.1,0]),bend=.06,side=.03,hp=.06,hr=.05)   # he lowers his hands. His feet stay where the clip left them
KDX,KSX=.60,1.15
VIN=V_(VST,hip=(.02,.02,-.10),bend=.10,twist=-.16,hy=.06,hp=-.04,HL=(.15,-.36,-.02),HR=(-.17,-.24,-.02),FL=(.16,-.34,0),FR=(-.20,.30,0),fyL=.05,fyR=-.75,fpL=0.,fpR=.12)
VFO=V_(VRB,bend=1.06,hip=(0,.30,-.18),side=-.12,twist=-.06,hp=.10,hy=.0,HL=(.22,-.48,-.10),HR=(-.24,-.46,-.12),fL=None,fR=None,nL=None,nR=None,FL=(.17,-.42,0),FR=(-.18,.16,0))
VHU=V_(VRB,bend=.96,hip=(0,.10,-.20),side=-.06,twist=-.10,hp=-.02,hy=.0,HL=(.05,-.22,-.34),HR=(-.08,-.26,-.32),fL=None,fR=None,FL=(.17,-.28,0),FR=(-.19,.28,0))
TGA=A([.42,-.03,1.42])
XV=lambda:_c1.setdefault('xv',stand('V',VCC,VF_,'R',TGA,.955))
VX=lambda t:float(glide(t,[(-.05,XV()-.16),(.14,XV()),(.24,XV()+.10),(.45,XV()+.20),(.80,.02),(1.20,.14),(T1,.20)])) if t<T1 else .20-.62*(1-math.exp(-(t-T1)*5.))
def vpose(t):
    if t<T2:return go(put(flow(t,[(-.05,VCL),(.14,VCC,'i'),(.22,VCD),(.30,V_(VCD,bend=.40,hy=-.55)),(.55,V_(VIN,bend=.24)),(.84,VIN),(1.14,VCL),(1.24,V_(VCL,hip=(-.03,.08,-.19))),(T1,V_(VCL,bend=.30,twist=-.20)),(1.43,VFO,'o'),(1.62,V_(VFO,bend=.98,hip=(0,.20,-.20))),(1.86,VHU),(2.10,V_(VHU,bend=.90,hp=.02)),(T2,V_(VHU,bend=.88,hp=.10))]),t,VX(t),0.,R=VF_,wind=(-.10-.4*pulse(t,T1,2.5),.05,.03)))
    a=t-T2;return lib('V','death-b',.34+a*1.18,VX(T2)-.45*(1-math.exp(-a*3.)),VF_-.35*sm(a,0,.3),1.,0.,to=VHU,u=1-sm(a,0,.19),wind=tuple(A([.05,.05,.03])+A([.42,.10,.34])*win(t,2.36,2.55,3.02,3.30)),flo=.55*win(t,2.36,2.55,3.05,3.35))   # the coat arrives after the man
HEAD=lambda:_c1.setdefault('hd',wb('V',vpose(T2-.001))['hc'])
def kpose(t):
    if t<.80:return lib('K','dodge-back-rm',.10+t*1.0,KDX,KF_,.56,to=K7H,u=1-sm(t,.0,.12))
    if t<1.78:return lib('K','kick-side',float(glide(t,[(.80,.02),(1.12,.17),(T1,.42,'i'),(1.45,.46),(1.60,.60),(1.80,.80)])),KSX,KF_)
    x=_c1.setdefault('kx',HEAD()[0]+.12+(KSX-_kick()[0]));return lib('K','kick-spin',.565-(T2-t) if t<T2+.02 else .585+(t-T2-.02)*1.05,x,KF_,to=KDN_,u=sm(t,3.22,3.78))
def _kick():return wb('K',lib('K','kick-spin',.565,KSX,KF_))['L']['sole']
FOOT=lambda t:wb('K',kpose(t))
def both(t,S):
    S['V']=vpose(t);S['K']=kpose(t);fist(S,'V','R',t,-.05,.14,TGA,D=.10,Tr=.26,Td=.08,key='f1')
    if t<T2:S['V']['skid']=.8*win(t,T1,T1+.01,1.60,1.78)
def fxall(GK,GV,S):
    t=C.t
    if t<.26:h=GV['R']['knuck'];trail([h+A([-.44*q,-.05*q,-.02*q]) for q in np.linspace(1,0,12)],.018,WH,.95*(1-sm(t,.16,.26)))
    puffd((KDX+.35,.0,.03),t,.10,9,.10,.6,1.,.18,(.8,0,0),6,'rd');puffd((KDX+.70,.0,.03),t,.52,8,.09,.5,.9,.15,(.6,0,0),7,'rd')
    if 1.24<t<1.42:f=GK['R']['sole'];trail([f+A([.50*q,-.05*q,-.10*q*(2-q)]) for q in np.linspace(1,0,12)],.022,WH,.9)
    b=A([.20+.10,-.14,1.02]);heavy(t,T1,b,(-1,.0,.06),2,31,SLA,0.,(GK['L']['sole'],GV['L']['sole']));puffd((VX(t),.0,.03),t,1.44,12,.12,.8,1.1,.2,(-.9,0,0),9,'rd')
    if 2.10<t<2.40:   # the sole draws its arc
        X=[wb('K',kpose(max(1.80,t-q*.13)))['L']['sole'] for q in np.linspace(1,0,12)];trail(X,.026,WH,.95*(1-sm(t,T2+.02,2.40)))
    h=HEAD();heavy(t,T2,h+A([.10,-.05,-.02]),(-1,-.35,.05),2,57,GLD,0.,());spk(h,FTE(T2),T2,22,A([-.8,-.3,.5]),.8,(3,8),.4,61,.011)
    if T2<=t<2.55:lines(t,(-1,-.3,0),h,40,a=.85*(1-(t-T2)/.25),seed=12,deep=.3)
    g=GV['ch'];puffd((g[0]+.55,g[1]-.1,.03),t,3.08,12,.08,.6,.9,.14,(.3,0,0),15,'rd');puffd((GK['L']['sole'][0],GK['L']['sole'][1],.03),t,2.62,8,.09,.5,.8,.15,(0,0,0),16,'rd')
def orb(S,t,K,keep='KV',fill=.79):v=kf(t,[(k[0],A(k[1:8],float),*k[8:]) for k in K]);x,r,az,z,lz,f,ro=map(float,v);S['cam']=(orbit(A([x,0,0]),r,az,z),A([x,0,lz]),f);S['roll']=ro;S['keep']=keep;S['fill']=fill;S['ground']='V' if t<T2 else '';S['fx']=fxall
def g1(t,S):both(t,S);orb(S,t,[(0,.10,1.9,.42,1.02,1.10,50,-4.),(.14,.12,1.9,.42,.98,1.10,50,-4.),(.40,.40,1.95,.46,.94,1.02,50,2.,'o'),(.80,.55,1.95,.50,.98,1.00,50,1.)])
def g2(t,S):both(t,S);orb(S,t,[(.80,.66,1.9,.40,.66,1.06,50,3.),(T1,.62,1.8,.34,.56,1.10,50,-4.),(1.46,.48,1.8,.32,.56,1.08,50,4.,'o'),(1.78,.40,1.95,.28,.60,1.04,50,1.)])
def g3(t,S):both(t,S);orb(S,t,[(1.78,.05,1.9,.74,.98,1.04,50,-2.),(T2,-.05,1.8,.62,.62,1.14,50,-6.),(2.40,-.10,1.8,.60,.62,1.12,50,4.,'o'),(2.72,-.15,1.95,.54,.66,1.10,50,2.)])
def g4(t,S):both(t,S);shoot(S,t,[(2.72,(-3.75,-.30,1.12),(-.45,.18,.74),46,-5.),(3.12,(-3.65,-.28,1.02),(-.45,.20,.62),46,-2.),(3.20,(-3.62,-.28,1.00),(-.45,.20,.66),46,3.,'o'),(3.95,(-3.42,-.24,.94),(-.40,.20,.68),44,0.)]);S['fx']=fxall   # Vane falls right in front of us, Kova stands behind him
SHOTS[:]=[(0,g1),(.80,g2),(1.78,g3),(2.72,g4)]
FK['K']=[(0,'strain'),(.35,'focus'),(.80,'focus'),(1.20,'angry'),(T1,'yell'),(1.62,'focus'),(2.05,'angry'),(T2-.05,'yell'),(2.60,'focus'),(3.10,'cold')]
FK['V']=[(0,'yell'),(.40,'angry'),(.80,'yell'),(T1,'shock'),(1.50,'strain'),(T2,'crit'),(3.05,'out')]
