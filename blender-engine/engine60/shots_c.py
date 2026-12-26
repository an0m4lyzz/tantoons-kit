# 0:46 - 1:08: cornered, the wedge, silence, the slingshot, the throne
def tail_line(S,GV,t,ch,vib,spk=1.6,hang=True):   # knight -> pulley pillar -> crossguard, with the coil and both locks
    b=GV['back'];bn=GV['backn'];lock(b+bn*.012,bn,t,1.,.105);R,T=S['swx'];g=T+R@A([0,0,.01]);x=R[:,0];y=R[:,1];z=R[:,2];an=np.linspace(0,2*pi*2.4,34);coil=[g+x*(.135+.055*a/(2*pi))+z*math.sin(a)*.078+y*math.cos(a)*.084 for a in an];M_=hug(GV,wrap(b+bn*.06,coil[0]));cable(M_,t,ch,.0135,vib,spk,1);cable(coil[::2],t,ch,.0125,0,.3,3,0,.25);fn=nz((C.cam['pos']-g)*A([1,1,0]));lock(g+x*.23+fn*.092,fn,t,1.,.078);return M_
def debris_(t):stoneV(t);C.fr.add(FLC.mesh(9));cracks(A([-.55,-2.05,.02]),1.35,1.,12,14,.036,hot=.12)
def under(k=.5):return [(A([.6,5.55,.1]),'#FF6B00',2.6,k)]
def part3(t,S):
    yv=yw(-.24,1.);S['sword']=SWT(t);ch=1.
    V0=V_(W_BRAWL,twist=-.30,bend=.30,hp=-.02,HL=(.34,-.46,-.06),HR=(-.44,-.20,-.12));dr=V_(W_BRAWL,HR=(-.62,.24,.26),HL=(.26,-.58,-.02),twist=-1.05,hy=.95,bend=.06,hip=(-.06,.08,-.22),eR=(-1.,.7,.3));pn=V_(W_BRAWL,HR=(-.02,-.64,-.08),HL=(.44,.10,-.20),twist=.95,hy=-.80,bend=.50,hp=-.10,hip=(.02,-.30,-.34),FL=(.28,-.62,0),FR=(-.30,.52,.02),fpR=.8,eR=(-1.,.1,.4))
    if t<49.4:st=walk(3.1+ (t-46.)*2.2,.30,.12,bend=.24,HL=(.40,-.36,-.16),HR=(-.46,-.22,-.24));p=mixp(st,V0,sm(t,46.6,47.3));p=mixp(p,dr,sm(t,48.2,49.3)*.7);vp=lp((1.50,2.60,0),VEND,sm(t,46.,47.1))
    else:p=pk(t,[(49.4,mixp(V0,dr,.7)),(52.05,V_(dr,twist=-1.12)),(52.16,V_(dr,twist=-1.16)),(52.42,pn,'i'),(52.9,V_(pn,twist=1.10,bend=.52)),(53.09,V_(pn,twist=1.05,bend=.34,HR=(-.04,-.58,.20))),(54.4,V_(pn,twist=.7,bend=.26,hp=-.35,HR=(-.10,-.54,.16))),(56.,V_(W_BRAWL,bend=.40,hp=-.40)),(57.4,V_(W_BRAWL,bend=.30,hp=-.1,twist=.1,hy=.3))]);vp=VEND+A([-.10,.34,0])*ei(t,52.16,52.42)
    S['V']=breathe(fig(p,t,vp,yv,wind=(.06,-.20,.05)),t,.8)
    if t>=57.8:S['V']['eyeo']=.55+1.35*eo(t,57.80,57.93,2)
    crn=V_(R_GUARD,dgL=0,HL=(.32,-.20,-.24),HR=(-.32,-.16,-.26),bend=.20,hp=.12,twist=-.30,hy=.26,hip=(.02,.02,-.14));smk=V_(R_GUARD,dgL=0,HL=(.34,-.12,-.32),HR=(-.36,-.08,-.34),bend=.30,twist=-.30,hy=.14,hp=-.04,hr=.13,side=.10,hip=(.05,0,-.18));lw=V_(smk,bend=.52,hip=(.05,.02,-.36),hp=-.28);fl_=V_(R_KNEEL,dgL=0,FL=(.34,-.42,0),FR=(-.26,.30,.03),hip=(.02,.0,-.60),bend=1.02,hp=-.70,HL=(.36,-.40,-.24),HR=(-.40,.10,-.20),twist=-.1)
    wu=V_(R_KNEEL,dgL=0,FL=(.30,-.46,0),FR=(-.22,.32,.03),hip=(.0,.04,-.56),bend=.30,twist=-.95,hy=.85,hp=-.10,HL=(.24,-.44,.02),HR=(-.46,.16,.26),eR=(-1.,.6,.5));th=V_(wu,twist=.80,hy=-.72,bend=.62,HR=(.04,-.42,.02),HL=(.40,.06,-.20),hip=(.02,-.10,-.44),hp=-.24)
    rp=lp(RC+A([.0,-.30,0]),RC,eo(t,46.,46.7));yr=yw(.18,-1.);thr=54.34
    q=pk(t,[(46.,V_(crn,bend=.45)),(46.8,crn),(48.0,crn),(48.9,smk),(51.5,smk),(51.95,lw),(52.2,lw),(52.36,fl_,'i'),(53.05,fl_),(53.75,wu),(54.20,V_(wu,twist=-1.02)),(54.38,th,'i'),(55.,th),(57.,smk)]);
    if t>=thr:q['dgR']=0;q['kR']='open'
    S['R']=breathe(fig(q,t,rp,yr,wind=(.05,.10,.10)),t,1.8 if t<47.5 else .8,5. if t<48 else 2.6)
    if t<49.4:u=sm(t,46.,49.4);S['cam']=(lp((-.05,.95,2.15),(.05,1.45,1.95),u),lp((1.26,4.2,1.18),(1.34,4.3,1.26),u),lp(48,43,u));S['roll']=lp(-6,4,u);S['light']=dict(sh=4.,pts=under())
    elif t<52.:
        R_,T_=S['R']['xf'];hc=R_@rig.body(cast.RV,dict(S['R']))['hc']+T_;u=sm(t,49.4,51.7);S['cam']=(hc+A([.30-.12*u,-1.66+.42*u,-.30+.06*u]),hc+A([.02,0,-.12+.03*u]),lp(37,31,u));S['hideV']=True;S['roll']=lp(7,-3,u);S['light']=dict(sh=0,r2k=.95,rk=1.);S['side']=1
    elif t<53.1:S['cam']=(A([-2.55,3.35,.72])+A([.35,.25,0])*sm(t,52.,53.1),lp((1.28,3.95,1.22),(1.25,4.25,.98),sm(t,52.1,52.7)),lp(47,43,sm(t,52.2,52.6)));S['roll']=-8+14*sm(t,52.2,52.6);S['light']=dict(sh=4.,pts=under());S['side']=1
    elif t<54.52:u=sm(t,53.1,54.2);S['cam']=(lp((-.35,3.10,.42),(-.10,3.05,.55),u),lp((1.05,4.62,.72),(1.0,4.60,.78),u)+A([.32,-.18,-.04])*eo(t,54.30,54.44),lp(46,42,u)+4*eo(t,54.30,54.44));S['roll']=lp(-7,6,u)-7*eo(t,54.30,54.42);S['light']=dict(sh=0,pts=under(),r2k=.9);S['side']=1
    elif t<56.55:u=eo(t,54.52,54.90);w=sm(t,55.1,56.5);S['cam']=(lp(A([S0[0]+.50,S0[1]-1.45,.32]),A([S0[0]+.74,S0[1]-1.80,.48]),w),lp(A([S0[0]-1.2,S0[1]+1.6,.9]),A([S0[0]-.04,S0[1]-.05,.34+.36*w]),u),lp(50,54,w));S['roll']=lp(12,-4,u)+3*w;S['light']=dict(sh=2.);S['side']=1;S['hideR']=True
    elif t<57.6:u=sm(t,56.55,57.6);dv_=A([.50,.866,0]);sd_=A([.866,-.50,0]);S['cam']=(A([S0[0],S0[1],0])-dv_*lp([2.55],[2.25],u)[0]-sd_*.62+A([0,0,lp([.95],[.80],u)[0]]),A([S0[0],S0[1],0])+dv_*2.2-sd_*lp([.30],[.20],u)[0]+A([0,0,1.10]),lp(66,60,u));S['roll']=lp(-6,6,u);S['light']=dict(sh=3.,r2='#8B5CF6',r2k=.8);S['side']=1;S['skip']=[(-1,-4.7)]
    elif t<57.8:c_=S['sword'][1];S['cam']=(c_+A([.62,-1.36,.16]),c_+A([.10,0,.02]),39);S['roll']=-6;S['light']=dict(sh=0,r2='#8B5CF6',r2k=1.);S['side']=1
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
            h=GV['R']['h'];slash(vp+A([0,0,1.55]),A([-.24,1.,0]),A([-1.,-.24,0]),1.02,-1.7,-1.7+2.2*sm(t,52.26,52.45),.24*(1-sm(t,52.5,52.72)),1.,CR,L_('#ffd8c8'));f=nz(A([-.24,1.,.02]));lines(t,f,h+f*.9,54,(.75,.75),(.6,2.2),.012,WH,.85*(1-sm(t,52.6,52.95)),5,26.,4.6);sparks(h+f*.2,t,52.42,34,f,.35,(5,13),.4,95,2.,.012,(EH,WH,CR));dust(A([1.0,5.2,.05]),t,52.46,14,.18,.9,1.6,.7,(0,1.6,.3),7,'du2')
        if thr<=t<54.52:
            a=t-thr;o=lp(A([.85,4.25,.95]),A([S0[0],S0[1]-.1,.2]),a/.62);d=nz(A([S0[0],S0[1]-.1,.2])-A([.85,4.25,.95]));dagfly(o,d,t);lines(t,d,o,22,(.3,.3),(.5,1.4),.008,VC,.8,3,14.,3.)
            slash(GR['ch'],nz(A([-.6,-.8,0])),A([0,0,1.]),.56,-.8,.9,.07*max(0,1-a/.12),1.)
        if 54.52<=t<56.55:
            tgt=A([S0[0]-.05,S0[1]-.42,.20]);src=A([S0[0]+2.7,S0[1]+3.9,1.15]);src=A([S0[0]+1.4,S0[1]-2.4,.75]);d=nz(tgt-src);u=cl((t-54.60)/.37)
            if t<55.0:
                if u>0:o=lp(src,tgt-d*.22,u**1.2);dagfly(o,d,t);lines(t,d,o,20,(.25,.25),(.3,.9),.006,VC,.8,3,12.,2.)
            else:
                e=clock(t)-clock(55.0);C.fr.add(WCH.mesh(e*1.0));k_=e*1.0;q_=tgt-d*.20+A([-.12,-.35,.35])*min(k_,.36)+A([0,0,-4.9*min(k_,.36)**2]);C.fr.add(place(DAG['full'],fdir(d)@RX(min(k_,.36)*6),q_*A([1,1,0])+A([0,0,max(.03,q_[2])])))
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
HIT=59.20;VK_=A([1.45,3.49,0]);D1=nz(A([-.24,1.,0]));PE_=VK_-D1*.96+A([0,0,1.60]);KL=61.42
_K=[(58.0,A([S0[0],S0[1],SWZ+.06])),(58.10,A([-1.72,-2.95,1.62])),(58.28,A([.40,-3.10,1.80])),(58.46,A([2.90,-2.85,1.64])),(58.62,A([4.75,-2.05,1.55])),(58.76,A([4.95,-.70,1.55])),(58.92,A([3.95,.70,1.58])),(59.06,A([2.65,1.72,1.60])),(59.20,PE_)]
slerp=lambda R0,R1_,u:_Sl([0,1],_Ro.from_matrix(np.stack([R0,R1_])))(cl(u)).as_matrix()
def swfly(t):   # one 300-lb mesh, pommel first the whole way, flat side to the lens. It never flips
    p=crv(_K,t);d=nz(crv(_K,min(59.1999,t+.012))-crv(_K,t-.012)) if t>58.02 else A([.45,0,.9]);d=nz(lp(d,D1,sm(t,59.0,59.17)));y=nz(np.cross(A([0,0,1.]),d));R=np.stack([np.cross(y,d),y,d],1)
    if t<58.16:R=slerp(SWT(58.0)[0],R,sm(t,58.0,58.16))
    return R,p,d
RB_=nz(A([.22,.12,-.95]));RS_=(lambda z,u:np.stack([nz(np.cross(u-z*(u@z),z)),nz(u-z*(u@z)),z],1))(-RB_,A([-.22,-1.0,-.1]));REST=A([-1.06,7.62,1.62])
def swfall(t):   # knocked loose by the hit, it follows him in and crashes flat across the rubble beside him. It stays there
    if t<59.25:return swfly(t)[:2]
    a=cl((t-59.25)/(KL-59.25));R1=swfly(HIT)[0];p=lp(PE_,REST,a)+A([0,0,2.0*4*a*(1-a)])
    if a<1:return slerp(R1,RS_,a)@RX(2*pi*sm(a,0.,1.)),p
    b=t-KL;w=math.exp(-b*8)*abs(math.sin(b*19));return RS_@RX(.09*w),REST+A([0,0,.07*w])
def koarc(t):
    a=(t-59.25)/(60.45-59.25);p0=VK_+A([0,0,1.30]);p1=A([.05,TH[1]+.10,1.85]);return lp(p0,p1,a)+A([0,0,1.05*4*a*(1-a)*.62])
SIT=P(FL=(.52,-.92,.10),FR=(-.34,-.62,.02),fpL=-.55,fpR=-.10,fyL=.75,fyR=-.55,hip=(0,0,-.86),bend=.20,twist=-.16,side=.30,hp=.12,hy=.10,hr=.36,HL=(.60,-.06,-.50),HR=(-.34,-.46,-.40),kL='relax',kR='relax',eL=(1.,.5,.1),eR=(-1.,.5,.1),knL=(.6,-1,.5),knR=(-.8,-1,.45))
YS=yw(-.30,-1.)
def slumped(t,p=None):   # crooked in the ruins of his own throne: one arm dead on the stone, chin on his chest
    b=math.sin(t*1.5)*.012;p=dict(p or SIT);p['bend']+=b;q=fig(p,t,(.16,TH[1]-.42,.60),YS,lean(YS,-.30,.12),wind=(.03,.05,.0),c=(0,0,0));reach(q,'L',A([.90,8.24,.86]));q['hcrack']=1;return q
def part4(t,S):
    d1=D1;yv=yw(d1[0],d1[1]);W0=V_(W_BRAWL,bend=.30,hp=-.1,twist=.1,hy=.3);S['wk']=1.
    duck=V_(R_KNEEL,dgL=0,FL=(.32,-.40,0),FR=(-.24,.30,.03),hip=(.02,.0,-.60),bend=1.05,hp=-.62,HL=(.30,-.34,.06),HR=(-.32,-.30,.02),kL='open',kR='open');lowr=V_(R_GUARD,dgL=0,dgR=0,HL=(.34,-.12,-.32),HR=(-.36,-.08,-.34),bend=.4,hip=(.05,0,-.30))
    if t<HIT+.05:
        S['V']=fig(pk(t,[(58.,W0),(58.30,V_(W0,twist=.50,hy=.70,bend=.10,hip=(.04,.04,-.14))),(59.02,V_(W0,twist=.62,hy=.90,bend=.02,hip=(.05,.05,-.12),HL=(.50,-.10,-.10),HR=(-.40,-.40,.02))),(59.2,V_(W0,twist=.10,hy=.2,bend=-.34,HL=(.62,.16,.06),HR=(-.62,.12,.10),hip=(0,-.20,-.10),hp=.42),'i')]),t,VK_,yv,wind=(-.10,-.14,.03));S['R']=fig(pk(t,[(58.,lowr),(58.7,lowr),(58.98,duck)]),t,RC,yw(.18,-1.),wind=(.05,.10,.1))
        R,p,d=swfly(t);S['sword']=(R,p)
        if t<58.46:u=sm(t,58.0,58.42);S['cam']=(lp((-1.15,-5.75,.42),(-.35,-6.15,.85),u),lp(A([S0[0]+.10,S0[1],1.10]),p+A([.35,0,-.20]),sm(t,58.02,58.26)),lp(54,58,u));S['roll']=lp(7,-13,u);S['skip']=[(-1,-4.7),(1,-4.7)]
        elif t<58.82:sd=nz(np.cross(d,A([0,0,1.])));S['cam']=(p+d*1.75+sd*(-.95)+A([0,0,.34]),p-d*.35+A([0,0,-.02]),60);S['roll']=-14+20*sm(t,58.46,58.82)
        else:u=sm(t,58.82,59.16);S['cam']=(lp((-1.05,1.45,1.02),(-.60,.95,.98),u),lp((1.72,2.85,1.42),(1.72,2.62,1.46),u),lp(57,63,u));S['roll']=lp(-8,7,u);S['side']=1
        S['light']=dict(sh=0,r2='#8B5CF6',r2k=.9)
        def fx_(GR,GV,S):
            debris_(t);C.fr.add(WCH.mesh(9));b=GV['back'];bn=GV['backn'];lock(b+bn*.012,bn,t,1.,.105);g=p+R@A([0,0,.02])
            if t<58.60:
                an=[1.5*pi+i*(.5*pi)/4 for i in range(5)];Q=[b+bn*.06]+[A([PB[0]+RP_*math.cos(x),PB[1]+RP_*math.sin(x),1.2]) for x in (an if t<58.40 else an[2:])[::-1]]+[g]
            else:Q=[b+bn*.06,g]
            cable(Q,t,1.,.014,.03,4.,1);cracks(S0,1.3,1.,13,21,.045,hot=1.)
            tl=[swfly(max(58.0,t-.013*i))[1]-swfly(max(58.0,t-.013*i))[2]*1.0 for i in range(9)][::-1]
            if t>58.08:ribbon(tl,np.linspace(.001,.075,9),EM,.85,0);ribbon(tl,np.linspace(.001,.040,9),EH,1.,0);ribbon(tl,np.linspace(.0005,.014,9),WH,1.,0);lines(t,d,p,60,a=.9,seed=4)
            flash(A([S0[0],S0[1],.35]),.85,1-cl((t-58.0)/.10),(WH,VI,INKC),3);sparks(A([S0[0],S0[1],.1]),t,58.0,90,(.3,0,1),.7,(4,12),.7,111);C.fr.add(PLK.mesh(t-58.));dust(A([S0[0],S0[1],.05]),t,58.0,16,.17,1.0,2.,.8,(0,0,0),12,'du2');spikes(A([S0[0],S0[1],0]),t,58.0,1.6,18,.32,1.4,DUST,3)
            if 58.50<t<58.86:stream(A([PB[0]+.45,PB[1]-.2,1.4]),d,t,60,(3,9),.5,.35,6,.010)
            if t>=HIT:flash(p+d*.66,.40,1.,(WH,VI,INKC),4)
        S['fx']=fx_;return
    # ---- 59.25: ripped off his feet, head over heels, into his own throne
    f0=P(FL=(.22,.44,.16),FR=(-.22,.20,.30),fpL=.9,fpR=.7,bend=-.58,twist=.20,side=.10,hp=.60,HL=(.62,.30,.06),HR=(-.60,.34,-.06),kL='claw',kR='claw',eL=(1.,.2,-.4),eR=(-1.,.2,-.4),knL=(.2,-1,-.2),knR=(-.2,-1,-.2));f1=V_(f0,FL=(.30,-.46,.36),FR=(-.24,.34,.10),bend=.62,twist=-.35,side=-.22,hp=-.40,HL=(.58,-.30,.34),HR=(-.50,.10,-.44));f2=V_(f0,FL=(.26,.10,.06),FR=(-.34,-.40,.44),bend=.10,twist=.45,side=.30,hp=.30,HL=(.40,.30,-.36),HR=(-.66,-.26,.30));f3=V_(f0,FL=(.34,-.30,.30),FR=(-.30,.10,.34),bend=.46,twist=-.20,side=.24,hp=-.30,HL=(.66,-.12,.26),HR=(-.62,-.06,.20))
    tw_=(YS-yv+pi)%(2*pi)-pi;LK=60.45;S['dV']=1;S['sword']=swfall(t)
    if t<63.0:
        S['R']=breathe(fig(pk(t,[(59.25,duck),(60.0,duck),(61.2,V_(duck,bend=.7,hp=.0,HL=(.32,-.30,-.30),HR=(-.34,-.24,-.32)))]),t,RC,yw(.18,-1.)+(2.6*sm(t,60.4,61.4)),wind=(-.05,.30,.1) if t<60.3 else (.05,.1,.05)),t,1.)
        if t<LK:
            c_=koarc(t);u=(t-59.25)/1.2;S['V']=fig(flail(pk(t,[(59.25,f0),(59.55,f1),(59.88,f2),(60.20,f1),(60.45,f3)]),t,1.7),t,c_,yv+tw_*sm(u,.35,.95),lean(yv,.10+(2*pi+.20)*u**.94,.45*math.sin(u*pi)),(-.05,-.70,.06),(0,0,1.25))
        else:
            a=clock(t)-clock(LK);e=slumped(t);S['dim']=1.;q=fig(pk(a,[(0,f3),(.12,V_(f3,bend=.72,hp=-.55,HL=(.60,.10,.40),HR=(-.58,.12,.36)),'o'),(.26,V_(f3,bend=.50,hp=-.6)),(.62,SIT)]),t,koarc(LK)+A([0,.15,-.8*a*a])*min(1,a*3),yv+tw_,lean(yv,.30+2*pi,0.),(.05,-.20,.1),(0,0,1.25));q['xf']=blendx(q['xf'],e['xf'],sm(a,.02,.40)**1.4,(0,0,1.25));S['V']=q;k=sm(a,.30,.62)
            if k>0:
                for L in'L':h0=q['xf'][0]@rig.body(cast.VK,dict(q,wL=None))[L]['h']+q['xf'][1];reach(q,L,lp(h0,A([.90,8.24,.86]),k))
            q['hcrack']=1;S['V']['eyeo']=.60 if math.sin(t*31)+math.sin(t*47)>-.6 else .16
        if t<60.35:u=sm(t,59.25,60.35);cc=koarc(t);S['cam']=(A([-3.05+.45*u,lp([2.8],[5.3],u)[0],1.05]),lp(cc+A([-.10,-.55,-.35]),cc+A([0,.0,-.15]),u),lp(56,54,u));S['roll']=lp(-12,-4,u);S['side']=1;S['light']=dict(sh=4.)
        else:u=eo(t,60.35,61.3);w=sm(t,61.3,63.);S['cam']=(lp(lp((-1.35,4.05,1.0),(-1.10,3.75,1.45),u),(-1.05,3.75,1.80),w),lp((-.02,9.0,1.9),(-.26,8.5,1.22),sm(t,60.9,62.2)),lp(50,45,w));S['roll']=lp(-9,1,u);S['light']=dict(sh=5.)
        def fx_(GR,GV,S):
            debris_(t);C.fr.add(WCH.mesh(9));C.fr.add(PLK.mesh(9));b=GV['ch']
            if t<LK:
                a0=t-59.25;f=nz(d1+A([0,0,.25]));o=PE_+D1*.62;flash(o,.80,1-cl(a0/.16),(WH,VI,INKC),4);sparks(o,t,59.24,100,f,.7,(4,14),.7,121,5.,.013,(WH,VI,VC,EH));lines(t,f,b,80,a=.9,seed=5);dust(A([VK_[0],VK_[1],0]),t,59.24,18,.17,.9,2.8,.5,(0,0,0),12,'du2');shockwave(o,t,59.24,3.0,.42,.45,ASH,1.,44,8,d1);shockwave(VK_,t,59.24,3.6,.5,.35,DUST,1.,44,9)
                for i in range(6):q_=GV['back'];ribbon(zig(q_,q_-d1*(.5+.16*i)+A([.25*math.sin(t*30+i),0,.25*math.cos(t*26+i)]),i+int(t*30),.08,7),.006,VC if i%2 else VI,1.,0)
            else:
                e=clock(t)-clock(LK);im=A([0,TH[1]+.1,2.0]);C.fr.add(THC.mesh(e if t<62.9 else 9));C.fr.add(THC2.mesh(e if t<62.9 else 9));flash(im+A([0,-.5,0]),1.35,1-cl((t-LK)/.14),(WH,EH,INKC),9);sparks(im,e,0,110,(0,-1,.5),1.,(3,12),1.,131,6.,.014,(EH,EM,WH));dust(A([0,TH[1],.8]),e,.02,22,.20,1.4,2.4,1.5,(0,-.4,.1),4,'du3');dust(A([0,7.9,.4]),e,.12,18,.16,1.4,2.6,.5,(0,-.5,0),8,'du1');shockwave(A([0,8.2,.74]),e,0,3.8,.55,.5,DUST,1.,46,5)
                if t>=KL:q_=REST+RB_*1.2;sparks(q_,t,KL,46,(0,-.4,.9),.9,(2,7),.6,141,7.,.009);dust(q_,t,KL,12,.12,.8,1.3,.3,(0,0,0),9,'du2',z0=.5);dust(REST,t,KL,8,.12,.8,1.,.3,(0,0,0),10,'du2',z0=.7)
        S['fx']=fx_;return
    if t<65.55:
        n_=.5+.5*math.sin(t*1.5);p=pk(t,[(63.,V_(SIT,hp=.10)),(64.0,V_(SIT,hp=.06)),(64.5,V_(SIT,hp=.36,hr=.42),'i'),(65.55,V_(SIT,hp=.38,hr=.43))]);S['V']=slumped(t,p);S['dim']=1.;S['V']['eyeo']=(.62 if math.sin(t*31)+math.sin(t*47)>-.5 else .22)*(1-.40*sm(t,64.4,65.3))
        u=sm(t,63.,65.55);S['cam']=(lp((-1.55,4.75,1.02),(-1.25,5.25,1.12),u),lp((-.30,8.30,1.34),(-.20,8.35,1.40),u),lp(52,47,u));S['roll']=lp(-8,3,u);S['light']=dict(sh=2.6,r2k=.5)
        def fx_(GR,GV,S):
            debris_(t);C.fr.add(THC.mesh(9));C.fr.add(THC2.mesh(9));dust(A([0,8.9,.8]),t,62.3,14,.16,2.6,1.6,1.2,(0,0,.2),4,'du3')
            for i in range(5):ph=(t*.8+i*.21)%1;C.fr.add(Mesh((rocks_(1,80+i)[0]*(.02+.006*i)+A([.5*math.sin(i*2.4),9.2,2.0-1.25*ph*ph])),RT.astype(np.int32),'obs2',.5,True))
            q_=REST+RB_*.9;embers(clock(t)*1.1,q_+A([0,0,.4]),(.7,.7,.6),26,.010,.9,57)
        S['fx']=fx_;return
    # ---- the last look: one long breath out, chin up, half a smirk
    ex=V_(R_GUARD,dgL=0,dgR=0,HL=(.27,-.02,-.50),HR=(-.24,-.12,-.49),kL='relax',kR='relax',bend=.34,twist=-.26,hy=.18,hp=-.34,hip=(.07,0,-.07),hroll=.09,side=.12,FL=(.16,-.18,0),FR=(-.20,.16,0),fyL=.10,fyR=-.55,fpR=.12,eL=(.8,1.,-.2),eR=(-.8,1.,-.2),knL=(.2,-1,0),knR=(-.5,-1,0));inh=V_(ex,HL=(.29,.0,-.45),HR=(-.26,-.08,-.44),bend=.06,hp=-.04,hip=(.06,.01,-.05));exh=V_(ex,HL=(.26,-.03,-.52),HR=(-.23,-.13,-.51),bend=.24,hp=-.20);en=V_(ex,HL=(.27,-.02,-.50),HR=(-.25,-.10,-.49),bend=.12,hp=.04,hy=.10,hr=.11)
    S['R']=q=breathe(fig(pk(t,[(65.55,ex),(66.02,inh),(66.55,exh),(66.95,en),(68.,V_(en,hp=.05))]),t,A([.62,4.45,0]),yw(-.12,-1.),wind=(.10,.12,.03)),t,1.2,2.6);S['V']=slumped(t,V_(SIT,hp=.38,hr=.43));S['dim']=1.;S['V']['eyeo']=.42 if math.sin(t*31)+math.sin(t*47)>-.5 else .18
    u=sm(t,65.55,67.7);v=sm(t,66.45,67.8);z=ei(t,67.55,68.,2.);S['cam']=(lp((.06,.95,1.22),(.16,1.95,1.26),.35*u+.65*v),lp((.14,4.55,1.16),(.60,4.55,1.32),v),lp(47,37,.35*u+.65*v));S['roll']=lp(5,-2,u)+5*z;S['light']=dict(sh=2.4,pts=under(.4))
    def fx_(GR,GV,S):
        debris_(t);C.fr.add(THC.mesh(9));C.fr.add(THC2.mesh(9));w=clock(t);embers(w*1.2,A([.5,5.2,1.2]),(1.4,.8,1.4),46,.012,1.2,55)
        k=ei(t,66.9,68.,1.4)
        if k>0:   # fine glowing embers climb past the lens, thicken, and open into the first spark of 0:00
            cp0=C.cam['pos'];R_=C.cam['R'];q_=np.random.RandomState(5);n=64;x=q_.uniform(-1,1,n);y0=q_.random(n);sp=q_.uniform(.7,1.6,n);dist=q_.uniform(.7,2.2,n);h=math.tan(C.cam['fov']/2);yy=((y0+(t-66.9)*sp*(.55+.9*k))%1.25)*2.4-1.35;xx=x*.5625*1.05+.05*np.sin(t*5+y0*40);ok=np.arange(n)<n*min(1.,k*2.2+.15);P_=cp0-R_[:,2]*dist[:,None]+R_[:,0]*(xx*h*dist)[:,None]+R_[:,1]*(yy*h*dist)[:,None];ok&=clear_(P_,.16);darts(P_[ok],(R_[:,1]*1.+R_[:,0]*.12)[None].repeat(ok.sum(),0),(.055+.11*k)*dist[ok]*sp[ok]*.6,.0021*dist[ok],np.where((np.arange(n)%3)[:,None]==0,EH,EM)[ok],1.,0)
            j=ei(t,67.72,68.,1.6)
            if j>0:h1=h*1.;c0=cp0-R_[:,2]+R_[:,0]*(.33*.5625*h1)+R_[:,1]*(-.20*h1);star(c0,.11*j,VI,7,t*9,.24,1,0,.03,int(t*30));star(c0,.062*j,WH,6,-t*7,.28,1,0,.05,int(t*30)+5);sparks(c0,t,67.74,40,R_[:,2]*.5+A([0,0,.5]),1.,(.6,2.4),.6,151,1.,.0030,(EH,WH,EM))
    S['fx']=fx_
PLK=Chunks(40,43,lambda q,n:np.c_[S0[0]+q.normal(0,.15,n),S0[1]+q.normal(0,.15,n),q.uniform(.0,.2,n)],lambda q,n,p:np.c_[q.normal(1.2,1.8,n),q.normal(0,1.8,n),q.uniform(2.,6.5,n)],(.04,.24),'rub')
