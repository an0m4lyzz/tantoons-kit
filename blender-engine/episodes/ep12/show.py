# the episode. scene(t) -> who stands where, camera, light; fx runs after the figures are posed
from city2 import *
TALK=json.load(open(HERE+'/audio/talk.json')) if (json:=__import__('json')) else None
P=rig.pose;mix=rig.mix;DUR=52.5;CUTS=[1.42,3.66,5.10,6.92,7.92,8.95,10.22,11.85,13.52,14.42,15.72,17.02,18.9,21.22,22.44,24.72,26.32,27.32,29.36,31.22,33.02,34.72,36.22,38.24,39.82,41.66,43.93,45.05,46.36,47.86,49.5,51.05]
MOOD.update(cosmos=dict(sky=['#2b3f8f','#22307c','#161f5c','#0d1340','#070a28'],fog='#24347a',cloud='#2a3a86',bg=1.,amb0=(.06,.09,.24),amb1=(.20,.32,.66),sunc=(.06,.16,.30),neonc=(0,0,0),stagec=(.20,1.0,1.3),key2c=(.18,.34,.62)),
 redsky=dict(sky=['#ff6a34','#c42c3a','#6e1c3c','#34122f','#140a1e'],fog='#7a2c3c',cloud='#7c2440',bg=1.,amb0=(.13,.05,.12),amb1=(.42,.18,.28),sunc=(1.15,.36,.16),neonc=(0,0,0),stagec=(0,0,0),key2c=(.40,.15,.20)),
 duel=dict(sky=['#ffb066','#ee7a6a','#94568e','#474088','#1a2058'],fog='#a06a86',cloud='#c06a7a',bg=1.,amb0=(.14,.10,.26),amb1=(.42,.32,.58),sunc=(1.25,.62,.32),neonc=(0,0,0),stagec=(0,0,0),key2c=(.26,.22,.40)),
 stop=dict(sky=['#16306e','#122458','#0c1842','#080f2e','#04081c'],fog='#142a60',cloud='#1a3068',bg=1.,amb0=(.05,.08,.20),amb1=(.18,.30,.56),sunc=(.04,.10,.20),neonc=(0,0,0),stagec=(.3,1.1,1.4),key2c=(.16,.30,.55)),
 gold=dict(sky=['#6a5a8c','#4a4482','#2f3068','#1c1f4c','#0b0d28'],fog='#4c4470',cloud='#4a4274',bg=1.,amb0=(.09,.08,.18),amb1=(.28,.25,.46),sunc=(.30,.24,.40),neonc=(0,0,0),stagec=(1.5,.95,.30),key2c=(.28,.24,.40)))
LT=dict(both=dict(key=(-.5,-.6,.6),keyc='#ffffff',shade='#7d74b8',rim=(.6,.7,.35),rimc='#ff6a5a',aura=(0,0,0)),cyan=dict(key=(-.45,-.6,.62),keyc='#f6fdff',shade='#6f7cc8',rim=(.6,.75,.4),rimc='#5fe8ff',aura=(0,0,0)),under=dict(key=(-.25,-.75,-.10),keyc='#eafcff',shade='#5c66b4',rim=(.6,.7,.45),rimc='#8fdcff',aura=(0,0,0)),
 red=dict(key=(-.5,-.6,.6),keyc='#ffe9e2',shade='#8a5a84',rim=(.65,.7,.3),rimc='#ff5a48',aura=(0,0,0)),dusk=dict(key=(-.6,-.5,.6),keyc='#fff6ea',shade='#8f84bc',rim=(.6,.75,.3),rimc='#ffb27a',aura=(0,0,0)),gold=dict(key=(-.6,-.5,.55),keyc='#f4f0ff',shade='#6c69a6',rim=(.55,.8,.35),rimc='#ffc24a',aura=(0,0,0)),
 stop=dict(key=(-.5,-.5,.6),keyc='#eafaff',shade='#4c5ca4',rim=(.6,.7,.3),rimc='#4fe6ff',aura=(0,0,0)))
MOOD['gcos']=dict(sky=['#5a5a9c','#3c3f86','#23296a','#141848','#080a26'],fog='#4a4880',cloud='#464a88',bg=1.,amb0=(.09,.09,.21),amb1=(.27,.29,.55),sunc=(.36,.30,.46),neonc=(0,0,0),stagec=(.4,.9,1.1),key2c=(.26,.28,.50))
MOOD['dawn']=dict(sky=['#ffd890','#ffa07c','#cc7fa6','#7470ba','#36428f'],fog='#d490a0',cloud='#e89aa0',bg=1.,amb0=(.17,.13,.27),amb1=(.50,.40,.62),sunc=(1.30,.76,.44),neonc=(0,0,0),stagec=(0,0,0),key2c=(.32,.27,.42))
LT['goldin']=dict(key=(-.75,-.45,-.05),keyc='#fff0c4',shade='#5a4a80',rim=(-.8,.2,-.3),rimc='#ffd25a',aura=(.10,.06,0));LT['dawn']=dict(key=(-.55,-.55,.6),keyc='#fff4e2',shade='#9a84b8',rim=(.5,.8,.2),rimc='#ffd08a',aura=(0,0,0))
SPL=(26.32,27.32)
SHK=[(0,.10),(.98,.20),(2.9,.10),(4.30,.10),(5.55,.18),(7.15,.26),(8.12,.24),(12.0,.10),(12.6,.12),(13.1,.12),(13.92,.10),(16.80,.10),(20.0,.12),(21.4,.12),(22.55,.14),(23.9,.10),(28.56,.12),(29.62,.20),(32.15,.16),(33.12,.22),(34.98,.10),(41.4,.08),(42.08,.18),(44.0,.36),(45.1,.16),(47.30,.16),(51.36,.05)]
def shake(t):a=sum(k*pulse(t,q,6.5) for q,k in SHK)+(.030 if 10.22<t<13.5 else 0);a=0 if 41.66<=t<42.06 else a;return A([nse(t,1)*a,nse(t,2)*a*.5,nse(t,3)*a]),nse(t,4)*a*8
def talk(t,who,rest,a=4,b=5):
    f=min(int(t*30),len(TALK['env'])-1);e=TALK['env'][f];return rest if TALK['who'][f]!=who or e<.10 else(a if e>.42 else b)
def wnd(t,x,y,z,g=.35):return A([x*(1+g*math.sin(t*9.1)+.5*g*math.sin(t*15.7+1)),y*(1+g*math.sin(t*8.3+2)),z+.05*math.sin(t*11+.5)])
def lp(a,b,u):return A(a,float)*(1-u)+A(b,float)*u
VS=P(HL=(.27,-.05,-.46),HR=(-.27,-.05,-.46),FL=(.14,-.03,0),FR=(-.14,.03,0),eL=(.8,.8,-.2),eR=(-.8,.8,-.2),face=6,scf=1.)
MS=P(HL=(.38,-.07,-.52),HR=(-.38,-.07,-.52),kL='fist',kR='fist',FL=(.19,-.03,0),FR=(-.19,.03,0),eL=(.8,.7,-.2),eR=(-.8,.7,-.2),face=0)
BS=P(scl=3.7,yaw=0,bend=.06,hip=(0,0,-.03),HL=(.60,-.10,-.50),HR=(-.58,-.16,-.46),kL='fist',kR='fist',fL=(.15,-.3,-1),fR=(-.10,-.45,-1),FL=(.30,-.06,0),FR=(-.30,.06,0),fyL=.4,fyR=-.4,hp=.14,vis=1.,bld=1.)
PALM_UP=dict(HR=A([-.10,-.36,-.16]),kR='open',fR=A([.20,-.95,.10]),nR=A([.05,.10,1.]));PALM_OUT=dict(HR=A([-.06,-.46,-.02]),kR='open',fR=A([0,-.15,1.]),nR=A([0,-1.,.05]))
WM=A([[0,0,-1.],[1.,0,0],[0,-1.,0]]);WX=9.86;WY=-9.   # local ground -> skyscraper wall, forward -> up
def run(c,ph,amp=.45,**k):
    st,ct=math.sin(ph),math.cos(ph);b=dict(hip=(0,0,-.10-.05*abs(ct)),tilt=.26,bend=.18,twist=.30*ct,HL=(.32,.34*ct-.10,-.22+.12*abs(ct)),HR=(-.32,-.34*ct-.10,-.22+.12*abs(ct)),kL='fist',kR='fist',FL=(.11,-amp*ct,.06+.30*max(0,st)),FR=(-.11,amp*ct,.06+.30*max(0,-st)),fpL=-.4*ct,fpR=.4*ct,hp=-.30,wt=ph*2);b.update(k);return P_(c,**b)
def eyeof(GB):return GB['hc']+GB['HM']@A([0,-.62,.05])
def eyefx(GB,t,k=1.,big=0.):
    e=eyeof(GB);H_=1+.12*math.sin(t*40);flare(e,.42*H_*k+1.5*big,GO*.5+WH_*.5,1.1*k+1.4*big);X.ribbon(np.linspace(e-GB['HM']@A([0,0,1.1+2.5*big]),e+GB['HM']@A([0,0,1.2+2.5*big]),14),.09*np.sin(np.linspace(.05,pi-.05,14))+1e-4,GO*.5+WH_*.5,2.0*k,nz(CB[1]-e));return e
def halofx(GB,t,k=1.):
    c=GB['halo'];glow(c+A([0,.6,0]),4.6,GO,.5*k)
    for i in range(8):a=i*pi/4+.05*math.sin(t*.8);d=A([math.cos(a),0,math.sin(a)]);X.ribbon(np.linspace(c+d*1.2,c+d*4.2,6)+A([0,.5,0]),np.linspace(.10,.02,6),GO,.7*k,A([0,-1.,0]),(0,.8))
def trail(Q,w,cols,k,N_=None):
    for i,cc in enumerate(cols):X.ribbon(Q+A([0,.0,.05*i*math.sin(i)]),w*np.linspace(1,.05,len(Q))*(1-.22*i)+1e-4,cc,k,CB[0][:,2] if N_ is None else N_)
_DUST=[None]
def titan_pts():
    if _DUST[0] is None:
        import __main__ as mm;V=[]
        for k,o in mm.SB.ob.items():
            c=np.zeros(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',c);V.append(c.reshape(-1,3))
        V=np.concatenate(V);r_=np.random.RandomState(3);_DUST[0]=V[r_.choice(len(V),1500)]+r_.normal(0,.10,(1500,3))
    return _DUST[0]
TR=A([-3.0,2.6,0.]);MR=A([3.0,1.4,0.]);SKYG=(A([4.,-52.,50.]),(-.05,.62,-.78),40.)
def statue(t):return P_(BS,root=tuple(TR),hp=-.16,bend=-.04,HL=(.52,-.40,.02),HR=(-.50,-.42,.10),kL='open',kR='open',fL=(.2,-.5,.8),fR=(-.2,-.5,.8),bld=.6,face=0)
def scene(t):
    f=int(round(t*30));h2=f//2;V_=M_=B_=None;fs=None;foc=None;roll=0.;fx=lambda *a:None;pre=lambda:None;mode='street';md=('gold',None,0);tlx='gold';S_=dict(split=None,gz=0.);FL_=lambda:setwgold((0,40.,0),41.2)
    if t<1.42:   # ============ S1 straight on from part one, then past him into the eye
        V_=P_(VS,root=(-.02,-3.6,0),yaw=.10,**PALM_UP,hp=.04,hr=.09,face=8 if t<.34 else 3,hy=.0,wind=wnd(t,.18,.10,.06),wt=(48.9+t)*30);V_['HR']=A([-.15,-.34,-.19]);B_=P_(BS,root=(1.15,8.6,0),hp=.14+.10*sm(t,.2,1.),glow=.05*math.sin((48.5+t)*.8))
        cam_=(kf(t,[(0,(.02,-5.53,1.12)),(.32,(.02,-5.45,1.14)),(.66,(.62,-3.7,2.45),'s'),(1.02,(.85,1.4,5.4),'s'),(1.42,(1.0,3.7,6.5),'o')]),kf(t,[(0,(.04,-3.6,1.60)),(.32,(.06,-3.6,1.64)),(.66,(.9,8,5.6)),(1.02,(1.15,8.6,6.9)),(1.42,(1.15,8.6,7.0))]),kf(t,[(0,45),(.66,54),(1.02,40),(1.42,30,'o')]));roll=kf(t,[(0,-4),(.7,7),(1.42,-3)])
        def fx(GK,GT,GB):
            if t<.75:orb(GK['R']['h']+A([.02,-.03,.12]),.075,48.9+t,1.)
            k_=sm(t,.75,1.05);halofx(GB,t,.8+.8*k_);e=eyefx(GB,t,.9+.5*k_,1.2*pulse(t,.98,3.5));motes(t,(0,3,3.2),90,(5.5,7,3.4),[GO,GO2,WH_*.8+GO*.2],.034,.6);w_=cl((t-.98)/.5);shock(e,(0,-1,-.1),.3+9*w_,.9*(1-w_)+.01,GO,1.7*(1-w_)) if 0<w_<1 else None
            for i in range(110):q=random.Random(i+7);x=q.uniform(-10,10);x+=math.copysign(2.*max(0,1-abs(x)/7),x);ball(A([x,9.6+q.uniform(-2.2,3.8),q.uniform(.0,2.2)]),q.uniform(.35,1.05)*.8,'smokel',id=i)
    elif t<3.66:   # ======== S2 everything it saw turned to gold: the wave comes down the avenue
        s=t-1.42;R1=kf(t,[(1.42,27.),(1.7,31.),(2.95,40.8,'s'),(3.66,41.2,'o')]);fy=40-R1+1.5;B_=P_(BS,root=(1.15,8.6,0),HL=(.62,-.16,-.40),HR=(-.62,-.20,-.36),hp=.22,hy=.12*math.sin(s*2.0));j=sm(t,2.65,2.95);jz=1.1*math.sin(pi*cl((t-2.62)/.42))
        V_=P_(VS,root=(-.55,-2.9-1.5*j,.55*max(0,jz)),yaw=pi-.25,hip=(0,0,-.08-.10*pulse(t,3.05,5)),tilt=-.16*math.sin(pi*cl((t-2.62)/.42)),HL=lp((.30,-.10,-.42),(.46,-.10,-.02),j),HR=lp((-.30,-.10,-.42),(-.46,-.10,.02),j),kL='open',kR='open',FL=(.20,-.14*j,0),FR=(-.20,.16*j,0),hp=-.12,face=3,wind=wnd(t,.05,-.30*(1-.4*j),.10),wt=t*30)
        cam_=(kf(t,[(1.42,(-1.9,-8.4,2.4)),(3.66,(-1.5,-9.0,1.15))]),kf(t,[(1.42,(.6,12,5.0)),(3.0,(.2,8,2.9)),(3.66,(.1,6,2.7))]),60);roll=kf(t,[(1.42,5),(3.0,-3),(3.66,-1)])
        def pre():setwgold((0,40.,0),R1)
        def fx(GK,GT,GB):
            e=eyefx(GB,t,1.3,.3);halofx(GB,t,1.)
            if t<3.1:x=5.5*math.sin((t-1.5)*4.2);p=A([x,fy,.05]);beam(e,p,.15,2.6,k=1.2);glow(p+A([0,0,.4]),3.2,GO,.8)
            for i in range(46):q=random.Random(i+h2*3);x=q.uniform(-8,8);p=A([x,fy+q.uniform(-.3,.8),q.uniform(.05,.5)]);streak(p,p+A([q.uniform(-.2,.2),-.25,q.uniform(.3,1.5)]),.022,GO,1.3) if t<3.15 else None
            twink([(-6.0,4.2,1.7),(6.1,14.5,2.),(-2.2,2.,.1),(3.,5.,.1),(1.5,.5,.1),(-9.,10,7),(9.6,14,9),(-7.5,8,5.8)],t,.55);motes(t,(0,2,3),100,(7,9,3.6),[GO,WH_*.7+GO*.3,GO2],.036,.7);setl('stage',(1.7,1.05,.32),(0,fy,3.),9);[ball(A([1.15+q_*1.7,9.6,.5]),.9,'smokel',id=int(q_*3)+9) for q_ in(-3,-2,2,3,4)]
    elif t<5.10:   # ======== S3 Vael throws his galaxy
        rl=4.28;s=t-3.66;W0=P_(VS,root=(0,-3.4,0),yaw=pi+.10,twist=-.60,bend=.10,hip=(-.05,.04,-.12),HR=(-.42,.10,.16),kR='open',fR=(-.3,.1,1),nR=(0,-1,.3),HL=(.24,-.40,-.02),kL='claw',FL=(.24,-.30,0),FR=(-.20,.26,0),fyR=-.6,face=2,hp=.06,hy=.3);T1=P_(W0,twist=.55,bend=.22,hip=(.06,-.08,-.16),HR=(.02,-.48,.0),fR=(.1,-.9,.3),nR=(0,-.4,-1),HL=(.36,.18,-.26),hy=-.1,face=9)
        V_=pk(t,[(3.66,P_(W0,twist=-.35,HR=(-.32,-.10,.02))),(4.10,W0,'s'),(rl,T1,'i'),(4.55,P_(T1,twist=.68),'o'),(9,P_(T1,twist=.68))]);V_['wind']=wnd(t,.08,.20+.5*pulse(t,rl,3),.10);V_['wt']=t*30;cam_=(kf(t,[(3.66,(-1.25,-.75,.80)),(rl,(-.85,-.60,.92)),(4.7,(-1.35,1.5,.85),'o'),(5.1,(-1.4,1.8,.85))]),kf(t,[(3.66,(.12,-3.4,1.28)),(rl,(.12,-3.4,1.30)),(4.7,(.25,-2.2,1.60),'o'),(5.1,(.3,-2.2,1.65))]),kf(t,[(3.66,40),(rl,38),(4.6,54,'o'),(5.1,56)]));roll=kf(t,[(3.66,-6),(rl,5),(5.1,2)]);md=('gold','cosmos',.45);tlx='cyan';pre=FL_
        def fx(GK,*a):
            h=GK['R']['h']+GK['R']['n']*.10
            if t<rl:orb(h,.10+.04*sm(t,3.8,rl),t*1.6,1.2);glow(h,.6,CY,.7);[streak(h+d*.9,h+d*.35,.012,CY,1.) for d in(nz(A([math.cos(a_),.2,math.sin(a_)])) for a_ in np.arange(0,6.2,.7)+t*9)]
            else:
                g=t-rl;u=cl(g/.62);c=lp(h+A([0,.1,0]),(.55,-.55,2.15),u**.9);R_=.14+1.15*u**1.6;galaxy(c,nz(A([-.35,-.85,.25])),R_,t*7,1.35);glow(c,R_*1.3,CB_*.5+CY*.5,.5);Q=np.linspace(c,h,22);trail(Q,.16+.3*u,[CB_,CY,WH_],1.4*(1-u*.5));shock(h,(.2,1,.1),.1+2.4*u,.16*(1-u)+.003,CY,1.6*(1-u));sparks(h,26,rl,t,CY,(.2,1,.3),.7,(2,7),.5,4,3.);flare(h,.25,WH_,1.6*pulse(t,rl,6))
            motes(t,(0,-3,1.6),50,(2,2,1.4),[CY,GO,WH_],.014,1.2);setl('stage',(.35,1.1,1.4),tuple(h),3.)
    elif t<6.92:   # ======== S4 it froze solid in mid-air
        hz=5.52;s=t-5.10;B_=P_(BS,root=(1.15,8.6,0),HL=(.60,-.16,-.40),hp=.10,hy=-.10,wt=t*30);V_=P_(VS,root=(-.9,-4.2,0),yaw=pi-.25,HL=(.42,-.12,-.18),HR=(-.42,-.16,-.16),kL='open',kR='open',FL=(.20,-.14,0),FR=(-.20,.16,0),hip=(0,0,-.05),hp=-.22,face=3,wind=wnd(t,.05,-.20-.4*pulse(t,hz,3),.08),wt=t*30)
        cam_=(kf(t,[(5.1,(-3.6,-8.6,1.2)),(hz,(-3.4,-8.2,1.2)),(6.92,(-2.2,-6.9,1.5),'o')]),kf(t,[(5.1,(.1,0,3.4)),(hz,(.3,3,4.6)),(6.92,(.3,2,4.7))]),kf(t,[(5.1,58),(hz,60),(6.92,50,'o')]));roll=kf(t,[(5.1,-6),(hz,4),(6.92,1)]);md=('gold','cosmos',.35*(1-sm(t,hz,6.)));tlx='gold';pre=FL_
        def fx(GK,GT,GB):
            u=sm(t,5.05,hz);c=lp((-.4,-2.6,2.0),(.1,2.6,5.0),u);n=nz(A([-.42,-.80,.30]));R_=1.2+1.75*u;sp=t*6 if t<hz else hz*6+.55*(1-math.exp(-(t-hz)*5));e=eyefx(GB,t,1.1,.5*pulse(t,5.25,3));halofx(GB,t,.9)
            if t<hz:galaxy(c,n,R_,sp,1.35);glow(c,R_*1.3,CB_*.5+CY*.5,.5);trail(np.linspace(c,A([-.8,-4,1.4]),20),.7,[CB_,CY],.9)
            else:
                c=c+A([.02*nse(t,1),0,.02*nse(t,2)])*pulse(t,hz,3);goldgal(c,n,R_,sp);galaxy(c,n,R_*1.05,sp,1.2*pulse(t,hz,7)) if t<hz+.4 else None;w_=cl((t-hz)/.6);shock(c,n,.5+6*w_,.8*(1-w_)+.01,GO,1.8*(1-w_)) if w_<1 else None;flare(c+n*.2,1.3,GO*.4+WH_*.6,1.6*pulse(t,hz,4));sparks(c,40,hz,t,GO,(0,-.4,.3),1.,(2,8),.7,8,7.,.03);x=nz(np.cross(A([0,0,1.]),n));y=np.cross(n,x);twink([c+n*.15+(x*math.cos(a_)+y*math.sin(a_))*R_*r_ for a_,r_ in((.4,.8),(1.7,.5),(2.6,.95),(3.6,.6),(4.4,.9),(5.4,.45),(0,.1))],t*1.3,.40,2.2);debris(t-hz,93,14,((-2,2),(1.8,3.2),(4,6)),(0,-.6,0),'goldm',(.03,.09),4.,9.)
            if 5.22<t<hz+.35:beam(e,c,.12,1.5,k=1.6*(1-cl((t-hz)/.35)))
            motes(t,(0,1,3),80,(5,6,3),[GO,WH_*.7+GO*.3,CY],.03,.6);setl('stage',(1.5,.95,.3),(0,1.5,5.5),7);[ball(A([1.15+q_*1.7,9.6,.5]),.9,'smokel',id=int(q_*3)+9) for q_ in(-3,-2,2,3,4)]
    elif t<7.92:   # ======== S5 Morvath bursts out of the tower
        b=7.13;s=t-b;p0=A([0,37.2,8.6]);p1=A([.1,23.2,3.2]);u=cl(s/.78);y=lp(p0,p1,u**.95)+A([0,0,3.2*math.sin(pi*u)]);M_=P_(MS,root=y-A([0,0,1.2]),yaw=.05,tilt=.25,bend=.15,HR=(-.52,.10,.24),HL=(.52,.02,.20),kL='claw',kR='claw',FL=(.24,-.34,.42),FR=(-.22,.30,.20),fpR=.6,face=1,hp=-.20,wind=A([.1,.75,.10]),wt=t*30) if s>0 else None
        cam_=(kf(t,[(6.92,(-1.6,18.5,1.3)),(7.92,(-1.2,19.4,1.5))]),kf(t,[(6.92,(0,40,8.8)),(b,(0,40,9.0)),(7.4,(0,34,9.6),'o'),(7.92,(0,26,5.2))]),kf(t,[(6.92,46),(b,40),(7.4,56,'o'),(7.92,54)]));roll=kf(t,[(6.92,-4),(b,-6),(7.5,5,'o')]);md=('gold','redsky',.35+.4*sm(t,b,7.6));tlx='red';pre=lambda:setwgold((0,16.,0),19.)
        def fx(GK,GT,GB):
            g=eo(t,b,7.9,2.2)
            for i in range(120):   # the ruin, then the blast
                q=random.Random(i+7);x=q.uniform(-8,8);z=q.uniform(8.5,15.5);yy_=39.6-q.uniform(0,2.6);d=nz(A([x*.35,-1,(z-10)*.25]));o=.0 if s<0 else (1.6+7*q.random())*g*(1 if abs(x)<5 else .35);x+=math.copysign(4.5*g*max(0,1-abs(x)/6),x);ball(A([x,yy_,z])+d*o+A([0,0,.3*math.sin(t+i)]),q.uniform(.7,1.7)*(.85+.45*g)*(1-.35*g*(abs(x)<2.5)),'smokel' if i%3 else 'smoke',id=i)
            for i in range(50):q=random.Random(i+90);ball(A([q.uniform(-9,9),39-q.uniform(0,5),q.uniform(.1,1.6)]),q.uniform(.7,1.5),'smokel',id=i)
            if s>0:
                burst(p0-A([0,3,0]),2.9*back(t,b,b+.10,1.2),5,('black','white','red'),0,13) if s<.12 else None
                for k in range(3):w2=cl((s-.06*k)/.7);(shock(p0-A([0,1,0]),(0,-1,0),1+11*w2,1.5*(1-w2)+.02,[WH_,RD2,OR][k],1.6*(1-w2)) if 0<w2<1 else None)
                for i in range(70):q=random.Random(i+11);p=p0+A([q.uniform(-4,4),-.5,q.uniform(-3,3)])+A([q.uniform(-6,6),-q.uniform(4,16),q.uniform(0,10)])*s-A([0,0,4.9*s*s]);chunk(p,q.uniform(.12,.55),t*5*q.uniform(.4,1.4)+i,'conc') if p[2]>.1 and np.linalg.norm(p-CB[1])>3 and clearface(p,.5) else None
                trail(np.linspace(y,lp(p0,y,.15),24),.9,[RD2,RD,OR],1.3);[arc(y+A([0,0,.2]),A([1.,0,.3*(-1)**i]),A([0,1.,.2]),1.0+.2*i,t*11*(-1)**i+i,t*11*(-1)**i+i+2.6,.055,RD,1.4) for i in range(3)];glow(y,2.6,RD2,.45);setl('flash',tuple(x*3*pulse(t,b,3) for x in(1.3,.4,.3)),tuple(p0-A([0,4,0])),14)
            motes(t,(0,28,6),60,(8,9,6),[GO,RD,OR],.07,1.)
    elif t<8.95:   # ======== S6 and lands next to the titan, grinning
        ld=8.10;s=t-7.92;u=cl(s/(ld-7.92));C0=P_(MS,root=(-2.3,3.6,0),yaw=.16,hip=(0,0,-.40),bend=.42,HR=(-.40,-.26,-.50),HL=(.46,.05,-.30),kL='claw',FL=(.34,-.20,0),FR=(-.32,.24,0),fyL=.5,fyR=-.6,hp=.10,face=2);C1=P_(MS,root=(-2.3,3.6,0),yaw=.16,FL=(.24,-.06,0),FR=(-.24,.08,0),HL=(.46,-.04,-.42),HR=(-.46,-.04,-.42),kL='claw',kR='claw',hp=-.04,hr=.06,face=8);M_=pk(t,[(7.92,P_(C0,hip=(0,0,-.14),HR=(-.50,0,.20),HL=(.50,0,.20),face=1)),(ld,P_(C0,hip=(0,0,-.46)),'i'),(8.30,C0),(8.62,C1,'s'),(9,P_(C1,hr=.09))]);M_['root']=A([-2.3,3.6,4.2*(1-u*u)]);M_['wind']=wnd(t,.12,.10,.6*(1-u)+.05);M_['wt']=t*30;B_=P_(BS,root=(1.15,8.6,0),hp=.24,hy=.10,wt=t*30)
        cam_=(kf(t,[(7.92,(-1.6,-.4,.7)),(ld,(-1.7,-.2,.62)),(8.95,(-2.0,.9,1.15),'o')]),kf(t,[(7.92,(-1.7,4,2.6)),(ld,(-1.9,4,1.5)),(8.95,(-2.15,3.6,1.70),'o')]),kf(t,[(7.92,56),(ld,54),(8.95,40,'o')]));roll=kf(t,[(7.92,6),(8.4,-5,'o'),(8.95,-3)]);md=('gold','redsky',.55);tlx='red';pre=FL_
        def fx(GK,GT,GB):
            c=A([-2.3,3.6,.05]);halofx(GB,t,.8);eyefx(GB,t,.8)
            if t>ld:g=t-ld;shock(c,(0,0,1.),.4+7*cl(g/.6),.5*(1-cl(g/.6))+.005,RD,1.5*(1-cl(g/.6)));smoke_(c,t,ld,9,1.5,.26,'smokel',.9);debris(g,101,26,((-3.4,-1.2),(2.8,4.6),(.05,.2)),(0,-.8,4.2),'goldm',(.03,.13),4.,9.);flare(c+A([0,-.3,.2]),.5,OR*.5+WH_*.5,1.5*pulse(t,ld,7))
            [arc(GT['ch']+A([0,0,-.25-.12*i]),A([1.,0,.14*(-1)**i]),A([0,1.,.12]),.64+.05*i,t*(3+i)*(-1)**i+2*i,t*(3+i)*(-1)**i+2*i+2.4,.026,RD,1.2*sm(t,8.2,8.5)) for i in range(2)];motes(t,(-1.5,3,1.6),50,(2.4,2.4,1.6),[RD,OR,GO],.018,1.2)
    elif t<10.22:   # ======== S7 two against one
        s=t-8.95;V_=P_(VS,root=(.62,-4.4,0),yaw=pi+.12,FL=(.22,-.10,0),FR=(-.22,.10,0),HL=(.38,-.08,-.38),HR=(-.38,-.08,-.38),kL='fist',kR='fist',hip=(0,0,-.05),hp=-.14,hy=.28*math.sin(s*5.2)*(s<1.0),face=6,wind=wnd(t,.16,-.12,.05),wt=t*30);M_=P_(MS,root=(-1.02,1.2-.35*s,0),yaw=.26,HL=(.48,-.12,-.30),HR=(-.50,-.12,-.26),kL='claw',kR='claw',FL=(.24,-.12*math.sin(s*5),0),FR=(-.24,.12*math.sin(s*5),0),hp=.10,face=8,wind=wnd(t,.18,.12,.05),wt=t*30);B_=P_(BS,root=(1.25,7.0,0),yaw=-.05,HR=lp((-.58,-.16,-.46),(-.46,-.30,.20),sm(t,9.1,9.7)),fR=lp((-.1,-.45,-1),(-.3,-.4,.9),sm(t,9.1,9.7)),hp=.26,wt=t*30)
        cam_=((.55-.35*s,-9.1+.3*s,.50),(.10,1.5,2.75+.15*s),54);roll=-3+3*s;md=('gold','redsky',.4);tlx='gold';pre=FL_
        def fx(GK,GT,GB):
            halofx(GB,t,1.);eyefx(GB,t,1.,.3*pulse(t,9.65,4));glow(GT['ch'],1.3,RD2,.45);[arc(GT['ch']+A([0,0,-.2-.1*i]),A([1.,0,.14*(-1)**i]),A([0,1.,.12]),.75,t*(3+i)*(-1)**i,t*(3+i)*(-1)**i+2.4,.04,RD,1.3) for i in range(2)];motes(t,(0,0,2.4),90,(5,6,2.6),[GO,RD,WH_*.7+GO*.3],.028,.7);shock(A([.62,-4.4,.03]),(0,0,1.),.4+1.6*((t*1.5)%1),.05,CY,.8*(1-(t*1.5)%1));twink([(-2,0,.1),(2.4,-1,.1),(-6.,4.2,1.7),(5,3,.1)],t,.4)
    elif t<13.52:   # ======== S8/S9 straight up a skyscraper
        a_=t<11.85;s=t-10.22;z=12+9.0*s+1.2*s*s;ph=s*15.;mode='wall';V_=run(VS,ph,face=2 if t<11.3 else 9 if t<11.8 else 2 if t<12.6 else 3 if t<12.9 else 2,wind=wnd(t,.04,.62,.10),hy=0 if a_ else .10*math.sin(s*3),**(dict(tilt=.92,bend=.10,root=(0,0,-.36),hp=-.40) if a_ else {}));V_['xf']=(WM,A([WX,WY+.35*math.sin(s*2.2),z]));zg=z-(2.0 if a_ else 2.9)-.4*math.sin(s*4)
        if a_:cam_=(kf(t,[(10.22,(8.35,WY-3.3,z-1.1)),(11.85,(8.15,WY-4.1,z-.2))]),(8.95,WY+.1,z+.62),kf(t,[(10.22,58),(11.85,52)]));roll=kf(t,[(10.22,-9),(11.85,5)])
        else:
            s2=t-11.85;cam_=((7.7-.4*s2,WY-1.15+.5*s2,z+4.1-.35*s2),(9.75,WY+.35,z-4.4),64);roll=kf(t,[(11.85,9),(13.52,-7)]);hb=math.sin(s*7.);B_=P_(BS,root=(0,0,0),tilt=.22,bend=.16,hp=-.42,HL=(.44,-.46,.30+.22*hb),HR=(-.44,-.46,.30-.22*hb),kL='claw',kR='claw',fL=(0,-.5,.8),fR=(0,-.5,.8),FL=(.26,-.20-.22*hb,.10),FR=(-.26,-.20+.22*hb,.10),bld=.15,wt=t*30);B_['xf']=(WM,A([WX-.1,WY+1.9,z-14.6]));jx=(s2*1.35)%1;M_=P_(MS,root=(0,0,.35+1.5*math.sin(pi*jx)),tilt=.35,bend=.15,HR=(-.46,-.10,.28),HL=(.46,.10,.0),kR='claw',FL=(.20,-.46,.30),FR=(-.18,.40,.12),fpR=.6,face=1,hp=-.45,wind=wnd(t,.05,.5,.1),wt=t*30);M_['xf']=(WM,A([WX,WY-3.6+.5*math.sin(s2*4),z-6.3+.8*jx]))
        md=('gold','cosmos',.55);tlx='cyan' if a_ else 'gold'
        def pre():setwgold((WX+.3,WY,zg-120.),121.5)
        def fx(GK,GT,GB):
            N_=A([-1.,0,0])
            for k in range(9):   # cracks of light under each step
                tk=10.22+k*.2094*1.0+.1 if a_ else 11.85+k*.2094;g=t-tk
                if 0<g<.5:zk=12+9.*(tk-10.22)+1.2*(tk-10.22)**2;p=A([WX-.02,WY+.12*(-1)**k,zk]);shock(p,N_,.1+1.4*g/.5,.05*(1-2*g)+.003,CY,1.5*(1-2*g));sparks(p,12,tk,t,CY,(-1,0,-.6),.8,(1.5,5),.45,k,9.,.012)
            for i in range(26 if a_ else 40):q=random.Random(i);ph2=(t*2.6+q.random())%1;p=A([WX-q.uniform(.4,5.5),WY+q.uniform(-4.5,4.5),z+9-20*ph2]);streak(p,p+A([0,0,2.4]),.016,WH_*.7+CY*.3,.8*math.sin(pi*ph2)) if np.linalg.norm(p-CB[1])>1.6 else None
            for i in range(60):q=random.Random(i+h2*5);p=A([WX-.05,WY+q.uniform(-10,9),zg+q.uniform(-.8,.4)]);streak(p,p+A([-q.uniform(.1,.5),0,q.uniform(.3,1.6)]),.024,GO,1.2)
            glow(A([WX-1,WY+(2.5 if a_ else 0),zg-1.]),5.,GO,.25 if a_ else .45);setl('stage',(1.6,1.0,.32),(WX-2,WY,zg-1.5),8);twink([(WX-.1,WY+u_,zg-v_) for u_,v_ in((-3,3),(2,5),(-1,8),(4,2.5),(-4,7),(1,2))],t*1.4,.45)
            for i in range(30):   # panes knocked out of the wall
                q=random.Random(i+40);t0=10.4+i*.105;g=t-t0
                if 0<g<1.1:zk=12+9.*(t0-10.22)+1.2*(t0-10.22)**2-q.uniform(1.5,5);p=A([WX,WY+q.choice((-1,1))*q.uniform(1.,5),zk])+A([-q.uniform(1,4),q.uniform(-1.5,1.5),q.uniform(0,3)])*g-A([0,0,4.9*g*g]);chunk(p,q.uniform(.05,.17),t*7+i,'ice' if i%3 else 'goldm',(1,.12,.8)) if np.linalg.norm(p-CB[1])>1.5 else None
            if not a_:
                e=eyefx(GB,t,1.,.2);beam(e,A([WX-.2,WY,zg]),.12,1.9,k=1.1)
                for i,h in enumerate((12.0,12.55,13.1)):   # Morvath's swings
                    g=t-h
                    if -.02<g<.42:u=cl(g/.2);zz=GT['ch'][2]+1.0+9*g;c=A([WX-.5,WY-2.2+1.4*i,zz]);arc(c,A([0,1.,.12*(-1)**i]),nz(A([-.35,0,1.])),2.1+1.6*g,.35,2.8,.12*(1-g*2.2),RD,1.8);sparks(A([WX-.2,WY-1.6+1.4*i,zz+1.6]),20,h+.05,t,OR,(-1,0,.4),.8,(2,7),.4,i,8.,.018)
                glow(GT['ch'],1.1,RD2,.5);motes(t,(WX-2.5,WY,z-5),50,(2.5,4,6),[GO,RD,CY],.03,.4)
            else:motes(t,(WX-2,WY,z),40,(2.5,3,4),[GO,CY,WH_],.02,-.6)
    elif t<14.42:   # ======== S10 couldn't hit it: the shot turns to gold in the air
        s=t-13.52;mode='wall';z=48.;hz=13.94;V_=P_(VS,root=(6.4-.5*s,WY-.2,z+1.2*s-1.6*s*s),yaw=-.5,tilt=.95+.25*s,**PALM_OUT,twist=.25,HL=(.40,.20,.05),kL='open',FL=(.20,.10,.46),FR=(-.16,.40,.26),fpL=.6,fpR=.8,knL=(.3,-1,0),knR=(-.2,-1,0),face=9 if t<hz+.06 else 3,hp=-.15,wind=wnd(t,.04,.12,.65),wt=t*30);B_=P_(BS,tilt=.20,bend=.10,hp=-.50,HL=(.46,-.44,.40),HR=(-.46,-.42,.22),kL='claw',kR='claw',fL=(0,-.5,.8),fR=(0,-.5,.8),FL=(.26,-.36,.10),FR=(-.26,-.05,.10),bld=.15,wt=t*30);B_['xf']=(WM,A([WX-.1,WY+.5,z-9.6]))
        cam_=((-3.0+.6*s,WY-4.4,z-1.0),(7.4,WY,z-1.9),kf(t,[(13.52,53),(14.42,47)]));roll=7-6*s;md=('gold','cosmos',.55);tlx='gold';pre=lambda:setwgold((WX+.3,WY,z-125.),121.5)
        def fx(GK,GT,GB):
            h=GK['R']['h']+GK['R']['n']*.15;e=eyefx(GB,t,1.1,.6*pulse(t,hz-.08,4));u=cl((t-13.60)/(hz-13.60));mid=lp(h,e,.50);c=lp(h,mid,u)
            if t<hz:orb(c,.20+.12*u,t*3,1.4);trail(np.linspace(c,h,16),.22,[CB_,CY,WH_],1.5);flare(h,.3,WH_,1.2*pulse(t,13.60,6))
            else:
                g=t-hz;w_=cl(g/.4);shock(mid,(-.7,-.6,.2),.2+3*w_,.3*(1-w_)+.01,GO,1.7*(1-w_));flare(mid,.7,GO*.4+WH_*.6,1.6*pulse(t,hz,5))
                for i in range(26):q=random.Random(i+3);p=mid+A([q.uniform(-1,1)*(.3+2.*g),q.uniform(-1,1)*(.3+2*g),.3+q.uniform(-.5,1.6)*g-4.9*g*g]);chunk(p,q.uniform(.05,.15),t*6+i,'goldm',(1,1,.35))
            if hz-.16<t<hz+.2:beam(e,mid,.12,.7,k=1.6)
            twink([(WX-.1,WY+u_,z-v_) for u_,v_ in((-3,5),(3,6),(-1,8),(-5,6.5))],t*1.4,.5);motes(t,(6,WY,z-3),60,(4,4,5),[GO,CY,WH_],.03,-.5);setl('stage',(1.6,1.0,.32),(WX-3,WY,z-6),8)
    elif t<15.72:   # ======== S11 couldn't even look at it
        s=t-14.42;mode='wall';z=58.;sw=kf(t,[(14.42,0.),(14.8,.25),(15.35,1.,'s'),(15.72,1.05)]);V_=P_(VS,root=(9.30,WY,z),yaw=-pi/2+.25,hip=(0,0,-.10),bend=.14,HR=kf(t,[(14.42,(-.30,-.20,-.10)),(14.75,(-.02,-.34,.27),'o'),(16,(-.03,-.33,.29))]),kR='open',fR=lp((-.3,-.5,.8),(.80,-.10,.30),sm(t,14.45,14.75)),nR=(.1,-1.,-.1),eR=(-1.,-.2,-.55),HL=(.40,.10,-.10),kL='open',fL=(.3,.3,.9),nL=(0,1,0),face=2 if t<14.7 else 10,hy=.30*sm(t,14.6,15.),hp=.16,wind=wnd(t,.10,.30,.35),wt=t*30)
        cam_=((7.35+.12*s,WY-.75+.20*s,z+1.42),(9.30,WY+.02,z+1.44),kf(t,[(14.42,44),(15.72,36)]));roll=-8+7*s;fs=2.8;md=('gold','cosmos',.3);tlx='goldin' if t>14.62 else 'cyan';pre=lambda:setwgold((WX+.3,WY-60.+13*sw,z),58.6)
        def fx(GK,*a):
            k_=sm(t,14.55,14.75);p=A([8.6,WY-1.6,z-.9]);glow(p,2.4,GO,1.2*k_);flare(A([8.4,WY-1.25,z+.35]),.45,GO*.4+WH_*.6,1.2*k_*(1+.1*nse(t,1)))
            for i in range(16):q=random.Random(i+9);a_=.55+q.uniform(-.6,.6)+.1*math.sin(t*3+i);d=A([q.uniform(-.1,.5),math.cos(a_),math.sin(a_)]);X.ribbon(np.linspace(p,p+d*5,8),np.linspace(.02,.32,8)*q.uniform(.4,1.),GO,.55*k_*(.7+.3*math.sin(t*9+i*2)),nz(CB[1]-p),(.0,.8))
            for i in range(34):q=random.Random(i+int(t*3+i*.21)*31);ph2=(t*3+i*.21)%1;p2=p+A([q.uniform(-.2,.7),0,0])+A([0,q.uniform(.5,1),q.uniform(0,1)])*ph2*3.6;streak(p2,p2+A([0,.35,.2]),.008,GO if i%2 else WH_,1.3*math.sin(pi*ph2)*k_)
            setl('stage',(2.2*k_,1.4*k_,.45*k_),(8.2,WY-2.,z),3.5);motes(t,(8.8,WY,z+1.4),36,(1.,1.2,.8),[GO,WH_*.7+GO*.3],.010,1.)
    elif t<17.02:   # ======== S12 up onto the spire
        s=t-15.72;mode='roof';ld=16.80;u=cl(s/(ld-15.72));p0=A([-5.5,-11.5,1.5]);p1=A([PX,SPY,BZ]);y=lp(p0,p1,u)+A([0,0,4.4*4*u*(1-u)*(.75)]);an=2*pi*sm(u,.12,.86);AIR=P_(VS,yaw=.55,tilt=an,HL=(.34,-.26,-.10),HR=(-.34,-.26,-.10),kL='fist',kR='fist',bend=.5,FL=(.16,-.30,.42),FR=(-.16,-.20,.46),knL=(.2,-1,0),knR=(-.2,-1,0),face=2);LAND=P_(VS,yaw=.55,hip=(0,0,-.26),bend=.34,HL=(.46,.05,.0),HR=(-.46,.05,.0),kL='open',kR='open',FL=(.20,-.05,0),FR=(-.20,.05,0),hp=-.10,face=6);V_=P_(AIR) if u<.86 else mix(P_(AIR,tilt=0.),LAND,sm(u,.86,1.)) if u<1 else P_(LAND,hip=(0,0,-.30+.10*sm(t,ld,17.02)));V_['root']=y;V_['wind']=wnd(t,.10,.30,.35*(1-u)+.08);V_['wt']=t*30
        cam_=((-4.2+.5*s,3.4-.5*s,1.3),kf(t,[(15.72,(-3.5,-9,6.)),(16.3,(-2.2,-8.4,9.0)),(16.85,(PX,-7.4,9.7)),(17.02,(PX,-7.4,9.8))]),kf(t,[(15.72,46),(16.8,32),(17.02,30)]));roll=kf(t,[(15.72,-8),(16.8,3),(17.02,2)]);md=('cosmos','gcos',.4);tlx='cyan'
        def fx(GK,*a):
            galaxy((30,-90,50),(-.2,.8,-.3),1.,0,0.);Q=np.array([lp(p0,p1,max(0,u-.02*i))+A([0,0,3.3*4*max(0,u-.02*i)*(1-max(0,u-.02*i))])+A([0,0,1.]) for i in range(20)]);trail(Q,.30,[CB_,CY,WH_],1.1*(1-sm(t,ld,17.)))
            if t>ld:shock(p1,(0,0,1.),.2+2.6*cl((t-ld)/.4),.14*(1-cl((t-ld)/.4))+.004,CY,1.5*(1-cl((t-ld)/.4)));sparks(p1,18,ld,t,CY,(0,0,.5),1.,(1,4),.4,3,6.,.014)
            motes(t,(0,-4,6),90,(7,6,5),[CY,WH_,GO],.03,.5);setl('stage',(.3,.8,1.0),(-4,-5,8),8)
    elif t<18.90:   # ======== S13 he stops running
        s=t-17.02;mode='roof';S_['gz']=BZ;K0=P_(VS,root=(PX,SPY,BZ),yaw=0,hip=(0,0,-.20),bend=.26,HL=(.44,.02,-.08),HR=(-.44,.02,-.08),kL='open',kR='open',FL=(.17,-.05,0),FR=(-.17,.05,0),hp=.0,face=6);K1=P_(K0,hip=(0,0,0),bend=.0,HL=(.28,-.04,-.45),HR=(-.28,-.04,-.45),kL='relax',kR='relax',hp=.10,face=10);K2=P_(K1,hp=-.30,hr=.08,face=0,hip=(.02,0,-.01));V_=pk(t,[(17.02,K0),(17.75,K1,'s'),(18.15,P_(K1)),(18.55,K2,'s'),(20,P_(K2,hp=-.32))]);V_['wind']=wnd(t,.22,.12,.05);V_['wt']=t*30
        a=-kf(t,[(17.02,2.55),(18.0,1.30,'s'),(18.9,.42,'o')]);R1=kf(t,[(17.02,2.7),(18.0,2.5),(18.9,1.85)]);cam_=((PX+R1*math.sin(a),SPY-R1*math.cos(a),BZ+kf(t,[(17.02,2.35),(18.0,1.6),(18.9,1.28)])),kf(t,[(17.02,(PX+.25,SPY-1.4,BZ-.2)),(17.9,(PX,SPY-.1,BZ+1.05)),(18.9,(PX,SPY,BZ+1.48))]),kf(t,[(17.02,62),(18.0,46),(18.9,32)]));roll=kf(t,[(17.02,-9),(18.9,3)]);fs=3.2 if t>18.3 else None;md=('cosmos','gcos',.4);tlx='cyan'
        def fx(GK,*a_):
            motes(t,(PX,SPY,BZ+1),60,(3,3,2),[CY,WH_,GO],.014,.4);e=GK['hc']+GK['HM']@A([.048,-.095,-.0]);k_=math.sin(pi*cl((t-18.52)/.34));spark(e+nz(CB[1]-e)*.05,.10*k_,CY*.4+WH_*.6,2.2,t*2);glow(e+nz(CB[1]-e)*.05,.10*k_,CY,1.)
            for i in range(22):q=random.Random(i);ph2=(t*.5+q.random())%1;p=A([-7+14*ph2,SPY+q.uniform(-4,3),BZ+q.uniform(-2.5,3)]);streak(p,p+A([1.4,0,.05]),.010,WH_*.7+CY*.3,.35*math.sin(pi*ph2),False)
    elif t<21.22:   # ======== S14 one last galaxy over the city
        s=t-18.90;mode='roof';S_['gz']=BZ;rl=19.62;H0=P_(VS,root=(PX,SPY,BZ),yaw=0,**PALM_UP,HL=(.28,-.04,-.45),hp=.05,face=0);H1=P_(H0,HR=(-.20,-.12,.46),fR=(-.1,-.2,1),nR=(0,-1,.3),kR='open',hp=-.34,bend=-.06,hr=.05,face=8);V_=pk(t,[(18.9,H0),(19.2,P_(H0,HR=(-.12,-.34,-.24))),(rl,H1,'i'),(22,P_(H1))]);V_['wind']=wnd(t,.16,.20-.5*pulse(t,rl,2),.10+.3*pulse(t,rl,2));V_['wt']=t*30
        cam_=(kf(t,[(18.9,(PX-.9,SPY+3.0,BZ+.75)),(rl,(PX-1.0,SPY+3.3,BZ+.6)),(21.22,(PX-1.3,SPY+4.6,BZ+.4),'o')]),kf(t,[(18.9,(PX,SPY-1,BZ+1.7)),(rl,(PX,SPY-2,BZ+2.1)),(20.4,(1.,SPY-14,BZ+8.6),'s'),(21.22,(1.,SPY-14,BZ+8.9))]),kf(t,[(18.9,48),(rl,52),(20.4,68),(21.22,68)]));roll=kf(t,[(18.9,-4),(rl,3),(21.22,-1)]);md=('gcos','cosmos',.6);tlx='cyan'
        def fx(GK,*a):
            h=GK['R']['h']+A([0,-.03,.13])
            if t<rl:orb(h,.085+.03*sm(t,19.0,rl),t*1.5,1.2)
            else:
                u=eo(t,rl,20.75,2.2);far,n,R0=SKYG;c=lp(h,far,u**1.4);R_=.12+R0*u**1.7;galaxy(c,lp((0,.9,-.2),n,min(1,u*1.3)),R_,t*(1.1-.5*u),1.2+.6*pulse(t,rl,2));glow(c,R_*.9+.3,CB_*.7+CY*.3,.4);streak(h,c,.05+.9*u*(1-u),CY,1.4*(1-u)) if u<.98 else None;flare(h,.35,WH_,1.5*pulse(t,rl,4))
                for k in range(3):w_=cl((t-20.0-.2*k)/1.0);(shock(far*u,n,6+60*w_,4*(1-w_)+.1,[WH_*.6+CY*.4,CY,CB_][k],1.4*(1-w_)) if 0<w_<1 else None)
                for i in range(40):q=random.Random(i+40);ph2=(t*.6+q.random())%1;p=A([q.uniform(-20,20),SPY-q.uniform(4,34),BZ-14+30*ph2]);streak(p,p+A([0,-.2,2.2]),.045,CY if i%2 else WH_*.8,.8*math.sin(pi*ph2)*sm(t,20.,20.6))
            motes(t,(0,SPY-3,BZ+2),70,(5,5,4),[CY,WH_,VI_*1.3],.026,.9);setl('stage',(.3,1.,1.3),(0,SPY-6,BZ+6),12)
    elif t<22.44:   # ======== S15 cars float
        s=t-21.22;u=ei(t,21.26,22.6,1.7);cam_=((.6-.3*s,-12.6+1.0*s,.55+.5*s),(-.1,4,kf(t,[(21.22,2.2),(22.44,6.2)])),60);roll=-5+7*s;md=('gcos','cosmos',.7);tlx='cyan'
        def pre():
            setwgold((0,40.,0),35.5);L=[];TG_=((-2.1,1.0,5.2),(2.0,-3.0,3.3),(2.9,8.5,8.6),(-3.2,10.5,10.),(-3.0,-5.0,2.5),(.6,14.,6.8))
            for i,((x,y,z),r_) in enumerate(CAR0):
                sg=-1 if i%2 else 1;x,y=[(-3.4,1.),(3.2,-3.),(4.2,9),(-4.6,11),(-4.,-5.),(1.8,14)][i];a_=TG_[i];w_=min(1,u*1.05);L.append(((x+(a_[0]-x)*w_,y+(a_[1]-y)*w_,(.55 if i==2 else 0)+a_[2]*u+.12*math.sin(t*3+i)*w_),(r_[0]+.7*sg*u,r_[1]+.9*u*(-sg)-(.9 if i==2 else 0)*0,r_[2]+.8*u*sg)))
            carsat(L)
        def fx(*a):
            galaxy((-3,62,62),(.05,-.62,-.78),44,t*.6,1.25);debris(s*1.2,111,46,((-6,6),(-7,16),(.0,1.6)),(0,-.2,3.6),'conc',(.04,.22),2.);debris(s*1.2,112,20,((-5,5),(-6,10),(.0,1.)),(0,-.2,4.4),'goldm',(.03,.12),3.)
            for i in range(60):q=random.Random(i+40);ph2=(t*1.1+q.random())%1;x=q.uniform(-7,7);y=q.uniform(-7,26);streak((x,y,.1+11*ph2),(x,y,1.3+11*ph2),.022,CY if i%2 else WH_*.8,1.*math.sin(pi*ph2))
            for k in range(3):w_=((t*1.3+k/3)%1);shock(A([0,2,.05]),(0,0,1.),.6+9*w_,.3*(1-w_),CY,1.*(1-w_))
            for (x,y,z),r_ in[(tuple(e.location),0) for e in CARS]:glow(A([x,y,z-.1]),1.9,CY,.35*u)
            motes(t,(0,2,3),90,(6,9,4),[CY,WH_,GO],.03,1.4);setl('stage',(.35,1.1,1.4),(0,2,9),16)
    elif t<24.72:   # ======== S16 ten thousand windows
        s=t-22.44;mode='roof';S_['gz']=BZ;V_=P_(VS,root=(PX,SPY,BZ),yaw=0,HL=(.42,-.10,.10),HR=(-.24,-.10,.46),kL='open',kR='open',fL=(.4,-.4,.8),fR=(-.1,-.2,1),nR=(0,-1,.3),hp=-.28,bend=-.06,face=8,wind=wnd(t,.10,.10,.35),wt=t*30)
        cam_=(kf(t,[(22.44,(-4.9,-2.6,9.3)),(24.72,(-4.2,-1.4,9.6))]),kf(t,[(22.44,(1.,-26,-2.)),(23.4,(1.,-26,9)),(24.72,(1.4,-26,17.0))]),kf(t,[(22.44,62),(24.72,66)]));roll=kf(t,[(22.44,8),(24.72,-4)]);md=('gcos','cosmos',.7);tlx='cyan'
        def fx(GK,*a):
            far,n,R0=SKYG;galaxy(far,n,R0*1.02,t*.62,1.2);panes(t,(0,0,0),22.1);motes(t,(0,-16,6),90,(14,10,12),[CY,WH_,VI_*1.3],.07,1.2);setl('stage',(.3,1.,1.3),(0,-14,14),24)
            for i in range(50):q=random.Random(i+40);ph2=(t*.9+q.random())%1;p=A([q.uniform(-24,24),-q.uniform(12,36),-26+50*ph2]);streak(p,p+A([0,0,3.]),.05,CY if i%2 else WH_*.8,.7*math.sin(pi*ph2))
            [sparks(A([x,-10.4,z]),22,22.55+.09*i,t,WH_*.6+CY*.4,(0,-1,.6),1.,(2,9),.8,i,3.,.04) for i,(x,z) in enumerate(((-9,-3),(3,-6),(9,-2),(-3,-9),(6,-12)))]
    elif t<27.32:   # ======== S17/S18 his eyes go wide. "don't look up!"
        mode='roof';sp=t>=SPL[0];s=t-24.72;lk=sm(t,24.95,25.45);M_=P_(MS,root=tuple(MR),yaw=.10,hp=.12-.34*lk,hy=-.12*lk,HL=(.42,-.10,-.44),HR=(-.42,-.10,-.44),kL='claw',kR='claw',face=(0 if t<25.05 else 6 if t<25.36 else 3) if t<26.1 else 11,wind=wnd(t,.14,.10,.10),wt=t*30)
        if sp:M_=P_(M_,yaw=-.75,hp=-.02,hy=-.25,HL=(.50,-.40,.02),kL='open',fL=(.2,-.7,.7),bend=.12,face=talk(t,'M',11,3,11))
        cam_=((3.0-.45+.18*s,-.55+.12*s,1.62),(3.0,1.4,1.86),kf(t,[(24.72,36),(25.3,34),(25.45,27,'o'),(26.32,25)])) if not sp else ((2.35,-.02,1.80),(2.98,1.40,1.86),36);roll=kf(t,[(24.72,4),(26.3,-3)]) if not sp else 0;fs=2.6 if not sp else None;md=('gcos','redsky',.25);tlx='red' if not sp else 'both'
        if sp:
            u=sm(t,26.45,27.25);B_=P_(BS,root=tuple(TR),hp=.24-.62*u,hy=.10*(1-u),wt=t*30);S_['split']=dict(a='M',b='B',cam=((-2.4,-4.6,7.0),(-3.0,2.6,7.05+.25*u),23),md=('gold','cosmos',.35),tl='gold')
        def fx(GK,GT,GB):
            if not sp:
                panes(t,(0,0,0),22.1,sel=lambda P:P[:,1]>3);far=(-6,60,40);galaxy(far,(0,-.85,-.5),30,t*.6,.8);motes(t,(3,1,1.9),46,(1.2,1.4,.9),[CY,WH_,RD],.010,1.2);setl('stage',(.4,1.2,1.5),(2.,-1.5,5),4)
                if t>25.36:k_=pulse(t,25.38,5);p=GT['hc']+CB[0][:,0]*.30+CB[0][:,1]*.30;[streak(p+(CB[0][:,0]*math.cos(a_)+CB[0][:,1]*math.sin(a_))*.05,p+(CB[0][:,0]*math.cos(a_)+CB[0][:,1]*math.sin(a_))*(.09+.05*k_),.008,WH_,2.*sm(t,25.36,25.42)*(1-sm(t,25.9,26.1))) for a_ in(.2,.8,1.4)]
            else:halofx(GB,t,.9);eyefx(GB,t,1.);motes(t,(3,.6,1.9),20,(.8,.8,.6),[RD,OR,CY],.008,1.2);motes(t,(-3,0,7),30,(2,2,1.4),[GO,WH_],.02,.7);panes(t,(0,0,0),22.1,sel=lambda P:P[:,1]>6)
    elif t<29.36:   # ======== S19 too late. snap
        s=t-27.32;mode='roof';S_['gz']=BZ;sn=28.56;A0=P_(VS,root=(PX,SPY,BZ),yaw=.0,HL=(.28,-.04,-.45),HR=(-.27,-.10,-.38),face=0,hp=.06,hr=.06);A1=P_(A0,HR=(-.235,-.25,.10),kR='claw',fR=(.15,-.35,1.),nR=(.75,-.55,.1),eR=(-.8,.0,-.8),hr=.10,face=0);A2=P_(A1,kR='fist',HR=(-.235,-.26,.085),face=8);V_=pk(t,[(27.32,A0),(27.62,A0),(27.98,A1,'o'),(28.50,P_(A1,HR=(-.235,-.25,.11))),(sn,A2,'i'),(30,A2)]);V_['wind']=wnd(t,.16,.10+.5*pulse(t,sn,3),.06+.2*pulse(t,sn,3));V_['wt']=t*30;V_['face']=0 if t<sn else 8 if t>sn+.5 else 7
        cam_=(kf(t,[(27.32,(PX-.42,SPY-2.3,BZ+1.35)),(28.4,(PX-.16,SPY-1.75,BZ+1.46)),(sn,(PX-.17,SPY-1.62,BZ+1.46)),(29.36,(PX-.16,SPY-1.95,BZ+1.44),'o')]),kf(t,[(27.32,(PX,SPY,BZ+1.40)),(28.4,(PX-.07,SPY,BZ+1.45)),(29.36,(PX-.05,SPY,BZ+1.45))]),kf(t,[(27.32,36),(28.4,30),(29.36,31)]));roll=kf(t,[(27.32,5),(28.4,-4),(29.36,-2)]);fs=3.;md=('gcos','cosmos',.7);tlx='cyan'
        def fx(GK,*a):
            panes(t,(0,0,0),22.1,sel=lambda P:P[:,1]>4);p=GK['R']['h']+A([.02,-.07,.05]);galaxy((8,60,46),(0,-.8,-.55),34,t*.6,.8);k_=sm(t,28.05,28.5)*(t<sn);spark(p,.05+.03*k_,CY*.5+WH_*.5,1.6*k_,t*6);glow(p,.22,CY,.7*k_)
            if t>=sn:g=t-sn;flare(p,.10+.34*pulse(t,sn,6),WH_,1.8*pulse(t,sn,3.2));[shock(p,(0,-1,.05),.04+2.2*cl((g-.07*i)/.5),.06*(1-cl((g-.07*i)/.5))+.002,[WH_,CY,CY][i],1.8*(1-cl((g-.07*i)/.5))) for i in range(3) if g>.07*i];sparks(p,34,sn,t,CY,(0,-.6,.3),1.,(.8,3.4),.5,5,2.,.006)
            motes(t,(PX,SPY,BZ+1.4),50,(1.2,1.2,.9),[CY,WH_,CB_],.009,1.);setl('stage',(.35,1.1,1.4),tuple(p),1.8)
    elif t<31.22:   # ======== S20 every window became a mirror
        s=t-29.36;mode='roof';S_['gz']=BZ;tm=29.66;EY=A([-3.0,1.4,7.1]);V_=P_(VS,root=(PX,SPY,BZ),yaw=pi-.45,HL=(.44,-.10,-.02),HR=(-.44,-.10,-.02),kL='open',kR='open',fL=(.6,-.4,.5),fR=(-.6,-.4,.5),hp=.05,face=8,wind=wnd(t,.18,.10,.12),wt=t*30)
        cam_=(kf(t,[(29.36,(-2.6,1.6,7.3)),(31.22,(-2.2,.2,7.5))]),kf(t,[(29.36,(.0,-26,15.5)),(30.2,(1.,-26,18.5)),(31.22,(2.,-26,20.))]),kf(t,[(29.36,70),(31.22,62)]));roll=kf(t,[(29.36,-6),(31.22,3)]);md=('gcos','cosmos',.8);tlx='cyan'
        def fx(GK,*a):
            far,n,R0=SKYG;galaxy(far+A([0,-14,6]),n,R0,t*.7,.85);panes(t,EY,22.1,tm,cen=(-2,-2,5));w_=cl((t-tm)/.9);c=GK['ch'];shock(c,(0,1,.1),.4+26*w_,2.2*(1-w_)+.02,WH_*.6+CY*.4,1.6*(1-w_)) if 0<w_<1 else None;flare(c,.8,WH_,1.5*pulse(t,tm,4));motes(t,(0,-10,10),70,(12,9,8),[GO,WH_,CY],.06,.7);setl('stage',(.4,1.,1.3),(0,-8,14),18)
    elif t<33.02:   # ======== S21 the titan saw itself
        s=t-31.22;mode='roof';gt=32.12;B_=mix(P_(BS,root=tuple(TR),hp=-.12),statue(t),sm(t,31.9,32.6));B_['wt']=min(t,32.7)*30;gR=0 if t<gt else .4+8.4*ei(t,gt,33.05,1.4);cam_=(kf(t,[(31.22,(.55,8.6,8.6)),(33.02,(.0,7.2,8.2))]),kf(t,[(31.22,(-3.2,-4,6.9)),(33.02,(-3.3,-4,7.1))]),kf(t,[(31.22,52),(33.02,44)]));roll=kf(t,[(31.22,5),(33.02,-2)]);md=('gold','cosmos',.5);tlx='gold';EY=TR+A([0,-1.2,7.0])
        def pre():setgold(tuple(TR+A([0,-.6,7.2])),gR)
        def fx(GK,GT,GB):
            u=back(t,31.18,31.55,1.2);BI=lambda p,d=(0,0,0):nz(nz(CB[1]-A(p,float))+nz(EY+A(d,float)-A(p,float)));mirrors([(p,BI(p,d),w_*u,h_*u,ro) for p,w_,h_,ro,d in(((-3.3,-4.6,7.0),3.1,3.7,.03,(0,0,-.6)),((2.6,-5.0,10.4),1.7,2.1,-.22,(0,0,-.3)),((2.7,-5.4,4.4),1.6,2.,.18,(0,0,-.8)),((-9.0,-4.2,10.6),1.7,2.1,.25,(0,0,-.3)),((-8.9,-4.8,4.6),1.6,1.9,-.15,(0,0,-.8)))])
            panes(t,EY,22.1,29.66,cen=(-2,-2,5),sel=lambda P:P[:,1]<-9);halofx(GB,t,.7);e=eyeof(GB);k_=sm(t,31.9,32.15)*(1-sm(t,32.6,32.95));mp=A([-3.5,-5.1,7.0]);beam(e,mp,.12,.35,k=1.4*k_);beam(mp,e,.10,.8,k=1.6*sm(t,32.02,32.2)*(1-sm(t,32.6,32.95)));flare(mp,.8,GO*.5+WH_*.5,1.3*k_);motes(t,(-3,-1,7),50,(4,4,3),[GO,WH_,CY],.03,.7);twink([e+A([.3,.8,1.]),e+A([1.2,1.4,-.8]),e+A([-1.2,1.4,-.6])],t*1.4,.5) if t>32.4 else None;setl('stage',(1.6,1.0,.32),tuple(e),5)
    elif t<36.22:   # ======== S22/S23 one golden statue. then dust
        mode='roof';a_=t<34.72;s=t-33.02;s2=t-34.72;B_=statue(t);B_['wt']=32.7*30;dz=1e5 if t<34.95 else kf(t,[(34.95,9.9),(35.95,.0,'l')]);cam_=(kf(t,[(33.02,(-6.7,-6.6,1.0)),(34.72,(-4.6,-7.0,1.4))]),(-3.0,2.6,kf(t,[(33.02,4.6),(34.72,3.9)])),kf(t,[(33.02,54),(34.72,48)])) if a_ else ((-1.1+.5*s2,-6.6+.5*s2,2.0),(-2.7+.3*s2,2.6,4.1+.3*s2),54);roll=kf(t,[(33.02,-6),(34.72,2)]) if a_ else 3-3*s2;md=('gold','gcos',.6);tlx='gold';EY=TR+A([0,-1.2,7.0])
        def pre():setgold(tuple(TR+A([0,-.6,7.2])),kf(t,[(33.02,8.8),(33.3,13.)]));setdz(dz)
        def fx(GK,GT,GB):
            panes(t,EY,22.1,29.66,fall=34.9,cen=(-2,-2,5),sel=lambda P:P[:,1]>4.5);e=eyeof(GB)
            if a_:w_=cl((t-33.12)/.7);shock(TR+A([0,-.8,4]),(-.3,-1,.1),.5+9*w_,1.2*(1-w_)+.01,GO,1.6*(1-w_)) if 0<w_<1 else None;flare(e+A([0,-.3,.3]),1.0,WH_*.6+GO*.4,1.6*pulse(t,33.12,3));twink([TR+A(p,float) for p in((-1.4,-1.2,5.6),(1.5,-1.2,5.4),(.2,-1.3,4.6),(-.9,-1.,2.),(1.,-1.,2.2),(0,-1.2,7.9),(-2.,-1.8,5.),(1.9,-1.6,4.6))],t*1.1,.75,2.2);setl('stage',(1.5,.95,.3),(-3,-3,5),7)
            else:
                V=titan_pts();r_=np.random.RandomState(9);rd=r_.rand(len(V),4);T0=34.95+(9.9-np.clip(V[:,2]+rd[:,3]*2.4,0,9.9))/9.9*1.0;Y['goldm'].q.show_render=False
                for i in range(len(V)):
                    g=t-T0[i]
                    if g<0 or g>1.25:continue
                    p=V[i]+A([2.2*g+3.2*g*g,-.6*g+(rd[i,0]-.5)*1.6*g,(rd[i,1]*1.5-.1)*g+.7*math.sin(3*g+i)*g]);z_=(1-g/1.25)
                    if np.linalg.norm(p-CB[1])<2.2:continue
                    if i%3:spark(p,(.05+.09*rd[i,2])*z_+.005,GO if i%2 else WH_*.6+GO*.4,1.5,i)
                    else:chunk(p,(.04+.11*rd[i,2])*z_,t*5+i,'golds')
                (glow(A([-3,1.6,max(.5,dz-1.4)]),3.2,GO,.8),setl('stage',(1.8,1.15,.36),(-3,0,max(.5,dz-1.4)),6)) if dz<50 else None
            motes(t,(-2,-1,4),100,(5,4,4),[GO,WH_*.7+GO*.3,CY],.034,.7)
    elif t<38.24:   # ======== S24 Vael smiled. he'd won
        s=t-36.22;mode='roof';D1=P_(VS,root=(0,-2,0),yaw=.12,HL=(.28,-.03,-.45),HR=(-.27,-.05,-.46),hp=-.08,hr=.06,face=10,hip=(.02,0,-.01));D2=P_(D1,hr=.10,face=7,hp=-.02);D3=P_(D2,face=0,hy=-.10,hp=.0,hip=(-.02,0,-.01));V_=pk(t,[(36.22,D1),(36.7,D2,'s'),(37.3,P_(D2,hr=.08)),(37.62,D3,'s'),(40,D3)]);V_['wind']=wnd(t,.16,.12,.03);V_['wt']=t*30;cam_=((.62-.42*s,-5.35+.20*s,1.05+.08*s),(.02,-2,1.28),kf(t,[(36.22,40),(38.24,33)]));roll=-3+2*s;fs=3.;md=('gcos','duel',.62);tlx='dusk'
        def fx(GK,*a):panes(t,TR+A([0,-1.2,7]),22.1,29.66,fall=34.9,cen=(-2,-2,5),sel=lambda P:(P[:,1]>.5)&(P[:,2]>.15),eyek=max(0,1-(t-35.5)/1.5));motes(t,(0,-1,1.6),120,(3.,2.6,1.8),[GO,GO2,WH_*.7+GO*.3,CY],.020,-.35);glow(A([-3,60,14]),42,C('#ffb066'),.6)
    elif t<39.82:   # ======== S25 but his galaxy was gone
        s=t-38.24;mode='roof';go=39.05;V_=P_(VS,root=(0,-2,0),**PALM_UP,HL=(.27,-.05,-.46),hp=.16,hy=-.06,face=0 if t<38.95 else 11,wind=wnd(t,.10,.08,.04),wt=t*30);a=-.55+.45*s/1.58;o=A([-.10,-2.40,1.345]);R1=1.08-.16*sm(t,38.24,39.6);cam_=((o[0]+R1*math.sin(a),o[1]-R1*math.cos(a),o[2]+.14),(o[0]+.03,o[1]+.05,o[2]+.085),36);roll=-4+4*s;fs=3.;foc=R1;md=('gcos','duel',.55);tlx='dusk'
        def fx(GK,*a_):
            hm=GK['R']['h']+A([0,-.035,.125]);fl_=1. if t<38.5 else (.55+.45*math.sin(t*41)*math.sin(t*23)) if t<go else 0;R_=.085*(1-.45*sm(t,38.35,go))
            if t<go:orb(hm,R_,t*(1.-.5*sm(t,38.4,go)),max(.12,fl_)*(1-.5*sm(t,38.4,go)))
            else:g=t-go;shock(hm,(0,-1,.1),.03+.5*cl(g/.35),.012*(1-cl(g/.35))+.001,CY,1.*(1-cl(g/.35)));[streak(hm+A([.02*math.sin(i*2+t*3),0,.05*i*g*3+.02*i]),hm+A([.02*math.sin(i*2+t*3+.6),0,.05*i*g*3+.02*i+.05]),.006,CB_*.6+WH_*.4,.8*(1-cl(g/.75))) for i in range(6)];sparks(hm,16,go,t,CY,(0,-.2,.5),1.,(.2,.9),.6,5,2.5,.003)
            motes(t,(-.1,-2.2,1.35),30,(.7,.7,.45),[GO,WH_,CY],.005,-.5);glow(A([-3,60,14]),42,C('#ffb066'),.6)
    elif t<41.66:   # ======== S26 and Morvath was already moving
        s=t-39.82;mode='roof';go=40.12;y=8.6-8.0*ei(t,go,41.72,1.5);r_=sm(t,go,go+.2);ph=max(0,t-go)*15.5;trn=sm(t,41.0,41.3);V_=P_(VS,root=(-.42,-1.5,0),yaw=.05-.55*trn,HR=lp((-.10,-.36,-.16),(-.30,-.18,-.20),trn),kR='open',fR=(.20,-.95,.10),nR=(.05,.10,1.),HL=(.28,-.04,-.44),hp=.18-.14*trn,hy=-.05-.75*trn,face=11 if t<41.05 else 3,wind=wnd(t,.12,.12-.3*trn,.05),wt=t*30)
        M_=mix(P_(MS,hip=(0,0,-.30),bend=.38,twist=-.40,HR=(-.40,.16,-.20),HL=(.30,-.40,-.10),FL=(.26,-.34,0),FR=(-.24,.34,0),fpR=.5,face=2,hp=-.18),run(MS,ph,.52,HR=(-.42,.10,.10),fR=(-.4,.3,.85),HL=(.34,-.36,-.12),kL='claw',twist=-.55,tilt=.30,hp=-.42,hy=.35,face=1),r_);M_['root']=A([1.05-.55*sm(t,go,41.6),y,.05*r_]);M_['wind']=wnd(t,.05,.10+.62*r_,.14);M_['wt']=t*30
        cam_=((.02-.06*s,-5.2+.25*s,1.05),(.12,1.,1.28),kf(t,[(39.82,44),(41.66,38)]));roll=kf(t,[(39.82,2),(41.2,-3),(41.66,-6)]);md=('gcos','redsky',.35+.35*sm(t,40,41.6));tlx='red'
        def fx(GK,GT,GB):
            h=GT['R']['h'];glow(h,.7,RD2,1.*r_+.3);Q=[np.array([h+A([.05*i*math.sin(j*.5+t*30),.30*j,.03*j*math.sin(j*.7+i)]) for j in range(14)]) for i in range(4)];[X.ribbon(q_,.08*np.linspace(1,0,14)*(1-.2*i)+1e-4,[RD2,RD,OR,WH_][i],1.4*r_,CB[0][:,2]) for i,q_ in enumerate(Q)];arc(h+A([0,-.10,.10]),nz(A([.2,-.8,.6])),nz(A([.9,.1,.3])),.42,-1.2,1.4,.050,RD,1.5*r_)
            for i in range(34):q=random.Random(i);a=q.uniform(0,6.28);R1=q.uniform(1.6,4.);y1=((q.random()*22+t*26)%22)-3;p=A([R1*math.cos(a),18-y1,1.3+R1*math.sin(a)]);streak(p,p+A([0,2.4,0]),.016,OR if i%2 else RD,.8*r_) if p[2]>.1 and p[1]>-3.4 else None
            for k in range(8):
                t0=go+.10+k*.18;yk=8.6-8.0*ei(t0,go,41.72,1.5)
                if t>t0:smoke_(A([.9+(-1)**k*.13-.4*sm(t0,go,41.6),yk+.2,.03]),t,t0,6,.7,.12)
            redstorm((4,60,24),(0,-1,-.2),34,-t*.5,.8);motes(t,(0,0,1.4),50,(2.4,2.4,1.4),[RD,OR,GO],.016,1.2)
    elif t<43.93:   # ======== S27 0.01 s, the other way round
        T0=42.06;mode='roof';frz=t<T0;tt=T0 if frz else t;s=max(0,t-T0);pw=sm(t,42.7,43.9);V_=P_(VS,root=(-.62-.05*pw,0,0),yaw=1.18,twist=.10,hy=-.55,hp=.02-.12*pw,bend=.04-.16*pw,HR=(-.20,-.30,-.20+.06*pw),kR='open',fR=(-.1,-.6,.6),nR=(.2,-.6,.4),HL=(.34,-.12,-.16),kL='open',fL=(.3,-.6,.5),FL=(.22,-.12,0),FR=(-.18,.24,0),fyR=-.6,hip=(0,.03*pw,-.05),face=3,wind=(A([-.24,.10,.10]) if frz else wnd(t,-.30-.3*pw,.10,.10)),wt=tt*30)
        M_=P_(MS,root=(.62-.10*eo(t,T0,43.9,1.4),.04,.0),yaw=-1.16,tilt=.10,hip=(0,-.05,-.18),bend=.20,twist=.45+.10*pw,HR=(-.02,-.60,.0),fR=(0,-1,.05),kR='fist',HL=(.44,.20,-.24),kL='fist',FL=(.22,-.40,0),FR=(-.18,.46,.04),fpR=.5,fyL=.2,fyR=-.5,face=2 if t<43.2 else 1,hy=.10,hp=-.02,wind=(A([.40,.12,.10]) if frz else wnd(t,.45,.12,.10)),wt=tt*30)
        a=kf(t,[(41.66,-.03),(T0,.0),(43.93,.62)]);R1=kf(t,[(41.66,4.25),(T0,4.17),(42.4,3.95,'o'),(43.93,3.3)]);cam_=((.13+R1*math.sin(a),-R1*math.cos(a),1.10),(.13,0,1.32),50);roll=0 if frz else -3*math.sin(s*.9);md=('stop','redsky',.45) if frz else('stop','redsky',.45+.45*sm(t,T0,42.8));tlx='both' if frz else 'red'
        def fx(GK,GT,GB):
            o=GT['R']['h']+GT['R']['f']*.10;X0=nz(GT['R']['f']);glow(o,.40+.5*pw,RD2,.9);debris(1.0+s*.25+pw*s*.35,71,34,((-3.4,3.4),(-1.8,4.4),(.0,2.)),(0,0,.8),'conc',(.03,.12),1.);debris(1.+s*.3,72,16,((-2.4,2.4),(-1.6,2.4),(.3,2.4)),(0,0,.2),'golds',(.02,.05),1.)
            if frz:
                M=CB[0];k_=back(t,41.68,41.81,2.);p=A([.13,-.62,2.20])
                for q,dz in((NUM[0],.0),(NUMB,-.02)):q.location=tuple(p+M[:,2]*dz);q.rotation_euler=CO.rotation_euler;q.scale=(k_,)*3
                glow(p-M[:,2]*.1,1.0,RD2,.55);X.ribbon(np.linspace(p-M[:,0]*.75-M[:,1]*.24,p+M[:,0]*.75-M[:,1]*.24,10),.010,RD2,1.6,M[:,2],(.3,.3));motes(41.7,(0,0,1.4),60,(2.4,1.8,1.4),[RD,WH_,OR],.014,1.);arc(o+A([.25,-.05,0]),A([0,0,1.]),nz(A([.8,-.5,0])),.40,-1.2,1.2,.04,RD,1.5)
            else:
                for i in range(4):w_=((s*.95+i/4)%1);shock(o,X0,.10+(1.1+1.*pw)*w_,.040*(1-w_)+.003,RD if i%2 else OR*.5+WH_*.5,(1.+.8*pw)*(1-w_)*min(1,s*5))
                w_=cl(s/.7);shock(A([0,0,.04]),(0,0,1.),.4+7*w_,.6*(1-w_)+.005,RD,1.4*(1-w_));flare(o+A([0,-.1,0]),.14+.22*pw+.03*nse(t,2),WH_*.7+OR*.3,.7+.9*pw+1.2*pulse(t,T0,5))
                for i in range(int(12+26*pw)):q=random.Random(i+20);ph2=(t*(1.+.8*pw)+q.random())%1;a_=q.uniform(0,6.28);R2=.25+1.9*(1-ph2);s1=nz(np.cross(X0,A([0,0,1.])));d=s1*math.cos(a_+ph2*2)+A([0,0,1.])*math.sin(a_+ph2*2)-X0*q.uniform(-.2,.7);p=o+d*R2;streak(p,p+d*.22+np.cross(X0,d)*.10,.012,[RD,WH_,OR][i%3],1.3*math.sin(pi*ph2)) if p[2]>.05 else None
                for i in range(4):arc(o+X0*.05,nz(np.cross(X0,A([0,0,1.]))),A([0,0,1.]),.30+.14*i,t*(9+i)*(-1)**i,t*(9+i)*(-1)**i+2.4,.024+.02*pw,RD if i%2 else RD2,1.3)
                motes(t,(0,0,1.3),50,(2.2,1.6,1.4),[RD,WH_,OR],.014,1.6);setl('stage',tuple(x*(.8+1.3*pw) for x in(1.4,.5,.35)),tuple(o),2.6)
    elif t<45.05:   # ======== S28 the hit
        b=44.0;s=t-b;mode='roof';M_=P_(MS,root=(0,-3.4,0),yaw=pi,twist=.55+.10*pulse(t,b,4),HR=(.0,-.53,.0),fR=(0,-1,0),kR='fist',HL=(.44,.20,-.20),FL=(.28,-.34,0),FR=(-.24,.34,0),fyR=-.6,hip=(0,-.04,-.18),bend=.18,hp=.04,face=2,wind=wnd(t,.06,.30+.55*pulse(t,b,1.6),.12+.2*pulse(t,b,2)),wt=t*30);y=-2.05+(0 if s<0 else 3.2*s+7.*s**1.6);z=.10+max(0,s)*1.9-max(0,s)**2*1.2
        V_=P_(VS,root=(-.05,y,z),yaw=0,tilt=-.35-.35*cl(s),bend=.65,HR=(-.36,-.44,.05),HL=(.40,-.44,.02),kR='open',kL='open',FL=(.22,-.46,.30),FR=(-.20,-.36,.22),hip=(0,.10,0),face=3 if s<.3 else 2,hp=.22,wind=wnd(t,.05,-.75,.10),wt=t*30)
        cam_=(kf(t,[(43.93,(.95,-5.5,1.05)),(b,(.95,-5.6,1.0)),(44.38,(1.0,-7.0,.75),'o'),(45.05,(.60,-6.5,.85))]),kf(t,[(43.93,(-.1,-1,1.45)),(44.3,(-.15,2,1.7),'o'),(45.05,(-.1,7,2.0))]),kf(t,[(43.93,42),(44.25,64,'o'),(45.05,54)]));roll=kf(t,[(43.93,4),(44.3,-7,'o'),(45.05,-2)]);md=('redsky','stop',.25);tlx='red'
        def fx(GK,GT,GB):
            o=GT['R']['h']+A([0,.13,.02]);Y0=A([0,1.,.05]);u=eo(t,b,44.7,2.4);fd=1-sm(t,44.7,45.05)*.6
            if s<0:glow(o,.9,RD2,1.3);flare(o,.3,WH_,1.4)
            else:
                redstorm(o+A([0,.5+2.6*u,.25*u]),(0,-1,.05),.15+4.6*u,3-7*s,1.2*fd);L_=2+20*eo(t,b,44.8)
                for i in range(12):j=np.linspace(0,1,40);R_=(.10+.42*(i%4)/3+.95*j**.7*(.5+.5*(i%3)/2))*min(1,s*7+.2);a_=i*2.4+j*11+t*17;Q=o+j[:,None]*L_*Y0+np.stack([np.cos(a_)*R_,0*j,np.sin(a_)*R_],1);X.ribbon(Q,(.03+.11*j)*(1-.5*(i%2)),[RD,WH_,OR,RD2][i%4],1.15*fd*(1-j*.55),nz(CB[1]-o),(.03,.25))
                X.ribbon(o+np.linspace(0,1,20)[:,None]*L_*Y0,.26*np.linspace(.5,1.5,20)*(1+.1*nse(t,3)),RD2*.6+OR*.4,1.2*fd,A([1.,-.2,.2]),(.02,.3))
                for k in range(5):w_=cl((s-.07*k)/.8);(shock(o+Y0*(1.0+3.2*k*min(1,s*3)),Y0,.3+(4.5-.5*k)*w_,.5*(1-w_)+.01,WH_*.5+RD*.5,1.7*(1-w_)) if 0<w_<1 else None)
                shock(A([0,-3,.05]),(0,0,1.),.5+13*eo(t,b,44.8),1.*(1-eo(t,b,44.8))+.01,RD,1.5*(1-eo(t,b,44.8)));flare(o,1.1+.4*nse(t,2),WH_,1.*pulse(t,b,3)+.4*fd)
                for i in range(30):q=random.Random(i+5);a1=s-q.uniform(0,.5);sd=q.choice((-1,1));p=A([sd*q.uniform(.5,1.4),-2+12*(s-a1),.05])+A([sd*q.uniform(1.5,4.5),q.uniform(2,8),q.uniform(3,8)])*max(0,a1)-A([0,0,4.9*max(0,a1)**2]);chunk(p,q.uniform(.05,.20),t*7+i,'conc') if a1>0 and p[2]>.05 else None
            motes(t,(0,1,2.),50,(3.5,5,2.),[RD,WH_,OR],.026,1.6);setl('stage',tuple(x*(1.2+1.6*pulse(t,b,2)) for x in(1.5,.55,.4)),(0,0,2.2),8)
    elif t<46.36:   # ======== S29 sliding to a stop
        s=t-45.05;mode='roof';u=eo(t,45.05,45.80,2.);y=-.4+3.4*u;K0=P_(VS,yaw=0,hip=(0,.06,-.26),tilt=-.10,bend=.44,HL=(.36,-.34,-.06),HR=(-.34,-.36,-.10),kL='claw',kR='claw',FL=(.24,-.46,0),FR=(-.22,-.06,0),fpL=-.10,face=2,hp=.04);K1=P_(K0,hip=(.03,.02,-.14),tilt=0,bend=.36,HL=(.30,-.16,-.42),HR=(-.10,-.24,-.24),FL=(.20,-.14,0),FR=(-.20,.10,0),fpL=0,face=10,hp=.18,hr=.10);V_=pk(t,[(45.05,K0),(45.72,K0),(46.05,K1,'s'),(46.36,P_(K1,hip=(-.03,.02,-.17),hr=-.05))]);V_['root']=A([0,y,0]);V_['wind']=wnd(t,.08,-.10-.45*(1-u),.05);V_['wt']=t*30
        cam_=(kf(t,[(45.05,(2.5,-3.0,.42)),(46.36,(1.9,-.55,.80),'o')]),kf(t,[(45.05,(-.3,.4,1.0)),(45.5,(-.1,2.0,1.0)),(46.36,(0,3.0,1.12),'o')]),kf(t,[(45.05,54),(46.36,40)]));roll=kf(t,[(45.05,8),(46.36,1)]);md=('redsky','dawn',.25+.45*sm(t,45.1,46.3));tlx='dusk'
        def fx(GK,*a):
            for k in range(7):t0=45.05+k*.09;y0=-.4+3.4*eo(t0,45.05,45.80,2.);[smoke_(A([sx_*.2,y0-.5,.04]),t,t0,5,.55,.13,'smokel',.9) for sx_ in(-1,1)]
            for L_ in'LR':p=GK[L_]['sole']+A([0,-.12,.03]);[sparks(p,10,45.05+k*.09,t,OR,(0,-1,.5),.7,(1,4),.3,k,8.,.010) for k in range(7) if k*.09<.62]
            for sx_ in(-1,1):X.ribbon(np.linspace(A([sx_*.2,-3.4,.05]),A([sx_*.21,y-.4,.05]),12),.05,OR,.9*(1-sm(t,45.4,46.2)),A([0,0,1.]),(.6,.02))
            motes(t,(0,2,1.4),60,(2.6,3,1.6),[RD,OR,GO,CY],.018,1.);[streak(GK['ch']+A([.12*math.sin(i*2.1),-.1,.1*i+.4*((t*.7+i*.2)%1)]),GK['ch']+A([.12*math.sin(i*2.1+.4),-.1,.1*i+.4*((t*.7+i*.2)%1)+.12]),.012,WH_*.4,.35,False) for i in range(5)]
    elif t<47.86:   # ======== S30 one knee
        s=t-46.36;mode='roof';kn=47.30;R0=A([0,3.0,0]);K1=P_(VS,root=tuple(R0),hip=(-.02,.02,-.17),bend=.36,HL=(.30,-.16,-.42),HR=(-.10,-.24,-.24),FL=(.20,-.14,0),FR=(-.20,.10,0),face=10,hp=.18,hr=-.05);K2=P_(K1,hip=(0,.05,-.40),bend=.40,FL=(.17,-.26,0),FR=(-.13,.42,.03),fpR=.95,knL=(.25,-1.,.1),knR=(-.08,-.5,-1.),HL=(.20,-.34,-.30),fL=(0,-.7,-.4),nL=(0,0,-1),HR=(-.27,-.24,-.42),kR='relax',face=10,hp=.26,hr=.03);V_=pk(t,[(46.36,K1),(46.72,P_(K1,hip=(.03,.02,-.20),hr=.08)),(kn,K2,'i'),(47.42,P_(K2,hip=(0,.05,-.415),bend=.48)),(47.7,K2),(50,K2)]);V_['wind']=wnd(t,.16,.08,.03+.2*pulse(t,kn,5));V_['wt']=t*30
        cam_=(kf(t,[(46.36,(-1.6,.55,1.05)),(47.86,(-1.05,.75,.62))]),kf(t,[(46.36,(0,3,1.10)),(kn,(0,3,.78)),(47.86,(0,3,.80))]),40);roll=kf(t,[(46.36,-3),(47.86,2)]);fs=3.5;md=('redsky','dawn',.75+.25*sm(t,46.4,47.6));tlx='dawn'
        def fx(GK,*a):
            p=A([-.12,2.9,.04])
            if t>kn:g=t-kn;shock(p,(0,0,1.),.2+2.6*cl(g/.5),.12*(1-cl(g/.5))+.003,WH_*.6+GO*.4,1.*(1-cl(g/.5)));smoke_(p,t,kn,8,.8,.13,'smokel',.9)
            motes(t,(0,2.6,1.2),70,(2.4,2.4,1.4),[GO,RD,WH_*.8,CY],.014,.7);glow(A([-14,70,8]),48,C('#ffc27a'),.7)
    elif t<49.50:   # ======== S31 Morvath held out his hand
        s=t-47.86;mode='roof';u=back(t,48.42,48.86,1.1);M_=P_(MS,root=(0,1.45,0),yaw=pi,HR=lp((-.36,-.10,-.48),(-.15,-.53,-.24),u),kR='open' if t>48.45 else 'relax',fR=lp((-.1,-.3,-1),(.12,-1.,.02),u),nR=lp((.8,-.2,0),(.25,.0,1.),u),HL=(.38,-.05,-.50),kL='relax',bend=.02+.16*u,hp=.22,hr=.05,face=6 if t<48.75 else 0,wind=wnd(t,.16,.06,.03),wt=t*30)
        cam_=((-1.05+.10*s,3.20,.92+.03*s),(.06,1.72,1.40),kf(t,[(47.86,56),(49.5,50)]));roll=3-2*s;md=('dawn',None,0);tlx='dawn'
        def fx(GK,GT,GB):motes(t,(0,2.,1.5),60,(2.,1.6,1.4),[GO,RD,WH_*.8,CY],.012,.7);glow(A([14,-120,34]),60,C('#ffc27a'),.7);glow(GT['ch']+A([0,-.8,.4]),1.8,C('#ffb070'),.40)
    elif t<51.05:   # ======== S32 "one each. best of three?"
        s=t-49.5;mode='roof';M_=P_(MS,root=(0,1.45,0),yaw=pi+.10,HR=(-.12,-.54,-.24),kR='open',fR=(.12,-1.,.02),nR=(.25,.0,1.),HL=(.38,-.05,-.50),kL='relax',bend=.14,hp=.16+.04*math.sin(t*6),hr=.06+.05*sm(t,50.3,50.6),hy=.06*math.sin(t*3),face=talk(t,'M',0 if t<50.9 else 8),wind=wnd(t,.18,.08,.03),wt=t*30);cam_=((.44-.10*s,2.92-.10*s,1.60),(.0,1.45,1.76),kf(t,[(49.5,38),(51.05,33)]));roll=-4+1.5*s;fs=2.6;md=('dawn',None,0);tlx='dawn'
        def fx(GK,GT,GB):motes(t,(0,1.9,1.7),44,(1.2,1.,.8),[GO,RD,WH_*.8],.009,.7);glow(A([14,-120,34]),60,C('#ffc27a'),.7);[spark(GT['hc']+GT['HM']@A([sg*.05,-.12,.01]),.05*math.sin(pi*cl((t-50.62)/.3)),GO*.5+WH_*.5,2.,t*2) for sg in(-1,)]
    else:   # ======== S33 he takes it, against the sunrise
        s=t-51.05;mode='roof';cp=51.36;C_=A([0,2.66,1.00]);u=back(t,51.02,cp,1.1);pl=sm(t,51.45,52.2);M_=P_(MS,root=(0,2.03,0),yaw=pi,bend=.36,twist=.30,hp=.06,HL=(.38,-.02,-.50),kL='relax',wR=C_+A([-.02,-.055,.05*pl]),kR='claw' if t>cp else 'open',fR=(.05,1.,.05),nR=(1.,.0,.15),face=8,FL=(.20,-.14,0),FR=(-.20,.16,0),wind=wnd(t,.05,.20,.04),wt=t*30);V_=P_(VS,root=(0,3.13,0),hip=(0,.03,-.39+.05*pl),bend=.22,twist=.25,FL=(.17,-.26,0),FR=(-.13,.42,.03),fpR=.95,knL=(.25,-1.,.1),knR=(-.08,-.5,-1.),HL=(.22,-.32,-.32),fL=(0,-.7,-.4),nL=(0,0,-1),wR=lp((-.24,2.90,.66),C_+A([.02,.055,.05*pl]),u),kR='claw' if t>cp else 'open',fR=(-.05,-1.,.05),nR=(-1.,.0,.15),hp=-.24,face=0,wind=wnd(t,.05,.20,.04),wt=t*30)
        cam_=((-5.5+.35*s,2.60,.66),(0,2.62,1.14),kf(t,[(51.05,39),(52.5,35)]));roll=0;md=('dawn',None,0);tlx='dawn'
        def fx(GK,GT,GB):
            c=C_+A([.0,0,.05*pl]);[glow(A([60-.5*i,2.6,7.]),R_,C('#ffdc9a'),k0) for i,(R_,k0) in enumerate(((58,.42),(42,.34),(29,.30),(19,.34)))];glow(A([57,2.6,7.]),8,WH_*.7+GO*.3,1.2);k_=pulse(t,cp,2.2);flare(c+A([-.12,0,0]),.10+.22*k_,WH_*.7+GO*.3,(.5+1.1*k_)*(t>cp))
            if t>cp:
                w_=cl((t-cp)/.6);shock(c,(-1.,0,.05),.06+1.6*w_,.05*(1-w_)+.002,CY,1.4*(1-w_));shock(c,(-1.,0,.05),.04+1.1*w_,.05*(1-w_)+.002,RD,1.4*(1-w_));[arc(c+A([-.1,0,0]),A([0,1.,0]),A([0,0,1.]),.22+.05*i,t*5*(1 if i else -1)+i*pi,t*5*(1 if i else -1)+i*pi+2.2,.012,[CY,RD][i],1.2) for i in(0,1)]
            motes(t,(-.3,2.6,1.2),90,(1.6,1.8,1.2),[CY,RD,GO,WH_],.012,.9)
    S_.update(V=V_,M=M_,B=B_,cam=cam_,fs=fs,foc=foc,roll=roll,md=md,tl=LT[tlx],fx=fx,pre=pre,mode=mode);return S_
def smoke_(c,t,t0,n,R0,r_,k='smokel',life=.7):
    s=(t-t0)/life
    if 0<=s<1:
        q=random.Random(int(t0*100))
        for i in range(n):a=2*pi*i/n+q.uniform(-.3,.3);e=1-(1-s)**3;ball(c+A([math.cos(a)*R0*e,math.sin(a)*R0*e*.8,.05+.3*e*q.random()]),r_*q.uniform(.7,1.4)*math.sin(pi*min(1,s*.85+.15)),k,id=i+int(t0*7)%10)
