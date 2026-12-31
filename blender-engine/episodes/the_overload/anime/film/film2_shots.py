# cameras, effects, faces, the launch
import ast,re as _re
def _ex(f,n):
    s=open(f,encoding='utf-8').read();i=s.index('\n'+n+'=[')+len(n)+2;d=0
    for j in range(i,len(s)):
        d+=(s[j]=='[')-(s[j]==']')
        if not d:return ast.literal_eval(s[i:j+1])
E0['pain']={**E0['wince'],'bl':.55}
FKC=[k for k in _ex('show.py','FKB') if k[0]>5.55 and not(8.3<k[0]<11.7 or 17.<k[0]<20.6 or 24.9<k[0]<27.2 or 29.7<k[0]<31.4 or k[0]>34.4)]+[(8.29,'yell'),(8.42,'strain'),(8.75,'wince'),(9.25,'pain'),(9.75,'focus'),(10.15,'smirk'),(10.75,'grin'),(11.05,'yell'),(11.35,'angry'),(17.08,'angry'),(17.24,'shock'),(17.62,'strain'),(18.05,'pain'),(18.5,'strain'),(19.1,'glare'),(19.38,'yell'),(19.75,'angry'),(20.05,'strain'),(20.28,'glare'),(20.62,'yell'),(25.1,'angry'),(25.9,'glare'),(26.42,'yell'),(26.85,'angry'),(27.15,'grin'),(29.8,'strain'),(30.1,'glare'),(30.9,'angry'),(31.36,'yell'),(31.75,'angry'),(34.45,'strain'),(34.75,'glare'),(36.5,'yell'),(37.3,'angry'),(38.3,'focus'),(39.1,'strain'),(39.24,'grin'),(39.5,'angry'),(39.78,'yell')]
show.FKB[:]=sorted(FKB2+FKC,key=lambda k:k[0]);show.BLKB[:]=[1.42,9.95,10.5,17.95,27.95,30.6,33.4,34.92,39.2]
CUT2=(6.42,7.62,8.24,8.62,9.12,10.32,11.10,11.62,13.02,14.36,15.42,16.34,17.10,18.24,19.20,20.26,21.34,22.62,23.90,25.06,25.98,27.40,28.56,29.74,31.30,32.24,33.52,34.54,34.94,35.80,36.20,36.60,37.32,37.92,39.00,39.45)
show.CUTS[:]=[1.14,1.9,2.7,2.8,4.3,4.59]+list(CUT2)
_mt=np.arange(5.3,40.3,1/30);_mx=None
def _tr():
    global _mx
    if _mx is None:
        k=np.array([kxf(min(q,36.7)) for q in _mt]);b=np.array([bx(q) for q in _mt]);g=np.exp(-.5*(np.arange(-12,13)/5.)**2);g/=g.sum();f=lambda v:np.convolve(np.pad(v,12,'edge'),g,'valid');_mx=(f(k),f(b))
    return _mx
SK_=lambda t:float(np.interp(t,_mt,_tr()[0]));SB_=lambda t:float(np.interp(t,_mt,_tr()[1]));M_=lambda t:(SK_(t)+SB_(t))/2
WIDE={0:1.16,1:1.24,2:1.34,3:1.28,7:1.22,9:1.16,10:1.18,11:1.12,12:1.08,13:1.16,14:1.12,15:1.08,16:1.06,17:1.06,18:1.18,19:1.10,21:1.24,22:1.18,23:1.06,24:1.2,25:1.18,26:1.16,27:1.1,28:1.2,30:1.14,31:1.10}
SHX={1:.06,2:-.08,7:-.12,10:.10,21:-.06,22:.10,24:-.12,28:.12,30:.06}
def cams2(t):
    m,p,l,f,r=_cams2(t);i=sum(t>=c-1e-6 for c in CUT2);k=WIDE.get(i,1.)
    if i==0:k=1+(k-1)*sm(t,5.55,6.3)
    z=p[2];p=l+(A(p)-l)*k;o_=A([SHX.get(i,0.),0,0]);p=p+o_;l=l+o_;p[2]=max(.14,min(p[2],z+.25));return m,p,l,f,r
def _cams2(t):
    a=[0.]+list(CUT2)+[99.];i=max(j for j in range(len(a)) if t>=a[j]-1e-6);t0,t1=a[i],a[i+1];u=cl((t-t0)/(t1-t0));e=u*u*(3-2*u);m,b,k=M_(t),SB_(t),SK_(t);y=ky(t);P=lambda *v:A(v,float)
    if i==0:v=sm(t,5.55,6.30);return 'set',lp((-2.65,-3.95,.62),(m-.55,-3.10,.80),v),lp((-2.36,0,1.20),(m+.05,y,1.10),v),62-2*v,5-6*v
    if i==1:v=sm(t,7.08,7.45);return 'set',P(m-1.00+.12*u,-2.75+y,.42+.10*v),P(m+.12-.06*v,y*.6,1.16+.16*v),60-1*v,6-2*u
    if i==2:return 'set',P(m-1.55,-2.75,.34),P(m+.12,0,1.42+.12*e),66,7
    if i==3:return 'speed',P(m-.30,-3.0,.80),P(m-.20,0,1.22),58,-9
    if i==4:return 'set',P(m-.35,-3.3,4.6-.3*u),P(m+.05,0,.75),52,9-4*u
    if i==5:return 'set',P(k-1.45+.18*e,-1.42+.10*e,1.30),P(k-.32,-.12,1.40),40-9*e,-5+3*u
    if i==6:return 'set',P(b-.98+.12*u,-1.55,1.42),P(k-.55,.0,1.30),54-2*u,4
    if i==7:return 'set',P(m-.55,-2.25,.70),P(m+.10,0,1.28),58,9
    if i==8:return 'set',P(m-1.7+.35*u,-5.0+.4*u,2.55-.3*u),P(m+.08,0,.98),44,-3
    if i==9:return 'set',P(m-.72+.30*u,-2.95,.46),P(m+.02,0,1.10),62,6-9*u
    if i==10:return 'set',P(m-.42,-2.55+.15*u,.42),P(m+.04,0,1.12),62,8-3*u
    if i==11:return 'set',P(k+.10-.1*u,-2.25,.86),P(m-.16,.0,1.26),56-2*u,-5+2*u
    if i==12:return 'set',P(b-.62,-2.05+.1*u,.55),P(k-.38,0,1.30),62,-8+3*u
    if i==13:return 'set',P(m-.55+.25*u,-2.65,1.28),P(m-.02,0,1.32),58,5-3*u
    if i==14:v=sm(t,18.24,18.7);return 'set',P(m-.60,-2.75+.1*u,.50),P(m-.02,0,1.30+.26*v),64,-7+3*u
    if i==15:v=sm(t,19.78,20.16);return 'set',lp(P(m-1.05,-2.45,1.95),P(m-.85,-2.7,.95),v),lp(P(m-.10,0,1.78),P(m-.02,0,1.12),v),56+2*v,9-6*v
    if i==16:return 'set',P(k+.28,-2.35,1.02),P(b+.36,0,1.20),58,6-3*u
    if i==17:return 'set',P(b-.95,-1.62+.1*u,1.62),P(k-.42,0,1.28),56,-5+2*u
    if i==18:v=sm(t,23.05,23.4);return 'set',P(m-.55-.25*v,-2.85,.46+.06*v),P(m+.04,0,1.10+.06*v),61,5
    if i==19:return 'set',P(m-.55,-2.35,3.05),P(m+.04,0,.92),56,-6+3*u
    if i==20:return 'set',P(k-1.55+.12*e,-1.45,1.62),P(k-.12,.0,1.72),40-5*e,-6
    if i==21:return 'set',P(m-.80,-2.6,1.05),P(m+.06,0,1.32),58,7-3*u
    if i==22:return 'set',P(m-.92+.1*u,-2.65,.34),P(m+.08,0,1.12),58,-5+2*u
    if i==23:return 'set',P(b-.42,-2.15,.22),P(k-.36,0,1.32),66,8-4*u
    if i==24:an_=math.radians(-128+46*e);return 'set',P(m+3.35*math.cos(an_),3.35*math.sin(an_),.62+.35*e),P(m+.05,0,1.18),58,-6+4*u
    if i==25:v=sm(t,31.5,31.95);return 'set',P(m-.85+.2*v,-2.85-.35*v,.62),P(m+.08,0,1.22),60,8-4*u
    if i==26:return 'set',P(b+.10+.10*u,-2.55+.75*u,.50+.12*u),P(b-.04-.06*u,.0,1.02-.02*u),57-8*u,-8+5*u
    if i==27:v=sm(t,34.2,34.5);return 'set',P(b-1.10+.25*v,-2.0-.35*v,.42),P(m+.22,.0,1.38-.14*v),66,9-4*u
    if i==28:return 'set',P(m+.05,-2.75,.98),P(m+.02,0,1.18),56,-10+3*u
    if i==29:
        w=_eye(t);return 'set',w[0]+w[1]*(1.12-.10*u)-w[2]*.16-w[3]*.06,w[0]-w[3]*(.075-.006*u),25-2.*u,5-3*u
    if i==30:return 'set',P(m-.72+.1*u,-2.45,.30),P(m+.03,0,1.02),58,8-5*u
    if i==31:return 'set',P(m-.02,-2.50+.14*e,.98),P(m+.02,0,1.10),50-1.5*e,0
    if i==32:
        v=sm(t,36.84,37.14);z=launchz(t);return 'set',P(k-1.35-.05*v,-2.80-.55*v,.45+(z*.60-.4)*v),lp(P(m+.10,0,1.36),P(k-.05,.02,z+.45),max(v,.35*sm(t,36.70,36.88))),58+4*v,-7+10*v
    if i==33:z=launchz(t);return 'set',P(k-1.7,-3.3,1.6+z*.20),P(k+.02,.0,z+.25),62,6-3*u
    if i==34:return 'set',P(k-1.55+.12*u,-2.3+.2*u,7.7-.2*u),P(k+.08,.55,14.1+.6*u),60-6*u,-9+12*u
    if i==35:v=sm(t,39.10,39.34);return 'set',P(b+1.20,-2.75,.30+.1*v),P(b+.02,0,1.05-.22*v),56-6*v,6-3*u
    c0=cams(0.);d=XEND-_xb()[0][0];v=sm(t,39.46,39.86);return 'set',lp(P(b+1.20,-2.9,.36),A(c0[1])+A([d,0,0]),v),lp(P(b+.12,0,.95),A(c0[2])+A([d,0,0]),v),lpf(54,c0[3],v),lpf(3,c0[4],v)
def _eye(t):p=bb(t);G=rig.body(cast.BR,dict(p));R,T=p['xf'];HM=R@G['HM'];return R@G['hc']+T,HM@A([0,-1.,0]),HM@A([1.,0,0]),HM@A([0,0,1.])
# ================================================================ the launch: a body, not a picture that is moved up
VK,GK_=12.4,4.2
_LK=[None]
def launchz(t):a=t-TLA;return 1.0 if a<=0 else 1.0+VK*a-GK_/2*a*a
def _launch():
    p=kb(TLA-.01);P0=rag.points(wb('K',p));c=P0.mean(0);V=np.tile(A([.10,.30,VK]),(15,1));om=A([.25,1.25,.45]);V=V+np.cross(om,P0-c);I=rag.I
    for k_,f in(('h',1.05),('c',1.04),('hL',.88),('hR',.90),('eL',.93),('eR',.94),('aL',.90),('aR',.87),('kL',.95),('kR',.93)):V[I[k_]]*=A([1,1,f])
    key=hashlib.md5(repr((P0.round(5).tolist(),V.round(5).tolist(),open('rag.py').read())).encode()).hexdigest();f='simk_'+key+'.pkl'
    if not os.path.exists(f):L=rag.Limp(rig,cast.KG,V_(KLO2,kL='claw',kR='claw'),P0,V,2.35,g=GK_,drag=.012,floor=-50.,tone=7.);pickle.dump((L.R,L.K),open(f,'wb'))
    l=rag.Limp.__new__(rag.Limp);l.R,l.K=pickle.load(open(f,'rb'));return l
def launchp(t):
    if _LK[0] is None:_LK[0]=_launch()
    p=dict(_LK[0].pose(max(0.,t-TLA)));p['limp']=True;p['kL']=p['kR']='claw';R,T=p['xf'];z=A([0,.45*sm(t,37.6,38.1),0]);p['xf']=(R,T+z);return p
# ================================================================ effects
CKP=lambda t:A([kxf(min(t,36.7))-.62,-.22,1.30])
def _wr2():return SHELLC(20,80,tuple(A(kg(19.6)['R']['cuff'])),(-1.2,-1.0,1.2),(.03,.13))
_W2=[None]
STP2=[Chunks(26,140+i,lambda q,n,x=x:A([x,-.1,.05])+q.normal(0,1,(n,3))*A([.30,.30,.01]),lambda q,n,p:q.normal(0,.8,(n,3))+A([0,0,1.9]),(.02,.12),'wood1',9.8,0.,.6,(.5,1.4,.25)) for i,x in enumerate((-1.75,-.55,.55,2.30,3.55,3.05))]
STT=(8.32,20.14,12.72,28.72,36.62,39.10)
def fx2(t,GB,GK,S):
    w=lambda h,d:h-.001<=t<h+d
    if GK is not None and t<TLA:
        for i,b in enumerate(BL):
            if w(b.t,.55):
                d=(-.55,-.3,.9) if b.up else (-1,-.3,.25);c=GK['cp'](*b.xz,.02);impact1(c,t,b.t,d,.80+.42*b.k,31+i*7)
                if b.t>=7.:sparks(c,t,b.t,int(16+22*b.k),(-1,-.5,.7),.8,(2,6.5),.55,int(b.t*10),7.,.010,(EM,EH,WH))
                if b.k>=1.05:lines(t,(1,0,0) if not b.up else (0,0,1),c,26,a=.75*pulse(t,b.t,6),col=WH,seed=i+3)
        for h in [b.t for b in BL if b.big or b.kind=='Rc']+[26.6,31.5]:
            if w(h-.03,.6):vents(GB,t,h-.02,'R',1.25)
        if crk(t)>.3:stream(GK['core'],(-1,-.5,.8),t,int(8+22*sm(t,14.,33.)),(.8,3.2),.6,.45,5,.007,(EM,EH,WH),1.,3.)
        if t>29.5:flakes(GK,t,.8)
    # Krag's two swings cut the air
    for h,L in((6.52,'R'),(13.62,'R'),(34.62,'R')):
        if h-.12<t<h+.26 and GK is not None:slash(GK[L]['sh']+A([-.10,-.10,-.02]),(0,1,0),(-1,0,.02),1.05,-1.5,-1.5+3.1*sm(t,h-.10,h+.12),.24,1-sm(t,h+.08,h+.26),WH,WH)
    if w(7.62,.9):puffd((SK_(7.62)+.2,-.1,0),t,7.64,10,.13,.6,.8,.2,(-.3,0,0),21)
    if w(7.92,.8):puffd((kxf(7.95),-.2,0),t,7.93,14,.16,.8,1.2,.25,(0,0,0),22)
    if 7.95<t<8.30:lines(t,(0,0,-1),A(clashpt()),20,a=.7*sm(t,8.10,8.27),col=WH,seed=8)
    if w(8.30,1.6):
        c=A(clashpt());impact1(c,t,8.30,(-.4,-.2,1),2.2,17);X_=float(c[0]);shockwave((X_+.1,0,.04),t,8.30,3.4,.45,.5,WH,1.,46,3);puffd((X_+.1,0,0),t,8.31,24,.24,1.1,2.4,.45,(0,0,0),18);spikes((X_+.1,0,0),t,8.30,1.5,16,.42,.55,L_('#c99a5c'),7);chunk(STP2[0],t-8.30,2.2);vents(GB,t,8.29,'R',1.6)
    if w(8.42,.7):
        for i,a in enumerate((8.46,8.56,8.66)):puffd((bx(a)-.1,-.1,0),t,a,6,.09,.5,.8,.15,(-.8,0,0),23+i)
    if t>=9.1 and t<13.:GL1.draw(t-9.1)
    if 11.6<t<13.6:GL7.draw(t-11.4)
    if w(12.72,1.):puffd((kxf(12.75)+.2,-.1,0),t,12.74,14,.17,.8,1.2,.25,(.4,0,0),24);chunk(STP2[2],t-12.74)
    if 12.75<t<13.6:puffd((bx(12.9)-.2,-.1,0),t,12.9,9,.11,.6,.8,.2,(-1.,0,0),25)
    if w(17.24,.3):lines(t,(-1,0,0),GB['hc'],18,a=.6*pulse(t,17.24,6),col=WH,seed=11)
    if w(18.0,.35):impact1(A(GK['R']['palm'])+A([-.05,-.18,0]),t,18.0,(-1,-.3,.4),.7,27)
    if w(18.40,.5):lines(t,(0,0,1),GB['hc'],20,a=.7*pulse(t,18.40,4),col=WH,seed=12)
    if w(19.6,1.2):
        c=A(kg(19.6)['R']['cuff'])
        if _W2[0] is None:_W2[0]=_wr2()
        impact1(c+A([-.10,-.12,0]),t,19.60,(-1,-.4,.4),1.35,29);chunk(_W2[0],t-19.6);sparks(c,t,19.6,50,(-1,-.6,.3),.9,(2,6),.55,37,7.,.009,(EM,EH,WH));vents(GB,t,19.58,'R',1.3)
    if w(20.12,1.2):puffd((bx(20.15),-.15,0),t,20.13,18,.17,.8,1.5,.3,(0,0,0),30);chunk(STP2[1],t-20.13,1.8)
    if 22.8<t<25.15:   # boots plough the boards
        for i,b in enumerate(b for b in BL if 22.7<b.t<25.):
            if w(b.t,.55):
                for y_ in(-.42,.42):sparks((kxf(t)-.1,y_,.05),t,b.t+.02,16,(-1,-.2,.7),.7,(2,5),.4,60+i,8.,.010,(EH,EM,WH))
                puffd((kxf(b.t)+.45,-.2,0),t,b.t+.03,9,.13,.6,1.,.25,(1.,0,0),40+i)
    if t>=25.4 and w(25.4,.4):lines(t,(0,0,1),GK['hc'],18,a=.7*pulse(t,25.42,4),col=WH,seed=16)
    if w(26.6,1.3):
        c=gsurf(26.60);impact1(c+A([-.02,-.10,0]),t,26.60,(-1,-.2,.35),1.9,41);chunk(GSC,t-26.6);lines(t,(1,0,0),A(c),30,a=.9*pulse(t,26.6,4),col=WH,seed=15);puffd((kxf(26.6)+.3,-.1,0),t,26.64,12,.15,.7,1.2,.25,(1.2,0,0),42)
    if 27.05<t<27.9:
        for i,(L,h) in enumerate((('L',27.08),('R',27.12),('L',27.24),('R',27.28))):steam(GK[L]['sh']+A([-.10,-.10 if L=='L' else .1,.16]),(-.2,-.5 if L=='L' else .5,1.),t,h,8,1.4,.12,.6,i*3,.3)
    for i,h in enumerate((28.7,29.1,29.5)):
        if w(h,1.):puffd((bx(h)+.1,-.1,0),t,h,8,.12,.6,.9,.25,(0,0,0),45+i);chunk(PLK[i],t-h,1.9)
    if 30.5<t<32.6:
        for i,m in enumerate(FLK):chunk(m,(t-30.55-.22*i)*.75)
    if w(31.5,1.):
        c=A(kg(31.5)['cp'](0,-.02,.05));impact1(c+A([-.05,-.10,0]),t,31.50,(-1,-.2,.3),2.0,51);lines(t,(1,0,0),c,34,a=.9*pulse(t,31.5,3.5),col=WH,seed=18);vents(GB,t,31.48,'L',1.5)
        for i,a in enumerate((31.54,31.66,31.78,31.90)):puffd((kxf(a)+.3,-.15,0),t,a,9,.14,.7,1.1,.25,(1.2,0,0),52+i)
    if 32.7<t<34.9:
        j=max(0.,t-32.7)
        for i in range(18):
            h=32.75+.11*i
            if h<=t<h+.45:
                for k_,(x_,n_) in enumerate(GB['R']['vents']):steam(x_+n_*.02,n_+A([-.7,0,.4]),t,h,2+int(j*1.8),.8+.75*j,.036+.026*min(j,1.6),.45,i*3+k_,.30)
        if t>33. and t<34.4:lines(t,(1,0,0),GB['hc'],int(12*sm(t,33.,34.3))+10,a=.3+.4*sm(t,33.,34.3),col=WH,seed=19)
    if w(35.82,.6):vents(GB,t,35.84,'R',1.);puffd((bx(35.9)-.35,.05,0),t,35.86,8,.10,.6,.7,.15,(-.5,0,0),53)
    if 36.2<=t<36.6:   # nothing moves but the light
        q=np.random.RandomState(5);m=14;X=A([M_(36.4)-.05,-.35,1.15])+q.uniform(-1,1,(m,3))*A([.75,.30,.95]);X=X[clear_(X,.26)]
        for i,x in enumerate(X):b=rocks_(1,i+40,(.35,1.8,.25))[0]*.030;C.fr.add(Mesh(b@rot(q.normal(size=3),i*1.3).T+x,RT,'wood1' if i%2 else 'wood2',.7,True))
    if 36.6<=t<38.9:
        UX=kxf(36.6);j=jawpt(36.6);o=A([UX-UPX,0,0])
        if t<37.3:impact1(j+A([0,-.10,-.02]),t,36.60,(.1,-.1,1),2.8,55)
        if t<37.92:
            [chunk(k_,t-36.68,3.15) for k_ in KCH];chunk(FLC,t-36.66,2.0)
            for h,z_ in((36.68,1.7),(36.80,2.4),(36.94,3.4),(37.14,5.4),(37.36,7.6),(37.58,9.6)):ring((UX,0,z_),t,h,1.5,(0,0,1),.30,.07)
            shockwave((UX-.6,0,.05),t,36.66,4.2,.5,.6,WH,1.,56,9);puffd((UX-.7,0,0),t,36.66,30,.28,1.2,2.8,.6,(0,0,0),56);spikes((UX-.7,0,0),t,36.66,1.9,18,.45,.75,L_('#c99a5c'),12);vents(GB,t,36.62,'R',2.) if GB else None
            if t>36.7:
                z=launchz(t);lines(t,(0,0,1),A([UX,0,z]),44,a=.9 if t<37.2 else .7,col=WH,seed=22,deep=.7);darts(A([[UX+dx,dy,max(.2,z-1.0-L_a)] for dx,dy,L_a in((-.42,-.25,3.2),(.0,-.35,3.8),(.38,-.12,3.0),(.18,.25,3.5),(-.2,.2,2.6))]),A([0,0,1.]),np.minimum(3.0,max(.05,z-1.2)),.030,WH,.95,0,.75)
                if GK is not None and 'core' in GK:stream(GK['core'],(0,-.3,-1),t,34,(3,9),.35,.5,8,.014,(EM,EH,WH),1.,3.)
        else:
            for g in GLR:g.draw(t-38.0,.9)
            c=A([UX,.60,13.8])
            if t>=38.0:impact1(c-A([0,0,.2]),t,38.0,(0,0,1),4.0,61);shockwave(c,t,38.0,5.,.4,.5,WH,1.,60,17);lines(t,(0,0,1),c,34,a=.9*pulse(t,38.,3),col=WH,seed=23);chunk(KDB,t-38.0)
            elif GK is not None:g=GK['hip'];darts(A([g+A([dx,dy,-4.2]) for dx,dy in((-.45,-.2),(.0,-.4),(.42,.1),(.1,.4))]),A([0,0,1.]),3.4,.035,WH,.95,0,.7)
            if t>38.55 and GK is not None:star(GK['hip'],1.6*sm(t,38.62,38.72)*(1-sm(t,38.80,38.95)),WH,4,.2,.10,1,0,.3,3,.1)
    if t>=39.:
        GLL.draw(t-38.5);GLR[1].draw(t-38.0)
        if t>=39.1:puffd((XLD,0,0),t,39.11,20,.18,.9,1.7,.35,(0,0,0),63);shockwave((XLD,0,.04),t,39.11,2.2,.35,.3,WH,1.,40,31);chunk(STP2[5],t-39.11,2.0)
        if t>39.42:lines(t,(1,0,0),GB['hc'],56,a=1.*sm(t,39.44,39.56),col=WH,seed=24,deep=1.);puffd((XLD-.2,0,0),t,39.48,16,.18,.8,1.4,.3,(-1.4,0,0),65);spikes((XLD-.2,0,0),t,39.48,.9,10,.28,.5,L_('#c99a5c'),66)
        for h in(39.32,39.52,39.72):vents(GB,t,h,'L',1.3)
def perm2(t):
    KEEP0(t)
    if t>=8.3:cracks((float(clashpt()[0])+.1,.0),1.5,eo(t,8.3,8.7),13,6,.034,z=.013)
    if t>=12.74:cracks((kxf(12.75)+.1,.1),.9,eo(t,12.74,13.),9,12,.026,z=.012)
    if t>=20.13:cracks((bx(20.15),-.15),.8,eo(t,20.13,20.4),9,15,.026,z=.012)
    if t>=28.7:cracks((bx(28.7)+.1,.0),1.0,eo(t,28.7,29.6),12,18,.030,z=.013)
    if t>=36.6:cracks((kxf(36.6)-.6,.0),2.2,eo(t,36.62,37.),15,21,.042,z=.014)
    if t>=39.1:cracks((XLD,-.05),1.1,eo(t,39.1,39.4),10,25,.030,z=.016)
KEEP0=KEEP['permanent']
def trail2(t):
    if t<22.8:return
    x0=kxf(22.8)+.30;x1=kxf(min(t,25.05))+.15
    if x1-x0>.05:
        for y in(-.45,.45):
            n=max(3,int((x1-x0)*6));X=np.linspace(x0,x1,n);w=.060*np.minimum(1,np.minimum((X-x0)*4+.2,(x1-X)*4+.25))
            for k,c_,z in((1.,'#8a5f33',.014),(.35,'#5e3d1e',.016)):V=np.concatenate([np.c_[X,y-w*k,np.full(n,z)],np.c_[X,y+w*k,np.full(n,z)]]);C.F.put(V,np.r_[lin(c_),1.],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
KEEP['permanent']=lambda t:perm2(t) if t>=5.6 else KEEP0(t);KEEP['trails']=trail2
SHK=[(b.t,.022+.028*b.k+(.02 if b.big else 0)) for b in BL]+[(7.93,.05),(8.30,.11),(12.74,.05),(18.0,.03),(19.6,.06),(20.13,.05),(26.6,.09),(27.8,.03),(31.5,.09),(36.6,.13),(36.70,.10),(38.0,.12),(39.10,.08),(39.48,.03)]
def shake2(t):
    o=A([0.,0,0])
    if 36.2<=t<36.6:return o
    for h,k in SHK:
        d=t-h
        if -1e-6<=d<.4:o=o+A([.5,.1,-.8])*k*math.exp(-d*10)*math.cos(d*44)
    return o+A([math.sin(t*2.1),0,math.sin(t*1.7+1)])*.006
NEARF=()
def shot2(t,bare):
    m,pos,look,fov,ro=cams2(t);S=dict(B=None,K=None,cam=None,post=None,roll=ro,light=dict(sh=3.4),side=-1,shk=0.,amb=.6 if 37.9<t<39 else 1.,ground=0,kair=1,beams=0. if 36.66<t<39 else 1.)
    if t<TLA:S['K']=kb(t)
    elif t<39.:S['K']=launchp(t);S['kb']=1
    if not 37.92<=t<39.0:S['B']=bb(t)
    if 34.94<=t<35.80:S['K']=None;S['light']=dict(sh=.7);S['amb']=.5
    elif 7.<t<TLA:
        pk_=max([math.exp(-(t-b.t)*5)*min(1.3,b.k) for b in BL if t>=b.t]+[0.]);S['light']=dict(sh=3.2,pts=[(CKP(t),'#FF8428',.85,min(1.,.10+.45*crk(t)+.35*pk_))])
    elif TLA<=t<37.9:S['light']=dict(sh=4.,pts=[(A([kxf(36.6)-.6,-.7,launchz(t)+.1]),'#FF8428',1.4,.6)])
    if 36.2<=t<36.6:S['noglow']=1
    S['fx']=lambda GB,GK,S:fx2(t,GB,GK,S);sh=shake2(t)*(.35 if 34.9<t<35.8 else 1.);S['cam']=(A(pos)+sh,A(look)+sh*.8,fov);return S
INKH2=((7.0,(.55,.45)),(8.30,(.48,.40)),(19.60,(.50,.36)),(26.60,(.52,.42)),(31.50,(.52,.44)),(36.60,(.52,.40)))
_s1=open('open1_cast.py',encoding='utf-8').read();_s1=_s1[_s1.index('def shoot1('):_s1.index("R_='#DC2626'")]
exec(_s1.replace('def shoot1(','def shoot2(').replace('m=cams(t)[0]','m=cams2(t)[0]').replace('shot1(t,0)','shot2(t,0)').replace('INKH','INKH2').replace('abs(t-T0)<.2','abs(t-36.65)<.2').replace('rays2((.30,.50),VIO','rays2((.48,.42),VIO').replace("ac=dict(INKH2)","t=[h for h,_ in INKH2 if t>h-.004][-1]+1/60;ac=dict(INKH2)"))   # one picture, really held
def shootF(t,W,H,ss=2):
    if t<5.6-1e-6:return shoot1(t,W,H,ss)
    return shoot2(t,W,H,ss)
def _sh2(a):t,W,H,ss,cr=a;im=np.clip(shootF(t,W,H,ss),0,255).astype(np.uint8)[...,::-1].copy();h=im.shape[0];im=im[int(h*cr[0]):int(h*cr[1])];cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(0,0,0),4);cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(255,255,255),1);return im
def warm():kb(6.);bb(6.);bx(6.);bfeet();_tr();kg(26.6);kg(8.3);clashpt();body_('B',1.);launchp(37.)
