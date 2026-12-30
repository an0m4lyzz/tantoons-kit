# THE PIER AND THE SEA UNDER IT. Dry set: the deck runs along x, top at z=0, open sea at z=WZ, the end of the pier is at x=X0.
# Wet set: its own space. Sand at z=0, surface at z=SURF, two concrete pilings joined by a low crossbeam along x.
# Cole fights from the left (-x), Zara from the right (+x); the main camera side is -y.
import numpy as np,math,random,shapely
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity
from scipy.spatial import ConvexHull
from geo import *
import rig
WZ=-3.0;X0,X1,Y0,Y1=-9.,40.,-7.4,2.8
for n_,a_,b_ in (('pl1','#D6B287','#a07c5a'),('pl2','#CDA779','#977351'),('pl3','#DFBE96','#a98663'),('pl4','#C89F70','#916b49')):mat(n_,a_,b_,rim=0)
mat('pseam','#7d5a3c','#5f422b',rim=0);mat('pgrain','#b88f64','#8d6a49',rim=0);mat('nail','#6e5a4a','#54453a',rim=0);mat('raw1','#F0D3A4','#bd9262',rim=.1);mat('raw2','#E2BC86','#ad8152',rim=.1)
mat('post','#B98F63','#7f5d3f',rim=.3);mat('postt','#DDBD93','#a88560',rim=.1);mat('beam','#9a7350','#6b4d35',rim=0);mat('rope','#D9C39A','#a58f68',rim=.1);mat('under','#5b7f92','#43677b',rim=0)
mat('sea1','#0AAFD0',em=1,fog=0);mat('sea2','#06B6D4',em=1,fog=0);mat('sea3','#1fc3dd',em=1,fog=0);mat('sea0','#0b86b6',em=1,fog=0);mat('seaH','#1677a8',em=1,fog=0);mat('wvw','#ffffff',em=1,fog=0);mat('wvl','#7fe6f2',em=1,fog=0);mat('wvd','#0595b8',em=1,fog=0);mat('wvs','#0E7490',em=1,fog=0)
mat('hill1','#5fae6b',em=1,fog=0);mat('hill2','#4c9860',em=1,fog=0);mat('hill3','#86a9b8',em=1,fog=0);mat('beach','#f3dfae',em=1,fog=0)
mat('cl1','#ffffff',em=1,fog=0);mat('cl2','#d8ecff',em=1,fog=0);mat('cl3','#b5dcff',em=1,fog=0)
mat('gap','#4d3018',em=1,fog=.6);mat('mag','#c7480a',em=1);mat('maghot','#FF6B00',em=1);mat('wood1','#E9C795','#ad8152',rim=.2);mat('wood2','#C99C68','#8b6440',rim=.2);mat('rub','#c3d3d6','#7e9aa4',rim=.2);mat('rub2','#a9bdc3','#6d8a96',rim=.2);mat('shellc','#F59E0B','#78350F',gloss=.4,rim=.6);mat('shellg','#C9820A','#6b2f0d',rim=.4);mat('glass','#F2FBFF',em=1,fog=0);mat('glass2','#BFE3FB',em=1,fog=0);mat('glass3','#8FCBF5',em=1,fog=0)
mat('conc','#b9d2d6','#6f9dab',rim=.25);mat('conc2','#9fbfc6','#5f8e9d',rim=0);mat('concd','#3f7486','#2f6072',rim=0);mat('barn','#eef6f2','#a5c3c4',rim=0);mat('barn2','#d6c9a8','#94a596',rim=0);mat('sand','#d9ecc9','#8fd0c8',rim=0);mat('sand2','#bfe0c4','#7fc4c1',rim=0);mat('caus','#f4ffef',em=1,fog=.8);mat('weed','#3fb58a','#1f7f74',rim=0);mat('weed2','#59c99a','#2b9082',rim=0);mat('stl','#7f95a6','#4e6a7c',gloss=.4,rim=.4)
mat('surfa','#53dff0',em=1,fog=.5);mat('surfb','#b6f6fc',em=1,fog=.25);mat('surfw','#ffffff',em=1,fog=.15);mat('spray','#ffffff','#bfe9f6',rim=0);mat('spray2','#d5f3fb','#9fdcee',rim=0)
polys=lambda g:[] if g.is_empty else [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
def tri2(g):   # any polygon, holes included -> exact triangles, all facing up
    o=[]
    for p in polys(g):
        for t in shapely.constrained_delaunay_triangles(p).geoms:c=list(t.exterior.coords)[:3];o.append(c if t.exterior.is_ccw else c[::-1])
    return o
def flat_(b,g,z,m):
    T=tri2(g)
    if T:V=A([(x,y,z) for c in T for x,y in c]);b.add(V,[(3*i,3*i+1,3*i+2) for i in range(len(T))],m,0,True,False)
def bank(az,el,W,H,seed,tilt=0.):
    q=random.Random(seed);S=[]
    for i in range(26):u=q.uniform(-1,1);r=H*(1-abs(u)**1.7*.80)*q.uniform(.30,.62);S.append(Point(u*W/2,q.uniform(-.42,.42)*H*(1-abs(u)*.7)).buffer(r,36))
    g=unary_union(S);k=1/max(.35,math.cos(math.radians(el)));return affinity.translate(affinity.scale(affinity.rotate(g,tilt),k,1,origin=(0,0)),az,el)
def hull(P,m,ink=1.,cast=True):   # convex flat-shaded stone from a cloud of points
    P=A(P,float);h=ConvexHull(P);c=P.mean(0);T=[]
    for f,e in zip(h.simplices,h.equations):T.append(f if np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])@e[:3]>0 else f[::-1])
    u,i=np.unique(A(T),return_inverse=True);return Mesh(P[u],i.reshape(-1,3),m,ink,True,cast=cast)
def rock(seed,s=1.,sh=(1,1,1),m='rub'):q=np.random.RandomState(seed);v=q.normal(size=(17,3));v/=np.linalg.norm(v,axis=1)[:,None];return hull(v*q.uniform(.72,1.05,(17,1))*A(sh)*s,m)
def move(m,R=np.eye(3),T=(0,0,0),k=1.):return Mesh.remake(m,(m.P*k)@A(R).T+A(T))
def bx(b,x0,x1,y0,y1,z0,z1,m,ink=.5,cast=True):b.add([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,ink,True,cast)
# ---- chunks: every flying piece has a full path and a resting place
def rocks_(n,seed,sh=(1,1,1)):q=np.random.RandomState(seed);B=A([(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)],float);return B[None]*q.uniform(.55,1.12,(n,8,3))*A(sh)
RF=A([(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);RT=np.concatenate([RF[:,[0,1,2]],RF[:,[0,2,3]]]).astype(np.int32)
def rotv(ax,an):
    ax=ax/np.linalg.norm(ax,axis=1)[:,None];c,s=np.cos(an),np.sin(an);x,y,z=ax.T;C_=1-c;return np.stack([np.stack([c+x*x*C_,x*y*C_-z*s,x*z*C_+y*s],1),np.stack([y*x*C_+z*s,c+y*y*C_,y*z*C_-x*s],1),np.stack([z*x*C_-y*s,z*y*C_+x*s,c+z*z*C_],1)],1)
class Chunks:   # floor=None: nothing underneath, they keep flying
    def __init__(s,n,seed,p0,v0,size,m='rub',g=9.8,floor=0.,ink=.9,sh=(1,1,1),spin=(2,9)):
        q=np.random.RandomState(seed);s.n=n;s.p=np.asarray(p0(q,n),float);s.v=np.asarray(v0(q,n,s.p),float);s.s=q.uniform(0,1,n)**1.8*(size[1]-size[0])+size[0];s.B=rocks_(n,seed+1,sh)*s.s[:,None,None]*.5;s.ax=q.normal(size=(n,3));s.w=q.uniform(*spin,n)*np.where(q.random(n)<.5,1,-1);s.a0=q.uniform(0,6,n);s.g=g;s.m=m;s.ink=ink;s.T=(RT[None]+np.arange(n)[:,None,None]*8).reshape(-1,3).astype(np.int32);s.free=floor is None
        if s.free:return
        s.fl=np.broadcast_to(floor,(n,))+s.s*.30;h=s.p[:,2]-s.fl;s.t1=(s.v[:,2]+np.sqrt(np.maximum(0,s.v[:,2]**2+2*g*np.maximum(h,0))))/g;s.vb=np.maximum(.2,-(s.v[:,2]-g*s.t1))*.28;s.t2=s.t1+2*s.vb/g
    def at(s,t):
        t=max(0.,t)
        if s.free:return s.p+s.v*t+A([0,0,-.5*s.g*t*t]),s.a0+s.w*t
        a=np.minimum(t,s.t1);b=np.clip(t-s.t1,0,s.t2-s.t1);c=np.clip(t-s.t2,0,.35);P=s.p+s.v*A([1,1,0])*(a+b*.35+c*(1-c/.7)*.12)[:,None];z=s.p[:,2]+s.v[:,2]*a-.5*s.g*a*a;z=np.where(t>=s.t1,s.fl+s.vb*b-.5*s.g*b*b,z);P[:,2]=np.where(t>=s.t2,s.fl,z);return P,s.a0+s.w*(a+b*.5+c*.2)
    def mesh(s,t,grow=1.):
        P,an=s.at(t);R=rotv(s.ax,an);V=np.einsum('nij,nkj->nki',R,s.B*grow)+P[:,None];return Mesh(V.reshape(-1,3),s.T,s.m,s.ink,True)

# ================================================================ dry set
q_=random.Random(5);PW=.30;NP=int((X1-X0)/PW);PC=[q_.choice(('pl1','pl1','pl2','pl3','pl3','pl4')) for _ in range(NP)];PB=[sorted((q_.uniform(Y0+1.6,-2.6),q_.uniform(-1.6,1.4))) if i%3 else [q_.uniform(-4.4,-1.4)] for i in range(NP)]
HOLES=((-1.35,1.50,.48,.62),(-3.35,1.45,.55,.70),(-2.45,.40,.54,.70))   # centre x, y, half width, half length
def deck(nh):   # nh: how many holes are open. Every plank keeps its own broken end for ever
    b=Build();q=random.Random(9)
    for i in range(NP):
        x0=X0+i*PW+.006;x1=X0+(i+1)*PW-.006;xm=(x0+x1)/2;cut=[]
        for k,(cx,cy,hw,hl) in enumerate(HOLES):
            j=(q.uniform(.7,1.15),q.uniform(.7,1.15))
            if k<nh and abs(xm-cx)<hw:e=math.sqrt(max(.12,1-((xm-cx)/hw)**2));cut.append((cy-hl*e*j[0],cy+hl*e*j[1]))
        cut.sort();ed=[(Y0,0)]
        for a,c in cut:ed+=[(a,1),(c,1)]
        ed.append((Y1+q.uniform(-.03,.05),0));z=q.uniform(-.006,.004)
        for a,c in zip(ed[::2],ed[1::2]):
            if c[0]-a[0]<.12:continue
            jag=lambda y,s,bk:[(x0+(x1-x0)*u,y+(s*q.uniform(0,.20) if bk else 0)) for u in((0,.18,.36,.55,.74,1.) if bk else (0,1.))]
            lo=jag(a[0],-1 if a[1] else 0,a[1]);hi=jag(c[0],1 if c[1] else 0,c[1])[::-1];P=lo+hi;n=len(P);V=[(x,y,z) for x,y in P]+[(x,y,z-.07) for x,y in P];g=Polygon(P)
            T=tri2(g if g.is_valid else g.buffer(0));b.add(A([(x,y,z) for t in T for x,y in t]),[(3*m,3*m+1,3*m+2) for m in range(len(T))],PC[i],.35,True,False);b.add(V,[(m,n+m,n+(m+1)%n,(m+1)%n) for m in range(n)],'raw1' if (a[1] or c[1]) else 'pseam',.35,True,False)
            for y in PB[i]:
                if a[0]+.1<y<c[0]-.1:
                    b.add([(x0,y-.007,z+.002),(x1,y-.007,z+.002),(x1,y+.007,z+.002),(x0,y+.007,z+.002)],[(0,1,2,3)],'pseam',0,True,False)
                    for e in(-.05,.05):
                        for xx in(x0+.06,x1-.06):b.add([(xx+.010*math.cos(m),y+e+.010*math.sin(m),z+.003) for m in np.linspace(0,2*pi,7)[:-1]],[tuple(range(6))],'nail',0,True,False)
            if -9<xm<10:   # wood grain: a few long tapered strokes
                for _ in range(5):
                    y=q.uniform(a[0]+.1,c[0]-.1);L=q.uniform(.3,1.1);xx=q.uniform(x0+.04,x1-.04);y1_=min(c[0]-.05,y+L);b.add([(xx,y,z+.002),(xx+.007,(y+y1_)/2,z+.002),(xx+q.uniform(-.01,.01),y1_,z+.002),(xx-.004,(y+y1_)/2,z+.002)],[(0,1,2,3)],'pgrain',0,True,False)
    for y in(-7.1,-4.6,-2.1,.35,2.55):bx(b,X0+.05,X1,y-.11,y+.11,-.36,-.075,'beam',.5,False)
    return b.mesh()
def splinters(n,cx,cy,rx,ry,seed,L=(.12,.55)):   # broken wood lying where it fell
    b=Build();q=random.Random(seed)
    for i in range(n):
        a=q.uniform(0,6.28);l=q.uniform(*L);w=q.uniform(.02,.055);h=q.uniform(.015,.035);d=A([math.cos(a),math.sin(a),0]);e=A([-d[1],d[0],0])*w;p=A([cx+q.uniform(-1,1)*rx,cy+q.uniform(-1,1)*ry,.008]);z=A([0,0,h]);t_=A([0,0,q.uniform(0,.06)]);V=[p-e,p+e,p+d*l*.9+e*.1+t_,p+d*l-e*.2+t_,p+d*l*.7-e*.9+t_];k=5;b.add(V+[v+z for v in V],[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(m,(m+1)%k,k+(m+1)%k,k+m) for m in range(k)],'raw1' if i%3 else 'raw2',.6)
    return b.mesh()
def pole(b,x,y,z0,z1,r,m='post',top='postt',seed=0,ink=.8,lean=0.):
    q=random.Random(seed);P=[(x+lean*(z-z0),y,z) for z in(z0,z0+.02,(z0+z1)/2,z1-.03,z1)];v,f=rig.tube(P,[r,r,r*q.uniform(.96,1.03),r,r*.93],(1,0,0),14,False);b.add(v,f,m,ink,False);xx=x+lean*(z1-z0);b.add([(xx+r*.90*math.cos(a),y+r*.90*math.sin(a),z1+.004) for a in np.linspace(0,2*pi,15)[:-1]],[tuple(range(14))],top,0,True)
def ropes(b,P,sag=.20,r=.022):
    for a,c in zip(P,P[1:]):a,c=A(a,float),A(c,float);u=np.linspace(0,1,9)[:,None];Q=a+(c-a)*u-A([0,0,1.])*4*sag*u*(1-u);v,f=rig.tube(Q,[r]*9,(0,1,0),6);b.add(v,f,'rope',.5,False)
PX=X0+.16   # the post he kicks off
def rails(broke=False):
    b=Build();n=0
    for x in np.arange(X0+.16,X1,2.45):
        n+=1;pole(b,x,Y1-.20,-3.4,.98 if n%3 else 1.16,.115,seed=n)
        if n%3==0:
            for z in(.70,.745,.79):v,f=rig.ring(A([x,Y1-.20,z]),.125,.020,np.eye(3),16,6);b.add(v,f,'rope',.4,False)
        if x<18:pole(b,x,Y0+.25,-3.4,.98,.115,seed=n+40)
        for y in(-4.6,-2.1,.35):pole(b,x,y,-3.4,-.3,.12,seed=n+70,ink=.5)
    X=[x for x in np.arange(X0+.16,X1,2.45)];ropes(b,[(x,Y1-.20,.80) for x in X[:14]]);ropes(b,[(x,Y0+.25,.80) for x in X[:9]])
    for i,y in enumerate((-4.9,-2.55,0.)):   # end rail: posts and two bars
        if i==2:
            pole(b,PX,y,-3.4,1.02,.150,seed=90+i)
            if broke:
                for a,z,l in((.3,.30,.42),(2.2,.52,.36),(4.0,.40,.44),(5.2,.16,.36)):d=A([math.cos(a),math.sin(a),0]);p=A([PX,y,z])+d*.151;b.add([p-A([0,0,l*.5]),p+A([-d[1],d[0],0])*.016+A([0,0,.04]),p+A([0,0,l*.5]),p-A([-d[1],d[0],0])*.013],[(0,1,2,3),(3,2,1,0)],'gap',0,True,False)
        else:pole(b,PX,y,-3.4,1.02,.125,seed=90+i)
    for z in(.46,.84):
        bx(b,PX-.035,PX+.035,-7.1,-2.55 if broke else 2.6,z-.055,z+.055,'post',.7)
        if broke:
            for y0,s,l in((-2.55,1,.42),(2.6,-1,.50)):
                p=A([PX,y0,z]);V=[(PX-.035,y0,z-.055),(PX+.035,y0,z-.055),(PX+.035,y0,z+.055),(PX-.035,y0,z+.055),(PX-.02,y0+s*l,z-.02),(PX+.03,y0+s*(l-.16),z-.05),(PX+.02,y0+s*(l+.06),z+.03),(PX-.03,y0+s*(l-.10),z+.05)];b.add(V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)] if s>0 else [(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3),(7,6,5,4)],'raw1',.7)
    return b.mesh()
def sea():
    b=Build();R=[0,14,30,60,120,240];M=['sea3','sea2','sea1','sea1','sea0'];a=np.linspace(0,2*pi,49)
    for r0,r1,m in zip(R,R[1:],M):
        for i in range(48):b.add([(r0*math.cos(a[i]),r0*math.sin(a[i]),0),(r1*math.cos(a[i]),r1*math.sin(a[i]),0),(r1*math.cos(a[i+1]),r1*math.sin(a[i+1]),0),(r0*math.cos(a[i+1]),r0*math.sin(a[i+1]),0)],[(0,1,2,3)],m,0,True,False)
    b.add([(238*math.cos(t),238*math.sin(t),z) for z in(0,.55) for t in a],[(i+1,i,49+i,50+i) for i in range(48)],'seaH',0,True,False)
    return b.mesh()
_w=np.random.RandomState(4);NW=2600;_wr=14*np.exp(_w.uniform(-1.9,2.5,NW));_wa=_w.uniform(0,2*pi,NW);WX=np.stack([_wr*np.cos(_wa),_wr*np.sin(_wa)],1);WL=_w.uniform(.5,1.6,NW)*(.30+_wr*.030);WP=_w.uniform(0,6.28,NW);WK=_w.uniform(0,1,NW);WS=_w.uniform(.35,.9,NW)
def waves(fr,cam,w,c=(0,0),z=WZ):   # cel sea: long lens-shaped strokes that swell, drift and fade
    pu=np.clip(np.sin(w*1.5*WS*1.4+WP)*.7+.5,0,1);X=WX+A(c)+np.stack([.35*np.sin(w*.5+WP),.0*WP],1)+A([-.55,0])*((w*.25+WP)%3-1.5)[:,None]*0;d=np.hypot(X[:,0]-cam['pos'][0],X[:,1]-cam['pos'][1]);v=(cam['pos'][:2]-X)/np.maximum(d,.1)[:,None]
    ax=np.stack([-v[:,1],v[:,0]],1);ax=ax*.86+A([.35,.16]);ax/=np.linalg.norm(ax,axis=1)[:,None];nn=np.stack([-ax[:,1],ax[:,0]],1);L=WL*(.55+.45*pu)*(1+.4*np.sin(WP*7));h=WL*.085*pu*(1+np.clip(d/14,0,5))*.75
    n=NW;V=np.zeros((n,6,3));bend=.10*L*np.sin(WP*3)
    for k,(a,b_,e) in enumerate(((-1,0,0),(-.35,-1,1),(.35,-.8,1),(1,0,0),(.30,.45,1),(-.40,.6,1))):V[:,k,:2]=X+ax*(L*a)[:,None]+nn*(h*b_+bend*e)[:,None]
    V[:,:,2]=z+.02+WK[:,None]*.01;F=A([(0,1,2),(0,2,3),(0,3,4),(0,4,5)])
    for m,s_ in(('wvd',WK<.36),('wvl',(WK>=.36)&(WK<.74)),('wvw',WK>=.74)):
        i=np.where(s_&(h>.004))[0]
        if len(i):Q=V[i];fr.add(Mesh(Q.reshape(-1,3),(F[None]+np.arange(len(i))[:,None,None]*6).reshape(-1,3),m,0,True,cast=False))
def shorefoam(fr,w):   # white collars round the posts
    P=[(x,y) for x in np.arange(X0+.16,16,2.45) for y in(Y1-.20,Y0+.25)]+[(PX,y) for y in(-4.9,-2.55,0.)];V=[];T=[];n=0
    for i,(x,y) in enumerate(P):
        a=np.linspace(0,2*pi,13)[:-1];r=.24+.07*np.sin(w*2.2+i)+.05*np.sin(a*3+w*1.7+i);V.append(np.stack([x+r*np.cos(a),y+r*np.sin(a)*.8,np.full(12,WZ+.035)],1));T+=[(n,n+k,n+k+1) for k in range(1,11)];n+=12
    fr.add(Mesh(np.concatenate(V),A(T,np.int32),'wvw',0,True,cast=False))
def coast():
    b=Build();q=random.Random(3)
    def ridge(a0,a1,R_,h,m,seed,n=40,z=WZ):
        q=random.Random(seed);ph=[q.uniform(0,6) for _ in range(4)];A_=np.radians(np.linspace(a0,a1,n));H=[max(0,h*math.sin(pi*i/(n-1))**.6*(.62+.22*math.sin(i*.33+ph[0])+.14*math.sin(i*.81+ph[1])+.05*math.sin(i*1.9+ph[2]))) for i in range(n)];V=[(R_*math.cos(a),R_*math.sin(a),z) for a in A_]+[(R_*math.cos(a),R_*math.sin(a),z+hh) for a,hh in zip(A_,H)];b.add(V,[(i+1,i,n+i,n+i+1) for i in range(n-1)],m,0,True,False)
    ridge(18,66,225,15,'hill3',1);ridge(8,44,205,11,'hill2',2);ridge(-6,30,190,8,'hill1',3);ridge(-10,38,186,1.4,'beach',4);ridge(140,163,228,7,'hill3',6)
    return b.mesh()
def _sph(az,el,R):az,el=np.radians(az),np.radians(el);return np.stack([R*np.cos(el)*np.cos(az),R*np.cos(el)*np.sin(az),R*np.sin(el)],1)
def clouds():
    b=Build();q=random.Random(23)
    def lay(g,m,R):
        T=tri2(g.simplify(.012).segmentize(6.))
        if T:V=A([p for t in T for p in t]);b.add(_sph(V[:,0],V[:,1],R),[(3*i+2,3*i+1,3*i) for i in range(len(T))],m,0,True,False)
    for lay_,(n,el,W,H,R) in enumerate(((8,(50,80),(26,40),(6,10),176.),(9,(28,50),(24,42),(6,10),172.),(12,(5,20),(26,48),(6,11),168.))):
        for i in range(n):
            az=360*(i+q.uniform(-.3,.3))/n+lay_*23;e=q.uniform(*el);g=bank(az,e,q.uniform(*W),q.uniform(*H),seed=lay_*100+i+7,tilt=q.uniform(-10,10));lay(g,'cl2',R);h=2.0
            lay(g.difference(affinity.translate(g,h*.35,-h)).buffer(-.10),'cl1',R*.985)
    return b.mesh()
print('building the pier...',end=' ',flush=True)
SCN=None;NOW=[0.]   # scenery.py plugs itself in here (show.py), NOW is film time
DECK={k:deck(k) for k in range(4)};RAILS={k:rails(k) for k in(False,True)};SEA=sea();COAST=coast();CLOUDS=clouds();SPLA=splinters(26,.0,.1,2.4,1.5,3);SPLB=splinters(54,-2.4,.9,2.2,1.7,8)
def sky(fr,cam,w):a=.004*w;c,s=math.cos(a),math.sin(a);fr.add(move(CLOUDS,A([[c,-s,0],[s,c,0],[0,0,1]]),cam['pos']*A([1,1,.5])))
def pier(fr,cam,w,nh=0,broke=False,deck_=True):
    sky(fr,cam,w);fr.add(move(SEA,T=(cam['pos'][0]*.9,cam['pos'][1]*.9,WZ)));fr.add(COAST);waves(fr,cam,w,(cam['pos'][0]*.0-3.,cam['pos'][1]*.0));shorefoam(fr,w)
    if deck_:
        fr.add(DECK[nh]);fr.add(RAILS[broke]);fr.add(SPLA)
        if nh>=3:fr.add(SPLB)
    if SCN:SCN.dry(fr,cam,w,NOW[0],deck_)
DAY=dict(foglo='#c4ebfd',foghi='#38BDF8')
# ================================================================ wet set
SURF=7.6;PL,PR=-3.6,2.75;PRd=.44;BT=.92   # the two pilings, their radius, top of the crossbeam
def piling(b,x,y,r,seed,ink=.8,lean=0.,h=SURF+.6):
    v,f=rig.tube([(x,y,z) for z in(-.4,.0,1.8,3.6,5.4,h)],[r*1.10,r*1.06,r,r,r,r],(1,0,0),26,False);b.add(v,f,'conc',ink,False);q=random.Random(seed)
    for z in(1.9,3.9,5.9):v,f=rig.ring(A([x,y,z]),r*1.002,.012,np.eye(3),26,6);b.add(v,f,'conc2',0,False,False)
    for i in range(46):   # barnacles: small cones in clumps
        a=q.uniform(0,6.28);cz=q.choice((.35,.8,1.5,2.9,4.2,5.2))+q.gauss(0,.20);s=q.uniform(.028,.062);n=A([math.cos(a),math.sin(a),0]);p=A([x,y,cz])+n*r*.99;t=A([-n[1],n[0],0]);u=A([0,0,1.]);V=[p+(t*math.cos(c)+u*math.sin(c))*s for c in np.linspace(0,2*pi,8)[:-1]]+[p+n*s*.8+(t*math.cos(c)+u*math.sin(c))*s*.45 for c in np.linspace(0,2*pi,8)[:-1]];b.add(V,[(k,(k+1)%7,7+(k+1)%7,7+k) for k in range(7)]+[tuple(range(7,14))],'barn' if i%4 else 'barn2',.45,True,False)
def sandy(x,y):return .10*np.sin(x*1.3+.6*np.sin(y*.9))+.07*np.sin(y*1.1+x*.4)-.10
def seabed():
    b=Build();n=46;g=np.linspace(-20,20,n);X,Y=np.meshgrid(g,g);Z=sandy(X,Y);V=np.stack([X,Y,Z],-1).reshape(-1,3);b.add(V,[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)],'sand',0,False,False);q=random.Random(6)
    for i in range(170):   # ripple marks
        x,y=q.uniform(-9,9),q.uniform(-6,9);L=q.uniform(.3,1.1);a=q.uniform(-.25,.25);P=[(x+u*L*math.cos(a),y+u*L*math.sin(a)+.06*math.sin(u*3+i)) for u in np.linspace(-1,1,7)];w=[.001,.012,.020,.024,.020,.012,.001];V=[(px,py-ww,float(sandy(px,py))+.012) for (px,py),ww in zip(P,w)]+[(px,py+ww,float(sandy(px,py))+.012) for (px,py),ww in zip(P,w)];b.add(V,[(k,k+1,8+k,7+k) for k in range(6)],'sand2',0,True,False)
    M=[b.mesh()]
    for i in range(20):
        x,y=q.uniform(-7,7),q.choice((q.uniform(1.6,7),q.uniform(1.4,3.)));M.append(move(rock(i+5,q.uniform(.12,.42),(1.2,1,.7),'rub' if i%2 else 'rub2'),T=(x,y,float(sandy(x,y))+.04)))
    return join(M)
def frame_wet():
    b=Build();piling(b,PR,0,PRd,1);piling(b,PL,0,PRd,2);piling(b,-7.4,3.6,.44,3);piling(b,.2,4.6,.44,4);piling(b,6.8,4.2,.44,5);piling(b,-2.6,8.5,.44,6);piling(b,4.,9.5,.44,7)
    bx(b,PL,PR,-.24,.24,BT-.46,BT,'conc',.8,True)
    for x in(-2.4,-1.2,0,1.2):bx(b,x-.012,x+.012,-.245,.245,BT-.462,BT+.002,'conc2',0,False)
    for p0,p1,r in(((PR,-.10,4.10),(-7.4+8.2,4.4,5.6),.055),((PR,-.42,3.10),(6.8,3.9,1.0),.060),((-7.4,3.6,1.2),(.2,4.6,4.4),.06),((.2,4.6,1.0),(6.8,4.2,4.2),.06)):v,f=rig.tube([p0,p1],[r,r],(0,0,1),10);b.add(v,f,'stl',.8,False)
    v,f=rig.ring(A([PR,0,3.10]),PRd+.012,.040,np.eye(3),26,8);b.add(v,f,'stl',.7,False);v,f=rig.ring(A([PR-.36,-.36,3.10]),.085,.024,rig.RX(1.5708)@rig.RZ(0),16,8);b.add(v,f,'stl',.8,False)
    return b.mesh()
def crackmap(seed=4):   # permanent fractures on the side of the right piling that faces the fight
    b=Build();q=random.Random(seed);c0=(math.pi+.35,1.95);S=lambda a,z,o=.006:(PR+(PRd+o)*math.cos(a),(PRd+o)*math.sin(a),z)
    for i in range(15):
        an=2*pi*(i+q.uniform(-.3,.3))/15;a,z=c0;P=[(a,z)];L=q.uniform(.35,.95);r=0
        while r<L:s=q.uniform(.08,.15);r+=s;an+=q.uniform(-.5,.5);a+=math.cos(an)*s/PRd;z+=math.sin(an)*s;P.append((a,z))
        n=len(P);w=[.034*(1-k/(n-1))**.7+.002 for k in range(n)];V=[]
        for sg in(-1,1):
            for k,(a,z) in enumerate(P):j=min(n-2,k);da,dz=(P[j+1][0]-P[j][0])*PRd,P[j+1][1]-P[j][1];l=math.hypot(da,dz)+1e-6;V.append(S(a-sg*dz/l*w[k]/PRd,z+sg*da/l*w[k]))
        b.add(V,[(k,k+1,n+k+1,n+k) for k in range(n-1)]+[(n+k,n+k+1,k+1,k) for k in range(n-1)],'concd',0,True,False)
    for i in range(9):a=c0[0]+q.uniform(-.5,.5);z=c0[1]+q.uniform(-.35,.35);s=q.uniform(.05,.12);b.add([S(a+math.cos(t)*s*q.uniform(.6,1.2)/PRd,z+math.sin(t)*s*q.uniform(.6,1.2),.008) for t in np.linspace(0,2*pi,7)[:-1]],[tuple(range(6)),tuple(range(6))[::-1]],'conc2',0,True,False)
    return b.mesh()
BED,WET,CRK=seabed(),frame_wet(),crackmap()
_c=np.random.RandomState(8);NC=330;CX=_c.uniform(-9,9,NC);CY=_c.uniform(-3.5,9,NC);CP=_c.uniform(0,6.28,NC);CL_=_c.uniform(.14,.42,NC);CAu=_c.uniform(0,3.14,NC)
def caustics(fr,w):   # dancing net of light on the sand and on top of the beam
    pu=np.clip(np.sin(w*2.1+CP),0,1);a=CAu+.4*np.sin(w*.9+CP);dx,dy=np.cos(a),np.sin(a);L=CL_*(.5+.7*pu);h=.016*pu+.001;x=CX+.12*np.sin(w*1.1+CP);y=CY;Z=lambda x,y:sandy(x,y)+.018
    V=np.stack([np.stack([x+dx*L*u-dy*h*v,y+dy*L*u+dx*h*v,Z(x+dx*L*u,y+dy*L*u)],1) for u,v in((-1,0),(0,-1),(1,0),(0,1))],1);i=pu>.08;V=V[i];n=len(V);fr.add(Mesh(V.reshape(-1,3),(A([(0,1,2),(0,2,3)])[None]+np.arange(n)[:,None,None]*4).reshape(-1,3),'caus',0,True,cast=False))
_s=np.random.RandomState(12);NS=620;SX=_s.uniform(-16,16,NS);SY=_s.uniform(-12,16,NS);SP_=_s.uniform(0,6.28,NS);SL_=_s.uniform(.25,1.15,NS);SA=_s.uniform(0,3.14,NS)
def ceiling(fr,w,open_=None):   # the surface seen from below: pale plane with bright rolling cells
    e=22;fr.poly([(-e,-e,SURF+.55),(e,-e,SURF+.55),(e,e,SURF+.55),(-e,e,SURF+.55)],[(3,2,1,0)],'surfa')
    pu=.5+.5*np.sin(w*1.7+SP_);a=SA+.3*np.sin(w*.6+SP_);dx,dy=np.cos(a),np.sin(a);L=SL_*(.55+.6*pu);h=SL_*.26*(.25+.75*pu);x=SX+.2*np.sin(w*.8+SP_);y=SY+.2*np.cos(w*.7+SP_);k=8;th=np.arange(k)*2*pi/k
    for m,s_,z in(('surfb',1.,.04),('surfw',.52,-.08)):V=np.stack([np.stack([x+dx*L*s_*np.cos(q)-dy*h*s_*np.sin(q),y+dy*L*s_*np.cos(q)+dx*h*s_*np.sin(q),np.full(NS,SURF+.06+z)],1) for q in th],1);T=A([(0,i+1,i) for i in range(1,k-1)]);fr.add(Mesh(V.reshape(-1,3),(T[None]+np.arange(NS)[:,None,None]*k).reshape(-1,3),m,0,True,cast=False))
def weeds(fr,w):
    q=random.Random(2)
    for i in range(15):
        x,y=q.uniform(-7,7),q.uniform(2.0,6.5);H=q.uniform(.5,1.5);n=9;ph=q.uniform(0,6);u=np.linspace(0,1,n);X=x+.22*H*u*np.sin(w*1.2+ph-u*2.6)+.10*u*q.uniform(-1,1);Z=sandy(x,y)+u*H;wd=.05*np.sin(np.pi*(.12+.88*u))**.8+.002;V=np.concatenate([np.stack([X-wd,np.full(n,y),Z],1),np.stack([X+wd,np.full(n,y+.02),Z],1)]);fr.poly(V,[(k,n+k,n+k+1,k+1) for k in range(n-1)]+[(k+1,n+k+1,n+k,k) for k in range(n-1)],'weed' if i%2 else 'weed2',.5)
def wet(fr,cam,w,cracked=False,top=True):
    fr.add(BED);fr.add(WET);caustics(fr,w);weeds(fr,w)
    if cracked:fr.add(CRK)
    if top:ceiling(fr,w)
    if SCN:SCN.wetw(fr,cam,w,NOW[0])
SEAW=dict(foglo='#14b4d2',foghi='#7DEBF8')
print('done',len(DECK[3].T),len(RAILS[True].T),len(CLOUDS.T),len(WET.T))
if __name__=='__main__':
    import cv2,time
    from cast import COLE,ZARA;from visage import AT;from look import base
    def lt(cam,wet=0,**k):
        M=cam['R'];r,b=M[:,0],M[:,2]
        if wet:return {**dict(key=-r*.30+A([0,0,1.1])+b*.40,keyc='#f4ffff',shade='#a9dcef',rim=r*.6+A([0,0,.8])-b*.35,rimc='#ffffff',rimk=.9,rim2=-r*.8-b*.45,rim2c='#9FF3FF',rim2k=.6,fog=(3.5,20,.90),focus=cam['look'],shadow=5.,pts=[],inkw=.0046,inkb=.0004,**SEAW),**k}
        return {**dict(key=-r*.40+A([0,0,.95])+b*.45,keyc='#fff9ee',shade='#c3caea',rim=r*.8+A([0,0,.55])-b*.45,rimc='#ffffff',rimk=.8,rim2=-r*.8-b*.45,rim2c='#bfefff',rim2k=.4,fog=(40,190,.40),focus=cam['look'],shadow=6.,pts=[],inkw=.0046,inkb=.0004,**DAY),**k}
    R=[]
    for wt_,pos,look,fov,k in((0,(0,-4.6,.40),(0,0,1.05),40,dict(nh=0)),(0,(-1.5,-5.5,1.6),(-2.0,0,.5),46,dict(nh=3,broke=True)),(0,(-17,-9.,7.5),(-9.,0,-.6),44,dict(nh=3,broke=True)),(1,(0,-5.,1.6),(0,0,1.9),44,dict(cracked=True)),(1,(-1.,-4.2,.5),(.3,0,3.2),56,dict(cracked=True))):
        z=time.time();cam=camera(pos,look,fov);f=Frame();(wet if wt_ else pier)(f,cam,3.,**k)
        for F_,x,y in((COLE[0],-.95,1.2),(ZARA[0,0],.95,-1.2)):G,L=F_.pose({**rig.pose(**base),'yaw':y});[f.add(move(m,T=(x,0,BT if wt_ else 0))) for m in L]
        z1=time.time();R.append(draw(f,cam,lt(cam,wt_),AT('focus'),480,853));print(round(z1-z,2),round(time.time()-z1,2))
    cv2.imwrite('still/world.jpg',np.hstack(R)[:,:,::-1],[1,92])
