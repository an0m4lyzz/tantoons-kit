LOW=('hip','hyaw','hpit','hroll','FL','FR','fpL','fpR','fyL','fyR');MID=('twist','bend','side')
def chain(t,K,a=.035,b=.018):   # power runs up the body: hips, chest, arm. Every blow in this film goes through here
    q=flow0(t,K);l=flow0(t+a,K);m=flow0(t+b,K)
    for k in LOW:q[k]=l[k]
    for k in MID:q[k]=m[k]
    return q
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
