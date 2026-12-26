from power import *
which=sys.argv[1];P=rig.pose;r.resolution_x,r.resolution_y,r.resolution_percentage=720,1280,100
RE=Show(rig.RJ,rig.RM,rig.renji);KA=Show(rig.KZ,rig.KZM,rig.kazen);mood('noon');tl(key=(-.44,-.60,.68),keyc='#fffaf0',shade='#b0a4c4',rim=(.6,.7,.3),rimc='#fff0c8');t=1.3
if which=='a':
    G=RE.set(P(root=(-.75,-.75,0),yaw=1.35,hip=(0,0,-.17),bend=.34,twist=-.35,hy=.18,hp=-.18,HL=(.25,-.36,-.10),HR=(-.30,-.10,-.16),kL='fist',kR='fist',FL=(.16,-.36,0),FR=(-.16,.34,0),fpR=.4,knL=(.2,-1,0),knR=(-.2,-1,0),face=9,wind=(-.10,.05,.03),wt=1),.0042)
    H=KA.set(P(root=(.85,1.25,0),yaw=-.85,hip=(0,0,-.05),bend=-.05,twist=.2,hy=-.1,hp=.12,HL=(.30,-.10,-.50),HR=(-.30,-.40,.12),kL='fist',kR='claw',fR=(-.2,-1,.35),nR=(0,-.3,-1),FL=(.22,.08,0),FR=(-.20,-.14,0),face=0,wind=(.16,.12,.05),wt=1),.0042)
    c=A([.10,.95,2.62]);stonehand(c,(-.42,-.12,.90),(-.42,-.86,-.10),6.3,('open','claw',.35),t,False,None)
    for i,(o,d) in enumerate(H['can']):stream(rig.curve3(o,o+d*.55+A([0,.35,.35*(i<2)]),c+A([.42,.25,-.12]),15,.4),np.linspace(.045,.26,15),620,t,i,(.010,.032),.6)
    stream(np.stack([A([.85+1.25*math.cos(a),1.25+.95*math.sin(a),.35+.22*math.sin(a*2)]) for a in np.linspace(-.6,5.4,30)]),.10,620,t,9,(.010,.030),.12)
    cam((-1.45,-5.6,.72),(-.02,.3,1.66),39,2)
    cambasis();HEADS[:]=[G['hc'],H['hc']];charge(G,t,1.);h=G['L']['h'];flare(h+CB[0][:,2]*.1,.22,EM,.9)
    F=[G,H]
if which=='b':
    H=KA.set(P(root=(0,1.0,0),yaw=.05,hip=(0,0,-.03),bend=.02,hp=.02,HL=(.33,-.05,-.52),HR=(-.33,-.05,-.52),kL='open',kR='open',FL=(.18,.02,0),FR=(-.18,-.02,0),face=11,wind=(.05,.18,.10),wt=1),.0042);mood('storm')
    tl(key=(-.1,-.75,.35),keyc='#e6fff4',shade='#5f8f96',rim=(.1,.8,.3),rimc='#7dffcc')
    for x,y,s_ in((-.62,.1,1),(.62,.25,-1)):
        ax=nz(A([.35*s_,.15,1.]))
        for part,V,F_ in rig.cuffgeo(A([x,y,.10]),ax,(-.2*s_,-1,.2),1.6):Y[part].add(V,F_)
    cam((-.35,-4.6,.42),(.0,.5,1.02),36,-3);cambasis();arcs((-.62,.1,.30),(.62,.25,.30),t,3,.020,.20,1,.35)
    for i in range(3):arcs((-.62,.1,.28),(-2.4-.3*i,1.5+2*i,.4+i*1.2),t+i,1,.014,.3,5+i,.12);arcs((.62,.25,.28),(2.4+.2*i,1.2+2*i,.5+i*1.3),t+i,1,.014,.3,9+i,.12)
    F=[H]
for G in F:
    for L in'LR':blob(G[L]['sole'][0],G[L]['sole'][1],.19)
    blob(G['hip'][0]+.1,G['hip'][1]+.1,.40,.010)
for y_ in Y.values():y_.flush()
X.flush();S.cycles.samples=10;S.cycles.transparent_max_bounces=40;shoot(f'/tmp/s_{which}.png')
