# the whole episode: time in seconds -> camera, poses, effects. 30 fps, 56 s
from fxl import *
import json
TALK=json.load(open(HERE+'/audio/talk.json'));P=rig.pose;mix=rig.mix
BT=60/130;B0=23.8;beat=lambda t:(t-B0)/BT
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def sm(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def eo(t,a,b,p=3):return 1-(1-cl((t-a)/(b-a)))**p
def ei(t,a,b,p=3):return cl((t-a)/(b-a))**p
def back(t,a,b,s=1.7):x=cl((t-a)/(b-a))-1;return 1+(s+1)*x**3+s*x*x
EZ=dict(s=sm,o=eo,i=ei,b=back,l=lambda t,a,b:cl((t-a)/(b-a)),h=lambda t,a,b:float(t>=b))
def kf(t,K):   # [(time,value[,ease into this key])]
    if t<=K[0][0]:return A(K[0][1],float)
    for a,b in zip(K,K[1:]):
        if t<b[0]:u=EZ[b[2] if len(b)>2 else 's'](t,a[0],b[0]);return A(a[1],float)*(1-u)+A(b[1],float)*u
    return A(K[-1][1],float)
def pk(t,K):
    if t<=K[0][0]:return dict(K[0][1])
    for a,b in zip(K,K[1:]):
        if t<b[0]:return dict(mix(a[1],b[1],EZ[b[2] if len(b)>2 else 's'](t,a[0],b[0])))
    return dict(K[-1][1])
def pulse(t,t0,d):return math.exp(-(t-t0)*d) if t>=t0 else 0.
def nse(t,s):return math.sin(t*37.1+s)*.6+math.sin(t*61.7+s*2.3)*.4
SHK=[(0,.10),(.72,.05),(4.36,.05),(12.84,.09),(20.10,.22),(21.62,.05),(22.16,.05),(22.95,.05),(23.86,.09),(25.5,.10),(35.27,.17),(46.06,.18),(47.3,.05),(48.0,.05),(48.7,.05),(49.52,.22),(50.86,.10)]
def shake(t):a=sum(k*pulse(t,q,7) for q,k in SHK);return A([nse(t,1)*a,nse(t,2)*a*.5,nse(t,3)*a]),nse(t,4)*a*9
def dance(b,style=0):
    w=math.tanh(1.9*math.cos(pi*b))/.956;wl=math.tanh(1.9*math.cos(pi*(b-.10)))/.956;dn=.5+.5*math.cos(2*pi*b);up=1-dn
    d=dict(hip=A([.10*w,0,-.055-.07*dn]),side=.20*w,hroll=.10*w,twist=.26*wl,bend=.10+.05*dn,hy=-.18*wl,hp=.16*dn-.08,hr=.15*w,FL=A([.20,-.04,.085*max(0,-w)*up+.0]),FR=A([-.20,-.04,.085*max(0,w)*up]),fpL=.45*max(0,-w),fpR=.45*max(0,w),wind=A([-.05*wl,.02,.03*up]))
    m=lambda a,c_,k:A(a,float)*(1-k)+A(c_,float)*k;h=.5+.5*wl
    if style==0:d.update(HL=m((.43,-.12,-.02),(-.02,-.38,-.06),1-h),HR=m((-.43,-.12,-.02),(.02,-.38,-.06),h),kL='point' if h>.5 else 'fist',kR='fist' if h>.5 else 'point')
    elif style==1:d.update(HL=m((.36,-.10,.30),(.24,-.28,-.26),1-h),HR=m((-.36,-.10,.30),(-.24,-.28,-.26),h),kL='point' if h>.5 else 'fist',kR='fist' if h>.5 else 'point',fL=A([.35,-.1,1.]) if h>.5 else None,fR=None if h>.5 else A([-.35,-.1,1.]))
    elif style==2:   # both hands roll
        a=pi*b*2;d.update(HL=A([.10,-.34+.07*math.cos(a),-.05+.10*math.sin(a)]),HR=A([-.10,-.34-.07*math.cos(a),-.05-.10*math.sin(a)]),kL='fist',kR='fist')
    return d
def dmix(b,s0,s1,u):
    x,y=dance(b,s0),dance(b,s1);y={k:y.get(k) for k in x} if len(x)>=len(y) else y;x={k:x.get(k) for k in y};return mix(x,y,u)
def P_(base,**k):o=dict(base);o.update({a:(A(b,float) if isinstance(b,(tuple,list)) and a!='anchor' else b) for a,b in k.items()});return o
def an(c_,ax,sd,h):return (A(c_,float),A(ax,float),A(sd,float),h)
def worldan(p):   # anchor is authored in the fighter's own frame
    a=p['anchor']
    if a is not None:M=rig.RZ(p['yaw'])@rig.RX(p['tilt']);z_=A([0,0,p['cen']]);p['anchor']=(p['root']+z_+M@(a[0]-z_),M@a[1],M@a[2],a[3])
    return p
def talkT(t,rest,lo=2,hi=1):
    f=int(t*30);e=TALK['env'][min(f,len(TALK['env'])-1)];w=TALK['who'][min(f,len(TALK['who'])-1)]
    return rest if not w or e<.10 else(hi if e>.42 else lo)
blink=lambda t,k,s:(int(t*30)%s)<4
# ------------------------------------------------ base poses
KI=P(HL=(.27,-.12,-.44),HR=(-.27,-.12,-.44));GUARD=P(HL=(.17,-.34,.02),HR=(-.14,-.30,-.02),kL='fist',kR='fist',hip=(0,0,-.07),FL=(.17,-.16,0),FR=(-.17,.16,0),bend=.14,face=11)
CARRY=an((.10,-.40,1.18),(-.62,-.10,-.62),(.4,-.8,-.5),(-.34,.22))
TI=P(anchor=CARRY,face=0,FL=(.24,0,0),FR=(-.22,0,0),wind=(.05,.12,0))
SMOKES=[]
def fx_reelstate(t):
    rem=[0,0,0]
    TLs=(22.16,22.95,23.87)
    for i,T0 in enumerate(TLs):
        if t>=T0:d=t-T0;rem[i]=-.09*math.exp(-9*d)*math.sin(30*d)
        elif i<2:
            d=T0-t;rem[i]=5.0*d+ (9.0*(d-.55) if d>.55 else 0)
        else:
            if t>=23.4:rem[i]=.60-.12*(t-23.4)/.4+.004*math.sin(t*90)
            elif t>21.7:d=23.4-t;rem[i]=.60+.7854*(math.floor(d/.17)+ (1-(1-(d/.17)%1)**3 if False else ((d/.17)%1)**2))*(.55+.45*min(1,d/1.7))
            else:rem[i]=.60+7.1+14*(21.7-t)
    if 17.2<=t<17.66:rem=[.7854+.02*math.sin(t*60),14*(23-t),14*(24-t)]
    return rem
def scene(t):
    f=int(round(t*30));h2_=f//2;K_=None;T_=None;fs=1.8;foc=None;extra=[];roll=0.
    # ================================================= S1 blown through the container
    if t<4.75:
        y=2.0-7.0*(1-math.exp(-1.55*t));z=max(0,.55+1.0*t-3.05*t*t) if t<.7 else 0;air=P(tilt=-.30,HL=(.50,.02,.24),HR=(-.50,.04,.18),kL='open',kR='open',FL=(.24,-.42,.34),FR=(-.24,-.10,.22),fpL=-.3,fpR=.2,face=2,bend=.25,wind=(.02,.28,.10),hp=-.1)
        skid=P(tilt=-.26,hip=(0,.05,-.27),HL=(.50,-.10,.12),HR=(-.46,.06,.20),kL='open',kR='open',FL=(.34,-.36,0),FR=(-.30,-.02,0),fpL=-.12,face=14,bend=.42,twist=.15,wind=(0,.24,.06),hp=-.12)
        stop=P(hip=(0,0,-.10),FL=(.24,-.10,0),FR=(-.22,.04,0),HL=(.32,-.12,-.36),HR=(-.32,-.10,-.36),bend=.12,face=6,wind=(0,-.06,0));wa=P_(stop,HR=(-.12,-.27,.20),kR='fist',fR=(.25,-.05,1.),nR=(.2,1,.2),face=0,hp=-.04,hr=.05,hip=(0,0,-.05));wb=P_(wa,HR=(-.27,-.19,.23),hr=-.10,hy=-.06)
        wide=P_(stop,HL=(.52,-.06,.10),HR=(-.52,-.06,.10),kL='open',kR='open',fL=(.75,-.5,.6),fR=(-.75,-.5,.6),nL=(-.5,-.8,0),nR=(.5,-.8,0),face=0,hr=.14,hp=-.10,bend=-.10,hip=(0,.02,-.02),hy=.08);cp=P_(stop,HL=(.036,-.36,.0),HR=(-.036,-.36,.0),kL='open',kR='open',fL=(0,-.75,.7),fR=(0,-.75,.7),nL=(-1,0,0),nR=(1,0,0),face=13,bend=.16,hip=(0,0,-.10),hp=.04,hr=.05)
        K_=pk(t,[(0,air),(.50,air),(.74,skid,'o'),(2.02,skid),(2.42,stop,'s'),(2.60,stop),(2.86,wa,'o'),(3.18,wb),(3.32,wb),(3.72,wide,'b'),(4.12,P_(wide,bend=-.16,hip=(0,.03,.0))),(4.34,cp,'i'),(5,P_(cp,hip=(0,0,-.13)))])
        K_['root']=A([.0,y,z]);K_['yaw']=.10+.12*math.sin(t*2.2)*(t<2.4)*(1-t/2.4);K_['scuff']=1;K_['wt']=t*30
        if 2.42<t<2.62:K_['face']=6
        if t<.5:K_['tilt']+=.05*math.sin(t*20)
        ww=sm(t,.55,.8)*(1-sm(t,2.0,2.4))
        if ww>0:K_['HL']=K_['HL']+A([.02*math.sin(t*13),.03*math.sin(t*11+1),.055*math.sin(t*15)])*ww;K_['HR']=K_['HR']+A([.02*math.sin(t*12+2),.03*math.sin(t*14),.055*math.sin(t*15+2.2)])*ww;K_['side']+=.07*math.sin(t*7.5)*ww;K_['hr']+=.06*math.sin(t*7.5+.6)*ww;K_['hip']=K_['hip']+A([.02*math.sin(t*7.5),0,.012*math.sin(t*26)])*ww
        d=kf(t,[(0,2.15),(.35,2.75,'o'),(2.3,2.85),(2.95,1.72,'s'),(3.35,1.72),(3.8,2.75,'o'),(4.2,2.55),(4.36,2.35,'i'),(4.75,2.9,'o')]);hz=kf(t,[(0,1.45),(.7,1.22),(2.3,1.20),(2.95,1.58),(3.35,1.56),(3.8,1.34),(4.75,1.30)])
        cam_=((.55-.45*sm(t,2.3,3)-.18*sm(t,3.4,4.),y-d,kf(t,[(0,.75),(1.,.72),(2.4,1.05),(3.,1.62),(3.4,1.6),(3.9,1.25),(4.7,1.2)])),(.02,y,hz+z*.8),kf(t,[(0,50),(2.4,46),(3,42),(4.7,46)]));roll=kf(t,[(0,-11),(.9,-5),(2.4,0)]);foc=d
        md=('dusk',None,0);TLT=dict(key=(-.45,-.65,.55),keyc='#fff0e0',shade='#8a6fa8',rim=(.5,.8,.25),rimc='#5fe6ff' if t<1.2 else '#ff9a5c',aura=(0,0,0))
        if t>4.34:fs=None
    # ================================================= S3 reels erupt
    elif t<8.36:
        nod=.5+.5*math.cos(2*pi*t*1.3);K_=P(root=(-.62,-4.2,0),yaw=1.15,HR=(-.27,-.10,-.42),HL=(.22,-.02,-.47),kL='fist',hip=(.03,0,-.02),side=-.05,hp=-.26+.08*nod,hy=-.50,face=13,scuff=1,wind=(0,.05,.04+.05*pulse(t,5,1)))
        u=sm(t,4.75,8.0);cam_=((-.10+.30*u,-7.7-2.2*u,.40+.45*u),(0,10,kf(t,[(4.75,1.9),(6.1,4.9,'o'),(8.36,5.3)])),50+3*u);md=('neon',None,0);foc=3.0+2.8*u;fs=5. if t>5.16 else None
        TLT=dict(key=(.35,-.45,.65),keyc='#ffe9f6',shade='#a48bd2',rim=(.2,.9,.35),rimc='#ff7ad0',aura=(0,0,0))
        for i in range(26):   # coins and stars thrown up by the reels
            q=random.Random(i);s=t-5.0-q.random()*.7
            if 0<s<2.4:p=A([q.uniform(-8,8),q.uniform(20,28),2])+A([q.uniform(-1,1),-q.uniform(1,3),q.uniform(9,16)])*s-A([0,0,5*s*s]);ball(p,.42,'coin',A([math.sin(s*9+i),math.cos(s*9+i),.3]),.16,(5,12)) if i%2 else star4(p,.7,'gold',s*3)
        if t<6.6:
            for x in(-7.4,-2.6,2.6,7.4):
                for i,p,v,a,z in spray(int(x*10),7,(x,28,.2),(t-4.9)%1.0,(0,-.4,1),.3,5,11):
                    if p[2]>0:ball(p,.30*(1-a*.5),'smokel')
        ringd(A([0,28,.05]),(0,0,1),2+18*eo(t,5,6.6),1.1*(1-eo(t,5,6.6)),'magenta')
    # ================================================= S4 Torren on the container
    elif t<12.95:
        HX=A([-4.35,6.4,CH+.02]);base=P_(TI,anchor=an((.05,-.42,1.22),(-.74,-.12,-.40),(.3,-.6,.7),(-.38,.20)),FL=(.30,-.08,0),FR=(-.30,.06,0),hip=(0,0,-.10),face=0,hp=.06)
        rais=P_(base,anchor=an((.0,-.42,1.42),(-.97,-.05,.10),(.05,.2,1.),(-.36,.20)),bend=-.08,hp=-.10,face=0);say=P_(base,anchor=an((.10,-.42,1.20),(-.66,-.12,-.62),(.4,-.7,-.5),(-.36,.20)),bend=.12,hp=.02,hr=.10,face=0)
        cr=P_(say,hip=(0,0,-.34),bend=.42,hp=-.15);jp=P_(rais,FL=(.26,.10,.30),FR=(-.24,-.25,.42),fpL=.5,fpR=.2,face=5,anchor=an((.02,-.40,1.62),(-.95,-.06,-.18),(.1,.3,.95),(-.36,.18)),wind=(0,.10,.35));ld=P_(base,hip=(0,0,-.42),FL=(.40,-.10,0),FR=(-.38,.12,0),bend=.50,hp=-.30,face=5,wind=(0,.02,-.05),anchor=an((.0,-.48,.98),(-.90,-.10,-.25),(.2,-.7,.7),(-.38,.20)))
        T_=pk(t,[(8.36,base),(9.4,base),(9.95,rais,'o'),(10.7,rais),(11.35,say,'s'),(12.2,say),(12.36,cr,'s'),(12.56,jp,'s'),(12.74,jp),(12.86,ld,'s'),(12.95,ld)])
        j=cl((t-12.40)/.44);p0=HX;p1=A([-1.9,2.2,0]);T_['root']=p0+(p1-p0)*j+A([0,0,1.5*4*j*(1-j)*.8]) if t>12.40 else p0;T_['yaw']=.42-.12*sm(t,12.3,12.8);T_['wt']=t*25;ch_=sm(t,8.6,10.4)
        T_['wind']=T_['wind']+A([.10*math.sin(t*9),.12,.08])*ch_*(t<12.3)
        if 11.45<t<12.36:T_['face']=talkT(t,0)
        elif blink(t,0,97):T_['face']=8
        q=T_['root'];u=sm(t,8.36,11.3);cam_=(kf(t,[(8.36,(-1.0,1.5,3.1)),(11.3,(-3.0,3.2,3.95)),(12.36,(-3.1,3.1,4.0)),(12.60,(-2.0,-.6,2.6),'s'),(12.84,(-1.1,-2.6,.95),'s'),(12.95,(-1.1,-2.7,.95))]),kf(t,[(8.36,(-4.25,6.4,4.0)),(11.3,(-4.3,6.4,4.34)),(12.36,(-4.3,6.4,4.36)),(12.60,(-3.2,4.4,3.95),'s'),(12.84,(-1.9,2.2,1.25),'s'),(12.95,(-1.9,2.2,1.2))]),kf(t,[(8.36,46),(11.3,38),(12.36,38),(12.84,48)]));roll=kf(t,[(8.36,5),(11.3,-2),(12.8,0)]);md=('neon',None,0)
        TLT=dict(key=(.4,-.5,.6),keyc='#eafaff',shade='#8a7cc8',rim=(-.5,.7,.3),rimc='#5fe6ff',aura=(0,0,0));extra.append('charge')
    # ================================================= S5 the rule
    elif t<17.22:
        b=(t-12.95)/BT*1.0;hop=abs(math.sin(pi*b));sw=math.sin(pi*b);three=P_(GUARD,HR=(-.34,-.24,.16),kR='three',fR=(-.1,-.15,1.),nR=(.2,-1,0),face=0,HL=(.22,-.30,-.10))
        K_=pk(t,[(12.95,P_(GUARD,face=11)),(13.5,P_(GUARD,face=11)),(13.85,three,'b'),(14.7,three),(15.2,P_(GUARD,face=13)),(16.0,P_(GUARD,face=0)),(17.3,P_(GUARD,face=0))]);K_['root']=A([.10*sw,0,.055*hop]);K_['hip']=K_['hip']+A([0,0,-.05*(1-hop)]);K_['yaw']=.12+.12*sw+.65*kf(t,[(12.95,-.52),(16.05,.01),(17.22,.03)]);K_['side']=.07*sw;K_['hr']=.08*sw;K_['scuff']=1;K_['wind']=A([0,0,.04*hop])
        if blink(t,0,71):K_['face']=6
        a=kf(t,[(12.95,-.52),(16.05,.01),(17.22,.03)]);R_=kf(t,[(12.95,4.3),(15.7,4.5),(16.35,7.6,'s'),(17.22,7.2)]);cam_=((R_*math.sin(a),-R_*math.cos(a),kf(t,[(12.95,1.35),(15.7,1.2),(16.35,.8)])),(0,0,kf(t,[(12.95,1.52),(15.7,1.62),(16.35,2.75,'s'),(17.22,2.75)])),kf(t,[(12.95,48),(15.7,48),(16.4,52)]));md=('neon',None,0);foc=R_;fs=3.5;TLT=dict(key=(.35,-.6,.6),keyc='#fff4e6',shade='#a48bd2',rim=(-.4,.8,.3),rimc='#ff7ad0',aura=(0,.22*sm(t,15.2,15.8),.12*sm(t,15.2,15.8)));extra.append('rule')
    # ================================================= S6 miss
    elif t<17.66:
        cam_=((-4.2,13.5-1.5*(t-17.2),11.5),(-RS,29,RZ_),36);md=('neon',None,0);fs=None;TLT={};extra.append('miss');K_=P(root=(0,0,0));T_=P(root=(3,0,0))
    elif t<18.50:
        u=ei(t,17.66,18.42,1.6);lunge=P_(TI,anchor=an((.02,-.62,1.12),(.0,-1.,.02),(1,0,.0),(-.42,.02)),bend=.42,hp=-.32,hip=(0,-.04,-.26),face=5,wind=(0,.35,.12));b=(t-17.66)*9;ln=dict(FL=A([.16,-.50*math.sin(b),max(0,.32*math.cos(b))]),FR=A([-.16,.50*math.sin(b),max(0,-.32*math.cos(b))]),fpL=.35*max(0,math.cos(b)),fpR=.35*max(0,-math.cos(b)));T_=P_(lunge,**ln);T_['root']=A([-5.7+4.4*u,0,0]);T_['hy']=-.55;T_['yaw']=pi/2;T_['tilt']=.12
        K_=pk(t,[(17.66,P_(GUARD,face=4)),(18.0,P_(GUARD,face=4)),(18.25,P_(GUARD,face=15,HL=(.09,-.27,.20),HR=(-.09,-.29,.13),bend=.3,hip=(0,.04,-.16),fL=(-.3,0,1),fR=(.3,0,1)),'o'),(18.5,P_(GUARD,face=15,HL=(.09,-.27,.20),HR=(-.09,-.29,.13),bend=.3,hip=(0,.04,-.16),fL=(-.3,0,1),fR=(.3,0,1)))]);K_['root']=A([.75,0,0]);K_['yaw']=-1.15;K_['scuff']=1
        cx=T_['root'][0]*(1-.8*sm(t,18.0,18.45))+.55-.45*sm(t,18.0,18.45);cam_=((cx+.35,-5.9,1.05),(cx,0,1.22),47);md=('neon',None,0);roll=-4;TLT=dict(key=(-.5,-.6,.5),keyc='#eafaff',shade='#8a7cc8',rim=(.5,.7,.3),rimc='#5fe6ff',aura=(0,0,0));extra.append('lunge')
    # ================================================= S7 overhead slam
    elif t<22.02:
        T_,K_=slam(t);md=('neon',None,0)
        cam_=(kf(t,[(18.5,(.25,-6.1,.85)),(20.05,(.25,-5.6,.62)),(20.7,(.45,-6.6,.72)),(21.05,(.45,-6.6,.72)),(21.62,(.0,-6.0,1.1),'s'),(22.05,(0,-6.0,1.2))]),kf(t,[(18.5,(-.20,0,1.40)),(20.0,(-.12,0,1.36)),(20.12,(.14,0,1.05),'o'),(21.05,(.16,0,1.05)),(21.62,(-.6,8,5.3),'s'),(22.05,(-.6,8,5.5))]),kf(t,[(18.5,48),(20.05,48),(21.05,46),(21.62,48)]));roll=kf(t,[(18.5,-4),(20.05,3),(21.6,0)]);foc=kf(t,[(21.05,4.2),(21.6,30)]);TLT=dict(key=(-.4,-.6,.6),keyc='#eafaff',shade='#8a7cc8',rim=(.5,.7,.3),rimc='#5fe6ff',aura=(0,0,0));extra.append('slam')
    # ================================================= S8 seven, seven
    elif t<22.52:cam_=((-3.6,12.6+2.2*eo(t,22.16,22.3),10.6),(-RS,29.5,RZ_),38);md=('neon',None,0);fs=None;TLT={};K_=P();T_=P(root=(3,0,0));extra.append('lock')
    elif t<22.92:
        T_,K_=slam(t);T_['hp']=-.30;T_['hy']=-.85;T_['face']=3;K_['face']=10;cam_=((.45,-6.4,.95),(.20,0,1.12),44);md=('neon',None,0);TLT=dict(key=(.1,-.3,.9),keyc='#fff0c0',shade='#a08bc8',rim=(.2,.7,.5),rimc='#ffcf3a',aura=(0,0,0))
    elif t<23.40:u=sm(t,23.08,23.38);cam_=((1.6+2.6*u,12.8+1.8*eo(t,22.95,23.05)+2*u,10.6+1*u),(RS*u,29.5,RZ_),38-4*u);md=('neon',None,0);fs=None;TLT={};K_=P();T_=P(root=(3,0,0));extra.append('lock')
    # ================================================= S9 silence
    elif t<23.86:u=(t-23.4)/.4;cam_=((4.6,16.6+.8*u,11.6),(RS,29.5,RZ_+.05),32);md=('neon',None,0);fs=None;TLT={};K_=P();T_=P(root=(3,0,0))
    # ================================================= S10 jackpot
    elif t<25.42:
        T_,K_=slam(t);T_['hp']=-.35;T_['face']=4;K_['face']=1;K_['hp']=.3;u=eo(t,24.06,24.62,3);cam_=(A([4.6,17.4,11.6])*(1-u)+A([.25,-11.2-.5*(t-24.4),1.5])*u,A([RS,29.5,RZ_+.05])*(1-u)+A([0,8,7.4])*u,32+23*u);md=('neon','fever',sm(t,23.9,24.6));fs=None;TLT=dict(key=(.1,.3,.9),keyc='#fff0c0',shade='#b494cc',rim=(.0,.9,.4),rimc='#ffcf3a',aura=(0,0,0));extra+=['lock','jackpot']
    # ================================================= S11 the pillar
    elif t<29.50:
        T_,K_=pillar(t);md=('fever',None,0);extra.append('pillar')
        if t<27.62:a=kf(t,[(25.42,-.30),(27.62,.95,'l')]);cam_=((-.5+7.6*math.sin(a),-7.6*math.cos(a),.62),(-.70,.25,2.0),53);TLT=dict(key=(.8,-.1,.4),keyc='#f2ffd8',shade='#74aeb4',rim=(.6,.5,.4),rimc='#ffe27a',aura=(.02,.12,.05));roll=4*math.sin((t-25.4)*2)
        else:u=sm(t,27.62,29.5);cam_=((-2.1-.4*u,-3.6+.35*u,1.25),(-3.08,.7,1.62),42);TLT=dict(key=(.75,-.45,.4),keyc='#f2ffd8',shade='#74aeb4',rim=(-.5,.7,.4),rimc='#ffcf3a',aura=(0,0,0))
    # ================================================= S12 dance
    elif t<33.97:
        b=beat(t);d=dmix(b,0,1,sm(b,14.3,15.3)) if b<17 else dmix(b,1,0,sm(b,18.4,19.4));land=sm(t,29.5,29.75);K_=P_(KI,**d);K_['root']=A([.05*math.sin(b*pi/4),0,.35*(1-land)]);K_['yaw']=.18*math.sin(b*pi/4);hl=sm(t,32.45,33.15);K_['scuff']=1-hl;K_['face']=1 if t<31.0 or t>32.3 else(7 if int(b)%4<3 else 5)
        w=math.cos(pi*b);cam_=((.34*math.sin(pi*b/2)+.15,-kf(t,[(29.5,3.4),(30.3,4.35,'o'),(32.2,4.25),(32.8,2.9,'s'),(33.97,2.9)]),kf(t,[(29.5,.7),(32.2,.95),(32.8,1.3)])+.05*abs(w)),(.05*math.sin(b*pi/4),0,kf(t,[(29.5,1.30),(32.2,1.24),(32.8,1.42)])),46);roll=2.5*math.sin(pi*b/2);md=('fever',None,0);fs=2.2;TLT=dict(key=(-.35,-.6,.65),keyc='#fffbe0',shade='#86b9bd',rim=(.4,.8,.3),rimc='#ffe27a',aura=(.0,.30,.13));extra.append('fever')
    # ================================================= S13 point blank
    elif t<37.36:
        T_,K_=blank(t);md=('fever','storm',sm(t,34,35.3)*.8);cam_=(kf(t,[(33.97,(.7,-6.6,1.15)),(34.7,(1.7,-6.0,1.1)),(35.2,(1.6,-5.7,1.1)),(35.34,(1.75,-5.3,1.02),'o'),(35.8,(1.95,-5.55,1.05)),(37.36,(1.95,-5.6,1.1))]),kf(t,[(33.97,(-.30,0,1.3)),(34.7,(-.14,0,1.25)),(35.34,(.12,0,1.24)),(35.8,(.20,0,1.25)),(37.36,(.17,0,1.27))]),47);roll=kf(t,[(33.97,-4),(35.2,-2),(35.34,4,'o'),(37,1)]);TLT=dict(key=(-.6,-.5,.5),keyc='#f0fcff' ,shade='#7db0c4',rim=(-.6,.6,.3),rimc='#7feaff',aura=(0,.12,.06));extra+=['fever','blank']
    # ================================================= S14 never stopped dancing
    elif t<41.02:
        T_,K_=unbothered(t);md=('fever','storm',.4*(1-sm(t,37.5,39)));cam_=(kf(t,[(37.36,(1.9,-5.6,1.15)),(38.3,(1.8,-5.6,1.2)),(38.72,(1.10,-3.0,1.40),'s'),(40.30,(1.05,-2.85,1.38)),(40.62,(1.2,-6.3,1.2),'o'),(41.02,(1.1,-6.2,1.2))]),kf(t,[(37.36,(.15,0,1.27)),(38.3,(.14,0,1.28)),(38.72,(.95,0,1.36),'s'),(40.30,(.95,0,1.32)),(40.62,(-.24,0,1.42),'o'),(41.02,(-.26,0,1.42))]),45);roll=2*math.sin(pi*beat(t)/2);TLT=dict(key=(-.35,-.6,.65),keyc='#fffbe0',shade='#86b9bd',rim=(.4,.8,.3),rimc='#ffe27a',aura=(0,.26,.12));fs=2.2;extra+=['fever','unbothered']
    # ================================================= S15 turn it louder
    elif 41.80<=t<42.22:cam_=((.5,-1+2.5*(t-41.8),14.0),(.5,29.5,RZ_+7.2),44);md=('fever',None,0);fs=None;TLT={};K_=P();T_=P(root=(3,0,0))
    elif t<46.92:
        T_=louder(t);md=('fever','storm',sm(t,42.4,46.1));q=T_['root'];snap=back(t,46.0,46.35,1.2) if t>46 else 0;c0=kf(t,[(41.02,(-.65,-2.55,1.62)),(43.6,(-.80,-2.05,1.70)),(45.6,(-.80,-2.0,1.72)),(46.0,(-.80,-2.3,1.6))]);cam_=(c0*(1-snap)+A([-.3,-5.6,1.0])*snap,A([-1.22,0,1.92])*(1-snap)+A([-1.15,0,1.62])*snap,41+10*snap);roll=kf(t,[(41,0),(42.3,-3),(45.6,-5),(46.2,0)]);TLT=dict(key=(.35,-.6,.55),keyc='#f4fbff',shade='#8695cf',rim=(-.5,.7,.4),rimc='#7feaff',aura=tuple(A([.05,.22,.35])*sm(t,43.2,46)));extra.append('louder')
    # ================================================= S16 storm vs fever
    elif t<51.22:
        T_,K_=storm(t);md=('storm',None,0);ky=K_['root'][1];hit=49.52
        if t<49.62:kc=kf(t,[(46.92,-3.0),(47.9,-1.5,'l'),(48.95,.3,'l'),(49.40,3.05,'i'),(49.52,3.22,'o'),(51.3,3.3)]);cam_=((kf(t,[(46.92,4.9),(48.95,4.9),(49.42,5.0)]),kc+.5,1.05),(0,kc+kf(t,[(46.92,.38),(48.9,.38),(49.42,.62)]),1.22),46)
        else:
            u=eo(t,49.62,49.95,2.5);u2=sm(t,49.85,50.45);tr=T_['root'];ch=A([1.45,tr[1]-6.2,1.55]);cl_=A([tr[0]+.1,tr[1],max(.95,tr[2]*.6+.9)]);p0=A([5.0,3.8,1.05])*(1-u)+A([1.35,-1.2,1.35])*u;l0=A([0,3.92,1.22])*(1-u)+A([-.40,11,1.75])*u
            cam_=(p0*(1-u2)+ch*u2,l0*(1-u2)+cl_*u2,46+2*u)
        roll=kf(t,[(46.92,3),(48.5,-3),(49.5,-7),(49.95,2),(51.2,0)]);TLT=dict(key=(.7,-.2,.5),keyc='#fbfff0',shade='#7fa4cc',rim=(-.3,.9,.3),rimc='#7feaff',aura=(0,.24,.11));fs=2.4;foc=None;extra+=['storm','fever']
    # ================================================= S17 finale
    else:
        b=beat(t);d=dance(b,0);say=P(HL=(.38,-.24,.06),HR=(-.24,-.12,-.42),kL='point',fL=(.15,-.9,.25),nL=(-1,0,.1),hip=(-.05,0,-.06),side=.12,hr=.12,FL=(.26,-.10,0),FR=(-.18,.04,0),fpL=-.15,face=0)
        fin=P(HL=(.33,-.10,.40),kL='point',fL=(.20,-.10,1.),nL=(-.8,-.5,0),HR=(-.27,-.10,-.38),kR='fist',hip=(-.09,0,-.08),side=.24,hr=.10,hp=-.13,hy=.05,FL=(.30,-.14,0),FR=(-.16,.02,0),fpL=-.25,bend=-.06,face=0)
        gr=P_(KI,**d);gr['face']=7;K_=pk(t,[(51.22,gr),(52.35,gr),(52.62,say,'b'),(53.75,say),(54.26,fin,'b'),(56,fin)]);v=1-sm(t,54.2,54.9);K_['hip']=K_['hip']+A([0,0,-.035*(.5+.5*math.cos(2*pi*b))])*(t>52.5)*(.35+.65*v);K_['hr']+=.03*math.cos(pi*b)*(t>52.5)*v;K_['yaw']=.10;K_['wind']=A([.02,.05,.06+.03*math.sin(t*7)])
        if 52.6<t<54.12:e=TALK['env'][int(t*30)];K_['face']=12 if e>.42 else(9 if e>.12 else 13)
        elif t>=54.12:K_['face']=0 if t<54.75 or t>55.0 else 5
        cam_=(kf(t,[(51.22,(-.5,-4.2,.62)),(52.6,(.15,-3.7,.60)),(54.0,(.25,-3.2,.72)),(54.6,(.22,-2.55,.95),'o'),(56,(.18,-2.45,.98))]),kf(t,[(51.22,(0,0,1.74)),(52.6,(0,0,1.77)),(54.6,(.05,0,1.73)),(56,(.05,0,1.73))]),46);roll=kf(t,[(51.2,-3),(54.6,0)]);md=('fever',None,0);fs=2.6;TLT=dict(key=(-.35,-.6,.65),keyc='#fffbe0',shade='#86b9bd',rim=(.4,.8,.3),rimc='#ffe27a',aura=(0,.28,.13));extra+=['fever','finale']
    return dict(K=K_,T=T_,cam=cam_,mood=md,tl=TLT,fs=fs,foc=foc,ex=extra,roll=roll)
def slam(t):
    TX=A([-1.05,0,0]);KX=A([.62,0,0])
    wind=P_(TI,anchor=an((.0,-.20,1.95),(.10,.55,.80),(1,0,0),(-.40,.02)),bend=-.22,hp=.12,face=12,FL=(.22,-.28,0),FR=(-.22,.24,0),hip=(0,.06,-.04),wind=(0,.05,.10));tw=P_(TI,anchor=an((.10,-.42,1.30),(-.9,-.2,.3),(.2,.3,.9),(-.38,.14)),face=5,FL=(.24,-.24,0),FR=(-.24,.22,0),hip=(0,0,-.14),bend=.12)
    hit=P_(TI,anchor=an((.02,-.83,.96),(.02,-.86,-.52),(1,0,0),(-.62,-.22)),bend=.58,hp=-.42,face=5,FL=(.22,-.36,0),FR=(-.24,.30,0),hip=(0,-.10,-.26),wind=(0,.10,.28));press=P_(hit,wind=(0,.05,.05),bend=.62)
    T_=pk(t,[(18.5,tw),(18.95,tw),(19.55,wind,'s'),(19.92,P_(wind,bend=-.30,hip=(0,.09,-.02)),'s'),(20.10,hit,'i'),(20.5,press),(30,press)]);T_['root']=TX.copy();T_['yaw']=pi/2;T_['hy']=-.70;T_['wt']=t*20
    if t>20.1:s=.012*math.sin(t*55)*pulse(t,20.1,.8);T_['anchor']=an(T_['anchor'][0]+A([0,0,s]),*T_['anchor'][1:])
    g=P_(GUARD,face=15,HL=(.12,-.24,.36),HR=(-.12,-.26,.30),kL='open',kR='open',fL=(-.6,-.1,.7),fR=(.6,-.1,.7),bend=.10,hip=(0,.04,-.16),hp=-.2);ly=P(tilt=-1.42,cen=.95,HL=(.34,-.30,-.06),HR=(-.36,-.26,-.10),kL='fist',kR='fist',FL=(.22,-.40,.36),FR=(-.16,-.10,.05),fpL=.3,face=3,bend=.35,hp=.38,hy=.95,wind=(0,0,.02))
    K_=pk(t,[(18.5,P_(GUARD,face=15,HL=(.09,-.27,.20),HR=(-.09,-.29,.13),bend=.3,hip=(0,.04,-.16))),(19.5,P_(GUARD,face=4,HL=(.12,-.30,.16),HR=(-.12,-.30,.10),bend=.05,hp=-.25,hip=(0,.04,-.12))),(19.9,g),(20.06,g),(20.17,ly,'l'),(20.32,P_(ly,bend=.55,hp=.5,FL=(.24,-.50,.46)),'o'),(20.7,ly),(30,ly)])
    k=cl((t-20.06)/.11);K_['root']=KX+A([.05*k,0,(-.745)*k]);K_['yaw']=-pi/2+.30*(1-k);K_['scuff']=1
    if t>20.1:K_['root']=K_['root']+A([0,0,.03*pulse(t,20.3,6)*math.sin(t*30)]);K_['HL']=K_['HL']+A([.01*math.sin(t*40),0,.01*math.cos(t*33)])
    if t>21.2:K_['face']=3 if t<21.9 else 10
    if t>23.95:u=back(t,23.95,24.3,1.4);K_['HL']=K_['HL']*(1-u)+A([.42,-.20,.30])*u;K_['HR']=K_['HR']*(1-u)+A([-.42,-.20,.30])*u
    return T_,K_
def pillar(t):
    T0,K0=slam(t);sh=P_(TI,anchor=an((.0,-.42,1.62),(-.96,-.05,.12),(.1,.4,.9),(-.36,.18)),bend=.20,hp=.30,hip=(0,.10,-.30),FL=(.26,-.42,0),FR=(-.26,.24,0),face=9,wind=(0,.38,.12),tilt=-.10)
    fz=P_(TI,anchor=an((.14,-.44,1.12),(-.62,-.12,-.60),(.4,-.7,-.5),(-.36,.20)),face=4,FL=(.24,-.05,0),FR=(-.24,.10,0),hip=(0,0,-.10),bend=.05,wind=(0,.12,.03));q=P_(fz,face=15,hr=.20,hy=-.25,hp=-.10,bend=-.05);q2=P_(q,hr=-.18,hy=-.38,face=13)
    T_=pk(t,[(25.42,T0),(25.62,sh,'o'),(27.3,sh),(27.62,fz,'s'),(28.0,fz),(28.25,q,'b'),(28.75,q),(29.0,q2,'s'),(29.5,q2)]);T_['root']=A([-1.05,0,0])+A([-2.05,.75,0])*eo(t,25.5,26.6,3);T_['yaw']=pi/2-.25-(.62*sm(t,27.4,27.7));T_['wt']=t*28
    if 27.6<t:T_['hip']=T_['hip']+A([0,0,-.025*(.5+.5*math.cos(2*pi*beat(t)))])
    ris=P(HL=(.46,-.06,.10),HR=(-.46,-.06,.10),kL='open',kR='open',FL=(.10,.02,.0),FR=(-.12,.08,.10),fpL=.6,fpR=.7,face=1,hp=-.30,bend=-.15,wind=(0,.02,.30))
    u=sm(t,25.7,26.7);K_=mix(K0,P_(ris,tilt=0.),u);K_['tilt']=-1.42*(1-u);K_['root']=A([.62,0,0])*(1-u)+A([.6,0,.0])*u+A([0,0,-.745*(1-u)+(.55+.05*math.sin(t*4))*u]);K_['yaw']=-pi/2*(1-u)+0*u+.5*math.sin((t-26.5)*1.2)*u;K_['scuff']=1;K_['face']=1;return T_,K_
def blank(t):
    b=beat(t);d=dmix(b,0,2,sm(t,34.65,35.0));K_=P_(KI,**d);K_['face']=7 if t<34.75 else 8;K_['root']=A([1.0,0,0]);K_['yaw']=-.72
    jolt=P(HL=(.44,-.20,.16),HR=(-.44,-.18,.10),kL='open',kR='open',hip=(0,.07,-.10),bend=.42,hp=.20,face=2,FL=(.20,-.18,0),FR=(-.20,.08,0),fpL=-.15,wind=(0,.30,.12));ok=P_(jolt,face=0,bend=.20,hp=.02,HL=(.36,-.24,-.10),HR=(-.36,-.22,-.12),kL='fist',kR='fist',wind=(0,.12,.04))
    if t>35.2:
        z=mix(K_,jolt,eo(t,35.24,35.33));u=sm(t,35.75,36.25);z=mix(z,ok,u);k2=sm(t,36.45,36.95);e=dict(z);e.update({k:v for k,v in mix(z,P_(KI,**dance(b,0)),k2*.8).items() if k not in('yaw','root','face')});K_=e;K_['yaw']=-.95+.2*k2;K_['root']=A([1.0+.20*eo(t,35.25,35.6),0,0]);K_['face']=2 if t<35.8 else(10 if t<36.3 else(0 if t<36.9 else 7));K_['scorch']=eo(t,35.27,35.40)
    run=P_(TI,anchor=an((.02,-.62,1.12),(0,-1.,.02),(1,0,0),(-.42,.02)),bend=.42,hp=-.32,hip=(0,-.04,-.24),face=5,wind=(0,.35,.12),tilt=.12);a=(t-33.97)*9.5;run=P_(run,FL=(.16,-.48*math.sin(a),max(0,.30*math.cos(a))),FR=(-.16,.48*math.sin(a),max(0,-.30*math.cos(a))))
    pl=P_(TI,anchor=an((.02,-.50,1.18),(0,-1.,.0),(1,0,0),(-.44,.0)),bend=.18,hp=-.10,hip=(0,.10,-.26),face=5,FL=(.22,-.46,0),FR=(-.24,.36,0),wind=(0,.15,.05));fr=P_(pl,anchor=an((.02,-.68,1.20),(0,-1.,.0),(1,0,0),(-.40,.0)),bend=.34,hp=-.22,hip=(0,-.08,-.24),face=12,wind=(0,.32,.14))
    T_=pk(t,[(33.97,run),(34.62,run),(34.80,pl,'o'),(35.08,P_(pl,hip=(0,.16,-.30))),(35.24,fr,'i'),(36.3,fr),(36.8,P_(pl,face=4,wind=(0,.05,.02))),(37.4,P_(pl,face=4,wind=(0,.05,.02)))]);T_['root']=A([-5.4+4.15*eo(t,33.75,34.70,1.8),0,0]);T_['yaw']=pi/2-.08;T_['hy']=-.60;T_['wt']=t*25;return T_,K_
def unbothered(t):
    b=beat(t);d=dance(b,0);K_=P_(KI,**d);K_['root']=A([1.05-.10*sm(t,37.5,38.4),0,0]);cz_=sm(t,38.3,38.7)*(1-sm(t,40.3,40.6));K_['hip']=K_['hip']*A([1-.35*cz_,1,1]);K_['side']*=1-.4*cz_;K_['yaw']=-.62+.42*sm(t,38.3,38.7)*(1-sm(t,40.3,40.6));K_['face']=7 if t<38.55 else(5 if t<39.35 else(13 if t<40.41 else 1));w=1-sm(t,39.95,40.41);K_['scorch']=w
    sn=P_(K_,HR=(-.42,-.32,.16),kR='point' if (b%1)<.35 else 'fist',fR=(-.55,-.6,.7),nR=(0,-1,.1));u=sm(t,37.75,38.0)*(1-sm(t,38.45,38.7));K_2=mix(K_,sn,u);K_2['face']=K_['face'];K_=K_2
    pr=sm(t,39.45,39.8)*(1-sm(t,40.45,40.7));K_=mix(K_,P_(K_,HL=(.46,-.12,.02),HR=(-.46,-.12,.02),kL='open',kR='open',nL=(0,-1,0),nR=(0,-1,0),bend=-.06),pr) if pr>0 else K_;K_['face']=K_2['face']
    pl=P_(TI,anchor=an((.02,-.50,1.18),(0,-1.,-.10),(1,0,0),(-.44,.0)),bend=.10,hp=-.08,hip=(0,.06,-.22),face=4,FL=(.22,-.42,0),FR=(-.24,.34,0),wind=(0,.03,.0));sg=P_(pl,anchor=an((.02,-.48,1.02),(0,-1.,-.45),(1,0,0),(-.44,.0)),face=11,bend=.02,hip=(0,.10,-.16),hp=.02)
    T_=pk(t,[(37.36,pl),(38.0,pl),(38.4,P_(pl,face=13,hr=.12)),(40.38,P_(pl,face=13,hr=.12)),(40.48,sg,'b'),(41.1,sg)]);T_['root']=A([-1.25,0,0]);T_['yaw']=pi/2-.20;T_['hy']=-.50
    if t>40.41:T_['face']=4
    return T_,K_
def louder(t):
    sg=P_(TI,anchor=an((.12,-.46,1.10),(-.55,-.12,-.66),(.4,-.7,-.5),(-.36,.20)),face=11,FL=(.26,-.05,0),FR=(-.26,.08,0),hip=(0,0,-.08),hp=.02,wind=(0,.05,0));lk=P_(sg,hp=-.34,hy=.30,face=4);kn=P_(sg,face=13,hp=.10,hr=.10);gr=P_(sg,face=6,hp=.16,bend=.16,hip=(0,0,-.12),wind=(0,.10,.12));sp=P_(gr,hp=-.04,bend=.06,hr=.08,face=6)
    up=P_(gr,anchor=an((.42,-.30,1.70),(.05,-.05,-1.),(1,0,0),(-.30,.16)),bend=-.12,twist=.30,hp=-.22,face=7,hip=(0,0,.0),wind=(0,.10,.25));dn=P_(gr,anchor=an((.26,-.52,1.10),(.0,-.03,-1.),(1,0,0),(-.52,-.06)),bend=.34,twist=.15,hp=-.30,face=7,hip=(0,0,-.32),FL=(.42,-.06,0),FR=(-.42,.06,0),wind=(0,.10,.55));ho=P_(dn,hip=(0,0,-.24),bend=.24,hp=-.20,wind=(0,.08,.42))
    T_=pk(t,[(41.02,sg),(41.50,sg),(41.75,lk,'s'),(42.22,kn),(42.45,kn),(42.75,gr,'b'),(43.6,gr),(43.85,sp),(44.9,P_(sp,hr=-.10)),(45.6,sp),(45.88,up,'o'),(45.96,up),(46.06,dn,'i'),(46.5,ho,'s'),(47,ho)]);T_['root']=A([-1.25,0,0]);T_['yaw']=.42;T_['wt']=t*30;s=sm(t,42.7,45.6)
    if t>42.6:T_['hip']=T_['hip']+A([.006*math.sin(t*50),0,.010*math.sin(t*43)])*s;T_['wind']=T_['wind']+A([.06*math.sin(t*11),.04,.10+.06*math.sin(t*17)])*s
    if 43.75<t<45.62:T_['face']=talkT(t,6,14,7)
    elif 45.7<t<46.9:T_['face']=7 if t<46.75 else 6
    return T_
def storm(t):
    # Torren fires three bolts down the yard, Kade dances through them and lands one punch
    b=beat(t);d=dance(b,0);ky=kf(t,[(46.92,-3.0),(47.9,-1.5,'l'),(48.95,.3,'l'),(49.40,3.05,'i'),(49.52,3.22,'o'),(51.3,3.3)]);face=pi-.45   # moves towards +Y, chest turned to the camera
    K_=P_(KI,**d);K_['root']=A([.0,ky,0]);K_['yaw']=2.25;K_['face']=7
    for q,s in((47.30,1),(48.70,-1)):   # sways
        k=sm(t,q-.22,q-.02)*(1-sm(t,q+.16,q+.40));K2=P_(K_,side=.55*s,hip=(.16*s,0,-.16),hr=.25*s,HL=(.48,-.10,.16 if s>0 else -.10),HR=(-.48,-.10,-.10 if s>0 else .16),kL='open',kR='open',face=1);fc=K_['face'];K_=mix(K_,K2,k);K_['face']=1 if k>.4 else fc
    sp=sm(t,47.72,48.32);K_['yaw']+=2*pi*sp;
    ks=sm(t,47.58,47.86)*(1-sm(t,48.20,48.46));fc=K_['face'];K_=mix(K_,P_(K_,HL=(.34,-.24,.02),HR=(-.34,-.24,.02),FL=(.10,-.02,.03),FR=(-.10,.02,0)),ks);K_['face']=1 if ks>.4 else fc
    cock=P(HR=(-.30,.14,.02),HL=(.20,-.36,.0),kL='fist',kR='fist',bend=.34,twist=-.75,hip=(0,-.06,-.24),FL=(.18,-.44,0),FR=(-.18,.40,.05),fpR=.5,face=15,hy=-.35,tilt=.16,wind=(0,.35,.12));pun=P(HR=(-.02,-.56,.02),HL=(.30,-.02,-.12),kL='fist',kR='fist',bend=.26,twist=.62,hip=(0,-.16,-.22),FL=(.20,-.42,0),FR=(-.20,.42,0),fpR=.5,face=2,hy=-1.05,tilt=.14,wind=(0,.25,.10));aft=P_(pun,face=1,hy=-.6,hip=(0,-.08,-.14),bend=.12,HR=(-.10,-.50,.06),tilt=.04,wind=(0,.05,.03));w2=P(HR=(-.38,-.10,.30),kR='fist',HL=(.27,-.10,-.38),kL='fist',face=1,hip=(.05,0,-.06),side=.10,FL=(.18,-.06,0),FR=(-.18,.04,0))
    if t>48.95:u=sm(t,48.95,49.12);yw=K_['yaw']-2*pi;K_=pk(t,[(48.95,P_(K_,yaw=yw)),(49.14,P_(cock,yaw=pi-.12),'s'),(49.42,P_(cock,yaw=pi-.12)),(49.51,P_(pun,yaw=pi-.12),'i'),(49.80,P_(pun,yaw=pi-.12)),(50.2,P_(aft,yaw=pi-.2)),(50.75,P_(w2,yaw=pi-.9)),(51.3,P_(w2,yaw=pi-1.1))]);K_['root']=A([.0,ky,0])
    TY=4.35;aim=P_(TI,anchor=an((.02,-.52,1.20),(0,-1.,.02),(1,0,0),(-.42,.02)),bend=.16,hp=-.10,hip=(0,.04,-.24),FL=(.24,-.40,0),FR=(-.24,.32,0),face=7,hy=.62,wind=(0,.15,.12));gd=P_(TI,anchor=an((.0,-.42,1.28),(-.98,0,.12),(0,-.3,.9),(-.36,.26)),bend=.05,hp=-.05,hip=(0,.06,-.24),FL=(.26,-.20,0),FR=(-.26,.30,0),face=4,hy=.62,wind=(0,.05,.05))
    fly=P_(TI,anchor=an((.0,-.62,1.06),(-.95,-.05,.22),(.2,-.3,.9),(-.36,.26)),bend=.38,hp=.02,hip=(0,.06,-.03),FL=(.26,-.58,.42),FR=(-.26,-.40,.20),face=10,tilt=-.22,wind=(0,-.35,.10))
    T_=pk(t,[(46.92,aim),(48.92,aim),(49.26,gd,'s'),(49.60,gd),(49.72,fly,'o'),(52,fly)]);rc=sum(.10*pulse(t,q,9) for q in(47.22,47.92,48.62));
    if t<49.1:T_['anchor']=an(T_['anchor'][0]+A([0,rc,0]),*T_['anchor'][1:])
    ty=TY;tz=0.;tx=.0
    if t>49.62:
        s=t-49.62;ty=TY+eo(t,49.62,50.86,1.5)*23.5;tx=-.9*eo(t,49.62,50.86);z=0
        for a,e_,h in((0,.46,1.25),(.46,.84,.75),(.84,1.24,.5)):
            if a<=s<e_:k=(s-a)/(e_-a);tz=h*4*k*(1-k)
        T_['tilt']=-.22-.26*min(s,1.2);T_['root']=A([tx,ty,tz-.1])
        if s>1.24:u=back(t,50.86,51.05,1.5);T_=P_(T_,HL=(.3,-.3,-.2),anchor=an((.05,-.62,1.12-.06*u),(-.93,-.05,.30),(.2,-.3,.9),(-.36,.26)),bend=.42+.10*u,FL=(.34,-.82,.70),FR=(-.34,-.80,.70),fpL=-.9,fpR=-.9,hp=.05+.12*u,hr=.16*u,face=10,wind=(0,-.02,.05));T_['tilt']=-.16;T_['root']=A([tx,ty,-.70])
    else:T_['root']=A([tx,ty,0])
    T_['yaw']=0.+.0;T_['wt']=t*30;return T_,K_
def S1fx(t,K,y,z):pass
