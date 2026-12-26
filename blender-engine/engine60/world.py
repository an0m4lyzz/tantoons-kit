# The Sunken Obsidian Throne Vault. North (the throne) is +y. Everything is real geometry, so edges stay razor sharp at any distance.
import numpy as np,math,random
from shapely.geometry import Polygon,LineString,box,Point,MultiPoint
from shapely.ops import unary_union,triangulate
from scipy.spatial import Voronoi
from geo import *;import rig,cast
from rig import tube
mat('st1','#181820','#0E0E14',rim=0);mat('st2','#1e1e28','#111118',rim=0);mat('st3','#15151c','#0c0c11',rim=0);mat('st4','#24232d','#14141b',rim=0);mat('side','#121118','#0b0b10',rim=0);mat('gap','#0a0a0e',em=1);mat('lipA','#B23A06',em=1);mat('lipB','#4a1e14',em=1);mat('crust','#3a140a',em=1)
mat('pil','#24232e','#121219',rim=.42);mat('pil2','#2e2d39','#17171f',rim=.42);mat('pil3','#1b1a23','#0f0f15',rim=.42);mat('wall','#1a1a23','#0e0e14',rim=0);mat('obs','#1f1d2a','#0f0e17',rim=.6);mat('obs2','#2b2839','#16141f',rim=.6);mat('rub','#2b2a35','#15151d',rim=.5);mat('rub2','#211f29','#111017',rim=.5)
_r=random.Random(3)
# ---- magma fissures (centre lines and half widths)
PA=(-3.8,2.3);PB=(3.8,-1.2);S0=(-2.0,-3.0)      # broken pillar, pulley pillar, where the greatsword is planted
def jag(P,n,a,seed):
    q=random.Random(seed);o=[]
    for (x0,y0),(x1,y1) in zip(P,P[1:]):
        d=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/d,(x1-x0)/d
        for i in range(n):u=i/n;k=q.uniform(-a,a) if i else 0;o.append((x0+(x1-x0)*u+nx*k,y0+(y1-y0)*u+ny*k))
    return o+[P[-1]]
FIS=[(jag([(-9,5.1),(-4.5,5.9),(0,5.75),(3.4,6.1),(9,5.4)],7,.16,1),.40),(jag([(-9,-6.2),(-4.6,-6.4),(-1.2,-5.2),(1.6,-6.3),(5,-5.2),(9,-6)],6,.18,2),.16),(jag([(5.6,6),(5.2,2.6),(6.4,-.6),(5.6,-5.2)],6,.16,3),.17),(jag([(-5.4,5.8),(-6.2,1.4),(-5.3,-2.2),(-6.4,-6.2)],6,.16,4),.18),(jag([(-1.2,5.7),(-1.6,3.9),(-.8,2.6),(-1.5,1.2)],5,.12,5),.085),(jag([(1.7,-6.2),(1.2,-4.2),(2.0,-2.9)],5,.10,6),.075),(jag([(-5.6,-2.2),(-4.1,-2.0),(-3.4,-1.4)],4,.08,7),.065),(jag([(5.6,1.),(4.3,1.5),(3.2,1.1),(2.5,1.7)],4,.08,8),.065),(jag([(-2,9),(-1.1,7.4),(-1.4,5.9)],4,.05,9),.0)]
def wob(L,w,seed):
    q=random.Random(seed);n=len(L);a=[];b=[]
    for i,(x,y) in enumerate(L):
        x0,y0=L[max(0,i-1)];x1,y1=L[min(n-1,i+1)];d=math.hypot(x1-x0,y1-y0)+1e-9;nx,ny=-(y1-y0)/d,(x1-x0)/d;e=min(1,min(i,n-1-i)/3+.05) if w<.10 else 1;w1=w*e*q.uniform(.7,1.35);w2=w*e*q.uniform(.7,1.35);a.append((x+nx*w1,y+ny*w1));b.append((x-nx*w2,y-ny*w2))
    return Polygon(a+b[::-1]).buffer(0)
FP_=[wob(L,w,i+20) for i,(L,w) in enumerate(FIS) if w>0];FU=unary_union(FP_);AR=box(-8.6,-12,8.6,12.2);DAIS=box(-3.3,6.75,3.3,12.2)
polys=lambda g:[] if g.is_empty else [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
def flat_(b,g,z,m):   # any polygon, with holes, as flat triangles
    for p in polys(g):
        for t in triangulate(p):
            if p.contains(t.representative_point()):c=list(t.exterior.coords)[:3];c=c if Polygon(c).exterior.is_ccw else c[::-1];b.add([(x,y,z) for x,y in c],[(0,1,2)],m,0,True,False)
def prism(b,p,z0,z1,m,ink=.55,side='side'):
    c=list(p.exterior.coords)[:-1];c=c if p.exterior.is_ccw else c[::-1];n=len(c)
    if p.convex_hull.area-p.area<1e-4*p.area:b.add([(x,y,z1) for x,y in c],[tuple(range(n))],m,0)
    else:flat_(b,p,z1,m)
    b.add([(x,y,z0) for x,y in c]+[(x,y,z1) for x,y in c],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],side,0)
def floor():
    b=Build();q=random.Random(11);pts=[]
    for i in range(-13,14):
        for j in range(-18,19):pts.append((i*.92+.46*(j%2)+q.uniform(-.27,.27),j*.76+q.uniform(-.22,.22)))
    V=Voronoi(pts);out=AR.difference(FU).difference(DAIS)
    for r in V.point_region:
        reg=V.regions[r]
        if -1 in reg or len(reg)<3:continue
        c=Polygon(V.vertices[reg]).intersection(AR)
        if c.is_empty:continue
        for p in polys(c.difference(FU.buffer(.004)).difference(DAIS)):
            p=p.buffer(-.016,join_style=2).simplify(.012)
            for p in polys(p):
                if p.area<.012:continue
                near=p.distance(FU)<.03;z=q.uniform(-.012,.012)-(q.uniform(0,.05) if near else 0);m=q.choice(('st1','st1','st1','st2','st2','st3','st4'));prism(b,p,-.30,z,m)
                if near:   # crisp light falling on the lip of the fissure
                    for w,mm,dz in((.17,'lipB',.003),(.055,'lipA',.005)):flat_(b,p.intersection(FU.buffer(w)),z+dz,mm)
                elif q.random()<.30:   # hairline cracks
                    cx,cy=p.centroid.coords[0];an=q.uniform(0,6.3);L=[(cx,cy)]
                    for k in range(4):an+=q.uniform(-.7,.7);L.append((L[-1][0]+.13*math.cos(an),L[-1][1]+.13*math.sin(an)))
                    w=[.008,.010,.007,.004,.0005];ln=LineString(L)
                    flat_(b,unary_union([LineString(L[i:i+2]).buffer(w[i]) for i in range(4)]).intersection(p),z+.003,'gap')
    flat_(b,box(-9,-12.5,9,12.5).difference(FU.buffer(.02)),-.10,'gap');return b.mesh()
MAGP=[]
def magma():   # glowing river under the slabs: hot core, orange body, dark crust islands
    b=Build();flat_(b,FU.buffer(.03),-.075,'mag');q=random.Random(5)
    for (L,w),P in zip(FIS,FP_):
        if w<=0:continue
        core=wob(L,w*.42,77);flat_(b,core.intersection(P.buffer(-.01)),-.070,'maghot')
        for i in range(int(len(L)*w*9)):
            j=q.randrange(len(L)-1);u=q.random();x=L[j][0]+(L[j+1][0]-L[j][0])*u+q.uniform(-.75,.75)*w;y=L[j][1]+(L[j+1][1]-L[j][1])*u+q.uniform(-.75,.75)*w;r=w*q.uniform(.14,.34);n=q.randint(4,6);a0=q.uniform(0,6);flat_(b,Polygon([(x+r*q.uniform(.6,1.1)*math.cos(a0+6.283*k/n),y+r*q.uniform(.6,1.1)*math.sin(a0+6.283*k/n)) for k in range(n)]).buffer(0),-.066,'crust')
    for (L,w) in FIS:
        for (x0,y0),(x1,y1) in zip(L,L[1:]):
            if w>.05:MAGP.append((x0,y0,w))
    return b.mesh()
def ngon(n,r,ph=0.,sx=1,sy=1):return [(r*math.cos(ph+2*pi*i/n)*sx,r*math.sin(ph+2*pi*i/n)*sy) for i in range(n)]
def stack(b,cx,cy,L,m,ink=1.,jit=0.,seed=0):   # vertical loft of (z, radius) with eight chamfered sides
    q=random.Random(seed);V=[];n=8;sec=[(1,.42),(.42,1),(-.42,1),(-1,.42),(-1,-.42),(-.42,-1),(.42,-1),(1,-.42)]
    for z,r in L:V+=[(cx+x*r+q.uniform(-jit,jit),cy+y*r+q.uniform(-jit,jit),z+(q.uniform(-jit,jit)*3 if jit else 0)) for x,y in sec]
    k=len(L);b.add(V,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple(range(n))[::-1],tuple((k-1)*n+j for j in range(n))],m,ink)
def vein(b,cx,cy,r,seed,z0=.5,z1=3.4,k=1.):   # glowing crack climbing one face of a pier
    q=random.Random(seed)
    for side in range(4):
        if q.random()>.62*k:continue
        a=side*pi/2;nx,ny=math.cos(a),math.sin(a);tx,ty=-ny,nx;L=[];x=q.uniform(-.12,.12);z=q.uniform(z0,z0+.5);top=z+q.uniform(.7,z1-z0)
        while z<top:L.append((x,z));x=max(-.36*r/.45,min(.36*r/.45,x+q.uniform(-.13,.13)));z+=q.uniform(.12,.26)
        n=len(L);pt=lambda x,z,o:(cx+nx*(r+o)+tx*x,cy+ny*(r+o)+ty*x,z)
        for o,wk,m in((.003,1.,'mag'),(.006,.45,'maghot')):
            w=[.028*wk*(1-i/n)**.7*(1 if i else .2) for i in range(n)];b.add([pt(x-w_,z,o) for (x,z),w_ in zip(L,w)]+[pt(x+w_,z,o) for (x,z),w_ in zip(L,w)],[(i,n+i,n+i+1,i+1) for i in range(n-1)],m,0,True,False)
def pillar(cx,cy,seed,kind='whole'):
    b=Build();r=.45
    stack(b,cx,cy,[(-.02,.78),(.22,.78),(.24,.68),(.42,.68),(.50,.56)],'pil2')
    if kind=='whole' or kind=='cracked':
        for z0,z1,m in((.50,1.75,'pil'),(1.77,3.05,'pil3'),(3.07,4.35,'pil'),(4.37,5.6,'pil3')):stack(b,cx,cy,[(z0,r),(z0+.03,r+.012),(z1-.03,r+.012),(z1,r)],m)
        stack(b,cx,cy,[(5.6,.50),(5.72,.58),(5.95,.58),(6.15,.74),(6.4,.74)],'pil2');vein(b,cx,cy,r+.013,seed)
    if kind=='broken':   # a splintered stump, not a cut box: leaning spikes of basalt round a hollow, fractures glowing below
        q=random.Random(9);stack(b,cx,cy,[(.50,r),(.53,r+.012),(.66,r+.01),(.74,r*.80)],'pil',1.,.05,4)
        for i in range(11):
            a_=2*pi*i/11+q.uniform(-.15,.15);R_=r*q.uniform(.62,.96);h_=(.38,.95,.55,.24,.70,.30,.48,1.12,.34,.62,.26)[i];w_=q.uniform(.15,.24);c_=A([cx+math.cos(a_)*R_,cy+math.sin(a_)*R_,.56]);t_=A([-math.sin(a_),math.cos(a_),0]);n_=A([math.cos(a_),math.sin(a_),0]);tip=c_+A([0,0,h_])+n_*q.uniform(-.04,.10)+t_*q.uniform(-.08,.08);m1=c_+A([0,0,h_*.55])
            V=[c_-t_*w_-n_*.10,c_+t_*w_-n_*.10,c_+t_*w_+n_*.07,c_-t_*w_+n_*.07,m1-t_*w_*.66-n_*.07,m1+t_*w_*.80-n_*.07,m1+t_*w_*.80+n_*.05,m1-t_*w_*.66+n_*.05,tip];b.add(V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],'pil' if i%3 else 'pil3',1.)
        stack(b,cx,cy,[(4.65,r*.7),(4.9,r+.01),(5.6,r)],'pil',1.,.05,5);stack(b,cx,cy,[(5.6,.50),(5.72,.58),(5.95,.58),(6.15,.74),(6.4,.74)],'pil2')
    return b.mesh()
def pbcracks(k=1.):   # the deep fractures Riven's body leaves in the second pillar (west face)
    b=Build();q=random.Random(8);cx,cy=PB;cz=1.25
    for i in range(11):
        a=6.283*i/11+q.uniform(-.2,.2);L=[(0,0)];r_=0
        for j in range(5):r_+=q.uniform(.09,.17)*k;a+=q.uniform(-.35,.35);L.append((math.cos(a)*r_*.72,math.sin(a)*r_*1.4))
        n=len(L);w=[.030*(1-j/n) for j in range(n)]
        def pt(x,z,o):   # wrap round the chamfered pier: west face, then the two chamfers
            f=.42*.463;y=x;xx=-(.463+o)
            if abs(y)>f:e=min(1.,(abs(y)-f)/(.58*.463*1.414));xx=-(.463+o)+e*.58*.463;y=math.copysign(f+e*.58*.463,y)
            return (cx+xx-(.004 if abs(x)>f else 0),cy+y,cz+z)
        b.add([pt(x-w_*abs(math.sin(a)),z-w_*abs(math.cos(a)),.006) for (x,z),w_ in zip(L,w)]+[pt(x+w_*abs(math.sin(a)),z+w_*abs(math.cos(a)),.006) for (x,z),w_ in zip(L,w)],[(j,n+j,n+j+1,j+1) for j in range(n-1)],'gap',0,True,False)
    return b.mesh()
def boxr(b,c,s,m,R=np.eye(3),ink=1.):
    V=A([(x,y,z) for z in(-1,1) for y in(-1,1) for x in(-1,1)],float)*A(s)/2;b.add(V@R.T+A(c),[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,ink)
def arch(b,p,q,z,h,w,d,m,n=9):   # pointed rib between two points at height z
    p,q=A(p,float),A(q,float);t=nz(np.r_[q-p,0]);s=A([-t[1],t[0],0]);mid=(p+q)/2;L=[]
    for e,o in((p,1),(q,-1)):
        half=[]
        for i in range(n):u=i/(n-1);x=e+(mid-e)*(1-math.cos(u*pi/2))*1.;half.append(np.r_[x,z+h*math.sin(u*pi/2)**.85])
        L.append(half)
    pts=L[0]+L[1][::-1][1:];k=len(pts);V=[]
    for i,P in enumerate(pts):T=nz(pts[min(k-1,i+1)]-pts[max(0,i-1)]);N=np.cross(T,s);V+=[P+s*d*a+N*w*c for a,c in((-1,-1),(1,-1),(1,1),(-1,1))]
    b.add(V,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(k-1) for j in range(4)],m,1.)
ROWS=(-8.2,-4.7,-1.2,2.3,5.8)
def shellg():   # walls, side aisles, arches and vault ribs
    b=Build();q=random.Random(2)
    for s in(1,-1):
        for i in range(8):
            y0=-12+i*3.05
            for j,(z0,z1) in enumerate(((0,1.3),(1.33,2.6),(2.63,4.1),(4.13,5.6),(5.63,8.6))):off=1.5*(j%2);boxr(b,(s*8.75,y0+1.5+off*.5,(z0+z1)/2),(.5+.06*q.random(),3.0,z1-z0),q.choice(('wall','pil3','st1')),ink=.8)
        for y in(-6.45,-2.95,.55,4.05,8.2):boxr(b,(s*8.42,y,2.2),(.12,1.35,4.4),'side',ink=0);arch(b,(s*8.36,y-.78),(s*8.36,y+.78),2.9,1.6,.13,.16,'pil2')
        for y0,y1 in zip(ROWS,ROWS[1:]):arch(b,(s*3.8,y0+.35),(s*3.8,y1-.35),6.0,1.35,.17,.30,'pil2')
        for y in ROWS:arch(b,(s*4.2,y),(s*8.5,y),5.6,1.6,.16,.22,'pil')
        boxr(b,(s*3.8,-1,8.6),(.9,24,1.4),'pil3',ink=.8)
    for y in ROWS:arch(b,(-3.55,y),(3.55,y),6.3,3.0,.20,.26,'pil2')
    for y,sg in((12.3,1),(-12.3,-1)):
        for i in range(7):
            for j in range(6):boxr(b,(-8+i*2.7+1.3*(j%2),y,.72+j*1.45),(2.66,.5+.05*q.random(),1.41),q.choice(('wall','pil3','st1')),ink=.8)
        arch(b,(-2.3,y-.35*sg),(2.3,y-.35*sg),3.6,3.6,.26,.24,'pil2');[boxr(b,(x,y-.35*sg,1.8),(.5,.5,3.6),'pil2') for x in(-2.3,2.3)]
    return b.mesh()
def dais():
    b=Build();q=random.Random(6)
    for i,(w,y0,z) in enumerate(((3.3,6.75,.24),(2.75,7.25,.48),(2.2,7.75,.72))):
        n=5
        for k in range(n):x0=-w+2*w*k/n;boxr(b,(x0+w/n,(y0+12.1)/2,z-.13),(2*w/n-.015,12.1-y0+q.uniform(-.02,.02),.262),q.choice(('pil','pil2','obs')),ink=.9)
    for x,w0 in((-1.35,.03),(.9,.024)):   # a molten crack running down the steps
        for i,(y0,y1,z,zp) in enumerate(((7.75,8.6,.724,.48),(7.25,7.75,.484,.24),(6.75,7.25,.244,0))):
            u=[x+.06*math.sin(i*3+k*2.2) for k in range(3)];b.add([(u[0]-w0,y1,z),(u[0]+w0,y1,z),(u[1]+w0*1.3,(y0+y1)/2,z),(u[1]-w0,(y0+y1)/2,z),(u[2]-w0*1.2,y0-.012,z),(u[2]+w0*1.2,y0-.012,z)],[(0,3,2,1),(3,4,5,2)],'mag',0,True,False);b.add([(u[2]-w0*1.2,y0-.014,z),(u[2]+w0*1.2,y0-.014,z),(u[2]+w0*1.4,y0-.014,zp),(u[2]-w0,y0-.014,zp)],[(0,3,2,1)],'mag',0,True,False)
    return b.mesh()
TH=A([0,9.1,.72])
def throne(kind='whole'):
    b=Build();x0,y0,z0=TH;bk=lambda P,y,th,m:b.add([(x0+x,y0+y+s*th/2,z0+z) for s in(-1,1) for x,z in P],[tuple(range(len(P)))]+[tuple(range(len(P),2*len(P)))[::-1]]+[((i+1)%len(P),i,len(P)+i,len(P)+(i+1)%len(P)) for i in range(len(P))],m,1.)
    boxr(b,(x0,y0,z0+.06),(1.75,1.35,.12),'obs2');boxr(b,(x0,y0+.05,z0+.34),(1.15,1.0,.46),'obs')
    if kind=='whole':
        boxr(b,(x0,y0-.03,z0+.60),(1.28,1.12,.10),'obs2')
        bk([(-.72,.1),(.72,.1),(.80,1.9),(.62,2.35),(.42,2.10),(.26,2.75),(0,3.15),(-.26,2.75),(-.42,2.10),(-.62,2.35),(-.80,1.9)],.55,.24,'obs');bk([(-.50,.7),(.50,.7),(.54,1.8),(.30,2.05),(0,2.80),(-.30,2.05),(-.54,1.8)],.41,.08,'obs2')
        for s in(1,-1):boxr(b,(x0+s*.72,y0-.02,z0+.62),(.24,1.05,.92),'obs');boxr(b,(x0+s*.72,y0-.06,z0+1.12),(.32,1.20,.12),'obs2');bk([(s*.72-.13,1.2),(s*.72+.13,1.2),(s*.72,1.62)],-.50,.20,'obs2')
        for L in(((-.10,2.5),(.02,2.1),(-.08,1.75),(.10,1.4),(.02,1.0)),((.02,2.1),(.20,1.9),(.26,1.6)),((-.08,1.75),(-.28,1.55),(-.33,1.2))):
            n=len(L);w=[.022*(1-.8*i/n) for i in range(n)];b.add([(x0+x-w_,y0+.366,z0+z) for (x,z),w_ in zip(L,w)]+[(x0+x+w_,y0+.366,z0+z) for (x,z),w_ in zip(L,w)],[(i,n+i,n+i+1,i+1) for i in range(n-1)],'mag',0,True,False)
    return b.mesh()
def shard(b,c,w,h,th,R,m,seed):   # jagged slab of obsidian: broken outline, real thickness
    q=random.Random(seed);n=9;P=[]
    for i in range(n):a=2*pi*i/n+q.uniform(-.2,.2);r=q.uniform(.72,1.12)*(1. if i%2 else .84);P.append((math.cos(a)*w/2*r,math.sin(a)*h/2*r*(1.25 if i==2 else 1.)))
    V=A([(x+q.uniform(-.02,.02)*(y_>0),y_*th/2,z) for y_ in(-1,1) for x,z in P]);b.add(V@A(R).T+A(c),[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[((i+1)%n,i,n+i,n+(i+1)%n) for i in range(n)],m,1.)
def ruin():   # what is left of the throne: no seat, no back, only collapsed slabs
    b=Build();x0,y0,z0=TH;X,Y,Z=rig.RX,rig.RY,rig.RZ
    for i,(c,w,h,th,R) in enumerate((((-.62,.62,.62),1.15,1.75,.24,Z(.25)@X(-.62)@Y(.42)),((.50,.70,.50),1.05,1.45,.24,Z(-.30)@X(-.78)@Y(-.55)),((.05,.95,.86),.80,1.50,.22,X(-.40)@Y(.16)),
        ((1.12,.10,.24),.95,1.20,.22,Z(-.7)@X(-1.18)@Y(.2)),((-1.18,-.05,.26),1.0,1.15,.24,Z(.6)@X(-1.12)@Y(-.25)),((.30,-.35,.12),1.15,1.0,.18,Z(.3)@X(-1.44)),((-.45,-.42,.13),1.05,.95,.18,Z(-.4)@X(-1.40)@Y(.12)),((.0,.25,.30),1.3,1.0,.24,Z(.12)@X(-1.22)@Y(-.10)),
        ((1.55,-.55,.02),.70,.80,.16,Z(.9)@X(-1.36)),((-1.62,-.60,.0),.75,.70,.16,Z(-.8)@X(-1.38)),((.86,1.0,.42),.55,1.25,.20,Z(.2)@X(-.25)@Y(-.80)),((-1.15,.95,.45),.55,1.20,.20,Z(-.2)@X(-.30)@Y(.85)))):shard(b,(x0+c[0],y0+c[1],z0+c[2]),w,h,th,R,'obs2' if i%3 else 'obs',i+3)
    for i,(x,z,L_,a) in enumerate(((-.5,.75,.5,.6),(.35,.62,.45,-.5))):b.add([(x0+x,y0+.18,z0+z-.4),(x0+x+.03,y0+.18,z0+z-.4),(x0+x+.02+a*L_*.3,y0+.40,z0+z-.05),(x0+x+a*L_*.3,y0+.40,z0+z-.05)],[(0,1,2,3)],'mag',0,True,False)
    return b.mesh()
# ---- chunks: every flying piece has a full path and a resting place, so debris stays where it lands
_rq=np.random.RandomState(0)
def rocks_(n,seed,sh=(1,1,1)):q=np.random.RandomState(seed);B=A([(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)],float);return B[None]*q.uniform(.55,1.12,(n,8,3))*A(sh)
RF=A([(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
RT=np.concatenate([RF[:,[0,1,2]],RF[:,[0,2,3]]]).astype(np.int32)
def rotv(ax,an):   # many axis-angle rotations
    ax=ax/np.linalg.norm(ax,axis=1)[:,None];c,s=np.cos(an),np.sin(an);x,y,z=ax.T;C_=1-c;return np.stack([np.stack([c+x*x*C_,x*y*C_-z*s,x*z*C_+y*s],1),np.stack([y*x*C_+z*s,c+y*y*C_,y*z*C_-x*s],1),np.stack([z*x*C_-y*s,z*y*C_+x*s,c+z*z*C_],1)],1)
class Chunks:
    def __init__(s,n,seed,p0,v0,size,m='rub',g=9.8,floor=0.,ink=.9,sh=(1,1,1)):
        q=np.random.RandomState(seed);s.n=n;s.p=np.asarray(p0(q,n),float);s.v=np.asarray(v0(q,n,s.p),float);s.s=q.uniform(0,1,n)**1.8*(size[1]-size[0])+size[0];s.B=rocks_(n,seed+1,sh)*s.s[:,None,None]*.5;s.ax=q.normal(size=(n,3));s.w=q.uniform(2,9,n)*np.where(q.random(n)<.5,1,-1);s.a0=q.uniform(0,6,n);s.g=g;f=floor(s.p) if callable(floor) else floor;s.fl=np.broadcast_to(f,(n,))+s.s*.30;s.m=m;s.ink=ink
        h=s.p[:,2]-s.fl;s.t1=(s.v[:,2]+np.sqrt(np.maximum(0,s.v[:,2]**2+2*g*np.maximum(h,0))))/g;s.vb=np.maximum(.2,-(s.v[:,2]-g*s.t1))*.28;s.t2=s.t1+2*s.vb/g;s.T=(RT[None]+np.arange(n)[:,None,None]*8).reshape(-1,3).astype(np.int32)
    def at(s,t):
        t=max(0.,t);a=np.minimum(t,s.t1);b=np.clip(t-s.t1,0,s.t2-s.t1);c=np.clip(t-s.t2,0,.35);P=s.p+s.v*A([1,1,0])*(a+b*.35+c*(1-c/.7)*.12)[:,None];z=s.p[:,2]+s.v[:,2]*a-.5*s.g*a*a;z=np.where(t>=s.t1,s.fl+s.vb*b-.5*s.g*b*b,z);P[:,2]=np.where(t>=s.t2,s.fl,z);an=s.a0+s.w*(a+b*.5+c*.2);return P,an
    def mesh(s,t,grow=1.):
        P,an=s.at(t);R=rotv(s.ax,an);V=np.einsum('nij,nkj->nki',R,s.B*grow)+P[:,None];return Mesh(V.reshape(-1,3),s.T,s.m,s.ink,True)
def heap(n,seed,c,ex,size,m='rub'):return Chunks(n,seed,lambda q,n:np.c_[c[0]+q.normal(0,ex[0],n),c[1]+q.normal(0,ex[1],n),np.full(n,.0)],lambda q,n,p:np.zeros((n,3)),size,m).mesh(9.)
print('building the vault...',end=' ',flush=True)
FLOOR=floor();MAGMA=magma();SHELL=shellg();DAISM=dais();PIL={(s,y):pillar(s*3.8,y,int(y*10)+s*3) for s in(1,-1) for y in ROWS};PABR=pillar(*PA,3,'broken');PBCR=pbcracks();THR=throne();THRB=ruin()
HEAPS=join([heap(16,40+i,c,e,s) for i,(c,e,s) in enumerate((((7.4,-3.),(.4,.8),(.12,.7)),((-7.5,-4.2),(.35,.8),(.12,.65)),((-7.3,4.),(.4,.6),(.1,.7)),((7.3,4.6),(.4,.6),(.1,.7)),((-7.,-10.),(.8,.5),(.15,.8)),((6.8,-10.),(.8,.5),(.15,.8)),((-5.6,8.6),(.7,.7),(.12,.6)),((5.5,8.4),(.7,.7),(.12,.6))))])
def world(fr,pa='whole',pb='whole',th='whole',skip=()):
    fr.add(FLOOR);fr.add(MAGMA);fr.add(SHELL);fr.add(DAISM);fr.add(HEAPS)
    for k,m in PIL.items():
        if k in skip:continue
        if k==(-1,2.3) and pa=='broken':fr.add(PABR)
        else:fr.add(m)
    if pb=='cracked':fr.add(PBCR)
    fr.add(THR if th=='whole' else THRB)
print('done',len(FLOOR.T),len(SHELL.T))
