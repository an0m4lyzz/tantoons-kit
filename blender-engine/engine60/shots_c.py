# 0:46 - 1:08: cornered, the wedge, silence, the slingshot, the throne
def tail_line(S,GV,t,ch,vib,spk=1.6,hang=True):   # knight -> pulley pillar -> crossguard, with the coil and both locks
    b=GV['back'];bn=GV['backn'];lock(b+bn*.012,bn,t,1.,.105);R,T=S['swx'];g=T+R@A([0,0,.01]);x=R[:,0];y=R[:,1];z=R[:,2];an=np.linspace(0,2*pi*2.4,34);coil=[g+x*(.105+.055*a/(2*pi))+z*math.sin(a)*.062+y*math.cos(a)*.068 for a in an];M_=wrap(b+bn*.06,coil[0],1.02,.565,-1);cable(M_,t,ch,.0135,vib,spk,1);cable(coil[::2],t,ch,.0125,0,.3,3,0,.25);fn=nz((C.cam['pos']-g)*A([1,1,0]));lock(g+x*.20+fn*.075,fn,t,1.,.078);return M_
def debris_(t):stoneV(t);C.fr.add(FLC.mesh(9));cracks(A([-.55,-2.05,.02]),1.35,1.,12,14,.036,hot=.12)
def under(k=.5):return [(A([.6,5.55,.1]),'#FF6B00',2.6,k)]
def part3(t,S):
    yv=yw(-.24,1.);S['sword']=SWT(t);ch=1.
    V0=V_(W_BRAWL,twist=-.30,bend=.30,hp=-.02,HL=(.34,-.46,-.06),HR=(-.44,-.20,-.12));dr=V_(W_BRAWL,HR=(-.62,.24,.26),HL=(.26,-.58,-.02),twist=-1.05,hy=.95,bend=.06,hip=(-.06,.08,-.22),eR=(-1.,.7,.3));pn=V_(W_BRAWL,HR=(-.02,-.64,-.08),HL=(.44,.10,-.20),twist=.95,hy=-.80,bend=.50,hp=-.10,hip=(.02,-.30,-.34),FL=(.28,-.62,0),FR=(-.30,.52,.02),fpR=.8,eR=(-1.,.1,.4))
    if t<49.4:st=walk(3.1+ (t-46.)*2.2,.30,.12,bend=.24,HL=(.40,-.36,-.16),HR=(-.46,-.22,-.24));p=mixp(st,V0,sm(t,46.6,47.3));p=mixp(p,dr,sm(t,48.2,49.3)*.7);vp=lp((1.50,2.60,0),VEND,sm(t,46.,47.1))
    else:p=pk(t,[(49.4,mixp(V0,dr,.7)),(52.05,V_(dr,twist=-1.12)),(52.16,V_(dr,twist=-1.16)),(52.42,pn,'i'),(52.9,V_(pn,twist=1.10,bend=.52)),(53.09,V_(pn,twist=1.05,bend=.34,HR=(-.04,-.58,.20))),(54.4,V_(pn,twist=.7,bend=.26,hp=-.35,HR=(-.10,-.54,.16))),(56.,V_(W_BRAWL,bend=.40,hp=-.40)),(57.4,V_(W_BRAWL,bend=.30,hp=-.1,twist=.1,hy=.3))]);vp=VEND+A([-.10,.34,0])*ei(t,52.16,52.42)
    S['V']=breathe(fig(p,t,vp,yv,wind=(.06,-.20,.05)),t,.8)
    if t>=57.8:S['V']['eyeo']=.55+1.35*eo(t,57.80,57.93,2)
    crn=V_(R_GUARD,dgL=0,HL=(.32,-.20,-.24),HR=(-.32,-.16,-.26),bend=.20,hp=.12,twist=-.30,hy=.26,hip=(.02,.02,-.14));smk=V_(R_GUARD,dgL=0,HL=(.34,-.12,-.32),HR=(-.36,-.08,-.34),bend=.26,twist=-.34,hy=.32,hp=.02,hr=.10,side=.10,hip=(.05,0,-.18));lw=V_(smk,bend=.52,hip=(.05,.02,-.36),hp=-.28);fl_=V_(R_KNEEL,dgL=0,FL=(.34,-.42,0),FR=(-.26,.30,.03),hip=(.02,.0,-.60),bend=1.02,hp=-.70,HL=(.36,-.40,-.24),HR=(-.40,.10,-.20),twist=-.1)
    wu=V_(R_KNEEL,dgL=0,FL=(.30,-.46,0),FR=(-.22,.32,.03),hip=(.0,.04,-.56),bend=.30,twist=-.95,hy=.85,hp=-.10,HL=(.24,-.44,.02),HR=(-.46,.16,.26),eR=(-1.,.6,.5));th=V_(wu,twist=.80,hy=-.72,bend=.62,HR=(.04,-.42,.02),HL=(.40,.06,-.20),hip=(.02,-.10,-.44),hp=-.24)
    rp=lp(RC+A([.0,-.30,0]),RC,eo(t,46.,46.7));yr=yw(.18,-1.);thr=54.34
    q=pk(t,[(46.,V_(crn,bend=.45)),(46.8,crn),(48.0,crn),(48.9,smk),(51.5,smk),(51.95,lw),(52.2,lw),(52.36,fl_,'i'),(53.05,fl_),(53.75,wu),(54.20,V_(wu,twist=-1.02)),(54.38,th,'i'),(55.,th),(57.,smk)]);
    if t>=thr:q['dgR']=0;q['kR']='open'
    S['R']=breathe(fig(q,t,rp,yr,wind=(.05,.10,.10)),t,1.8 if t<47.5 else .8,5. if t<48 else 2.6)
    if t<49.4:u=sm(t,46.,49.4);S['cam']=(lp((-.05,.95,2.15),(.05,1.45,1.95),u),lp((1.26,4.2,1.18),(1.34,4.3,1.26),u),lp(48,43,u));S['roll']=lp(-6,4,u);S['light']=dict(sh=4.,pts=under())
    elif t<52.:
        R_,T_=S['R']['xf'];hc=R_@rig.body(cast.RV,dict(S['R']))['hc']+T_;u=sm(t,49.4,51.7);S['cam']=(hc+A([-.42+.22*u,-1.62+.40*u,-.40+.05*u]),hc+A([.03,0,-.12+.03*u]),lp(37,32,u));S['roll']=lp(8,-3,u);S['light']=dict(sh=0,r2k=.95,rk=1.);S['side']=1
    elif t<53.1:S['cam']=(A([-2.55,3.35,.72])+A([.35,.25,0])*sm(t,52.,53.1),lp((1.28,3.95,1.22),(1.25,4.25,.98),sm(t,52.1,52.7)),lp(47,43,sm(t,52.2,52.6)));S['roll']=-8+14*sm(t,52.2,52.6);S['light']=dict(sh=4.,pts=under());S['side']=1
    elif t<54.52:u=sm(t,53.1,54.2);S['cam']=(lp((-.35,3.10,.42),(-.10,3.05,.55),u),lp((1.05,4.62,.72),(1.0,4.60,.78),u),lp(46,42,u));S['roll']=lp(-7,6,u);S['light']=dict(sh=0,pts=under(),r2k=.9);S['side']=1
    elif t<56.55:u=eo(t,54.52,54.90);w=sm(t,55.1,56.5);S['cam']=(lp(A([S0[0]-.62,S0[1]-1.62,.34]),A([S0[0]-.72,S0[1]-1.95,.52]),w),lp(A([S0[0]+1.2,S0[1]+1.6,.9]),A([S0[0]+.02,S0[1]-.05,.30+.34*w]),u),lp(40,44,w));S['roll']=lp(12,-4,u)+3*w;S['light']=dict(sh=2.);S['side']=1;S['hideR']=True
    elif t<57.6:u=sm(t,56.55,57.6);S['cam']=(lp((-3.55,-4.75,1.35),(-3.30,-4.55,1.22),u),lp((-1.55,-2.75,1.05),(-1.70,-2.82,1.10),u),lp(46,38,u));S['roll']=lp(-7,8,u);S['light']=dict(sh=3.,r2='#8B5CF6',r2k=.8);S['side']=1;S['skip']=[(-1,-4.7)]
    elif t<57.8:c_=S['sword'][1];S['cam']=(c_+A([-.55,-1.35,.10]),c_+A([.04,0,.02]),34);S['roll']=-6;S['light']=dict(sh=0,r2='#8B5CF6',r2k=1.);S['side']=1
    else:
        R_,T_=S['V']['xf'];G_=rig.body(cast.VK,dict(S['V']));hc=R_@G_['hc']+T_;H=R_@G_['HM'];S['cam']=(hc+H@A([.10,-.98,-.12]),hc+H@A([0,-.05,.03]),27);S['roll']=5;S['light']=dict(sh=0,r2='#8B5CF6',r2k=.8)
    def fx_(GR,GV,S):
        debris_(t);vb=.030+.012*sm(t,56.5,57.5);vb=0 if t>=57.6 else vb;tail_line(S,GV,t if t<57.6 else 57.6,ch,vb,2.+3*sm(t,56.5,57.4));w=clock(t)
        if t<55.0:C.fr.add(WEDGE)
        if t<52.1:
            for i in range(3):ph=(t*.9+i*.33)%1;dust(A([-.6+1.3*i,5.55,.0]),ph,0,5,.10,.9,.4,.8,(0,0,.3),i*5+int(t*.9+i*.33),'du3')
            embers(w*1.5,A([1.1,5.5,1.1]),(1.6,.5,1.4),70,.016,1.5,77)
        k=sm(t,48.6,49.4)*(1-sm(t,49.4,49.5)) if t<49.5 else sm(t,51.6,52.1)*(1-sm(t,52.42,52.5))
        if k>.03 and GV is not None:   # air packed round the fist
            h=GV['R']['h'];q_=np.random.RandomState(int(t*30));D=q_.normal(size=(26,3));D/=np.linalg.norm(D,axis=1)[:,None];ph=(q_.random(26)*.5+.25);darts(h+D*ph[:,None],-D,.16*k,.006,WH,.75*k,0)
        if 52.30<t<52.95:
            h=GV['R']['h'];slash(vp+A([0,0,1.55]),A([-.24,1.,0]),A([-1.,-.24,0]),1.02,-1.7,-1.7+2.2*sm(t,52.26,52.45),.24*(1-sm(t,52.5,52.72)),1.,CR,L_('#ffd8c8'));f=nz(A([-.24,1.,.02]));lines(t,f,h+f*.9,54,(.75,.75),(.6,2.2),.012,WH,.85*(1-sm(t,52.6,52.95)),5,26.,4.6);shockwave(h+f*.35,t,52.42,1.5,.36,.35,ASH,1.,30,8,f);sparks(h+f*.2,t,52.42,34,f,.35,(5,13),.4,95,2.,.012,(EH,WH,CR));dust(A([1.0,5.2,.05]),t,52.46,14,.18,.9,1.6,.7,(0,1.6,.3),7,'du2')
        if thr<=t<54.52:
            a=t-thr;o=lp(A([.85,4.25,.95]),A([S0[0],S0[1]-.1,.2]),a/.62);d=nz(A([S0[0],S0[1]-.1,.2])-A([.85,4.25,.95]));dagfly(o,d,t);lines(t,d,o,22,(.3,.3),(.5,1.4),.008,VC,.8,3,14.,3.)
            slash(GR['ch'],nz(A([-.6,-.8,0])),A([0,0,1.]),.62,-1.0,1.0,.09*(1-a/.18),1.)
        if 54.52<=t<56.55:
            tgt=A([S0[0]-.01,S0[1]-.30,.13]);src=A([S0[0]+2.7,S0[1]+3.9,1.15]);src=A([S0[0]+1.4,S0[1]-2.4,.75]);d=nz(tgt-src);u=cl((t-54.60)/.37)
            if t<55.0:
                if u>0:o=lp(src,tgt-d*.28,u**1.2);dagfly(o,d,t);lines(t,d,o,20,(.25,.25),(.3,.9),.006,VC,.8,3,12.,2.)
            else:
                e=clock(t)-clock(55.0);C.fr.add(WCH.mesh(e*1.0));k_=e*1.0;R0=RZ(e*7)@RX(e*5);C.fr.add(place(DAG['full'],R0@fdir(d),tgt-d*.2+A([-.5,-.4,1.5])*k_+A([0,0,-4.9*k_*k_])))
                flash(tgt,.36,1-cl((t-55.0)/.16),(WH,VI,INKC),5);sparks(tgt,e*1.5,0,80,-d+A([0,0,.7]),.85,(1.5,7),.8,99,5.,.009,(VC,VI,WH,EH));sparks(tgt,e*1.5,0.01,40,(0,0,1),.9,(1,4),.9,98,5.,.011,(EM,EH));dust(tgt,e*1.4,0,14,.13,1.1,1.0,.35,(0,0,0),5,'du1');cracks(S0,1.0,eo(t,55.0,55.3),9,21,.03,hot=1.)
        if t>=56.55:
            C.fr.add(WCH.mesh(9)) if t<57.6 else None;k_=sm(t,56.55,57.5) if t<57.6 else 1.;q_=A([S0[0],S0[1],.03]);cracks(S0,1.0,1.,9,21,.03,hot=1.)
            if t<57.6:stream(q_,(0,0,1),t,int(12+50*k_),(1,4.5),.8,.4,6,.009);[C.fr.add(Mesh((rocks_(1,70+i)[0]*.03+q_+A([.2*math.cos(i*1.3),.2*math.sin(i*1.3),.05+.25*((t*2.2+i*.17)%1)*(1-((t*2.2+i*.17)%1))*4*.5])),RT.astype(np.int32),'rub',.7,True)) for i in range(8)]
            g=S['swx'][1]
            for i in range(int(3+3*k_)):p=g+rnd3(i,int((t if t<57.6 else 57.6)*30))*.10;ribbon(zig(p,p+rnd3(i+50,int((t if t<57.6 else 57.6)*30))*.26,i+int(t*30) if t<57.6 else i,.035,6),.0035,VC if i%2 else WH,1.,0)
        if t>=55.0 and t<56.55:pass
    S['fx']=fx_
def rnd3(i,f):q=np.random.RandomState((i*7919+f*104729)%2**31);v=q.normal(size=3);return v/np.linalg.norm(v)
def fdir(d):z=nz(d);x=nz(np.cross(A([0,0,1.]),z));return np.stack([x,np.cross(z,x),z],1)
def dagfly(o,d,t):M=fdir(d);C.fr.add(place(DAG['full'],M,o));ribbon([o-d*.9,o-d*.45,o],A([.001,.012,.018]),VI,.9,0);ribbon([o-d*.6,o-d*.3,o],A([.0005,.005,.008]),VC,1.,0)
# ---- the slingshot path: out of the floor, round the pillar, into his back
HIT=59.20;VK_=A([1.45,3.49,0])
def swfly(t):
    K=[(58.0,A([S0[0],S0[1],1.18])),(58.12,A([-1.55,-3.05,1.75])),(58.34,A([1.6,-3.15,1.85])),(58.52,A([4.05,-2.75,1.62])),(58.68,A([5.05,-1.35,1.55])),(58.84,A([4.35,.35,1.62])),(59.02,A([2.75,1.95,1.72])),(59.20,A([1.66,2.86,1.70]))]
    p=crv(K,t);v=(crv(K,t+.01)-crv(K,t-.01));d=nz(v) if t>58.03 else A([.3,0,1.]);u=sm(t,58.02,58.16);up=nz(lp((0,0,1.),d,u));fl=sm(t,58.95,59.17)   # pommel first along the flight, then it turns flat
    x=nz(np.cross(up,A([0,0,1.])+1e-3));n=np.cross(up,x);R=np.stack([x,n,up],1);R=R@RZ(1.57*0+ (t-58.1)*9.*(1-fl)*u)
    if fl>0:   # flat side swings round to meet the back plate
        d1=nz(A([-.24,1.,0]));zz=nz(lp(up,nz(A([.86,.20,.50])),fl));yy=nz(lp(n,d1,fl)-zz*(lp(n,d1,fl)@zz));R=np.stack([np.cross(yy,zz),yy,zz],1)
    return R,p,d
def koarc(t):   # the knight: launched off his feet, over Riven, into the throne
    a=(t-59.25)/(60.45-59.25);p0=VK_+A([0,0,1.30]);p1=A([.05,TH[1]-.30,1.95]);return lp(p0,p1,a)+A([0,0,1.15*4*a*(1-a)*.62])
CR_=None
def part4(t,S):
    d1=nz(A([-.24,1.,0]));yv=yw(d1[0],d1[1]);W0=V_(W_BRAWL,bend=.30,hp=-.1,twist=.1,hy=.3);S['wk']=1.
    duck=V_(R_KNEEL,dgL=0,FL=(.32,-.40,0),FR=(-.24,.30,.03),hip=(.02,.0,-.60),bend=1.05,hp=-.62,HL=(.30,-.34,.06),HR=(-.32,-.30,.02),kL='open',kR='open')
    if t<HIT+.05:
        S['V']=fig(pk(t,[(58.,W0),(58.35,V_(W0,twist=.55,hy=.75,bend=.12,hip=(.04,0,-.12))),(59.1,V_(W0,twist=.75,hy=.95,bend=.06,hip=(.05,0,-.10),HL=(.50,-.10,-.10),HR=(-.40,-.40,.02))),(59.2,V_(W0,twist=.30,hy=.4,bend=-.30,HL=(.56,.10,.02),HR=(-.56,.06,.02),hip=(0,-.14,-.10),hp=.35),'i')]),t,VK_,yv,wind=(-.10,-.14,.03));S['R']=fig(pk(t,[(58.,V_(R_GUARD,dgL=0,dgR=0,HL=(.34,-.12,-.32),HR=(-.36,-.08,-.34),bend=.4,hip=(.05,0,-.30))),(58.8,V_(R_GUARD,dgL=0,dgR=0,bend=.4,hip=(.05,0,-.30))),(59.05,duck)]),t,RC,yw(.18,-1.),wind=(.05,.10,.1))
        R,p,d=swfly(t);S['sword']=(R,p)
        if t<58.62:u=sm(t,58.0,58.55);S['cam']=(lp((-.9,-7.4,1.7),(.4,-7.3,1.9),u),lp(A([S0[0]+.35,S0[1],1.35]),p*A([1,1,1])+A([-.35,0,-.05]),sm(t,58.0,58.22)),lp(46,52,u));S['roll']=lp(6,-12,u)
        else:u=sm(t,58.62,59.2);S['cam']=(lp((-1.35,2.05,1.25),(-1.15,1.75,1.15),u),lp(p+A([-.55,.35,-.05]),A([1.50,3.10,1.60]),sm(t,58.92,59.16)),lp(52,46,u));S['roll']=lp(-10,9,u);S['side']=1
        S['light']=dict(sh=0,r2='#8B5CF6',r2k=.9)
        def fx_(GR,GV,S):
            debris_(t);C.fr.add(WCH.mesh(9));b=GV['back'];bn=GV['backn'];lock(b+bn*.012,bn,t,1.,.105);g=p+R@A([0,0,.02]);an=math.atan2(p[1]-PB[1],p[0]-PB[0])
            Q=wrap(b+bn*.06,g,1.3,.565,-1) if t<58.50 else [b+bn*.06,g];cable(Q,t,1.,.015,.03,4.,1);cracks(S0,1.3,1.,13,21,.045,hot=1.)
            tr=[swfly(max(58.0,t-.014*i))[1] for i in range(12)][::-1]
            if t>58.06:ribbon(tr,np.linspace(.002,.11,12),EM,.85,0);ribbon(tr,np.linspace(.001,.06,12),EH,1.,0);ribbon(tr,np.linspace(.0005,.025,12),WH,1.,0);lines(t,d,p,46,(1.2,1.2),(.8,2.6),.012,WH,.8,4,30.,6.,0,.45);lines(t,d,p,18,(1.,1.),(.6,2.),.012,VC,.9,5,30.,6.,0,.4)
            flash(A([S0[0],S0[1],.4]),1.1,1-cl((t-58.0)/.10),(WH,VI,INKC),3);sparks(A([S0[0],S0[1],.1]),t,58.0,90,(.3,0,1),.7,(4,12),.7,111);C.fr.add(PLK.mesh(t-58.));dust(A([S0[0],S0[1],.05]),t,58.0,18,.22,1.1,2.,.9,(0,0,0),12,'du2');spikes(A([S0[0],S0[1],0]),t,58.0,1.6,18,.32,1.4,DUST,3)
            if 58.44<t<58.9:stream(A([PB[0]+.45,PB[1]-.2,1.4]),d,t,60,(3,9),.5,.35,6,.012)
            if t>=HIT:flash(b,1.15,1.,(WH,VI,INKC),4)
        S['fx']=fx_;return
    # ---- 59.25: blasted off his feet
    fly=P(FL=(.20,.42,.20),FR=(-.20,.60,.06),fpL=.9,fpR=1.,hip=(0,0,0),bend=-.52,twist=.12,side=.08,hp=.55,HL=(.52,.34,-.02),HR=(-.54,.26,.10),kL='claw',kR='claw',eL=(1.,.2,-.4),eR=(-1.,.2,-.4),knL=(.2,-1,-.2),knR=(-.2,-1,-.2));crash=P(FL=(.26,.02,.12),FR=(-.24,.30,.20),fpL=.4,fpR=.8,bend=.55,twist=-.2,side=.18,hp=-.2,HL=(.60,-.10,.20),HR=(-.58,-.06,.14),kL='claw',kR='claw',eL=(1.,.4,-.2),eR=(-1.,.4,-.2))
    sit=P(FL=(.40,-.74,.02),FR=(-.34,-.52,.02),fpL=-.35,fpR=-.30,fyL=.45,fyR=-.35,hip=(0,0,-.86),bend=.34,twist=.16,side=.16,hp=-.50,hy=-.20,hr=.22,HL=(.52,-.18,-.38),HR=(-.50,-.12,-.42),kL='relax',kR='relax',eL=(1.,.5,.1),eR=(-1.,.5,.1),knL=(.5,-1,.7),knR=(-.4,-1,.8))
    LK=60.45
    if t<63.0:
        S['R']=breathe(fig(pk(t,[(59.25,duck),(60.0,duck),(61.2,V_(duck,bend=.7,hp=.0,HL=(.32,-.30,-.30),HR=(-.34,-.24,-.32)))]),t,RC,yw(.18,-1.)+(2.6*sm(t,60.4,61.4)),wind=(-.05,.30,.1) if t<60.3 else (.05,.1,.05)),t,1.)
        if t<LK:c_=koarc(t);u=(t-59.25)/1.2;S['V']=fig(pk(t,[(59.25,fly),(60.1,V_(fly,bend=-.35,HL=(.60,.20,.16),HR=(-.60,.16,.22))),(60.45,V_(fly,bend=-.1))]),t,c_,yv,lean(yv,.70+.75*u,.35*u),(-.05,-.70,.06),(0,0,1.25))
        else:   # through the back of the throne and down with it
            a=clock(t)-clock(LK);e=sitfig(t,sit);q=fig(pk(a,[(0,V_(fly,bend=-.1)),(.20,crash,'o'),(.45,V_(crash,bend=.70,hp=-.5)),(1.15,sit)]),t,koarc(LK)+A([0,.15,-.9*a*a])*min(1,a*3),yv,lean(yv,1.45,.35),(.05,-.20,.1),(0,0,1.25));q['xf']=blendx(q['xf'],e['xf'],sm(a,.05,1.12),(0,0,1.25));S['V']=q
        S['sword']=swfall(t);S['dV']=1
        if t<60.35:u=sm(t,59.25,60.35);cc=koarc(t);S['cam']=(A([-3.05+.55*u,lp([3.0],[5.6],u)[0],1.05]),lp(cc+A([-.10,-.45,-.40]),cc+A([0,.1,-.15]),u),lp(52,50,u));S['roll']=lp(-12,-4,u);S['side']=1;S['light']=dict(sh=4.)
        else:u=eo(t,60.35,61.3);w=sm(t,61.2,63.);S['cam']=(lp(lp((-1.55,4.25,1.0),(-1.05,3.95,1.35),u),(-.75,4.4,1.55),w),lp((.05,9.0,2.0),(.02,8.9,1.45),w),lp(50,42,w));S['roll']=lp(-9,0,u);S['light']=dict(sh=5.)
        def fx_(GR,GV,S):
            debris_(t);C.fr.add(WCH.mesh(9));C.fr.add(PLK.mesh(9));b=GV['ch']
            if t<LK:
                a0=t-59.25;f=nz(d1+A([0,0,.25]));o=VK_+A([0,-.30,1.70]);flash(o,1.1,1-cl(a0/.16),(WH,VI,INKC),4);sparks(o,t,59.24,100,f,.7,(4,14),.7,121,5.,.015,(WH,VI,VC,EH));lines(t,f,b,70,(1.7,1.7),(1.,3.4),.013,WH,.8,5,30.,9.,0,.6);dust(A([VK_[0],VK_[1],0]),t,59.24,22,.22,1.,2.8,.6,(0,0,0),12,'du2');shockwave(o,t,59.24,3.0,.42,.45,ASH,1.,44,8,d1);shockwave(VK_,t,59.24,3.6,.5,.35,DUST,1.,44,9)
                for i in range(6):   # the snapped line whips behind him
                    q_=GV['back']+A([0,0,0]);ribbon(zig(q_,q_-d1*(.5+.16*i)+A([.25*math.sin(t*30+i),0,.25*math.cos(t*26+i)]),i+int(t*30),.08,7),.007,VC if i%2 else VI,1.,0)
            else:
                e=clock(t)-clock(LK);im=A([0,TH[1]+.1,2.0]);C.fr.add(THC.mesh(e if t<62.9 else 9));C.fr.add(THC2.mesh(e if t<62.9 else 9));flash(im+A([0,-.5,0]),1.7,1-cl((t-LK)/.16),(WH,EH,INKC),9);sparks(im,e,0,110,(0,-1,.5),1.,(3,12),1.,131,6.,.016,(EH,EM,WH));dust(A([0,TH[1],.8]),e,.02,30,.27,1.7,2.4,1.5,(0,-.4,.1),4,'du3');dust(A([0,7.9,.4]),e,.12,24,.21,1.7,2.6,.5,(0,-.5,0),8,'du1');shockwave(A([0,8.2,.74]),e,0,3.8,.55,.5,DUST,1.,46,5);lines(t,A([0,0,1.]),im,1,(1,1)) if 0 else None
        S['fx']=fx_;return
    S['dV']=1;S['sword']=swfall(t);drop=64.22
    if t<65.55:
        p=pk(t,[(63.,V_(sit,HR=(-.40,-.44,-.14),fR=(-.2,-.9,.3),hp=-.34,hr=.10)),(63.7,V_(sit,HR=(-.42,-.46,-.10),fR=(-.2,-.9,.3),hp=-.30,hr=.08)),(64.0,V_(sit,HR=(-.42,-.44,-.14),fR=(-.2,-.9,.1),hp=-.40,hr=.14)),(64.22,V_(sit,HR=(-.50,-.20,-.46)),'i'),(64.32,V_(sit,HR=(-.50,-.20,-.44))),(65.55,V_(sit,hp=-.80,hr=.27))]);S['V']=sitfig(t,p);S['V']['hcrack']=1;fk=(1 if math.sin(t*31)+math.sin(t*47)>-.4 else .35)*(1-.75*sm(t,63.6,65.2));S['V']['eyeo']=.20+.75*fk*(1-.6*sm(t,64.2,65.3))
        u=sm(t,63.,65.55);S['cam']=(lp((-1.75,6.05,2.45),(-1.10,6.40,2.15),u),lp((.10,8.64,1.24),(.08,8.70,1.31),u),lp(48,46.5,u));S['roll']=lp(-6,2,u);S['light']=dict(sh=2.6,r2k=.5)
        def fx_(GR,GV,S):
            debris_(t);C.fr.add(THC.mesh(9));C.fr.add(THC2.mesh(9));dust(A([0,8.9,.8]),t,62.3,16,.20,2.6,1.6,1.2,(0,0,.2),4,'du3');dust(GV['R']['h']*A([1,1,0])+A([0,0,.74]),t,drop,8,.07,.6,.5,.15,(0,0,0),6,'du2',z0=.72)
            for i in range(5):ph=(t*.8+i*.21)%1;C.fr.add(Mesh((rocks_(1,80+i)[0]*(.02+.006*i)+A([.5*math.sin(i*2.4),9.2,2.0-1.25*ph*ph])),RT.astype(np.int32),'obs2',.5,True))
            if t>64.95:sparks(A([.1,7.9,.78]),t,64.95,26,(0,-.4,.8),.9,(1.5,5),.45,141,7.,.008);dust(A([.1,7.85,.74]),t,64.95,9,.08,.6,.8,.18,(0,0,0),9,'du2',z0=.72)
        S['fx']=fx_;return
    # ---- the last look: scuffed, breathing, victorious
    ex=V_(R_GUARD,dgL=0,dgR=0,HL=(.32,-.02,-.44),HR=(-.32,-.02,-.44),kL='relax',kR='relax',bend=.12,twist=-.30,hy=.26,hp=-.04,hip=(.05,0,-.05),hroll=.06,side=.08,FL=(.15,-.16,0),FR=(-.16,.14,0),fpR=0,eL=(.8,1.,-.2),eR=(-.8,1.,-.2),knL=(.2,-1,0),knR=(-.4,-1,0));wp=V_(ex,HR=(-.03,-.30,.085),fR=(.9,-.25,.35),nR=(.2,1.,-.2),eR=(-1.,-.1,.0),hy=.36,hr=-.10,hp=-.08);wp2=V_(wp,HR=(.08,-.31,.05));en=V_(ex,hp=.06,hy=.20,hr=.06,bend=.04)
    S['R']=q=breathe(fig(pk(t,[(65.55,V_(ex,bend=.24,hp=-.18)),(65.95,V_(ex,bend=.06,hp=.02)),(66.35,wp),(66.62,wp2),(66.80,wp),(67.15,V_(ex,hp=-.02)),(67.6,en)]),t,A([.55,4.55,0]),yw(-.12,-1.),wind=(.10,.12,.03)),t,1.4,2.6);S['wipe']=sm(t,66.4,66.8);S['V']=sitfig(t,V_(sit,hp=-.80,hr=.27));S['V']['hcrack']=1;S['V']['eyeo']=.22
    R_,T_=q['xf'];hc=A([.55,4.50,1.50]);u=sm(t,65.55,67.7);z=ei(t,67.55,68.,2.);S['cam']=(lp((.02,1.95,1.02),(.16,2.45,1.16),u),lp((.50,4.55,1.20),(.56,4.55,1.34),u),lp(42,36,u));S['roll']=lp(5,-2,u)+20*z;S['light']=dict(sh=2.4,pts=under(.4))
    def fx_(GR,GV,S):
        debris_(t);C.fr.add(THC.mesh(9));C.fr.add(THC2.mesh(9));w=clock(t);embers(w*1.2,A([.5,5.2,1.2]),(1.4,.8,1.4),50,.014,1.2,55)
        k=ei(t,67.30,68.,1.6)
        if k>0:   # the last embers rush the lens and open into the first spark of 0:00
            cp0=C.cam['pos'];R_=C.cam['R'];q_=np.random.RandomState(5);n=90;an=q_.uniform(0,6.28,n);rr=q_.uniform(.05,1.,n);D=np.stack([R_[:,0]*math.cos(a)*r*.5+R_[:,1]*math.sin(a)*r*.9 for a,r in zip(an,rr)]);dist=np.maximum(.32,4.2*(1-((k*1.35+q_.random(n)*.45)%1.45)/1.45));P_=cp0-R_[:,2]*dist[:,None]+D*(dist*.75+.05)[:,None];darts(P_,R_[:,2][None]*.9+D*.9,.05+.42*k*dist*.5,.012*dist**.6,np.where((np.arange(n)%2)[:,None]==0,EH,EM),1.,0)
            c0=cp0-R_[:,2]*1.0+R_[:,0]*.02+R_[:,1]*(-.02);star(c0,.62*max(0,(k-.45)/.55)**1.7,VI,9,t*3,.24,1,0,.05,int(t*30));star(c0,.36*max(0,(k-.45)/.55)**1.7,WH,8,-t*3,.28,1,0,.09,int(t*30)+5)
    S['fx']=fx_
PLK=Chunks(40,43,lambda q,n:np.c_[S0[0]+q.normal(0,.15,n),S0[1]+q.normal(0,.15,n),q.uniform(.0,.2,n)],lambda q,n,p:np.c_[q.normal(1.2,1.8,n),q.normal(0,1.8,n),q.uniform(2.,6.5,n)],(.04,.24),'rub')
def sitfig(t,p):return fig(p,t,(.02,TH[1]-.12,.80),yw(.10,-1.),lean(yw(.10,-1.),-.30),wind=(.03,.05,.0),c=(0,0,0))
def swfall(t):   # bounces off his back, comes down beside the throne much later
    R1,p1,_=swfly(HIT)
    if t<61.0:a=t-59.25;return R1@RX(a*2.6),p1+A([1.5*a,-.9*a,1.8*a-4.9*a*a*.5]) if a<1.0 else (np.eye(3),(0,0,-50))[1]
    rest=A([-.62,8.02,.80])
    if t<64.55:return np.eye(3),A([0,0,-50.])
    a=cl((t-64.55)/.40);b=t-64.95
    if a<1:return RZ(1.50)@RX((-pi/2+.03)*a**1.4-.55*(1-a)),lp(A([-.60,8.0,2.95]),rest,a*a)
    return RZ(1.50)@RX(-pi/2+.03+.10*math.exp(-b*9)*abs(math.sin(b*22))),rest+A([0,0,.05*math.exp(-b*9)*abs(math.sin(b*22))])
