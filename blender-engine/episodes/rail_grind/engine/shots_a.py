# 0:00 - 0:18.  Scenes 1 to 4
CS=lambda c,look,x,y,z:(lambda b:(lambda r:A(look,float)+r*x+np.cross(b,r)*y+b*z)(nz(np.cross(A([0,0,1.]),b))))(nz(A(c,float)-A(look,float)))   # point in the view space of a camera at c looking at look
GUARD=P(FL=(.17,-.30,0),FR=(-.18,.30,0),fyL=.10,fyR=-.65,fpR=.25,hip=(.02,0,-.15),hroll=.04,bend=.20,twist=-.36,side=.05,hy=.28,hp=-.12,HL=(.17,-.38,-.12),HR=(-.32,-.12,-.26),kL='fist',kR='fist',eL=(.8,.5,-.9),eR=(-.9,.7,-.4),knL=(.30,-1,0),knR=(-.55,-1,0))
AIR=P(FL=(.20,-.30,.40),FR=(-.17,.20,.20),fpL=.35,fpR=.95,fyL=.2,fyR=-.3,hip=(0,.04,-.04),hroll=.06,bend=.26,twist=-.26,side=.10,hy=.22,hp=.10,HL=(.52,-.14,.02),HR=(-.46,.06,-.16),kL='relax',kR='fist',eL=(.9,.6,-.4),eR=(-.9,.7,-.3),knL=(.40,-1,.3),knR=(-.35,-1,.2))
V_CROSS=P(FL=(.24,-.26,0),FR=(-.26,.30,0),fyL=.20,fyR=-.8,hip=(-.02,0,-.16),hroll=-.04,bend=.16,twist=-.20,side=-.05,hp=-.10,hy=.16,HL=(-.10,-.32,-.04),HR=(.12,-.36,-.14),kL='open',kR='open',fL=(-.75,-.35,.6),fR=(.75,-.35,.6),nL=(-.2,-.9,-.2),nR=(.2,-.9,-.2),eL=(1.,.1,-.5),eR=(-1.,.1,-.5),knL=(.4,-1,0),knR=(-.7,-.8,0))
V_CAST=V_(V_CROSS,HL=(.34,-.44,.22),HR=(-.46,-.40,-.10),fL=(.15,.25,1.),fR=(-.15,.25,1.),nL=(0,-.80,.60),nR=(0,-.80,.60),bend=.02,hip=(0,-.03,-.20),twist=.18,hp=.06,hy=.02,eL=(1.,.3,-.6),eR=(-1.,.3,-.6))
V_WIDE=P(FL=(.36,-.24,0),FR=(-.36,.18,0),fyL=.45,fyR=-.8,hip=(.03,0,-.21),hroll=.04,bend=.22,twist=-.16,side=.04,hp=-.02,hy=.12,HL=(.20,-.25,-.26),HR=(-.20,-.25,-.28),kL=(.7,.6,.7,.9),kR=(.7,.6,.7,.9),fL=(-.35,-.6,.7),fR=(.35,-.6,.7),nL=(-1.,-.1,-.1),nR=(1.,-.1,-.1),eL=(1.,.5,-.2),eR=(-1.,.5,-.2),knL=(.7,-1,0),knR=(-.9,-.8,0))
V_KNEE=V_(V_WIDE,FL=(.22,-.38,.42),fpL=.25,hip=(-.06,.04,-.12),hroll=-.05,bend=.10,hp=.05,HL=(.42,-.10,-.30),HR=(-.42,-.02,-.34),kL='fist',kR='fist',fL=(.1,-.4,-.9),fR=(-.1,-.4,-.9))
V_LOAD=V_(V_WIDE,HL=(.15,-.19,-.17),HR=(-.15,-.19,-.19),bend=.34,twist=-.30,hip=(0,.06,-.25),hp=-.18,hy=.22)
_nb=A([0,-math.cos(EL),math.sin(EL)])
def V_FIRE(**k):b=dict(hip=(0,.06,-.24),hyaw=-.22,hpit=.05,bend=.10,twist=.12,hp=.02,hy=.10,FL=(.30,-.42,0),FR=(-.28,.50,0),fyL=.15,fyR=-1.0,knL=(.35,-1.,0),knR=(-.8,-.7,0),wL=A([.115,-.56,1.17]),wR=A([-.085,-.60,1.08]),fL=(.18,.62,.75),fR=(-.18,.62,.75),nL=tuple(_nb),nR=tuple(_nb),kL='open',kR='open',eL=(.8,.2,-.8),eR=(-.8,.2,-.8));b.update(k);return P(**b)
def vfire(t,wind=(.10,.45,.10),**k):   # her body shudders under the recoil
    w=clock(t);j=.010*math.sin(w*83)+.007*math.sin(w*57);p=V_FIRE(**k);p['bend']=p['bend']+j*1.6;p['hip']=p['hip']+A([0,j*.6,-abs(j)*.5]);p['wL']=p['wL']+A([0,j,j*.6]);p['wR']=p['wR']+A([0,j,-j*.5]);return fig(p,t,(0,vy(t),0),0.,wind)
def feed(GV,w,k=1.):   # pulses running from the reactor to the palm vents
    if GV is None:return
    for L in'LR':
        g=GV[L];Q=A([GV['clasp'],GV['clasp']*.45+g['sh']*.55+GV['CM']@A([0,-.09,0]),g['el']+GV['CM']@A([0,-.05,.02]),g['cuff']]);n=16;u=np.linspace(0,3,n);X=np.stack([np.interp(u,range(4),Q[:,i]) for i in range(3)],1);X=X+view(X)*.045;ph=(u/3*2.2-w*4.5)%1.;ribbon(X,.0035+.0085*k*np.clip(1-np.abs(ph-.5)*5,0,1),CR,1.,0)
    glow(GV['clasp']+view(GV['clasp'])*.04,.10+.03*math.sin(w*30)*k,CR,.5)
def smoke_collar(GK,t):
    if GK is not None and t>=1.66:q=GK['collar'];o=nz((q-GK['nk'])*A([1,1,0]));wisp(q,clock(t),.30,.0075,2,L_('#d8dbea'),wind=tuple(o*.16),al=.85)
def cuffs(GK,w,k=1.):   # his own power always leaves through the cuffs and palms
    for L in'LR':coil(GK[L]['cuff']-nz(GK[L]['f'])*.05,GK[L]['palm'],.075,w,(CY,WH),2,3 if L=='L' else 9,.0045*k)
# ---------------------------------------------------------------- scene 1: the straight laser cage
CUTP=M1+A([0,0,4.0]);HAND=A([.15,-.45,1.35])
M1X=Chunks(70,31,lambda q,n:CUTP+q.normal(0,1,(n,3))*A([.75,.6,.35]),lambda q,n,p:nz(A([.62,-.85,.10]))*q.uniform(3.,13.,n)[:,None]+q.normal(0,2.0,(n,3))+A([0,0,2.2]),(.06,.55),'rub',9.8,None)
M1Y=Chunks(60,32,lambda q,n:CUTP+q.normal(0,1,(n,3))*A([.8,.6,.3]),lambda q,n,p:q.normal(0,3.6,(n,3))+A([.6,-1.,2.]),(.03,.22),'mono2',9.8,None)
def s1a(t,S):   # already mid-shatter: two ruler-straight lances through monolith one while he sprints out from under it
    u=cl(t/1.40);kp=A([-3.55+1.75*u+.35*u*u,5.6-1.5*u,0]);ph=2.3+t*12.6;S['K']=fig(run(ph,.62,hy=.10),t,kp+A([0,0,0]),yw(1.55,-1.2),(-.42,.30,.12));S['ground']=1
    c=A([-1.05+.55*u,1.35-.25*u,.62]);S['cam']=(c,lp((-4.05,6.9,3.05),(-3.1,6.6,2.35),sm(t,0,1.3)),60-3*u);S['roll']=12-4*sm(t,0,1.2)
    a=t+.10
    def fx_(GK,GV,S):
        chunk(M1X,a);chunk(M1Y,a*1.2)
        e=CUTP+nz(CUTP-HAND)*30;lance(HAND,e,t,-1,.62,.060,1);f=A([3.4,2.4,7.4]);lance(f,CUTP+A([.1,0,.05])+nz(CUTP-f)*30,t,-1,.70,.060,2)
        g=A([.5,.2,.35]);lance(g,g+nz(A([-3.9,8.1,1.5]))*40,t,.78,1.16,.045,3);h_=A([4.6,3.1,2.9]);lance(h_,h_+nz(kp+A([.2,.9,1.95])-h_)*40,t,.92,1.32,.045,4)
        flash(CUTP+A([.35,-.5,0]),1.7,1-cl(t/.16),(WH,CR,INKC),3);D=nz(A([.6,-.8,.3]));sparks(CUTP,a,0,90,D,.9,(4,15),.95,5,6.,.020,(EM,LI,WH,EH));sparks(CUTP,t,.12,60,D,1.1,(2,9),1.1,8,7.,.016,(LI,EM,WH))
        dust(CUTP+A([0,-.4,-.3]),a,0,16,.55,1.5,2.6,.6,D*1.2,3,'du2',z0=-9);dust(A([M1[0]+.6,M1[1]-1.2,0]),t,.25,14,.40,1.3,2.0,.5,(0,0,0),6,'du1');lines(t,D,CUTP,34,a=.75*(1-.5*u),seed=3)
        n=26;w=clock(t);q=np.random.RandomState(4);b=q.uniform(0,1,(n,3));z=(b[:,2]+w*q.uniform(.9,1.8,n))%1;R=C.cam['R'];Pp=C.cam['pos']-R[:,2]*(3.6-3.3*z)[:,None]+R[:,0]*((b[:,0]-.5)*2.6)[:,None]+R[:,1]*((b[:,1]-.5)*3.6)[:,None];darts(Pp,R[:,2]*.8+R[:,0]*.3,.16,.007,np.where((np.arange(n)%2)[:,None]==0,EM,LI),1.,0)
    S['fx']=fx_;S['light']=dict(pts=[(CUTP+A([.5,-.9,0]),'#FF1E42',7.,.55*(1-u*.6))],sh=9.)
def s1b(t,S):   # tight close-up: a lance grazes past and singes the collar. He does not blink
    kp=A([-1.6,3.6,0]);b=sm(t,1.56,1.74)*(1-.55*sm(t,2.10,2.30));q=V_(breathe(GUARD,t,.5),hr=-.30*b,hy=.30+.14*b,hp=-.10+.05*b,side=.05-.12*b,twist=-.40);S['K']=fig(q,t,kp,.0,(.20+.5*pulse(t,1.64,4),.20,.05));S['ground']=1
    hd=kp+A([.0,-.20,1.60]);c=hd+A([-.62,-1.72+.10*sm(t,1.4,2.3),-.10]);pan=1-eo(t,1.40,1.52,2.4);lk=hd+A([.02,0,-.07]);S['cam']=(c,lk+A([-1.7*pan,.3*pan,.5*pan]),31-2.5*sm(t,1.5,2.2));S['roll']=8;S['shk']=.6
    def fx_(GK,GV,S):
        p=GK['collar']+A([-.045,-.01,.050]);a=CS(c,p,-2.2,-1.25,1.25);e=p+(p-a)*3.2;a=p+(a-p)*1.6
        if t>=1.60:
            lance(a,e,t,1.60,1.86,.020,5);z=pulse(t,1.65,7)
            sparks(GK['collar'],clock(t),clock(1.645),34,nz(e-a)+A([0,-.3,.5]),.55,(1,4.5),.40,6,4.,.0050,(EH,WH,EM,LI));glow(GK['collar']+view(GK['collar'])*.05,.10*z+.02,CR,.6) if z>.1 else None
        for i,(x,y) in enumerate(((-3.2,2.2),(3.4,2.6))):lance(CS(c,lk,x,-3.4,-2.4-i),CS(c,lk,-x*.6,y+1.4,-3.4-i),t,1.40+.1*i,1.58+.5*i,.03,8+i)
        smoke_collar(GK,t);lines(t,A([1,0,0]),lk,20,a=.55*pan+.35*pulse(t,1.64,5),seed=4)
    S['fx']=fx_;S['light']=dict(pts=[(hd+A([-.40,-.30,-.20]),'#FF1E42',.95,.55*sm(t,1.59,1.63)*(1-sm(t,1.84,1.94)))],sh=1.2);S['amb']=.6
SLAB=rock(904,1.,(1.30,1.05,.30),'mono2')
def s1c(t,S):   # low behind his boots: through the crossing lances, one foot on a falling slab, and up
    x0,y0=-3.6,3.2;d=(t-2.30);tk=3.0;y=y0-4.6*min(d,.62);x=x0+.42*math.sin(d*6.6);ph=1.2+d*13.2;sl=A([x0+.25,y0-3.55,.62-.30*ei(t,2.9,3.25,2)])
    if t<2.92:q=run(ph,.70);pz=A([x,y,0]);R=yw(.10+.35*math.cos(d*6.6),-1.)
    else:
        v=max(0,t-tk);cr=V_(run(1.1,.60),FL=(.12,-.26,.10),FR=(-.14,.34,.12),hip=(0,.02,-.42),bend=.62,hp=-.45,HL=(.34,.30,-.30),HR=(-.34,.34,-.32));up=V_(AIR,FL=(.12,-.16,.50),FR=(-.12,.10,-.02),fpL=.5,fpR=1.0,bend=.02,hp=.35,hip=(0,0,0),HL=(.24,-.20,.36),HR=(-.36,.10,-.40),kL='fist')
        q=pk(t,[(2.92,run(1.2+.62*13.2,.70)),(2.985,cr,'o'),(3.07,up,'o'),(3.30,up)]);k=sm(t,2.88,2.99);pz=lp(A([x,y,0]),sl+A([0,.05,.26]),k)+A([0,-3.6*v,20.*v-8*v*v]);R=yw(.10,-1.)
    S['K']=fig(q,t,pz,R,(.06,.55,.12-1.0*sm(t,3.0,3.08)));cy=y+1.75 if t<2.92 else y0-4.6*.62+1.75+.25*sm(t,2.92,3.3)
    S['cam']=((x0+.55,cy,.30),pz*A([.8,1,.72])+A([x0*.2,-.5,.95]),52+6*sm(t,3.0,3.15));S['roll']=-12+5*sm(t,2.9,3.1)
    def fx_(GK,GV,S):
        an=.35+1.3*max(0,t-2.98)+.15*math.sin(t*3);C.fr.add(move(SLAB,RX(-an*.55)@RZ(.4),sl-A([0,0,1.9*max(0,t-3.0)**1.5])))
        for i,(a,b,t0,t1) in enumerate((((3.2,-1.4,.7),(-9.,-5.4,2.9),2.34,2.74),((-8.4,1.2,2.7),(1.4,-8.,.9),2.46,2.92),((2.4,-3.4,3.4),(-9.4,-6.4,.8),2.86,3.3),((-9,-3.,.5),(2.,-7.5,5.6),2.94,3.3))):a,b=A(a),A(b);lance(a-(b-a)*2,b+(b-a)*2,t,t0,t1,.05,i+20)
        if t>=3.0:o=sl+A([0,.1,.1]);dust(o,t,3.0,18,.30,.9,2.2,.7,(0,.6,0),4,'du2');spikes(o,t,3.0,1.2,18,.3,.6,DUST,3);sparks(o,t,3.0,46,(0,.4,.7),.9,(2,9),.6,6,8.,.012,(EM,WH,LI));chunk(KCH,t-3.0);ringburst(o,(0,.3,1),t,3.0,1.5,.26,(WH,VC))
        for L in'LR':
            q_=GK[L]['sole']
            if q_[2]<.08 and t<2.95:dust(q_,t%.24,0,3,.10,.24,.5,.12,(0,.6,0),int(t*9),'du1')
        smoke_collar(GK,t);lines(t,A([0,1,0]),GK['hc'],36,a=.75,seed=9)
    S['fx']=fx_
KCH=Chunks(40,41,lambda q,n:np.c_[-3.35+q.normal(0,.35,n),-.30+q.normal(0,.3,n),q.uniform(.4,.8,n)],lambda q,n,p:np.c_[q.normal(0,2.,n),q.normal(1.4,1.6,n),q.uniform(.4,5.,n)],(.04,.26),'rub2')
SHT=[(3.42,'L',.10),(3.62,'R',-.10),(3.86,'L',.28),(4.10,'R',-.28)]
def s1d(t,S):   # she snaps both gauntlets across her body and boxes him in: four straight lances, one point
    q=pk(t,[(3.30,V_CROSS),(3.36,V_CROSS),(3.42,V_CAST,'i'),(3.56,V_(V_CAST,twist=.26)),(3.62,V_(V_CAST,twist=-.10,HR=(-.50,-.42,.02),HL=(.38,-.38,.12)),'i'),(3.80,V_(V_CAST,twist=.0)),(3.86,V_(V_CAST,twist=.24,HL=(.32,-.48,.28)),'i'),(4.04,V_(V_CAST,twist=.1)),(4.10,V_(V_CAST,twist=-.08,HR=(-.52,-.40,.06)),'i'),(4.60,V_(V_CAST,hp=.0,side=.06))])
    S['V']=fig(q,t,(0,0,0),-.10,(.22,.34,.10));u=cl((t-3.30)/1.5);S['cam']=((-1.30-.12*u,-2.75+.30*u,.72),(-.02,-.10,1.30),43-3*u);S['roll']=-9+4*u;tgt=KP0
    def fx_(GK,GV,S):
        w=clock(t)
        for i,(t0,L,dx) in enumerate(SHT):
            p=GV[L]['palm'];e=tgt+A([dx*7,0,(i-1.5)*.8]);lance(p,p+nz(e-p)*40,t,t0,4.72,.040,i+30)
            if 0<=t-t0<.10:flash(p+nz(e-p)*.08,.42,1-(t-t0)/.10,(WH,CR,INKC),i)
            sparks(p,t,t0,26,nz(e-p),.6,(2,9),.4,i+3,3.,.010,(LI,WH,EM))
        for L in'LR':coil(GV[L]['el'],GV[L]['palm'],.085,w,(LI,CR),3,5,.006)
        feed(GV,w,1.2);lensdebris(wipe(t),5)
    S['fx']=fx_;S['light']=dict(pts=[(A([.0,-.75,1.45]),'#FF1E42',1.4,.40*sm(t,3.40,3.46))],sh=2.8)
def wipe(t):return float(np.interp(t,[4.70,4.80,fr_(292),5.10],[0,.375,.625,1.]))
# ---------------------------------------------------------------- scene 2: the midair trap
def s2a(t,S):   # high crane behind his shoulder: nothing under him but sky, and her far below
    u=sm(t,4.8,6.6);hv=A([.05*math.sin(t*1.6),0,.10*math.sin(t*1.3)+.25-.35*u]);q=breathe(V_(AIR,twist=-.26+.10*math.sin(t*1.1),HL=(.54,-.10+.05*math.sin(t*2.2),.06),HR=(-.48,.08,-.10+.05*math.sin(t*2.6))),t);S['K']=fig(q,t,KP0+hv,PI-.15,(.10,.10,.62),(0,0,.98))
    a=-.62+.42*u;off=A([math.sin(a)*2.05,-math.cos(a)*2.05,1.62-.25*u]);k=KP0+hv+A([0,0,.35]);S['cam']=(k+off,lp(k+A([.26,.55,-.35]),(0,-1.5,2.),.10),57);S['roll']=8-5*u;S['shk']=.7
    def fx_(GK,GV,S):
        w=clock(t);smoke_collar(GK,t);n=26;q=np.random.RandomState(3);b=q.random((n,3));R=C.cam['R'];z=(b[:,2]+w*q.uniform(.8,1.6,n))%1;Pp=KP0+np.stack([(b[:,0]-.5)*5,(b[:,1]-.5)*5,z*7-4],1);darts(Pp,(0,0,1.),.42,.006,L_('#b9b2e4'),.8,0)
        o=A([0,-.35,1.25]);glow(o,.50+.08*math.sin(t*40),CR,.9);star(o,.34,LI,6,t*5,.2,1,0,.3,int(t*24));lines(t,A([0,0,1]),k,22,a=.45,seed=6);lensdebris(wipe(t),5)
    S['V']=fig(V_(V_WIDE,hp=.35),t,(0,0,0),0.,(.05,.05,.2));S['fx']=fx_;S['light']=dict(sh=2.6,focus=KP0,pts=[(A([0,-.4,1.3]),'#FF1E42',4.,.6)],fog=(22,95,.45))
def s2b(t,S):   # the stomp, the chin, the charge
    q=pk(t,[(6.50,V_KNEE),(6.545,V_(V_KNEE,FL=(.24,-.36,.46))),(6.60,V_WIDE,'i'),(6.80,V_(V_WIDE,hp=.10,hy=.05)),(7.05,V_(V_WIDE,hp=-.10)),(7.40,V_LOAD),(7.9,V_(V_LOAD,bend=.40,twist=-.36)),(8.36,V_(V_LOAD,bend=.44,twist=-.46,hip=(0,.10,-.30))),(8.50,V_(V_LOAD,bend=.40,twist=-.40,hip=(0,.08,-.28)))]);j=.008*sm(t,7.4,8.5);w=clock(t);q['HL']=q['HL']+A([nse(t,6)*j,nse(t,7)*j,nse(t,8)*j]);q['HR']=q['HR']+A([nse(t,9)*j,nse(t,5)*j,nse(t,3)*j])
    S['V']=fig(breathe(q,t,1.2),t,(0,0,0),-.08,(.06,.10,.30+.55*sm(t,7.0,8.4)));u=sm(t,6.66,8.45);tl=1-eo(t,6.50,6.62,2.6);d=lp([3.55],[1.95],u)[0];S['cam']=((-.34*d,-.94*d,.52+.42*u),A([0,-.12,1.02+.17*u])+A([0,-.6,4.2])*tl,lp([42],[52],u)[0]);S['roll']=-6+3*u
    def fx_(GK,GV,S):
        ch=sm(t,6.95,8.4)
        if t>=6.60:dust((.30,-.22,0),t,6.60,18,.26,1.1,2.0,.45,(0,0,0),5,'du2');spikes(A([.3,-.2,.02]),t,6.60,1.25,20,.32,.6,DUST,8);chunk(STM,t-6.60);sparks((.3,-.2,.05),t,6.60,34,(0,0,1),1.,(1.5,6),.6,8,8.,.010,(EM,EH,WH))
        lev=sm(t,7.0,8.4);q_=np.random.RandomState(12);n=34;b=q_.uniform(0,6.28,n);r=q_.uniform(.7,2.4,n);z=lev*(q_.uniform(.1,1.9,n))+.03*np.sin(t*5+b);B=rocks_(n,77)*(q_.uniform(.02,.075,n)*min(1,lev*6))[:,None,None]*.6;X=np.einsum('nij,nkj->nki',rotv(q_.normal(size=(n,3)),t*q_.uniform(1,4,n)),B)+np.stack([np.cos(b)*r,np.sin(b)*r,z],1)[:,None];C.fr.add(Mesh(X.reshape(-1,3),(RT[None]+np.arange(n)[:,None,None]*8).reshape(-1,3),'rub',.7,True))
        for L in'LR':coil(GV[L]['el'],GV[L]['palm'],.080+.015*ch,w*1.4,(LI,CR,LI),2+int(3*ch),5 if L=='L' else 11,.004+.004*ch)
        m=(GV['L']['palm']+GV['R']['palm'])/2;m=m+view(m)*.05
        if ch>.1:arcsb(GV['L']['palm'],GV['R']['palm'],w,2+int(3*ch),.05,.004+.003*ch,(LI,WH,CR),3);star(m,.05+.11*ch+.02*math.sin(t*70),CR,9,t*8,.36,1,0,.03,int(t*24));star(m,.03+.07*ch,WH,8,-t*9,.42,1,0,.05,int(t*24)+4)
        q2=random.Random(int(t*20))
        for i in range(int(6*ch)):L='LR'[i%2];p=GV[L]['cuff'];D=nz(A([q2.uniform(-1,1),q2.uniform(-.6,.3),q2.uniform(-.3,1)]));arcsb(p+D*.07,p+D*q2.uniform(.25,.55),w+i,1,.05,.004,(LI,),i)
        feed(GV,w,1.2*ch+.2)
        if ch>.2:aura(np.stack([GV['L']['el'],GV['R']['el'],GV['L']['sh'],GV['R']['sh'],GV['hip']]),w,.55,int(20*ch),(LI,CR,LI),2,.016,1.6)
        lines(t,A([0,0,1]),m,28,a=.25+.55*sm(t,7.6,8.4),seed=7)
    S['fx']=fx_;S['light']=dict(pts=[(A([0,-.45,1.10]),'#FF1E42',1.15,.42*sm(t,7.0,8.2))],sh=2.8)
STM=Chunks(44,51,lambda q,n:np.c_[.3+q.normal(0,.35,n),-.2+q.normal(0,.3,n),np.full(n,.04)],lambda q,n,p:np.c_[(p[:,0]-.3)*4+q.normal(0,.9,n),(p[:,1]+.2)*4+q.normal(0,.9,n),q.uniform(.8,4.2,n)],(.03,.17),'rub')
# ---------------------------------------------------------------- scene 3: the mega-beam
FUN=Chunks(80,61,lambda q,n:np.c_[q.normal(0,.55,n),q.normal(-.7,.6,n),np.full(n,.03)],lambda q,n,p:np.c_[p[:,0]*2.2+q.normal(0,.8,n),-q.uniform(.4,6.5,n),q.uniform(2.,10.5,n)],(.04,.34),'rub')
def s3a(t,S):   # worm's eye past her shoulder: the beam goes off corner to corner
    a=t-8.50;q=vfire(t,(.12,.62,.20));k=eo(t,8.5,8.58,2);S['V']=q;u=sm(t,8.6,10.2);S['cam']=((-3.35-.20*u,-.25-.10*u,.38+.14*u),(0,-.66-.10*u,1.72+.10*u),61+2*u);S['roll']=-8
    L=min(60.,1.2+a*62)
    def fx_(GK,GV,S):
        w=clock(t);o=(GV['L']['palm']+GV['R']['palm'])/2+BD*.03;beam(o,BD,L,.50*(.82+.18*k+.35*pulse(t,8.5,9)),w,RED,1,1,1.,20.,0,12)
        for i in range(2):sparks(o+BD*.2,t,8.50,70,BD,.9,(4,16),.7,6+i,3.,.016,(LI,WH,EM))
        stream(o+BD*.25,BD*.7+A([0,0,.2]),w,60,(3,10),.75,.40,5,.010,(LI,WH,EM));chunk(FUN,a);dust((0,-.4,0),t,8.5,22,.36,1.2,3.0,.7,(0,0,0),6,'du2');dust((0,-.3,0),(t*1.1)%.9,0,10,.22,.9,2.0,.6,(0,0,0),9,'du1')
        flash(o,.9,1-cl(a/.10),(WH,CR,INKC),4);feed(GV,w,1.5);spikes(A([0,-.4,.02]),t,8.5,1.7,22,.35,.6,DUST,8);lines(t,BD,o,34,a=.70,seed=12)
    S['fx']=fx_;S['light']=dict(pts=[(A([0,-1.1,1.55]),'#FF1E42',2.2,.55),(A([0,-.6,.9]),'#A3E635',1.4,.22)],sh=3.4)
def s3b(t,S):   # from behind him, straight down the barrel
    u=cl((t-10.2)/1.8);k=KP0+A([.04*math.sin(t*2),0,.12*math.sin(t*1.4)]);q=V_(AIR,FL=(.24,-.34,.42),HL=(.54,-.22,.02),HR=(-.52,-.14,-.02),kL='open',bend=.34,hp=.22,twist=-.20-.08*u);S['K']=fig(q,t,k,PI-.12,(.08,-.35-.4*u,.75+.5*u),(0,0,.98));kk=k+A([0,0,.32]);S['cam']=(kk+A([-1.05-.25*u,-1.95-.55*u,1.50+.25*u]),kk+A([.12,.9,-.62]),58+4*u);S['roll']=-10
    L=4.+11.3*u**1.35
    def fx_(GK,GV,S):
        w=clock(t);o=OB(t);beam(o,BD,L,.42+.22*u,w,RED,1,1,1.,20.,-.9*u,10);e=o+BD*L;stream(e,BD+A([0,0,.1]),w,80,(3,12),.8,.45,5,.014,(LI,WH,EM));smoke_collar(GK,t);n=30;q=np.random.RandomState(6);b=q.random((n,3));z=((b[:,2]+w*q.uniform(1.,2.,n))%1);Pp=lp(o,k,0)+BD*(z*20)[:,None]+q.normal(0,1.1,(n,3));B=rocks_(n,12)*q.uniform(.05,.16,n)[:,None,None]*.6;X=np.einsum('nij,nkj->nki',rotv(q.normal(size=(n,3)),w*q.uniform(3,9,n)),B)+Pp[:,None];ok=np.linalg.norm(Pp-C.cam['pos'],axis=1)>1.6;X=X[ok];C.fr.add(Mesh(X.reshape(-1,3),(RT[None]+np.arange(len(X))[:,None,None]*8).reshape(-1,3),'rub',.7,True))
        lines(t,BD,e,40,a=.45+.4*u,seed=14)
    S['V']=vfire(t);S['fx']=fx_;S['light']=dict(sh=2.6,focus=KP0,pts=[(k+A([.1,1.1,-.9]),'#FF1E42',2.6,.30+.45*u),(k+A([-.4,.8,-.8]),'#A3E635',1.6,.20*u)],fog=(22,95,.45))
# ---------------------------------------------------------------- scene 4: fifteen percent speed
KH=KP0+A([0,.0,0.])
K_CALM=V_(AIR,FL=(.20,-.26,.34),FR=(-.18,.16,.18),bend=.18,twist=-.18,side=.05,hp=-.06,hy=.14,HL=(.40,-.16,-.28),HR=(-.42,-.08,-.34),kL='relax',kR='relax')
K_HIP=V_(AIR,FL=(.22,-.30,.36),FR=(-.19,.20,.24),bend=.30,twist=.62,side=-.08,hp=-.06,hy=-.52,hip=(.02,.03,-.08),HL=(-.02,-.34,-.40),HR=(-.36,-.10,-.42),kL=(.7,.6,.7,.8),kR=(.7,.6,.7,.8),eL=(.9,-.2,.5),eR=(-1.,.9,.2))
def s4a(t,S):   # nothing moves but the light. He is not afraid
    u=sm(t,12.,14.8);f=PI-.25;S['K']=fig(breathe(V_(K_CALM,hp=-.10+.06*u,hy=.10),t,.4),t,KH,f,(.16,-.10,.10),(0,0,.98));h=KH+A([.03,.13,.60]);S['cam']=(h+A([-.62+.18*u,1.48-.26*u,-.30+.08*u]),h+A([-.005,0,-.030]),35-2*u);S['roll']=-5+2*u;S['shk']=.35
    def fx_(GK,GV,S):
        w=clock(t);k=sm(t,12.5,13.6);SP_=np.stack([GK[L]['sh']+A([0,0,.05]) for L in'LR']+[GK['hc']+A([x,.03,.20]) for x in(-.10,0,.10)]+[GK['nk']+A([.1,0,.0])]);aura(SP_,w*5,.30,int(34*k),(CY,WH,VC),3,.0070,1.);smoke_collar(GK,t)
        n=34;q=np.random.RandomState(8);b=q.random((n,3));R=C.cam['R'];Pp=h+R[:,0]*((b[:,0]-.5)*1.0)[:,None]+R[:,1]*(((b[:,1]+w*.35*(.5+b[:,2]))%1-.5)*1.5)[:,None]+R[:,2]*((b[:,2]-.55)*.9)[:,None];ok=np.linalg.norm((Pp-GK['hc'])@R[:,:2],axis=1)>.17;s_=(.004+.010*b[:,1]);D=A([0,0,1.])+q.normal(0,.35,(n,3));D/=np.linalg.norm(D,axis=1)[:,None];darts(Pp[ok],D[ok],(s_*3.2)[ok],s_[ok],np.where((np.arange(n)%3==0)[:,None],CY,np.where((np.arange(n)%3==1)[:,None],LI,EM))[ok],1.,0,.45)
    S['fx']=fx_;S['amb']=.25;S['light']=dict(sh=.8,pts=[(h+A([.18,.62,-.62]),'#FF1E42',1.05,.50),(h+A([-.42,.30,-.42]),'#38BDF8',.80,.30*sm(t,12.6,13.6))],rk=1.)
def s4b(t,S):   # both wrists to the right hip; the core condenses between his palms
    u=sm(t,14.80,15.95);k=eo(t,14.95,15.75,2.);q=pk(t,[(14.80,V_(K_CALM,hp=-.06)),(15.45,K_HIP,'o'),(16.0,V_(K_HIP,twist=.66))]);p=fig(q,t,KH,PI-.10,(.16,-.10,.10),(0,0,.98));R,T=p['xf'];o=T+R@A([-.36,-.42,1.02]);r=.30*max(.05,k)
    X,Y,Z=R.T;X,Y,Z=R[:,0],R[:,1],R[:,2];kk=sm(t,14.85,15.35)
    if kk>0:
        G0=rig.body(cast.KA,dict(p))
        for L,dv in(('R',nz(A([-.35,.86,-.36]))),('L',nz(A([.45,-.10,.88])))):tg=o+(X*dv[0]+Y*dv[1]+Z*dv[2])*(max(r,.12)+.045);h0=R@G0[L]['h']+T;reach(p,L,lp(h0,tg,kk));aim(p,L,(X*-.4-Y*.8+Z*.2) if L=='R' else (-X*.75-Y*.55-Z*.2),-(X*dv[0]+Y*dv[1]+Z*dv[2]))
    S['K']=p;b=KH+A([0,.10,.30]);S['cam']=(lp(b+A([-.45,2.05,.10]),o+A([.55,2.0,.10]),u),lp(b*.70+o*.30+A([0,0,.10]),o*.50+b*.50+A([0,0,.06]),u),lp([40],[41],u)[0]);S['roll']=-4;S['shk']=.4
    def fx_(GK,GV,S):
        w=clock(t);w2=w*4+t
        if k>.02:
            core(o,r,w2,1.2,1.4);q_=np.random.RandomState(5);n=46;ph=(q_.random(n)+t*q_.uniform(.7,1.4,n))%1;D=q_.normal(size=(n,3));D/=np.linalg.norm(D,axis=1)[:,None];Pp=o+D*(r+.55*(1-ph))[:,None];ok=np.linalg.norm(Pp-GK['hc'],axis=1)>.24;darts(Pp[ok],-D[ok],(.10*np.sin(pi*ph)+.004)[ok],.0055,np.where((np.arange(n)%2)[:,None]==0,CY,WH)[ok],1.,0,.3)
        for L in'LR':arcsb(GK[L]['cuff'],o+nz(GK[L]['palm']-o)*r,t,2,.03,.0035,(CY,WH),3 if L=='L' else 8,14)
        cuffs(GK,t*.7,1.2);smoke_collar(GK,t);aura(np.stack([GK[L]['sh'] for L in'LR']+[GK['hc']+A([0,0,.2])]),w*5,.30,14,(CY,WH,VC),3,.0075,1.)
    S['fx']=fx_;S['amb']=.25;S['light']=dict(sh=1.4,pts=[(o,'#38BDF8',1.25,.50*k),(b+A([.2,.9,-1.0]),'#FF1E42',1.3,.32)])
def s4c(t,S):   # the whole idea in one picture: orb above, crust below, three inches of nothing between them
    u=sm(t,16.,18.);lk_=sm(t,16.55,17.05);s=17.3;lf=.10*(1-sm(t,16.0,16.6));p,o,(X,Y,Z)=surf(t,s,0,lf,0,SURF(),(.05,-.25,.35));S['K']=p;gp=o-BU*(OR+.038);c=gp+BU*.075+BD*.02;S['cam']=(c+A([-1.62+.30*u,0,0])+BU*.30+BD*-.12,c+A([0,0,0]),41-3*u);S['roll']=-10;S['shk']=.4
    def fx_(GK,GV,S):
        w=clock(t);R_=BR(t);q0=OB(t);beam(q0,BD,30,R_,w,RED,0,1,.34,9.,0,9);core(o,OR,t*.55,1.,.8,7.);sg=.5+.5*math.sin(t*9);gl=lk_
        th=np.linspace(-.62,.62,22)   # bright, clean lens of repulsion in the gap
        for e,c_,a_ in((.030,CD,1.),(.019,CY,1.),(.008,WH,1.)):Q=gp+BD*(np.sin(th)*.44)[:,None]+BU*((1-np.cos(th))*.10-.004)[:,None]+A([-.16,0,0]);ribbon(Q,e*(np.cos(th*2.4)*.5+.5)*(.65+.35*gl)*(1+.10*sg)+.0002,c_,a_,0)
        rings(gp+BU*.012,BU,.34,t*.8,lk_,1.+.25*(1-lk_),3,.030)
        if t>17.05:rings(gp,BU,.34,t*.8,1,1.+1.1*((t-17.05)%.32)/.32,1,.02)
        wt=t*.55;n=54;q=np.random.RandomState(9);ph=(q.random(n)+wt*q.uniform(.6,1.4,n))%1;sd=np.where(np.arange(n)%2==0,1.,-1.);D=BD*sd[:,None]*.72+BU*.70+A([-.25,0,0]);D=D+q.normal(0,.07,(n,3));D/=np.linalg.norm(D,axis=1)[:,None];P0=gp+BD*(sd*q.uniform(.16,.36,n))[:,None]-BU*.03+A([-.20,0,0]);darts(P0+D*(ph*.72)[:,None],D,.10*np.sin(pi*ph)+.006,.0065*(1-ph*.5),np.where((np.arange(n)%3==0)[:,None],WH,LI),1.,0,.7)
        for L in'LR':arcsb(GK[L]['palm'],o+nz(GK[L]['palm']-o)*OR,t,1,.02,.003,(CY,),2)
        smoke_collar(GK,t)
    S['fx']=fx_;S['amb']=.2;S['light']=dict(sh=1.2,pts=[(o,'#38BDF8',1.1,.45),(gp-BU*.3+A([-.5,0,0]),'#A3E635',.9,.25)])
