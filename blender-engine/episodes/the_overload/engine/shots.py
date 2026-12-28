# ================================================================ where everybody is
KX1=.44
def KX(t):return float(kf(t,[(0,.44),(2.72,.44),(3.0,.30),(4.80,-2.30,'l'),(4.92,-2.36,'l'),(5.25,-2.06,'o'),(5.4,-2.06),(7.0,-2.02),(7.25,-1.92,'o'),(7.60,-1.92),(7.86,-1.08,'o'),(8.62,-1.08),(8.80,-1.03,'o'),(9.6,-1.03),(11.2,-1.0),(11.35,-.95,'o'),(11.6,-.70),(11.8,-.70),(12.05,-.52,'o'),(12.3,-.52),(12.85,.42,'s'),(13.0,.42),(14.6,.44),(15.15,.52,'o'),(16.9,.60),(17.2,.62),(17.62,.30,'o'),(18.0,.32),(20.0,.42),(20.7,.46),(20.8,.52,'o'),(21.1,.52),(21.2,.60,'o'),(21.5,.60),(21.6,.69,'o'),(21.9,.69),(22.0,.79,'o'),(22.3,.79),(22.42,.92,'o'),(22.8,.92),(22.98,1.28,'o'),(23.3,1.30),(23.5,1.74,'o'),(23.8,1.76),(23.98,2.14,'o'),(24.4,2.18),(24.58,2.56,'o'),(24.8,2.58),(24.99,2.96,'o'),(26.6,3.0),(26.85,3.32,'o'),(28.7,3.35),(28.85,3.39,'o'),(29.1,3.39),(29.25,3.44,'o'),(29.5,3.44),(29.7,3.52,'o'),(30.0,3.55),(31.0,3.85,'l'),(31.5,3.88),(32.0,4.86,'o'),(33.7,5.0),(34.35,4.62,'i'),(41,4.62)]))
def BX_(t):return float(kf(t,[(0,-.80),(2.70,-.80),(2.72,-.86,'l'),(3.60,-4.55,'o'),(3.70,-5.02,'l'),(4.60,-5.05),(4.90,-3.05,'l'),(5.12,-3.10),(5.35,-3.02),(5.4,-3.02),(7.6,-2.98),(7.95,-2.90),(8.25,-2.52,'s'),(8.7,-2.52),(9.6,-2.30),(10.7,-2.10),(11.1,-1.98),(11.6,-1.66),(11.75,-1.62),(12.2,-1.44),(12.5,-1.36),(13.0,-1.36),(13.34,-.60,'o'),(17.6,-.46),(17.8,-.46),(20.2,-.55),(20.35,-.55),(20.6,-.52),(41,-.52)]))
BF=lambda t,d=1.02:KX(t)-d   # fighting distance
def B_(q,t,x,y=0.,z=0.,R=None,wind=(-.05,.10,.02),c=None):
    q=dict(q);q['hy']=q['hy']-.26;return fig(q,t,(x,y-.10,z),RY_-.20 if R is None else R,wind,c)
def K_(q,t,x,y=0.,z=0.,R=None,c=None,op=.20):   # both fighters are staged a little open to the lens, so faces and the chest stay readable
    q=dict(jk(q,t));q['twist']=q['twist']+op;q['hy']=q['hy']-op*.9;return fig(q,t,(x,y,z),LY_+.34 if R is None else R,(0,0,0),c)
def pop(c,t,h,d=(-1,0,.15),s=1.,crk_=0.,seed=0):   # one landed punch: ink star, torn white crest, dust lines, orange sparks once the shell is open
    a=t-h
    if a<-1e-6:return
    n=nz(C.cam['pos']-c)
    if a<.075:flash(c+n*.10,.25*s,1-a/.12,(WH,GO,INKC),seed+int(a*60),seed*.7)
    if a<.30:shockwave(c+A(d)*.03,t,h,.85*s,.26,.10,WH,1.,30,seed,d)
    if a<.26:
        q=np.random.RandomState(seed+3);m=10;b=q.uniform(0,2*pi,m);R=C.cam['R'];D=R[:,0]*np.cos(b)[:,None]+R[:,1]*np.sin(b)[:,None];e=1-(1-a/.26)**2.2;X=c+n*.06+D*(.22+.50*e*q.uniform(.6,1.1,m))[:,None]*s;l_=.26*s*(1-a/.26)*q.uniform(.6,1.2,m);ok=clear_(X,.26)&clear_(X+D*l_[:,None],.26);darts(X[ok],D[ok],l_[ok],.016*s,np.where((np.arange(m)%3==0)[:,None],INKC,WH)[ok],1.,0,.3)
    if crk_>0:sparks(c+A(d)*.04,t,h,int(16+34*crk_),A(d)+A([0,0,.35]),.75,(1.5,6.),.42,seed+5,8.,.0085,(EM,EH,WH))
    else:puffd(c+A(d)*.05,t,h,5,.055*s,.35,.5,.2,A(d)*.5,seed,'st',-9)
def vents(GB,t,h,L='R',s=1.):
    if GB is None:return
    for i,(x,n) in enumerate(GB[L]['vents']):steam(x+n*.02,n*1.+A([-.9,0,-.05]),t,h,4,.9*s,.046*s,.36,i*3+int(h*10)%7,.30)
def contact(GK,xz):return GK['cp'](*xz)
def runhits(t,GB,GK,hits,s=1.):
    for i,(h,kd) in enumerate(hits):
        q=KIND[kd] if isinstance(kd,str) else kd
        if h-1e-6<=t<h+.5:pop(contact(GK,q[3]),t,h,(-1,0,.15),(.85+.25*q[4])*s,crk(t),i*7+int(h*10));vents(GB,t,h-.03,q[2],s)
WD=Chunks(90,61,lambda q,n:A([BX,BY,.35])+q.normal(0,1,(n,3))*A([.30,.75,.12]),lambda q,n,p:q.normal(0,1.6,(n,3))+A([-1.4,0,3.2]),(.05,.30),'wood1',9.8,0.,.8,(.35,1.9,.22))
WD2=Chunks(70,62,lambda q,n:A([BX,BY,.35])+q.normal(0,1,(n,3))*A([.30,.75,.12]),lambda q,n,p:q.normal(0,2.2,(n,3))+A([-.6,-.6,3.0]),(.03,.20),'wood2',9.8,0.,.7,(.30,1.7,.22))
LENS=Chunks(46,63,lambda q,n:A([-4.75,-1.6,.5])+q.normal(0,1,(n,3))*A([.6,.35,.35]),lambda q,n,p:q.normal(0,1.1,(n,3))+A([1.0,-3.4,1.9]),(.05,.30),'wood1',9.8,0.,.9,(.30,1.8,.20))
LND=Chunks(40,64,lambda q,n:A([-4.6,-.30,.10])+q.normal(0,.22,(n,3)),lambda q,n,p:q.normal(0,1.2,(n,3))+A([-1.6,0,2.2]),(.03,.20),'wood2',9.8,0.,.7,(.35,1.6,.25))
SLM=Chunks(60,65,lambda q,n:A([-1.45,0,.06])+q.normal(0,1,(n,3))*A([.6,.4,.02]),lambda q,n,p:q.normal(0,1.5,(n,3))+A([0,0,2.6]),(.03,.18),'wood1',9.8,0.,.7,(.5,1.4,.25))
GL1=Glass(60,71,lambda q,n:np.stack([q.uniform(-3.4,1.2,n),q.uniform(-.6,2.0,n),q.uniform(11.6,12.4,n)],1),lambda q,n:q.normal(0,.7,(n,3)),(.08,.42))
SHELLC=lambda n,seed,c,v,sz=(.03,.14),fl=0.:Chunks(n,seed,lambda q,m:A(c)+q.normal(0,.10,(m,3)),lambda q,m,p:q.normal(0,1.2,(m,3))+A(v),sz,'shellc',9.8,fl,.8,(1.,.7,.35))
WRS=SHELLC(16,80,(.02,.30,2.05),(-1.0,-.6,1.0))
# ================================================================ 0:00 - 0:05.4
HITS+=[(0.,.02,-.04,1.)]
def s1(t,S):   # frame 1: the punch is already sunk in rubber. It gives nothing back
    S['K']=K_(heave(pk(t,[(0,V_(K0,hp=.12)),(.95,V_(K0,hp=.12)),(1.14,KLOOK,'s'),(1.50,KLOOK),(1.84,KPULL,'s')]),t),t,KX(t))
    q=pk(t,[(0,LUNGE),(.16,V_(LUNGE,bend=.24)),(.62,V_(LUNGE,bend=.27,hip=(0,-.07,-.24))),(1.10,LUNGE),(1.34,SHOCKED,'s'),(1.9,V_(SHOCKED,bend=-.02))]);j=.012*math.sin(t*70)*(t<1.05);q['twist']=q['twist']+j;q['hr']=.02*math.sin(t*52)*(t<1.05);S['B']=B_(q,t,-.80+.05*sm(t,1.12,1.5)*-1,0,0,None,(-.10-.25*pulse(t,0,5),.05,.03))
    w=1-sm(t,1.10,1.26)
    def post(GK,p):touch([('R',(.02,-.04),w,0.)],1.)(GK,p)
    S['post']=post;u=sm(t,0,1.9);v=sm(t,1.05,1.55);S['cam']=((.16-.10*u-.17*v,-3.72+.16*u-.24*v,.62+.10*u),(-.20-.17*v,0,1.20),48+1.5*v);S['roll']=-4+2.5*u
    def fx_(GB,GK,S):
        c=GK['cp'](.02,-.04,.02);a=t+.05
        if t<.42:
            for i in range(3):   # ripples of force running outwards through the shell
                r_=(.10+.62*((t*2.2+i/3)%1))
                for k in range(16):
                    an=2*pi*k/16+i;x,z=.02+r_*math.cos(an),-.04+r_*math.sin(an)*.8
                    if abs(x)<.42 and -.36<z<.17 and k%4:p_=GK['cp'](x,z,.012);x2,z2=.02+r_*math.cos(an+.30),-.04+r_*math.sin(an+.30)*.8;q_=GK['cp'](max(-.42,min(.42,x2)),max(-.36,min(.17,z2)),.012);ribbon([p_,(p_+q_)/2,q_],[.001,.009*(1-r_),.001],WH,.9,0)
        pop(c,t+.02,0.,(-1,0,.1),1.25,0,2);vents(GB,t+.10,0.,'R',.8)
        puffd((KX1,-.1,0),t+.12,0.,14,.15,1.1,1.1,.25,(0,0,0),4);spikes((KX1,0,0),t+.10,0.,.9,12,.40,.6,L_('#c99a5c'),3);lines(t,(1,0,0),c,22,a=.9*(1-sm(t,.1,.6)),col=WH,seed=2);chunk(SLM0,t+.10)
        if t>1.12:puffd((KX1+.3,-.2,0),t,1.62,6,.08,.6,.5,.1,(0,0,0),6)
    S['fx']=fx_;S['light']=dict(sh=3.4)
SLM0=Chunks(30,60,lambda q,n:A([KX1,0,.04])+q.normal(0,1,(n,3))*A([.45,.40,.01]),lambda q,n,p:q.normal(0,.8,(n,3))+A([0,0,1.7]),(.02,.10),'wood1',9.8,0.,.6,(.5,1.4,.25))
def s2(t,S):   # the wind-up over his shoulder, then the backhand throws the lens and Brant down the court
    x=KX(t);kq=pk(t,[(1.9,KPULL),(2.10,KPULL),(2.48,KBW,'s'),(2.60,V_(KBW,twist=.70)),(2.70,KBH,'i'),(2.80,KBH),(3.0,KBF,'o'),(3.3,K0)]) if t<3.05 else mixp(KBF,KWK((t-3.05)*6.2),sm(t,3.05,3.4));S['K']=K_(heave(kq,t),t,x)
    bx=BX_(t);f_=sm(t,2.70,2.80);z=.30*math.sin(pi*cl((t-2.72)/.42))+.02;crash=t>=3.70
    q=pk(t,[(1.9,V_(SHOCKED,bend=-.02)),(2.24,V_(SHOCKED,hip=(.02,.12,-.24),bend=.06)),(2.42,BLOCK,'i'),(2.68,V_(BLOCK,hip=(.02,.08,-.34))),(2.72,FLY,'i'),(3.02,V_(FLY,bend=.80)),(3.18,SKID,'s'),(3.45,V_(SKID,hip=(0,.14,-.44),bend=.62)),(3.64,V_(SKID,hip=(0,.20,-.36),bend=.40,HR=(-.50,-.24,-.10),HL=(.46,-.30,.0))),(3.73,CRASH,'i'),(3.9,V_(CRASH,bend=.44))])
    S['B']=B_(q,t,bx,0,(z if t>2.71 else 0)*(t<3.14) if t<3.2 else 0,rot(A([0,1,0]),0)@RZ(RY_),(1.0*f_*(1-crash),.05,.06));S['ground']=1
    a=A([-2.30,-.86,1.72]);la=A([.20,0,1.38]);u=sm(t,1.9,2.6);a=a+A([.12,.05,-.10])*u;wq=sm(t,2.62,2.80);cx=bx*.80-.30 if t>2.7 else -1.0;b=A([cx-.10,-3.95,.80]);lb=A([bx*.93+.10 if t>2.70 else -.45,0,1.02]);S['cam']=(lp(a,b,wq),lp(la,lb,wq),43+7*wq+3*sm(t,3.55,3.75));S['roll']=5*(1-wq)-5*wq
    def fx_(GB,GK,S):
        c=GB['R']['cuff']*.5+GB['L']['cuff']*.5
        if t<2.68:lines(t,(-1,0,0),c,14,a=.6*sm(t,2.2,2.6),col=WH,seed=3)
        if t>=2.60 and t<2.95:   # the arc of the giant fist
            ch=GK['ch'];slash(ch+A([-.10,0,-.10]),(0,-1,0) if 0 else (.35,-.6,.1),(-1,-.25,0),1.02,-.6,-.6+2.5*sm(t,2.60,2.72),.30,1-sm(t,2.74,2.95),WH,WH*1.)
        pop(A([-.70,-.12,1.30]),t,2.70,(-1,0,.2),1.7,0,5);puffd((-.7,0,0),t,2.70,12,.20,.9,1.3,.3,(-.6,0,0),7)
        if 2.95<t<3.72:
            for sd,L in((1,'L'),(-1,'R')):e=GB[L]['sole'];puffd(e+A([.05,0,0]),t%.22+.0,.0,4,.07,.35,.4,.12,(.8,0,0),int(t/.22)*3+sd);sparks(e,t%.16,0.,5,(1,0,.6),.4,(1,3),.25,int(t/.16),6.,.006,(WH,EH,WH))
            lines(t,(1,0,0),GB['hc'],34,a=.9,col=WH,seed=5)
        if t>=3.70:a_=t-3.70;chunk(WD,a_);chunk(WD2,a_);pop(A([BX+.25,-.25,.62]),t,3.70,(1,0,.5),1.5,0,8);puffd((BX,0,.1),t,3.70,14,.22,1.1,1.5,.7,(-.5,0,0),9)
    S['fx']=fx_;S['light']=dict(sh=4.2 if t>2.7 else 3.0)
def s3(t,S):   # splinters past the lens, one boot on the wreck, and he comes straight back
    k=t-3.05;x=KX(t);S['K']=K_(heave(pk(t,[(3.9,KWK(k*6.2)),(4.0,KWK((4.0-3.05)*6.2+0)),(4.9,KFL,'i')]) if t>4.90 else KWK(k*6.2),t),t,x) if t<4.9 else K_(pk(t,[(4.9,KFL),(4.96,V_(KSH,twist=.52),'i'),(5.2,KSH,'o'),(5.4,V_(KSH,bend=.24))]),t,x)
    bx=BX_(t);v=cl((t-4.60)/.30);z=(.95*math.sin(pi*.62*v)) if t<4.9 else .87*(1-cl((t-4.93)/.24)**2)
    q=pk(t,[(3.9,V_(CRASH,bend=.44)),(4.02,KNEEL,'s'),(4.12,STOMPU,'s'),(4.20,STOMP,'i'),(4.44,V_(STOMP,hip=(-.02,-.04,-.44),bend=.62)),(4.58,V_(STOMP,hip=(0,-.10,-.20),bend=.40)),(4.70,LEAPW,'o'),(4.90,LEAPE,'i'),(5.02,LEAPE),(5.18,LAND,'s'),(5.4,LAND)])
    S['B']=B_(q,t,bx,-.02,max(0.,z) if t>=4.60 else 0,RY_-.20-.45*sm(t,4.5,4.7)*(1-sm(t,5.05,5.25)),(-.9*sm(t,4.6,4.7)*(1-sm(t,5.0,5.2))-.05,.05,.05));S['ground']=t<4.60 or t>5.16
    def post(GK,p):   # the elbow lands exactly on the shoulder plate
        w=sm(t,4.80,4.90)*(1-sm(t,5.0,5.12))
        if w>0:R,T=p['xf'];e=R@rig.body(cast.BR,dict(p))['R']['el']+T;tg=GK['L']['sh']+A([-.235,.02,.10]);p['xf']=(R,T+(tg-e)*w*A([1,.8,1]))
    S['post']=post;w_=eo(t,3.9,4.02);v2=sm(t,4.55,4.90);S['cam']=(lp((-4.05,-2.95,.24),(-2.62,-3.45,.22),v2),lp(lp((-4.6,0,1.6),(-4.85,0,.78),w_),(-2.80,0,1.42),v2)+A([0,0,.0]),50+5*v2);S['roll']=-9+15*v2
    def fx_(GB,GK,S):
        chunk(LENS,(t-3.86)*1.0,.55);a_=t-3.70;chunk(WD,a_);chunk(WD2,a_);puffd((BX,0,.1),t,3.70,14,.22,1.1,1.5,.7,(-.5,0,0),9)
        if t>=4.2:chunk(LND,t-4.2);puffd((-4.62,-.18,0),t,4.20,10,.11,.7,.9,.2,(0,0,0),11);pop(A([-4.62,-.22,.06]),t,4.20,(0,0,1),.7,0,4)
        if t>=4.6:puffd((-4.9,0,0),t,4.60,12,.17,.8,1.2,.4,(-1.,0,0),12);lines(t,(1,0,0),GB['hc'],34,a=.9*(1-sm(t,5.0,5.2)),col=WH,seed=6)
        c=GK['L']['sh']+A([-.24,-.10,.10]);pop(c,t,4.90,(-1,0,.4),1.7,0,13);puffd((-2.5,0,0),t,4.94,16,.22,1.1,1.6,1.0,(0,0,.3),14)
        if 4.6<t<5.1:e=GB['R']['el'];ribbon([e+A([-.95,0,-.22]),e+A([-.5,0,-.05]),e],[.004,.05,.03],WH,.85,0)
    S['fx']=fx_;S['light']=dict(sh=4.2)
# ================================================================ 0:05.4 - 0:11.6
H4=[(5.7,'LH'),(6.1,'RX'),(6.5,'LG'),(7.0,('RH'))];KIND['RB']=(RHW,V_(RHH,bend=.30),'R',(.112,-.12),1.15,.0);H4[3]=(7.0,'RB');reg(H4)
def s4(t,S):
    S['K']=K_(pk(t,[(5.4,V_(KSH,bend=.24)),(5.62,V_(K0,twist=.05)),(6.22,V_(K0,twist=-.10)),(6.38,KSW,'s'),(6.52,KSWF,'i'),(6.72,V_(K0,bend=.24)),(7.0,V_(K0,bend=.24)),(7.10,KFL,'i'),(7.30,V_(KFL,bend=.20)),(7.6,KROAR,'s')]),t,KX(t))
    q,act=combo(t,5.40,H4,GD,V_(GD,bend=.20))
    if t<5.60:q=mixp(LAND,q,sm(t,5.42,5.60))
    if 6.36<t<6.70:d=sm(t,6.36,6.46)*(1-sm(t,6.58,6.70));q=dict(q);q['hip']=q['hip']+A([0,0,-.07*d]);q['bend']=q['bend']+.10*d
    S['B']=B_(q,t,BF(t,.98),-.02,0,None,(-.12,.06,.03));S['post']=touch(act);u=(t-5.4)/2.2;x=KX(t)-.50;S['cam']=((x-1.02+.66*u,-2.42-.12*math.sin(u*3),1.02-.22*u),(x+.04+.05*u,0,1.36+.03*u),48-3*u);S['roll']=5-9*u
    def fx_(GB,GK,S):
        runhits(t,GB,GK,H4);lines(t,(1,0,0),GK['core'] if 'core' in GK else GK['ch'],18,a=.75*max(pulse(t,h,7) for h,_ in H4 if t>=h) if t>=5.7 else 0,col=WH,seed=7)
        if 6.42<t<6.62:e=GK['R']['knuck'];slash(GK['R']['sh']+A([-.3,-.1,-.45]),(0,1,0),(-1,0,-.1),.75,-1.2,-1.2+2.4*sm(t,6.42,6.56),.16,1-sm(t,6.56,6.66),WH,WH)
        if t>=7.0:c=GK['cp'](.112,-.12,.03);sparks(c,t,7.0,46,(-1,-.5,.6),.8,(2,7),.6,31,7.,.010,(EM,EH,WH));star(c+A([-.03,-.05,0]),.34*(1-cl((t-7.)/.16)),EM,8,.2,.24,1,0,.09,3)
    S['fx']=fx_;S['light']=dict(sh=2.4,pts=[(GKC(t,.112,-.12),'#FF8428',.8,.7*pulse(t,7.0,4)+.10)] if t>=7. else ());S['amb']=.7
def GKC(t,x=.105,z=-.115):return A([KX(t)-.62,-x-.15,1.42+z])   # light position in front of his chest
def s5(t,S):   # clash two: hammer against fist
    S['K']=K_(pk(t,[(7.6,KROAR),(7.74,V_(KROAR,hip=(0,.06,-.28))),(7.96,KSLW,'s'),(8.16,KSLW),(8.30,KSL,'i'),(8.46,KSL),(8.72,KREC,'o'),(9.2,V_(K0,bend=.10)),(9.6,KFL)]),t,KX(t),0,.10*math.sin(pi*cl((t-7.62)/.24)));S['kair']=t<7.86
    RXU=V_(RXH,HR=(-.10,-.52,.16),hp=-.34,bend=.10,hip=(.02,-.16,-.22));q=pk(t,[(7.6,V_(GD,bend=.20)),(7.9,GD),(8.16,V_(RXW,hp=-.30),'s'),(8.30,RXU,'i'),(8.48,RXU),(8.75,V_(RXH,hp=-.2,bend=.16)),(9.1,V_(GD,hp=-.2)),(9.6,GD)]);S['B']=B_(q,t,BX_(t),-.02,0,None,(-.10-.6*pulse(t,8.3,4),.06,.05))
    def post(GK,p):
        w=sm(t,8.24,8.30)*(1-sm(t,8.46,8.60))
        if w>0:
            R,T=p['xf'];g=rig.body(cast.BR,dict(p))['R'];sh=R@g['sh']+T;c=(GK['L']['knuck']+GK['R']['knuck'])/2+A([.02,0,-.02]);f=nz(c-sh);p['xf']=(R,T+A([(np.linalg.norm(c-sh)-.64)*f[0]*w,0,0]));T=p['xf'][1];h0=R@g['h']+T;m=h0*(1-w)+(c-f*.115)*w;p['wR']=R.T@(m-T);p['fR']=R.T@f
    S['post']=post;u=sm(t,7.6,9.6);S['cam']=((-2.05+.25*u,-4.05+.25*u,.36+.10*u),(-1.72+.10*u,.0,1.46+.30*sm(t,8.95,9.3)),54-2*pulse(t,8.3,3));S['roll']=-7+6*u
    def fx_(GB,GK,S):
        c=(GK['L']['knuck']+GK['R']['knuck'])/2 if t<8.46 else A([-1.95,0,1.62])
        if t>=8.30:pop(A([-1.98,-.12,1.66]),t,8.30,(-.4,0,1),2.4,.4,17);shockwave((-1.5,0,.04),t,8.30,3.4,.45,.5,WH,1.,46,3);shockwave((-1.95,0,1.65),t,8.31,2.0,.30,.2,WH,1.,34,5,(1,0,.1));puffd((-1.5,0,0),t,8.30,26,.26,1.2,2.5,.5,(0,0,0),18);spikes((-1.5,0,0),t,8.30,1.6,16,.42,.6,L_('#c99a5c'),7);chunk(SLM,t-8.30);vents(GB,t,8.28,'R',1.5);lines(t,(0,0,1),A([-1.95,0,1.6]),36,a=.9*pulse(t,8.3,4),col=WH,seed=9)
        elif t>8.05:lines(t,(0,0,-1),c,20,a=.8*sm(t,8.05,8.25),col=WH,seed=8)
        if t>=8.68:puffd((KX(t)+.50,.1,0),t,8.68,8,.11,.6,.7,.15,(.6,0,0),19)
        GL1.draw(t-9.1)
        if t<8.0:puffd((-1.5,0,0),t,7.62,8,.13,.6,.8,.2,(-.6,0,0),21)
        g=GK['cp'](.10,-.10,.05);sparks(g,t,8.33,40,(-1,-.4,.8),.8,(2,6),.6,33,7.,.010,(EM,EH,WH))
    S['fx']=fx_;S['light']=dict(sh=3.4,pts=[(GKC(t),'#FF8428',.8,.16+.5*pulse(t,8.36,3))])
H6=[(11.2,'RX6')];KIND['RX6']=(RXW,RXH,'R',(.112,-.10),1.,.0);reg(H6)
def s6(t,S):   # chest macro: it glows, it spreads
    S['K']=K_(heave(pk(t,[(9.6,V_(K0,bend=.16,HL=(.76,-.10,-.40),HR=(-.76,-.10,-.40))),(10.18,V_(K0,bend=.16,HL=(.76,-.10,-.40),HR=(-.76,-.10,-.40))),(10.34,V_(KCOV,bend=.22,hp=.40,HL=(.70,-.12,-.36),HR=(-.70,-.12,-.36)),'s'),(11.2,V_(KCOV,bend=.24,hp=.42,HL=(.70,-.12,-.36),HR=(-.70,-.12,-.36))),(11.6,V_(K0,bend=.14,HL=(.76,-.10,-.40),HR=(-.76,-.10,-.40)))]),t,1.2,5.),t,KX(t))
    q,act=combo(t,10.60,H6,GD);S['B']=B_(q,t,BF(t,1.00),-.03,0,None,(-.08,.04,.02));S['post']=touch(act);u=sm(t,9.6,11.1);x=KX(t);S['cam']=((x-1.62+.30*u,-1.62+.24*u,1.52+.04*u),(x-.30,-.10,1.52+.12*sm(t,10.05,10.3)*(1-.75*sm(t,10.75,11.1))),35-7*u);S['roll']=6-5*u;S['noglow']=0
    def fx_(GB,GK,S):
        runhits(t,GB,GK,H6,.62);c=GK['core']
        for i in range(3):   # thin smoke from the teal gel
            h=9.7+.42*i;b=GK['cp'](.26,.17,.05)
            for j in range(5):
                hh=h+j*.55
                if hh<t<hh+.7:steam(b,(-.1,-.1,1.),t,hh,3,.45,.035,.70,i+j*3,.18)
        stream(c,(-1,-.6,.7),t,10+int(16*sm(t,9.6,11.2)),(.6,2.2),.5,.40,5,.0045,(EM,EH,WH),1.,3.)
        sparks(GK['cp'](.112,-.10,.03),t,11.2,40,(-1,-.6,.5),.8,(1.5,5),.45,35,6.,.006,(EM,EH,WH))
    S['fx']=fx_;S['light']=dict(sh=1.6,pts=[(GKC(t),'#FF8428',.75,.28+.16*math.sin(t*8)+.4*pulse(t,11.2,4))]);S['shk']=.6;S['amb']=.5
# ================================================================ 0:11.6 - 0:17.8
KIND['Q1']=(LHW,LHH,'L',(-.15,-.02),1.,.0);H7=[(11.8,'Q1'),(12.3,'RX')];reg(H7)
def s7(t,S):   # the one wide shot
    kq=pk(t,[(11.6,V_(K0,bend=.14)),(11.86,KST,'i'),(12.1,V_(K0,bend=.12)),(12.30,V_(K0,bend=.12)),(12.40,V_(KST,bend=-.04),'i'),(12.62,V_(KST,FR=(-.44,.62,.18),FL=(.44,-.10,0),bend=.10)),(12.72,V_(KST,FR=(-.46,.56,0),FL=(.44,-.42,.0),hip=(0,.20,-.24),bend=.20),'i'),(13.0,K0)]);S['K']=K_(kq,t,KX(t))
    q,act=combo(t,11.42,H7,V_(GD,bend=.34,hip=(0,-.06,-.28)));S['B']=B_(q,t,BF(t,1.02) if t<12.45 else -1.54+.10*sm(t,12.45,12.9),-.02,0,None,(-.20,.06,.03));S['post']=touch(act);u=(t-11.6)/1.4;S['cam']=((4.35-.30*u,-4.70+.2*u,3.55-.15*u),(-1.30+.18*u,.10,.78),39);S['roll']=-2+2*u
    def fx_(GB,GK,S):runhits(t,GB,GK,H7,1.5);GL1.draw(t-9.9);puffd((KX(t)+.55,.2,0),t,12.72,12,.18,.8,1.1,.25,(.5,0,0),23);GL7.draw(t-11.2)
    S['fx']=fx_;S['light']=dict(sh=4.4,rk=1.);S['beams']=1.2;S['shk']=.6
GL7=Glass(46,72,lambda q,n:np.stack([q.uniform(-4.6,1.8,n),q.uniform(-.2,4.,n),q.uniform(6.,14.,n)],1),lambda q,n:q.normal(0,.5,(n,3))+A([0,0,-3.]),(.10,.40))
KIND['S1']=(LHW,V_(LHH,bend=.40,hip=(-.02,-.13,-.34),hp=-.30),'L',(-.10,-.24),1.,.1);KIND['S2']=(RHW,V_(RHH,bend=.40,hip=(.02,-.13,-.34),hp=-.30),'R',(.30,-.20),1.1,.1);H8=[(14.6,'S1'),(15.1,'S2')];reg(H8)
def s8(t,S):   # under the haymaker, two hooks into the seams
    kq=pk(t,[(13.0,K0),(13.30,KSOW,'s'),(13.50,V_(KSOW,twist=-.68)),(13.62,KSO,'i'),(13.80,KSOF,'o'),(14.25,V_(K0,twist=.20,bend=.24)),(14.6,V_(K0,bend=.20)),(14.9,V_(K0,bend=.16,side=.10,hr=.06)),(15.15,V_(K0,bend=.18,side=.24,hr=.10,HL=(.66,-.30,-.62)),'i'),(15.4,V_(KCOV,side=.18))]);S['K']=K_(kq,t,KX(t))
    q,act=combo(t,14.30,H8,DUCK,V_(GD,bend=.34))
    if t<14.30:q=pk(t,[(13.0,V_(LAND,hip=(0,.06,-.40),FL=(.18,-.46,0),FR=(-.22,.40,0))),(13.30,V_(LAND,hip=(0,.02,-.36))),(13.50,V_(GD,bend=.34)),(13.62,DUCK,'i'),(13.95,DUCK),(14.10,V_(DUCK,hip=(0,.03,-.54))),(14.30,DUCK)])
    S['B']=B_(q,t,BX_(t) if t<14.3 else lp(-.55,BF(t,.98),sm(t,14.3,14.55)),-.02,0,None,(-.35*(1-sm(t,13.1,13.5))-.08,.06,.03));S['post']=touch(act);u=(t-13.)/2.4;x=KX(t);S['cam']=((x-1.55+.75*u,-3.02+.30*u,.44+.06*u),(x-.50,0,1.18+.04*u),50-3*u);S['roll']=8-11*u
    def fx_(GB,GK,S):
        runhits(t,GB,GK,H8,1.1)
        if t<13.45:puffd((BX_(t)-.2,0,0),t,13.02,12,.15,.6,.8,.2,(-1.2,0,0),25);lines(t,(1,0,0),GB['hc'],26,a=.85*(1-sm(t,13.2,13.45)),col=WH,seed=10)
        if 13.54<t<13.95:slash(GK['R']['sh']+A([-.10,-.10,-.02]),(0,1,0),(-1,0,.02),1.02,-1.5,-1.5+3.1*sm(t,13.54,13.78),.24,1-sm(t,13.76,13.95),WH,WH)
        for h,z in((14.6,.0),(15.1,.0)):sparks(GK['cp'](.24 if h>15 else -.05,-.20,.04),t,h,34,(-1,-.7,.3),.8,(2,6),.5,int(h*10),7.,.009,(EM,EH,WH))
    S['fx']=fx_;S['light']=dict(sh=2.8,pts=[(GKC(t),'#FF8428',.8,.20+.4*max(pulse(t,14.6,4),pulse(t,15.1,4)))])
H9=[(15.7,'LH'),(16.1,'RH'),(16.5,'LH'),(16.9,'RH')];reg(H9)
def s9(t,S):   # over Krag's shoulder: that grin, and then two giant hands
    kq=pk(t,[(15.4,V_(KCOV,HL=(.62,-.40,-.42),HR=(-.62,-.36,-.44),bend=.22)),(16.95,V_(KCOV,HL=(.62,-.40,-.42),HR=(-.62,-.36,-.44),bend=.20)),(17.16,KGRW,'s'),(17.24,V_(KGR,HL=(.66,-.60,-.02),HR=(-.66,-.60,-.02)),'i'),(17.42,V_(KGR,HL=(.60,-.66,-.08),HR=(-.60,-.66,-.08))),(17.62,V_(KGR,HL=(.46,-.74,-.30),HR=(-.46,-.74,-.30)),'i'),(17.8,V_(KGR,HL=(.43,-.76,-.30),HR=(-.43,-.76,-.30)))]);S['K']=K_(kq,t,KX(t)) if t<17.08 else K_(kq,t,KX(t),0,0,LY_,None,0.)
    q,act=combo(t,15.42,H9,GD);q=V_(q,hp=q['hp']-.10)
    if t>17.08:q=pk(t,[(17.08,V_(GD,hip=(0,.14,-.20),bend=.08,hp=-.34)),(17.22,V_(GD,hip=(0,.14,-.20),bend=.02,hp=-.42)),(17.44,V_(GD,hip=(.04,.12,-.25),bend=.06,side=.08,hp=-.44)),(17.62,V_(GD,hip=(0,.18,-.26),bend=.02,hp=-.46,HL=(.24,-.46,.10)),'i'),(17.8,V_(GD,hip=(0,.18,-.26),bend=.02,hp=-.46,HL=(.28,-.48,.14)))])
    S['B']=B_(q,t,BF(t,.98) if t<17. else lp(BF(17.,.98),-1.04,sm(t,17.0,17.25)) if t<17.08 else -1.10+.06*sm(t,17.08,17.4),0,0,None,(-.10,.08,.03));S['post']=touch(act);u=(t-15.4)/2.4;x=KX(15.4);v=float(t>=17.08);xk=KX(t);S['cam']=((x+.62-.10*u,-1.18+.06*u,2.02-.05*u),(x-1.06,.02,1.22),43-3*u)
    if t>=17.08:w=sm(t,17.08,17.8);S['cam']=((xk-.50-.10*w,-.02,2.26-.04*w),(-1.04,-.02,1.36),62-6*w);S['roll']=-6+4*u
    def fx_(GB,GK,S):
        runhits(t,GB,GK,H9,.8)
        for i in range(4):h=15.72+.4*i;vents(GB,t,h+.12,'L' if i%2==0 else 'R',1.2)
        lines(t,(1,0,0),GB['hc'],20,a=.6*max([pulse(t,h,7) for h,_ in H9 if t>=h] or [0]),col=WH,seed=11)
    S['fx']=fx_;b=.45+.35*math.sin(t*13);S['light']=dict(sh=2.6,pts=[(A([KX(t)-.72,-.10,1.25]),'#FF8428',.95,.30*b+.30*max([pulse(t,h,6) for h,_ in H9 if t>=h] or [0]))]);S['shk']=.7
# ================================================================ 0:17.8 - 0:25.0
def s10(t,S):   # caught, hoisted, and he breaks the wrist seam
    S['K']=K_(heave(pk(t,[(17.8,V_(KHOLD,HR=(-.30,-.60,.16),kR='open')),(18.0,KHOLD,'i'),(18.22,KHOLD),(18.52,KHOIST,'s'),(18.75,V_(KHOIST,bend=-.02,hp=-.36)),(19.5,KHOIST),(19.60,V_(KHOIST,HR=(-.24,-.76,.34),bend=.0),'i'),(19.74,V_(KHOIST,HR=(-.26,-.74,.36))),(19.98,KLET,'s'),(20.2,KLET)]),t,.8),t,KX(t))
    q=pk(t,[(17.8,V_(GD,hip=(0,.14,-.24),bend=.10,HL=(.24,-.42,.16),kL='open')),(18.0,V_(GD,hip=(0,.10,-.24),bend=.14,HL=(.20,-.42,.18),kL='claw')),(18.2,V_(GD,hip=(0,.06,-.22),bend=.16,HL=(.20,-.40,.20),kL='claw')),(18.52,HANGP,'s'),(18.80,HANGK,'s'),(19.0,V_(HANGP,twist=-.30)),(19.26,HANGW,'s'),(19.50,V_(HANGW,twist=-.78)),(19.60,HANGH,'i'),(19.76,HANGH),(20.02,V_(LAND,hip=(0,.0,-.20),FL=(.24,-.20,.16),FR=(-.22,.24,.12),HL=(.40,-.10,.10),HR=(-.40,-.10,.00))),(20.2,V_(LAND,hip=(0,.0,-.24),FL=(.26,-.24,.06),FR=(-.24,.26,.04)))])
    sw=.10*math.sin((t-18.5)*7)*sm(t,18.5,18.7)*math.exp(-max(0,t-18.5)*1.5);S['B']=B_(q,t,-.70,.05,0,RZ(RY_-.20-.62*sm(t,18.2,18.55)*(1-sm(t,19.86,20.1)))@RX(sw),(-.05,.10,.05));held=sm(t,17.92,18.02)*(1-sm(t,19.80,19.90));lift=sm(t,18.2,18.5)
    if t>=19.8:u=cl((t-19.86)/.34);S['B']['xf']=(S['B']['xf'][0],A([-.62-.02*u,.05,max(0.,.50-.50*u*u) if t>19.86 else .50]))
    S['ground']=t<18.25 or t>20.15
    def post(GK,p):
        c=GK['R']['palm']-nz(GK['R']['f'])*.02
        if held>0:
            R,T=p['xf'];g=rig.body(cast.BR,dict(p))['L'];h=R@g['h']+T-nz(R@(g['h']-g['el']))*.04;d=c-h
            if lift<1:p['xf']=(R,T+A([d[0]*held*lift,d[1]*held*lift,d[2]*held*lift]));T=p['xf'][1];p['wL']=R.T@((R@g['h']+T-(T-T))*(1-held)+(c+A([0,0,.02]))*held-T) if held>.99 else p.get('wL')
            else:p['xf']=(R,T+d*held)
        w=sm(t,19.52,19.60)*(1-sm(t,19.72,19.84))
        if w>0:R,T=p['xf'];g=rig.body(cast.BR,dict(p))['R'];h0=R@g['h']+T;cu=GK['R']['cuff']+A([-.13,-.06,.02]);m=h0*(1-w)+(cu+A([-.02,-.05,.05]))*w;p['wR']=R.T@(m-T)
    S['post']=post;u=(t-17.8)/2.4;S['cam']=((-2.05+.55*u,-3.05+.10*u,1.30-.30*u),(-.28,.05,1.36+.34*lift*(1-sm(t,19.9,20.2))),52);S['roll']=8*math.sin(u*3.0-.4)
    def fx_(GB,GK,S):
        c=GK['R']['cuff'];pop(GK['R']['palm'],t,18.0,(-1,0,0),.8,0,27)
        if t>=18.5:lines(t,(0,0,1),GB['hc'],20,a=.7*pulse(t,18.5,3),col=WH,seed=12)
        if t>=19.6:pop(A([-.30,.16,2.0]) if 0 else c,t,19.60,(-1,-.4,.3),1.5,.5,29);chunk(WRSC(c),t-19.6);sparks(c,t,19.6,50,(-1,-.6,.3),.9,(2,6),.55,37,7.,.009,(EM,EH,WH));vents(GB,t,19.58,'R',1.3)
        stream(GK['core'],(-1,-.6,.7),t,14,(.8,2.6),.5,.40,5,.006,(EM,EH,WH),1.,3.)
    S['fx']=fx_;S['light']=dict(sh=3.0,pts=[(GKC(t),'#FF8428',.8,.24)])
_wr={}
def WRSC(c):
    if 'c' not in _wr:_wr['c']=SHELLC(18,80,(-.32,.26,2.12),(-1.2,-1.0,1.2),(.03,.13))
    return _wr['c']
KIND['P1']=(RXW,RXH,'R',(.06,.02),1.1,.0);KIND['P2']=(LHW,V_(LHH,HL=(.10,-.58,-.02),eL=(1.,.2,-.3)),'L',(-.06,.01),1.1,.0);H11=[(20.7,'P1'),(21.1,'P2'),(21.5,'P1'),(21.9,'P2'),(22.3,'P1')];reg(H11)
def s11(t,S):   # pistons
    S['K']=K_(pk(t,[(20.2,KLET),(20.6,KPIS,'s'),(22.6,V_(KPIS,bend=.02))]),t,KX(t));q,act=combo(t,20.50,H11,V_(GD,bend=.30,hip=(0,-.02,-.26)),V_(RXW))
    if t<20.62:q=pk(t,[(20.2,V_(LAND,hip=(0,.0,-.24),FL=(.26,-.24,.06),FR=(-.24,.26,.04))),(20.40,LAND,'i'),(20.52,LAND),(20.62,q)]) if t<20.50 else mixp(LAND,q,sm(t,20.50,20.62))
    S['B']=B_(q,t,lp(-.62,BF(t,1.0),sm(t,20.42,20.66)),0,0,None,(-.10,.08,.03));S['post']=touch(act);u=(t-20.2)/2.4;x=KX(t);S['cam']=((x-2.45+.35*u,-2.30-.10*u,.52+.12*u),(x-.52,0,1.26),49-4*u);S['roll']=-7+5*u
    def fx_(GB,GK,S):
        runhits(t,GB,GK,H11,1.2);puffd((-.62,0,0),t,20.40,14,.15,.8,1.2,.2,(0,0,0),31)
        for h,_ in H11:
            if h<=t<h+.4:shockwave(GK['cp'](.03,.01,.05),t,h,1.5,.24,.08,WH,1.,34,int(h*10),(-1,0,.12))
        lines(t,(1,0,0),GK['ch'],26,a=.8*max([pulse(t,h,7) for h,_ in H11 if t>=h] or [0]),col=WH,seed=13)
    S['fx']=fx_;S['light']=dict(sh=3.0,pts=[(GKC(t),'#FF8428',.85,.28+.4*max([pulse(t,h,6) for h,_ in H11 if t>=h] or [0]))])
H12=[(22.8,'P2'),(23.3,'RX'),(23.8,'P2'),(24.4,'P1'),(24.8,'P2')];reg(H12)
def s12(t,S):   # drives him down the lane, boots ploughing sparks
    st=0
    for h,_ in H12:st+=eo(t,h,h+.22) if t>h else 0
    kq=V_(KPIS,bend=.04-.02*st,FR=(-.46,.40-.10*math.sin(st*pi),0),FL=(.46,-.20-.10*math.sin(st*pi),0));S['K']=K_(kq,t,KX(t));q,act=combo(t,22.42,H12,V_(GD,bend=.34,hip=(0,-.08,-.28)));s_=st*pi;q=dict(q)
    S['B']=B_(q,t,BF(t,1.02),-.02,0,None,(-.32,.06,.04));S['post']=touch(act);u=(t-22.6)/2.4;x=KX(t);S['cam']=((x-1.10-.12*u,-3.18+.10*u,.20+.10*u),(x-.48,0,1.13),50);S['roll']=5-7*u
    def fx_(GB,GK,S):
        runhits(t,GB,GK,H12,1.2)
        for h,_ in H12:
            if h<=t<h+.55:
                for L in'LR':e=GK[L]['sole']+A([-.22,0,.03]);sparks(e,t,h+.01,26,(-1,-.2,.55),.45,(1.5,5.5),.45,int(h*10)+(L=='L'),8.,.010,(EM,EH,WH));puffd(e+A([.4,0,0]),t,h,5,.10,.5,.5,.12,(.8,0,0),int(h*10))
        lines(t,(1,0,0),GK['ch'],34,a=.55+.4*max([pulse(t,h,7) for h,_ in H12 if t>=h] or [0]),col=WH,seed=14)
    S['fx']=fx_;S['light']=dict(sh=3.4,pts=[(GKC(t),'#FF8428',.9,.32+.45*max([pulse(t,h,6) for h,_ in H12 if t>=h] or [0]))])
# ================================================================ 0:25.0 - 0:34.6
def s13(t,S):   # visor flares, guard goes up, guard goes away
    S['K']=K_(heave(pk(t,[(25.0,V_(KPIS,hp=.0)),(25.40,V_(KPIS,hp=-.10)),(25.74,KGUW,'s'),(26.0,KGU,'i'),(26.58,V_(KGU,bend=.40)),(26.64,KGB,'i'),(26.95,V_(KGB,HL=(.86,-.06,-.02),HR=(-.86,-.04,-.06))),(27.4,KPIS)]),t,1.2,6.),t,KX(t))
    HX=V_(RXH,HR=(-.08,-.56,.10),hp=-.22);q=pk(t,[(25.0,GD),(25.3,V_(GD,twist=-.10)),(25.7,V_(GD,twist=-.36)),(26.44,RXW,'s'),(26.52,RXW),(26.60,HX,'i'),(26.80,HX),(27.1,GD)]);S['B']=B_(q,t,BF(t,1.06+.10*sm(t,25.6,26.)*(1-sm(t,26.5,26.6))),0,0,None,(-.10,.08,.03));w=sm(t,26.54,26.60)*(1-sm(t,26.72,26.84))
    def post(GK,p):
        if w>0:R,T=p['xf'];g=rig.body(cast.BR,dict(p))['R'];sh=R@g['sh']+T;c=(A(X13)+A([KX(t)-KX(26.6),0,0]));f=nz(c-sh);p['xf']=(R,T+A([(np.linalg.norm(c-sh)-.64)*w,0,0]));T=p['xf'][1];m=(R@g['h']+T)*(1-w)+(c-f*.112)*w;p['wR']=R.T@(m-T);p['fR']=R.T@f
    S['post']=post;u=(t-25.)/2.4;x=KX(t);S['cam']=((x-1.95+.20*u,-1.95+.10*u,1.28+.06*u),(x-.36,.0,1.66),42-3*u+3*pulse(t,26.6,4));S['roll']=6-5*u
    def fx_(GB,GK,S):
        if t>=26.6:pop(A(X13),t,26.60,(-1,0,.2),2.0,.8,41);vents(GB,t,26.58,'R',1.4);lines(t,(1,0,0),A(X13),32,a=.9*pulse(t,26.6,4),col=WH,seed=15);chunk(GSC,t-26.6)
        for i,(L,h) in enumerate((('L',27.08),('R',27.12),('L',27.24),('R',27.28))):steam(GK[L]['sh']+A([-.10,-.10 if L=='L' else .1,.16]),(-.2,-.5 if L=='L' else .5,1.),t,h,8,1.4,.12,.6,i*3,.3)
        if t>25.4:lines(t,(0,0,1),GK['hc'],18,a=.7*pulse(t,25.42,4),col=WH,seed=16)
        stream(GK['core'],(-1,-.6,.8),t,20,(.8,3.),.6,.45,6,.007,(EM,EH,WH),1.,3.)
    S['fx']=fx_;S['light']=dict(sh=2.6,pts=[(GKC(t),'#FF8428',.9,.36+.5*pulse(t,26.6,4))])
X13=(2.36,.0,1.52);GSC=SHELLC(26,81,(2.45,-.05,1.55),(-1.6,-.6,1.6),(.03,.15))
KIND['U1']=(RUW,RUH,'R',(.12,-.24),1.1,.55);KIND['U2']=(LUW,LUH,'L',(-.08,-.22),1.1,.55);KIND['U3']=(RUW,V_(RUH,hip=(.02,-.16,-.10)),'R',(.10,-.18),1.3,.6);H14=[(28.7,'U1'),(29.1,'U2'),(29.5,'U3')];reg(H14)
def s14(t,S):   # three rising body shots lift the giant off his heels
    up=eo(t,28.7,28.9)*.4+eo(t,29.1,29.3)*.3+eo(t,29.5,29.7)*.3 if t>28.7 else 0;S['K']=K_(pk(t,[(27.4,KPIS),(27.80,KBU,'i'),(28.68,KBU),(28.78,mixp(KBU,KBU2,.45),'i'),(29.08,mixp(KBU,KBU2,.55)),(29.18,mixp(KBU,KBU2,.8),'i'),(29.48,mixp(KBU,KBU2,.8)),(29.60,KBU2,'i'),(29.8,KBU2)]),t,KX(t))
    q,act=combo(t,28.44,H14,V_(RUW,HR=(-.24,-.10,-.40)),V_(GD))
    if t<28.46:q=pk(t,[(27.4,GD),(27.8,V_(GD,twist=-.20)),(28.30,V_(RUW,hip=(-.02,.12,-.50)),'s'),(28.46,V_(RUW,HR=(-.24,-.10,-.40)))])
    S['B']=B_(q,t,BF(t,.98),-.02,0,None,(-.08,.08,.06));S['post']=touch(act);u=(t-27.4)/2.4;x=KX(27.8);S['cam']=((x-1.62+.40*u,-2.62+.10*u,.38-.08*u),(x-.42+.05*u,0,1.20+.14*u),50-1*u);S['roll']=-6+8*u
    def fx_(GB,GK,S):
        runhits(t,GB,GK,H14,1.25)
        for i,(h,_) in enumerate(H14):
            if t>=h:puffd((KX(t)-1.1,0,0),t,h,7,.12,.6,.8,.2,(0,0,0),45+i);sparks(GK['cp'](.10,-.20,.05),t,h,40,(-.6,-.5,1.),.7,(2,7),.6,50+i,7.,.010,(EM,EH,WH));chunk(PLK[i],t-h)
        lines(t,(0,0,1),GK['ch'],26,a=.8*max([pulse(t,h,7) for h,_ in H14 if t>=h] or [0]),col=WH,seed=17)
    S['fx']=fx_;S['light']=dict(sh=3.,pts=[(GKC(t),'#FF8428',.95,.42+.5*max([pulse(t,h,6) for h,_ in H14 if t>=h] or [0]))])
PLK=[Chunks(16,90+i,lambda q,n:A([2.45,-.15,.05])+q.normal(0,1,(n,3))*A([.30,.25,.01]),lambda q,n,p:q.normal(0,.8,(n,3))+A([0,0,2.0]),(.03,.16),'wood1',9.8,0.,.7,(.5,1.6,.25)) for i in range(3)]
FLK=[SHELLC(12,95+i,(3.75+.1*i,-.35+.35*i,1.6),(-.4,-.6,1.0),(.04,.17)) for i in range(3)]
HITS+=[(31.5,.0,-.02,1.2)]
_shc={}
def SHC(c,t):   # where the palms land, held still while he is thrown back
    return A([KX(31.5)+(c[0]-KX(t)),c[1],c[2]])
def s15(t,S):   # spinning off balance, shedding plates, shoved into the light
    ph=(t-29.8)*8;yaw=LY_-2*pi*sm(t,29.95,31.10);w_=sm(t,29.9,30.1)*(1-sm(t,30.95,31.15));SP_=V_(K0,bend=.06,hp=-.10,side=.16*math.sin(ph),hip=(0,.04,-.16),HL=(.92,-.10,-.40+.10*math.sin(ph)),HR=(-.92,-.10,-.44-.10*math.sin(ph)),FL=(.40,-.26*math.cos(ph),.14*max(0,math.sin(ph))),FR=(-.40,.26*math.cos(ph),.14*max(0,-math.sin(ph))),kL='claw',kR='claw',twist=.25)
    kq=mixp(pk(t,[(29.8,KBU2),(30.1,SP_)]) if t<30.6 else pk(t,[(31.0,V_(K0,bend=.10,hp=.0)),(31.49,V_(K0,bend=.16,HL=(.76,-.20,-.36),HR=(-.76,-.20,-.36))),(31.58,KFL,'i'),(32.0,KOPEN,'o'),(32.2,KOPEN)]),SP_,w_);S['K']=K_(kq,t,KX(t),.10*math.sin((t-29.95)*2.7)*(t<31.1),0,yaw)
    q=pk(t,[(29.8,V_(RUH)),(30.0,GD),(30.6,V_(GD,twist=-.12)),(31.0,V_(GD,twist=.04)),(31.30,SHOVEW,'s'),(31.42,SHOVEW),(31.50,SHOVEH,'i'),(31.70,SHOVEH),(32.05,V_(GD,twist=.02))]);bx=lp(2.50,2.98,sm(t,30.5,31.4))+.50*sm(t,31.68,32.05);S['B']=B_(q,t,bx,-.02,0,None,(-.08,.08,.04));w=sm(t,31.43,31.50)*(1-sm(t,31.60,31.72))
    def post(GK,p):
        if w<=0:return
        R,T=p['xf'];G=rig.body(cast.BR,dict(p))
        cL,cR=GK['cp'](-.15,-.02),GK['cp'](.15,-.02);d=np.mean([np.linalg.norm(c-(R@G[L]['sh']+T)) for L,c in(('L',cL),('R',cR))]);p['xf']=(R,T+A([(d-.60)*w,0,0]));T=p['xf'][1]
        for L,c in(('L',cL),('R',cR)):n=nz(GK['cM']@A([0,-1.,0]));h=c+n*.065-A([0,0,.055]);m=(R@G[L]['h']+T)*(1-w)+h*w;p['w'+L]=R.T@(m-T);p['f'+L]=R.T@nz(A([.15,0,1.]));p['n'+L]=R.T@(-n)
    S['post']=post;u=(t-29.8)/2.4;x=KX(t);S['cam']=((x-1.75-.35*math.sin(u*2.)-.10*sm(t,31.5,31.75),-3.15+.30*u-.35*sm(t,31.5,31.75),.42+.10*u),(x-.42-.34*sm(t,31.5,31.75),0,1.32+.10*u),52+3*sm(t,31.5,31.75));S['roll']=9-13*u
    def fx_(GB,GK,S):
        for i,m in enumerate(FLK):chunk(m,(t-30.55-.22*i)*.75)
        if t>=31.5:c=GK['cp'](0,-.02,.05);pop(SHC(c,t),t,31.50,(-1,0,.1),1.8,1.,51);lines(t,(1,0,0),c,34,a=.9*pulse(t,31.5,3),col=WH,seed=18);puffd((KX(t)-.3,0,0),t,31.52,14,.17,.8,1.1,.25,(1.4,0,0),52);vents(GB,t,31.48,'R',1.5);vents(GB,t,31.48,'L',1.5)
        stream(GK['core'],(-1,-.4,.8),t,24,(1.,3.4),.7,.5,7,.008,(EM,EH,WH),1.,3.)
    S['fx']=fx_;S['light']=dict(sh=3.2,pts=[(GKC(t),'#FF8428',.95,.40+.4*pulse(t,31.5,4))] if t<29.95 or t>31. else ());S['beams']=1.+.8*sm(t,31.6,32.)
def s16(t,S):   # Brant coils; the giant swings blind
    S['K']=K_(heave(pk(t,[(32.2,KOPEN),(33.0,V_(KOPEN,bend=.0,HL=(.84,-.12,-.26),HR=(-.84,-.10,-.30),hr=.10)),(33.62,V_(KOPEN,bend=.08,hr=-.08,hp=.0)),(33.96,KHW,'s'),(34.20,V_(KHW,twist=-.84)),(34.42,KHA,'i'),(34.6,KHA)]),t,1.2,4.),t,KX(t))
    q=pk(t,[(32.2,GD),(32.60,V_(COIL,hip=(-.03,.06,-.30),HR=(-.32,.04,-.14),fR=(.0,-.7,.6)),'s'),(33.20,COIL,'s'),(33.9,V_(COIL,hip=(-.04,.13,-.45),HR=(-.42,.20,-.12))),(34.6,V_(COILD,hip=(-.04,.13,-.50)))]);S['B']=B_(q,t,lp(3.14,3.56,sm(t,32.3,33.2)),-.05,0,None,(-.10,.10,.05))
    u=(t-32.2)/2.4;S['cam']=((2.55+.18*u,-2.28+.14*u,.50+.08*u),(3.92,.10,1.12+.06*u),53-3*u);S['roll']=-6+4*u
    def fx_(GB,GK,S):
        j=max(0.,(t-33.05))
        for i in range(12):
            h=33.05+.13*i
            if h<=t<h+.45:
                for k,(x_,n_) in enumerate(GB['R']['vents']):steam(x_+n_*.02,n_*1.+A([-.7,0,.4]),t,h,3,1.2+.4*j,.055+.02*min(j,1.2),.45,i*3+k,.30)
        if t>33.0:q_=GB['R']['knuck'];star(q_+A([0,-.10,0]),.10+.06*math.sin(t*30),WH,4,.3,.10,1,0,.05,2,.1);lines(t,(1,0,0),GB['hc'],26,a=.65*sm(t,33.2,34.),col=WH,seed=19)
        if 34.28<t:slash(GK['R']['sh']+A([-.10,-.05,-.05]),(0,1,0),(-1,0,0),1.05,-1.8,-1.8+2.0*sm(t,34.28,34.50),.26,1.,WH,WH)
        stream(GK['core'],(-1,-.4,.8),t,26,(1.,3.6),.7,.5,7,.008,(EM,EH,WH),1.,3.)
    S['fx']=fx_;S['light']=dict(sh=3.4,pts=[(GKC(t),'#FF8428',.95,.44+.12*math.sin(t*17))]);S['beams']=1.6
# ================================================================ 0:34.6 - 0:40
def s17a(t,S):   # an inch under the fist
    S['K']=K_(pk(t,[(34.6,KHA),(34.72,KHF,'o'),(35.0,V_(KHF,twist=1.02))]),t,KX(t));q=pk(t,[(34.6,V_(COILD,hip=(-.04,.13,-.50))),(34.68,COILD,'o'),(35.0,V_(COILD,hip=(-.04,.10,-.58)))]);S['B']=B_(q,t,3.62,-.05,0,None,(.10,.9*pulse(t,34.6,4)+.1,.05))
    u=(t-34.6)/.4;S['cam']=((2.72+.10*u,-1.90,1.02),(3.92,-.02,1.16),46-2*u);S['roll']=-10+4*u
    def fx_(GB,GK,S):slash(GK['R']['sh']+A([-.10,-.05,-.05]),(0,1,0),(-1,0,0),1.05,-1.0,-1.+2.6*sm(t,34.6,34.76),.30,1-sm(t,34.76,34.98),WH,WH);lines(t,(0,1,0),GB['hc'],28,a=.9*(1-u),col=WH,seed=20)
    S['fx']=fx_;S['light']=dict(sh=2.6,pts=[(GKC(t),'#FF8428',.95,.5)])
def s17b(t,S):   # amber eyes
    q=V_(COILD,hip=(-.04,.10,-.58),hy=.30,hp=-.52-.05*sm(t,35.,35.6),hr=.03);S['B']=B_(q,t,3.62,-.05,0,None,(.25,.30,.06));S['K']=None;hd=A([3.98,-.28,1.02])
    G_=rig.body(cast.BR,dict(S['B']));R,T=S['B']['xf'];hd=R@G_['hc']+T;fw=R@G_['HM']@A([0,-1.,0]);sd=R@G_['HM']@A([1.,0,0]);u=(t-35.)/.6;S['cam']=(hd+fw*(1.15-.18*u)+sd*-.16+A([0,0,-.02]),hd+A([0,0,.012]),17.5-2*u);S['roll']=6-3*u;S['shk']=.35;S['amb']=.5
    def fx_(GB,GK,S):
        gl=np.random.RandomState(6);n=16;R_=C.cam['R'];c=hd+fw*.45;X=c+R_[:,0]*gl.uniform(-.16,.16,n)[:,None]+R_[:,1]*((gl.uniform(-.28,.28,n)+(t-35.)*.10))[:,None];m=np.abs((X-hd)@R_[:,1])>.075;darts(X[m]-R_[:,1]*.004,R_[:,1],.010,.0022,WH,1.,0,.5)
    S['fx']=fx_;S['light']=dict(sh=.7,pts=[(hd+fw*.42+sd*.10+A([0,0,-.16]),'#FF8428',.70,.42*sm(t,35.12,35.26))])
def s17c(t,S):   # the back leg loads, the fist starts to rise towards the burning jaw
    S['K']=K_(pk(t,[(35.6,V_(KHF,twist=.70,bend=.24,hp=-.02,HR=(.52,-.50,-.10))),(36.2,V_(KHF,twist=.42,bend=.14,hp=-.12,HR=(.30,-.56,-.20)))]),t,KX(t));q=pk(t,[(35.6,V_(COILD,hip=(-.04,.10,-.58))),(35.80,V_(COILD,hip=(-.04,.12,-.62),bend=.56),'s'),(36.2,V_(RISE,hip=(0,-.02,-.42),bend=.36,HR=(-.16,-.36,-.10)),'a')]);S['B']=B_(q,t,lp(3.62,3.74,sm(t,35.8,36.2)),-.05,0,None,(-.05,.10,-.10))
    u=(t-35.6)/.6;S['cam']=((2.62+.25*u,-1.62+.05*u,.26+.34*u),(3.82+.10*u,.0,.98+.40*u*u),50-4*u);S['roll']=9-6*u
    def fx_(GB,GK,S):
        lines(t,(0,0,1),GB['R']['knuck'],28,a=.8*u,col=WH,seed=21);vents(GB,t,35.82,'R',1.);jaw_glow(GK,t,.7*sm(t,35.6,35.9));puffd((3.4,.05,0),t,35.80,8,.10,.6,.7,.15,(-.5,0,0),53)
    S['fx']=fx_;S['light']=dict(sh=2.4,pts=[(A([KX(t)-.60,-.15,1.62]),'#FF8428',.9,.6)])
JAW=lambda GK:GK['hc']+GK['HM']@A([0,-.155,-.200])
def jaw_glow(GK,t,k):
    c=JAW(GK)+A([-.02,-.05,.03]);pu=.85+.15*math.sin(t*23);star(c,.26*k*pu,EM,4,.35,.10,1,0,.06,2,.1);star(c,.17*k*pu,WH,4,.35,.12,1,0,.075,2,.1)
def s18(t,S):   # everything holds its breath
    S['K']=K_(V_(K0,bend=.30,twist=.10,hp=-.16,hip=(0,.10,-.16),HL=(.84,-.10,-.42),HR=(-.90,.06,-.42),kL='claw',kR='claw'),36.2,KX(t));S['B']=B_(V_(RISE,hip=(0,-.02,-.30),bend=.16,hp=-.50,hy=.25,twist=.05,hyaw=.0,FL=(.24,-.44,0),FR=(-.26,.36,0)),36.2,3.78,-.02,0,None,(-.06,.12,.02))
    def post(GK,p):
        R,T=p['xf'];g=rig.body(cast.BR,dict(p))['R'];c=JAW(GK)+A([-.235,-.20,-.115]);sh=R@g['sh']+T;f=nz(A([.55,0,1.]));h=c-f*.10;d=h-sh;e=np.linalg.norm(d);p['xf']=(R,T+A([(h[0]-sh[0]-.44),(h[1]-sh[1])*.85,0]));S['dbg']=(h[2]-sh[2],h[1]-sh[1]);T=p['xf'][1];p['wR']=R.T@(h-T);p['fR']=R.T@f;p['nR']=R.T@nz(A([-1.,.2,.1]))
    S['post']=post;u=sm(t,36.2,36.6);S['cam']=((4.0,-2.62+.30*u,1.42),(4.06,0,1.50),45-3*u);S['roll']=0;S['shk']=0;S['amb']=1.;S['noglow']=1
    def fx_(GB,GK,S):
        jaw_glow(GK,t,.8);f=GB['R']['knuck'];q=np.random.RandomState(5)
        for i in range(5):a=2*pi*i/5+.9;lobes(f+A([.17*math.cos(a),-.05*math.sin(a),-.10+.05*math.sin(a*2)]),.034+.012*(i%3),A([math.cos(a),0,.3]),'st',.95,i,1.5)
        m=12;X=A([4.0,-.3,1.5])+q.uniform(-1,1,(m,3))*A([.62,.35,.85]);X=X[clear_(X,.26)]
        for i,x in enumerate(X):b=rocks_(1,i+40,(.35,1.8,.25))[0]*.030;C.fr.add(Mesh(b@rot(q.normal(size=3),i*1.3).T+x,RT,'wood1' if i%2 else 'wood2',.7,True))
    S['fx']=fx_;S['light']=dict(sh=2.2,pts=[(A([4.0,-.30,1.56]),'#FF8428',.75,.65)])
UPX=4.62
def KZ(t):a=max(0.,t-36.6);return float(np.interp(a,[0,.05,.8,1.3,1.40,2.4],[0,.0,10.4,12.6,13.6,34.]))
KCH=[Chunks(80,101,lambda q,n:A([UPX-.2,0,1.9])+q.normal(0,.25,(n,3)),lambda q,n,p:q.normal(0,2.8,(n,3))+A([.2,-.6,6.5]),(.05,.34),'shellc',9.8,0.,.9,(1.,.8,.35)),Chunks(60,102,lambda q,n:A([UPX-.2,0,1.8])+q.normal(0,.2,(n,3)),lambda q,n,p:q.normal(0,3.4,(n,3))+A([-.2,-1.0,3.8]),(.03,.20),'shellc',9.8,0.,.8,(1.,.8,.35))]
FLC=Chunks(60,103,lambda q,n:A([UPX-.8,0,.06])+q.normal(0,1,(n,3))*A([.7,.5,.02]),lambda q,n,p:q.normal(0,1.5,(n,3))+A([0,0,3.4]),(.03,.20),'wood1',9.8,0.,.7,(.5,1.5,.25))
def s19(t,S):   # the uppercut
    a=t-36.6;z=KZ(t);S['K']=K_(V_(KUP,hr=.12+.1*math.sin(a*9),HL=(.70+.1*math.sin(a*11),-.44,-.16)),t,UPX+.10*a,0,z,RZ(LY_)@RX(-.35*min(1.,a*2.2)-.9*max(0,a-.45)),(0,0,1.2) if a>.05 else None) if a>.05 else K_(V_(K0,bend=-.16,hp=-.62,hip=(0,.10,-.04),HL=(.84,-.24,-.20),HR=(-.80,-.20,-.30),kL='claw',kR='claw',fpL=.35,fpR=.45),t,UPX);S['kair']=a>.05
    if a>.05:S['K']=K_(V_(KUP,hr=.12+.1*math.sin(a*9)),t,UPX+.10*a,0,1.2+z,RZ(LY_)@RX(-.35*min(1.,a*2.2)-.9*max(0,a-.45)),(0,0,1.2))
    hop=.62*(1-(1-cl(a/.38))**2) if a>.05 else 0;q=pk(t,[(36.6,V_(UPCUT,hip=(0,-.04,-.14),FL=(.18,-.30,.0),FR=(-.18,.30,0),fpL=.0,fpR=.7)),(36.65,V_(UPCUT,hip=(0,-.04,-.10),FL=(.18,-.30,.0),FR=(-.18,.30,0),fpL=.1,fpR=.8)),(36.85,UPCUT,'o'),(37.9,V_(UPCUT,bend=-.02))]);S['B']=B_(q,t,3.98,-.04,hop+.08*max(0,a-.38),None,(-.05,.08,-.55*(a<.6)-.05));S['ground']=a<.05
    def post(GK,p):
        if a<.05:R,T=p['xf'];g=rig.body(cast.BR,dict(p))['R'];c=JAW(GK)-A([.03,0,.03]);f=nz(A([.12,0,1.]));h=c-f*.10;sh=R@g['sh']+T;p['xf']=(R,T+A([h[0]-sh[0]-.10,0,0]));T=p['xf'][1];p['wR']=R.T@(h-T);p['fR']=R.T@f
    S['post']=post;u=eo(t,36.62,37.0,2.4);v=sm(t,36.75,37.5);S['cam']=((3.15+.25*v,-2.55+.35*v,.42),lp((4.22,0,1.55),(4.30,.10,min(1.2+z*.86,8.8)),v if a>.05 else 0),52+10*v);S['roll']=-7+9*v
    def fx_(GB,GK,S):
        c=A([UPX-.30,-.05,1.80]);pop(c,t,36.60,(0,0,1),3.0,1.,55);chunk(KCH[0],(t-36.62)*1.);chunk(KCH[1],(t-36.62)*1.);chunk(FLC,t-36.62)
        for h,z_ in((36.63,1.8),(36.74,3.4),(36.86,5.4),(37.0,7.6)):shockwave((UPX,0,z_),t,h,2.6,.34,.30,WH,1.,50,int(h*50)%97)
        shockwave((UPX-.6,0,.05),t,36.62,4.2,.5,.6,WH,1.,56,9);puffd((UPX-.7,0,0),t,36.62,34,.30,1.3,3.0,.7,(0,0,0),56);spikes((UPX-.7,0,0),t,36.62,2.0,18,.45,.8,L_('#c99a5c'),12);vents(GB,t,36.62,'R',2.);vents(GB,t,36.8,'R',1.6);lines(t,(0,0,1),c,44,a=.95*(1-sm(t,37.,37.7)),col=WH,seed=22)
        if a>.05:
            g=GK['hip'];darts(A([[UPX+dx,dy,1.+.45*z] for dx,dy in((-.35,-.2),(.0,-.3),(.32,-.1),(.15,.2))]),A([0,0,1.]),.42*z,.022,WH,.9,0,.7);stream(GK['core'],(0,-.3,-1),t,30,(2,7),.4,.5,8,.014,(EM,EH,WH),1.,3.)
    S['fx']=fx_;S['light']=dict(sh=4.,pts=[(A([UPX-.4,-.4,1.8]),'#FACC15',2.6,.9*pulse(t,36.65,5))]);S['beams']=1-sm(t,36.68,36.95)
GLR=[Glass(130,111,lambda q,n:np.stack([UPX+q.normal(0,1.1,n),.9+q.normal(0,1.1,n),13.7+q.uniform(-.2,.2,n)],1),lambda q,n:q.normal(0,1,(n,3))*A([2.6,2.6,1.4])+A([0,0,1.5]),(.10,.75)),Glass(90,112,lambda q,n:np.stack([UPX+q.normal(0,1.8,n),.9+q.normal(0,1.8,n),13.6+q.uniform(-.2,.2,n)],1),lambda q,n:q.normal(0,1,(n,3))*A([1.5,1.5,.6])+A([0,0,-.6]),(.06,.36))]
def s20(t,S):   # out through the dome
    a=t-37.9;z=11.4+22.*a if t<38. else 13.6+30*(t-38.);y=.55+(.6*(t-38.) if t>38 else 0);S['K']=K_(V_(KUP,hr=.1),t,UPX+.6*a,y,z,RZ(LY_+a*2.2)@RX(-1.1-a*5.2),(0,0,1.2));S['kair']=1;S['B']=None
    u=a/1.1;S['cam']=((3.05+.12*u,-2.3+.2*u,7.7-.2*u),(UPX+.10,.70,14.1+.6*u),60-6*u);S['roll']=-9+12*u
    def fx_(GB,GK,S):
        for g in GLR:g.draw(t-38.0,.9)
        c=A([UPX,.75,13.8])
        if t>=38.0:pop(c-A([0,0,.2]),t,38.0,(0,0,1),4.6,1.,61);shockwave(c,t,38.0,5.,.4,.5,WH,1.,60,17);lines(t,(0,0,1),c,34,a=.9*pulse(t,38.,3),col=WH,seed=23)
        elif t<38.0:g=GK['hip'];darts(A([g+A([dx,dy,-4.2]) for dx,dy in((-.45,-.2),(.0,-.4),(.42,.1),(.1,.4))]),A([0,0,1.]),3.4,.035,WH,.95,0,.7)
        if t>38.55:s_=GK['hip'];star(s_,1.6*sm(t,38.62,38.72)*(1-sm(t,38.80,38.95)),WH,4,.2,.10,1,0,.3,3,.1)
        chunk(KDB,t-38.0)
    S['fx']=fx_;S['light']=dict(sh=5.);S['beams']=0;S['amb']=.6
KDB=Chunks(26,113,lambda q,n:A([UPX,.8,13.7])+q.normal(0,.3,(n,3)),lambda q,n,p:q.normal(0,1.6,(n,3))+A([0,0,5.]),(.05,.24),'shellc',9.8,None,.8,(1.,.8,.35))
GLL=Glass(70,114,lambda q,n:np.stack([q.uniform(1.6,8.2,n),q.uniform(-1.2,3.4,n),q.uniform(2.,15.,n)],1),lambda q,n:q.normal(0,.5,(n,3))+A([0,0,-2.6]),(.07,.34))
def s21(t,S):   # lands, grins, and swings straight back into frame one
    S['K']=None;zz=1.5*max(0.,1-((t-38.72)/.38)**2) if t<39.10 else 0;bx=float(kf(t,[(39.0,4.0),(39.30,4.02),(39.42,4.10,'s'),(39.66,4.95,'l'),(40.0,5.42,'o')]))
    CR_=V_(LUNGE,hip=(0,.02,-.38),bend=.44,twist=-.10,hy=.10,hp=-.34,HL=(.20,-.30,-.20),HR=(-.30,-.10,-.26),fR=(.05,-.7,.5));WN=V_(LUNGE,twist=-.56,hyaw=-.2,hip=(-.02,.06,-.24),HR=(-.38,.04,-.10),fR=(.05,-.75,.5),HL=(.10,-.42,-.03),hy=.50,FR=(-.16,-.10,.22))
    q=pk(t,[(39.0,V_(UPCUT,HR=(-.24,-.30,.10),bend=.10,FL=(.20,-.18,.24),FR=(-.18,.22,.18),fpL=.3,fpR=.6,twist=.10,hy=-.10,hp=-.2)),(39.10,LAND,'i'),(39.24,LAND),(39.36,V_(CR_,hp=-.30),'s'),(39.50,run(1.0,.85),'s'),(39.64,WN,'s'),(39.80,LUNGE,'i'),(40.0,V_(LUNGE,bend=.23))]);S['B']=B_(q,t,bx,0,zz,None,(-.10-.35*sm(t,39.4,39.6),.06,.05-.5*(t<39.1)));S['ground']=t>39.09 and not 39.38<t<39.66;u=sm(t,39.0,39.72);v=sm(t,39.62,39.95);S['cam']=(lp((bx+1.35,-2.75,.34),(bx+.96,-3.72,.62),sm(t,39.32,39.80)),lp((bx+.02,0,.92),(bx+.60,0,1.20),sm(t,39.32,39.80)),48);S['roll']=5-9*sm(t,39.2,39.8)
    def fx_(GB,GK,S):
        GLL.draw(t-38.5);GLR[1].draw(t-38.0);puffd((4.0,0,0),t,39.10,18,.18,.9,1.6,.3,(0,0,0),63);pop(A([4.30,-.35,.03]),t,39.10,(.6,-.3,.12),.55,0,64)
        if t>39.4:lines(t,(1,0,0),GB['hc'],34,a=.9*sm(t,39.4,39.55),col=WH,seed=24);puffd((4.1,0,0),t,39.42,10,.14,.6,.9,.2,(-1.,0,0),65)
        for h in(39.30,39.62,39.76):vents(GB,t,h,'R',1.3)
        if t>39.68:k=GB['R']['knuck'];ribbon([k-A([.95,0,.05]),k-A([.45,0,.02]),k],[.004,.07,.045],WH,.8,0)
    S['fx']=fx_;S['light']=dict(sh=3.4);S['beams']=1.3
SHOTS=[(0,s1),(1.9,s2),(3.9,s3),(5.4,s4),(7.6,s5),(9.6,s6),(11.6,s7),(13.0,s8),(15.4,s9),(17.8,s10),(20.2,s11),(22.6,s12),(25.0,s13),(27.4,s14),(29.8,s15),(32.2,s16),(34.6,s17a),(35.0,s17b),(35.6,s17c),(36.2,s18),(36.6,s19),(37.9,s20),(39.0,s21)]
HITS.sort()
