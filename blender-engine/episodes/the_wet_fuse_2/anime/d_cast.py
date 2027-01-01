# ================================================================ 36.8 - 42: out of the sea, and down again. Both falls are calculated, not drawn
GX,GY=-11.0,-3.2;THT=39.50;TLD=40.52;TCL=40.97
def simfly():
    p=fig(V_(ZUF,HL=(.44,.10,.10),HR=(-.46,.06,.20)),36.8,(GX+.35,GY-.55,WZ+1.4),RZ(-pi/2+.70)@RX(-.5),c=(0,0,1.05));P0=rag.points(wb('Z',p));c=P0.mean(0);V=np.tile(A([1.0,0,13.2]),(15,1))+np.cross(A([0.3,3.1,1.5]),P0-c);l=rag.Limp(rig,cast.ZA,V_(LMP,kL='relax',kR='relax'),P0,V,2.5,floor=-99.,g=6.1,drag=.02,tone=5.);return l.R,l.K
def simland():
    p=fig(V_(LMP,bend=-.10,hp=-.2,HL=(.46,-.10,.20),HR=(-.46,-.06,.26)),39.1,(2.20,.12,2.55),RZ(-pi/2+.5)@RX(-1.05)@RY(.2),c=(0,0,1.05));P0=rag.points(wb('Z',p));c=P0.mean(0);V=np.tile(A([-4.1,-.05,-4.4]),(15,1))+np.cross(A([.2,-1.2,.3]),P0-c);l=rag.Limp(rig,cast.ZA,V_(LMP,kL='relax',kR='relax'),P0,V,3.0,floor=0.,mu=.34,rest=.22,tone=3.);return l.R,l.K
_SRD=('d_cast.py','rag.py','oldposes.py','core.py')
def ragpose(key,fn,t0,t):
    if key not in _PB:l=rag.Limp.__new__(rag.Limp);l.R,l.K=cached('r'+key,fn,*_SRD);_PB[key]=l
    l=_PB[key];p=dict(l.pose(t-t0));R0,_=p['xf'];i=max(0,min(len(l.R)-1,int((t-t0)*240)));v=l.R[i][1].mean(0);p['limp']=True;p['kL']=p['kR']='relax';p['wind']=R0.T@(-v*.12+A([0,0,.03]));p['wt']=t*13;p['grav']=R0.T@A([0,0,-1.]);p['flo']=0.;return p
TL0=39.12
def z2(t):return ragpose('fly',simfly,36.8,t) if t<39.2-1e-6 else ragpose('land',simland,TL0,t)
CDX=lambda t:(lambda a:A([-2.25+2.55*a,.55-1.0*a,.45+5.6*a-.5*17.*a*a]))(t-39.86)   # one jump out of the water on to the boards
CEN_=V_(CEN,cen=0.,fL=None,fR=None,FL=(.20,-.36,0),FR=(-.24,.36,0))
KD=[(39.86,V_(CJ,cen=0.,bend=.10,hp=.1,HL=(.30,-.10,.40),HR=(-.34,-.06,.34),kL='fist',kR='fist',fL=None,fR=None,FL=(.16,-.10,.10),FR=(-.16,-.20,.40))),(40.16,V_(CVT,cen=0.,fL=None,fR=None)),(40.42,V_(CVT,cen=0.,fL=None,fR=None,FL=(.20,-.34,.10),FR=(-.22,.20,.14),bend=.24)),(TLD,V_(CEN_,hip=(0,.02,-.26),bend=.40,hp=-.2)),(40.62,V_(CEN_,hip=(0,.06,-.56),bend=.84,hp=-.50,HR=(-.28,-.20,-.50)),'o'),(40.84,V_(CEN_,hip=(0,.04,-.40),bend=.52,hp=-.20,HL=(.24,-.34,-.06))),(TCL-.10,V_(CEN_,bend=.36,HL=(.26,-.36,.02),hp=-.16)),(41.10,V_(CEN_,bend=.26,hp=-.02,hip=(0,.0,-.26),HL=(.33,-.06,-.47))),(41.20,V_(CEN_,HL=(.33,-.04,-.46),hy=.42,hp=-.10,hr=.14,hip=(0,0,-.26),bend=.24)),(41.30,V_(CEN_,HL=(.33,-.04,-.46),hy=-.40,hp=-.10,hr=-.14,hip=(0,0,-.25),bend=.24)),(41.40,V_(CEN_,HL=(.33,-.06,-.44),hy=.28,hp=-.10,hr=.08,hip=(0,0,-.24),bend=.22)),(41.56,V_(CEN_,HL=(.30,-.16,-.30),hy=.02,hp=.02,hip=(.02,0,-.22),bend=.16)),(42.1,V_(CBB,hip=(0,.10,-.34),bend=.30,hp=-.04))]
cDl=mover('C',KD,lambda t:tuple(CDX(TLD)[:2]+A([.10,0])*sm(t,TLD,40.7)),lambda t:CY,TLD,42.2,.24,.14,.05,wind=(-.05,.05,.03),a=.02,b=.01,hk=1.6)
def c2(t):
    if t<TLD:
        H=CDX(t);e=A([0,0,CDX(TLD)[2]]);q=chain(t,KD,.02,.01);p=fig(q,t,H-e*sm(t,40.3,TLD),RZ(CY+.5*(1-sm(t,39.9,40.4))),(-.20,-.05,-.20));return blendp('C',p,cDl(TLD),sm(t,TLD-.07,TLD))
    return cDl(t)
def cd(t):
    if 'cd' not in _PB:_PB['cd']=cached('sc',lambda:an.bake(c2,'C',cast.CO,2.3,(),[TLD,41.2,41.3],t0=39.86),*_SR2,'d_cast.py')
    P_=_PB['cd'];return dict(P_[max(0,min(len(P_)-1,int(round((t-39.86)*60))))])
def zd(t):return z2(t)
def CP_(t):
    if t<16.2-1e-6:return cb(t)
    if t<31.2-1e-6:return cw(t)
    if t<34.2-1e-6:return c16(t)
    if t<36.8-1e-6:return cw(t)
    return cd(t) if t>=39.86 else None
def ZP_(t):
    if t<16.2-1e-6:return zb(t)
    if t<31.2-1e-6:return zw(t)
    if t<34.2-1e-6:return z16(t)
    if t<36.8-1e-6:return zw(t)
    return zd(t)
# --- 31.2 - 34.2 very close
SN16=(32.42,33.14)
def c16(t):
    q=V_(CSQ_,hip=(0,.0,-.20),bend=.20,twist=-.20,hp=-.05,hy=-.36,hr=.06,HR=(-.36,.12,-.36),HL=(.26,-.10,-.42));q['bend']+=.02*math.sin(t*3.0);q['hr']+=.03*sm(t,33.2,33.6);q['hp']+=.06*sm(t,33.3,33.7);q['twist']+=.03*math.sin(t*2.1);return fig(q,t,(1.30,.10,BT-.02+.008*math.sin(t*2.2)),RZ(pi/2-.62),**WW(t))
def z16(t):
    a=max([0.]+[1-abs(t-s_+.10)/.10 for s_ in SN16]);snp=lambda s_:sm(t,s_-.012,s_+.012)*(1-sm(t,s_+.24,s_+.40));u=max(snp(SN16[0]),sm(t,SN16[1]-.012,SN16[1]+.012));kr=tuple(x*(1-u)+y*u for x,y in zip(SNR,SNP));k=min(1.,sum(pulse(t,s_,18.) for s_ in SN16))
    q=V_(ZGB_,hpit=.18,bend=.22+.015*math.sin(t*2.6),hp=.04,hy=.10,kR=kr,kL=RLX,HL=(.34,-.10,-.42),FL=(.17,.2,.2),FR=(-.17,.3,.1));p=fig(q,t,(1.965-.05*sm(t,31.9,32.4)+.03*sm(t,32.55,32.8)-.06*sm(t,32.85,33.12),.34,.93),RZ(-pi/2+.66),**WW(t))
    h=A([1.725,.05,2.17])+A([.0022*math.sin(t*83),0,.0028*math.sin(t*71)])+A([0,0,-.020*k-.014*max(0,a)]);p=reach(p,'R',h);p=aim(p,'R',(-.40,-.10,1.),(-.65,-.75,.0));p['eR']=A([-.5,.1,-1.]);return p
