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
def hand(pt,c,f,n,s,kind,left):
    f=nz(f);n=nz(n-f*(np.dot(n,f)));x=np.cross(f,n)*(1 if left else -1);w=.0215*s   # x: towards the thumb
    def fin(o,k,curl,L=.085,r=1.):
        P=[o]
        a=0
        for i in range(4):
            a+=curl/4;P.append(P[-1]+(f*cos(a)+n*sin(a))*L*s/4)
        return tube(P,[w*r]*4+[w*r*.86],n,8)
    M=np.stack([x,f,n],1);pt.add(*sphere(c,(.052*s,.05*s,.034*s),M,8,12))
    cu={'fist':(4.3,)*4,'open':(.25,.15,.15,.3),'point':(.05,4.3,4.3,4.3),'three':(.1,.05,.1,4.3),'relax':(1.3,1.5,1.7,1.9)}[kind]
    for i in range(4):
        k=1.5-i;sp=(.16*k if kind in('open','three') else 0);o=c+f*.036*s+x*(k*.0265*s);f0=f
        f=nz(f0+x*sp);pt.add(*fin(o,i,cu[i],(.105,.115,.105,.088)[i]*(1.18 if cu[i]<1 else 1)));f=f0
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
D0=dict(root=A([0.,0,0]),yaw=0.,tilt=0.,roll=0.,hip=A([0.,0,0]),hyaw=0.,hroll=0.,bend=0.,side=0.,twist=0.,hy=0.,hp=0.,hr=0.,HL=A([.36,-.06,-.42]),HR=A([-.36,-.06,-.42]),FL=A([.13,0,0]),FR=A([-.13,0,0]),fyL=.25,fyR=-.25,fpL=0.,fpR=0.,
 kL='relax',kR='relax',face=0,wL=None,wR=None,fL=None,fR=None,nL=None,nR=None,eL=A([.7,.75,-.5]),eR=A([-.7,.75,-.5]),knL=A([.25,-1.,0]),knR=A([-.25,-1.,0]),wind=A([0.,0,0]),wt=0.,scorch=0.,scuff=0,sq=1.,anchor=None,cen=.95)
def pose(**k):p=dict(D0);p.update({a:(A(b,float) if isinstance(b,(tuple,list)) and a not in('kL','kR','anchor') else b) for a,b in k.items()});return p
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
    hipL=A([0,0,c['hipz']])+p['hip'];HR_=RZ(p['hyaw'])@RY(p['hroll']);SP=[];M=HR_;q=hipL.copy();n=6
    for i in range(n+1):
        SP.append((q.copy(),M.copy()))
        if i<n:M=M@RZ(p['twist']/n)@RX(p['bend']/n)@RY(p['side']/n);q=q+M@A([0,0,c['torso']*p['sq']/n])
    ch,CM=SP[-1];nk=ch+CM@A([0,-.012,c['neck']]);HM=CM@RX(-p['bend']*.55)@RZ(p['hy']-p['twist']*.4)@RX(p['hp'])@RY(p['hr']-p['side']*.4);hc=nk+HM@A([0,-.015,c['head']*.93])
    G=dict(RT=R,W=W,SP=[(W(a),R@m) for a,m in SP],ch=W(ch),CM=R@CM,nk=W(nk),HM=R@HM,hc=W(hc),hip=W(hipL),HMx=R@HR_)
    for s,L in((1,'L'),(-1,'R')):
        sh=W(ch+CM@A([s*c['shx'],0,-.055]));h=p['w'+L]
        if h is None:h=W(ch+CM@(p['H'+L]+A([0,0,0])))
        el=ik(sh,h,c['ua'],c['fa'],G['CM']@p['e'+L]);hj=W(hipL+HR_@A([s*c['hx'],0,-.02]));f=p['F'+L];an=W(f+A([0,0,.085*c['fs']*1.0]));fy,fp=p['fy'+L],p['fp'+L];FM=R@RZ(fy)@RX(fp)
        kn=ik(hj,an,c['th'],c['sh'],R@p['kn'+L]);G[L]=dict(sh=sh,el=el,h=h,hj=hj,kn=kn,an=an,FM=FM,sole=an-FM@A([0,0,.085*c['fs']]))
        d=nz(h-el);G[L]['f']=d if p['f'+L] is None else nz(p['f'+L]);G[L]['n']=(G['CM']@A([-s*1.,-.25,0])) if p['n'+L] is None else nz(p['n'+L])
    return G
class Actor:
    def __init__(s,c,mats):s.c=c;s.parts={k:Part(k,m) for k,m in mats.items()}
    def begin(s):
        for q in s.parts.values():q.V=[];q.n=0
    def end(s):
        o={}
        for k,q in s.parts.items():q.done=True;o[k]=np.concatenate(q.V)
        return o
def legs(P,G,c,rt,rk,rs,rc,mat='pants'):
    for L in'LR':
        g=G[L];pt=curve3(g['hj'],g['kn'],g['an']+(g['kn']-g['an'])*.02,13,.3);n=len(pt);r=np.interp(np.linspace(0,1,n),[0,.25,.5,.8,1],[rt,rt,rk,rs,rc]);P[mat].add(*tube(pt,r,G['RT']@A([0,-1.,0]),22))
def headparts(P,G,c):
    r=c['head'];n,m=26,40;V=[]
    for i in range(n):
        a=PI*(i+.25)/(n-.5);z=-cos(a);w=sin(a)
        for j in range(m):
            b=2*PI*j/m;k=1-.10*max(0,-z)**1.6;V.append((w*cos(b)*r*.98*k,w*sin(b)*r*.96*k,z*r*1.05))
    V=A(V);P['head'].uv0=V.copy();P['head'].add(V@G['HM'].T+G['hc'],gridf(n,m))
    for s in(1,-1):P['skin'].add(*sphere(G['hc']+G['HM']@A([s*r*.98,r*.08,-r*.08]),(r*.13,r*.17,r*.24),G['HM'],8,12))
    P['skin'].add(*tube([G['ch']+G['CM']@A([0,0,-.05]),G['nk'],G['hc']-G['HM']@A([0,0,r*.6])],[.075*c['hs'],.066*c['hs'],.066*c['hs']],(0,1,0),14))
def lock(P,G,r,base,mid,tip,w,fl=.6,wv=0,part='hair'):   # a lock of hair in head units
    h=lambda v:G['hc']+G['HM']@(A(v,float)*r);b,m,t=h(base),h(mid),h(tip)+wv;u=np.linspace(0,1,8);C=(1-u)[:,None]**2*b+(2*u*(1-u))[:,None]*m+u[:,None]**2*t;rr=w*r*(1-u)**.75*(1+.25*np.sin(u*PI))+.0006;P[part].add(*tube(C,np.stack([rr,rr*fl],1),G['HM']@A([0,0,1.]),14))
def scalp(P,G,r,z0,part='hair',k=1.045,fz=.25):   # hair cap: everything above a line that is higher in front
    n,m=9,30;V=[]
    for i in range(n):
        for j in range(m):
            b=2*PI*j/m;fr=max(0,-sin(b));lo=z0+(fz-z0)*fr**.8;z=lo+(.995-lo)*(i/(n-1))**.8;w=np.sqrt(max(0,1-z*z));V.append((w*cos(b)*r*.98*k,w*sin(b)*r*.96*k,z*r*1.05*k))
    P[part].add(A(V)@G['HM'].T+G['hc'],gridf(n,m))
# ---------------------------------------------------------------- KADE
KM=dict(head='kface',skin='white',hair='amber',visor='visor',band='gold',tank='cream',jacket='charcoal',trim='gold',pants='olive',pocket='olive2',shoe='white2',sole='gold',steel='silver')
_r=np.random.RandomState(4)
KL=[]
for i in range(26):   # swept-up spiky crop, leaning to one side
    a=_r.uniform(0,2*PI);e=_r.uniform(.28,1.0);x,y=cos(a)*e*.72,sin(a)*e*.62+.05;z=np.sqrt(max(.05,1-x*x-y*y))
    KL.append(((x,y,z*.98),(x*1.25+.05,y*1.15-.05,z*1.28+.1),(x*1.55+.30+_r.uniform(-.08,.08),y*1.35-.18*(y<0),z*1.35+.34+_r.uniform(-.1,.16)),_r.uniform(.17,.25)))
KL+=[((x,-.60,.80),(x*1.25+.02,-.92,1.22),(x*1.5+.40,-.92-.12*(i%2),1.36+.20*((i*2)%3)/2),w) for i,(x,w) in enumerate(((-.62,.17),(-.36,.23),(-.08,.20),(.20,.24),(.48,.19),(.66,.15)))]
def kade(ac,p):
    c=K;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);scalp(P,G,r,-.12,k=1.05,fz=.58);wv=p['wind']
    for i,(b,m,t,w) in enumerate(KL):lock(P,G,r,b,m,t,w,.62,wv*(.7+.3*sin(i*2.1+p['wt'])))
    # dealer's visor: gold band, see-through green brim
    H=G['HM'];ho=lambda v:G['hc']+H@(A(v,float)*r);P['band'].add(*ring(ho((0,0,.57)),r*.93,r*.055,H@RX(.10),40,8))
    V=[];n=17
    for th in(0,1):
        for ri in(0,1):
            for j in range(n):
                a=-PI+.32+(PI-.64)*j/(n-1);q=1.0+.62*ri*(sin(-a)**.5);V.append((cos(a)*(.90+.12*ri),sin(a)*q*.93,.57-.22*ri*sin(-a)-.03*th))
    F=[];ix=lambda t,ri,j:(t*2+ri)*n+j
    for j in range(n-1):F+=[(ix(0,0,j),ix(0,1,j),ix(0,1,j+1),ix(0,0,j+1)),(ix(1,0,j),ix(1,0,j+1),ix(1,1,j+1),ix(1,1,j)),(ix(0,1,j),ix(1,1,j),ix(1,1,j+1),ix(0,1,j+1))]
    P['visor'].add(A(V)*r@H.T+G['hc'],F)
    P['trim'].add(*ring(ho((1.04,.06,-.37)),r*.10,r*.024,H@RY(PI/2),16,7))
    # torso
    S=G['SP'];pt=[a for a,_ in S];ex=G['ch']+G['CM']@A([0,0,.03]);fw=G['CM']@A([0,1.,0]);PT=[pt[0]+(pt[1]-pt[0])*.35,pt[0]+(pt[1]-pt[0])*.55]+pt[1:]+[ex];rr=[(.150,.113),(.150,.113),(.146,.108),(.15,.11),(.162,.118),(.172,.122),(.165,.112),(.125,.09),(.08,.07)]
    v,f=tube(PT,rr,fw,32,False);P['tank'].add(v,f)
    # jacket: open in front (front is -Y => angle -90deg in this frame)
    JP=[pt[1]+(pt[2]-pt[1])*.4]+pt[2:]+[ex+G['CM']@A([0,0,.012])];jr=A([(.192,.150),(.188,.147),(.196,.150),(.206,.152),(.200,.142),(.168,.115),(.10,.088)]);op=A([.62,.60,.56,.52,.50,.55,.75]);sg=1
    P['jacket'].add(*shell(JP,jr,-PI/2+op-2*PI,-PI/2-op,.018,fw,30))
    P['trim'].add(*shell([JP[0],JP[0]+(JP[1]-JP[0])*.32],jr[:1].repeat(2,0)+.004,-PI/2+op[0]-2*PI,-PI/2-op[0],.02,fw,30))
    col=[ex+G['CM']@A(v) for v in((0,.0,-.012),(0,.006,.045))];P['jacket'].add(*shell(col,A([(.112,.10),(.128,.116)]),-PI/2+.7-2*PI,-PI/2-.7,.018,fw,18))
    for L in'LR':
        g=G[L];sd=1 if L=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],13,.3);n=len(q);j=8
        cu=q[:j+1];P['jacket'].add(*tube(cu,np.interp(np.linspace(0,1,j+1),[0,.3,.7,1],[.078,.074,.07,.073]),fw,20))
        e=q[j];d=nz(q[j+1]-q[j-1]);P['jacket'].add(*tube([e-d*.03,e+d*.018],[.08,.08],fw,14,False))
        P['skin'].add(*tube(q[j-1:]-0,np.interp(np.linspace(0,1,n-j+1),[0,1],[.05,.039]),fw,12))
        hand(P['skin'],g['h']+g['f']*.025,g['f'],g['n'],c['hs'],p['k'+L],L=='L')
        shoe(P['shoe'],P['sole'],g['sole'],g['FM']@A([0,-1.,0]),g['FM']@A([0,0,1.]),c['fs'])
        k=g['kn']*.55+g['hj']*.45+G['RT']@A([sd*.075,0,0]);u=nz(g['hj']-g['kn']);P['pocket'].add(*tube([k-u*.06,k+u*.055],[(.055,.062),(.055,.062)],G['RT']@A([0,1.,0]),12,True,.8))
    hx=G['HMx'];P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.048,.0,-.035,-.062,-.080,-.088)],[(.162,.125),(.168,.128),(.158,.118),(.125,.094),(.075,.06),(.02,.02)],fw,26,False))
    legs(P,G,c,.098,.09,.088,.10)
    a=pt[0]+hx@A([.165,-.04,.02]);b=pt[0]+hx@A([.13,.09,.02]);u=np.linspace(0,1,12)[:,None];ca=a*(1-u)+b*u+(hx@A([.10,.0,-.0]))*(4*u*(1-u))*.5+A([0,0,-.17])*4*u*(1-u);P['steel'].add(*tube(ca,[.0095]*12,(0,0,1),7))
    return G,ac.end()
# ---------------------------------------------------------------- TORREN, storm chaser with a ship's anchor
TM=dict(head='tface',skin='white',hair='violet',streak='white2',gog='brass',lens='lens',shirt='navy',coat='rain',pants='slate',belt='brass',glove='teal',boot='bootm',sole='rubber',anchor='iron',grip='rope')
_r=np.random.RandomState(9);TL=[]
for i in range(24):   # long hair blown straight back
    a=_r.uniform(-.15,PI+.15);e=_r.uniform(.25,1);x,y=cos(a)*e*.86,sin(a)*e*.6;z=np.sqrt(max(.03,1-x*x-y*y))
    TL.append(((x,y,z),(x*1.2,y*1.1+.55,z*1.12+.10),(x*1.15,y+1.25+_r.uniform(-.15,.3),z*.75+_r.uniform(-.2,.15)),_r.uniform(.2,.29)))
TL+=[((x,-.60,.80),(x*1.35,-.66,1.38+h),(x*1.6,.45,1.50-.25*abs(x)+h),w) for x,w,h in((-.66,.19,-.05),(-.38,.25,.05),(-.10,.22,.14),(.16,.24,.02),(.64,.20,-.05))]
TS=[((.38,-.68,.66),(.52,-.7,1.28),(.6,.45,1.38),.13)]
def anchorM(an):   # an: (centre xyz, axis towards the flukes, side dir)
    c,ax,sd=A(an[0],float),nz(an[1]),A(an[2],float);sd=nz(sd-ax*(sd@ax));return c,ax,sd
def torren(ac,p):
    c=T;p=dict(p);an=p['anchor']
    if an is not None:
        ac_,ax,sd=anchorM(an);sl,sr=an[3]   # where each hand holds the shank
        p['wL']=ac_+ax*sl;p['wR']=ac_+ax*sr;p['kL']=p['kR']='fist'
    G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);wv=p['wind']
    scalp(P,G,r,-.30,k=1.05,fz=.66)
    for i,(b,m,t,w) in enumerate(TL):lock(P,G,r,b,m,t,w,.55,wv*(.7+.3*sin(i*1.7+p['wt'])))
    for b,m,t,w in TS:lock(P,G,r,b,A(m)+A([0,0,.06]),A(t)+A([0,0,.06]),w,.7,wv,'streak')
    H=G['HM'];ho=lambda v:G['hc']+H@(A(v,float)*r);hs=ho((0,.95,.15))
    # goggles pushed up on the forehead
    P['belt'].add(*ring(ho((0,0,.53)),r*.95,r*.045,H@RX(.12),40,8))
    for s in(1,-1):
        M=H@RX(PI/2-.52)@RY(0);q=ho((s*.33,-.90,.70));M=H@RZ(s*.30)@RX(PI/2+.0)@RX(-.45);P['gog'].add(*ring(q,r*.225,r*.07,M,22,8));P['lens'].add(*sphere(q,(r*.21,r*.21,r*.07),M,7,16))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,0,.035]);PT=[pt[0]+(pt[1]-pt[0])*.12,pt[0]+(pt[1]-pt[0])*.4]+pt[1:]+[ex]
    P['shirt'].add(*tube(PT,[(.17,.13),(.192,.152),(.19,.148),(.205,.155),(.228,.165),(.245,.17),(.235,.155),(.17,.12),(.09,.085)],fw,26,False))
    P['belt'].add(*tube([pt[0]+hx@A([0,0,.02]),pt[0]+hx@A([0,0,.075])],[(.203,.165)]*2,fw,24,False));P['gog'].add(*sphere(pt[0]+hx@A([0,-.172,.048]),(.045,.018,.04),hx,7,12))
    # raincoat with a skirt that swings
    dn=lambda z,k:pt[0]+hx@A([0,.02+.05*k,-z])+wv*k*.55+(G['RT']@A([0,.05*k,0]))
    CP=[dn(.50,1.),dn(.36,.7),dn(.22,.42),dn(.08,.15)]+[pt[0]+(pt[1]-pt[0])*.3]+pt[1:]+[ex+CM@A([0,0,.015])];cr=A([(.345,.30),(.315,.275),(.285,.245),(.255,.215),(.236,.198),(.238,.196),(.252,.20),(.272,.206),(.285,.206),(.27,.19),(.20,.145),(.115,.105)]);op=A([.80,.74,.68,.62,.58,.56,.54,.52,.50,.50,.55,.72])
    P['coat'].add(*shell(CP,cr,-PI/2+op-2*PI,-PI/2-op,.022,fw,36))
    u=np.linspace(-2.35,2.35,14);hd=[ex+CM@A([sin(a)*.155,cos(a)*.15+.035,.02+.05*cos(a)]) for a in u];P['coat'].add(*tube(hd,.042+.03*np.cos(u*.55)**2,CM@A([0,0,1.]),12))
    for L in'LR':
        g=G[L];q=curve3(g['sh'],g['el'],g['h'],13,.3);n=len(q);j=9;P['coat'].add(*tube(q[:j+1],np.interp(np.linspace(0,1,j+1),[0,.3,.7,1],[.108,.10,.092,.098]),fw,20))
        P['glove'].add(*tube(q[j-1:],np.interp(np.linspace(0,1,n-j+1),[0,.35,1],[.078,.07,.052]),fw,12));e=q[j];d=nz(q[j+1]-q[j-1]);P['glove'].add(*tube([e+d*.012,e+d*.04],[.085,.085],fw,14,False))
        f,nn=g['f'],g['n'];ce=g['h']+f*.03
        if an is not None:   # fingers wrap around the shank
            fa=nz(g['h']-g['el']);nn=fa-ax*(fa@ax);nn=nz(nn) if np.linalg.norm(nn)>.05 else sd;f=np.cross(ax,nn)*(1 if L=='L' else -1);ce=g['h']-nn*.045*c['hs']-f*.02*c['hs']
        hand(P['glove'],ce,f,nn,c['hs'],p['k'+L],L=='L')
        shoe(P['boot'],P['sole'],g['sole'],g['FM']@A([0,-1.,0]),g['FM']@A([0,0,1.]),c['fs']);k=g['an']+(g['kn']-g['an'])*.5
        P['boot'].add(*tube([g['an']-(g['kn']-g['an'])*.05,g['an']+(g['kn']-g['an'])*.3,k],[.082,.09,.098],G['RT']@A([0,-1.,0]),14,False));P['belt'].add(*tube([k-(g['kn']-g['an'])*.04,k+(g['kn']-g['an'])*.02],[.106,.106],G['RT']@A([0,-1.,0]),14,False))
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.032,.0,-.045,-.080,-.104,-.114)],[(.198,.158),(.202,.158),(.190,.146),(.150,.114),(.09,.072),(.025,.025)],fw,26,False));legs(P,G,c,.122,.112,.10,.085)
    if an is None:an=((0,0,-50),(0,0,1),(1,0,0),(0,0));ac_,ax,sd=anchorM(an)
    G['anc']=(ac_,ax,sd);ups=np.cross(ax,sd);M=np.stack([sd,ups,ax],1);pp=lambda x,y,z:ac_+M@A([x,y,z],float);an_=P['anchor']
    an_.add(*tube([pp(0,0,-.86),pp(0,0,0),pp(0,0,.80)],[.036,.042,.055],sd,12));an_.add(*ring(pp(0,0,-.98),.105,.026,M@RX(PI/2),22,8));an_.add(*tube([pp(-.27,0,-.74),pp(.27,0,-.74)],[.031,.031],ax,10))
    for s in(1,-1):an_.add(*sphere(pp(s*.29,0,-.74),.05,M,7,10))
    u=np.linspace(-1.12,1.12,17);an_.add(*tube([pp(sin(a)*.50,0,.36+cos(a)*.50) for a in u],.034+.034*np.cos(u*.9),ups,12))
    for s in(1,-1):
        b=A([sin(1.12)*.50*s,0,.36+cos(1.12)*.50]);t=nz(A([-.10*s,0,-.42]));o=A([s*1.,0,-.2]);V=[]
        for y in(-.018,.018):
            for x,z in((-.15,.05),(.17,.03),(.06,-.30)):V.append(pp(b[0]+s*x,y,b[2]+z))
        an_.add(A(V),[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)])
    P['grip'].add(*tube([pp(0,0,-.50),pp(0,0,.34)],[.047,.05],sd,12,False))
    return G,ac.end()
