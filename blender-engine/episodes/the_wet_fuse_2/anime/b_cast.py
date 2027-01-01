# ================================================================ 5.1 - 16.2: up, under the bombs, chained together, over the rail, down
def rot(ax,a):ax=nz(A(ax,float));K=A([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def slerpR(R0,R1,u):M=R0.T@R1;w=math.acos(max(-1,min(1,(np.trace(M)-1)/2)));ax=A([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]]);return R0 if np.linalg.norm(ax)<1e-6 else R0@rot(ax,w*u)
def blendp(nm,p,q,u):   # between two bodies in the world, joint by joint
    if u<=0:return p
    if u>=1:return q
    c=CFG[nm];p,q=an.canon(p,c),an.canon(q,c);o=dict(q)
    for k in q:
        if k=='xf' or k not in p:continue
        x,y=p[k],q[k]
        if k in('kL','kR'):x,y=KN(x),KN(y);o[k]=tuple(a*(1-u)+b*u for a,b in zip(x,y))
        elif isinstance(x,(float,int,np.floating)) and isinstance(y,(float,int,np.floating)):o[k]=x*(1-u)+y*u
        elif isinstance(x,np.ndarray) and isinstance(y,np.ndarray) and x.shape==y.shape:o[k]=x*(1-u)+y*u
        else:o[k]=y if u>.5 else x
    X0,X1=wb(nm,p)['hip'],wb(nm,q)['hip'];R=slerpR(p['xf'][0],q['xf'][0],u);o['wL']=o['wR']=None;o['xf']=(R,A([0,0,0.]));o['xf']=(R,X0*(1-u)+X1*u-wb(nm,o)['hip']);return o
BT_=(5.85,6.25,6.65);TSLM=8.50;TBL=9.60;TPO=10.78;TBT=11.02;TKO=12.64
CZC=(0,0,1.05);CCC=(0,0,1.0)
# ---------------------------------------------------------------- Zara in the air
ZCT=track([(5.06,(1.20,.05,.76)),(5.14,(1.14,.02,1.35)),(5.28,(.72,-.10,2.72)),(5.48,(-.06,-.28,3.62)),(5.72,(-.80,-.38,3.72)),(5.80,(-.98,-.40,3.80)),(6.10,(-1.18,-.40,3.60)),(6.20,(-1.24,-.40,3.68)),(6.50,(-1.36,-.34,3.48)),(6.60,(-1.36,-.34,3.58)),(7.0,(-1.34,-.24,3.50)),(7.28,(-1.40,-.20,3.52)),(7.42,(-1.26,-.14,3.48)),(8.05,(-1.20,-.10,3.50)),(8.3,(-1.26,-.11,3.52)),(8.5,(-1.5,-.12,3.56))])
ZLN=V_(ZJT,hip=(0,-.02,0),bend=-.10,hpit=-.10,HL=(.24,.02,-.50),HR=(-.24,-.02,-.50),FL=(.12,.10,.02),FR=(-.12,.22,.10),hp=.05,hy=0.)   # a straight line, both palms down
ZTK=V_(ZJT,bend=.90,hpit=.20,hp=.25,hip=(0,.05,-.02),FL=(.15,-.34,.50),FR=(-.15,-.24,.44),hy=.0,HL=(.34,-.34,-.20),HR=(-.34,-.34,-.20),knL=(.3,-1,.4),knR=(-.3,-1,.4))
ZB1=V_(ZBR,hpit=.18,bend=.40,HR=(-.02,-.42,-.28),hp=.34);ZB2=V_(ZBW,hpit=.18,bend=.36,hp=.32);ZB3=V_(ZB1,hpit=.26,bend=.46,twist=.52,FL=(.18,.34,.24),FR=(-.16,.02,.30))
ZSE=V_(ZHV,bend=-.02,hp=.0,hy=.10,HR=(-.30,-.24,-.02),twist=-.22)   # he is suddenly there
ZTH=V_(ZHV,twist=.52,hyaw=.20,bend=.16,HR=(-.02,-.46,.10),fR=(-.05,-.75,.60),nR=(.9,-.1,.2),kR=SNR,hy=-.44,eR=(-.9,.3,-.4),HL=(.38,.06,-.26))
ZOP=V_(ZHV,twist=-.16,bend=-.10,HR=(-.46,-.10,.18),kR=CLW,hy=.26,hp=-.05,HL=(.42,-.10,-.10),fR=None)
ZAC=V_(ZPU,HL=(.38,-.24,.06),HR=(-.38,-.20,.12),bend=.10,hp=.24)
KZB=[(5.06,V_(ZHC,hip=(0,.06,-.46),bend=.66,hp=.10,HL=(.30,-.10,-.42),HR=(-.30,-.06,-.44))),(5.15,ZLN,'i'),(5.26,ZLN),(5.40,ZTK,'o'),(5.52,V_(ZTK,bend=.84)),(5.62,V_(ZB2,HR=(-.30,-.06,.24)),'o'),(5.75,ZB1,'i'),(5.90,V_(ZB1,HR=(-.10,-.34,-.14),bend=.26)),(6.02,V_(ZB1,HL=(.34,-.06,.20),HR=(-.24,-.12,-.16),twist=.56,hp=.28),'o'),(6.15,ZB2,'i'),(6.28,V_(ZB2,HL=(.14,-.36,-.14))),(6.42,V_(ZB2,HR=(-.34,-.02,.28),twist=-.46),'o'),(6.55,ZB3,'i'),(6.72,V_(ZB3,HR=(-.08,-.36,-.12),bend=.30)),(6.94,V_(ZHV,hp=.20)),(7.04,ZSE,'o'),(7.24,ZTH,'i'),(7.30,V_(ZTH,twist=.56)),(7.44,ZOP,'o'),(7.70,V_(ZOP,HR=(-.42,-.16,.10),hp=.24)),(7.92,V_(ZAC,HR=(-.42,-.12,.24))),(8.10,ZAC),(8.34,V_(ZAC,bend=.16,hp=.10)),(8.5,ZPU,'i'),(8.6,ZPU)]
def zB0(t):
    s=2*pi*sm(t,5.24,5.64);yw=float(glide(t,[(5.06,[ZYW]),(5.3,[ZYW]),(5.7,[-pi/2+.55]),(6.6,[-pi/2+.30]),(7.05,[-pi/2+.20]),(8.1,[-pi/2+.28]),(8.5,[-pi/2+.42])])[0]);R=RZ(yw)@RX(s-.14*sm(t,5.06,5.2)*(1-sm(t,5.2,5.4)))
    v=(ZCT(t+.01)-ZCT(t-.01))/.02;return fig(chain(t,KZB,.03,.015),t,ZCT(t),R,tuple(-v*.10+A([.04,.04,.03])),CZC)
# ---------------------------------------------------------------- Cole under the bombs
RUB0=5.44;RUB1=5.90
cphB=lambda t:(t-RUB0)*4.9+1.10
rootB=lambda t:(.16-(t-RUB0)*4.9*1.0,-.05*sm(t,RUB0,RUB1))
XL_=rootB(RUB1)[0]
CCT=track([(5.88,(XL_+.10,-.05,.90)),(5.98,(XL_-.34,-.04,1.22)),(6.08,(XL_-.58,-.02,1.36)),(6.20,(XL_-.72,0,1.20)),(6.30,(XL_-.74,0,.80))])
CJP=V_(CJ,hip=(0,0,-.02),bend=.30,twist=.20,hp=.0,hy=-.10,FL=(.17,-.30,.34),FR=(-.16,.20,.28),HL=(.40,-.16,.14),HR=(-.42,.02,.02),kL='fist',kR='fist',fL=None,fR=None)
CLN=V_(LAND,hip=(0,.04,-.46),bend=.62,hp=-.38,hy=.06,HL=(.30,-.26,-.28),HR=(-.34,.06,-.30),fL=None,fR=None)
CLC=V_(CLN,hip=(0,.0,-.54),bend=.74,hp=-.62,HL=(.34,.06,-.34),HR=(-.34,.12,-.32))
CGX=track([(6.28,XL_-.74),(6.36,XL_-.64),(6.50,XL_-.50,'o'),(6.64,XL_-.48),(6.8,XL_-.48)])
cB1=mover('C',[(6.28,V_(CLN,hip=(0,.02,-.30),bend=.44)),(6.38,CLN,'o'),(6.50,V_(CLN,hp=-.52)),(6.60,CLC,'o'),(6.68,V_(CLC,hip=(0,-.04,-.20),bend=.10,hp=-.45,HL=(.34,-.10,-.34),HR=(-.34,-.06,-.34)))],lambda t:(CGX(t),0.),lambda t:pi/2-.34,6.28,6.8,.3,.14,.05,skid=((6.28,6.5,1.),),wind=(.10,.05,.10),hk=.5)
CCU=track([(6.64,(XL_-.48,-.01,.56)),(6.72,(XL_-.48,-.03,1.10)),(6.84,(XL_-.42,-.06,2.25)),(6.98,(XL_-.34,-.10,3.22)),(7.14,(XL_-.28,-.12,3.70)),(7.40,(XL_-.24,-.12,3.86)),(7.75,(XL_-.22,-.12,3.82)),(8.1,(XL_-.20,-.12,3.72)),(8.3,(XL_-.12,-.12,3.66)),(8.5,(XL_+.08,-.12,3.60))])
CUP0=V_(CTB,hpit=-.08,bend=-.16,hp=-.36,HL=(.24,-.10,.42),HR=(-.34,.06,.10),FL=(.15,.16,.0),FR=(-.15,.04,.20),kL='fist',kR='fist',fL=None,fR=None,fpL=1.1,fpR=.9)
CKC=V_(CHG,twist=-.30,hyaw=-.12,bend=.10,hp=-.04,hy=.22,HL=(.30,-.26,-.02),HR=(-.34,-.20,.16),kL='fist',kR='fist',fL=None,fR=None,FL=(.17,-.34,.44),FR=(-.18,.14,.24))
CPR=V_(CKC,twist=.34,hyaw=.16,HR=(-.02,-.40,.10),hy=-.20,eR=(-1.,.1,-.5),nR=(.2,.9,.2),HL=(.36,-.06,-.12))
CC1=V_(CPR,twist=.78,hyaw=.28,HL=(.46,.18,.22),HR=(-.08,-.40,-.04),hy=-.55,bend=.06,eL=(1.,.5,.1))
CC2=V_(CKC,twist=-.50,hyaw=-.22,HL=(-.02,-.47,.04),eL=(1.,.1,-.2),HR=(-.42,.02,-.20),hy=.34,bend=.24)
CC3=V_(CKC,twist=.10,hyaw=.05,HL=(.14,-.46,-.02),HR=(-.12,-.44,-.08),bend=.30,hy=-.02,hip=(0,-.04,0))
KCU=[(6.64,V_(CLC,hip=(0,0,-.46),hp=-.6,HL=(.34,-.06,-.34),HR=(-.34,-.02,-.34))),(6.75,V_(CUP0,HL=(.32,-.34,-.14),HR=(-.38,-.10,-.26),eL=(1.,.6,-.3),eR=(-1.,.7,-.3)),'o'),(6.94,V_(CUP0,hp=-.20,bend=-.20)),(7.10,CKC,'o'),(7.20,V_(CKC,twist=-.40,HR=(-.36,-.14,.20))),(7.28,CPR,'i'),(7.38,V_(CPR,twist=.50,HR=(.06,-.36,.06))),(7.66,CC1,'o'),(7.72,V_(CC1,twist=.84)),(7.90,CC2,'i'),(8.02,V_(CC2,twist=-.62,HL=(-.10,-.40,.10))),(8.20,CC3),(8.32,V_(CC3,HL=(.14,-.47,.02),HR=(-.12,-.46,-.04))),(8.5,V_(CPU,bend=.16),'i'),(8.6,CPU)]
def cB0(t):
    if t<5.16+.02:return cA2(t)
    if t<RUB0:return cT(t)
    if t<RUB1:return sprint('C',RUN0,t,cphB(t),rootB,lambda q:-pi/2+.30,1.0,wind=(.30,.03,.05),lean=.50)
    if t<6.30:
        yw=float(glide(t,[(5.90,[-pi/2+.30]),(5.98,[-pi/2+.42]),(6.22,[pi/2-.50],'o'),(6.3,[pi/2-.36])])[0]);p=fig(chain(t,[(5.88,V_(CJP,FL=(.15,.34,.16),FR=(-.14,-.34,.40),bend=.34)),(6.06,CJP,'o'),(6.24,V_(CLN,hip=(0,.02,-.12),bend=.30,FL=(.24,-.26,.10),FR=(-.24,.24,.10))),(6.32,V_(CLN,hip=(0,.02,-.30),bend=.44))],.02,.01),t,CCT(t),yw,(.2,.05,.1),CCC)
        if t<RUB1+.06:p=blendp('C',sprint('C',RUN0,RUB1-.001,cphB(RUB1),rootB,lambda q:-pi/2+.30,1.0,lean=.50),p,sm(t,RUB1,RUB1+.06))
        return blendp('C',p,cB1(6.285),sm(t,6.24,6.30))
    if t<6.66:return cB1(t)
    v=(CCU(t+.01)-CCU(t-.01))/.02;p=fig(chain(t,KCU,.03,.015),t,CCU(t),float(glide(t,[(6.64,[pi/2-.34]),(7.3,[pi/2-.30]),(7.66,[pi/2+.05]),(7.95,[pi/2-.50]),(8.5,[pi/2-.42])])[0]),tuple(-v*.06+A([-.03,.03,.03])),(0,0,1.02))
    p=blendp('C',cB1(6.66),p,sm(t,6.66,6.72)) if t<6.72 else p
    if 7.16<t<7.44:   # he slaps her hand out of his face
        w=sm(t,7.16,7.28)*(1-sm(t,7.32,7.44));z=wb('Z',zB0(t))['R'];g=wb('C',p)['R']['h'];p=reach(p,'R',g+(z['h']*.45+z['el']*.55+A([-.07,-.08,.0])-g)*w)
    return p
cTm=mover('C',[(5.16,V_(CPN,twist=.72)),(5.27,V_(CBB,hp=-.58,bend=.02,twist=.24,hip=(0,.04,-.22),HL=(.24,-.26,-.20),HR=(-.28,-.16,-.18),kL='fist',kR='fist',hy=-.10)),(5.36,V_(GD,hp=-.45,bend=.16,twist=-.20,hy=-.30,hip=(0,0,-.22))),(5.46,V_(GD,bend=.40,twist=-.30,hp=-.05,hy=-.1,hip=(0,-.02,-.20)))],lambda t:(float(glide(t,[(5.16,[.28]),(5.28,[.26]),(5.46,[.14])])[0]),0.),lambda t:float(glide(t,[(5.16,[CY+.18]),(5.24,[CY+.10]),(5.46,[-pi/2+.34])])[0]),5.16,5.5,.20,.10,.10,a=.02,b=.01,start=None)
def cT(t):return blendp('C',cA2(5.18),cTm(t),sm(t,5.17,5.24))
# ---------------------------------------------------------------- one rigid pair: chained chest to chest
def strd(cp,zp,k=1.):   # his knees go outside, hers stay between them
    if k<=0:return cp,zp
    cp,zp=dict(cp),dict(zp)
    for p,x,kx in((cp,.27,1.),(zp,.075,.0)):
        for L,s_ in(('L',1),('R',-1)):F_=A(p['F'+L],float).copy();F_[0]=F_[0]*(1-k)+s_*x*k;p['F'+L]=F_;kn=nz(A(p['kn'+L],float));p['kn'+L]=kn*(1-k)+nz(A([s_*kx,-1.,.1]))*k
    return cp,zp
GAP=.215
def pair(t,M,T,cp,zp,gap=GAP,wind=(0,.05,.05),grav=(0,0,-1.),flo=0.,dz=-.03,yz=.03,op=.46):   # M: x runs from Cole to Zara, z up along both bodies. T: the point between the waists
    T=A(T,float);return fig(cp,t,T+M@A([-gap,-yz*.6,dz]),M@RZ(pi/2-op),wind,(0,0,1.02),grav,flo),fig(zp,t,T+M@A([gap,yz,0]),M@RZ(-pi/2+op),wind,(0,0,1.10),grav,flo)
LOOP=lambda n,a0,turns,rx=.395,ry=.232,z0=-.045,z1=.045:[(rx*np.sign(math.cos(a))*abs(math.cos(a))**.78,ry*np.sign(math.sin(a))*abs(math.sin(a))**.78,z0+(z1-z0)*k/(n-1)) for k,a in enumerate(np.linspace(a0,a0+turns*2*pi,n))]
TP=track([(8.5,(-1.72,-.12,3.60)),(8.62,(-1.72,-.12,3.52)),(9.1,(-1.74,-.12,3.36)),(9.58,(-1.74,-.12,3.16)),(TBL,(-1.76,-.12,3.16)),(9.72,(-2.55,-.10,3.42)),(9.95,(-4.15,-.05,3.56)),(10.2,(-5.90,0,3.28)),(10.45,(-7.65,0,2.66)),(10.62,(-8.84,0,2.08)),(TPO,(-9.96,0,1.40)),(10.9,(-10.3,0,1.0))])
SPP=track([(8.5,.0),(8.62,.10,'o'),(9.0,-.04),(9.4,.06),(TBL,.02),(9.68,-.40),(10.0,-2.2),(10.35,-4.5),(10.62,-5.95),(TPO,-6.55),(10.95,-6.8)])
YWP=track([(8.5,.0),(8.7,-.18),(9.15,.10),(9.5,-.05),(TBL,.0),(9.8,.35),(10.3,.10),(TPO,.05),(11.,.0)])
ZR0=V_(ZPU,bend=-.20,hpit=.0,hp=.10,hy=.10,twist=-.26,HL=(.12,-.46,.02),fL=(-.05,-.75,.65),nL=(-.1,-.75,-.65),kL='open',HR=(-.46,.10,-.02),fR=None,kR=CLW,eL=(1.,.2,-.4),eR=(-1.,.6,-.2))
ZR1=V_(ZR0,HL=(.10,-.52,.06),bend=-.34,hp=.20,hr=.10,HR=(-.16,-.50,.06),fR=(.05,-.75,.65),nR=(.1,-.75,-.65),kR='open',twist=-.02)
ZR2=V_(ZR0,twist=-.44,bend=-.06,HL=(.14,-.42,.10),HR=(-.44,.10,-.24),kR=SNR,hp=-.10,hy=.34);ZR3=V_(ZR2,twist=.40,HR=(-.24,-.40,-.32),fR=(.25,-.85,.2),kR=SNP,bend=.08,hp=-.20,hy=-.20)
ZRB=V_(ZR0,bend=-.36,twist=-.10,HL=(.54,.06,.40),HR=(-.52,.0,.18),kL=CLW,kR=CLW,hp=-.10,fL=None,fR=None,FL=(.17,.20,.20),FR=(-.16,.34,.30))
ZCLG=V_(ZPU,bend=.34,hp=-.30,hy=.2,HL=(.14,-.44,.02),HR=(-.20,-.44,-.02),kL=CLW,kR=CLW,twist=.10,fL=None,fR=None)
ZHMW=V_(ZRB,bend=-.16,HL=(.44,.02,.40),kL=FS,fL=None,twist=-.34,HR=(-.24,-.38,.0),hp=.0);ZHM=V_(ZRB,bend=.16,twist=.30,HL=(.20,-.46,.14),fL=None,nL=(-.9,.1,-.3),kL=FS,HR=(-.24,-.38,-.02),hp=-.22,hy=-.10,side=-.06)
KZP=[(8.5,ZPU),(8.66,V_(ZPU,bend=-.16,HL=(.50,.04,.10),HR=(-.48,-.04,.16)),'o'),(8.86,V_(ZR0,bend=-.02)),(8.98,ZR1,'i'),(9.08,V_(ZR1,bend=-.24)),(9.17,V_(ZR0,bend=.02)),(9.26,V_(ZR1,bend=-.38),'i'),(9.38,V_(ZR2,twist=-.20)),(9.50,ZR2,'o'),(TBL,ZR3,'i'),(9.72,ZRB,'o'),(9.94,ZCLG),(10.06,ZHMW,'o'),(10.15,ZHM,'i'),(10.30,V_(ZHMW,bend=-.20)),(10.40,ZHM,'i'),(10.56,V_(ZCLG,bend=.20)),(TPO,V_(ZCLG,HL=(.30,-.40,.10),bend=.10)),(11.,ZCLG)]
CPV=V_(CPU,bend=-.10,HL=(.30,-.24,-.34),HR=(-.28,-.26,-.30),fL=None,fR=None,hy=.04,hp=.0,hr=-.10)
CHLD=V_(CPU,bend=.34,hp=-.10,HL=(.22,-.42,-.16),HR=(-.22,-.42,-.20),fL=None,fR=None,hy=-.05)   # he simply does not let go
CGR=V_(CPU,bend=.10,twist=-.30,hy=.50,hp=-.06,HL=(.30,-.34,-.24),HR=(-.16,-.40,.20),kR='open',fL=None,fR=None)
KCP=[(8.5,CPU),(8.64,V_(CPU,bend=.24,hp=-.10),'o'),(8.86,CHLD),(8.99,V_(CPV,bend=-.26,hr=.06,hp=-.16),'o'),(9.12,V_(CHLD,bend=.14)),(9.27,V_(CPV,bend=-.28,hr=-.14,hp=-.16),'o'),(9.46,V_(CHLD,bend=.20,hr=-.08)),(TBL,V_(CHLD,bend=.24)),(9.70,V_(CHLD,bend=.62,side=-.16,hp=-.34,FL=(.18,.10,.26),FR=(-.18,.30,.20)),'o'),(9.98,V_(CHLD,bend=.30,FL=(.18,-.10,.30),FR=(-.18,.18,.24))),(10.16,V_(CHLD,bend=.44,side=.10,hp=-.24),'o'),(10.32,V_(CHLD,hp=.0)),(10.41,V_(CHLD,bend=.46,side=.10,hp=-.24),'o'),(10.58,CGR),(TPO,V_(CGR,HR=(-.10,-.44,.28))),(11.,CGR)]
def pairB(t):
    M=RZ(YWP(t))@RY(SPP(t));v=(TP(t+.01)-TP(t-.01))/.02;c,z=strd(chain(t,KCP,.025,.012),chain(t,KZP,.025,.012));g=GAP+.05*pulse(t,TSLM,-0.) if 0 else GAP
    c,z=pair(t,M,TP(t),c,z,g,tuple(-v*.10+A([.03,.05,.05])))
    for L,w,o in(('L',sm(t,8.80,8.94)*(1-sm(t,9.60,9.68)),(.07,-.165,-.13)),('R',sm(t,8.84,8.96)*(1-sm(t,9.30,9.40)),(-.09,-.165,-.10))):   # both palms against his chest: she shoves, he does not let go
        if w>0:b=wb('C',c);h=wb('Z',z)[L]['h'];tg=b['ch']+b['CM']@A(o)+nz(wb('Z',z)[L]['sh']-b['ch'])*.05;z=reach(z,L,h*(1-w)+tg*w);f=nz(b['CM']@A([0,.35,1.]));n=b['CM']@A([0,1.,-.2]);z=aim(z,L,f,n) if w>.5 else z
    return c,z
# ---------------------------------------------------------------- the last post: the chain snags, they swing back, his boots meet the timber
PF=PX-.152
CPO_=V_(CPO,cen=0.,HL=(.12,-.46,.16),HR=(-.06,-.40,.06),fL=None,fR=None,twist=-.24,hy=-.66)
def ZHG(ph):
    a,b=math.sin(ph),math.sin(ph+2.6);return P(hip=(0,.0,0),hpit=-.10,bend=.10,twist=.20*math.sin(ph*.5),hp=-.34,hy=-.80,side=.06*math.sin(ph*.5+1),FL=(.15,-.38-.05*a,.34+.17*a),FR=(-.15,-.38-.05*b,.30+.17*b),fpL=.55+.3*a,fpR=.65+.3*b,fyL=.05,fyR=-.05,knL=(.25,-1,.5),knR=(-.25,-1,.5),HL=(.18,-.26,.26+.03*a),HR=(-.40,-.26,-.10+.07*b),fL=None,fR=None,nL=(-.3,-.9,.2),nR=(.3,-.9,.2),kL=CLW,kR=CLW,eL=(1.,.1,-.4),eR=(-1.,.1,-.4),cen=0.)
KPO=[(TPO,V_(CPO_,FL=(.18,.26,.10),FR=(-.18,.40,.16),fpL=.9,fpR=1.0,bend=.10,hpit=-.10,hp=.0,hy=-.2)),(10.90,V_(CPO_,FL=(.18,-.20,.34),FR=(-.18,-.10,.26),fpL=.0,fpR=.2,hpit=-.05,bend=.16,hp=-.1,hy=-.3)),(TBT,CPO_,'i'),(11.12,V_(CPO_,hip=(0,-.10,-.24),bend=.66,hp=-.16,hy=-.50),'o'),(11.34,V_(CPO_,bend=.34,hy=-.80,hp=.02,twist=-.34)),(11.62,V_(CPO_,bend=.24,hpit=-.30,hy=-1.0,hp=.10,twist=-.40,hr=.14)),(12.02,V_(CPO_,bend=.28,hpit=-.28,hy=-.92,hp=.04,twist=-.38,hr=.06)),(12.22,V_(CPO_,bend=.30,hy=-.50,hp=-.06)),(12.44,V_(CPO_,hip=(0,-.17,-.25),bend=.70,hpit=-.10,hp=-.14,hy=-.40),'o'),(12.52,V_(CPO_,hip=(0,-.17,-.25),bend=.72,hpit=-.10,hp=-.12,hy=-.40)),(TKO,V_(CPO_,hip=(0,.22,-.16),bend=-.10,hpit=-.34,hp=-.10,hy=-.20),'i'),(12.7,V_(CPO_,hip=(0,.24,-.16),bend=-.14,hpit=-.36,hp=-.12,hy=-.20))]
OPO=track([(TPO,(-1.16,.05,.52)),(10.88,(-1.02,.03,.20)),(10.96,(-.84,.01,.02)),(TBT,(-.623,0,-.36)),(13,(-.623,0,-.36))])
def cPO(t):
    q=heave(chain(t,KPO,.0,.012),t,1.6*sm(t,11.2,11.5)*(1-sm(t,12.2,12.4)),9.);o=OPO(t);sw=.9*(1-sm(t,TPO,TBT))
    p=fig(q,t,(0,0,0),RY(-sw)@RZ(pi/2),(.25*sw,.03,.04-.3*sw));H=A([PF+o[0],o[1],o[2]+.935]);p['xf']=(p['xf'][0],H-p['xf'][0]@A([0,0,.935]));return p
ZAN=lambda t:-1.05*math.exp(-(t-TPO)*2.6)*math.cos((t-TPO)*6.4)-.10*math.sin((t-TPO)*3.3)*sm(t,11.2,11.6)
def zPO(t):
    z_=ZHG(t*13.);k_=math.sin(t*8.5);m=1-.7*sm(t,11.9,12.2)   # she kicks and claws, then looks down and forgets to
    z_['HL']=A([.34,-.30,.22])+A([.06*k_,.05*k_,.10*k_])*m;z_['HR']=A([-.40,-.20,.06])+A([-.05*k_,.0,-.12*k_])*m;z_['bend']=.10+.12*k_*m;z_['twist']=.30*math.sin(t*4.2)*m
    ld=sm(t,11.66,11.86);z_['hp']=(.10+.10*k_)*(1-ld)+.46*ld;z_['hy']=(-.35+.30*math.sin(t*3.1))*(1-ld)+.25*ld;z_['FL']=A(z_['FL'])+A([0,-.10-.12*k_*m,.02]);z_['FR']=A(z_['FR'])+A([0,.10*k_*m,.0])
    b=wb('C',cPO(t));p=fig(z_,t,(0,0,0),RZ(pi/2-.80),(-.08*math.cos(t*6.2),.03,.05));R=RY(.16-ZAN(t))@p['xf'][0];pv=b["hip"]+A([-.47,-.22,-.40]);p['xf']=(R,pv-R@A([0,0,1.16]));g=b['hip']+b['CM']@A([-.245,-.02,.06])+A([0,0,.008*math.sin(t*23)]);p=reach(p,'L',g);p['kL']=(2.4,2.5,2.6,2.7,.6);return p
# ---------------------------------------------------------------- over the edge
P8=lambda t:(lambda a:A([-9.62-3.4*a,.0-.9*a,.50+11.6*a-.5*8.9*a*a]))(max(0.,t-TKO-.04))
SP8=track([(12.6,-.75),(12.74,-1.15),(13.1,-.95),(13.5,-.10),(14.0,1.25),(14.3,1.9)])
K8C=[(12.6,V_(CPU,FL=(.16,.02,.30),FR=(-.16,.06,.26),hip=(0,.06,-.08),bend=.30,fL=None,fR=None)),(12.76,V_(CPU,FL=(.17,.30,-.02),FR=(-.16,.44,.10),fpL=1.0,fpR=1.1,bend=-.26,hpit=-.16,hp=.10,fL=None,fR=None),'i'),(13.2,V_(CPU,FL=(.17,.20,.14),FR=(-.16,.02,.36),bend=-.10,fL=None,fR=None)),(13.6,V_(CHLD,bend=.16,hp=.10)),(14.0,V_(CHLD,bend=.30,FL=(.17,.02,.16),FR=(-.16,-.10,.30)))]
def pair8(t):
    w=t*15.;z=V_(ZPU,bend=-.32,hpit=-.10,HL=(.44,.04+.16*math.sin(w),.26+.14*math.cos(w)),HR=(-.44,.02+.16*math.sin(w+2),.24+.14*math.cos(w+2)),FL=(.17,.24+.24*math.sin(w),.20),FR=(-.17,.24-.24*math.sin(w),.26),hp=.05,fL=None,fR=None);c,z=strd(chain(t,K8C,.02,.01),z);return pair(t,RZ(-.34)@RY(SP8(t)),P8(t),c,z,wind=(.42,.12,.10),op=.50)
# ---------------------------------------------------------------- the dive
T9=lambda t:(lambda a:A([-12.6+.25*a,-1.2,11.2-1.9*a-1.95*a*a]))(t-14.0)
DZ=nz(A([.46,.12,-.88]));FZ=nz(A([-.25,-.95,.10]));BZ9=(14.55,15.25)
ZCLP=(0,0,1.06)
def basis(u,f):u=nz(u);y=-nz(A(f,float)-u*(A(f,float)@u));return np.stack([np.cross(y,u),y,u],1)
def CHH(ph,k=1.):
    a=math.sin(ph);a=np.sign(a)*abs(a)**.8*k;return P(hip=(0,-.02,-.02),hpit=.05,bend=.24+.08*abs(a),twist=.46*a,hp=-.02,hy=-.12-.25*a,FL=(.17,-.02+.10*a,.26),FR=(-.17,.20-.10*a,.14),fpL=.8,fpR=1.1,knL=(.4,-1,.2),knR=(-.4,-1,.0),HL=(.05,-.40-.02*a,.14+.26*a),HR=(-.05,-.40+.02*a,.14-.26*a),fL=None,fR=None,nL=(-1.,0,-.1),nR=(1.,0,-.1),kL='fist',kR='fist',eL=(1.,.3,-.2),eR=(-1.,.3,-.2),cen=0.)
ZDW_=V_(ZDV,cen=0.,bend=.40,HL=(.16,-.24,.10),HR=(-.16,-.20,.12),hp=-.20,FL=(.15,-.20,.30),FR=(-.15,.0,.40));ZDH=V_(ZDV,cen=0.,bend=-.16,HL=(.16,-.30,.42),HR=(-.16,-.26,.42))
KZ9=[(14.0,V_(ZDV,cen=0.,HL=(.44,-.10,.10),HR=(-.44,-.10,.14),kL=CLW,kR=CLW)),(14.24,V_(ZDV,cen=0.,HL=(.40,.10,.22),HR=(-.40,-.24,.30),bend=.10)),(14.43,ZDW_,'o'),(14.55,ZDH,'i'),(14.74,V_(ZDH,bend=-.34,HL=(.40,-.10,.34),HR=(-.42,-.06,.36)),'o'),(15.00,V_(ZDV,cen=0.,bend=.10)),(15.13,ZDW_,'o'),(15.25,ZDH,'i'),(15.44,V_(ZDH,bend=-.36,HL=(.44,-.06,.30),HR=(-.44,-.02,.30),kL=CLW,kR=CLW),'o'),(15.75,V_(ZDV,cen=0.,HL=(.42,-.20,.24),HR=(-.44,-.02,.10),kL=CLW,kR=CLW,hp=-.3)),(16.3,V_(ZDV,cen=0.,bend=.20,HL=(.24,-.34,.24),HR=(-.26,-.30,.28),kL=HOP,kR=HOP))]
BR9=lambda t:sum((1-math.exp(-(t-b)*20))*math.exp(-(t-b)*3.2) for b in BZ9 if t>=b)
DST=track([(13.9,1.30),(14.55,1.20),(14.72,.92,'o'),(15.2,.80),(15.40,.62,'o'),(16.3,.44)])
def zD(t):zT=T9(t)+A([.30,0,-.62])-DZ*.34*BR9(t);wr=.16*math.sin(t*7);return fig(chain(t,KZ9,.02,.01),t,zT,basis(DZ,FZ)@RY(.14*math.sin(t*5))@RZ(float(glide(t,[(14.,[-.9]),(15.2,[.15]),(16.3,[1.0])])[0])+wr),(.0,.05,.85),ZCLP)
def cD(t):
    zT=T9(t)+A([.30,0,-.62]);p=fig(CHH((t-14.)*10.5),t,zT-DZ*(DST(t)+.62)+A([-.06,.10,.05]),basis(DZ*A([.6,1,1])+A([0,-.15,0]),FZ)@RZ(float(glide(t,[(14.,[.45]),(15.2,[-.05]),(16.3,[-.55])])[0])),(-.02,.05,.50),CCC);return p
# ---------------------------------------------------------------- everything of this part in one line
CUTB=(TPO,TKO,14.0)
def c0(t):
    if t<5.17:return cA(t)
    if t<8.5:return cB0(t)
    if t<TPO-1e-6:p=pairB(t)[0];return blendp('C',cB0(8.5),p,sm(t,8.5,8.58)) if t<8.58 else p
    if t<TKO-1e-6:return cPO(t)
    if t<14.0-1e-6:return pair8(t)[0]
    return cD(t)
def z0(t):
    if t<5.08:return zA(t)
    if t<8.5:return blendp('Z',zA(5.08),zB0(t),sm(t,5.08,5.15)) if t<5.15 else zB0(t)
    if t<TPO-1e-6:p=pairB(t)[1];return blendp('Z',zB0(8.5),p,sm(t,8.5,8.58)) if t<8.58 else p
    if t<TKO-1e-6:return zPO(t)
    if t<14.0-1e-6:return pair8(t)[1]
    return zD(t)
HCA=[TB1,THK,5.10,5.15,6.76,7.28,7.90,8.5,9.70,TBT,TKO];HZA=[0.,TB1,TB2,THK+.1,5.15,5.75,6.15,6.55,7.24,8.5,8.98,9.26,9.6,10.15,10.40,14.55,15.25]
SB=16.4;_PB={}
_SRC=('poses.py','oldposes.py','a_cast.py','b_cast.py','core.py','flowlib.py','anatomy.py','human.py','hero.py')
def cb(t):
    if 'c' not in _PB:_PB['c']=cached('pc',lambda:an.bake(c0,'C',cast.CO,SB,CUTB,HCA),*_SRC)
    P_=_PB['c'];return dict(P_[max(0,min(len(P_)-1,int(round(t*60))))])
def zb(t):
    if 'z' not in _PB:_PB['z']=cached('pz',lambda:an.bake(z0,'Z',cast.ZA,SB,CUTB,HZA),*_SRC)
    P_=_PB['z'];return dict(P_[max(0,min(len(P_)-1,int(round(t*60))))])
