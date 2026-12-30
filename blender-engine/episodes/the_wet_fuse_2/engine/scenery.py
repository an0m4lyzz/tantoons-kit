# THE WORLD ROUND THE FIGHT. Dry: harbour town, lighthouse, boats, gulls, lamp posts with pennants, crates. Wet: reef, kelp, fish that flee, a sunken boat, a turtle.
# Far things are painted in hazy flat colours without ink, so the fighters always own the strongest colour. dry(fr,cam,w,t) and wetw(fr,cam,w,t) are called by world.py.
import numpy as np,math,random
from geo import *
import rig,world as W
WZ,Y1,X0=W.WZ,W.Y1,W.X0;Build=W.Build;move=W.move;hull=W.hull;bx=W.bx
SKYC=np.array([0xbf,0xe6,0xfa])
def hz(h,k):c=np.array([int(h[i:i+2],16) for i in(1,3,5)]);c=(c*(1-k)+SKYC*k).round().astype(int);return '#%02x%02x%02x'%tuple(c)
def em(n,c,k=0.,**o):mat(n,hz(c,k) if k else c,em=1,fog=0,**o)
for i,(a,b) in enumerate((('#fff6e8','#d5d9e2'),('#ffdcc2','#dfb9ab'),('#d8eef2','#a9c9d6'),('#ffeeb5','#dfcb9f'),('#ffd3d6','#dcadb8'))):em(f'hw{i}',a,.12);em(f'hs{i}',b,.18)
for i,c in enumerate(('#e98f6c','#d9785c','#6fa9b8')):em(f'rf{i}',c,.18);em(f'rs{i}',c,.0) if 0 else em(f'rs{i}',['#c2705a','#b25f4e','#54899a'][i],.22)
em('win','#5b86a4',.22);em('gr1','#55b272',.14);em('gr2','#3f9a63',.18);em('gr3','#7cc98a',.14);em('rk1','#d9c3a0',.18);em('rk2','#b39a80',.22);em('lh','#ffffff',.04);em('lhs','#cfdcec',.05);em('lhr','#f07f6a',.12);em('lhr2','#cf6354',.14);em('quay','#cdbfae',.18)
em('bh','#ffffff');em('bhs','#c9dceb');em('bt','#19a7a0',.05);em('sl','#fffdf6');em('sls','#dbe7f2');em('sly','#ffd978',.06);em('slys','#e8b95d',.08);em('mast','#a5815d',.1);em('gull','#ffffff');em('gulls','#b9cbdc');em('gullt','#5d7084');em('beak','#ffb43d')
em('shoal','#39d3e2');em('shoal2','#62e2ea');em('reef','#0798ba');em('reef2','#0a86ab')
mat('cr1','#D9A766','#9a6f45',rim=.2);mat('cr2','#EDC68B','#ad8152',rim=.2);mat('crt','#2FB9A8','#1b7f7c',rim=.25);mat('crtl','#5fd6c5','#2b9a92',rim=.2);mat('hoop','#6d7f8c','#465665',gloss=.3,rim=.3);mat('lamp','#33505f','#223642',gloss=.3,rim=.5);mat('lampg','#fff3b8',em=1,fog=0);mat('lifw','#ffffff','#bfd0e2',rim=.2);mat('lifo','#ff9a5c','#c96a3d',rim=.2);mat('buoyy','#ffd24a','#c9952b',gloss=.3,rim=.3);mat('netm','#5bb0a6','#3a7f7c',rim=0)
for n,c,s in(('pn0','#FDE047','#d3ac2b'),('pn1','#ffffff','#c4d4e6'),('pn2','#5EEAD4','#2fae9f'),('pn3','#FDA4AF','#d0727f')):mat(n,c,em=1,fog=.6)
# ================================================================ far shore
def polar(az,R,z=0.):a=math.radians(az);return A([R*math.cos(a),R*math.sin(a),WZ+z])
def house(b,az,R,z,w,h,d,k,rf,q):   # a small box that faces the sea, one lit wall, one shaded wall, a pitched or flat roof
    a=math.radians(az);f=-A([math.cos(a),math.sin(a),0]);r=A([-f[1],f[0],0]);tw=q.uniform(-.5,.5);c_,s_=math.cos(tw),math.sin(tw);f,r=f*c_+r*s_,r*c_-f*s_;U=A([0,0,1.]);p=polar(az,R,z);P=lambda x,y,zz:p+r*x+f*y+U*zz
    b.add([P(-w,d,0),P(w,d,0),P(w,d,h),P(-w,d,h)],[(0,1,2,3),(3,2,1,0)],f'hw{k}',0,True,False)
    for sx in(-1,1):b.add([P(sx*w,-d,0),P(sx*w,d,0),P(sx*w,d,h),P(sx*w,-d,h)],[(0,1,2,3),(3,2,1,0)],f'hs{k}',0,True,False)
    e=w*.12;H=w*q.uniform(.55,.85)
    if q.random()<.75:
        b.add([P(-w-e,d+e,h),P(w+e,d+e,h),P(w*.75,0,h+H),P(-w*.75,0,h+H)],[(0,1,2,3),(3,2,1,0)],f'rf{rf}',0,True,False);[b.add([P(s*(w+e),d+e,h),P(s*(w+e),-d-e,h),P(s*w*.75,0,h+H)],[(0,1,2),(2,1,0)],f'rs{rf}',0,True,False) for s in(-1,1)]
    else:b.add([P(-w-e,d+e,h),P(w+e,d+e,h),P(w+e,d+e,h+.5),P(-w-e,d+e,h+.5)],[(0,1,2,3),(3,2,1,0)],f'rs{rf}',0,True,False)
    n=max(2,int(w/.9));m=max(1,int(h/2.6))
    for i in range(n):
        for j in range(m):
            if q.random()<.18:continue
            x=-w+2*w*(i+.5)/n;z0=h*(j+.35)/m;ww,hh=w/n*.42,h/m*.30;b.add([P(x-ww,d+.05,z0),P(x+ww,d+.05,z0),P(x+ww,d+.05,z0+hh*1.6),P(x-ww,d+.05,z0+hh*1.6)],[(0,1,2,3),(3,2,1,0)],'win',0,True,False)
def hillside(b,a0,a1,R,H,m,seed,p=.7,n=60):
    q=random.Random(seed);ph=[q.uniform(0,6) for _ in range(3)];az=np.linspace(a0,a1,n);h=[H*max(0,math.sin(pi*i/(n-1)))**p*(.80+.13*math.sin(i*.23+ph[0])+.05*math.sin(i*.7+ph[1])+.03*math.sin(i*1.7+ph[2])) for i in range(n)];V=[polar(a,R) for a in az]+[polar(a,R,z) for a,z in zip(az,h)];b.add(V,[(i+1,i,n+i,n+i+1) for i in range(n-1)]+[(n+i+1,n+i,i,i+1) for i in range(n-1)],m,0,True,False);return lambda a:float(np.interp(a,az,h))
def trees(b,f,a0,a1,R,n,seed,m=('gr2','gr1')):
    q=random.Random(seed)
    for i in range(n):
        a=q.uniform(a0,a1);z=f(a)*q.uniform(.55,.98);s=q.uniform(1.0,2.4);p=polar(a,R-2-i*.01,z);r=A([-math.sin(math.radians(a)),math.cos(math.radians(a)),0]);b.add([p+r*s*math.cos(t)*(1+.18*math.cos(5*t+i))+A([0,0,1.])*s*(.8+math.sin(t)*(1+.15*math.cos(4*t+i))) for t in np.linspace(0,2*pi,14)[:-1]],[tuple(range(13)),tuple(range(13))[::-1]],m[i%2],0,True,False)
def shore():
    b=Build();q=random.Random(11)
    f=hillside(b,52,90.5,196,31,'gr1',5);hillside(b,48,80,212,40,'gr3',9);g=hillside(b,58,87,188,15,'gr2',6);trees(b,f,56,87,194,46,3)
    for k in range(5):   # terraces of houses, stepping up the hill
        R=182-0*k+k*2.4;az=59+k*.9;R=183-k*.0
        while az<87-k*1.5:
            w=q.uniform(1.5,2.5);h=q.uniform(3.2,6.4);z=.8+k*4.3+q.uniform(-.6,.6)
            if z+h*.4<f(az)+3:house(b,az,190-9+(4-k)*-1.6+k*1.2,z,w,h,w*.8,q.randrange(5),q.choice((0,0,1,2)),q)
            az+=math.degrees(2*w/184)*q.uniform(1.0,1.30)
    # bell tower
    house(b,74.6,179.5,11,1.7,15,1.6,0,0,random.Random(1));V=[polar(a,178,z) for a in np.linspace(55,89.5,30) for z in(-.2,1.1)];b.add(V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(29)]+[(2*i+1,2*i+3,2*i+2,2*i) for i in range(29)],'quay',0,True,False)
    # headland and lighthouse, on the left
    h=hillside(b,96,113,150,8.5,'rk2',21,.5,40);hillside(b,95.4,112,147,5.2,'rk1',22,.45,40);h2=hillside(b,97,112,151,10.6,'gr1',23,.55,40);trees(b,h2,101,111,150,12,8)
    c=polar(99.6,148,h(99.6)+.6);r=A([-math.sin(math.radians(99.6)),math.cos(math.radians(99.6)),0]);U=A([0,0,1.]);HH=17.;w=lambda u:2.1*(1-u)+1.35*u
    for i in range(6):
        u0,u1=i/6,(i+1)/6
        for m,x0,x1,o in((('lhr' if i%2 else 'lh'),1.,-.25,0.),(('lhr2' if i%2 else 'lhs'),-.25,-1.,0.)):b.add([c+r*w(u0)*x0+U*HH*u0,c+r*w(u0)*x1+U*HH*u0,c+r*w(u1)*x1+U*HH*u1,c+r*w(u1)*x0+U*HH*u1],[(0,1,2,3),(3,2,1,0)],m,0,True,False)
    for z0,z1,ww,m in((HH,HH+.5,1.9,'lhs'),(HH+.5,HH+2.5,1.1,'sly'),(HH+2.5,HH+2.9,1.6,'lhr2')):b.add([c-r*ww+U*z0,c+r*ww+U*z0,c+r*ww+U*z1,c-r*ww+U*z1],[(0,1,2,3),(3,2,1,0)],m,0,True,False)
    b.add([c-r*1.5+U*(HH+2.9),c+r*1.5+U*(HH+2.9),c+U*(HH+4.8)],[(0,1,2),(2,1,0)],'lhr',0,True,False);house(b,101.6,147,h(101.6)-.5,2.6,3.2,1.6,0,0,random.Random(5))
    # sea stacks: one with an arch
    for az,R,s,sd in((117,120,6.5,1),(119.5,126,9.5,2),(93.6,170,3.4,3),(142,110,8,4),(47,120,7,5)):
        p=polar(az,R);v=np.random.RandomState(sd).normal(size=(22,3));v/=np.linalg.norm(v,axis=1)[:,None];v[:,2]=np.abs(v[:,2]);X=v*A([s*.55,s*.55,s*1.35])+p;m=hull(X,'rk1',0,False);b2.append(m);X=X*A([1,1,.0])+A([0,0,1.])*(p[2]+(X[:,2:]-p[2])*.0);b2.append(move(hull(v*A([s*.40,s*.40,s*.42])+p+A([0,0,s*1.05]),'gr3',0,False)))
    return b.mesh()
b2=[];SHORE=join([shore()]+b2)
def shoals():   # sandbanks and reefs seen through clear water: big soft shapes, so the sea is never one flat blue
    from shapely.geometry import Point;from shapely.ops import unary_union
    b=Build();q=random.Random(17)
    for i in range(46):
        r=18*math.exp(q.uniform(-1.1,1.7));a=q.uniform(0,2*pi);c=(r*math.cos(a)-7,r*math.sin(a));s=r*q.uniform(.10,.24)+.8;g=unary_union([Point(c[0]+q.uniform(-1.5,1.5)*s,c[1]+q.uniform(-.55,.55)*s).buffer(s*q.uniform(.35,.8),14) for _ in range(6)]);k=i%3
        W.flat_(b,g.simplify(.03),.006+.0008*i,'reef' if k==0 else 'shoal');W.flat_(b,g.buffer(-s*.22).simplify(.03),.044+.0002*i,'reef2' if k==0 else 'shoal2')
    return b.mesh()
SHOAL=shoals()
def boat(kind):
    b=Build();L=3.2 if kind<2 else 2.4;n=11;u=np.linspace(-1,1,n);wd=.62*np.maximum(0,1-np.abs(u)**2.6)+.02;top=.62+.24*u**2*(u>0)+.10*u**2;V=[]
    for s in(-1,1):V+=[(L*x,s*w_,t_) for x,w_,t_ in zip(u,wd,top)]+[(L*x*.90,s*w_*.62,-.1) for x,w_ in zip(u,wd)]
    F=[(i,i+1,n+i+1,n+i) for i in range(n-1)];b.add(V[:2*n],F+[f[::-1] for f in F],'bh',0,True,False);b.add(V[2*n:],F+[f[::-1] for f in F],'bhs',0,True,False)
    V2=[(L*x*.995,s*(w_+.012),t_-.16) for s in(-1,1) for x,w_,t_ in zip(u,wd,top)]+[(L*x*.98,s*(w_+.0),t_-.32) for s in(-1,1) for x,w_,t_ in zip(u,wd,top)];
    for o in(0,n):F=[(o+i,o+i+1,2*n+o+i+1,2*n+o+i) for i in range(n-1)];b.add(V2,F+[f[::-1] for f in F],'bt',0,True,False)
    if kind<2:
        H=7.4;v,f=rig.tube([(.35,0,.4),(.35,0,H)],[.055,.03],(1,0,0),6);b.add(v,f,'mast',0,False,False);a_,c_=('sl','sls') if kind==0 else ('sly','slys')
        S=[(.25,.05,1.1),(-2.6,.35,1.2),(-1.55,.42,3.6),(-.3,.25,5.9),(.28,.05,7.1)];b.add(S,[(0,1,2,3,4),(4,3,2,1,0)],a_,0,True,False);b.add([(.25,.06,1.1),(-1.0,.34,1.15),(-.62,.40,3.5),(.28,.06,7.1)],[(0,1,2,3),(3,2,1,0)],c_,0,True,False);b.add([(.5,.05,6.4),(2.9,.02,.95),(.6,.30,1.2)],[(0,1,2),(2,1,0)],'sls' if kind==0 else 'sl',0,True,False)
    else:bx(b,-.9,.5,-.42,.42,.4,1.55,'bh',0,False);bx(b,-1.0,.6,-.50,.50,1.55,1.68,'bt',0,False);bx(b,-.6,.35,-.43,.43,.95,1.3,'win',0,False);v,f=rig.tube([(-1.4,0,.4),(-1.4,0,3.0)],[.04,.03],(1,0,0),6);b.add(v,f,'mast',0,False,False)
    return b.mesh()
BOAT=[boat(k) for k in range(3)];BP=((3.2,44,0,.15,1.25),(-8.5,62,1,2.8,1.35),(14.,58,0,2.9,1.3),(-15.,38,2,.4,1.3),(-34,60,0,.5,1.3),(9.,34,2,3.0,1.1),(-3.6,96,0,2.9,1.5))
def boats(fr,w):
    for i,(x,y,k,yaw,s) in enumerate(BP):fr.add(move(BOAT[k],rig.RZ(yaw)@rig.RY(.035*math.sin(w*1.3+i*2))@rig.RX(.06*math.sin(w*1.1+i)),(x+(.25 if yaw<1.5 else -.25)*w,y,WZ+.02+.10*math.sin(w*1.5+i*1.7)),s))
_g=np.random.RandomState(31);NG=15;GC=np.stack([_g.uniform(-13,13,NG),_g.uniform(9,30,NG),_g.uniform(4.2,10.5,NG)],1);GP=_g.uniform(0,6.28,NG);GS=_g.uniform(.55,.9,NG);GV=_g.uniform(.6,1.3,NG)*np.where(_g.random(NG)<.5,1,-1)
BANG=(0.,1.05,3.35,5.85,6.25,6.65,9.6,36.8)
def gulls(fr,cam,w,t):   # flap, glide, bank. Every blast throws them higher and outwards
    up=sum(1.1*(1-math.exp(-max(0,t-b)*2.2))*math.exp(-max(0,t-b)*.30) for b in BANG if t>=b);X=GC+np.stack([GV*(w%60)*1.0,.8*np.sin(w*.3+GP),.5*np.sin(w*.6+GP)+up*GS],1)+A([cam['pos'][0]*.8,0,0]);X[:,0]=(X[:,0]-cam['pos'][0]+16)%32-16+cam['pos'][0]
    b=Build();fl=np.sin(w*(8.5+GV*1.5)+GP*3)*np.clip(.35+.9*np.sin(w*.9+GP)+up*.8,.10,1.)
    for i in range(NG):
        d=A([np.sign(GV[i]),.25,0.]);d/=np.linalg.norm(d);s=A([-d[1],d[0],0]);U=A([0,0,1.]);k=GS[i]*.62;p=X[i];a1,a2=.25+.75*fl[i],-.10+.95*fl[i]
        b.add([p+d*.42*k,p+s*.09*k,p-d*.52*k,p-s*.09*k,p+U*.09*k],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],'gull',0,True,False);b.add([p+d*.42*k,p+d*.56*k-U*.03*k,p+d*.42*k-U*.05*k],[(0,1,2),(2,1,0)],'beak',0,True,False)
        for sg in(-1,1):
            e=p+s*sg*.55*k*math.cos(a1)+U*.55*k*math.sin(a1);ti=e+s*sg*.70*k*math.cos(a2)+U*.70*k*math.sin(a2)-d*.18*k;F=[(0,1,2,3),(3,2,1,0)];b.add([p+d*.16*k,e+d*.17*k,e-d*.13*k,p-d*.17*k],F,'gull',0,True,False);b.add([e+d*.17*k,ti,ti-d*.02*k,e-d*.13*k],F,'gulls',0,True,False);b.add([e+(ti-e)*.62+d*.06*k,ti,ti-d*.03*k,e+(ti-e)*.62-d*.06*k],F,'gullt',0,True,False)
    fr.add(b.mesh())
# ================================================================ on the pier
LX=[X0+.16+2.45*i for i in range(1,14,2)]   # every second post carries a lamp
def furniture():
    b=Build();q=random.Random(7)
    def crate(x,y,z,s,a,m='cr1',m2='cr2'):
        c_,s_=math.cos(a),math.sin(a);R=lambda P:[(x+p[0]*c_-p[1]*s_,y+p[0]*s_+p[1]*c_,z+p[2]) for p in P];F=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];B=lambda x0,x1,y0,y1,z0,z1:R([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]);h=s/2;e=s*.035;t=s*.13
        b.add(B(-h,h,-h,h,0,s),F,m,.7)
        for z0 in(0,s-t):b.add(B(-h-e,h+e,-h-e,h+e,z0,z0+t),F,m2,.6)
        for sx in(-1,1):
            for sy in(-1,1):b.add(B(sx*(h-t/2)-t/2-e*.6,sx*(h-t/2)+t/2+e*.6,sy*(h-t/2)-t/2-e*.6,sy*(h-t/2)+t/2+e*.6,t,s-t),F,m2,.5)
        for k in(.36,.62):b.add(R([(-h+t,-h-.002,s*k),(h-t,-h-.002,s*k),(h-t,-h-.002,s*k+.012),(-h+t,-h-.002,s*k+.012)]),[(0,1,2,3)],'pseam',0)
    def barrel(x,y,h=.86,r=.27,m='cr1'):
        P=[(x,y,z*h) for z in(0,.02,.25,.5,.75,.98,1.)];v,f=rig.tube(P,[r*.80,r*.84,r*.97,r*1.03,r*.97,r*.84,r*.80],(1,0,0),18,False);b.add(v,f,m,.8,False);b.add([(x+r*.78*math.cos(a),y+r*.78*math.sin(a),h+.003) for a in np.linspace(0,2*pi,19)[:-1]],[tuple(range(18))],'cr2',0)
        for z,k in((.14,.92),(.34,1.0),(.66,1.0),(.86,.92)):v,f=rig.tube([(x,y,z*h-.018),(x,y,z*h+.018)],[r*k+.012]*2,(1,0,0),18,False);b.add(v,f,'hoop',.4,False)
    crate(2.35,2.10,0,.74,.10,'crt','crtl');crate(3.10,1.95,0,.62,-.22);crate(2.62,2.14,.74,.50,.45);barrel(1.62,2.18);barrel(3.75,2.2,.80,.25)
    crate(-5.30,2.05,0,.70,-.16);crate(-6.05,2.15,0,.60,.30,'crt','crtl');barrel(-4.62,2.2);crate(7.2,1.9,0,.8,.2);barrel(8.2,2.0);barrel(8.8,1.8)
    for x,s in((-7.6,.34),(5.6,.36)):   # coiled rope
        th=np.linspace(0,2*pi*4.6,120);v,f=rig.tube(np.stack([x+(s-.0*th)*np.cos(th)*(1-.004*th),1.95+(s)*np.sin(th)*(1-.004*th),.03+.0085*th],1),[.030]*120,(0,0,1),7);b.add(v,f,'rope',.5,False)
    for x in(1.1,5.98):   # life rings on the back rail
        for k in range(8):a=np.linspace(k*pi/4,(k+1)*pi/4,6);v,f=rig.tube(np.stack([x+.27*np.cos(a),np.full(6,Y1-.36),.62+.27*np.sin(a)],1),[.065]*6,(0,1,0),10,False);b.add(v,f,'lifo' if k%2 else 'lifw',.6,False)
    for x,m in((4.6,'buoyy'),(4.92,'lifo'),(-6.9,'buoyy')):v,f=rig.sphere((x,2.05,.17),.17,np.eye(3),9,14);b.add(v,f,m,.7,False)
    for x in LX:
        y=Y1-.20;v,f=rig.tube([(x,y,.9),(x,y,1.2),(x,y,3.35)],[.060,.045,.038],(1,0,0),10);b.add(v,f,'lamp',.7,False);v,f=rig.tube([(x,y,3.32),(x,y,3.40),(x,y,3.44)],[.05,.13,.14],(1,0,0),12,False);b.add(v,f,'lamp',.6,False);v,f=rig.tube([(x,y,3.44),(x,y,3.58),(x,y,3.72)],[.10,.125,.10],(1,0,0),12,False);b.add(v,f,'lampg',.5,False);v,f=rig.tube([(x,y,3.72),(x,y,3.76),(x,y,3.90)],[.17,.15,.02],(1,0,0),12,False);b.add(v,f,'lamp',.6,False)
    # snack kiosk further down the pier
    kx,ky=11.6,-1.2;bx(b,kx,kx+2.4,ky-1.1,ky+1.1,0,1.0,'crt',.8);bx(b,kx+.08,kx+2.32,ky-1.02,ky+1.02,1.0,2.15,'lifw',.6);bx(b,kx-.02,kx+.06,ky-.8,ky+.8,1.1,1.95,'glass3',.4,False)
    for i in range(8):y=ky-1.3+i*.325;b.add([(kx-.75,y,1.95),(kx-.75,y+.325,1.95),(kx+.6,y+.325,2.5),(kx+.6,y,2.5),(kx-.75,y,1.72),(kx-.75,y+.325,1.72)],[(0,1,2,3),(3,2,1,0),(4,5,1,0),(0,1,5,4)],'pn3' if i%2 else 'pn1',.4)
    bx(b,kx+.4,kx+2.5,ky-1.25,ky+1.25,2.42,2.54,'crtl',.7)
    return b.mesh()
FURN=furniture()
def pennants(fr,w,t):   # strings of little flags from lamp to lamp: always in the wind, kicked by every blast
    b=Build();g=sum(math.exp(-(t-k)*2.6) for k in BANG if t>=k);n=9
    for i,(x0,x1) in enumerate(zip(LX,LX[1:])):
        u=np.linspace(0,1,21);y=Y1-.20;sg=.42+.03*math.sin(w*1.3+i);bow=.10*np.sin(w*1.7+i+u*3)*(1+g)*np.sin(pi*u);Q=np.stack([x0+(x1-x0)*u,y+bow,3.30-4*sg*u*(1-u)],1);v,f=rig.tube(Q,[.010]*21,(0,1,0),5);b.add(v,f,'rope',.25,False,False)
        for k in range(n):
            c=(k+.5)/n;h=.42/(x1-x0);P=lambda s:A([np.interp(s,u,Q[:,j]) for j in range(3)]);a,c_=P(c-h/2),P(c+h/2);fl=(.35+.9*g)*math.sin(w*(5.5+k%3)+k*1.7+i)+.25+.4*g;m=(a+c_)/2;m2=m+A([-.02,.17*math.sin(fl),-.17*math.cos(fl)]);tip=m+A([-.05,.34*math.sin(fl*1.35),-.36*math.cos(fl*1.2)]);ha=(c_-a)*.27
            b.add([a,c_,m2+ha,m2-ha,tip],[(0,1,2,3),(3,2,1,0),(3,2,4),(4,2,3)],f'pn{(k+i)%4}',0,True,False)
    fr.add(b.mesh())
def dry(fr,cam,w,t,deck=True):
    fr.add(SHORE);fr.add(move(SHOAL,T=(0,0,WZ)));boats(fr,w);gulls(fr,cam,w,t)
    if deck:fr.add(FURN);pennants(fr,w,t)

# ================================================================ under the sea
for n,c,sh in(('cpk','#F9A8C9','#c06f9f'),('cor','#FDBA74','#c98556'),('cvi','#C4B5FD','#8a7fd0'),('cye','#FDE68A','#c9b05c'),('cte','#5EEAD4','#2fa79b'),('kelp','#4fc08a','#24806f'),('kelp2','#86d98f','#3f9a78'),('moss','#6cc79a','#3a8f7d'),('wreck','#c79a6c','#7f6a5c'),('wreck2','#a98058','#675749'),('fd','#2b4a5e','#1d3444'),('tsh','#5fae7f','#357a62'),('tsk','#b5dba0','#74a886')):mat(n,c,sh,rim=.15)
for n,c in(('fy','#FFD23F'),('fw','#ffffff'),('fb','#ff9a66'),('fdk','#2f5d78')):mat(n,c,em=1,fog=.75)
em('far1','#2cc4dc');em('far2','#46d2e6');em('far3','#63dcec')
sandy=W.sandy
def reef():
    b=Build();q=random.Random(23);M=[]
    def tubes(x,y,s,m):
        for k in range(q.randint(4,7)):a=q.uniform(0,6.28);r=q.uniform(0,.16)*s;h=q.uniform(.25,.65)*s;w=q.uniform(.035,.065)*s;p=A([x+r*math.cos(a),y+r*math.sin(a),sandy(x,y)-.03]);d=A([.25*math.cos(a),.25*math.sin(a),1.])*h;v,f=rig.tube([p,p+d*.5,p+d*.96,p+d],[w*.75,w*.9,w*1.12,w*1.05],(1,0,0),10,False);b.add(v,f,m,.6,False);e=p+d*1.002;b.add([e+A([w*.72*math.cos(t),w*.72*math.sin(t),.002]) for t in np.linspace(0,2*pi,11)[:-1]],[tuple(range(10))],'fd',0)
    def fan(x,y,s,m,yaw=0):   # sea fan: flat branching lace
        def br(p,a,l,w,n):
            e=p+A([math.cos(a)*math.cos(yaw),math.cos(a)*math.sin(yaw),math.sin(a)])*l;v,f=rig.tube([p,e],[w,w*.74],(0,1,0),6);b.add(v,f,m,.45,False)
            if n:[br(e,a+d+q.uniform(-.12,.12),l*q.uniform(.68,.84),w*.72,n-1) for d in((-.42,.42) if n%2 else (-.5,.05,.5))]
        br(A([x,y,sandy(x,y)-.02]),pi/2,.20*s,.030*s,4)
    def brain(x,y,s,m):M.append(move(W.rock(q.randrange(99),s,(1.1,1.,.72),m),T=(x,y,sandy(x,y)+s*.25)))
    def table(x,y,s,m):
        z=sandy(x,y);v,f=rig.tube([(x,y,z),(x,y,z+.22*s),(x,y,z+.30*s)],[.06*s,.07*s,.16*s],(1,0,0),8,False);b.add(v,f,m,.5,False)
        n=16;P=[(x+.42*s*(1+.12*math.sin(5*t+x*9))*math.cos(t),y+.36*s*(1+.12*math.sin(5*t+x*9))*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]];V=[(a,c,z+.36*s) for a,c in P]+[(x+(a-x)*.8,y+(c-y)*.8,z+.27*s) for a,c in P];b.add(V,[tuple(range(n))]+[(k,n+k,n+(k+1)%n,(k+1)%n) for k in range(n)]+[tuple(range(n,2*n))[::-1]],m,.7)
    K=('cpk','cor','cvi','cye','cte')
    for x,y in((-6.2,2.4),(-4.9,1.5),(-2.4,2.6),(-1.2,3.4),(.9,2.5),(1.9,1.6),(3.9,1.8),(5.2,2.8),(-.2,5.6),(2.8,4.6),(-3.6,4.8),(6.6,1.4),(-7.6,1.2),(-2.9,-1.0),(3.6,-1.0)):
        for _ in range(4):
            dx,dy=q.gauss(0,.42),q.gauss(0,.30);s=q.uniform(.65,1.25);m=q.choice(K);[tubes,fan,table,lambda *a:brain(a[0],a[1],a[2]*.30,a[3])][q.randrange(4)](x+dx,y+dy,s,m)
    for px,py,r in((W.PR,0,W.PRd),(W.PL,0,W.PRd),(.2,4.6,.44),(-7.4,3.6,.44),(6.8,4.2,.44),(-2.6,8.5,.44)):   # moss, soft coral and starfish climbing the pilings
        ns=72;th=np.linspace(0,2*pi,ns+1);f1,f2,f3=q.uniform(0,6),q.uniform(0,6),q.uniform(0,6)
        def skirt(z0,h,m,o,dn=1):   # jagged growth round the pillar. dn 1: rises from below, -1: hangs from above
            rr=r*(1.055 if z0<.5 else 1.)+o;T=[z0+dn*h*(.55+.25*math.sin(a*3+f1)+.16*math.sin(a*8+f2)+.13*abs(math.sin(a*17+f3))+.10*q.random()) for a in th[:-1]];T.append(T[0]);V=[(px+rr*math.cos(a),py+rr*math.sin(a),z0-dn*.35) for a in th]+[(px+rr*math.cos(a),py+rr*math.sin(a),z) for a,z in zip(th,T)];F=[(k,k+1,ns+k+2,ns+k+1) for k in range(ns)];b.add(V,F if dn>0 else [f[::-1] for f in F],m,.35,False,False)
        lowh=.62 if px==W.PR else 1.15;skirt(.12,lowh,'moss',.020);skirt(.05,lowh*.62,'kelp',.030);skirt(7.75,1.5,'moss',.014,-1)
        for i in range(12):
            a=q.uniform(3.3,6.1);z=q.uniform(.25,1.5) if i%3 else q.uniform(3.6,6.2);n_=A([math.cos(a),math.sin(a),0]);p=A([px,py,z])+n_*r;m=q.choice(('cpk','cor','cvi','cye','cte'))
            if px==W.PR and (1.1<z<3.4 or a<3.9):continue
            for k in range(q.randint(3,5)):d=n_*.8+A([q.uniform(-.5,.5),q.uniform(-.3,.3),q.uniform(.2,.9)]);d/=np.linalg.norm(d);l=q.uniform(.08,.20);v,f=rig.tube([p,p+d*l*.6,p+d*l],[.018,.024,.030],(1,0,0) if abs(d[0])<.8 else (0,1,0),7);b.add(v,f,m,.5,False)
        for i in range(2):
            a=q.uniform(3.6,5.8);z=q.uniform(1.6,4.6);n_=A([math.cos(a),math.sin(a),0]);t_=A([-n_[1],n_[0],0]);c=A([px,py,z])+n_*(r+.02);V=[c+n_*.02]+[c+(t_*math.cos(g+i)+A([0,0,1.])*math.sin(g+i))*(.13 if k%2==0 else .052) for k,g in enumerate(np.linspace(0,2*pi,11)[:-1])];b.add(V,[(0,1+k,1+(k+1)%10) for k in range(10)],'cor' if i else 'cye',.6)
    nb=150;xs=np.linspace(W.PL+W.PRd,W.PR-W.PRd,nb);q3=random.Random(4);dp=[.05+.07*abs(math.sin(x*2.3+1))+.08*abs(math.sin(x*5.1))**3+.05*q3.random() for x in xs]   # moss spilling over the edge of the crossbeam
    b.add([(x,-.249,W.BT+.003) for x in xs]+[(x,-.249,W.BT-d) for x,d in zip(xs,dp)],[(k,nb+k,nb+k+1,k+1) for k in range(nb-1)],'moss',0,True,False);b.add([(x,-.249,W.BT+.004) for x in xs]+[(x,-.249+.04+.10*q3.random()*abs(math.sin(x*3.7)),W.BT+.004) for x in xs],[(k,k+1,nb+k+1,nb+k) for k in range(nb-1)],'moss',0,True,False)
    # sunken rowing boat, half in the sand, and an old anchor
    n=13;u=np.linspace(-1,1,n);wd=.52*(1-np.abs(u)**2.4)+.02;R=rig.RZ(.5)@rig.RY(-.16)@rig.RX(.62);O=A([-5.0,5.2,.34]);T=lambda P:[O+R@A(p,float) for p in P];H=lambda k,ins:T([(1.55*x*(1-.06*k),s*(w_*(1-.42*k)-ins),.42*(1-k)-.06*k) for s in(-1,1) for x,w_ in zip(u,wd) for _ in(0,)])
    for k in range(3):
        a,c=H(k/3,0),H((k+1)/3,0);b.add(a+c,[(i,i+1,2*n+i+1,2*n+i) for i in range(n-1) if not(k==1 and i==7)]+[(n+i+1,n+i,3*n+i,3*n+i+1) for i in range(n-1)]+[(i+1,i,2*n+i,2*n+i+1) for i in range(n-1) if not(k==1 and i==7)]+[(n+i,n+i+1,3*n+i+1,3*n+i) for i in range(n-1)],'wreck' if k%2==0 else 'wreck2',.6)
    for x in(-.55,.25):bxp=T([(x-.09,-.44,.30),(x+.09,-.44,.30),(x+.09,.44,.30),(x-.09,.44,.30),(x-.09,-.44,.35),(x+.09,-.44,.35),(x+.09,.44,.35),(x-.09,.44,.35)]);b.add(bxp,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'wreck',.6)
    O=A([4.6,3.5,.55]);R=rig.RY(.55)@rig.RZ(.3)
    for P_,r_ in(([(0,0,-.55),(0,0,.75)],.05),([(-.34,0,.55),(.34,0,.55)],.036),([(x,0,-.55+.62*abs(x)**1.6) for x in np.linspace(-.55,.55,9)],.052)):v,f=rig.tube([O+R@A(p,float) for p in P_],[r_]*len(P_),(0,1,0),9);b.add(v,f,'stl',.8,False)
    v,f=rig.ring(O+R@A([0,0,.86]),.11,.026,R@rig.RX(1.57),14,7);b.add(v,f,'stl',.6,False)
    return join([b.mesh()]+M)
def farreef():   # hazy rock arches and kelp walls far behind: three pale layers give the water its depth
    b=Build()
    for k,(y,m,h,sd) in enumerate(((13.,'far1',3.4,1),(17.5,'far2',4.8,2),(23.,'far3',6.4,3))):
        q=random.Random(sd);x=-24.;n=0
        while x<24:
            w=q.uniform(1.4,3.4);H=h*q.uniform(.35,1.)
            if q.random()<.32:   # arch
                th=np.linspace(0,pi,15);o,i_=[(x+w*(1-math.cos(t))*1.0,y,-.3+H*1.12*math.sin(t)**.7) for t in th],[(x+w*(1-.58*math.cos(t)),y,-.3+H*.66*math.sin(t)**.8) for t in th];b.add(o+i_,[(j,j+1,16+j,15+j) for j in range(14)]+[(j+1,j,15+j,16+j) for j in range(14)],m,0,True,False);x+=w*1.6
            else:
                P=[(x,y,-.4)]+[(x+w*u,y,-.3+H*(math.sin(pi*(.12+.76*u))**.7)*(1+.16*math.sin(u*9+n)+.08*math.sin(u*23+n*2))) for u in np.linspace(0,1,16)]+[(x+w,y,-.4)];b.add([(x+w/2,y,-.4)]+P,[(0,i,i+1) for i in range(1,18)]+[(0,i+1,i) for i in range(1,18)],m,0,True,False);x+=w*.62
            n+=1
    return b.mesh()
REEF,FAR=reef(),farreef()
_k=np.random.RandomState(9);KX=np.r_[_k.uniform(-9,9,20),(-5.6,-6.1,5.6,6.1,-.9,1.3)];KY=np.r_[_k.uniform(5.2,11,20),(1.9,2.3,2.0,2.6,6.4,6.9)];KH=np.r_[_k.uniform(3.0,6.6,20),(3.2,4.0,3.6,4.4,5.,5.6)];KP=_k.uniform(0,6.28,26)
BOOM=((16.4,.6),(22.2,1.),(23.55,1.2),(26.35,.3),(34.6,1.6))
def shove(t):return sum(k*math.exp(-(t-b)*1.5)*math.sin(min(pi,(t-b)*7)) if (t-b)*7<pi else -.35*k*math.exp(-(t-b)*1.2)*math.sin((t-b)*3.2) for b,k in BOOM if t>=b)
def kelps(fr,w,t):   # tall ribbons that sway, and bend away when the pressure wave passes
    b=Build();n=15;u=np.linspace(0,1,n);sv=shove(t)
    for i in range(len(KX)):
        x,y,H=KX[i],KY[i],KH[i];z0=float(sandy(x,y));away=np.sign(x-.4)*sv*.55;X=x+(.16*H*np.sin(w*1.05+KP[i]-u*3.)*u+away*u**1.4*min(1.,H*.3));Z=z0+u*H*(1-.05*abs(away)*u);wd=.055+0*u;m='kelp' if i%2 else 'kelp2'
        V=np.concatenate([np.stack([X-.032,np.full(n,y),Z],1),np.stack([X+.032,np.full(n,y),Z],1)]);b.add(V,[(k,n+k,n+k+1,k+1) for k in range(n-1)],m,.4,True,False)
        for k in range(1,n):   # leaves
            s=(-1)**k;L=.46*(1-.45*u[k]);a=.55+.25*math.sin(w*1.6+KP[i]+k);p=A([X[k],y-.01,Z[k]]);d=A([s*math.cos(a),0,math.sin(a)]);e=A([-d[2],0,d[0]])*s;b.add([p,p+d*L*.35+e*L*.21,p+d*L,p+d*L*.45-e*L*.15],[(0,3,2,1) if s>0 else (0,1,2,3)],m,.4,True,False)
    fr.add(b.mesh())
SCH=((14,0,5.0,(2.3,.85,.55),.34,.16,'fy',0.),(11,2.2,4.6,(3.6,.9,.5),-.27,.14,'fb',2.),(16,-1.5,7.2,(4.6,1.3,.8),.22,.17,'fw',4.),(7,1.2,2.6,(4.8,.45,.35),-.36,.11,'fy',1.))   # how many, centre x, depth y, orbit, speed, size, colour, phase
def fishes(fr,w,t):   # schools on slow loops. A shock wave scatters them, then they close up again
    b=Build();q=np.random.RandomState(5)
    for j,(n,cx,cy,(rx,ry,rz),sp,s,m,ph) in enumerate(SCH):
        sc=sum(k*(1-math.exp(-(t-g)*9))*math.exp(-(t-g)*.85) for g,k in BOOM if t>=g);O=q.normal(0,1,(n,3))*A([.55,.28,.34]);P0=q.uniform(0,6.28,n);cz=(3.2,4.4,2.6,2.0)[j]
        for i in range(n):
            f=lambda tt:A([cx+rx*math.cos(tt*sp+ph+.10*O[i,0]),cy+ry*math.sin(tt*sp+ph),cz+rz*math.sin(tt*sp*1.7+ph)])+O[i]*(1+2.3*sc)+A([.06*math.sin(tt*1.7+P0[i]),0,.07*math.sin(tt*1.3+P0[i])])+A([np.sign(cx+rx*math.cos(tt*sp+ph)-.4+1e-3)*1.3*sc,.8*sc,.4*sc])
            p=f(w);d=f(w+.05)-p;d[1]*=.4;d/=np.linalg.norm(d)+1e-9;U=np.cross(d,A([0,1.,0]));U=U if U[2]>0 else -U;Yv=A([0,1.,0]);tl=.30*math.sin(w*(11+16*min(1.,sc))+P0[i]);T_=d*math.cos(tl)+Yv*math.sin(tl);bd=[p+d*s*1.05,p+d*s*.45+U*s*.42,p-d*s*.35+U*s*.34,p-d*s*.95+U*s*.09,p-d*s*.95-U*s*.09,p-d*s*.35-U*s*.32,p+d*s*.45-U*s*.40];F=[tuple(range(7)),tuple(range(7))[::-1]];b.add(bd,F,m,0,True,False)
            o=-Yv*.012*(1);tb=p-d*s*.92;b.add([tb,tb-T_*s*.62+U*s*.42,tb-T_*s*.42,tb-T_*s*.62-U*s*.42],[(0,1,2,3),(3,2,1,0)],m,0,True,False);b.add([p+d*s*.10+U*s*.40+o,p-d*s*.10+U*s*.38+o,p-d*s*.14-U*s*.34+o,p+d*s*.06-U*s*.36+o],[(0,1,2,3),(3,2,1,0)],'fdk' if m!='fw' else 'fb',0,True,False);b.add([p+d*s*.68+U*s*.10+o+(d*math.cos(g)+U*math.sin(g))*s*.075 for g in np.linspace(0,2*pi,7)[:-1]],[tuple(range(6)),tuple(range(6))[::-1]],'fdk',0,True,False)
    fr.add(b.mesh())
def turtle(fr,w,t):   # one calm witness crossing far behind the fight, seen three-quarters from below
    x=6.5-.42*(t-16.4);y=8.2;z=5.1+.22*math.sin(t*.8);sc=1.0;fl=math.sin(t*2.4);R=rig.RX(.62)@rig.RY(.10*math.sin(t*.8+1));b=Build();O=A([x,y,z]);P=lambda a,c,d:O+R@A([-a,c,d])*sc;n=18;g=np.linspace(0,2*pi,n+1)[:-1];sh=lambda a:(.66*math.cos(a)*(1+.06*math.cos(a)),.50*math.sin(a))
    ring_=lambda k,h:[P(sh(a)[0]*k,sh(a)[1]*k,h) for a in g];V=ring_(1.,0)+ring_(.74,.17)+ring_(.34,.26);b.add(V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n+(i+1)%n,2*n+i) for i in range(n)]+[tuple(range(2*n,3*n))],'tsh',.6,True,False);V=ring_(1.03,.01)+ring_(.8,-.13);b.add(V,[((i+1)%n,i,n+i,n+(i+1)%n) for i in range(n)]+[tuple(range(n,2*n))[::-1]],'tsk',.6,True,False)
    for q,rr in(((0,0),.17),((.33,0),.13),((-.33,0),.13),((.17,-.24),.12),((-.17,-.24),.12),((.17,.24),.12),((-.17,.24),.12)):   # the plates on the belly
        F=[P(q[0]+rr*math.cos(a),q[1]*.86+rr*math.sin(a),-.140) for a in np.linspace(0,2*pi,7)[:-1]];b.add(F,[tuple(range(6)),tuple(range(6))[::-1]],'tsh',0,True,False)
    v,f=rig.sphere(P(.86,0,.02),.17*sc,np.eye(3),8,12);b.add(v,f,'tsk',.6,False,False);v,f=rig.tube([P(.55,0,0),P(.80,0,.01)],[.10*sc,.11*sc],(0,0,1),8);b.add(v,f,'tsk',.4,False,False);b.add([P(.93,-.0,.03)+A([.028*math.cos(a),-.17,.028*math.sin(a)+.03]) for a in g],[tuple(range(n)),tuple(range(n))[::-1]],'fdk',0,True,False)
    for s in(-1,1):   # long front flippers sweep, short back ones steer
        L=[(.46,.30,0),(.52,.52,.10*fl),(.40,.86,.26*fl),(.14,1.16,.42*fl),(.02,1.20,.44*fl),(.10,.92,.28*fl),(.20,.60,.10*fl),(.22,.40,0)];b.add([P(a,s*c,d) for a,c,d in L],[tuple(range(8)),tuple(range(8))[::-1]],'tsk',.5,True,False)
        L=[(-.42,.28,0),(-.62,.44,-.06*fl),(-.84,.50,-.10*fl),(-.76,.34,-.06*fl),(-.56,.16,0)];b.add([P(a,s*c,d) for a,c,d in L],[tuple(range(5)),tuple(range(5))[::-1]],'tsk',.5,True,False)
    fr.add(b.mesh())
def wetw(fr,cam,w,t):
    fr.add(FAR);fr.add(REEF);kelps(fr,w,t);fishes(fr,w,t)
    if 17.<t<33.:turtle(fr,w,t)
