# the episode. scene(t) -> who stands where, camera, light; fx runs after the figures are posed
from power import *
import json
import power;_gh=power._gh;_GH=power._GH
TALK=json.load(open(HERE+'/audio/talk.json'));P=rig.pose;mix=rig.mix;DUR=43.0
CUTS=[.64,1.35,2.70,3.95,5.75,7.05,8.45,9.95,11.90,13.35,14.90,16.90,18.10,19.85,21.25,22.72,23.60,24.50,25.60,25.96,26.28,26.60,26.94,27.20,28.40,29.95,32.60,33.95,35.75,37.50,39.72]
MOOD['noon'].update(amb0=(.36,.31,.36));MOOD['bright']=dict(shad='#b9c8a0',sky=['#ffffff','#f2fff9','#c8f5e4','#86dccb','#4fb3b4'],fog='#e4fff4',cloud='#ffffff',bg=1.15,amb0=(.42,.52,.50),amb1=(.80,.95,.90),sunc=(.35,.45,.38),neonc=(0,0,0),stagec=(0,0,0),key2c=(0,0,0))
LT=dict(sun=('#fffaf0','#b0a4c4','#fff0c8',(0,0,0)),storm=('#ecfff7','#5f8f96','#7dffcc',(0,0,0)),face=('#fffaf2','#c4b2c8','#fff0c8',(0,0,0)),flash=('#ffffff','#8fc4b8','#d0fff0',(.03,.10,.07)))
SHK=[(.0,.05),(.15,.08),(1.62,.12),(1.90,.12),(3.47,.05),(5.02,.16),(6.78,.12),(8.62,.24),(9.00,.14),(12.48,.20),(13.75,.26),(15.75,.05),(17.08,.08),(17.48,.08),(18.72,.22),(19.02,.22),(23.22,.22),(24.59,.30),(24.95,.26),(25.90,.22),(26.54,.24),(29.1,.10),(29.5,.14),(31.38,.12),(36.42,.34),(36.95,.36),(38.72,.40),(39.80,.12)]
def shake(t):a=sum(k*pulse(t,q,6.5) for q,k in SHK)+(.030 if 25.6<t<29.9 else 0)+(.02 if 23.6<t<25.6 else 0);a=0 if 22.76<=t<23.2 else a;return A([nse(t,1)*a,nse(t,2)*a*.5,nse(t,3)*a]),nse(t,4)*a*7
def talk(t,who,rest,a=4,b=5):
    f=min(int(t*30),len(TALK['env'])-1);e=TALK['env'][f];return rest if TALK['who'][f]!=who or e<.10 else(a if e>.42 else b)
def wnd(t,x,y,z,g=.35):return A([x*(1+g*math.sin(t*9.1)+.5*g*math.sin(t*15.7+1)),y*(1+g*math.sin(t*8.3+2)),z+.05*math.sin(t*11+.5)])
def lp(a,b,u):return A(a,float)*(1-u)+A(b,float)*u
RS=P(HL=(.29,-.06,-.53),HR=(-.29,-.06,-.53),kL='fist',kR='fist',FL=(.17,-.04,0),FR=(-.17,.04,0),eL=(.45,1.,-.2),eR=(-.45,1.,-.2),face=6)
KS=P(HL=(.31,-.05,-.55),HR=(-.31,-.05,-.55),FL=(.17,-.03,0),FR=(-.17,.03,0),eL=(.45,1.,-.2),eR=(-.45,1.,-.2),face=0)
OFF=dict(cufL=0.,cufR=0.)
def lean(k=1,side=.17,**kw):   # weight on one hip, other leg loose, spine bent back over the standing leg. k=1: left leg stands
    a='L' if k>0 else 'R';b='R' if k>0 else 'L';d=dict(hip=(.060*k,0,-.035),hroll=-.10*k,side=side*k);d['F'+a]=(.12*k,.03,0);d['F'+b]=(-.25*k,-.17,0);d['fy'+b]=-.55*k;d['fy'+a]=.15*k;d['kn'+b]=(-.55*k,-1,0);d.update(kw);return d
CROSS=dict(HL=(-.13,-.30,-.235),HR=(.12,-.335,-.165),kL='relax',kR='relax',eL=(1.,-.30,-.75),eR=(-1.,-.30,-.75))
HIPL=dict(HL=(.245,-.03,-.435),eL=(1.,.45,.05),kL='fist')
def run(c,ph,amp=.46,**k):
    st,ct=math.sin(ph),math.cos(ph);b=dict(hip=(0,0,-.10-.05*abs(ct)),tilt=.30,bend=.18,twist=.30*ct,HL=(.32,.34*ct-.10,-.20+.12*abs(ct)),HR=(-.32,-.34*ct-.10,-.20+.12*abs(ct)),kL='fist',kR='fist',FL=(.11,-amp*ct,.06+.30*max(0,st)),FR=(-.11,amp*ct,.06+.30*max(0,-st)),fpL=-.4*ct,fpR=.4*ct,hp=-.30,wt=ph*2);b.update(k);return P_(c,**b)
yaw_=lambda d:math.atan2(d[0],-d[1])
TOPZ=GTOP;CL=A([.70,.50,.10]);CR=A([-.72,.38,.10])   # where the cuffs end up; Kazen stands at the origin
CS=1.45
def cuff(p,ax,up=(0,-1,.2),s=CS):
    for part,V,F_ in rig.cuffgeo(A(p,float),A(ax,float),A(up,float)+A([.01,.013,0]),s):Y[part].add(V,F_)
def stuck(t=None,glowk=0.):
    for p,sg in((CL,-1),(CR,1)):cuff(p,(.32*sg,.12,1.),(-.3*sg,1.,.2))
    if glowk:
        for p in(CL,CR):glow(p+A([0,0,.12]),.55,EM,.8*glowk)
def flying(t,t0,t1,a,b,arc_=0.,spin=17.,s=CS,tr=.10,ph=0.):   # one thrown cuff with its lightning tail; returns position or None
    if not t0<=t<t1:return None
    f=lambda q:lp(a,b,q)+A([0,0,arc_*4*q*(1-q)]);u=(t-t0)/(t1-t0);p=f(u);w=t*spin+ph;ax=A([math.cos(w),.25,math.sin(w)]);cuff(p,ax,(-math.sin(w),.1,math.cos(w)),s)
    Q=np.stack([f(max(0,u-tr*4*q/(t1-t0)*.35)) for q in np.linspace(1,0,14)]);X.ribbon(Q,np.linspace(.004,.10*s,14),EM,1.1,CB[0][:,2]);X.ribbon(Q+CB[0][:,2]*.01,np.linspace(.002,.032*s,14),WH_,1.6,CB[0][:,2]);return p
def dusty(c,t,t0,n=12,r=.35,v=2.2,life=1.1,k='dust',seed=0,up=.5,ln=None,wall=0):   # billow of dust that grows, thins and shrinks away
    s=t-t0
    if not 0<=s<life:return
    q=random.Random(seed*31+7);u=s/life
    for i in range(n):
        a=6.283*(i+q.random()*.8)/n;d=A([math.cos(a),math.sin(a)*(.8),0]) if not wall else A([math.cos(a),-.25,math.sin(a)*.95]);e=(1-math.exp(-3.2*u));p=A(c,float)+d*v*e*q.uniform(.45,1.)*.55+A([0,0,r*.35+up*e*q.uniform(.3,1.)]);R_=r*q.uniform(.6,1.15)*(.45+.9*e)*(1-u**2.2)
        if ln is not None:p=p+A(ln,float)*e*q.uniform(.2,1.)
        if R_>.02 and clearface(p,R_):ball(p,R_,k,id=i+seed)
def chipburst(c,t,t0,n=60,v=(1.5,5.),d=(0,0,1),sp=.7,s=(.012,.045),life=1.4,seed=1,g=9.8):
    a=t-t0
    if not 0<=a<life:return
    q=np.random.RandomState(seed);D_=A(d,float)+q.normal(0,sp,(n,3));D_/=np.linalg.norm(D_,axis=1)[:,None];p=A(c,float)+D_*q.uniform(*v,(n,1))*a-A([0,0,g/2])*a*a;fl=p[:,2]<.02;p[fl,2]=.02;z=q.uniform(*s,n)*(1-max(0,a-life+.3)/.3);an=q.uniform(0,6.28,(n,3))+a*q.uniform(-9,9,(n,3));h=q.rand(n)<.6;m=np.array([clearface(x,.07) for x in p]) if HEADS else np.ones(n,bool);chips(p[h&m],z[h&m],an[h&m],'peb');chips(p[~h&m],z[~h&m],an[~h&m],'peb2')
def floorchips(t,n,rad,h,seed=5,c=(0,0,0),k=1.):   # stones trembling up from the floor
    q=np.random.RandomState(seed);a=q.uniform(0,6.28,n);r_=rad*np.sqrt(q.uniform(.12,1,n));p=np.stack([c[0]+np.cos(a+t*.5)*r_,c[1]+np.sin(a+t*.5)*r_,.03+h*q.rand(n)**1.4*(1+.10*np.sin(t*5+a*3))],1);z=q.uniform(.012,.040,n)*k;an=q.uniform(0,6.28,(n,3))+t*q.uniform(-3,3,(n,3));m=q.rand(n)<.6
    m2=np.array([clearface(x,.05) for x in p]);chips(p[m&m2],z[m&m2],an[m&m2],'peb');chips(p[~m&m2],z[~m&m2],an[~m&m2],'peb2')
def fromcans(GK,to,t,w1=.26,n=460,s=(.010,.030),k=1.,side=1.):   # two rivers from the canisters to a wrist
    e=GK['can']
    for i in((0,2) if side<0 else(1,3)):
        o,d=e[i];Q=rig.curve3(o,o+d*.55+A([0,0,.25]),A(to,float),15,.42);m=max(3,int(2+13*k));stream(Q[:m],np.linspace(.04,w1,15)[:m],int(n*k),t,i,s,.7)
def ringstream(t,R0=1.15,z=.55,n=700,seed=9,a1=6.0,tilt=.22,k=1.):stream(np.stack([A([R0*math.cos(a+t*1.6),R0*math.sin(a+t*1.6)*.95,z+tilt*math.sin(a*1.0)]) for a in np.linspace(0,a1,34)]),.10,int(n*k),t,seed,(.010,.030),.10)
def goring(t,R0,z,om,L=2.6,w=.16,k=1.,ph=0.,col=EM,jag=.10):   # the light Renji leaves while he circles the arena
    a=np.linspace(-L,0,60)+t*om+ph;zz=int(t*15);q=np.random.RandomState(zz%50);j=q.normal(0,jag,(60,2));Q=np.stack([np.cos(a)*(R0+j[:,0]),np.sin(a)*(R0+j[:,0]),z+j[:,1]],1);u=np.linspace(0,1,60);N_=np.array([nz(CB[1]-x) for x in Q]);X.ribbon(Q,w*2.6*u+.004,col,.55*k,N_);X.ribbon(Q,w*u+.003,EM2,1.1*k,N_);X.ribbon(Q,w*.36*u+.002,WH_,2.2*k,N_);return Q[-1]
def blitz(t,th,R0,z,k=1.):
    Q=np.stack([A([math.cos(a),math.sin(a),0])*(R0+.02)+A([0,0,z+.16*math.sin(a*40+t*20)]) for a in np.linspace(th-.85,th-.02,34)]);N_=CB[0][:,2];zz=int(t*15)
    for w,c_,q_ in((.46,EM,.45),(.19,EM2,.9),(.06,WH_,1.9)):X.ribbon(Q,w*np.linspace(.15,1,34)*np.sin(np.linspace(.2,pi-.25,34))**.5,c_,q_*k,N_)
    for i in range(4):q=random.Random(zz*5+i);a=th-q.uniform(.05,.6);bolt(A([math.cos(a)*R0,math.sin(a)*R0,q.uniform(.5,1.4)]),A([math.cos(a-.1)*(R0+q.uniform(.4,1.8)),math.sin(a-.1)*(R0+q.uniform(.4,1.8)),q.uniform(0,2.6)]),zz*3+i,.16,.016,10,2)
def gold_(t,t0,p,n=26,v=(1.5,5),col=EM,sp=.8,life=.5,w=.012,seed=3,d=(0,0,1)):sparks(p,n,t0,t,col,d,sp,v,life,seed,7.,w)
def scene(t):
    f=int(round(t*30));h2=f//2;R_=K_=None;fs=None;foc=None;roll=0.;fx=lambda *a:None;md=('noon',None,0);tlx='sun';S_=dict(gz=0.,shR=1,shK=1)
    if t<.64:   # ============ 1a frame one: a cuff is already on its way into the lens
        w0=dict(FL=(.26,-.24,0),FR=(-.24,.26,0));K1=[(-.10,P_(RS,HL=(.34,-.42,-.04),HR=(-.46,.24,.30),twist=-.45,bend=.06,hip=(0,-.02,-.12),kL='open',kR='fist',hp=-.06,face=9,**w0)),(.06,P_(RS,HL=(.38,-.34,-.12),HR=(-.44,.22,.30),twist=-.36,bend=.08,hip=(0,-.02,-.12),kL='open',kR='fist',hp=-.06,face=9,**w0)),(.17,P_(RS,HL=(.42,.06,-.14),HR=(-.08,-.51,.02),twist=.45,bend=.34,hip=(0,-.10,-.16),kL='relax',kR='open',hp=-.20,face=9,**w0),'i'),(.64,P_(RS,HL=(.46,.02,-.20),HR=(-.16,-.44,-.16),twist=.34,bend=.30,hip=(0,-.09,-.15),kL='relax',kR='relax',hp=-.20,face=8,**w0),'o')]
        R_=P_(pk(t,K1),root=(0,17.0,TOPZ),yaw=.10,wind=wnd(t,.20,.24,.10),wt=t*30,**OFF);cam_=(kf(t,[(0,(-.42,13.95,TOPZ+.35)),(.64,(-.20,14.75,TOPZ+.62))]),(0,17.,TOPZ+1.20),kf(t,[(0,50),(.64,46)]));roll=kf(t,[(0,-7),(.17,3),(.64,5)])
        def fx(G,K):
            HEADS[:]=[];M=CB[0]
            for L_,t0,dx,dy in(('L',-.17,.26,-.10),('R',.15,-.30,.02)):
                h=G[L_]['h']+G[L_]['f']*.06
                if t<t0:cuff(h,(-.1,.3,1.),(0,-1,.1),1.15);arcs(h,h+A([-.18,-.1,.22]),t,1,.010,.06,4,.4)
                else:e=CB[1]+M[:,0]*dx+M[:,1]*dy+M[:,2]*.4;flying(t,t0,t0+.44,A([.12 if L_=='L' else -.10,16.5,TOPZ+1.34]),e,.03,20,1.2,.3,dx*5)
            HEADS[:]=[G['hc']];charge(G,t,.9);motes(t,(0,16,TOPZ+1.2),26,(3,2,1.6),[EM2,EM],.022,.6)
            for i in range(16):q=random.Random(i+h2*5);p=A([q.uniform(-1.8,1.8),q.uniform(14.6,16.6),TOPZ+q.uniform(.2,2.6)]);(streak(p,p+A([0,-q.uniform(.5,1.2),0]),.010,WH_*.6+EM*.4,.6,False) if np.linalg.norm(p-CB[1])>.9 and clearface(p,.25) else None)
    elif t<1.35:   # ======== 1b riding down behind the cuff, straight at Kazen
        u=((t-.64)/.71)**1.15;pa=A([-.35,15.6,TOPZ+1.6]);pb=A([-.62,1.55,1.42]);p=lp(pa,pb,u);d=nz(pb-pa);K_=P_(KS,root=(0,0,0),yaw=pi+.38,hy=-.36,face=6 if t<1.12 else 7,wind=wnd(t,.05,.12,.05),wt=t*26,**lean(1,.15,**HIPL))
        cam_=(p-d*1.40+A([.16,0,.44]),lp(A([-.25,-.2,.9]),A([-.12,0,1.30]),u),kf(t,[(.64,62),(1.35,46)]));roll=kf(t,[(.64,-9),(1.35,5)])
        def fx(G,K):
            HEADS[:]=[K['hc']]
            for o,ph,sd in((A([0,0,0]),0.,1.),(A([.72,-1.3,-.25]),2.,-1.)):
                q_=p+o;w=t*19*sd+ph;ax=A([math.cos(w),.25,math.sin(w)]);cuff(q_,ax,(-math.sin(w),.1,math.cos(w)),1.25);Q=np.stack([q_-d*x for x in np.linspace(1.5,0,14)]);X.ribbon(Q,np.linspace(.004,.10,14),EM,.8,CB[0][:,2],(.5,0));X.ribbon(Q+CB[0][:,2]*.01,np.linspace(.002,.03,14),WH_,1.3,CB[0][:,2],(.5,0));arcs(q_-d*.35,q_-d*.95+A([.1*sd,0,.12]),t,1,.008,.08,int(5+ph),.05)
            for i in range(30):q=random.Random(i+h2*7);a=q.uniform(0,6.28);R0=q.uniform(.9,2.6);M=CB[0];c_=p+d*q.uniform(-1.,5.)+M[:,0]*math.cos(a)*R0+M[:,1]*math.sin(a)*R0;(streak(c_,c_-d*q.uniform(.7,2.),.012,WH_,.6,False) if np.linalg.norm(c_-CB[1])>.9 else None)
    elif t<2.70:   # ======== 2 and missed: past both of Kazen's ears
        a1,a2=1.62,1.90;look=kf(t,[(1.35,0),(1.66,0),(1.80,.55,'o'),(1.95,.5),(2.14,-.55,'o'),(2.45,-.45),(2.68,.0)])
        sw=.15*eo(t,1.44,a1)*(1-sm(t,1.72,1.90))-.24*eo(t,1.74,a2+.02)*(1-sm(t,2.02,2.35));K_=P_(KS,root=(0,0,0),yaw=pi+.36,hy=look*.55-.32,hr=-sw*.8+.06*sm(t,2.2,2.4),hp=.02,face=6 if t<2.16 else 7,wind=wnd(t,.05,.10+.38*pulse(t,a1,5)+.38*pulse(t,a2,5),.05),wt=t*28,**lean(1,.17+sw,HR=(-.33,-.07-.10*abs(sw)*3,-.53),kR='relax',**HIPL))
        cam_=(kf(t,[(1.35,(-.75,3.35,1.25)),(2.70,(-.45,2.95,1.35))]),(.04,0,1.24),kf(t,[(1.35,46),(2.70,42)]));roll=kf(t,[(1.35,3),(2.70,-2)])
        def fx(G,K):
            HEADS[:]=[K['hc']];s0=A([.6,9.,6.2]);s1=A([-.7,9.,6.4])
            if flying(t,1.36,a1,s0,CL,0,18,CS,.3) is None and t>=a1:cuff(CL,(-.32,.12,1.),(.3,1.,.2))
            if flying(t,1.62,a2,s1,CR,0,18,CS,.3,1.) is None and t>=a2:cuff(CR,(.32,.12,1.),(-.3,1.,.2))
            for p,a_ in((CL,a1),(CR,a2)):dusty(p,t,a_,9,.15,1.0,.8,seed=int(a_*10),up=.25);chipburst(p,t,a_,26,(1,3.2),seed=int(a_*9));gold_(t,a_,p+A([0,0,.1]))
    elif t<3.95:   # ======== 3 that was the plan
        u=sm(t,2.7,3.95);R_=P_(RS,root=(0,17.0,TOPZ),yaw=-.12,bend=.10,hp=kf(t,[(2.7,.20),(3.35,.12),(3.60,-.06,'b'),(3.95,-.05)]),hr=.08,hy=.10,HL=(.30,-.10,-.42),HR=(-.30,-.10,-.42),face=6 if t<3.42 else 8,wind=wnd(t,.20,.10,.06),wt=t*30,**OFF);tlx='face'
        cam_=(kf(t,[(2.7,(-.42,14.9,TOPZ+1.52)),(3.40,(-.34,15.15,TOPZ+1.52)),(3.58,(-.28,15.55,TOPZ+1.54),'o'),(3.95,(-.27,15.6,TOPZ+1.54))]),(.02,17,TOPZ+1.52),30);roll=kf(t,[(2.7,-3),(3.42,-3),(3.6,4,'b'),(3.95,4)])
        def fx(G,K):
            HEADS[:]=[G['hc']];charge(G,t,.9 if t>3.4 else .5);motes(t,(0,16.6,TOPZ+1.5),30,(1.6,1,1.0),[EM2,EM],.012,.6)
            if 3.44<t<3.75:e=G['hc']+G['HM']@A([.05,-.105,.0]);flare(e+CB[0][:,2]*.05,.10*math.sin(pi*(t-3.44)/.31),EM,1.2)
    elif t<5.75:   # ======== 4 Kazen controls stone
        s=t-3.95;up=sm(t,4.55,5.0);K_=P_(KS,root=(0,0,0),yaw=kf(t,[(3.95,.25),(5.75,-.08)]),hip=(0,0,-.03),bend=-.04*up,hp=.04,HL=lp((.36,-.12,-.46),(.42,-.22,-.24),up),HR=lp((-.33,-.10,-.52),(-.47,-.24,.02),up),kL='claw',kR=('relax' if up<.4 else 'claw'),fR=lp((0,-.5,-.9),(-.5,-.6,.45),up),nR=lp((0.6,-.3,0),(.2,.25,.95),up),fL=(.3,-.8,-.4),nL=(-.2,.2,.9),face=6 if t<5.0 else 0,hr=.05,wind=wnd(t,.10,.12,.16+.1*up),wt=t*24)
        cam_=(kf(t,[(3.95,(-2.5,-3.0,.42)),(5.0,(-.9,-3.95,.62)),(5.75,(.35,-3.75,.90))]),(.0,0,kf(t,[(3.95,1.0),(5.75,1.16)])),kf(t,[(3.95,40),(4.98,46),(5.12,41,'o'),(5.75,38)]));roll=kf(t,[(3.95,-5),(5.75,3)])
        def fx(G,K):
            HEADS[:]=[K['hc']];k=sm(t,4.0,4.7);h=K['R']['h']+A([-.02,-.04,.30]);floorchips(t,int(260*k)+5,2.4,1.5*k,5);ringstream(t,1.10,.50,800,9,6.0*k+.2,.24)
            for side in(-1,1):fromcans(K,h if side<0 else A([.75,-.35,.85]),t,.10,240,(.008,.024),k,side)
            q=np.random.RandomState(4);n=300;d=q.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];r0=(.05+.13*eo(t,4.6,5.05)+.02*math.sin(t*9)+.05*pulse(t,5.02,6))*q.uniform(.35,1.,(n,1));M=rig.RZ(t*4)@rig.RX(.5);chips(h+(d*r0)@M.T,q.uniform(.012,.030,n)*k+1e-4,q.uniform(0,6.28,(n,3))+t*3,'peb')
            dusty((0,0,0),t,5.0,12,.20,2.8,.6,seed=4,up=.12)
    elif t<7.05:   # ======== 5 Renji swings first
        lt=6.62;y=kf(t,[(5.75,-10.4),(lt,-5.6,'l'),(7.05,-2.9,'l')]);u=cl((t-lt)/.8);z=1.25*4*u*(1-u) if t>lt else 0
        if t<lt:R_=run(RS,(t-5.75)*17,.50,root=(-.10,y,0),yaw=pi,face=2 if t<6.2 else 9,wind=wnd(t,.04,-.40,.10))
        else:j=sm(t,lt,6.85);R_=P_(RS,root=(-.10,y,z),yaw=pi,tilt=.20,bend=lp(.1,-.05,j),twist=lp(0,-.55,j),HR=lp((-.32,-.2,-.2),(-.30,.24,.10),j),HL=lp((.32,.2,-.2),(.24,-.38,.02),j),kL='open',FL=lp((.12,-.4,.1),(.14,-.30,.42),j),FR=lp((-.12,.4,.2),(-.14,.46,.22),j),fpR=.8,fpL=.2,hp=-.12,face=9,wind=wnd(t,.05,-.36,.05),wt=t*30);R_=mix(run(RS,(lt-5.75)*17,.50,root=(-.10,y,z),yaw=pi,face=9,wind=R_['wind'],wt=t*30),R_,sm(t,lt,lt+.17))
        cam_=(A([kf(t,[(5.75,-3.0),(6.6,-3.3),(7.05,-2.7)]),y+kf(t,[(5.75,1.9),(6.6,1.1),(7.05,.9)]),kf(t,[(5.75,.42),(6.6,.55),(7.05,.75)])]),A([0,y+.35,1.02+z*.75]),kf(t,[(5.75,48),(6.6,46),(7.05,42)]));roll=kf(t,[(5.75,5),(7.05,-4)])
        def fx(G,K):
            HEADS[:]=[G['hc']];charge(G,t,1.);
            for i in range(5):
                a=int((t-5.75)*17/pi)-i;t_=5.75+(a*pi+.6)/17
                if 5.75<t_<lt:dusty((-.1+.11*(-1)**a,-10.4+4.8*(t_-5.75)/(lt-5.75),0),t,t_,5,.13,.8,.42,seed=a+20,up=.16)
            if t>lt:dusty((-.1,-5.6,0),t,lt,12,.26,1.8,.6,seed=3,up=.3);h=G['R']['h'];flare(h+CB[0][:,2]*.10,.16+.12*sm(t,6.7,7.0),EM,1.);arcs(h,h+A([.05,-.5,.2]),t,2,.014,.12,5,.2)
            for i in range(26):q=random.Random(i+h2*7);p=A([q.uniform(-1.6,2.6),y+q.uniform(-3,3),q.uniform(.05,2.6)]);(streak(p,p+A([0,-q.uniform(.6,1.8),0]),.010,WH_*.7+EM*.3,.55,False) if np.linalg.norm(p-CB[1])>1. and clearface(p,.3) else None)
    elif t<8.45:   # ======== 6 a giant hand of rubble comes up around him
        s=t-7.05;y=kf(t,[(7.05,-3.9),(7.45,-3.0,'o'),(8.45,-2.55,'l')]);z=kf(t,[(7.05,.75),(7.45,1.05,'o'),(8.45,1.12,'l')])
        R_=P_(RS,root=(-.25,y,z),yaw=pi-.12,tilt=.16,twist=kf(t,[(7.05,-.55),(8.45,-.42)]),bend=.06,HR=lp((-.32,.22,.12),(-.30,.10,.10),sm(t,7.9,8.45)),HL=(.24,-.40,.0),kL='open',FL=(.14,-.28,.44),FR=(-.14,.44,.24),fpR=.8,fpL=.2,hp=-.10,face=9 if t<7.95 else 3,hy=kf(t,[(7.9,0),(8.15,-.45)]),wind=wnd(t,.04,-.22,.04),wt=t*16)
        K_=P_(KS,root=(.36,.42,0),yaw=.12,HL=(.32,-.06,-.46),HR=lp((-.34,-.20,-.30),(-.36,-.36,.06),sm(t,7.4,7.8)),kR='claw',fR=(-.2,-.9,.3),nR=(0,.2,1),face=0,wind=wnd(t,.08,.14,.06),wt=t*24)
        cam_=(kf(t,[(7.05,(1.36,2.15,1.62)),(8.45,(1.12,1.95,1.70))]),kf(t,[(7.05,(-.02,-3.2,1.72)),(8.45,(.16,-2.8,1.86))]),kf(t,[(7.05,40),(8.45,36)]));roll=kf(t,[(7.05,-3),(8.45,3)])
        def fx(G,K):
            HEADS[:]=[G['hc'],K['hc']];charge(G,t,1.);h=G['R']['h'];flare(h+CB[0][:,2]*.1,.20,EM,1.)
            k=eo(t,7.45,8.30);c=lp((1.15,-3.9,-1.4),(.62,-3.75,1.95),k);stonehand(c,lp((-.05,.1,1),(-.28,.22,.93),k),lp((-.8,.6,.1),(-.55,.80,-.25),k),6.4,('open','claw',.10+.75*sm(t,7.95,8.45)),t,True,rig.curve3(A([1.5,-3.6,-.4]),A([1.35,-4.0,.5]),c-A([-.10,.10,.42]),12,.4),num=2600)
            dusty((1.15,-3.8,0),t,7.45,14,.34,2.0,.9,seed=11,up=.3);chipburst((1.15,-3.8,.1),t,7.45,90,(2,6),seed=8);floorchips(t,140,2.4,1.4,6,(.6,-3.0,0))
    elif t<9.95:   # ======== 7 snatched out of the air
        g_=sm(t,8.45,8.62);z=kf(t,[(8.45,1.05),(8.62,1.05),(9.0,1.35,'o'),(9.95,2.05)]);wr=math.sin(t*22)*pulse(t,8.62,1.1)
        R_=P_(RS,root=(-.2,-2.5,z),yaw=pi+.35,tilt=.06+.05*wr,roll=.10*wr,twist=.12*wr,HR=lp((-.32,.10,.12),(-.40,-.16,.22+.10*wr),g_),HL=lp((.26,-.40,0),(.42,-.14,.16-.10*wr),g_),kL='open',kR='fist',eL=(1,.3,.3),eR=(-1,.3,.3),FL=(.15,-.16-.20*wr,.12+.10*abs(wr)),FR=(-.14,.18+.2*wr,.10),fpL=.5,fpR=.6,hp=.10,face=3 if t<8.75 else 2,wind=wnd(t,.05,.08,-.05),wt=t*20)
        K_=P_(KS,root=(.35,1.35,0),yaw=-.30,HL=(.32,-.06,-.46),HR=(-.34,-.40,lp(.02,.20,sm(t,8.9,9.8))),kR='claw' if t<8.6 else 'fist',face=0,hp=.10,wind=wnd(t,.10,.10,.05),wt=t*22)
        cam_=(kf(t,[(8.45,(-2.7,1.05,.95)),(9.95,(-2.95,.75,.62))]),kf(t,[(8.45,(.05,-2.4,1.62)),(9.0,(.08,-2.4,1.95)),(9.95,(.10,-2.4,2.62))]),kf(t,[(8.45,42),(8.62,38,'o'),(9.95,46)]));roll=kf(t,[(8.45,-4),(9.95,3)])
        def fx(G,K):
            HEADS[:]=[G['hc'],K['hc']];w=G['hip']+A([0,0,.02]);fv=nz(A([-.92,-.38,.0]));nv=nz(A([-.38,.92,.0]));c=w-nv*.32-fv*.27+lp((.8,-.6,0),(0,0,0),g_)+A([0,0,-.03]);stonehand(c,fv,nv,6.6,('claw','grip',g_),t,False,rig.curve3(A([1.25,1.9,.6]),A([1.9,.9,1.5]),c-fv*.50,13,.45),num=2800)
            for side in(1,):fromcans(K,A([1.25,1.9,.6]),t,.14,200,(.010,.028),1.,side)
            dusty(w-A([0,0,.35]),t,8.62,9,.15,2.0,.45,seed=5,up=.0);chipburst(w,t,8.62,90,(1.5,5),seed=5);charge(G,t,.8*(1-.5*sm(t,8.8,9.6)));
            if t<8.9:gold_(t,8.62,w,40,(3,8))
            dusty((-.2,-2.5,0),t,9.0,9,.22,1.6,.8,seed=9,up=.15)
    elif t<11.90:   # ======== 8 "Stone beats lightning."
        s=t-9.95;wr=math.sin(t*13)*.5;R_=P_(RS,root=(.90,1.15,1.58+.05*math.sin(t*2.2)),yaw=-.30,roll=.07*wr,twist=.12*wr,HR=(-.40,-.18,.20+.08*wr),HL=(.42,-.14,.18-.08*wr),kL='claw',kR='fist',eL=(1,.3,.3),eR=(-1,.3,.3),FL=(.15,-.10-.14*wr,.12),FR=(-.14,.10+.14*wr,.10),fpL=.5,fpR=.6,hp=.12,face=2,wind=wnd(t,.05,.05,-.03),wt=t*20)
        nod=.05*math.sin((t-10.2)*5.5) if 10.15<t<11.8 else 0;K_=P_(KS,root=(-.33,0,0),yaw=.44,**lean(-1,.16),HR=(-.40,-.30,-.10-.03*math.sin(t*9)*(t<11.8)),kR='fist',fR=(-.10,-.45,1.),nR=(.35,.85,.35),face=talk(t,'K',7,1,8),**HIPL,hp=.05+nod,hr=.10,hy=-.36,wind=wnd(t,.09,.08,.04),wt=t*20);tlx='face'
        cam_=(kf(t,[(9.95,(-.55,-3.15,1.32)),(11.9,(-.62,-2.80,1.40))]),kf(t,[(9.95,(.06,0,1.70)),(11.9,(.0,0,1.76))]),43);roll=kf(t,[(9.95,-3),(11.9,-1)])
        def fx(G,K):
            HEADS[:]=[G['hc'],K['hc']];w=G['hip']+A([0,0,.02]);fv=nz(A([-.95,-.10,.05]));nv=nz(A([-.10,.0,.0])+np.cross(A([0,0,1.]),fv)*1.);nv=nz(A([.10,-.95,0]));c=w-nv*.34-fv*.13;stonehand(c,fv,nv,5.2,'grip',t,True,rig.curve3(A([1.9,1.6,-.3]),A([2.3,1.4,1.3]),c-fv*.50,13,.45),num=2800);fromcans(K,A([1.7,1.3,.2]),t,.13,240,(.008,.022),1.,1);charge(G,t,.35)
    elif t<13.35:   # ======== 9 thrown
        t0=12.48;T1=13.75;a,b=A([-.2,-2.4,2.3]),A([0,16.8,TOPZ+.1])
        if t<t0:p=kf(t,[(11.9,(.1,-1.0,1.7)),(12.28,(-.2,-3.1,1.5),'o'),(t0,(-.2,-2.2,2.45),'i')]);sp=0
        else:u=(t-t0)/(T1-t0);p=lp(a,b,u)+A([0,0,3.6*4*u*(1-u)]);sp=(t-t0)*9.5
        R_=P_(RS,root=p,yaw=pi,tilt=-sp if t>=t0 else kf(t,[(11.9,0),(12.28,-.35),(t0,.4,'i')]),HR=(-.44,-.10,.22),HL=(.44,-.14,.18),kL='open',kR='open',eL=(1,.3,.3),eR=(-1,.3,.3),FL=(.18,-.26,.22),FR=(-.16,.24,.14),fpL=.5,fpR=.6,face=3,wind=wnd(t,.05,-.20,.05),wt=t*24)
        sw_=kf(t,[(11.9,0),(12.28,-.6,'o'),(t0+.04,1.,'i'),(13.35,.85)]);K_=P_(KS,root=(.35,1.05,0),yaw=kf(t,[(11.9,-.3),(12.4,-.3),(13.0,-1.9)]),HL=(.36,.02,-.42),HR=lp((-.36,.24,.06),(-.22,-.40,.34),cl((sw_+.6)/1.6)),kR='fist' if t<t0 else 'open',twist=.35*sw_,bend=.12*max(0,sw_),face=9 if t>12.3 else 0,hip=(0,0,-.08),FL=(.22,-.18,0),FR=(-.22,.20,0),wind=wnd(t,.12,.14,.05),wt=t*24)
        cam_=(kf(t,[(11.9,(-2.3,-7.6,.62)),(t0,(-2.5,-8.0,.50)),(13.35,(-1.9,-7.2,.80))]),kf(t,[(11.9,(.25,-1.2,1.75)),(t0-.05,(.15,-1.,2.0)),(12.95,(.1,8.0,6.6),'s'),(13.35,(.0,15.5,9.6),'o')]),kf(t,[(11.9,46),(t0,50),(13.35,34)]));roll=kf(t,[(11.9,3),(t0,-6),(13.35,4)])
        def fx(G,K):
            HEADS[:]=[K['hc'],G['hc']]
            if t<t0:
                w=G['hip']+A([0,0,.02]);fv=nz(A([-.92,-.38,.0]));nv=nz(A([-.38,.92,.0]));c=w-nv*.32-fv*.27;o_=sm(t,t0-.05,t0);stonehand(c,fv,nv,6.2,('grip','open',o_),t,False,rig.curve3(A([1.25,1.9,.6]),A([2.1,.7,1.7]),c-fv*.50,13,.45),num=2600)
            else:
                e=t-t0;c=lp((.35,-1.95,2.35),(.5,-.2,1.6),sm(t,t0,13.1));k=1-.85*sm(t,12.8,13.35);stonehand(c+A([0,1.2*eo(t,t0,t0+.3),.3]),(-.35,.75,.55),(-.5,-.4,.7),5.2*(.5+.5*k),'open',t,True,rig.curve3(A([1.25,1.9,.6]),A([2.1,1.2,1.7]),c+A([.3,.9,.0]),13,.45),num=int(2400*k)+50,loose=e*2)
                Q=np.stack([lp(a,b,q_)+A([0,0,3.6*4*q_*(1-q_)]) for q_ in np.linspace(max(0,(t-.22-t0)/(T1-t0)),(t-t0)/(T1-t0),12)]);X.ribbon(Q,np.linspace(.02,.22,12),WH_*.8+EM*.2,.5,CB[0][:,2],(.8,0))
            fromcans(K,A([1.25,1.9,.6]),t,.14,200,(.010,.028),1.,1);dusty((-.2,-2.2,0),t,t0,14,.30,2.6,.7,seed=8,up=.2);chipburst((-.2,-2.2,2.3),t,t0,120,(2,7),(0,.8,.5),.5,seed=12)
    elif t<14.90:   # ======== 10 the highest arch
        T1=13.75;u=(t-13.35)/(T1-13.35);y=kf(t,[(T1,16.75),(14.25,17.75,'o')]);
        if t<T1:R_=P_(RS,root=lp((0,13.2,TOPZ+2.3),(0,16.75,TOPZ),u)+A([0,0,.5*4*u*(1-u)]),yaw=0,tilt=lp(-1.7*2,0,eo(t,13.35,T1,2)),HL=(.40,-.20,.10),HR=(-.40,-.20,.10),kL='open',kR='open',FL=(.18,-.22,.30),FR=(-.18,.10,.34),face=2,wind=wnd(t,.04,.2,.10),wt=t*24)
        else:
            c_=dict(hip=(0,.05,-.42),bend=.62,hp=-.46,HL=(.24,-.46,-.40),HR=(-.46,.16,-.02),kL='open',fL=(0,-.5,-1),kR='claw',FL=(.26,-.30,0),FR=(-.26,.36,0),knL=(.6,-1,0),knR=(-.6,-1,0),fpR=.5,face=2)
            R_=P_(pk(t,[(T1,P_(RS,**dict(c_,hip=(0,0,-.20),bend=.3,hp=-.2,FL=(.2,-.2,0),FR=(-.2,.2,0),fpR=0.))),(T1+.12,P_(RS,**c_),'o'),(14.34,P_(RS,**c_)),(14.74,P_(RS,FL=(.22,-.10,0),FR=(-.20,.14,0),bend=.10,hp=-.02,face=6,HL=(.32,-.12,-.42),HR=(-.32,-.12,-.42)))]),root=(0,y,TOPZ),yaw=0,wind=wnd(t,.12,.22*(1-sm(t,13.8,14.4))+.05,.05),wt=t*24);R_=mix(P_(RS,root=(0,y,TOPZ),yaw=0,HL=(.40,-.20,.10),HR=(-.40,-.20,.10),kL='open',kR='open',FL=(.18,-.22,.12),FR=(-.18,.10,.12),hip=(0,0,-.10),face=2,wind=R_['wind'],wt=t*24),R_,sm(t,T1-.03,T1+.12))
        cam_=(kf(t,[(13.35,(-2.7,12.4,TOPZ+.05)),(14.9,(-2.0,13.3,TOPZ+.30))]),kf(t,[(13.35,(0,16.2,TOPZ+1.6)),(T1,(0,16.9,TOPZ+.80),'s'),(14.35,(0,17.4,TOPZ+.75)),(14.9,(0,17.6,TOPZ+1.05))]),kf(t,[(13.35,52),(14.9,42)]));roll=kf(t,[(13.35,7),(T1,-5),(14.9,-2)]);S_['gz']=TOPZ
        def fx(G,K):
            HEADS[:]=[G['hc']];dusty((0,16.9,TOPZ),t,T1,11,.20,1.8,.8,seed=3,up=.16);chipburst((0,16.7,TOPZ+.05),t,T1,80,(1.5,5),(0,-.4,.8),.6,seed=4)
            for i in range(7):t_=T1+.05+.06*i;dusty((.15*(-1)**i,kf(t_,[(T1,16.75),(14.25,17.75,'o')])-.3,TOPZ),t,t_,4,.10,.6,.45,seed=30+i,up=.10)
            charge(G,t,.5)
    elif t<16.90:   # ======== 11 the cuffs come off
        o1,o2=15.74,16.02;ca=16.42;cL,cR=sm(t,15.0,15.3),sm(t,16.05,16.4);fist=dict(HL=A([.17,-.36,.04]),HR=A([-.17,-.36,.04]));low=dict(HL=A([.20,-.37,-.10]),HR=A([-.20,-.37,-.10]))
        dn=dict(HL=(.30,-.10,-.44),HR=(-.30,-.10,-.44));q=.05*pulse(t,o1,14);q2=.05*pulse(t,o2,14)
        hl=lp(lp(dn['HL'],fist['HL'],cL),low['HL'],cR)+A([0,0,-q]);hr=lp(lp(dn['HR'],fist['HR'],cL),low['HR'],cR)+A([0,0,-q2]);dip=.05*pulse(t,ca,12)
        R_=P_(RS,root=(0,17.5,TOPZ),yaw=-.08,HL=hl-A([0,0,dip]),HR=hr-A([0,0,dip]),fL=lp(lp((0,-.4,-1),(.05,-.35,1),cL),(.1,-1,.35),cR),fR=lp(lp((0,-.4,-1),(-.05,-.35,1),cL),(-.1,-1,.35),cR),nL=(-.15,.9,.35),nR=(.15,.9,.35),eL=(1.,.1,-.7),eR=(-1.,.1,-.7),kL='fist' if t<16.2 else('open' if t<ca else 'fist'),kR='fist' if t<16.2 else('open' if t<ca else 'fist'),hp=kf(t,[(14.9,.02),(15.3,.20),(16.4,.16),(16.7,.0)]),face=6 if t<16.45 else 0,cufL=1. if t<o1 else 0.,cufR=1. if t<o2 else 0.,wind=wnd(t,.12,.08,.05),wt=t*24)
        cam_=(kf(t,[(14.9,(-.55,15.0,TOPZ+1.18)),(16.9,(-.15,15.45,TOPZ+1.22))]),kf(t,[(14.9,(0,17.5,TOPZ+1.30)),(16.9,(0,17.5,TOPZ+1.34))]),43);roll=kf(t,[(14.9,3),(16.9,-2)]);S_['gz']=TOPZ;tlx='face'
        def fx(G,K):
            HEADS[:]=[G['hc']]
            for L_,o in(('L',o1),('R',o2)):
                g=G[L_];sg=1 if L_=='L' else -1
                if t>=o:
                    d=nz(g['h']-g['el']);p0=g['h']-d*.078;h=g['h']+g['f']*.045+A([.075*sg,-.02,.02]);e=(ca-o);u=cl((t-o)/e);a0=A([.17*sg,17.14,TOPZ+1.36]);p=lp(a0,h,u)+A([0,-.10*math.sin(pi*u),.34*4*u*(1-u)*(1 if L_=='L' else .85)]) if u<1 else h;w=(1-u)*-(12.566 if L_=='L' else 6.283)*1.;ax=A([math.sin(w)*.9+.12*sg,-.25,math.cos(w)]);cuff(p,ax,(math.cos(w)*.2,-1,.1),lp(1.,1.15,u));gold_(t,o,a0,24,(1,3.5),EM,.8,.4,.007,seed=5+sg);glow(a0,.35,EM,1.1*pulse(t,o,9))
                    if t>ca:arcs(h,h+A([.10*sg,-.05,.24]),t,1,.007,.05,8+sg,.25)
            charge(G,t,.35)
    elif t<18.10:   # ======== 12 both thrown down into the arena
        a1,a2=17.08,17.48;w0=dict(FL=(.24,-.26,0),FR=(-.22,.28,0),hip=(0,.04,-.10),kL='fist',kR='fist')
        K1=[(16.9,P_(RS,HL=(.26,-.34,-.06),HR=(-.42,.20,.16),twist=-.30,**w0)),(a1-.06,P_(RS,HL=(.28,-.32,-.02),HR=(-.42,.26,.26),twist=-.48,bend=-.05,**w0)),(a1+.05,P_(RS,HL=(.36,.10,-.10),HR=(-.06,-.50,-.02),twist=.42,bend=.28,**dict(w0,kR='open')),'i'),(a2-.10,P_(RS,HL=(.42,.26,.24),HR=(-.20,-.36,-.20),twist=.55,bend=.12,**dict(w0,kR='open')),'s'),(a2+.05,P_(RS,HL=(.06,-.50,-.02),HR=(-.38,.10,-.20),twist=-.42,bend=.34,**dict(w0,kL='open',kR='open')),'i'),(18.1,P_(RS,HL=(.16,-.42,-.16),HR=(-.38,.06,-.30),twist=-.30,bend=.26,**dict(w0,kL='open',kR='open')),'o')]
        R_=P_(pk(t,K1),root=(0,17.0,TOPZ),yaw=0,hp=-.10,face=9,wind=wnd(t,.14,.10,.06),wt=t*26,**OFF);K_=P_(KS,root=(0,0,0),yaw=pi,face=0)
        cam_=(kf(t,[(16.9,(1.15,20.3,TOPZ+2.25)),(18.1,(.85,19.9,TOPZ+2.45))]),kf(t,[(16.9,(.10,14.6,TOPZ-.2)),(17.5,(.12,12.5,TOPZ-1.2)),(18.1,(.10,9.,TOPZ-3.2))]),kf(t,[(16.9,50),(18.1,46)]));roll=kf(t,[(16.9,-5),(18.1,4)]);S_['gz']=TOPZ;S_['shK']=0
        def fx(G,K):
            HEADS[:]=[G['hc']];blob(0,0,.42,.012)
            if t<a1:cuff(G['R']['h']+G['R']['f']*.06,(0,.2,1),(-1,0,0),1.15)
            else:flying(t,a1,18.72,(-.06,16.45,TOPZ+1.35),CR,.6,16,CS,.5)
            if t<a2:cuff(G['L']['h']+G['L']['f']*.06,(0,.2,1),(1,0,0),1.15)
            else:flying(t,a2,19.02,(.06,16.45,TOPZ+1.35),CL,.6,16,CS,.5,2.)
            charge(G,t,.8)
    elif t<19.85:   # ======== 13 right past him
        a1,a2=18.72,19.02;K_=P_(KS,root=(0,0,0),yaw=pi-.40,hy=.36+kf(t,[(18.1,0),(18.80,0),(19.0,-.55,'o'),(19.12,-.55),(19.36,.22,'o'),(19.62,.18),(19.84,.0)]),hr=.05,hp=.04,face=7 if t<18.7 or t>19.40 else 6,**lean(-1,.15,**CROSS),wind=wnd(t,.05,.10+.30*pulse(t,a1,4)+.30*pulse(t,a2,4),.05),wt=t*26)
        cam_=(kf(t,[(18.1,(.25,4.7,.34)),(19.85,(.05,4.2,.42))]),kf(t,[(18.1,(0,0,1.5)),(18.7,(0,0,1.12)),(19.85,(0,0,1.08))]),kf(t,[(18.1,46),(19.85,42)]));roll=kf(t,[(18.1,4),(19.85,-1)])
        def fx(G,K):
            HEADS[:]=[K['hc']];s0=A([-.05,12.,7.4]);s1=A([.05,12.,7.4])
            if flying(t,18.12,a1,s0,CR,.2,18,CS,.35) is None and t>=a1:cuff(CR,(.32,.12,1.),(-.3,1.,.2))
            if flying(t,18.42,a2,s1,CL,.2,18,CS,.35,2.) is None and t>=a2:cuff(CL,(-.32,.12,1.),(.3,1.,.2))
            for p,a_ in((CR,a1),(CL,a2)):dusty(p,t,a_,10,.17,1.2,.9,seed=int(a_*10),up=.3);chipburst(p,t,a_,40,(1,4),seed=int(a_*9));gold_(t,a_,p+A([0,0,.1]))
    elif t<21.25:   # ======== 14 "Seriously?"
        k=back(t,19.97,20.30,1.4);nd=.045*math.sin((t-20.2)*6)*(20.2<t<21.1);K_=P_(KS,root=(0,0,0),yaw=pi-.42,hy=.44,hr=.07+.19*k,hp=.05+nd,face=talk(t,'K',7,1,8),wind=wnd(t,.06,.07,.03),wt=t*18,**lean(-1,.17,HL=lp(CROSS['HL'],HIPL['HL'],sm(t,19.90,20.2)),eL=lp(CROSS['eL'],HIPL['eL'],sm(t,19.90,20.2)),kL='relax',HR=lp(CROSS['HR'],(-.46,-.30,-.12+nd),k),eR=lp(CROSS['eR'],(-.05,.45,-1.),k),kR='open',fR=lp((.1,.4,.3),(.72,.66,.16),k),nR=lp((0,-1,0),(.0,.35,1),k)));tlx='face'
        cam_=(kf(t,[(19.85,(-.30,3.25,1.28)),(21.25,(-.22,2.95,1.36))]),(.09,0,1.34),46);roll=kf(t,[(19.85,-2),(21.25,1)])
        def fx(G,K):stuck()
    elif t<22.72:   # ======== 15 he wasn't aiming at him
        k=sm(t,21.75,22.15);R_=P_(RS,root=(0,17.0,TOPZ),yaw=.05,twist=.18*k,HR=lp((-.30,-.08,-.52),(-.40,-.38,-.24),k),kR='relax' if k<.4 else 'open',fR=lp((0,-.4,-1),(-.25,-1,.05),k),nR=lp((.9,-.2,0),(.3,.1,1),k),HL=(.31,-.05,-.44),FL=(.22,.06,0),FR=(-.20,-.12,0),bend=.08,hip=(.05,0,-.05),hroll=-.08,side=.12,hr=.07,hp=-.06,face=6 if t<22.2 else 8,wind=wnd(t,.22,.12,.10),wt=t*28,**OFF)
        cam_=(kf(t,[(21.25,(-.95,13.7,TOPZ+.18)),(22.72,(-.62,14.35,TOPZ+.42))]),(-.02,17,TOPZ+1.18),kf(t,[(21.25,44),(22.72,40)]));roll=kf(t,[(21.25,-5),(22.72,-1)]);S_['gz']=TOPZ;md=('noon','storm',.55*sm(t,21.6,22.7))
        def fx(G,K):
            HEADS[:]=[G['hc']];h=G['R']['h']+G['R']['f']*.10;kk=sm(t,21.95,22.6);charge(G,t,.5+.5*kk)
            if kk>0:
                glow(h,.28*kk+.05,EM,1.2*kk);z=int(t*15)
                for i in range(4):q=random.Random(z*9+i);bolt(h,h+nz(A([q.uniform(-1,1),q.uniform(-1,.2),q.uniform(-1,1)]))*.36*kk,z*5+i,.05,.008,7,1)
            motes(t,(0,16.4,TOPZ+1.2),34,(2,1.4,1.4),[EM2,EM],.016,.8)
    elif t<23.60:   # ======== 16 dead silence, then it jumps
        j=t>=23.2;fz=P_(KS,root=(0,0,0),yaw=pi-.42,hy=.44,hr=.14,hp=.05,face=7,wind=A([.02,.05,.02]),wt=23.*18,**lean(-1,.17,**dict(HIPL,HR=(-.42,-.26,-.22),eR=(-.05,.45,-1.),kR='open',fR=(.70,.66,-.05),nR=(.0,.35,1))));rc=P_(KS,root=(0,0,0),yaw=pi-.16,hy=.1,bend=.14,hip=(0,.05,-.13),HL=(.44,-.26,-.02),HR=(-.46,-.22,.04),kL='open',kR='open',fL=(-.55,.45,.75),fR=(.55,.45,.75),nL=(0,.8,-.45),nR=(0,.8,-.45),FL=(.27,-.14,0),FR=(-.25,.16,0),face=3,wind=wnd(t,.1,.16,.2),wt=t*28);K_=mix(fz,rc,back(t,23.2,23.36,1.6)) if j else fz
        cam_=(kf(t,[(22.72,(.02,5.2,.36)),(23.2,(.02,5.1,.36)),(23.3,(.0,4.7,.38),'o'),(23.6,(0,4.6,.40))]),(0,0,1.02),41);md=('noon','storm',1. if j else .55);tlx='storm' if j else 'sun'
        def fx(G,K):
            stuck(t,.35 if not j else 1.4);HEADS[:]=[K['hc']]
            if not j:
                if t>22.95:spark(CR+A([0,.1,.2]),.05,EM2,1.4,t*3)
            else:arcs(CL+A([0,.10,.2]),CR+A([0,.10,.2]),t,3,.022,.24,1,.45);arcs(CL+A([0,-.1,.2]),CR+A([0,-.5,.25]),t+3,1,.014,.3,4,.1)
    elif t<24.50:   # ======== 17 inside the current
        a=kf(t,[(23.6,-.45),(24.5,.35)]);K_=P_(KS,root=(0,0,0),yaw=pi,HL=(.40,-.26,-.20),HR=(-.40,-.26,-.20),kL='open',kR='open',fL=(-.55,.45,.75),fR=(.55,.45,.75),nL=(0,.8,-.45),nR=(0,.8,-.45),face=3 if t<24.05 else 11,hy=kf(t,[(23.6,-.45),(23.95,-.4),(24.2,.45,'o'),(24.5,.4)]),hip=(0,.03,-.06),bend=.06,wind=wnd(t,.10,.14,.26),wt=t*28);md=('storm',None,0);tlx='storm'
        cam_=(A([3.1*math.sin(a),3.1*math.cos(a),1.02]),(0,0,1.30),42);roll=kf(t,[(23.6,-4),(24.5,5)])
        def fx(G,K):
            stuck(t,1.2);HEADS[:]=[K['hc']]
            for i in range(3):b=i*2.1+t*3;Q=[A([1.15*math.cos(b+u),1.0*math.sin(b+u),.25+.42*i+.1*math.sin(b*2+u*3)]) for u in np.linspace(0,2.2,5)];[bl(Q[j],Q[j+1],int(t*15)*31+i*7+j,.10,.014,8,1) for j in range(4)]
            arcs(CL+A([0,0,.2]),CR+A([0,-.8,.2]),t,2,.018,.25,1,.25)
    elif t<25.60:   # ======== 18 lightning rods
        K_=P_(KS,root=(0,0,0),yaw=pi+.1,HL=(.42,-.22,.02),HR=(-.42,-.22,.02),kL='open',kR='open',fL=(-.4,.3,.9),fR=(.4,.3,.9),nL=(0,1,-.3),nR=(0,1,-.3),face=11,hip=(0,.04,-.14),bend=.10,FL=(.24,-.12,0),FR=(-.24,.14,0),wind=wnd(t,.10,.20,.30),wt=t*28);b1,b2=24.59,24.95
        cam_=(kf(t,[(24.5,(-2.9,6.4,.55)),(25.6,(-2.1,6.9,.75))]),(0,0,2.15),kf(t,[(24.5,50),(25.6,56)]));roll=kf(t,[(24.5,-5),(25.6,-2)]);md=('storm','bright',.55*max(pulse(t,b1,7),pulse(t,b2,6)));tlx='flash' if (t-b1)%.36<.1 and t>b1 else 'storm'
        def fx(G,K):
            stuck(t,1.6);HEADS[:]=[K['hc']];z=int(t*15)
            for p,b_,sx in((CL,b1,1.6),(CR,b2,-1.8)):
                if t>=b_:
                    k_=.55+.45*pulse(t,b_,3)
                    for i in range(3):bolt(A([p[0]+sx*(1+.3*i),p[1]-2.0+i,14.]),p+A([0,0,.15]),z*13+i+int(sx*10),.75,.11*k_*(1-.35*i),26,5 if i==0 else 2)
                    glow(p+A([0,.1,.2]),2.0*k_,EM,1.);glow(p+A([0,.12,.2]),.7*k_,WH_,.9);dusty(p,t,b_,12,.22,2.2,.8,seed=int(b_*10),up=.3);gold_(t,b_,p,40,(3,8))
            arcs(CL+A([0,.05,.2]),CR+A([0,.05,.2]),t,3,.028,.30,1,.4)
    elif t<25.96:   # ======== 19a off the arch, straight down at the lens
        u=cl((t-25.6)/.30);p=lp((0,16.4,TOPZ),(.25,11.2,0),u)+A([0,0,1.1*4*u*(1-u)]);g_=t>25.9;R_=P_(RS,root=p,yaw=0,tilt=lp(.75,.15,u**3),bend=.25,hip=(0,0,-.05-.30*g_),HL=(.44,.10,.22),HR=(-.34,-.34,-.02),FL=(.20,-.36,.36*(1-u**4)),FR=(-.20,.34,.20*(1-u**4)),knL=(.5,-1,0),knR=(-.5,-1,0),hp=-.42,face=9,wind=(0,.2,.45),wt=t*30,**OFF)
        cam_=(kf(t,[(25.6,(1.05,8.4,.30)),(25.96,(.95,8.1,.45))]),p+A([0,0,1.0]),kf(t,[(25.6,26),(25.9,50),(25.96,54)]));roll=kf(t,[(25.6,10),(25.96,-4)]);md=('storm',None,0);tlx='storm';S_['shR']=1 if u>.8 else 0
        def fx(G,K):
            HEADS[:]=[G['hc']];Q=np.stack([lp((0,16.4,TOPZ),(.25,11.2,0),x)+A([0,0,1.1*4*x*(1-x)+.9]) for x in np.linspace(max(0,u-.5),u,16)]);N_=CB[0][:,2]
            for w,c_,k in((.36,EM,.5),(.14,EM2,.9),(.05,WH_,1.9)):X.ribbon(Q,w*np.linspace(.1,1,16),c_,k,N_,(.5,0))
            charge(G,t,1.);z=int(t*15)
            for i in range(3):q=random.Random(z*5+i);bolt(A([q.uniform(-3,3),17.5,TOPZ+q.uniform(-1,4)]),p+A([0,.3,1.]),z*3+i,.3,.030,14,2)
            if g_:dusty((.25,11.2,0),t,25.9,12,.30,3.,.5,seed=3,up=.2);gold_(t,25.9,(.25,11.2,.1),50,(3,9))
    elif t<26.28:   # ======== 19b beside him, flat out
        R0=10.1;om=2.5;th=-2.3+om*(t-25.96);p=A([math.cos(th),math.sin(th),0])*R0;tg=A([-math.sin(th),math.cos(th),0]);R_=run(RS,(t-25.6)*26,.56,root=p,yaw=yaw_(tg),roll=-.20,tilt=.55,face=9,wind=tg*-.55+wnd(t,.03,.03,.08),**OFF)
        th2=th+kf(t,[(25.96,.17),(26.28,.02)]);cam_=(A([math.cos(th2)*(R0-2.6),math.sin(th2)*(R0-2.6),kf(t,[(25.96,.34),(26.28,.60)])]),p+tg*.12+A([0,0,.92]),kf(t,[(25.96,54),(26.28,46)]));roll=kf(t,[(25.96,8),(26.28,-6)]);md=('storm',None,0);tlx='storm'
        def fx(G,K):HEADS[:]=[G['hc']];blitz(t,th,R0,.95,1.);charge(G,t,1.);[dusty((math.cos(th-.12*i)*R0,math.sin(th-.12*i)*R0,0),t,t-.05-.05*i,4,.17,1.,.4,seed=i+int(t*20)*0+20,up=.2) for i in range(5)]
    elif t<26.60:   # ======== 19c lens on the floor: he goes right over it
        R0=10.1;om=2.4;ths=.62;th=ths-.70+om*(t-26.28);p=A([math.cos(th),math.sin(th),0])*R0;tg=A([-math.sin(th),math.cos(th),0]);hop=.55*math.exp(-((th-ths)/.10)**2);R_=run(RS,(t-25.6)*26,.56,root=p+A([0,0,hop]),yaw=yaw_(tg),roll=-.10,tilt=.55,face=9,wind=tg*-.55+wnd(t,.03,.03,.08),**OFF)
        e=A([math.cos(ths),math.sin(ths),0])*(R0-.55)+A([0,0,.17]);a=cl((t-26.53)/.05);lk=lp(p+A([0,0,.85]),p+tg*1.5+A([0,0,1.0]),0);cam_=(e,lk,58);roll=kf(t,[(26.28,-10),(26.6,8)]);md=('storm',None,0);tlx='storm'
        def fx(G,K):HEADS[:]=[G['hc']];blitz(t,th,R0,.95+hop,1.1);charge(G,t,1.);[dusty((math.cos(th-.12*i)*R0,math.sin(th-.12*i)*R0,0),t,t-.05-.05*i,4,.17,1.,.4,seed=i+20,up=.2) for i in range(5)]
    elif t<26.94:   # ======== 19d on the wall itself
        R0=AR-.02;om=1.05;th=1.95+om*(t-26.60);er=A([math.cos(th),math.sin(th),0]);tg=A([-math.sin(th),math.cos(th),0]);iu=-er;zz=kf(t,[(26.6,1.55),(26.94,2.15)]);M_=np.stack([np.cross(-tg,iu),-tg,iu],1);T_=er*R0+A([0,0,zz]);R_=run(RS,(t-25.6)*27,.56,root=(0,0,0),yaw=0,tilt=.42,face=9,wind=(0,.55,.06),**OFF);R_['xf']=(M_,T_);S_['shR']=0
        ca=kf(t,[(26.6,2.085),(26.94,2.325)]);cam_=(A([math.cos(ca),math.sin(ca),0])*(R0-2.1)+A([0,0,kf(t,[(26.6,.75),(26.94,1.0)])]),er*(R0-.92)+A([0,0,zz+.02]),kf(t,[(26.6,50),(26.94,56)]));roll=kf(t,[(26.6,-9),(26.94,9)]);md=('storm',None,0);tlx='storm'
        def fx(G,K):
            HEADS[:]=[G['hc']];Q=np.stack([A([math.cos(a),math.sin(a),0])*(R0-.9)+A([0,0,zz+.10*math.sin(a*60+t*20)]) for a in np.linspace(th-.34,th-.01,30)]);N_=CB[0][:,2]
            for w,c_,k in((.40,EM,.45),(.16,EM2,.9),(.05,WH_,1.9)):X.ribbon(Q,w*np.linspace(.15,1,30),c_,k,N_)
            charge(G,t,1.);z=int(t*15)
            for i in range(5):a=th-.03-.05*i;c_=A([math.cos(a),math.sin(a),0])*(R0-.06)+A([0,0,zz]);chipburst(c_,t,t-.04-.05*i,14,(1,3.5),tuple(iu),.7,(.012,.04),.6,seed=i+3);dusty(c_,t,t-.04-.05*i,3,.13,.7,.4,seed=i+50,up=.0,ln=iu*.5)
    elif t<27.20:   # ======== 19e Kazen only sees light
        K_=P_(KS,root=(0,0,0),yaw=pi+kf(t,[(26.94,-.55),(27.20,.65)]),hy=kf(t,[(26.94,-.5),(27.2,.6)]),bend=.12,hip=(0,.03,-.12),HL=(.42,-.26,-.04),HR=(-.42,-.26,-.04),kL='open',kR='open',FL=(.27,-.12,0),FR=(-.25,.16,0),face=3,wind=wnd(t,.22,.14,.18),wt=t*30);cam_=(kf(t,[(26.94,(-.55,2.55,1.28)),(27.2,(.45,2.45,1.34))]),(0,0,1.44),44);roll=kf(t,[(26.94,7),(27.2,-7)]);md=('storm','bright',.10);tlx='storm'
        def fx(G,K):
            HEADS[:]=[K['hc']]
            for i in range(3):goring(t,4.6+1.6*i,.8+.55*i,-20.,2.6,.20,1.1,i*2.1,jag=.10)
            floorchips(t,90,2.6,1.6,7)
    elif t<28.40:   # ======== 20 from above: a ring of light
        K_=P_(KS,root=(0,0,0),yaw=pi+.3*math.sin(t*5),HL=(.44,-.10,-.10),HR=(-.44,-.10,-.10),kL='open',kR='open',face=11,FL=(.24,-.1,0),FR=(-.24,.1,0),wind=wnd(t,.1,.1,.25),wt=t*28);u=sm(t,27.2,28.4)
        cam_=(kf(t,[(27.2,(1.5,14.,18.)),(28.4,(-1.0,9.0,34.0))]),(0,0,.0),kf(t,[(27.2,52),(28.4,56)]));roll=kf(t,[(27.2,-12),(28.4,14)]);md=('storm','bright',.85*u);tlx='flash'
        def fx(G,K):
            stuck(t,2.);om=8.+6*u
            for i in range(3):e=goring(t,10.1+.25*i,.9+.25*i,om,2.4+3.2*u,.24+.10*u,.9+.5*u,i*2.094,jag=.12);glow(e,1.6,EM,.8)
            z=int(t*15)
            for i in range(int(4+7*u)):q=random.Random(z*11+i);a=q.uniform(0,6.28);r1=q.uniform(8,10);bolt(A([10.1*math.cos(a),10.1*math.sin(a),1.]),(CL if q.random()<.5 else CR)+A([0,0,.2]) if q.random()<.45 else A([13*math.cos(a+.15),13*math.sin(a+.15),q.uniform(0,6)]),z*7+i,.5,.055,20,3)
            glow((0,0,1.),4+9*u,EM2,.30+.45*u)
    elif t<29.95:   # ======== 21 inside the ring: the stones take the lightning
        K_=P_(KS,root=(0,0,0),yaw=pi+kf(t,[(28.4,-.35),(28.8,.30),(29.2,-.20),(29.9,0)]),HL=lp((.40,-.24,-.12),(.20,-.38,.30),sm(t,29.0,29.35)),HR=lp((-.40,-.24,-.12),(-.20,-.38,.30),sm(t,29.0,29.35)),kL='open',kR='open',fL=(-.1,-.2,1),fR=(.1,-.2,1),nL=(0,-1,0),nR=(0,-1,0),face=3 if t<29.0 else 11,hy=kf(t,[(28.4,-.4),(28.8,.4),(29.1,0)]),bend=.10*sm(t,29,29.3),hip=(0,.03,-.10),FL=(.24,-.12,0),FR=(-.24,.14,0),wind=wnd(t,.25,.16,.24),wt=t*30)
        cam_=(kf(t,[(28.4,(-1.0,5.2,.85)),(29.95,(-.5,4.7,.95))]),(.08,-.7,1.85),kf(t,[(28.4,50),(29.95,46)]));roll=kf(t,[(28.4,-5),(29.95,4)]);md=('storm','bright',.35+.65*sm(t,28.8,29.8));tlx='flash'
        def fx(G,K):
            HEADS[:]=[K['hc']];m=t<29.05;glasshand('stone' if m else 'molten');z=int(t*15);c=GHAND['c']
            for i in range(3):goring(t,9.6+.4*i,1.3+.9*i,-15.,3.0,.30,1.2,i*2.1,jag=.10)
            if t>28.95:
                for i in range(4):q=random.Random(z*3+i);a=q.uniform(3.3,6.1);bolt(A([9*math.cos(a),9*math.sin(a),q.uniform(1,5)]),c+A([q.uniform(-.4,.4),0,q.uniform(-.9,.9)]),z*5+i,.45,.050,18,3)
                glow(c+A([0,.5,0]),2.6,C('#ffb84a'),.55);glow(c+A([0,.5,0]),3.6,EM2,.3+.5*sm(t,29.2,29.9))
            floorchips(t,120,2.6,1.6,7)
    elif t<32.60:   # ======== 22 he calls his stones one last time
        cc=sm(t,30.5,31.0);th_=eo(t,31.34,31.46,2);w0=dict(FL=(.24,-.16,0),FR=(-.24,.20,0));shk=.012*math.sin(t*60)*sm(t,31.5,31.8)
        K_=P_(KS,root=(0,0,0),yaw=pi+.12,hip=(0,0,-.12+.04*cc),bend=lp(.30,.02,cc)+.10*th_,twist=lp(0,lp(-.35,.40,th_),cc),HL=lp((.30,-.20,-.42),(.36,.04,-.30),cc),HR=lp(lp((-.30,-.20,-.42),(-.38,.24,.10),cc),(-.42+shk,-.40,-.09+shk),th_),kR='claw' if th_<.5 else 'open',fR=lp((.2,.2,1),(.12,.25,1),th_),nR=lp((-.3,.8,0),(0,1,-.2),th_),eR=(-1,.4,-.2),hp=lp(-.20,-.02,cc),face=11 if t<30.6 else(2 if t<31.3 else(9 if t<32.0 else 2)),wind=wnd(t,.05,.08+.2*pulse(t,31.38,4),.04),wt=t*20,**w0)
        cam_=(kf(t,[(29.95,(-1.35,4.9,.72)),(31.3,(-1.05,4.3,.86)),(31.45,(-1.0,4.75,.80),'o'),(32.6,(-.92,4.6,.84))]),(.16,-.8,1.72),kf(t,[(29.95,46),(31.3,46),(31.45,49,'o'),(32.6,47)]));roll=kf(t,[(29.95,-3),(32.6,1)]);md=('bright','noon',sm(t,29.95,31.0))
        def fx(G,K):
            HEADS[:]=[K['hc']];glasshand();stuck();c=GHAND['c'];glow(c+A([0,.6,0]),2.4,C('#ffcf80'),.6*(1-sm(t,30.,31.2)))
            for i in range(9):   # steam
                q=random.Random(i);ph=((t-29.95)*.45+q.random())%1;p=c+A([q.uniform(-.8,.8),q.uniform(-.5,-.2),q.uniform(-1.6,.2)+ph*1.5]);R_=.24*math.sin(pi*ph)*(1-sm(t,30.6,32.0));ball(p,R_,'steam',id=i) if R_>.03 else None
            if t>31.38:h=K['R']['h'];w_=cl((t-31.38)/.45);shock(h+A([0,.1,0]),(0,1,.1),.15+1.4*w_,.10*(1-w_)+.004,C('#ffe2b0'),.9*(1-w_)) if w_<1 else None
    elif t<33.95:   # ======== 23 nothing moved
        a_=eo(t,32.88,33.0,2)*(1-sm(t,33.12,33.25))+.8*eo(t,33.38,33.48,2);shk=.014*math.sin(t*62);K_=P_(KS,root=(0,0,0),yaw=pi+.05,twist=.10,bend=.08*a_,HR=lp((-.36,-.26,.06),(-.33,-.44,.05),a_)+A([shk,0,shk*.6]),kR='open' if a_>.4 else 'claw',fR=(.12,.25,1),nR=(0,1,-.2),HL=(.34,.0,-.40),kL='fist',FL=(.24,-.16,0),FR=(-.24,.20,0),face=2 if t<33.05 else 11,hy=kf(t,[(33.55,0),(33.90,.55,'s')]),hp=.0,wind=wnd(t,.05,.06,.03),wt=t*18);tlx='face'
        cam_=(kf(t,[(32.6,(-.80,2.95,1.42)),(33.95,(-.68,2.65,1.46))]),(.05,-.1,1.50),42);roll=kf(t,[(32.6,2),(33.95,-3)])
        def fx(G,K):HEADS[:]=[K['hc']];glasshand();(chipburst(K['R']['h']+A([0,.1,0]),t,32.95,8,(.3,1.),(0,1,.2),.5,(.005,.012),.7,2),None)
    elif t<35.75:   # ======== 24 they had turned to glass
        pass
        cam_=(kf(t,[(33.95,(-2.0,1.9,.70)),(35.75,(-1.15,2.55,1.05))]),kf(t,[(33.95,(.25,-1.9,1.75)),(35.75,(.18,-1.9,2.05))]),kf(t,[(33.95,46),(35.75,50)]));roll=kf(t,[(33.95,-5),(35.75,3)])
        R_=P_(RS,root=(1.3,-15.+7*ei(t,35.2,35.75,2),3.0*sm(t,35.1,35.6)),yaw=pi,face=9,FL=(.15,-.3,.3),FR=(-.15,.4,.2),HL=(.3,-.3,.1),HR=(-.4,.2,.1),wind=(0,-.2,.05),**OFF) if t>35.0 else None;S_['shR']=0
        def fx(G,K):
            glasshand();T=_gh()['T'];M=CB[0]
            for i in range(26):
                q=random.Random(i*3);ph=(t*1.1+q.random())%1;p=T[q.randrange(len(T))];s=.16*math.sin(pi*ph)**4*q.uniform(.5,1.3);(X.star(p+M[:,2]*.10,M[:,0],M[:,1],s,WH_,2.2,.2,4,.07) if s>.01 else None)
            if G is not None:glow(G['hc'],1.6+1.5*sm(t,35.3,35.75),EM,1.);glow(G['hc'],.6,WH_,1.);charge(G,t,1.)
            motes(t,(0,-1,1.8),30,(2.4,1.6,1.6),[EM2,WH_],.012,.5)
    elif t<37.50:   # ======== 25 one kick
        hit,con=36.42,36.95;y=kf(t,[(35.75,-8.2),(hit,-2.75,'i'),(con,-.98,'l'),(37.12,-.90,'o'),(37.5,-.55)]);z=kf(t,[(35.75,1.7),(hit,1.35,'s'),(con,.17),(37.5,.10)]);sp=kf(t,[(35.75,-6.283*1.5),(hit,-.35,'l'),(con,0,'o'),(37.5,.35)])
        tuck=dict(HL=(.34,-.22,.02),HR=(-.34,.10,.02),FL=(.16,-.34,.52),FR=(-.16,.10,.42));kick=dict(HL=(.42,.18,.02),HR=(-.30,-.28,-.06),FL=(-.02,-.76,.80),FR=(-.18,.30,.36))
        kk=sm(t,36.22,hit);R_=P_(RS,root=(kf(t,[(35.75,1.35),(hit,.10,'l'),(con,.02,'l')]),y,z),yaw=pi+sp,tilt=lp(0,-.34,kk),twist=-.2*kk,face=9,hp=.30*kk,fpL=-.5*kk,fpR=.7,knL=(.1,-1,.2),**{a:lp(tuck[a],kick[a],kk) for a in tuck},wind=wnd(t,.08,-.16,.06),wt=t*24,**OFF)
        fl=eo(t,con,37.06,2);K_=P_(KS,root=(0,kf(t,[(con,0),(37.12,.12,'o'),(37.5,2.9,'i')]),kf(t,[(37.05,0),(37.5,.55)])),yaw=kf(t,[(35.75,.15),(36.3,0)]),HL=lp((.36,-.30,.10),(.42,-.34,-.02),fl),HR=lp((-.36,-.30,.10),(-.42,-.34,-.02),fl),kL='open',kR='open',fL=(.1,-.3,1),fR=(-.1,-.3,1),nL=(0,-1,.1),nR=(0,-1,.1),bend=lp(-.06,.55,fl),hp=lp(.10,-.10,fl),tilt=-.30*sm(t,37.05,37.5),FL=lp((.2,-.08,0),(.2,-.30,.06*sm(t,37.05,37.2)),fl),FR=lp((-.2,.12,0),(-.2,-.22,.06*sm(t,37.05,37.2)),fl),face=3,wind=wnd(t,.05,.10-.40*fl,.10),wt=t*26)
        cam_=(kf(t,[(35.75,(-2.35,3.9,.80)),(hit,(-2.25,3.5,.90)),(con,(-2.55,2.7,.95)),(37.12,(-2.6,2.6,.95)),(37.5,(-2.9,2.9,.85))]),kf(t,[(35.75,(.12,-1.6,1.80)),(hit,(.08,-1.4,1.66)),(con,(-.02,-.45,1.34)),(37.5,(-.1,.45,1.30))]),kf(t,[(35.75,52),(hit,48),(con,44),(37.5,50)]));roll=kf(t,[(35.75,6),(hit,-4),(con,3),(37.5,-3)])
        S_['shR']=0
        def fx(G,K):
            HEADS[:]=[G['hc'],K['hc']];HP=A([.05,-2.2,2.0]);charge(G,t,1.)
            if t<hit:glasshand();e=G['hip'];Q=np.stack([A([e[0]+(e[1]-yy_)*.22,yy_,e[2]+.1]) for yy_ in np.linspace(e[1]-3.,e[1],12)]);X.ribbon(Q,np.linspace(.02,.34,12),EM,.8,CB[0][:,2]);X.ribbon(Q,np.linspace(.01,.10,12),WH_,1.6,CB[0][:,2])
            else:
                tau=kf(t,[(hit,0),(hit+.10,.10,'l'),(con,.26,'l'),(37.12,.31,'l'),(37.5,.62,'i')]);shatter(tau,HP,(0,1.,.10));w_=cl((t-hit)/.40);shock(HP,(0,1,0),.2+3.2*w_,.35*(1-w_)+.01,EM2,1.5*(1-w_)) if w_<1 else None;glow(HP,2.4,WH_,1.4*pulse(t,hit,9));M=CB[0];T=_GH['T']
            f_=G['L']['sole']
            if t>36.2:   # sweep of the kick
                a=np.linspace(-1.9,.0,30)+0;c_=G['hip'];rr=1.0;Q=np.stack([c_+A([math.sin(b)*rr*-1.,math.cos(b)*rr,.12*math.cos(b)]) for b in a]);X.ribbon(Q,.10*np.linspace(0,1,30)**1.5*(1-sm(t,37.0,37.4))+1e-4,EM,.9,A([0,0,1.]) if 0 else CB[0][:,2]);X.ribbon(Q,.028*np.linspace(0,1,30)**1.5*(1-sm(t,37.0,37.4))+1e-4,WH_,1.8,CB[0][:,2])
            if t>=con:flare(f_+A([-.12,.12,0]),.9*pulse(t,con,5)+.05,EM,1.4);w_=cl((t-con)/.35);shock(f_,(0,1,.05),.15+2.2*w_,.22*(1-w_)+.01,WH_,1.5*(1-w_)) if w_<1 else None;gold_(t,con,f_,60,(3,9),EM,.7,.55,.014,7,(0,1,.2))
    elif t<39.72:   # ======== 26 across the coliseum, through the arch, into the wall
        cr=38.72;u=cl((t-37.5)/(cr-37.5));y=kf(t,[(37.5,4.),(cr,23.35,'l')]);z=.9+1.1*4*u*(1-u)*.8+.55*u;im=t>=cr
        slump=sm(t,39.05,39.55);K_=P_(KS,root=(2.3*u,y+(.0 if not im else .02),z if not im else lp(z,-.62,slump)),yaw=0,tilt=-.70-6.283*u if not im else lp(-.10,-.05,slump),bend=.50 if not im else lp(.05,.25,slump),HL=(.34,-.46,.06) if not im else lp((.50,.02,.10),(.38,-.18,-.36),slump),HR=(-.34,-.46,.06) if not im else lp((-.50,.02,.10),(-.38,-.18,-.36),slump),kL='open',kR='open',hp=-.10 if not im else lp(-.22,.40+.05*math.sin(t*9)*(t>39.4),slump),hr=0. if not im else .20*slump,side=0. if not im else .16*slump,FL=(.18,-.56,.50) if not im else lp((.24,-.20,.05),(.22,-.62,.62),slump),FR=(-.18,-.50,.36) if not im else lp((-.24,-.16,.0),(-.20,-.58,.62),slump),face=3 if not im else 10,scf=float(im),wind=wnd(t,.05,-.50*(1-im),.10),wt=t*26)
        cam_=(kf(t,[(37.5,(-.25,19.3,.62)),(38.3,(-.10,19.0,.70)),(cr,(.25,18.7,.95)),(39.72,(.75,19.2,1.0),'o')]),kf(t,[(37.5,(.4,6.,2.0)),(38.26,(1.3,13.5,2.2),'l'),(38.44,(3.4,18.8,2.0),'l'),(38.60,(2.7,22.6,1.9),'l'),(cr,(2.3,23.5,1.8)),(39.35,(2.3,23.5,1.30)),(39.72,(2.3,23.5,1.02))]),kf(t,[(37.5,36),(38.26,50),(39.72,46)]));roll=kf(t,[(37.5,-7),(cr,5),(39.72,1)]);S_['shK']=0
        def fx(G,K):
            HEADS[:]=[K['hc']]
            if not im:
                for i in range(10):q=random.Random(i+h2*5);p=A([2.3*u+q.uniform(-1.6,1.4),y+q.uniform(-4,1),q.uniform(.4,3.4)]);(streak(p,p-A([0,q.uniform(1,2.4),0]),.018,WH_,.7,False) if np.linalg.norm(p-CB[1])>1.2 and clearface(p,.3) else None)
                e=K['hip'];Q=np.stack([A([e[0]+(yy_-e[1])*.12,yy_,e[2]]) for yy_ in np.linspace(e[1]-3.4,e[1]-.4,12)]);X.ribbon(Q,np.linspace(.02,.42,12),EM2,.45,CB[0][:,2],(.6,0))
                for i in range(8):t_=t-.05-.07*i;(dusty((2.3*cl((t_-37.5)/(cr-37.5)),kf(t_,[(37.5,4.),(cr,23.35,'l')]),0),t,t_,4,.22,1.0,.55,seed=int(t_*14.3)%60,up=.2) if t_>37.5 else None)
            else:
                W_=A([2.3,23.5,1.9]);dusty(W_-A([0,.1,.3]),t,cr,18,.38,4.2,.80,seed=2,up=.0,ln=(0,-.5,-.35),wall=1);dusty((2.3,23.0,0),t,39.36,9,.20,1.5,.6,seed=4,up=.1);chipburst(W_,t,cr,170,(2,8),(0,-1,.35),.6,(.015,.05),1.6,seed=3);w_=cl((t-cr)/.4);shock(W_-A([0,.4,0]),(0,-1,0),.3+3.4*w_,.4*(1-w_)+.01,WH_,1.1*(1-w_)) if w_<1 else None
                q=random.Random(5)
                for i in range(9):   # cracks in the wall
                    a=i*.698+q.uniform(-.2,.2);L_=q.uniform(.9,1.9)*eo(t,cr,cr+.12);p=W_+A([0,0,0]);Q=[A([2.3,23.74,1.9])]
                    for j in range(5):a+=q.uniform(-.35,.35);Q.append(Q[-1]+A([math.cos(a),0,math.sin(a)])*L_/5)
                    V=[];F_=[]
                    for j,x in enumerate(Q):x=A([x[0],math.sqrt(max(1,(AR-.03)**2-x[0]**2)),max(.02,x[2])]);w=.045*(1-j/5.5);n_=A([-math.sin(a),0,math.cos(a)]);V+=[x+n_*w,x-n_*w]
                    for j in range(5):F_.append((2*j,2*j+1,2*j+3,2*j+2))
                    Y['black'].add(V,F_)
    else:   # ======== 27 "Still think stone beats lightning?"
        ld=39.92;R_=pk(t,[(39.72,P_(RS,root=(0,0,.55),hip=(0,0,0),HL=(.42,-.10,.22),HR=(-.42,-.10,.22),FL=(.18,-.12,.16),FR=(-.18,.14,.24),face=8)),(ld,P_(RS,root=(0,0,0),hip=(0,0,-.10),HL=(.40,-.16,.0),HR=(-.40,-.16,.0),FL=(.22,-.10,0),FR=(-.22,.12,0),face=8),'i'),(40.08,P_(RS,root=(0,0,0),hip=(0,.03,-.30),bend=.30,hp=-.16,HL=(.36,-.26,-.26),HR=(-.36,-.26,-.26),FL=(.22,-.10,0),FR=(-.22,.12,0),face=8),'o'),(40.55,P_(RS,root=(0,0,0),hip=(.05,0,-.04),bend=.05,twist=.10,hroll=-.09,side=.15,HL=(.33,-.10,-.50),HR=(-.27,-.08,-.44),FL=(.13,.03,0),FR=(-.24,-.15,0),face=8),'s'),(41.62,P_(RS,root=(0,0,0),hip=(.05,0,-.04),bend=.07,twist=.10,hroll=-.09,side=.15,HL=(.33,-.10,-.50),HR=(-.27,-.08,-.44),FL=(.13,.03,0),FR=(-.24,-.15,0),face=8)),(41.95,P_(RS,root=(0,0,0),hip=(0,0,-.09),bend=.12,twist=-.18,HL=(.19,-.40,.02),HR=(-.21,-.30,.10),FL=(.24,-.20,0),FR=(-.22,.22,0),face=8),'b'),(43.,P_(RS,root=(0,0,0),hip=(0,0,-.08),bend=.12,twist=-.18,HL=(.19,-.40,.03),HR=(-.21,-.30,.11),FL=(.24,-.20,0),FR=(-.22,.22,0),face=8))])
        R_=P_(R_,yaw=pi+.10,hr=.10*sm(t,40.1,40.6)*(1-sm(t,41.6,41.9)),hp=R_['hp']+.03*math.sin((t-40)*7)*(40.0<t<41.6),face=talk(t,'R',8),kL='fist',kR='fist',eR=(-1.,.35,0) if t>40.3 else (-.45,1.,-.2),wind=wnd(t,.10,.10,.05),wt=t*22,**OFF);tlx='face'
        cam_=(kf(t,[(39.72,(-.70,3.9,.62)),(40.5,(-.55,3.35,.98)),(41.7,(-.42,3.0,1.14)),(41.95,(-.40,3.45,.92),'o'),(43.,(-.34,3.25,.96))]),kf(t,[(39.72,(0,0,1.18)),(40.5,(.02,0,1.26)),(41.7,(.03,0,1.36)),(41.95,(.02,0,1.20),'o'),(43.,(.02,0,1.22))]),41);roll=kf(t,[(39.72,5),(40.5,-2),(41.7,-1),(41.95,-4,'o'),(43,-3)])
        def fx(G,K):
            HEADS[:]=[G['hc']];dusty((0,0,0),t,ld,12,.24,2.0,.8,seed=6,up=.22);q=np.random.RandomState(8);n=110;p0=np.stack([q.uniform(-3,3,n),q.uniform(-4,1.6,n),q.uniform(0,3.6,n)],1);z=(p0[:,2]-(t-39.72)*q.uniform(.9,1.6,n)+3.6*4)%3.6;p=p0.copy();p[:,2]=z;m=np.array([np.linalg.norm(x-CB[1])>1.2 and clearface(x,.10) for x in p]);chips(p[m],q.uniform(.012,.034,n)[m],q.uniform(0,6.28,(n,3))[m]+t*q.uniform(-4,4,(n,3))[m],'glass');M=CB[0]
            for i in range(0,n,4):
                if m[i]:ph=(t*1.6+i*.37)%1;s=.10*math.sin(pi*ph)**4;(X.star(p[i],M[:,0],M[:,1],s,WH_,2.,.2,4,.08) if s>.01 else None)
            if t>41.7:charge(G,t,.9);h=G['L']['h'];flare(h+M[:,2]*.10,.10+.22*pulse(t,41.92,5),EM,.9)
            q=np.random.RandomState(12);a=q.uniform(0,6.28,160);r_=3.4*np.sqrt(q.uniform(.03,1,160));chips(np.stack([np.cos(a)*r_,np.sin(a)*r_,0*a+.02],1),q.uniform(.012,.04,160),q.uniform(0,6.28,(160,3)),'glass')
    S_.update(R=R_,K=K_,cam=cam_,roll=roll,md=md,tl=tlx,fx=fx,foc=foc,fs=fs);return S_
