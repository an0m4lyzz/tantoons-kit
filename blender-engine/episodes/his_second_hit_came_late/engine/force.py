# force.py: what makes a blow solid. Brace, relax while the arm speeds up, lock everything at contact, push on as one piece, come home on the same line.
FTE=lambda t0:t0+(getattr(C,'film',film(t0))-film(t0))   # effects live on screen time: they burst while the bodies are held
_ld={}
def loaded(tag,t0,nm,L):   # how the loaded pose holds this fist against his own chest
    if tag not in _ld:_ld[tag]=None;S2=newS(max(0.,t0));([f for a,f in SHOTS if t0>=a-1e-7] or [SHOTS[0][1]])[-1](t0,S2);_ld[tag]=(A(S2[nm]['H'+L],float),A(S2[nm]['e'+L],float))
    return _ld[tag]
def fist(S,nm,L,t,Tg,Tc,tgt,D=.09,Tr=.26,arc=(0,0,0),pw=3.,palm=(0,0,-1.),Td=.07,key=None,dv=None):
    # Tg: the fist leaves, Tc: contact, tgt: where the wrist is at contact (world). Slow at first, fastest at the end (s = u^pw), then D further with the whole body behind it, then home
    if S[nm] is None or not Tg<t<Tc+Td+Tr:return
    ld=loaded(key or f'fist{nm}{Tc}',Tg,nm,L)
    if ld is None:return   # somebody asks for this pose while it is still being looked up
    p=S[nm];H0,e0=ld;q=dict(p);q['H'+L]=H0;q['w'+L]=None;P0=wb(nm,q)[L]['h'];tgt=A(tgt,float);d=nz(tgt-P0-A(arc,float)*2.2) if dv is None else nz(dv);nat=wb(nm,p)[L]['h']
    if t<Tc:u=(t-Tg)/(Tc-Tg);s=u**pw;s=.10*sm(u,0,.6)+.90*s;w=sm(u,0,.45);P=P0+(tgt-P0)*s+A(arc,float)*4*s*(1-s)
    elif t<Tc+Td:v=(t-Tc)/Td;P=tgt+d*D*(1-(1-v)**2);w=1.
    else:v=(t-Tc-Td)/Tr;e=v*v*(3-2*v);P=lp(tgt+d*D,nat,e);w=1-e
    reach(p,L,P)
    if t<Tc:k=1-sm(t,Tg+(Tc-Tg)*.45,Tc);p['e'+L]=A(p['e'+L],float)*(1-k)+A(e0,float)*k
    G=rig.body(CFG[nm],dict(p));fa=nz(G[L]['h']-G[L]['el']);old=p.get('f'+L);old=fa if old is None else nz(A(old,float));p['f'+L]=nz(old*(1-w)+fa*w)   # wrist and forearm are one line
    n1=p['xf'][0].T@A(palm,float);n1=nz(n1-fa*(n1@fa));n0=p.get('n'+L);n0=G[L]['n'] if n0 is None else A(n0,float);k=w*(sm(t,Tg+(Tc-Tg)*.4,Tc) if t<Tc else 1.);p['n'+L]=nz(nz(n0)*(1-k)+n1*k)
def stand(nm,p,R,L,tgt,k=.955,y=0.,ax=0):   # where he has to stand so that this pose reaches tgt with an almost straight arm
    c=CFG[nm];l=(c['ua']+c['fa'])*k;q=put(p,0.,0.,y,0.,R=R);sh=wb(nm,q)[L]['sh'];tgt=A(tgt,float);v=tgt-sh;o=1-ax;r=l*l-v[o]**2-v[2]**2;s=math.sqrt(max(.0,r));f=math.sin(R) if ax==0 else -math.cos(R);return float(v[ax]-(1 if f>0 else -1)*s)
def dent(S,nm,P,d,k,r=.16):S.setdefault('dent',{}).setdefault(nm,[]).append((A(P,float),nz(d),k,r))   # cloth, ribs and cheek give way under the knuckles
def dented(M,Q):
    for i,m in enumerate(M):
        X=np.asarray(m.P,float);ch=False
        for P,d,k,r in Q:
            v=X-P;ax=v@d;q=np.sqrt(((v-ax[:,None]*d)**2).sum(1));g=np.exp(-(q/r)**2*2.2)*np.clip(1-ax/(r*2.6),0,1)*(ax>-r*1.6)
            if g.max(initial=0)>.02:X=X+d*(g*k)[:,None];ch=True
        if ch:M[i]=Mesh.remake(m,X.astype(np.float32))
    return M
def heavy(t,t0,P,d,lv,seed=0,col=SLA,floor=None,feet=()):   # 1 a touch, 2 a real punch, 3 one that breaks something. The force goes in at P and comes out behind him along d
    te=FTE(t0);a=te-t0
    if t<t0-1e-6 or a>.7:return
    P=A(P,float);d=nz(d);R=C.cam['R'];n=nz(C.cam['pos']-P);impact(P,te,t0,(.14,.27,.42)[lv-1],d,seed,col);spk(P,te,t0,(6,20,38)[lv-1],-d*.4+A([0,0,.5]),.9,(1.5,(4,6,9)[lv-1]),(.22,.34,.45)[lv-1],seed+1,(.007,.009,.011)[lv-1])
    if lv>1:
        q=np.random.RandomState(seed+5);m=(0,11,20)[lv-1];u=a/(.0,.20,.30)[lv-1]
        if u<1:   # the exit: hard strokes out of his back
            X=nz(np.cross(d,A([.13,.07,1.])));Y=np.cross(d,X);b=q.uniform(0,2*pi,m);rr=q.uniform(.03,.26,m);D=d+(X*np.cos(b)[:,None]+Y*np.sin(b)[:,None])*rr[:,None]*1.7;D/=np.linalg.norm(D,axis=1)[:,None];st_=P+d*.24+(X*np.cos(b)[:,None]+Y*np.sin(b)[:,None])*rr[:,None];e=1-(1-u)**2.5;L_=q.uniform(.25,.75,m)*(1,1,1.7)[lv-1]*(1-u)**.6
            Q=st_+D*(e*q.uniform(.3,.8,m)*(1,1,1.5)[lv-1])[:,None];ok=clear_(Q,.2);darts(Q[ok],D[ok],L_[ok],(.010,.012,.018)[lv-1],np.where((np.arange(m)%3==0)[:,None],INKC,WH)[ok],1.,0,.25)
        ring(P-d*.02,te,t0+.012,(0,.42,.62)[lv-1],d,(0,.17,.22)[lv-1],.026)
        for i,f in enumerate(feet):puffd((f[0],f[1],.03 if floor is None else floor+.03),te,t0-.02,(0,7,12)[lv-1],.10,.6,(0,.9,1.5)[lv-1],.18,tuple(d*A([1,1,0])*.4),seed+9+i,DM[C.S['zone']],floor or 0.)
        m=(0,8,16)[lv-1];q=np.random.RandomState(seed+6);V=(-d*.2+q.normal(0,.5,(m,3))+A([0,0,.8]))*q.uniform(1.,3.,m)[:,None];X_=P+V*a+A([0,0,-4.9*a*a]);l=np.clip(1-a/.42,0,1)
        if l>0:darts(X_,V/np.linalg.norm(V,axis=1)[:,None],.035*l,.007,WH,.95,0,.6)   # sweat
    if lv>2:
        ring(P-d*.02,te,t0+.05,.95,d,.26,.020,VIL if col is VIL else WH)
        if floor is not None:shockwave((P[0],P[1],floor+.03),te,t0+.02,1.3,.36,.12,WH,1.,28,seed+2)
        if a<.28:lines(t,d,P,46,a=.9*(1-a/.28),seed=seed+3,deep=.35)
# ---------------------------------------------------------------- a trained man's straight right. Left foot in front, right heel turns, hips, ribs, shoulder, arm. The left hand never leaves the cheek
VGU=V_(VST,hip=(.02,.04,-.15),hyaw=-.28,twist=-.12,bend=.13,side=.0,hy=.38,hp=-.08,hr=0.,HL=(.10,-.37,.02),HR=(-.13,-.21,.03),FL=(.16,-.34,0),FR=(-.20,.30,0),fyL=.05,fyR=-.75,fpL=0.,fpR=.12,knL=(.2,-1,0),knR=(-.6,-.9,0),kL='fist',kR='fist',fL=(-.15,-.35,.95),fR=(.10,-.30,.95),nL=(-.95,.25,-.05),nR=(.95,.25,-.05),eL=(.6,.35,-.95),eR=(-.6,.35,-.95))
VCL=V_(VGU,hip=(-.03,.12,-.21),hyaw=-.44,twist=-.36,bend=.17,side=-.06,hy=.74,hp=-.12,HL=(.09,-.43,.04),HR=(-.18,-.13,.0),eR=(-.7,.75,-.55),fpR=.0)
VCC=V_(VGU,hip=(.03,-.17,-.23),hyaw=.50,twist=.46,bend=.25,side=.06,hy=-.80,hp=-.14,HL=(.15,-.21,.05),HR=(-.10,-.56,.06),fR=None,nR=None,eR=(-1.,.2,-.35),fpR=.92,fyR=-.10,knR=(-.1,-1.,0))
VCD=V_(VCC,hip=(.03,-.23,-.24),hyaw=.58,twist=.54,bend=.28)
VCB=V_(VGU,hip=(.02,-.04,-.18),hyaw=.02,twist=.06,hy=.0,HR=(-.14,-.26,.02),fpR=.45)   # on the way home
# the same man, overhand: the fist goes up behind the ear and comes down over the guard
VOL=V_(VCL,hip=(-.03,.14,-.10),hyaw=-.50,twist=-.44,bend=-.06,side=.10,HR=(-.24,.10,.24),fR=(.1,-.25,1.),nR=(.8,.3,0),eR=(-1.,.4,.25),HL=(.08,-.46,-.02),fpL=-.12,FL=(.16,-.40,.05))
VOC=V_(VCC,hip=(.03,-.22,-.30),bend=.44,side=.14,twist=.54,hyaw=.52,hp=-.22,HR=(-.08,-.55,.0))
VOD=V_(VOC,hip=(.03,-.28,-.36),bend=.58,twist=.62)
