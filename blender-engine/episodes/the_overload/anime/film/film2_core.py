# The rest of the film, 5.6 - 40 s. Same rules as the opening: power runs hips, chest, arm. Feet are planted by a planner. Nothing is drawn that has not been through anatomy.bake
import types
F_=lambda f:f/60.
def track(K):   # one smooth number (or vector) over time. 'o' rests, 'i' arrives hard
    K=[(a,np.atleast_1d(A(b,float)),*r) for a,b,*r in K];return lambda t:(lambda v:float(v[0]) if len(v)==1 else v)(glide(t,K))
class Feet:   # both soles on the boards. A foot moves only when the body has gone on without it, and never both at once
    def __init__(s,root,off,t0,t1,start,thr=.15,dur=.16,lift=.07,air=(),skid=(),fast=()):
        n=int(round((t1-t0)*60))+2;s.t0=t0;s.o=[];F={L:A(start[L]) for L in'LR'};S_={L:None for L in'LR'};last='R'
        for i in range(n):
            t=t0+i/60;D=lambda q:dict(zip('LR',[A([*(A(root(q)[:2])+A(v)[:2]),0.]) for v in off(q)]));fl=any(a<=t<b for a,b in air)
            if fl:s.o.append(None);S_={L:None for L in'LR'};F=D(t+1/60);continue
            sk=[k for a,b,k in skid if a<=t<b]
            if sk and i:
                d=A([*(A(root(t)[:2])-A(root(t-1/60)[:2])),0.])*sk[0]
                for L in'LR':
                    if S_[L] is None:F[L]=F[L]+d
            hot=[k for a,b,k in fast if a<=t<b];du=dur*(hot[0] if hot else 1.);want=D(t+du*.9)
            for L in'LR':
                if S_[L] and t>=S_[L][0]+S_[L][3]-1e-6:F[L]=S_[L][2];S_[L]=None;last=L
            if not any(S_.values()) and not sk:
                e={L:np.linalg.norm((want[L]-F[L])*A([1,1.2,1])) for L in'LR'};L=max('LR',key=lambda L:e[L]-(.05 if L==last else 0.))
                if e[L]>thr:S_[L]=(t,F[L].copy(),want[L].copy(),du)
            P_={};W={}
            for L in'LR':
                if S_[L]:u=cl((t-S_[L][0])/S_[L][3]);q=u*u*(3-2*u);l=np.linalg.norm(S_[L][2]-S_[L][1]);P_[L]=lp(S_[L][1],S_[L][2],q)+A([0,0,(lift*.5+lift*min(1.6,l/.4))*math.sin(pi*u)]);W[L]=math.sin(pi*u)
                else:P_[L]=F[L].copy();W[L]=0.
            s.o.append((P_['L'],P_['R'],W['L'],W['R']))
    def __call__(s,t):
        x=max(0.,min(len(s.o)-1.001,(t-s.t0)*60));i=int(x);u=x-i;a,b=s.o[i],s.o[i+1]
        if a is None or b is None:return a if b is None else b
        return tuple(p*(1-u)+q*u for p,q in zip(a,b))
def imp(s,r=.018,d=.13):return (1-math.exp(-s/r))*math.exp(-s/d) if s>0 else 0.
def react(q,t,H,w=1.):   # what a blow does to a body: the spot first, then hips and chest, the head after them, hands last
    q=dict(q)
    for h,(x,z),k,up in H:
        a=t-h
        if not 0<=a<.8:continue
        k=k*w;s_=1. if x>.02 else -1. if x<-.02 else 0.;x_=min(1.,abs(x)*5);e0,e1,e2=imp(a),imp(a-.03),imp(a-.055)
        if up:q['bend']-=.26*k*e0;q['hip']=A(q['hip'],float)+A([0,.05,.10])*k*e0;q['hp']-=.42*k*e1
        elif z<-.17:q['bend']+=.22*k*e0;q['hip']=A(q['hip'],float)+A([0,.11,-.03])*k*e0;q['hp']+=.20*k*e1
        else:q['bend']-=.22*k*e0;q['hip']=A(q['hip'],float)+A([0,.08,-.04])*k*e0;q['hp']-=.30*k*e1
        q['twist']+=.34*k*s_*x_*e0;q['hyaw']+=.14*k*s_*x_*e0;q['side']-=.14*k*s_*x_*e0;q['hy']-=.30*k*s_*x_*imp(a-.02,.03,.10);q['hr']-=.16*k*s_*x_*e1
        q['HL']=A(q['HL'],float)+A([.05,-.06,.13])*min(k,1.8)*e2;q['HR']=A(q['HR'],float)+A([-.05,-.08,.15])*min(k,1.8)*e2
    return q
# ---------------------------------------------------------------- Brant's blows: (wound, landed)
_r=lambda q:V_(q,**{k:RC[k] for k in('fyL','fyR','fpL','knL','knR')})
QCW=V_(C4W,hip=(-.03,.10,-.27),hyaw=-.44,twist=-.70,bend=.22,hy=.80,HR=(-.26,-.17,-.02),HL=(.30,-.30,.0))   # quick cross, loaded
LCH=_r(V_(mir(C2H),hip=(-.02,-.18,-.24),hyaw=-.50,twist=-.60,HR=(-.15,-.24,.02),fR=(.1,-.3,.95),nR=(.95,.25,-.05),eR=(-.6,.3,-1.)));LCW=_r(V_(mir(QCW),hyaw=.46,twist=.60,HR=(-.17,-.28,.0),fR=(.1,-.3,.95),nR=(.95,.25,-.05),eR=(-.6,.3,-1.)))
RHW1,RHH1=_r(mir(C1W)),_r(mir(C1H));RBW,RBH=_r(mir(C3W)),_r(mir(C3H));RBW=V_(RBW,HR=(-.27,-.24,-.18))
UPW=V_(RC,hip=(-.05,.08,-.50),hyaw=-.40,twist=-.58,bend=.56,side=-.16,hy=.66,hp=-.40,HR=(-.24,-.25,-.36),eR=(-.6,.7,-.8),fR=None,nR=(.3,-.4,.9),HL=(.16,-.34,.02),fL=(-.1,-.3,.95),nL=(-.95,.25,-.05),eL=(.6,.3,-1.))
UPH=V_(RC,hip=(.02,-.14,-.47),hyaw=.42,twist=.36,bend=.20,side=.08,hy=-.84,hp=-.26,HR=(-.10,-.46,.06),eR=(-.55,.45,-1.),fR=None,nR=(.1,.9,.4),HL=(.18,-.20,-.04),fL=(-.1,-.3,.95),nL=(-.95,.25,-.05),eL=(.6,.4,-1.))
UPW1,UPH1=_r(mir(UPW)),V_(_r(mir(UPH)),hyaw=-.16,twist=-.14,hy=.26,eL=(.7,.2,-1.))   # he already stands with the left shoulder forward: less turn, or the fist ends up behind his own chest
BLOW=dict(Lh=(C1W,C1H,'L',.15),Rh=(RHW1,RHH1,'R',.15),Rc=(QCW,C2H,'R',.19),Lc=(LCW,LCH,'L',.15),Lb=(C3W,C3H,'L',.15),Rb=(RBW,RBH,'R',.18),RC=(C4W,RC,'R',.17),Ru=(UPW,UPH,'R',.20),Lu=(UPW1,UPH1,'L',.20))
GDN=V_(GD,hip=(0,-.02,-.20),bend=.24,twist=-.24,hyaw=-.12,HL=(.13,-.38,-.02),HR=(-.16,-.26,-.03),eR=(-.65,.2,-1.),eL=(.7,.25,-1.))
RISEN={'Ru':dict(hip=(.02,-.14,-.13),bend=.02,hp=-.34),'Lu':dict(hip=(-.02,-.14,-.13),bend=.02,hp=-.34)}   # after a body uppercut the legs go on pushing
class Blow:
    def __init__(s,t,kind,xz,k=1.,hold=.04,big=0,up=0,lead=None,reach_=None,push=0.,low=0.):
        s.t,s.kind,s.xz,s.k,s.hold,s.big,s.up,s.push=round(t*60)/60,kind,xz,k,hold,big,up,push;s.W,s.H,s.L,l=BLOW[kind];s.lead=lead or l;s.r=reach_ or ((.50 if kind[1] in'hbu' else .545))
        if low:f=lambda q:V_(q,hip=A(q['hip'],float)-A([0,0,low]),bend=q['bend']+low*.8,hp=q['hp']-low*.9,HL=A(q['HL'],float)+A([0,-.03,low*.6]));s.W,s.H=f(s.W),f(s.H)
def keys(blows,extra,t0,t1):   # winds and lands every blow, free poses in between
    K=[];prev=-9.;pb=None
    for b in blows:
        w=max(prev+.07,b.t-b.lead);W_=b.W
        if pb and pb.L!=b.L and b.t-pb.t<.62:n_='n'+pb.L;W_=V_(b.W,**{n_:nz(A(b.W[n_],float)+A(pb.H[n_],float)*1.1)})   # the hand that has just landed turns home slowly
        pb=b;K+=[(w,W_)+(('o',) if b.big else ()),(b.t,b.H,'i'),(b.t+b.hold,b.H if b.kind not in RISEN else V_(b.H,hip=lp(b.H['hip'],RISEN[b.kind]['hip'],.4)))]+([] if b.kind not in RISEN else [(b.t+b.hold+.08,V_(b.H,**RISEN[b.kind]))]);prev=b.t+b.hold+(.08 if b.kind in RISEN else 0)
    K+=list(extra);K.sort(key=lambda k:k[0]);o=[]
    for k in K:
        if o and k[0]-o[-1][0]<.012:o[-1]=k
        else:o.append(k)
    return o
