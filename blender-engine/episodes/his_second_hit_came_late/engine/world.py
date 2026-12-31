# THREE SETS, each in its own space. Vane fights from the left (-x), Kova from the right (+x), the main camera side is -y.
#   R roof: sunlit concrete, z=0. Sun stands front-left and high, so every shadow falls to the right and away from the lens.
#   S stairs: upper landing z=0, steps run down along +x to the lower landing, steel doors at the end.
#   U underpass: grey bay, z=0, ceiling at UH. No sun, no cast shadows at all.
import numpy as np,math,random,shapely
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity
from scipy.spatial import ConvexHull
from geo import *
import rig
from rig import tube
SUN=nz(A([-.60,-.34,.74]));SUX,SUY=-SUN[0]/SUN[2],-SUN[1]/SUN[2]   # a point at height z throws its shadow to (x+SUX*z, y+SUY*z)
for n_,a_,b_ in(('gap','#27303f','#1b222e'),('gapu','#1b2432','#141b27')):mat(n_,a_,b_,rim=0)
mat('mag','#0D0D12',em=1);mat('maghot','#0D0D12',em=1);mat('wood1','#dfe5ee','#a3afc4',rim=.2);mat('wood2','#c3ccd9','#8a97ad',rim=.2);mat('rub','#d9e0ea','#9aa7bd',rim=.2);mat('rub2','#b7c1d0','#7f8ca3',rim=.2);mat('rubu','#7f8da3','#56647b',rim=.35);mat('steelc','#94A3B8','#5b6880',gloss=.5,rim=.5);mat('glassc','#e9f7ff','#a9cfe4',gloss=.8,rim=.6);mat('lantc','#CBD5E1','#8794a8',gloss=.7,rim=.6)
# roof
mat('rf','#E2E8F0','#93a2c0',rim=0);mat('rf2','#d5dce7','#8b9ab8',rim=0);mat('rf3','#edf1f6','#9dabc6',rim=0);mat('rfl','#b4bfcf','#7a88a4',rim=0);mat('wal','#dde4ed','#9aa8c2',rim=.1);mat('wal2','#c6cfdc','#8492ae',rim=0);mat('capm','#eef2f7','#a6b3cb',rim=.2);mat('hv','#d3dbe6','#8d9bb5',rim=.3);mat('hv2','#aab6c8','#6d7b96',rim=.2);mat('hvd','#475569','#334155',rim=0);mat('fan','#1f2937','#161d29',rim=0);mat('fanb','#9aa8bc','#66748d',rim=.2)
mat('pip','#b9c4d3','#73819b',gloss=.4,rim=.4);mat('pip2','#8b98ad','#5b6980',rim=.2);mat('rust','#b45f36','#7c3d22',rim=.2);mat('rust2','#8a4527','#5d2d19',rim=.1);mat('door','#64748B','#475569',rim=.3);mat('wire','#d9f0fb','#9cc3d8',rim=.4);mat('tank','#cfd8e4','#8a98b2',rim=.3);mat('flag1','#EF4444','#b02b2b',rim=0);mat('flag2','#38BDF8','#2489b8',rim=0);mat('flag3','#ffffff','#c5d0e2',rim=0)
for n_,c_ in(('ct1','#d6e6f5'),('ct2','#b7d2ea'),('ct3','#9cc0e0'),('ct4','#86aed3'),('cw1','#8db4d8'),('cw2','#a9c9e5'),('cw3','#e9f4fd')):mat(n_,c_,em=1,fog=0)
mat('cl1','#ffffff',em=1,fog=0);mat('cl2','#d8ecff',em=1,fog=0);mat('cl3','#b5dcff',em=1,fog=0);mat('pig','#6b7890','#4c5870',rim=.3);mat('pig2','#e4e9f1','#a9b4c8',rim=.2)
# stairs
mat('sw','#e7b083','#9a5b3a',rim=0);mat('sw2','#d29468','#7f4629',rim=0);mat('st','#e3b48d','#a0653f',rim=.1);mat('st2','#c4895f','#7a4528',rim=0);mat('sline','#8b5232','#613520',rim=0);mat('win','#FFB347',em=1,fog=0);mat('win2','#FFE2A8',em=1,fog=0);mat('wfr','#7c3f22','#532713',rim=.2);mat('irn','#a24f2a','#6b2f17',rim=.4);mat('irn2','#7a3819','#52230e',rim=.2);mat('sdoor','#8194ad','#4e6079',rim=.4);mat('blu','#7fa4cc',em=1,fog=0);mat('blu2','#b9d3ec',em=1,fog=0);mat('beam','#ffd9a0',em=1,fog=0)
# underpass
mat('uf','#75869e','#64748B',rim=0);mat('uf2','#6a7a92','#5b6b82',rim=0);mat('ufl','#4d5b72','#445167',rim=0);mat('uw','#46566f','#334155',rim=0);mat('uw2','#3b4a61','#2b384b',rim=0);mat('uwb','#2f4a6b','#263c58',rim=0);mat('up','#8493a9','#566379',rim=.35);mat('up2','#6f7f96','#4a576c',rim=.1);mat('uc','#3d4b61','#2e3a4d',rim=0);mat('uc2','#50607a','#3b485e',rim=0);mat('upi','#7b8ca4','#4c5a70',gloss=.3,rim=.4);mat('exl','#dcebf8',em=1,fog=0);mat('exl2','#f4faff',em=1,fog=0);mat('car','#a9c2d9',em=1,fog=0);mat('sky2','#cfe6f8',em=1,fog=0);mat('skb','#9fc4e2',em=1,fog=0)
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
CLOUDS=clouds()
def sky(fr,cam,w):a=.006*w;c,s=math.cos(a),math.sin(a);fr.add(move(CLOUDS,A([[c,-s,0],[s,c,0],[0,0,1]]),cam['pos']*A([1,1,.5])))
def tb(b,P,r,m,k=10,ink=.8,cast=True,up=(0,0,1.)):v,f=tube(A(P,float),r if np.ndim(r) else [r]*len(P),up,k,False);b.add(v,f,m,ink,False,cast)
def disc(b,c,X,Y,R,m,k=24,ink=0,cast=False):a=np.arange(k)*2*pi/k;V=A(c,float)+np.cos(a)[:,None]*A(X,float)*R+np.sin(a)[:,None]*A(Y,float)*R;b.add(V,[tuple(range(k))],m,ink,True,cast)
# ================================================================ ROOF
SKY0=(.15,2.35)   # middle of the skylight
PIL=(-1.72,-1.42,.27,2.75)   # the concrete pillar whose shade rubs out his shadow: x, y, half width, height
def shade_poly():x,y,h,H=PIL;b=box(x-h,y-h,x+h,y+h);return unary_union([b,affinity.translate(b,SUX*H,SUY*H)]).convex_hull
SHADE=shade_poly()
def roof():
    b=Build();q=random.Random(4);hole=box(SKY0[0]-.72,SKY0[1]-.72,SKY0[0]+.72,SKY0[1]+.72)
    flat_(b,box(-16,-9,14,6.2).difference(hole),0.,'rf')
    for i in range(16):
        x,y=q.uniform(-9,8),q.uniform(-4.5,5);g=unary_union([Point(x+q.uniform(-.5,.5),y+q.uniform(-.3,.3)).buffer(q.uniform(.18,.55),5) for _ in range(4)]).difference(hole);flat_(b,g,.003+.0003*i,q.choice(('rf2','rf3')))
    L=[LineString([(-16,y),(14,y)]).buffer(.013) for y in(-6.9,-4.5,-2.1,.72,3.3,5.4)]+[LineString([(x,-9),(x,6.2)]).buffer(.013) for x in np.arange(-14.8,14,2.4)];flat_(b,unary_union(L).difference(hole.buffer(.12)),.009,'rfl')
    for i in range(9):   # old hairline cracks
        x,y=q.uniform(-6,6),q.uniform(-3.4,4.6);P=[(x,y)];a=q.uniform(0,6)
        for _ in range(6):a+=q.uniform(-.7,.7);P.append((P[-1][0]+.17*math.cos(a),P[-1][1]+.17*math.sin(a)))
        flat_(b,LineString(P).buffer(.007).difference(hole),.010,'rfl')
    # parapet with cap
    def parapet(b,x0,x1,y0,y1):   # in short pieces: the outline of one 30 m box is as thick as at its far end, a black bar across the picture
        n=11 if x1-x0>2 else 5;X_=np.linspace(x0,x1,n+1) if x1-x0>2 else None;Y_=np.linspace(y0,y1,n+1)
        for i in range(n):
            a0,a1,c0,c1=(X_[i],X_[i+1],y0,y1) if X_ is not None else (x0,x1,Y_[i],Y_[i+1]);ex=(0,.07) if X_ is not None else (.07,0)
            bx(b,a0,a1,c0,c1,0,.88,'wal',.6);bx(b,a0-ex[0],a1+ex[0],c0-ex[1],c1+ex[1],.88,1.0,'capm',.6)
    for x0,x1,y0,y1 in((-16,14,6.0,6.3),(-16.3,-16,-9,6.3),(14,14.3,-9,6.3)):parapet(b,x0,x1,y0,y1)
    for x in np.arange(-14,14,2.8):bx(b,x-.012,x+.012,5.985,6.,0,.88,'wal2',0,False)
    # skylight curb
    x,y=SKY0
    for a0,a1,c0,c1 in((x-.92,x+.92,y-.92,y-.72),(x-.92,x+.92,y+.72,y+.92),(x-.92,x-.72,y-.72,y+.72),(x+.72,x+.92,y-.72,y+.72)):bx(b,a0,a1,c0,c1,0,.24,'wal',.6);bx(b,a0-.02,a1+.02,c0-.02,c1+.02,.24,.29,'capm',.4)
    bx(b,x-.72,x+.72,y-.72,y+.72,-1.3,-1.2,'uw2',0,False)
    for a0,a1,c0,c1 in((x-.74,x+.74,y+.70,y+.72),(x-.72,x-.70,y-.72,y+.72),(x+.70,x+.72,y-.72,y+.72)):bx(b,a0,a1,c0,c1,-1.2,.2,'uw',0,False)
    # condenser units
    for x,y,s in((-4.55,3.7,1.),(-2.75,3.95,.9),(3.3,4.4,.95)):
        w,d,h=.80*s,.48*s,1.42*s;bx(b,x-w,x+w,y-d,y+d,.16,.16+h,'hv',.8);bx(b,x-w-.03,x+w+.03,y-d-.03,y+d+.03,.16+h,.22+h,'capm',.5)
        for e in(-1,1):bx(b,x+e*w*.7-.08,x+e*w*.7+.08,y-d*.8,y+d*.8,0,.16,'hv2',.4)
        for k in range(2):disc(b,(x-w*.18,y-d-.008,.16+h*(.27+.46*k)),(1,0,0),(0,0,1),h*.215,'hv2',28);disc(b,(x-w*.18,y-d-.014,.16+h*(.27+.46*k)),(1,0,0),(0,0,1),h*.190,'fan',28)
        for k in range(6):bx(b,x+w*.52,x+w*.90,y-d-.010,y-d,.16+h*(.16+.13*k),.16+h*(.20+.13*k),'hvd',0,False)
        tb(b,[(x+w,y,.5),(x+w+.18,y,.5),(x+w+.24,y,.42),(x+w+.24,y,0)],.045,'pip',8)
    # the front pillar, conduit in front, elbows
    x,y,h,H=PIL;bx(b,x-h,x+h,y-h,y+h,0,H,'wal',.8);bx(b,x-h-.05,x+h+.05,y-h-.05,y+h+.05,H,H+.10,'capm',.6);bx(b,x-h-.01,x+h+.01,y-h-.01,y+h+.01,.0,.12,'wal2',.3)
    for z in(.7,1.3):bx(b,x+h*.1,x+h+.012,y-h-.012,y-h,z,z+.30,'hvd',0,False)
    tb(b,[(-7,-2.55,.10),(-1.2,-2.55,.10),(3.0,-2.55,.10),(3.12,-2.55,.05),(3.12,-2.55,-.02)],.055,'pip',10,.8);[tb(b,[(x,-2.55,.10),(x+.09,-2.55,.10)],.072,'pip2',10,.5) for x in(-5.2,-2.4,-.6,1.3)]
    tb(b,[(-6.2,2.6,0),(-6.2,2.6,.55),(-6.05,2.6,.72),(-5.6,2.6,.72)],.13,'pip',12);tb(b,[(1.9,5.2,0),(1.9,5.2,.42),(1.9,5.02,.55),(1.9,4.8,.55)],.10,'pip',12)
    # stairwell hut, its door faces left
    x0,x1,y0,y1,H=5.6,8.8,-1.7,2.1,2.75;bx(b,x0,x1,y0,-.62,0,H,'wal',.8);bx(b,x0,x1,.62,y1,0,H,'wal',.8);bx(b,x0,x1,-.62,.62,2.18,H,'wal',.4);bx(b,x0-.10,x1+.1,y0-.1,y1+.1,H,H+.14,'capm',.6);bx(b,x0+.9,x1,-.62,.62,0,2.18,'sw2',0,False);bx(b,x0,x0+.9,-.62,.62,-.02,.0,'st2',0,False)
    for a,c in((-.70,-.62),(.62,.70)):bx(b,x0-.04,x0+.02,a,c,0,2.24,'door',.5)
    bx(b,x0-.04,x0+.02,-.70,.70,2.18,2.26,'door',.5)
    # water tank on legs, antenna
    for dx,dy in((-.6,-.6),(.6,-.6),(.6,.6),(-.6,.6)):tb(b,[(-7.6+dx,4.3+dy,0),(-7.6+dx*.9,4.3+dy*.9,1.3)],.05,'pip2',6)
    tb(b,[(-7.6,4.3,1.3),(-7.6,4.3,1.34),(-7.6,4.3,2.9),(-7.6,4.3,2.94)],[.92,1.0,1.0,.94],'tank',20);tb(b,[(-7.6,4.3,2.94),(-7.6,4.3,3.35)],[1.02,.05],'hv2',20);[tb(b,[(-7.6,4.3,z),(-7.6,4.3,z+.05)],1.02,'pip2',20,.3) for z in(1.7,2.4)]
    tb(b,[(.9,5.7,1.),(.9,5.7,3.9)],.022,'pip2',6);[tb(b,[(.9-l,5.7,z),(.9+l,5.7,z)],.013,'pip2',5,.6) for z,l in((3.0,.42),(3.3,.34),(3.6,.26))]
    return b.mesh()
def wdoor(b,cx,broken=0):   # wired-glass door in the hut wall (roof side)
    if not broken:bx(b,cx,cx+.05,-.60,.60,.02,2.16,'door',.6);bx(b,cx-.012,cx,-.44,.44,.95,1.98,'wire',.4,False);[bx(b,cx-.018,cx-.012,-.44,.44,z,z+.012,'pip2',0,False) for z in np.arange(1.05,1.98,.14)];[bx(b,cx-.018,cx-.012,y,y+.012,.95,1.98,'pip2',0,False) for y in np.arange(-.36,.44,.14)]
def grate(z0,torn,bar='rust',S=.74,c=SKY0):   # skylight grating: whole, or burst upward from below and frozen like that
    b=Build();x,y=c;q=random.Random(6);bx_=lambda a,d:bx(b,*a,z0-.03,z0+.03,d,.5)
    for i in range(8):
        o=-S+2*S*(i+.5)/8
        for ax in(0,1):
            if ax and i%2:continue
            P=[(x+o,y-S,z0),(x+o,y+S,z0)] if ax==0 else [(x-S,y+o,z0-.025),(x+S,y+o,z0-.025)];P=A(P,float)
            if not torn:tb(b,P,.020 if ax==0 else .016,bar if ax==0 else 'rust2',6,.7)
            else:
                for e,s in((0,1),(1,-1)):   # each half bends up and outwards
                    l=q.uniform(.30,.62)*(1. if abs(o)<.5 else 1.35);d=nz(P[1-e]-P[e]);u=np.linspace(0,1,7);h=q.uniform(.25,.62)*(1. if abs(o)<.5 else .4);tw=q.uniform(-.12,.12);sd=A([1.,0,0]) if ax==0 else A([0,1.,0]);tb(b,[P[e]+d*l*(v-.28*v**3)+A([0,0,1.])*h*v**2.1+sd*tw*v*v for v in u],[.020]*6+[.012],bar if ax==0 else 'rust2',6,.7)
    return b.mesh()
def city():
    b=Build();q=random.Random(12)
    for lay,(n,R0,R1,h0,h1,m) in enumerate(((34,105,135,8,34,('ct2','ct3','cw2')),(30,70,92,0,24,('ct1','ct2','cw1')),(22,42,56,-7,10,('ct1','ct3','cw1')))):
        for i in range(n):
            a=2*pi*(i+q.uniform(-.3,.3))/n+lay*.4;R=q.uniform(R0,R1);w,d=q.uniform(4,9)*(1.4 if lay==0 else 1.),q.uniform(4,8);H=q.uniform(h0,h1);c=A([R*math.cos(a),R*math.sin(a)]);t=A([-math.sin(a),math.cos(a)]);r=-c/R;P=[c-t*w/2,c+t*w/2,c+t*w/2-r*d,c-t*w/2-r*d];z0=-32
            f=lambda p,q_,z0,z1,m_:b.add([(*p,z0),(*q_,z0),(*q_,z1),(*p,z1)],[(0,1,2,3),(3,2,1,0)],m_,0,True,False)
            f(P[0],P[1],z0,H,m[0]);f(P[1],P[2],z0,H,m[1]);f(P[3],P[0],z0,H,m[1]);b.add([(*p,H) for p in P],[(0,1,2,3),(3,2,1,0)],'cw3',0,True,False)
            for k in range(int((H+10)/2.6)):
                z=H-1.6-2.6*k;o=r*.05
                if lay<2 or q.random()<.8:f(P[0]*.92+P[1]*.08+o,P[0]*.08+P[1]*.92+o,z-.9,z,m[2])
            if q.random()<.4:e=c+r*(-d/2);b.add([(e[0]-.1,e[1],H),(e[0]+.1,e[1],H),(e[0]+.1,e[1],H+q.uniform(2,6)),(e[0]-.1,e[1],H+5)],[(0,1,2,3),(3,2,1,0)],m[1],0,True,False)
    # a tower crane with its long arm
    a=math.radians(74);R=64;c=A([R*math.cos(a),R*math.sin(a)]);t=A([-math.sin(a),math.cos(a)])
    for k in range(9):
        z=-6+k*3.2
        for p,q_ in(((c-t*.6),(c+t*.6)),((c+t*.6),(c-t*.6))):tb(b,[(*p,z),(*q_,z+3.2)],.16,'flag1',4,0,False)
    for e in(-.7,.7):tb(b,[(*(c+t*e),-8),(*(c+t*e),23.5)],.20,'flag1',4,0,False)
    tb(b,[(*(c-t*8),23.5),(*(c+t*24),23.5)],.24,'flag1',4,0,False);tb(b,[(*(c-t*8),25.0),(*(c+t*22),24.6)],.16,'flag1',4,0,False);[tb(b,[(*(c+t*x),23.5),(*(c+t*(x+1.6)),24.9)],.12,'flag1',4,0,False) for x in np.arange(-8,22,3.2)];tb(b,[(*(c+t*15),23.5),(*(c+t*15),12)],.07,'cw1',4,0,False)
    return b.mesh()
def fans(fr,w,k=1.):
    b=Build()
    for x,y,s in((-4.55,3.7,1.),(-2.75,3.95,.9),(3.3,4.4,.95)):
        d,h=.48*s,1.42*s;w_=.80*s
        for j in range(2):
            c=A([x-w_*.18,y-d-.022,.16+h*(.27+.46*j)]);R=h*.17
            for i in range(5):a=w*9.*(1 if j else -1)+i*2*pi/5;u=A([math.cos(a),0,math.sin(a)]);v=A([-math.sin(a),0,math.cos(a)]);b.add([c+u*R*.18,c+u*R*.95-v*R*.10,c+u*R+v*R*.34,c+u*R*.45+v*R*.30],[(0,1,2,3),(3,2,1,0)],'fanb',0,True,False)
            disc(b,c+A([0,-.006,0]),(1,0,0),(0,0,1),R*.24,'hv2',12)
            for e in(-.5,0,.5):b.add([c+A([e*R*1.1-.006,-.012,-R*1.1]),c+A([e*R*1.1+.006,-.012,-R*1.1]),c+A([e*R*1.1+.006,-.012,R*1.1]),c+A([e*R*1.1-.006,-.012,R*1.1])],[(0,1,2,3),(3,2,1,0)],'hv',0,True,False)
    fr.add(b.mesh())
def pennants(fr,w,gust=0.):
    b=Build();P0,P1=A([-7.4,5.95,3.6]),A([.9,5.7,3.55]);n=26
    pt=lambda u:P0+(P1-P0)*u-A([0,0,1.])*4*.62*u*(1-u)+A([0,.05*math.sin(w*2.+u*7),0]);tb(b,[pt(u) for u in np.linspace(0,1,22)],.010,'hvd',4,0,False)
    for i in range(n):
        u=(i+.5)/n;a=pt(u-.012);c=pt(u+.012);s=.35+.5*gust;m=(a+c)/2+A([.05+.12*s*math.sin(w*5.2+i*1.3),-.05-.10*s*math.sin(w*4.1+i*.9),-.27]);b.add([a,c,m],[(0,1,2),(2,1,0)],('flag1','flag3','flag2')[i%3],0,True,False)
    fr.add(b.mesh())
def pigeons(fr,w,t,t0):   # nine sit on the antenna and the wall until the loudest blow
    b=Build();q=np.random.RandomState(8);X=np.concatenate([np.stack([np.linspace(.52,1.28,4),np.full(4,5.7),np.full(4,3.03)],1),np.stack([np.linspace(-1.7,.3,5)+q.uniform(-.1,.1,5),np.full(5,6.12),np.full(5,1.02)],1)]);a=max(0.,t-t0)
    for i,p in enumerate(X):
        d=.05*(i%4);s=max(0,a-d);R=1 if i%2 else -1
        if s<=0:
            c=p+A([0,0,.07]);b.add(c+A([(-.09,0,.0),(-.02,-.04,.06),(.07,-.02,.075),(.11,0,.11),(.07,.03,.02),(0,.03,-.05)]),[(0,1,2,3,4,5),(5,4,3,2,1,0)],'pig',.5,True,False);b.add(c+A([(.09,-.005,.075),(.135,-.005,.115),(.10,-.005,.145),(.065,-.005,.11)]),[(0,1,2,3),(3,2,1,0)],'pig',.5,True,False);continue
        v=A([q.uniform(-1.6,1.6),-q.uniform(.2,1.3),q.uniform(2.6,4.2)]);c=p+v*s+A([0,0,-.35*s*s]);f=math.sin(s*34+i*2)*1.0+.2;dr=nz(v*A([1,1,.5]));sd=nz(np.cross(dr,A([0,0,1.])));up=np.cross(sd,dr)
        b.add([c-dr*.16,c+sd*.035,c+dr*.13,c-sd*.035,c+up*.05],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,3),(1,3,2)],'pig',.5,True,False)
        for e in(-1,1):w_=c+sd*e*.24*math.cos(f*.9)+up*.24*math.sin(f);b.add([c+dr*.07,c-dr*.08,w_-dr*.10,w_+dr*.02],[(0,1,2,3),(3,2,1,0)],'pig2',.4,True,False)
    fr.add(b.mesh())
ROOF=roof();CITY=city();GRW,GRT=grate(.27,0),grate(.27,1)
_b=Build();wdoor(_b,5.6);DOORR=_b.mesh()
def tilecracks(fr,t,B):   # B: (when, x, y, size, seed). Whatever breaks stays broken
    for t0,x,y,R,s in B:
        if t>=t0:yield (x,y),R,min(1.,(t-t0)/.10),s
def roofset(fr,cam,w,t,torn=False,birds=None,gust=0.):
    sky(fr,cam,w);fr.add(move(CITY,T=(cam['pos'][0]*.6,cam['pos'][1]*.6,0)));fr.add(ROOF);fr.add(GRT if torn else GRW)
    if t<8.2 or t>30:
        if t<8.2:fr.add(DOORR)
    fans(fr,w*(1.-.0));pennants(fr,w,gust);pigeons(fr,w,t,7.2 if birds is None else birds)
# ================================================================ STAIRS
RUN,RISE,NST=.30,.175,10;SX0=.55;SX1=SX0+RUN*NST;SZ1=-RISE*NST;SEX=7.0   # first step, lower landing, exit doors
def stz(x):return 0. if x<SX0 else SZ1 if x>=SX1-1e-6 else -RISE*(int((x-SX0)/RUN)+1)
def stairs():
    b=Build();YB,YF=1.35,-1.15
    bx(b,-3.2,SX0,YF,YB,-.25,0,'st',.5)
    for i in range(NST):x=SX0+RUN*i;z=-RISE*(i+1);bx(b,x,x+RUN+.02,YF,YB,z-.4,z,'st',.55);bx(b,x+.0,x+.045,YF,YB,z+.001,z+.006,'st2',0,False)
    bx(b,SX1,SEX+3.5,YF-.6,YB,SZ1-.3,SZ1,'st',.5)
    bx(b,-3.2,SEX+.1,YB,YB+.2,-3.6,4.6,'sw',0,False)                      # back wall
    P=[(-3.2,YB-.01,.0),(SX0,YB-.01,0.),(SX1,YB-.01,SZ1),(SEX,YB-.01,SZ1)];dz=1.05;b.add([p for p in P]+[(x,y,z+dz) for x,y,z in P],[(i,i+1,5+i,4+i) for i in range(3)]+[(4+i,5+i,i+1,i) for i in range(3)],'sw2',0,True,False);tb(b,[(x,y-.004,z+dz) for x,y,z in P],.018,'sline',5,0,False)
    q=random.Random(3)
    for i in range(14):
        x,z=q.uniform(-2.6,6.6),q.uniform(-1.2,3.6);p=[(x,z)];a=q.uniform(0,6)
        for _ in range(5):a+=q.uniform(-.8,.8);p.append((p[-1][0]+.13*math.cos(a),p[-1][1]+.13*math.sin(a)))
        tb(b,[(u,YB-.012,v) for u,v in p],.007,'sline',4,0,False)
    # amber landing window
    x0,x1,z0,z1=1.15,2.95,.62,2.75;bx(b,x0,x1,YB-.03,YB-.01,z0,z1,'win',0,False);b.add([(x0+.2,YB-.034,z0),(x0+.75,YB-.034,z0),(x0+1.35,YB-.034,z1),(x0+.8,YB-.034,z1)],[(0,1,2,3),(3,2,1,0)],'win2',0,True,False);b.add([(x0+1.0,YB-.034,z0),(x0+1.16,YB-.034,z0),(x0+1.76,YB-.034,z1),(x0+1.6,YB-.034,z1)],[(0,1,2,3),(3,2,1,0)],'win2',0,True,False)
    for a,c in((x0-.08,x0),(x1,x1+.08),((x0+x1)/2-.03,(x0+x1)/2+.03)):bx(b,a,c,YB-.10,YB,z0-.08,z1+.08,'wfr',.5,False)
    for a,c in((z0-.08,z0),(z1,z1+.08),(z0+.95,z0+1.0)):bx(b,x0-.08,x1+.08,YB-.10,YB,a,c,'wfr',.5,False)
    # wall with the empty door frame (roof door from inside)
    for y0,y1,z0_,z1_ in((YF,-.62,0,4.6),(.62,YB,0,4.6),(-.62,.62,2.18,4.6)):bx(b,-1.95,-1.75,y0,y1,z0_,z1_,'sw2',.4,False)
    for y0,y1 in((-.70,-.60),(.60,.70)):bx(b,-1.79,-1.70,y0,y1,0,2.24,'wfr',.5)
    bx(b,-1.79,-1.70,-.70,.70,2.16,2.26,'wfr',.5)
    b.add([(-3.1,-.9,-.01),(-3.1,.9,-.01),(-3.1,.9,2.6),(-3.1,-.9,2.6)],[(0,1,2,3),(3,2,1,0)],'cl1',0,True,False)
    # wall end and steel double doors at the bottom, blue tunnel light behind
    for y0,y1,z0_,z1_ in((YF-.6,-1.0,SZ1,4.6),(1.0,YB,SZ1,4.6),(-1.0,1.0,SZ1+2.25,4.6)):bx(b,SEX,SEX+.2,y0,y1,z0_,z1_,'sw2',.4,False)
    b.add([(SEX+3.3,-3,SZ1),(SEX+3.3,3,SZ1),(SEX+3.3,3,SZ1+4),(SEX+3.3,-3,SZ1+4)],[(0,1,2,3),(3,2,1,0)],'blu',0,True,False);b.add([(SEX+3.2,-.7,SZ1),(SEX+3.2,.7,SZ1),(SEX+3.2,.7,SZ1+1.5),(SEX+3.2,0,SZ1+2.0),(SEX+3.2,-.7,SZ1+1.5)],[(0,1,2,3,4),(4,3,2,1,0)],'blu2',0,True,False)
    # wall handrail
    R=[(-1.4,YB-.16,.92),(SX0,YB-.16,.92),(SX1,YB-.16,SZ1+.92),(SEX-.5,YB-.16,SZ1+.92)];tb(b,R,.026,'irn',8);[tb(b,[(x,YB-.16,z),(x,YB,z-.05)],.014,'irn2',5,.5) for x,z in((-.6,.92),(1.9,SZ1*.45+.92),(5.0,SZ1+.92))]
    return b.mesh()
def rail(bend=0.,shake=0.):   # front iron rail with balusters. bend: how far his weight pushed the lower part down (stays)
    b=Build();y=-.82;top=lambda x:(stz(min(max(x,-9),99)) if 0 else float(np.interp(x,[-9,SX0,SX1,99],[0,0,SZ1,SZ1])))+.90-bend*.24*math.exp(-((x-4.35)/.42)**2)+shake*.006*math.sin(x*9);X=np.linspace(-1.5,6.2,60)
    tb(b,[(x,y,top(x)) for x in X],.028,'irn',8);tb(b,[(x,y,top(x)-.70+(bend*.2*math.exp(-((x-4.35)/.42)**2))) for x in X],.016,'irn2',6)
    for x in np.arange(-1.4,6.2,.235):b_=bend*math.exp(-((x-4.35)/.42)**2);tb(b,[(x,y,top(x)-.72+.2*b_),(x+.05*b_*np.sign(x-4.36),y-.05*b_,top(x)-.36),(x,y,top(x))],.0115,'irn',5,.6)
    for x in(-1.5,.55,3.55,6.2):tb(b,[(x,y,float(np.interp(x,[-9,SX0,SX1,99],[0,0,SZ1,SZ1]))),(x,y,top(x))],.030,'irn2',8)
    return b.mesh()
def exitdoors(a):   # a: swing angle outwards. Both sides of each leaf are drawn, so no face ever turns black
    b=Build();two=lambda V,m,k=.0:b.add(V,[(0,1,2,3),(3,2,1,0)],m,k,True,False)
    for s in(1,-1):
        h=A([SEX+.04,s*1.0]);d=A([math.sin(a),-s*math.cos(a)]);q=lambda u,z,o=0.:(h[0]+d[0]*u-abs(d[1])*o-(d[0]*o*.2),h[1]+d[1]*u-s*d[0]*o,SZ1+z)
        two([q(0,.02),q(.98,.02),q(.98,2.22),q(0,2.22)],'sdoor')
        for u0,u1,z0,z1 in((0,.98,.02,.12),(0,.98,2.10,2.22),(0,.09,.12,2.10),(.89,.98,.12,2.10)):two([q(u0,z0,.012),q(u1,z0,.012),q(u1,z1,.012),q(u0,z1,.012)],'hvd')
        two([q(.16,1.00,.03),q(.84,1.00,.03),q(.84,1.08,.03),q(.16,1.08,.03)],'hvd')
    return b.mesh()
def extras():   # the sides nobody saw in version 1
    s=Build();bx(s,-3.2,SEX+.1,-2.9,-2.7,-3.6,4.6,'sw',0,False)
    for x0 in(-.6,2.6,5.2):
        bx(s,x0,x0+1.2,-2.71,-2.66,1.7,3.6,'win',0,False);[bx(s,a,b,-2.72,-2.60,1.62,3.68,'wfr',.5,False) for a,b in((x0-.08,x0),(x0+1.2,x0+1.28),(x0+.57,x0+.63))];[bx(s,x0-.08,x0+1.28,-2.72,-2.60,a,b,'wfr',.5,False) for a,b in((1.62,1.70),(3.6,3.68),(2.6,2.66))]
    s.add([(-3.2,-2.8,4.6),(SEX+.2,-2.8,4.6),(SEX+.2,1.5,4.6),(-3.2,1.5,4.6)],[(0,1,2,3),(3,2,1,0)],'sw2',0,True,False)
    for x in(-1.,1.4,3.8,6.2):bx(s,x-.1,x+.1,-2.7,1.35,4.28,4.6,'st2',.5,False)
    u=Build();bx(u,-9.,9.,-8.3,-8.,0,UH_,'uw',0,False);bx(u,-9.,9.,-8.,-7.97,0,1.15,'uwb',0,False)
    for x in(-6.5,-2.2,2.2,6.5):bx(u,x-.25,x+.25,-8.,-7.7,0,UH_,'up2',.4,False)
    u.add([(-1.5,-7.95,1.5),(1.5,-7.95,1.5),(1.5,-7.95,2.7),(-1.5,-7.95,2.7)],[(0,1,2,3),(3,2,1,0)],'exl',0,True,False);[bx(u,x-.03,x+.03,-7.96,-7.86,1.45,2.75,'up2',.4,False) for x in(-1.5,-.5,.5,1.5)]
    return s.mesh(),u.mesh()
UH_=3.55;XS,XU=extras()
STAIRS=stairs()
def stairset(fr,cam,w,t,bend=0.,door=0.,shake=0.):fr.add(XS);fr.add(STAIRS);fr.add(rail(bend,shake));fr.add(exitdoors(door))
# ================================================================ UNDERPASS
UH=3.55;USK=(-.45,.45);UPX=-2.55;UPY=.62   # ceiling, middle of the grating above, the pillar he breaks
def under(cr=0):
    b=Build();q=random.Random(9);hole=box(USK[0]-.8,USK[1]-.8,USK[0]+.8,USK[1]+.8);X0,X1,Y0,Y1=-9.,9.,-8.,30.
    flat_(b,box(X0,Y0,X1,Y1),0.,'uf')
    for i in range(20):x,y=q.uniform(-7,7),q.uniform(-4,14);g=unary_union([Point(x+q.uniform(-.7,.7),y+q.uniform(-.3,.3)).buffer(q.uniform(.2,.6),5) for _ in range(4)]);flat_(b,g,.003+.0002*i,'uf2')
    flat_(b,unary_union([LineString([(X0,y),(X1,y)]).buffer(.014) for y in np.arange(-6.6,24,2.6)]+[LineString([(x,Y0),(x,Y1)]).buffer(.014) for x in(-6.5,-3.9,-1.3,1.3,3.9,6.5)]),.009,'ufl')
    # walls, blue painted band, ceiling with a hole, beams
    for x,s in((X0,1),(X1,-1)):
        a,c=(x-.3,x) if s>0 else (x,x+.3);bx(b,a,c,Y0,Y1,0,UH,'uw',0,False);bx(b,x if s>0 else x-.02,x+.02 if s>0 else x,Y0,Y1,0,1.15,'uwb',0,False)
        for y in np.arange(-5,28,4.4):bx(b,x if s>0 else x-.32,x+.32 if s>0 else x,y,y+.5,0,UH,'up2',.4,False)
    T=tri2(box(X0,Y0,X1,Y1).difference(hole));V=A([(x,y,UH) for c in T for x,y in c]);b.add(V,[(3*i+2,3*i+1,3*i) for i in range(len(T))],'uc',0,True,False)
    for y in np.arange(-3.6,28,4.4):bx(b,X0,X1,y-.22,y+.22,UH-.42,UH,'uc2',.5,False)
    for x in(-3.9,3.6):bx(b,x-.16,x+.16,Y0,Y1,UH-.30,UH,'uc2',.4,False)
    a0,a1,c0,c1=hole.bounds
    for p in((a0-.04,a0,c0,c1),(a1,a1+.04,c0,c1),(a0,a1,c0-.04,c0),(a0,a1,c1,c1+.04)):bx(b,*[p[0],p[1],p[2],p[3]],UH-.02,UH+.75,'up2',.3,False)
    # pillars in rows; the near left one can crack
    for x in(UPX,4.4):
        for y in(UPY,5.0,9.4,13.8,18.2,22.6):
            if x==UPX and y==UPY:continue
            h=.30;bx(b,x-h,x+h,y-h,y+h,0,UH-.42,'up',.7,False);bx(b,x-h-.012,x+h+.012,y-h-.012,y+h+.012,0,1.0,'uwb',.2,False);bx(b,x-h-.10,x+h+.10,y-h-.10,y+h+.10,UH-.62,UH-.42,'up2',.4,False)
    # pipes
    for x,z,r in((-8.7,2.9,.09),(-8.7,2.6,.06),(8.6,2.7,.10),(3.0,UH-.5,.07)):tb(b,[(x,y,z) for y in np.linspace(-6,28,18)],r,'upi',9,.6,False)
    tb(b,[(-5.5,-1.62,2.92),(-2.2,-1.62,2.92),(2.2,-1.62,2.92),(5.5,-1.62,2.92)],.085,'upi',10,.8,False);[tb(b,[(x,-1.62,2.92),(x+.10,-1.62,2.92)],.108,'up2',10,.5,False) for x in(-2.9,-.9,1.1,3.0)];[tb(b,[(x,-1.62,2.92),(x,-1.62,UH)],.016,'uw2',5,.4,False) for x in(-1.8,.4,2.4)]
    # far exit: three bright arches in a dark end wall
    yb=27.;H=UH
    W=box(X0,0,X1,H);AR=unary_union([unary_union([box(c-1.55,0,c+1.55,1.7),Point(c,1.7).buffer(1.55,24)]).intersection(box(-99,0,99,3.2)) for c in(-4.6,0.9,6.2)]);T=tri2(W.difference(AR));V=A([(x,yb,z) for c in T for x,z in c]);b.add(V,[(3*i,3*i+1,3*i+2) for i in range(len(T))],'uw2',0,True,False)
    b.add([(-12,yb+3.4,-.1),(12,yb+3.4,-.1),(12,yb+3.4,5),(-12,yb+3.4,5)],[(0,1,2,3),(3,2,1,0)],'exl',0,True,False);b.add([(-12,yb+3.3,1.1),(12,yb+3.3,1.1),(12,yb+3.3,2.1),(-12,yb+3.3,2.1)],[(0,1,2,3),(3,2,1,0)],'exl2',0,True,False)
    T=tri2(affinity.scale(AR,1.0,.0001).buffer(.01));flat_(b,unary_union([Polygon([(c-1.5,yb),(c+1.5,yb),(c*.9+1.1,yb-9),(c*.9-1.1,yb-9)]) for c in(-4.6,.9,6.2)]),.012,'up')   # light lying on the far floor
    # pale sky above the grating
    b.add([(a0-1,c0-1,UH+2.4),(a1+1,c0-1,UH+2.4),(a1+1,c1+1,UH+2.4),(a0-1,c1+1,UH+2.4)],[(0,1,2,3),(3,2,1,0)],'sky2',0,True,False);b.add([(a0-1,c0+.2,UH+2.35),(a1+1,c0-.3,UH+2.35),(a1+1,c0+.4,UH+2.35),(a0-1,c0+.8,UH+2.35)],[(0,1,2,3),(3,2,1,0)],'exl2',0,True,False)
    return b.mesh()
def pillar(cr):
    b=Build();x,y,h=UPX,UPY,.30
    if not cr:bx(b,x-h,x+h,y-h,y+h,0,UH-.42,'up',.8,False)
    else:   # a bite out of the front right edge where he landed, and deep cracks
        Z=[0,.95,1.12,1.42,1.62,UH-.42];D=[0,0,.13,.17,0,0]
        for i in range(5):
            z0,z1,d0,d1=Z[i],Z[i+1],D[i],D[i+1];P=lambda z,d:[(x-h,y-h,z),(x+h-d,y-h,z),(x+h,y-h+d,z),(x+h,y+h,z),(x-h,y+h,z)];b.add(P(z0,d0)+P(z1,d1),[(j,(j+1)%5,5+(j+1)%5,5+j) for j in range(5)],'up' if d0+d1==0 else 'up2',.8,True,False)
    bx(b,x-h-.012,x+h+.012,y-h-.012,y+h+.012,0,.95,'uwb',.3,False);bx(b,x-h-.10,x+h+.10,y-h-.10,y+h+.10,UH-.62,UH-.42,'up2',.4,False)
    if cr:
        q=random.Random(5)
        for f,(o,u_) in enumerate(((A([x,y-h-.006,1.3]),A([1.,0,0])),(A([x+h+.006,y,1.3]),A([0,1.,0])))):
            for i in range(9):
                a=2*pi*(i+q.uniform(-.3,.3))/9;p=[A([.10 if f==0 else -.10,0.])];r=0
                while r<q.uniform(.45,1.0):
                    s=q.uniform(.07,.13);r+=s;a+=q.uniform(-.4,.4);n_=p[-1]+A([math.cos(a),1.5*math.sin(a)])*s
                    if n_[1]>.24+.10*math.sin(i*2.3):break
                    p.append(A([max(-.29,min(.29,n_[0])),n_[1]]))   # never higher than a head: cracks above his hair look like antennae
                if len(p)>2:tb(b,[o+u_*v[0]+A([0,0,v[1]]) for v in p],[.011]*(len(p)-1)+[.002],'gapu',4,0,False)
    return b.mesh()
UNDER=under();UPIL={k:pillar(k) for k in(0,1)};UGW,UGT=grate(UH+.02,0,'rust',.80,USK),grate(UH+.02,1,'rust',.80,USK)
def cars(fr,w):   # soft shapes of traffic crossing behind the far arches
    b=Build()
    for i in range(3):
        x=((w*(3.4+i*.9)+i*9.)%30)-15;y=29.2;P=[(-1.1,.25),(1.1,.25),(1.05,.75),(.55,.82),(.25,1.2),(-.6,1.2),(-.95,.8),(-1.1,.72)];b.add([(x+u,y,z) for u,z in P],[tuple(range(8)),tuple(range(7,-1,-1))],'car',0,True,False)
    fr.add(b.mesh())
def underset(fr,cam,w,t,crack_=False,torn=False):fr.add(XU);fr.add(UNDER);fr.add(UPIL[int(crack_)]);fr.add(UGT if torn else UGW);cars(fr,w)
if __name__=='__main__':
    import cv2,sys
    from visage import AT;from cast import KOVA,VANE;import rig;from look import base
    def L(z,cam):
        M=cam['R'];r,u_,bk=M[:,0],M[:,1],M[:,2]
        if z=='R':return dict(key=SUN,keyc='#fffaf0',shade='#c2cbe6',rim=nz(-SUN*A([1,1,-.6])),rimc='#ffffff',rimk=.8,rim2=r*.75-bk*.45,rim2c='#cfeeff',rim2k=.4,fog=(40,190,.4),focus=cam['look'],shadow=6.,pts=[],foglo='#c4ebfd',foghi='#38BDF8')
        if z=='S':return dict(key=nz(A([-.35,-.45,.85])),keyc='#ffc58a',shade='#c98a6a',rim=nz(A([.3,.9,.4])),rimc='#FFB347',rimk=.9,rim2=-r*.75-bk*.4,rim2c='#8fb4dc',rim2k=.5,fog=(9,30,.3),focus=cam['look'],shadow=5.,pts=[],foglo='#d78a50',foghi='#EA580C')
        return dict(key=nz(A([-.15,-.55,.80])),keyc='#e6eefb',shade='#b6c2da',rim=nz(A([-.4,.7,.6])),rimc='#cfe0f2',rimk=.9,rim2=r*.75-bk*.45,rim2c='#94A3B8',rim2k=.7,fog=(7,30,.55),focus=cam['look'],shadow=0.,pts=[],foglo='#9fb6cf',foghi='#6f87a6')
    O=[]
    for z,p,l,f in(('R',(0,-5.3,.7),(0,0,1.15),42),('R',(-3.4,-4.0,1.7),(2.4,1.2,.9),50),('R',(-1.2,-5.2,2.0),(-.5,0,.6),40),('S',(.6,-5.4,.6),(.9,0,.55),46),('S',(3.6,-5.0,-.4),(4.9,0,-.75),50),('U',(0,-5.6,.75),(0,0,1.25),46),('U',(.6,-6.6,.5),(-.3,3,1.7),54)):
        fr=Frame();cam=camera(p,l,f);dict(R=lambda:roofset(fr,cam,1.,1.),S=lambda:stairset(fr,cam,1.,9.,.0,.5),U=lambda:underset(fr,cam,1.,20.,True,False))[z]()
        for F_,x,y in((VANE[1],-.8,1.1),(KOVA[0],.8,-1.1)):
            dx=dict(R=0,S=(4.6 if p[0]>2 else .2),U=0)[z];zz=max(stz(dx+x-.15),stz(dx+x+.15)) if z=='S' else 0;G,Lm=F_.pose({**rig.pose(**base),'yaw':y});[fr.add(move(m,T=(x+dx,0,zz))) for m in Lm]
        O.append(cv2.resize(draw(fr,cam,L(z,cam),AT('focus'),540,960,2),(405,720),interpolation=cv2.INTER_AREA))
    cv2.imwrite('still/sets.jpg',np.hstack(O)[:,:,::-1],[1,92])
