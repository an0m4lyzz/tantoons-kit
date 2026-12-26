from fxl import *
which=sys.argv[1];P=rig.pose
Y['orbn']=Dyn('orbn',toon('orbn','#1C2541',.0),.006,True);Y['cy']=Dyn('cy',emit('cy','#00E5FF',1.1),0,True);Y['cyg']=Dyn('cyg',emit('cyg','#00B8FF',.28,add=True),0,True);Y['sred']=Dyn('sred',emit('sred','#E63946',1.15),0,True);Y['srg']=Dyn('srg',emit('srg','#ff2438',.30,add=True),0,True);Y['ww']=Dyn('ww',emit('ww','#ffffff',1.2),0,True)
def tb(k,Q,w):n=len(Q);Y[k].add(*rig.tube(Q,w*np.sin(np.linspace(.06,pi-.06,n))**.8+.0004,(0.1,.2,1),7))
def orb(p,R,rot):
    M=CB[0];p=A(p,float);ball(p,R,'orbn',m=(14,22));f=M[:,2]
    for i in range(5):   # galaxy arms on the face towards the lens
        a0=rot+i*2*pi/5;Q=[]
        for u in np.linspace(.04,.97,18):a=a0+u*3.0;x,y=u*math.cos(a),u*math.sin(a);Q.append(p+(M[:,0]*x+M[:,1]*y+f*math.sqrt(max(.0,1.03-u*u)))*R)
        tb('cy' if i%2 else 'ww',Q,R*(.075 if i%2 else .045))
    ball(p+f*R*.92,R*.24,'ww',m=(8,12));ball(p,R*1.32,'cyg',m=(10,18))
    for j,(ti,rr) in enumerate(((.42,1.55),(-.30,1.85))):
        T=M@rig.RZ(ti)@rig.RX(1.22);tb('cy' if j else 'ww',[p+T@A([rr*R*math.cos(a),rr*R*math.sin(a),0]) for a in np.linspace(rot+j,rot+j+5.4,40)],R*.055)
def slash(c,n,s,R,a0,a1,w,k=1.):   # crescent energy cut in the plane given by s and n x s
    s=nz(s);u=np.cross(nz(n),s);N=34
    for part,ww,o in(('srg',w*2.1,-.02),('sred',w,0.),('ww',w*.46,.012)):
        v=[];M=CB[0]
        for i in range(N):q=i/(N-1);a=a0+(a1-a0)*q;d=s*math.cos(a)+u*math.sin(a);h=ww*math.sin(pi*q)**.7*(.35+.65*q);v+=[c+d*(R-h)+M[:,2]*o,c+d*(R+h*.35)+M[:,2]*o]
        Y[part].add(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N-1)])
r.resolution_x,r.resolution_y,r.resolution_percentage=720,1160,100
q=random.Random(3)
if which=='v':
    k=Show(rig.K,rig.KM,rig.vael);mood('calm');tl(key=(-.6,-.6,.55),keyc='#ffffff',shade='#8f93c4',rim=(.6,.8,.3),rimc='#7fe9ff')
    G=k.set(P(root=(0,0,.10),yaw=.12,roll=-.05,hip=(0,0,-.06),bend=.16,hr=-.10,hy=-.08,hp=-.02,HL=(.20,-.33,-.30),HR=(-.24,-.30,.04),kL='claw',kR='claw',fL=(-.55,-.45,.35),fR=(.55,-.45,-.30),nL=(-.3,.1,1),nR=(.3,.1,-1),FL=(.22,-.10,.0),FR=(-.24,.22,.26),fpR=.5,fpL=.1,knR=(-.4,-1,0),face=8,wind=(.10,.16,.10),wt=2),.0042)
    cam((.0,-4.4,.75),(.0,0,1.02),30);cambasis();orb(G['ch']+A([-.02,-.34,-.16]),.085,.6)
    for i in range(3):
        a0=i*2.1;Q=[A([.62*math.cos(a0+u)*(1+.05*i),-.05+.40*math.sin(a0+u),.75+.30*i+.12*math.sin(a0+u*1.5)]) for u in np.linspace(0,2.3,24)];tb('cy',Q,.013);tb('ww',[a+A([0,-.006,0]) for a in Q],.006)
if which=='m':
    k=Show(rig.T,rig.TM,rig.morvath);mood('war');tl(key=(-.6,-.6,.55),keyc='#fff0ea',shade='#8a6a90',rim=(.6,.8,.3),rimc='#ff8a5a')
    G=k.set(P(root=(0,0,0),yaw=-.18,hip=(.04,0,-.20),bend=.26,twist=-.34,hy=.22,hp=.02,HL=(.46,-.20,-.36),HR=(-.60,-.16,.10),kL='claw',kR='fist',fL=(.2,-.6,-.8),fR=(-.95,-.25,.05),nR=(0,-.3,-1),nL=(-.6,-.4,.2),FL=(.38,-.16,0),FR=(-.42,.10,0),fyL=.5,fyR=-.6,knL=(.5,-1,0),knR=(-.6,-1,0),face=8,wind=(.26,.16,.12),wt=1),.0046)
    cam((.05,-4.9,.7),(.0,0,1.02),31);cambasis();h=G['R']['h'];slash(A([.30,-.35,1.02]),(0,-1,.12),(1,0,.3),.98,1.95,5.05,.085);slash(A([.40,-.10,1.30]),(0,-1,-.1),(1,0,.2),1.02,1.5,3.3,.060)
    for i in range(16):chunk(A([q.choice((-1,1))*q.uniform(.7,1.5),q.uniform(.2,2.5),q.uniform(.1,2.3)]),q.uniform(.03,.10),q.uniform(0,6),'conc')
if which=='t':
    k=Show(rig.B,rig.BM_,rig.titan);mood('omen');setl('stage',(1.3,.85,.3),(0,-2,3.4),6);tl(key=(-.6,-.6,.55),keyc='#fff4dc',shade='#8d88b0',rim=(.5,.85,.3),rimc='#ffc04a')
    G=k.set(P(root=(0,0,0),yaw=.10,hip=(0,0,-.13),bend=.14,twist=.22,hy=-.14,hp=.08,HL=(.60,-.12,-.42),HR=(-.10,-.46,-.40),kL='fist',kR='fist',fR=(.7,-.5,-.35),FL=(.36,-.14,0),FR=(-.36,.10,0),fyL=.4,fyR=-.4,knL=(.4,-1,0),knR=(-.4,-1,0),wind=(.08,.05,0),glow=0.),.0050)
    cam((.05,-5.2,.55),(.0,0,1.22),31);cambasis();hc=G['halo']
    for i in range(26):a=q.uniform(0,6.28);p_=hc+A([math.cos(a)*q.uniform(.3,.7),-.05,math.sin(a)*q.uniform(.3,.7)]);star4(p_,q.uniform(.008,.022),'gold',a)
    for i in range(14):chunk(A([q.choice((-1,1))*q.uniform(.6,1.4),q.uniform(.2,2.5),q.uniform(.05,1.2)]),q.uniform(.03,.10),q.uniform(0,6),'conc')
for L in'LR':blob(G[L]['sole'][0],G[L]['sole'][1],.20)
blob(G['hip'][0],G['hip'][1],.42,.010)
for y_ in Y.values():y_.flush()
S.cycles.samples=14;shoot(f'/tmp/act_{which}.png')
