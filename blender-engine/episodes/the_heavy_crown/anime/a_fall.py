# ================================================================ THE BLADE OF THE KNIGHT. One angle in the plane he looks along, the hands go to the grip
def rot(ax,a):ax=nz(A(ax,float));K=A([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def vkF(t):p=vb(t);f=p['xf'][0]@A([0,-1.,0]);return nz(A([f[0],f[1],0]))
SWA=track([(-1,214),(2.40,216),(3.0,212),(3.70,214),(3.98,186),(4.24,150),(4.42,137,'o'),(4.50,133),(TSL,-9,'i'),(9,-9)])
TLET=7.62   # he opens his hands
_SW=[None]
def _swfree(t):
    p=vb(t);w=wb('V',p);h=w['R']['h'];F=vkF(t);a=SWA(t)
    if t<3.75:   # one hand, the point drags on the stone behind him
        u=1-sm(t,3.55,3.95);L_=1.94;z=max(.05,h[2]-.03);d=math.degrees(math.asin(min(.95,z/L_)));a=(180+d)*u+a*(1-u)
    r=math.radians(a);b=F*math.cos(r)+A([0,0,1.])*math.sin(r);S_=nz(np.cross(F,A([0,0,1.])));x=nz(np.cross(b,S_));M=np.stack([x,np.cross(-b,x),-b],1);return M,h+b*.34
def swo(t):
    if t<TSL:return _swfree(t)
    if _SW[0] is None:
        M,o=_swfree(TSL-.001);b=-M[:,2];tip=o+b*1.50;F=vkF(TSL);  # the point ends .20 under the stone
        o2=A([*(o[:2]),.0]);dz=1.50*math.sin(math.radians(17));o=A([o[0],o[1],.66]);_SW[0]=(M,o)
    M,o=_SW[0];a=t-TSL;j=0.
    for h,k in((6.70,.022),(7.18,.034)):
        if 0<t-h<.5:j+=k*math.sin((t-h)*34)*math.exp(-(t-h)*11)
    if 0<a<.6:j+=.03*math.sin(a*60)*math.exp(-a*9)
    return M@RX(j*0)@RZ(0.),o+M[:,2]*max(0,j)*.6+A([0,0,j*.5])
def grips(t):M,o=swo(t);return o+M[:,2]*.17,o+M[:,2]*.40   # left hand near the guard, right hand at the end
def vA(t):   # the knight with his hands on the grip
    p=vb(t)
    if 3.80<t<TLET+.25:
        w=sm(t,3.80,4.12)*(1-sm(t,TLET-.02,TLET+.22))
        gl,gr=grips(t)
        if t<TSL:gr=None
        wr=w*(1-sm(t,5.46,5.74)*(1-sm(t,6.04,6.44)))
        g=wb('V',p);p=reach(p,'L',g['L']['h']*(1-w)+gl*w)
        if gr is not None:p=reach(p,'R',g['R']['h']*(1-wr)+gr*wr)
    return p
# ================================================================ RIVEN FLIES
def wbR(p):return wb('R',p)
def dissim():
    p=rA(TBH+.05);P0=rag.points(wbR(p));c=P0.mean(0);V=np.tile(A([-8.6,0,3.3]),(15,1));om=A([0,-1.6,1.0]);V=V+np.cross(om,P0-c);I=rag.I
    for k,f in(('kL',.80),('kR',.72),('aL',.60),('aR',.50),('hL',.36),('hR',.30),('eL',.72),('eR',.66),('h',.95),('c',1.10)):V[I[k]]*=A([f,1,f])
    l=rag.Limp(rig,cast.RV,V_(GUH,kL='fist',kR='fist'),P0,V,1.1,wall=(-3.30,.12,7.),solid=.05,tone=9.);return l.R,l.K
_L=[None]
def ragp(t):
    if _L[0] is None:l=rag.Limp.__new__(rag.Limp);l.R,l.K=cached('sr',dissim,'a_cast.py','a_poses.py','rag.py','core.py');_L[0]=l
    p=dict(_L[0].pose(t-TBH-.05));R0,X0=p['xf'];i=max(0,min(len(_L[0].R)-1,int((t-TBH-.05)*240)));v=_L[0].R[i][1].mean(0);p['limp']=True;p.update({'k'+L:'fist' for L in'LR'});p['wind']=R0.T@(-v*.30+A([0,0,.05]));p['wt']=t*13;p['grav']=R0.T@A([0,0,-1.]);p['flo']=0.;return p
def slerpR(R0,R1,u):M=R0.T@R1;w=math.acos(max(-1,min(1,(np.trace(M)-1)/2)));ax=A([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]]);return R0 if np.linalg.norm(ax)<1e-6 else R0@rot(ax,w*u)
def blendp(p,q,u):   # between two bodies in the world, joint by joint
    if u<=0:return p
    if u>=1:return q
    p,q=an.canon(p,cast.RV),an.canon(q,cast.RV);a={k:v for k,v in p.items() if k in q};b={k:q[k] for k in a};o=dict(q)
    for k in a:
        x,y=a[k],b[k]
        if k=='xf':continue
        if isinstance(x,(float,int,np.floating)) and isinstance(y,(float,int,np.floating)):o[k]=x*(1-u)+y*u
        elif isinstance(x,np.ndarray) and isinstance(y,np.ndarray) and x.shape==y.shape:o[k]=x*(1-u)+y*u
        else:o[k]=y if u>.5 else x
    X0=rag.points(wbR(p));X1=rag.points(wbR(q));R=slerpR(p['xf'][0],q['xf'][0],u);o['xf']=(R,A([0,0,0.]));o['wL']=o['wR']=None;o['xf']=(R,X0[0]*(1-u)+X1[0]*u-wbR(o)['hip']);return o
def grounded(q,t,x,y,yaw,off=None):
    p=fig(q,t,(x,y,0),yaw,(.0,.03,.02));R=RZ(yaw);c=A([x,y,0]);fl=c+R@A(q['FL'],float);fr=c+R@A(q['FR'],float);return feetat('R',p,fl,fr,float(q['fpL']),float(q['fpR']))
# --- on the knee by the pillar, then one leap over the falling blade, over the man, both daggers on his helmet on the way
TLO=4.46;XK=-2.93
KNE=V_(KNE,bend=.74,hp=-.34);KN=[(3.2,KNE),(3.84,KNE),(4.0,V_(KNE,bend=.62,hp=-.05,hy=-.05,twist=.06)),(4.12,V_(KNE,bend=.56,hp=.20,hy=.0)),(4.30,V_(CRL,hip=(0,.0,-.50),bend=.80,hp=-.05),'o'),(4.34,V_(CRL,hip=(0,.0,-.50),bend=.80,hp=.0)),(TLO,LPW)]
TSLO=((4.60,1.),(4.84,.72),(5.06,.62),(5.28,.9),(5.40,1.05),(6.1,1.))
def phys(t):   # seconds of real flight: time stretches while he hangs above the man
    q=np.linspace(TLO,max(TLO,t),40);k=[float(glide(a,[(TLO,[1.])]+[(x,[y]) for x,y in TSLO])[0]) for a in q];return float(np.trapezoid(k,q))
TLN=6.00;YK=Y0-.46
def rleap(t):
    q=chain(t,[(TLO-.12,V_(CRL,hip=(0,0,-.50),bend=.80,hp=.0)),(TLO,LPW),(4.74,V_(LPW,bend=-.12,HL=(.22,.04,.42),HR=(-.22,.04,.44))),(5.10,V_(LPW,bend=-.20,hp=.10,HL=(.20,.06,.46),HR=(-.20,.06,.48)),'o'),(5.22,V_(LPW,bend=-.22,hp=.14,HL=(.20,.07,.46),HR=(-.20,.07,.48))),(THM,LPH,'i'),(THM+.08,V_(LPH,bend=.52)),(5.64,TUK),(5.82,OPN),(TLN,V_(LND,hip=(0,0,-.16),bend=.26,FL=(.18,-.30,0),FR=(-.18,.26,0),fpL=.3,fpR=.4))],.02,.01)
    return q
YR=track([(3.0,RYAW),(3.75,pi/2-.25),(4.4,pi/2),(5.42,pi/2,),(5.88,pi*1.5-.10,'o'),(8,pi*1.5-.10)])   # he turns round in the air so that he lands with his eyes on him
def hcen(t):   # where his hips are in the air
    H0=wbR(grounded(LPW,TLO,XK,YK,pi/2))['hip']+A([0,0,.02]);v=vb(THM);w=wb('V',v);q=rleap(THM);p=fig(q,THM,(0,0,0),YR(THM));g=wbR(p);o1,z1=bframe(p,'L');o2,z2=bframe(p,'R');tip=(o1+z1*.30+o2+z2*.30)/2
    HT=w['hc']+A([.03,0,.21])-tip+g['hip'];T1=phys(THM);G_=9.81;vz=(HT[2]-H0[2]+.5*G_*T1*T1)/T1;vh=(HT-H0)[:2]/T1
    if t<=THM:a=phys(t);return A([H0[0]+vh[0]*a,H0[1]+vh[1]*a,H0[2]+vz*a-.5*G_*a*a])
    HL_=wbR(grounded(V_(LND,hip=(0,0,-.16),bend=.26),TLN,.10,Y0,YR(TLN)))['hip'];T2=phys(TLN)-T1;a=phys(t)-T1;vz=(HL_[2]-HT[2]+.5*G_*T2*T2)/T2;vh=(HL_-HT)[:2]/T2;return A([HT[0]+vh[0]*a,HT[1]+vh[1]*a,HT[2]+vz*a-.5*G_*a*a])
def rB(t):   # TBH+.05 .. TLN
    if t<TLO:
        q=heave(chain(t,KN,.03,.015),t,1.4*sm(t,3.7,3.9)*(1-sm(t,4.2,4.35)),9.);g=grounded(q,t,XK,YK,YR(t))
        return blendp(ragp(t),g,sm(t,3.46,3.86)) if t<3.86 else g
    p=fig(rleap(t),t,(0,0,0),YR(t),(0,0,.0));H=hcen(t);p['xf']=(p['xf'][0],H-wbR(p)['hip']);u=sm(t,TLO,TLO+.07)
    if u<1:p=blendp(grounded(LPW,t,XK,YK,pi/2),p,u)
    return p
# --- lands, slides away backwards, stands, listens, talks
XL=track([(TLN-.1,.10),(TLN,.10),(6.16,.62),(6.44,.92),(6.71,.98,'o'),(9.3,.98),(9.75,1.02),(12,1.02)])
def yl(t):return YR(TLN)+.0
TLK=V_(GD,hip=(.03,.02,-.09),hroll=.05,bend=.10,twist=-.42,hyaw=-.12,hy=.44,hp=.04,hr=.05,HL=(.22,-.30,-.24),HR=(-.24,-.14,-.36),eR=(-.9,.7,-.3))
PNT=V_(TLK,twist=.10,hyaw=.05,hy=.0,hp=.02,hr=-.10,bend=.14,HR=(-.12,-.46,.06),eR=(-1.,.3,-.6),nR=(.3,.2,-1.),HL=(.26,-.16,-.28))
KL_=[(TLN,V_(LND,hip=(0,0,-.16),bend=.26)),(6.12,LND),(6.36,V_(LND,HL=(.34,-.22,-.02),hip=(0,.04,-.38))),(6.70,V_(GD,hip=(0,.0,-.24),bend=.30)),(7.2,GD),(8.3,V_(GD,bend=.20,twist=-.30)),(9.2,V_(GD,hip=(.02,0,-.12),bend=.14,hy=.34)),(9.75,TLK),(10.02,PNT,'o'),(10.30,V_(PNT,HR=(-.12,-.45,.03))),(10.62,V_(PNT,hr=.02,HR=(-.12,-.47,.08))),(11.05,V_(TLK,HR=(-.20,-.26,-.18))),(11.5,V_(GD,bend=.28)),(12,GD)]
_F2=[None]
def rfeet2():
    if _F2[0] is None:
        y=yl(0);off=(RZ(y)@A([.20,-.34,0]),RZ(y)@A([-.22,.34,0]));_F2[0]=Feet(lambda t:(XL(t),Y0),lambda t:off,TLN,12.,dict(L=A([.10,Y0,0])+off[0],R=A([.10,Y0,0])+off[1]),.24,.16,.05,skid=((TLN,6.70,1.),))
    return _F2[0]
def rC(t):
    q=heave(chain(t,KL_,.03,.015),t,1.2*sm(t,6.6,7.1),4.0);p=fig(q,t,(XL(t),Y0,0),yl(t),(-.3*(1-sm(t,6.2,6.7)),.03,.02));f=rfeet2()(t);return feetat('R',p,f[0],f[1],.2*f[2]+.05,.45*f[3]+float(q['fpR']))
def r0(t):
    if t<TBH+.05:return rA(t)
    if t<TLN:return rB(t)
    return rC(t)
RCUT=();RHIT=[a for a,_ in SL]+[TBH,TPI,THM]
def bakeR():return an.bake(r0,'R',cast.RV,SEC+1.,RCUT,RHIT)
_PR=[None]
def rb(t):
    if _PR[0] is None:_PR[0]=cached('ra',bakeR,'a_cast.py','a_fall.py','a_poses.py','core.py','anatomy.py','human.py','rag.py')
    P_=_PR[0];return dict(P_[max(0,min(len(P_)-1,int(round(t*60))))])
