# the episode. scene(t) -> who stands where, camera, light; fx runs after the figures are posed
from cosmos import *
TALK=json.load(open(HERE+'/audio/talk.json')) if (json:=__import__('json')) else None
P=rig.pose;mix=rig.mix;DUR=49.0;CUTS=[1.62,2.95,4.32,6.55,8.62,10.68,12.95,14.65,16.52,17.7,19.85,21.35,24.6,26.42,28.32,29.75,31.15,33.05,34.5,35.25,38.93,40.32,41.95,43.12,44.98,48.12]
MOOD.update(cosmos=dict(sky=['#2b3f8f','#22307c','#161f5c','#0d1340','#070a28'],fog='#24347a',cloud='#2a3a86',bg=1.,amb0=(.06,.09,.24),amb1=(.20,.32,.66),sunc=(.06,.16,.30),neonc=(0,0,0),stagec=(.20,1.0,1.3),key2c=(.18,.34,.62)),
 redsky=dict(sky=['#ff6a34','#c42c3a','#6e1c3c','#34122f','#140a1e'],fog='#7a2c3c',cloud='#7c2440',bg=1.,amb0=(.13,.05,.12),amb1=(.42,.18,.28),sunc=(1.15,.36,.16),neonc=(0,0,0),stagec=(0,0,0),key2c=(.40,.15,.20)),
 duel=dict(sky=['#ffb066','#ee7a6a','#94568e','#474088','#1a2058'],fog='#a06a86',cloud='#c06a7a',bg=1.,amb0=(.14,.10,.26),amb1=(.42,.32,.58),sunc=(1.25,.62,.32),neonc=(0,0,0),stagec=(0,0,0),key2c=(.26,.22,.40)),
 stop=dict(sky=['#16306e','#122458','#0c1842','#080f2e','#04081c'],fog='#142a60',cloud='#1a3068',bg=1.,amb0=(.05,.08,.20),amb1=(.18,.30,.56),sunc=(.04,.10,.20),neonc=(0,0,0),stagec=(.3,1.1,1.4),key2c=(.16,.30,.55)),
 gold=dict(sky=['#6a5a8c','#4a4482','#2f3068','#1c1f4c','#0b0d28'],fog='#4c4470',cloud='#4a4274',bg=1.,amb0=(.09,.08,.18),amb1=(.28,.25,.46),sunc=(.30,.24,.40),neonc=(0,0,0),stagec=(1.5,.95,.30),key2c=(.28,.24,.40)))
LT=dict(both=dict(key=(-.5,-.6,.6),keyc='#ffffff',shade='#7d74b8',rim=(.6,.7,.35),rimc='#ff6a5a',aura=(0,0,0)),cyan=dict(key=(-.45,-.6,.62),keyc='#f6fdff',shade='#6f7cc8',rim=(.6,.75,.4),rimc='#5fe8ff',aura=(0,0,0)),under=dict(key=(-.25,-.75,-.10),keyc='#eafcff',shade='#5c66b4',rim=(.6,.7,.45),rimc='#8fdcff',aura=(0,0,0)),
 red=dict(key=(-.5,-.6,.6),keyc='#ffe9e2',shade='#8a5a84',rim=(.65,.7,.3),rimc='#ff5a48',aura=(0,0,0)),dusk=dict(key=(-.6,-.5,.6),keyc='#fff6ea',shade='#8f84bc',rim=(.6,.75,.3),rimc='#ffb27a',aura=(0,0,0)),gold=dict(key=(-.6,-.5,.55),keyc='#f4f0ff',shade='#6c69a6',rim=(.55,.8,.35),rimc='#ffc24a',aura=(0,0,0)),
 stop=dict(key=(-.5,-.5,.6),keyc='#eafaff',shade='#4c5ca4',rim=(.6,.7,.3),rimc='#4fe6ff',aura=(0,0,0)))
SHK=[(0,.12),(1.62,.16),(2.35,.10),(8.10,.20),(9.52,.22),(10.02,.10),(11.02,.10),(11.60,.10),(12.18,.12),(21.76,.12),(25.46,.05),(25.86,.05),(35.70,.16),(39.02,.34),(39.95,.10),(41.20,.34),(42.0,.10),(45.3,.10),(46.1,.08),(47.68,.16)]
def shake(t):a=sum(k*pulse(t,q,6.5) for q,k in SHK)+(.035 if 26.5<t<28.3 else 0);return A([nse(t,1)*a,nse(t,2)*a*.5,nse(t,3)*a]),nse(t,4)*a*8
def talk(t,who,rest,a=4,b=5):
    f=min(int(t*30),len(TALK['env'])-1);e=TALK['env'][f];return rest if TALK['who'][f]!=who or e<.10 else(a if e>.42 else b)
def wnd(t,x,y,z,g=.35):return A([x*(1+g*math.sin(t*9.1)+.5*g*math.sin(t*15.7+1)),y*(1+g*math.sin(t*8.3+2)),z+.05*math.sin(t*11+.5)])
def lp(a,b,u):return A(a,float)*(1-u)+A(b,float)*u
VS=P(HL=(.27,-.05,-.46),HR=(-.27,-.05,-.46),FL=(.14,-.03,0),FR=(-.14,.03,0),eL=(.8,.8,-.2),eR=(-.8,.8,-.2),face=6)
MS=P(HL=(.38,-.07,-.52),HR=(-.38,-.07,-.52),kL='fist',kR='fist',FL=(.19,-.03,0),FR=(-.19,.03,0),eL=(.8,.7,-.2),eR=(-.8,.7,-.2),face=0)
# palm held out in front with something hovering over it / in front of it
PALM_UP=dict(HR=A([-.10,-.36,-.16]),kR='open',fR=A([.20,-.95,.10]),nR=A([.05,.10,1.]));PALM_OUT=dict(HR=A([-.06,-.46,-.02]),kR='open',fR=A([0,-.15,1.]),nR=A([0,-1.,.05]))
MIDP=lambda G:(G['L']['h']+G['R']['h'])/2
ORB=[None]
def scene(t):
    f=int(round(t*30));h2=f//2;V_=M_=B_=None;fs=None;foc=None;roll=0.;fx=lambda *a:None;L=[];md=('calm',None,0);tlx='dusk';S_=dict(split=None)
    if t<1.62:   # ============ S1 two worlds collide: fighters locked in mid-air
        u=t/1.62;pr=.03*math.sin(t*31)+.02*math.sin(t*47);z0=24.
        V_=P(root=(-.70-.03*pr,-.05,z0),yaw=.98,tilt=.24,hip=(0,0,0),bend=.10,twist=.20,HR=(.02,-.475+pr*.3,.02),kR='open',fR=(0,-.2,1.),nR=(0,-1,.05),HL=(.36,.14,-.18),kL='claw',FL=(.16,-.16,.30),FR=(-.14,.36,.16),fpL=.3,fpR=.8,knL=(.2,-1,0),knR=(-.3,-1,0),face=9 if t<1.0 else 2,hp=.02,hy=-.10,wind=wnd(t,-.55,.30,.16),wt=t*30)
        M_=P(root=(.78+.03*pr,.05,z0-.10),yaw=-.98,tilt=.22,bend=.12,twist=-.20,HR=(.0,-.525-pr*.3,.02),kR='fist',fR=(0,-1,.1),HL=(.52,.10,-.22),kL='claw',FL=(.20,.38,.18),FR=(-.22,-.18,.34),fpL=.8,fpR=.3,knL=(.3,-1,0),knR=(-.2,-1,0),face=1 if t<1.0 else 2,hy=.10,wind=wnd(t,.50,.28,.14),wt=t*30)
        cam_=((.22-.5*u,-5.3+.75*eo(t,0,1.5),z0+.30),(-.03,.2,z0+1.24),50);roll=-7+9*u;md=('clash','cosmos',.55);tlx='both'
        floats([(-6.5,16,19+.6*t,.3+.2*t,.4,.2,.8),(7.5,19,18+.8*t,-.4,.3+.2*t,.5,.9),(-2.5,34,15+t,.5,.1,.8+.2*t,1.),(4,40,17+t,.2+.1*t,.6,.1,1.),(-12,34,29+t,.1,.5+.1*t,.4,1.),(13,36,31,.6,.2,.3+.2*t,1.)])
        def fx(GK,GT,GB):
            galaxy((-20,60,44),(.40,-1,-.25),38,t*.35,1.10);redstorm((20,60,44),(-.40,-1,-.25),37,-t*.5,1.05);c=A([.03,-.42,z0+1.36]);p=1+.18*math.sin(t*70)
            glow(c-A([.1,0,0]),.75*p,CY*.6+WH_*.2,.6);glow(c+A([.16,0,0]),.65*p,RD2,.55);flare(c+A([0,-.05,0]),.24*p,WH_*.8+CY*.2,1.2)
            for i in range(10):q=random.Random(h2*17+i);a=q.uniform(0,2*pi);r_=q.uniform(.5,1.7);d=A([math.cos(a),-.1,math.sin(a)]);streak(c+d*.12,c+d*r_,.022,CY if d[0]<0 else RD,1.5)
            for s_,col in((-1,CY),(1,RD)):
                for k in range(3):w_=((t*1.7+k/3)%1);shock(c+A([s_*.05,0,0]),(s_*1.,-.45,.1),.15+2.2*w_,.05*(1-w_)+.006,col,1.1*(1-w_))
            for k in range(3):bolt(A([0,58,30+12*k]),A([(-1)**k*7,58,42+10*k]),h2*5+k,3.,.20,12,3)
            arc(GT['R']['h']+A([0,-.03,.05]),A([0,0,1.]),A([-.7,-.7,0]),.62,-.9,1.5,.055,RD,1.2);sparks(c,34,.0,(t*1.0)%.42,OR*.5+WH_*.4,(0,-.4,.2),1.,(2,7),.42,h2//6,5)
            debris(t,4,16,((-3.6,3.6),(1,8),(z0-2.2,z0+3.4)),(0,-1.4,1.2),'conc',(.05,.20));debris(t,5,12,((-3,3),(-1,5),(z0-1.6,z0+3)),(0,-2.,.8),'ice',(.03,.08));setl('flash',tuple(x*2. for x in(.4,1.,1.3)),(-3,8,24),12)
    elif t<2.95:   # ======== S2 the street, both skies grinding together above it
        s=t-1.62;cam_=((.4+.7*math.sin(s*1.2),-27+15*eo(t,1.62,2.95,2),1.0+.6*s),(0,20,13.5+4*eo(t,1.62,2.6)),66);roll=5*math.cos(s*1.6);md=('clash','cosmos',.35)
        floats([(-9,8,9+7*s,.6*s,.4,.2,.9),(9.5,14,8+8*s,-.5*s,.3,.5,1.),(-4,28,12+6*s,.5*s,.1,.8,1.),(6,30,17+6*s,.2,.6*s,.1,1.),(-13,34,21+5*s,.1,.5*s,.4,1.2),(12,40,20+6*s,.6*s,.2,.3,1.2)])
        def fx(*a):
            galaxy((-19+5*s,52,42),(.38,-1,-.62),46,.6+t*.5,1.1);redstorm((19-5*s,52,42),(-.38,-1,-.62),44,-t*.8,1.05);c=A([0,48,40.]);p=1+.2*math.sin(t*60);glow(c,30*p,CY*.5+WH_*.4,.9);flare(c+A([0,-2,0]),11*p,WH_,1.3)
            for k in range(5):q=random.Random(h2*3+k);bolt(c+A([q.uniform(-3,3),-3,q.uniform(-4,4)]),A([q.uniform(-13,13),q.uniform(18,42),q.uniform(5,18)]),h2*7+k,2.6,.16,13,3)
            for k in range(3):w_=cl((s-.25*k)/1.0);shock(c,(0,-1,-.75),4+58*w_,3.6*(1-w_)+.2,[WH_*.7+CY*.3,CY,RD][k],1.3*(1-w_)) if 0<w_<1 else None
            debris(s,7,44,((-8,8),(-20,30),(.4,9)),(0,-3.,5.),'conc',(.08,.42),3.);debris(s,8,30,((-6,6),(-24,10),(1,9)),(0,-9.,1.),'ice',(.04,.12),5.);motes(t,(0,-6,5),60,(7,20,5),[CY,RD,OR,WH_],.05,1.2);setl('stage',tuple(x*(1+.5*nse(t,2)) for x in(.7,.8,1.2)),(0,10,14),20)
    elif t<4.32:   # ======== S3 he opens his hands
        s=t-2.95;u=sm(t,3.35,4.15);V_=P_(VS,root=(0,-2,0),hip=(0,0,-.03),HL=lp((.055,-.30,-.24),(.36,-.30,-.20),u),HR=lp((-.055,-.30,-.28),(-.36,-.30,-.20),u),kL='open',kR='open',fL=lp((-.5,-.75,.1),(.35,-.85,.25),u),fR=lp((.5,-.75,-.1),(-.35,-.85,.25),u),nL=lp((0,.1,-1),(-.35,.0,1),u),nR=lp((0,.1,1),(.35,.0,1),u),eL=(.9,.5,-.6),eR=(-.9,.5,-.6),face=6 if t<3.55 else 0,hp=.12-.14*u,bend=.10-.10*u,wind=wnd(t,.05+.12*u,.18,.22+.40*u),wt=t*30)
        cam_=((.55-.42*sm(t,2.95,4.3),-5.35+.65*sm(t,2.95,4.3),.92),(0,-2,1.20),40);roll=-3+3*u;fs=2.4;md=('clash','cosmos',.5+.5*u);tlx='cyan'
        def fx(GK,*a):
            c=MIDP(GK)+A([0,-.03,.03]);r_=.05+.27*u**1.5;galaxy(c,(0,-.62,.78),r_*1.45,t*3.2,1.15);glow(c+A([0,-.05,0]),.28+.30*u,CY,.42);flare(c+A([0,-.10,0]),.055+.03*u,WH_,1.1)
            for L_ in'LR':shock(GK[L_]['h']+A([0,0,.03]),(0,0,1.),.10+.04*math.sin(t*20),.02,CY,1.)
            for i in range(9):q=random.Random(i);ph=(t*1.3+q.random())%1;a_=q.uniform(0,6.28)+ph*2.4;R_=1.35*(1-ph)+.1;p=c+A([R_*math.cos(a_),R_*.5*math.sin(a_),.6*(1-ph)*q.uniform(-1,1)]);p2=c+A([(R_+.16)*math.cos(a_-.22),(R_+.16)*.5*math.sin(a_-.22),.6*(1-ph)*q.uniform(-1,1)*1.05]);streak(p,p2,.012,CY,1.2*ph)
            motes(t,(0,-2,1.3),46,(1.5,1.2,1.4),[CY,WH_,CB_],.014,1.6);setl('stage',tuple(x*(.4+1.2*u) for x in(.2,.9,1.2)),(0,-2.6,1.4),3.5);shock(A([0,-2,.03]),(0,0,1.),.4+1.8*((t*1.2)%1),.05,CY,.9*(1-(t*1.2)%1))
    elif t<6.55:   # ======== S4 the galaxy swallows the sky
        s=t-4.32;u=eo(t,4.40,5.75,3);up_=back(t,4.32,4.72,1.4);V_=P_(VS,root=(0,-2,0),yaw=pi-.10,HL=lp((.34,-.24,.0),(.44,-.12,.30),up_),HR=lp((-.34,-.24,.0),(-.44,-.12,.30),up_),kL='open',kR='open',fL=(.45,-.2,.85),fR=(-.45,-.2,.85),nL=(-.3,-.8,.4),nR=(.3,-.8,.4),FL=(.20,-.05,0),FR=(-.20,.05,0),hp=-.30*up_,bend=-.10*up_,face=0,wind=wnd(t,.10,-.10-.30*(1-u),.35*(1-.5*u)+.05),wt=t*30)
        cam_=((.95-.55*sm(t,4.32,6.5),-6.1-1.2*sm(t,4.32,6.5),.42+.25*s*.4),(0,2,3.3+2.4*sm(t,4.35,5.3)),64);roll=-4+5*sm(t,4.32,6.5);md=('cosmos',None,0);tlx='cyan'
        def fx(GK,*a):
            c0=MIDP(GK)+A([0,.2,.25]);R=.35+100*u**1.6;c=c0*(1-u)+A([0,74,82.])*u;galaxy(c,lp((0,-.9,.4),(0,-.80,-.62),min(1,u*1.3)),R,.9+t*.42,1.15);glow(c,R*.8+.4,CB_*.7+CY*.3,.4*sm(u,.35,.8))
            for k in range(3):w_=cl((s-.10-.16*k)/1.1);(shock(c0,(0,-.35,1.),2.5+34*w_**1.4,.30*(1-w_)*w_+.02,CY if k%2 else WH_*.6+CY*.4,1.5*(1-w_)) if 0<w_<1 else None)
            if s<.9:streak(c0,c0*(1-u)+A([0,60,64.])*u,.07+.55*u,CY,1.3*(1-s/.9));flare(c0,.25+.7*s,WH_,1.5*(1-s/.9))
            motes(t,(0,4,5),90,(7,12,5),[CY,WH_,VI_*1.3,WH_],.045,.9);setl('stage',tuple(x*(1.6-.5*u) for x in(.25,.9,1.25)),(0,2+6*u,3+9*u),6+16*u)
            for i in range(16):q=random.Random(i+40);ph=(t*.55+q.random())%1;x=q.uniform(-7,7);y=q.uniform(2,30);streak((x,y,.2+13*ph),(x*.97,y,1.4+13*ph),.028,CY if i%2 else WH_*.8,.9*math.sin(pi*ph))
    elif t<8.62:   # ======== S5 Morvath laughs, winds up, cuts once
        lg=sm(t,6.55,6.9)*(1-sm(t,7.45,7.7));ha=.03*math.sin(t*26)*lg
        L0=P_(MS,root=(0,3,0),hp=-.30-ha,hy=.10,bend=-.10+ha,hip=(0,0,-.02+ha*.4),HL=(.46,-.16,-.36),HR=(-.46,-.16,-.36),kL='claw',kR='claw',fL=(.4,-.6,-.4),fR=(-.4,-.6,-.4),FL=(.26,-.04,0),FR=(-.26,.04,0),face=1);W0=P_(L0,hp=.06,hy=.50,bend=.22,twist=-.85,hip=(-.05,0,-.20),HR=(-.36,.20,-.28),fR=(-.5,.5,-.6),HL=(.30,-.46,.08),FL=(.40,-.24,0),FR=(-.36,.22,0),fyL=.4,fyR=-.7,kR='fist',face=2)
        SW=P_(L0,hp=-.08,hy=-.30,bend=-.04,twist=.80,hip=(.08,-.04,-.10),HR=(.06,-.36,.29),fR=(.6,-.3,.75),HL=(.42,.22,-.30),FL=(.44,-.20,0),FR=(-.38,.22,0),fyL=.4,fyR=-.6,kR='fist',face=1);M_=pk(t,[(6.55,L0),(7.50,L0),(7.92,W0,'o'),(8.02,P_(W0,twist=-.95),'s'),(8.14,SW,'i'),(8.62,P_(SW,twist=.92,HR=(.08,-.34,.31)),'o')]);M_['wind']=wnd(t,.16+(.6*pulse(t,8.08,3)),.14,.10);M_['wt']=t*30
        cam_=(kf(t,[(6.55,(-.55,-.15,.95)),(7.5,(-.25,.35,1.15)),(7.98,(.15,-.9,.62)),(8.62,(.30,-1.5,.55),'o')]),kf(t,[(6.55,(0,3,1.74)),(7.5,(0,3,1.80)),(7.98,(0,3,1.22)),(8.62,(.1,3,1.75),'o')]),kf(t,[(6.55,38),(7.5,34),(7.98,44),(8.62,54,'o')]));roll=kf(t,[(6.55,4),(7.5,-2),(7.98,-6),(8.2,9,'o')]);md=('cosmos','redsky',.35+.3*sm(t,7.5,8.1));tlx='red';fs=2.8 if t<7.6 else None
        def fx(GK,GT,GB):
            galaxy((0,80,72),(0,-.80,-.60),84,2.9+t*.12,.8);k_=sm(t,7.55,8.0);h=GT['R']['h']
            if t<8.12:
                glow(h,.35+.5*k_,RD2,.5+.8*k_)
                for i in range(int(7*k_)):q=random.Random(h2*5+i);a=q.uniform(0,6.28);d=A([math.cos(a),q.uniform(-.6,.2),math.sin(a)]);streak(h+d*.8*(1-(t*3+i*.2)%1),h+d*.9*(1-(t*3+i*.2)%1)+d*.2,.014,RD,1.5)
                arc(h,A([1.,0,0]),A([0,-.3,1.]),.20+.04*math.sin(t*50),t*20,t*20+4.4,.018,RD,1.+k_)
            if t>8.03:
                w_=cl((t-8.04)/.22);c=A([0,2.35,1.55]);x=nz(A([.86,-.12,.50]));y=nz(A([.45,-.75,-.55]));arc(c,x,y,1.05+.35*w_,-2.6+.6*w_,-2.6+.6*w_+2.9*min(1,w_*1.4),.13*(1-.55*sm(t,8.25,8.6)),RD,1.5*(1-sm(t,8.35,8.62)))
                g=t-8.10
                if g>0:c2=c+A([.1,-1.2*g*2,3.2*g]);arc(c2,nz(A([1.,-.1,.42])),nz(A([-.30,-.45,.8])),1.4+9*g,.15,2.75,.16+.5*g,RD,1.5);glow(c2,2+4*g,RD2,.8*(1-g*1.2));shock(A([0,3,.04]),(0,0,1.),.5+7*g,.35*(1-g),RD,1.4*(1-g*1.6))
                debris(max(0,g),21,20,((-1.6,1.6),(1.6,3.6),(.05,.3)),(0,-3,4.5),'conc',(.04,.14),4.,9.)
            motes(t,(0,2,1.8),40,(2.2,2,1.8),[RD,OR,CY],.018,1.2);setl('flash',tuple(x*3.*pulse(t,8.08,4) for x in(1.4,.3,.25)),(0,1,2.),6)
    elif t<10.68:   # ======== S6 the cut climbs the sky and the galaxy comes apart
        s=t-8.62;CN=(0,-.80,-.62);CP=A([-3,74,92.]);cu=.62;hit=9.42;op=9.52
        M_=P_(MS,root=(0,-3.2,0),yaw=pi+.12,twist=.60,HR=(.05,-.36,.30),fR=(.4,-.3,.8),HL=(.44,.12,-.34),FL=(.36,-.14,0),FR=(-.34,.16,0),hp=-.30,hy=.1,bend=-.06,face=0,wind=wnd(t,.22+.3*pulse(t,op,2),-.12-.5*pulse(t,op,2.5),.06),wt=t*30)
        cam_=((-1.1+.5*s*.6,-9.0-.6*s,.62),(0,8,kf(t,[(8.62,5.2),(9.3,10.2,'o'),(10.68,10.6)])),66);roll=kf(t,[(8.62,-3),(9.5,2),(10.68,4)]);md=('cosmos','redsky',.25+.75*sm(t,op,10.35));tlx='red'
        def fx(GK,GT,GB):
            g=eo(t,op,10.7,2.2);fl=ei(t,9.75,10.9,1.7);frz=.30*pulse(t,hit,9);galaxy(CP,CN,98,3.35,1.12*(1-.45*sm(t,9.9,10.7))+frz*2,.26*g+.02*(t>hit),fl*.95,cut=cu);d=cutline(CP,CN,cu)
            if t<hit+.05:
                w_=ei(t,8.55,hit,1.5);c=lp((0,-1,2.5),CP,w_);arc(c,nz(A([1.,0,0])*.8+d*-.35),nz(A([0,-.35,1.])),2.6+58*w_,.25,2.9,.55+6.5*w_,RD,1.6);glow(c+A([0,0,2+20*w_]),5+34*w_,RD2,.45);[streak(lp((q,-2,1.),CP,max(0,w_-.12))+A([0,0,3]),lp((q*4,0,2.),CP,w_),.12+.5*w_,OR,.9) for q in(-1.2,.4,1.5)]
            if t>hit-.02:
                k_=pulse(t,hit,2.2);L_=135*eo(t,hit-.02,hit+.12);X.ribbon(np.linspace(CP-d*L_,CP+d*L_,24)-A([0,3,0]),(2.1+9*g)*np.sin(np.linspace(.03,pi-.03,24))**.5+.01,RD2,2.*k_+.35*(1-g),CB[0][:,2]);X.ribbon(np.linspace(CP-d*L_,CP+d*L_,24)-A([0,3.5,0]),(1.0+1.5*g)*np.sin(np.linspace(.03,pi-.03,24))**.5+.01,WH_,2.6*k_,CB[0][:,2]);glow(CP-A([0,4,0]),52*(1+g),RD2,.40*k_);w_=cl((t-op)/1.0);shock(CP-A([0,2,0]),CN,5+120*w_,7*(1-w_)+.1,OR*.6+WH_*.4,1.4*(1-w_)) if w_<1 else None
            if t>op:
                s_=t-op
                for i in range(130):   # the sky rains light
                    q=random.Random(i+300);t0=q.uniform(0,.75);a=s_-t0
                    if a<0:continue
                    p=A([q.uniform(-26,26),q.uniform(2,44),q.uniform(17,38)])+A([q.uniform(-2,2),-3,-6])*a-A([0,0,7*a*a]);(streak(p,p+A([0,.5,1.6+1.2*a]),.05,[CY,WH_,VI_*1.4][i%3],1.3,False),spark(p,.30*q.uniform(.5,1.4),[CY,WH_][i%2],1.5,q.random()*3)) if p[2]>.3 else None
                debris(s_,31,26,((-9,9),(-3,20),(9,20)),(0,-2,-3),'ice',(.06,.26),4.,5.)
            motes(t,(0,-3,3),40,(4,4,3),[RD,OR],.03,1.);setl('stage',lp((.2,.8,1.1),(1.2,.25,.2),sm(t,9.4,10.0))*(1+2*pulse(t,op,3)),(0,6,14),22)
    elif t<12.95:   # ======== S7 red blades tear across his jacket
        HT=(11.02,11.60,12.18);s=t-10.68;kn=sum(eo(t,h,h+.30)*.30 for h in HT);b=sum(pulse(t,h,7)*(-1)**i for i,h in enumerate(HT));sc=max([0]+[(i+1.2)/3 for i,h in enumerate(HT) if t>=h])
        V_=P_(VS,root=(0,kn,0),yaw=.10,hip=(.02*b,.03,-.17),bend=.24,side=.10*b,twist=.20*b,HL=(-.05,-.30,.02),HR=(.05,-.33,-.08),kL='fist',kR='fist',fL=(-.6,-.1,.75),fR=(.6,-.1,.75),eL=(.9,-.1,-.6),eR=(-.9,-.1,-.6),FL=(.24,-.20,0),FR=(-.22,.20,0),fyL=.3,fyR=-.6,hp=.10+.10*abs(b),hr=.10*b,face=3 if any(h<=t<h+.16 for h in HT) else 2,scf=sc,wind=wnd(t,.22,.40,.12),wt=t*30)
        a=-.55+1.05*sm(t,10.68,12.95);cam_=((3.3*math.sin(a),kn*.7-3.3*math.cos(a),1.0),(0,kn*.8,1.18),37);roll=4*math.sin(s*2.2);md=('redsky',None,0);tlx='red'
        def fx(GK,*q_):
            c=GK['ch']+A([0,-.30,-.10])
            for i,h in enumerate(HT):
                g=t-h+.10
                if 0<g<.55:
                    u=cl(g/.20);sg=(-1)**i;x=nz(A([sg*1.,-.05,[.55,-.45,.30][i]]));y=nz(A([-.35*sg*[.55,-.45,.30][i],-.6,1.]));arc(c+A([-sg*.45,-.15,-.10]),x,y,1.35,-1.6+2.2*u-.9,-1.6+2.2*u+.8,.085*(1-cl((g-.2)/.35)),RD,1.8);arc(c+A([-sg*.2,.5,.3]),x,y,2.1,-1.8+2.2*u-.7,-1.8+2.2*u+.8,.06*(1-cl((g-.2)/.35)),RD,1.2)
                sparks(c+A([0,0,.05-.1*i]),26,h,t,CY,(sg_:=.6*(-1)**i,-.7,.3),.6,(2,7),.45,i+3,5.,.011)
                if h<=t<h+.12:flare(c+A([.16*(-1)**i,-.05,-.12]),.17,WH_,1.5*(1-(t-h)/.12))
                smoke_(A([0,kn+.1,.05]),t,h,6,.8,.09)
            for i in range(26):   # storm of cuts whistling past
                q=random.Random(i+int(t*2.2+i*.37)*53);ph=(t*2.2+i*.37)%1;z=q.uniform(.2,2.8);x0=q.uniform(-3.4,3.4);y=q.uniform(.9,5);d=nz(A([q.choice((-1,1)),q.uniform(-.3,.1),q.uniform(-.7,-.2)]));p=A([x0,y,z+1.2])+d*(ph-.5)*5;arc(p,d,nz(np.cross(d,A([0,1.,.1]))),.8,-.9,.9,.030,RD,1.1*math.sin(pi*ph),16)
            [shock(GK['ch']+A([0,0,-.1]),(.3,-1,.1),  .25+1.9*cl((t-h)/.4),.035*(1-cl((t-h)/.4))+.002,CY,1.1*(1-cl((t-h)/.4))) for h in HT if 0<t-h<.4];motes(t,(0,1,1.4),40,(2.4,2,1.6),[RD,OR],.020,1.4);debris(s*1.,41,16,((-2.6,2.6),(.6,4),(.1,2.8)),(.5,-.5,.8),'conc',(.03,.13),3.)
    elif t<14.65:   # ======== S8 Morvath walks out of the smoke
        s=t-12.95;ph=s*pi*1.25;st=math.sin(ph);y=4.2-1.05*s;M_=P_(MS,root=(0,y,0),hip=(.05*st,0,-.03-.04*abs(math.cos(ph))),hroll=-.05*st,twist=.14*st,side=.04*st,HL=(.42,.10*st-.06,-.50),HR=(-.42,-.10*st-.06,-.50),kL='fist',kR='claw',fR=(-.1,-.35,-.9),FL=(.15,-.34*math.cos(ph),.13*max(0,math.sin(ph))),FR=(-.15,.34*math.cos(ph),.13*max(0,-math.sin(ph))),fpL=-.25*max(0,math.sin(ph)),fpR=-.25*max(0,-math.sin(ph)),hp=.10,face=0 if t<14.05 else 8,wind=wnd(t,.22,.20,.05),wt=t*30)
        cam_=((-.75+.25*s,-.75-.1*s,.34),(.05,y,1.42),48);roll=-3+1.6*s;md=('redsky',None,0);tlx='red'
        def fx(GK,GT,GB):
            redstorm((0,48,34),(0,-1,-.45),44,-t*.18,.80);c=GT['ch']
            for i in range(3):a0=t*(3.2+.5*i)*(1 if i%2 else -1)+i*2.1;arc(c+A([0,0,-.28+.26*i]),A([1.,0,.12*(-1)**i]),A([0,1.,.10]),.62+.06*i,a0,a0+2.5,.028,RD,1.25)
            for i in range(26):q=random.Random(i);a=q.uniform(0,6.28);ball(A([q.uniform(-4.5,4.5),y+2.4+q.uniform(0,4),.25+.5*q.random()+.12*math.sin(t+i)]),q.uniform(.3,.7),'smoke',id=i)
            for k in range(3):t0=12.95+(k+.5)/1.25;smoke_(A([(-1)**k*.15,4.2-1.05*(t0-12.95)-.2,.03]),t,t0,6,.55,.07);debris(max(0,t-t0),50+k,6 if t>t0 else 0,((-.4,.4),(3.6-1.05*(t0-12.95),4.2-1.05*(t0-12.95)),(.03,.06)),(0,-.4,1.8),'conc',(.02,.05),4.,9.)
            motes(t,(0,1.6,1.4),70,(2.6,2.4,1.5),[RD,OR,RD2],.020,1.3)
    elif t<17.7:   # ======== S9 "Bigger just means easier to hit."
        b_=t>=16.52;s=t-14.65;nod=.05*math.sin(s*4.2);lean=sm(t,16.5,16.9);M_=P_(MS,root=(0,2.4,0),yaw=.10+.22*b_,hp=.10+nod+.06*lean,hr=.07*math.sin(s*2.1)+.10*lean,hy=.05*math.sin(s*1.7),bend=.06+.16*lean,twist=.08*math.sin(s*1.9),HL=(.40,-.10,-.50),HR=kf(t,[(14.65,(-.42,-.10,-.46)),(15.3,(-.40,-.34,-.16)),(16.3,(-.38,-.36,-.14)),(16.8,(-.40,-.10,-.50))]),kR='claw',fR=(-.15,-.55,.65) if 15.0<t<16.4 else (-.1,-.3,-.9),nR=(.5,-.1,.6),face=talk(t,'M',8 if (15.98<t<16.6 or t>17.45) else 0),wind=wnd(t,.18,.14,.03),wt=t*30)
        cam_=((-.42+.22*s,.62+.10*s,1.40),(.02,2.4,1.86),33) if not b_ else ((.66-.20*(t-16.52),.72-.10*(t-16.52),1.62),(0,2.4,1.82),31);roll=-4+1.5*s if not b_ else 5;fs=2.2;md=('redsky',None,0);tlx='red'
        def fx(GK,GT,GB):
            redstorm((0,48,34),(0,-1,-.30),44,-t*.18,.9);h=GT['R']['h']
            if 14.9<t<16.6:k_=sm(t,14.95,15.3)*(1-sm(t,16.35,16.55));arc(h+A([0,-.05,.12]),A([1.,0,0]),A([0,-.35,1.]),.13,t*14,t*14+4.6,.016,RD,1.4*k_);glow(h+A([0,-.05,.12]),.38,RD2,.8*k_);spark(h+A([0,-.08,.12]),.12*k_,OR*.4+WH_*.6,1.6,t*6)
            for i in range(2 if not b_ else 0):a0=t*(2.6+.5*i)*(1 if i%2 else -1)+i*2.4;arc(GT['ch']+A([0,0,-.10-.17*i]),A([1.,0,.14*(-1)**i]),A([0,1.,.12]),.66,a0,a0+2.3,.024,RD,1.1)
            motes(t,(0,1.9,1.8),50,(1.5,1.4,.9),[RD,OR,RD2],.012,1.1)
    elif t<21.35:   # ======== S10/S11 dust off, smirk, answer
        b_=t>=19.85;s=t-17.7;R0=P_(VS,root=(0,0,0),scf=1.,yaw=-.10,hp=.12,hy=.12,face=11,hip=(.02,0,-.02),HR=(-.20,-.12,-.40));R1=P_(R0,HR=(-.115,-.175,-.055),kR='open',fR=(.80,-.05,.45),nR=(.15,.95,.05),eR=(-1,.0,-1.),hp=.10,hy=.16,hr=-.08,face=6);R2=P_(R1,HR=(-.31,-.24,-.05),fR=(-.45,-.35,.80),nR=(.4,-.6,.2),hy=.02,hr=.05,face=0);R3=P_(R0,HR=(-.26,-.08,-.44),hy=-.08,hr=.09,hp=-.03,face=0,hip=(.03,0,-.02),side=.04)
        V_=pk(t,[(17.7,R0),(18.05,R0),(18.32,R1,'o'),(18.52,P_(R1,HR=(-.135,-.180,-.065))),(18.64,R2,'i'),(18.80,P_(R1,HR=(-.12,-.175,-.05),hy=.14)),(18.94,P_(R2,HR=(-.34,-.23,-.03)),'i'),(19.15,R2),(19.55,R3,'s'),(25,R3)]);V_['wind']=wnd(t,.10,.08,.02);V_['wt']=t*30
        if 17.7<=t<18.0:V_['face']=11 if t<17.85 else 10
        if b_:V_.update(hr=.09+.04*math.sin(t*5),hp=-.04+.03*math.sin(t*7),hy=-.10+.05*math.sin(t*3.1),face=talk(t,'V',8 if t>20.98 else 0))
        cam_=((.30-.16*s,-2.55+.20*s,1.42),(-.01,0,1.44),30) if not b_ else ((-.30+.10*(t-19.85),-1.62+.16*(t-19.85),1.53),(0,0,1.555),25);roll=3-1.2*s if not b_ else -5+1.5*(t-19.85);fs=2.;md=('redsky','cosmos',.15+.35*sm(t,19.3,21.2));tlx='red' if t<19.35 else 'cyan'
        def fx(GK,*a):
            redstorm((6,48,30),(0,-1,-.30),40,-t*.18,.75)
            for t0 in(18.60,18.92):
                g=t-t0
                if 0<g<.7:
                    for i in range(9):q=random.Random(i+int(t0*10));p=GK['ch']+A([-.12,-.19,-.03])+A([-.55*g*q.uniform(.4,1.2),-.25*g*q.random(),.22*g*q.uniform(-.3,1.2)]);ball(p,.030*q.uniform(.6,1.4)*math.sin(pi*min(1,g/.7+.12)),'smokel',id=i)
            e=GK['hc']+GK['HM']@A([.048,-.095,-.0]);spark(e+nz(CB[1]-e)*.05,.085*math.sin(pi*cl((t-20.96)/.34)),CY*.4+WH_*.6,2.2,t*2);glow(e+nz(CB[1]-e)*.05,.10*math.sin(pi*cl((t-20.96)/.34)),CY,1.);motes(t,(0,.2,1.5),40,(1.2,1.2,.7),[OR,RD,CY] if t<19.4 else [CY,WH_,CY],.010,.9)
    elif t<24.6:   # ======== S12 clap: the whole galaxy, crushed into his palm
        c1=21.76;A0=P_(VS,root=(0,-4,0),scf=1.,face=0,HL=(.40,-.10,.05),HR=(-.40,-.10,.05),kL='open',kR='open',fL=(.4,-.5,.7),fR=(-.4,-.5,.7),nL=(-.9,-.3,0),nR=(.9,-.3,0));A1=P_(A0,HL=(.030,-.34,-.02),HR=(-.030,-.34,-.02),fL=(0,-.7,.72),fR=(0,-.7,.72),nL=(-1,0,0),nR=(1,0,0),bend=.12,hip=(0,0,-.10),face=6,FL=(.22,-.10,0),FR=(-.22,.08,0))
        A2=P_(A1,HL=(.44,-.18,.22),HR=(-.44,-.18,.22),fL=(.1,-.3,.95),fR=(-.1,-.3,.95),nL=(-1,-.2,.1),nR=(1,-.2,.1),bend=-.02,face=2,hp=-.16);A3=P_(A2,HL=(.17,-.34,.06),HR=(-.17,-.34,.00),fL=(-.1,-.6,.8),fR=(.1,-.6,.8),bend=.14,hip=(0,0,-.14),hp=.04,face=2);A4=P_(VS,root=(0,-4,0),scf=1.,**PALM_UP,HL=(.30,-.10,-.42),hp=.06,hy=-.08,hr=.05,face=0,hip=(.02,0,-.02))
        V_=pk(t,[(21.35,A0),(21.62,P_(A0,HL=(.44,-.06,.08),HR=(-.44,-.06,.08))),(c1,A1,'i'),(21.95,P_(A1,hip=(0,0,-.12))),(22.25,A2,'o'),(23.55,A3,'s'),(23.85,P_(A3,HL=(.10,-.36,.03),HR=(-.10,-.36,-.06)),'i'),(24.2,A4,'o'),(25,A4)]);tr=.012*sm(t,22.3,23.7)*(t<23.9);V_['HL']=V_['HL']+A([tr*nse(t,1),0,tr*nse(t,2)]);V_['HR']=V_['HR']+A([tr*nse(t,3),0,tr*nse(t,5)]);V_['wind']=wnd(t,.05,.10+.5*pulse(t,c1,3)-.35*sm(t,22.4,23.3)*(t<23.95)+.6*pulse(t,23.95,4),.10+.25*sm(t,22.2,23.4)*(t<23.95)+.3*pulse(t,23.95,4));V_['wt']=t*30
        u=cl((t-22.05)/1.88);sh=u*u*(3-2*u);cam_=(kf(t,[(21.35,(.5,-7.0,.95)),(c1,(.2,-6.7,.85)),(22.2,(0,-9.4,.62),'o'),(23.2,(0,-8.6,.8)),(24.0,(-.12,-6.15,1.22)),(24.6,(-.20,-5.85,1.26))]),kf(t,[(21.35,(0,-4,1.3)),(c1,(0,-4,1.28)),(22.2,(0,6,9.6),'o'),(23.1,(0,2,4.6)),(23.9,(0,-4,1.36)),(24.6,(0,-4,1.36))]),kf(t,[(21.35,36),(c1,36),(22.2,66,'o'),(23.1,60),(24.0,33),(24.6,31)]));roll=kf(t,[(21.35,2),(22.2,-4,'o'),(23.9,5),(24.6,2)]);md=('redsky','cosmos',.5+.5*sm(t,c1,22.1));tlx='cyan'
        def fx(GK,*a):
            hm=MIDP(GK) if t<23.98 else GK['R']['h']+A([0,-.03,.10]);R0_,R1_=98.,.088
            if t>=c1:
                R=math.exp(math.log(R0_)*(1-sh)+math.log(R1_)*sh);far=A([0,74,88.]);w_=1-(R/R0_)**.62;c=far*(1-w_)+hm*w_;re=eo(t,c1,22.1)
                if t<23.93:
                    galaxy(c,lp((0,-.80,-.62),(0,-.95,.35),sm(t,22.8,23.7)),R*(.75+.25*re),4+3.2*(t-c1)+16*sh**2.2,1.15+1.2*pulse(t,c1,4)+.6*sh);glow(c,R*1.1+.25*sh,CB_*.6+CY*.4,.45+.3*sh)
                    if .08<sh<.985:
                        for i in range(46):   # everything is dragged in
                            q=random.Random(i+70);ph=(t*(1.1+.8*sh)+q.random())%1;a_=q.uniform(0,6.28);R_=(R*1.5+3.2)*(1-ph)**1.3+.12;d=A([math.cos(a_+ph*1.8),q.uniform(-.25,.5),math.sin(a_+ph*1.8)]);p=c+d*R_;(streak(p,p+d*(.10*R_+.12)+A([-d[2],0,d[0]])*.08*R_,.010+.012*R_,[CY,WH_,CB_][i%3],1.2*math.sin(pi*ph)) if (CB[1]-p)@CB[0][:,2]>.6 and p[2]>0 else None)
                        for k in range(3):w2=1-((t*1.9+k/3)%1);shock(c,(0,-1,.2),(R*1.3+1.6)*w2+.1,.03+.05*R*w2*.4,CY,.9*(1-w2))
                else:orb(hm,.088*back(t,23.93,24.12,2.2),t,1.1)
                shock(A([0,-4,.03]),(0,0,1.),.3+15*eo(t,c1,22.5),.9*(1-eo(t,c1,22.5))+.01,CY*.6+WH_*.4,1.4*(1-eo(t,c1,22.5)));flare(MIDP(GK)+A([0,-.1,0]),.5,WH_,1.8*pulse(t,c1,7))
                if t>23.90:g=cl((t-23.93)/.6);shock(hm,(0,-1,.1),.1+3.*g,.18*(1-g)+.005,CY*.4+WH_*.6,1.8*(1-g));flare(hm+A([0,-.12,0]),.55,WH_,1.9*pulse(t,23.93,6));sparks(hm,40,23.93,t,CY,(0,-.2,.6),1.,(1.5,6),.6,5,3.,.010)
                debris(max(0,t-22.3),61,26,((-4,4),(-3,8),(.1,1.2)),(0,-.6,2.2),'conc',(.04,.16),2.5);debris(max(0,t-22.0),62,14,((-3,3),(-3,6),(1,4)),(0,-1,1.),'ice',(.03,.09),3.)
            motes(t,(0,-3,2),50,(2.4,2.4,2),[CY,WH_,CB_],.016,1.2);setl('stage',tuple(x*(.6+1.3*sh) for x in(.25,.9,1.25)),(0,-4.8,1.4+8*(1-sh)),3+14*(1-sh))
        floats([(-9,14,7,.3*(t-21),.4,.2,.8),(9,17,9,-.2*(t-21),.3,.5,.8),(-5,30,12,.5,.15*(t-21),.8,1.),(7,33,15,.2,.2*(t-21),.1,1.)] if 21.8<t<23.5 else [])
    elif t<26.42:   # ======== S13 tiny. unbreakable.
        s=t-24.6;V_=P_(VS,root=(0,0,0),scf=1.,**PALM_UP,HL=(.27,-.05,-.46),hp=.10,hy=-.06,face=0 if t<25.44 else 8,wind=wnd(t,.10,.08,.05),wt=t*30);a=-.75+1.15*sm(t,24.6,26.42);o=A([-.10,-.40,1.345]);R_=1.02-.20*sm(t,24.6,25.4);cam_=((o[0]+R_*math.sin(a),o[1]-R_*math.cos(a),o[2]+.10),(o[0]+.03,o[1]+.05,o[2]+.055),34);roll=-6+8*sm(t,24.6,26.42);fs=2.6;foc=R_;md=('cosmos',None,0);tlx='cyan'
        def fx(GK,*a_):
            hm=GK['R']['h']+A([0,-.035,.125]);orb(hm,.096,t,1.15);q0=(25.46,25.86)
            for i,h in enumerate(q0):
                g=t-h;sg=(-1)**i
                if -.12<g<.0:u=cl((g+.12)/.12);p=hm+A([sg*(2.2*(1-u)+.12),.25*(1-u),(.9-.5*i)*(1-u)+.02]);arc(p,A([-sg*1.,0,0]),A([0,-.2,1.]),.24,-.95,.95,.030,RD,1.8,20);streak(p+A([sg*.7,.06,.2]),p,.03,RD,1.2)
                if 0<=g<.5:flare(hm+A([sg*.10,-.06,.02]),.17,OR*.3+WH_*.7,2.*pulse(t,h,9));shock(hm+A([sg*.1,-.02,0]),(sg*1.,-.6,.1),.06+1.1*g,.05*(1-2*g)+.002,CY,1.8*(1-2*g));[arc(hm+A([sg*.12,0,0])+nz(A([sg*1.,-.3,k]))*(2.2*g),nz(A([sg*1.,-.3,k])),A([0,-.4,1.]),.12,-.9,.9,.014,RD,1.4*(1-2*g),14) for k in(.7,-.2)]
                sparks(hm+A([sg*.1,-.04,.02]),36,h,t,OR*.6+GO*.5,(sg*.9,-.5,.4),.55,(1.,4.5),.5,i+11,4.,.006)
            motes(t,(-.1,-.2,1.35),40,(.7,.7,.45),[CY,WH_,CB_],.006,.8);setl('stage',(.4,1.3,1.7),tuple(hm),1.6)
    elif t<28.32:   # ======== S14 a hundred hits
        s=t-26.42;y0=0.;V_=P_(VS,root=(-.70,y0,0),yaw=1.12,scf=1.,**PALM_OUT,HL=(.26,-.03,-.44),FL=(.18,-.10,0),FR=(-.16,.14,0),fyL=.2,fyR=-.5,face=0 if t<27.5 else 7 if t<27.62 else 0,hy=-.42,hp=.02,hip=(0,0,-.03),wind=wnd(t,-.45,.12,.10),wt=t*30);ph=s*5.4;n_=int(ph);v=ph-n_;R_=n_%2==0;w0=sm(v,0,.52)*(1-sm(v,.58,1.));reach=(-.02,-.60,.05)
        pull=(-.40,.12,.12);hR=lp(pull,reach,w0) if R_ else A(pull);hL=lp((.40,.12,.12),(.02,-.60,.05),w0) if not R_ else A((.40,.12,.12));M_=P_(MS,root=(.80,.08,0),yaw=-1.12,hip=(0,0,-.16),bend=.24,twist=(-.45+.95*w0) if R_ else (.45-.95*w0),HR=hR,HL=hL,kL='fist',kR='fist',FL=(.24,-.30,0),FR=(-.24,.26,0),fyL=.3,fyR=-.7,hy=.45,hp=-.04,face=2 if (n_//3)%2 else 1,wind=wnd(t,.30,.10,.06),wt=t*30)
        a=-.50+1.0*sm(t,26.42,28.32);R1=4.7-.5*s*.6;cam_=((R1*math.sin(a),-R1*math.cos(a),1.05),(.05,0,1.18),46);roll=6*math.sin(s*1.9-1);md=('cosmos','redsky',.45);tlx='both'
        def fx(GK,GT,GB):
            o=GK['R']['h']+GK['R']['n']*.13;orb(o,.10+.006*math.sin(t*60),t*1.5,1.2);X0=nz(GK['R']['n'])
            for i in range(5):   # overlapping cuts: one new blade every frame and a half
                n2=int(t*20)-i;q=random.Random(n2*31);g=(t*20-n2)/5
                if n2<26.5*20:continue
                an_=q.uniform(-1.3,1.3);x=nz(-X0*.9+A([0,0,math.sin(an_)])*.8);y=nz(np.cross(CB[0][:,2],x));arc(o+X0*.72+A([0,-.05,0]),x,y,.74,-1.25+.5*g,1.25+.5*g,.050*(1-g),RD if i%2 else RD2,1.7*(1-g));p=o+X0*.10;arc(p+nz(X0+A([0,q.uniform(-1,1),q.uniform(-1,1)]))*(.2+1.8*g),y,x,.30,-.9,.9,.02*(1-g),RD,1.2*(1-g),14)
            if v>.5:sparks(o+X0*.10,20,0,(v-.5)/5.4,OR*.5+GO*.5,tuple(X0*.3+A([0,-.3,.4])),1.,(3,9),.3,n_,4.,.011)
            for k in range(2):w_=((t*5+k/2)%1);shock(o+X0*.08,X0,.12+1.*w_,.030*(1-w_)+.003,WH_*.4+(CY if k%2 else OR)*.6,1.4*(1-w_))
            flare(o+X0*.12+A([0,-.06,0]),.10+.04*nse(t,3),WH_*.7+OR*.3,1.1);shock(A([0,0,.03]),(0,0,1.),1.+3.5*((t*2.6)%1),.12,CY,1.*(1-(t*2.6)%1));debris(s,71,26,((-3.6,3.6),(-1.8,4),(.05,1.)),(0,0,1.7),'conc',(.03,.13),3.)
            for i in range(9):q=random.Random(i+int(t*3+i*.3)*7);g=(t*3+i*.3)%1;a_=q.uniform(0,6.28);ball(A([(1.1+1.5*g)*math.cos(a_),.5+(1.1+1.5*g)*abs(math.sin(a_)),.08+.35*g]),.15*math.sin(pi*g),'smoke',id=i)
            motes(t,(0,0,1.3),40,(2.4,1.6,1.4),[CY,RD,OR],.016,1.4);setl('flash',tuple(x*(1.+.6*nse(t,1)) for x in(1.,.8,.9)),tuple(o),2.6)
    elif t<29.75:   # ======== S15 not one scratch
        if t<29.22:
            s=t-28.32;V_=P_(VS,root=(0,0,0),yaw=0,scf=1.,**PALM_UP,HL=(.27,-.05,-.46),hp=.02,hy=-.10+.10*s,hr=.10,face=0 if t<28.86 else 8,wind=wnd(t,.14,.12,.05),wt=t*30);V_['HR']=A([-.12,-.33,-.02+.02*s]);cam_=((-.36+.20*s,-1.78+.18*s,1.46),(-.045,0,1.49),29);roll=-4+4*s;fs=2.4;foc=1.45;md=('cosmos','redsky',.25);tlx='cyan'
            def fx(GK,*a):
                hm=GK['R']['h']+A([0,-.035,.120]);orb(hm,.088,t,1.1);spark(hm+CB[0][:,2]*.1+A([.05,0,.05]),.14*math.sin(pi*cl((t-28.80)/.42)),WH_,2.4,t*3)
                motes(t,(0,0,1.45),36,(.9,.8,.6),[CY,WH_,OR],.008,.8);setl('stage',(.3,1.,1.3),tuple(hm),1.8)
        else:
            s=t-29.22;M_=P_(MS,root=(0,2,0),yaw=.05,hp=.12,bend=.18,hip=(0,0,-.05+.015*math.sin(t*14)),HL=(.36,-.22,-.40),HR=(-.36,-.22,-.40),kL='fist',kR='fist',face=2,wind=wnd(t,.10,.08,.02),wt=t*30);cam_=((.24-.2*s,.42+.35*s,1.62),(0,2,1.80),30);roll=5;fs=2.2;md=('redsky',None,0);tlx='red'
            def fx(GK,GT,GB):motes(t,(0,1.6,1.8),36,(1.,1.,.7),[RD,OR],.010,1.2);glow(GT['ch']+A([0,.4,-.1]),1.2,RD2,.45);redstorm((0,48,34),(0,-1,-.30),44,-t*.18,.8)
    elif t<31.15:   # ======== S16 one final strike
        s=t-29.75;V_=P_(VS,root=(-.50,-4.2,0),yaw=pi-.22,scf=1.,FL=(.20,-.10,0),FR=(-.20,.10,0),HR=(-.32,-.04,-.42),kR='claw',fR=(-.1,-.2,-1),nR=(.8,-.3,0),HL=(.28,-.03,-.45),kL='fist',hp=.06,face=6,wind=wnd(t,.42,.05,.03),wt=t*30);M_=P_(MS,root=(.95,6.6,0),yaw=.03,FL=(.26,-.08,0),FR=(-.26,.08,0),hip=(0,0,-.05),HR=(-.44,-.08,-.46),HL=(.44,-.08,-.46),hp=.08,face=6,wind=wnd(t,.42,.03,.02),wt=t*30+9)
        cam_=((.34-.18*s,-8.3+.45*s,.42),(.02,4,1.60),46);roll=0;md=('duel',None,0);tlx='dusk'
        def fx(GK,GT,GB):
            k_=sm(t,30.3,31.1);p=GK['R']['h']+A([-.02,.0,-.10]);glow(p,.35+.25*k_,CY,.4+.7*k_);spark(p,.10+.12*k_,WH_*.6+CY*.4,1.5,t*4);p=GT['R']['h'];glow(p,.5+.5*k_,RD2,.5+.8*k_);spark(p,.18+.2*k_,OR*.4+WH_*.6,1.5,-t*4);glow(A([0,70,9]),46,C('#ffb066'),.75)
            for i in range(34):q=random.Random(i);ph=(t*.55+q.random())%1;p=A([-9+18*ph,q.uniform(-2,18),.05+.7*q.random()+.2*math.sin(ph*6)]);streak(p,p+A([q.uniform(.6,1.8),0,.05]),.02,C('#ffd9a8'),.35*math.sin(pi*ph),False)
            motes(t,(0,2,1.5),60,(5,8,1.6),[C('#ffcf8a'),WH_*.8,OR],.022,.5);shock(A([-.50,-4.2,.03]),(0,0,1.),.5+1.4*((t*1.4)%1),.05,CY,.8*k_*(1-(t*1.4)%1));shock(A([.95,6.6,.03]),(0,0,1.),.5+1.8*((t*1.4)%1),.07,RD,.9*k_*(1-(t*1.4)%1))
    elif t<33.05:   # ======== S17 eyes. split screen, two passes
        s=t-31.15;tw=.004*nse(t,2);V_=P_(VS,root=(0,0,0),scf=1.,hp=.03,face=6 if not 32.02<t<32.12 else 7,wind=wnd(t,.18,.05,.03),wt=t*30);M_=P_(MS,root=(30,0,0),hp=.05,face=6,wind=wnd(t,.18,.05,.02),wt=t*30);d=.80-.13*sm(t,31.15,33.05);md=('stop','redsky',.0);tlx='stop'
        cam_=((.02,-d,1.585+tw),(.0,0,1.583),17.5);S_['split']=((30.02,-d*1.06,1.852+tw),(30.,0,1.850),17.5)
        def fx(GK,GT,GB):
            for G,x,col in((GK,0,CY),(GT,30,OR)):
                for sg in(-1,1):
                    e=G['hc']+G['HM']@A([sg*.0485,-.093,-.001]);k_=.35+.65*sm(t,32.4,33.);n_=nz(A([x*1.,-d,1.6])-e);glow(e+n_*.045,.040+.012*k_,col,.75*k_);streak(e+n_*.05-A([sg*.0,0,0]),e+n_*.05+A([sg*.13*k_,0,.02*k_]),.0035*k_,col,1.6)
                motes(t,(x,-.25,1.6 if x==0 else 1.86),16,(.30,.16,.13),[col,WH_*.7],.0035,.5)
    elif t<34.5:   # ======== S18 Morvath lunges
        s=t-33.05;go=33.22;y=8.0-8.1*ei(t,go,34.5,1.35);ph=max(0,t-go)*15.5;r_=sm(t,go,go+.2);st,ct=math.sin(ph),math.cos(ph)
        M_=mix(P_(MS,hip=(0,0,-.30),bend=.38,twist=-.40,HR=(-.40,.16,-.20),HL=(.30,-.40,-.10),FL=(.26,-.34,0),FR=(-.24,.34,0),fpR=.5,face=2,hp=-.18),P_(MS,hip=(0,0,-.16-.05*abs(ct)),tilt=.30,bend=.26,twist=-.55,HR=(-.42,.10,.10),fR=(-.4,.3,.85),HL=(.34,-.36,-.12),kL='claw',kR='fist',FL=(.13,-.52*ct,.10+.34*max(0,st)),FR=(-.13,.52*ct,.10+.34*max(0,-st)),fpL=-.4*ct,fpR=.4*ct,face=1 if t<34.0 else 2,hp=-.42,hy=.35),r_);M_['root']=A([.10*math.sin(ph*.5)*r_,y,.05*r_]);M_['wind']=wnd(t,.05,.10+.62*r_,.14);M_['wt']=t*30
        cam_=((-.55+.35*s,-2.3-.2*s,.55),(.0,y*.75,1.35-.05*s),kf(t,[(33.05,38),(34.5,50)]));roll=-5+7*s;md=('duel','redsky',.6);tlx='red'
        def fx(GK,GT,GB):
            h=GT['R']['h'];glow(h,.6,RD2,.9);redstorm((0,48,34),(0,-1,-.30),44,-t*.5,.9)
            for i in range(4):Q=[h+A([.05*i*math.sin(j*.5+t*30),.28*j,.03*j*math.sin(j*.7+i)]) for j in range(14)];X.ribbon(np.array(Q),.075*np.linspace(1,0,14)*(1-.2*i)+1e-4,[RD2,RD,OR,WH_][i],1.4*r_,CB[0][:,2])
            arc(h+A([0,-.10,.10]),nz(A([.2,-.8,.6])),nz(A([.9,.1,.3])),.42,-1.2,1.4,.050,RD,1.6)
            for i in range(40):q=random.Random(i);a=q.uniform(0,6.28);R1=q.uniform(1.4,4.);y1=((q.random()*22+t*26)%22)-4;streak((R1*math.cos(a),18-y1,1.3+R1*math.sin(a)),(R1*math.cos(a),18-y1+2.4,1.3+R1*math.sin(a)),.016,OR if i%2 else RD,.8*r_) if 1.3+R1*math.sin(a)>.1 else None
            for k in range(8):
                t0=go+.10+k*.16;yk=8.0-8.1*ei(t0,go,34.5,1.35)
                if t>t0:smoke_(A([(-1)**k*.13,yk+.2,.03]),t,t0,6,.7,.12);debris(t-t0,90+k,5,((-.4,.4),(yk,yk+.5),(.04,.1)),(0,1.2,3.),'conc',(.03,.09),5.,9.)
    elif t<35.25:   # ======== S19 too slow
        s=t-34.5;u=eo(t,34.5,34.64);V_=P_(VS,root=(0,0,0),yaw=.0,scf=1.,**PALM_OUT,HL=(.27,.06,-.40),kL='fist',twist=.28,hy=-.24,hp=.04,hr=.05,FL=(.20,-.12,0),FR=(-.20,.18,0),hip=(0,0,-.05),face=0 if t<34.9 else 8,wind=wnd(t,.05,.45,.10),wt=t*30);V_['HR']=A([-.10,-.46*u-.05,.01]);cam_=((-.34+.10*s,-1.70+.10*s,1.42),(.05,0,1.43),kf(t,[(34.5,52),(34.66,38,'o'),(35.25,35)]));roll=kf(t,[(34.5,-14),(34.68,3,'o'),(35.25,1)]);fs=2.8;foc=1.55;md=('stop','cosmos',.5);tlx='stop'
        def fx(GK,*a):
            o=GK['R']['h']+A([.0,-.11,.05]);orb(o,.10,t*1.4,.85);k_=pulse(t,34.56,7);flare(o+A([0,-.14,0]),.07+.22*k_,WH_*.7+CY*.3,.5+.9*k_)
            for i in range(3):w_=cl((t-34.54-.08*i)/.42);(shock(o,(0,-1,0),.12+1.6*w_,.035*(1-w_)+.003,CY,1.3*(1-w_)) if 0<w_<1 else None)
            for i in range(30):q=random.Random(i);a_=q.uniform(0,6.28);r0=.35+.5*q.random();streak(o+A([math.cos(a_)*r0,.2,math.sin(a_)*r0]),o+A([math.cos(a_)*(r0+.5+.8*k_),.3,math.sin(a_)*(r0+.5+.8*k_)]),.006,CY,.8)
            motes(t,(0,-.2,1.4),36,(.9,.8,.6),[CY,WH_],.008,1.2);setl('stage',(.25,.8,1.),tuple(o),1.4)
    elif t<38.93:   # ======== S20/S21 0.01 s, frozen; then time starts again
        T0=35.66;frz=t<T0;tt=T0 if frz else t;s=max(0,t-T0);sl=eo(t,T0,38.6,1.6);lift=sm(t,37.2,38.6);pw=sm(t,36.2,38.85)
        V_=P_(VS,root=(-.60,0,0),yaw=1.18,scf=1.,**PALM_OUT,HL=(.24,.12,-.36),kL='fist',twist=.24,hy=-.50,hp=.03,FL=(.24,-.24,0),FR=(-.20,.24,0),fyL=.2,fyR=-.6,hip=(0,0,-.10-.02*pw),bend=.10,face=0 if t<37.9 else 9,wind=wnd(tt,-.32-.3*pw,.10,.08+.10*pw) if not frz else A([-.30,.10,.10]),wt=tt*30)
        Ma=P_(MS,root=(.50,.05,.04),yaw=-1.12,tilt=.18,hip=(0,0,-.12),bend=.10,twist=-.55,HR=(-.40,-.02,.34),fR=(-.2,-.2,.95),kR='fist',HL=(.50,.06,-.16),kL='open',fL=(.6,-.5,.4),FL=(.16,-.36,.06),FR=(-.16,.44,.12),fpL=-.3,fpR=.7,face=3,hy=.45,hp=.05,wind=(.40,.16,.12));Mb=P_(Ma,root=(.56,.05,.10),tilt=-.05,bend=.55,hip=(0,.10,-.05),HR=(-.50,-.20,.06),HL=(.54,-.22,.02),kR='open',fR=(-.3,-.9,.1),fL=(.3,-.9,.1),twist=.0,FL=(.18,-.26,.10),FR=(-.18,-.02,.10),fpL=.3,fpR=.4,face=10,hp=.10,hy=.35,wind=(.55,.20,.20));Mc=P_(Mb,root=(.66,.05,.46),bend=.72,HR=(-.50,-.34,.02),HL=(.54,-.36,.0),FL=(.22,-.50,.26),FR=(-.18,-.34,.18),face=10,hp=.20)
        M_=mix(Ma,Mb,eo(t,T0,T0+.55)) if t<36.5 else mix(Mb,Mc,sm(t,36.9,38.7));M_['wind']=M_['wind']+(A([.10*math.sin(t*17),.03*math.sin(t*13),.05*math.sin(t*19)])*(0 if frz else 1));M_['root']=M_['root']+(A([.008*nse(t,1),0,.008*nse(t,2)])*(0 if frz else 1+2*pw));M_['wt']=tt*30
        a=kf(t,[(35.25,.03),(T0,.0),(38.93,-.78)]);R1=kf(t,[(35.25,4.2),(T0,4.12),(36.0,3.95,'o'),(38.4,3.45),(38.93,3.2)]);cam_=((R1*math.sin(a),-R1*math.cos(a),1.12),(-.02,0,1.30+.12*lift),47);roll=0 if frz else 4*math.sin(s*.9);md=('stop',None,0) if t<T0 else('stop','cosmos',sm(t,T0,36.2));tlx='stop' if t<36.0 else 'cyan'
        def fx(GK,GT,GB):
            o=GK['R']['h']+GK['R']['n']*.115;X0=nz(GK['R']['n']);R_=.10+.10*sm(t,T0,38.3)-.15*ei(t,38.55,38.93,2)+.008*math.sin(t*50)*(not frz);orb(o,max(.03,R_),tt*1.5+3*pw*s,1.15+.6*pw);debris(1.0+s*.25+pw*s*.35,71,40,((-3.4,3.4),(-1.8,4.4),(.0,2.)),(0,0,.8),'conc',(.03,.13),1.);debris(1.+s*.3,72,20,((-2.4,2.4),(-1.6,2.4),(.3,2.4)),(0,0,.2),'ice',(.02,.06),1.);h=GT['R']['h'];glow(h,.35*(1-sm(t,T0,T0+.4)),RD2,.9);arc(h+A([0,-.05,.05]),A([0,0,1.]),nz(A([-.8,-.5,0])),.36,-.9,1.2,.034*(1-sm(t,T0,T0+.35)),RD,1.5)
            if t<T0:
                M=CB[0];k_=back(t,35.27,35.40,2.);p=A([-.10,-.62,2.20]);
                for q,dz in((NUM[0],.0),(NUMB,-.02)):q.location=tuple(p+M[:,2]*dz);q.rotation_euler=CO.rotation_euler;q.scale=(k_,)*3
                glow(p-M[:,2]*.1,1.0,CY,.55);X.ribbon(np.linspace(p-M[:,0]*.75-M[:,1]*.24,p+M[:,0]*.75-M[:,1]*.24,10),.010,CY,1.6,M[:,2],(.3,.3));motes(35.3,(0,0,1.4),60,(2.4,1.8,1.4),[CY,WH_],.014,1.)
            else:
                for i in range(4):w_=((s*.85+i/4)%1);shock(o,X0,.12+(1.2+1.*pw)*w_,.040*(1-w_)+.003,CY if i%2 else WH_*.6+CY*.4,(1.1+.8*pw)*(1-w_)*min(1,s*5))
                w_=cl(s/.7);shock(A([0,0,.03]),(0,0,1.),.4+7*w_,.6*(1-w_)+.005,CY,1.4*(1-w_));flare(o+X0*.1+A([0,-.1,0]),.12+.20*pw+.03*nse(t,2),WH_*.8+CY*.2,.7+.8*pw+1.2*pulse(t,T0,5))
                for i in range(int(12+26*pw)):q=random.Random(i+20);ph=(t*(1.+.8*pw)+q.random())%1;a_=q.uniform(0,6.28);R2=(.25+1.9*(1-ph)) if t>37.6 else(.25+1.9*ph);s1=nz(np.cross(X0,A([0,0,1.])));d=s1*math.cos(a_+ph*2)+A([0,0,1.])*math.sin(a_+ph*2)+X0*q.uniform(-.2,.7);p=o+d*R2;streak(p,p+d*.22+np.cross(X0,d)*.10,.012,[CY,WH_,CB_][i%3],1.3*math.sin(pi*ph)) if p[2]>.05 else None
                for i in range(5):q=random.Random(h2*3+i);bolt(o,o+X0*q.uniform(.1,.6)+A([0,q.uniform(-.7,.7),q.uniform(-.8,.8)]),h2*7+i,.10,.010+.008*pw,7,1) if i<2+3*pw else None
                motes(t,(0,0,1.3),50,(2.2,1.6,1.4),[CY,WH_,CB_],.014,1.6);setl('stage',tuple(x*(.8+1.4*pw) for x in(.3,1.,1.35)),tuple(o),2.6)
    elif t<40.32:   # ======== S22 the galaxy bursts
        b=39.02;s=t-b;V_=P_(VS,root=(0,0,0),yaw=pi,scf=1.,**PALM_OUT,HL=(.26,.10,-.34),kL='fist',twist=.24+.10*pulse(t,b,4),FL=(.26,-.26,0),FR=(-.22,.28,0),fyR=-.6,hip=(0,.03+.05*pulse(t,b,3),-.13),bend=.12,hp=.06,face=9,wind=wnd(t,.06,.30+.55*pulse(t,b,1.6),.12+.2*pulse(t,b,2)),wt=t*30);y=1.35+(0 if s<0 else 3.*s+15.5*s**1.75);z=.40+max(0,s)*3.2
        M_=P_(MS,root=(.05,y,z),yaw=0,tilt=-.35-.5*cl(s),bend=.75,HR=(-.36,-.62,.05),HL=(.40,-.64,.02),kR='open',kL='open',FL=(.26,-.62,.42),FR=(-.24,-.50,.30),hip=(0,.12,0),face=3 if s<.3 else 10,hp=.22,wind=wnd(t,.05,-.75,.10),wt=t*30)
        cam_=(kf(t,[(38.93,(-.95,-2.1,1.02)),(b,(-.95,-2.2,1.0)),(39.4,(-1.35,-3.7,.72),'o'),(40.32,(-1.2,-3.2,.8))]),kf(t,[(38.93,(.1,2,1.45)),(39.3,(.15,6,1.8),'o'),(40.32,(.1,16,4.6))]),kf(t,[(38.93,42),(39.25,66,'o'),(40.32,58)]));roll=kf(t,[(38.93,-4),(39.3,7,'o'),(40.32,2)]);md=('cosmos',None,0);tlx='cyan'
        def fx(GK,GT,GB):
            o=GK['R']['h']+A([0,.13,.02]);Y0=A([0,1.,.10]);u=eo(t,b,39.75,2.4);fd=1-sm(t,39.9,40.32)*.45
            if s<0:orb(o,.05,t*3,2.2);glow(o,.9,CY,1.1)
            else:
                galaxy(o+A([0,.5+2.6*u,.35*u]),(0,-1,.05),.15+6.4*u,3+7*s,1.4*fd);L_=2+26*eo(t,b,39.8)
                for i in range(14):   # corkscrewing beam
                    j=np.linspace(0,1,44);R_=(.10+.50*(i%4)/3+1.15*j**.7*(.5+.5*(i%3)/2))*min(1,s*7+.2);a_=i*2.4+j*11-t*17;Q=o+j[:,None]*L_*Y0+np.stack([np.cos(a_)*R_,0*j,np.sin(a_)*R_],1);X.ribbon(Q,(.03+.13*j)*(1-.5*(i%2)),[CY,WH_,CB_,VI_*1.2][i%4],1.25*fd*(1-j*.55),nz(CB[1]-o),(.03,.25))
                X.ribbon(o+np.linspace(0,1,20)[:,None]*L_*Y0,.34*np.linspace(.5,1.5,20)*(1+.1*nse(t,3)),CY*.6+WH_*.4,1.3*fd,A([1.,-.2,.2]),(.02,.3));X.ribbon(o+np.linspace(0,1,20)[:,None]*L_*Y0,.12*np.linspace(.6,1.4,20),WH_,2.4*fd,A([1.,-.2,.2]),(.02,.3))
                for k in range(5):w_=cl((s-.07*k)/.8);(shock(o+Y0*(1.2+4.5*k*min(1,s*3)),Y0,.3+(5.5-.5*k)*w_,.55*(1-w_)+.01,WH_*.5+CY*.5,1.8*(1-w_)) if 0<w_<1 else None)
                shock(A([0,.4,.04]),(0,0,1.),.5+16*eo(t,b,39.9),1.2*(1-eo(t,b,39.9))+.01,CY,1.5*(1-eo(t,b,39.9)));flare(o,1.2+.5*nse(t,2),WH_,1.*pulse(t,b,3)+.5*fd)
                for i in range(40):q=random.Random(i+5);t0=q.uniform(0,.7);a1=s-t0;sd=q.choice((-1,1));y1=.5+26*t0;(chunk(A([sd*q.uniform(.5,1.4),y1+1.,.05])+A([sd*q.uniform(1.5,4.5),q.uniform(2,8),q.uniform(3,8)])*a1-A([0,0,4.9*a1*a1]),q.uniform(.07,.28),t*7+i,'conc') if a1>0 and .05+5.5*a1-4.9*a1*a1>0 else None)
                for i in range(18):t0=.03*i;a1=s-t0;(ball(A([(-1)**i*(.9+1.5*a1),.8+1.5*i,.2+.8*a1]),.40*math.sin(pi*min(1,.15+a1*1.1)),'smokel',id=i) if 0<a1<.75 and np.linalg.norm(A([(-1)**i*(.9+1.5*a1),.8+1.5*i,.2+.8*a1])-CB[1])>4.6 else None)
            motes(t,(0,4,2.4),60,(3.5,6,2.4),[CY,WH_,CB_],.03,1.6);setl('stage',tuple(x*(1.2+1.6*pulse(t,b,2)) for x in(.3,1.1,1.5)),(0,3,2.2),9)
    elif t<41.95:   # ======== S23 straight through the tower
        h=41.20;s=t-h;ENT=A([0,TY-TW/2,16.4]);p0=A([-1.5,10.,3.5]);w_=ei(t,39.98,h,1.0);y=lp(p0,ENT,min(1,w_));M_=P_(MS,root=y-A([0,0,1.2]),yaw=.3*math.sin(t*3),tilt=-1.05-5.0*(t-40.3)*0-.8*(t-40.3),bend=.70,HR=(-.40,-.55,.15),HL=(.44,-.55,.10),kR='open',kL='open',FL=(.28,-.60,.35),FR=(-.24,-.46,.22),face=10,wind=A([.1,-.75,.1]),wt=t*30) if t<h else None
        cam_=(kf(t,[(40.32,(4.6,9.5,1.6)),(h,(5.2,13.5,1.5)),(41.95,(5.6,10.5,1.3),'o')]),kf(t,[(40.32,(-.8,30,9.5)),(h,(-.2,44,15.8)),(41.95,(0,44,15.0))]),kf(t,[(40.32,52),(h,48),(41.95,56,'o')]));roll=kf(t,[(40.32,-5),(h,3),(41.4,-3,'o'),(41.95,-1)]);md=('cosmos','duel',.55*sm(t,41.2,41.9));tlx='cyan'
        def fx(GK,GT,GB):
            c=y if t<h else ENT;tail=lp(p0,ENT,max(0,w_-.45)) if t<h else lp(p0,ENT,cl(.55+s*1.2));k_=1-sm(t,h,h+.55)
            if k_>0:
                for i in range(9):j=np.linspace(0,1,30);a_=i*2.1+j*13-t*16;R_=(.4+1.2*(i%3)/2)*(1-.55*j);Q=tail+(c-tail)*j[:,None]+np.stack([np.cos(a_)*R_,0*j,np.sin(a_)*R_],1);X.ribbon(Q,.10*np.sin(np.linspace(.1,pi-.1,30)),[CY,WH_,CB_][i%3],1.5*k_,nz(CB[1]-c))
                streak(tail,c,.95,CY,1.7*k_);glow(c,5.,CY,.9*k_);flare(c-A([0,1.2,0]),1.1,WH_,1.3*k_)
            if t>=h:
                burst(ENT-A([0,1.5,0]),6.4*back(t,h,h+.10,1.2),5,('black','white','cyan'),0,13) if s<.13 else None
                for k in range(3):w2=cl((s-.06*k)/.7);(shock(ENT-A([0,.8,0]),(0,-1,0),1+13*w2,1.8*(1-w2)+.02,[WH_,CY,OR][k],1.6*(1-w2)) if 0<w2<1 else None)
                for i in range(90):   # masonry out of both faces
                    q=random.Random(i+11);bk=i%3==0;p=ENT+A([q.uniform(-4,4),(TW+.5) if bk else -.3,q.uniform(-3,3)]);v=A([q.uniform(-6,6),q.uniform(5,13) if bk else -q.uniform(3,15),q.uniform(-1,10)]);p=p+v*s-A([0,0,4.9*s*s]);chunk(p,q.uniform(.18,.80),t*5*q.uniform(.4,1.4)+i,'conc') if p[2]>.1 else None
                for i in range(40):q=random.Random(i+61);g=cl(s/.9);p=ENT+A([q.uniform(-5.5,5.5)*(1+.5*g),-q.uniform(.2,3.5)*(.4+g),q.uniform(-3.4,3.4)*(1+.4*g)-1.5*s]);ball(p,q.uniform(.7,1.7)*(.4+.6*eo(t,h,h+.5)),'smokel',id=i)
                for i in range(26):q=random.Random(i+161);g=cl((s-.25)/.6);ball(A([q.uniform(-10,10),TY-TW/2-q.uniform(0,5)*g,.4+1.8*g*q.random()]),q.uniform(.7,1.6)*g,'smokel',id=i) if g>0 else None
            motes(t,(1,24,8),70,(9,14,8),[CY,WH_],.09,1.2);setl('flash',tuple(x*4*pulse(t,h,3) for x in(.8,1.1,1.3)),tuple(ENT-A([0,4,0])),16)
    elif t<43.12:   # ======== S24 victory
        s=t-41.95;D0_=P_(VS,root=(0,0,0),yaw=.12,scf=1.,**PALM_OUT,hp=.04,face=6);D1=P_(VS,root=(0,0,0),yaw=.12,scf=1.,HR=(-.27,-.05,-.46),hp=-.10,hr=.08,face=10,hip=(.025,0,-.01),side=.03);D2=P_(D1,hp=.0,hr=.10,face=0,hy=-.08);D0_['HR']=A([-.14,-.36,-.10]);V_=pk(t,[(41.95,D0_),(42.35,D1,'s'),(42.75,P_(D1,hip=(.025,0,.0)),'s'),(43.0,D2,'s'),(45,D2)]);V_['wind']=wnd(t,.16,.12,.03);V_['wt']=t*30
        cam_=((.62-.30*s,-3.05+.25*s,1.10),(.10,0,1.30),35);roll=-2+1.5*s;fs=3.2;md=('duel',None,0);tlx='dusk'
        def fx(GK,*a):
            h=GK['R']['h'];motes(t,(0,.8,1.5),90,(2.6,2.4,1.6),[CY,WH_,C('#ffcf8a'),CY],.020,-.35);glow(A([-2,60,12]),40,C('#ffb066'),.6)
            for i in range(44):q=random.Random(i+7);g=.55+.25*s;ball(A([q.uniform(-11,11),TY-6-q.uniform(0,9),q.uniform(.2,11)*(1.2-.5*abs(q.uniform(-1,1)))*g+1]),q.uniform(1.2,2.6),'smokel',id=i)
    elif t<44.98:   # ======== S25 the smoke glows gold
        s=t-43.12;g=sm(t,43.45,44.75);cam_=((.0,17.5+4.*sm(t,43.12,44.98),1.35),(0,40,5.6+1.6*g),50);md=('duel','gold',.35+.65*sm(t,43.12,44.2));tlx='gold';B_=P(root=(0,TY-9.,-3.2+2.6*g),scl=3.6,yaw=0,HL=(.46,-.10,-.50),HR=(-.46,-.10,-.50),kL='fist',kR='fist',FL=(.24,0,0),FR=(-.24,0,0),vis=.04,bld=.2,glow=.10*math.sin(t),hp=.25,face=0)
        def fx(GK,GT,GB):
            c=GB['halo'];glow(c+A([0,-2.5,0]),9*g+.5,GO,1.0*g);glow(c+A([0,-2.6,0]),4.5*g,GO*.5+WH_*.5,.8*g);flare(c-A([0,5.5,0]),1.6*g*(1+.08*nse(t,2)),GO,1.0*g*sm(t,44.1,44.6))
            for i in range(9):a=(i-4)*.26+.05*math.sin(t+i);d=A([math.sin(a),-.12,math.cos(a)]);X.ribbon(np.linspace(c-A([0,1.5,0]),c-A([0,1.5,0])+d*22,8),np.linspace(.25,1.7,8),GO,.55*g*(.7+.3*math.sin(t*2+i*2)),A([0,-1.,0]),(.0,.9))
            for i in range(230):   # heavy smoke, thinning in the middle
                q=random.Random(i+7);x=q.uniform(-11,11);z=q.uniform(.0,12)*(1.15-abs(x)/16) if i<160 else q.uniform(-.2,2.2)*(1-.8*g*(abs(x)<4));y=TY-10-q.uniform(-1,6)-(2.5 if i>=160 else 0);x+=.35*math.sin(t*.7+i)+math.copysign(1.9*g*max(0,1-abs(x)/7),x);ball(A([x,y,z+.5*math.sin(t*.5+i*2)]),q.uniform(.55,1.55)*(1-.45*g*(abs(x)<6)),'smokel' if y>TY-13.2 else 'smoke',id=i)
            motes(t,(0,27,6),110,(8,8,6),[GO,GO2,WH_*.8+GO*.2],.085*g+.01,.7);setl('stage',tuple(x*1.7*g for x in(1.4,.85,.25)),(0,TY-13,7),14)
    else:   # ======== S26/S27 the titan opens its eye
        eye=47.62;g=eo(t,45.0,46.7,2.2);op=back(t,eye,eye+.10,1.5) if t>eye else .0;by=9.6;BM=P(root=(0,by,-4.6+4.6*g),scl=3.7,yaw=0,tilt=0,bend=.30-.24*g,hip=(0,0,-.10*(1-g)-.03),HL=kf(t,[(44.98,(.44,-.30,-.42)),(46.7,(.60,-.10,-.50))]),HR=kf(t,[(44.98,(-.30,-.40,-.30)),(46.7,(-.58,-.16,-.46))]),kL='fist',kR='fist',fL=(.15,-.3,-1),fR=(-.10,-.45,-1),FL=(.30,-.06,0),FR=(-.30,.06,0),fyL=.4,fyR=-.4,hp=.30-.22*g+.06*(t>eye),vis=max(.04,op),bld=.15+.85*sm(t,45.9,46.9),glow=.05*math.sin(t*.8),wind=wnd(t,.10,.05,.03),wt=t*30);last=t>=48.12;B_=BM
        if not last:
            V_=P_(VS,root=(-.46,-3.6,0),yaw=pi-.12,scf=1.,FL=(.18,-.06,0),FR=(-.18,.06,0),HR=(-.27,-.05,-.45),kR='fist',kL='fist',hp=-.10-.42*sm(t,45.1,46.8),bend=-.06,hip=(0,.02+.05*sm(t,45.0,45.4),0),face=11,wind=wnd(t,.10,-.22-.4*pulse(t,eye,2.5),.05),wt=t*30);cam_=((-.02+.06*sm(t,45,48),-7.9+.7*sm(t,45,48.1),.42),(.02,3,kf(t,[(44.98,2.0),(46.6,3.55,'s'),(48.1,3.85)])),kf(t,[(44.98,50),(47.5,54),(47.75,50,'o')]))
        else:
            s=t-48.12;u=sm(t,48.12,48.42);V_=P_(VS,root=(-.02,-3.6,0),yaw=.10,scf=1.,**PALM_UP,hp=.10-.06*u,hr=.09,face=6 if s<.18 else 0 if s<.42 else 8,wind=wnd(t,.18,.10,.06),wt=t*30);V_['HR']=lp((-.17,-.27,-.30),(-.15,-.34,-.19),u);cam_=((.06-.10*s,-5.75+.25*s,1.12),(.04,-3.6,1.60),45);B_['root']=A([1.15,by-1.,0])
        roll=kf(t,[(44.98,3),(48.1,-1)]) if not last else -4;md=('gold',None,0);tlx='gold'
        def fx(GK,GT,GB):
            c=GB['halo'];glow(c+A([0,.6,0]),4.8,GO,.55*g+.4*(t>eye));k_=pulse(t,eye,3)
            for i in range(8):a=i*pi/4+.05*math.sin(t*.8);d=A([math.cos(a),0,math.sin(a)]);X.ribbon(np.linspace(c+d*1.2,c+d*(4.+5*k_),6)+A([0,.5,0]),np.linspace(.10,.02,6),GO,.7*g+1.2*k_,A([0,-1.,0]),(0,.8))
            if t>eye:e=GB['hc']+A([0,-.60,.05]);H_=1+.12*math.sin(t*40);flare(e,.55*H_+1.6*k_,GO*.5+WH_*.5,1.2+1.6*k_);X.ribbon(np.linspace(e-A([0,0,1.2+3*k_]),e+A([0,0,1.5+3*k_]),14),.10*np.sin(np.linspace(.05,pi-.05,14))+1e-4,GO*.5+WH_*.5,2.2,A([0,-1.,0]));w_=cl((t-eye)/.7);shock(e,(0,-1,-.1),.3+13*w_,1.2*(1-w_)+.01,GO,1.7*(1-w_)) if w_<1 else None
            b0=GB['R']['h'];glow((b0-GB['R'].get('o',b0)*0)*1.,.2,GO,.3*sm(t,46.,46.9))
            for i in range(150):
                q=random.Random(i+7);x=q.uniform(-10,10);y=by+q.uniform(-2.2,3.8);z=q.uniform(.0,2.2)+(1-g)*q.uniform(0,6);x+=.3*math.sin(t*.6+i)+math.copysign(2.*g*max(0,1-abs(x)/7),x);ball(A([x,y,z]),q.uniform(.35,1.05)*(1-.2*g),'smokel' if y>by+.8 else 'smoke',id=i)
            for i in range(40):q=random.Random(i+301);t0=45.+q.uniform(0,1.3);a=t-t0;p=A([q.uniform(-4.5,4.5),by+q.uniform(-1.6,1),q.uniform(1,6)])+A([q.uniform(-1.5,1.5),-q.uniform(0,3),q.uniform(0,3)])*a-A([0,0,4.9*a*a]);chunk(p,q.uniform(.10,.42),t*3+i,'conc') if a>0 and p[2]>.1 else None
            motes(t,(0,3,3.2),110,(5.5,7,3.4),[GO,GO2,WH_*.8+GO*.2],.034,.6);setl('stage',tuple(x*(1.2+1.3*k_) for x in(1.4,.85,.25)),(0,by-4,6.),10)
            if last:p=GK['R']['h']+A([.02,-.03,.12]);u=sm(t,48.2,48.5);(orb(p,.075*back(t,48.2,48.5,2.),t,1.) if t>48.22 else None)
    S_.update(V=V_,M=M_,B=B_,cam=cam_,fs=fs,foc=foc,roll=roll,md=md,tl=LT[tlx],fx=fx);return S_
def smoke_(c,t,t0,n,R0,r_,k='smokel',life=.7):
    s=(t-t0)/life
    if 0<=s<1:
        q=random.Random(int(t0*100))
        for i in range(n):a=2*pi*i/n+q.uniform(-.3,.3);e=1-(1-s)**3;ball(c+A([math.cos(a)*R0*e,math.sin(a)*R0*e*.8,.05+.3*e*q.random()]),r_*q.uniform(.7,1.4)*math.sin(pi*min(1,s*.85+.15)),k,id=i+int(t0*7)%10)
