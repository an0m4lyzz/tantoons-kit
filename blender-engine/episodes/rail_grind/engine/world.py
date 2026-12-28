# THE FRACTURED OBSIDIAN SKY-RING. A round floating arena, radius 13 m, centre (0,0,0). Vexia stands at the centre and fires towards -y and up. She leaves over the +y rim.
import numpy as np,math,random,shapely
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity
from scipy.spatial import Voronoi,ConvexHull
from geo import *
mat('st1','#262633','#161620',rim=0);mat('st2','#2b2b3a','#191925',rim=0);mat('st3','#21212d','#13131c',rim=0);mat('st4','#30304a','#1c1c2c',rim=0);mat('side','#14141d','#0d0d14',rim=0);mat('gap','#0b0b11',em=1,fog=.6)
mat('mono','#262633','#13131c',rim=.75);mat('mono2','#2f2f42','#191926',rim=.75);mat('under','#1c1b2b','#100f1a',rim=.55);mat('rub','#2b2b3a','#161620',rim=.55);mat('rub2','#212130','#11111a',rim=.55)
mat('mag','#991B1B',em=1,fog=.3);mat('maghot','#FF1E42',em=1,fog=.3);mat('mol','#FF7A1E',em=1,fog=.2,k=1.1);mat('molhot','#FFE7A0',em=1,fog=.2,k=1.1);mat('cutr','#FF1E42',em=1,fog=.2);mat('cutl','#A3E635',em=1,fog=.2)
for n_,c_ in(('sk0','#170c36'),('sk1','#241052'),('sk2','#2E1065'),('sk3','#43178c'),('sk4','#5B21B6'),('sk5','#7C3AED'),('star','#e6dcff'),('skc','#1b6fa8')):mat(n_,c_,em=1,fog=0)
RAD=13.;M1A=math.radians(123);M1=A([math.cos(M1A)*11.3,math.sin(M1A)*11.3,0.])   # monolith number one: sheared on frame 1, broken for the rest of the film
polys=lambda g:[] if g.is_empty else [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
def tri2(g):   # any polygon, holes included -> exact triangles, all facing up
    o=[]
    for p in polys(g):
        for t in shapely.constrained_delaunay_triangles(p).geoms:c=list(t.exterior.coords)[:3];o.append(c if t.exterior.is_ccw else c[::-1])
    return o
def flat_(b,g,z,m):
    T=tri2(g)
    if T:V=A([(x,y,z) for c in T for x,y in c]);b.add(V,[(3*i,3*i+1,3*i+2) for i in range(len(T))],m,0,True,False)
def prism(b,p,z0,z1,m,ink=.55,side='side'):
    c=list(p.exterior.coords)[:-1];c=c if p.exterior.is_ccw else c[::-1];n=len(c);T=tri2(p);b.add([(x,y,z1) for t in T for x,y in t],[(3*i,3*i+1,3*i+2) for i in range(len(T))],m,0)
    b.add([(x,y,z0) for x,y in c]+[(x,y,z1) for x,y in c],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],side,0)
_q=random.Random(4);RIM=Polygon([((RAD+_q.uniform(-.45,.35))*math.cos(2*pi*i/72),(RAD+_q.uniform(-.45,.35))*math.sin(2*pi*i/72)) for i in range(72)])
NOTCH=Polygon([(-2.7,14.5),(-1.7,11.9),(-.95,10.6),(-.35,9.2),(.05,8.5),(.5,9.4),(1.0,10.5),(1.85,11.7),(2.8,14.5)])   # the V the cannon cuts out of the far rim
def floor(cut=None):
    b=Build();q=random.Random(11);pts=[(0,0)]
    for k in range(1,16):   # tiles laid in rings
        r=k*.98;n=max(6,int(2*pi*r/1.22))
        for i in range(n):a=2*pi*(i+.5*(k%2))/n+q.uniform(-.16,.16)/r;e=r+q.uniform(-.20,.20);pts.append((e*math.cos(a),e*math.sin(a)))
    V=Voronoi(pts);out=RIM if cut is None else RIM.difference(cut);groove=unary_union([Point(0,0).buffer(r+.045,64).difference(Point(0,0).buffer(r-.045,64)) for r in(3.4,7.3,10.2)])
    for r in V.point_region:
        reg=V.regions[r]
        if -1 in reg or len(reg)<3:continue
        c=Polygon(V.vertices[reg]).intersection(out).difference(groove);m=q.choice(('st1','st1','st1','st2','st2','st3','st4'));z=q.uniform(-.012,.010)
        for p in polys(c):
            for p in polys(p.buffer(-.014,join_style=2).simplify(.010)):
                if p.area<.012:continue
                prism(b,p,-.35,z,m)
                if q.random()<.34 and p.area>.3:   # hairline cracks
                    cx,cy=p.centroid.coords[0];an=q.uniform(0,6.3);L=[(cx,cy)]
                    for k in range(4):an+=q.uniform(-.7,.7);L.append((L[-1][0]+.17*math.cos(an),L[-1][1]+.17*math.sin(an)))
                    w=(.008,.010,.007,.004);flat_(b,unary_union([LineString(L[i:i+2]).buffer(w[i]) for i in range(4)]).intersection(p),z+.004,'gap')
    flat_(b,out.buffer(-.05),-.10,'gap');return b.mesh()
def hull(P,m,ink=1.,cast=True):   # convex flat-shaded stone from a cloud of points
    P=A(P,float);h=ConvexHull(P);c=P.mean(0);T=[]
    for f,e in zip(h.simplices,h.equations):T.append(f if np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])@e[:3]>0 else f[::-1])
    u,i=np.unique(A(T),return_inverse=True);return Mesh(P[u],i.reshape(-1,3),m,ink,True,cast=cast)
def rock(seed,s=1.,sh=(1,1,1),m='rub'):q=np.random.RandomState(seed);v=q.normal(size=(17,3));v/=np.linalg.norm(v,axis=1)[:,None];return hull(v*q.uniform(.72,1.05,(17,1))*A(sh)*s,m)
def move(m,R=np.eye(3),T=(0,0,0),k=1.):return Mesh.remake(m,(m.P*k)@A(R).T+A(T))
def under(cut=None):   # the island's root: a jagged cone of rock hanging in the void
    q=random.Random(8);L=[];n=30
    for j,(z,r) in enumerate(((-.30,.985),(-1.1,.95),(-2.6,.80),(-4.6,.60),(-7.2,.36),(-9.8,.16),(-12.6,.02))):
        for i in range(n):
            a=2*pi*(i+.5*(j%2))/n;R=RAD*r*q.uniform(.86,1.04) if j else RAD*.985
            if cut is not None and j<2 and Point(R*math.cos(a),R*math.sin(a)).within(cut.buffer(.3)):R=8.7
            L.append((R*math.cos(a),R*math.sin(a),z-(q.uniform(0,.9)*(j>0))))
    F=[]
    for j in range(6):
        for i in range(n):a,b_=j*n+i,j*n+(i+1)%n;c,d=(j+1)*n+i,(j+1)*n+(i+1)%n;F+=[(a,c,b_),(b_,c,d)] if j%2 else [(a,c,d),(a,d,b_)]
    b=Build();b.add(L,F,'under',.8);return b.mesh()
def column(h,w,seed,lean=.06):   # a slab of black glass: hexagonal, tapering, with a broken crown
    q=random.Random(seed);n=6;a0=q.uniform(0,1);lv=[(-.6,1.05),(h*.33,.98),(h*.68,.84),(h*.86,.66)];V=[];lx,ly=q.uniform(-lean,lean),q.uniform(-lean,lean)
    for j,(z,r) in enumerate(lv):
        for i in range(n):a=a0+2*pi*i/n;e=w*r*(1.+.16*math.sin(i*2.4+seed));V.append((e*math.cos(a)+lx*z,e*math.sin(a)*.72+ly*z,z+(q.uniform(-.09,.09)*h if j else 0)))
    V.append((lx*h+w*q.uniform(-.35,.35),ly*h,h));F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)]+[(3*n+i,3*n+(i+1)%n,4*n) for i in range(n)];return A(V),F
def clip(V,F,N,d):   # keep the half where V.N<=d; returns the piece and the outline of the cut
    N=nz(N);P=[];G=[];cut=[]
    for f in F:
        o=[]
        for i in range(len(f)):
            a,b=V[f[i]],V[f[(i+1)%len(f)]];x,y=a@N-d,b@N-d
            if x<=0:o.append(a)
            if x*y<0:p=a+(b-a)*(x/(x-y));o.append(p);cut.append(p)
        if len(o)>2:G.append(tuple(range(len(P),len(P)+len(o))));P+=o
    c=A(cut);m=c.mean(0);x=nz(np.cross(N,A([.2,.1,1.])));y=np.cross(N,x);an=np.arctan2((c-m)@y,(c-m)@x);c=c[np.argsort(an)][::2];return P,G,c
def monolith(h,w,seed,m='mono'):V,F=column(h,w,seed);b=Build();b.add(V,F,m,1.);return b.mesh()
# monolith one, cut clean through on a slant; both faces glow where the lances went in
_V,_F=column(8.6,1.45,77,.02);CUTN=nz(A([.62,-.20,1.]));CUTD=float(A([0,0,4.0])@CUTN)
def _half(s):
    P,G,c=clip(_V,_F,CUTN*s,CUTD*s);b=Build();b.add(P,G,'mono2',1.);c=A(c);m=c.mean(0);n=len(c);k=list(range(n));k=k if s>0 else k[::-1]
    for e,mm,o in((1.,'cutr',.0),(.93,'cutl',.012),(.87,'mono',.024)):b.add(m+(c-m)*e+CUTN*s*o,[tuple(k)],mm,0,True,False)
    return b.mesh()
M1LO,M1HI=_half(1),_half(-1);M1C=A([0,0,6.2])
def m1fall(a):   # the upper half: slides down the cut, topples outwards and drops into the nebula
    if a>=9:return None
    a=max(0.,a);out=nz(A([M1[0],M1[1],0]));s=nz(A([-CUTN[0]*CUTN[2],-CUTN[1]*CUTN[2],1-CUTN[2]**2]));k=min(a,.7);an=.10*k+1.05*max(0,a-.35)**1.6;ax=nz(np.cross(A([0,0,1.]),out));c,s_=math.cos(an),math.sin(an);K=A([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);R=np.eye(3)+s_*K+(1-c)*K@K
    T=-s*(.9*k*k+.10*k)+CUTN*.05*min(1,a*8)+out*(1.5*max(0,a-.35)**1.3)+A([0,0,-4.3*max(0,a-.55)**2]);return move(M1HI,R,M1+M1C-R@M1C+T)
print('building the sky-ring...',end=' ',flush=True)
FLOOR=floor();FLOORN=floor(NOTCH);UNDER=under();UNDERN=under(NOTCH);M1L=move(M1LO,T=M1)
_mo=[]
for i in range(17):
    a=2*pi*i/17+.10;dg=abs((a-pi/2+pi)%(2*pi)-pi);q=random.Random(i+50)
    if dg<.30 or abs((a-M1A+pi)%(2*pi)-pi)<.24:continue
    r=11.9+q.uniform(-.3,.5);h=q.uniform(2.6,6.8);t=a+pi/2+q.uniform(-.3,.3);c,s=math.cos(t),math.sin(t);_mo.append(move(monolith(h,q.uniform(.62,1.15),i+3,'mono' if i%3 else 'mono2'),A([[c,-s,0],[s,c,0],[0,0,1]]),(r*math.cos(a),r*math.sin(a),0)))
    for k in range(2):b_=a+q.uniform(-.13,.13);e=q.uniform(.22,.5);_mo.append(move(rock(i*7+k,e,(1.2,.9,.7),'rub2'),T=((r-q.uniform(.8,1.5))*math.cos(b_),(r-q.uniform(.8,1.5))*math.sin(b_),e*.35)))
MONOS=join(_mo)
# floating stones round the ring
_fr=np.random.RandomState(21);FLO=[]
for i in range(54):
    a=_fr.uniform(0,2*pi);r=_fr.uniform(15.5,34);z=_fr.uniform(-9,13)*(.5+.5*(r/34));s=_fr.uniform(.18,1.)**2*2.0+.16;FLO.append((rock(200+i,s,(1.,_fr.uniform(.7,1.2),_fr.uniform(.6,1.5)),'under' if i%3 else 'mono'),r,a,z,_fr.uniform(.5,1.5),_fr.uniform(0,6)))
def floaters(w,blow=0.):   # slow drift; blow pushes them away from the arena
    L=[]
    for m,r,a,z,k,ph in FLO:b=a+.012*w*k;e=r+blow*9*k;an=w*.10*k+ph;c,s=math.cos(an),math.sin(an);L.append(move(m,A([[c,-s,0],[s,c,0],[0,0,1]])@A([[1,0,0],[0,math.cos(ph),-math.sin(ph)],[0,math.sin(ph),math.cos(ph)]]),(e*math.cos(b),e*math.sin(b),z+.35*math.sin(w*.5*k+ph)+blow*2)))
    return join(L)
# nebula: billowing flat-toned cloud banks on a dome that travels with the camera
def _sph(az,el,R):az,el=np.radians(az),np.radians(el);return np.stack([R*np.cos(el)*np.cos(az),R*np.cos(el)*np.sin(az),R*np.sin(el)],1)
def bank(az,el,W,H,seed,tilt=0.):
    q=random.Random(seed);S=[]
    for i in range(26):u=q.uniform(-1,1);r=H*(1-abs(u)**1.7*.80)*q.uniform(.30,.62);S.append(Point(u*W/2,q.uniform(-.42,.42)*H*(1-abs(u)*.7)).buffer(r,10))
    g=unary_union(S);k=1/max(.35,math.cos(math.radians(el)));return affinity.translate(affinity.scale(affinity.rotate(g,tilt),k,1,origin=(0,0)),az,el)
def clouds():
    b=Build();q=random.Random(17);R=178.
    def lay(g,m,R):
        T=tri2(g.simplify(.10).segmentize(6.))
        if T:V=A([p for t in T for p in t]);b.add(_sph(V[:,0],V[:,1],R),[(3*i+2,3*i+1,3*i) for i in range(len(T))],m,0,True,False)
    for lay_,(m,m2,n,el,W,H,R) in enumerate((('sk1','sk2',12,(-60,62),(44,70),(9,17),176.),('sk2','sk3',13,(-52,34),(34,56),(6,12),158.),('sk3','sk4',12,(-42,14),(26,46),(4,9),142.),('sk4','sk5',9,(-34,6),(18,34),(2.4,5),127.))):
        for i in range(n):
            az=360*(i+q.uniform(-.3,.3))/n+lay_*17;e=q.uniform(*el);w,h=q.uniform(*W),q.uniform(*H);g=bank(az,e,w,h,seed=lay_*100+i,tilt=q.uniform(-16,10));lay(g,m,R)
            hi=g.difference(affinity.translate(g,h*.10,-h*.17));lay(hi.buffer(-.10),m2,R*.985)   # lit crest, light from the upper left
    q=np.random.RandomState(3);n=300;az=q.uniform(0,360,n);el=np.degrees(np.arcsin(q.uniform(-.75,1,n)));C=_sph(az,el,186.);s=q.uniform(.12,.42,n)*np.where(q.random(n)<.08,2.2,1.)
    for c,e in zip(C,s):z=nz(-c);x=nz(np.cross(A([0,0,1.])+1e-3,z));y=np.cross(z,x);b.add([c+x*e,c+y*e*1.5,c-x*e,c-y*e*1.5],[(0,1,2,3)],'star',0,True,False)
    return b.mesh()
CLOUDS=clouds()
def sky(fr,cam,w):a=.0035*w;c,s=math.cos(a),math.sin(a);fr.add(move(CLOUDS,A([[c,-s,0],[s,c,0],[0,0,1]]),cam['pos']))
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
# ---- permanent damage
TRX=.21;TR0,TR1=.35,7.2   # the twin trenches her boots burn: x=+-TRX, from TR0 to TR1 along +y
def trench(k):
    if k<=0:return None
    b=Build();y1=TR0+(TR1-TR0)*min(1,k);n=max(4,int((y1-TR0)*5));y=np.linspace(TR0,y1,n)
    for s in(1,-1):
        q=np.random.RandomState(5+s);W=q.uniform(.8,1.2,(int((TR1-TR0)*5)+2,2));cx=s*TRX+s*.030*(y-TR0)
        for w,m,z in((.150,'gap',.016),(.112,'mag',.020),(.070,'mol',.024),(.026,'molhot',.028)):
            e=np.minimum(1,np.minimum((y-TR0)*3+.15,(y1-y)*2.2+.12));L=cx-w*e*W[:n,0];R=cx+w*e*W[:n,1];b.add(np.concatenate([np.c_[L,y,np.full(n,z)],np.c_[R,y,np.full(n,z)]]),[(i,n+i,n+i+1,i+1) for i in range(n-1)],m,0,True,False)
        for i in range(0,n-1,1):   # stone shoved up along the lips
            for sd in(-1,1):
                if q.random()<.62:e=q.uniform(.05,.13);c=A([cx[i]+sd*(.15+e*.6),y[i],0]);h=q.uniform(.05,.17);b.add([c+A([-e,-.10,0]),c+A([e*.7,-.09,0]),c+A([e*.8,.11,0]),c+A([-e*.9,.10,0]),c+A([sd*e*.8,q.uniform(-.05,.05),h])],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'st2',.7)
    return b.mesh()
_tr={}
def world(fr,cam,w,m1=9.,notch=False,tr=0.,blow=0.,skip_mono=False):
    sky(fr,cam,w);fr.add(FLOORN if notch else FLOOR);fr.add(UNDERN if notch else UNDER);fr.add(M1L);h=m1fall(m1)
    if h is not None:fr.add(h)
    if not skip_mono:fr.add(MONOS)
    fr.add(floaters(w,blow))
    if tr>0:
        k=round(tr,3)
        if k not in _tr:
            if len(_tr)>80:_tr.clear()
            _tr[k]=trench(k)
        fr.add(_tr[k])
NIGHT=dict(foglo='#2E1065',foghi='#0E0A1F')
print('done',len(FLOOR.T),len(CLOUDS.T),len(MONOS.T))
if __name__=='__main__':
    import cv2,time
    from cast import KAEL,VEX;import rig;from visage import AT
    def lt(cam,**k):M=cam['R'];r,b=M[:,0],M[:,2];return {**dict(key=-r*.55+A([0,0,.62])+b*.50,keyc='#f4f0ff',shade='#b7b0e0',rim=-r*.8+A([0,0,.45])-b*.45,rimc='#b9a6ff',rimk=.85,rim2=r*.8-b*.45,rim2c='#7C3AED',rim2k=.6,fog=(16,75,.55),focus=cam['look'],shadow=14.,pts=[],inkw=.0046,inkb=.0004,**NIGHT),**k}
    R=[]
    for pos,look,fov,k in(((1.6,-4.6,.75),(-.6,2,2.0),58,{}),((5.5,-16,13.),(0,1,.2),50,{}),((-6.5,-14,17),(0,5,0),58,dict(notch=True,tr=1.)),((1.8,1.0,.5),(M1[0]*.9,M1[1]*.9,4.),62,dict(m1=.45))):
        z=time.time();cam=camera(pos,look,fov);f=Frame();world(f,cam,3.,**k);G,L=VEX[1,0].pose(rig.pose(yaw=.2,wind=A([.1,.3,.05]),wt=1.));[f.add(m) for m in L];z1=time.time();R.append(draw(f,cam,lt(cam),AT('focus','smug'),720,1280));print(round(z1-z,2),round(time.time()-z1,2))
    cv2.imwrite('still/world.jpg',np.hstack(R)[:,:,::-1],[1,93])
