# characters as pure numpy: pose in, vertices out (world space). z up, a character faces -Y at yaw 0, +X is its own left.
import numpy as np
from math import sin,cos,pi,radians
A=np.array;PI=pi
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def RX(a):c,s=cos(a),sin(a);return A([[1,0,0],[0,c,-s],[0,s,c]])
def RY(a):c,s=cos(a),sin(a);return A([[c,0,s],[0,1,0],[-s,0,c]])
def RZ(a):c,s=cos(a),sin(a);return A([[c,-s,0],[s,c,0],[0,0,1]])
def frame(P,up):
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;S=np.zeros_like(P);s=np.cross(T[0],up)
    if np.linalg.norm(s)<1e-3:s=np.cross(T[0],A([.3,.9,.2]))
    s=nz(s)
    for i in range(len(P)):s=nz(s-T[i]*(s@T[i]));S[i]=s
    return T,S,np.cross(S,T)
class Part:   # collects faces once, vertices every frame
    def __init__(s,name,mat):s.name=name;s.mat=mat;s.V=[];s.F=[];s.n=0;s.done=False
    def add(s,V,F):
        s.V.append(V)
        if not s.done:   # every piece is stored with its faces pointing outwards
            V=np.asarray(V);c=V.mean(0);vol=sum(np.dot(V[f[0]]-c,np.cross(V[f[i]]-c,V[f[i+1]]-c)) for f in F for i in range(1,len(f)-1))
            if vol<0:F=[f[::-1] for f in F]
            s.F+=[tuple(i+s.n for i in f) for f in F]
        s.n+=len(V)
FC={}
def gridf(n,m,caps=True):
    k=(n,m,caps)
    if k not in FC:
        F=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)]
        if caps:F+=[tuple(range(m))[::-1],tuple((n-1)*m+j for j in range(m))]
        FC[k]=F
    return FC[k]
def cap(P,r,k=3):
    P=np.asarray(P,float);r=np.asarray(r,float)
    if r.ndim==1:r=np.stack([r,r],1)
    t0=nz(P[0]-P[1]);t1=nz(P[-1]-P[-2]);a=[(i+.6)/(k+.6)*PI/2 for i in range(k)]
    return np.concatenate([[P[0]+t0*r[0].min()*cos(x) for x in a],P,[P[-1]+t1*r[-1].min()*cos(x) for x in a[::-1]]]),np.concatenate([[r[0]*sin(x) for x in a],r,[r[-1]*sin(x) for x in a[::-1]]])
def tube(P,r,up=(0,0,1),m=18,round_=True,sq=0):   # sq: 0 round ... 1 boxy section
    P=np.asarray(P,float);r=np.asarray(r,float)
    if r.ndim==1:r=np.stack([r,r],1)
    if round_:P,r=cap(P,r)
    T,S,U=frame(P,A(up,float));a=np.arange(m)*2*PI/m;c,s=np.cos(a),np.sin(a)
    if sq:q=(np.abs(c)**(2+sq*4)+np.abs(s)**(2+sq*4))**(-1/(2+sq*4));c,s=c*q,s*q
    V=P[:,None]+S[:,None]*(c[None,:,None]*r[:,0,None,None])+U[:,None]*(s[None,:,None]*r[:,1,None,None]);return V.reshape(-1,3),gridf(len(P),m)
def shell(P,r,a0,a1,th,up=(0,0,1),k=16,zf=None):   # open coat: closed thin loop between angles a0..a1 (per ring arrays allowed)
    P=np.asarray(P,float);r=np.asarray(r,float);T,S,U=frame(P,A(up,float));n=len(P);a0=np.broadcast_to(a0,(n,));a1=np.broadcast_to(a1,(n,));V=[]
    for i in range(n):
        a=np.linspace(a0[i],a1[i],k);o=np.stack([np.cos(a)*r[i,0],np.sin(a)*r[i,1]],1);q=np.stack([np.cos(a[::-1])*(r[i,0]-th),np.sin(a[::-1])*(r[i,1]-th)],1);l=np.concatenate([o,q]);V.append(P[i]+S[i]*l[:,:1]+U[i]*l[:,1:])
    return np.concatenate(V),gridf(n,2*k)
def sphere(c,r,M=np.eye(3),n=10,m=16):
    r=np.broadcast_to(A(r,float),(3,));V=[]
    for i in range(n):
        p=PI*(i+.35)/(n-.3)
        for j in range(m):q=2*PI*j/m;V.append((sin(p)*cos(q)*r[0],sin(p)*sin(q)*r[1],-cos(p)*r[2]))
    return A(V)@M.T+c,gridf(n,m)
def ring(c,R,r,M=np.eye(3),n=20,m=8,arc=2*PI,a0=0):
    V=[]
    for i in range(n):
        a=a0+arc*i/(n if arc>6.2 else n-1)
        for j in range(m):b=2*PI*j/m;V.append(((R+r*cos(b))*cos(a),(R+r*cos(b))*sin(a),r*sin(b)))
    k=('ring',n,m,arc>6.2)
    if k not in FC:FC[k]=[(i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j) for i in range(n if arc>6.2 else n-1) for j in range(m)][:]
    return A(V)@M.T+c,FC[k]
def curve3(a,b,c,n=11,soft=.28):   # a-b-c polyline with a rounded middle
    p,q=b+(a-b)*soft,b+(c-b)*soft;L=[a+(p-a)*i/3 for i in range(3)]+[(1-t)**2*p+2*t*(1-t)*b+t*t*q for t in np.linspace(0,1,n-6)]+[q+(c-q)*(i+1)/3 for i in range(3)];return A(L)
STR=[1.0]
def ik(a,t,l1,l2,pole):
    d=t-a;D=np.linalg.norm(d)
    if D>(l1+l2)*.995:k=D/((l1+l2)*.995);STR.append(k);l1*=k;l2*=k
    u=d/(D+1e-9);x=(l1*l1-l2*l2+D*D)/(2*D+1e-9);x=min(max(x,-l1),l1);h=np.sqrt(max(0,l1*l1-x*x));p=A(pole,float);p=p-u*(p@u)
    if np.linalg.norm(p)<1e-4:p=A([0.,1,0])-u*u[1]
    return a+u*x+nz(p)*h
# ---------------------------------------------------------------- hands (origin = centre of palm). f: fingers direction, n: palm normal (the way the palm faces)
def hand(pt,c,f,n,s,kind,left,ft=None):
    f=nz(f);n=nz(n-f*(np.dot(n,f)));x=np.cross(f,n)*(1 if left else -1);w=.0215*s   # x: towards the thumb
    def fin(o,k,curl,L=.085,r=1.):
        P=[o]
        a=0
        for i in range(4):
            a+=curl/4;P.append(P[-1]+(f*cos(a)+n*sin(a))*L*s/4)
        return tube(P,[w*r]*4+[w*r*.86],n,8)
    M=np.stack([x,f,n],1);pt.add(*sphere(c,(.052*s,.05*s,.034*s),M,8,12))
    cu={'fist':(4.3,)*4,'open':(.25,.15,.15,.3),'point':(.05,4.3,4.3,4.3),'three':(.1,.05,.1,4.3),'relax':(1.0,1.2,1.4,1.6),'claw':(1.1,.9,.9,1.2)}[kind]
    for i in range(4):
        k=1.5-i;sp=(.16*k if kind in('open','three','claw') else 0);o=c+f*.036*s+x*(k*.0265*s);f0=f
        f=nz(f0+x*sp);(ft or pt).add(*fin(o,i,cu[i],(.105,.115,.105,.088)[i]*(1.18 if cu[i]<1 else 1)));(pt.add(*tube([o-f*.01*s,o+f*.016*s+n*.002*s,o+(f*cos(cu[i]*.3)+n*sin(cu[i]*.3))*.036*s],[w*1.05,w*1.22,w*1.16],n,8)) if ft else None);f=f0
    o=c+x*.04*s-f*.012*s
    if kind in('fist','relax'):P=[o,o+x*.022*s+f*.03*s+n*.012*s,o+f*.056*s+n*.05*s-x*.006*s,o+f*.052*s+n*.066*s-x*.04*s]
    elif kind=='point':P=[o,o+x*.035*s+f*.01*s,o+x*.07*s+f*.012*s,o+x*.1*s+f*.006*s]
    elif kind=='three':P=[o,o+x*.012*s+f*.02*s+n*.02*s,o+f*.03*s+n*.045*s-x*.01*s,o+f*.03*s+n*.055*s-x*.04*s]
    else:P=[o,o+x*.035*s+f*.016*s,o+x*.062*s+f*.04*s,o+x*.08*s+f*.07*s]
    pt.add(*tube(P,[w*1.1,w*1.15,w*1.05,w*.9],n,8))
def shoe(up,so,c,f,u,s,boot=False):   # c: sole centre under ankle
    f=nz(f);u=nz(u-f*np.dot(u,f));L=[-.085,-.05,0,.05,.1,.145,.175];H=[.05,.066,.07,.062,.05,.043,.032];W=[.045,.056,.056,.058,.063,.058,.04]
    P=[c+f*x*s+u*(.028+h)*s for x,h in zip(L,H)];up.add(*tube(P,[(w*s,h*s*1.02) for w,h in zip(W,H)],u,14))
    P=[c+f*x*1.04*s+u*.019*s for x in L];so.add(*tube(P,[(w*1.13*s,.0185*s) for w in W],u,14,sq=.6))
# ---------------------------------------------------------------- pose
D0=dict(root=A([0.,0,0]),yaw=0.,tilt=0.,roll=0.,hip=A([0.,0,0]),hyaw=0.,hroll=0.,hpit=0.,bend=0.,side=0.,twist=0.,hy=0.,hp=0.,hr=0.,HL=A([.36,-.06,-.42]),HR=A([-.36,-.06,-.42]),FL=A([.13,0,0]),FR=A([-.13,0,0]),fyL=.25,fyR=-.25,fpL=0.,fpR=0.,
 kL='relax',kR='relax',face=0,wL=None,wR=None,fL=None,fR=None,nL=None,nR=None,eL=A([.7,.75,-.5]),eR=A([-.7,.75,-.5]),knL=A([.25,-1.,0]),knR=A([-.25,-1.,0]),wind=A([0.,0,0]),wt=0.,scorch=0.,scuff=0,sq=1.,anchor=None,cen=.95,scl=1.,glow=0.,vis=1.,bld=1.,scf=0.)
def pose(**k):p=dict(D0);p.update({a:(A(b,float) if isinstance(b,(tuple,list)) and a not in('kL','kR','anchor','xf') else b) for a,b in k.items()});return p
def mix(a,b,t):
    if t<=0:return a
    if t>=1:return b
    o={}
    for k in a:
        x,y=a[k],b[k]
        if k=='anchor' and x is not None and y is not None:
            ax=nz(A(x[1],float)*(1-t)+A(y[1],float)*t);sd=A(x[2],float)*(1-t)+A(y[2],float)*t;o[k]=(A(x[0],float)*(1-t)+A(y[0],float)*t,ax,sd,tuple(np.array(x[3])*(1-t)+np.array(y[3])*t));continue
        if k=='anchor':o[k]=x if t<.5 else y;continue
        o[k]=(x if t<.5 else y) if(isinstance(x,(str,type(None),int)) or isinstance(y,(str,type(None)))) else x+(y-x)*t
    return o
K=dict(name='kade',hipz=.80,th=.40,sh=.40,torso=.47,neck=.10,ua=.27,fa=.27,shx=.205,hx=.095,head=.255,hs=1.05,fs=1.12)
T=dict(name='torren',hipz=.96,th=.48,sh=.48,torso=.60,neck=.10,ua=.35,fa=.34,shx=.30,hx=.125,head=.262,hs=1.45,fs=1.42)
def body(c,p):
    R=RZ(p['yaw'])@RX(p['tilt'])@RY(p['roll']);cz=A([0,0,p['cen']]);o=p['root']+cz;W=lambda v:o+R@(A(v,float)-cz)   # turns around the body centre
    hipL=A([0,0,c['hipz']])+p['hip'];HR_=RZ(p['hyaw'])@RX(p.get('hpit',0.))@RY(p['hroll']);SP=[];M=HR_;q=hipL.copy();n=6
    for i in range(n+1):
        SP.append((q.copy(),M.copy()))
        if i<n:M=M@RZ(p['twist']/n)@RX(p['bend']/n)@RY(p['side']/n);q=q+M@A([0,0,c['torso']*p['sq']/n])
    ch,CM=SP[-1];nk=ch+CM@A([0,-.012,c['neck']]);HM=CM@RX(-p['bend']*.55)@RZ(p['hy']-p['twist']*.4)@RX(p['hp'])@RY(p['hr']-p['side']*.4);hc=nk+HM@A([0,-.015,c['head']*.93])
    G=dict(RT=R,W=W,SP=[(W(a),R@m) for a,m in SP],ch=W(ch),CM=R@CM,nk=W(nk),HM=R@HM,hc=W(hc),hip=W(hipL),HMx=R@HR_)
    for s,L in((1,'L'),(-1,'R')):
        sh=W(ch+CM@A([s*c['shx'],0,-.055]));h=p['w'+L]
        if h is None:h=W(ch+CM@(p['H'+L]+A([0,0,0])))
        el=ik(sh,h,c['ua'],c['fa'],G['CM']@p['e'+L]);hj=W(hipL+HR_@A([s*c['hx'],0,-.02]));f=p['F'+L];an=W(f+A([0,0,.085*c['fs']*1.0]));fy,fp=p['fy'+L],p['fp'+L];FM=R@(RZ(fy)@RX(fp) if p.get('FM'+L) is None else p['FM'+L])
        kn=ik(hj,an,c['th'],c['sh'],R@p['kn'+L]);G[L]=dict(sh=sh,el=el,h=h,hj=hj,kn=kn,an=an,FM=FM,sole=an-FM@A([0,0,.085*c['fs']]))
        d=nz(h-el);G[L]['f']=d if p['f'+L] is None else nz(p['f'+L]);G[L]['n']=(G['CM']@A([-s*1.,-.25,0])) if p['n'+L] is None else nz(p['n'+L])
    return G
class Actor:
    def __init__(s,c,mats):s.c=c;s.parts={k:Part(k,m) for k,m in mats.items()}
    def begin(s):
        for q in s.parts.values():q.V=[];q.n=0
    def end(s):
        o={}
        for k,q in s.parts.items():
            if q.V:q.done=True;o[k]=np.concatenate(q.V)
        return o
def legs(P,G,c,rt,rk,rs,rc,mat='pants'):
    for L in'LR':
        g=G[L];pt=curve3(g['hj'],g['kn'],g['an']+(g['kn']-g['an'])*.02,13,.3);n=len(pt);r=np.interp(np.linspace(0,1,n),[0,.25,.5,.8,1],[rt,rt,rk,rs,rc]);P[mat].add(*tube(pt,r,G['RT']@A([0,-1.,0]),22))
ZW=([-1.,-.965,-.90,-.78,-.64,-.50,-.30,-.10,.10,.40,.65,.82,.93,1.],[.06,.135,.225,.345,.455,.535,.590,.622,.640,.635,.555,.420,.265,.03])
ZF=([-1.,-.96,-.88,-.78,-.70,-.66,-.62,-.57,-.50,-.42,-.20,-.05,.12,.24,.40,.65,.82,.93,1.],[.40,.520,.602,.582,.606,.594,.614,.604,.606,.612,.604,.572,.632,.640,.620,.520,.385,.245,.03])   # chin, lower lip, mouth, upper lip, bridge, brow
ZB=([-1.,-.90,-.75,-.60,-.45,-.25,.0,.30,.55,.75,.90,1.],[-.20,-.10,.08,.26,.44,.60,.70,.735,.690,.570,.380,.03])
def hsec(z,b,k=1.):   # point on the head at height z, angle b (0 = left side, -pi/2 = face)
    w,f,bk=np.interp(z,*ZW),np.interp(z,*ZF),np.interp(z,*ZB);c_,s_=cos(b),sin(b)
    if s_<0:x=w*np.sign(c_)*abs(c_)**.78;y=-f*abs(s_)**.72
    else:x=w*np.sign(c_)*abs(c_)**.92;y=bk*s_**.92 if bk>0 else bk*s_
    return A([x*k,y*k,z if k==1 else z*k])
def headparts(P,G,c,eark='skin'):
    r=c['head'];zs=np.concatenate([[-1.,-.985,-.955,-.90],np.linspace(-.86,.10,33),np.linspace(.14,.86,13),[.92,.96,.985,1.]]);m=64;V=[]
    for z in zs:
        for j in range(m):
            b=2*PI*j/m;v=hsec(z,b)
            if v[1]<-.3 and -.53<z<.10:   # nose: thin bridge, soft rounded tip
                t=np.interp(z,[-.53,-.49,-.45,-.40,-.34,-.24,-.08,.10],[0,.066,.112,.130,.122,.082,.036,0]);v=v+A([0,-t*np.exp(-(v[0]/(.052 if z>-.3 else .074))**2),0])
            V.append(v)
    V=A(V);P['head'].uv0=V.copy();P['head'].add((V*r)@G['HM'].T+G['hc'],gridf(len(zs),m))
    for s in(1,-1):
        E_=lambda v:G['hc']+G['HM']@(A([s*v[0],v[1],v[2]])*r);P[eark].add(*tube([E_((.585,.02,-.42)),E_((.645,.05,-.30)),E_((.700,.10,-.08)),E_((.690,.12,.05)),E_((.620,.08,.06))],[(r*.055,r*.045),(r*.105,r*.050),(r*.140,r*.055),(r*.120,r*.05),(r*.05,r*.04)],G['HM']@A([1.,0,0]),12))
    n0=G['CM']@A([0,.012,0]);P['neck'].add(*tube([G['ch']+G['CM']@A([0,0,-.05]),G['nk']+n0,G['hc']+G['HM']@A([0,r*.12,-r*.55])],[(.086*c['nw'],.080*c['nw']),(.066*c['nw'],.064*c['nw']),(.062*c['nw'],.060*c['nw'])],(0,1,0),18))
def lock(P,G,r,base,mid,tip,w,fl=.6,wv=0,part='hair'):   # a lock of hair in head units
    h=lambda v:G['hc']+G['HM']@(A(v,float)*r);b,m,t=h(base),h(mid),h(tip)+wv;u=np.linspace(0,1,8);C=(1-u)[:,None]**2*b+(2*u*(1-u))[:,None]*m+u[:,None]**2*t;rr=w*r*(1-u)**.75*(1+.25*np.sin(u*PI))+.0006;P[part].add(*tube(C,np.stack([rr,rr*fl],1),G['HM']@A([0,0,1.]),14))
def scalp(P,G,r,z0,part='hair',k=1.045,fz=.25):   # hair cap: everything above a line that is higher in front
    n,m=9,30;V=[]
    for i in range(n):
        for j in range(m):
            b=2*PI*j/m;fr=max(0,-sin(b));lo=z0+(fz-z0)*fr**.8-.42*max(0,sin(b))**.7;z=lo+(.995-lo)*(i/(n-1))**.8;w=np.sqrt(max(0,1-z*z));V.append((w*cos(b)*r*.98*k,w*sin(b)*r*.96*k,z*r*1.05*k))
    P[part].add(A(V)@G['HM'].T+G['hc'],gridf(n,m))

HID=A([0,0,-60.])
FLAT=set('gold2 plateA plateB frameF blade bladeg vis halo bootp brac bracg shoeb buck'.split())
def blade(P,G,r,base,mid,tip,w,part='hair',fl=.34,wv=0,m=10,k=(.95,1.08,.95,.58,.0),hook=0):   # one big anime lock
    h=lambda v:G['hc']+G['HM']@(A(v,float)*r);b,md,t=h(base),h(mid),h(tip)+wv;u=np.linspace(0,1,11);C=(1-u)[:,None]**2*b+(2*u*(1-u))[:,None]*md+u[:,None]**2*t
    rr=w*r*np.interp(u,[0,.35,.6,.82,1],k)+.0007;out=nz((C[4]-G['hc'])*1.);P[part].add(*tube(C,np.stack([rr,rr*fl],1),out,m))
def hcap(P,G,r,part,k,lo,hi=.985,n=9,m=40):   # hair shell over the skull. lo(b): lower edge by angle
    V=[]
    for i in range(n):
        for j in range(m):b=2*PI*j/m;l=lo(b);z=l+(hi-l)*(i/(n-1))**.85;v=hsec(z,b);V.append(A([v[0]*k,v[1]*k,z+(k-1)*max(0,z)*1.1]))
    P[part].add((A(V)*r)@G['HM'].T+G['hc'],gridf(n,m))
class Surf:   # a tube-like garment that other pieces can be laid on
    def __init__(s,C,r,up):s.C=np.asarray(C,float);s.r=np.asarray(r,float);s.T,s.S,s.U=frame(s.C,A(up,float))
    def at(s,t,a,o=0.):
        i=int(min(len(s.C)-2,max(0,np.floor(t))));f=t-i;L=lambda q:q[i]*(1-f)+q[i+1]*f;c_,rx,S,U=L(s.C),L(s.r),L(s.S),L(s.U);n=nz(S*cos(a)/rx[0]+U*sin(a)/rx[1]);return c_+S*cos(a)*rx[0]+U*sin(a)*rx[1]+n*o,n
def strip(P,part,sf,L,w,th=.006,o=.002,sub=5):   # flat band laid on a garment through (t,a) points
    Q=[]
    for (t0,a0),(t1,a1) in zip(L,L[1:]):Q+=[(t0+(t1-t0)*i/sub,a0+(a1-a0)*i/sub) for i in range(sub)]
    Q.append(L[-1]);X=[sf.at(t,a,o) for t,a in Q];C=A([x for x,_ in X]);N=A([n for _,n in X]);T_=np.gradient(C,axis=0);V=[];w=np.broadcast_to(w,(len(C),))
    for i in range(len(C)):
        sd=nz(np.cross(N[i],T_[i]));
        for a_,b_ in((-1,0),(1,0),(1,1),(-1,1)):V.append(C[i]+sd*a_*w[i]+N[i]*b_*th)
    P[part].add(A(V),gridf(len(C),4))
def plate(P,part,o,x,z,poly,th,bend=0.,trim=None,tw=.007,bz=0.,peak=0.):   # armour or cloth plate: polygon in the x/z plane, curved around
    x=nz(x);z=nz(z-x*(z@x));n=np.cross(x,z);k=len(poly);pt=lambda p,d:o+x*p[0]+z*p[1]+n*(d-bend*p[0]**2-bz*p[1]**2);cn=A(poly).mean(0);F_=[pt(p,th) for p in poly];B_=[pt(p,0.) for p in poly];V=F_+B_+[pt(cn,th+peak)]
    P[part].add(A(V),[(i,(i+1)%k,2*k) for i in range(k)]+[tuple(range(2*k-1,k-1,-1))]+[((i+1)%k,i,k+i,k+(i+1)%k) for i in range(k)])
    if trim:
        L=[]
        for i in range(k):a_,b_=F_[i],F_[(i+1)%k];L+=[a_*.96+b_*.04,a_*.5+b_*.5,a_*.04+b_*.96]
        P[trim].add(*tube(L+[L[0]],[tw]*(len(L)+1),n,6))
def collar(P,out,inn,trim,C,M,r0,r1,h,am,fd=.0,th=.012,lean=.03,n=19):   # tall open collar. am: opening angle, fd: how far the front corners drop/spread
    u=np.linspace(-am,am,n);R=[]
    for k in range(4):
        q=k/3;row=[]
        for a in u:f=(abs(a)/am)**3;rx=r0[0]+(r1[0]-r0[0])*q;ry=r0[1]+(r1[1]-r0[1])*q;row.append(C+M@A([sin(a)*(rx+fd*f*q),cos(a)*ry+lean*q,h*q*(1-.12*f)-.02*(1-q)*f]))
        R.append(row)
    R=A(R);ce=C+M@A([0,0,h*.5]);D=R-ce;D/=np.linalg.norm(D,axis=2)[...,None];I_=R-D*th
    for part,X,Y_ in((out,R,R-D*th*.45),(inn,I_,I_+D*th*.45)):
        V=np.concatenate([X.reshape(-1,3),Y_.reshape(-1,3)]);F=[];ix=lambda o,i,j:o*4*n+i*n+j
        for i in range(3):
            for j in range(n-1):F+=[(ix(0,i,j),ix(0,i,j+1),ix(0,i+1,j+1),ix(0,i+1,j)),(ix(1,i,j),ix(1,i+1,j),ix(1,i+1,j+1),ix(1,i,j+1))]
        P[part].V.append(V)
        if not P[part].done:P[part].F+=[tuple(q+P[part].n for q in f) for f in F]
        P[part].n+=len(V)
    e=[R[i][0] for i in range(4)]+list(R[3][1:-1])+[R[i][-1] for i in(3,2,1,0)];P[trim].add(*tube(A(e)-0,[th*.62]*len(e),M@A([0,1.,0]),6))
def sleeve(P,part,q,r,fw,m=22):P[part].add(*tube(q,np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(r)),r),fw,m))
# ---------------------------------------------------------------- VAEL
K=dict(name='vael',hipz=.875,th=.40,sh=.385,torso=.535,neck=.098,nw=.92,ua=.268,fa=.245,shx=.188,hx=.088,head=.140,hs=.92,fs=1.24)
KM=dict(head='vface',skin='white',neck='mock',hair='silverh',under='undercut',shirt='mock',jack='bomber',jin='eblue',trimj='jgrey',blue='eblue',sleeve='charc',stripe='bomber',scuffp='charc',cuff='charc2',glove='gloved',fing='white',pants='pantv',pock='pantv2',belt='beltc',buck='steelc',shoe='bomber',shoeb='cobalt',cuffp='pantv2',ear='steelc')
VH=[((.03,-.50,1.00),(-.30,-.90,.86),(-.21,-.74,.03),.150),((-.02,-.46,1.04),(-.56,-.98,.80),(-.40,-.74,-.27),.205),((-.10,-.38,1.07),(-.80,-.84,.80),(-.64,-.62,-.02),.215),((-.16,-.24,1.09),(-.98,-.56,.86),(-.92,-.44,.20),.215),((-.18,-.06,1.10),(-.98,-.22,1.06),(-1.04,-.16,.54),.205),((-.16,.02,1.10),(-.66,-.10,1.24),(-1.02,-.12,1.12),.170),
 ((.03,-.50,1.02),(.24,-.86,1.00),(.44,-.66,.56),.165),((.08,-.44,1.07),(.56,-.74,1.06),(.72,-.52,.46),.205),((.12,-.30,1.10),(.78,-.46,1.14),(.98,-.30,.56),.200),((.12,-.10,1.12),(.64,-.22,1.36),(.80,-.18,1.08),.175),
 ((.10,-.20,1.00),(-.20,-.34,1.34),(-.52,-.28,1.52),.235),((.22,-.16,1.00),(.42,-.24,1.30),(.26,-.18,1.50),.215),((.10,.16,1.02),(.14,.20,1.36),(-.18,.26,1.44),.230),((-.10,-.34,1.06),(-.42,-.60,1.22),(-.76,-.52,.98),.190),((.02,-.34,1.08),(.26,-.56,1.24),(.62,-.44,1.02),.180)]
VH+=[((x*.35,.16,1.10),(x*.92,.80+.22*(1-x*x),1.02),(x*.94+.03,.60+.40*(1-x*x),.16-.10*(i%2)),.285) for i,x in enumerate(np.linspace(-.95,.95,8))]
VH+=[((s*.30,.0,1.10),(s*.96,.12,1.0),(s*.86,.24,.34),.22) for s in(-1,1)]
def orbfx(p):pass
def vael(ac,p):
    c=K;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind']
    hcap(P,G,r,'under',1.045,lambda b:(-.52 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.80,.62,.10,-.12,-.52])));hcap(P,G,r,'hair',1.13,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.72,.62,.46,.34]))
    for i,(b,m,t,w) in enumerate(VH):blade(P,G,r,b,m,t,w,'hair',.36,wv*(.075+.04*sin(i*2.1+p['wt'])))
    H=G['HM'];ho=lambda v:G['hc']+H@(A(v,float)*r);P['ear'].add(*ring(ho((.735,.10,-.05)),r*.060,r*.024,H@RX(PI/2),14,6));P['ear'].add(*ring(ho((.615,.0,-.50)),r*.075,r*.026,H@RY(PI/2),14,6))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.028]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f
    # mock neck shirt
    P['shirt'].add(*tube([L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex],[(.122,.090),(.118,.087),(.120,.089),(.128,.096),(.140,.104),(.150,.106),(.138,.092),(.076,.068)],fw,30,False));P['shirt'].add(*tube([ex-CM@A([0,0,.012]),G['nk']+CM@A([0,.006,.012])],[(.076,.071),(.066,.064)],fw,22,False))
    # cropped bomber, open
    JP=[L(1,.35),L(1,.75),pt[2],L(2,.9),L(3,.85),L(4,.8),L(5,.7),pt[6]+CM@A([0,0,.012]),ex+CM@A([0,0,-.002])];jr=A([(.156,.120),(.162,.126),(.180,.142),(.184,.146),(.186,.146),(.188,.144),(.180,.132),(.140,.106),(.092,.082)]);op=A([.50,.50,.52,.53,.52,.50,.46,.44,.55])
    P['jack'].add(*shell(JP,jr,-PI/2+op-2*PI,-PI/2-op,.014,fw,40));P['jin'].add(*shell(JP,jr-.0165,-PI/2+op-2*PI,-PI/2-op,.004,fw,40));sf=Surf(JP,jr,fw)
    for s in(1,-1):
        ed=[sf.at(t,-PI/2+s*np.interp(t,range(9),op),.001)[0] for t in np.linspace(0,7.6,12)];P['trimj'].add(*tube(ed,[.0068]*12,fw,6));an=lambda a:-PI/2+s*a
        strip(P,'blue',sf,[(4.75,an(.62)),(5.55,an(.98)),(4.75,an(1.42))],.0075,.004);strip(P,'blue',sf,[(2.25,an(1.25)),(3.65,an(.86))],.0085,.005)
        strip(P,'trimj',sf,[(1.35,an(op[0]+.02)),(1.35,an(1.6)),(1.35,an(PI-.05))],.0022,.003)
    strip(P,'trimj',sf,[(5.2,-PI/2+1.75),(5.4,PI/2),(5.2,-PI/2-1.75+2*PI)],.0022,.003)
    for i_,L_ in enumerate(([(5.6,-PI/2+.62),(4.4,-PI/2+1.0),(3.2,-PI/2+1.30)],[(4.9,-PI/2+.72),(3.9,-PI/2+1.06)],[(4.6,-PI/2-1.45),(3.2,-PI/2-1.05),(2.2,-PI/2-.80)],[(5.4,-PI/2-.70),(4.7,-PI/2-1.02)])):strip(P,'scuffp',sf,L_,np.concatenate([np.linspace(.0008,.0058,5*(len(L_)-1)//2),np.linspace(.0058,.0008,5*(len(L_)-1)+1-5*(len(L_)-1)//2)]),.003,.0035 if p['scf']>i_/4 else -.012)
    collar(P,'jack','jin','trimj',ex+CM@A([0,.0,.0]),CM,(.094,.084),(.158,.108),.118,2.30,.030)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h']-nz(g['h']-g['el'])*.028,15,.26);n=len(q);sr=np.interp(np.linspace(0,1,n),[0,.12,.38,.55,.80,.93,1],[.072,.074,.064,.064,.071,.066,.050]);P['sleeve'].add(*tube(q,sr,fw,22))
        ss=Surf(q,np.stack([sr,sr],1),fw);mid=(g['sh']+g['h'])/2;ou=nz(CM@A([s*1.,.10,.05])+nz(q[7]-mid+1e-6)*.3)
        def aa(t):i=int(min(n-1,max(0,round(t))));return np.arctan2(ou@ss.U[i],ou@ss.S[i])
        a0=aa(4);strip(P,'blue',ss,[(3.6,a0-1.15),(3.6,a0),(3.6,a0+1.15)],.0125,.004)
        strip(P,'stripe',ss,[(t,aa(t)) for t in(4.6,6,8,10,12,13.2)],.0165,.004,.002,3)
        e=q[-1];d=nz(q[-1]-q[-3]);P['cuff'].add(*tube([e-d*.036,e-d*.030,e+d*.010,e+d*.014],[(.050,)*2,(.056,)*2,(.052,)*2,(.044,)*2],fw,18,False));P['glove'].add(*tube([e,g['h']+g['f']*.004],[.036,.036],fw,12))
        hand(P['glove'],g['h']+g['f']*.030,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L',P['fing'])
        # high-tops
        f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];shoe(P['shoe'],P['shoeb'],so,f,uu,fs);an_=g['an'];u=nz(g['kn']-an_);P['shoe'].add(*tube([an_-u*.03-f*.004,an_+u*.012,an_+u*.045],[.058,.060,.058],f,16,False))
        for k in range(4):
            y=.142-.027*k;z=np.interp(y,[.05,.10,.145],[.156,.130,.115]);ce=so+f*y*fs+uu*z*fs;x=np.cross(f,uu);P['shoeb'].add(*tube([ce-x*.036,ce+uu*.010+f*.004,ce+x*.036],[.0085]*3,uu,6))
        P['shoeb'].add(*tube([so-f*.094*fs+uu*.045*fs,so-f*.078*fs+uu*.105*fs],[(.030,.018),(.024,.014)],f,10))
        # cargo pants, baggy, gathered at the cuff
        pp=curve3(g['hj'],g['kn'],an_+u*.085,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.46,.60,.82,.94,1],[.092,.090,.077,.080,.086,.072,.050]);P['pants'].add(*tube(pp,pr,G['RT']@A([0,-1.,0]),22));P['cuffp'].add(*tube([an_+u*.035,an_+u*.05,an_+u*.098,an_+u*.11],[.046,.050,.053,.048],G['RT']@A([0,-1.,0]),16,False))
        ps=Surf(pp,np.stack([pr,pr],1),G['RT']@A([0,-1.,0]));X=G['RT']@A([s*1.,0,0]);k_=5;pc,pn=ps.at(4.3,np.arctan2((X+G['RT']@A([0,-.25,0]))@ps.U[4],(X+G['RT']@A([0,-.25,0]))@ps.S[4]),-.004);td=nz(g['kn']-g['hj']);xx=np.cross(-td,pn)
        plate(P,'pock',pc,xx,-td,[(-.044,.060),(.044,.060),(.044,-.070),(-.044,-.070)],.026,2.,None);plate(P,'pock',pc+pn*.020-td*.040,xx,-td,[(-.050,.026),(.050,.026),(.050,-.020),(-.050,-.020)],.014,2.,None)
        if Ls=='R':strip(P,'belt',ps,[(4.6,a) for a in np.linspace(-PI,PI,9)],.0125,.006)
        for dz in(.0,):strip(P,'cuffp',ps,[(7.6,-PI/2+PI-.9+0),(8.1,PI/2),(7.6,PI/2+.9)],.0022,.004)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.052,.02,-.02,-.055,-.080,-.092)],[(.124,.094),(.134,.102),(.140,.108),(.118,.092),(.075,.062),(.02,.02)],fw,26,False))
    bs=Surf([pt[0]+hx@A([0,0,z]) for z in(-.06,-.02,.02,.045,.07)],[(.145,.112),(.143,.110),(.138,.105),(.132,.100),(.126,.095)],fw);P['belt'].add(*tube([pt[0]+hx@A([0,0,.028]),pt[0]+hx@A([0,0,.056])],[(.136,.105),(.131,.100)],fw,28,False));strip(P,'belt',bs,[(1.9,-PI+.10),(1.2,-PI/2-.4),(.55,-PI/2+.55),(.35,.05)],.0125,.006);strip(P,'belt',bs,[(1.9,-PI+.10),(1.5,-PI-.8),(.9,-PI-1.9),(.35,-2*PI+.05)],.0125,.006)
    y0=-.104;plate(P,'buck',pt[0]+hx@A([0,y0,.042]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.027,-.020),(.027,-.020),(.027,.020),(-.027,.020)],.014);b_,n_=bs.at(.78,-PI/2+.32,.006);plate(P,'buck',b_,np.cross(A([0,0,1.]),n_),hx@A([.25,0,1.]),[(-.020,-.019),(.020,-.019),(.020,.019),(-.020,.019)],.008)
    return G,ac.end()
# ---------------------------------------------------------------- MORVATH
T=dict(name='morvath',hipz=.985,th=.455,sh=.435,torso=.620,neck=.108,nw=1.02,ua=.305,fa=.285,shx=.262,hx=.108,head=.148,hs=1.22,fs=1.40)
TM=dict(head='mface',skin='white',neck='obsid',hair='obsh',red='crimh',shirt='obsid',coat='wcoat',lin='obsid',colin='coatd',lapel='wlapel',trimb='bronze',sash='sashg',sash2='sashg2',torn='obsid',scar='scarr',gold2='forged',goldt='forged2',brac='graph2',bracg='forged',wrap='wrapb',glove='gloved',pants='graph',boot='bootk',bootp='bootp',strap='wrapb')
MH=[((.02,-.50,1.00),(-.44,-.98,1.10),(-.52,-.70,-.40),.205,'red'),((-.02,-.46,1.03),(-.30,-.94,1.02),(-.30,-.80,.52),.120,'red'),
 ((-.10,-.36,1.06),(-.86,-.80,1.02),(-.76,-.56,.06),.205),((-.16,-.20,1.08),(-1.00,-.46,.98),(-.92,-.34,-.10),.210),((-.18,-.10,1.09),(-1.02,-.24,1.08),(-1.02,-.18,.36),.200),((-.16,-.02,1.10),(-.72,-.10,1.24),(-1.04,-.10,1.10),.175),
 ((.06,-.46,1.03),(.30,-.76,1.22),(.52,-.48,1.10),.200),((.10,-.44,1.04),(.52,-.74,1.02),(.74,-.46,.92),.195),((.14,-.34,1.06),(.72,-.60,1.00),(.95,-.34,.80),.200),((.20,-.30,1.0),(.80,-.50,.76),(.94,-.30,.50),.170),
 ((.08,-.24,1.00),(-.22,-.40,1.36),(-.55,-.22,1.60),.245),((.20,-.18,1.00),(.46,-.28,1.32),(.26,-.12,1.60),.225),((.14,-.12,1.10),(.66,-.18,1.24),(.68,-.06,1.26),.180),((.05,.14,1.02),(.14,.24,1.38),(-.02,.46,1.44),.235),((.02,-.44,1.04),(.10,-.76,1.24),(-.12,-.50,1.34),.190),((-.10,-.38,1.05),(-.50,-.66,1.26),(-.70,-.44,1.30),.190)]
MH+=[((x*.35,.16,1.08),(x*.94,.88+.2*(1-x*x),1.0),(x*1.02,.78+.36*(1-x*x),.42-.14*(i%2)),.290) for i,x in enumerate(np.linspace(-.95,.95,8))]
MH+=[((x*.5,.40,.7),(x*.80,.84+.1*(1-x*x),.40),(x*.74,.62+.22*(1-x*x),-.22),.265) for x in np.linspace(-.9,.9,6)]
def pushout(P,parts,n0,segs,rad):   # cloth never sinks into the legs
    for k in parts:
        for i in range(n0[k],len(P[k].V)):
            V=np.array(P[k].V[i],float)
            for a,b in segs:
                d=b-a;t=np.clip(((V-a)@d)/(d@d),0,1.15);q=a+t[:,None]*d;e=V-q;l=np.linalg.norm(e,axis=1)+1e-9;f=np.where(l<rad,rad/l,1.);V=q+e*f[:,None]
            P[k].V[i]=V
def morvath(ac,p):
    c=T;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind']
    hcap(P,G,r,'hair',1.05,lambda b:(-.50 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.72,.56,.0,-.16,-.50])));hcap(P,G,r,'hair',1.12,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.74,.62,.44,.10]))
    for i,h in enumerate(MH):blade(P,G,r,h[0],h[1],h[2],h[3],h[4] if len(h)>4 else 'hair',.36,wv*(.07+.035*sin(i*1.9+p['wt'])),10,(.30,1.0,.95,.58,.0) if len(h)>4 else (.95,1.08,.95,.58,.0))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.006,.034]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f
    P['shirt'].add(*tube([pt[3],pt[4],pt[5],pt[6],ex],[(.18,.13),(.20,.140),(.21,.142),(.18,.122),(.098,.088)],fw,28,False));P['shirt'].add(*tube([ex-CM@A([0,0,.012]),G['nk']+CM@A([0,.008,-.004])],[(.098,.090),(.080,.078)],fw,22,False))
    # war-coat: body
    CPb=[L(0,.55),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6]+CM@A([0,0,.004]),ex+CM@A([0,0,-.004])];cr=A([(.166,.128),(.168,.130),(.186,.144),(.212,.160),(.230,.168),(.232,.164),(.196,.136),(.112,.098)]);op=A([.0,.0,.0,.04,.20,.42,.56,.78])+.004
    P['coat'].add(*shell(CPb,cr,-PI/2+op-2*PI,-PI/2-op,.014,fw,44));sf=Surf(CPb,cr,fw)
    # wide lapels folded back, bronze edged; closing line runs across to his right
    for s in(1,-1):
        X=[sf.at(t,-PI/2+s*a,.020) for t,a in((2.75,.02 if s>0 else .10),(4.0,.20),(5.0,.40),(5.75,.56),(6.05,.98),(5.15,1.02),(4.75,.80),(3.9,.62))];k=len(X);V=[x for x,_ in X]+[x-n*.024 for x,n in X];V[:k]=[x+n*(.010 if s>0 else .004) for x,n in X];cn=A(V[:k]).mean(0)+X[2][1]*.004
        P['lapel'].add(A(V+[cn]),[(i,(i+1)%k,2*k) for i in range(k)]+[((i+1)%k,i,k+i,k+(i+1)%k) for i in range(k)]);E_=[]
        for i in range(k):a_,b_=V[i],V[(i+1)%k];E_+=[a_*.96+b_*.04,a_*.5+b_*.5,a_*.04+b_*.96]
        P['trimb'].add(*tube(E_+[E_[0]],[.0070]*(len(E_)+1),fw,6))
    strip(P,'trimb',sf,[(2.75,-PI/2+.10),(1.6,-PI/2+.26),(.2,-PI/2+.32)],.0062,.006)
    for t,a in((2.3,.02),(1.4,.10)):x,n=sf.at(t,-PI/2+a,.004);P['trimb'].add(*sphere(x,(.010,)*3,CM,6,8))
    strip(P,'lin',sf,[(5.1,-PI/2+1.9),(4.7,PI/2),(5.1,-PI/2-1.9+2*PI)],.0020,.003);strip(P,'lin',sf,[(4.7,PI/2),(1.2,PI/2)],.0020,.003)
    collar(P,'coat','colin','trimb',ex,CM,(.106,.094),(.190,.130),.128,2.25,.045,.014,.035)
    # sash with a hanging tail
    ss=Surf([L(0,-.25),L(0,.1),L(0,.45),L(0,.85),L(1,.2)],[(.176,.138),(.180,.142),(.178,.140),(.176,.138),(.174,.136)],fw);P['sash'].add(*tube([L(0,-.15),L(0,-.05),L(0,.45),L(0,.95),L(1,.08)],[(.170,.132),(.180,.142),(.178,.140),(.177,.139),(.168,.130)],fw,30,False))
    for t0,t1,k_ in((.3,2.4,'sash2'),(2.8,1.2,'sash2'),(1.6,3.3,'sash2')):strip(P,k_,ss,[(t0,-PI),(t0*.7+t1*.3,-PI/2-.5),(t1,-.1),(t0*.4+t1*.6,PI/2),(t0,PI)],.0030,.004)
    k0,n0=ss.at(1.6,-PI/2-.42,.012);P['sash'].add(*sphere(k0,(.034,.020,.040),hx,8,12));tail=[k0,k0+hx@A([.012,-.03,-.12])+wv*.12,k0+hx@A([.020,-.035,-.27])+wv*.42,k0+hx@A([.024,-.030,-.40])+wv*.8];V=[]
    P['sash'].add(*tube(tail,[(.034,.008),(.042,.008),(.045,.008),(.043,.007)],hx@A([0,-1.,0]),8,False,.9));k1=[a+hx@A([.030+.010*i,.012,.035*i]) for i,a in enumerate(tail)];P['sash2'].add(*tube(k1,[(.026,.007),(.032,.007),(.034,.007),(.030,.006)],hx@A([0,-1.,0]),8,False,.9))
    # coat skirt: open in front, split at the back, bronze hem
    KP=[L(0,.1),pt[0]+hx@A([0,.0,-.08])+wv*.05,pt[0]+hx@A([0,.01,-.19])+wv*.22,pt[0]+hx@A([0,.02,-.32])+wv*.48,pt[0]+hx@A([0,.03,-.430])+wv*.75];kr=A([(.180,.142),(.236,.194),(.278,.238),(.312,.272),(.340,.298)]);kf=Surf(KP,kr,fw)
    for s in(1,-1):
        a0=A([.10,.22,.36,.46,.52]);a1=A([PI-.004,PI-.004,PI-.06,PI-.16,PI-.24]);n0={k:len(P[k].V) for k in('coat','lin','trimb')};lo=(-PI/2+a0) if s>0 else(-PI/2-a1);hi=(-PI/2+a1) if s>0 else(-PI/2-a0);P['coat'].add(*shell(KP,kr,lo,hi,.012,fw,24));P['lin'].add(*shell(KP,kr-.0145,lo,hi,.003,fw,24))
        an=lambda a:-PI/2+s*a;strip(P,'trimb',kf,[(0,an(.10)),(1,an(.22)),(2,an(.36)),(3,an(.46)),(4,an(.52))],.0095,.006,.001,3);strip(P,'trimb',kf,[(3.93,an(.52)),(3.93,an(1.2)),(3.93,an(2.0)),(3.93,an(PI-.24))],.0095,.006,.001,5);strip(P,'trimb',kf,[(4,an(PI-.24)),(3,an(PI-.16)),(2,an(PI-.06))],.0085,.006,.001,3);sg_=[(G[L_]['hj'],G[L_]['kn']) for L_ in'LR'];pushout(P,('coat',),n0,sg_,.122);pushout(P,('lin',),n0,sg_,.112);pushout(P,('trimb',),n0,sg_,.126)
    P['coat'].add(*tube([L(0,.0)+hx@A([-.02,-.128,0]),pt[0]+hx@A([-.035,-.170,-.09])+wv*.05,pt[0]+hx@A([-.055,-.200,-.20])+wv*.2],[(.050,.006),(.044,.006),(.010,.005)],hx@A([0,-1.,0]),6,False))
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],17,.24);n=len(q);u=np.linspace(0,1,n);mr=np.interp(u,[0,.10,.20,.36,.47,.54,.64,.80,1],[.088,.098,.092,.086,.070,.066,.072,.056,.044]);mr2=np.interp(u,[0,.10,.20,.36,.47,.54,.64,.80,1],[.084,.092,.086,.074,.064,.062,.064,.050,.042]);P['skin'].add(*tube(q,np.stack([mr2,mr],1),CM@A([s*1.,.2,0]),22));asf=Surf(q,np.stack([mr2,mr],1),CM@A([s*1.,.2,0]))
        # ragged black arm-hole
        for i in range(11):a=2*PI*i/11;b=g['sh']+CM@A([s*.012,cos(a)*.092,sin(a)*.100]);tp=b+CM@A([s*(.018+.020*(i%2)),cos(a)*.026,sin(a)*.022]);P['torn'].add(*tube([b-CM@A([s*.05,0,0]),b,tp],[(.036,.012),(.034,.010),(.004,.004)],CM@A([0,cos(a),sin(a)]),6,False))
        d=nz(g['h']-g['el']);wr=q[-7:];P['wrap'].add(*tube([g['h']-d*.150,g['h']-d*.03],[.064,.053],fw,14,False))
        for k in range(4):e=g['h']-d*(.135-.032*k);P['glove'].add(*tube([e-d*.007,e+d*.007],[.067-.0035*k]*2,fw,14,False))
        o=nz(CM@A([s*1.,-.12,0])-d*((CM@A([s*1.,-.12,0]))@d));xx=np.cross(-d,o)*1.;ce=g['h']-d*.088+o*.050
        plate(P,'brac',ce,xx,-d,[(-.036,-.082),(.036,-.082),(.056,-.03),(.052,.050),(.0,.100),(-.052,.050),(-.056,-.03)],.024,5.,'bracg',.0075,0,.010)
        bare=Ls=='R';hand(P['skin' if bare else 'glove'],g['h']+g['f']*.028,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L',None if bare else P['skin'])
        if bare:
            for L_ in([(3.0,.9),(4.6,1.5),(5.6,1.1)],[(4.2,2.0),(4.6,1.5)],[(5.6,1.1),(6.8,1.8),(7.6,1.4)],[(8.4,.7),(9.6,1.5),(10.4,1.2)],[(9.6,1.5),(10.2,2.1)],[(2.6,2.3),(4.0,2.7),(5.0,2.3)]):strip(P,'scar',asf,L_,.0036,.003,.001,3)
            k=g['h']+g['f']*.03;P['scar'].add(*tube([k-g['n']*.052*1.0+d*(-.03),k-g['n']*.053+d*.01],[.0035]*2,fw,5))
        else:
            # forged gold pauldron: high fin, dome, two lames
            up=nz(CM@A([.42,0,.92]));out=nz(CM@A([1.,0,.05]));fr=CM@A([0,-1.,0]);b=g['sh']+CM@A([.022,0,.030]);sv=CM@A([0,1.,0])
            z_=CM@A([0,0,1.]);x_=CM@A([1.,0,0]);cc=b+x_*.018+z_*.012;v,f_=sphere(A([0,0,0]),(.118,.122,.108),np.eye(3),7,12);P['gold2'].add(v@A([x_,sv,z_])+cc,f_)
            for k in range(3):bb=cc+x_*(.052+.016*k)-z_*(.050+.052*k);P['gold2'].add(*tube([bb+z_*.040-x_*.010,bb-z_*.022+x_*.006],[(.120-.010*k,.074),(.128-.010*k,.082)],sv,12,False));P['goldt'].add(*tube([bb-z_*.018+x_*.006,bb-z_*.030+x_*.008],[(.131-.010*k,.085)]*2,sv,12,False))
            fc=cc-x_*.058+z_*.060;plate(P,'gold2',fc,sv,nz(z_-x_*.12),[(-.112,-.05),(.105,-.05),(.112,.030),(.060,.075),(-.030,.150),(-.095,.060)],.024,2.,'goldt',.0065,0,.008)
            for w_,h_,pn in((.040,.016,'goldt'),(.026,.026,'gold2')):P['%s'%pn].add(*tube([cc+fr*.095-x_*.012+z_*.004,cc+fr*(.112+h_)-x_*.012+z_*.004],[w_,w_*.9],z_,14,False))
            e=q[4];P['torn'].add(*tube([q[4],q[5]],[.090,.086],fw,16,False))
        an_=g['an'];u_=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);shoe(P['boot'],P['strap'],g['sole'],f,uu,c['fs'])
        P['boot'].add(*tube([an_-u_*.03,an_+u_*.06,an_+u_*.19,an_+u_*.285,an_+u_*.300],[.062,.064,.078,.086,.080],G['RT']@A([0,-1.,0]),18,False));kf_=nz(G['RT']@A([0,-1.,0])-u_*((G['RT']@A([0,-1.,0]))@u_));xs=np.cross(u_,kf_)
        plate(P,'bootp',an_+u_*.175+kf_*.068,xs,u_,[(-.030,-.125),(.030,-.125),(.052,.02),(.066,.120),(.0,.088),(-.066,.120),(-.052,.02)],.020,4.,None,.006,0,.014);plate(P,'bootp',g['sole']+f*.090*c['fs']+uu*.088*c['fs'],xs,nz(f*.9-uu*.35),[(-.050,-.05),(.050,-.05),(.046,.045),(-.046,.045)],.014,5.,None,0,0,.006)
        for z in(.075,.235):e=an_+u_*z;P['strap'].add(*tube([e-u_*.012,e+u_*.012],[.073+.05*z*1.0]*2,G['RT']@A([0,-1.,0]),16,False))
        pp=curve3(g['hj'],g['kn'],an_+u_*.27,15,.28);P['pants'].add(*tube(pp,np.interp(np.linspace(0,1,15),[0,.2,.5,.72,.90,1],[.098,.100,.094,.110,.112,.080]),G['RT']@A([0,-1.,0]),22))
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.05,.02,-.03,-.07,-.105,-.120)],[(.150,.116),(.156,.120),(.160,.122),(.140,.108),(.09,.075),(.02,.02)],fw,26,False))
    return G,ac.end()
# ---------------------------------------------------------------- THE ARCHON TITAN
B=dict(name='titan',hipz=1.02,th=.47,sh=.45,torso=.66,neck=.085,nw=1.35,ua=.335,fa=.31,shx=.335,hx=.140,head=.125,hs=1.45,fs=1.62)
BM_=dict(neck='tframe',frameF='tframe',body='tframe',plateA='alab',plateB='alab2',halo='halog',visf='tframe2',vis='visg',blade='tframe2',bladeg='halog',banner='bannerc',beltl='wrapb',hand='tframe',fing='alab2')
def oct_(w,h,c_=.3):return [(-w,-h*(1-c_)),(-w*(1-c_),-h),(w*(1-c_),-h),(w,-h*(1-c_)),(w,h*(1-c_)),(w*(1-c_),h),(-w*(1-c_),h),(-w,h*(1-c_))]
def titan(ac,p):
    c=B;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];wv=p['wind'];H=G['HM'];ho=lambda v:G['hc']+H@(A(v,float)*r);ff=H@A([0,-1.,0])
    # helmet
    P['frameF'].add(*tube([ho((0,.05,-.8)),ho((0,-.04,-.35)),ho((0,0,.2)),ho((0,.05,.75)),ho((0,.10,1.05))],[(r*.42,r*.50),(r*.62,r*.72),(r*.70,r*.80),(r*.58,r*.70),(r*.22,r*.30)],H@A([0,1.,0]),14))
    P['plateA'].add(*tube([ho((0,.32,.30)),ho((0,.26,.85)),ho((0,.12,1.20))],[(r*.80,r*.64),(r*.70,r*.66),(r*.24,r*.36)],H@A([0,1.,0]),12))
    for s in(1,-1):
        plate(P,'plateA',ho((s*.60,-.30,-.28)),H@A([s*.35*1,-1.,0]) if s>0 else H@A([.35,1.,0]),H@A([0,0,1.]),[(x*r,z*r) for x,z in((-.50,-.55),(.10,-.92),(.42,-.55),(.34,-.02),(.42,.42),(-.10,.78),(-.55,.40))],r*.16,0,None,.006,0,r*.06)
        plate(P,'halo',ho((s*.80,.16,.55)),H@A([0,-s*1.,0]),H@A([s*.18,.30,1.]),[(x*r,z*r) for x,z in((-.26,-.40),(.26,-.40),(.18,.35),(.04,1.25),(-.16,.30))],r*.12,0,None,.005,0,r*.05)
    P['plateA'].add(*tube([ho((0,-.60,-.62)),ho((0,-.70,-1.0))],[(r*.34,r*.16),(r*.16,r*.10)],ff,8,False))
    vk=max(.04,p['vis']);vz=-.02;plate(P,'visf',ho((0,-.70,.10)),H@A([1.,0,0]),H@A([0,0,1.]),[(x*r,z*r) for x,z in((-.30,-.62),(0,-.95),(.30,-.62),(.34,-.10),(.46,.24),(.30,.80),(0,.98),(-.30,.80),(-.46,.24),(-.34,-.10))],r*.10,.6/r*.25,None,.004,0,r*.05)
    plate(P,'vis',ho((0,-.84,.10)),H@A([1.,0,0]),H@A([0,0,1.]),[(x*r*(.25+.75*vk),z*r) for x,z in((0,-.88),(.055,-.22),(.26,0),(.055,.22),(0,.88),(-.055,.22),(-.26,0),(-.055,-.22))],r*.05,0,None,.004,0,r*.02)
    # halo behind the head
    hc=G['hc']+G['CM']@A([0,.20,.0]);HM_=G['CM']@RY(p['glow']);R0=.395;MH_=HM_@RX(PI/2);P['halo'].add(*ring(hc,R0,.0135,MH_,56,8));P['halo'].add(*ring(hc,R0*.80,.0100,MH_,56,8))
    for i in range(8):
        a=PI/2+i*PI/4;d=HM_@A([cos(a),0,sin(a)]);t_=HM_@A([-sin(a),0,cos(a)]);y=HM_@A([0,-1.,0]);l_=.150 if i%2==0 else .085;w_=.034 if i%2==0 else .030;m=hc+d*R0;V=[m+d*l_,m+t_*w_,m-d*l_*.72,m-t_*w_,m+y*.020,m-y*.020];P['halo'].add(A(V),[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)])
    # torso
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];hx=G['HMx'];fw=CM@A([0,1.,0]);ex=G['ch']+CM@A([0,0,.05]);P['body'].add(*tube([pt[0],pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex],[(.150,.118),(.158,.124),(.180,.136),(.215,.155),(.245,.168),(.262,.170),(.235,.140),(.105,.095)],fw,20,False));P['neck'].add(*tube([ex,G['hc']+H@A([0,.0,-r*.5])],[(.092,.088),(.075,.075)],fw,14,False))
    f3=lambda i,x,y,z:pt[i]+S[i][1]@A([x,y,z])
    for s in(1,-1):
        M=S[5][1]@RZ(s*.34);plate(P,'plateA',f3(5,s*.118,-.150,-.052),M@A([1.,0,0]),M@A([0,0,1.]),[(x*s if s>0 else -x*1.,z) for x,z in((-.112,-.075),(.02,-.112),(.108,-.050),(.128,.045),(.085,.105),(-.108,.095))][::1] if s>0 else [(-x,z) for x,z in((-.112,-.075),(.02,-.112),(.108,-.050),(.128,.045),(.085,.105),(-.108,.095))][::-1],.050,1.6,None,.005,1.2,.022)
        M=S[3][1]@RZ(s*.75);plate(P,'plateA',f3(3,s*.150,-.105,-.02),M@A([1.,0,0]),M@A([0,0,1.]),[(-.070,-.02),(-.02,-.085),(.060,-.045),(.070,.060),(-.06,.075)],.034,2.,None,.005,0,.014)
        for j in range(2):M=S[1][1];plate(P,'frameF',f3(1+j,s*.052,-.120-.012*j,.02),M@A([1.,0,0]),M@A([0,0,1.]),oct_(.044,.040),.026,2.,None,.004,0,.010)
        plate(P,'plateA',f3(6,s*.115,-.075,.035),nz(CM@A([1.,s*.25,-s*.35])),CM@A([0,-.4,1.]),oct_(.095,.045),.040,1.,None,.005,0,.014)
        plate(P,'plateB',f3(5,s*.110,.140,-.02),CM@A([-1.,0,0]),CM@A([0,0,1.]),oct_(.110,.130),.045,1.4,None,.005,0,.018)
        # waist guards
        M=hx@RZ(s*.95);sw_=0;plate(P,'plateA',pt[0]+hx@A([s*.150,-.095,-.09]),M@A([1.,0,0]),M@A([0,0,1.]),[(-.055,-.13),(.030,-.155),(.070,-.02),(.052,.090),(-.045,.095),(-.065,0)],.026,1.8,None,.005,0,.014)
    M=S[3][1];plate(P,'plateB',f3(3,0,-.150,.03),M@A([1.,0,0]),M@A([0,0,1.]),[(-.085,.045),(-.030,-.040),(0,-.075),(.030,-.040),(.085,.045)],.030,2.,None,.004,0,.012)
    P['beltl'].add(*tube([pt[0]+hx@A([0,0,.005]),pt[0]+hx@A([0,0,.062])],[(.172,.138)]*2,fw,20,False));plate(P,'plateA',pt[0]+hx@A([0,-.140,.030]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.050,.0),(0,-.062),(.050,.0),(.036,.044),(-.036,.044)],.024,0,None,.004,0,.014)
    for sg,ln in((-1,.52),(1,.46)):
        n,m=8,11;V=[]
        for o in(0,.008):
            for i in range(n):
                q_=i/(n-1)
                for j in range(m):x=(2*j/(m-1)-1);rg=(.14*((j*5)%4)/3+.10*abs(x))*(q_>.99);V.append(pt[0]+hx@A([x*(.072+.018*q_),sg*(.140+.045*q_+.018*q_*sin(j*1.3+p['wt']*.3)+o),-.01-(ln*(q_-rg))])+wv*q_**1.6*.8)
        ix=lambda o,i,j:(o*n+i)*m+j;F=[]
        for i in range(n-1):
            for j in range(m-1):F+=[(ix(0,i,j),ix(0,i,j+1),ix(0,i+1,j+1),ix(0,i+1,j)),(ix(1,i,j),ix(1,i+1,j),ix(1,i+1,j+1),ix(1,i,j+1))]
        P['banner'].V.append(A(V))
        if not P['banner'].done:P['banner'].F+=[tuple(x+P['banner'].n for x in f) for f in F]
        P['banner'].n+=len(V)
    P['body'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.02,-.03,-.08,-.12,-.14)],[(.165,.128),(.170,.132),(.140,.112),(.085,.075),(.02,.02)],fw,20,False))
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],13,.24);P['body'].add(*tube(q,np.interp(np.linspace(0,1,13),[0,.3,.5,.62,1],[.098,.096,.074,.076,.052]),fw,16));d=nz(g['h']-g['el'])
        # big faceted shoulder
        U=nz(CM@A([s*.55,0,.84]));b=g['sh']+CM@A([s*.040,0,.010]);sv=CM@A([0,1.,0]);dn=nz(CM@A([s*.35,0,-1.]))
        P['plateA'].add(*tube([b-CM@A([s*.085,0,-.085]),b+CM@A([-s*.02,0,.085]),b+CM@A([s*.060,0,.035]),b+CM@A([s*.105,0,-.060]),b+CM@A([s*.118,0,-.130])],[(.070,.026),(.118,.066),(.134,.080),(.134,.066),(.118,.036)],sv,12,False));P['frameF'].add(*tube([b+CM@A([-s*.02,-.115,-.030]),b+CM@A([-s*.02,-.148,-.030])],[.036,.034],CM@A([0,0,1.]),12,False));P['frameF'].add(*tube([b+CM@A([-s*.02,.115,-.030]),b+CM@A([-s*.02,.148,-.030])],[.036,.034],CM@A([0,0,1.]),12,False))
        P['plateA'].add(*tube([g['h']-d*.265,g['h']-d*.215,g['h']-d*.115,g['h']-d*.035,g['h']-d*.022],[(.070,.070),(.098,.094),(.090,.084),(.072,.068),(.060,.056)],fw,8,False));o=nz(CM@A([s*1.,0,0])-d*(CM@A([s*1.,0,0])@d));plate(P,'plateB',g['h']-d*.17+o*.070,np.cross(-d,o),-d,[(-.036,-.11),(.036,-.11),(.050,.02),(.010,.180),(-.044,.06)],.030,3.,None,.005,0,.014)
        hand(P['hand'],g['h']+g['f']*.030,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L',P['fing'])
        if Ls=='R' and p['bld']>0:   # gauntlet blade along the forearm
            fn_=nz(G['CM']@A([0,-1.,.25])-d*(G['CM']@A([0,-1.,.25])@d));bx=np.cross(d,fn_);bo=g['h']-d*.17+o*.120+fn_*.085;L_=.30+.62*p['bld'];pl=[(-.045,-.10),(.055,-.10),(.078,.02),(.056,.10),(.066,L_*.60),(.036,L_*.86),(.0,L_+.10),(-.036,L_*.80),(-.052,L_*.55),(-.044,.12),(-.066,.03)];plate(P,'bladeg',bo,bx,d,pl,.026,0,None,.004,0,.003);plate(P,'blade',bo-np.cross(bx,d)*.007,bx,d,[(x*.60,z*.90+.004) for x,z in pl],.040,0,None,.004,0,.003);plate(P,'vis',bo-o*.0+np.cross(bx,d)*.040,bx,d,[(0,-.04),(.018,.03),(0,.12),(-.018,.03)],.006,0,None,.003,0,.004)
        an_=g['an'];u=nz(g['kn']-an_);ft=G['RT']@A([0,-1.,0]);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];pp=curve3(g['hj'],g['kn'],an_,13,.26);P['body'].add(*tube(pp,np.interp(np.linspace(0,1,13),[0,.3,.5,.65,1],[.100,.096,.076,.080,.056]),ft,16))
        td=nz(g['kn']-g['hj']);P['plateA'].add(*tube([g['hj']+td*.10,g['hj']+td*.16,g['hj']+td*.30,g['hj']+td*.375],[(.104,.104),(.134,.130),(.126,.122),(.110,.106)],ft,8,False));P['plateA'].add(*tube([an_+u*.02,an_+u*.07,an_+u*.24,an_+u*.33,an_+u*.355],[(.066,.066),(.076,.078),(.106,.104),(.100,.098),(.080,.078)],ft,8,False))
        kd=nz(ft-u*(ft@u));plate(P,'plateB',g['kn']+kd*.070,np.cross(u,kd),u,[(-.058,-.03),(-.032,-.10),(.032,-.10),(.058,-.03),(.046,.075),(-.046,.075)],.036,4.,None,.005,2.,.018);plate(P,'plateA',an_+u*.19+kd*.090,np.cross(u,kd),u,[(-.040,-.12),(.040,-.12),(.055,.05),(.0,.11),(-.055,.05)],.022,3.,None,.005,0,.014)
        P['plateA'].add(*tube([so-f*.075*fs+uu*.045*fs,so+f*.02*fs+uu*.060*fs,so+f*.10*fs+uu*.046*fs,so+f*.155*fs+uu*.030*fs],[(.052*fs,.044*fs),(.060*fs,.052*fs),(.062*fs,.040*fs),(.044*fs,.024*fs)],uu,8,False));P['frameF'].add(*tube([an_-u*.02,an_+u*.05],[.070,.066],ft,10,False));P['plateB'].add(*tube([so+f*.085*fs+uu*.062*fs,so+f*.12*fs+uu*.055*fs],[(.066*fs,.034*fs)]*2,uu,8,False))
    k=p['scl'];o=ac.end();R=p['root']
    if k!=1:o={a:(v-R)*k+R for a,v in o.items()};G['hc']=(G['hc']-R)*k+R;G['halo']=(hc-R)*k+R
    else:G['halo']=hc
    return G,o

# ================================================================ RENJI
def panel(P,part,sf,rows,o=.016,th=.022,trim=None,tw=.006,k=9,sub=3,up=(0,1,0)):   # rows: (t,a0,a1) from bottom to top
    T_=np.interp(np.linspace(0,len(rows)-1,(len(rows)-1)*sub+1),range(len(rows)),[q[0] for q in rows]);A0=np.interp(np.linspace(0,len(rows)-1,len(T_)),range(len(rows)),[q[1] for q in rows]);A1=np.interp(np.linspace(0,len(rows)-1,len(T_)),range(len(rows)),[q[2] for q in rows]);n=len(T_);O=[];I_=[]
    for t,a,b in zip(T_,A0,A1):
        for q in np.linspace(0,1,k):x,nn=sf.at(t,a+(b-a)*q,o);O.append(x);I_.append(x-nn*th)
    ix=lambda s_,i,j:s_*n*k+i*k+j;F=[]
    for i in range(n-1):
        for j in range(k-1):F+=[(ix(0,i,j),ix(0,i,j+1),ix(0,i+1,j+1),ix(0,i+1,j)),(ix(1,i,j),ix(1,i+1,j),ix(1,i+1,j+1),ix(1,i,j+1))]
        F+=[(ix(0,i,0),ix(0,i+1,0),ix(1,i+1,0),ix(1,i,0)),(ix(0,i,k-1),ix(1,i,k-1),ix(1,i+1,k-1),ix(0,i+1,k-1))]
    for j in range(k-1):F+=[(ix(0,0,j),ix(1,0,j),ix(1,0,j+1),ix(0,0,j+1)),(ix(0,n-1,j),ix(0,n-1,j+1),ix(1,n-1,j+1),ix(1,n-1,j))]
    P[part].add(A(O+I_),F)
    if trim:g=A(O).reshape(n,k,3);E_=list(g[:,0])+list(g[-1,1:-1])+list(g[::-1,-1])+list(g[0,1:-1][::-1]);P[trim].add(*tube(E_+[E_[0]],[tw]*(len(E_)+1),up,6))
def scoop(V,F,m,C,up,fr,d):   # lower the front of the top ring: neckline
    V=V.copy();e=V[-m:]-C
    for i in range(m):q=nz(e[i]);V[len(V)-m+i]-=up*d*max(0,q@fr)**1.5
    return V,F
CKN=(1.25,1.02,.74,.40,.0)
def crown(seed,sw=(-.10,-.06),k=1.):   # sharp spikes rooted inside the hair: a low ring that flicks outwards, a higher ring, three on top
    q=np.random.RandomState(seed);L=[]
    for n,rt,zt,w,ph,lift in((9,1.17,.92,.33,.25,.20),(7,.86,1.33,.34,.6,.10)):
        for i in range(n):
            a=2*PI*(i+ph+.30*q.uniform(-1,1))/n;c_,s_=cos(a),sin(a);e=q.uniform(.90,1.10);b=A([c_*.22,s_*.22-.02,.55]);t=A([c_*rt*e+sw[0]*1.6,s_*rt*e*.90+sw[1],zt+q.uniform(-.10,.10)]);m=(b+t)/2+A([c_*.10,s_*.10,lift]);L.append((tuple(b),tuple(m),tuple(t),w*k,'hair',CKN))
    for b,t,w in(((.0,-.10,.6),(.12,-.34,1.54),.36),((-.14,.04,.6),(-.34,-.02,1.52),.36),((.12,.14,.6),(.36,.22,1.46),.36)):b,t=A(b),A(t);L.append((tuple(b),tuple((b+t)/2+A([-.05*np.sign(t[0]),0,.06])),tuple(t),w,'hair',CKN))
    return L
def yoke(P,part,G,CM,y=.092):   # sloping cloth from the neck to the shoulder
    for s in(1,-1):
        g=G['L' if s>0 else 'R'];a=G['ch']+CM@A([s*.050,.004,.006]);b=g['sh']+CM@A([-s*.014,.006,.030]);P[part].add(*tube([a,(a+b)/2+CM@A([0,0,.006]),b],[(.040,y*.70),(.047,y*.86),(.050,y*.80)],CM@A([0,1.,0]),16,False))
def shoe2(up,so,c,f,u,s,k=1.):   # slimmer sneaker or boot foot
    f=nz(f);u=nz(u-f*np.dot(u,f));L=[-.078,-.05,0,.05,.10,.145,.176];H=[.046,.052,.052,.046,.039,.033,.022];W=[.036,.044,.045,.049,.054,.050,.032]
    P=[c+f*x*s+u*(.026+h)*s for x,h in zip(L,H)];up.add(*tube(P,[(w*s*k,h*s*1.02) for w,h in zip(W,H)],u,16,True,.12));P=[c+f*x*1.02*s+u*.017*s for x in L];so.add(*tube(P,[(w*1.13*s*k,.0165*s) for w in W],u,16,True,.5))
D0.update(cufL=1.,cufR=1.)
def cuffgeo(o,ax,up,s=1.):   # chunky orange cuff around the axis ax, clasp on the side "up"
    ax=nz(ax);up=nz(A(up,float)-ax*(A(up,float)@ax));x=np.cross(ax,up);w=.046*s;R_=.064*s;L=[]
    L.append(('cuffo',)+tube([o-ax*w,o-ax*(w-.008*s),o+ax*(w-.008*s),o+ax*w],[R_*.90,R_,R_,R_*.90],up,14,False,.35))
    for q in(-1,1):L.append(('cuffk',)+tube([o+ax*q*(w-.002),o+ax*q*(w+.010*s)],[R_*.86,R_*.82],up,14,False,.35))
    def box(c,a,b,d):
        V=[c+x*sx*a+ax*sy*b+up*sz*d for sz in(-1,1) for sy in(-1,1) for sx in(-1,1)];return A(V),[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
    L.append(('cuffk',)+box(o+up*R_*.99,.036*s,.024*s,.011*s));L.append(('cuffm',)+box(o+up*(R_*.99+.011*s),.015*s,.013*s,.005*s))
    for q in(-1,1):L.append(('cuffk',)+box(o+x*q*R_*.99-up*.002,.008*s,.030*s,.024*s))
    return L
RJ=dict(name='renji',hipz=.88,th=.40,sh=.385,torso=.535,neck=.098,nw=.98,ua=.270,fa=.250,shx=.192,hx=.088,head=.140,hs=.96,fs=1.24)
RM=dict(head='rface',skin='skint',neck='skint',hair='rhair',under='rhair',streak='streakg',shirt='rtank',jack='rvest',jin='rtrim',trimj='rtrim',green='rgreen',wrap='rwrap',gwrap2='rwrap2',glove='rglove',fing='skint',pants='rpant',pock='rpant2',belt='rbelt',buck='rgreen',shoe='rvest',shoeb='rgreen',cuffp='rwrap',crease='rpant2',cuffo='cuffo',cuffk='cuffk',cuffm='cuffs_')
RH=[((.03,-.50,1.00),(-.26,-.94,.90),(-.10,-.80,.08),.150),((-.02,-.46,1.04),(-.54,-.98,.86),(-.42,-.80,-.20),.200),((-.10,-.38,1.07),(-.80,-.84,.88),(-.80,-.66,-.02),.215),((-.16,-.24,1.09),(-.98,-.56,.92),(-1.10,-.46,.14),.215),((-.18,-.06,1.10),(-1.00,-.22,1.06),(-1.28,-.14,.44),.205),
 ((.03,-.50,1.02),(.26,-.94,1.00),(.36,-.80,.22),.180),((.08,-.44,1.07),(.60,-.84,1.02),(.74,-.68,.10),.215),((.12,-.30,1.10),(.86,-.54,1.04),(1.06,-.44,.20),.210),((.12,-.10,1.12),(.92,-.22,1.10),(1.26,-.12,.52),.200)]+crown(4)
RH+=[((x*.35,.16,1.10),(x*.94,.82+.22*(1-x*x),1.04),(x*1.00+.03,.68+.40*(1-x*x),.10-.16*(i%2)),.290) for i,x in enumerate(np.linspace(-.95,.95,8))]
RH+=[((x*.5,.40,.7),(x*.78,.82+.1*(1-x*x),.30),(x*.70,.58+.22*(1-x*x),-.34),.250) for x in np.linspace(-.9,.9,5)]
RH+=[((s*.30,.0,1.10),(s*.96,.12,1.0),(s*.88,.22,.20),.22) for s in(-1,1)]
def bareArm(P,g,s,CM,hand_,k=1.):
    q=curve3(g['sh'],g['el'],hand_,17,.24);u=np.linspace(0,1,17);a=np.interp(u,[0,.10,.20,.36,.47,.54,.64,.80,1],[.066,.076,.072,.066,.052,.049,.055,.044,.034])*k;b=np.interp(u,[0,.10,.20,.36,.47,.54,.64,.80,1],[.062,.070,.068,.056,.048,.046,.049,.039,.032])*k
    P['skin'].add(*tube(q,np.stack([b,a],1),CM@A([s*1.,.2,0]),20));return q
def renji(ac,p):
    c=RJ;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind']
    hcap(P,G,r,'under',1.05,lambda b:(-.46 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.78,.60,.08,-.10,-.46])));hcap(P,G,r,'hair',1.17,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.72,.62,.44,.14]))
    for i,h in enumerate(RH):blade(P,G,r,h[0],h[1],h[2],h[3],'hair',.36 if len(h)<6 else .52,wv*(.075+.04*sin(i*2.1+p['wt'])),10,h[5] if len(h)>5 else (.95,1.08,.95,.58,.0))
    h=RH[1];z_=lambda v,d:tuple(A(v)+A(d));blade(P,G,r,z_(h[0],(-.05,-.05,.03)),z_(h[1],(-.05,-.075,.02)),z_(h[2],(-.045,-.075,.10)),.085,'streak',.40,wv*(.075+.04*sin(2.1+p['wt'])))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.028]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f
    # tank top with a scoop neck: skin shows above it
    P['skin'].add(*tube([pt[4],pt[5],pt[6],ex],[(.136,.099),(.146,.101),(.118,.066),(.064,.056)],fw,30,False))
    v_,f_=tube([L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],L(5,.95)],[(.120,.090),(.117,.088),(.121,.091),(.131,.100),(.142,.108),(.151,.109),(.136,.086)],fw,30,False);P['shirt'].add(*scoop(v_,f_,30,L(5,.95),CM@A([0,0,1.]),CM@A([0,-1.,0]),.085))
    ts=Surf([pt[2],pt[3],pt[4],pt[5]],[(.121,.091),(.131,.100),(.142,.108),(.151,.109)],fw)
    for a in(-.42,.42):strip(P,'crease',ts,[(2.0,-PI/2+a),(1.0,-PI/2+a*.7),(.0,-PI/2+a*.75)],[.0008]*3+[.0026]*5+[.0008]*3,.002)
    # cropped sleeveless vest
    yoke(P,'jack',G,CM)
    JP=[L(1,.45),L(1,.85),pt[2],L(2,.9),L(3,.85),L(4,.8),L(5,.7),pt[6]+CM@A([0,0,.012]),ex+CM@A([0,0,-.002])];jr=A([(.158,.122),(.164,.128),(.176,.140),(.184,.146),(.188,.150),(.188,.148),(.176,.132),(.136,.104),(.092,.082)]);op=A([.52,.52,.52,.52,.50,.50,.50,.54,.62])
    P['jack'].add(*shell(JP,jr,-PI/2+op-2*PI,-PI/2-op,.014,fw,40));P['jin'].add(*shell(JP,jr-.0165,-PI/2+op-2*PI,-PI/2-op,.004,fw,40));sf=Surf(JP,jr,fw)
    for s in(1,-1):
        an=lambda a:-PI/2+s*a;ed=[sf.at(t,an(np.interp(t,range(9),op)),.001)[0] for t in np.linspace(0,7.6,12)];P['trimj'].add(*tube(ed,[.0068]*12,fw,6))
        strip(P,'green',sf,[(4.15,an(.56)),(4.75,an(.98)),(5.3,an(1.08)),(6.35,an(1.12))],.0125,.004);strip(P,'green',sf,[(5.05,an(.80)),(6.15,an(.84))],.0105,.004);strip(P,'green',sf,[(5.0,an(PI-.62)),(6.35,an(PI-.72))],.0125,.004);strip(P,'green',sf,[(5.3,an(PI-.38)),(6.2,an(PI-.44))],.0085,.004)
        strip(P,'trimj',sf,[(1.0,an(op[0]+.02)),(1.0,an(1.6)),(1.0,an(PI-.05))],.0022,.003);strip(P,'trimj',sf,[(1.9,an(1.20)),(3.1,an(.88))],.0065,.004)
    strip(P,'trimj',sf,[(4.7,-PI/2+2.05),(4.6,PI/2),(4.7,-PI/2-2.05+2*PI)],.0022,.003)
    collar(P,'jack','jin','trimj',ex+CM@A([0,.0,.0]),CM,(.090,.080),(.142,.100),.100,2.22,.026)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);q=bareArm(P,g,s,CM,g['h'])
        # arm-hole edge of the vest
        o_=g['sh']+CM@A([s*.004,0,.004]);ad=nz(g['el']-g['sh']);ah=nz(CM@A([s*1.,0,.12])*1.3+ad*.55);sv=CM@A([0,1.,0]);P['jack'].add(*tube([o_-ah*.075,o_-ah*.034,o_+ah*.004,o_+ah*.012],[(.078,.064),(.083,.080),(.083,.083),(.077,.077)],sv,18,False));P['trimj'].add(*tube([o_+ah*.004,o_+ah*.014],[(.0845,.0845)]*2,sv,18,False))
        # wrist wraps, glove
        P['wrap'].add(*tube([g['h']-d*.135,g['h']-d*.125,g['h']-d*.02],[.0445,.0475,.041],fw,16,False));ws=Surf([g['h']-d*.135,g['h']-d*.02],[(.0478,.0478),(.0415,.0415)],fw)
        for k in range(3):strip(P,'gwrap2',ws,[(.18+.27*k,-PI),(.10+.27*k,0),(.20+.27*k,PI)],.0016,.003,.001,8)
        P['glove'].add(*tube([g['h']-d*.030,g['h']-d*.022,g['h']+d*.012,g['h']+d*.018],[.040,.046,.045,.038],fw,16,False))
        hand(P['glove'],g['h']+g['f']*.032,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L',P['fing'])
        cu=cuffgeo(g['h']-d*.078,d,CM@A([s*.75,-.6,.35]));on=p['cuf'+Ls]>.5
        for part,V,F in cu:P[part].add(V if on else V*0+HID,F)
        # high-tops
        f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];shoe2(P['shoe'],P['shoe'],so,f,uu,fs);an_=g['an'];u=nz(g['kn']-an_);P['shoe'].add(*tube([an_-u*.03-f*.004,an_+u*.012,an_+u*.045],[.053,.054,.053],f,16,False));P['shoeb'].add(*tube([an_+u*.030,an_+u*.054],[.0565,.055],f,16,False))
        for k in range(4):
            y=.142-.027*k;z=np.interp(y,[.05,.10,.145],[.124,.107,.094]);ce=so+f*y*fs+uu*z*fs;x=np.cross(f,uu);P['shoeb'].add(*tube([ce-x*.034-uu*.004,ce+uu*.008+f*.004,ce+x*.034-uu*.004],[.0078]*3,uu,6))
        P['shoeb'].add(*tube([so-f*.080*fs+uu*.045*fs,so-f*.066*fs+uu*.100*fs],[(.030,.020),(.026,.014)],f,10))
        for q_ in(-1,1):
            x=np.cross(f,uu)*q_;P['shoeb'].add(*tube([so-f*.030*fs+uu*.044*fs+x*.050,so+f*.022*fs+uu*.066*fs+x*.053,so+f*.050*fs+uu*.098*fs+x*.038],[(.011,.006),(.016,.006),(.006,.004)],x,8))
        # joggers, gathered, ankle wraps below
        P['cuffp'].add(*tube([an_+u*.040,an_+u*.05,an_+u*.165],[.044,.047,.049],G['RT']@A([0,-1.,0]),16,False))
        for k in range(3):e=an_+u*(.066+.022*k);P['gwrap2'].add(*tube([e-u*.0016,e+u*.0016],[.0492]*2,G['RT']@A([0,-1.,0]),16,False))
        pp=curve3(g['hj'],g['kn'],an_+u*.165,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.46,.60,.80,.93,1],[.094,.093,.081,.085,.098,.088,.052]);bk=G['RT']@A([0,-1.,0]);P['pants'].add(*tube(pp,pr,bk,22))
        ps=Surf(pp,np.stack([pr,pr],1),bk);X=G['RT']@A([s*1.,0,0]);pc,pn=ps.at(4.3,np.arctan2((X+G['RT']@A([0,-.25,0]))@ps.U[4],(X+G['RT']@A([0,-.25,0]))@ps.S[4]),-.004);td=nz(g['kn']-g['hj']);xx=np.cross(-td,pn)
        plate(P,'pock',pc,xx,-td,[(-.046,.060),(.046,.060),(.046,-.074),(-.046,-.074)],.026,2.,None);plate(P,'pock',pc+pn*.020-td*.040,xx,-td,[(-.052,.026),(.052,.026),(.052,-.020),(-.052,-.020)],.014,2.,None)
        for a,t0 in((-.5,11.6),(.7,12.2),(2.4,11.8)):strip(P,'crease',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0036]*4+[.0006]*4,.002)
        for a,t0 in((.0,6.4),(.9,6.0)):strip(P,'crease',ps,[(t0,PI/2+a),(t0+1.1,PI/2+a+.55)],[.0006,.0030,.0036,.0030,.0018,.0006],.002)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.052,.02,-.02,-.055,-.080,-.092)],[(.124,.094),(.134,.102),(.140,.108),(.118,.092),(.075,.062),(.02,.02)],fw,26,False))
    P['belt'].add(*tube([pt[0]+hx@A([0,0,.024]),pt[0]+hx@A([0,0,.060])],[(.139,.108),(.133,.102)],fw,28,False))
    for a in(.55,-.55,1.3,-1.3):
        x,y=sin(a)*.140,-cos(a)*.108;plate(P,'pock',pt[0]+hx@A([x,y,.042]),hx@A([cos(a),sin(a),0]),hx@A([0,0,1.]),[(-.008,-.028),(.008,-.028),(.008,.028),(-.008,.028)],.006)
    plate(P,'buck',pt[0]+hx@A([0,-.106,.042]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.034,-.024),(-.012,-.016),(.012,-.016),(.034,-.024),(.034,.024),(.012,.016),(-.012,.016),(-.034,.024)],.012)
    return G,ac.end()
# ================================================================ KAZEN
KZ=dict(name='kazen',hipz=.90,th=.41,sh=.395,torso=.550,neck=.098,nw=.98,ua=.275,fa=.255,shx=.200,hx=.090,head=.140,hs=.98,fs=1.26)
KZM=dict(head='kface',skin='skint',neck='kteal',hair='khair',under='kunder',shirt='kteal',coat='kblack',lin='kgold',ivory='kivory',gold='kgold',belt='kbelt',belt2='kbelt2',buckg='cuffs_',sleeve='kteal',scap='kblack',brac='kbrac',bstrap='kbrac2',hand='skint',pants='kpant',crease='kboot',boot='kboot',strap='kstrap',can='kcan',can2='kcan2',scuffp='kdust')
KH=[((.10,-.50,1.02),(-.14,-.94,1.02),(-.36,-.80,.36),.190),((.04,-.46,1.05),(-.50,-.98,.92),(-.68,-.74,.10),.215),((-.06,-.38,1.07),(-.84,-.82,.96),(-.98,-.60,.26),.215),((-.14,-.24,1.09),(-.98,-.52,1.00),(-1.16,-.42,.40),.210),((-.18,-.06,1.10),(-1.00,-.18,1.10),(-1.26,-.10,.62),.200),
 ((.10,-.50,1.03),(.34,-.92,1.08),(.56,-.74,.48),.185),((.14,-.42,1.07),(.68,-.76,1.08),(.90,-.58,.36),.210),((.16,-.28,1.10),(.88,-.46,1.10),(1.14,-.34,.46),.205),((.14,-.10,1.12),(.92,-.16,1.14),(1.26,-.06,.70),.195)]+crown(8,(.08,-.06))
KH+=[((x*.35,.16,1.10),(x*.94,.80+.22*(1-x*x),1.06),(x*.98,.66+.40*(1-x*x),.42-.12*(i%2)),.290) for i,x in enumerate(np.linspace(-.95,.95,8))]
KH+=[((s*.30,.0,1.10),(s*.98,.12,1.04),(s*.96,.20,.42),.22) for s in(-1,1)]
def kazen(ac,p):
    c=KZ;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind']
    hcap(P,G,r,'under',1.035,lambda b:(-.56 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.80,.62,.12,-.14,-.56])));hcap(P,G,r,'hair',1.17,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.72,.62,.48,.40]))
    for i,h in enumerate(KH):blade(P,G,r,h[0],h[1],h[2],h[3],'hair',.36 if len(h)<6 else .52,wv*(.07+.035*sin(i*1.9+p['wt'])),10,h[5] if len(h)>5 else (.95,1.08,.95,.58,.0))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.005,.030]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2+s*a
    # turtleneck
    P['shirt'].add(*tube([L(0,-.35),L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex],[(.134,.104),(.128,.096),(.124,.094),(.128,.097),(.138,.106),(.150,.114),(.158,.114),(.146,.096),(.080,.072)],fw,30,False));P['shirt'].add(*tube([ex-CM@A([0,0,.012]),G['nk']+CM@A([0,.008,.010]),G['nk']+CM@A([0,.008,.020])],[(.080,.075),(.070,.069),(.064,.063)],fw,22,False))
    # sleeveless long coat, open
    yoke(P,'coat',G,CM,.088)
    CPb=[L(0,.30),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6]+CM@A([0,0,.006]),ex+CM@A([0,0,-.004])];cr=A([(.146,.114),(.148,.116),(.160,.126),(.178,.138),(.192,.146),(.194,.146),(.150,.110),(.094,.084)]);op=A([.36,.36,.38,.42,.46,.50,.56,.66])
    P['coat'].add(*shell(CPb,cr,-PI/2+op-2*PI,-PI/2-op,.014,fw,44));sf=Surf(CPb,cr,fw)
    for s in(1,-1):
        panel(P,'ivory',sf,[(1.9,an(s,.385),an(s,.40)),(3.0,an(s,.40),an(s,.66)),(3.75,an(s,.42),an(s,.86)),(4.35,an(s,.45),an(s,1.10)),(5.1,an(s,.50),an(s,1.16)),(6.1,an(s,.60),an(s,1.12))],.016,.024,'gold',.0060,9,3,fw);x,n=sf.at(4.55,an(s,.92),.022);P['gold'].add(*sphere(x,(.009,)*3,CM,6,8))
        ed=[sf.at(t,an(s,np.interp(t,range(8),op)),.002)[0] for t in np.linspace(0,2.4,6)];P['gold'].add(*tube(ed,[.0066]*6,fw,6))
    # ivory panel over his right shoulder blade, gold seam across the back
    panel(P,'ivory',sf,[(4.0,an(1,1.80),an(1,1.95)),(4.5,an(1,1.76),an(1,PI-.60)),(6.05,an(1,1.75),an(1,PI-.40))],.010,.018,'gold',.0060,9,4,fw);strip(P,'gold',sf,[(4.45,PI/2-.55),(3.9,PI/2+.1),(3.2,PI/2+1.1)],.0055,.005,.001,4)
    on=.0035 if p['scf']>.5 else -.014   # dust and scrapes after the crash
    for L_,w_ in(([(4.9,an(1,.62)),(4.1,an(1,.92))],.017),([(3.4,an(-1,.75)),(2.5,an(-1,1.05))],.020),([(2.2,an(1,.80)),(1.5,an(1,1.25))],.015),([(5.3,an(-1,.85)),(4.8,an(-1,1.15))],.012),([(3.1,an(1,.55)),(2.7,an(1,.95))],.008)):strip(P,'scuffp',sf,L_,np.array([.001,.55,.95,.8,.5,.001])*w_,.003,on+(.018 if on>0 and L_[0][0]>2.4 else 0))
    collar(P,'coat','ivory','gold',ex,CM,(.094,.084),(.152,.108),.112,2.22,.028,.010,.026)
    # skirt
    KP=[L(0,.1),pt[0]+hx@A([0,.0,-.08])+wv*.05,pt[0]+hx@A([0,.01,-.19])+wv*.22,pt[0]+hx@A([0,.02,-.31])+wv*.46,pt[0]+hx@A([0,.03,-.420])+wv*.72];kr=A([(.156,.124),(.196,.158),(.234,.196),(.266,.228),(.292,.254)]);kf=Surf(KP,kr,fw)
    for s in(1,-1):
        a0=A([.38,.46,.52,.56,.60]);a1=A([PI-.004,PI-.004,PI-.06,PI-.16,PI-.26]);n0={k:len(P[k].V) for k in('coat','lin','gold')};lo=(-PI/2+a0) if s>0 else(-PI/2-a1);hi=(-PI/2+a1) if s>0 else(-PI/2-a0);P['coat'].add(*shell(KP,kr,lo,hi,.012,fw,24));P['lin'].add(*shell(KP,kr-.0145,lo,hi,.003,fw,24))
        strip(P,'gold',kf,[(0,an(s,.385)),(1,an(s,.465)),(2,an(s,.525)),(3,an(s,.565)),(4,an(s,.605))],.0085,.006,.001,3);strip(P,'gold',kf,[(3.93,an(s,.60)),(3.93,an(s,1.25)),(3.93,an(s,2.0)),(3.93,an(s,PI-.26))],.0085,.006,.001,5);strip(P,'gold',kf,[(4,an(s,PI-.26)),(3,an(s,PI-.16)),(2,an(s,PI-.06))],.0075,.006,.001,3);strip(P,'gold',kf,[(3.72,an(s,.70)),(2.95,an(s,.70)),(3.72,an(s,.86)),(3.72,an(s,.70))],.0060,.006,.001,3);sg_=[(G[L_]['hj'],G[L_]['kn']) for L_ in'LR'];pushout(P,('coat',),n0,sg_,.108);pushout(P,('lin',),n0,sg_,.098);pushout(P,('gold',),n0,sg_,.112)
    # belts
    bs=Surf([L(0,-.6),L(0,-.2),L(0,.2),L(0,.6),L(1,0)],[(.190,.152),(.166,.133),(.158,.127),(.155,.123),(.153,.121)],fw);P['belt'].add(*tube([L(0,.10),L(0,.16),L(0,.62),L(0,.68)],[(.150,.120),(.160,.129),(.157,.126),(.148,.118)],fw,30,False));strip(P,'belt2',bs,[(2.35,a) for a in np.linspace(-PI,PI,9)],.0022,.003,.003,3)
    Q=[pt[0]+hx@A([sin(a)*(.172+.02*(1-cos(a-.6))/2),-cos(a)*(.140+.018*(1-cos(a-.6))/2),-.045-.045*sin(a+.9)]) for a in np.linspace(0,2*PI,25)[:-1]];P['belt'].add(*tube(Q+[Q[0]],[(.0175,.007)]*25,hx@A([0,0,1.]),6,False))
    x0=pt[0]+hx@A([0,-.135,.040]);plate(P,'buckg',x0,hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.030,-.026),(.030,-.026),(.030,.026),(-.030,.026)],.010);plate(P,'belt2',x0+hx@A([0,-.008,0]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.018,-.015),(.018,-.015),(.018,.015),(-.018,.015)],.008)
    k0=pt[0]+hx@A([.075,-.150,-.088]);P['belt'].add(*tube([k0,k0+hx@A([.010,-.016,-.07])+wv*.05,k0+hx@A([.016,-.020,-.15])+wv*.18,k0+hx@A([.018,-.018,-.185])+wv*.24],[(.017,.006),(.017,.006),(.016,.006),(.003,.004)],hx@A([0,-1.,0]),8,False));P['gold'].add(*tube([k0+hx@A([.015,-.021,-.135])+wv*.16,k0+hx@A([.016,-.021,-.150])+wv*.18],[(.019,.008)]*2,hx@A([0,-1.,0]),8,False))
    # twin canisters across the lower back
    X_=hx@A([1.,0,0]);up_=hx@A([0,0,1.]);G['can']=[]
    for j,z in enumerate((.060,-.052)):
        o=pt[0]+hx@A([0,.192+.012*j,z]);l_=.152;P['can'].add(*tube([o-X_*l_,o-X_*(l_-.018),o+X_*(l_-.018),o+X_*l_],[.040,.052,.052,.040],up_,18,False))
        for q in(-.088,.088):P['can2'].add(*tube([o+X_*(q-.013),o+X_*(q+.013)],[.0555]*2,up_,18,False))
        for q in(-1,1):P['can2'].add(*tube([o+X_*q*(l_-.004),o+X_*q*(l_+.012)],[.034,.030],up_,16,False));P['gold'].add(*ring(o+X_*q*(l_+.004),.036,.006,np.stack([hx@A([0,1.,0]),up_,X_],1),18,6));G['can'].append((o+X_*q*(l_+.012),X_*q))
    for q in(-.088,.088):P['belt2'].add(*tube([pt[0]+hx@A([q,.128,.085]),pt[0]+hx@A([q,.150,.085]),pt[0]+hx@A([q,.150,-.075]),pt[0]+hx@A([q,.128,-.075])],[(.012,.012)]*4,X_,8,False))
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],15,.26);sr=np.interp(np.linspace(0,1,15),[0,.12,.38,.55,.75,.93,1],[.070,.074,.063,.058,.057,.046,.040]);P['sleeve'].add(*tube(q,sr,fw,22));d=nz(g['h']-g['el'])
        o_=g['sh']+CM@A([s*.004,0,.004]);ad=nz(g['el']-g['sh']);ah=nz(CM@A([s*1.,0,.12])*1.3+ad*.55);sv=CM@A([0,1.,0]);P['coat'].add(*tube([o_-ah*.075,o_-ah*.032,o_+ah*.006,o_+ah*.015],[(.082,.068),(.087,.083),(.087,.086),(.080,.080)],sv,18,False));P['gold'].add(*tube([o_+ah*.007,o_+ah*.019],[(.0885,.0880)]*2,sv,18,False))
        if Ls=='L':   # short over-sleeve on one side only
            P['scap'].add(*tube([q[1],q[2],q[4],q[5]+(q[6]-q[5])*.3],[.080,.083,.080,.079],fw,20,False));e=q[5]+(q[6]-q[5])*.3;P['gold'].add(*tube([e-ad*.014,e+ad*.008],[.0835]*2,fw,20,False))
        ssf=Surf(q,np.stack([sr,sr],1),fw)
        for t0,b0,w_ in((4.2,.4,.016),(7.6,2.4,.018),(9.4,-1.2,.013),(6.2,-2.4,.014)):strip(P,'scuffp',ssf,[(t0,b0),(t0+1.6,b0+.5)],np.array([.001,.6,1.,.7,.4,.001])*w_,.003,(.006 if Ls=='R' or t0>6 else .015) if p['scf']>.5 else -.014)
        # bracer: dark plate over a wrap with bronze straps
        P['belt2'].add(*tube([g['h']-d*.165,g['h']-d*.155,g['h']-d*.030,g['h']-d*.022],[.050,.056,.047,.042],fw,16,False));o=nz(CM@A([s*1.,-.25,0])-d*((CM@A([s*1.,-.25,0]))@d));xx=np.cross(-d,o);plate(P,'brac',g['h']-d*.095+o*.040,xx,-d,[(-.034,-.080),(.034,-.080),(.046,-.02),(.052,.090),(.0,.112),(-.052,.090),(-.046,-.02)],.022,6.,None,0,0,.010)
        for z in(.050,.135):e=g['h']-d*z;P['bstrap'].add(*tube([e-d*.007,e+d*.007],[.0560+.05*(z-.05)]*2,fw,16,False))
        hand(P['hand'],g['h']+g['f']*.030,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L',P['hand'])
        an_=g['an'];u_=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);shoe2(P['boot'],P['boot'],so,f,uu,fs,1.04)
        P['boot'].add(*tube([an_-u_*.03,an_+u_*.05,an_+u_*.15,an_+u_*.215,an_+u_*.225],[.056,.056,.066,.070,.064],ft,18,False));bt=Surf([an_-u_*.03,an_+u_*.05,an_+u_*.15,an_+u_*.215],[(.056,)*2,(.056,)*2,(.066,)*2,(.070,)*2],ft)
        for t in(1.05,2.75):strip(P,'strap',bt,[(t,a) for a in np.linspace(-PI,PI,9)],.0095,.006,.001,3)
        for q_ in(-1,1):strip(P,'strap',bt,[(1.1,PI/2-q_*.95),(1.95,PI/2),(2.7,PI/2+q_*.95)],.0080,.007,.002+.004*(q_>0),5)
        x=np.cross(f,uu);ce=so+f*.062*fs+uu*.104*fs;P['strap'].add(*tube([ce-x*.066-uu*.055,ce-x*.054-uu*.012,ce+uu*.014,ce+x*.054-uu*.012,ce+x*.066-uu*.055],[(.013,.006)]*5,f,8,False))
        pp=curve3(g['hj'],g['kn'],an_+u_*.215,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.5,.72,.88,.96,1],[.094,.094,.084,.096,.104,.092,.066]);P['pants'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft)
        for a,t0 in((-.5,12.4),(.6,12.8),(2.2,12.4)):strip(P,'crease',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0036]*4+[.0006]*4,.002)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.05,.02,-.03,-.07,-.095,-.108)],[(.124,.096),(.132,.102),(.138,.108),(.118,.092),(.075,.062),(.02,.02)],fw,26,False))
    return G,ac.end()
# ================================================================ KAIRO and SABLE
D0.update(sw=1.,swd=None,swn=None,tip=None,swp=None,hot=0.,scl_=1.)
TIPS={}
def tuck(k):return 0. if isinstance(k,str) else min(1.,max(0.,(k[2]-1.4)))*max(0.,1-k[0]/.5)*max(0.,1-k[1]/.5)   # two fingers up: the thumb lies over the folded ones, or it counts as a third
def hand2(pt,ft,c,f,n,s,kind,left,key,sp_=1.):   # like hand(), long fingers, remembers where the finger tips are
    f=nz(f);n=nz(n-f*(np.dot(n,f)));x=np.cross(f,n)*(1 if left else -1);w=.0215*s;T_=[]
    M=np.stack([x,f,n],1);pt.add(*sphere(c,(.052*s,.052*s,.032*s),M,8,12))
    cu={'fist':(4.3,)*4,'open':(.25,.15,.15,.3),'point':(.05,4.3,4.3,4.3),'three':(.1,.05,.1,4.3),'relax':(1.0,1.2,1.4,1.6),'claw':(1.3,1.0,1.1,1.5),'pluck':(.55,1.5,.35,.85),'pluck2':(1.45,.40,1.25,.30)}[kind] if isinstance(kind,str) else kind
    for i in range(4):
        k=1.5-i;o=c+f*.036*s+x*(k*.0265*s);d=nz(f+x*.17*k*sp_*(1 if cu[i]<2 else 0));L=(.112,.124,.114,.096)[i]*(1.18 if cu[i]<2 else .92)*s;P=[o];a=0
        for q in range(4):a+=cu[i]/4;P.append(P[-1]+(d*cos(a)+n*sin(a))*L/4)
        T_.append(P[-1])
        if key[0]=='S':   # black glove, brass thimble on the last two joints
            pt.add(*tube(P[:4],[w*.92,w*.92,w*.88,w*.84],n,8));e_=nz(P[3]-P[2]);ft.add(*tube([P[2]*.45+P[3]*.55,P[2]*.40+P[3]*.60+e_*.002,P[3],P[4],P[4]+nz(P[4]-P[3])*w*.35],[w*1.10,w*1.16,w*1.04,w*.80,w*.34],n,10,False))
        else:ft.add(*tube(P,[w*.98,w*.98,w*.94,w*.88,w*.74],n,8))
        pt.add(*tube([o-d*.010*s,P[1]*.8+o*.2,P[1]*.7+P[2]*.3],[w*1.10,w*1.24,w*1.16],n,8))
    o=c+x*.040*s-f*.012*s;tu=(1. if kind in('fist','relax') else 0.) if isinstance(kind,str) else min(1.,max(0.,(kind[0]-1.2)/2.6));tu=max(tu,tuck(kind));tu=tu*tu*(3-2*tu)
    P0=[o,o+x*.035*s+f*.016*s+n*.012*s,o+x*.060*s+f*.042*s+n*.022*s,o+x*.072*s+f*.074*s+n*.03*s];P1=[o,o+x*.022*s+f*.03*s+n*.012*s,o+f*.056*s+n*.05*s-x*.006*s,o+f*.052*s+n*.066*s-x*.04*s];P=[a*(1-tu)+b*tu+n*.022*s*4*tu*(1-tu)*(i>1) for i,(a,b) in enumerate(zip(P0,P1))]
    ft.add(*tube(P[1:],[w*1.06,w*1.0,w*.80],n,8));pt.add(*tube([P[0],P[1],P[1]*.6+P[2]*.4],[w*1.15,w*1.24,w*1.18],n,8));T_.append(P[-1]);TIPS[key]=T_
def prism(P,part,o,X,Z,N,poly,th,edge=None):
    V=[o+X*a+Z*b+N*th*s for s in(1,-1) for a,b in poly];k=len(poly);P[part].add(A(V),[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[((i+1)%k,i,k+i,k+(i+1)%k) for i in range(k)])
SWW=.0245;SWT=.0055;BRK=.33;SWL=.70
JAG=[(-SWW,.318),(-.013,.345),(-.004,.326),(.006,.362),(.014,.338),(SWW,.372)]   # the broken edge, from spine to cutting edge
def halfpoly(lo):   # outline of the lower or upper piece: x across the blade (+ = cutting edge), z from the guard
    if lo:return [(-SWW,.0),(SWW,.0),(SWW,.372)]+JAG[::-1][1:]
    return JAG+[(SWW,SWL-.075),(.010,SWL-.022),(-SWW,SWL)]
def swordtop(P,o,X,Z,N,part='steel'):   # upper half, o = where the guard would be
    prism(P,part,o,X,Z,N,halfpoly(0),SWT);E=[(SWW*.38,.348),(SWW*1.02,.372),(SWW*1.02,SWL-.075),(.012,SWL-.022),(.002,SWL-.030),(SWW*.40,SWL-.085)];prism(P,'edge',o,X,Z,N,E,SWT*1.35)
def sword(P,p,c,D,E_):   # c: centre of the grip, D: blade direction, E_: cutting edge direction
    Z=nz(D);X=nz(E_-Z*(E_@Z));N=np.cross(X,Z);o=c+Z*.075
    P['grip'].add(*tube([c-Z*.085,c-Z*.075,c,c+Z*.055,c+Z*.066],[(.013,.017),(.0135,.0185),(.0125,.0165),(.0135,.018),(.013,.017)],X,12,False))
    for k in range(5):q=c-Z*(.066-.027*k);P['gripw'].add(*tube([q-X*.0195+Z*.004,q+N*.0155,q+X*.0195-Z*.004,q-N*.0155,q-X*.0195+Z*.004],[.0032]*5,Z,6))
    P['guard'].add(*tube([c-Z*.098,c-Z*.088],[(.016,.021)]*2,X,12,False));P['guard'].add(*tube([o-Z*.014,o-Z*.010,o-Z*.002,o+Z*.002],[(.016,.036),(.020,.047),(.020,.047),(.014,.034)],X,12,False,.4))
    prism(P,'steel',o,X,Z,N,halfpoly(1),SWT);prism(P,'edge',o,X,Z,N,[(SWW*.38,.012),(SWW*1.02,.012),(SWW*1.02,.372),(SWW*.40,.346)],SWT*1.35);prism(P,'fuller',o,X,Z,N,[(-SWW*.55,.02),(-SWW*.20,.02),(-SWW*.20,.315),(-SWW*.55,.300)],SWT*1.18)
    t=p['tip']
    if t is not None:to,tX,tZ,tN=t
    elif p['sw']>.75:to,tX,tZ,tN=o,X,Z,N
    else:to,tX,tZ,tN=HID,X,Z,N
    swordtop(P,to,tX,tZ,tN)
    return o,X,Z,N
def ragged(V,n,k2,ring_,d,amp,seed):   # tear the hem of a shell: ring of k2 points moved along d
    q=np.random.RandomState(seed);k=k2//2;j=np.abs(q.normal(0,1,k))*amp;j[::3]*=-.45;V=V.copy()
    for i in range(k):V[ring_*k2+i]+=d*j[i];V[ring_*k2+k2-1-i]+=d*j[i]
    return V
def ribbon(P,part,C,W,S_,th=.0045):   # cloth strip through C, half width W, side vectors S_
    C=np.asarray(C,float);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;S_=S_-T*(S_*T).sum(1)[:,None];S_/=np.linalg.norm(S_,axis=1)[:,None]+1e-9;N=np.cross(T,S_);W=np.broadcast_to(W,(len(C),))[:,None];V=np.stack([C-S_*W-N*th*.4,C-S_*W*.5-N*th*1.6,C+S_*W*.5+N*th*.2,C+S_*W-N*th*.6,C+S_*W+N*th*.6,C+S_*W*.5+N*th*1.8,C-S_*W*.5+N*th*.1,C-S_*W+N*th*.4],1).reshape(-1,3);P[part].add(V,gridf(len(C),8))
def tail(P,part,b,d0,wv,wt,L,w,n=20,k=1.,ph=0.,gr=.5,seed=1,torn=1):   # scarf tail: starts along d0, then the wind takes it
    X=[A(b,float)];wn=np.linalg.norm(wv);wd=wv/(wn+1e-6);s=nz(np.cross(wd+A([.01,.02,0]),A([0,0,1.])));g=A([0,0,-1.]);st=L/(n-1);m=min(1,wn/.22);base=nz(wd*m+g*(gr*(1.15-m)+.10));D_=[]
    for i in range(1,n):
        u=i/(n-1);am=(.25+.75*m)*u**.7;a=wt-i*.62+ph;d=nz(nz(d0)*max(0,1-u*3.2)+base*min(1,u*3.2)+(A([0,0,1.])*cos(a)*.62+s*sin(a*.83+.7)*.50)*am*k);X.append(X[-1]+d*st)
    X=A(X);u=np.linspace(0,1,n);tw=.55*np.sin(u*4+wt*.5+ph);S_=np.cos(tw)[:,None]*(A([0,0,1.])*m+s*(1-m))+np.sin(tw)[:,None]*(s*m+A([0,0,1.])*(1-m))
    q=np.random.RandomState(seed);W=w*np.interp(u,[0,.12,.5,.9,1],[.62,.95,1.05,1.18,1.1]);ribbon(P,part,X,W,S_)
    if torn:   # three ragged points at the end
        T=nz(X[-1]-X[-2]);S1=nz(S_[-1]-T*(S_[-1]@T))
        for j,(o_,l,ww) in enumerate(((-.66,.075,.33),(.02,.040,.30),(.64,.100,.34))):c=X[-1]-T*.012+S1*o_*W[-1];ribbon(P,part,[c,c+T*l*.35,c+T*l*.75+S1*.004,c+T*l],np.array([1.,.75,.30,.03])*W[-1]*ww,np.repeat(S1[None],4,0))
    return X
def swept(seed):   # messy hair combed up and back, one cowlick
    q=np.random.RandomState(seed);L=[]
    for n,rt,zt,w,ph,lift in((9,1.20,.62,.34,.25,.26),(8,1.00,1.02,.36,.6,.16),(6,.62,1.26,.38,.2,.10)):
        for i in range(n):
            a=2*PI*(i+ph+.35*q.uniform(-1,1))/n;c_,s_=cos(a),sin(a);e=q.uniform(.88,1.12);b=A([c_*.24,s_*.24-.04,.60]);t=A([c_*rt*e-.10,s_*rt*e*.92+.16,zt+q.uniform(-.10,.12)]);m=A([c_*rt*.66,s_*rt*.66-.02,max(zt,.95)+lift]);L.append((tuple(b),tuple(m),tuple(t),w,'hair',CKN))
    return L
KR=dict(name='kairo',hipz=.885,th=.405,sh=.385,torso=.535,neck=.098,nw=.98,ua=.272,fa=.252,shx=.194,hx=.088,head=.140,hs=.98,fs=1.17)
KRM=dict(head='kaface',skin='skint',neck='kachar',hair='kanavy',under='kanavy2',shirt='kachar',cloak='kaslate',cloak2='kaslate2',scarf='kascarf',scarf2='kascarf2',wrap='kawrap',wrap2='kawrap2',brass='kabrass',brass2='kabrassd',glove='kachar2',hand='skint',pants='kapant',pock='kapock',crease='kapant2',belt='kabelt',belt2='kabelt2',buckk='kabuck',boot='kaboot',strap='kaboot2',steel='kasteel',edge='kaedge',fuller='kafull',grip='kachar2',gripw='kabelt2',guard='kaguard')
KRH=[((.05,-.50,1.00),(-.12,-.98,.80),(-.03,-.78,.02),.150),((.00,-.46,1.04),(-.42,-1.00,.86),(-.34,-.80,-.12),.190),((-.10,-.38,1.07),(-.74,-.88,.90),(-.68,-.70,-.06),.205),((-.16,-.24,1.09),(-.96,-.60,.90),(-.98,-.48,.02),.210),((-.18,-.06,1.10),(-1.00,-.24,1.02),(-1.22,-.16,.30),.205),
 ((.08,-.50,1.02),(.24,-.98,.92),(.22,-.80,.10),.160),((.12,-.44,1.07),(.56,-.90,.94),(.58,-.72,-.04),.200),((.14,-.30,1.10),(.84,-.60,.96),(.92,-.50,.06),.210),((.14,-.10,1.12),(.92,-.24,1.06),(1.20,-.16,.36),.205),((.02,-.06,1.10),(-.10,-.20,1.62),(-.40,-.44,1.52),.13,'hair',(1.1,1.,.75,.42,0.))]+swept(12)
KRH+=[((x*.35,.16,1.10),(x*.94,.82+.22*(1-x*x),1.04),(x*1.02,.70+.40*(1-x*x),.06-.18*(i%2)),.290) for i,x in enumerate(np.linspace(-.95,.95,8))]
KRH+=[((x*.5,.40,.7),(x*.80,.82+.1*(1-x*x),.20),(x*.78,.62+.22*(1-x*x),-.44-.08*(i%2)),.235) for i,x in enumerate(np.linspace(-.92,.92,6))]
KRH+=[((s*.30,.0,1.10),(s*.98,.10,.90),(s*.80,.10,-.30),.20) for s in(-1,1)]
def beltset(P,G,pt,L,hx,wv,fw,belt='belt',belt2='belt2',buck='buckk',r=1.,drop=.045,r2=1.,tongue=1):
    P[belt].add(*tube([L(0,.10),L(0,.16),L(0,.66),L(0,.72)],[(.150*r,.120*r),(.160*r,.129*r),(.157*r,.126*r),(.148*r,.118*r)],fw,30,False))
    Q=[pt[0]+hx@A([sin(a)*(.172*r2+.02*(1-cos(a-.6))/2),-cos(a)*(.142*r2+.018*(1-cos(a-.6))/2),-drop-.034*sin(a+.9)]) for a in np.linspace(0,2*PI,25)[:-1]];P[belt].add(*tube(Q+[Q[0]],[(.0180,.007)]*25,hx@A([0,0,1.]),6,False))
    x0=pt[0]+hx@A([0,-.135*r,.044]);plate(P,buck,x0,hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.032,-.027),(.032,-.027),(.032,.027),(-.032,.027)],.011);plate(P,belt2,x0+hx@A([0,-.009,0]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.019,-.015),(.019,-.015),(.019,.015),(-.019,.015)],.009)
    k0=pt[0]+hx@A([.080*r2,-.148*r2,-drop-.033]);plate(P,buck,k0+hx@A([-.02,.004,.006]),hx@A([1.,0,-.35]),hx@A([.35,0,1.]),[(-.024,-.024),(.024,-.024),(.024,.024),(-.024,.024)],.012);plate(P,belt2,k0+hx@A([-.02,-.005,.006]),hx@A([1.,0,-.35]),hx@A([.35,0,1.]),[(-.013,-.013),(.013,-.013),(.013,.013),(-.013,.013)],.008)
    P[belt].add(*tube([k0+hx@A([.02,0,0]),k0+hx@A([.030,-.010,-.07])+wv*.05,k0+hx@A([.034,-.012,-.15])+wv*.18,k0+hx@A([.036,-.010,-.185])+wv*.24],[(.016,.006),(.016,.006),(.015,.006),(.003,.004)],hx@A([0,-1.,0]),8,False))
def bootset(P,G,g,c,strapm='strap'):
    an_=g['an'];u_=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);shoe2(P['boot'],P['boot'],so,f,uu,fs,1.05)
    P['boot'].add(*tube([an_-u_*.03,an_+u_*.05,an_+u_*.15,an_+u_*.200,an_+u_*.212],[.056,.056,.064,.068,.062],ft,18,False));bt=Surf([an_-u_*.03,an_+u_*.05,an_+u_*.15,an_+u_*.200],[(.056,)*2,(.056,)*2,(.064,)*2,(.068,)*2],ft)
    for t in(.95,2.80):strip(P,strapm,bt,[(t,a) for a in np.linspace(-PI,PI,9)],.0105,.007,.001,3)
    x=np.cross(f,uu);ce=so+f*.062*fs+uu*.104*fs;P[strapm].add(*tube([ce-x*.066-uu*.055,ce-x*.054-uu*.012,ce+uu*.014,ce+x*.054-uu*.012,ce+x*.066-uu*.055],[(.014,.006)]*5,f,8,False));return an_,u_,ft
def kairo(ac,p):
    c=KR;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind'];wt=p['wt']
    hcap(P,G,r,'under',1.05,lambda b:(-.52 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.78,.60,.08,-.12,-.52])));hcap(P,G,r,'hair',1.17,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.72,.62,.44,.14]))
    for i,h in enumerate(KRH):blade(P,G,r,h[0],h[1],h[2],h[3],'hair',.36 if len(h)<6 else .52,wv*(.075+.04*sin(i*2.1+wt)),10,h[5] if len(h)>5 else (.95,1.08,.95,.58,.0))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.028]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2+s*a
    P['shirt'].add(*tube([L(0,-.35),L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex],[(.132,.102),(.124,.093),(.119,.090),(.123,.093),(.134,.103),(.146,.111),(.154,.111),(.142,.094),(.078,.070)],fw,30,False));P['shirt'].add(*tube([ex-CM@A([0,0,.012]),G['nk']+CM@A([0,.008,.004])],[(.080,.075),(.068,.067)],fw,22,False))
    ts=Surf([pt[1],pt[2],pt[3],pt[4],pt[5]],[(.119,.090),(.123,.093),(.134,.103),(.146,.111),(.154,.111)],fw)
    for a in(-.5,.42):strip(P,'crease',ts,[(1.6,-PI/2+a),(.6,-PI/2+a*.7),(-.0,-PI/2+a*1.1)],[.0008]*3+[.0028]*5+[.0008]*3,.002)
    strip(P,'belt2',ts,[(3.9,an(1,.55)),(2.6,an(1,.0)),(1.0,an(-1,.62))],.0150,.007,.002)
    # cropped raincloak, open in front, torn hem
    yoke(P,'cloak',G,CM,.094);dn=-nz(pt[4]-pt[2]);sw_=wv*.16
    CP=[L(0,.78)+sw_*1.2,L(1,.45)+sw_*.8,L(2,.2)+sw_*.35,pt[3],pt[4],pt[5],pt[6]+CM@A([0,0,.008]),ex+CM@A([0,0,.000])];cr=A([(.232,.196),(.222,.184),(.212,.170),(.208,.162),(.208,.158),(.200,.150),(.156,.116),(.104,.094)]);op=A([.60,.56,.50,.46,.44,.44,.50,.60])
    k_=46;v_,f_=shell(CP,cr,-PI/2+op-2*PI,-PI/2-op,.013,fw,k_);P['cloak'].add(ragged(v_,8,2*k_,0,dn,.030,5),f_);v_,f_=shell(CP[:5],(cr-.0145)[:5],(-PI/2+op-2*PI)[:5],(-PI/2-op)[:5],.004,fw,k_);P['cloak2'].add(ragged(v_,5,2*k_,0,dn,.030,5),f_);sf=Surf(CP,cr,fw)
    for a,t0 in((1.25,1.4),(-1.0,2.2),(PI-.5,1.2),(PI+.55,1.8)):strip(P,'cloak2',sf,[(t0,an(1,a)),(t0+1.0,an(1,a+.10)),(t0+2.2,an(1,a-.04))],[.0008]*3+[.0030]*5+[.0008]*3,.002)
    # hood lying on the back
    H=[ex+CM@A([sin(a)*(.128+.012*cos(a)),cos(a)*.112+.030,.026+.022*cos(a)]) for a in np.linspace(-2.05,2.05,17)];rr=np.interp(np.abs(np.linspace(-2.05,2.05,17)),[0,1.,2.05],[.050,.044,.016]);P['cloak'].add(*tube(H,np.stack([rr*.85,rr*1.15],1),CM@A([0,0,1.]),14));P['cloak'].add(*sphere(ex+CM@A([0,.148,-.072]),(.118,.052,.112),CM@RX(-.18),10,18));P['cloak2'].add(*sphere(ex+CM@A([0,.108,.030]),(.098,.052,.034),CM@RX(.35),8,16))
    # scarf
    def loop(rx,ry,z,dr,th,ti,part,ph=0.):
        Q=[ex+CM@A([sin(a)*rx,-cos(a)*ry+.004,z-dr*max(0,cos(a))**1.4+ti*sin(a)]) for a in np.linspace(0,2*PI,31)[:-1]];w_=[(th*(1.+.18*sin(3*a+ph)),th*.80*(1.+.14*sin(4*a+ph))) for a in np.linspace(0,2*PI,31)[:-1]];P[part].add(*tube(Q+[Q[0]],w_+[w_[0]],CM@A([0,0,1.]),10,False))
    loop(.118,.112,.020,.062,.036,.010,'scarf',.4);loop(.098,.094,.062,.030,.034,-.010,'scarf',1.8);loop(.1255,.1235,.034,.064,.0065,.006,'scarf2');loop(.1050,.1040,.075,.036,.0055,-.008,'scarf2');loop(.136,.129,.010,.074,.0055,.014,'scarf2')
    ba=ex+CM@A([.080,.090,.020]);G['tail']=tail(P,'scarf',ba,CM@A([.35,1.,.10]),wv,wt,.98,.050,22,1.,0.,.55,3);tail(P,'scarf',ba+CM@A([-.05,.02,-.02]),CM@A([.05,1.,-.15]),wv*.9+A([0,0,-.03]),wt*.93+1.7,.76,.044,18,1.,1.1,.6,4)
    fb=ex+CM@A([.070,-.118,-.050]);fd=CM@A([.10,-.10,-1.]);Q=[fb+fd*.30*u+wv*.22*u*u+CM@A([0,-.020*sin(u*3),0]) for u in np.linspace(0,1,9)];ribbon(P,'scarf',Q,[.026,.036,.042,.044,.046,.047,.048,.049,.048],np.repeat((CM@A([1.,.12,.1]))[None],9,0),.006)
    for o_,l,w_ in((-.028,.050,.018),(.012,.030,.016),(.034,.062,.014)):c_=Q[-1]-fd*.01+CM@A([o_,0,0]);ribbon(P,'scarf',[c_,c_+fd*l*.5,c_+fd*l],[w_,w_*.6,.002],np.repeat((CM@A([1.,.12,.1]))[None],3,0),.006)
    beltset(P,G,pt,L,hx,wv,fw,r=.985)
    po=pt[0]+hx@A([-.158,-.060,-.010]);pxx=hx@A([.45,-1.,0]);pz=hx@A([0,0,1.])
    prism(P,'pock',po,nz(pxx),pz,nz(np.cross(nz(pxx),pz)),[(-.042,-.055),(.042,-.055),(.046,.045),(-.046,.045)],.026);prism(P,'belt',po,nz(pxx),pz,nz(np.cross(nz(pxx),pz)),[(-.049,.008),(-.030,-.010),(.030,-.010),(.049,.008),(.049,.052),(-.049,.052)],.031)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],15,.26);sr=np.interp(np.linspace(0,1,15),[0,.12,.38,.55,.75,.93,1],[.050,.056,.058,.053,.052,.042,.037]);P['shirt'].add(*tube(q,sr,fw,22));d=nz(g['h']-g['el'])
        # wide short sleeve of the cloak
        ad=nz(g['el']-g['sh']);o_=g['sh'];sv=CM@A([0,1.,0]);w2=sw_*.35;v_,f_=tube([o_-ad*.035,o_+ad*.03,o_+ad*.10,o_+ad*.165+w2*.6,o_+ad*.215+w2],[(.074,.074),(.088,.086),(.093,.091),(.099,.098),(.106,.106)],sv,24,False);jq=np.random.RandomState(8+s).normal(0,1,24);v_=v_.copy()
        for i in range(24):v_[-24+i]+=ad*(abs(jq[i])*.026*(1 if i%3 else -.5))
        P['cloak'].add(v_,f_)
        o=nz(-g['n']+d*(g['n']@d))   # back of the forearm
        if s<0:
            P['wrap'].add(*tube([g['h']-d*.165,g['h']-d*.155,g['h']-d*.08,g['h']-d*.004],[.0485,.0520,.0470,.0405],fw,16,False));ws=Surf([g['h']-d*.165,g['h']-d*.08,g['h']-d*.004],[(.0522,)*2,(.0474,)*2,(.0410,)*2],fw)
            for k in range(4):strip(P,'wrap2',ws,[(.15+.42*k,a) if j%2==0 else (.32+.42*k,a) for j,a in enumerate(np.linspace(-PI,PI,5))],.0020,.002,.001,4)
        else:
            P['glove'].add(*tube([g['h']-d*.190,g['h']-d*.180,g['h']-d*.030,g['h']-d*.010],[.050,.055,.046,.042],fw,16,False));xx=np.cross(-d,o);c0=g['h']-d*.100+o*.044
            plate(P,'brass',c0,xx,-d,[(-.040,-.090),(.040,-.090),(.052,-.030),(.058,.070),(.040,.115),(.0,.135),(-.040,.115),(-.058,.070),(-.052,-.030)],.026,7.,'brass2',.0062)
            for k in range(6):zz=-.066+.029*k;w_=.036+.0035*k;P['brass2'].add(*tube([c0-d*zz+xx*a*w_+o*(.0285-7*(a*w_)**2) for a in(-1,-.5,0,.5,1)],[(.0062,.0070)]*5,o,6))
            for zz in(.036,.150):e=g['h']-d*zz;P['belt'].add(*tube([e-d*.008,e+d*.008],[.0500+.06*(zz-.03)]*2,fw,16,False))
            G['gau']=(c0+o*.030,-d,o,xx)
        if s<0 and p['swd'] is not None:D_=nz(p['swd']);f=nz(d-D_*(d@D_));f=f if np.linalg.norm(d-D_*(d@D_))>.05 else nz(np.cross(D_,A([.3,.9,.2])));n_=np.cross(f,D_);c_=g['h']+f*.030;kd='fist';G['swg']=c_+n_*.036+f*.020 if p.get('swp') is None else A(p['swp'],float);E_=f if p['swn'] is None else A(p['swn'],float);G['sw']=sword(P,p,G['swg'],D_,E_)
        else:
            f=g['f'];n_=g['n'];c_=g['h']+f*.030;kd=p['k'+Ls]
            if s<0:G['sw']=sword(P,p,HID,A([0,0,1.]),A([1.,0,0]))
        if s>0:
            hand2(P['glove'],P['hand'],c_,f,n_,c['hs'],kd,True,'KL');b_=nz(-n_);plate(P,'brass',c_+b_*.024,np.cross(f,b_),f,[(-.030,-.036),(.030,-.036),(.034,.018),(.0,.030),(-.034,.018)],.013,4.,'brass2',.0040)
        else:hand2(P['hand'],P['hand'],c_,f,n_,c['hs'],kd,False,'KR');P['wrap'].add(*tube([c_-f*.030,c_-f*.004],[(.036,.054),(.037,.056)],nz(np.cross(f,n_)),14,False))
        an_,u_,ft=bootset(P,G,g,c)
        pp=curve3(g['hj'],g['kn'],an_+u_*.200,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.5,.70,.86,.95,1],[.096,.097,.088,.100,.111,.100,.070]);P['pants'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft)
        for a,t0 in((-.5,12.4),(.6,12.8),(2.2,12.4),(.1,7.0)):strip(P,'crease',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0038]*4+[.0006]*4,.002)
        X=G['RT']@A([s*1.,0,0]);v=X+G['RT']@A([0,-.15,0]);pc,pn=ps.at(4.5,np.arctan2(v@ps.U[4],v@ps.S[4]),-.004);td=nz(g['kn']-g['hj']);xx=np.cross(-td,pn)
        plate(P,'pock',pc,xx,-td,[(-.054,.064),(.054,.064),(.054,-.078),(-.054,-.078)],.030,2.);plate(P,'pock',pc+pn*.022-td*.044,xx,-td,[(-.060,.028),(.060,.028),(.060,-.018),(.0,-.030),(-.060,-.018)],.015,2.)
        if s<0:strip(P,'belt2',ps,[(3.0,a) for a in np.linspace(-PI,PI,11)],.0130,.010,.002,3)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.05,.02,-.03,-.07,-.095,-.108)],[(.124,.096),(.133,.103),(.140,.109),(.120,.093),(.075,.062),(.02,.02)],fw,26,False))
    return G,ac.end()
SB=dict(name='sable',hipz=.92,th=.42,sh=.405,torso=.555,neck=.102,nw=.94,ua=.280,fa=.262,shx=.198,hx=.088,head=.140,hs=.96,fs=1.15)
SBM=dict(head='saface',skin='skinp',neck='sablk',hair='sasil',under='sasil2',shirt='sablk',coat='sawht',lin='sacrim',obs='saobs',trim='satrim',buckk='sabrs',belt='sabelt',belt2='sabelt2',crease='sacrease',glove='saobs',thim='sabrsf',spool='sared',boot='saboot',strap='saboot2',pants='sablk2',crease2='sablk3',scuffp='kdust')
SBH=[((.16,-.50,1.02),(-.12,-1.00,.90),(-.13,-.86,.12),.130),((.12,-.46,1.05),(-.50,-1.04,.80),(-.60,-.74,-.72),.165),((.02,-.38,1.07),(-.78,-.90,.84),(-.76,-.56,-.92),.185),((-.10,-.24,1.09),(-.98,-.62,.92),(-.94,-.42,-.30),.205),((-.18,-.06,1.10),(-1.00,-.20,1.02),(-1.12,-.10,.02),.205),
 ((.20,-.48,1.03),(.42,-.96,.98),(.62,-.70,.40),.165),((.22,-.40,1.07),(.72,-.78,1.00),(.86,-.52,.20),.190),((.22,-.26,1.10),(.90,-.46,1.04),(1.00,-.26,.06),.200),((.18,-.10,1.12),(.94,-.14,1.08),(1.12,.02,.24),.195),((.14,-.44,1.06),(-.26,-1.00,.98),(-.36,-.88,-.06),.12)]
SBH+=[((.14+x*.22,-.34+.03*(i%2),1.02),(x*.86+.05,-.05,1.36-.18*x*x),(x*1.02,.52,.86-.1*(i%2)),.330) for i,x in enumerate(np.linspace(-.95,.95,7))]
SBH+=[((x*.35,.16,1.10),(x*.94,.80+.22*(1-x*x),1.06),(x*.98,.70+.34*(1-x*x),.12-.14*(i%2)),.290) for i,x in enumerate(np.linspace(-.95,.95,8))]
SBH+=[((x*.5,.40,.7),(x*.80,.82+.1*(1-x*x),.20),(x*.70,.60+.20*(1-x*x),-.46-.08*(i%2)),.235) for i,x in enumerate(np.linspace(-.92,.92,6))]
SBH+=[((s*.30,.0,1.10),(s*.98,.10,.90),(s*.82,.14,-.24),.20) for s in(-1,1)]+[((-.62,-.10,.60),(-1.02,-.18,.86),(-1.34,-.02,.52),.17),((.66,.10,.60),(1.04,.14,.90),(1.32,.30,.60),.16)]
def sable(ac,p):
    c=SB;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind'];wt=p['wt'];ms=p['scf']
    hcap(P,G,r,'under',1.05,lambda b:(-.52 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.78,.62,.10,-.10,-.52])));hcap(P,G,r,'hair',1.16,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.74,.64,.44,.16]))
    for i,h in enumerate(SBH):tp=A(h[2])+(A([.10*sin(i*3.1),-.06,-.08+.10*sin(i*1.7)])*ms if i<10 else 0);blade(P,G,r,h[0],h[1],tuple(tp),h[3],'hair',.34 if i<10 else .42,wv*(.075+.035*sin(i*1.9+wt)),10,h[5] if len(h)>5 else (.95,1.08,.98,.62,.0))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.005,.030]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2+s*a
    P['shirt'].add(*tube([L(3,0),pt[4],pt[5],pt[6],ex],[(.132,.100),(.146,.112),(.154,.112),(.142,.094),(.078,.070)],fw,30,False));P['shirt'].add(*tube([ex-CM@A([0,0,.012]),G['nk']+CM@A([0,.008,.010]),G['nk']+CM@A([0,.008,.022])],[(.080,.075),(.070,.069),(.064,.063)],fw,22,False));P['trim'].add(*tube([ex+CM@A([0,-.080,-.05]),ex+CM@A([0,-.078,.0]),G['nk']+CM@A([0,-.066,.012])],[.0035]*3,fw,6))
    # fitted double breasted coat
    yoke(P,'coat',G,CM,.088);CPb=[L(0,-.10),L(0,.5),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6]+CM@A([0,0,.006]),ex+CM@A([0,0,-.004])];cr=A([(.150,.120),(.140,.110),(.136,.106),(.142,.110),(.156,.121),(.170,.131),(.178,.133),(.148,.108),(.094,.084)]);op=A([.015,.015,.015,.015,.015,.06,.26,.46,.66])
    P['coat'].add(*shell(CPb,cr,-PI/2+op-2*PI,-PI/2-op,.012,fw,48));sf=Surf(CPb,cr,fw)
    panel(P,'coat',sf,[(4.3,an(1,-.16),an(1,.10)),(5.0,an(1,.02),an(1,.52)),(5.7,an(1,.18),an(1,.74)),(6.3,an(1,.28),an(1,.66)),(7.2,an(1,.44),an(1,.88))],.020,.014,'trim',.0052,9,3,fw)
    panel(P,'obs',sf,[(4.0,an(-1,-.10),an(-1,.10)),(4.8,an(-1,.00),an(-1,.56)),(5.6,an(-1,.14),an(-1,.90)),(6.3,an(-1,.26),an(-1,.74)),(7.2,an(-1,.42),an(-1,.92))],.026,.014,'trim',.0052,9,3,fw)
    strip(P,'trim',sf,[(4.2,an(1,-.02)),(3.0,an(1,.10)),(1.8,an(1,.12)),(.2,an(1,.05))],.0050,.004,.002,5)
    for t in(3.55,2.55):
        strip(P,'belt',sf,[(t,an(1,.34)),(t,an(1,.10)),(t,an(1,-.14))],.0105,.008,.004,4)
        for a in(.38,-.18):x,n=sf.at(t,an(1,a),.006);plate(P,'buckk',x,np.cross(CM@A([0,0,1.]),n),CM@A([0,0,1.]),[(-.017,0),(0,-.015),(.017,0),(0,.015)],.010)
    for a,b_ in((1.0,.9),(-1.0,.9),(1.9,2.0),(-1.9,2.0)):strip(P,'crease',sf,[(1.2,an(1,a)),(2.6,an(1,a*1.04)),(4.4,an(1,a*1.16))],[.0006]*3+[.0024]*5+[.0006]*3,.002)
    strip(P,'crease',sf,[(6.1,PI/2-.9),(6.1,PI/2),(6.1,PI/2+.9)],.0018,.002,.001,5);strip(P,'crease',sf,[(6.0,PI/2),(3.4,PI/2),(1.0,PI/2)],.0016,.002,.001,5)
    for x_,t in(((an(1,.60)),6.0),((an(-1,.62)),6.0)):x,n=sf.at(t,x_,.036);P['buckk'].add(*sphere(x,(.0085,)*3,CM,6,8))
    on=.0035 if ms>.5 else -.016
    for L_,w_ in(([(4.9,an(1,.92)),(4.1,an(1,1.20))],.026),([(3.4,an(-1,.55)),(2.5,an(-1,.95))],.024),([(2.2,an(1,.60)),(1.4,an(1,1.15))],.020),([(5.3,an(1,1.5)),(4.8,an(1,1.9))],.016),([(3.1,an(1,.42)),(2.7,an(1,.85))],.012)):strip(P,'scuffp',sf,L_,np.array([.001,.55,.95,.8,.5,.001])*w_,.003,on)
    collar(P,'coat','lin','trim',ex,CM,(.096,.086),(.160,.114),.128,2.15,.032,.011,.030)
    KP=[L(0,.1),pt[0]+hx@A([0,.0,-.08])+wv*.05,pt[0]+hx@A([0,.01,-.20])+wv*.22,pt[0]+hx@A([0,.02,-.34])+wv*.50,pt[0]+hx@A([0,.03,-.47])+wv*.86,pt[0]+hx@A([0,.04,-.575])+wv*1.16];kr=A([(.152,.122),(.190,.154),(.226,.190),(.258,.222),(.286,.250),(.306,.270)]);kf=Surf(KP,kr,fw)
    for s in(1,-1):
        a0=A([.10,.30,.52,.66,.76,.84]);a1=A([PI-.004,PI-.004,PI-.05,PI-.15,PI-.26,PI-.40]);n0={k:len(P[k].V) for k in('coat','lin','trim')};lo=(-PI/2+a0) if s>0 else(-PI/2-a1);hi=(-PI/2+a1) if s>0 else(-PI/2-a0);v_,f_=shell(KP,kr,lo,hi,.012,fw,24);P['coat'].add(v_,f_);P['lin'].add(*shell(KP,kr-.0145,lo,hi,.004,fw,24))
        strip(P,'trim',kf,[(i,an(s,a0[i]+.006)) for i in range(6)],.0080,.006,.001,3);strip(P,'trim',kf,[(4.94,an(s,.845)),(4.94,an(s,1.45)),(4.94,an(s,2.1)),(4.94,an(s,PI-.40))],.0080,.006,.001,5);strip(P,'trim',kf,[(5,an(s,PI-.40)),(4,an(s,PI-.26)),(3,an(s,PI-.15)),(2,an(s,PI-.05))],.0070,.006,.001,3);sg_=[(G[L_]['hj'],G[L_]['kn']) for L_ in'LR'];pushout(P,('coat',),n0,sg_,.110);pushout(P,('lin',),n0,sg_,.099);pushout(P,('trim',),n0,sg_,.114)
    beltset(P,G,pt,L,hx,wv,fw,r=.985,drop=.046,r2=1.05)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],15,.26);sr=np.interp(np.linspace(0,1,15),[0,.12,.38,.55,.75,.93,1],[.072,.076,.064,.059,.057,.046,.040]);P['coat'].add(*tube(q[:12],sr[:12],fw,22,False));d=nz(g['h']-g['el']);ssf=Surf(q,np.stack([sr,sr],1),fw)
        for t0,b0 in((6.2,.4),(7.4,2.6),(6.8,-1.6)):strip(P,'crease',ssf,[(t0,b0),(t0+.7,b0+.5),(t0+1.2,b0+1.1)],[.0006]*3+[.0034]*4+[.0006]*4,.002)
        ad=nz(g['el']-g['sh'])
        if s>0:   # obsidian shoulder plate and strap on one side only
            P['obs'].add(*sphere(g['sh']+CM@A([-.012,0,.004]),(.098,.090,.090),CM@RY(.35),10,20));P['obs'].add(*tube([q[0],q[1],q[3],q[4]],[.086,.091,.088,.085],fw,20,False));P['trim'].add(*tube([q[4]-ad*.006,q[4]+ad*.006],[.0870]*2,fw,20,False));P['belt'].add(*tube([q[6]-ad*.012,q[6]+ad*.012],[.0690]*2,fw,18,False))
            for a in(.4,-.9):x,n=Surf(q,np.stack([sr+.014]*2,1),fw).at(1.6,a,.004);P['buckk'].add(*sphere(x,(.009,)*3,CM,6,8))
        for t0,b0,w_ in((4.2,.4,.018),(7.6,2.4,.020),(9.4,-1.2,.013)):strip(P,'scuffp',ssf,[(t0,b0),(t0+1.6,b0+.5)],np.array([.001,.6,1.,.7,.4,.001])*w_,.003,(.006 if Ls=='R' or t0>6 else -.012) if ms>.5 else -.014)
        P['obs'].add(*tube([g['h']-d*.180,g['h']-d*.170,g['h']-d*.030,g['h']-d*.016],[.052,.058,.047,.042],fw,16,False));o=nz(-g['n']+d*(g['n']@d));xx=np.cross(-d,o);plate(P,'obs',g['h']-d*.100+o*.042,xx,-d,[(-.036,-.080),(.036,-.080),(.048,-.02),(.054,.090),(.0,.120),(-.054,.090),(-.048,-.02)],.022,6.,'trim',.0040)
        for z in(.048,.145):e=g['h']-d*z;P['belt2'].add(*tube([e-d*.007,e+d*.007],[.0550+.05*(z-.05)]*2,fw,16,False))
        so_=g['h']-d*.085+o*.088;sx_=d;G['spool'+Ls]=so_   # glowing crimson wire spool
        P['spool'].add(*tube([so_-sx_*.030,so_-sx_*.018,so_+sx_*.018,so_+sx_*.030],[.023,.028,.028,.023],o,14,False))
        for q_ in(-1,1):P['buckk'].add(*tube([so_+sx_*q_*.029,so_+sx_*q_*.042],[.036,.036],o,14,False))
        hand2(P['glove'],P['thim'],g['h']+g['f']*.030,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L','S'+Ls,1.35);b_=nz(-g['n']);c_=g['h']+g['f']*.030;plate(P,'buckk',c_+b_*.024,np.cross(g['f'],b_),g['f'],[(-.024,-.030),(.024,-.030),(.026,.014),(-.026,.014)],.011,4.,None)
        an_,u_,ft=bootset(P,G,g,c)
        for q_ in(-1,1):bt=Surf([an_-u_*.03,an_+u_*.05,an_+u_*.15,an_+u_*.200],[(.056,)*2,(.056,)*2,(.064,)*2,(.068,)*2],ft);strip(P,'strap',bt,[(1.1,PI/2-q_*.95),(1.95,PI/2),(2.7,PI/2+q_*.95)],.0070,.007,.002+.004*(q_>0),5)
        pp=curve3(g['hj'],g['kn'],an_+u_*.200,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.5,.72,.88,.96,1],[.090,.088,.074,.076,.080,.074,.062]);P['pants'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft)
        for a,t0 in((-.5,12.4),(.6,12.8),(2.2,12.4),(.1,7.0)):strip(P,'crease2',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0034]*4+[.0006]*4,.002)
        if s<0:strip(P,'belt2',ps,[(4.0,a) for a in np.linspace(-PI,PI,11)],.0110,.008,.002,3)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.05,.02,-.03,-.07,-.095,-.108)],[(.122,.094),(.129,.100),(.134,.105),(.114,.090),(.075,.062),(.02,.02)],fw,26,False))
    G['tipsL'],G['tipsR']=TIPS['SL'],TIPS['SR'];return G,ac.end()
FLAT.update('steel edge fuller buckk brass guard belt pock obs'.split())
# ================================================================ JAX
def chinshade(P,part,G,c,lo=.95,dip=.42):   # hard-edged shadow of the jaw on the neck, dipping to a point in front
    r=c['head'];A0=[G['ch']+G['CM']@A([0,0,-.05]),G['nk']+G['CM']@A([0,.012,0]),G['hc']+G['HM']@A([0,r*.12,-r*.55])];rr=A([(.086,.080),(.066,.064),(.062,.060)])*c['nw']+.0022;X_=G['CM']@A([1.,0,0]);Y_=G['CM']@A([0,1.,0]);n,m=6,26;V=[]
    for i in range(n):
        for j in range(m):
            a=2*PI*j/m;fr=max(0,-sin(a));t=2.-(2.-(lo-dip*fr**3))*(1-i/(n-1));k=min(1,int(t));f=t-k;C_=A0[k]*(1-f)+A0[k+1]*f;q=rr[k]*(1-f)+rr[k+1]*f;V.append(C_+X_*cos(a)*q[0]+Y_*sin(a)*q[1])
    P[part].add(A(V),[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)])
def pauldron(P,g,s,CM,ad):   # three overlapping angular plates, pointed lower edges
    yy=CM@A([0,1.,0]);dn=nz(ad*.80+CM@A([s*.62,0,-.05]));N=CM@A([s*.35,0,1.]);N=nz(N-dn*(N@dn));N=nz(N-yy*(N@yy));C0=g['sh']-N*.010;an=[-1.72,-.86,-.30,.30,.86,1.72];pt=[-.012,.004,.026,.026,.004,-.012];t_=.011;n=6
    for d0,d1,r0,r1 in((.078,.152,.082,.089),(.022,.104,.088,.098),(-.092,.052,.066,.107)):
        row=lambda d,r,e:[C0+dn*(d+e*p)+(N*cos(a)+yy*sin(a)*1.02)*r for a,p in zip(an,pt)]
        rm_=r0+(r1-r0)*.72;V=A([q for k in(0,t_) for q in row(d0,r0-k,.25)+row((d0+d1)/2,rm_-k,.5)+row(d1,r1-k,1.)]);F=[]
        for i in range(2):
            for j in range(n-1):F+=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1),(18+i*n+j,18+i*n+j+1,18+(i+1)*n+j+1,18+(i+1)*n+j)]
            F+=[(i*n,18+i*n,18+(i+1)*n,(i+1)*n),(i*n+5,(i+1)*n+5,18+(i+1)*n+5,18+i*n+5)]
        F+=[(j,j+1,18+j+1,18+j) for j in range(n-1)]+[(12+j,30+j,31+j,13+j) for j in range(n-1)];F=[f if s>0 else f[::-1] for f in F];P['gold'].add(V,F)
        E=[C0+dn*(d1+p)+(N*cos(a)+yy*sin(a)*1.02)*(r1+.001) for a,p in zip(an,pt)];Q=[];[Q.extend([E[j]*(1-u)+E[j+1]*u for u in(0,.5)]) for j in range(5)];Q.append(E[5]);P['gold2'].add(*tube(Q,[.0062]*11,dn,6))
def soots(P,part,sf,L,on,k=1.):   # burnt patches: a few ragged licks each, never a clean shape
    for m,(L_,w_) in enumerate(L):
        q=np.random.RandomState(m*7+len(part));(t0,a0),(t1,a1)=L_[0],L_[-1]
        for i,(dt,da,sc) in enumerate(((0.,0.,1.),(.30,.16,.62),(-.26,-.20,.55),(.12,-.30,.34))):
            w=np.array([.10,.55,.42,.95,.60,.88,.40,.05])*(1+q.uniform(-.28,.28,8))*w_*.62*sc*k;tt=np.linspace(0,1,8);am=t0+(t1-t0)*.5
            pts=[(am+(t0+(t1-t0)*u-am)*(1. if i==0 else .62)+dt*(t1-t0)*.8,a0+(a1-a0)*u+da+q.uniform(-.05,.05)) for u in tt];pts=[(max(.02,min(len(sf.C)-1.02,t)),a) for t,a in pts];strip(P,part,sf,pts,w,.003,on+.0004*i,1)
JX=dict(name='jax',hipz=.89,th=.405,sh=.390,torso=.535,neck=.080,nw=1.02,ua=.274,fa=.254,shx=.198,hx=.090,head=.140,hs=1.02,fs=1.20)
JXM=dict(head='jxface',skin='jxskin',neck='jxskin',hair='jxhair',under='jxhair2',streak='jxor',shirt='jxtank',crease='jxtank2',jack='jxjack',jin='jxcop',trimj='jxcop',wrap='jxwrap',wrap2='jxwrap2',brass='jxbrass',brass2='jxbrass2',wire='jxwire',glove='jxglove',hand='jxskin',pants='jxpant',pock='jxpant2',belt='jxbelt',belt2='jxbelt2',buckk='jxbuck',boot='jxboot',strap='jxboot2',scuffp='jxsoot',soot2='jxsoot2',nshade='jxskinS',singe='jxsinge',crease2='jxpant2')
CK2=(1.0,1.12,1.02,.66,.0);CK4=(1.25,1.05,.74,.38,.0)
JXH=[((-.06,-.50,.98),(-.34,-1.00,.90),(-.50,-.74,-.10),.170,'streak'),((.00,-.50,1.02),(-.12,-1.04,.86),(-.22,-.88,.06),.135,'streak'),
 ((.10,-.48,1.04),(.36,-1.02,.92),(.50,-.80,.16),.205),((-.18,-.42,1.04),(-.72,-.92,.84),(-.78,-.66,-.20),.205),((-.20,-.26,1.06),(-.98,-.62,.86),(-1.06,-.44,-.12),.220),((-.20,-.08,1.08),(-1.06,-.26,.96),(-1.30,-.12,.14),.215),
 ((.18,-.40,1.06),(.74,-.84,.98),(.92,-.58,.12),.215),((.20,-.24,1.08),(1.00,-.48,.94),(1.14,-.34,.02),.220),((.18,-.08,1.08),(1.06,-.14,1.00),(1.36,-.04,.30),.215),((-.02,-.34,1.06),(-.20,-.74,1.36),(-.62,-.70,1.16),.215),((.10,-.30,1.06),(.46,-.62,1.36),(.84,-.56,1.10),.215)]
def _tuft(seed):
    q=np.random.RandomState(seed);L=[]
    for n,rt,zt,w,ph,lift in((9,1.28,.34,.36,.2,.02),(9,1.34,.98,.40,.55,-.10),(8,1.06,1.58,.42,.3,-.34),(4,.50,1.92,.40,.1,-.52)):
        for i in range(n):
            a=2*PI*(i+ph+.40*q.uniform(-1,1))/n;c_,s_=cos(a),sin(a);e=q.uniform(.90,1.14);L.append(((c_*.26,s_*.26-.02,.60),(c_*rt*.80,s_*rt*.80,max(zt,.72)+lift),(c_*rt*e+.05,s_*rt*e*.92+.12,zt+q.uniform(-.10,.12)),w,'hair',CK2 if zt<.6 else CK4))
    return L
JXH+=_tuft(7)+[((x*.5,.40,.7),(x*.80,.82+.1*(1-x*x),.24),(x*.74,.62+.20*(1-x*x),-.34-.10*(i%2)),.235) for i,x in enumerate(np.linspace(-.92,.92,6))]
JXH+=[((s*.62,-.18,.60),(s*.94,-.20,.36),(s*.80,-.26,-.22),.130) for s in(-1,1)]
def jax(ac,p):
    c=JX;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);chinshade(P,'nshade',G,c);wv=p['wind'];wt=p['wt'];ms=p['scf']
    hcap(P,G,r,'under',1.045,lambda b:(-.50 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.78,.62,.02,-.14,-.50])));hcap(P,G,r,'hair',1.15,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.74,.64,.44,.20]))
    for i,h in enumerate(JXH):pt_=h[4] if len(h)>4 else 'hair';blade(P,G,r,h[0],h[1],h[2],h[3],pt_,.36 if len(h)<6 else .52,wv*(.090+.05*sin(i*2.1+wt)),10,h[5] if len(h)>5 else (.95,1.08,.95,.58,.0))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.028]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2+s*a
    P['skin'].add(*tube([pt[4],pt[5],pt[6],ex],[(.138,.100),(.148,.102),(.120,.068),(.066,.058)],fw,30,False))
    v_,f_=tube([L(0,-.35),L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],L(5,.95)],[(.130,.100),(.121,.091),(.118,.089),(.122,.092),(.133,.102),(.145,.110),(.153,.110),(.138,.087)],fw,30,False);P['shirt'].add(*scoop(v_,f_,30,L(5,.95),CM@A([0,0,1.]),CM@A([0,-1.,0]),.080))
    ts=Surf([pt[1],pt[2],pt[3],pt[4],pt[5]],[(.118,.089),(.122,.092),(.133,.102),(.145,.110),(.153,.110)],fw)
    for a in(-.40,.40):strip(P,'crease',ts,[(3.0,an(1,a)),(2.0,an(1,a*.75)),(.6,an(1,a*.8))],[.0008]*3+[.0028]*5+[.0008]*3,.002)
    strip(P,'crease',ts,[(2.9,an(1,-.5)),(2.7,an(1,0)),(2.9,an(1,.5))],[.0006]*3+[.0024]*5+[.0006]*3,.002)
    # cropped, sleeveless street bomber
    yoke(P,'jack',G,CM,.093);JP=[L(1,.10),L(1,.55),pt[2],L(2,.9),L(3,.85),L(4,.8),L(5,.7),pt[6]+CM@A([0,0,.012]),ex+CM@A([0,0,-.002])];sw_=wv*.10;JP[0]=JP[0]+sw_;JP[1]=JP[1]+sw_*.6
    jr=A([(.168,.134),(.170,.136),(.178,.143),(.186,.149),(.190,.152),(.190,.150),(.177,.133),(.137,.105),(.094,.084)]);op=A([.74,.72,.68,.64,.60,.56,.54,.56,.64])
    P['jack'].add(*shell(JP,jr,-PI/2+op-2*PI,-PI/2-op,.014,fw,40));P['jin'].add(*shell(JP,jr-.0165,-PI/2+op-2*PI,-PI/2-op,.004,fw,40));sf=Surf(JP,jr,fw)
    for s in(1,-1):
        ed=[sf.at(t,an(s,np.interp(t,range(9),op)),.001)[0] for t in np.linspace(0,7.6,12)];P['trimj'].add(*tube(ed,[.0078]*12,fw,6))
        strip(P,'trimj',sf,[(5.2,an(s,.86)),(4.6,an(s,1.22))],.0068,.005);strip(P,'trimj',sf,[(2.9,an(s,.98)),(1.9,an(s,1.28))],.0078,.005);strip(P,'trimj',sf,[(.55,an(s,op[0]+.02)),(.55,an(s,1.7)),(.55,an(s,PI-.03))],.0034,.004);strip(P,'trimj',sf,[(5.0,an(s,PI-.75)),(3.0,an(s,PI-.62)),(.6,an(s,PI-.52))],.0040,.004)
    strip(P,'trimj',sf,[(5.0,-PI/2+2.40),(4.9,PI/2),(5.0,-PI/2-2.40+2*PI)],.0040,.004)
    on=.0035 if ms>.5 else -.016
    for L_,w_ in(([(4.9,an(1,.90)),(4.0,an(1,1.30))],.030),([(3.0,an(-1,.80)),(2.0,an(-1,1.25))],.028),([(1.6,an(1,.95)),(.8,an(1,1.5))],.022),([(5.2,an(-1,1.4)),(4.4,an(-1,1.9))],.020)):strip(P,'scuffp',sf,L_,np.array([.001,.55,.95,.8,.5,.001])*w_,.003,on)
    soots(P,'soot2',sf,(([(6.2,an(1,.80)),(4.4,an(1,1.05))],.050),([(4.0,an(-1,.85)),(2.4,an(-1,1.1))],.052),([(2.2,an(1,1.0)),(.9,an(1,1.35))],.040),([(5.8,an(-1,1.5)),(4.2,an(-1,1.9))],.046),([(5.2,an(1,2.6)),(3.2,an(1,2.9))],.060),([(3.0,an(-1,2.5)),(1.4,an(-1,2.75))],.052)),on-.0008)
    collar(P,'jack','jin','trimj',ex,CM,(.096,.086),(.136,.104),.088,2.12,.022,.012,.020)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);q=bareArm(P,g,s,CM,g['h'],1.06)
        o_=g['sh']+CM@A([s*.004,0,.004]);ad=nz(g['el']-g['sh']);ah=nz(CM@A([s*1.,0,.12])*1.3+ad*.55);sv=CM@A([0,1.,0]);P['jack'].add(*tube([o_-ah*.075,o_-ah*.034,o_+ah*.004,o_+ah*.014],[(.080,.066),(.086,.083),(.087,.087),(.082,.082)],sv,18,False))
        e_=[o_+ah*.012+(sv*cos(a)+np.cross(ah,sv)*sin(a))*.0865 for a in np.linspace(0,2*PI,17)];P['trimj'].add(*tube(e_,[.0060]*17,ah,6))   # neat bound armhole
        for i in range(9):   # singed threads, only after the pillar
            a=2*PI*i/9+.2*s;fk=1. if ms>.5 else .02;e=o_+ah*(.010 if ms>.5 else -.03)+(sv*cos(a)+np.cross(ah,sv)*sin(a))*(.083 if ms>.5 else .04);P['singe'].add(*tube([e-ah*.02*fk,e+ad*.008*fk,e+ad*(.030+.014*(i%3))*fk+(e-o_)*.06*fk],[(.008*fk,.024*fk),(.006*fk,.017*fk),(.001,.001)],nz(e-o_),6))
        # ember-tether gauntlet: wraps, two brass bands, outer shell, spool between two rails
        o=nz(-g['n']+d*(g['n']@d));xx=np.cross(-d,o);H_=g['h'];P['wrap'].add(*tube([H_-d*.215,H_-d*.205,H_-d*.10,H_-d*.010],[.053,.056,.051,.042],fw,16,False));ws=Surf([H_-d*.205,H_-d*.012],[(.0565,)*2,(.0425,)*2],fw)
        for k in range(4):strip(P,'wrap2',ws,[(.14+.21*k,-PI),(.08+.21*k,0),(.17+.21*k,PI)],.0018,.003,.001,8)
        for z,r_,w_ in((.195,.0640,.016),(.040,.0530,.013)):e=H_-d*z;P['brass'].add(*tube([e-d*w_,e-d*(w_-.004),e+d*(w_-.004),e+d*w_],[r_*.93,r_,r_*.985,r_*.92],fw,18,False));b_=e+o*(r_+.003);P['brass2'].add(*sphere(b_,(.010,)*3,CM,6,8))
        plate(P,'brass',H_-d*.118+o*.050,xx,-d,[(-.030,-.092),(.030,-.092),(.044,-.05),(.048,.06),(.030,.100),(-.030,.100),(-.048,.06),(-.044,-.05)],.020,7.);plate(P,'brass2',H_-d*.150+o*.071,xx,-d,[(-.020,-.024),(.020,-.024),(.024,.044),(-.024,.044)],.008,5.)
        so_=H_-d*.094+o*.086;G['spool'+Ls]=so_;G['fdir'+Ls]=d
        P['wire'].add(*tube([so_-xx*.026,so_-xx*.018,so_+xx*.018,so_+xx*.026],[.022,.027,.027,.022],o,14,False))
        for q_ in(-1,1):P['brass'].add(*tube([so_+xx*q_*.026,so_+xx*q_*.036],[.034,.034],o,14,False));P['brass'].add(*tube([H_-d*.190+xx*q_*.050+o*.030,H_-d*.150+xx*q_*.052+o*.070,H_-d*.080+xx*q_*.048+o*.066,H_-d*.034+xx*q_*.040+o*.030],[.0085]*4,o,7))
        hand2(P['glove'],P['hand'],H_+g['f']*.030,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L','J'+Ls,1.1);b_=nz(-g['n']);c_=H_+g['f']*.034;plate(P,'brass',c_+b_*.022,np.cross(g['f'],b_),g['f'],[(-.036,-.026),(.036,-.026),(.042,.014),(.030,.026),(-.030,.026),(-.042,.014)],.014,5.)
        an_,u_,ft=bootset(P,G,g,c);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];X_=np.cross(f,uu)
        for k in range(4):e=an_+u_*(.030+.036*k)+ft*(.056+.002*k);P['strap'].add(*tube([e-X_*.030-u_*.007,e+ft*.004,e+X_*.030-u_*.007],[.0062]*3,u_,6))
      
        pp=curve3(g['hj'],g['kn'],an_+u_*.205,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.46,.60,.80,.92,1],[.094,.093,.081,.085,.095,.092,.064]);P['pants'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft);X=G['RT']@A([s*1.,0,0]);pc,pn=ps.at(4.3,np.arctan2((X+G['RT']@A([0,-.25,0]))@ps.U[4],(X+G['RT']@A([0,-.25,0]))@ps.S[4]),-.004);td=nz(g['kn']-g['hj']);xx=np.cross(-td,pn)
        plate(P,'pock',pc,xx,-td,[(-.046,.060),(.046,.060),(.046,-.074),(-.046,-.074)],.026,2.);plate(P,'pock',pc+pn*.020-td*.040,xx,-td,[(-.052,.026),(.052,.026),(.052,-.020),(-.052,-.020)],.014,2.)
        kp=[(t,a) for t,a in((7.0,-.42),(7.0,.42),(9.0,.44),(9.0,-.44))];V=[];V2=[]   # knee patch
        for t in np.linspace(6.9,9.1,6):
            for a in np.linspace(-.52,.52,7):x_,n_=ps.at(t,PI/2+a,.0035);V.append(x_)
        P['pock'].add(A(V),[(i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1) for i in range(5) for j in range(6)])
        soots(P,'soot2',ps,(([(2.4,PI/2-.9),(4.6,PI/2-.4)],.034),([(9.6,PI/2+.5),(11.6,PI/2+.9)],.030)),on-.0008);soots(P,'scuffp',ps,(([(5.4,PI/2+.6),(6.8,PI/2+.2)],.022),([(8.9,PI/2-.8),(10.4,PI/2-.5)],.022)),on)
        for a,t0 in((-.5,12.0),(.7,12.4),(2.4,12.0)):strip(P,'crease2',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0036]*4+[.0006]*4,.002)
        if s<0:strip(P,'belt2',ps,[(3.6,a) for a in np.linspace(-PI,PI,11)],.0125,.008,.002,3);x_,n_=ps.at(3.6,PI/2-.2,.008);plate(P,'buckk',x_,np.cross(-td,n_),-td,[(-.018,-.018),(.018,-.018),(.018,.018),(-.018,.018)],.008)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.055,.02,-.02,-.055,-.080,-.092)],[(.126,.096),(.136,.104),(.142,.110),(.120,.094),(.077,.064),(.02,.02)],fw,26,False));beltset(P,G,pt,L,hx,wv,fw,r=.92,drop=.040,r2=.96)
    return G,ac.end()
# ================================================================ AURELIUS
AU_=dict(name='aurelius',hipz=.95,th=.430,sh=.420,torso=.565,neck=.104,nw=.94,ua=.286,fa=.268,shx=.205,hx=.088,head=.142,hs=.98,fs=1.16)
AUM=dict(head='auface',skin='auskin',neck='auskin',hair='auhair',under='auhair',shine='auhair2',shirt='aublk',crease='aublk2',coat='aucoat',lin='aulin',trim='augold',gold='augold',gold2='augold2',soot2='ausoot2',sash='aulin',sash2='aulin2',hand='auskin',pants='aublk',crease2='aublk2',boot='auboot',strap='auboot2',scuffp='ausoot',crease3='aucoat2')
CK3=(.80,1.05,1.05,.80,.0)
AUH=[]
for i,x in enumerate(np.linspace(-.74,.74,6)):AUH.append(((x*.90,-.60+.34*x*x,.76-.16*x*x-(.08 if abs(x)<.2 else 0)),(x*1.04,-.66+.40*x*x,1.27-.80*x*x),(x*.94,.46,1.20-.50*x*x),.262-.12*x*x,'hair',CK3))
for i,x in enumerate(np.linspace(-.78,.78,8)):AUH.append(((x*.60,-.05,1.00),(x*.92,.50,1.36-.50*x*x),(x*.90,.98-.12*x*x,.40-.14*(i%2)),.225,'hair',CK3))
for i,x in enumerate(np.linspace(-.80,.80,6)):AUH.append(((x*.6,.45,.80),(x*.86,.92,.52),(x*.62,.74-.10*x*x,-.40-.08*(i%2)),.215,'hair',CK3))
for s in(-1,1):AUH+=[((s*.62,-.34,.52),(s*.82,.00,.66),(s*.76,.66,.20),.140,'hair',CK3),((s*.68,-.20,.30),(s*.80,.06,.40),(s*.70,.52,-.18),.115,'hair',CK3),((s*.20,.66,1.10),(s*.36,1.04,1.10),(s*.50,1.24,.78),.150)]
AUF=[((.16,-.56,.78),(.30,-.80,.66),(.33,-.655,.22),.060),((-.18,-.56,.78),(-.34,-.80,.66),(-.41,-.625,.16),.068),((.27,-.53,.76),(.47,-.72,.62),(.50,-.575,.24),.050)]   # loose strands on the forehead
AUU=[((.02,-.56,.80),(-.04,-.84,.66),(-.08,-.665,.06),.095),((-.26,-.52,.78),(-.56,-.74,.62),(-.60,-.50,-.12),.105),((.30,-.50,.78),(.60,-.70,.62),(.64,-.46,-.08),.105)]   # and the mess after the fight
def aurelius(ac,p):
    c=AU_;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind'];wt=p['wt'];ms=p['scf']
    hcap(P,G,r,'under',1.045,lambda b:(-.50 if sin(b)>.25 else np.interp(sin(b),[-1,-.80,-.42,-.30,.05,.25],[.60,.76,.66,.10,-.16,-.50])));hcap(P,G,r,'hair',1.10,lambda b:np.interp(sin(b),[-1,-.82,-.5,0,1],[.62,.78,.68,.40,.10]))
    for i,h in enumerate(AUH):blade(P,G,r,h[0],h[1],h[2],h[3],'hair',.30 if len(h)<6 else .36,wv*(.030+.012*sin(i*2.1+wt)),10,h[5] if len(h)>5 else (.95,1.08,.95,.58,.0))
    for i,h in enumerate(AUF):blade(P,G,r,*h,'hair',.34,wv*(.016+.010*sin(i*2.1+wt)))
    for i,h in enumerate(AUU):blade(P,G,r,h[0],tuple(A(h[0])+(A(h[1])-A(h[0]))*max(.05,ms)),tuple(A(h[0])+(A(h[2])-A(h[0]))*max(.05,ms)),h[3]*max(.05,ms),'hair',.32,wv*(.020+.012*sin(i*2.6+wt))*ms)
    P['shine'].add(*sphere(HID,(.001,)*3,np.eye(3),4,6))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.005,.030]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2+s*a
    sr_=[(.130,.100),(.122,.092),(.119,.090),(.124,.094),(.136,.104),(.149,.114),(.157,.114),(.144,.096),(.080,.072)];P['shirt'].add(*tube([L(0,-.35),L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex],sr_,fw,30,False));P['shirt'].add(*tube([ex-CM@A([0,0,.012]),G['nk']+CM@A([0,.008,.016]),G['nk']+CM@A([0,.006,.030]),G['nk']+CM@A([0,.006,.034])],[(.082,.077),(.071,.070),(.071,.070),(.064,.063)],fw,22,False))
    ts=Surf([pt[1],pt[2],pt[3],pt[4],pt[5]],sr_[2:7],fw)
    for a in(-.34,.34):strip(P,'crease',ts,[(3.4,an(1,a*1.2)),(2.4,an(1,a*1.4)),(1.4,an(1,a*.7))],[.0008]*3+[.0026]*5+[.0008]*3,.002)
    strip(P,'crease',ts,[(2.5,an(1,-.46)),(2.35,an(1,0)),(2.5,an(1,.46))],[.0006]*3+[.0022]*5+[.0006]*3,.002)
    # sash
    P['sash'].add(*tube([L(0,-.15),L(0,.05),L(0,.95),L(1,.15)],[(.134,.104),(.138,.108),(.134,.104),(.126,.097)],fw,28,False));ss=Surf([L(0,-.15),L(0,.05),L(0,.95),L(1,.15)],[(.139,.109),(.143,.113),(.139,.109),(.131,.102)],fw)
    for t0,t1 in((.75,1.15),(1.5,1.25),(2.1,1.75)):strip(P,'sash2',ss,[(t0,an(1,-1.2)),((t0+t1)/2,an(1,-.2)),(t1,an(1,1.2))],.0034,.004)
    # long split coat, open in front
    yoke(P,'coat',G,CM,.094);CPb=[L(0,-.10),L(0,.5),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6]+CM@A([0,0,.006]),ex+CM@A([0,0,-.004])];cr=A([(.168,.138),(.160,.130),(.157,.127),(.160,.128),(.170,.134),(.180,.140),(.186,.138),(.152,.111),(.097,.087)]);op=A([.66,.64,.62,.60,.58,.54,.50,.52,.66])
    P['coat'].add(*shell(CPb,cr,-PI/2+op-2*PI,-PI/2-op,.013,fw,46));P['lin'].add(*shell(CPb,cr-.0155,-PI/2+op-2*PI,-PI/2-op,.004,fw,46));sf=Surf(CPb,cr,fw)
    for s in(1,-1):
        panel(P,'coat',sf,[(3.0,an(s,.56),an(s,.62)),(4.4,an(s,.52),an(s,.86)),(5.4,an(s,.48),an(s,1.06)),(5.9,an(s,.50),an(s,.92)),(7.2,an(s,.60),an(s,1.02))],.016,.012,'trim',.0060,9,3,fw)
        ed=[sf.at(t,an(s,np.interp(t,range(9),op)),.002)[0] for t in np.linspace(0,3.2,7)];P['trim'].add(*tube(ed,[.0070]*7,fw,6))
        x,n=sf.at(5.0,an(s,.92),.030);P['trim'].add(*sphere(x,(.0125,)*3,CM,6,8));x,n=sf.at(4.1,an(s,.78),.026);P['trim'].add(*sphere(x,(.0105,)*3,CM,6,8))
        for a in(1.3,2.0):strip(P,'crease3',sf,[(1.2,an(s,a)),(2.6,an(s,a*1.02)),(4.2,an(s,a*1.1))],[.0006]*3+[.0026]*5+[.0006]*3,.002)
    strip(P,'crease3',sf,[(6.0,PI/2),(3.4,PI/2),(1.0,PI/2)],.0016,.002,.001,5);strip(P,'trim',sf,[(1.4,PI/2-.62),(1.4,PI/2),(1.4,PI/2+.62)],.0125,.006,.002,5)
    for a in(-.5,.5):x,n=sf.at(1.4,PI/2+a,.008);P['gold2'].add(*sphere(x,(.010,)*3,CM,6,8))
    on=.0035 if ms>.5 else -.016
    for L_,w_ in(([(4.9,an(1,1.10)),(4.0,an(1,1.50))],.030),([(3.2,an(-1,.75)),(2.2,an(-1,1.15))],.028),([(2.0,an(1,.80)),(1.2,an(1,1.35))],.024),([(5.3,an(1,1.7)),(4.6,an(1,2.1))],.018)):strip(P,'scuffp',sf,L_,np.array([.001,.55,.95,.8,.5,.001])*w_,.003,on)
    soots(P,'soot2',sf,(([(5.2,an(1,1.25)),(3.6,an(1,1.55))],.048),([(3.4,an(-1,.95)),(1.8,an(-1,1.3))],.050),([(4.6,an(-1,1.7)),(3.0,an(-1,2.1))],.046),([(5.4,an(1,2.7)),(3.4,an(1,2.95))],.056)),on-.0008)
    collar(P,'coat','lin','trim',ex,CM,(.099,.089),(.178,.124),.150,2.12,.044,.013,.034)
    KP=[L(0,.55),pt[0]+hx@A([0,.0,-.05])+wv*.04,pt[0]+hx@A([0,.01,-.20])+wv*.22,pt[0]+hx@A([0,.02,-.36])+wv*.50,pt[0]+hx@A([0,.035,-.50])+wv*.86,pt[0]+hx@A([0,.05,-.635])+wv*1.22];kr=A([(.157,.127),(.180,.149),(.224,.188),(.272,.234),(.312,.276),(.344,.308)]);kf=Surf(KP,kr,fw);td_=nz(KP[-1]-KP[-2])
    for s in(1,-1):
        a0=A([.62,.66,.74,.82,.90,.98]);a1=A([PI-.004,PI-.004,PI-.05,PI-.15,PI-.27,PI-.42]);n0={k:len(P[k].V) for k in('coat','lin','trim')};lo=(-PI/2+a0) if s>0 else(-PI/2-a1);hi=(-PI/2+a1) if s>0 else(-PI/2-a0);tt=lambda V,sd:ragged(V,6,48,5,td_,.085*ms,sd) if ms>.3 else V
        v_,f_=shell(KP,kr,lo,hi,.013,fw,24);P['coat'].add(tt(v_,3+s),f_);v_,f_=shell(KP,kr-.0155,lo,hi,.004,fw,24);P['lin'].add(tt(v_,3+s),f_)
        strip(P,'trim',kf,[(i,an(s,a0[i]+.010)) for i in range(6)],.0095,.006,.001,3);strip(P,'trim',kf,[(4.93-(.35*ms),an(s,.99)),(4.93-.35*ms,an(s,1.55)),(4.93-.35*ms,an(s,2.1)),(4.93-.35*ms,an(s,PI-.42))],.0095,.006,.001,5);strip(P,'trim',kf,[(5,an(s,PI-.42)),(4,an(s,PI-.27)),(3,an(s,PI-.15)),(2,an(s,PI-.05))],.0080,.006,.001,3);sg_=[(G[L_]['hj'],G[L_]['kn']) for L_ in'LR']+[(G[L_]['kn'],G[L_]['kn']*.45+G[L_]['an']*.55) for L_ in'LR'];pushout(P,('coat',),n0,sg_,.112);pushout(P,('lin',),n0,sg_,.100);pushout(P,('trim',),n0,sg_,.117)
    soots(P,'soot2',kf,(([(4.6,an(1,1.3)),(3.0,an(1,1.6))],.060),([(4.4,an(-1,1.8)),(2.6,an(-1,2.1))],.066),([(4.7,an(1,2.5)),(3.4,an(1,2.7))],.056)),on-.0008)
    # sash tails
    for k,(x_,L0,w_) in enumerate(((.075,.40,.030),(.045,.30,.026))):
        u=np.linspace(0,1,9);b=pt[0]+hx@A([x_,-.128,.02]);C_=b+hx@A([0,0,-1.])*(L0*u)[:,None]+hx@A([0,-1.,0])*(.02*np.sin(u*2))[:,None]+(wv*1.0)*(u**1.6)[:,None]*(.9+.2*sin(wt*.5+k));ribbon(P,'sash' if k==0 else 'sash2',C_,w_*(1+.25*u),np.repeat((hx@A([1.,.12,0]))[None],9,0))
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],15,.26);sr=np.interp(np.linspace(0,1,15),[0,.12,.38,.55,.75,.90,1],[.074,.078,.067,.063,.063,.062,.062]);P['coat'].add(*tube(q[:14],sr[:14],fw,22,False));d=nz(g['h']-g['el']);ssf=Surf(q,np.stack([sr,sr],1),fw);ad=nz(g['el']-g['sh'])
        for t0,b0 in((6.2,.4),(7.4,2.6),(6.8,-1.6)):strip(P,'crease3',ssf,[(t0,b0),(t0+.7,b0+.5),(t0+1.2,b0+1.1)],[.0006]*3+[.0034]*4+[.0006]*4,.002)
        for t0,b0,w_ in((4.6,.4,.020),(8.0,2.4,.022),(9.4,-1.2,.015)):strip(P,'scuffp',ssf,[(t0,b0),(t0+1.6,b0+.5)],np.array([.001,.6,1.,.7,.4,.001])*w_,.003,on)
        pauldron(P,g,s,CM,ad)
        soots(P,'soot2',ssf,(([(3.4,-.6),(5.6,.1)],.034),([(8.4,1.4),(10.6,1.9)],.034),([(6.6,2.8),(8.6,3.3)],.028)),on-.0008)
        e=g['h']-d*.030;P['coat'].add(*tube([e-d*.052,e-d*.044,e+d*.012,e+d*.018],[.064,.071,.077,.070],fw,20,False))
        for z in(.050,-.008):P['trim'].add(*tube([e-d*(z+.005),e-d*(z-.006)],[.0735+(.0045 if z<0 else 0)]*2,fw,20,False))
        P['lin'].add(*tube([e+d*.006,e+d*.0165],[.058,.066],fw,16,True))
        hand2(P['hand'],P['hand'],g['h']+g['f']*.034,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L','A'+Ls,1.15)
        an_,u_,ft=bootset(P,G,g,c);P['boot'].add(*tube([an_+u_*.18,an_+u_*.20,an_+u_*.330,an_+u_*.345],[.066,.070,.079,.073],ft,18,False));P['strap'].add(*tube([an_+u_*.325,an_+u_*.342],[.0815]*2,ft,18,False))
        pp=curve3(g['hj'],g['kn'],an_+u_*.30,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.5,.72,.88,.96,1],[.090,.088,.075,.076,.076,.072,.064]);P['pants'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft)
        for a,t0 in((-.5,10.4),(.6,10.8),(.1,7.0)):strip(P,'crease2',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0034]*4+[.0006]*4,.002)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.05,.02,-.03,-.07,-.095,-.108)],[(.122,.094),(.129,.100),(.134,.105),(.114,.090),(.075,.062),(.02,.02)],fw,26,False))
    return G,ac.end()
FLAT.update('brass2 gold'.split())
