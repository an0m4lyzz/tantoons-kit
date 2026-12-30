# ================================================================ helpers
AR=lambda *v:A(v,float)
def cam_(look,d,az=0.,el=0.,fov=40):look=A(look,float);return (look+d*A([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)]),look,fov)
def kc(t,K,*r):   # camera keys: (time, (look, dist, az, el, fov), ease)
    v=kf(t,[(a[0],np.r_[A(a[1][0],float),a[1][1:]],*a[2:]) for a in K]);return cam_(v[:3],*v[3:7])
SNR,SNP,HOP,FS,RLX,CLW=(.30,1.75,3.4,3.6,1.),(.35,4.2,4.2,4.2,.45),(.35,.25,.25,.45,0.),(4.2,4.3,4.3,4.2,-1.),(1.1,1.4,1.6,1.8,.35),(1.5,1.2,1.3,1.6,.1)
def Cf(p,t,x,y=0.,z=0.,R=None,**k):return fig(p,t,(x,y,z),RY_-.42 if R is None else R,**{**dict(wind=(-.06,.03,.03)),**k})
def Zf(p,t,x,y=0.,z=0.,R=None,**k):return fig(p,t,(x,y,z),LY_+.46 if R is None else R,**{**dict(wind=(.07,.05,.02)),**k})
mv=lambda R,T,v:R@A(v,float)+A(T,float)
def footw(who,p,pos,R,L):   # where a sole would stand for this pose at this place
    G=rig.body(CFG[who],dict(p));return (RZ(R)@G[L]['sole']+A(pos,float))
def footsteps(p,who,t,plan,h=.13):   # real footfalls. plan: foot -> [(first place), (lift, land, place), ...]. A planted boot does not move by a hair; only one leg swings at a time
    Rm,T=p['xf']
    for L,Q in plan.items():
        w=A(Q[0],float);tp=None
        for a,b,c in Q[1:]:
            c=A(c,float)
            if t>=b:w=c
            elif t>a:
                u=(t-a)/(b-a);e=u*u*(3-2*u);l=np.linalg.norm(c-w);w=w+(c-w)*e+A([0,0,min(h,.05+.35*l)*math.sin(pi*u)]);tp=.75*(1-u)**1.5*min(1,u*5)-.22*u*(1-u)*4*(u>.5);break
            else:break
        if tp is not None:p['fp'+L]=tp
        elif w[2]<.03:p['fp'+L]=0.
        for _ in range(2):G=rig.body(CFG[who],dict(p));p['F'+L]=A(p['F'+L],float)+G['RT'].T@(Rm.T@(w-T)-G[L]['sole'])
    return p
def flashstar(c,t,t0,s,col=EM,life=.05,seed=0):   # two bright frames, local, never the whole screen
    if 0<=t-t0<life:star(c,s*1.2,L_('#d9581a'),10,seed,.32,1,0,.05,seed,.5);star(c,s,col,10,seed,.32,1,0,.06,seed,.5);star(c,s*.62,WH,9,seed+.3,.38,1,0,.07,seed+1,.4)
def embers_(c,t,t0,n,d,s=1.,seed=0,life=.5):sparks(c,t,t0,n,d,.8,(1.5*s,6.*s),life,seed,5.,.0095*s,(EM,EH,WH))
def impact(c,t,t0,s,d,seed=0,wet=False):   # the bite of a hit: ink star, white burst, short dart lines
    a=t-t0
    if a<-1e-6 or a>.32:return
    n=nz(C.cam['pos']-A(c,float));c=A(c,float)+n*.12
    if a<.085:star(c,s*1.3*(1-a/.13),INKC,10,.3,.30,1,0,.02,seed);star(c,s*(1-a/.13),CYL if wet else GO,10,.1,.28,1,0,.03,seed+1);star(c,s*.68*(1-a/.13),WH,9,.2,.30,1,0,.04,seed+2)
    if a<.24:
        q=np.random.RandomState(seed+3);m=14;b=q.uniform(0,2*pi,m);R=C.cam['R'];D=R[:,0]*np.cos(b)[:,None]+R[:,1]*np.sin(b)[:,None];e=1-(1-a/.24)**2.2;X=c+D*(.25+.75*e*q.uniform(.6,1.1,m))[:,None]*s;l_=.40*s*(1-a/.24)*q.uniform(.6,1.2,m);ok=clear_(X,.2)&clear_(X+D*l_[:,None],.2);darts(X[ok],D[ok],l_[ok],.018*s,np.where((np.arange(m)%3==0)[:,None],INKC,WH)[ok],1.,0,.3)
# ---- wood that flies: every burst has a full path and a resting place
def woodburst(n,seed,c,d,v,size=(.05,.34),ext=(.3,.3,.1),m='wood1',floor=0.,g=9.8):return Chunks(n,seed,lambda q,n:A(c)+q.normal(0,1,(n,3))*A(ext),lambda q,n,p:q.normal(0,1,(n,3))*v*.45+A(d)*v*q.uniform(.4,1.2,n)[:,None],size,m,g,floor,.8,(.32,1.8,.20))
B0=[woodburst(34,1,(-.1,.1,.1),(-.8,-.1,.9),3.2),woodburst(26,2,(-.3,.5,.1),(-.7,.3,1.),3.4,m='wood2')];B1=[woodburst(30,3,(-.7,.0,.1),(-.8,-.2,.9),3.0),woodburst(20,4,(-.6,.4,.1),(-.7,.3,1.),3.2,m='wood2')]
BH=[[woodburst(60,20+k,(x,y,.05),(-.15,-.1,1.),6.4,(.06,.50),(.35,.40,.1)),woodburst(44,40+k,(x,y,.05),(-.1,-.2,1.),5.4,(.05,.40),(.35,.40,.1),'wood2')] for k,(x,y,_,_) in enumerate(HOLES)]
BT_=(5.85,6.25,6.65)
def grooves(t):   # his boots score the planks
    if WET[0]<=t<WET[1]:return
    u=eo(t,0,.62,2.);u2=eo(t,1.05,1.5,2.)
    for y,x0,x1 in((-.18,.16,-.52),(.22,-.28,-.98)):
        x1=x0+(x1-x0)*(.45*u+.55*u2) if t<2 else x1;n=max(3,int((x0-x1)*12));X=np.linspace(x0,x1,n);w=.036*np.minimum(1,np.minimum((x0-X)*5+.15,(X-x1)*5+.3));Y=y+.010*np.sin(X*9)
        for k,c_,z in((1.,'#8d6442',.008),(.50,'#f6e2bd',.010)):V=np.concatenate([np.c_[X,Y-w*k,np.full(n,z)],np.c_[X,Y+w*k,np.full(n,z)]]);C.F.put(V,np.r_[lin(c_),1.],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
# ================================================================ poses
CBR=V_(BLOCK,hip=(0,.16,-.30),bend=.10,hpit=-.10,twist=-.10,hyaw=-.10,hy=.10,hp=-.02,FL=(.18,-.36,0),FR=(-.20,.40,0),fyL=.10,fyR=-.70,fpL=-.10,fpR=.05,HL=(.02,-.36,.02),HR=(-.05,-.30,-.02),fL=(-.55,-.15,.85),fR=(.55,-.15,.85),nL=(0,.9,.2),nR=(0,.9,.2),eL=(1.,-.1,-.5),eR=(-1.,-.1,-.5),knL=(.3,-1,.1),knR=(-.6,-.9,0))
CBL=V_(CBR,hip=(0,.24,-.36),bend=-.06,hp=-.14,hy=.0,FL=(.18,-.44,.05),fpL=-.30)
CRD=V_(GD,hip=(0,.0,-.28),bend=.34,twist=-.22,hp=-.16,hy=.20)
ZG=P(hip=(0,.02,-.05),hyaw=.10,hroll=.05,bend=-.02,twist=.10,side=-.03,hp=.02,hy=-.06,FL=(.17,-.22,0),FR=(-.17,.22,0),fyL=.15,fyR=-.55,fpR=.10,knL=(.2,-1,0),knR=(-.4,-1,0),HL=(.30,.02,-.34),HR=(-.22,-.24,-.20),fL=(.1,-.3,-.8),nL=(-.9,.2,0),kL=RLX,kR=RLX,eL=(.8,.8,-.3),eR=(-.8,.7,-.4),nR=(.8,.1,.2),fR=(0,-.6,.6))
ZSN=V_(ZG,hip=(.02,-.08,-.14),hyaw=.34,twist=.46,bend=.10,hy=-.56,side=.02,FL=(.20,.26,0),FR=(-.16,-.36,0),fyL=.75,fyR=.05,fpL=.25,fpR=0.,knL=(.6,-.9,0),knR=(-.15,-1,0),HR=(-.02,-.47,.02),fR=(-.10,-.62,.78),nR=(.95,-.05,.25),kR=SNP,HL=(.28,.18,-.28),fL=(.2,-.1,-.9),kL=FS,eR=(-.9,.3,-.5))
ZSW=V_(ZG,hip=(-.02,.06,-.14),hyaw=-.24,twist=-.40,bend=.04,hy=.50,FL=(.20,.26,0),FR=(-.16,-.30,.0),fyL=.75,fyR=.05,HR=(-.24,-.22,.12),fR=(-.1,-.35,.95),nR=(.85,.2,.3),kR=SNR,HL=(.20,-.30,-.14),fL=(-.1,-.7,.5),kL=FS,eR=(-.9,.6,-.3))
ZHD=V_(ZG,twist=.0,hyaw=.0,hy=.04,hroll=.08,HL=(.33,-.27,-.16),HR=(-.27,-.26,-.04),fL=(-.10,-.20,1.),fR=(.12,-.15,1.),nL=(-.75,.5,.2),nR=(.80,.5,.2),kL=SNR,kR=SNR,eL=(.9,.2,-.7),eR=(-.9,.2,-.7))
# ================================================================ 1. mid-blast
def s1(t,S):
    S['cam']=((0.,-5.30,.40),(.03,0,1.20),42);S['ground']='CZ'
    x=float(kf(t,[(0,-.36),(.55,-.52,'o'),(1.05,-.50),(1.45,-.66,'o'),(1.8,-.64)]))
    S['C']=Cf(breathe(pk(t,[(0,CBL),(.42,CBR,'o'),(.98,V_(CBR,bend=.18,hip=(0,.08,-.28))),(1.05,CBR),(1.16,CBL,'o'),(1.7,V_(CBR,HL=(.10,-.36,-.06),HR=(-.14,-.30,-.08),bend=.22,hip=(0,.10,-.32)))]),t),t,x,.0,wind=(-.42*math.exp(-t*2.6)-.40*pulse(t,1.05,3.2)-.05,.05,.05))
    S['Z']=Zf(breathe(pk(t,[(0,ZSN),(.50,V_(ZSN,HR=(-.06,-.42,.02),bend=.05),'o'),(.86,ZSW,'s'),(1.05,ZSN,'i'),(1.8,V_(ZSN,HR=(-.05,-.44,.02),bend=.06))]),t,.7),t,.64+.05*eo(t,0,.3)-.08*sm(t,.86,1.05),.05,wind=(.20+.25*pulse(t,1.05,3),.06,.06))
    def fx(GC,GZ,S):
        grooves(t);h=GZ['R']['spark'];blast(h+A([-.10-.55*eo(t,0,.45),-.05,0]),t,-.085,(-.80,-.58,.10),1.18,.50,(-.9,0,0),1,1.15);blast(h+A([-.10,-.05,0]),t,1.05,(-.80,-.58,.10),1.05,.42,(-2.0,0,0),5,1.1)
        embers_(h,t,-.05,40,(-1,-.1,.2),1.,3);embers_(h,t,1.05,40,(-1,-.1,.2),1.,4)
        for c in B0:chunk(c,t+.10)
        for c in B1:chunk(c,t-1.06)
        puffd((x-.10,.1,.04),t,-.05,12,.15,.9,1.5,.35,(-1.2,0,0),2,'wd');puffd((x-.05,.1,.04),t,1.06,12,.14,.8,1.4,.32,(-1.2,0,0),7,'wd')
        if t<.30 or 1.05<=t<1.3:lines(t,(-1,0,0),(0,0,1),40,a=.8*(1-(t if t<.5 else t-1.05)/.32),seed=2,deep=.15)
    S['fx']=fx
# ================================================================ 2. the clue
def s2(t,S):
    S['cam']=kc(t,[(1.8,((.60,0,1.42),3.3,-.42,-.02,36)),(3.25,((.58,0,1.43),3.05,-.40,-.02,36)),(3.35,((.55,0,1.42),2.95,-.40,-.02,36),'o'),(3.6,((.55,0,1.42),2.95,-.40,-.02,36))]);S['ground']='Z';S['light']=dict(sh=2.5)
    Y=V_(ZHD,HL=(.32,-.29,-.19),fL=(-.05,-.35,.9),kL=(1.2,1.6,2.2,2.6,.6),hy=.34,hp=.16,hr=-.05,twist=.06)
    K=[(1.8,V_(ZHD,HL=(.22,-.22,-.12),HR=(-.24,-.20,-.10),kL=RLX,kR=RLX)),(2.05,ZHD,'o'),(2.22,V_(ZHD,HL=(.32,-.27,-.18))),(2.40,Y,'o'),(2.60,V_(Y,HL=(.38,-.24,-.12),fL=(.3,-.3,.9),kL=HOP),'i'),(2.72,V_(Y,HL=(.36,-.20,-.22),fL=(.4,-.4,-.7),kL=HOP,hy=.10,hp=.02),'i'),(2.95,V_(ZSW,hy=.20,HL=(.24,-.26,-.18))),(3.22,V_(ZSW,HR=(-.26,-.14,.14),hy=.40)),(3.35,ZSN,'i'),(3.6,V_(ZSN,bend=.14))]
    S['Z']=Zf(breathe(pk(t,K),t,.6),t,.66,0,wind=(.10,.06,.03))
    def fx(GC,GZ,S):
        L=GZ['L'];tp=L['spark']
        if t<2.12:   # the tiny spark on her left thumb
            k=.050+.014*math.sin(t*70);k*=min(1,max(0,(t-1.92)/.06));star(tp,k*1.5,EM,6,t*9,.3,1,0,.03,int(t*30),.4);star(tp,k*.9,WH,6,t*9,.35,1,0,.04,int(t*30),.3);embers_(tp,t,1.94,8,(0,-.2,1),.25,2,.18)
        # sea spray over the rail: one bright arc lands on the left gauntlet
        a=(t-1.80)/.30
        if 0<a<1.35:
            p0=A([1.75,1.6,1.25]);p1=tp+A([.02,0,.02]);n=46;q=np.random.RandomState(5);u=a-q.uniform(0,.34,n);m=(u>0)&(u<1);u=u[m];X=p0+(p1-p0)*u[:,None]+q.normal(0,.055,(n,3))[m]*(1-.55*u)[:,None];X[:,2]+=1.05*4*u*(1-u)*.42;W=(p1-p0)[None]+A([0,0,1.])*(1.05*4*.42*(1-2*u))[:,None];W/=np.linalg.norm(W,axis=1)[:,None];r=q.uniform(.008,.024,n)[m];ok=clear_(X,.15);darts((X-W*(r*2.6)[:,None])[ok],W[ok],(r*5.2)[ok],(r*1.25)[ok],SPR[0]*.8,1.,0,.62);darts((X-W*(r*2.3)[:,None])[ok],W[ok],(r*4.6)[ok],(r*.95)[ok],WH,1.,0,.62)
        if 2.08<=t<2.20:star(tp,.13*(1-(t-2.08)/.13),SPR[0],7,.4,.4,1,0,.05,1,.5);star(tp,.085*(1-(t-2.08)/.13),WH,7,.4,.45,1,0,.06,1,.5)
        drops(tp,t,2.09,18,(0,-.3,1),.9,(.5,1.6),(.006,.016),.45,5.,3,(.03,.03,.02),.12)
        for k in range(5):   # grey wisp from the dead spark
            b=t-2.12-k*.055
            if 0<b<.62:lobes((tp+A([.03*math.sin(b*9+k),0,.05+.34*b]))[None],.026*(1-b/.62)**.6*(.6+.6*min(1,b*6)),None,'gr',.95,k)
        if t>=2.10:   # water beads on the brass
            fall=sm(t,2.60,2.74);q=np.random.RandomState(9);d=nz(L['h']-L['el']);u_=nz(np.cross(d,view(L['h'])))
            for j in range(9):
                p=L['h']-d*(.03+.022*j)+u_*q.uniform(-.045,.045)+view(L['h'])*.075;k=.010+.006*q.random()
                if fall<1:star(p,k*(1-fall),SPR[0]*.7,12,0,1.,1,0,.004,1,0);star(p,k*.8*(1-fall),WH,12,0,1.,1,0,.006,1,0)
        drops(L['palm'],t,2.68,22,(.3,-.4,-.6),.6,(1.5,3.5),(.006,.018),.4,9.,8,(.05,.05,.05),.12)
        h=GZ['R']['spark'];blast(h+A([-.08,-.03,0]),t,3.35,(-.80,-.58,.10),.85,.36,(-2.6,-.4,0),7,1.);embers_(h,t,3.35,36,(-1,-.2,.2),.8,6)
        if t>=3.35:lines(t,(-1,0,0),(0,0,1),40,a=.8*(1-(t-3.35)/.3),seed=4,deep=.1)
    S['fx']=fx
# ================================================================ 3. duck under it, chain out
CDK=V_(DUCK,hip=(0,.06,-.50),bend=.72,twist=-.05,hyaw=0.,hp=-.40,hy=.0,HL=(.20,-.38,.06),HR=(-.20,-.26,-.10))
CWW=V_(GD,hip=(.0,.08,-.44),bend=.46,twist=.56,hyaw=.26,hy=-.55,hp=-.30,HL=(.48,.16,-.02),fL=(.5,.5,.3),nL=(0,-.2,-1.),kL='open',HR=(-.12,-.34,-.06),eL=(.9,.6,.2),FL=(.22,.34,0),FR=(-.18,-.34,0),fyL=.8,fyR=.0,fpL=.25,fpR=0.,knL=(.7,-.8,0),knR=(-.2,-1,0))
CWH=V_(CWW,hip=(.0,-.10,-.32),bend=.34,twist=-.36,hyaw=-.16,hy=.45,hp=-.20,HL=(.04,-.46,.02),fL=(-.05,-1.,.05),nL=(0,.1,-1.),HR=(-.34,.08,-.24),fR=None,eL=(1.,.2,-.3),eR=(-.8,.9,-.2),fpL=.75)
ZH1=P(hip=(0,.20,-.16),hyaw=.0,hpit=-.05,bend=.78,twist=-.20,side=.05,hp=-.30,hy=.10,FL=(.18,-.30,0),FR=(-.17,.10,.0),fyL=.10,fyR=-.35,fpL=-.12,knL=(.25,-1,0),knR=(-.35,-1,0),HL=(.26,-.44,-.06),HR=(-.30,-.40,-.02),fL=(.1,-.8,-.2),fR=(-.1,-.8,-.1),kL=CLW,kR=CLW,eL=(1.,.1,.1),eR=(-1.,.1,.1))
def whipath(cuff,tip,t,t0,t1,back):   # chain thrown over the top: the free end trails the hand, then snaps straight
    u=ei(t,t0,t1,2.);a0,a1=2.75,0.;ang=a0+(a1-a0)*u;lag=ang+1.05*(1-u)*(.35+.65*math.sin(min(1.,u*1.6)*pi));L1=np.linalg.norm(tip-cuff);r=(.62+(L1-.62)*sm(t,t0+.02,t1));f=nz((tip-cuff)*A([1,1,0]));up=A([0,0,1.]);D=lambda a:f*math.cos(a)+up*math.sin(a);e=cuff+D(ang)*r*(1-.0*u);m=cuff+D((ang*.55+lag*.45))*r*.52;e=e*(1-u**6)+tip*u**6;m=m*(1-u**6)+(cuff+tip)/2*u**6;return [cuff,m,e]
def s3(t,S):
    S['cam']=kc(t,[(3.6,((-.10,0,1.02),4.6,.30,-.10,45)),(4.3,((-.06,0,1.02),4.5,.28,-.10,45)),(4.40,((.12,0,1.02),4.4,.26,-.10,45),'o'),(5.0,((.26,0,1.04),4.4,.26,-.10,45))]);S['roll']=-9.;S['ground']='CZ'
    x=float(kf(t,[(3.6,-.74),(3.95,-.66),(4.24,-.72),(4.40,-.38,'i'),(5.0,-.38)]));zx=float(kf(t,[(3.6,.62),(4.40,.64),(4.62,.76,'o'),(5.0,.80)]))
    S['C']=Cf(pk(t,[(3.6,CRD),(3.78,V_(CRD,hip=(0,.02,-.34),bend=.42)),(3.95,CDK,'i'),(4.08,CDK),(4.24,CWW,'o'),(4.40,CWH,'i'),(5.0,V_(CWH,HL=(.06,-.43,.04)))]),t,x,.0,R=RY_-.30,wind=(-.10-.35*pulse(t,3.98,5),.05,.05))
    if t>3.95:
        fw=lambda q,x_,L:footw('C',q,(x_,.0,0),RY_-.30,L);footsteps(S['C'],'C',t,dict(L=[fw(CDK,-.66,'L'),(3.98,4.14,fw(CWW,-.72,'L')),(4.37,4.50,fw(CWH,-.38,'L'))],R=[fw(CDK,-.66,'R'),(4.10,4.25,fw(CWW,-.72,'R')),(4.29,4.395,fw(CWH,-.38,'R'))]))
    S['Z']=Zf(pk(t,[(3.6,V_(ZSN,bend=.14)),(4.36,V_(ZSN,HR=(-.06,-.42,.02),bend=.04)),(4.40,V_(ZSN,bend=.24)),(4.50,ZH1,'o'),(5.0,V_(ZH1,bend=.62,hp=-.40))]),t,zx,.05,wind=(.10+.35*pulse(t,4.42,4),.05,.04))
    zb=wb('Z',S['Z']);tip=zb['pt'][3]+zb['CM']@A([.05,-.13,.02])
    def fx(GC,GZ,S):
        grooves(t);cu=GC['L']['cuff'];h=GZ['cp'](.03,-.10,.02)
        c0=A([.35-(t-3.72)*4.2,-.12,1.50]);
        if t>=3.72:blast(A([.62,-.12,1.62]),t,3.62,(-.60,-.80,.05),.86,.66,(-3.3,0,.80),7,1.25,0.)
        if t<4.24:chain([cu,cu+A([-.10,-.05,-.30-.1*sm(t,3.8,4.)]),cu+A([-.30,-.10,-max(.05,cu[2]-.10)]),A([x-.62,-.14,.03]),A([x-.95,-.10,.03])] if t<4.02 else [cu,cu*(1-.5)+A([x-.55,-.1,.35])*.5,A([x-.85,-.1,.30+.5*sm(t,4.02,4.24)])])
        elif t<4.40:chain(whipath(cu,h,t,4.22,4.40,None))
        else:chain(taut(cu,h,.05*sm(t,4.55,5.)))
        if 4.24<=t<4.44:
            u=(t-4.24)/.16;q=np.linspace(max(0,u-.45),min(1,u),14);X=A([whipath(cu,h,4.24+.16*k,4.22,4.40,None)[2] for k in q])
            if len(X)>3:fx_ribbon(X,.05*np.linspace(0,1,14)**1.5,WH,.9)
        impact(h,t,4.40,.62,(1,0,.2),11);ring(h+A([-.04,0,0]),t,4.40,.75,(1,-.45,.1),.20,.05);sparks(h,t,4.40,34,(.6,-.5,.6),.9,(2,7),.4,5,7.,.011,(GO,WH,EH))
        if 3.9<t<4.3:puffd((x-.1,.05,.03),t,3.92,8,.10,.5,.8,.2,(-.4,0,0),3,'wd')
        puffd((x+.25,.0,.03),t,4.36,9,.11,.6,1.,.25,(.4,0,0),4,'wd')
        if 4.40<=t<4.72:lines(t,(1,0,0),h,44,a=.9*(1-(t-4.4)/.34),seed=9,deep=.35)
        if t>=4.0:steamy(GC['R']['sh']+A([0,0,.05]),t,4.02)
    S['fx']=fx
def fx_ribbon(X,w,col,a=1.):fx.ribbon(X,w,col,a,0)
def steamy(c,t,t0,n=5,s=1.,life=.8,m='gr'):   # thin smoke from burnt cloth or dead brass
    for k in range(n):
        b=t-t0-k*.09
        if 0<b<life:lobes((c+A([.04*math.sin(b*7+k*2)-.10*b,0,.04+.42*b]))[None],.034*s*(1-b/life)**.6*(.5+.7*min(1,b*5)),None,m,.92,k)
SHOTS=[(0,s1),(1.8,s2),(3.6,s3)]
FK['C']+=[(0,'strain'),(.45,'angry'),(1.05,'strain'),(1.5,'angry'),(3.6,'focus'),(3.95,'strain'),(4.12,'angry'),(4.40,'grin')]
FK['Z']+=[(0,'smirk'),(1.05,'laugh'),(1.55,'smirk'),(1.8,'smirk'),(2.16,'angry',(-.25,.9)),(2.62,'focus'),(3.2,'smirk'),(3.35,'laugh'),(3.6,'smirk'),(4.40,'shock'),(4.75,'strain')]
# ================================================================ 4. she takes the sky
ZJT=P(hip=(0,0,0),hyaw=.05,bend=.10,twist=.05,hp=.10,hy=-.05,FL=(.16,-.10,.16),FR=(-.16,.16,.34),fyL=.1,fyR=-.1,fpL=.85,fpR=1.0,knL=(.2,-1,.2),knR=(-.2,-1,-.2),HL=(.40,.10,-.40),HR=(-.40,.02,-.40),fL=(.10,-.05,-1.),fR=(-.10,-.05,-1.),nL=(-1.,0,0),nR=(1.,0,0),kL=FS,kR=FS,eL=(.8,.9,.1),eR=(-.8,.9,.1),cen=1.05)
ZCR=V_(ZG,hip=(0,.02,-.42),bend=.42,hp=-.20,HL=(.36,-.02,-.30),HR=(-.36,-.06,-.30),fL=(.1,.1,-1.),fR=(-.1,.1,-1.),kL=FS,kR=FS)
ZBR=V_(ZJT,twist=.42,hyaw=.20,side=-.12,bend=.32,HR=(-.06,-.40,-.24),fR=(-.05,-.72,-.62),nR=(.95,-.1,0),kR=SNP,HL=(.42,.16,-.18),hy=-.40,hp=.26,eR=(-.9,.2,.2),FL=(.17,.26,.12),FR=(-.16,-.06,.40),fpL=1.2,fpR=.9)
ZBW=V_(ZBR,twist=-.30,hyaw=-.12,HR=(-.28,-.10,.22),fR=(-.1,-.5,.8),kR=SNR,HL=(.10,-.42,-.22),fL=(.05,-.72,-.62),nL=(-.95,-.1,0),kL=SNP,hy=.30,side=.10)
def Zpath4(t):return kf(t,[(5.0,(.62,.05,0.)),(5.10,(.62,.05,.0)),(5.42,(.10,-.55,2.05),'o'),(5.75,(-.62,-1.0,2.10),'o'),(6.65,(-1.36,-1.05,2.12)),(7.0,(-1.34,-1.05,2.12))])
def Cpath4(t):return kf(t,[(5.0,(-.38,.0,0)),(5.12,(-.48,.03,0)),(5.62,(-1.26,.44,0)),(5.80,(-1.30,.46,0)),(5.95,(-1.62,.40,.36),'o'),(6.06,(-2.10,.12,.0),'a'),(6.14,(-2.12,.12,0)),(6.32,(-2.30,.10,.30),'o'),(6.46,(-2.35,.10,.0),'a'),(6.62,(-2.35,.10,.0)),(6.66,(-2.35,.10,.05)),(7.0,(-2.05,.0,1.75),'o')])
CJ=P(hip=(0,0,-.06),hyaw=-.1,bend=.36,twist=-.2,hp=-.40,hy=.15,FL=(.18,-.26,.30),FR=(-.17,.04,.40),fpL=.3,fpR=.7,fyL=.1,fyR=-.2,knL=(.3,-1,.4),knR=(-.3,-1,.3),HL=(.44,-.16,-.10),HR=(-.42,-.12,-.06),fL=(.4,-.7,.2),fR=(-.4,-.7,.2),kL='open',kR='open',eL=(1.,.4,-.4),eR=(-1.,.4,-.4))
CRN=lambda ph:run(ph,.40,hy=.0,hp=-.55)
CTB=V_(CJ,hip=(0,.05,-.02),bend=.22,side=.16,twist=.22,hp=-.30,FL=(.24,-.34,.34),FR=(-.26,.10,.18),HL=(.50,-.14,.16),HR=(-.52,-.02,.06),fL=(.5,-.3,.7),fR=(-.6,-.2,.6),cen=1.0)
C4S=V_(CRD,hip=(0,0,-.42),bend=.6,hp=-.5)
def s4(t,S):
    zp=Zpath4(t);cp_4=Cpath4(t);S['nh']=sum(t>=b for b in BT_)
    S['cam']=kc(t,[(5.0,((.20,0,1.05),4.6,.10,-.10,48)),(5.12,((.10,0,1.15),4.6,.06,-.12,48)),(5.46,((-.42,0,2.05),5.2,-.10,-.17,54),'o'),(5.75,((-.86,0,2.12),5.2,-.14,-.17,55)),(6.10,((-1.35,0,2.12),5.2,-.16,-.17,55)),(6.65,((-1.62,0,2.12),5.2,-.16,-.17,55)),(7.0,((-1.52,0,2.35),5.1,-.16,-.20,55))]);S['roll']=float(kf(t,[(5.,-4.),(5.5,4.,'o'),(7.,5.)]))
    sp=2*pi*sm(t,5.30,5.72);z_=pk(t,[(5.0,V_(ZH1,bend=.62,hp=-.40)),(5.10,ZCR,'s'),(5.24,ZJT,'i'),(5.55,V_(ZJT,FL=(.15,-.02,.30),FR=(-.15,.08,.42),HL=(.34,.0,-.34),HR=(-.34,.0,-.34))),(5.655,ZBW,'o'),(5.75,ZBR,'i'),(5.98,ZBR),(6.15,ZBW,'i'),(6.38,V_(ZBW,HR=(-.32,-.04,.26))),(6.55,ZBR,'i'),(7.0,V_(ZBR,HR=(-.12,-.36,-.16)))])
    R=RZ(LY_+.55+.10*sm(t,5.2,5.7))@RX(-.10*sm(t,5.1,5.3)+.34*sm(t,5.55,5.75))@RZ(sp)
    S['Z']=Zf(z_,t,*zp,R=R,wind=(.10,.05,.05-.42*pulse(t,5.12,2.2)))
    if t<5.12:S['ground']='CZ'
    if t<5.80:ph=(t-5.0)*15.;c_=mixp(mixp(V_(CWH,HL=(.06,-.43,.04)),CRN(ph),sm(t,5.0,5.16)),C4S,sm(t,5.50,5.74));R=RZ(kf(t,[(5.,RY_-.30),(5.30,-1.45),(5.66,-1.45),(5.80,-.9)]));S['ground']='CZ' if t<5.12 else 'C'
    elif t<6.66:
        w=0. if 5.80<t<6.03 or 6.14<t<6.44 else 1.;c_=pk(t,[(5.80,C4S),(5.92,CJ,'o'),(6.0,CJ),(6.08,V_(LAND,HL=(.44,-.18,-.24),hp=-.6),'i'),(6.16,V_(LAND,HL=(.44,-.18,-.24),hp=-.6)),(6.30,V_(CJ,twist=.3),'o'),(6.40,CJ),(6.48,V_(LAND,HL=(.44,-.18,-.24),hp=-.7),'i'),(6.64,V_(LAND,HL=(.44,-.18,-.24),hp=-.8,bend=.50))]);R=RZ(kf(t,[(5.80,-.9),(5.98,.55),(6.66,.75)]));S['ground']='C' if w else ''
    else:c_=pk(t,[(6.64,V_(LAND,HL=(.44,-.18,-.24),hp=-.8,bend=.50)),(6.74,CTB,'o'),(7.0,CTB)]);R=RZ(.75+.3*(t-6.65))@RX(-.55*sm(t,6.66,7.0))
    S['C']=Cf(c_,t,*cp_4,R=R,wind=(-.10,.05,-.05-.5*pulse(t,6.66,3)))
    if t<5.80:   # right, left, right: three real strides out of the blast
        s_=lambda L:footw('C',CWH,(-.38,.0,0),RY_-.30,L);e_=lambda L:footw('C',C4S,(-1.30,.46,0),-.9,L);footsteps(S['C'],'C',t,dict(R=[s_('R'),(5.01,5.21,(-.94,.02,0)),(5.42,5.62,e_('R'))],L=[s_('L'),(5.20,5.42,e_('L'))]),.17)
    def fx(GC,GZ,S):
        grooves(t);cu=GC['L']['cuff'];b=nz(cu-GC['hip'])
        if t<5.16:chain(taut(cu,GZ['cp'](.03,-.10,.02),.05+.8*(t-5.0)) if t<5.06 else [cu,cu+A([.2,-.05,-.35]),A([.0,-.1,.04]),A([.42,-.12,.03])])
        else:sw=.16*math.sin(t*11);chain([cu,cu+A([.06+sw*.4,.02,-.26]),cu+A([.12+sw,.05,-.54+.5*pulse(t,6.66,4)]),cu+A([.18+sw*1.6,.07,-.80+.9*pulse(t,6.66,3)])])
        if 5.12<=t<7.0:
            k=1. if t<5.55 else .55
            for L in'LR':
                if t>5.62 and ((L=='R' and (t<5.98 or t>6.38)) or (L=='L' and 5.98<=t<=6.38)):continue
                g=GZ[L];d=nz(g['h']-g['el'])
                for j_ in g['jets']:jet(j_,A([0,0,-1.])*.8+d*.3,t,.62*k*(1+.3*pulse(t,5.12,5)),.075*(.6+.4*k),hash(L)%5)
        if t<5.7:
            for k in range(7):   # white exhaust left standing under her
                a=t-5.13-k*.045
                if 0<a<.6:q=Zpath4(5.13+k*.045);lobes((q+A([.12*math.sin(k*2),.05,.35-.35*a]))[None],.13*(1-a/.6)**.7*min(1,a*9+.2),None,'st',.95,k)
            puffd((.62,.05,.03),t,5.12,16,.17,.9,2.4,.25,(0,0,0),6,'wd');lines(t,(0,0,1),(0,0,1),30,a=.7*pulse(t,5.14,3.2),seed=3,deep=.1)
        for k,b_ in enumerate(BT_):   # snap in the sky, then the deck goes
            h0=b_-.10;x,y,_,_=HOLES[k];c=A([x,y,.05]);L='R' if k!=1 else 'L'
            if h0<=t<b_+.02:
                s_=GZ[L]['spark'];u=(t-h0)/.10;p=s_+(c-s_)*min(1,u);flashstar(s_,t,h0,.34,EM,.05,k);X=s_+(c-s_)*np.linspace(max(0,u-.55),min(1,u),10)[:,None];fx_ribbon(X,.085*np.linspace(0,1,10),EM);fx_ribbon(X+view(X)*.02,.045*np.linspace(0,1,10),VC);star(p,.20,WH,6,t*9,.3,1,0,.05,k)
            if t>=b_:
                a=t-b_;blast(c+A([0,0,.45]),t,b_,(-.15,-.75,.62),1.05,.42,(0,0,.4),k+3,1.15);flashstar(c+A([0,0,.3]),t,b_,.75,EM,.045,k)
                for q in BH[k]:chunk(q,a+.02)
                puffd(c,t,b_,16,.19,1.1,1.6,.75,(0,0,.2),k+9,'wd');embers_(c+A([0,0,.2]),t,b_,34,(0,0,1),1.,k+4,.55)
    S['fx']=fx
# ================================================================ chained together: one rigid pair
LOOP=lambda n,a0,turns,rx=.395,ry=.232,z0=-.045,z1=.045:[(rx*np.sign(math.cos(a))*abs(math.cos(a))**.78,ry*np.sign(math.sin(a))*abs(math.sin(a))**.78,z0+(z1-z0)*k/(n-1)) for k,a in enumerate(np.linspace(a0,a0+turns*2*pi,n))]
def strd(cp,zp,k=1.):   # chained face to face: his knees go outside, hers stay between them, so no leg passes through another
    if k<=0:return cp,zp
    cp,zp=dict(cp),dict(zp)
    for p,x,kx in((cp,.27,1.),(zp,.075,.0)):
        for L,s_ in(('L',1),('R',-1)):F_=A(p['F'+L],float).copy();F_[0]=F_[0]*(1-k)+s_*x*k;p['F'+L]=F_;kn=nz(A(p['kn'+L],float));p['kn'+L]=kn*(1-k)+nz(A([s_*kx,-1.,.1]))*k
    return cp,zp
def pair(t,S,M,T,cp,zp,gap=.195,wind=(0,.05,.05),grav=(0,0,-1.),flo=0.,dz=.0,yz=.0,op=0.):   # op opens both chests towards the camera. M: x runs from Cole to Zara, z is up along both bodies. T: point between the waists
    T=A(T,float);S['C']=fig(cp,t,T+M@A([-gap,-yz*.6,dz]),M@RZ(pi/2-op),wind,(0,0,1.02),grav,flo);S['Z']=fig(zp,t,T+M@A([gap,yz,0]),M@RZ(-pi/2+op),wind,(0,0,1.10),grav,flo)
def pairchain(M,T,cuff,end=True,u=1.,k=1.):   # two tight turns round both waists, then up to his cuff
    n=44;Q=[M@A(q)+A(T,float) for q in LOOP(n,pi*.5,1.72)];X=[A(cuff,float),(A(cuff,float)+Q[0])/2+M@A([0,.05,.0])]+Q;chain(np.vstack([smooth(X[:3],16),A(Q[1:])]),True,k,M@A([0,0,1.]),sm_=False)
CPU=P(hip=(0,-.03,0),hpit=-.05,bend=.08,twist=.10,hp=.02,hy=-.30,hr=.05,FL=(.16,.04,.16),FR=(-.15,-.16,.30),fyL=.1,fyR=-.1,fpL=.7,fpR=.55,knL=(.3,-1,.1),knR=(-.3,-1,.2),HL=(.30,-.20,-.36),HR=(-.26,-.26,-.30),fL=(-.6,-.5,.3),fR=(.6,-.5,.3),nL=(-.3,.4,-.8),nR=(.3,.4,-.8),kL='fist',kR='fist',eL=(1.,.6,.0),eR=(-1.,.6,.0),cen=1.0)
ZPU=P(hip=(0,-.02,0),hpit=.04,bend=-.12,twist=.0,hp=-.16,hy=.36,FL=(.16,.06,.24),FR=(-.16,.22,.36),fyL=.2,fyR=-.1,fpL=.8,fpR=1.0,knL=(.3,-1,.1),knR=(-.4,-1,.0),HL=(.47,.06,-.10),HR=(-.46,-.02,.02),fL=(.5,-.3,.7),fR=(-.4,-.5,.7),nL=(-.5,-.8,0),nR=(.5,-.8,0),kL=CLW,kR=CLW,eL=(1.,.5,-.4),eR=(-1.,.2,-.3),cen=1.05)
# ================================================================ 5. hang, look down, chain both
SPN=Chunks(46,71,lambda q,n:q.uniform(-1,1,(n,3))*A([1.5,1.2,1.7])+A([-.35,.5,3.1]),lambda q,n,p:(p-A([-.35,.5,2.4]))*.20+q.normal(0,.10,(n,3))+A([0,0,.25]),(.05,.40),'wood1',.35,None,.8,(.28,1.7,.18),(.4,2.0));SPN2=Chunks(30,72,lambda q,n:q.uniform(-1,1,(n,3))*A([1.4,1.0,1.6])+A([-.35,.6,3.1]),lambda q,n,p:(p-A([-.35,.5,2.4]))*.2+q.normal(0,.12,(n,3))+A([0,0,.25]),(.04,.30),'wood2',.35,None,.8,(.28,1.6,.18),(.4,2.2))
CHG=V_(CTB,bend=.18,side=.10,twist=-.16,hyaw=-.10,hp=-.02,hy=-.12,HL=(.42,-.18,.10),HR=(-.42,-.06,.02),fL=(.3,-.4,.85),FL=(.20,-.30,.38),FR=(-.20,.12,.20),kR='relax')
CT1=V_(CHG,twist=.62,hyaw=.20,HL=(.50,.12,.20),fL=(.5,.2,.8),HR=(-.14,-.38,-.10),kR='fist',hy=-.35,bend=.10)
CT2=V_(CHG,twist=-.42,HL=(.02,-.46,-.10),fL=(-.3,-.9,.1),HR=(-.44,-.05,-.26),hy=.30,bend=.26)
ZHV=V_(ZBR,twist=.10,hyaw=.05,bend=.18,HR=(-.30,-.28,-.10),fR=(-.1,-.5,.8),kR=SNR,HL=(.40,.0,-.32),fL=(.1,-.1,-1.),kL=FS,hy=-.10,hp=.18)
def s5(t,S):
    S['nh']=3;S['cam']=kc(t,[(7.0,((-.06,0,3.42),4.6,-.20,-.16,40)),(7.6,((-.04,0,3.42),4.35,-.16,-.16,40)),(8.44,((.0,0,3.45),4.35,-.10,-.14,40)),(8.5,((.0,0,3.45),4.05,-.08,-.12,40),'o'),(8.8,((.0,0,3.45),4.05,-.08,-.12,40))]);S['roll']=float(kf(t,[(7.,6.),(7.6,4.),(8.5,-3.),(8.8,-3.)]));S['light']=dict(sh=2.6)
    u=ei(t,8.12,8.50,2.2);M=RY(.06)@np.eye(3);T=A([.0,.0,3.40]);gx=.185+(.46)*(1-u)
    R0=RZ(RY_-.55);cz=A([0,0,.05*math.sin((t-7)*2.2)*(1-u)]);d_=float(kf(t,[(7.,.0),(7.6,.05),(8.12,.04),(8.5,0.)]))
    cpz=pk(t,[(7.0,CHG),(7.56,V_(CHG,hy=-.16,hp=.04)),(7.74,CT1,'i'),(7.80,CT1),(8.0,CT2,'i'),(8.16,CT2),(8.5,CPU,'i'),(8.8,CPU)]);zpz=pk(t,[(7.0,ZHV),(7.6,V_(ZHV,HR=(-.28,-.32,-.04))),(8.02,V_(ZHV,HR=(-.32,-.30,.0),hp=.05)),(8.14,V_(ZPU,HL=(.40,-.24,-.10)),'o'),(8.5,ZPU,'i'),(8.8,ZPU)])
    cpz,zpz=strd(cpz,zpz,u);yaw=.52-.10*u;S['C']=fig(cpz,t,T+M@A([-gx,0,0])+cz+A([0,0,d_]),M@RZ(pi/2-yaw)@RX(-.14*(1-u)),(-.03,.03,.03+.10*u),(0,0,1.02));S['Z']=fig(zpz,t,T+M@A([gx,0,0])-cz*.6,M@RZ(-pi/2+yaw*.9),(.05,.03,-.04+.10*u),(0,0,1.10))
    def fx(GC,GZ,S):
        cu=GC['L']['cuff'];chunk(SPN,(t-6.7)*.8);chunk(SPN2,(t-6.7)*.8)
        n=60;L_=[M@A(q)+T+cz*.3 for q in LOOP(n,pi*.5,1.72,.395+(gx-.185)*1.02,.232+.05*(1-u))]
        if t<7.66:sw=.05*math.sin(t*3);chain([cu,cu+A([.06,-.02,-.20]),cu+A([.02+sw,-.04,-.48]),cu+A([.10+sw*2,-.02,-.74])])
        elif t<8.06:   # the free end races round both of them
            v=sm(t,7.70,8.06);m=max(2,int(n*v));tip=L_[m-1];X=[cu,(cu+L_[0])/2+A([0,.08,.12])]+L_[:m] if m>3 else [cu,(cu+tip)/2+A([0,.05,.2]),tip];chain(X if m<=3 else np.vstack([smooth(X[:3],16),A(X[3:])]),True,1.,sm_=m<=3)
            w_=L_[max(0,m-16):m]
            if len(w_)>4:fx_ribbon(A(w_),.05*np.linspace(0,1,len(w_))**1.4,WH,.9)
        else:chain(np.vstack([smooth([cu,(cu+L_[0])/2+A([0,.05,.03]),L_[0]],16),A(L_[1:])]),True,1.,sm_=False)
        for L in'LR':
            if t<8.1 and L=='L':g=GZ[L];d=nz(g['h']-g['el']);[jet(j_,A([0,0,-1.])*.8+d*.3,t,.34,.055,3) for j_ in g['jets']]
        if 7.0<=t<8.0:h=GZ['R']['spark'];k=.05+.012*math.sin(t*60);star(h,k*1.5,EM,6,t*7,.3,1,0,.03,int(t*30),.4);star(h,k*.8,WH,6,t*7,.35,1,0,.04,int(t*30),.3)
        c=T+A([0,-.20,.16]);impact(c,t,8.5,.60,(0,0,1),5);ring(c,t,8.5,.85,(.25,-1.,.1),.22,.045)
        if 8.5<=t<8.8:sparks(c,t,8.5,26,(0,-.4,.6),1.,(1.5,5.),.35,6,6.,.010,(WH,GO,WH));lines(t,(1,0,0),c,40,a=.9*(1-(t-8.5)/.3),seed=6,deep=.3)
        if 7.68<=t<8.1:lines(t,(1,0,0),c,34,a=.6,seed=8,deep=.05)
    S['fx']=fx
# ================================================================ 6. point blank
def pos6(t):return kf(t,[(8.8,(0,0,3.40)),(9.6,(-.10,0,3.30)),(10.8,(-8.75,0,1.35),'a')]) if t<9.6 else A([-.10-8.6*((t-9.6)/1.2)**1.25,0,3.30+.35*math.sin(min(1,(t-9.6)/1.2)*pi)-1.9*((t-9.6)/1.2)**2])
def s6(t,S):
    S['nh']=3;S['light']=dict(sh=2.4);T=pos6(t);a=t-9.6;lag=.55*pulse(t,9.6,2.0) if t>=9.6 else 0.
    wr=math.sin((t-8.8)*13.)*math.exp(-max(0,t-9.45)*6);yaw=float(kf(t,[(8.8,.02),(9.5,.10),(9.62,.18,'o'),(10.8,.12)]))+.05*wr;M=RZ(yaw)@RY(float(kf(t,[(8.8,-.05),(9.55,.05),(9.75,-.42,'o'),(10.8,-.62)]))+.045*wr)@RX(.08*math.sin(t*2.));S['cam']=cam_(T+A([.02-.35*lag if a>0 else .02,0,.26]),*kf(t,[(8.8,(4.0,.04,-.16,38)),(9.55,(3.6,.02,-.12,38)),(9.7,(4.4,.02,-.05,38),'o'),(10.8,(4.0,-.02,-.02,38))]));S['roll']=float(kf(t,[(8.8,3.),(9.6,5.),(9.75,-6.,'o'),(10.8,-8.)]))
    ZR0=V_(ZPU,bend=-.20,hpit=.0,hp=.10,hy=.10,twist=-.26,HL=(.12,-.46,.02),fL=(-.05,-.75,.65),nL=(-.1,-.75,-.65),kL='open',HR=(-.46,.10,-.02),fR=(-.3,-.3,.9),kR=CLW,eL=(1.,.2,-.4),eR=(-1.,.6,-.2))
    ZR1=V_(ZR0,HL=(.10,-.52,.06),bend=-.30,hp=.16,hr=.10,HR=(-.42,.02,.10));ZR2=V_(ZR0,twist=.30,bend=-.02,HL=(.16,-.42,.10),HR=(-.40,.06,-.34),fR=(.1,-.8,-.2),nR=(.9,-.2,.2),kR=SNR,hp=-.14,hy=.16);ZR3=V_(ZR2,twist=.44,HR=(-.26,-.40,-.34),fR=(.25,-.85,.2),kR=SNP,bend=.06)
    ZRB=V_(ZR0,bend=-.36,twist=-.10,HL=(.56,.06,.44),HR=(-.52,.0,.18),kL=CLW,kR=CLW,hp=-.10,fL=(.4,-.2,.8),fR=(-.4,-.2,.8))
    ZHM=V_(ZRB,bend=.10,twist=.30,HL=(.19,-.46,.13),fL=(-.15,-.9,-.25),nL=(-.9,.1,-.3),kL=FS,HR=(-.44,-.18,.20),hp=-.22,hy=-.10,side=-.06)   # hammer fist on his shoulder
    zpz=pk(t,[(8.8,V_(ZPU,bend=-.10)),(8.96,ZR1,'o'),(9.10,ZR0,'s'),(9.22,V_(ZR1,HL=(.14,-.50,.12)),'o'),(9.44,ZR2,'s'),(9.60,ZR3,'i'),(9.74,ZRB,'o'),(9.98,V_(ZRB,bend=-.22,HL=(.48,-.02,.44),kL=FS,fL=(.0,-.2,1.),HR=(-.44,-.22,.16),twist=-.26)),(10.12,ZHM,'i'),(10.20,V_(ZHM,HL=(.20,-.42,.10))),(10.40,V_(ZRB,bend=-.26,HL=(.50,.04,.46),kL=FS,fL=(.0,-.1,1.),HR=(-.42,-.26,.12),twist=-.34,hy=.2)),(10.54,V_(ZHM,hy=-.16),'i'),(10.62,V_(ZHM,HL=(.21,-.42,.09),hy=-.16)),(10.8,V_(ZHM,HL=(.26,-.45,.02),bend=-.06,hy=-.05,hp=-.02))])
    CPV=V_(CPU,bend=-.12,HL=(.32,-.16,-.40),HR=(-.28,-.22,-.34),hy=.04,hp=.0,hr=-.10)
    cpz=pk(t,[(8.8,CPU),(8.98,V_(CPV,bend=-.24,hr=.02),'o'),(9.12,CPV),(9.26,V_(CPV,bend=-.22),'o'),(9.55,V_(CPV,bend=-.02,hr=-.14)),(9.68,V_(CPU,bend=.36,side=-.18,hp=-.30),'o'),(10.12,V_(CPU,bend=.10,hy=.05,hp=.0,FL=(.18,-.16,.30),FR=(-.18,-.05,.24))),(10.18,V_(CPU,bend=.24,side=.10,hy=.12,hp=-.16,FL=(.18,-.16,.30),FR=(-.18,-.05,.24)),'o'),(10.42,V_(CPU,bend=.08,hy=.0,hp=.02,FL=(.18,-.12,.26),FR=(-.18,-.12,.30))),(10.60,V_(CPU,bend=.26,side=.10,hy=.10,hp=-.18,FL=(.18,-.12,.26),FR=(-.18,-.16,.32)),'o'),(10.8,V_(CPU,bend=.16,hy=-.10,FL=(.18,-.10,.22),FR=(-.18,-.24,.36)))])
    w=min(1.,max(0.,a*4));pair(t,S,M,T,cpz,zpz,wind=(.05+.55*w,.10,.06),yz=.03,dz=-.03,gap=.235,op=.50)
    k_=sm(t,8.8,8.94)*(1-sm(t,9.61,9.70))
    if k_>0:   # her palm shoves his chest away
        b=wb('C',S['C']);g=b['ch']+b['CM']@A([.06,-.17,-.10])+A([.02,0,.012*math.sin(t*31)]);z0=wb('Z',S['Z'])['L']['h'];reach(S['Z'],'L',z0*(1-k_)+g*k_);aim(S['Z'],'L',(-.55,-.35,.35),(-.80,.15,-.45))
    hem=lambda G:G['hip']+G['CM']@A([.17,-.02,.05])
    def fx(GC,GZ,S):
        pairchain(M,T,GC['L']['cuff']);h=GZ['R']['spark']
        if t<9.6:k=(.05+.10*sm(t,9.3,9.58))*(1+.2*math.sin(t*80));star(h,k*1.5,EM,7,t*7,.3,1,0,.03,int(t*30),.4);star(h,k*.8,WH,7,t*7,.35,1,0,.04,int(t*30),.3)
        blast(h,t,9.6,(-.62,-.76,.15),1.25,.42,(1.2,0,0),4,1.35);flashstar(h,t,9.6,.80,EM,.05,2);embers_(h,t,9.6,60,(.6,-.5,.3),1.1,9,.6)
        if a>=0:
            steamy(hem(GC),t,9.62,7,1.2,1.0)
            for k in range(6):b=a-.02-k*.05;q=pos6(9.62+k*.05);(0<b<.55) and lobes((q+A([.25,.15,.1]))[None],.15*(1-b/.55)**.7*min(1,b*8+.2),A([[1.,0,0]]),'st',.95,k,1.5)
            lines(t,(-1,0,0),(0,0,1),46,a=.85*min(1,.35+pulse(t,9.6,1.6)),seed=5,deep=.12);chunk(SPN,(t-6.7)*.8)
    S['fx']=fx
SHOTS+=[(5.0,s4),(7.0,s5),(8.8,s6)]
FK['C']+=[(5.0,'grin'),(5.12,'shock'),(5.4,'strain'),(5.85,'shock'),(6.2,'strain'),(6.65,'shock'),(7.0,'focus'),(7.14,'smirk',(.0,.0)),(7.32,'smirk',(-.35,1.)),(7.60,'grin'),(7.72,'angry'),(8.5,'grin'),(8.8,'smirk'),(9.6,'strain'),(10.3,'grin')]
FK['Z']+=[(5.0,'strain'),(5.12,'angry'),(5.6,'laugh'),(6.7,'smirk'),(7.0,'smirk'),(8.02,'shock'),(8.5,'shock'),(8.98,'angry'),(9.60,'yell'),(9.95,'angry'),(10.4,'shock')]
# ================================================================ 7. jammed against the post
def basis(u,f):   # u: from feet to head, f: the way the chest faces
    u=nz(u);y=-nz(A(f,float)-u*(A(f,float)@u));return np.stack([np.cross(y,u),y,u],1)
def waist(G,rx=.168,ry=.140,z=.075,n=30):c=G['hip']+G['HMx']@A([0,0,z]);return A([c+G['HMx']@A([rx*np.sign(math.cos(a))*abs(math.cos(a))**.85,ry*math.sin(a),0]) for a in np.linspace(0,2*pi,n)])
def belt(G,**k):W=waist(G,**k);chain(W,False,1.,G['HMx']@A([0,0,1.]),sm_=False);return W
PF=PX-.152   # the seaward face of the post
CPO=P(hip=(0,.02,-.26),hpit=-.24,bend=.40,twist=-.34,hp=-.10,hy=-.92,hr=.04,FL=(.20,-.540,.56),FR=(-.20,-.540,.40),fpL=-pi/2,fpR=-pi/2,fyL=.0,fyR=.0,knL=(.75,-.2,.9),knR=(-.75,-.2,.9),HL=(.14,-.44,.16),HR=(-.23,-.36,-.07),fL=(-.1,-.75,.6),fR=(.5,-.8,.2),nL=(-1.,0,0),nR=(.8,.2,-.5),kL='fist',kR='fist',eL=(1.,.3,-.5),eR=(-1.,.5,-.4),cen=.9)
def ZHG(ph):   # hanging from his waist, boots scrabbling at the timber
    a,b=math.sin(ph),math.sin(ph+2.6);return P(hip=(0,.0,0),hpit=-.10,bend=.10,twist=.20*math.sin(ph*.5),hp=-.34,hy=-.80,side=.06*math.sin(ph*.5+1),FL=(.15,-.38-.05*a,.34+.17*a),FR=(-.15,-.38-.05*b,.30+.17*b),fpL=.55+.3*a,fpR=.65+.3*b,fyL=.05,fyR=-.05,knL=(.25,-1,.5),knR=(-.25,-1,.5),HL=(.18,-.26,.26+.03*a),HR=(-.40,-.26,-.10+.07*b),fL=(-.1,-.3,.95),fR=(.05,-.6,.8),nL=(-.3,-.9,.2),nR=(.3,-.9,.2),kL=CLW,kR=CLW,eL=(1.,.1,-.4),eR=(-1.,.1,-.4),cen=1.05)
def s7(t,S):
    S['nh']=3;S['broke']=True;S['light']=dict(sh=3.);S['cam']=kc(t,[(10.8,((-9.82,.0,.10),5.5,-.17,-.02,37)),(12.3,((-9.80,.0,.13),5.0,-.12,-.03,37)),(12.6,((-9.74,.0,.16),4.85,-.10,-.03,37))]);S['roll']=float(kf(t,[(10.8,-6.),(11.1,-2.,'o'),(12.6,1.5)]))
    ch=1.5*(math.sin((t-10.8)*7.5)*.5+.5);st=pulse(t,10.8,5.);hv=sum(sm(t,q,q+.16)*(1-sm(t,q+.20,q+.46)) for q in(11.14,11.62));push=sm(t,12.06,12.50)+.16*math.sin(t*34)*sm(t,12.2,12.5)*.35;b=dict(CPO);b['bend']=b['bend']+.035*ch;b['hpit']=b['hpit']-.03*ch-.10*st;b['hip']=A([0,.02+.05*st+.10*hv-.12*push,-.22-.03*ch*.5-.03*push+.03*hv]);b['HL']=b['HL']+A([0,.03*ch,.02*ch]);b['bend']=b['bend']-.26*hv+.26*push;b['hpit']=b['hpit']-.16*hv+.10*push;b['hp']=b['hp']+.22*hv-.10*push;b['hr']=b['hr']+.10*hv;b['HR']=A(b['HR'],float)+A([-.10,.26,.02])*push+A([-.06,-.04,.10])*hv;b['hy']=b['hy']+.46*sm(t,11.0,11.2)*(1-sm(t,12.0,12.2))
    S['C']=fig(b,t,(PF-.623,.0,-.36-.03*st),RY_,(-.03,.03,.04),None)
    sw=.17*math.exp(-(t-10.8)*1.1)*math.cos((t-10.8)*6.2)+.10*math.sin((t-10.8)*5.1);z_=ZHG(t*13.);k_=math.sin(t*8.5);z_['HL']=A([.34,-.30,.22])+A([.06*k_,.05*k_,.10*k_]);z_['HR']=A([-.40,-.20,.06])+A([-.05*k_,.0,-.12*k_]);z_['bend']=.10+.12*k_;z_['twist']=.30*math.sin(t*4.2);z_['hp']=.02+.10*k_;z_['hy']=-.25+.45*math.sin(t*3.1);z_['FL']=A(z_['FL'])+A([0,-.10-.12*k_,.02]);z_['FR']=A(z_['FR'])+A([0,.10*k_,.0]);S['Z']=fig(z_,t,(0,0,0),RZ(RY_-.80)@RY(.0),(-.08*math.cos(t*6.2),.03,.05));Rz=RY(.16+sw)@S['Z']['xf'][0];piv=A([-10.13,-.24,-.12-.05*st]);S['Z']['xf']=(Rz,piv-Rz@A([0,0,1.16]));b=wb('C',S['C']);g=b['hip']+b['CM']@A([-.245,-.02,.06])+A([0,0,.008*math.sin(t*23)]);reach(S['Z'],'L',g);aim(S['Z'],'L',(.85,.25,.25),(-.1,1.,-.1));S['Z']['kL']=(2.4,2.5,2.6,2.7,.6)   # she hangs on to his belt with one hand
    S['C']['stand']='LR'
    def fx(GC,GZ,S):
        a=t-10.8;cu=GC['L']['cuff'];ph=A([PF+.02,.05,.86]);W=belt(GC);V=belt(GZ,rx=.150,ry=.125,z=.09)
        chain(taut(cu,ph,.0),False);rg=A([(PX+.172*math.cos(q),.0+.172*math.sin(q),.86+.03*math.sin(q*.5)) for q in np.linspace(0,2.9*pi,40)]);chain(rg,True,1.,sm_=False);k0=W[int(np.argmin(W[:,2]-1.5*W[:,1]))];k1=V[int(np.argmax(V[:,2]+2.*V[:,1]))];chain(taut(k0,k1,.0),False)
        n=8;q=random.Random(4)   # the timber gives under his boots
        for i in range(n):
            an=q.uniform(2.3,4.0);g=sm(t,10.85+.20*i,11.05+.20*i);z0=q.uniform(-.05,.52);P_=[];z=z0
            if g<=0:continue
            for j in range(6):P_.append((an,z));an+=q.uniform(-.13,.13);z+=q.uniform(.05,.11)*g*(1 if i%2 else -1)
            X=A([(PX+.1545*math.cos(u),.1545*math.sin(u),z) for u,z in P_]);w=A([.004,.013,.015,.012,.007,.001])*g;N=A([(math.cos(u),math.sin(u),0) for u,_ in P_]);Sd=np.cross(N,A([0,0,1.]));C.F.put(np.concatenate([X-Sd*w[:,None],X+Sd*w[:,None]]),np.r_[lin('#3c2513'),1.],[(j,j+1,7+j) for j in range(5)]+[(j,7+j,6+j) for j in range(5)],0)
        for i,tk in enumerate((10.82,11.3,11.75,12.15,12.4)):sparks(A([PF,0,.1]),t,tk,9,(-1,-.2,.2),1.,(.6,2.),.5,i+3,7.,.010,(L_('#F0D3A4'),L_('#C99C68')))
        impact(A([PF,-.1,.2]),t,10.8,.42,(-1,0,0),3)
        for q_,s_ in((RAILB,.0),(RAILB2,.0)):chunk(q_,a+.30,4.2)
        if a<.35:lines(t,(1,0,0),(0,0,1),40,a=.8*(1-a/.35),seed=3,deep=.15)
        for k in range(3):   # sweat drop, tiny: he is working for it
            pass
    S['fx']=fx
RAILB=Chunks(9,81,lambda q,n:A([-9.1,.6,.7])+q.normal(0,1,(n,3))*A([.15,.9,.3]),lambda q,n,p:q.normal(0,.7,(n,3))+A([-3.0,.4,1.2]),(.35,.95),'post',9.8,None,.9,(.22,1.9,.20),(1.5,5.));RAILB2=Chunks(26,82,lambda q,n:A([-9.1,.4,.6])+q.normal(0,1,(n,3))*A([.15,.6,.3]),lambda q,n,p:q.normal(0,1.2,(n,3))+A([-2.6,-.3,1.8]),(.06,.30),'wood1',9.8,None,.8,(.3,1.8,.2),(2.,8.))
# ================================================================ 8. the only wide shot
RAILC=Chunks(12,83,lambda q,n:A([-9.2,.1,.6])+q.normal(0,1,(n,3))*A([.15,1.0,.3]),lambda q,n,p:q.normal(0,.8,(n,3))+A([-2.6,-.4,2.0]),(.45,1.1),'post',9.8,None,.9,(.22,1.9,.20),(1.5,5.))
def pos8(t):a=max(0.,t-12.72);return A([-9.62-4.3*a,.0-.9*a,.42+4.6*a-.5*8.6*a*a])
def s8(t,S):
    S['nh']=3;S['broke']=True;S['cam']=kc(t,[(12.6,((-10.2,-.2,.35),8.6,-.44,.20,42)),(13.3,((-11.4,-.6,.55),8.4,-.42,.23,42)),(14.0,((-13.7,-1.0,-.1),8.6,-.40,.30,42))]);S['roll']=-5.;S['light']=dict(sh=6.,fog=(60,220,.35));S['amb']=0;S['shk']=.6
    a=t-12.72;T=pos8(t);u=sm(t,12.6,12.74);sp=float(kf(t,[(12.6,-.75),(12.74,-1.05),(13.3,-.55,'o'),(14.0,.85)]));M=RZ(-.34)@RY(sp)
    cp_=pk(t,[(12.6,V_(CPU,FL=(.16,.02,.30),FR=(-.16,.06,.26),hip=(0,.06,-.08),bend=.30)),(12.76,V_(CPU,FL=(.17,.30,-.02),FR=(-.16,.44,.10),fpL=1.0,fpR=1.1,bend=-.34,hpit=-.16,hp=.10),'i'),(13.3,V_(CPU,FL=(.17,.20,.14),FR=(-.16,.02,.36),bend=-.26)),(14.0,V_(CPU,FL=(.17,.02,.16),FR=(-.16,-.10,.30),bend=-.14))])
    w=t*15.;zp_=V_(ZPU,bend=-.38,hpit=-.10,HL=(.44,.04+.16*math.sin(w),.26+.14*math.cos(w)),HR=(-.44,.02+.16*math.sin(w+2),.24+.14*math.cos(w+2)),FL=(.17,.24+.24*math.sin(w),.20),FR=(-.17,.24-.24*math.sin(w),.26),hp=.05)
    cp_,zp_=strd(cp_,zp_);pair(t,S,M,T,cp_,zp_,wind=(.42,.12,.10),yz=.03,gap=.235,op=.50)
    def fx(GC,GZ,S):
        pairchain(M,T,GC['L']['cuff'],k=1.25);p0=A([PF,0,.35])
        if a>=0:
            chunk(RAILC,a+.02,.5);puffd(p0,t,12.72,14,.26,.7,2.6,.8,(.4,0,.3),5,'wd',-9.)
            for k,(x,y,h) in enumerate(((-11.0,-.4,13.52),(-10.6,.9,13.62),(-11.6,.2,13.70))):drops(A([x,y,WZ]),t,h,30,(0,0,1),.45,(2.,5.),(.03,.09),.7,9.8,k,(.15,.15,0),.1,WZ);splashring(A([x,y,WZ+.05]),t,h,1.1)
            q=np.linspace(max(0,a-.34),a,12);X=A([pos8(12.72+k) for k in q])+A([.1,.1,0]);len(X)>3 and [fx_ribbon(X+A([0,0,e]),.030*np.linspace(0,1,12)**1.2,WH,.95) for e in(-.55,.0,.6)]
            if a<.3:star(p0+view(p0)*.4,.75*(1-a/.32),WH,9,.3,.25,1,0,.05,2)
    S['fx']=fx
def splashring(c,t,t0,R=1.,life=.8):   # foam rings spreading on the sea
    a=(t-t0)/life
    if not 0<=a<1:return
    for k,(r,w) in enumerate(((R*(.25+.75*a),.16*R*(1-a)),(R*(.12+.5*a),.10*R*(1-a)))):arcband(c,A([1.,0,0]),A([0,1.,0]),r,k,k+4.2,w,WH,30);arcband(c,A([1.,0,0]),A([0,1.,0]),r*.96,k+4.4,k+6.,w*.8,WH,20)
# ================================================================ 9. the dive
def T9(t):a=t-14.0;return A([-12.6+.25*a,-1.2,11.2-1.9*a-1.95*a*a])
DZ=nz(A([.46,.12,-.88]));FZ=nz(A([-.25,-.95,.10]))
ZDV=P(hip=(0,0,0),hpit=.05,bend=-.10,hp=-.05,hy=.10,twist=.05,FL=(.15,.06,.12),FR=(-.15,.22,.28),fpL=1.1,fpR=1.2,knL=(.2,-1,0),knR=(-.2,-1,0),HL=(.24,-.30,.38),HR=(-.24,-.26,.40),fL=(.05,-.2,1.),fR=(-.05,-.2,1.),nL=(-1.,-.1,0),nR=(1.,-.1,0),kL=FS,kR=FS,eL=(1.,.1,-.1),eR=(-1.,.1,-.1),cen=1.05)
def CHH(ph):   # hauling chain, hand over hand
    a=math.sin(ph);return P(hip=(0,-.02,-.02),hpit=.05,bend=.24,twist=.34*a,hp=-.02,hy=-.12-.2*a,FL=(.17,-.02,.26),FR=(-.17,.20,.14),fpL=.8,fpR=1.1,knL=(.4,-1,.2),knR=(-.4,-1,.0),HL=(.05,-.40-.02*a,.14+.24*a),HR=(-.05,-.40+.02*a,.14-.24*a),fL=(-.2,-.9,.4),fR=(.2,-.9,.4),nL=(-1.,0,-.1),nR=(1.,0,-.1),kL='fist',kR='fist',eL=(1.,.3,-.2),eR=(-1.,.3,-.2),cen=1.0)
BZ9=(14.55,15.25)
def s9(t,S):
    S['nh']=3;S['broke']=True;T=T9(t);br=sum(pulse(t,b,3.4) for b in BZ9);S['amb']=.6
    d=float(kf(t,[(14.0,1.02),(14.55,1.05),(14.70,.80,'o'),(15.2,.72),(15.36,.62,'o'),(16.2,.46)]));zT=T+A([.30,0,-.62])-DZ*.10*br;cT=zT-DZ*(d+.62)+A([-.06,.10,.05])
    S['cam']=kc(t,[(14.0,(tuple(T),5.7,-.16,.50,44)),(15.2,(tuple(T),5.3,.02,.62,45)),(16.2,(tuple(T),4.7,.10,.76,46))]);S['cam']=(S['cam'][0]+T-S['cam'][1],T+A([.02,0,-.36]),S['cam'][2]);S['roll']=float(kf(t,[(14.,8.),(16.2,-6.)]));S['light']=dict(sh=2.6,up=1.0)
    zp_=pk(t,[(14.0,V_(ZDV,HL=(.44,-.10,.10),HR=(-.44,-.10,.14),kL=CLW,kR=CLW)),(14.42,V_(ZDV,HL=(.20,-.30,.18),HR=(-.20,-.26,.20)),'o'),(14.55,ZDV,'i'),(14.8,V_(ZDV,HL=(.30,-.22,.24),HR=(-.32,-.18,.24))),(15.12,V_(ZDV,HL=(.18,-.30,.16),HR=(-.18,-.26,.18))),(15.25,ZDV,'i'),(15.55,V_(ZDV,HL=(.34,-.20,.20),HR=(-.36,-.12,.22),kL=CLW,kR=CLW)),(16.2,V_(ZDV,HL=(.26,-.30,.30),HR=(-.28,-.24,.32),kL=HOP,kR=HOP))])
    S['Z']=fig(zp_,t,zT,basis(DZ,FZ)@RY(.10*math.sin(t*5))@RZ(float(kf(t,[(14.,-.55),(15.2,.15),(16.2,.75)]))+.12*math.sin(t*7)),(.0,.05,.85),(0,0,1.06));S['C']=fig(CHH(t*11.),t,cT,basis(DZ*A([.6,1,1])+A([0,-.15,0]),FZ)@RZ(float(kf(t,[(14.,.35),(15.2,-.05),(16.2,-.45)]))),(-.02,.05,.50),(0,0,1.0))
    def fx(GC,GZ,S):
        V=belt(GZ,rx=.150,ry=.125,z=.09);k1=V[int(np.argmin(V@DZ))];hl,hr=GC['L']['palm'],GC['R']['palm'];lo_,hi_=(hl,hr) if hl@DZ>hr@DZ else (hr,hl);chain(taut(k1,lo_,.0),False);chain(taut(lo_,hi_),False);cu=GC['L']['cuff'];chain([hi_,hi_+A([-.06,-.10,.22]),cu+A([-.12,0,.42]),cu+A([-.22,.05,.75+.1*math.sin(t*14)])])
        for k,b in enumerate(BZ9):
            c=(GZ['L']['tip']+GZ['R']['tip'])/2+DZ*.10;blast(c,t,b,nz(-DZ+A([-.1,-.35,.2])),.95,.40,DZ*2.2,k+2,1.2);flashstar(c,t,b,.46,EM,.05,k);embers_(c,t,b,40,DZ,1.2,k+5)
            w=A([*(c+DZ*((c[2]-WZ)/-DZ[2]))[:2],WZ+.06]) if t<b+.02 else craters[k](t);craterfx(w,t,b+.10,1.5+.4*k,k)
        for L in'LR':
            g=GZ[L]
            if any(0<=t-b<.22 for b in BZ9):[jet(j_,DZ,t,.55,.07,2) for j_ in g['jets']]
        lines(t,(0,0,1),(0,0,1),46,a=.45+.35*sm(t,14.8,16.2),seed=7,deep=.05)
        h=T[2]-WZ
        if t>15.7:q=sm(t,15.7,16.2);w=A([T[0]+.9,T[1]-.1,WZ+.06]);splashring(w,t,15.72,2.4,.7);drops(w,t,15.8,60,(0,0,1),.6,(3.,7.),(.02,.07),.9,9.8,4,(.5,.5,.0),.1,WZ)
    S['fx']=fx
craters=[(lambda t,b=b:(lambda T:(lambda c:A([c[0]+DZ[0]*((c[2]-WZ)/-DZ[2]),c[1]+DZ[1]*((c[2]-WZ)/-DZ[2]),WZ+.06]))(T+A([.30,0,-.62])+DZ*.8))(T9(b))) for b in BZ9]
def craterfx(c,t,t0,R,seed=0):   # the blast punches a white bowl into the sea
    a=t-t0
    if not 0<=a<1.5:return
    e=1-(1-min(1,a/.35))**2.5;k=max(0.,1-a/1.5);X,Y,Z=A([1.,0,0]),A([0,1.,0]),A([0,0,1.]);q=np.random.RandomState(seed);n=22
    b=np.linspace(0,2*pi,2*n+1)[:-1];r=R*e*np.where(np.arange(2*n)%2==0,q.uniform(.92,1.2,2*n),q.uniform(.66,.84,2*n))*(.35+.65*k);V=c+np.cos(b)[:,None]*X*r[:,None]+np.sin(b)[:,None]*Y*r[:,None];C.F.put(np.concatenate([c[None],V]),np.r_[WH,1.],[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)],0)
    r2=r*.62;V=c+Z*.02+np.cos(b)[:,None]*X*r2[:,None]+np.sin(b)[:,None]*Y*r2[:,None];C.F.put(np.concatenate([(c+Z*.02)[None],V]),np.r_[L_('#7fe0ee'),1.],[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)],0);r3=r*.36;V=c+Z*.04+np.cos(b+.1)[:,None]*X*r3[:,None]+np.sin(b+.1)[:,None]*Y*r3[:,None];C.F.put(np.concatenate([(c+Z*.04)[None],V]),np.r_[L_('#0E9DBE'),1.],[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)],0)
    m=30;g=q.uniform(0,2*pi,m);D=np.cos(g)[:,None]*X+np.sin(g)[:,None]*Y+Z*q.uniform(.7,1.6,m)[:,None];D/=np.linalg.norm(D,axis=1)[:,None];h=R*e*q.uniform(.5,1.1,m)*max(0,1-a/.8);P_=c+D*(R*.75*e);darts(P_,D,h+.001,h*.13+.001,WH,1.,0,.35);drops(c,t,t0,50,(0,0,1),.8,(3,8),(.03,.09),1.1,9.8,seed+3,(R*.4,R*.4,0),.1,WZ)
# ================================================================ 10. through the surface
def T10(t):return A([.05+.10*math.sin((t-16.4)*1.2),0,float(kf(t,[(16.2,8.6),(16.36,8.2,'l'),(16.44,7.0,'l'),(16.62,5.0,'l'),(16.95,3.72,'o'),(18.4,3.10)]))])
def bubcol(t,t0,top,bot,R,n,seed,v=1.0,r=(.03,.13),x=0.,face=.2):   # the white cylinder of air dragged down behind them
    q=np.random.RandomState(seed);a=t-t0;u=q.random(n);z=bot+(top-bot)*u;zz=z+v*a*q.uniform(.3,1.,n)*sm(a,.35,1.1);th=q.uniform(0,6.28,n)+a*q.uniform(-1.5,1.5,n);rr=R*q.uniform(.55,1.05,n)*(1+.35*sm(a,.2,1.2))*(.6+.4*u);P_=np.stack([x+rr*np.cos(th)+.05*np.sin(a*6+u*20),rr*np.sin(th)*.8,zz],1);sz=(q.uniform(0,1,n)**1.7*(r[1]-r[0])+r[0])*(1-.75*sm(a,.5+0*1,1.9))*np.clip((z-bot+.15)*4,.2,1);m=(zz<top-.02)&(sz>.004);bubs(P_[m],sz[m],face)
def s10(t,S):
    T=T10(t);a=t-16.4;S['cam']=kc(t,[(16.2,((.0,0,4.9),5.6,-.08,-.52,52)),(16.45,((.0,0,4.7),5.6,-.08,-.50,52)),(17.1,((.05,0,3.95),4.9,-.05,-.30,47),'o'),(18.4,((.05,0,3.35),4.7,.02,-.20,45))]);S['roll']=float(kf(t,[(16.2,7.),(18.4,-3.)]));S['light']=dict(sh=4.)
    w=max(0.,math.exp(-max(0,a-.1)*1.8));sp=float(kf(t,[(16.2,2.55),(16.6,2.25),(17.3,1.10,'o'),(18.4,.42)]));M=RZ(.20)@RY(sp)
    zp_=pk(t,[(16.2,V_(ZPU,HL=(.30,-.30,.30),HR=(-.32,-.24,.32),hp=.1)),(16.9,V_(ZPU,HL=(.48,.08,.05),HR=(-.46,-.06,.26),hp=-.2,FL=(.17,-.10,.34),FR=(-.17,.24,.24)),'o'),(17.6,V_(ZPU,HL=(.48,.10,-.12),HR=(-.44,-.14,.08))),(18.4,V_(ZPU,HL=(.46,.10,-.20),HR=(-.46,-.18,.10),bend=.16,FL=(.17,-.24,.36),FR=(-.17,-.20,.28)))])
    cp_=pk(t,[(16.2,V_(CPU,HR=(-.42,-.20,-.24))),(17.0,V_(CPU,bend=.24,HL=(.30,-.26,-.20),HR=(-.46,-.18,-.10)),'o'),(18.4,V_(CPU,bend=.10,hy=-.36,HR=(-.42,-.18,-.26)))])
    cp_,zp_=strd(cp_,zp_)
    if t>=16.34:pair(t,S,M,T,cp_,zp_,wind=(.03,.03,.30*w+.03),grav=(0,.15,-.35+1.2*w),flo=1.-w*.5,yz=.0,gap=.22,op=.22)
    def fx(GC,GZ,S):
        if t>=16.34:pairchain(M,T,GC['L']['cuff'])
        if a>=0:
            bubcol(t,16.4,SURF-.05,max(2.9,T[2]+.1),.72,150,3,1.3,(.03,.17));bubcol(t,16.4,SURF-.05,max(2.7,T[2]-.6),.50,120,4,1.5,(.02,.09))
            rise(T+A([0,0,-.5]),t,16.42,60,(.012,.07),(.5,.3,.5),(.5,1.5),(0,0,-3.2),2.6,2.4,5,.06,.2);c=A([.05,0,SURF-.10])
            for k,(R_,l) in enumerate(((3.0,.9),(2.0,1.2))):
                b=(t-16.4-k*.12)/l
                if 0<=b<1:e=1-(1-b)**2.;[arcband(c+A([0,0,-.02]),A([1.,0,0]),A([0,1.,0]),R_*e,g,g+1.7,.42*(1-b),WH,24) for g in(0,2.1,4.2)]
            if a<.6:e=1-(1-a/.6)**2;q=np.random.RandomState(2);n=26;g=q.uniform(0,6.28,n);D=np.stack([np.cos(g)*.55,np.sin(g)*.55,-np.ones(n)],1);D/=np.linalg.norm(D,axis=1)[:,None];darts(c+np.stack([np.cos(g),np.sin(g),0*g],1)*.75*e,D,(3.0*e*q.uniform(.5,1,n)*(1-a/.6)**.5)+.01,.13*(1-a/.6)+.002,WH,1.,0,.25)
            if a<.35:lines(t,(0,0,-1),(0,0,1),50,a=.9*(1-a/.35),seed=6,deep=.2)
        if t>17.2:rise(GZ['hc']+GZ['HM']@A([0,-.13,-.07]),t,17.25,12,(.010,.035),(.02,.02,.02),(.6,1.1),(0,-.3,.2),2.,1.8,8,.04,.05)
    S['fx']=fx
SHOTS+=[(10.8,s7),(12.6,s8),(14.0,s9),(16.2,s10)]
FK['C']+=[(10.8,'strain'),(11.0,'grin'),(12.25,'grin'),(12.45,'angry'),(14.0,'angry'),(14.6,'strain'),(15.0,'grin'),(16.2,'strain'),(17.2,'focus'),(17.9,'smirk')]
FK['Z']+=[(10.8,'shock'),(11.5,'strain'),(12.1,'shock'),(14.0,'shock'),(14.45,'yell'),(14.9,'strain'),(15.2,'yell'),(15.7,'shock'),(16.2,'strain'),(17.1,'shock'),(17.9,'strain')]
# ================================================================ under water
WW=lambda t,k=1.:dict(wind=(.02*k*math.sin(t*1.1),.02,.015*k*math.sin(t*1.4+1)),grav=(.10*math.sin(t*.9),.10,-.45+.25*math.sin(t*.7+2)),flo=1.)
SWM=P(hip=(0,0,0),hyaw=.05,bend=.14,twist=.05,hp=-.10,hy=-.10,FL=(.18,-.16,.18),FR=(-.17,.14,.22),fpL=.7,fpR=1.0,fyL=.15,fyR=-.2,knL=(.3,-1,.1),knR=(-.3,-1,0),HL=(.42,-.16,-.20),HR=(-.42,-.12,-.22),fL=(.3,-.7,.1),fR=(-.3,-.7,.1),nL=(-.2,-.3,-.9),nR=(.2,-.3,-.9),kL='relax',kR='relax',eL=(1.,.5,-.1),eR=(-1.,.5,-.1),cen=1.0)
def bobm(p,t,k=1.,ph=0.):   # everything keeps drifting in the water
    p=dict(p);a,b=math.sin(clock(t)*2.1+ph),math.cos(clock(t)*1.7+ph);p['FL']=p['FL']+A([0,.035*a,.02*b])*k;p['FR']=p['FR']+A([0,-.035*a,.02*a])*k;p['HL']=p['HL']+A([.01*a,.015*b,.025*a])*k;p['HR']=p['HR']+A([-.01*b,.015*a,.025*b])*k;p['bend']=p['bend']+.02*a*k;return p
def slack(cu,t,L=1.2,dx=.2,seed=0.):   # loose chain hanging in the water
    n=9;u=np.linspace(0,1,n);X=np.stack([cu[0]+dx*u+.13*np.sin(u*5.5-clock(t)*2.2+seed)*u,cu[1]-.05*u+.08*np.cos(u*4.5-clock(t)*1.7+seed)*u,cu[2]-L*u*(1-.10*np.sin(clock(t)*1.3+seed))],1);chain(X)
def fizz(c,t,t0,seed=0,s=1.):   # a drowned spark: weak steam puffs, a few dead orange flecks, bubbles
    a=t-t0
    if a<0:return
    if a<.22:sparks(c,t,t0,9,(0,0,1),1.2,(.4*s,1.3*s),.20,seed,.0,.0085*s,(EM,EH,L_('#a65a24')))
    if a<.05:star(c,.085*s,EH,6,.3,.3,1,0,.05,seed)
    for k in range(6):
        b=a-.03-k*.05
        if 0<b<.75:lobes((c+A([.10*math.sin(k*2.4+seed)*b*2,0,.05+.30*b]))[None],.050*s*(1-b/.75)**.7*(.4+.8*min(1,b*5)),None,'st',.95,k+seed)
    rise(c,t,t0+.02,16,(.006,.022),(.04,.04,.04),(.5,1.),(0,0,.5),2.,1.5,seed,.05,.08)
# ================================================================ 11. the dead snap
ZKK=V_(SWM,hip=(0,.10,0),bend=-.10,hpit=-.25,FL=(.10,-.62,.72),FR=(-.18,-.05,.30),fpL=-1.3,fpR=.6,knL=(.2,-.6,1.),HL=(.50,.06,-.02),HR=(-.48,.10,.0),kL=CLW,kR=CLW,hp=-.05,hy=.20)
ZKC=V_(ZKK,FL=(.02,-.26,.78),hpit=.05,bend=.30)
ZDS=V_(SWM,hip=(0,-.03,0),bend=.16,twist=.0,hy=.10,hp=.02,HL=(.17,-.46,.06),HR=(-.13,-.46,.10),fL=(-.05,-.70,.72),fR=(.08,-.65,.76),nL=(-.95,-.05,.25),nR=(.95,-.05,.25),kL=SNR,kR=SNR,eL=(.9,.3,-.5),eR=(-.9,.3,-.5),FL=(.17,.10,.16),FR=(-.17,-.12,.24))
ZDW=V_(ZDS,HL=(.30,-.22,.06),HR=(-.28,-.20,.08),bend=.04,hp=-.05)
ZLK=V_(ZDS,HL=(.22,-.32,-.10),HR=(-.20,-.32,-.04),fL=(-.25,-.35,.9),fR=(.25,-.35,.9),nL=(-.2,.95,.2),nR=(.2,.95,.2),kL=RLX,kR=RLX,bend=.24,hp=.24,hy=.12)
CBW=V_(SWM,hip=(0,.06,0),bend=.46,twist=-.06,hp=-.22,hy=-.06,HL=(-.02,-.44,.10),HR=(.02,-.265,.05),fL=(-.30,-.10,1.),fR=(.30,-.10,1.),nL=(.1,1.,.1),nR=(-.1,1.,.1),kL='fist',kR='fist',eL=(1.,-.1,-.7),eR=(-1.,-.1,-.7),FL=(.18,-.34,.30),FR=(-.17,-.06,.34))
def s11(t,S):
    S['cam']=kc(t,[(18.4,((.02,0,2.12),5.0,.02,-.02,42)),(19.6,((.03,0,2.05),5.0,.0,-.02,41)),(21.0,((.05,0,2.02),4.85,-.04,-.01,41))]);S['roll']=float(kf(t,[(18.4,-3.),(21.,2.)]))
    cx,cz=kf(t,[(18.4,(-.24,1.92)),(18.66,(-.28,1.92)),(18.92,(-.62,1.84),'o'),(21.0,(-.58,1.72))]);zx,zz=kf(t,[(18.4,(.24,1.72)),(18.66,(.26,1.74)),(18.95,(.60,1.92),'o'),(19.7,(.62,1.76)),(19.80,(.68,1.76),'o'),(21.0,(.66,1.70))])
    cp_=pk(t,[(18.4,V_(CPU,bend=.10,hy=-.36,HR=(-.42,-.18,-.26))),(18.66,V_(CPU,hy=-.3,HR=(-.42,-.18,-.24))),(18.82,V_(SWM,hip=(0,.12,0),bend=.52,HL=(.40,-.40,-.02),HR=(-.40,-.38,.0),FL=(.18,-.34,.30),FR=(-.17,-.28,.24),hp=-.3),'i'),(19.22,V_(SWM,hy=-.20,HL=(.40,-.22,-.16),HR=(-.36,-.20,-.24))),(19.50,CBW,'i'),(19.74,V_(CBW,bend=.56,hp=-.34)),(20.02,CBW),(20.24,V_(CBW,HL=(.08,-.36,-.08),HR=(-.10,-.30,-.12),hp=.0,bend=.22,hr=.10)),(20.52,V_(SWM,hy=-.30,hp=.06,hr=.18,HL=(.34,-.26,-.20),HR=(-.32,-.20,-.24),bend=.02,twist=-.10,side=-.06)),(21.0,V_(SWM,hy=-.34,hr=.14,HL=(.24,-.36,-.08),HR=(-.30,-.06,-.40),bend=.14,twist=-.22))])
    sp=2*pi*sm(t,18.92,19.42);zp_=pk(t,[(18.4,V_(ZPU,HL=(.46,.10,-.20),HR=(-.46,-.18,.10),bend=.16,FL=(.17,-.24,.36),FR=(-.17,-.20,.28))),(18.62,V_(ZKC,HR=(-.50,.02,.06)),'s'),(18.76,ZKK,'i'),(18.95,V_(ZKK,FL=(.12,-.46,.50))),(19.18,V_(SWM,HL=(.16,-.20,-.20),HR=(-.16,-.20,-.20),kL=FS,kR=FS)),(19.52,ZDW,'o'),(19.64,V_(ZDW,HL=(.34,-.14,.10),HR=(-.32,-.12,.12))),(19.70,ZDS,'i'),(19.76,V_(ZDS,kL=SNP,kR=SNP),'l'),(20.05,V_(ZDS,kL=SNP,kR=SNP,HL=(.18,-.43,.04),HR=(-.15,-.43,.08))),(20.40,ZLK),(21.0,V_(ZLK,hp=.30,hr=-.08))])
    cp_,zp_=strd(cp_,zp_,1-sm(t,18.60,18.80));roll=float(kf(t,[(18.4,.42),(18.7,.30),(19.0,.55,'o'),(19.5,.0),(21,.05)]));S['C']=fig(bobm(cp_,t),t,(cx,.03,cz-1.0+.03*math.sin(t*1.6)),RZ(RY_-.35)@RX(-.10-.16*sm(t,18.7,18.9)*(1-sm(t,19.1,19.9))),**WW(t));S['Z']=fig(bobm(zp_,t,.7,2.),t,(zx,-.02,zz-1.02+.03*math.sin(t*1.4+2)),RZ(LY_+.42+sp)@RX(roll*.4),**WW(t))
    if t<18.6:u=1-sm(t,18.45,18.6);S['C']['xf']=(S['C']['xf'][0],S['C']['xf'][1]+A([0,0,.0]))
    def fx(GC,GZ,S):
        cu=GC['L']['cuff'];sl=sm(t,18.55,19.15)
        if sl<1:   # the loops open, sink and trail back to the cuff
            n=44;c=A([(GC['hip'][0]+GZ['hip'][0])/2*(1-sl)+(cx+.15)*sl,0,GC['hip'][2]+.08-.95*sl**1.4]);Q=A([RY(-.30*(1-sl)-.5*sl)@A(q)*A([1+.10*sl,1+.2*sl,1+7*sl])+c for q in LOOP(n,pi*.5,1.72,.40+.10*min(1,sl*3)*(1-sl)-.18*sl,.25-.08*sl)]);chain(np.vstack([smooth([cu,(cu+Q[0])/2+A([0,.06,0]),Q[0]],16),Q[1:]]),True,1.,sm_=False)
        else:slack(cu,t,1.35-.35*sm(t,20.2,21.),.30)
        if 18.72<t<19.1:rise(A([cx+.2,-.05,cz+.15]),t,18.76,24,(.008,.03),(.1,.1,.1),(.4,1.),(-1.2,0,.2),3.,1.4,3,.05,.15);ring(A([cx+.16,-.05,cz+.1]),t,18.76,.5,(-1,-.5,.1),.24,.03,WH)
        for k,L in enumerate('LR'):fizz(GZ[L]['spark'],t,19.74+.03*k,k*5+1,1.15)
        for k,L in enumerate('LR'):   # knuckle vents cough their last steam
            if 19.78<t<20.7:h=GZ[L];d=nz(h['h']-h['el']);[lobes((h['h']+d*.05+A([.03*k_,0,.06+.34*b_]))[None],.036*(1-b_/.6)**.7*min(1,b_*6+.1),None,'st',.92,k_) for k_ in range(4) for b_ in [t-19.85-k_*.13-.04*k] if 0<b_<.6]
        if t>18.7:rise(GC['hc']+GC['HM']@A([0,-.14,-.07]),t,19.2,10,(.008,.024),(.02,.02,.02),(.5,.9),(0,-.2,.2),2.,1.8,4,.04,.05)
        if t<19.0:rise(A([zx,0,zz]),t,18.92,30,(.008,.035),(.25,.2,.4),(.4,1.),(.2,0,.3),2.,1.5,8,.06,.16)
    S['fx']=fx
# ================================================================ 12. the knee
ZSH=V_(ZLK,HL=(.40,-.27,-.17),fL=(-.10,-.12,1.),nL=(.15,.97,.1),kL=(.5,.45,.5,.7,.2),HR=(-.30,-.14,-.26),hp=.08,hy=.02,bend=.12,twist=-.06)
CKN_=P(hip=(0,-.12,.06),hpit=-.34,bend=-.04,twist=-.20,hyaw=.28,hp=.04,hy=-.30,FR=(-.12,-.24,.56),fpR=1.15,fyR=0.,knR=(-.05,-1.,.55),FL=(.16,.26,.16),fpL=1.25,fyL=.1,knL=(.2,-1,-.2),HL=(.42,.06,-.14),HR=(-.44,.04,-.06),kL='fist',kR='fist',fL=(.0,-.6,.6),fR=(.0,-.6,.6),eL=(.8,.9,-.1),eR=(-.8,.9,-.1),cen=1.0)
CKW=V_(CKN_,hip=(0,.06,0),hpit=.24,bend=.28,hyaw=-.10,FR=(-.14,.30,.30),fpR=1.1,knR=(-.1,-1,0),HL=(.24,-.34,.02),HR=(-.36,.04,-.10))
ZFD=P(hip=(0,.30,0),hpit=.22,bend=1.05,twist=.05,hp=-.52,hy=.16,FL=(.17,-.46,.34),FR=(-.17,-.36,.22),fpL=.2,fpR=.4,knL=(.3,-1,.1),knR=(-.3,-1,0),HL=(.32,-.46,-.02),HR=(-.32,-.44,.04),fL=(.2,-.9,.1),fR=(-.2,-.9,.1),kL=CLW,kR=CLW,eL=(1.,.0,.2),eR=(-1.,.0,.2),cen=1.02)
def at_(p,w,L,key,tgt,k=1.):   # slide the whole figure so that this joint lands on tgt
    if k>0:b=wb(w,p);v=(A(tgt,float)-b[L][key])*k;Rm,Tm=p['xf'];p['xf']=(Rm,Tm+v)
    return p
def s12(t,S):
    S['cam']=kc(t,[(21.0,((.56,0,2.26),3.7,-.34,-.02,29)),(21.7,((.55,0,2.28),3.4,-.32,-.02,29)),(22.12,((.34,0,2.16),4.2,-.10,-.02,35)),(22.2,((.40,0,2.12),4.3,-.06,-.02,35),'o'),(23.2,((.62,0,1.98),4.3,-.04,-.02,35))]);S['roll']=float(kf(t,[(21.,2.),(22.2,-6.,'s'),(23.2,-4.)]));S['light']=dict(sh=2.6)
    zx=float(kf(t,[(21.0,.62),(22.2,.60),(22.45,.92,'o'),(23.2,1.10)]))
    zp_=pk(t,[(21.0,ZSH),(21.62,V_(ZSH,hr=-.06)),(21.95,V_(ZSH,hy=-.12,hp=.02,HL=(.38,-.22,-.14))),(22.12,V_(ZSH,hy=-.2,hp=-.04,HL=(.36,-.22,-.10),HR=(-.36,-.20,-.10))),(22.28,ZFD,'i'),(23.2,V_(ZFD,bend=.80,hp=-.40,HL=(.40,-.36,.06),HR=(-.40,-.34,.10)))])
    S['Z']=fig(bobm(zp_,t,.6,2.),t,(zx,0,.70+.02*math.sin(t*2)),RZ(LY_+.50),**{**WW(t),'wind':(-.10*pulse(t,22.2,3.),.02,.02)})
    b=wb('Z',S['Z']);aim_=b['pt'][1]+b['CM']@A([.0,-.135,.0]) if t<22.2 else wb_hit(t)
    if t>=21.55:
        cp_=pk(t,[(21.5,CKW),(22.04,CKW),(22.2,CKN_,'i'),(22.34,CKN_),(23.2,V_(CKN_,FR=(-.14,-.12,.40),hpit=-.20,HL=(.40,.0,-.10),HR=(-.40,.02,-.06)))]);u=t-22.2;x=float(kf(t,[(21.55,-2.6),(22.2,0.,'a'),(22.36,.06,'o'),(23.2,-.16)]));p=fig(bobm(cp_,t,.5),t,(0,.02,.8),RZ(RY_-.30),**{**WW(t),'wind':(-.40*(t<22.25)-.05,.02,.05)});tg=A([.60-.125*math.cos(.5),-.05,1.86]);at_(p,'C','R','kn',tg+A([x,0,0]));S['C']=p
    def fx(GC,GZ,S):
        if t<22.0:
            for k in range(3):
                b_=t-21.12-k*.24;v=GZ['L']['tip'] if k%2 else GZ['L']['palm']
                if 0<b_<.8:bubs((v+A([.02*math.sin(b_*9),-.03,.42*b_]))[None],.012+.004*k,.04)
        if GC is not None:slack(GC['L']['cuff'],t,1.0,-.45 if t<22.3 else .1)
        c=A([.50,-.10,1.92])
        if 21.7<t<22.2:rise(A([-.6+1.*sm(t,21.8,22.2),-.02,2.2]),t,21.72,44,(.008,.04),(.8,.2,.5),(.1,.3),(-1.0,0,0),2.,1.2,7,.02,.16);lines(t,(1,0,0),c,44,a=.8*sm(t,21.7,21.95),seed=3,deep=.15)
        impact(c,t,22.2,.72,(1,0,.1),4,True)
        for k,(R_,l) in enumerate(((1.25,.50),(1.75,.62),(.85,.36))):   # pressurised shock ring: crisp cyan-white arcs
            a=(t-22.2-k*.045)/l
            if 0<=a<1:N=nz(A([.80,-.60,.08]));X=nz(np.cross(N,A([.05,.1,1.])));Y=np.cross(N,X);e=.15+.85*(1-(1-a)**2.4);w=.20*R_*(1-a)**.8;q=c+A([.9*a,0,0]);[(arcband(q,X,Y,R_*e,g,g+1.75,w*1.4,CYA,z=0.),arcband(q,X,Y,R_*e,g+.04,g+1.71,w,WH,z=.006)) for g in(.2+k,2.3+k,4.4+k)]
        rise(c+A([.1,0,.1]),t,22.21,70,(.008,.055),(.15,.15,.2),(.4,1.3),(2.6,0,.4),3.,1.8,5,.05,.13)
        if t>22.24:rise(GZ['hc']+GZ['HM']@A([0,-.14,-.08]),t,22.26,34,(.010,.045),(.02,.02,.02),(.6,1.4),(-1.0,-.5,.2),3.4,1.6,6,.05,.04)
        if 22.2<=t<22.6:lines(t,(1,0,0),c,50,a=.95*(1-(t-22.2)/.4),seed=9,deep=.35)
    S['fx']=fx
# ================================================================ 13. into the piling
ZLP=P(hip=(0,.12,0),hpit=.05,bend=.10,twist=-.05,hp=-.50,hy=.20,hr=.10,FL=(.19,-.34,.18),FR=(-.18,-.22,.06),fpL=.3,fpR=.5,knL=(.4,-1,.1),knR=(-.4,-1,0),HL=(.46,-.02,.02),HR=(-.46,-.04,.10),fL=(.4,-.5,.2),fR=(-.4,-.5,.3),nL=(-.3,-.9,0),nR=(.3,-.9,0),kL=RLX,kR=RLX,eL=(.9,.6,.2),eR=(-.9,.6,.2),cen=1.02)
CTP=P(hip=(0,0,0),hpit=.0,bend=-.12,twist=.10,hp=-.85,hy=-.15,FL=(.12,.10,.04),FR=(-.12,.02,.10),fpL=1.3,fpR=1.3,knL=(.2,-1,0),knR=(-.2,-1,0),HL=(.08,-.20,.48),HR=(-.10,-.24,.30),fL=(0,-.2,1.),fR=(0,-.2,1.),nL=(-1.,0,0),nR=(1.,0,0),kL='fist',kR='fist',eL=(1.,.1,-.1),eR=(-1.,.1,-.1),cen=1.0)
HKP=A([PR-.36,-.36,3.10])
def s13(t,S):
    S['crk']=t>=23.55;S['cam']=((.95,-4.9,.42),(1.42,0,1.95),42);S['roll']=3.;S['light']=dict(sh=3.6);S['shk']=1.2
    zx,zz=kf(t,[(23.2,(.35,1.02)),(23.55,(2.03,1.04),'l'),(23.72,(1.96,1.02),'o'),(25.0,(2.02,.90)),(25.8,(2.04,.92))])
    zp_=pk(t,[(23.2,V_(ZFD,bend=.80,hp=-.40,HL=(.40,-.36,.06),HR=(-.40,-.34,.10))),(23.50,V_(ZFD,bend=.95)),(23.66,V_(ZLP,bend=-.10,hp=-.95,HL=(.54,.02,.20),HR=(-.54,.02,.28)),'o'),(24.1,ZLP),(24.7,V_(ZLP,bend=.30,hp=.10,hr=-.05)),(24.95,V_(ZLP,bend=.20,hp=.02,hy=.05,HL=(.38,-.26,-.22),HR=(-.36,-.28,-.16),kL=CLW,kR=CLW)),(25.36,V_(ZLP,bend=.05,hp=-.10,HL=(.26,-.40,.10),HR=(-.26,-.40,.12),kL=HOP,kR=HOP)),(25.50,V_(ZLP,bend=.40,hp=-.45),'i'),(25.8,V_(ZLP,bend=.40,hp=-.45))])
    S['Z']=fig(bobm(zp_,t,.5,2.),t,(zx,0,zz),RZ(LY_+.45)@RX(.25*(1-sm(t,23.5,23.8))),**{**WW(t),'wind':(-.35*(t<23.55),.02,.03)})
    if t>=24.66:
        x=float(kf(t,[(24.66,-1.3),(24.98,.42,'o'),(25.12,.50),(25.45,1.36,'a'),(25.60,1.24,'o'),(25.8,1.30)]));u=nz(A([1.,-.02,.10]));p=fig(V_(CTP,hy=-.55),t,(x,-.06,2.12-.08*sm(t,24.9,25.4)),basis(u,A([.10,-.88,-.42]))@RZ(1.2*sm(t,24.8,25.6)*0),wind=(-.55,.02,.02),c=(0,0,1.45),grav=(0,0,-.3),flo=1.);S['C']=p
    def fx(GC,GZ,S):
        c=A([PR-PRd-.02,-.10,1.96])
        impact(c,t,23.55,.80,(-1,0,0),8,True);a=t-23.55
        if a>=0:
            for q in(CONC,CONC2):C.fr.add(move(q.mesh((1-math.exp(-2.4*a))/2.4*1.2+.10*a),T=(0,0,-.16*a*a-.10*a)))
            puffd(c+A([0,.1,-.1]),t,23.55,9,.10,.8,1.2,.5,(-.5,0,.1),5,'sd',0.);puffd(A([2.0,.5,.10]),t,23.62,20,.17,1.5,1.5,.8,(-.1,0,.12),6,'sd',0.);rise(c,t,23.56,70,(.010,.06),(.2,.25,.5),(.5,1.4),(-1.6,0,.3),2.4,2.,7,.05,.15);ring(c,t,23.55,1.05,(1,-.5,.1),.26,.06)
            if a<.35:lines(t,(-1,0,0),c,50,a=.9*(1-a/.35),seed=9,deep=.3)
        else:rise(A([zx-.3,0,zz+1.1]),t,23.22,50,(.010,.05),(.5,.25,.4),(.2,.6),(-1.4,0,0),2.,1.,4,.03,.16);lines(t,(1,0,0),c,46,a=.8,seed=2,deep=.1)
        # the hook flies in from the left, bites the steel ring, then he comes along the chain
        if t>=24.14:
            u=ei(t,24.14,24.50,1.4);st=A([-1.7,-.12,2.75]);tip=st+(HKP+A([0,-.05,-.06])-st)*u+A([0,0,.28*math.sin(pi*u)*(1-u*.3)])
            if t<24.66:g=A([-1.7,-.12,2.75]);n=12;v=np.linspace(0,1,n);X=g+(tip-g)*v[:,None]+A([0,0,1.])*(.10*np.sin(v*9-t*30)*np.sin(pi*v)*(1-sm(t,24.46,24.58)))[:,None];chain(X)
            else:h1,h2=GC['L']['palm'],GC['L']['cuff'];chain(taut(h2,tip));X=np.array([GC['hip']+A([-.2,0,.0]),GC['hip']+A([-.6,.0,.05*math.sin(t*30)]),GC['hip']+A([-1.0,.02,-.04])]);chain(np.vstack([[h2+A([-.05,0,0])],X]))
            if t<24.50:rise(tip,t,24.16,20,(.006,.02),(.06,.05,.05),(.3,.6),(-1.,0,0),2.,.8,3,.02,.1)
            impact(tip,t,24.50,.30,(1,0,0),2);sparks(tip,t,24.5,12,(-1,0,.4),1.,(.8,2.),.25,3,.5,.009,(WH,CYL))
        if GC is not None:
            lines(t,(1,0,0),A([1.8,0,2.]),50,a=.85*sm(t,24.66,24.8),seed=5,deep=.15);k_=np.linspace(0,1,46);q=np.random.RandomState(3);xb=GC['hip'][0]-.3-2.2*q.random(46)**1.2;bubs(np.stack([xb,-.06+q.normal(0,.16,46),GC['hip'][2]+q.normal(0,.16,46)+.05*np.sin(t*20+q.random(46)*6)],1),.010+.045*q.random(46)**2,.16)
            for e in(-.16,.05,.22):X=np.stack([np.linspace(GC['hc'][0]-.4,GC['hc'][0]-2.4,14),np.full(14,-.1+e*.3),GC['hc'][2]+e+.03*np.sin(np.linspace(0,9,14)-t*30)],1);fx_ribbon(X,.020*np.sin(np.linspace(.1,pi,14)),WH,.95)
            impact(A([1.86,-.12,2.05]),t,25.45,.60,(1,0,0),6,True)
    S['fx']=fx
CONC=Chunks(38,91,lambda q,n:A([PR-PRd-.03,0,1.95])+q.normal(0,1,(n,3))*A([.03,.16,.28]),lambda q,n,p:q.normal(0,.9,(n,3))+A([-2.2,-.3,.5]),(.03,.17),'rub',.55,None,.8,(1,.8,.7),(1.,4.));CONC2=Chunks(24,92,lambda q,n:A([PR-PRd-.03,0,1.95])+q.normal(0,1,(n,3))*A([.03,.16,.28]),lambda q,n,p:q.normal(0,1.2,(n,3))+A([-1.6,-.3,.7]),(.02,.10),'rub2',.5,None,.7,(1,.8,.7),(1.,5.))
SHOTS+=[(18.4,s11),(21.0,s12),(23.2,s13)]
def wb_hit(t):return A([.5,-.1,1.9])
FK['C']+=[(18.4,'smirk'),(18.76,'strain'),(19.3,'angry'),(19.50,'strain'),(20.24,'focus'),(20.52,'smirk'),(20.75,'grin'),(21.55,'angry'),(22.2,'yell'),(22.6,'grin'),(24.6,'angry'),(25.3,'yell')]
FK['Z']+=[(18.4,'strain'),(18.76,'yell'),(19.2,'angry'),(19.70,'yell'),(19.9,'shock'),(20.35,'shock',(.0,1.)),(21.0,'shock',(-.55,.35)),(21.80,'dread',(-1.2,.0)),(22.2,'strain'),(23.2,'strain'),(23.55,'shock'),(23.85,'strain'),(24.7,'angry'),(25.05,'shock')]
# ================================================================ 14. graze, grab, last charge
CGU=V_(GD,hip=(0,-.02,-.06),hyaw=0.,twist=-.20,bend=.20,hp=-.06,hy=-.30,FL=(.17,.06,.20),FR=(-.17,.16,.30),fpL=.8,fpR=1.0,fyR=-.2,knL=(.3,-1,.1),knR=(-.3,-1,.1),HL=(.20,-.36,-.06),HR=(-.24,-.24,-.10),cen=1.0)
CGZ=V_(CGU,twist=.36,side=.12,bend=.02,hip=(0,.08,-.04),hy=.75,hr=.26,hp=-.22,HL=(.30,-.26,-.10),HR=(-.34,-.12,-.06))
ZHW=V_(ZLP,hpit=-.05,bend=.10,twist=-.62,hyaw=-.2,hp=-.02,hy=.62,hr=0.,HR=(-.46,.14,.10),fR=(-.4,.2,.9),nR=(.6,-.7,0),kR=FS,HL=(.22,-.34,-.06),kL=CLW,FL=(.18,-.10,.14),FR=(-.18,.10,.22),fpL=.8,fpR=1.,eR=(-1.,.4,.2))
ZHH=V_(ZHW,twist=.56,hyaw=.25,hy=-.42,HR=(.02,-.50,.06),fR=(.55,-.80,.10),nR=(.75,.5,-.1),HL=(.34,-.10,-.16),eR=(-1.,-.1,.2))
ZHF=V_(ZHH,twist=.86,HR=(.22,-.42,.0),fR=(.9,-.3,.1))
ZGB=V_(ZHW,twist=.10,hyaw=.10,hy=.22,hp=.10,HL=(.06,-.48,-.04),fL=(-.1,-.9,.4),nL=(-.5,-.3,-.8),kL=(2.6,2.7,2.8,2.9,.6),HR=(-.26,-.20,.12),fR=(.10,-.25,1.),nR=(.90,.35,.1),kR=SNR,eR=(-.9,.6,-.5),eL=(.9,.2,-.6),bend=.18)
def s14(t,S):
    S['crk']=True;S['cam']=kc(t,[(25.8,((1.72,0,2.10),4.5,-.14,-.03,41)),(26.3,((1.72,0,2.12),4.3,-.12,-.03,41)),(26.40,((1.62,0,2.14),4.1,-.12,-.03,41),'o'),(26.9,((1.70,0,2.24),3.9,-.16,-.02,39)),(28.4,((1.74,0,2.34),3.4,-.20,-.02,36))]);S['roll']=float(kf(t,[(25.8,3.),(26.4,-4.,'o'),(28.4,-2.)]));S['light']=dict(sh=2.8)
    cx=float(kf(t,[(25.8,1.36),(26.30,1.40),(26.55,1.22,'o'),(27.0,1.40),(28.4,1.42)]));zx=float(kf(t,[(25.8,2.04),(26.2,2.02),(26.42,1.92,'o'),(28.4,2.0)]))
    cp_=pk(t,[(25.8,V_(CGU,bend=.34)),(26.22,CGU),(26.335,V_(CGU,bend=.28,hy=-.1)),(26.44,CGZ,'o'),(26.85,V_(CGZ,hy=.35,hr=.12)),(27.15,V_(CGU,bend=.10,hp=-.14)),(28.4,V_(CGU,bend=.16,hp=-.10))]);S['C']=fig(bobm(cp_,t,.6),t,(cx,-.02,.98+.02*math.sin(t*2)),RZ(RY_-.38),**{**WW(t),'wind':(-.30*pulse(t,26.36,4),.02,.02)})
    zp_=pk(t,[(25.8,V_(ZLP,bend=.40,hp=-.45)),(26.12,ZHW,'s'),(26.22,ZHW),(26.35,ZHH,'i'),(26.45,ZHF,'o'),(26.72,V_(ZGB,HL=(.10,-.40,.0),HR=(-.30,-.28,.02),twist=.4)),(26.90,ZGB,'o'),(28.4,ZGB)]);tr=sm(t,27.0,27.6);zp_=dict(zp_);zp_['HR']=zp_['HR']+A([.006*math.sin(t*83),.004*math.sin(t*97),.007*math.sin(t*71)])*tr
    S['Z']=fig(bobm(zp_,t,.4,2.),t,(zx,.04,.94+.02*math.sin(t*1.8)),RZ(LY_+.46),**{**WW(t),'wind':(.22*pulse(t,26.35,4),.02,.02)});b=wb('C',S['C'])
    if t>26.8:   # a tug of war on his collar: they pull each other back and forth
        e_=sm(t,26.8,27.1);y_=math.sin((t-26.8)*10.5)*e_*(1-.35*sm(t,27.8,28.4));ln_=sm(t,27.45,27.75)
        for n_,k_ in(('C',1.),('Z',.8)):q_=S[n_];Rm,Tm=q_['xf'];q_['xf']=(RY(.085*y_+.06*ln_*(n_=='C'))@Rm,Tm+A([.075*y_*k_+(.05*ln_ if n_=='C' else .0),0,.02*abs(y_)]));q_['bend']=q_['bend']+(-.13 if n_=='C' else .13)*y_;q_['twist']=q_['twist']+.12*y_;q_['hp']=q_['hp']+.08*y_;q_['hr']=q_['hr']+.06*y_;kk=math.sin((t-26.8)*13.+(n_=='Z'))*e_;q_['FL']=A(q_['FL'],float)+A([0,.12*kk,.05*kk]);q_['FR']=A(q_['FR'],float)+A([0,-.12*kk,.05*kk])
        b=wb('C',S['C'])
    if t>=26.62:g=b['ch']+b['CM']@A([-.085,-.115,-.01]);w=sm(t,26.62,26.80);z0=wb('Z',S['Z'])['L']['h'];reach(S['Z'],'L',z0*(1-w)+(g+A([.105,-.02,.02]))*w);aim(S['Z'],'L',(-.9,.05,-.15),(-.1,.2,-1.))
    if t<26.5:   # the brass skims his cheek, never goes through it
        w=sm(t,26.27,26.35)*(1-sm(t,26.37,26.48));ck=b['hc']+A([.16,-.17,-.03]);
        if w>0:z0=wb('Z',S['Z'])['R']['h'];reach(S['Z'],'R',z0*(1-w)+(ck+A([.09,-.02,0]))*w)
    def fx(GC,GZ,S):
        slack(GC['L']['cuff'],t,1.0,-.25);c=GC['hc']+A([.12,-.17,-.03])
        impact(c,t,26.35,.38,(-1,0,.1),4,True)
        if 26.27<t<26.75:   # sharp streak of bubbles across the cheek
            u=(t-26.27)/.20;X=np.stack([np.linspace(.62,-.62,24),-.16-.10*np.sin(np.linspace(0,pi,24)),.07*np.sin(np.linspace(0,pi,24))],1)+A([1.52,0,GC['hc'][2]*0+2.52]);n=int(24*min(1,u));k=max(0.,1-(t-26.40)/.30) if t>26.40 else 1.
            if n>3 and k>0:fx_ribbon(X[:n],.055*np.sin(np.linspace(.05,pi*.9,n))*k,CYA);fx_ribbon(X[:n]+A([0,-.01,0]),.034*np.sin(np.linspace(.05,pi*.9,n))*k,WH)
        rise(c+A([-.1,0,.0]),t,26.33,34,(.008,.036),(.12,.05,.05),(.4,1.),(-2.6,0,.2),3.4,1.4,6,.04,.05)
        if t>27.0:   # brass straining: tiny ticks round the pressed fingers
            h=GZ['R']['spark'];n_=view(h);b_=int(t*20);q=np.random.RandomState(b_)
            for k in range(3):g=q.uniform(0,6.28);D=C.cam['R'][:,0]*math.cos(g)+C.cam['R'][:,1]*math.sin(g);darts((h+n_*.05+D*.075)[None],D,.05,.007,INKC,.9,0,.4)
            for k in range(8):
                a=t-27.2-k*.17
                if 0<a<1.1:bubs((GZ['R']['h']+A([.05*math.sin(k*2.),-.05,.05+.40*a]))[None],.007+.003*(k%3),.05)
        if 26.35<=t<26.6:lines(t,(-1,0,0),c,40,a=.8*(1-(t-26.35)/.25),seed=5,deep=.15)
    S['fx']=fx
# ================================================================ 15. boots locked
CSQ=P(hip=(0,.05,-.44),hyaw=-.18,hpit=.10,bend=.52,twist=-.42,side=.06,hp=-.52,hy=.10,FL=(.22,-.26,0),FR=(-.22,.24,0),fyL=.20,fyR=-.60,fpL=0.,fpR=0.,knL=(.55,-1,.1),knR=(-.75,-.8,.1),HL=(.20,-.34,-.06),HR=(-.34,-.02,-.30),fL=(-.2,-.7,.5),fR=(.10,-.80,.15),nL=(-.9,.1,-.2),nR=(.9,.1,-.2),kL='fist',kR='fist',eL=(.9,.5,-.4),eR=(-.8,.9,.0))
CSQ2=V_(CSQ,hip=(0,.07,-.52),bend=.62,twist=-.58,hp=-.62,HR=(-.40,.10,-.34),HL=(.16,-.36,-.02))
CWR=V_(CSQ,hip=(0,.04,-.30),bend=.30,twist=-.12,hp=-.24,HR=(-.12,-.38,-.10),fR=(.15,-.55,.80),HL=(.14,-.34,-.20),fL=(-.6,-.5,.5))
def fistwrap(G,k,L='R'):   # the chain wound tight round fist and forearm. k: 0..1
    if k<=.02:return None
    g=G[L];H=g['h'];d=nz(g['h']-g['el']);f=nz(g['f']);u=nz(-g['n']-f*(-g['n']@f));v=np.cross(f,u);n=110;s=np.linspace(0,1,n);a=2*pi*4.6*s;c0=H-d*.13;c1=H+f*.105;m=H+f*.0
    Cn=np.where((s<.55)[:,None],c0+(m-c0)*(s/.55)[:,None],m+(c1-m)*((s-.55)/.45)[:,None]);r=np.interp(s,[0,.35,.55,.75,1],[.052,.045,.050,.068,.060]);X=Cn+(np.cos(a)*r)[:,None]*u+(np.sin(a)*r*.92)[:,None]*v;e=max(4,int(n*k));chain(X[:e],False,.80,f,sm_=False);return X[0],X[e-1]
def s15(t,S):
    S['crk']=True;S['cam']=kc(t,[(28.4,((1.42,0,1.95),4.3,-.30,-.22,45)),(29.5,((1.40,0,1.92),4.1,-.28,-.24,45)),(31.2,((1.34,0,1.86),3.6,-.24,-.24,44))]);S['roll']=float(kf(t,[(28.4,-7.),(31.2,-12.)]));S['light']=dict(sh=3.);S['ground']='C' if t>28.9 else ''
    dr=sm(t,28.4,28.92);cp_=pk(t,[(28.4,V_(CGU,bend=.16,hp=-.10,HR=(-.20,-.30,-.10))),(28.92,CWR),(29.34,V_(CWR,HR=(-.16,-.38,-.06),bend=.34)),(29.50,CSQ,'i'),(29.86,CSQ),(30.02,V_(CSQ,hip=(0,.09,-.49),twist=-.52,HR=(-.38,.08,-.30)),'o'),(30.36,V_(CSQ,hip=(0,.08,-.47),twist=-.50,HR=(-.37,.06,-.29))),(30.52,V_(CSQ2,twist=-.64),'o'),(30.84,V_(CSQ2,twist=-.60,HR=(-.39,.09,-.33))),(31.0,V_(CSQ2,hip=(0,.08,-.57),bend=.70,twist=-.74,HR=(-.42,.16,-.36),hp=-.66),'o'),(31.2,V_(CSQ2,hip=(0,.08,-.565),bend=.69,twist=-.72,HR=(-.42,.15,-.36),hp=-.66))]);jt=sm(t,30.0,31.2)*.006;cp_=dict(cp_);cp_['HR']=A(cp_['HR'],float)+A([math.sin(t*79),math.sin(t*91),math.sin(t*67)])*jt;cp_['hip']=A(cp_['hip'],float)+A([0,0,math.sin(t*73)])*jt*.5
    S['C']=fig(cp_,t,(1.30-.02*dr,-.05,(.98)*(1-dr)+BT*dr+(.10*math.sin(pi*dr))),RZ(RY_-.42),**{**WW(t),'wind':(-.02,.02,.10*pulse(t,29.5,4))})
    zp_=V_(ZGB,hpit=.22,bend=.34,hp=.10,hy=.20,HR=(-.27,-.18,.14),FL=(.17,.22,.24),FR=(-.17,.34,.10),fpL=1.1,fpR=1.2);zp_['HR']=zp_['HR']+A([.005*math.sin(t*83),.004*math.sin(t*97),.006*math.sin(t*71)])
    S['Z']=fig(bobm(zp_,t,.5,2.),t,(1.98,.06,float(kf(t,[(28.4,.98),(29.5,1.12),(31.2,1.10)]))),RZ(LY_+.36),**WW(t));b=wb('C',S['C']);g=b['ch']+b['CM']@A([-.075,-.115,.0]);reach(S['Z'],'L',g+A([.10,-.02,.05]));aim(S['Z'],'L',(-.85,.05,-.45),(-.3,.2,-.9))
    def fx(GC,GZ,S):
        k=sm(t,28.62,29.62);cu=GC['L']['cuff'];w=fistwrap(GC,k)
        if w is None:slack(cu,t,1.0,-.1)
        else:
            e=w[0];ln=1.-.55*k;chain([cu,(cu+e)/2+A([-.02,-.06,-.30*ln]),e],False)
            if k<.98:s_=.42*(1-k);chain([w[1],w[1]+A([.05*math.sin(t*20),-.06,-.10-s_*.6]),w[1]+A([.10*math.sin(t*20-1),-.04,-.16-s_*1.5])])
        if 28.62<t<29.62:   # the loose end whirls round the fist
            a=t*22;h=GC['R']['h'];q=np.linspace(a-2.2,a,14);R_=.16;X=h+np.stack([np.cos(q)*.05,np.cos(q)*R_,np.sin(q)*R_],1);fx_ribbon(X,.012*np.linspace(0,1,14),WH,.95)
        if 29.5<=t:
            for k_,L in enumerate('LR'):
                p=GC[L]['sole'];sparks(p,t,29.5,16,(-.4,-.6,1.),.9,(.6,2.0),.6,k_+3,2.,.012,(L_('#b9d2d6'),L_('#7e9aa4')));puffd(p+A([0,-.05,.02]),t,29.5,6,.07,.8,.8,.2,(0,-.1,0),k_+5,'sd',BT);a=eo(t,29.5,29.62)
                for j in range(6):
                    g_=2*pi*j/6+k_;P_=p+A([0,0,.006]);D=A([math.cos(g_),math.sin(g_)*.7,0]);r=(.18+.10*(j%3))*a;poly([P_,P_+D*r*.5+A([D[1],-D[0],0])*.016,P_+D*r,P_+D*r*.5-A([D[1],-D[0],0])*.012],lin('#2f6072'),1.);poly([A([P_[0]+D[0]*.10,-.246,BT-.02*j%.1]),A([P_[0]+D[0]*.10+.02,-.246,BT]),A([P_[0]+D[0]*(.10+r*.2),-.246,BT-.30*a*(.5+.1*j)])],lin('#2f6072'),1.)
            for q_ in(CHP,):C.fr.add(move(q_.mesh((1-math.exp(-2.2*(t-29.5)))/2.2*1.1),T=(0,0,-.10*(t-29.5)**2-.05*(t-29.5))))
        cinch=GC['R']['h']+nz(GC['R']['f'])*.05;impact(cinch,t,29.64,.22,(1,0,0),3,True)
        if t>29.9:   # pressure gathers: bubbles are drawn along his body, thin arcs tighten round the fist
            for k_ in range(3):
                a=((t-29.9)*1.5+k_/3)%1.;R_=.27*(1-a)+.08
                for g_ in(0,2.1,4.2):arcband(cinch,C.cam['R'][:,0],C.cam['R'][:,1],R_,g_+a*2.5+k_,g_+a*2.5+k_+1.1,.020*a*(1-a)*4,WH,16)
            lines(t,(1,0,0),cinch,30,a=.25+.35*sm(t,30.2,31.2),seed=6,deep=.05)
    S['fx']=fx
CHP=Chunks(26,95,lambda q,n:A([1.28,-.10,BT+.02])+q.normal(0,1,(n,3))*A([.22,.12,.01]),lambda q,n,p:q.normal(0,.6,(n,3))+A([-.2,-.7,1.5]),(.02,.075),'rub',.6,None,.8,(1,.8,.6),(1.,5.))
# ================================================================ 16. three bubbles
SN16=(32.42,33.14)
def s16(t,S):
    S['crk']=True;S['cam']=kc(t,[(31.2,((1.655,0,2.18),2.80,-.10,-.02,30)),(32.42,((1.655,0,2.19),2.70,-.10,-.02,30)),(34.2,((1.645,0,2.205),2.50,-.08,-.02,29))]);S['roll']=-3.;S['light']=dict(sh=1.6);S['amb']=.5
    cp_=V_(CSQ,hip=(0,.0,-.20),bend=.20,twist=-.20,hp=-.05,hy=-.36,hr=.06,HR=(-.36,.12,-.36),HL=(.26,-.10,-.42));cp_['bend']+=.012*math.sin(t*3.4);cp_['hr']+=.03*sm(t,33.2,33.6)
    S['C']=fig(cp_,t,(1.30,.10,BT-.02),RZ(RY_-.62),**WW(t))
    k=min(1.,sum(pulse(t,s_,18.) for s_ in SN16)) ;a=max([0.]+[1-abs(t-s_+.10)/.10 for s_ in SN16]);snp=lambda s_:sm(t,s_-.012,s_+.012)*(1-sm(t,s_+.24,s_+.40));u=max(snp(SN16[0]),sm(t,SN16[1]-.012,SN16[1]+.012));kr=tuple(x*(1-u)+y*u for x,y in zip(SNR,SNP))
    zp_=V_(ZGB,hpit=.18,bend=.22,hp=.04,hy=.10,kR=kr,kL=RLX,HL=(.34,-.10,-.42),FL=(.17,.2,.2),FR=(-.17,.3,.1));S['Z']=fig(zp_,t,(1.965-.05*sm(t,31.9,32.4)+.03*sm(t,32.55,32.8)-.06*sm(t,32.85,33.12),.34,.93),RZ(LY_+.66),**WW(t))
    tr=A([.0016*math.sin(t*83),0,.002*math.sin(t*71)]);h=A([1.725,.05,2.17])+tr+A([0,0,-.014*k-.006*max(0,a)]);reach(S['Z'],'R',h);aim(S['Z'],'R',(-.40,-.10,1.),(-.65,-.75,.0));S['Z']['eR']=A([-.5,.1,-1.])
    def fx(GC,GZ,S):
        s_=GZ['R']['spark'];th=GZ['R']['thumb']
        for i,t0 in enumerate(SN16):
            if 0<=t-t0<.10:star(s_,.045*(1-(t-t0)/.11),WH,5,.4,.3,1,0,.06,i);[darts((s_+view(s_)*.05+D*.05)[None],D,.045,.005,INKC,1.,0,.4) for g in(.5,1.6,2.7) for D in[C.cam['R'][:,0]*math.cos(g)+C.cam['R'][:,1]*math.sin(g)]]
        for i,(t0,r,dx) in enumerate(((33.20,.0150,-.012),(33.36,.0205,.014),(33.54,.0130,-.004))):   # bloop, bloop, bloop
            b=t-t0
            if b>0:g=min(1,b/.10);z=.20*b+.02*(1-math.exp(-6*b));bubs((th+view(th)*.05+A([dx+.012*math.sin(b*7+i),0,.012+z]))[None],r*g*(1+.10*math.sin(b*16)*math.exp(-b*3)),.0)
    S['fx']=fx
# ================================================================ 17. total silence
def s17(t,S):
    S['crk']=True;u=(t-34.2)/.4;z=(1.90,0,1.0);zp_=V_(ZGB,hpit=.0,bend=.06,hp=.10+.0*u,hy=.0,twist=0.,hyaw=0.,HL=(.3,-.1,-.45),HR=(-.3,-.1,-.45),kL=RLX,kR=RLX,FL=(.17,.2,.2),FR=(-.17,.3,.1))
    S['Z']=fig(zp_,34.2,z,RZ(LY_+.72),(0,0,0),None,(.05,.10,-.45),.6);b=wb('Z',S['Z']);ey=b['hc']+b['HM']@A([0,-.09,-.012]);F_=-b['HM'][:,1];S['cam']=(ey+nz(F_+A([-.10,-.05,-.10]))*(1.62-.10*u),ey+A([0,0,-.030]),14.5);S['roll']=-2.;S['light']=dict(sh=.6);S['amb']=0;S['shk']=0.;S['top']=True
    cm=camera(*S['cam'],S['roll']);C.cam=cm;tg=ey+F_*.42-cm['R'][:,0]*(.088-.010*u)-cm['R'][:,1]*(.235-.070*sm(u,0,1));cp_=V_(CSQ,HR=(-.16,-.42,.10),fR=(.12,-.30,1.),nR=(.95,.1,0),twist=.1,bend=.1);p=fig(cp_,34.2,(0,0,0),RZ(RY_-.2),(0,0,0),None,(0,0,-1.),.5);bb=wb('C',p);Rm,_=p['xf'];p['xf']=(Rm,tg-bb['R']['h']);S['C']=p
    def fx(GC,GZ,S):fistwrap(GC,1.)
    S['fx']=fx
# ================================================================ 18. the uppercut
CUP=P(hip=(0,-.04,.0),hyaw=.44,hpit=-.08,bend=-.12,twist=.58,side=.12,hp=-.30,hy=-.62,FL=(.16,-.06,.16),FR=(-.15,.30,.02),fpL=.7,fpR=1.15,fyL=.1,fyR=-.3,knL=(.25,-1,.3),knR=(-.3,-1,0),HL=(.34,.10,-.28),HR=(-.05,-.22,.50),kL='fist',kR='fist',fR=(.02,-.10,1.),nR=(.1,1.,.1),fL=(-.1,-.6,.3),eL=(.8,.9,-.2),eR=(-1.,-.2,-.2),cen=1.0)
LMP=P(hip=(0,-.10,0),hpit=-.30,bend=-.42,twist=.10,side=.06,hp=-.75,hy=.10,hr=.16,FL=(.17,.02,.10),FR=(-.17,.26,.24),fpL=.9,fpR=1.2,knL=(.3,-1,0),knR=(-.3,-1,.1),HL=(.44,.16,.06),HR=(-.48,.10,.18),fL=(.5,.1,.3),fR=(-.6,.1,.4),nL=(-.3,-.9,0),nR=(.3,-.9,0),kL='relax',kR='relax',eL=(.9,.5,.3),eR=(-.9,.5,.3),cen=1.05)
SHD=Plates(34,101,lambda q,n:A([1.62,-.10,2.55])+q.normal(0,1,(n,3))*A([.22,.12,.22]),lambda q,n:q.normal(0,1.5,(n,3))*A([1,.35,1])+A([.3,.55,1.0]),(.018,.056),'shellc',.35,.8,(1.,5.));SHD2=Plates(26,102,lambda q,n:A([1.62,-.10,2.55])+q.normal(0,1,(n,3))*A([.22,.12,.22]),lambda q,n:q.normal(0,1.8,(n,3))*A([1,.35,1])+A([.3,.55,1.2]),(.012,.036),'shellg',.35,.7,(1.,6.))
CST=V_(SWM,hp=.55,hy=-.1,bend=-.16,hpit=-.05,HL=(.16,-.10,.56),HR=(-.16,-.10,.56),fL=(.1,0,1.),fR=(-.1,0,1.),nL=(1.,0,0),nR=(-1.,0,0),kL='open',kR='open',FL=(.12,.10,.0),FR=(-.12,.20,.03),fpL=1.2,fpR=1.25)
def zup(t):a=max(0.,t-34.68);return .5*a+22.*a*a
def s18(t,S):
    S['crk']=True;up=1.55*sm(t,35.6,36.85)**1.25;S['cam']=((1.10,-4.9+.45*up,2.30-.10*up),(1.46-.10*up,0,2.62+up),41+3*up);S['roll']=float(4.-6*sm(t,34.6,34.9));S['light']=dict(sh=3.2);S['shk']=1.
    a=t-34.6;sp=2*pi*eo(t,34.72,35.75,2.2);zc=BT+.02+float(kf(t,[(34.6,0),(34.65,.0),(35.1,.62,'o'),(36.2,.70),(36.40,.80),(36.8,1.95,'l')]));cp_=pk(t,[(34.6,CUP),(35.0,V_(CUP,HR=(-.06,-.16,.53),bend=-.20,hp=-.5)),(35.7,V_(CUP,twist=.30,hyaw=.15,hy=-.50,HR=(-.14,-.14,.50),FL=(.17,.02,.22),FR=(-.16,.22,.16),hp=-.62)),(35.95,V_(SWM,hp=.62,hy=-.30,bend=-.10,HR=(-.34,-.26,.10),HL=(.40,-.16,-.14),FL=(.17,-.10,.20),FR=(-.16,.18,.18))),(36.22,V_(SWM,hp=.40,hy=-.25,bend=.42,HR=(-.46,-.20,-.20),HL=(.46,-.20,-.20),FL=(.18,-.36,.52),FR=(-.18,-.26,.46),knL=(.5,-1,.3),knR=(-.5,-1,.3))),(36.44,CST,'i'),(36.8,V_(CST,HL=(.46,.02,-.10),HR=(-.46,.02,-.10),fL=(.6,.1,-.7),fR=(-.6,.1,-.7)))])
    S['C']=fig(bobm(cp_,t,.6*sm(t,35.2,36.)),t,(1.36-.10*sm(t,34.7,35.8),-.02,zc),RZ(RY_-1.02+.15*sm(t,35.6,36.3)-sp),wind=(-.03,.02,-.55*pulse(t,34.6,2.4)),grav=(0,.1,-.5),flo=1.)
    z=zup(t)
    if z<8.6:   # his knuckles sit right under her chin when it lands, then she is gone
        u=eo(t,34.6,34.72);zp_=mixp(V_(LMP,bend=-.10,hp=-.50),LMP,u);S['Z']=fig(zp_,t,(0,0,0),RZ(LY_+.42+7.*max(0.,a-.10))@RX(.42),wind=(.02,.02,-.75),grav=(0,0,-1.),flo=.4)
        q=fig(V_(LMP,bend=-.10,hp=-.50),t,(0,0,0),RZ(LY_+.42)@RX(.42));bz=wb('Z',q);ch_=bz['hc']+bz['HM']@A([0,-.085,-.125]);pc=fig(CUP,34.6,(1.36,-.02,BT+.02),RZ(RY_-1.02),(0,0,0));bc=wb('C',pc);G_=rig.body(cast.CO,dict(pc));fi=bc['R']['h']+pc['xf'][0]@nz(G_['R']['f'])*.135;Rm,_=S['Z']['xf'];S['Z']['xf']=(Rm,fi-ch_+A([.05+.12*a,.05,z+.02]));top0=fi[2]+z
    else:top0=SURF
    def fx(GC,GZ,S):
        fistwrap(GC,1.);cu=GC['L']['cuff'];slack(cu,t,.45,-.1);c=GC['R']['h']+nz(GC['R']['f'])*.10 if a<.09 else A([1.42,-.10,2.78])
        for q in(SHD,SHD2):C.fr.add(move(q.mesh((1-math.exp(-2.3*a))/2.3*1.5+.16*a),T=(0,0,-.42*a*a-.10*a)))
        impact(c+A([0,.75,.1])-view(c)*.0,t,34.6,1.25,(0,0,1),4,True);ring(c,t,34.66,1.7,(.15,-.45,1.),.34,.09);ring(c,t,34.70,2.3,(.15,-.45,1.),.42,.05,CYL);ring(c+A([0,0,.8]),t,34.80,1.3,(.1,-.4,1.),.34,.06);ring(c+A([0,0,1.7]),t,34.90,1.2,(.1,-.4,1.),.34,.05)
        top=min(SURF,top0);k=max(0.,1-sm(t,35.5,36.75))
        if a>.14 and k>0:   # the twisting tunnel of air she leaves behind
            for j in range(3):
                n=70;s_=np.linspace(0,1,n);zz=c[2]-.1+(top-c[2]+.1)*s_;g=j*2*pi/3+zz*3.4-t*13.*(.35+.65*k);R_=(.30+.20*s_+.10*np.sin(zz*5-t*6))*(1+.5*(1-k));X=np.stack([c[0]+R_*np.cos(g)+.06*s_,R_*np.sin(g),zz],1);wd=.085*k*np.sin(np.linspace(.05,pi*.97,n))**.5
                for i0 in range(0,n-1,14):fx_ribbon(X[i0:i0+15],wd[i0:i0+15]*1.35,CYA);fx_ribbon(X[i0:i0+15]+view(X[i0:i0+15])*.02,wd[i0:i0+15]*.95,WH)
            bubcol(t,34.70,top,c[2]-.2,.42,170,12,2.6,(.02,.10),c[0],.17);bubcol(t,34.70,top,c[2],.26,110,13,3.2,(.01,.06),c[0],.17)
        rise(c,t,34.72,90,(.010,.055),(.2,.15,.2),(.6,1.8),(.6,-.2,2.6),2.4,2.4,7,.05,.12);rise(c,t,34.70,50,(.008,.04),(.2,.15,.2),(.5,1.4),(-2.2,-.4,.6),2.8,2.2,9,.05,.12)
        if a<.55:lines(t,(0,0,1),c,56,a=.95*(1-a/.55),seed=8,deep=.35)
        for t0_,R_ in((35.42,2.6),(35.62,1.9),(36.0,1.5)):   # she breaks the surface far above: light rings race over the ceiling
            b=(t-t0_)/.95
            if 0<=b<1:e=1-(1-b)**2.;[arcband(A([1.7,.2,SURF-.12]),A([1.,0,0]),A([0,1.,0]),R_*e,g,g+1.75,.42*(1-b),WH,24) for g in(.3,2.4,4.5)]
    S['fx']=fx
# ================================================================ 19. the geyser
GX,GY=-11.0,-3.2
def zfly(t):a=t-36.8;return A([GX+.35+1.0*a,GY-.55,WZ+.4+13.2*a-3.05*a*a])
SHD3=Plates(18,103,lambda q,n:A([GX,GY-.6,WZ+1.])+q.normal(0,1,(n,3))*A([.5,.2,.5]),lambda q,n:q.normal(0,1.6,(n,3))+A([0,-.4,12.]),(.03,.09),'shellc',6.,.8,(2.,7.))
def geyser(t,t0,c,H=12.2,R=1.25):   # a towering column of cel water: scalloped blades round a white core, crown breaking outwards
    a=t-t0
    if a<0:return
    h=H*(1-math.exp(-3.4*a))*(1-.50*sm(a,1.25,2.35));X,Y=C.cam['R'][:,0],A([0,0,1.]);V=nz((C.cam['pos']-c)*A([1,1,0]));q=np.random.RandomState(7)
    for k,(rk,hk,col,z) in enumerate(((1.30,1.0,SPR[0]*.78,0.),(1.12,1.03,SPR[0],.10),(.80,1.05,WH,.20))):
        n=64;s_=np.linspace(0,1,n);w=R*rk*(1.15-.62*s_+.34*s_**4)*(1+.55*np.exp(-s_*16));sc=lambda ph,sg:1+.20*np.abs(np.sin(s_*11-a*13+ph+k*.7))**.75+.05*np.sin(s_*27-a*23+ph);L=c-X*(w*sc(0,-1))[:,None]+Y*(h*hk*s_)[:,None]+V*z;Rr=c+X*(w*sc(2.3,1))[:,None]+Y*(h*hk*s_)[:,None]+V*z;i=np.arange(n-1);C.F.put(np.concatenate([L,Rr]),np.r_[col,1.],np.concatenate([np.stack([i,i+n,i+n+1],1),np.stack([i,i+n+1,i+1],1)]),0)
        m=9;g=np.linspace(-1.,1.,m);top=c+Y*(h*hk)+V*z   # crown tongues
        for j in range(m):D=nz(X*(g[j]*1.15)+Y*(1.05-.55*abs(g[j])));l=R*rk*(1.1+.5*math.sin(j*2.1+a*7+k))*min(1,a*3);p=top+X*g[j]*w[-1]*.80;S_=np.cross(D,V);poly([p-S_*.26*R,p+D*l*.55-S_*.20*R,p+D*l,p+D*l*.5+S_*.20*R,p+S_*.26*R],col,1.)
    for j in range(16):   # arcs of water folding over and falling back
        b=a*1.05-.16-.085*(j//2)
        if b<=0:continue
        sg=1 if j%2 else -1;q2=np.random.RandomState(j+31);vx=sg*q2.uniform(.9,3.0);vz=q2.uniform(1.6,5.2);p0=c+Y*h*q2.uniform(.55,1.0)+X*sg*R*.30+V*(.26 if j%3 else -.1);L=min(b,.62);u=np.linspace(max(0,b-L),b,22);P_=p0+X*(vx*u)[:,None]+Y*(vz*u-4.9*u*u)[:,None];ok_=P_[:,2]>WZ+.1
        if ok_.sum()<5:continue
        P_=P_[ok_]-V*.45;n_=len(P_);w=q2.uniform(.16,.34)*np.sin(np.linspace(.12,pi*.96,n_))**.8*min(1,b*3);fx_ribbon(P_,w*1.45,SPR[0]);fx_ribbon(P_+V*.03,w,WH)
    for j in range(11):   # streaks rushing up inside
        u=(a*(1.6+.5*q.random())+q.random())%1.;x=q.uniform(-.75,.75);l=.10+.10*q.random();s_=np.linspace(u*.95,min(1.,u*.95+l),8);w=R*(1.0-.55*s_);P_=c+X*(x*w)[:,None]+Y*(h*s_)[:,None]+V*.34;fx_ribbon(P_,.055*np.sin(np.linspace(.05,pi*.95,8)),SPR[0])
    for j in range(4):drops(c+Y*h*(.55+.12*j)+V*.3,t,t0+.35+.38*j,46,(0,-.15,1.),.85,(2.5,7.),(.03,.11),1.4,9.8,j+4,(R*.8,.2,.6),.12,WZ)
    base=c+V*.5
    for j in range(3):b=(a*.9+j/3)%1.;puffs_=12;g=np.linspace(0,2*pi,puffs_+1)[:-1]+j;lobes(base+np.stack([np.cos(g)*R*(1.1+1.3*b),np.sin(g)*R*(.7+.8*b),.15+.75*math.sin(b*pi)+0*g],1),np.full(puffs_,.42*(1-b)**.6*min(1,a*5)),None,'wa',.98,j)
def s19(t,S):
    S['nh']=3;S['broke']=True;a=t-36.8;p=zfly(t);S['light']=dict(sh=3.,fog=(80,260,.3));S['amb']=.4
    lk=A([GX+float(kf(t,[(36.8,.55),(37.4,.80),(38.2,1.75),(39.2,2.72)])),GY-.3,p[2]+float(kf(t,[(36.8,1.5),(37.2,.75),(38.0,.22),(39.2,.0)]))]);S['cam']=(A([GX+2.0,GY-7.4,WZ+1.15]),lk,float(kf(t,[(36.8,36.),(37.5,24.),(38.3,15.5),(39.2,12.2)])));S['roll']=float(kf(t,[(36.8,-5.),(39.2,5.)]))
    S['Z']=fig(V_(LMP,HL=(.44,.10+.10*math.sin(t*5),.14),HR=(-.46,.06+.10*math.sin(t*5+2),.24)),t,p,RZ(LY_+.70+2.6*a)@RX(-.5-1.15*a),wind=(-.05,.02,-.62+.55*a),c=(0,0,1.05))
    def fx(GC,GZ,S):
        geyser(t,36.72,A([GX,GY,WZ]))
        chunk(SHD3,a)
        for L in'LR':steamy(GZ[L]['cuff'],t,36.9,5,1.6,1.1);steamy(GZ[L]['cuff'],t,37.7,6,1.6,1.2)
        q=[zfly(t-.05*k) for k in range(1,9) if t-.05*k>36.8]
        for k,x in enumerate(q):
            for j in(-1,1):lobes((x+A([.16*j,-.02,.1]))[None],.070*(1-k/9)**.7,None,'gr',.92,k*2+j+1)
        drops(p,t,36.9,60,(0,0,-1),.8,(.5,3.),(.012,.05),1.6,6.,5,(.4,.3,.6),.12) if a<1.6 else None
        if a<.5:lines(t,(0,0,1),p,50,a=.85*(1-a/.5),seed=4,deep=.2)
    S['fx']=fx
# ================================================================ 20. back to frame one
ZFL=P(hip=(0,0,0),hpit=.12,bend=-.02,twist=.18,side=.05,hp=.10,hy=.62,hr=.14,FL=(.20,-.42,.46),FR=(-.20,-.02,.06),fpL=.1,fpR=.75,fyL=.25,fyR=-.45,knL=(.3,-1,.2),knR=(-.4,-1,0),HL=(.42,.02,-.16),HR=(-.46,.04,.12),fL=(.4,.0,-.5),fR=(-.5,.05,.6),nL=(-.2,-.95,0),nR=(.2,-.95,0),kL='relax',kR='relax',eL=(.9,.1,-.2),eR=(-.9,.1,.2),cen=0.)
CVT=V_(CJ,twist=.10,bend=.40,HL=(.44,-.10,.16),HR=(-.40,-.20,-.06),FL=(.20,-.30,.42),FR=(-.20,-.02,.40),kL='fist',kR='fist',fL=(.1,-.6,.7),fR=(-.1,-.7,.3))
CEN=V_(CBR,hip=(0,.10,-.36),bend=.34,hpit=0.,twist=-.16,hp=-.26,hy=.06,HL=(.26,-.32,-.12),fL=(-.1,-.75,.5),nL=(-1.,.1,0),HR=(-.24,-.24,-.24),fR=(.1,-.8,.3),nR=(1.,.1,0),eL=(.9,.4,-.4),eR=(-.8,.8,-.2))
def spraysheet(t,t0,x0,x1,H,seed,y=-.35,dur=.6):   # a long torn curtain of sea water racing right to left over the deck
    a=(t-t0)/dur
    if not 0<=a<1:return
    e=1-(1-a)**1.5;hd=x0+(x1-x0)*e;tl=x0+(x1-x0)*max(0.,e*1.25-.62);n=40;s_=np.linspace(0,1,n);X=np.stack([tl+(hd-tl)*s_,np.full(n,y),.04+.30*H*np.sin(s_*pi)**1.0*s_],1);sheet_(X,H*np.sin(np.clip(s_*1.02,0,1)*pi*.86+.10)**.8*(1-a)**.35,t,seed,frill=.62);drops(A([hd,y-.05,.25*H]),t,t0,1,(-1,0,.5),.5,(1,2),(.01,.02),.1)
def s20(t,S):
    S['nh']=3;S['broke']=True;w_=1-sm(t,41.50,41.97);S['cam']=((.05*w_,-5.30,.40),(.03+.05*w_,0,1.20-.42*w_),42+4*w_);S['shk']=1.
    zx=float(kf(t,[(39.2,1.62),(39.42,1.30,'l'),(40.25,.54,'o'),(42.,.52)]));zz=float(kf(t,[(39.2,1.75),(39.42,.14,'l'),(39.53,.24,'o'),(39.67,.14,'a'),(42.,.14)]));un=nz(A([.60,-.74,.06]));rl=float(kf(t,[(39.2,-.6),(39.42,.0),(42.,0.)]));lp=pk(t,[(39.2,LMP),(39.42,V_(ZFL,FL=(.2,-.5,.2),FR=(-.2,-.44,.30),HL=(.40,-.10,.24),HR=(-.42,-.06,.3))),(40.1,ZFL,'o'),(42.,V_(ZFL,hy=.60))])
    b_=.010*math.sin(t*3.);lp=dict(lp);lp['bend']=lp['bend']+b_;S['Z']=fig(lp,t,(zx,.16,zz),basis(un,A([-.10,-.34,1.]))@RX(rl),wind=(.05,.0,-.02),c=(0,.02,1.12),grav=(0,0,-1.));S['Z']['grav']=S['Z']['xf'][0].T@A([.25,-.1,-1.])
    cz=kf(t,[(39.2,(-2.3,1.3,-.8)),(39.95,(-2.0,1.0,-.2)),(40.22,(-1.45,.5,1.0),'l'),(40.52,(-.70,.0,.0),'a'),(42.,(-.62,0,0))]);cp_=pk(t,[(39.9,CVT),(40.42,V_(CVT,FL=(.2,-.34,.10),FR=(-.2,.20,.14),bend=.2)),(40.54,V_(CEN,hip=(0,.08,-.50),bend=.60,hp=-.5),'i'),(40.86,CEN,'o'),(41.06,V_(CEN,hy=.06,hp=-.10,bend=.30)),(41.16,V_(CEN,hy=.40,hp=-.12,hr=.12),'s'),(41.27,V_(CEN,hy=-.36,hp=-.12,hr=-.12),'s'),(41.38,V_(CEN,hy=.26,hp=-.16,hr=.08),'s'),(41.52,V_(CEN,bend=.24,hp=-.22)),(42.,V_(CEN,bend=.20,hip=(0,.12,-.32)))])
    if t>=39.95:S['C']=Cf(breathe(cp_,t,1.6,5.),t,*cz,wind=(-.05-.25*pulse(t,41.7,1.),.05,.03-.25*(t<40.5)))
    S['ground']='C' if t>40.5 else ''
    def fx(GC,GZ,S):
        grooves(t);c=A([zx-.15,.0,.05])
        for k,(t0,x0,x1,H,s_,y) in enumerate(((39.42,1.7,-1.7,1.25,1,-.30),(39.49,1.5,-1.35,.95,2,.75),(39.95,.9,-1.2,.42,3,-.42),(41.56,1.75,-1.95,1.45,4,.42),(41.62,1.7,-1.6,.62,5,-.55))):spraysheet(t,t0,x0,x1,H,s_,y,.62 if k<2 else .55 if k==2 else .80)
        drops(A([1.6,0,.1]),t,39.42,120,(-.8,0,1.),.55,(2.,6.),(.012,.05),.9,9.8,3,(.3,.4,.05),.1,.01);drops(A([1.4,-.2,.1]),t,41.58,110,(-1.,0,.8),.5,(2.,6.5),(.012,.05),.8,9.8,8,(.4,.4,.05),.1,.01)
        impact(A([1.72,-.05,.15]),t,39.42,.62,(-1,0,.3),5);puffd(A([1.6,0,.05]),t,39.43,12,.14,.7,1.8,.4,(-1.2,0,0),4,'wa')
        # wet planks: a glossy streak where she slid, puddles that stay
        u=eo(t,39.42,40.3,2.)
        if u>0:
            for k,(yy,w_,cc,al) in enumerate(((.05,.34,lin('#9c7a55'),.55),(.02,.10,WH,.55),(.24,.05,WH,.5))):
                xa,xb=1.9,1.9-(1.9-.25)*u;n=16;X=np.linspace(xb,xa,n);w=w_*np.sin(np.linspace(.25,pi*.9,n))**.5*(1+.18*np.sin(X*17+k));V=np.concatenate([np.c_[X,yy-w,np.full(n,.006+.002*k)],np.c_[X,yy+w,np.full(n,.006+.002*k)]]);C.F.put(V,np.r_[cc,al],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
        for L in'LR':steamy(GZ[L]['cuff']+A([0,0,.06]),t,40.4+.3*(L=='L'),6,1.,1.2)
        if GC is not None:
            cu=GC['L']['cuff']
            if t<40.55:chain([cu,cu+A([-.10,.05,.30]),cu+A([-.25,.05,.62])])
            else:
                f=eo(t,40.60,40.95,1.) if t<40.95 else 1.;g=ei(t,40.62,40.95,2.);z=lambda h:h*(1-g)+.02
                hx_=cu[0]+.06;chain([cu,A([cu[0]+.03,cu[1]-.02,cu[2]*.5+.05]),A([hx_,cu[1]-.05,z(cu[2]*.42)]),A([hx_+.16,cu[1]-.16,z(cu[2]*.25)]),A([hx_+.02,cu[1]-.30,z(cu[2]*.2)]),A([hx_-.22,cu[1]-.26,z(cu[2]*.3)]),A([hx_-.36,cu[1]-.34,z(cu[2]*.3)])])
                if 40.95<=t<41.2:sparks(A([hx_,cu[1]-.2,.03]),t,40.95,10,(0,-.2,1),1.,(.6,1.8),.25,3,8.,.008,(WH,EH));puffd(A([hx_,cu[1]-.2,.03]),t,40.95,5,.05,.4,.6,.12,(0,0,0),3,'wd')
            puffd(A([cz[0],0,.03]),t,40.52,10,.10,.6,1.2,.22,(0,0,0),6,'wa');drops(GC['hc']+A([0,0,-.1]),t,40.53,40,(0,-.1,1),.9,(.8,3.),(.007,.024),.6,9.8,6,(.15,.12,.2),.16,.01)
            q=random.Random(int(0));
            for k in range(7):   # he is dripping wet
                a=((t*1.15+k*.37)%1.);p=(GC['L']['el'],GC['R']['el'],GC['hc']+A([0,-.1,-.12]),GC['L']['h'],GC['R']['h'],GC['hip']+A([0,-.15,-.05]),GC['L']['kn'])[k]
                if t>40.6 and p[2]-4.9*(a*.6)**2>.02:x=p+A([0,-.03,-.03-4.9*(a*.6)**2]);darts(x[None],A([0,0,-1.]),.05,.0065,WH,1.,0,.7)
            for k_,t0_ in enumerate((41.13,41.23,41.34)):drops(GC['hc']+A([0,0,.10]),t,t0_,26,((-1)**k_*.8,-.5,.5),.7,(1.4,3.6),(.006,.018),.5,9.8,k_+20,(.10,.08,.06),.14,.01)   # he shakes the sea out of his hair
        if 39.42<=t<39.8 or 41.55<=t:lines(t,(-1,0,0),(0,0,1),44,a=.8*(1-(t-39.42)/.35) if t<40 else .8*sm(t,41.55,41.8),seed=2,deep=.15)
    S['fx']=fx
SHOTS+=[(25.8,s14),(28.4,s15),(31.2,s16),(34.2,s17),(34.6,s18),(36.8,s19),(39.2,s20)]
FK['C']+=[(25.8,'angry'),(26.30,'focus'),(26.35,'strain'),(27.0,'angry'),(27.6,'focus'),(28.4,'angry'),(29.5,'strain'),(29.9,'angry'),(31.2,'smirk',(.25,.0)),(32.45,'smirk',(.55,.0)),(33.3,'smirk',(.55,-.15)),(33.75,'grin',(.2,.0)),(34.2,'focus'),(34.6,'yell'),(35.3,'angry'),(35.9,'smirk'),(39.2,'focus'),(40.52,'strain'),(40.9,'focus'),(41.25,'smirk')]
FK['Z']+=[(25.8,'angry'),(26.28,'yell'),(26.6,'angry'),(27.3,'strain'),(31.2,'angry',(.5,.2)),(32.42,'strain',(.5,.2)),(32.62,'shock',(.6,.3)),(32.95,'angry',(.5,.2)),(33.14,'yell',(.5,.2)),(33.30,'shock',(.6,.1)),(34.2,'dread',(.35,.6)),(34.6,'strain')]
BLK['Z']+=[36.9]
