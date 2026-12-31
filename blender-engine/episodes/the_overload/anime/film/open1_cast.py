import pickle,hashlib
import anatomy as an
BYAW=RY_-.42            # he is turned a little to the lens, so his face can act
# ---------------------------------------------------------------- BRANT, poses. Hips and chest first, hands last
RC=V_(LUNGE,hip=(.03,-.16,-.24),hyaw=.50,hpit=.18,twist=.50,bend=.16,side=.05,hy=-.70,hp=-.10,HL=(.13,-.22,.02),fL=(-.1,-.3,.95),nL=(-.95,.25,-.05),eL=(.6,.4,-.95),HR=(-.10,-.58,.02),eR=(-1.,.25,-.4),knL=(.15,-1,0),knR=(-.15,-1,0))
RC2=V_(RC,hpit=.26,hip=(.03,-.22,-.27),bend=.20,twist=.58,hyaw=.56,hp=-.16)                       # he leans his whole weight on it
BNC=V_(RC,hip=(-.01,.05,-.20),hyaw=.02,twist=-.16,bend=.06,side=-.05,hy=.10,hp=.02,HL=(.20,-.30,-.10),HR=(-.24,-.36,-.02),eR=(-1.,.6,-.3),fR=(.1,-.7,.6),nR=(.9,.2,-.2))   # and the rubber throws it back
SHK=V_(BNC,hip=(.01,.08,-.17),bend=.10,twist=-.24,hy=.20,hp=.06,HR=(-.17,-.33,-.12),fR=(.05,-.55,.8),HL=(.16,-.30,-.16),fL=(-.1,-.6,.7))
LOOKF=V_(SHK,hp=-.34,hy=.0,bend=.16,HR=(-.12,-.34,-.14))                                 # looks at his own fist
LOOKU=V_(SHK,hp=.12,hy=.16,bend=.02,hip=(.0,.12,-.17),HR=(-.17,-.31,-.16),HL=(.18,-.28,-.20))   # then up, and up
GUP=V_(SHK,hip=(.01,.06,-.31),bend=.34,twist=.02,hyaw=.06,hy=.06,hp=.06,HL=(-.01,-.33,.09),HR=(.02,-.29,.03),fL=(-.25,-.10,1.),fR=(.25,-.10,1.),nL=(.1,1.,.1),nR=(-.1,1.,.1),eL=(1.,-.1,-.8),eR=(-1.,-.1,-.8))
GUH=V_(GUP,hip=(.0,.20,-.27),bend=.62,twist=-.20,hyaw=-.12,hp=-.30,hy=-.10,hr=.14,HL=(.03,-.24,.04),HR=(-.03,-.20,-.02))   # folded round the blow
GX=-1.52;GFL,GFR=SO(GX+.32,.10),SO(GX-.54,-.12)   # where he stands when the giant answers
FL0,FR0=SO(-.62,.10),SO(-1.42,-.10)
def feetB(p,gl,gr,rl=0.,rr=0.):return feetat('B',p,gl,gr,rl,rr)
TB4=51/60
_k=dict(hp=-.10,FL=RC['FL'],FR=RC['FR'],fyL=RC['fyL'],fyR=RC['fyR'],fpL=RC['fpL'],knL=RC['knL'],knR=RC['knR'],kL='fist',kR='fist')
GUL=dict(HL=(.13,-.24,.02),fL=(-.1,-.3,.95),nL=(-.95,.25,-.05),eL=(.6,.3,-1.));GUR=dict(HR=(-.14,-.24,.02),fR=(.1,-.3,.95),nR=(.95,.25,-.05),eR=(-.6,.3,-1.))
C1W=V_(RC,**{**_k,**GUR,**dict(hip=(.04,.06,-.26),hyaw=.62,twist=.55,bend=.20,side=.06,hy=-.80,HL=(.40,-.14,-.02),eL=(1.,.55,-.05),fL=None,nL=(-.5,-.2,-.85))})
C1H=V_(RC,**{**_k,**GUR,**dict(hip=(-.02,-.14,-.22),hyaw=-.34,twist=-.62,bend=.18,side=-.04,hy=.62,HL=(.10,-.46,.04),eL=(1.,.0,.12),fL=None,nL=(-.4,.1,-.9))})
C2H=V_(RC,**{**_k,**GUL,**dict(hip=(.03,-.20,-.24),hyaw=.58,twist=.62,bend=.20,hy=-.90,HR=(-.12,-.56,.02),eR=(-1.,.3,-.4),fR=None,nR=(.3,0,-1.))})
C3H=V_(RC,**{**_k,**GUR,**dict(hip=(-.03,-.14,-.34),hyaw=-.36,twist=-.60,bend=.40,side=.10,hy=.66,HL=(.08,-.48,-.14),eL=(.8,.4,-.7),fL=None,nL=(-.3,.6,-.6))})
C4W=V_(RC,**{**_k,**dict(hip=(-.05,.16,-.32),hyaw=-.55,twist=-.86,bend=.24,side=-.06,hy=.98,hp=-.12,HL=(.40,-.26,.00),fL=None,nL=(-.6,-.2,-.7),eL=(.5,.3,-1.),HR=(-.36,-.02,.02),eR=(-1.,.75,-.05),fR=(.15,-.75,.6),nR=(.9,.3,0))})
COMBO=((0.,'L',(-.15,-.02),.75),(14/60,'R',(.06,.02),.85),(29/60,'L',(-.05,-.20),.85),(TB4,'R',(.13,-.04),1.15))
show.HITS[:]=[(h,a,b,k) for h,_,(a,b),k in COMBO]
C3W=V_(C3H,hip=(.03,.0,-.36),hyaw=.42,twist=.40,bend=.42,side=.14,hy=-.60,HL=(.28,-.22,-.20),eL=(.85,.40,-.55))
_KB=[(-.13,C1W),(0.,C1H,'i'),(.04,C1H),(14/60,C2H,'i'),(.27,C2H),(.375,C3W),(29/60,C3H,'i'),(.52,C3H),(.69,C4W,'o'),(TB4,RC,'i'),(.915,RC2),(1.08,BNC,'i'),(1.20,SHK),(1.28,V_(LOOKF,hp=-.20)),(1.36,LOOKF,'o'),(1.44,LOOKF),(1.64,LOOKU,'o'),(1.95,V_(LOOKU,hip=(.0,.15,-.20),hp=.18)),(2.24,V_(GUP,hip=(.01,.05,-.26),hp=.12)),(2.52,GUP),(2.70,V_(GUP,hip=(.01,.09,-.35),bend=.38))]
LOW=('hip','hyaw','hpit','hroll','FL','FR','fpL','fpR','fyL','fyR');MID=('twist','bend','side')
def chain(t,K,a=.035,b=.018):   # power runs up the body: hips, chest, arm. Every blow in this film goes through here
    q=flow0(t,K);l=flow0(t+a,K);m=flow0(t+b,K)
    for k in LOW:q[k]=l[k]
    for k in MID:q[k]=m[k]
    return q
_XB=[None]
def _kchest(t):k=kragp(t);k.update(crk=0.,heat=0.,vz=show.visor(t));k['dent']=[];return cast.KRAG.pose(k)[0]
def _xb():   # how far he has to stand from the shell so that every fist lands with the arm nearly, never fully, straight
    if _XB[0] is None:
        o=[]
        for h,L,xz,_ in COMBO:
            c=_kchest(h)['cp'](*xz);q=chain(h,_KB);p=fig(q,h,(0,0,0),BYAW);s=wbG(p)[L]['sh'];r=.50 if L=='L' else .545;d=c-s;o.append([float(d[0]-math.sqrt(max(.02,(r+.112)**2-d[1]**2-d[2]**2)))])
        _XB[0]=o
    return _XB[0]
def b_a(t):   # 0 - 2.70
    q=chain(t,_KB,.030,.015);X=_xb()
    x=float(glide(t,[(-.1,X[0]),(0.,X[0]),(.05,X[0]),(14/60,X[1]),(.28,X[1]),(29/60,X[2]),(.54,X[2]),(.69,[(X[2][0]+X[3][0])/2-.06]),(TB4,X[3]),(.915,[X[3][0]+.03]),(1.12,[X[3][0]-.36]),(1.42,[GX-.03],'o'),(2.2,[GX]),(2.70,[GX])])[0])
    tr=.012*math.sin(t*88)*sm(t,TB4+.02,TB4+.05)*(1-sm(t,.92,.98));q=dict(q);q['twist']+=tr;q['hr']+=tr*1.4
    u=sm(t,.94,1.18);u2=sm(t,1.06,1.30);bx=lambda a,b,k,h:lp(a,b,k)+A([0,0,h*math.sin(pi*k)])
    gl=bx(FL0,GFL,u2,.075);gr=bx(FR0,GFR,u,.09)
    q['fyL'],q['fyR']=.10,-.55;piv=.25+.35*max(0.,float(q['hyaw']))   # the back heel comes up and turns with the hip
    vx=-2.8*math.exp(-((t-1.04)/.09)**2)
    p=fig(q,t,(x,0,0),BYAW,(-vx*.45-.04+.25*math.cos(t*26)*(t<.92),.05,.03));return feetB(p,gl,gr,0.,piv*(1-sm(t,.94,1.12))+.10)
def fistback(t):return 1-sm(t,.39,.46)
# ---- thrown: simulated from the moment the hold ends
T0,TH,TB,TR=2.70,2.90,206/60,3.505;TS=2.80   # contact, lift-off, bench, awake. TS: the hit-stop ends
def drive(t):u=cl((t-TS)/(TH-TS));return u*u*(1.6-.6*u)
def contactpose(t):
    u=sm(t,T0,T0+.05);v=drive(t);q=mixp(V_(GUP,hip=(.01,.09,-.35),bend=.38),GUH,u);q['twist']+=.010*math.sin(t*140)*(1-v);x=GX-.05*u-.36*v
    p=fig(q,t,(x,0,.10*v),BYAW-.10*u,(1.4*u,0,.05));lift=A([-.24*v,0,.13*v]);return feetB(p,GFL+lift,GFR+A([-.20*v,0,.04*v]),-.25*v,.10+.62*v)
def _sim():
    p=contactpose(TH);P0=rag.points(wbG(p));c=P0.mean(0);V=np.tile(A([-7.0,-.0,2.55]),(15,1));om=A([0,-6.2,.35]);V+=np.cross(om,P0-c)
    I=rag.I
    for k,f in(('kL',.80),('kR',.72),('aL',.62),('aR',.50),('hL',.42),('hR',.34),('eL',.80),('eR',.74),('h',1.06),('c',1.05)):V[I[k]]*=A([f,1,f])
    tb=TB-TH;key=hashlib.md5(repr((P0.round(5).tolist(),V.round(5).tolist(),tb,open('rag.py').read())).encode()).hexdigest();f='sim_'+key+'.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    base=V_(GUH,kL='fist',kR='fist');L=rag.Limp(rig,cast.BR,base,P0,V,1.7,brake=((tb,.28,2.1),),solid=.05,tone=9.);K=(L.R,L.K);pickle.dump(K,open(f,'wb'));return K
def wbG(p):
    G=rig.body(cast.BR,dict(p));R,T=p['xf'];f=lambda v:R@A(v,float)+T;o={k:f(G[k]) for k in('hip','ch','hc')}
    for L in'LR':o[L]={k:f(G[L][k]) for k in('hj','sh','el','h','kn','an','sole')}
    return o
_L=[None]
def ragp(t):
    if _L[0] is None:R,K=_sim();l=rag.Limp.__new__(rag.Limp);l.R,l.K=R,K;_L[0]=l
    p=dict(_L[0].pose(t-TH));R0,X0=p['xf'];x=_L[0];i=max(0,min(len(x.R)-1,int((t-TH)*240)));v=x.R[i][1].mean(0);p['limp']=True;k_=sm(t,TH-.02,TH+.07);p.update({'k'+L:tuple(4.2*(1-k_)+x_*k_ for x_ in p['k'+L]) for L in 'LR'});p['wind']=R0.T@(-v*.30+A([0,0,.05]));p['wt']=t*13;p['grav']=R0.T@A([0,0,-1.]);p['flo']=0.;return p
# ---- he is awake: over the shoulders, feet under him, skid, hand on the floor
def lowz(p):   # height of the lowest joint above the floor, with its flesh
    w=wbG(p);X=rag.points(w);return float(min((X[:,2]-rag.RAD).min(),w['L']['sole'][2]+.0,w['R']['sole'][2]+.0))
SKC=P(hip=(0,.10,-.52),hyaw=.10,hpit=.30,bend=.62,twist=-.30,hp=.10,hy=.05,side=-.10,FL=(.26,-.46,0),FR=(-.26,.30,0),fpL=-.10,fpR=.62,fyL=.25,fyR=-.45,knL=(.45,-1,.2),knR=(-.5,-1,-.2),HL=(.46,-.08,.00),HR=(-.45,-.16,-.50),kL='fist',kR=(1.4,1.3,1.3,1.5),fL=(.1,-.5,.7),fR=(-.10,-.45,-.90),nR=(.5,.6,-.4),nL=(-.9,.2,0),eL=(.9,.9,.2),eR=(-1.,.3,.1))
CRL=V_(SKC,hip=(0,.02,-.50),hpit=.42,bend=.50,twist=-.10,FL=(.18,-.30,0),FR=(-.18,.52,0),fpL=.0,fpR=.85,HL=(.30,-.37,-.01),HR=(-.32,.06,-.30),kR='fist',fR=(0,-.7,.2),nR=(.9,.2,0),hp=-.40,eR=(-.8,.9,-.1))
PSH=P(hip=(0,-.10,-.10),hyaw=-.10,hpit=.62,bend=.28,twist=-.34,hp=-.62,hy=.20,side=.0,FL=(.15,-.34,.34),FR=(-.13,.62,0),fpL=.25,fpR=1.15,fyL=.05,fyR=-.10,knL=(.25,-1,.3),knR=(-.1,-1,0),HL=(.24,-.26,-.10),HR=(-.18,-.38,-.14),kL='fist',kR='fist',fL=(-.1,-.6,.3),fR=(.05,-.6,.6),nL=(-.9,.2,0),nR=(.9,.2,0),eL=(.9,.7,-.5),eR=(-.8,.6,-.7))
AIW=P(hip=(0,0,0),hyaw=-.42,hpit=.30,bend=.02,twist=-.72,side=.10,hp=-.24,hy=.66,FL=(.14,-.44,.34),FR=(-.13,.34,.24),fpL=.35,fpR=1.15,knL=(.25,-1,.35),knR=(-.15,-1,.1),HL=(.18,-.46,.06),HR=(-.24,.02,.10),kL='fist',kR='fist',fL=(-.1,-.7,.5),fR=(.35,-.3,.9),nL=(-.9,.2,0),nR=(.8,.4,0),eL=(.6,.6,-.8),eR=(-1.,.75,.25))
AIH=P(hip=(0,-.05,0),hyaw=.52,hpit=.22,bend=.30,twist=.86,side=.12,hp=-.20,hy=-.86,FL=(.16,.06,.26),FR=(-.14,-.30,.46),fpL=1.05,fpR=.6,knL=(.2,-1,.1),knR=(-.2,-1,.45),HL=(.28,.06,-.16),HR=(.03,-.20,.05),kL='fist',kR='fist',fL=(-.1,-.7,.4),fR=(.9,-.1,.30),nL=(-.9,.2,0),nR=(.1,.4,-1.),eL=(.8,.9,-.3),eR=(-.42,-1.,.30))
AID=V_(AIH,bend=.46,twist=.96,hyaw=.60,hpit=.26,hip=(0,-.09,-.02))
FAL=P(hip=(0,.05,-.05),hyaw=.12,hpit=.10,bend=.24,twist=.10,hp=-.24,hy=-.20,FL=(.20,-.30,.10),FR=(-.20,.24,.06),fpL=.5,fpR=.7,knL=(.35,-1,.2),knR=(-.4,-1,0),HL=(.24,-.32,-.02),HR=(-.31,-.06,-.14),kL='fist',kR='fist',fL=(-.1,-.6,.6),fR=(.1,-.6,.6),nL=(-.9,.2,0),nR=(.9,.2,0),eL=(.9,.6,-.2),eR=(-.9,.6,-.2))
LDN=V_(LAND,hip=(0,.02,-.40),bend=.50,hp=-.20,hy=.10,HL=(.16,-.38,-.06),HR=(-.24,-.20,-.10),fL=(-.15,-.4,.9),fR=(.1,-.35,.9),nL=(-.95,.25,0),nR=(.95,.25,0),eL=(.75,.4,-.9),eR=(-.75,.5,-.8))
TEL=4.90;THE=.17
_leg=lambda q,o:V_(q,**{k:o[k] for k in('FL','FR','fyL','fyR','fpL','fpR','knL','knR')})
AIW=V_(_leg(mir(AIW),AIW),HL=(.20,-.25,.08),eL=(1.,.30,.10),fL=(-.5,-.5,.7),nL=(-.6,.7,.2),HR=(-.17,-.44,.02),eR=(-.6,.2,-1.),hpit=.62,bend=.10,hp=-.52,FR=(-.13,.52,.34),FL=(.14,-.40,.42))
AIH=V_(mir(AIH),HL=(-.02,-.24,.06),eL=(.55,-1.,.15),hpit=.50,bend=.26,hp=-.46,FR=(-.16,.40,.40),FL=(.14,-.24,.40),HR=(-.17,-.27,-.03),eR=(-.65,.15,-1.),fR=(.15,-.45,.9),nR=(.95,.25,0));AID=V_(mir(AID),hpit=.54,bend=.44,hp=-.44,FR=(-.16,.46,.46),FL=(.14,-.20,.42),HR=(-.17,-.27,-.03),eR=(-.65,.15,-1.),fR=(.15,-.45,.9),nR=(.95,.25,0))
FAL=V_(FAL,HL=(.08,-.30,-.02),eL=(.75,-.45,-.75),fL=(-.2,-.5,.8),nL=(-.95,.25,0),twist=-.48,hyaw=-.30,hy=.36,bend=.34,HR=(-.17,-.27,-.03),eR=(-.65,.15,-1.),fR=(.15,-.45,.9),nR=(.95,.25,0))
LDN=V_(LDN,HL=(.15,-.36,-.03),HR=(-.17,-.28,-.06),eL=(.7,.05,-1.),eR=(-.65,.12,-1.),fL=(-.15,-.45,.9),fR=(.15,-.45,.9),twist=-.22,hyaw=-.20,hy=.28)
E1=A([0.,0,0])
def rollp(t,raw=0):   # 3.84 - 4.36. angle: how far he has gone round. x: friction eats the speed
    a0=ANG0;an=float(glide(t,[(TR,[a0]),(3.70,[a0*.5-pi]),(3.84,[-2*pi+.10]),(3.94,[-2*pi],'o'),(4.4,[-2*pi])])[0])+2*pi
    q=flow0(t,[(TR,TUCK),(3.69,TUCK),(3.83,SKC,'o'),(4.02,V_(SKC,hip=(0,.08,-.54),bend=.66)),(4.28,CRL,'o')]);x=float(glide(t,[(TR,[X0R]),(3.69,[-5.52]),(3.84,[-5.76]),(4.26,[-6.30],'o'),(4.5,[-6.28])])[0])
    k=sm(t,3.78,3.86);R=rot(A([0,1,0]),an)@RZ(BYAW);q=dict(q);q['cen']=0.;p=fig(q,t,(0,0,0),R,(1.6*(1-sm(t,3.9,4.25)),.03,.08));C0=wbG(p)['hip'];p['xf']=(R,A([x,-.08,0])-C0*A([1,1,0]));T=p['xf'][1];dz=-lowz(p) if raw else float(np.mean([rollp(max(TR,t+d),1) for d in(-.036,-.024,-.012,0,.012,.024,.036)]))
    if raw:return dz
    p['xf']=(R,T+A([0,0,dz])*(1. if k<1 else 0.));
    if k>=1:p=feetat('B',p,wb('B',p)['L']['sole']*A([1,1,0]),wb('B',p)['R']['sole']*A([1,1,0]),float(p['fpL']),float(p['fpR']))
    return p
def slerpR(R0,R1,u):M=R0.T@R1;w=math.acos(max(-1,min(1,(np.trace(M)-1)/2)));ax=A([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]]);return R0 if np.linalg.norm(ax)<1e-6 else R0@rot(ax,w*u)
def blendp(p,q,u):   # between two bodies in the world, joint by joint
    if u<=0:return p
    if u>=1:return q
    p,q=an.canon(p,cast.BR),an.canon(q,cast.BR)
    a={k:v for k,v in p.items() if k in q};b={k:q[k] for k in a};o=dict(q)
    for k in a:
        x,y=a[k],b[k]
        if k=='xf':continue
        if isinstance(x,(float,int,np.floating)) and isinstance(y,(float,int,np.floating)):o[k]=x*(1-u)+y*u
        elif isinstance(x,np.ndarray) and isinstance(y,np.ndarray) and x.shape==y.shape:o[k]=x*(1-u)+y*u
        else:o[k]=y if u>.5 else x
    X0=rag.points(wbG(p));X1=rag.points(wbG(q));R=slerpR(p['xf'][0],q['xf'][0],u);o['xf']=(R,A([0,0,0.]));o['wL']=o['wR']=None;o['xf']=(R,X0[0]*(1-u)+X1[0]*u-wbG(o)['hip']);return o
def _start():
    p=ragp(TR);R=p['xf'][0]@RZ(0);X=rag.points(wbG(p));up=nz(X[3]-X[0]);a=math.atan2(up[0],up[2]);a=a if a<0 else a-2*pi;return a,float(X[0][0])
# ---- the elbow: one push from the floor, a real arc, contact at the top of it
def elb(t,GKs):   # GKs: where his shoulder plate is at the hit
    Tp=4.44;hit=TEL
    q=flow0(t,[(4.28,CRL),(4.46,PSH),(4.62,AIW,'o'),(4.70,V_(AIW,twist=.84,hyaw=.48)),(TEL,AIH,'i'),(TEL+THE,AID,'o'),(5.22,FAL),(5.36,V_(LDN,hip=(0,.03,-.07),FL=(.22,-.34,.0),FR=(-.22,.30,.0),fpL=.30,fpR=.55,bend=.56,hp=-.30)),(5.47,V_(LDN,hip=(0,.03,-.07),bend=.38,hp=-.12,twist=.10,hyaw=.02,hy=-.08,HL=(.24,-.28,-.06),HR=(-.16,-.26,.0))),(5.62,V_(LDN,hip=(.0,.0,-.07),bend=.24,hyaw=.40,hp=-.08,hy=-.52,twist=.50,HL=(.38,-.14,-.04),eL=(1.,.55,-.15),HR=(-.14,-.25,.02)))])
    return q
def hipat(p,H):p=dict(p);p['xf']=(p['xf'][0],p['xf'][1]+A(H,float)-wbG(p)['hip']);return p
_E={}
def elbowroot(q,yaw,tgt):   # where his hips are when this elbow touches tgt
    p=fig(q,TEL,(0,0,0),yaw);w=wbG(p);return A(tgt,float)-w['L']['el']+w['hip']
EYAW=RY_-.05
_LF={}
def b_c(t):
    q=elb(t,None);HH=elbowroot(AIH,EYAW,ELT());H0=A([-5.62,-.10,.74]);tk=4.46;D=TEL-tk
    if t<tk:
        c=rollp(min(t,4.28));C0=wbG(c)['hip'];u=cl((t-4.28)/(tk-4.28));H=C0*(1-u**1.6)+H0*u**1.6;p=fig(q,t,(0,0,0),BYAW+(EYAW-BYAW)*u,(-1.6*u,.03,.05));p=hipat(p,H);s=wb('B',c);fr=s['R']['sole']*A([1,1,0]);fl=s['L']['sole']*A([1,1,0]);v=wb('B',p);G1=lp(fl,v['L']['sole'],sm(u,.25,1.));mx=(cast.BR['th']+cast.BR['sh'])*.965
        def near(g,L):a=g+A([0,0,.085]);w_=a-v[L]['hj'];l=np.linalg.norm(w_);return g if l<=mx else v[L]['hj']+w_*(mx/l)-A([0,0,.085])   # the toes leave when the leg is long enough
        return feetat('B',p,near(G1,'L'),near(fr,'R'),float(p['fpL']),.62+.55*u)
    if t<TEL:
        a=t-tk;vz=(HH[2]-H0[2]+4.9*D*D)/D;H=A([H0[0]+(HH[0]-H0[0])*a/D,H0[1]+(HH[1]-H0[1])*a/D,H0[2]+vz*a-4.9*a*a]);w=(-2.2,.05,-.1);r=1-sm(t,tk,tk+.10)
        if r>0:
            p=hipat(fig(q,t,(0,0,0),EYAW,w),H);P9=b_c(tk-1e-4);g=wb('B',P9)['R']['sole'];v=wb('B',p)['R']['sole'];p['FR']=A(p['FR'],float)+p['xf'][0].T@((g+A([0,0,.10*(1-r)])-v)*r);p['fpR']=float(p['fpR'])*(1-r)+float(P9['fpR'])*r;return p
    elif t<TEL+THE:u=(t-TEL)/THE;H=HH+A([.13*(1-(1-u)**2),0,-.10*u*u]);w=(-.5*(1-u),.05,.02)
    else:
        a=t-TEL-THE;H1=HH+A([.13,0,-.10]);H=H1+A([-1.5*min(a,.27)-.10*sm(a,.27,.38)+.12*sm(a,.36,.62),0,0]);z=H1[2]-1.18*a-4.9*a*a;H[2]=z;w=(.7,.03,.5)
        b=H1[2]-.935;al=(-1.18+math.sqrt(1.18**2+19.6*b))/9.8;tl=TEL+THE+al;_LF['tl']=tl   # the moment the soles touch
        if t>=tl:
            u=(t-tl)
            v0=1.18+9.8*al
            H[2]=.935-(.935-.60)*(1-math.exp(-v0*u/.335))+.22*sm(u,.09,.34)
            p=hipat(fig(q,t,(0,0,0),EYAW-.15,(.3,.03,.3*(1-min(1,u*5)))),H)
            if 'f' not in _LF:z=b_c(tl-1e-4);v=wb('B',z);_LF['f']=(v['L']['sole'],v['R']['sole'],float(z['fpL']),float(z['fpR']))
            a_,b_,c_,d_=_LF['f']
            k=sm(u,0,.10)
            k2=A([1,1,1-sm(u,0,.075)]);return feetat('B',p,a_*k2,b_*k2,c_*(1-k),d_*(1-k)+.45*k)
    return hipat(fig(q,t,(0,0,0),EYAW-.15*sm(t,TEL+THE,5.3),w),H)
def brantp(t):
    if t<TH:return b_a(t) if t<2.70 else contactpose(t)
    if t<TR:
        p=ragp(t);u=sm(t,TH,TH+.05);return p if u>=1 else {**blendp(contactpose(TH),p,u),'limp':True}
    if t<4.28:
        p=rollp(t);u=sm(t,TR,TR+.17)
        if u>=1:return p
        g=ragp(TR);g['xf']=(g['xf'][0],g['xf'][1]+A([-2.4,0,-.4])*(t-TR));return blendp(g,p,u)
    return b_c(t)
# ---------------------------------------------------------------- KRAG
KX0=.44
K0=V_(K0,eL=(.75,.55,-.75),eR=(-.75,.55,-.75))
KBR=V_(K0,hp=.10,bend=.24,HR=(-.74,.20,-.50),eR=(-.8,.7,-.5))
KNOD=V_(K0,hp=.36,hy=-.02,bend=.36,twist=.04,HL=(.80,.10,-.58),HR=(-.74,.16,-.52),eR=(-.8,.7,-.5))          # he only looks down. That is all the punch was worth
KS1=V_(K0,bend=.30,twist=.30,hyaw=.14,hy=-.34,hp=.14,hip=(.05,.04,-.20),HL=(.66,.10,-.60),HR=(-.60,-.34,-.40),eL=(.6,1.,-.1),fL=None,nL=(-1.,.1,0))
KS2=V_(K0,bend=.36,twist=.74,hyaw=.34,side=.12,hy=-.98,hp=.02,hip=(.10,.12,-.34),HL=(.86,.40,-.38),HR=(-.78,-.42,-.06),eL=(.45,1.,-.12),fL=None,nL=(-.3,-1.,.1),fR=(-.75,-.55,.35),nR=(.2,-.6,-.8),kR='claw',eR=(-.4,.5,-1.))
KS3=V_(KS2,bend=.44,twist=.90,hyaw=.46,side=.18,hip=(.12,.15,-.42),HL=(.84,.50,-.32),HR=(-.80,-.44,.0))
KMD=V_(K0,bend=.58,twist=.10,hyaw=-.10,side=.30,hy=.20,hp=-.18,hip=(.06,-.04,-.44),HL=(.86,-.04,-.42),eL=(.60,.80,-.95),fL=None,nL=(-1.,.0,.2),HR=(-.56,-.24,-.24),eR=(-.6,.7,-1.),fyL=.0,fpL=.25)   # the fist sweeps wide and low, the elbow stays behind it
KCT=V_(K0,bend=.56,twist=-.50,hyaw=-.46,side=.28,hy=.74,hp=-.24,hip=(.04,-.20,-.42),HL=(.22,-.66,-.22),eL=(.70,.72,-.86),fL=None,nL=(-.6,.4,.7),HR=(-.58,.02,-.32),eR=(-.6,.6,-1.),fyL=-.25,fpL=.45)
KDR=V_(KCT,bend=.26,twist=-.74,hyaw=-.62,side=.10,hy=.92,hp=-.12,hip=(.0,-.26,-.20),HL=(.16,-.68,.04),eL=(.8,.3,-1.),HR=(-.58,.04,-.36),fpL=.70)
KFT=V_(KDR,bend=.08,twist=-.86,hyaw=-.70,side=-.06,hy=1.02,hp=-.06,hip=(-.02,-.24,-.12),HL=(.12,-.56,.42),eL=(.9,.0,-.9),nL=(-.6,.6,.5))
KRV=V_(K0,bend=.28,twist=-.30,hyaw=-.24,hy=.40,hip=(0,-.10,-.20),HL=(.46,-.60,-.10),eL=(.9,.3,-.8),HR=(-.66,.0,-.44),fL=None,nL=(-.9,.3,.2))
KGW=dict(HR=(-.86,.10,-.34),eR=(-.8,.8,-.6),dt=-.30,db=.02,dh=-.10)
KGR=dict(HR=(-.44,-.70,-.10),eR=(-.8,.1,-.9),dt=.46,db=.16,dh=.16)
KST=(.44,.12);KTS=2.10   # he walks into the blow: from here to there, the far foot lands at KTS
KH0=V_(K0,bend=.24,twist=.0,hp=.06,hy=-.05,HL=(.74,-.24,-.40),HR=(-.70,-.24,-.42),kL='claw',kR='claw')
KH1=V_(K0,bend=.18,twist=.92,hyaw=.30,side=-.46,hy=-.18,hr=-.10,hp=-.06,hip=(-.10,.16,-.24),HL=(.78,.22,-.42),HR=(-.50,-.60,-.24),kL='claw',kR='claw',fL=(.2,-.6,-.6),eL=(.7,.8,-.55))
KH2=V_(KH1,twist=1.10,hyaw=.46,side=-.54,hr=-.60,hy=.30,hp=-.34,hip=(-.12,.24,-.30))
KH3=V_(K0,bend=.58,twist=.72,hyaw=.30,side=-.36,hr=-.34,hy=-.05,hp=.10,hip=(-.05,.10,-.30),HL=(.74,.10,-.52),HR=(-.60,-.40,-.44),kL='claw')
KYAW=LY_+.34
def kragp(t):
    if t<3.10:
        q=chain(t,[(-.1,KBR),(TB4,KBR),(1.25,KNOD,'o'),(1.62,KNOD),(1.90,KS1),(2.16,KS2),(2.46,KS3,'o'),(2.545,V_(KS3,twist=.95)),(2.650,KMD),(T0,KCT,'i'),(TS,V_(KCT,twist=-.55)),(TH,KDR),(3.11,KFT,'o'),(3.22,V_(KFT,bend=.12)),(3.62,KRV)],.050,.026)
        q=heave(q,t,1.8*(1-sm(t,1.6,1.9)),3.6);q=dict(q)
        for h,_,_,k in COMBO:   # the shell drinks the blow, he only rocks
            d=t-h
            if 0<=d<.3:q['bend']-=.05*k*math.sin(d*22)*math.exp(-d*14);q['hp']+=.05*k*math.sin(d*22)*math.exp(-d*14)
        s=sm(t,1.74,KTS);x=float(glide(t,[(1.70,[KST[0]]),(KTS+.04,[KST[1]+.10]),(2.50,[KST[1]+.14],'o'),(T0,[KST[1]]),(TH,[KST[1]-.10]),(3.10,[KST[1]-.12],'o')])[0]) if t>1.70 else KST[0]
        st=KTS;q['hip']=A(q['hip'],float)-A([0,0,.09*math.exp(-((t-st-.05)/.06)**2)])   # the whole mass drops on the step
        p=fig(q,t,(x,0,0),KYAW,(0,0,0));p['raw']=1;w0=wb('K',fig(KBR,0.,(KST[0],0,0),KYAW));gl=w0['L']['sole']*A([1,1,0]);gr=w0['R']['sole']*A([1,1,0]);gr1=gr+A([-.62,.02,0]);gl1=gl+A([-.46,0,0])*sm(t,2.58,3.02)
        p=feetat('K',p,gl1,lp(gr,gr1,s)+A([0,0,.20*math.sin(pi*s)**1.3]),float(q['fpL'])*sm(t,2.50,2.66),.30*math.sin(pi*min(1,s*1.05))*(1-s))
        w=(cl((t-2.605)/(T0-2.605))**1.5)*(1-sm(t,TH,TH+.13))
        if w>0:   # the knuckles sit on the crossed forearms and stay there while he drives through
            b=wbG(contactpose(min(max(t,T0),TH)));c=(b['L']['el']+b['R']['el']+b['L']['h']+b['R']['h'])*.25+A([.11,-.05,-.03]);G=wb('K',p);h0=G['L']['h'];f=nz(c-G['L']['el']);h=c-f*.24;reach(p,'L',h0*(1-w)+h*w)
        return p
    ph=float(glide(t,[(3.10,[0.]),(3.35,[.42]),(4.62,[3.05]),(4.86,[3.34],'o'),(5.6,[3.34])])[0])
    if t<TEL:
        p=walk('K',V_(KH0,bend=.26+.02*math.sin(ph*pi*2),hip=(0,0,-.20-.035*abs(math.cos(ph*pi)))),t,ph,.02,0,KYAW,.71,.9,first='R',wd=.40);u=sm(t,3.10,3.34)
        a=sm(t,4.42,4.63)*(1-sm(t,4.63,4.86));b=sm(t,4.63,4.86)   # he grabs for him with the far hand, one beat late
        if a+b>0:
            c=1-a-b;p=dict(p);p['HR']=A(p['HR'],float)*c+A(KGW['HR'])*a+A(KGR['HR'])*b;p['eR']=A(p['eR'],float)*c+A(KGW['eR'])*a+A(KGR['eR'])*b;s0=wb('K',p)
            p['twist']+=KGW['dt']*a+KGR['dt']*b;p['bend']+=KGW['db']*a+KGR['db']*b;p['hyaw']+=KGW['dh']*a+KGR['dh']*b;p['hy']-=(KGW['dt']+KGW['dh'])*a*.8+(KGR['dt']+KGR['dh'])*b*.8;p=feetat('K',p,s0['L']['sole'],s0['R']['sole'],float(p['fpL']),float(p['fpR']))
        if u<1:q0=kragp(3.0999);p={**blendk(q0,p,u)}
        return p
    b=kragp(TEL-.001);KB_={k:(A(b[k],float) if isinstance(b[k],np.ndarray) else b[k]) for k in KH1 if k in b};KB_={**KH1,**KB_};KB_['wL']=KB_['wR']=None
    q=flow0(t,[(4.82,KB_),(TEL,KB_),(TEL+.075,KH1,'i'),(TEL+THE,KH2,'o'),(5.40,KH3,'o'),(5.62,V_(KH3,bend=.20,twist=.10,side=-.04,hr=.0,hp=.0,hy=-.12,HL=(.74,-.10,-.50)))]);x0=b['xf'][1];s=wb('K',b);u=sm(t,TEL+.10,5.34);T=x0+A([.14*sm(t,TEL,TEL+.05)+.62*u+.10*sm(t,5.34,5.7),.04*u,-.06*sm(t,TEL+.02,TEL+.12)*(1-sm(t,5.2,5.5))]);p=fig(q,t,T,KYAW+.10*u,(0,0,0));gl,gr=s['L']['sole']*A([1,1,0]),s['R']['sole']*A([1,1,0]);v=sm(t,TEL+.16,5.32);gr2=gr+A([.92*v,.10*v,.12*math.sin(pi*v)]);sk=A([.34*sm(t,TEL+.02,5.16),0,0]);p=feetat('K',p,gl+sk,gr2+sk*(1-v),0.,.0);return p
def blendk(p,q,u):
    o=mixp({k:v for k,v in p.items() if k in q and k!='xf'},{k:q[k] for k in p if k in q},u);o['xf']=(slerpR(p['xf'][0],q['xf'][0],u),p['xf'][1]*(1-u)+q['xf'][1]*u);s0,s1=wb('K',p),wb('K',q);return feetat('K',o,lp(s0['L']['sole'],s1['L']['sole'],u),lp(s0['R']['sole'],s1['R']['sole'],u),0.,0.)
_elt=[None]
def ELT():
    if _elt[0] is None:p=kragp(TEL-.001);w=wb('K',p);_elt[0]=w['L']['sh']+A([-.15,-.05,.19])
    return _elt[0]
ANG0,X0R=_start()
_p=hipat(fig(LDN,5.36,(0,0,0),EYAW-.15),elbowroot(AIH,EYAW,ELT())+A([-.28,0,0]));_w=wbG(_p);_s=wb('B',_p);LFL,LFR=_s['L']['sole']*A([1,1,0]),_s['R']['sole']*A([1,1,0])
# ---------------------------------------------------------------- faces: one thought at a time
E0=EX['K'];E0['wince']={**E0['strain'],'bl':.72};E0['awe']={**E0['shock'],'iris':E0['shock']['iris']*A([1,1,.82,.82])};E0['awe']['ly']=-.022;E0['doubt']=mixf(E0['focus'],E0['shock'],.45);E0['glare']=mixf(E0['focus'],E0['angry'],.6)
FKB2=[(0,'yell'),(.48,'angry'),(.68,'strain'),(TB4,'yell'),(.92,'strain'),(1.04,'wince'),(1.20,'doubt'),(1.18,'doubt'),(1.46,'awe'),(2.02,'shock'),(2.42,'strain'),(2.70,'wince'),(3.0,'shock'),(3.25,'wince'),(3.75,'strain'),(3.95,'glare'),(4.40,'yell'),(4.86,'yell'),(5.10,'angry'),(5.34,'grin')]
show.FKB[:]=FKB2;show.BLKB[:]=[1.42]
# ---------------------------------------------------------------- cameras: (from, to, mode, camera at the start, camera at the end)
def cams(t):
    hc=lambda q:wbG(brantp(q))['hc']
    if t<1.14:u=sm(t,0,TB4);w=sm(t,.50,.68)*(1-sm(t,.70,TB4));v=sm(t,.92,1.14);return 'set',lp(lp((-.70,-3.25,.62),(-.48,-3.0,.50),u),(-.85,-3.15,.62),v),lp(lp((-.36,0,1.24),(-.34,0,1.28),u),(-.62,0,1.24),v)+A([-.16*w,0,0]),61,-9+5*u-4*v
    if t<1.90:u=sm(t,1.12,1.9);h=hc(1.14)*(1-sm(t,1.14,1.5))+hc(1.75)*sm(t,1.14,1.5);return 'set',h+lp((.92,-.62,.06),(.80,-.56,.04),u),h+A([.02,0,-.05]),33,4-6*u
    if t<T0:u=sm(t,1.9,2.5);v=sm(t,2.50,T0);return 'set',lp(lp((1.55,-3.95,.60),(2.50,-3.70,.46),u),(.95,-3.55,.42),v),lp(lp((-.06,0,1.14),(.20,0,1.10),u),(-.46,0,1.12),v),64,6-12*v
    if t<TS:u=(t-T0)/(TS-T0);return 'speed',A([-1.35+.05*u,-2.95+.06*u,.62]),A([-.86,0,1.22]),58,-11
    if t<4.30:   # the camera starts late and has to run after him
        x=float(glide(t,[(TS,[-1.12]),(TH,[-1.42]),(3.02,[-2.20]),(3.28,[-4.0]),(TB+.06,[-4.95]),(3.90,[-5.75]),(4.28,[-6.10],'o'),(4.4,[-6.10])])[0]);u=sm(t,TH,3.6);v=sm(t,3.86,4.30);return 'set',A([x*.86-.35-.30*v,-4.15+1.1*u+.85*v,.95-.32*sm(t,3.3,3.8)-.18*v]),A([x-.05,0,1.16-.52*sm(t,3.05,3.55)+.12*v]),54,-7+11*u-9*v
    if t<4.59:u=sm(t,4.34,4.62);return 'set',lp((-4.95,-2.05,.26),(-4.75,-2.15,.30),u),lp((-6.05,0,.70),(-4.85,0,1.18),u),62,-10
    u=sm(t,4.59,4.9);v=sm(t,5.05,5.5);return 'set',lp(lp((-3.55,-4.35,.72),(-2.80,-3.75,.72),u),(-2.65,-3.95,.62),v),lp(lp((-3.02,0,1.36),(-2.26,0,1.50),u),(-2.36,0,1.20),v),62,8-3*v
def fx1(t,GB,GK,S):
    for i,(h,L,xz,k) in enumerate(COMBO):
        if h-.001<=t<h+.5:
            c=GK['cp'](*xz,.02);impact1(c,t,h,(-1,-.3,.25),.95+.45*(k>1),3+i)
    if TB4<=t<1.5:puffd((KX0,-.1,0),t,TB4,12,.14,.9,1.2,.25,(0,0,0),4);chunk(SLM0,t-TB4)
    if .98<t<1.14:puffd((GX+.2,-.12,0),t,1.0,7,.07,.5,.6,.1,(-.8,0,0),5)
    if KTS<=t<TS:puffd((KST[1]-.55,.2,0),t,KTS,16,.17,.8,1.7,.35,(-.3,0,0),6);chunk(STP,t-KTS)
    if T0-.001<=t<TS:c=(GB['L']['h']+GB['R']['h'])/2+A([.10,-.06,0]);impact1(c if t<TH else HITC,t,T0,(-1,-.2,.25),1.9,7)
    if TS<=t<3.6:puffd((GX-.1,0,0),t,TS+.02,16,.19,.9,1.8,.35,(-1.6,0,0),7)
    if TH<t<TB:   # air torn open behind him
        w=wbG(brantp(t))['hip'];q=np.random.RandomState(int(t*60)//2);m=9;P_=w+q.normal(0,1.,(m,3))*A([.5,.30,.42])+A([.75,.25,.02]);darts(P_,np.tile(A([1.,0,-.08]),(m,1)),q.uniform(.35,1.1,m)*(1-.4*sm(t,3.2,TB)),np.full(m,.013),np.tile(WH,(m,1)),.85,0,.3)
    if t>=TB-.02:nr=1.4 if t<4.59 else 3.1;chunk(WD,t-TB,nr);chunk(WD2,t-TB,nr);puffd((BX,0,.1),t,TB,14,.20,1.1,1.5,.7,(-.8,0,0),9)
    if TB-.02<=t<TB+.25:impact1(A([BX+.05,-.3,.50]),t,TB,(-1,0,.6),1.0,9)
    if 3.75<t<4.6:
        for i,a in enumerate((3.84,3.91,3.98,4.05)):puffd((-5.72-.17*i,-.1,0),t,a,7,.10,.6,.9,.2,(-1.2,0,0),20+i)
    if t>=4.40:puffd((-6.25,-.1,0),t,4.42,16,.16,.9,1.6,.5,(-1.8,0,0),11);chunk(LND2,t-4.42,1.4 if t<4.59 else 3.1)
    if t>=TEL-.001:impact1(ELT()+A([.10,-.12,-.02]),t,TEL,(1,-.2,.25),1.15,13)
    if t>5.0:puffd(LFL+A([0,0,0]),t,5.32,9,.09,.6,.9,.2,(0,0,0),15);puffd((-1.6,.1,0),t,5.32,9,.12,.7,.9,.2,(.4,0,0),16)
STP=Chunks(34,66,lambda q,n:A([KST[1]-.55,.15,.04])+q.normal(0,1,(n,3))*A([.30,.30,.01]),lambda q,n,p:nz((p-A([KST[1]-.55,.15,0]))*A([1,1,0]))*q.uniform(.4,1.6,(n,1))+A([0,0,2.3])*q.uniform(.5,1.2,(n,1)),(.02,.12),'wood1',9.8,0.,.6,(.5,1.4,.25))
LND2=Chunks(34,64,lambda q,n:A([-6.25,-.10,.06])+q.normal(0,.20,(n,3)),lambda q,n,p:q.normal(0,1.0,(n,3))+A([-2.4,0,2.4]),(.03,.16),'wood2',9.8,0.,.7,(.35,1.6,.25))
def impact1(c,t,h,d,s,seed):   # one bite: torn star for three frames, slivers that fly the way the force goes, sparks that fall
    a=t-h
    if a<-1e-6 or a>.6:return
    d=nz(d);n=nz(C.cam['pos']-c)
    if a<.085:flash(c+n*.12,.24*s,1-a/.13,(WH,GO,INKC),seed+int(a*60),seed*.7)
    ring(c,t,h,.62*s,d,.20,.030)
    if a<.24:
        q=np.random.RandomState(seed+3);m=18;X=nz(np.cross(d,A([.1,.2,1.])));Y=np.cross(d,X);b=q.uniform(0,2*pi,m);r=q.uniform(.1,.55,m);D=d+(X*np.cos(b)[:,None]+Y*np.sin(b)[:,None])*r[:,None];D/=np.linalg.norm(D,axis=1)[:,None];e=1-(1-a/.24)**2.4;P_=c+D*(.18+1.1*e*q.uniform(.5,1.,m))[:,None]*s;l=.42*s*(1-a/.24)*q.uniform(.5,1.2,m);ok=clear_(P_,.2);darts(P_[ok],D[ok],l[ok],.016*s,np.where((np.arange(m)%3==0)[:,None],INKC,WH)[ok],1.,0,.3)
    sparks(c,t,h,int(16*s),d*.5+A([0,0,.6]),.7,(1.5,5.),.40,seed+5,9.,.008,(WH,GO,WH))
HITC=(lambda w:(w['L']['h']+w['R']['h'])/2+A([.10,-.06,0]))(wbG(contactpose(2.90)))
show.permanent=lambda t:cracks((KX1,.0),1.0,1.,11,4,.026,z=.012);show.trails=lambda t:None
KEEP['permanent']=show.permanent;KEEP['trails']=show.trails
NOH=('setf',)
def shot1(t,bare):
    m,pos,look,fov,ro=cams(t);S=dict(B=None,K=None,cam=(pos,look,fov),post=None,roll=ro,light=dict(sh=3.6),side=-1,shk=0.,amb=1.,ground=0,kair=1,beams=1.)
    S['K']=body_('K',t);S['B']=body_('B',t);S['fx']=lambda GB,GK,S:fx1(t,GB,GK,S);sh=shake1(t);S['cam']=(A(pos)+sh,A(look)+sh*.8,fov);return S
import anatomy as an
CUT1=(1.14,1.9,T0,TS,4.30,4.59);HIT1=tuple(h for h,_,_,_ in COMBO)+(T0,TEL);SEC=5.6
def _withfist(t):
    p=dict(brantp(t))
    for h,L,xz,_ in COMBO:
        big=h==TB4;w=sm(t,h-(.06 if big else .085),h)*(1-sm(t,h+(.10 if big else .03),h+(.26 if big else .17)))
        if w>0:
            GK=_kchest(t);z=dict(p);hitB(z,GK,L,xz,1.,.0);g=rig.body(cast.BR,dict(p))[L];hitB(p,GK,L,xz,w,.0);p['f'+L]=nz(nz(g['f'])*(1-w)+z['f'+L]*w);p['n'+L]=nz(nz(g['n'])*(1-w)+z['n'+L]*w)
    return p
def _bk():
    src=''.join(open(f).read() for f in('open1_cast.py','anatomy.py','human.py','rag.py','poses.py'));f='body_'+hashlib.md5(src.encode()).hexdigest()[:12]+'.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    o=dict(B=an.bake(_withfist,'B',cast.BR,SEC,(),HIT1),K=an.bake(kragp,'K',cast.KG,SEC,(),HIT1,spine=True));pickle.dump(o,open(f,'wb'));return o
_BK=[None]
def body_(w,t):
    if _BK[0] is None:_BK[0]=_bk()
    P=_BK[0][w];return dict(P[max(0,min(len(P)-1,int(round(t*60))))])
def shake1(t):
    o=A([0.,0,0])
    for h,k in((0.,.03),(14/60,.03),(29/60,.035),(TB4,.07),(KTS,.06),(T0,.10),(TH,.08),(TB,.09),(4.44,.03),(TEL,.11),(5.32,.05)):
        d=t-h
        if -1e-6<=d<.4:o=o+A([.5,.1,-.8])*k*math.exp(-d*10)*math.cos(d*44)
    return o+A([math.sin(t*2.1),0,math.sin(t*1.7+1)])*.006
def shoot1(t,W,H,ss=2):
    style.W0,style.H0=W,H;m=cams(t)[0];fn=lambda _:shot1(t,0);show.hold=lambda t:t
    if os.environ.get('BAREST'):m='set'
    k=min([99]+[int(round((t-h)*60)) for h,_ in INKH if t>h-.004])
    if k<(6 if abs(t-T0)<.2 else 5) and m!='bare':   # one ink drawing, held for five frames. Never black and white in turns: that only flickers
        ac=dict(INKH)[[h for h,_ in INKH if t>h-.004][-1]];f,a=cut(fn,t=t,ss=ss,**INK);L=(f@A([.299,.587,.114]))[...,None];sat=(f.max(2)-f.min(2))[...,None];hot=((f[...,0]>190)&(f[...,2]<90))[...,None];ngt=abs(t-T0)<.2
        P_,I_=hx('#F6F2E8')if 0 else (246.,242.,232.),(13.,13.,18.);pap,ink=(A(I_),A(P_)) if ngt else (A(P_),A(I_))
        fig_=np.where(L>104,pap,ink);fig_=np.where(hot,A([220.,38.,38.]),fig_);bg=rays2(ac,('#0D0D12',('#F6F2E8','#0D0D12')) if ngt else ('#F6F2E8',('#0D0D12','#F6F2E8')),int(1000*[h for h,_ in INKH if t>h-.004][-1]),W,H,70);return bg*(1-a)+fig_*a
    if m=='speed':
        f,a=cut(fn,t=t,ss=ss,**INK);bg=rays2((.30,.50),VIO,int(t*12),W,H);return bg*(1-a)+f*a
    return render(fn,t,ss=ss,**INK)
R_='#DC2626';NV='#1f1a30';LV='#D8C7FF';W_='#ffffff';IN='#0D0D12';VIO=(NV,(LV,'#4b3f69',W_,LV,IN))
def rays2(ctr,pal,seed,W,H,n=140):
    s=W/1080;su=CA.ImageSurface(CA.FORMAT_ARGB32,W,H);g=CA.Context(su);g.set_source_rgb(*hx(pal[0]));g.paint();q=random.Random(seed);cx,cy=ctr[0]*W,ctr[1]*H
    for i in range(n):
        an=2*math.pi*(i+q.random())/n;r=q.uniform(260,640)*s;w=q.uniform(.004,.022);P=lambda R,a:(cx+math.cos(a)*R,cy+math.sin(a)*R*1.15);g.move_to(*P(r,an));g.line_to(*P(2700*s,an-w));g.line_to(*P(2700*s,an+w));g.close_path();g.set_source_rgb(*hx(pal[1][i%len(pal[1])]));g.fill()
    return np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].astype(np.float32)
ALLOW=[]
def faults1(o):   # no cuts here on purpose: a limb that jumps on a cut still jumps
    SK=((TB,4.30),(.90,1.35));AIR=((TS,3.86),(4.36,5.36))
    return an.check(o['B'],'B',cast.BR,cuts=(),hits=HIT1+(TB,),skid=SK,air=AIR,limp=((TS,3.86),),contacts=((TEL,'Lel',ELT()),),strikes=tuple((h,L) for h,L,_,_ in COMBO))+an.check(o['K'],'K',cast.KG,cuts=(),hits=HIT1+(TH,),skid=((2.55,3.4),(4.9,5.4)),strikes=((T0,'L'),))
show.BREAK=TB
INKH=((TB4,(.62,.42)),(T0,(.30,.50)),(TEL,(.62,.34)))
