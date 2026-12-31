# BRANT, 5.6 - 40 s. He follows the baked Krag, so every contact is measured on the body that is really on screen
def _src(*f):return hashlib.md5(''.join(open(x).read() for x in f).encode()).hexdigest()[:12]
HITK=[h for h,*_ in RX_]+[6.52,8.3,13.62,17.24,17.62,18.0,19.6,26.6,26.72,31.5,34.62]
def _par(fn,cuts):   # bake long stretches side by side, one second of overlap, joined where both are calm
    import multiprocessing as mp
    c=mp.get_context('fork')
    with c.Pool(len(cuts)-1) as p:return p.map(fn,[(cuts[i],cuts[i+1]) for i in range(len(cuts)-1)])
OV=.5
def soft_(P,c,H_,t0):   # once more over the roll of both forearms, wider: nobody's wrist spins home after a blow
    n=[min([9.]+[abs(t0+f/60-h) for h in H_]) for f in range(len(P))];an.unspin(P,c,[0]*len(P),n,sg0=7.5);return P
def _joined(parts,cuts,cfg):
    o=[]
    for (a,b),P in zip(zip(cuts,cuts[1:]),parts):
        i0=int(round((max(T2A,a-OV) if a>T2A else a)*60));n0=int(round(a*60));n1=int(round(b*60));o+=[P[n-i0] for n in range(n0,n1)]
    return o
def _bk1(ab):a,b=ab;a0=a if a<=T2A else a-OV;b0=min(TLA+.02,b+OV);return soft_(an.bake(k2,'K',cast.KG,b0-a0,(),HITK,t0=a0),cast.KG,HITK,a0)
TLA=36.70   # he leaves the floor
KCUT=(T2A,20.0,TLA)
def _kb():
    f='k2_'+_src('film2_core.py','film2_cast.py','open1_cast.py','anatomy.py','human.py','poses.py')+'.pkl'
    if not os.path.exists(f):pickle.dump(_joined(_par(_bk1,KCUT),KCUT,cast.KG),open(f,'wb'))
    return pickle.load(open(f,'rb'))
_K2=[None];_KG={}
def kb(t):
    if _K2[0] is None:_K2[0]=_kb()
    P=_K2[0];return dict(P[max(0,min(len(P)-1,int(round((t-T2A)*60))))])
def kg(t):   # his surface at that picture
    i=int(round(t*60))
    if i not in _KG:k=kb(t);k.update(crk=0.,heat=0.,vz=show.visor(t));k['dent']=[];_KG[i]=cast.KRAG.pose(k)[0]
    return _KG[i]
# ================================================================ poses
_G=lambda q:V_(q,**{k:GDN[k] for k in('fL','fR','nL','nR','eL','eR')})
GDL=V_(GDN,hip=(0,-.06,-.27),bend=.34,twist=-.34,hp=-.16)                # low and eager
GRC=V_(GDN,hip=(0,.10,-.20),bend=.18,twist=-.44,hyaw=-.20,hy=.46,HL=(.12,-.44,.02),HR=(-.19,-.20,-.02))   # leaned away
CLW=V_(QCW,hip=(-.03,.08,-.42),bend=.40,hp=-.44,HR=(-.30,-.04,-.22),eR=(-.8,.8,-.5),fR=None)                # clash: loaded under the falling hammer
CLH=V_(C2H,hip=(.02,-.12,-.26),bend=.12,hp=-.36,hy=-.70,HR=(-.12,-.52,.16),eR=(-.9,.1,-.7),fR=None)
CLD=V_(CLH,hip=(.02,-.02,-.44),bend=.26,hp=-.30,HR=(-.13,-.46,.12))                                              # the floor takes the rest of it
SKB=V_(GDN,hip=(0,.08,-.42),bend=.46,twist=-.20,hyaw=-.10,hy=.24,hp=-.34,HL=(.26,-.34,-.08),HR=(-.24,-.20,-.16),eL=(.9,.3,-.8),eR=(-.8,.6,-.7))
SHH=V_(GDN,twist=-.12,hyaw=-.06,hy=.12,hp=-.12,HR=(-.18,-.33,-.12),HL=(.15,-.30,-.12),bend=.20)                 # opens and closes the sore hand
SK1=V_(SHH,hp=-.26,hy=-.10,HR=(-.32,-.16,-.40),eR=(-.8,.8,-.2),fR=None,nR=(.9,-.1,-.3),kR='relax',hip=(-.04,.02,-.18));SK2=V_(SK1,HR=(-.36,-.20,-.36),hr=.05)   # shakes the pain out of the hand
RSH=V_(GDL,bend=.52,hip=(0,-.10,-.34),hp=-.38,HL=(.13,-.36,.02),HR=(-.15,-.24,.0))                               # chin down, running in
DKB=V_(GDL,hip=(.02,.06,-.60),bend=.72,twist=-.18,hyaw=-.10,side=.16,hy=.14,hp=-.44,HL=(.13,-.35,.12),HR=(-.14,-.26,.05))
DKC=V_(DKB,hip=(.04,.02,-.58),side=.24,twist=.26,hyaw=.20,hy=-.22,HL=(.26,-.26,.02))                          # comes out of it loaded on the left
LNB=V_(GDN,hip=(0,.22,-.26),bend=.02,twist=-.30,hyaw=-.16,hp=-.20,hy=.30,HL=(.18,-.42,.02),HR=(-.18,-.28,.0))   # leans off the first hand
CGT=V_(GDN,hip=(0,.14,-.28),bend=.12,twist=-.34,hyaw=-.16,hy=.20,hp=-.30,HL=(.30,-.46,-.24),kL='relax',fL=None,nL=(-.4,-.8,.1),eL=(.9,.2,-.7),HR=(-.19,-.20,-.02))
_h=dict(HL=(.20,-.14,.52),fL=None,nL=(-.3,-.9,.0),eL=(1.,.0,-.1),kL='claw')
HN1=V_(HANGP,**_h,twist=-.26,FL=(.16,-.26,.12),FR=(-.16,.06,.06),HR=(-.26,-.24,-.16),eR=(-.8,.5,-.9),hp=-.34,hy=.10,fpL=.7,fpR=.9,cen=GDN['cen'] if 'cen' in GDN else 0.)
HN2=V_(HN1,FL=(.17,-.38,.34),FR=(-.16,-.16,.22),bend=.26,hp=-.44)
HNW=V_(HN1,twist=-.80,hyaw=-.30,hy=.62,bend=.10,HR=(-.36,-.02,.02),eR=(-.9,.8,-.2),fR=None,nR=(.2,.3,-.9),FL=(.18,-.30,.34),FR=(-.17,.10,.26),hp=-.38)
HNH=V_(HN1,twist=.34,hyaw=.30,hy=-.30,bend=.20,HR=(-.10,-.42,.34),eR=(-1.,-.1,-.3),fR=None,nR=(.2,.4,-.9),FL=(.17,-.32,.40),FR=(-.16,-.20,.36),hp=-.50)
HK1=V_(HN2,FL=(.17,-.50,.36),FR=(-.16,.24,.20),hroll=.10,twist=-.10,HR=(-.02,-.30,.30),eR=(-1.,-.1,-.5),fR=None,nR=(.3,.6,-.6),hp=-.52,hy=-.05);HK2=V_(HK1,FL=(.17,.16,.18),FR=(-.16,-.46,.40),hroll=-.12,twist=.06,bend=.34)   # kicks and tears at the hand
DRP=V_(GDN,hip=(0,0,-.04),bend=.24,twist=-.10,hp=-.36,FL=(.20,-.26,.10),FR=(-.20,.16,.12),fpL=.5,fpR=.7,HL=(.32,-.18,.10),HR=(-.32,-.16,.02),eL=(1.,.3,-.4),eR=(-1.,.3,-.4))
LDB=V_(GDN,hip=(0,.02,-.52),bend=.54,hp=-.44,twist=-.20,HL=(.22,-.32,-.16),HR=(-.24,-.16,-.14),eL=(.9,.4,-.7),eR=(-.8,.5,-.8))
SVW=V_(SHOVEW,hip=(0,.10,-.42),bend=.42,HL=(.19,-.22,-.10),HR=(-.19,-.22,-.10),fL=(0,-.45,.9),fR=(0,-.45,.9),eL=(.9,.6,-.8),eR=(-.9,.6,-.8),twist=0.,hyaw=0.,kL='open',kR='open')
SVH=V_(SVW,hip=(0,-.14,-.28),bend=.36,HL=(.15,-.54,.0),HR=(-.15,-.54,.0),hp=-.14,fL=(0,-.25,1.),fR=(0,-.25,1.),eL=(1.,.1,-.6),eR=(-1.,.1,-.6),fpR=.6)
_c=dict(HL=(.15,-.38,-.10),fL=(-.1,-.3,.95),nL=(-.95,.25,-.05),eL=(.65,.2,-1.))
CO1=V_(GDN,**_c,hip=(-.02,.08,-.30),hyaw=-.26,twist=-.48,bend=.30,hy=.56,hp=-.16,HR=(-.28,-.06,-.16),eR=(-.8,.9,-.5),fR=None,nR=(.7,-.3,-.6))
CO2=V_(CO1,hip=(-.04,.14,-.46),hyaw=-.40,twist=-.66,bend=.44,hy=.78,hp=-.26,HR=(-.33,.02,-.24),side=.06)
CO3=V_(CO2,hip=(-.05,.14,-.64),hyaw=-.42,twist=-.62,bend=.74,hy=.74,hp=-.42,side=.16,HR=(-.33,-.02,-.30))        # the fist goes over his hair
CO4=V_(CO3,hip=(-.04,.10,-.54),bend=.64,hp=-.50,side=.10)
UN1=V_(UPW,hip=(-.03,.02,-.52),hyaw=-.22,twist=-.36,bend=.40,side=-.10,hy=.40,hp=-.62,HR=(-.10,-.42,.19),eR=(-.35,-.05,-1.),fR=None,nR=(.1,.95,.1),HL=(.18,-.30,.0))   # under the chin. The whole room holds its breath
UN2=V_(UN1,hip=(-.03,.02,-.55),bend=.43,twist=-.40,HR=(-.11,-.42,.10))
UPC=V_(UPH,hip=(.02,-.10,-.10),bend=-.02,hyaw=.50,twist=.52,hp=-.40,HR=(-.08,-.34,.40),eR=(-.7,-.1,-1.),nR=(.1,.95,.1),fpL=.2,fpR=.9)
UPF=V_(UPC,hip=(0,-.04,.0),bend=-.10,hp=-.46,HR=(-.06,-.22,.54),FL=(.16,-.12,.28),FR=(-.15,.26,.04),fpL=.6,fpR=1.05,knL=(.25,-1,.3))
FLR=V_(DRP,bend=.10,hp=-.10,HL=(.36,-.10,.12),HR=(-.36,-.06,.08))
TP1=V_(GDN,hip=(0,.06,-.56),bend=.78,twist=.34,hyaw=.10,hp=-.52,hy=-.24,HL=(.34,.06,-.16),eL=(.8,.6,-.9),fL=None,HR=(-.15,-.42,-.40),eR=(-.9,.4,-.3),fR=(0,-.3,-1.),nR=(.2,.9,0),fpR=.6)                    # one fist on the floor
RDY=V_(RSH,hip=(0,.08,-.44),bend=.62,twist=.40,hyaw=.26,hy=-.40,hp=-.44,HL=(.30,-.06,-.10),eL=(.9,.7,-.4),HR=(-.14,-.30,.0))
DSH=V_(RDY,hip=(0,-.10,-.22),bend=.46,FL=(.16,.40,.24),FR=(-.16,-.46,.20),fpL=1.0,fpR=-.05,knR=(-.2,-1,.3),knL=(.2,-1,-.2))
# ================================================================ times and places
kxf=lambda t:float(kx(t))
BY=track([(5.4,-.835),(5.58,-.835),(5.9,-.78),(7.5,-.10),(8.0,0.),(18.4,0.),(18.7,-.18),(20.20,-.18),(20.62,0.),(41,0.)])
BYW=track([(5.4,1.371),(5.58,1.371),(5.95,BYAW),(17.5,BYAW),(18.5,BYAW-.10),(19.9,BYAW-.05),(20.3,BYAW),(36.4,BYAW),(36.8,BYAW+.1),(39.0,BYAW),(41,BYAW)])
XSTART=float(PB0['xf'][1][0])
_BX=[None]
EXTK=[(5.4,V_(asK(PB0,GDN),HL=PB0['HL'],HR=PB0['HR'])),(5.58,V_(asK(PB0,GDN),HL=PB0['HL'],HR=PB0['HR'])),
 (7.26,GRC,'o'),(7.60,V_(GDN,hip=(0,.04,-.22))),(7.86,GDL),(8.10,CLW,'o'),(8.17,CLW),(8.30,CLH,'i'),(8.40,CLD),(8.62,SKB,'o'),(8.95,V_(SKB,hip=(0,.04,-.34),bend=.34,hp=-.20)),(9.22,SK1),(9.34,SK2),(9.46,SK1),(9.58,SK2),(9.72,SK1),(10.0,V_(SHH,hp=.0,bend=.10,hy=.02)),(10.35,V_(SHH,twist=-.24,HR=(-.16,-.28,-.04),hp=-.06,hip=(.05,.0,-.20))),(10.75,GDN),(10.98,V_(GDL,bend=.28)),
 (12.62,GDN),(12.92,RSH),(13.24,V_(RSH,bend=.46)),(13.40,V_(GDL,hip=(0,-.02,-.30))),(13.56,DKB,'o'),(13.78,V_(DKB,hip=(.03,.04,-.62),side=.20)),(14.12,DKC),(14.34,V_(DKC,hip=(.05,.02,-.52),bend=.60)),
 (17.10,V_(GDN,twist=-.36)),(17.25,LNB,'o'),(17.45,V_(LNB,bend=.10,hip=(0,.16,-.28))),(17.62,CGT),(17.80,V_(CGT,hip=(0,.18,-.30),hp=-.36)),(18.05,V_(CGT,HL=(.32,-.42,-.10),hp=-.24)),(18.40,HN1),(18.58,HK1),(18.76,HK2),(18.94,HK1),(19.10,V_(HN1,twist=-.44,FL=(.17,-.30,.24),FR=(-.16,.0,.16))),(19.32,HNW,'o'),(19.41,V_(HNW,twist=-.84)),(19.60,HNH,'i'),(19.72,HNH),(19.92,DRP),(20.12,V_(DRP,FL=(.20,-.32,.02),FR=(-.22,.28,.04),fpL=.2,fpR=.4,bend=.30)),(20.28,LDB,'o'),(20.46,V_(LDB,hip=(0,.04,-.36),bend=.36,twist=-.34)),
 (25.06,GDN),(25.42,V_(GRC,hip=(0,.06,-.22))),(25.86,GDL),(26.20,V_(GDL,twist=-.40)),(27.0,V_(RC,HR=(-.13,-.46,.0),hyaw=.36,hip=(.02,-.08,-.26))),(27.30,GDN),(27.58,V_(GDL,hip=(-.06,-.04,-.34),bend=.42,side=-.12,twist=-.44)),(27.84,V_(DKB,hip=(.08,.02,-.50),bend=.60,side=.20,twist=.10,hy=-.10,HL=(.18,-.32,.02))),(28.08,V_(GDL,hip=(.02,-.04,-.36),bend=.42,twist=-.10)),(28.34,V_(GDL,hip=(-.04,.05,-.48),bend=.56,twist=-.36)),
 (29.86,V_(GRC,hip=(0,.12,-.24))),(30.12,V_(LNB,hip=(0,.24,-.30))),(30.40,V_(DKB,hip=(.04,.10,-.46),bend=.50)),(30.72,V_(GDL,hip=(0,-.04,-.34),twist=-.24)),(31.08,V_(GDL,twist=-.06,bend=.36)),(31.30,SVW,'o'),(31.34,SVW),(31.50,SVH,'i'),(31.66,SVH),(31.96,V_(GDN,hip=(0,-.02,-.26))),
 (32.40,CO1),(33.2,CO2),(34.22,V_(CO2,hip=(-.05,.16,-.50),bend=.48)),(34.52,CO3,'o'),(34.74,V_(CO3,hip=(-.05,.13,-.66),bend=.78)),(35.10,CO4),(35.62,V_(CO4,hip=(-.04,.10,-.55),bend=.62)),(36.0,V_(UN1,hip=(-.03,.03,-.55),bend=.46)),(36.22,UN1),(36.44,UN2),(36.60,UPC,'i'),(36.70,UPC),(36.86,UPF,'o'),(37.6,V_(UPF,HR=(-.12,-.26,.42),bend=.0)),(38.3,FLR),(38.96,V_(FLR,hip=(0,0,-.06),bend=.30,hp=-.40,FL=(.22,-.32,.06),FR=(-.22,.30,.10),HR=(-.20,-.40,-.10))),(39.13,TP1,'o'),(39.24,V_(TP1,hip=(0,.05,-.58))),(39.44,RDY),(39.58,DSH),(39.67,V_(C1W,hip=(.04,.04,-.28))),(39.79,C1W),(39.983,C1H,'i'),(40.2,C1H)]
GB26=Blow(26.6,'RC',(0,0),1.5,.10,1);BLB=sorted(BL+[GB26],key=lambda b:b.t)
BKEY=keys(BLB,EXTK,5.4,40.2)
BKEY=[k for k in BKEY if not(5.59<k[0]<5.63)]
def bq(t):return heave(chain(t,BKEY,.030,.015),t,.9,4.)
def gsurf(t):w=wb('K',kb(t));return (w['L']['el']+w['R']['el']+w['L']['h']+w['R']['h'])*.25+A([-.13,-.02,-.02])   # the crossed forearms
def xsolve(b):   # how far he stands so that this fist arrives with the arm nearly, never fully, straight
    c=gsurf(b.t) if b is GB26 else kg(b.t)['cp'](*b.xz);p=fig(bq(b.t),b.t,(0,BY(b.t),0),BYW(b.t));s=wbG(p)[b.L]['sh'];d=A(c)-s;return float(d[0]-math.sqrt(max(.02,(b.r+.112)**2-d[1]**2-d[2]**2)))
FREE=[(7.22,1.36,'o'),(7.62,1.52),(8.85,1.66,'o'),(9.6,1.78),(10.35,1.74),(12.9,1.42),(13.30,1.16),(13.62,1.10),(14.1,1.06),(17.26,1.26,'o'),(17.62,1.13),(18.1,1.08),(20.14,.95,'o'),(20.44,1.12),(25.4,1.36),(25.9,1.36),(27.3,1.20),(27.84,1.08),(28.3,1.00),(29.90,1.66,'o'),(30.5,1.66),(31.16,1.12),(32.1,1.75),(33.2,1.62),(34.2,1.50),(34.62,1.22),(35.3,1.13),(35.8,1.08)]
def clashpt(t=8.30):w=kg(t);return (w['L']['knuck']+w['R']['knuck'])/2+A([-.02,-.03,-.03])
def _bxk():
    K=[(5.4,XSTART-.10),(5.58,XSTART)]
    for i_,b in enumerate(BLB):
        x=xsolve(b);tw=max(b.t-b.lead,(BLB[i_-1].t+BLB[i_-1].hold+.05) if i_ else 0);K+=[(tw,x-.10-.04*b.big),(b.t,x),(b.t+b.hold,x+(.05 if b.big else .02))]
    for a,d,*r in FREE:K.append((a,kxf(a)-d,*r))
    c=clashpt();p=fig(bq(8.3),8.3,(0,0,0),BYW(8.3));s=wbG(p)['R']['sh'];d=c-s;x=float(d[0]-math.sqrt(max(.02,(.52+.112)**2-d[1]**2-d[2]**2)));K+=[(8.06,x-.16),(8.30,x),(8.38,x-.03)]
    p=fig(bq(31.5),31.5,(0,0,0),BYW(31.5));s=(wbG(p)['L']['sh'][0]+wbG(p)['R']['sh'][0])/2;x=float(kg(31.5)['cp'](0,-.02)[0]-s-.60);K+=[(31.50,x),(31.64,x+.10)]
    j=jawpt(36.6);p=fig(UPC,36.6,(0,0,0),BYW(36.6));w=wbG(p)['R'];x=float(j[0]-(w['h'][0])-.02);K+=[(36.14,x+.05),(36.44,x+.05),(36.60,x),(36.72,x),(37.9,x-.25),(39.10,x-.62),(39.30,x-.62),(39.46,x-.55)];global XLD,XEND;XLD=x-.62
    XEND=XLD+1.34;K+=[(39.88,XEND-.05),(39.97,XEND),(41.,XEND)];K.sort(key=lambda k:k[0]);return K
def jawpt(t):G=kg(t);return A(G['hc'])+A(G['HM'])@A([0,-.155,-.215])
XEND=6.10
def bx(t):
    if _BX[0] is None:_BX[0]=track(_bxk())
    return _BX[0](t)
BOF=lambda t:(RZ(BYW(t))@A([.20,-.37,0]),RZ(BYW(t))@A([-.24,.38,0]))
AIRB=((18.34,20.14),(36.70,39.10),(39.50,39.66))
_s0=wbG(PB0);_BF=[None]
def bfeet():
    if _BF[0] is None:
        def off(t):
            a,b=BOF(t)
            if t>39.3:w0=wbG(body_('B',0.));X_=A([_xb()[0][0],0,0]);a,b=[(w0[L]['sole']-X_)*A([1,1,0]) for L in'LR']
            return a,b
        _BF[0]=Feet(lambda t:(bx(t),BY(t)),off,5.4,40.2,dict(L=wb('B',PB0)['L']['sole']*A([1,1,0]),R=wb('B',PB0)['R']['sole']*A([1,1,0])),.215,.155,.055,air=AIRB,skid=((8.36,8.80,.95),),fast=((5.5,7.1,.8),(12.6,17.3,.85),(20.5,25.0,.62),(28.6,29.6,.8),(30.9,32.0,.7),(39.6,40.2,.7)))
    return _BF[0]
GRV=9.81;VUP=GRV*(39.10-36.70)/2
def bz(t):   # one real throw upwards. What goes up comes down at 39.10
    a=t-36.70
    return 0. if a<=0 or t>=39.10 else VUP*a-GRV/2*a*a
def b2(t):
    q=bq(t);y=BY(t);x=bx(t);z=bz(t)
    if 39.50<t<39.66:z=.10*math.sin(pi*(t-39.50)/.16)
    vx=(bx(t+.02)-bx(t-.02))/.04;w=(-.10-min(2.,max(-2.,vx))*.35,.06,.03-(.5 if 36.7<t<37.9 else -.8 if 38<t<39.1 else 0));p=fig(q,t,(x,y,z),BYW(t),w);F=bfeet();f=F(t)
    if 17.62<=t<20.3:p=hang(t,p)
    ar=[(a,b) for a,b in AIRB if a-1e-6<=t<b]
    if ar:
        a,b=ar[0];s=wb('B',p);u=sm(t,a,a+(.20 if a<18.5 else .12));v=sm(t,b-.12,b);f0=F(a-1/60);f1=F(b+1/60);o=[]
        for i,L in enumerate('LR'):
            g=s[L]['sole'];r=(p['xf'][1]-b2root(a)) if a>18.5 else A([0,0,0])
            if u<1:g=lp(near_(p,s,f0[i]+r*u,L),g,u)
            if v>0:g=lp(g,A([f1[i][0],f1[i][1],max(0.,g[2]*(1-v))]),v)
            o.append(g)
        return feetat('B',p,o[0],o[1],float(q['fpL'])*u*(1-.6*v),float(q['fpR'])*u*(1-.6*v)+.10*(1-u))
    hy=max(0.,float(q['hyaw']));k=1. if q['HR'][1]<-.4 else .4;piv=.22+.42*hy
    q_=p;q_['fyL'],q_['fyR']=.10,-.55
    if t>39.66:u=sm(t,39.66,39.76);q_['fyL']=lpf(.10,C1H['fyL'],u);q_['fyR']=lpf(-.55,C1H['fyR'],u)
    return feetat('B',q_,f[0],f[1],.0+.25*f[2],piv+.20*f[3])
lpf=lambda a,b,u:float(a)*(1-u)+float(b)*u
def b2root(a):return A([bx(a),BY(a),bz(a)])
def near_(p,s,g,L):
    m=(cast.BR['th']+cast.BR['sh'])*.965;a=g+A([0,0,.085]);w=a-s[L]['hj'];l=np.linalg.norm(w);return g if l<=m else s[L]['hj']+w*(m/l)-A([0,0,.085])
def hang(t,p):   # the giant's hand has him by the wrist
    G=kg(t);c=A(G['R']['palm']);w=sm(t,17.86,18.02)*(1-sm(t,19.76,19.84))
    if w<=0:
        if t>=19.76:   # let go: from here on he only falls
            h0,z1=_drop();a=t-19.84;H=h0+A([.0,0,0]) if a<0 else h0+A([.10*a,0,-.4*a-4.9*a*a])
            u=sm(t,20.06,20.30);q=dict(p);d=H-wbG(q)['hip'];d=d*(1-u);q['xf']=(q['xf'][0],q['xf'][1]+A([d[0],d[1],d[2]]));return q
        return p
    p=dict(p);lift=sm(t,18.12,18.46);R,T=p['xf'];h=wbG(p)['L'];f=nz(h['h']-h['el']);g=c-f*.02+A([0,0,-.05]);d=g-h['h']
    if t>=19.76:
        h0,_=_drop();H=h0;hp_=wbG(p)['hip']+d;p['xf']=(R,T+d+(H-hp_)*(1-w));return p
    p['xf']=(R,T+d*lift*w)
    if lift<1:reach(p,'L',h['h']*(1-w)+g*w)
    return p
_DR=[None]
def _drop():
    if _DR[0] is None:_DR[0]=(None,0);p=fig(bq(19.76),19.76,(bx(19.76),0,0),BYW(19.76));G=kg(19.76);h=wbG(p);g=A(G['R']['palm'])-nz(h['L']['h']-h['L']['el'])*.02+A([0,0,-.05]);_DR[0]=(h['hip']+g-h['L']['h'],0)
    return _DR[0]
def fistat(p,L,c,w,back=.112):   # knuckles on a point in the world, fist straight on the forearm
    g=wbG(p)[L];f=nz(c-g['el']);h=c-f*back;reach(p,L,g['h']*(1-w)+h*w);return p
def b3(t):
    p=dict(b2(t))
    for b in BLB:
        big=b.big;n_,e_=dict(Rc=(.10,3.),Rb=(.13,1.6),Ru=(.12,1.6),Lu=(.14,1.4),RC=(.075,2.)).get(b.kind,(.10,2.));w=cl((t-b.t+n_)/n_)**e_*(1-sm(t,b.t+b.hold,b.t+b.hold+.21))
        if w<=0:continue
        L=b.L
        if b is GB26:
            u=sm(t,26.60,26.70);c=gsurf(min(t,26.60))*(1-u)+(A(kg(26.60)['cp'](.0,.0))+A([.10,0,0]))*u;p=fistat(p,L,c,w);continue
        GK=kg(t);z=dict(p);hitB(z,GK,L,b.xz,1.,.0,up=.55 if b.up else 0.);g=rig.body(cast.BR,dict(p))[L];hitB(p,GK,L,b.xz,w,.0,up=.55 if b.up else 0.);p['f'+L]=nz(nz(g['f'])*(1-w)+z['f'+L]*w);p['n'+L]=nz(nz(g['n'])*(1-w)+z['n'+L]*w)
    w=sm(t,8.22,8.30)*(1-sm(t,8.40,8.54))
    if w>0:p=fistat(p,'R',clashpt(8.30)+A([-.02,0,-.05])*sm(t,8.30,8.40),w)
    w=sm(t,19.50,19.60)*(1-sm(t,19.70,19.82))
    if w>0:G=kg(t);c=A(G['R']['cuff'])+A([-.13,-.08,-.03]);p=fistat(p,'R',c,w)
    w=sm(t,31.42,31.50)*(1-sm(t,31.58,31.74))
    if w>0:
        G=kg(min(t,31.56));R,T=p['xf'];n=nz(A(G['cM'])@A([0,-1.,0]))
        for L,x in(('L',-.15),('R',.15)):
            g=wbG(p)[L];z=rig.body(cast.BR,dict(p))[L];c=A(G['cp'](x,-.03))+n*.070-A([0,0,.05]);reach(p,L,g['h']*(1-w)+c*w);p['f'+L]=nz(nz(z['f'])*(1-w)+nz(R.T@A([.18,0,1.]))*w);p['n'+L]=nz(nz(z['n'])*(1-w)+R.T@(-n)*w)
    w=sm(t,35.86,36.16)*(1-sm(t,36.72,36.90))
    if w>0:   # three fingers under the jaw, a small dip, then through it
        u=cl((t-36.49)/.11)**1.7;o=A([-.03,-.12,-.16])*(1-u)+A([0,0,-.10])*sm(t,36.42,36.50)*(1-u);c=jawpt(min(t,36.60))*1.+o+A([0,0,bz(t)+.02*u]);p=fistat(p,'R',c,w,.10);R_=p['xf'][0];g_=rig.body(cast.BR,dict(p))['R'];p['nR']=nz(nz(g_['n'])*(1-w)+R_.T@nz(A([-1.,.15,.1]))*w)
    w=sm(t,39.06,39.13)*(1-sm(t,39.26,39.40))
    if w>0:g=wbG(p)['R'];reach(p,'R',g['h']*(1-w)+A([g['h'][0],g['h'][1],.118])*w)
    if t>39.88:   # the last picture is the first one: same body, same fist, same height
        u=cl((t-39.88)/.103)**1.5;q=dict(body_('B',0.));q['xf']=(q['xf'][0],q['xf'][1]+A([XEND-_xb()[0][0],0,0]));p=blendp(p,q,u) if u<1 else q
    if t<5.75:   # out of the opening without a seam
        u=sm(t,5.57,5.75);q=dict(body_('B',min(t,5.583)));p=blendp(q,p,u) if u<1 else p
    return p
HITB=[b.t for b in BLB]+[8.3,19.6,31.5,36.6,39.12,39.983]
BCUT=(T2A,20.45,T2B)
def _bb1(ab):a,b=ab;a0=a if a<=T2A else a-OV;b0=min(T2B+.05,b+OV);return soft_(an.bake(b3,'B',cast.BR,b0-a0,(),HITB,t0=a0),cast.BR,HITB,a0)
def seam_(P):   # the roll of both forearms goes on from the last picture of the opening
    q=body_('B',335/60);G0=rig.body(cast.BR,dict(q));R0=q['xf'][0];i0=int(round((5.6-T2A)*60))
    for L in'LR':
        G=rig.body(cast.BR,dict(P[i0]));R=P[i0]['xf'][0];v0,v1=nz(R0@(G0[L]['h']-G0[L]['el'])),nz(R@(G[L]['h']-G[L]['el']));f=lambda n,v:nz(n-v*(n@v));n0=f(an.H.swing(v0,v1)@(R0@A(G0[L]['n'],float)),v1);n1=f(R@A(G[L]['n'],float),v1);d=an.H.sgn(n1,n0,v1)
        for i in range(i0+22):
            w=1-sm((i-i0)/60,0.,.28);p=dict(P[i]);g=rig.body(cast.BR,dict(p))[L];M=an.H.rot(nz(g['h']-g['el']),d*w);p['f'+L]=M@A(g['f'],float);p['n'+L]=M@A(g['n'],float);P[i]=p
    return P
def _bb():
    f='b2_'+_src('film2_core.py','film2_cast.py','film2_brant.py','open1_cast.py','anatomy.py','human.py','poses.py')+'.pkl'
    if not os.path.exists(f):kb(6.);pickle.dump(seam_(_joined(_par(_bb1,BCUT),BCUT,cast.BR)),open(f,'wb'))
    return pickle.load(open(f,'rb'))
_B2=[None]
def bb(t):
    if _B2[0] is None:_B2[0]=_bb()
    P=_B2[0];return dict(P[max(0,min(len(P)-1,int(round((t-T2A)*60))))])
def chk(w,a=T2A,b=None):
    i=int(round((a-T2A)*60))
    if w=='K':
        b=b or TLA;kb(6);P=_K2[0][i:int(round((b-T2A)*60))];S=[q for q in((6.52,'R'),(13.62,'R'),(34.62,'R')) if a+.3<q[0]<b-.1]
        return an.check(P,'K',cast.KG,cuts=(),hits=HITK,skid=((8.44,8.84),(22.8,25.1),(26.6,26.95),(31.5,32.05)),air=((7.60,7.96),),strikes=S,t0=a)
    b=b or T2B;bb(6);P=_B2[0][i:int(round((b-T2A)*60))];S=[(q.t,q.L) for q in BLB if a+.3<q.t<b-.1]+[q for q in((36.6,'R'),(39.983,'L')) if a+.3<q[0]<b]
    return an.check(P,'B',cast.BR,cuts=(),hits=HITB,skid=((8.36,8.84),),air=tuple((x-.2,y+.1) for x,y in AIRB),strikes=S,t0=a)
