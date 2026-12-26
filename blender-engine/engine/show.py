# THE EQUALIZER. scene(t) -> who stands where, camera, light; fx runs after the figures are posed
from tools import *
from tools import X
DUR=78.0
CUTS=[3.20,4.05,4.90,7.95,8.95,9.80,11.40,13.55,15.00,16.50,18.40,20.30,21.78,23.25,24.15,25.35,27.50,30.65,34.00,35.20,36.70,37.60,38.00,39.05,40.70,43.10,44.40,45.90,47.43,50.30,52.10,52.95,54.90,55.85,58.50,61.20,62.45,63.50,64.90,65.55,66.15,68.05,69.30,70.10,71.00,71.43,72.15,73.20,75.00]
SHOT=lambda t:sum(t>=c-1e-6 for c in CUTS)
RT=[(0,.15),(1.78,.15),(1.95,1.2),(3.2,1.2),(3.21,1.25),(4.9,1.2),(4.95,1.),(10.25,1.),(10.32,.22),(11.38,.22),(11.42,.8),(13.5,1.),(13.55,1.25),(15.,1.25),(22.40,1.1),(22.52,.0),(22.56,.15),(23.23,.15),(23.27,1.4),(25.3,1.),(27.5,.9),(34.28,1.),(34.33,.12),(34.98,.12),(35.2,1.4),(36.7,1.),(37.58,.8),(37.60,.05),(37.99,.05),(38.0,1.3),(43.,1.),(43.1,1.8),(47.4,1.8),(47.45,1.),(58.5,1.15),(61.18,1.15),(61.2,.0),(61.27,.0),(61.30,.18),(62.4,.18),(62.45,1.25),(63.5,1.05),(68.44,1.2),(68.5,.15),(69.3,.15),(69.32,.5),(71.,.6),(71.02,1.2),(71.28,1.2),(71.30,.0),(71.42,.0),(71.45,1.35),(73.2,1.3),(73.6,.9),(75.,.8),(78.,.8)]
rate=lambda t:float(np.interp(t,[a for a,_ in RT],[b for _,b in RT]))
_ts=np.arange(0,79,1/240);_ws=np.cumsum(np.interp(_ts,[a for a,_ in RT],[b for _,b in RT]))/240
clock=lambda t:float(np.interp(t,_ts,_ws))
Z0_=(0,0,0)
LT=dict(day=('#ffffff','#a3a0cc','#fff2c8',Z0_),warm=('#fff6e2','#a890b4','#ffd890',(.02,.01,0)),grav=('#ffe6ea','#94689c','#ff6a86',(.05,0,.012)),gold=('#fff0d0','#b8785c','#ffe08a',(.07,.035,.0)),stop=('#d8c4e0','#5a4a86','#ffb648',(.03,.012,0)),memo=('#ffe2b0','#9a6444','#ffcf7a',(.03,.015,0)),web=('#c89a78','#4a3028','#ffc24a',(.05,.024,0)),spire=('#ffffff','#a09cca','#fff4d0',Z0_),end=('#fff8e8','#a894bc','#ffe49a',(.03,.018,0)))
def mixlt(a,b,u):A_,B_=LT[a],LT[b];return tuple(lerpc(x,y,u) if i<3 else tuple(p+(q-p)*u for p,q in zip(x,y)) for i,(x,y) in enumerate(zip(A_,B_)))
SHK=[(0.,.12),(4.33,.34),(10.18,.55),(13.55,.32),(17.0,.06),(19.2,.08),(22.56,.20),(23.27,.16),(23.80,.55),(24.75,.18),(34.31,.14),(38.0,.60),(39.35,.18),(41.3,.12),(50.55,.18),(50.90,.20),(52.45,.34),(53.35,.16),(53.80,.18),(54.25,.18),(54.95,.34),(55.40,.34),(56.55,.10),(56.42,.20),(57.02,.22),(57.64,.24),(58.04,.16),(61.30,.24),(62.47,.14),(64.0,.20),(64.95,.12),(65.95,.14),(68.52,.34),(71.45,.60),(73.52,.60)]
def shake(t):
    a=sum(k*pulse(t,q,6.) for q,k in SHK)+.006+(.020 if 15<t<21 or 53<t<58.5 or 65.7<t<68.4 else 0)+(.016*sm(t,36.2,37.5) if t<37.6 else 0)+(.02 if 69.3<t<71 else 0);a=0 if 37.55<=t<38.0 else a;a*=(.3 if t<1.8 or 22.5<t<23.2 or 61.2<t<62.4 or 68.5<t<69.3 else 1);return A([nse(t,1)*a,nse(t,2)*a*.5,nse(t,3)*a]),nse(t,4)*a*7
def talk(t,who,rest,a=4,b=5):
    f=min(int(t*30),len(TALK['env'])-1);e=TALK['env'][f];return rest if TALK['who'][f]!=who or e<.05 else(a if e>.22 else b)
def wnd(t,x,y,z,g=.35):w=clock(t);return A([x*(1+g*math.sin(w*9.1)+.5*g*math.sin(w*15.7+1)),y*(1+g*math.sin(w*8.3+2)),z+.05*math.sin(w*11+.5)])
def figure(p,pos,yaw=0.,M=None,wind=None,t=0.):   # yaw: he looks towards (sin yaw, -cos yaw)
    R=rig.RZ(yaw) if M is None else M@rig.RZ(yaw);p=dict(p);p['xf']=(R,A(pos,float));p['wt']=clock(t)*13.
    if wind is not None:p['wind']=R.T@A(wind,float)
    return p
def about(p,pos,yaw,M,wind=None,t=0.,c=(0,0,.95)):   # turned about the body centre, which sits at pos
    q=figure(p,(0,0,0),yaw,M,wind,t);q['xf']=(q['xf'][0],A(pos,float)-q['xf'][0]@A(c,float));return q
def headof(cfg,p):G=rig.body(cfg,p);R_,T=p['xf'];return R_@G['hc']+T
def cam_orbit(c,r,a,z):return A([c[0]+r*math.sin(a),c[1]-r*math.cos(a),c[2]+z])
PIN=(-pi/2)
YX=pi/2   # looking towards +X
# ---- stock poses
def floaty(t,**k):   # Aurelius hovering, one leg trailing, hands behind his back
    w=clock(t);s=math.sin(w*2.1);b=dict(FL=(.10,-.06,.10+.02*s),FR=(-.05,.18,.24-.02*s),fpL=.75,fpR=.95,fyL=.15,fyR=-.25,hip=(.02,0,.01*s),hroll=.04,bend=.03,twist=-.22,side=-.06,hy=.18,hp=.10,hr=.05,HL=(.26,.20,-.40),HR=(-.24,.24,-.42),fL=(-.6,.5,-.5),fR=(.6,.5,-.5),nL=(0,-.3,-1),nR=(0,-.3,-1),eL=(1.,.7,-.2),eR=(-1.,.7,-.2),knL=(.25,-1,0),knR=(-.35,-1,.1),face=0);b.update(k);return P(**b)
def throne(t,**k):   # upright in the air, ankles crossed, arms folded: a king who does not need a chair
    w=clock(t);s=math.sin(w*1.8);b=dict(hip=(.03,.0,.012*s),hroll=.07,tilt=0.,bend=-.03,twist=-.14,side=-.07,FL=(-.045,-.075,.02+.012*s),FR=(.055,.060,.085-.012*s),fpL=.95,fpR=1.05,fyL=.10,fyR=-.05,knL=(.10,-1,0),knR=(-.45,-1,.1),hy=.12,hp=.10,hr=.07,HL=(-.115,-.225,-.185),HR=(.110,-.265,-.150),fL=(-1.,-.05,.18),fR=(1.,.02,.12),nL=(0,.9,-.3),nR=(.1,.9,-.3),eL=(1.,-.15,-.45),eR=(-1.,-.15,-.45),kL='relax',kR='relax',face=0);b.update(k);return P(**b)
def command(t,op=1.,**k):   # one hand raised to lift the stones, the other behind his back, shoulders at an angle
    b=floaty(t,HR=lp((-.24,.24,-.42),(-.47,-.30,.02),op),fR=lp((.6,.5,-.5),(-.35,-.65,.62),op),nR=lp((0,-.3,-1),(.1,-.35,.95),op),eR=lp((-1.,.7,-.2),(-.7,.3,-1.),op),HL=(.24,.22,-.40),twist=-.34,side=.13,bend=.05,hy=.22,hp=.20,hr=-.09,hip=(.05,0,0),hroll=-.10);b['kR']='claw' if op>.4 else 'relax';b.update(k);return b
TWO=(.12,.14,3.9,4.2)
GUARD=P(FL=(.17,-.30,0),FR=(-.17,.28,0),fyL=.10,fyR=-.70,hip=(0,0,-.13),bend=.18,twist=-.38,hy=.10,hp=-.10,HL=(.14,-.44,-.02),HR=(-.20,-.26,-.04),kL='fist',kR='fist',eL=(.8,.5,-.9),eR=(-.8,.5,-.9),knL=(.35,-1,0),knR=(-.6,-1,0),face=6)
KNEEL=P(FL=(.24,-.36,0),FR=(-.20,.34,0),fpR=.85,fyL=.10,fyR=-.15,hip=(0,.02,-.47),bend=.50,twist=.12,hp=-.30,HL=(.34,-.34,-.34),HR=(-.36,-.20,-.46),kL='fist',kR='fist',eL=(.9,.5,.1),eR=(-.9,.5,.1),knL=(.35,-1,.3),knR=(-.35,-1,-.5),face=2)
R_WIND=P(FL=(.20,-.50,.34),FR=(-.18,.42,.30),hip=(0,0,-.06),tilt=.16,bend=.02,twist=-.72,hy=.25,HL=(.24,-.46,.02),HR=(-.46,.16,.10),kL='fist',kR='fist',eL=(.8,.5,-.8),eR=(-.9,.6,.2),fpL=-.2,fpR=.7,knL=(.3,-1,.2),knR=(-.4,-1,.1),face=2)
R_HOOK=P(FL=(.22,-.30,.40),FR=(-.20,.56,.26),hip=(0,-.05,-.08),tilt=.42,bend=.16,twist=.80,hy=-.10,hp=-.30,HL=(.40,.02,-.08),HR=(-.02,-.54,.06),kL='fist',kR='fist',eL=(.9,.6,-.5),eR=(-1.,.2,.35),fpL=.2,fpR=.8,knL=(.3,-1,.2),knR=(-.4,-1,.0),face=2)
L_WIND=P(FL=(.20,-.20,.36),FR=(-.18,.40,.34),hip=(0,0,-.06),tilt=.16,bend=.04,twist=.62,hy=-.20,HL=(.46,.14,.06),HR=(-.20,-.42,.02),kL='fist',kR='fist',eL=(.9,.6,.2),eR=(-.8,.5,-.8),fpL=.1,fpR=.7,knL=(.3,-1,.2),knR=(-.4,-1,.1),face=2)
L_HOOK=P(FL=(.20,.40,.28),FR=(-.22,-.36,.42),hip=(0,-.05,-.08),tilt=.42,bend=.16,twist=-.80,hy=.10,hp=-.30,HL=(.02,-.54,.08),HR=(-.40,.02,-.08),kL='fist',kR='fist',eL=(1.,.2,.35),eR=(-.9,.6,-.5),fpL=.7,fpR=.1,knL=(.4,-1,.0),knR=(-.3,-1,.2),face=2)
TUCK=P(FL=(.16,-.30,.52),FR=(-.16,-.20,.46),hip=(0,.05,-.10),bend=.80,hp=.2,HL=(.26,-.40,-.30),HR=(-.26,-.40,-.30),kL='fist',kR='fist',fpL=.4,fpR=.5,knL=(.3,-1,.4),knR=(-.3,-1,.4),face=6)
THROWN=P(FL=(.26,-.60,.36),FR=(-.24,-.46,.60),hip=(0,.10,-.12),bend=.55,twist=.12,hp=.02,HL=(.46,-.40,.12),HR=(-.46,-.38,.20),fL=(.2,-1,.2),fR=(-.2,-1,.3),nL=(0,-.2,-1),nR=(0,-.2,-1),kL='open',kR='open',fpL=-.3,fpR=-.4,knL=(.4,-1,.3),knR=(-.4,-1,.3),face=3)
def flail(q,t,k=1.):
    q=dict(q);q['HL']=q['HL']+A([.04*math.sin(t*19),.07*math.sin(t*15),.10*math.sin(t*17)])*k;q['HR']=q['HR']+A([.04*math.sin(t*18+2),.07*math.sin(t*16+1),.10*math.sin(t*18+2)])*k;q['FL']=q['FL']+A([0,.05*math.sin(t*14),.07*math.sin(t*15)])*k;q['FR']=q['FR']-A([0,.05*math.sin(t*14),.07*math.sin(t*15)])*k;return q
def dolly(c,l,f0,f1,u,d0):   # vertigo: same size, other lens
    pass
def redwave(c,R_,h,k,t):   # the dome of pressure
    if k<=0:return
    n,m=9,40;V=[]
    for i in range(n):
        b=pi/2*i/(n-1)
        for j in range(m):a=2*pi*j/m;V.append((c[0]+R_*math.cos(b)*math.cos(a),c[1]+R_*math.cos(b)*math.sin(a),c[2]+h*math.sin(b)+.02))
    Y['dome'].add(V,[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)])
def downstreaks(t,c,R_=2.6,n=46,k=1.,top=5.5):
    q=random.Random(int(t*30)*3)
    for i in range(n):
        a=q.uniform(0,6.28);r_=R_*math.sqrt(q.random());z=q.uniform(.2,top);p=A(c,float)+A([math.cos(a)*r_,math.sin(a)*r_,z]);L_=q.uniform(.5,1.5)
        if np.linalg.norm(p-CB[1])<.7 or not clearface(p,.10):continue
        ribs('cr2' if i%3 else 'cr3',np.stack([p+A([0,0,L_]),p+A([0,0,L_*.4]),p]),A([1e-4,.010*k,.004]),CB[0][:,2])
def wipe(t,t0=4.68,t1=5.12):   # a slab of ruby stained glass, sunlit dust and copper sparks slash across the lens, bottom left to top right
    u=(t-t0)/(t1-t0)
    if not 0<=u<=1:return
    HEADS[:]=[];M=CB[0];dz=.62;h=math.tan(cd.angle/2)*dz;D_=nz(M[:,0]*.55+M[:,1]*.84);S_=np.cross(M[:,2],D_);c=CB[1]-M[:,2]*dz+D_*h*lp(-4.9,4.9,u);q=random.Random(5)
    at=lambda x,y,of=0.:c+D_*h*y+S_*h*x+M[:,2]*of
    nx,ny=7,15;gx=np.linspace(-1.95,1.95,nx);gy=np.linspace(-3.35,3.35,ny);W_={}
    for i in range(nx):
        for j in range(ny):W_[i,j]=(gx[i]+q.uniform(-.17,.17)+.16*(j%2),gy[j]+q.uniform(-.13,.13)+(q.uniform(.0,.55)*(1 if j==ny-1 else -1) if j in(0,ny-1) else 0))
    lo=[(x,-3.05+q.uniform(-.1,.1)) for x in gx*1.1];hi=[(x,3.05+q.uniform(-.1,.1)) for x in gx*1.1];V_=[at(x,y,-.004) for x,y in lo+hi[::-1]];Y['rubylead'].add(V_,[(i,i+1,2*nx-2-i,2*nx-1-i) for i in range(nx-1)])
    for i in range(nx-1):
        for j in range(ny-1):   # panes split into slivers, each its own red, dark lead between them
            P4=[A(W_[i,j]),A(W_[i+1,j]),A(W_[i+1,j+1]),A(W_[i,j+1])];tri=[(0,1,2),(0,2,3)] if q.random()<.5 else [(0,1,3),(1,2,3)]
            for a_ in (tri if q.random()<.72 else [(0,1,2,3)]):
                m=sum(P4[z] for z in a_)/len(a_);ks=q.choice(('rubyw','rubyw','rubyw2','rubyw2','rubyw3','rubyw4','rubyw5'));V_=[at(*(m+(P4[z]-m)*.93),.002+.004*q.random()) for z in a_];Y[ks].add(V_,[tuple(range(len(a_)))])
                if q.random()<.34:e0,e1=P4[a_[0]],P4[a_[1]];b0=m+(e0-m)*.80;b1=m+(e1-m)*.80;V_=[at(*b0,.009),at(*b1,.009),at(*(b1+(m-b1)*.16),.009),at(*(b0+(m-b0)*.30),.009)];Y['rubygl'].add(V_,[(0,1,2,3)])
    for i in range(3):   # sunlight raking through the slab
        y=q.uniform(-2.2,2.2);X.ribbon(np.stack([at(x,y+.5*x,.02) for x in np.linspace(-1.9,1.9,8)]),h*.30,C('#ffd9a0'),.34,M[:,2],(.2,.2))
    for e in(-1,1):   # torn edge: loose shards, dust, sparks
        for i in range(12):
            x=q.uniform(-1.7,1.7);y=e*(3.2+q.uniform(-.1,.75));r_=h*q.uniform(.12,.34);an=q.uniform(0,6.28)+u*3*e;Y[('rubyw','rubyw3','rubyw2')[i%3]].add([at(x,y,.03)+(M[:,0]*math.cos(an+b)*w_+M[:,1]*math.sin(an+b)*w_)*r_ for b,w_ in((0,1.3),(2.0,.7),(3.6,.9),(5.,.6))],[(0,1,2,3)])
        for i in range(13):x=q.uniform(-1.6,1.6);y=e*(3.55+q.uniform(-.2,.6));ball(at(x,y,.02+.03*q.random()),min(h*q.uniform(.18,.42),.15),'dust',id=i)
        for i in range(26):x=q.uniform(-1.5,1.5);y=e*(3.25+q.uniform(-.3,1.3));octa(at(x,y,.10),D_,.07*q.uniform(.5,1.6),.006,'fl2' if i%2 else 'fl3')
    for i in range(46):   # copper sparks and motes streaming over the glass itself
        x=q.uniform(-1.6,1.6);y=q.uniform(-3.,3.)+1.6*(u-.5)*q.uniform(.4,1.6);octa(at(x,y,.05+.05*q.random()),nz(D_+S_*q.uniform(-.25,.25)),.050*q.uniform(.4,1.7),.0045*q.uniform(.6,1.4),('fl1','fl2','fl3')[i%3])
    for i in range(9):x=q.uniform(-1.5,1.5);y=q.uniform(-2.8,2.8);ball(at(x,y,.02),h*q.uniform(.05,.12),'dust',id=i+40)
for k_,c_ in(('rubyw','#DC2626'),('rubyw2','#a8101c'),('rubyw3','#ff5a4e'),('rubyw4','#7a0a18'),('rubyw5','#F43F5E'),('rubygl','#ffc2b0'),('rubylead','#26060c')):Y[k_]=Dyn(k_,emit(k_,c_,1.05))
GLS=shatter(A([0,RY_-.3,7.6]),150,3.2,(2.6,8.5),4,(.06,.42),(0,-1,.06),.55,1.6,2.4);GLS2=shatter(A([0,RY_-.2,7.6]),70,2.2,(5.,7.6),8,(.05,.30),(0,-1,.02),.32,.7,3.)
FC=A([1.3,-1.7,ZS]);AX=10.4;JXX=14.2   # where they stand on the ledge
NJ=A([0,3.3,0]);NU=A([0,.3,2.7])
def jaxway(w):return A([0,-9.3-6.3*w,7.45+.35*w-.75*w*w])
def shoulders(p,t,k=1.):p=dict(p);b=.016*math.sin(t*5.2)*k;p['bend']=p['bend']+b;p['hp']=p['hp']-b*.8;return p
exec(open(HERE+'/shots1.py').read());exec(open(HERE+'/shots2.py').read())
def scene(t,side=0):
    S_=dict(gz=0.,shR=1,shK=1,sets=('nave','bells','shaft','trussup','ledge','sky'),b0=0,sw={},gk=1.,ks=-1,js=0.,us=0.,stage=None,fx=lambda *a:None,md=('day',None,0),tl=LT['day'],roll=0.,sun=1,R=None,K=None,shift=0.)
    (part1 if t<34. else part2)(t,S_,side)
    S_['js']=0. if t<23.80 or 43.10<=t<47.43 else 1.;S_['us']=0. if t<55.85 else min(1.,.85+(t-55.85)*.03)   # clean until the pillar; the king only starts to fray in the brawl
    S_['lock']=(eo(t,39.55,39.80,2) if t<71.43 else 0.) if t>=39.55 and not 43.10<=t<47.43 else 0.;return S_
