# THE SUNLIT ATRIUM. A glass-domed sports hall at mid-morning. The court runs along x (28 m), centre circle at (0,0).
# Brant fights from the left (-x), Krag from the right (+x); the main camera side is -y.
import numpy as np,math,random,shapely
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity
from scipy.spatial import ConvexHull
from geo import *
import rig
for n_,a_,b_ in (('fl1','#E8C38E','#c59a63'),('fl2','#E3BB83','#c0935b'),('fl3','#EDCB99','#cba16b'),('fl4','#DFB57B','#bc8e55')):mat(n_,a_,b_,rim=0)
mat('fline','#FFFFFF','#cdd4e4',rim=0);mat('fcirc','#4AA8FF','#2f7fd0',rim=0);mat('fseam','#c9995f','#a87c48',rim=0);mat('flow','#d9b27c','#b58a55',rim=0)
mat('oak1','#e0b071','#b3803f',rim=.25);mat('oak2','#d29c58','#a06f33',rim=.2);mat('oakd','#7c5a3a','#5a4029',rim=0);mat('rise','#8d97a8','#69728a',rim=0)
mat('wall','#F4F6F8','#c9d2e2',rim=0);mat('wall2','#dfe6ee','#b4bfd2',rim=0);mat('pad','#3f74c4','#2c5497',rim=0);mat('padl','#2c5497','#203f73',rim=0);mat('steel','#dbe3ec','#93a4bb',rim=.3);mat('steel2','#b9c5d4','#8294ad',rim=.2);mat('rail','#7f8da3','#5b677c',rim=0);mat('door','#a9b4c6','#8792a8',rim=0);mat('exit','#5fd08a',em=1)
mat('winsky','#79bdf7',em=1,fog=0);mat('wincl','#e9f5ff',em=1,fog=0);mat('hoop','#ff7a2e','#c9530f');mat('net','#ffffff','#d5dcea',rim=0);mat('bboard','#ffffff','#d6deec',rim=0);mat('scr','#2c3850','#202a3e',rim=0);mat('scrg','#FACC15',em=1)
mat('cl1','#ffffff',em=1,fog=0);mat('cl2','#d8ecff',em=1,fog=0);mat('cl3','#b5dcff',em=1,fog=0)
mat('gap','#4d3018',em=1,fog=.6);mat('mag','#c7480a',em=1,fog=.3);mat('maghot','#FF6B00',em=1,fog=.3);mat('mol','#FF7A1E',em=1,fog=.2,k=1.1);mat('molhot','#FFE7A0',em=1,fog=.2,k=1.1)
mat('wood1','#e6b878','#b07c3e',rim=.2);mat('wood2','#c98f4c','#94652c',rim=.2);mat('rub','#e6b878','#b07c3e',rim=.2);mat('rub2','#d3a261','#9a6c33',rim=.2);mat('shellc','#625279','#352b49',rim=.8);mat('shellg','#FF6B00',em=1,k=1.1);mat('glass','#F2FBFF',em=1,fog=0);mat('glass2','#BFE3FB',em=1,fog=0);mat('glass3','#8FCBF5',em=1,fog=0);mat('girder','#e4ebf2','#9fb0c6',rim=.3)
polys=lambda g:[] if g.is_empty else [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
def tri2(g):   # any polygon, holes included -> exact triangles, all facing up
    o=[]
    for p in polys(g):
        for t in shapely.constrained_delaunay_triangles(p).geoms:c=list(t.exterior.coords)[:3];o.append(c if t.exterior.is_ccw else c[::-1])
    return o
def flat_(b,g,z,m):
    T=tri2(g)
    if T:V=A([(x,y,z) for c in T for x,y in c]);b.add(V,[(3*i,3*i+1,3*i+2) for i in range(len(T))],m,0,True,False)
def _sph(az,el,R):az,el=np.radians(az),np.radians(el);return np.stack([R*np.cos(el)*np.cos(az),R*np.cos(el)*np.sin(az),R*np.sin(el)],1)
def bank(az,el,W,H,seed,tilt=0.):
    q=random.Random(seed);S=[]
    for i in range(26):u=q.uniform(-1,1);r=H*(1-abs(u)**1.7*.80)*q.uniform(.30,.62);S.append(Point(u*W/2,q.uniform(-.42,.42)*H*(1-abs(u)*.7)).buffer(r,10))
    g=unary_union(S);k=1/max(.35,math.cos(math.radians(el)));return affinity.translate(affinity.scale(affinity.rotate(g,tilt),k,1,origin=(0,0)),az,el)
def hull(P,m,ink=1.,cast=True):   # convex flat-shaded stone from a cloud of points
    P=A(P,float);h=ConvexHull(P);c=P.mean(0);T=[]
    for f,e in zip(h.simplices,h.equations):T.append(f if np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])@e[:3]>0 else f[::-1])
    u,i=np.unique(A(T),return_inverse=True);return Mesh(P[u],i.reshape(-1,3),m,ink,True,cast=cast)
def rock(seed,s=1.,sh=(1,1,1),m='rub'):q=np.random.RandomState(seed);v=q.normal(size=(17,3));v/=np.linalg.norm(v,axis=1)[:,None];return hull(v*q.uniform(.72,1.05,(17,1))*A(sh)*s,m)
def move(m,R=np.eye(3),T=(0,0,0),k=1.):return Mesh.remake(m,(m.P*k)@A(R).T+A(T))
CL,CWd=14.,7.5   # half length, half width of the court
def ringpoly(r,w):return Point(0,0).buffer(r+w/2,48).difference(Point(0,0).buffer(r-w/2,48))
def floor():
    b=Build();q=random.Random(5);h=.42;X0,X1,Y0,Y1=-17.4,17.4,-9.2,9.2;y=Y0;r=0
    while y<Y1:   # honey maple boards
        x=X0-q.uniform(0,3)
        while x<X1:
            L=q.uniform(2.6,4.8);a,c=max(X0,x),min(X1,x+L)
            if c>a:b.add([(a,y+.006,0),(c-.012,y+.006,0),(c-.012,y+h-.006,0),(a,y+h-.006,0)],[(0,1,2,3)],q.choice(('fl1','fl1','fl2','fl2','fl3','fl4')),0,True,False)
            x+=L
        y+=h;r+=1
    b.add([(X0,Y0,-.012),(X1,Y0,-.012),(X1,Y1,-.012),(X0,Y1,-.012)],[(0,1,2,3)],'fseam',0,True,False)
    w=.055;fr=box(-CL,-CWd,CL,CWd);ln=[fr.difference(fr.buffer(-w,join_style=2)),box(-w/2,-CWd,w/2,CWd),ringpoly(1.8,w)]
    for s in(-1,1):
        k=box(CL-5.8,-2.45,CL,2.45);g=[k.difference(k.buffer(-w,join_style=2)),affinity.translate(ringpoly(1.8,w),CL-5.8,0),affinity.translate(ringpoly(6.75,w),CL-1.575,0).intersection(box(0,-6.6,CL,6.6)).difference(box(CL-1.5,-9,CL+9,9)),box(CL-1.55,6.55,CL,6.6+w),box(CL-1.55,-6.6-w,CL,-6.55)];ln+=[affinity.scale(e,s,1,origin=(0,0)) for e in g]
    flat_(b,unary_union(ln),.004,'fline');flat_(b,Point(0,0).buffer(.62,40),.003,'fcirc');flat_(b,ringpoly(.62,.05),.005,'fline')
    for s in(-1,1):b.add([(-17.4,s*9.2,-.01),(17.4,s*9.2,-.01),(17.4,s*17.,-.01),(-17.4,s*17.,-.01)][::1 if s>0 else -1],[(0,1,2,3)],'flow',0,True,False)
    return b.mesh()
def bx(b,x0,x1,y0,y1,z0,z1,m,ink=.5,cast=True):b.add([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,ink,True,cast)
def bleachers():
    b=Build();q=random.Random(2)
    for sd in(1,-1):
        for x0,x1 in((-15.6,-6.0),(-4.6,4.6),(6.0,15.6)):
            for k in range(6):
                y0=9.6+k*.78;z=.34+k*.40;Y=sorted((sd*y0,sd*(y0+.74)));bx(b,x0,x1,*Y,z-.34 if k==0 else z-.40,z-.075,'rise',0,False);bx(b,x0-.04,x1+.04,*sorted((sd*(y0-.10),sd*(y0+.30))),z-.075,z,'oak1' if k%2 else 'oak2',.55,False);bx(b,x0-.02,x1+.02,*sorted((sd*(y0-.02),sd*(y0+.02))),z-.30,z-.12,'oak2' if k%2 else 'oak1',.3,False)
        for xa in(-5.3,5.3):   # stairs with rails
            for k in range(12):y0=9.6+k*.39;bx(b,xa-.62,xa+.62,*sorted((sd*y0,sd*(y0+.42))),0,.17+k*.20,'wall2',.3,False)
            for e in(-.62,.62):
                v,f=rig.tube([(xa+e,sd*9.6,1.05),(xa+e,sd*14.2,3.35)],[.028,.028],(1,0,0),6);b.add(v,f,'rail',.4,False,False)
                for k in range(5):y=9.6+k*1.15;v,f=rig.tube([(xa+e,sd*y,.1+k*.55),(xa+e,sd*y,1.05+k*.575)],[.02,.02],(1,0,0),6);b.add(v,f,'rail',.3,False,False)
    return b.mesh()
def walls():
    b=Build();HW=14.6;Q=lambda P,m,ink=0:b.add(P,[tuple(range(len(P)))],m,ink,True,False)
    for sd in(1,-1):
        y=sd*HW;o=1 if sd>0 else -1;F=lambda x0,x1,z0,z1,m,d=0.,ink=0:Q([(x0,y-o*d,z0),(x1,y-o*d,z0),(x1,y-o*d,z1),(x0,y-o*d,z1)][::o],m,ink)
        F(-17.6,17.6,0,8.6,'wall');F(-17.6,17.6,2.9,3.35,'wall2',.35);bx(b,-17.6,17.6,*sorted((y-o*.35,y)),2.9,3.35,'wall2',.5,False)
        for i in range(8):   # tall window bays
            x=-15.4+i*4.4;F(x-1.72,x+1.72,4.05,7.75,'steel2',.03);
            for j in range(3):
                for k in range(3):
                    a0=x-1.62+j*1.09;z0=4.15+k*1.19;F(a0,a0+1.03,z0,z0+1.12,'winsky',.05)
                    if (i*7+j*3+k*5)%4<2:e=.25*((i+j+k)%3);Q([(a0+e,y-o*.06,z0),(a0+min(1.03,e+.45),y-o*.06,z0),(a0+min(1.03,e+.70),y-o*.06,z0+1.12),(a0+min(1.03,e+.25),y-o*.06,z0+1.12)][::o],'wincl')
            bx(b,x+1.95,x+2.45,*sorted((y-o*.32,y)),3.35,8.6,'wall2',.5,False)
        for zz in(4.0,3.7):v,f=rig.tube([(-17.4,y-o*.55,zz),(17.4,y-o*.55,zz)],[.03,.03],(0,1,0),6);b.add(v,f,'rail',.3,False,False)
        for i in range(24):x=-17.2+i*1.5;v,f=rig.tube([(x,y-o*.55,3.3),(x,y-o*.55,4.0)],[.022,.022],(0,1,0),5);b.add(v,f,'rail',.25,False,False)
    for s in(1,-1):   # end walls, blue pads, doors, hoops
        x=s*17.6;P=lambda y0,y1,z0,z1,m,d=0.,ink=0:Q([(x-s*d,y0,z0),(x-s*d,y1,z0),(x-s*d,y1,z1),(x-s*d,y0,z1)][::-1 if s>0 else 1],m,ink)
        P(-14.6,14.6,0,8.6,'wall')
        for i in range(9):y0=-6.3+i*1.4;P(y0+.02,y0+1.38,.12,2.15,'pad' if i%2 else 'pad',.10,.5);P(y0-.02,y0+.02,.12,2.15,'padl',.11)
        for y0 in(-9.6,8.4):P(y0,y0+1.4,0,2.3,'door',.05,.5);P(y0+.68,y0+.72,0,2.3,'padl',.07);P(y0+.45,y0+.95,2.42,2.62,'exit',.05)
        for i in range(6):
            y0=-11.4+i*4.0;P(y0,y0+3.0,4.05,7.75,'steel2',.03)
            for j in range(3):
                for k in range(3):P(y0+.08+j*.97,y0+.98+j*.97,4.15+k*1.19,5.27+k*1.19,'winsky' if (i+j*2+k)%3 else 'wincl',.05)
        bx(b,*sorted((x-s*.5,x-s*.2)),-1.9,1.9,4.6,6.0,'scr',.6,False);P(-1.6,-.3,4.9,5.7,'scrg',.52);P(.3,1.6,4.9,5.7,'scrg',.52)
        for p0,p1,r in(((s*16.6,0,0),(s*16.1,0,2.4),.13),((s*16.1,0,2.4),(s*13.2,0,3.5),.09),((s*16.4,0,1.2),(s*14.3,0,2.95),.05)):v,f=rig.tube([p0,p1],[r,r],(0,1,0),8);b.add(v,f,'pad',.6,False,False)
        bx(b,*sorted((s*16.2,s*17.1)),-.45,.45,0,.55,'pad',.6,False);bx(b,*sorted((s*13.16,s*13.21)),-.92,.92,2.95,4.05,'bboard',.8,False)
        for e in(1,-1):pass
        Q([(s*13.14,-.30,3.12),(s*13.14,.30,3.12),(s*13.14,.30,3.58),(s*13.14,-.30,3.58)][::-1 if s>0 else 1],'hoop');Q([(s*13.13,-.26,3.16),(s*13.13,.26,3.16),(s*13.13,.26,3.54),(s*13.13,-.26,3.54)][::-1 if s>0 else 1],'bboard')
        v,f=rig.ring(A([s*12.86,0,3.05]),.23,.016,np.eye(3),20,6);b.add(v,f,'hoop',.5,False,False)
        for i in range(10):
            a=2*pi*i/10;a2=a+2*pi/10
            for z0,z1,r0,r1,a_,c_ in((3.04,2.82,.225,.175,a,a2),(3.04,2.82,.225,.175,a2,a),(2.82,2.60,.175,.13,a,a2),(2.82,2.60,.175,.13,a2,a)):v,f=rig.tube([(s*12.86+r0*math.cos(a_),r0*math.sin(a_),z0),(s*12.86+r1*math.cos(c_),r1*math.sin(c_),z1)],[.006,.006],(0,0,1),4,False);b.add(v,f,'net',0,False,False)
    return b.mesh()
ZR=lambda y:8.6+5.4*max(0.,1-(abs(y)/14.6)**2.1)**.75   # the glass vault
YR=np.linspace(-14.6,14.6,13);XR=[-17.6+i*3.52 for i in range(11)]
def roof(hole=False):   # hole: what is left after a giant went through it
    b=Build();HK=range(4,12);T=lambda P,r,m='steel',ink=.45,up=(1,0,0):b.add(*rig.tube(P,[r]*len(P),up,6,True,.0),m,ink,False,False)
    for i,x in enumerate(XR):
        P=[(x,y,ZR(y)) for y in YR]
        if hole and i in(6,7):   # two arches torn open, ends bent outwards
            r_=.15 if i%2==0 else .085;T(P[:5]+[(x+(.5 if i==7 else -.4),YR[4]+1.2,ZR(YR[4]+1.2)+.75)],r_);T([(x+(.9 if i==7 else -.7),YR[12]-1.5,ZR(YR[12]-1.5)+.9),P[12]],r_)
            if i%2==0:Pl=[(x,y,ZR(y)-(1.05 if 0<k<12 else .1)) for k,y in enumerate(YR)];T(Pl[:4]+[(x-.5,YR[3]+1.3,ZR(YR[3])-1.7)],.10,'steel2');T([(x-.6,YR[12]-1.4,ZR(YR[12]-1.4)-.8),Pl[12]],.10,'steel2')
            continue
        T(P,.15 if i%2==0 else .085)
        if i%2==0:   # trussed girders
            Pl=[(x,y,ZR(y)-(1.05 if 0<k<12 else .1)) for k,y in enumerate(YR)];T(Pl,.10,'steel2')
            for k in range(12):T([P[k] if k%2 else Pl[k],Pl[k+1] if k%2 else P[k+1]],.055,'steel2',.3)
    for k,y in enumerate(YR):
        if hole and 5<=k<=11:q=random.Random(k);T([(XR[0],y,ZR(y)),(XR[6]-1.2,y,ZR(y)),(XR[6]+q.uniform(-.7,.5),y+q.uniform(-.4,.4),ZR(y)+q.uniform(.3,1.1))],.075,up=(0,1,0));T([(XR[7]+q.uniform(-.5,.7),y+q.uniform(-.4,.4),ZR(y)+q.uniform(.3,1.1)),(XR[7]+1.2,y,ZR(y)),(XR[-1],y,ZR(y))],.075,up=(0,1,0))
        else:T([(XR[0],y,ZR(y)),(XR[-1],y,ZR(y))],.075,up=(0,1,0))
    for i in range(0,10):
        for k in(2,5,8,10):
            if (i+k)%3==0 and not(hole and 4<=i<=7):T([(XR[i],YR[k],ZR(YR[k])-.05),(XR[i+1],YR[k+1],ZR(YR[k+1])-.05)],.035,'steel2',.25)
    return b.mesh()
print('building the atrium...',end=' ',flush=True)
FLOOR=floor();HALL=join([bleachers(),walls()]);ROOF=roof();ROOFH=roof(True)
PANES=[(i,k) for i in range(10) for k in range(12)]
def pane(i,k):
    x0,x1,y0,y1=XR[i]+.10,XR[i+1]-.10,YR[k]+.08,YR[k+1]-.08;return A([(x0,y0,ZR(y0)),(x1,y0,ZR(y0)),(x1,y1,ZR(y1)),(x0,y1,ZR(y1))])
def clouds():
    b=Build();q=random.Random(23)
    def lay(g,m,R):
        T=tri2(g.simplify(.12).segmentize(6.))
        if T:V=A([p for t in T for p in t]);b.add(_sph(V[:,0],V[:,1],R),[(3*i+2,3*i+1,3*i) for i in range(len(T))],m,0,True,False)
    for lay_,(n,el,W,H,R) in enumerate(((9,(48,80),(26,44),(7,12),176.),(9,(26,52),(24,42),(6,10),160.),(11,(6,28),(26,46),(5,9),142.))):
        for i in range(n):
            az=360*(i+q.uniform(-.3,.3))/n+lay_*23;e=q.uniform(*el);g=bank(az,e,q.uniform(*W),q.uniform(*H),seed=lay_*100+i+7,tilt=q.uniform(-10,10));lay(g,'cl2',R);h=2.0
            lay(g.difference(affinity.translate(g,h*.35,-h)).buffer(-.10),'cl1',R*.985)
    return b.mesh()
CLOUDS=clouds()
def sky(fr,cam,w):a=.004*w;c,s=math.cos(a),math.sin(a);fr.add(move(CLOUDS,A([[c,-s,0],[s,c,0],[0,0,1]]),cam['pos']))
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
# ---- the oak bench Brant is thrown into
BX,BY=-5.35,.10
def bench():
    b=Build()
    for e in(-.17,0.,.17):bx(b,BX+e-.075,BX+e+.075,BY-1.25,BY+1.25,.43,.49,'oak1' if e else 'oak2',.8)
    for y in(-.95,.95):bx(b,BX-.20,BX+.20,BY+y-.05,BY+y+.05,.36,.43,'oakd',.6);bx(b,BX-.17,BX-.10,BY+y-.04,BY+y+.04,0,.36,'oakd',.6);bx(b,BX+.10,BX+.17,BY+y-.04,BY+y+.04,0,.36,'oakd',.6)
    return b.mesh()
def jag(n,seed):q=np.random.RandomState(seed);return q.uniform(-.13,.13,n)
def wreck():   # the two halves folded in the middle, jagged ends up
    b=Build();q=random.Random(6)
    for s,an in((1,.62),):   # the near half is only splinters now, so the lens sees him
        for i,e in enumerate((-.17,0.,.17)):
            L=1.10+q.uniform(-.12,.12);c_,s_=math.cos(an+.08*i),math.sin(an+.08*i);p0=A([BX+e-.25,BY+s*1.32,.05]);d=A([0,-s*c_,s_]);up=A([0,s*s_,c_]);x=A([1.,0,0]);V=[p0+x*u*.075+d*v+up*z for z in(0,.05) for u,v in((-1,0),(1,0),(1,L+q.uniform(-.1,.12)),(.2,L-.16),(-.3,L+q.uniform(0,.16)),(-1,L-.10))];b.add(V,[(5,4,3,2,1,0),(6,7,8,9,10,11)]+[(j,(j+1)%6,6+(j+1)%6,6+j) for j in range(6)],'wood1' if i%2 else 'wood2',.8)
        bx(b,BX-.42,BX-.02,BY+s*1.0-.05,BY+s*1.0+.05,0,.09,'oakd',.6)
    for i in range(16):
        a=q.uniform(0,6.28);p=A([BX-.3+q.uniform(-1.1,1.0),BY+q.uniform(-1.5,1.5),.02]);L=q.uniform(.10,.34);d=A([math.cos(a),math.sin(a),0]);e=A([-d[1],d[0],0])*q.uniform(.015,.045);b.add([p-e,p+e,p+d*L+e*.2,p-e*.4+A([0,0,.05]),p+e+A([0,0,.05]),p+d*L*.9+A([0,0,.03])],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],'wood1' if i%3 else 'wood2',.6)
    return b.mesh()
BENCH,WRECK=bench(),wreck()
def splinters():   # what the bench became: strewn along the front of the bleachers for the rest of the film
    b=Build();q=random.Random(19)
    for i in range(74):
        x=BX+(q.random()**1.3)*11.5-1.6;y=q.uniform(2.3,8.6) if i%5 else q.uniform(1.3,2.4);a=q.uniform(0,6.28);L=q.uniform(.22,.95)*(1. if i%3 else 1.35);w=q.uniform(.045,.11);h=q.uniform(.03,.06);d=A([math.cos(a),math.sin(a),0]);e=A([-d[1],d[0],0])*w;t_=A([0,0,q.uniform(0,.22)]);p=A([x,y,.012]);z=A([0,0,h])
        V=[p-e,p+e,p+d*L+e*.25+t_,p+d*L*.86-e*.9+t_];b.add(V+[v+z for v in V],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'wood1' if i%3 else 'wood2',.6)
    return b.mesh()
SPL=splinters()
def world(fr,cam,w,broke=False,sky_=True,hole=False):
    if sky_:sky(fr,cam,w)
    fr.add(FLOOR);fr.add(HALL);fr.add(ROOFH if hole else ROOF);fr.add(WRECK if broke else BENCH)
    if broke:fr.add(SPL)
DAY=dict(foglo='#d7ecff',foghi='#4AA8FF')
print('done',len(FLOOR.T),len(HALL.T),len(ROOF.T),len(CLOUDS.T))
if __name__=='__main__':
    import cv2,time
    from cast import BRANT,KRAG,kbase;from visage import AT
    def lt(cam,**k):M=cam['R'];r,b=M[:,0],M[:,2];return {**dict(key=-r*.40+A([0,0,.95])+b*.45,keyc='#fff9ee',shade='#c3caea',rim=r*.8+A([0,0,.55])-b*.45,rimc='#ffffff',rimk=.8,rim2=-r*.8-b*.45,rim2c='#D8C7FF',rim2k=.4,fog=(22,90,.35),focus=cam['look'],shadow=6.,pts=[],inkw=.0046,inkb=.0004,**DAY),**k}
    R=[]
    for pos,look,fov,k in(((-.2,-4.2,.8),(.1,0,1.25),44,{}),((-6.,-8,5.),(0,1.5,.6),52,dict(broke=True)),((2.,-2.6,.35),(-1.,3,6.),62,{}),((-9.,-1.5,1.2),(0,.5,1.6),52,dict(broke=True))):
        z=time.time();cam=camera(pos,look,fov);f=Frame();world(f,cam,3.,**k);import rig as r_
        G,L=KRAG.pose({**r_.pose(**kbase),'yaw':-1.4});[f.add(move(m,T=(1.,0,0))) for m in L];z1=time.time();R.append(draw(f,cam,lt(cam),AT('focus'),720,1280));print(round(z1-z,2),round(time.time()-z1,2))
    cv2.imwrite('still/world.jpg',np.hstack(R)[:,:,::-1],[1,92])
