# human.py: the last step before a pose is drawn. It keeps every joint inside what a real body can do.
#   elbow    swivels round the line shoulder-hand to where the forearm and the shoulder are comfortable
#   forearm  rolls about 90 degrees each way, no further     wrist   bends about 65 degrees, sideways about 30
#   knee     looks where the toes look                       ankle   a planted heel lifts when the shin leans too far forward; a free foot hangs
#   neck     nod, turn and tilt stop before the bone does
# All limits are soft: a pose inside the comfortable range is not touched, a pose outside glides to the limit.
import math,numpy as np,rig
from rig import nz,RX,RY,RZ,A
D=math.pi/180
import os
_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'joints.npz')
TAB=dict(np.load(_f)) if os.path.exists(_f) and not os.environ.get('BAKE') else {}   # smoothed elbow and knee directions, one row per frame. Made by: python3 human.py
import json
CUTF=[c*60 for c in json.load(open(os.path.join(os.path.dirname(_f),'episode.json'),encoding='utf-8')).get('story_cuts',[])]
def row(f):   # which rows to blend. Never across a cut: the first picture of a shot must not borrow an arm from the shot before
    i=int(f);u=f-i
    for c in CUTF:
        if i<c-1e-3<i+1:return (i+1,0.) if f>=c-1e-3 else (i,0.)
    return i,u
def tab(k,f):   # one row per story frame, blended in between
    T=TAB[k];i,u=row(f);i=min(i,len(T)-1);q=T[i]
    if u>1e-3 and i+1<len(T):
        z=T[i+1];q=q*(1-u)+z*u if q@q>1e-9 and z@z>1e-9 and q@z>0 else (z if u>.5 else q);n=math.sqrt(q@q);q=q/n if n>1e-9 else q
    return q
if os.environ.get('NOHAND'):TAB={k:v for k,v in TAB.items() if 'hd' not in k and ('hp' not in k or os.environ['NOHAND']=='2')}
REC=None   # hands.py listens here
def handtab(k,f):   # forearm, finger direction, palm, all seen from the chest, plus the four finger curls
    T=TAB[k];i,u=row(f);i=min(i,len(T)-1);q=T[i]
    if u>1e-3 and i+1<len(T) and abs(q).sum()>0 and abs(T[i+1]).sum()>0 and (q[3:6]@T[i+1][3:6]>.2 and q[6:9]@T[i+1][6:9]>.2):q=q*(1-u)+T[i+1]*u
    elif u>.5 and i+1<len(T):q=T[i+1]
    return q
def soft(a,s,h):   # a up to s stays, then it eases towards h
    if a<0:return -soft(-a,s,h)
    return a if a<=s else s+(h-s)*math.tanh((a-s)/(h-s))
def rot(k,t):K=A([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def swing(a,b):
    k=np.cross(a,b);s=np.linalg.norm(k)
    return np.eye(3) if s<1e-7 else rot(k/s,math.atan2(s,float(a@b)))
def sgn(a,b,ax):return math.atan2(float(np.cross(a,b)@ax),float(a@b))   # signed angle from a to b round ax
def hinge(CM,u,v,s):   # the way the palm faces when the forearm is neutral (thumb up). From the elbow if it is bent, from the shoulder if the arm is straight
    ul=CM.T@u;f0=CM@(swing(A([0,0,-1.]),ul)@A([0,-1.,0]));m0=s*np.cross(u,f0);w=v-u*(u@v);q=np.linalg.norm(w);m=s*np.cross(u,w/(q+1e-9)) if q>1e-6 else m0;k=min(1.,max(0.,(q-.15)/.35));m=m*k+m0*(1-k);m=m-v*(m@v);return nz(m),f0,q
def wristparts(v,f,n,m):   # roll, flexion, side bend (radians)
    f=nz(f);n=nz(n-f*(n@f));n1=swing(f,v)@n;ro=sgn(m,n1,v);x=np.cross(v,n1);th=math.acos(max(-1,min(1,float(v@f))));e=f-v*(f@v);e=nz(e);return ro,th*float(e@n1),th*float(e@x)
def arm(p,c,L,key=None):
    s=1 if L=='L' else -1
    if key and key[0]+'hp'+L in TAB:   # the hand travels on one curve with the chest instead of from pose to pose (hands.py)
        T=TAB[key[0]+'hp'+L];i,u=row(key[1]);i=min(i,len(T)-1);d=T[i];d=d*(1-u)+T[i+1]*u if i+1<len(T) else d
        if abs(d).sum()>1e-6:
            if p.get('w'+L) is None:p['H'+L]=A(p['H'+L],float)+d
            else:p['w'+L]=A(p['w'+L],float)+rig.body(c,dict(p))['CM']@d
    for _ in range(3):   # the upper arm does not go back behind the body further than a shoulder allows
        G=rig.body(c,dict(p));g=G[L];ul=G['CM'].T@nz(g['el']-g['sh']);b=math.asin(max(-1,min(1,ul[1])))/D
        if ul[2]>.5 or b<50:break
        w=G['CM']@A([0,-(b-soft(b,50,62))*D*c['ua']*1.5,0])
        if p.get('w'+L) is None:p['H'+L]=A(p['H'+L],float)+G['CM'].T@w
        else:p['w'+L]=p['w'+L]+w
    G=rig.body(c,dict(p));g=G[L];CM=G['CM'];sh,el,h=g['sh'],g['el'],g['h'];ax=nz(h-sh);d0=np.linalg.norm(h-sh);mn=math.sqrt(c['ua']**2+c['fa']**2-2*c['ua']*c['fa']*math.cos(38*D))
    if d0<mn:   # muscle meets muscle: the hand cannot come closer to the shoulder
        w=ax*(mn-d0)
        if p.get('w'+L) is None:p['H'+L]=A(p['H'+L],float)+CM.T@w
        else:p['w'+L]=p['w'+L]+w
        G=rig.body(c,dict(p));g=G[L];el,h=g['el'],g['h']
    ce=sh+ax*(ax@(el-sh));r=el-ce;R_=np.linalg.norm(r)
    if key and key[0]+'el'+L in TAB:
        q=tab(key[0]+'el'+L,key[1])
        if q@q>1e-9:p['e'+L]=q;G=rig.body(c,dict(p));g=G[L]
    elif R_>.012:
        best=[]
        for d in range(-80,81,5):
            e=ce+rot(ax,d*D)@r;u=nz(e-sh);v=nz(h-e);m,f0,q=hinge(CM,u,v,s);ro,fl,si=wristparts(v,g['f'],g['n'],m);ul=CM.T@u;w=nz(v-u*(u@v));hr=abs(sgn(CM.T@f0,CM.T@w,ul))/D
            ex=lambda a,l:max(0.,a-l)/30.;el_=CM.T@(e-G['ch'])
            co=(d/60.)**2+1.4*ex(abs(ro)/D,60)**2+1.6*ex(hr,85)**2+2.*ex(math.asin(max(-1,min(1,ul[1])))/D,48)**2+2.*ex(math.asin(max(-1,min(1,-s*ul[0])))/D,30)**2
            if abs(el_[0])<.17 and -.10<el_[1]<.10 and el_[2]<0:co+=3.
            best.append((co,d))
        co=np.array([b[0] for b in best]);w=np.exp(-3.5*(co-co.min()));d=float(w@np.array([b[1] for b in best])/w.sum())
        if abs(d)>.3:p['e'+L]=CM.T@(rot(ax,d*D)@r);G=rig.body(c,dict(p));g=G[L]
    u=nz(g['el']-g['sh']);v=nz(g['h']-g['el']);m,_,bq=hinge(G['CM'],u,v,s)
    if REC is not None and key:C_=G['CM'].T;REC[key[0]+L]=(C_@v,C_@m,bq,C_@nz(g['f']),C_@nz(g['n']),p.get('k'+L),C_@(g['h']-G['ch']))
    if key and key[0]+'hd'+L in TAB:   # the hand is the end of the forearm: baked by hands.py, carried along by the arm as it is now
        q=handtab(key[0]+'hd'+L,key[1])
        if abs(q).sum()>0:
            W=G['CM']@swing(nz(q[:3]),G['CM'].T@v);f_=nz(W@q[3:6]);n_=W@q[6:9];p['f'+L]=f_;p['n'+L]=nz(n_-f_*(n_@f_))
            if q[9]>-1:p['k'+L]=tuple(float(x) for x in q[9:13])
            return
    ro,fl,si=wristparts(v,g['f'],g['n'],m);ro2=soft(ro,70*D,98*D);q=math.hypot(fl/(66*D),si/(30*D));k=1. if q<1e-6 else soft(q,.62,1.)/q
    if abs(ro2-ro)>1e-4 or k<.9999:n1=rot(v,ro2)@m;x=np.cross(v,n1);fl*=k;si*=k;th=math.hypot(fl,si);W=np.eye(3) if th<1e-6 else swing(v,nz(v*math.cos(th)+(n1*fl+x*si)/th*math.sin(th)));p['f'+L]=W@v;p['n'+L]=W@n1
def ankle(FM,s_):toe=FM@A([0,-1.,0]);return math.acos(max(-1,min(1,float(toe@s_))))/D-90   # minus: toes up, plus: pointed
def leg(p,c,L,ground,key=None):
    s=1 if L=='L' else -1;fs=c['fs']
    for it in range(4):
        G=rig.body(c,dict(p));g=G[L];FM=g['FM'];toe=FM@A([0,-1.,0]);ax=nz(g['an']-g['hj']);r=g['kn']-g['hj'];r=r-ax*(r@ax);t_=toe-ax*(toe@ax)
        if key and key[0]+'kn'+L in TAB:
            q=tab(key[0]+'kn'+L,key[1])
            if q@q>1e-9:p['kn'+L]=q
            if it==0:G=rig.body(c,dict(p));g=G[L]
        elif np.linalg.norm(r)>.05 and np.linalg.norm(t_)>.4:   # the knee follows the toes
            a=sgn(nz(r),nz(t_),ax);b=soft(a,26*D,44*D)
            if abs(a)<2.6 and abs(a-b)>.01:p['kn'+L]=G['RT'].T@(rot(ax,(a-b)*(1. if ground else .5))@r)
            if it==0:G=rig.body(c,dict(p));g=G[L]
        su=nz(g['kn']-g['an']);a=ankle(FM,su);b=-soft(-a,20,33) if a<0 else soft(a,45,64)
        X=FM[:,0]
        if ground:
            if b-a>.4:   # heel up, the ball of the foot stays where it is
                N=FM@RX((b-a)*D);ball=A([0,-.120*fs,-.085*fs]);d=FM@ball-N@ball;p['FM'+L]=G['RT'].T@N;p['F'+L]=A(p['F'+L],float)+G['RT'].T@d
            else:break
        else:
            N=FM@RX((b-a)*D);sr=math.asin(max(-1,min(1,float(N[:,0]@su))))/D;sb=soft(sr,14,26);N=rot(N@A([0,-1.,0]),(sr-sb)*D*-1)@N if abs(sr-sb)>.3 and abs(math.asin(max(-1,min(1,float((rot(N@A([0,-1.,0]),(sr-sb)*D*-1)@N)[:,0]@su))))/D)<abs(sr) else (rot(N@A([0,-1.,0]),(sr-sb)*D)@N if abs(sr-sb)>.3 else N)
            p['FM'+L]=G['RT'].T@N;break
def neck(p,c):
    G=rig.body(c,dict(p));X=G['CM'].T@G['HM'];a=math.asin(max(-1,min(1,float(X[2,1]))));y=math.atan2(-X[0,1],X[1,1]);r=math.atan2(-X[2,0],X[2,2]);p['hp']+=soft(a,38*D,54*D)-a;p['hy']+=soft(y,62*D,78*D)-y;p['hr']+=soft(r,26*D,38*D)-r
def human(p,c,zfloor,key=None):
    neck(p,c);R,T=p['xf'];G=rig.body(c,dict(p));st=p.get('stand','')
    for L in'LR':
        z=(R@G[L]['sole']+T)[2]
        leg(p,c,L,L in st or(zfloor is not None and zfloor-.06<z<zfloor+.035),key);arm(p,c,L,key)
    return p

def _one(f):
    import show;show.BARE=1;S,G=show.setf(show.film(f/60+1e-5))[4:];o={}
    for nm in'KV':
        g=G.get(nm)
        if g is None:continue
        for L in'LR':
            for a,b,c_,B in(('sh','el','h',g['CM']),('hj','kn','an',g['RT'])):
                ax=nz(g[L][c_]-g[L][a]);r=g[L][b]-g[L][a];o[nm+b+L]=B.T@(r-ax*(r@ax))
    return f,o
if __name__=='__main__':   # bake: look at the whole film once, then let every elbow and knee swing along an arc instead of flipping over
    os.environ['BAKE']='1'
    import sys;OLD=dict(np.load(_f)) if len(sys.argv)>2 and os.path.exists(_f) else {};F0,F1=(int(float(sys.argv[1])*60+.5),int(float(sys.argv[2])*60+.5)) if len(sys.argv)>2 else (0,10**9)   # python3 human.py 0 8.2: only this stretch, cut to cut
    if os.path.exists(_f):os.remove(_f)
    from multiprocessing import Pool
    import show;from fps import SNF as NF
    with Pool() as p:R=dict(p.map(_one,range(F0,min(F1,NF)),20))
    cut=[sum(f/60+1e-6>=c-1e-6 for c in show.CUTS) for f in range(NF)];T={}
    import pace;near=[min([9.]+[max(0.,-.16-x,x-.09) for h in pace.HIT for x in(show.story(f/60)-h[0],)]) for f in range(NF)]   # a striking arm must stay crisp: hardly any smoothing round a hit
    for nm in'KV':
        for b,sg0 in(('el',3.),('kn',2.5)):
            for L in'LR':
                k=nm+b+L;M=np.zeros((NF,3));V=[R[f].get(k) if f in R else None for f in range(NF)]
                for f in range(NF):
                    if V[f] is None:continue
                    q=np.zeros(3);sg=sg0*(.33+.67*min(1.,near[f]/.12)) if b=='el' else sg0
                    for j in range(max(0,f-9),min(NF,f+10)):
                        if V[j] is not None and cut[j]==cut[f]:q+=V[j]*math.exp(-.5*((j-f)/sg)**2)
                    M[f]=nz(q)
                if k in OLD:M=np.where(((np.arange(NF)>=F0)&(np.arange(NF)<F1))[:,None],M,OLD[k])
                T[k]=M
    np.savez_compressed(_f,**T);print('baked',NF,'frames')
