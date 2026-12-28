# 0:18 - 0:40.  Scenes 5 to 9
def grooves(t,s0,s1,phi=0.,k=1.):   # two incandescent ski tracks burned into the crust behind him
    if s1-s0<.05:return
    R_=BR(t);o=OB(t);n=int(min(160,max(8,(s1-s0)*9)));s=np.linspace(s0,s1,n);M=rot(BD,phi);w=clock(t);f=np.clip((s-s0)/.35,0,1)*np.clip(1-(s-s0)/9.,.25,1)
    for sd in(-1,1):
        a=sd*.27;N=M@(BU*math.cos(a)+A([1.,0,0])*math.sin(a));Q=o+BD*s[:,None]+N*(R_*(1.02+.02*np.sin(s*9-w*30+sd)))[:,None];Q=Q+view(Q)*.10
        for e,c_ in((.070,CD),(.046,CY),(.018,WH)):ribbon(Q,e*k*f*(1+.16*np.sin(s*13-w*50+sd*2)),c_,1.,0)
def rooster(t,o,ax,k=1.,seed=3,n=130):   # sheet of rail sparks thrown up and back off the contact point
    X,Y,Z=ax;w=clock(t);c=o-Z*(OR+.05)
    for sd in(-1,1):stream(c+X*sd*.10,Y*1.+Z*.62+X*sd*.22,w,int(n*k),(5,17),.30,.42,seed+sd,.0125,(CY,WH,EM,CY,LI),1.,7.)
    stream(c,Y*.8+Z*1.1,w,int(46*k),(3,10),.42,.42,seed+7,.010,(WH,CY,EM),1.,7.)
def wake(t,o,ax,k=1.):   # silver-cyan ribbons burning out of the tracks
    X,Y,Z=ax;w=clock(t);n=30;u=np.linspace(0,1,n)
    for i in range(6):sd=(-1)**i;ph=i*1.7;Q=o-Z*(OR-.02)+X*sd*(.12+.05*(i//2))+Y*(u*(1.5+.45*(i%3)))[:,None]+Z*((.10+.16*(i//2))*u**1.2+.055*np.sin(u*9-w*17+ph)*u)[:,None]+X*(sd*.20*u)[:,None];ribbon(Q,(.030-.003*i)*k*np.sin(np.clip(u*1.02,0,1)*pi)**.6*(1-u*.6),(CY,VC,WH)[i%3],1.,0)
def rush(t,c,d,n=30,v=15.,ext=(2.6,2.6,7.),seed=5,s=(.03,.13)):   # stones and streaks tearing past: this is where the speed is
    q=np.random.RandomState(seed);w=clock(t);b=q.random((n,3));d=nz(d);x=nz(np.cross(d,A([.1,.2,1.])));y=np.cross(d,x);z=((b[:,2]+w*v/(2*ext[2])*q.uniform(.7,1.3,n))%1)*2-1;a=b[:,0]*2*pi;r=1.25+b[:,1]*ext[0];Pp=A(c,float)+x*(np.cos(a)*r)[:,None]+y*(np.sin(a)*r)[:,None]+d*(z*ext[2])[:,None];ok=(np.linalg.norm(Pp-C.cam['pos'],axis=1)>1.1)&clear_(Pp,.40);B=rocks_(n,seed)*q.uniform(*s,n)[:,None,None]*.6;X=(np.einsum('nij,nkj->nki',rotv(q.normal(size=(n,3)),w*q.uniform(4,12,n)),B)+Pp[:,None])[ok]
    if len(X):C.fr.add(Mesh(X.reshape(-1,3),(RT[None]+np.arange(len(X))[:,None,None]*8).reshape(-1,3),'rub',.7,True))
    darts(Pp[ok]+x*.3,d,.9,.006,L_('#c9c2f2'),.85,0)
def ride(t,s,phi=0.,roll=0.,**k):return surf(t,s,phi,.010*math.sin(clock(t)*31)+.006*math.sin(clock(t)*47),roll,SURF(**k),(.06,-.80,.62))
# ---------------------------------------------------------------- scene 5: the grind
def s5a(t,S):   # the slam
    s=KS(t);dn=1-ei(t,18.0,18.30,2.2);b=pulse(t,18.30,9)*(t>=18.3);q=SURF(hip=(0,.07,-.27-.07*b),bend=.56+.10*b,FL=(.27,-.06,.50+.18*dn),FR=(-.26,.30,.54+.14*dn));p,o,ax=surf(t,s+1.5*dn,0,1.75*dn,-.25*dn,q,(.05,-.7,.5));S['K']=p
    c=o+BU*(.22-.30*dn)+BD*(.06-.35*dn);S['cam']=(c+A([-3.55,-.10,-.38]),c,52-4*sm(t,18.05,18.28)+4*b);S['roll']=-12
    def fx_(GK,GV,S):
        w=clock(t);beam(OB(t),BD,34,BR(t),w,RED,0,1,.5,16.,0,10);x=o-ax[2]*OR
        if t>=18.30:
            grooves(t,s,s+.4+(t-18.30)*24);rooster(t,o,ax,1.2);wake(t,o,ax);flash(x,1.15,1-cl((t-18.333)/.12),(WH,CY,INKC),4);sparks(x,t,18.30,110,BU+BD*.8,.9,(4,16),.7,7,7.,.016,(CY,WH,EM,LI));ringburst(x,BU,t,18.30,2.2,.34,(CY,WH))
        else:darts(np.stack([o+BD*(.95+.16*i)+BU*(.30-.1*i) for i in(-1,0,1)]),BU+BD*.55,1.5,.035,A([CD,CY,WH]),1.,0,.1)
        core(o,OR,w,1.2,1.4);cuffs(GK,w);lines(t,BD,o,44,a=.85,seed=15);rush(t,c,BD,22)
    S['fx']=fx_;S['amb']=.6;S['light']=dict(sh=2.2,pts=[(o,'#38BDF8',1.7,.55),(x_ if (x_:=o-ax[2]*.9) is not None else o,'#FF1E42',1.3,.30)])
def s5b(t,S):   # the hero shot: low, tight, four feet off his flank
    s=KS(t);u=cl((t-18.65)/2.75);sw=.10*math.sin((t-18.65)*2.6);p,o,ax=ride(t,s,sw*.5,sw*.9,twist=-.12+.10*math.sin(t*2.6),hy=-.18);S['K']=p;c=o+BU*.30+BD*.04
    a=lp([-.42],[.20],sm(t,18.65,21.4))[0];d=lp([3.15],[2.80],u)[0];S['cam']=(c+A([-math.cos(a)*d,math.sin(-a)*d*.9,-.52+.12*u]),c+A([.0,-.02,-.05]),50);S['roll']=-16
    def fx_(GK,GV,S):
        w=clock(t);beam(OB(t),BD,34,BR(t),w,RED,0,1,.42,16.,0,11);grooves(t,s,s+14,sw*.5);wake(t,o,ax);rooster(t,o,ax,1.);core(o,OR,w,1.2,1.2);cuffs(GK,w);x=o-ax[2]*(OR+.02)
        arcsb(x+ax[1]*.14,x-ax[1]*.14-ax[2]*.06,w,2,.05,.005,(CY,WH),3);star(x-ax[2]*.02,.20+.05*math.sin(t*61),CY,9,t*9,.30,1,0,.12,int(t*30));star(x-ax[2]*.02,.12,WH,8,-t*7,.34,1,0,.15,int(t*30)+3)
        lines(t,BD,o,44,a=.80,seed=16);rush(t,o,BD,26);smoke_collar(GK,t)
    S['fx']=fx_;S['amb']=.5;S['light']=dict(sh=2.0,pts=[(o,'#38BDF8',1.6,.50),(o-ax[2]*.9+A([-.3,0,0]),'#FF1E42',1.2,.28)])
def s5c(t,S):   # her smirk falls off her face
    u=sm(t,21.4,24.);k=eo(t,21.58,21.74,2);q=vfire(t,(.16,.70,.16),hp=-.10+.16*k,hy=.02,bend=.12-.12*k,side=.04);S['V']=q;h=A([0,vy(t)-.05,1.53]);sn=eo(t,21.56,21.72,2.4);S['cam']=(h+A([-.90-.10*u,-1.55+.10*u,-.02-.06*u])*(1.22-.22*sn-.06*u),h+A([-.02,-.04,-.045]),36-4*sn);S['roll']=-7;S['shk']=.8
    def fx_(GK,GV,S):
        w=clock(t);o=(GV['L']['palm']+GV['R']['palm'])/2+BD*.03;beam(o,BD,30,BR(t)*.86,w,RED,0,1,.8,18.,0,5,burst=.80);stream(o+BD*.2,BD*.5+A([0,.2,.5]),w,36,(2,8),.8,.35,5,.007,(LI,WH,EM));feed(GV,w,1.4);h2=GV['hc'];p2=o+BD*14+A([0,0,.6]);glow(p2,.9+.2*math.sin(t*50),CY,1.);lines(t,A([0,0,1]),h2,24,a=.35+.5*pulse(t,21.58,3)*(t>21.58),seed=18)
    S['fx']=fx_;S['amb']=.4;g=.5+.5*math.sin(t*23);S['light']=dict(sh=1.2,pts=[(h+A([.05,-.62,-.36]),'#A3E635',1.0,.26+.06*g),(h+A([-.45,-.55,.30]),'#38BDF8',1.05,.20+.10*k)])
# ---------------------------------------------------------------- scene 6: overdrive
def s6a(t,S):   # double output. The recoil drives her own boots backwards
    st=pk(t,[(24.0,V_FIRE()),(24.28,V_FIRE(FL=(.28,-.44,.26),hip=(0,.10,-.18),bend=.16)),(24.45,V_FIRE(FL=(.34,-.52,0),hip=(0,.02,-.33),bend=.20,hp=-.06),'i'),(24.80,V_FIRE(FL=(.34,-.52,0),hip=(0,.05,-.33),bend=.16)),(25.5,V_FIRE(FL=(.34,-.50,0),hip=(0,.12,-.35),bend=.26,hp=-.12)),(26.7,V_FIRE(FL=(.34,-.50,0),hip=(0,.10,-.34),bend=.24,hp=-.10))]);w=clock(t);j=(.010+.010*sm(t,24.5,25.2))*(math.sin(w*83)+.6*math.sin(w*57));st['wL']=A(st['wL'],float)+A([j*.4,j,j*.7]);st['wR']=A(st['wR'],float)+A([-j*.4,j,-j*.6]);st['bend']=st['bend']+j;S['V']=fig(st,t,(0,vy(t),0),0.,(.14,.85,.20));u=sm(t,24.,26.7)
    v=A([0,vy(t),0]);S['cam']=(v+A([-2.65+.30*u,-1.55+.15*u,.52+.18*u]),v+A([0,-.26,1.14+.04*u]),50-3*u);S['roll']=-9
    def fx_(GK,GV,S):
        o=(GV['L']['palm']+GV['R']['palm'])/2+BD*.03;beam(o,BD,34,BR(t)*(1+.06*math.sin(t*31)),w,RED,0,1,1.15,22.,0,14);feed(GV,w,1.8);c=GV['clasp'];k=sm(t,24.3,24.8);star(c+view(c)*.05,.16*k+.03*math.sin(t*60),CR,8,t*6,.25,1,0,.03,int(t*24));star(c+view(c)*.05,.09*k,WH,8,-t*6,.3,1,0,.05,int(t*24)+2)
        if t>=24.45:dust(A([.3,-.45,0]),t,24.45,14,.20,.9,1.5,.4,(0,0,0),5,'du2');spikes(A([.3,-.45,.02]),t,24.45,.9,16,.3,.6,DUST,4)
        z=sm(t,24.80,24.9)*(1-sm(t,25.35,25.6))
        for L in'LR':
            q_=GV[L]['sole']
            if z>.05:stream(q_+A([0,-.12,.03]),A([0,-1.,.55]),t,int(60*z),(2,7),.45,.40,4 if L=='L' else 9,.008,(EM,EH,WH));dust(q_,(t*1.4)%.5,0,6,.13,.5,1.2,.35,(0,-1.,0),int(t*2.8),'du1')
            f=GV[L]['sh']+GV['CM']@A([(.14 if L=='L' else -.14),.02,.06]);wisp(f,w,.75*k+.05,.030,3,L_('#3a3650'),(.05,.75,.10),2 if L=='L' else 5,.95)
        if t>=24.8:chunk(SKD,t-24.8)
        for i in range(4):   # spikes surging up the crust
            a=((w*1.1+i*.27)%1)*13+1.2;p=o+BD*a;darts(p+BU*BR(t)*.8,nz(BU+BD*.8),(.55+.35*math.sin(i*3))*(1-a/18),.10,LI,1.,0,.25);darts(p+BU*BR(t)*.8,nz(BU+BD*.8),.34*(1-a/18),.045,WH,1.,0,.25)
        lines(t,BD,o,30,a=.65,seed=19)
    S['fx']=fx_;S['light']=dict(sh=3.2,pts=[(v+A([0,-1.0,1.5]),'#FF1E42',2.0,.55),(v+A([-.2,-.6,.8]),'#A3E635',1.3,.22)])
SKD=Chunks(46,71,lambda q,n:np.c_[q.choice([-.28,.34],n)+q.normal(0,.10,n),q.uniform(-.4,.7,n),np.full(n,.03)],lambda q,n,p:np.c_[q.normal(0,1.1,n),-q.uniform(.4,4.,n),q.uniform(.6,3.6,n)],(.02,.12),'rub')
PH6=lambda t:.62*math.sin(pi*sm(t,27.05,27.95))*1.-.34*math.sin(pi*sm(t,27.70,28.45))
def s6b(t,S):   # half an orbit round him: he drops a shoulder, carves past a spike and only gets faster
    s=KS(t);ph=PH6(t);dp=(PH6(t+.02)-PH6(t-.02))/.04;p,o,ax=ride(t,s,ph,-.10*dp,hy=-.18+.05*dp,twist=-.12-.05*dp,hp=-.34);S['K']=p;u=sm(t,26.70,28.45);a=lp([-.75],[1.92],u)[0]   # 0: his flank, pi/2: right behind him
    rr=lp([2.75],[2.35],u)[0]+.35*math.sin(pi*u);M=rot(BD,ph*.55);c=o+M@BU*.32;D=A([-1.,0,0])*math.cos(a)+BD*math.sin(a);S['cam']=(c+D*rr+BU*(.10+.62*sm(t,27.4,28.4)),c+BU*.06-BD*.9*sm(t,27.8,28.5),52+9*ei(t,28.1,28.55,2));S['roll']=-13+9*sm(t,27.5,28.3)
    def fx_(GK,GV,S):
        w=clock(t);gr=1+.30*sm(t,26.8,28.4);beam(OB(t),BD,s+20,BR(t)*(1+.05*math.sin(t*37)),w,RED,0,1,.45,18.,0,11);s_=KS(27.52);b=OB(t)+BD*s_+A([.0,0,0]);k=bk(t,27.02,27.20,1.2)*(1-sm(t,27.9,28.2))
        if k>.02:   # the lime spike he goes round
            for sc,c_ in((1.,LI),(.62,L_('#d9f99d')),(.34,WH)):darts(b+BU*BR(t)*.7,nz(BU*1.+BD*.25),1.75*k*(.6+.4*sc),.27*sc,c_,1.,0,.16)
            sparks(b+BU*BR(t),t,27.05,40,BU,.8,(3,9),.5,9,5.,.012,(LI,WH))
        grooves(t,s,s+14,ph);wake(t,o,ax,1.25);rooster(t,o,ax,1.15);core(o,OR*(.94+.06*gr),w,1.3*gr,1.6*gr);[star(GK[L]['cuff'],.14*gr,WH,6,t*8,.2,1,0,.10,int(t*24)) for L in'LR'];cuffs(GK,w,1.4);lines(t,BD,o,46,a=.85,seed=20);rush(t,o,BD,30,22.)
        q_=OB(t);beam(q_-BD*.02,BD,.5,.30,w,RED,0,2,1.,16.,0,0)
    S['V']=vfire(t);S['fx']=fx_;S['amb']=.4;S['light']=dict(sh=2.4,pts=[(o,'#38BDF8',1.7,.55),(o-ax[2]*.9,'#FF1E42',1.2,.25)])
def s6c(t,S):   # just the eyes
    p,o,ax=ride(t,3.6-1.6*(t-28.55),0,0,hp=-.62,hy=.0,bend=.40);S['K']=p;G=rig.body(cast.KA,dict(p,wL=None,wR=None));R,T=p['xf'];h=R@G['hc']+T;H=R@G['HM'];f=-H[:,1];u=cl((t-28.55)/.45);S['cam']=(h+f*(1.02-.16*u)+H[:,0]*.20+H[:,2]*.02,h+f*.02+H[:,2]*-.010,21);S['roll']=0;S['shk']=.3
    up=H[:,2];b=nz(S['cam'][0]-S['cam'][1]);r=nz(np.cross(A([0,0,1.]),b));uu=np.cross(b,r);S['roll']=math.degrees(math.atan2(-(up@r),up@uu))-6
    def fx_(GK,GV,S):lines(t,f,GK['hc'],40,a=.9,seed=22);w=clock(t);stream(h-up*.30+f*.1,-f+up*.2,w,50,(3,10),.5,.3,5,.0035,(CY,WH,EM));wisp(h+f*.35-up*.22-H[:,0]*.2,w,.4,.018,2,L_('#8b86a8'),(0,-.3,0),3,.6)
    S['fx']=fx_;S['amb']=0;S['light']=dict(sh=.6,pts=[(h+f*.45-up*.40,'#38BDF8',.80,.45)])
# ---------------------------------------------------------------- scene 7: over her guard, upside down, and silence
VH=A([0,.55,0]);CLY=.55-.17                                     # where she stands, where her reactor is
def V_LOW(t):   # arms locked out under him, head snapping up too late, then level with his
    return pk(t,[(29.0,V_FIRE(hip=(0,.10,-.34),bend=.20,FL=(.34,-.50,0))),(29.45,V_FIRE(hip=(0,.10,-.30),bend=.10,FL=(.34,-.50,0),hp=.15,wL=A([.16,-.54,1.06]),wR=A([-.14,-.58,1.0]))),(30.3,V_FIRE(hip=(0,.10,-.24),bend=-.06,FL=(.32,-.44,0),hp=.50,wL=A([.28,-.46,.92]),wR=A([-.26,-.52,.88]))),(31.3,V_FIRE(hip=(0,.10,-.20),bend=-.10,FL=(.30,-.40,0),hp=.22,wL=A([.36,-.36,.80]),wR=A([-.36,-.42,.76]))),(31.9,V_FIRE(hip=(0,.10,-.18),bend=-.10,FL=(.30,-.38,0),hp=.04,hy=.06,wL=A([.38,-.34,.76]),wR=A([-.38,-.40,.73]))),(34.,V_FIRE(hip=(0,.115,-.18),bend=-.13,FL=(.30,-.38,0),hp=.02,hy=.06,wL=A([.38,-.34,.76]),wR=A([-.38,-.40,.73])))])
K_INV=P(FL=(.22,-.36,.42),FR=(-.14,-.02,.16),fpL=.5,fpR=.9,hip=(0,.02,-.02),hroll=.05,bend=.16,twist=.10,side=.05,hp=-.02,hy=.06,HL=(.14,-.42,-.02),HR=(-.14,-.42,-.02),kL='open',kR='open',eL=(.55,-1.,-.9),eR=(-.35,-1.,-1.),knL=(.35,-1,.2),knR=(-.3,-1,.1))
K_TUCK=P(FL=(.13,-.28,.52),FR=(-.13,-.16,.46),fpL=.5,fpR=.6,hip=(0,.10,-.10),hpit=.35,bend=.95,hp=-.10,twist=.10,HL=(.24,-.36,-.42),HR=(-.24,-.36,-.44),kL='fist',kR='fist',eL=(1.,.3,.1),eR=(-1.,.3,.1),knL=(.2,-1,.4),knR=(-.2,-1,.4))
HK=A([-.03,CLY-.455,1.385]);RINV=RX(pi)@RZ(pi+0.)                  # head position while he hangs, and his rotation then
RINV=np.diag([1.,-1.,-1.])@RZ(-.10)
from scipy.spatial.transform import Rotation as _Ro,Slerp as _Sl
def _tumble():   # one full forward tuck, then the last half turn rolls him in to face her. Pure quaternion slerp, 120 degrees or less per leg
    R0=SR@RX(-.20);ax=A([-1.,0,0]);K=[(29.10,R0)]+[(29.10+dt,rot(ax,-an if False else an)@R0) for dt,an in((.42,1.9),(.80,3.8),(1.16,5.5))];R1=rot(ax,2*pi+.75)@R0;K.append((30.55,R1));K.append((31.55,RINV));T=[a for a,_ in K];q=_Sl(T,_Ro.from_matrix(np.stack([b for _,b in K])));return lambda t:q(min(max(t,T[0]),T[-1])).as_matrix()
TUMB=_tumble();CK=A([0,-.03,.98])                                # body centre
def k_hang(t):
    p=fig(breathe(K_INV,t,.4),t,(0,0,0),RINV,(.0,.0,-.85));G=rig.body(cast.KA,dict(p));R,_=p['xf'];p['xf']=(R,HK+A([.010*math.sin(clock(t)*2),0,.012*math.sin(clock(t)*1.6)])-R@G['hc']);p['wind']=R.T@A([.05*math.sin(clock(t)*5),.02,-.95]);return p
def star_pos(GV):return GV['clasp']+A([-.0,-.205,.0])            # eight inches in front of her reactor
def palms(p,w,sp=.075):   # both palms behind the star, wrists level, never closer to her than the star itself
    for L,sg in(('L',1),('R',-1)):x=sg*sp;reach(p,L,w+A([x,-.105,.085+.012*sg]));aim(p,L,(sg*-.12,.30,-.94),(-sg*.35,1.,.0))
    return p
def s7a(t,S):
    v=V_LOW(t);S['V']=fig(v,t,VH,0.,(.10,.42,.15));t0=29.08;H0=k_hang(31.6);R_,T_=H0['xf'];cE=R_@CK+T_;s=KS(29.0);p0,o0,ax=ride(29.0,s);cS=p0['xf'][0]@CK+p0['xf'][1];x=cl((t-t0)/(31.62-t0))
    if t<t0:q,o,_=ride(t,s-.0,0,0,bend=.64,hip=(0,.07,-.33));c=cS
    else:
        e=.62*eo(t,t0,31.62,1.9)+.38*x;c=lp(cS,cE,e)+A([0,0,1.55*math.sin(pi*min(1,e*1.0))**.9*(1-e*.35)]);R=TUMB(t);q=pk(t,[(t0,SURF(bend=.30)),(29.30,V_(AIR,bend=-.05,HL=(.25,-.35,.30),HR=(-.25,-.35,.28),FL=(.10,.2,.05),FR=(-.1,.3,.15))),(29.62,K_TUCK),(30.55,K_TUCK),(31.35,K_INV),(31.7,K_INV)]);q=dict(q);q['wL']=q['wR']=None;q['fL']=q['fR']=q['nL']=q['nR']=None;q=fig(q,t,c,R,(.05,-.35*(1-x),-.55-.35*x),CK)
    S['K']=q;u=sm(t,29.1,31.6);hi=c[2];top=max(hi+.85,2.45);mz=(top+.35)/2;my=lp([.45*c[1]+.12],[.24],u)[0];ds=max((top-.10)*.5/math.tan(math.radians(23))*1.06,(abs(c[1]-.6)+1.15)*.5/(math.tan(math.radians(23))*.5625));S['cam']=(A([-ds,my-.25+.30*u,mz-.30]),A([0,my,mz]),46);S['roll']=-8+4*u;S['shk']=.7
    def fx_(GK,GV,S):
        w=clock(t);o=(GV['L']['palm']+GV['R']['palm'])/2+BD*.03;a=sm(t,29.6,31.2);d=nz(BD+A([.25*math.sin(w*17)*a,0,-.75*a+.20*a*math.sin(w*23)]));L=lp([30],[1.3],sm(t,30.5,31.5))[0];beam(o,d,L,BR(t),w,RED,1 if L<20 else 0,1,1.2,16.,.7*a,8);feed(GV,w,1.5)
        if t<t0+.05:core(on_beam(t,s)[2],OR,w,1.3,1.6);rooster(t,on_beam(t,s)[2],ax,.8)
        else:
            m=(GK['L']['palm']+GK['R']['palm'])/2;r=lp([.24],[.09],u)[0];core(m,r,w,1.2,1.);x0=on_beam(29.,s)[2]-BU*OR;flash(x0,.8,1-cl((t-t0)/.12),(WH,CY,INKC),5);sparks(x0,t,t0,60,BU,.9,(3,11),.6,7,7.,.013,(CY,WH,LI));ringburst(x0,BU,t,t0,1.5,.3)
            ts=np.linspace(max(t0,t-.55),t,26);Q=[]   # arc of light tracing the flip
            for a_ in ts:x_=cl((a_-t0)/(31.62-t0));e_=.62*eo(a_,t0,31.62,1.9)+.38*x_;Q.append(lp(cS,cE,e_)+A([0,0,1.55*math.sin(pi*min(1,e_))**.9*(1-e_*.35)])+TUMB(a_)@A([0,.12,.42]))
            Q=A(Q);k=np.linspace(0,1,26)**1.3
            for e_,c_ in((.10,CD),(.06,CY),(.022,WH)):ribbon(Q,e_*k*np.clip((1-np.linspace(0,1,26))*9,0,1)*(1-.6*sm(t,31.0,31.6)),c_,1.,0)
            cuffs(GK,w);lines(t,A([0,0,1]),GK['hc'],30,a=.55*(1-u),seed=24)
    S['fx']=fx_;S['light']=dict(sh=3.4,pts=[(c if t>=t0 else cS,'#38BDF8',1.5,.35),(A([0,-.4,1.1]),'#FF1E42',1.3,.35*(1-u*.6))])
def s7b(t,S):   # the frame everyone will pause on. Camera upright, him upside down, eye to eye
    v=fig(V_LOW(t),t,VH,0.,(.05,.12,.04));v['hy']=v['hy']-.46+.92*0;v['hr']=v['hr'];S['V']=v;GV0=rig.body(cast.VX,dict(v));R,T=v['xf'];cl_=A([0,CLY-.0,0]);p=k_hang(t);p['hy']=p['hy']-.52*sm(t,31.7,32.2);G_=GV0;pt5=R@G_['SP'][5][0]+T;cla=pt5+(R@G_['CM'])@A([0,-.132,-.018]);st=cla+A([0,-.205,0]);k=sm(t,31.70,32.3);G0=rig.body(cast.KA,dict(p));Rk,Tk=p['xf']
    h0={L:Rk@G0[L]['h']+Tk for L in'LR'};palms(p,st)
    if k<1:
        for L in'LR':reach(p,L,lp(h0[L],Rk@p['w'+L]+Tk,k))
    S['K']=p;last=t>=33.6;u=sm(t,31.7,33.6);z=cl((t-33.6)/.4);c=A([0,CLY-.17,1.42])
    if not last:S['cam']=(c+A([-3.45+.45*u,.0,.02]),c+A([0,.0,.16-.10*u]),45-3*u);S['roll']=-4+2*u
    else:S['cam']=(c+A([-2.72,.0,-.02])*A([1-.02*z,1,1]) if False else c+A([-2.72*(1-.02*z),.0,-.02]),c+A([0,.0,.0]),42);S['roll']=-3
    S['shk']=.25
    def fx_(GK,GV,S):
        w=clock(t);w2=t if t<33.6 else 33.6+(t-33.6)*.05;pin=sm(t,31.75,33.0);r=lp([.105],[.022],pin)[0]
        if t<32.6:o=(GV['L']['palm']+GV['R']['palm'])/2;[star(GV[L]['palm']+A([0,-.05,-.02]),.13*(1-sm(t,32.0,32.6))*(.6+.4*math.sin(t*50+i)),(LI,CR)[i],7,t*7,.25,1,0,.05,int(t*20)+i) for i,L in enumerate('LR')]
        core(st,r,w2*.5,1.,0.);rot_=w2*.35
        for e,c_,n_ in((.36,CD,4),(.27,CY,4),(.17,WH,4)):star(st,e*(.55+.45*pin)*(1+.05*math.sin(w2*21)),c_,n_,rot_*.0+.0,.060,1.,0,.05+.01*(c_ is WH),1,0)
        star(st,.15*(.6+.4*pin),WH,8,.39,.16,1.,0,.075,3,.2)
        if pin<.98:   # everything he has left is pulled into one point
            q_=np.random.RandomState(5);n=44;ph=(q_.random(n)+w2*q_.uniform(.5,1.1,n))%1;D=q_.normal(size=(n,3));D/=np.linalg.norm(D,axis=1)[:,None];Pp=st+D*(.05+.42*(1-ph))[:,None];ok=clear_(Pp,.15);darts(Pp[ok],-D[ok],(.085*np.sin(pi*ph)*(1-pin*.6)+.003)[ok],.0036,np.where((np.arange(n)%2)[:,None]==0,CY,WH)[ok],1.,0,.3)
        for L in'LR':arcsb(GK[L]['cuff'],st,w2,1,.02,.0026,(CY,WH),3 if L=='L' else 8,12)
        n=40;q_=np.random.RandomState(14);b=q_.random((n,3));R_=C.cam['R'];Pp=st+R_[:,0]*((b[:,0]-.5)*1.4)[:,None]+R_[:,1]*((b[:,1]-.5)*2.4+w*.10*(b[:,2]-.3))[:,None]+R_[:,2]*((b[:,2]-.5)*.9)[:,None];ok=clear_(Pp,.16);D=q_.normal(size=(n,3));D/=np.linalg.norm(D,axis=1)[:,None];darts(Pp[ok],D[ok],(.012+.03*b[:,1])[ok],.0040,np.where((np.arange(n)%3==0)[:,None],CY,np.where((np.arange(n)%3==1)[:,None],EM,LI))[ok],1.,0,.4)
        if math.sin(w2*26)>0 and not last:glow(GV['clasp']+view(GV['clasp'])*.03,.13,CR,.6)
        smoke_collar(GK,t) if False else None
    S['fx']=fx_;S['amb']=.2;S['light']=dict(sh=1.4,shade='#9d95cf' if last else '#b3abdf',pts=[(st+A([-.10,0,0]),'#38BDF8',.95,.30+.14*pin_(t))])
pin_=lambda t:sm(t,31.75,33.0)
# ---------------------------------------------------------------- scene 8: one hit, three times
V_HIT=P(FL=(.20,-.42,.18),FR=(-.24,-.16,.05),fpL=-.25,fpR=.10,fyL=.2,fyR=-.4,hip=(0,.10,-.10),hpit=-.20,hroll=.06,bend=.50,twist=.30,side=.14,hp=.20,hr=.10,hy=-.10,HL=(.40,-.46,.04),HR=(-.42,-.34,-.14),kL='relax',kR='relax',eL=(1.,.6,-.2),eR=(-1.,.5,-.3),knL=(.4,-1,.2),knR=(-.5,-1,.1))
V_ARCH=V_(V_HIT,bend=-.55,hpit=-.30,hp=.42,side=-.10,twist=-.24,HL=(.44,-.36,.26),HR=(-.38,-.44,.02),FL=(.22,-.36,.26),FR=(-.18,-.02,.20))
CD_=A([0,1.,.03])
def pal(t):   # Kael keeps the same inverted line through the blast, driven back a little by his own recoil
    p=k_hang(34.0);R,T=p['xf'];p['xf']=(R,T);return p
def cannon(o,d,L,R,w,seed=2,arcs=8):beam(o,d,L,R,w,BLU,.62,seed,.85,26.,0,arcs,muzzle=.35)
def s8a(t,S):   # angle one: from the side
    a=max(0,t-34.05);st=A([0,CLY-.335,1.235]);b=.35*eo(t,34.05,34.45,2);p=pal(t);R,T=p['xf'];p['xf']=(R,T+A([0,-b,.10*b]));palms(p,st+A([0,-b,0]));S['K']=p
    y=.55+.10+a*3.0;q=pk(t,[(34.0,V_HIT),(34.05,V_HIT),(34.22,V_(V_HIT,bend=.66,HL=(.36,-.54,.10),HR=(-.40,-.48,.02))),(34.75,V_ARCH)]);ry=RX(-.10-.75*a);S['V']=fig(q,t,(0,y,1.02+.55*a-.35*a*a),ry,(.05,-.10,.05) if a<=0 else (.05,1.55,.12),(0,0,.98));S['vair']=1
    u=eo(t,34.05,34.7,2);yc=.42+.86*(y-.65);S['cam']=((-3.5-1.35*u,yc-.30,1.20),(0,yc,1.36),50+3*u);S['roll']=-6
    def fx_(GK,GV,S):
        w=clock(t);o=st+A([0,-b,0]);c=A([0,CLY-.02,1.24]);L=max(.25,GV['ch'][1]-.10-o[1]+.35*min(1,a*8))
        if t<34.05:star(c+A([0,-.12,0]),1.15,CY,13,.2,.34,1.,0,.80,5);star(c+A([0,-.12,0]),.70,WH,11,.5,.4,1.,0,.84,6)
        else:
            cannon(o,CD_,min(3.66,L),.27*(1+.7*pulse(t,34.05,8)),w);flash(c,1.5,1-cl(a/.12),(WH,CY,INKC),6);ringburst(c,(-.85,.55,.1),t,34.05,2.3,.34);sparks(c,t,34.05,120,CD_+A([0,0,.15]),1.,(4,17),.7,5,5.,.015,(CY,WH,GO));dust(A([0,.6,0]),t,34.05,18,.30,1.,2.6,.7,(0,1.2,0),4,'du2');lines(t,CD_,c,46,a=.85,seed=26)
        shards(c+A([0,-.10,-.10]),t,33.95,3,20,(3.5,8.5),(-.4,.9,.35)) if C.real>=2041/60-1e-4 else None;core(o,.10,w,1.4,1.4) if t>=34.05 else None;cuffs(GK,w,1.4) if t>=34.05 else None;wisp(GV['clasp'],w,.35,.02,2,L_('#3a3650'),(0,.5,.1),3)
    S['fx']=fx_;S['amb']=.5;S['light']=dict(sh=3.,pts=[(A([0,CLY-.1,1.25]),'#38BDF8',2.6,.75)]);S['blow']=0.
VY2=lambda t:.75+(TR1-.35-.75)*eo(t,34.7833,35.62,1.45)
def s8b(t,S):   # angle two: six inches off the floor, two trenches burning
    y=VY2(t);S['tr']=cl((y+.02-TR0)/(TR1-TR0));k=sm(t,34.78,35.5);q=P(FL=(TRX+.03*0,-.40,.0),FR=(-TRX,-.24,.0),fpL=-.30,fpR=-.22,fyL=.10,fyR=-.14,hip=(0,.20,-.30),hpit=-.18,bend=.72-.25*k,twist=.26-.3*k,side=.12,hp=.02,hr=.08,hy=-.08,HL=(.34,-.44,.02+.08*math.sin(t*23)),HR=(-.36,-.42,-.06+.08*math.sin(t*19+1)),kL='relax',kR='relax',eL=(1.,.6,-.2),eR=(-1.,.5,-.3),knL=(.3,-1,.1),knR=(-.4,-1,.1));q['wind']=0;S['V']=fig(q,t,(0,y+.35,0),0.,(.05,1.45,.10));yc=y+.05
    S['cam']=((-3.05,yc-.80,.22),(0,yc+.02,.98),52);S['roll']=-7
    def fx_(GK,GV,S):
        w=clock(t);c=GV['clasp'];d=nz(A([0,1.,-.035]));L=9.;o=c-d*L-A([0,.12,0]);beam(o,d,L,.33*(1+.5*pulse(t,34.7833,8)),w,BLU,.42,2,.85,30.,0,8,muzzle=1.);stream(c-d*.15,-d*.3+A([0,0,.35]),w,80,(4,12),1.,.35,6,.012,(CY,WH,VC))
        for L in'LR':
            q_=GV[L]['sole'];stream(q_+A([0,-.05,.04]),A([0,-1.,.75]),t,70,(2,9),.40,.42,4 if L=='L' else 9,.010,(EH,WH,EM));s_=1 if L=='L' else -1
            for i in range(9):a=(i+(t*26)%1)/26.;yy=VY2(max(34.79,t-a));dust(A([s_*(TRX+.10),yy-.02,0]),a,0,5,.24,.36,1.4,.8,(s_*1.2,0,0),int(t*26)-i+(40 if s_>0 else 0),'du2' if i%2 else 'du1')
        for s_ in(-1,1):C.fr.add(TRCH(s_,t))
        flash(c-A([0,.15,0]),1.2,1-cl((t-34.7833)/.12),(WH,GO,INKC),7);wisp(c,w,.4,.022,2,L_('#3a3650'),(0,.6,.1),3);lines(t,CD_,c,46,a=.85,seed=27)
    S['fx']=fx_;S['amb']=.4;S['light']=dict(sh=3.2,pts=[(A([-.2,y-.55,1.2]),'#38BDF8',2.2,.55),(A([0,y-.7,.10]),'#FF7A1E',1.3,.45)])
def TRCH(s,t):   # slabs of floor torn up on both sides of the trenches, thrown as the boots pass
    n=46;q=np.random.RandomState(80+s);yy=np.linspace(TR0+.4,TR1,n);tt=np.interp(yy,[VY2(x) for x in np.linspace(34.79,35.62,40)],np.linspace(34.79,35.62,40));a=t-tt;ok=a>0;v=np.c_[s*q.uniform(.6,3.2,n),q.normal(.8,.8,n),q.uniform(1.6,5.2,n)];a_=np.clip(a,0,2)[:,None];Pp=np.c_[np.full(n,s*(TRX+.12)),yy,np.full(n,.03)]+v*a_+A([0,0,-4.9])*a_**2;Pp[:,2]=np.maximum(Pp[:,2],.04);B=rocks_(n,90+s,(1.2,1.,.45))*(q.uniform(.05,.24,n)*ok)[:,None,None]*.6;X=np.einsum('nij,nkj->nki',rotv(q.normal(size=(n,3)),a_[:,0]*q.uniform(4,12,n)),B)+Pp[:,None];return Mesh(X.reshape(-1,3),(RT[None]+np.arange(n)[:,None,None]*8).reshape(-1,3),'rub',.8,True)
NCH=Chunks(120,95,lambda q,n:np.c_[q.normal(0,1.2,n),q.uniform(9.,13.,n),q.uniform(-.4,.3,n)],lambda q,n,p:np.c_[p[:,0]*2.2+q.normal(0,1.6,n),q.uniform(3.,13.,n),q.uniform(1.,9.,n)],(.15,1.15),'rub',9.8,None)
def s8c(t,S):   # angle three: the whole ring, the pillar across it, and her on her way out
    a=max(0,t-35.6333);u=sm(t,35.6,37.1);S['cam']=(lp((-10.5,-10.5,11.5),(-13.5,-15.5,17.5),eo(t,35.6,37.1,1.6)),lp((0,6.6,1.2),(0,12.5,3.4),u),lp([60],[57],u)[0]);S['roll']=-7+3*u;S['blow']=eo(t,35.63,36.6,2)*.8
    y=8.2+a*19;z=1.2+a*7.5-1.2*a*a;S['V']=fig(V_ARCH,t,(0,y,z),rot((1.,.25,.1),-(1.2+a*11)),(.0,1.2,.1),(0,0,.98));S['vair']=1;S['K']=fig(V_(K_INV,HL=(.10,-.48,-.02),HR=(-.10,-.48,-.02)),t,(0,-.45,2.1),RINV,(0,-.6,-.4),(0,0,.98))
    def fx_(GK,GV,S):
        w=clock(t);k=1-sm(t,36.55,36.95);o=A([0,.05,1.45]);d=nz(A([0,1.,.055]));L=min(75.,3+a*140)
        if k>0:beam(o,d,L,3.0*k*(1+.25*pulse(t,35.63,7)),w,BLU,1,2,.8,40.,.0,14,muzzle=.10);
        e=A([0,10.8,.2]);flash(e,3.4,1-cl(a/.13),(WH,CY,INKC),8);chunk(NCH,a);sparks(e,t,35.6333,110,(0,.8,.7),.9,(6,24),1.2,9,6.,.05,(CY,WH,GO));dust(e,t,35.6333,26,1.2,1.5,6.,2.4,(0,2.,0),7,'du2',z0=-3);dust(A([0,3.,0]),t,35.70,22,.8,1.4,4.5,1.2,(0,0,0),8,'du1');ringburst(e,(0,0,1),t,35.6333,9.,.55)
        p=GV['hc'];Q=[A([0,8.2+x*19,1.2+x*7.5-1.2*x*x]) for x in np.linspace(max(0,a-.55),a,24)];Q=A(Q);q=np.linspace(0,1,24);sw=.30*np.sin(q*22-w*20)
        ribbon(Q+A([1.,0,0])*sw[:,None]*.6,.62*q**.7*(1-q*.35),L_('#3a3650'),1.,0);ribbon(Q+A([0,0,1.])*sw[:,None]*.5,.40*q**.8*(1-q*.4),L_('#5f5a78'),1.,0);ribbon(Q,.14*q,LI,1.,0);sparks(p,w%.5,0,30,(0,-1.,.1),.7,(2,9),.5,int(w*2),2.,.035,(LI,EM,WH));shards(Q[0],t,35.6333,8,20,(5,12),(0,1.,.3),1.,'vgaunt',(.10,.26));lines(t,d,e,36,a=.7*(1-u*.7),seed=28)
    S['fx']=fx_;S['amb']=.5;S['light']=dict(sh=15.,focus=(0,2.,0),pts=[(A([0,4.,2.5]),'#38BDF8',11.,.55*(1-sm(t,36.55,36.95)))],fog=(30,120,.35))
# ---------------------------------------------------------------- scene 9: one knee, two eyes, and round again
K_KNEE=P(FL=(.20,-.32,0),FR=(-.17,.36,.02),fpR=1.0,fyL=.18,fyR=-.10,hip=(-.02,.03,-.47),hroll=-.05,bend=.42,twist=.14,side=.06,hp=-.16,hy=-.10,HL=(.26,-.30,-.32),HR=(-.32,-.30,-.62),kL='relax',kR='fist',eL=(.9,.5,.1),eR=(-.9,.5,.1),knL=(.35,-1,.3),knR=(-.25,-1,-.5))
KL=A([-.05,-1.15,0])
def s9k(t):
    d=pk(t,[(37.1,V_(K_TUCK,bend=.6,HL=(.42,-.10,.10),HR=(-.42,.05,.05))),(37.45,V_(AIR,FL=(.16,-.28,.10),FR=(-.15,.20,.06),bend=.20)),(37.62,V_(K_KNEE,bend=.66,hp=-.42,hip=(-.02,.03,-.53)),'o'),(37.80,V_(K_KNEE,bend=.60,hp=-.40)),(38.45,K_KNEE),(39.1,V_(K_KNEE,bend=.30,hp=-.05,hy=-.02)),(39.8,V_(K_KNEE,bend=.27,hp=.0,hy=.10))]);z=3.3*max(0,1-((t-37.0)/.62)**1.9) if t<37.62 else 0;tw=rot((1.,0,0),1.9*(1-sm(t,37.0,37.45)))
    return fig(breathe(d,t,.7),t,KL+A([0,0,z]),RZ(.12)@tw,(.26,.10,.05+(.5 if t<37.62 else 0)),(0,0,.0)) if t>=37.62 else fig(d,t,KL+A([0,0,z+.0]),RZ(.12)@tw,(.1,.1,.8))
def after(t,GK):   # what the fight left behind: dust that is still coming down, cyan ash, a hole in the horizon
    w=clock(t);q=np.random.RandomState(31);n=70;b=q.random((n,3));Pp=np.stack([(b[:,0]-.5)*9,(b[:,1])*12-3,((b[:,2]-w*.06*(.5+b[:,0]))%1)*4.5],1);ok=clear_(Pp,.2)&(np.linalg.norm(Pp-C.cam['pos'],axis=1)>.7);D=np.stack([np.cos(w*2+b[:,0]*30),0*w+b[:,1],np.sin(w*1.4+b[:,1]*30)],1);D/=np.linalg.norm(D,axis=1)[:,None];darts(Pp[ok],D[ok],.05,.011,np.where((np.arange(n)%2)[:,None]==0,CY,EH)[ok],1.,0,.4)
    for L in'LR':wisp(GK[L]['cuff']+A([0,0,.04]),w,.50,.017,2,L_('#c8ecfb'),(.14,.05,0),3 if L=='L' else 7,.9)
    smoke_collar(GK,t);glow(A([2.,60.,16.]),2.6,CY,.5)
def s9a(t,S):
    S['K']=s9k(t);S['ground']=t>=37.62;u=eo(t,37.1,38.35,2.6);S['cam']=(lp((-5.2,-9.5,8.6),(-1.05,-3.55,1.02),u),lp((0,3.2,.5),(-.02,-1.05,.98),u),lp([56],[43],u)[0]);S['roll']=6-3*u;S['blow']=.8
    def fx_(GK,GV,S):
        after(t,GK);dust(A([0,4.,0]),t-.0,36.2,26,.75,3.2,3.4,1.0,(.6,0,0),8,'du1')
        if t>=37.62:o=KL+A([-.05,-.1,0]);dust(o,t,37.62,20,.22,1.1,1.8,.35,(0,0,0),5,'du2');spikes(o+A([0,0,.02]),t,37.62,1.1,18,.28,.5,DUST,3);sparks(o,t,37.62,30,(0,0,1),1.1,(1,5),.5,5,8.,.009,(CY,WH));cracks(KL[:2]+A([-.1,-.1]),.9,eo(t,37.62,37.8,2),9,14,.020,z=.012)
    S['fx']=fx_;S['light']=dict(sh=4.,pts=[(A([0,2.2,.25]),'#FF7A1E',3.,.35)])
def s9b(t,S):
    p=s9k(t);S['K']=p;S['ground']=1;G=rig.body(cast.KA,dict(p));R,T=p['xf'];h=R@G['hc']+T;u=sm(t,38.45,39.75);wp=ei(t,39.80,40.0,1.7);S['blow']=.8;b=lp(h+A([-.62,-2.35,-.06]),h+A([-.30,-1.22,-.02]),u);k=h+A([0,.02,-.075+.035*u])
    F=A([-1.05,1.35,.62]);D0_=k-b;D1=nz(A([-4.05,6.9,3.05])-F)*np.linalg.norm(D0_);S['cam']=(b,b+lp(D0_,D1,wp),lp([32],[27],u)[0]*(1-wp)+58*wp);S['roll']=3*(1-wp)+12*wp;S['shk']=.5
    def fx_(GK,GV,S):
        after(t,GK);r=C.cam['R']
        for i,(t0,y0,y1,z) in enumerate(((39.80,.55,-.30,1.7),(39.835,-.62,.42,2.1),(39.90,.10,.70,2.6))):   # in from the right edge
            if t>=t0:a=cl((t-t0)/.07);o=C.cam['pos']-r[:,2]*z;e0=o+r[:,0]*z*1.6+r[:,1]*y0*z;e1=o-r[:,0]*z*1.6+r[:,1]*y1*z;lance(e0+(e0-e1),lp(e0,e1+(e1-e0)*.4,a),t,t0,41.,.022*z,i+60);sparks(lp(e0,e1,a),t,t0,30,-r[:,0],.4,(4,14),.4,i+4,2.,.010*z,(EM,LI,WH))
        if t>39.80:lines(t,r[:,0],k,50,a=.9,seed=30)
        elif 39.28<t<39.45:glow(h+A([-.02,-.2,.0])+r[:,0]*.30+r[:,1]*.10,.16*(1-abs(t-39.36)/.09),CR,.6)
    z_=sm(t,39.28,39.36)*(.8+.2*math.sin(t*40));S['fx']=fx_;S['amb']=.5;S['light']=dict(sh=1.6,pts=[(h+A([.55,-.40,.02]),'#FF1E42',.95,.42*z_),(A([0,2.2,.25]),'#FF7A1E',3.,.3)])
SHOTS=[(0,s1a),(1.40,s1b),(2.30,s1c),(3.30,s1d),(290/60,s2a),(6.50,s2b),(8.50,s3a),(10.20,s3b),(12.,s4a),(14.80,s4b),(16.,s4c),(18.,s5a),(18.65,s5b),(21.40,s5c),(24.,s6a),(26.70,s6b),(28.55,s6c),(29.,s7a),(31.70,s7b),(34.,s8a),(34.75,s8b),(35.60,s8c),(37.10,s9a),(38.45,s9b)]
