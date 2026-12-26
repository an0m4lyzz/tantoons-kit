# 0:28 - 1:08
def ring_cam():pass
RP_=.515   # the line lies on the stone, just outside the pier
def wrap(a,b,z0=None,r=RP_,sgn=1):   # knight -> south face -> round the outside of the pillar, one full extra turn -> out again
    a=A(a,float);b=A(b,float);c=A([PB[0],PB[1]]);da=a[:2]-c;db=b[:2]-c;aa=math.atan2(da[1],da[0])%(2*pi);ab=math.atan2(db[1],db[0]);ta=aa+math.acos(min(1,r/max(r+1e-3,np.linalg.norm(da))));tb=ab-math.acos(min(1,r/max(r+1e-3,np.linalg.norm(db))))
    while tb<ta:tb+=2*pi
    tb+=2*pi*sm(C.t,36.98,37.42);n=int(6+(tb-ta)*5);za=1.24;zb=.98
    return [a]+[A([c[0]+r*math.cos(ta+(tb-ta)*i/(n-1)),c[1]+r*math.sin(ta+(tb-ta)*i/(n-1)),za+(zb-za)*i/(n-1)]) for i in range(n)]+[b]
def hug(GV,Q,r=.47):   # the cable always leaves the BACK plate; if it has to go forward it rides round his side, never through the chest
    b=GV['back'];bn=GV['backn'];c=GV['ch'][:2]*.5+b[:2]*.5-bn[:2]*.10;q=A(Q[1],float);a=b+bn*.13;d=q[:2]-a[:2];L=np.linalg.norm(d);u=cl(((c-a[:2])@d)/(L*L+1e-9));near=np.linalg.norm(a[:2]+d*u-c)
    if near>=r*.97 or u<=0:return [Q[0],a]+list(Q[1:])
    a0=math.atan2(*(a[:2]-c)[::-1]);aq=math.atan2(*(q[:2]-c)[::-1]);dq=np.linalg.norm(q[:2]-c);w_=math.acos(min(1,r/max(dq,r+1e-3)));best=None
    for s_ in(1,-1):
        e=aq-s_*w_
        while (e-a0)*s_<0:e+=s_*2*pi
        if best is None or abs(e-a0)<abs(best[0]-a0):best=(e,s_)
    n=max(3,int(abs(best[0]-a0)*5));rs=np.linalg.norm(a[:2]-c);P=[]
    for i in range(1,n+1):f=i/n;g=a0+(best[0]-a0)*f;R_=rs+(r-rs)*min(1,f*2.2);P.append(A([c[0]+R_*math.cos(g),c[1]+R_*math.sin(g),a[2]-.16*f]))
    return [Q[0],a]+P+list(Q[1:])
VQ_=A([.35,-1.12,0])
def backof(p):R,T=p['xf'];G=rig.body(cast.VK,dict(p));M5=G['SP'][5][1];b0=G['SP'][4][0]*.55+G['SP'][5][0]*.45;bn=M5@A([0,1.,0]);return R@(b0+bn*.272)+T,R@bn
XG=lambda z=1.10:A([S0[0],S0[1],z])
def stoneV(t):ruins(t);PLC(t,7.30);p,R_=tippath(t);C.fr.add(place(DAG['tip'],R_,p))
def charge(t):return sm(t,41.8,45.6)
VEND=A([1.55,3.15,0]);RC=A([1.10,4.60,0])   # where the last stand happens, just south of the fissure
WDG=lambda t:None
mat('wdg','#4c4650','#262229',rim=.5)
def wedgem():   # the loose, magma-cracked block that pins the blade upright
    B=Build();s=A([S0[0]-.02,S0[1]-.24,0]);P=[(-.25,-.12),(-.02,-.17),(.23,-.13),(.27,.07),(.05,.13),(-.21,.10)];H=(.30,.42,.27,.33,.40,.34);n=6;V=[(s[0]+x,s[1]+y,-.05) for x,y in P]+[(s[0]+x*.72,s[1]+y*.70+.03,h) for (x,y),h in zip(P,H)]+[(s[0],s[1]+.02,.44)];B.add(V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n) for i in range(n)],'wdg',1.)
    for Q in (((-.10,.0),(-.05,.10),(-.09,.19),(-.02,.32)),((-.05,.10),(.05,.16),(.04,.27),(.10,.33)),((.05,.16),(.14,.13),(.19,.20)),((-.09,.19),(-.16,.17),(-.19,.25))):
        for m,w,o in(('mag',.017,.010),('maghot',.007,.016)):
            m_=len(Q);y=lambda x,z:s[1]-.172+.15*abs(x+.02)/.27*.32+.135*z/.42-o;wd=[w*(1-.75*i/(m_-1)) for i in range(m_)];B.add([(s[0]+x-w_,y(x,z),z) for (x,z),w_ in zip(Q,wd)]+[(s[0]+x+w_,y(x,z),z) for (x,z),w_ in zip(Q,wd)],[(i,m_+i,m_+i+1,i+1) for i in range(m_-1)],m,0,True,False)
    return B.mesh()
WEDGE=wedgem()
WCH=Chunks(40,51,lambda q,n:np.c_[S0[0]-.02+q.uniform(-.22,.22,n),S0[1]-.24+q.uniform(-.12,.12,n),q.uniform(.02,.40,n)],lambda q,n,p:np.c_[q.normal(-1.3,1.1,n),q.normal(-.3,1.0,n),q.uniform(.6,3.4,n)],(.03,.125),'wdg')
THC=Chunks(64,61,lambda q,n:np.c_[q.uniform(-.75,.75,n),TH[1]+q.uniform(.1,.6,n),TH[2]+q.uniform(.6,2.9,n)],lambda q,n,p:np.c_[p[:,0]*q.uniform(1.,3.6,n)+q.normal(0,.7,n),q.uniform(-1.8,2.2,n),q.uniform(.2,4.2,n)],(.08,.50),'obs2',floor=lambda p:np.where(abs(p[:,0])<1.6,.72,0.))
THC2=Chunks(34,62,lambda q,n:np.c_[q.uniform(-.6,.6,n),TH[1]+q.uniform(-.2,.4,n),TH[2]+q.uniform(.3,1.8,n)],lambda q,n,p:np.c_[q.normal(0,2.4,n),-q.uniform(.6,4.2,n),q.uniform(.6,4.6,n)],(.03,.20),'obs',floor=lambda p:np.full(len(p),.24))
def SWT(t):   # greatsword while it is tied: planted, tilted by the wedge kick, creeping out before the snap
    k=eo(t,55.0,55.35,3)*math.radians(5)+sm(t,56.55,57.6)*math.radians(3)+(.012*math.sin(t*95)*sm(t,56.3,57.4) if t<57.6 else 0);z=.0+.055*sm(t,56.6,57.55)+(.051 if t>=57.6 else 0);ax=nz(np.cross(A([0,0,1.]),A([PB[0]-S0[0],PB[1]-S0[1],0])));R=rotv(ax[None],A([k]))[0]@RZ(SWA);return R,A([S0[0],S0[1],0])+R@A([0,0,SWZ])+A([0,0,z])
def crvp(K,t):return crv([(a,A([*p,0.])) for a,p in K],t)
CHK=[(32.4,(-.80,-1.20)),(32.80,(-1.62,-1.30)),(33.10,(-1.72,-1.34)),(33.50,(-1.50,-1.52)),(34.0,(-1.35,-1.55)),(34.3,(-1.32,-1.56))]
RVK=[(32.4,(-2.35,-1.75)),(32.80,(-2.86,-1.32)),(33.08,(-2.88,-1.30)),(33.42,(-2.12,-1.95)),(33.75,(-1.45,-2.32)),(34.0,(-1.0,-2.45)),(34.4,(-.45,-2.95))]
def chase(t):   # the knight hunts him: hook, step, low backfist
    p_=crvp(CHK,t);r_=crvp(RVK,min(t,33.9));y_=yw(*(r_-p_)[:2]);WB=V_(W_BRAWL,hip=(0,.04,-.26),bend=.30,tilt=.08)
    wd=V_(WB,HR=(-.56,.14,.06),twist=-1.0,hy=.85,hip=(-.05,.10,-.28),eR=(-1.,.7,.2));hk=V_(WB,HR=(.06,-.64,-.04),HL=(.42,.02,-.16),twist=.95,hy=-.80,tilt=.18,bend=.38,hip=(.02,-.24,-.32),FL=(.26,-.56,0),FR=(-.28,.48,.02),fpR=.8,eR=(-1.,.1,.4));bf=V_(WB,HR=(-.68,-.24,-.30),HL=(.40,-.10,-.10),twist=-.70,hy=.55,bend=.66,side=-.22,hip=(-.08,-.10,-.50),FL=(.34,-.46,0),FR=(-.36,.36,0),eR=(-1.,.4,-.1))
    v=fig(pk(t,[(32.4,V_(WB,HR=(-.50,.02,.0),twist=-.7,hy=.6)),(32.60,wd),(32.78,hk,'i'),(33.00,V_(hk,bend=.44)),(33.30,V_(hk,twist=1.10,hip=(.04,.0,-.40))),(33.48,bf,'i'),(33.72,V_(bf,twist=-.85)),(34.0,V_(WB,twist=-.4))]),t,p_,y_,wind=(-.16,.14,.03));v['yv_']=y_;return v
def weave(t):
    p_=crvp(RVK,t);z=.34*math.sin(pi*cl((t-32.52)/.28)) if 32.52<t<32.80 else 0;v=crvp(CHK,t)-p_;y_=yw(*v[:2]);d_=crvp(RVK,t+.03)-crvp(RVK,t-.03);yd=yw(*d_[:2]);y2=y_+((yd-y_+pi)%(2*pi)-pi)*sm(t,33.08,33.26)
    lx_=V_(R_KNEEL,dgL=0,HL=(.28,-.40,.02),bend=.46);hop=P(FL=(.20,-.46,.12),FR=(-.18,-.02,.24),fpL=-.2,fpR=.6,hip=(0,.08,-.10),bend=-.24,tilt=-.12,twist=.30,side=-.10,hp=.05,hy=-.2,HL=(.34,-.34,.06),HR=(-.50,.02,.14),kL='fist',kR='fist',knL=(.35,-1,.2),knR=(-.4,-1,.2),eL=(1.,.4,-.2),eR=(-1.,.4,-.2),dgR=1,dgL=0);ld=V_(R_GUARD,dgL=0,bend=.62,hip=(.02,.02,-.46),FL=(.22,-.36,0),FR=(-.22,.40,.02),fpR=.9,HL=(.30,-.30,-.20),HR=(-.44,.10,-.10),hp=-.24);sl=P(FL=(.16,-.72,.04),FR=(-.20,.10,.06),fpL=-.4,fpR=1.2,hip=(.0,.10,-.66),hpit=-.35,bend=-.12,side=.16,twist=.25,hp=.30,HL=(.40,.30,-.10),HR=(-.36,.36,-.20),kL='fist',kR='fist',knL=(.3,-1,.5),knR=(-.8,-.6,.1),eL=(1.,.6,-.2),eR=(-1.,.6,-.2),dgR=1,dgL=0);rn=run((t-33.7)*13.+.8,.62,dgR=1,dgL=0,HL=(.30,.28,-.10))
    q=pk(t,[(32.4,lx_),(32.52,V_(lx_,bend=.66)),(32.64,hop,'o'),(32.76,hop),(32.90,ld,'o'),(33.10,V_(ld,bend=.72,hip=(.02,.0,-.50))),(33.32,sl,'o'),(33.62,sl)]);q=mixp(q,rn,sm(t,33.62,33.86));return fig(q,t,p_+A([0,0,z]),y2,wind=(-.14,.16,.03))
def part2(t,S):
    S['sword']='plant'
    if t<34.0:   # ================ ANCHOR 1: over the shoulder, clamp on the back plate
        y0=yw(1.,-.03);tj,tl=29.36,30.95;x0,x1=2.72,.60;VQ1=A([-.55,-1.12,0])
        if t<30.4:
            wind_=V_(W_BRAWL,HR=(-.54,.16,.12),HL=(.26,-.52,-.04),twist=-.95,hy=.80,bend=.02,hip=(-.05,.06,-.20),eR=(-1.,.7,.2));hay=V_(W_BRAWL,HR=(-.04,-.63,-.02),HL=(.44,.04,-.20),twist=.90,hy=-.72,bend=.44,hip=(.02,-.24,-.30),FL=(.26,-.52,0),FR=(-.28,.44,.02),fpR=.7,eR=(-1.,.1,.4));S['V']=fig(pk(t,[(28.,W_STAND),(28.5,W_BRAWL),(29.15,wind_),(29.32,V_(wind_,twist=-1.05)),(29.56,hay,'i'),(29.95,V_(hay,twist=1.05,bend=.52)),(30.4,V_(hay,bend=.40))]),t,VQ1+A([.30,0,0])*ei(t,29.32,29.56),y0,wind=(-.14,.12,.02))
            dist=0
            if t<tj:
                u=cl((t-28.38)/(tj-28.38));xx=x0+(x1-x0)*(u*.50+.50*u*u)-.10*(sm(t,28.1,28.35)-sm(t,28.38,28.6));ph=(t-28.38)*13.;lo_=V_(R_GUARD,dgL=0,bend=.78,hip=(0,.10,-.44),hp=-.62,HL=(.30,-.10,-.42),HR=(-.36,.30,-.14),FL=(.14,-.30,0),FR=(-.15,.44,.02),fpR=1.,twist=.15);p=run(ph,.76,dgR=1,dgL=0,HL=(.32,.26,-.24),kL='fist');p=mixp(mixp(V_(R_FOURS,dgR=1,bend=.7),lo_,sm(t,28.0,28.28)),p,sm(t,28.38,28.52));p=mixp(p,V_(R_GUARD,dgL=0,bend=.70,hip=(0,.04,-.36),HL=(.36,.30,-.20),HR=(-.36,.30,-.20),hp=-.5),sm(t,29.22,tj)*.85);S['R']=fig(p,t,(xx,-1.12,0),yw(-1.,0),wind=(.30,.06,.02))
            else:
                a=t-tj;xx=x1-2.55*(a/1.59);z=.98+4.70*a-.5*6.0*a*a;z=min(z,2.98);f=sm(t,tj+.06,tj+1.30)*2*pi*.985;tk=P(FL=(.15,-.30,.46),FR=(-.13,-.14,.40),bend=.72,twist=.1,hp=-.2,HL=(.30,-.36,-.16),HR=(-.28,-.34,-.24),kL='fist',kR='fist',fpL=.5,fpR=.6,dgR=1,dgL=0);op=V_(tk,FL=(.17,-.20,.14),FR=(-.15,.26,.24),bend=.10,HL=(.42,-.30,.14),HR=(-.46,.0,.14),hp=.35,fpR=1.0)
                pj=mixp(run((tj-28.38)*13.,.76,dgR=1,dgL=0,HL=(.32,.26,-.24)),V_(R_GUARD,dgL=0,bend=.70,hip=(0,.04,-.36),HL=(.36,.30,-.20),HR=(-.36,.30,-.20),hp=-.5),.85);S['R']=fig(pk(t,[(tj,pj),(tj+.12,V_(R_GUARD,dgL=0,FL=(.12,.06,.02),FR=(-.12,.30,.10),fpL=.9,HL=(.26,-.30,.40),HR=(-.26,-.26,.36),bend=-.05)),(tj+.24,tk,'o'),(tj+.62,tk),(tj+.95,op)]),t,(xx,-1.12,z),yw(-1.,0),lean(yw(-1.,0),f),(.22,.05,.05),(0,0,.95))
            v=sm(t,29.3,29.9);xr=x0+(x1-x0)*(lambda u:u*.50+.50*u*u)(cl((t-28.38)/(tj-28.38)));u=sm(t,28.3,29.3);S['cam']=(lp((xr-.20,-5.0,.55-.05*u),(-.35,-5.2,1.05),v),lp((xr-.42-.12*u,-1.13,.92+.30*u),(-.50,-1.12,1.86),v),lp(50,56,v));S['roll']=lp(-8,7,sm(t,28.6,29.8));S['side']=1
        else:
            tr=sm(t,31.75,32.9);S['V']=fig(pk(t,[(30.4,V_(W_BRAWL,HR=(.12,-.70,-.10),twist=.70,bend=.32,hy=-.5)),(31.0,V_(W_BRAWL,HR=(-.10,-.60,-.20),twist=.20,bend=.26)),(31.7,V_(W_STAND,bend=.08,twist=.0)),(32.4,V_(W_BRAWL,hy=.55,twist=-.5)),(33.2,V_(W_BRAWL,bend=.30)),(34.,V_(W_BRAWL,bend=.34,HR=(-.48,.10,.02),twist=-.8,hy=.7))]),t,VQ1+A([.30,0,0]),y0+(-pi*.86*tr if t>=32.399 else 0),wind=(-.12,.14,.02)) if t<32.4 else chase(t);lx=A([-2.32,-1.92,0])
            if t<tl+.25:
                a=cl((t-30.4)/.62);ctr=lp((-1.52,-1.55,1.95),(-2.15,-1.85,.82),a*a);op=P(FL=(.18,-.22,.12),FR=(-.16,.24,.20),bend=.18,twist=.35,hp=.0,HL=(.36,.10,.22),HR=(-.46,-.10,.10),kL='fist',kR='fist',fpL=.2,fpR=.8,dgR=1,dgL=0);S['R']=q=fig(op,t,ctr,yw(-1.,-.4)+pi*.9*a,None,(.1,.1,.2),(0,0,.95))
            elif t<32.4:S['R']=q=breathe(fig(pk(t,[(31.2,V_(R_KNEEL,dgL=0,HL=(.36,.10,.10),HR=(-.42,-.10,.0),bend=.30)),(31.5,V_(R_KNEEL,dgL=0,HL=(.28,-.40,.02),bend=.40))]),t,lx,yw(1.,.35),wind=(-.10,.12,.02)),t,1.2,4.)
            else:S['R']=q=weave(t)
            if t<32.4:
                bp,bn=backof(S['V']);u=sm(t,30.4,31.3);S['cam']=(bp+bn*(1.62-.52*u)+A([0,-.42+.22*u,.24-.10*u]),bp+A([0,0,.02]),lp(42,36,u));S['roll']=lp(10,-3,sm(t,30.4,32.4));S['side']=1;S['light']=dict(sh=0,r2='#8B5CF6',r2k=.8*sm(t,30.9,31.1));S['hideR']=True
            else:u=sm(t,32.4,33.95);S['skip']=[(-1,-4.7),(-1,-8.2),(-1,-1.2)];S['cam']=(lp((-5.35,-3.75,.95),(-4.75,-4.45,.72),u),lp((-2.50,-1.35,1.08),(-1.45,-1.85,.98),sm(t,32.9,33.9)),lp(52,48,u));S['roll']=lp(7,-8,u);S['side']=1;S['light']=dict(r2='#8B5CF6',r2k=.5)
        def fx_(GR,GV,S):
            stoneV(t);w=clock(t)
            if t<tj:lines(t,A([-1.,0,0]),GR['ch'],40,(1.3,1.),(.6,1.8),.008,WH,.7*sm(t,28.45,28.6),4,16.,6.,0,.42);[dust(A([x0+(x1-x0)*k,-1.12,0]),t,28.38+(tj-28.38)*k,7,.10,.55,.8,.2,(.6,0,0),int(k*20),'du2') for k in(.06,.26,.45,.63,.80)]
            if t>=tj:dust(A([x1,-1.12,0]),t,tj,14,.14,.7,1.4,.25,(0,0,0),6,'du2');spikes(A([x1,-1.12,0]),t,tj,.9,14,.26,.6,DUST,3)
            if 29.44<t<29.80:h=GV['R']['h'];slash(VQ1+A([.35,0,1.5]),A([1.,0,0]),A([0,1.,0]),1.0,-1.9,-1.9+2.3*sm(t,29.42,29.60),.20*(1-sm(t,29.6,29.80)),1.,ASH,L_('#d8c8c0'));lines(t,A([1.,0,0]),h,22,(.4,.4),(.4,1.2),.008,WH,.8,6,14.,3.)
            if t>=30.4:
                e=GR['L']['emit'];b=GV['back'];bn=GV['backn'];r=eo(t,30.62,30.96,1.6)
                if t<30.98:   # the head of the line streaks in from the emitter
                    src=b+bn*2.2+A([0,-.7,-.35]);h_=lp(src,b,ei(t,30.60,30.96,1.4));cable([src-(b-src)*.4,h_],t,0,.012,.01);star(h_+bn*.05,.16,VI,6,t*8,.3,1,0,.05);star(h_+bn*.05,.09,WH,5,-t*8,.3,1,0,.08)
                else:cable([b+bn*.09,e] if t<32.4 else hug(GV,[b+bn*.06,e]),t,.10+.9*pulse(t,30.98,5),.012,.012+.05*pulse(t,30.98,4),1.,2)
                lock(b+bn*.012,bn,t,sm(t,30.96,31.06),.105) if t>30.94 else None
                if t>=30.98:sparks(b+bn*.08,t,30.98,46,bn,.9,(1.5,6),.5,81,5.,.009,(VC,VI,WH));flash(b+bn*.12,.26,1-cl((t-30.98)/.12),(WH,VI,INKC),4);[ribbon(zig(b+bn*.05,b+bn*.05+A([0,.24*math.cos(k*1.3+int(t*20)),.24*math.sin(k*1.3+int(t*20))]),k+int(t*30),.03,6),.0035,VC if k%2 else VI,1.,0) for k in range(5) if t<31.9 or (int(t*12)+k)%4==0]
                if t>=32.4:
                    for ts,p_ in((32.78,(-3.0,-1.2)),(33.12,(-2.8,-1.35)),(33.50,(-1.7,-2.0))):dust(A([*p_,0]),t,ts,10,.11,.6,1.1,.2,(.5,-.3,0),int(ts*9),'du2')
                    if 33.2<t<33.85:f_=GR['R']['sole'];stream(A([f_[0],f_[1],.03]),A([-.7,.4,.5]),t,30,(1,3.6),.45,.3,9,.007)
                    for ts,a0,a1 in((32.62,1.9,-.9),(33.36,-.6,2.2)):
                        if ts<t<ts+.30:slash(GV['ch']*A([1,1,0])+A([0,0,1.45 if ts<33 else 1.2]),A([math.sin(S['V']['yv_']),-math.cos(S['V']['yv_']),0]),A([math.cos(S['V']['yv_']),math.sin(S['V']['yv_']),0]),.95,a0,a0+(a1-a0)*sm(t,ts,ts+.18),.20*(1-sm(t,ts+.16,ts+.30)),1.,CR,L_('#ffd0c0'))
                if t>33.3:lines(t,nz(A([-1.,-.4,0])),GV['ch'],18,(1.,1.),(.4,1.2),.007,WH,.5*sm(t,33.4,33.8),6,10.,4.,0,.5)
        S['fx']=fx_;S.setdefault('light',{});S['light'].setdefault('sh',4.);return
    if t<40.0:   # ================ ANCHOR 2: the pulley pillar
        path=[(34.,A([-1.0,-2.45])),(34.45,A([-.30,-3.10])),(35.0,A([1.10,-3.05])),(35.7,A([2.75,-2.55])),(36.2,A([4.25,-2.15])),(36.75,A([4.85,-1.15])),(37.3,A([4.35,-.20])),(38.0,A([3.10,.10])),(38.9,A([1.4,-.10])),(40.,A([-.4,-1.2]))]
        # Riven crosses in front, rounds the pillar behind the camera side, and comes back for the sword with the line trailing behind him
        path=[(34.,A([-1.0,-2.45])),(34.40,A([-.45,-2.95])),(34.95,A([.75,-2.75])),(35.55,A([2.35,-2.30])),(36.05,A([3.70,-2.25])),(36.50,A([4.70,-1.75])),(36.95,A([4.85,-.75])),(37.5,A([4.0,-.10])),(38.2,A([2.75,-.55])),(39.0,A([1.35,-1.75])),(40.0,A([-.55,-2.70]))]
        kk=[(a,A([*b,0.])) for a,b in path];pos=kf(t,[(a,b,'l') for a,b in kk]) if 0 else crv(kk,t);v=(crv(kk,t+.04)-crv(kk,t-.04))/.08;yr=yw(v[0],v[1]);sp=np.linalg.norm(v);s_=sum(np.linalg.norm(crv(kk,34+(t-34)*(i+1)/40)-crv(kk,34+(t-34)*i/40)) for i in range(40));ph=s_*pi/.95
        pr=run(ph,.55,dgR=1,dgL=0,HL=(.30,.28,-.10) if t<36.4 else (.34,.24,.02));low=V_(R_GUARD,dgL=0,bend=.72,hip=(.10,.02,-.42),side=.30,HL=(.36,.20,-.10),HR=(-.30,-.30,-.30),hp=-.4,FL=(.36,-.10,0),FR=(-.20,.34,0));q=mixp(pr,low,max(sm(t,33.95,34.1)*(1-sm(t,34.5,34.75)),sm(t,36.15,36.4)*(1-sm(t,36.9,37.2))*.8));S['R']=fig(q,t,pos,yr,wind=tuple(-.16*nz(v)[:2])+(.03,));S['R']['yawv']=0
        # Varkos: pivot, charge, smash the floor where Riven just stood, then turn and stalk after him
        v0=A([-1.35,-1.55,0]);hitp=A([-.55,-2.05,0]);vpos=kf(t,[(34.,v0),(34.62,v0+A([.04,-.02,0])),(34.95,A([-1.14,-1.66,0]),'i'),(35.6,A([-1.12,-1.66,0])),(36.6,A([-.30,-1.55,0])),(37.4,A([.25,-1.30,0])),(38.2,A([.48,-.95,0])),(40.,A([.95,-.30,0]))]);yv=kf(t,[(34.,yw(.5,-.75)),(34.95,yw(.80,-.52)),(35.6,yw(.80,-.52)),(36.5,yw(.95,-.2)),(37.4,yw(.95,.2)),(38.6,yw(.8,.6)),(40.,yw(.25,.97))])
        up=V_(W_BRAWL,HR=(-.36,-.06,.52),HL=(.34,-.36,-.02),bend=-.16,twist=-.60,hy=.4,hip=(0,0,-.08),eR=(-1.,.6,.5));dn=V_(W_BRAWL,HR=(-.12,-.40,-.54),HL=(.52,.10,-.10),bend=1.02,twist=.55,hy=-.3,hp=-.30,hip=(0,-.12,-.46),FL=(.30,-.50,0),FR=(-.30,.46,.02),fpR=.7);st=walk((t-36.)*pi/.62,.32,.12,HL=(.46,-.16,-.42),HR=(-.46,-.16,-.42),bend=.16);S['V']=fig(pk(t,[(34.,V_(W_BRAWL,hip=(0,.04,-.26),bend=.30,tilt=.08,twist=-.4)),(34.62,up),(34.95,dn,'i'),(35.35,V_(dn,bend=.96)),(36.0,V_(W_BRAWL,bend=.2)),(36.35,st),(40.,st)]) if t<36.35 else st,t,vpos,yv,wind=(.14,.12,.03))
        if t<37.15:u=sm(t,34.,37.15);u=sm(t,34.3,36.3);S['cam']=(lp((-2.9,-6.7,2.3),(-.7,-10.3,4.5),u)+A([.25,.35,-.1])*sm(t,36.,37.15),lp((-.40,-2.15,.95),(2.05,-1.40,.62),u),lp(51,54,u));S['roll']=lp(-5,2,u);S['skip']=[(-1,-4.7),(-1,-8.2),(1,-8.2),(1,-4.7)]
        else:u=sm(t,37.15,40.);v=sm(t,38.0,39.6);S['cam']=(lp(lp((2.35,-4.75,1.05),(2.10,-4.95,1.15),u),(1.05,-6.0,1.45),v),lp((3.72,-1.15,1.14),(1.75,-1.35,1.12),v),lp(46,50,v));S['roll']=lp(8,-5,u)
        S['side']=1;S['light']=dict(sh=7.,focus=A([1.,-1.5,0]),r2='#8B5CF6',r2k=.45)
        def fx_(GR,GV,S):
            stoneV(t);b=GV['back'];bn=GV['backn'];e=GR['L']['emit'];lock(b+bn*.012,bn,t,1.,.105);an=math.atan2(e[1]-PB[1],e[0]-PB[0]);near=t>36.12
            if not near:Q=[b+bn*.06,e]
            else:   # the line now runs round the back of the pillar and out to his wrist
                Q=wrap(b+bn*.06,e,1.02,.515,-1) if t>36.9 else wrapu(b+bn*.06,e,1.12)
                for i in(3,6,8):
                    if i<len(Q)-1:stream(Q[i],nz(Q[i]-A([PB[0],PB[1],1.02]))+A([0,0,.3]),t+i,16,(1.,3.6),.5,.30,i,.007,(EH,WH,VC))
            cable(hug(GV,Q),t,.10+.12*sm(t,37,40),.013,.010,1.2,1)
            if t>=34.95:q_=hitp+A([0,0,.02]);cracks(q_,1.35,eo(t,34.95,35.2,2),12,14,.036,hot=.8*pulse(t,34.95,.6)+.15);flash(q_+A([0,0,.2]),.95,1-cl((t-34.95)/.13),(WH,EH,INKC),6);sparks(q_,t,34.95,54,(0,0,1),.9,(2,8),.6,91);spikes(q_,t,34.95,1.7,18,.38,.9,DUST,3);dust(q_,t,34.95,20,.20,1.1,2.1,.5,(0,0,0),12,'du2');shockwave(q_,t,34.95,3.2,.5,.3,DUST,1.,40,5);C.fr.add(FLC.mesh(t-34.95 if t<37.2 else 9))
            for k in range(12):
                ts=34.2+.31*k
                if ts<t<ts+.6:p=crv(kk,ts);dust(p,t,ts,6,.09,.5,.7,.18,(0,0,0),k+3,'du2')
            lines(t,nz(v),GR['ch'],22,(1.1,.9),(.5,1.4),.008,WH,.5,4,14.,5.,0,.45)
        S['fx']=fx_;return
    if t<46.0:   # ================ ANCHOR 3: the crossguard. His own weight loads the line
        ch=charge(t);vpos=kf(t,[(40.,A([.95,-.30,0]),'l'),(43.6,A([1.10,.25,0]),'l'),(46.,A([1.50,2.55,0]),'l')]);d_=np.linalg.norm(vpos-A([1.10,.25,0]));yv=yw(.15,1.) if t<43.6 else yw(-.10,1.);ph=(d_*pi/.72+.6) if t>=43.6 else .6+(t-40)*.4;st=walk(ph,.36,.16,bend=.26+.10*ch,hp=.0,HL=(.46,-.20,-.38),HR=(-.46,-.20,-.38));S['V']=fig(st,t,vpos,yv,wind=(-.05,-.16,.03));S['V']['tilt']=.10*ch
        hk=42.22;gx=A([S0[0],S0[1],0])
        if t<43.6:
            pos=kf(t,[(40.,A([-.55,-2.70,.62])),(40.55,A([-1.15,-3.25,.92]),'l'),(41.15,A([-1.98,-4.02,.80]),'l'),(41.6,A([-2.35,-4.22,.60])),(43.6,A([-2.45,-4.25,.56]))]);yr=yw(-.8,-.62)+1.9*sm(t,40.9,41.7);dv=P(FL=(.14,.44,.30),FR=(-.13,.60,.16),fpL=1.,fpR=1.1,bend=.10,twist=-.35,hp=-.45,HL=(.34,-.36,.20),HR=(-.40,.10,-.10),kL='fist',kR='fist',dgR=1,dgL=0,eL=(1.,.2,.2));pl=V_(R_KNEEL,dgL=0,HL=(.22,-.44,.16),HR=(-.38,-.02,-.20),bend=.22,twist=-.35,hy=.3);u_=sm(t,41.0,41.6)
            S['R']=fig(pk(t,[(40.,dv),(41.0,dv),(41.6,pl),(43.6,V_(pl,bend=.30,HL=(.18,-.34,.10)))]),t,lp(pos,A([pos[0],pos[1],0]),u_),yr,lean(yr,1.05*(1-u_)),(.2,.2,.04),lp((0,0,.95),(0,0,0),u_))
            if t<41.15:u=eo(t,40.,40.45);S['cam']=(A([-4.6,-6.6,1.0])+A([.3,.5,0])*sm(t,40.,41.15),lp((1.2,-1.8,1.1),(-1.75,-3.15,1.0),u),lp(52,46,u));S['roll']=lp(-10,5,u);S['skip']=[(-1,-4.7),(-1,-1.2)]
            else:u=sm(t,41.15,43.4);c_=XG(SWZ);S['cam']=(c_+lp((-.75,-1.75,.30),(-.42,-1.42,.14),u),c_+A([.06,0,.03]),lp(40,34,u));S['roll']=lp(-9,4,u);S['light']=dict(sh=2.,r2='#8B5CF6',r2k=.9*sm(t,42.2,42.4));S['hideR']=t>41.2
        else:
            S['R']=breathe(fig(V_(R_GUARD,dgL=0,HL=(.20,-.36,-.12),bend=.34),t,lp((.95,4.0,0),RC,sm(t,43.6,45.6)),yw(.1,-1.),wind=(.05,.14,.02)),t,1.6,5.);u=1-(1-cl((t-43.6)/2.3))**2.6;S['cam']=(lp((-1.5,-8.0,2.4),(-.1,-11.3,5.6),u)+A([.12,.25,0])*(t-43.6)/2.4,lp((.60,-1.10,1.0),(.42,-.10,.55),u),lp(60,69,u));S['roll']=lp(6,-1,u);S['skip']=[(-1,-4.7),(-1,-8.2),(1,-4.7),(1,-8.2)];S['light']=dict(sh=8.,focus=A([1.,0,0]),r2='#8B5CF6',r2k=.6)
        S['side']=1;S['light']=S['light'] or dict(sh=3.,r2='#8B5CF6',r2k=.4)
        def fx_(GR,GV,S):
            stoneV(t);C.fr.add(FLC.mesh(9));cracks(A([-.55,-2.05,.02]),1.35,1.,12,14,.036,hot=.15);C.fr.add(WEDGE);b=GV['back'];bn=GV['backn'];lock(b+bn*.012,bn,t,1.,.105);g=XG(SWZ+.01);w=clock(t)
            if t<41.15:cable(hug(GV,wrap(b+bn*.06,GR['L']['emit'])),t,.15,.013,.012,1.2,1)
            else:
                side_=nz(A([PB[0]-S0[0],PB[1]-S0[1],0]));tu=2*pi*2.4*sm(t,41.35,42.15);n=int(4+40*sm(t,41.35,42.15));an=np.linspace(0,tu,n);coil=[g+A([math.cos(SWA)*(.135+.055*a_/(2*pi)),math.sin(SWA)*(.135+.055*a_/(2*pi)),0])+(A([0,0,1.])*math.sin(a_)*.078+nz(A([-math.sin(SWA),math.cos(SWA),0]))*math.cos(a_)*.084) for a_ in an];main=hug(GV,wrap(b+bn*.06,coil[0]));cable(main,t,ch,.0135,.010+.020*ch,1.4+ch*2,1)
                if t<43.7 and n>5:cable(coil,t,ch,.0125,0,.3,3,0,.25)
                elif t>=43.7:cable(coil[::3],t,ch,.0125,0,.3,3,0,.25)
                tipc=coil[-1]
                if t<hk:hd=lp(g+A([.75,.15,.35]),tipc,sm(t,41.2,41.4));star(tipc if t>41.35 else hd,.10,VI,5,t*7,.3,1,0,.05);star(tipc if t>41.35 else hd,.055,WH,5,-t*7,.3,1,0,.08)
                fn=nz(C.cam['pos']-g);lk=g+A([math.cos(SWA)*.23,math.sin(SWA)*.23,0])+nz(fn*A([1,1,0]))*.092
                if t>hk-.10:lock(lk,nz(fn*A([1,1,0])),t,sm(t,hk-.10,hk),.078)
                if t>=hk:e_=(clock(t)-clock(hk))*2.4;sparks(lk,hk+e_,hk,46,fn+A([0,0,.3]),.9,(1.,5),.6,97,4.,.007,(VC,VI,WH,EH));flash(lk,.30,1-cl((t-hk)/.18),(WH,VI,INKC),4)
            if t>43.6:
                for ts in(44.20,44.74,45.28,45.80):p=vposat(ts);dust(A([p[0],p[1]+.1,0]),t,ts,12,.14,.7,1.2,.25,(0,0,0),int(ts*7),'du2');shockwave(A([p[0],p[1],0]),t,ts,1.5,.35,.14,DUST,1.,26,int(ts*5));cracks(A([p[0]+(.2 if int(ts*2)%2 else -.2),p[1],0]),.5,eo(t,ts,ts+.15),7,int(ts*9),.022,hot=.0)
            if t<41.15:lines(t,nz(A([-.8,-.62,0])),GR['ch'],34,(1.2,1.),(.6,1.8),.009,WH,.7,4,18.,6.,0,.42)
        S['fx']=fx_;return
    if t<57.6 or t<58.0:return part3(t,S)
    part4(t,S)
FLC=Chunks(30,33,lambda q,n:np.c_[-.55+q.normal(0,.2,n),-2.05+q.normal(0,.2,n),q.uniform(.02,.1,n)],lambda q,n,p:np.c_[(p[:,0]+.55)*7,(p[:,1]+2.05)*7,q.uniform(1.2,4.,n)],(.03,.17),'rub')
def vposat(t):return kf(t,[(43.6,A([1.10,.25,0]),'l'),(46.,A([1.50,2.55,0]),'l')])
def crv(K,t):   # smooth path through timed points
    T=[a for a,_ in K];t=max(T[0],min(T[-1]-1e-6,t));i=max(j for j in range(len(T)) if T[j]<=t);i=min(i,len(T)-2);p=[K[max(0,i-1)],K[i],K[i+1],K[min(len(K)-1,i+2)]];h=p[2][0]-p[1][0];u=(t-p[1][0])/h;m1=(p[2][1]-p[0][1])/max(1e-6,p[2][0]-p[0][0])*h;m2=(p[3][1]-p[1][1])/max(1e-6,p[3][0]-p[1][0])*h;return (2*u**3-3*u*u+1)*p[1][1]+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*p[2][1]+(u**3-u*u)*m2
def wrapu(a,e,z):   # while he is still running round the pillar: the line touches the near (south) face first
    c=A([PB[0],PB[1]]);r=RP_;aa=math.atan2(a[1]-c[1],a[0]-c[0]);ta=aa+math.acos(min(1,r/np.linalg.norm(a[:2]-c)));ae=math.atan2(e[1]-c[1],e[0]-c[0]);de=np.linalg.norm(e[:2]-c);tb=ae-(math.acos(r/de) if de>r else 0)
    while ta<0:ta+=2*pi
    while tb<ta-pi:tb+=2*pi
    if tb<=ta:return [a,e]
    n=8;return [A(a,float)]+[A([c[0]+r*math.cos(ta+(tb-ta)*i/(n-1)),c[1]+r*math.sin(ta+(tb-ta)*i/(n-1)),z]) for i in range(n)]+[A(e,float)]
