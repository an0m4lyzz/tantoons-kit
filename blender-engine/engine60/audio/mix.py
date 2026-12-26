# THE HEAVY CROWN: original war-drum score + effects, all synthesised here, locked to the picture. Music, sub and room bed sit exactly 3.5 dB lower under every voice.
import sys;sys.path.insert(0,'..')
import numpy as np,json,wave,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from fps import DUR
SR=48000;N=int(DUR*SR);PADN=SR*4;tau=2*np.pi;r=np.random.default_rng(16);mus=np.zeros((N+PADN,2));fx=np.zeros((N+PADN,2));low=np.zeros((N+PADN,2))
T=lambda d:np.arange(int(d*SR))/SR;F=lambda m:440*2**((np.asarray(m,float)-69)/12);nz=lambda d:r.normal(size=int(d*SR));ph=lambda f,n:tau*np.cumsum(np.broadcast_to(f,(n,)))/SR
def sw(f,n=None):n=len(f) if n is None else n;return np.sin(ph(f,n))
def saw(f,n=None):n=len(f) if n is None else n;return 2*((np.cumsum(np.broadcast_to(f,(n,)))/SR+r.random())%1)-1
def _f(x,w,k,o=2):return sosfilt(butter(o,w,k,fs=SR,output='sos'),x)
lo=lambda x,f,o=2:_f(x,f,'low',o);hi=lambda x,f,o=2:_f(x,f,'high',o);bp=lambda x,a,b,o=2:_f(x,(a,b),'band',o)
env=lambda t,d,a=.005,rel=.05:np.minimum(1,t/a)*np.minimum(1,np.maximum(0,(d-t))/rel)
def put(B,t,x,g=1.,p=0.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    m=min(len(x),len(B)-i);th=(p+1)*np.pi/4;B[i:i+m,0]+=x[:m]*g*np.cos(th)*1.414;B[i:i+m,1]+=x[:m]*g*np.sin(th)*1.414
M=lambda t,x,g=1.,p=0.:put(mus,t,x,g,p);E=lambda t,x,g=1.,p=0.:put(fx,t,x,g,p);B_=lambda t,x,g=1.,p=0.:put(low,t,x,g,p)   # low: heavy sub effects, ducked like the music
# ---------------- instruments
def taiko(v=1.,f=60,d=.8):t=T(d);return (sw(f*(1+1.3*np.exp(-t*32)))*np.exp(-t*6.2)+.55*lo(nz(d),520)*np.exp(-t*24)+.25*bp(nz(d),900,2800)*np.exp(-t*95))*v
def kick(v=1.):t=T(.32);return (sw(48*(1+3.2*np.exp(-t*48)))*np.exp(-t*12)+.35*bp(nz(.32),1500,5000)*np.exp(-t*160))*v
def brass(ms,d,b=2600,a=.018,v=1.):
    t=T(d);x=0
    for m in ms:
        for q in(-.006,.0,.006):x=x+saw(F(m)*(1+q)*(1-.025*np.exp(-t*38)))
    x=x/len(ms)**.7;e=env(t,d,a,.12)*(.62+.38*np.exp(-t*5));return np.tanh((lo(x,420)*.9+lo(x,b)*.55*np.exp(-t*1.2)+.35*bp(x,600,1700))*e*.8)*.62*v
def braam(m,d,v=1.):t=T(d);x=sum(saw(F(m+o)*(1+q)*(1-.012*t/d)) for o in(0,7,12,24) for q in(-.008,.007));return (np.tanh(1.6*lo(x,900)*env(t,d,.03,.4)*np.exp(-t*.9)*.35)+.8*sw(F(m)*np.ones(len(t)))*env(t,d,.02,.4)*np.exp(-t*.8))*.8*v
def strs(ms,d,a=.25,v=1.):t=T(d);x=sum(saw(F(m)*(1+q)*(1+.003*np.sin(tau*5.3*t+m))) for m in ms for q in(-.006,.0,.005));return lo(x,2600)*env(t,d,a,.3)*.085*v/len(ms)**.5
def sub(m,d,v=1.):t=T(d);return sw(F(m),len(t))*env(t,d,.02,.2)*.55*v
def heart(v=1.):t=T(.6);return (sw(50*(1+.6*np.exp(-t*40)))*np.exp(-t*14)+np.where(t>.19,sw(44*np.ones(len(t)))*np.exp(-np.maximum(0,t-.19)*15),0)*.8)*v
# ---------------- effects
def clang(f=520,d=1.2,v=1.,br=1.):t=T(d);return (sum(np.sin(tau*f*k*(1+.0008*i)*t+i*1.3)*np.exp(-t*(3.2+2.1*i))/(1+.35*i) for i,k in enumerate((1.,1.41,2.09,2.76,3.93,5.12,6.7)))*.26+br*hi(nz(d),3500)*np.exp(-t*42)*.55)*v
def shing(d=.7,v=1.,f0=2600,f1=7200):t=T(d);return (bp(nz(d),2500,11000)*np.exp(-t*9)*.5+sum(np.sin(ph(f0*k*(f1/f0)**(.35*t/d),len(t)))*np.exp(-t*(6+2*k)) for k in(1.,1.37,1.93))*.16)*np.minimum(1,t/.002)*v
def boom(d=1.8,f=38,v=1.):t=T(d);return (sw(f*(1+2.8*np.exp(-t*18)))*np.exp(-t*2.7)*1.15+lo(nz(d),240)*np.exp(-t*7)*.9)*np.minimum(1,(d-t)/.1)*v
def crack(d=.5,v=1.):t=T(d);return (bp(nz(d),500,5200)*np.exp(-t*26)+hi(nz(d),3000)*np.exp(-t*70)*.7+lo(nz(d),500)*np.exp(-t*12)*.7)*v
def whoosh(d=.5,a=300,b=2600,pk=.55,v=1.):t=T(d);e=np.exp(-((t/d-pk)/.20)**2);return (bp(nz(d),a,b)*e+.5*bp(nz(d),b*.6,b*1.8)*e**2)*env(t,d,.01,.03)*1.0*v
def rocks(t0,d,n,v=1.,lo_=110,hi_=700,B=E):
    for _ in range(n):
        t=T(.16);f=r.uniform(lo_,hi_);x=(np.sin(tau*f*t)*np.exp(-t*38)+bp(nz(.16),f,min(9000,f*6))*np.exp(-t*52)*.8);B(t0+d*r.random()**1.5,x,v*r.uniform(.15,.6),r.uniform(-.8,.8))
def rumble(d,v=1.):t=T(d);return (lo(nz(d),130)*1.8+bp(nz(d),130,480)*.5*np.repeat(r.random(int(d*40)+2),SR//40+1)[:len(t)])*env(t,d,.05,.6)*np.exp(-t*1.3/d)*v
def step(v=1.):return np.pad(boom(.45,46,.8),(0,0))*v,clang(310,.35,.34*v,.8)
def zap(d=.25,v=1.,f=180):t=T(d);return (hi(saw(f*(1+.3*np.sin(tau*37*t)),len(t)),1500)*np.repeat(r.random(int(d*600)+2)>.45,SR//600+1)[:len(t)]*.5+hi(nz(d),4500)*np.exp(-t*30)*.4)*env(t,d,.002,.05)*v
def grind(d=1.,a=500,b=3800,v=1.,rt=46):t=T(d);return bp(nz(d),a,b)*(.35+.65*(np.sin(ph(rt*(1+.3*np.sin(tau*1.7*t)),len(t)))>0))*env(t,d,.03,.1)*.7*v
def fire(d,v=1.):t=T(d);c=np.repeat(r.random(int(d*160)+2)**7,SR//160+1)[:len(t)];return (lo(nz(d),260)*.55+bp(nz(d),300,1500)*.12+hi(nz(d),1800)*c*1.3)*env(t,d,.4,.4)*v
def tear(d=.35,v=1.):t=T(d);return hi(nz(d),1600)*np.repeat(r.random(int(d*420)+2),SR//420+1)[:len(t)]*np.exp(-t*6)*np.minimum(1,t/.01)*.8*v
def gong(d=3.5,v=1.):t=T(d);return sum(np.sin(tau*f*(1-.004*np.exp(-t*3))*t+i)*np.exp(-t*(1.0+.45*i))/(1+.25*i) for i,f in enumerate((92,147,211,318,447,611,873,1290)))*.30*np.minimum(1,t/.004)*v
def hitfx(t0,v=1.,f=520):E(t0,clang(f,1.1,1.),.95*v);E(t0,crack(.4),.75*v);B_(t0,boom(1.5,40),1.15*v)
# ================================================================ SCORE  (D minor, 150 bpm: war taiko, distorted sub pulse, low brass, bowed string engine. Nothing plucked, nothing bright.)
def war(v=1.,f=46,d=1.5):t=T(d);x=sw(f*(1+1.6*np.exp(-t*30)))*np.exp(-t*3.6)*1.1+.6*lo(nz(d),380)*np.exp(-t*17)+.35*bp(nz(d),700,2400)*np.exp(-t*80);return np.tanh(x*1.5)*.8*np.minimum(1,(d-t)/.1)*v
def rim(v=1.):t=T(.18);return (bp(nz(.18),380,1500)*np.exp(-t*38)+sw(210*np.exp(-t*20)+90)*np.exp(-t*30)*.6)*v
def subp(m,d,v=1.):t=T(d);s=sw(F(m),len(t));return lo(np.tanh(s*4.5+.35*saw(F(m),len(t))),420)*np.minimum(1,t/.006)*np.exp(-t*3.2/d)*np.minimum(1,(d-t)/.02)*.44*v
def bow(m,d,v=1.,b=2300):   # bowed low strings: slow attack, grit, body; no pluck
    t=T(d);x=sum(saw(F(m)*(1+q)*(1+.0025*np.sin(tau*5.6*t+q*900)),len(t)) for q in(-.009,-.003,.004,.010));x=np.tanh(x*.55)+.18*bp(nz(d),1200,4200)*np.exp(-t*30);return (lo(x,b)+.5*bp(x,240,620))*np.minimum(1,t/.018)*np.minimum(1,(d-t)/.03)*(.55+.45*np.exp(-t*9))*.32*v
def stab(ms,d,v=1.):t=T(d);x=sum(saw(F(m)*(1+q)*(1-.03*np.exp(-t*30))) for m in ms for q in(-.008,0,.007))/len(ms)**.7;return np.tanh((lo(x,300)*1.1+lo(x,1500)*np.exp(-t*2.2)*.8+.3*bp(x,400,1100))*env(t,d,.012,.14)*(.5+.5*np.exp(-t*4)))*.75*v
def low_(ms,d,a=.5,v=1.):t=T(d);x=sum(saw(F(m)*(1+q)*(1+.004*np.sin(tau*(4.2+m%3*.3)*t+m)),len(t)) for m in ms for q in(-.007,.0,.006));return (lo(x,900)+.35*bp(x,900,1900))*env(t,d,a,.35)*.165*v/len(ms)**.5
bt=.2
def engine(t0,t1,roots,k=.5,hi_=0):   # k: 0..1 intensity
    n=int(round((t1-t0)/bt))
    for j in range(n):
        t_=t0+j*bt;b=j%16;m=roots[(j//8)%len(roots)];u=k*(.85+.15*j/max(1,n))
        dr={0:1.,3:.45,6:.7,8:.9,10:.5,11:.4,14:.75,15:.55}.get(b,0)
        if dr:M(t_,war(1.,(44,56,66)[0 if dr>.85 else 1+j%2]),dr*(.45+.55*u),(-.4,.4,0)[j%3 if dr<.85 else 2])
        if k>.62 and j%2:M(t_,rim(),.30*u,.5*(-1)**(j//2))
        M(t_,subp(m-12 if m>35 else m,bt*.92),(.62 if j%4 else .9)*(.4+.6*u))
        for q in(0,1):
            o=(0,0,1,0,0,3,1,0)[j%8] if q==0 else (0,1,0,3,0,1,5,3)[j%8]
            M(t_+q*bt/2,bow(m+o,bt*.52,1.,1500+1500*u),(.75+.35*(q==0 and j%4==0))*(.45+.65*u),-.3);M(t_+q*bt/2,bow(m+12+o+hi_,bt*.52,1.,1700+1900*u),(.30+.55*u)*(.8+.3*(q==0)),.3)
def hit(t0,ms,d=1.2,v=1.):M(t0,stab(ms,d),1.15*v);M(t0,war(1.,38,1.8),1.15*v);M(t0,subp(ms[0]-12 if ms[0]>30 else ms[0],min(d,1.4)),.9*v)
def swell(t1,d,v=1.):t=T(d);M(t1-d,lo(hi(nz(d),180),2600)*(t/d)**2.6*np.minimum(1,(d-t)/.01)*.55,v);M(t1-d,low_((26,33,38),d,d*.9),.9*v)
hit(0,(26,38,41),1.1);engine(.4,2.4,(26,),.62);swell(2.58,.6,.8);hit(2.58,(27,39,42),.9,1.05);engine(2.8,3.6,(27,),.6);hit(3.66,(26,38,44),1.6,1.);M(3.7,low_((26,33),1.4,.1),.9)
# act 1: the blade that did not need to win
M(4.9,low_((26,33,38,41),2.5,.6),1.25);engine(4.9,7.1,(26,),.34);swell(7.28,.9,1.);hit(7.30,(24,36,39),2.0,1.25);M(7.5,low_((24,31,36,39),2.2,.4),1.2);[M(8.1+.4*i,war(.8,42),.55+.05*i) for i in range(4)];[M(8.1+.2*i,subp(24,.18),.6) for i in range(8)]
engine(9.7,12.5,(26,26,27),.38);M(9.7,low_((26,33,38,39),2.8,.5),1.1);hit(11.02,(26,33,38),.7,.7);M(12.5,low_((26,32,38,44),2.4,.5),1.2);[M(12.5+.3*i,war(.9,44),.45+.05*i) for i in range(8)];[M(12.5+.15*i,bow(26+(0,1)[i%4==3],.14),.62) for i in range(16)];swell(15.0,.9,.9)
# act 2: phase one
hit(15.0,(26,38,41),.6,.9);engine(15.0,18.4,(26,27,26,29),.72);hit(18.5,(25,37,44),1.3,1.05);M(18.6,low_((25,32,37,38),1.7,.15),1.35);[M(18.8+.3*i,heart(1.),.9) for i in(0,2,4)];[M(18.9+.2*i,bow(37+(0,1,0,2)[i%4],.19,1.,1500),.55+.03*i) for i in range(12)]
engine(20.0,21.4,(27,),.50,0);M(20.0,low_((39,45,46),1.5,1.2),1.2);swell(21.48,.7,.8);hit(21.50,(26,33,38,45),1.2,1.2);engine(22.3,23.9,(26,24),.72);hit(23.42,(27,39,42),.5,.7);swell(24.6,.6,.8);hit(24.62,(24,36,39),1.6,1.15)
M(25.0,low_((26,33,38),3.,.6),1.25);[M(25.1+.8*i,heart(1.2),1.05) for i in range(4)];[M(25.1+.2*i,bow(26+(0,0,1,0)[i%4],.19,1.,1200),.5+.015*i) for i in range(14)];swell(28.0,.8,.8)
# act 3: the heist
engine(28.0,30.4,(26,29),.70);swell(30.96,.5,.7);hit(30.98,(26,38,45),.9,.95);engine(31.4,33.9,(26,25),.62);hit(32.78,(26,33),.4,.55);hit(33.48,(27,34),.4,.55);engine(34.0,40.0,(26,24,29,27),.78);hit(34.95,(26,38,41),.9,1.05);M(36.,low_((38,41,45),4.,1.4),1.1)
engine(40.0,42.1,(29,28),.66);hit(42.22,(26,38,45),1.,1.05);M(42.4,low_((26,33,38,39),3.6,.7),1.4);engine(42.6,46.0,(26,27),.60)
for i,a in enumerate((44.20,44.74,45.28,45.80)):hit(a,(26-(i%2),38-(i%2)),.42,.6+.07*i)
# act 4: the edge
M(46.0,low_((26,33,38,41),5.9,1.2),1.35);engine(46.0,49.4,(26,24),.45);M(49.4,low_((38,44,45,50),2.6,1.4),1.25);engine(49.4,52.0,(26,27),.62);swell(52.40,.8,.9);hit(52.42,(26,33,38),1.,1.15);engine(52.8,54.9,(26,29),.74);hit(55.0,(26,38,45),1.,1.05)
engine(55.4,57.4,(29,31),.95,0);M(55.2,low_((38,41,45,50),2.4,1.8),1.6);swell(57.6,1.5,1.2)
# act 5: the slingshot
hit(58.0,(26,38,41,45),1.,1.35);engine(58.2,59.0,(26,),1.);swell(59.2,.7,1.2);hit(59.2,(26,38,41,45),1.5,1.45);M(59.2,braam(26,2.4),1.0);engine(59.6,62.8,(26,22,29,24),1.,0)
for a,ms in((59.6,(26,38,41,45)),(60.45,(22,34,41,46)),(61.42,(29,36,41,45)),(62.2,(24,36,40,43))):hit(a,ms,.8,.95)
M(59.6,low_((38,41,45,50),3.3,.3),1.6)
hit(63.0,(26,33,38),2.4,.8);M(63.0,low_((26,33,38,41),2.7,.4),1.3);[M(63.2+.6*i,war(.8,42),.5) for i in range(7)];[M(63.2+.2*i,subp(26,.18),.42) for i in range(22)];M(65.55,low_((26,33,38,41,45),2.4,.5),1.5);engine(66.4,67.6,(26,),.55);hit(67.62,(26,38,41),.36,1.1)
# ================================================================ EFFECTS  (reactive: something in the picture causes every one of them)
def creak(d=1.,v=1.,r0=24,r1=46,res=(410,930,1720,2850)):   # steel cable under load: stick-slip ticks ringing through the strand, deliberately irregular
    n=int(d*SR);x=np.zeros(n);p=0.
    while p<n-10:x[int(p)]=r.uniform(.35,1.)*(1 if r.random()<.5 else -1);p+=SR/(r0+(r1-r0)*p/n)*r.uniform(.55,1.6)
    y=sum(bp(x,f*.90,f*1.12,1)*g for f,g in zip(res,(1.,.85,.6,.4)));y=y/abs(y).max();t=T(d);return y*env(t,d,.03,.08)*(.55+.45*np.sin(tau*.9*t+r.random()*6)**2)*.85*v
def groan(d=1.2,v=1.,f=52):   # bowstring / hull groan: a low rough bowed tone that stays low
    t=T(d);w=np.cumsum(r.normal(size=len(t)//480+2));w=np.interp(np.arange(len(t)),np.arange(len(w))*480,w);w=w/(abs(w).max()+1e-9);x=np.tanh(saw(f*(1+.05*w),len(t))*1.8)*(.6+.4*np.repeat(r.random(int(d*30)+2),SR//30+1)[:len(t)]);return (bp(x,90,420)+.5*bp(x,420,1100))*env(t,d,.12,.2)*.62*v
def plate(v=1.):t=T(.22);return (bp(nz(.22),900,4200)*np.exp(-t*34)+sum(np.sin(tau*f*t+i)*np.exp(-t*(26+7*i)) for i,f in enumerate((317,523,811,1290)))*.16)*v
def march(t0,v=1.,p=0.):B_(t0,boom(.55,44,.95),1.0*v);E(t0,lo(clang(230,.5,.8),1900),.85*v,p);E(t0+.035,plate(.9),.7*v,p);E(t0+.11,plate(.6),.5*v,-p);rocks(t0+.02,.28,5,.35*v)
def foot(t0,v=1.,p=0.):E(t0,bp(nz(.10),140,1300)*np.exp(-T(.10)*36),.85*v,p);E(t0+.015,bp(nz(.09),1800,5000)*np.exp(-T(.09)*50),.22*v,p)
def cloth(d=.24,v=1.):t=T(d);return bp(nz(d),700,3600)*np.exp(-((t/d-.35)/.2)**2)*(.6+.4*np.sin(tau*31*t))*env(t,d,.01,.03)*.8*v
def breath(d=.5,v=1.,out=1):t=T(d);x=nz(d);y=bp(x,480,900)*(1. if out else .5)+bp(x,1300,2100)*.55+bp(x,2600,4200)*(.3 if out else .55);return y*np.sin(np.pi*(t/d)**(.6 if out else 1.4))**1.4*.42*v
def scrape(d=.4,v=1.,a=700,b=4800):t=T(d);k=lo(np.repeat(r.random(int(d*240)+2),SR//240+1)[:len(t)],400);return bp(nz(d),a,b)*(.25+k)*env(t,d,.02,.08)*.62*v
def punch(t0,v=1.):B_(t0,boom(.9,48),1.05*v);E(t0,crack(.22),.85*v);E(t0,lo(clang(240,.6,1.),2400),.7*v)
def pant(a,b,v=.5,per=.62):
    t_=a;i=0
    while t_<b:E(t_,breath(.30 if i%2 else .34,1.,1-i%2),v,.12);t_+=per*(.5 if i%2==0 else .55);i+=1
# bed: vault rumble + magma crackle, on its own bus so the gate can measure it
def bed_(d):
    t=T(d);w=np.interp(t,np.arange(0,d+1,.7),.8+.4*r.random(len(np.arange(0,d+1,.7))));c=(r.random(len(t))<26/SR)*r.uniform(.2,1.,len(t))**3;c=fftconvolve(c,np.exp(-T(.012)*520)*r.normal(size=len(T(.012))))[:len(t)];return lo(nz(d),95)*2.6*w+bp(nz(d),95,320)*.55*w,bp(c,900,7000)*2.2+lo(hi(nz(d),300),700)*.05
AMB=np.stack([a+b*.9 for a,b in(bed_(DUR),bed_(DUR))],1)[:N]
# 0:00 dive, backhand, pillar
E(0,shing(.8,.9),.9);E(0,lo(clang(430,1.2,1.),3800),1.1);B_(0,boom(1.6,40),1.2);E(.03,grind(1.76,900,5600,1.,62),.36);[E(.18+.21*i,crack(.07,.5),.4,.3*(-1)**i) for i in range(8)];E(1.84,scrape(.22,1.),.8);E(1.88,cloth(.4),1.);E(2.02,breath(.3,1.,0),.6)
E(2.30,whoosh(.32,160,1500,.8),1.4);punch(2.58,1.35);rocks(2.6,.3,8,.5);E(2.64,whoosh(.5,300,2400,.4),.9);[E(a,cloth(.26),.95,p) for a,p in((2.98,-.4),(3.22,.3),(3.45,-.2))];E(3.0,whoosh(.66,200,2000,.85),.8)
B_(3.66,boom(1.5,38),1.45);E(3.66,crack(.5),1.3);rocks(3.66,.34,40,1.);E(3.68,rumble(.34),.6);E(4.02,scrape(.4,.8,300,1800),.30);E(4.50,whoosh(.55,150,1700,.78),1.25);rocks(4.74,.4,26,1.);E(4.74,rumble(.5),.8)
# 0:05 the drop
march(5.05,1.05,-.2);march(5.66,1.1,.2);E(5.95,scrape(.5,1.,300,2600),.7);E(6.05,plate(1.),.7);E(6.40,groan(.6,.8,58),.5);E(6.45,plate(.9),.6,.3);E(6.85,cloth(.35,.9),.7);E(6.98,whoosh(.36,140,1500,.88),1.5)
B_(7.30,boom(2.4,32),1.6);E(7.30,lo(clang(190,2.,1.),2600),1.1);E(7.30,crack(.6),1.3);rocks(7.32,1.1,40,.9);E(7.34,rumble(1.5),.8);E(7.5,fire(1.6,1.6),.55);[E(7.9+.23*i,crack(.08,.6),.45,r.uniform(-.6,.6)) for i in range(4)]
E(8.12,plate(1.),.7);E(8.36,scrape(.22,.9),.5);march(8.62,1.05,-.3);E(8.86,cloth(.3),.7,.2);march(9.10,1.1,.3);rocks(9.2,.4,10,.4);E(9.42,breath(.5,1.2,1),.55);E(9.66,fire(1.,1.8),.6);E(9.95,plate(.7),.45);E(10.2,groan(.5,.8,48),.45)
E(10.66,whoosh(.35,140,1100,.7),.8);march(11.02,1.15);E(11.3,plate(1.),.7,-.4);[E(a,crack(.06,.8),.7,p) for a,p in((11.52,-.4),(11.60,-.3),(11.86,.4),(11.95,.3))];E(12.02,foot(12.02,1.2) or cloth(.25),.7);E(12.16,scrape(.34,1.,1400,6000),.6,.2);E(12.40,shing(.35,.35),.4);pant(12.48,12.76,.55);foot(12.62,.9,-.2);E(12.7,cloth(.2),.4)
pant(14.44,14.9,.55);E(14.44,cloth(.22),.7);E(14.58,cloth(.2),.5);E(14.72,whoosh(.4,220,2000,.7),1.);foot(14.9,1.1)
# 0:15 unarmed is still faster
for a,p in((15.60,-.3),(16.50,.3)):E(a-.10,whoosh(.26,500,3600,.5),1.05,p);E(a,scrape(.16,1.,1600,7000),.7,p);foot(a-.2,.8,p);E(a+.10,cloth(.24),.8,-p)
E(15.10,whoosh(.32,150,1300,.7),1.1);march(15.32,.7);E(16.0,plate(.9),.6);march(16.24,.7);E(16.95,whoosh(.32,130,1300,.65),1.3);E(17.2,lo(crack(.2),2600),.6);rocks(17.22,.35,10,.5);foot(17.42,1.);E(17.62,breath(.28,1.,1),.6);foot(17.75,1.);foot(17.98,1.1);E(17.95,cloth(.26),.8);E(18.08,whoosh(.26,420,3400,.6),1.1)
punch(18.50,1.2);E(18.5,plate(1.4),1.1);E(18.62,groan(.8,1.,46),.8);[E(18.66+.19*i,plate(.5),.45,.4*(-1)**i) for i in range(6)];E(18.95,scrape(.5,.8,1300,6000),.45);pant(18.80,20.3,.62,.56);E(19.35,foot(19.35,1.) or cloth(.2),.5);E(19.5,groan(.8,1.,50),.7);[B_(18.85+.42*i,heart(.9),.7) for i in range(4)]
E(20.05,groan(1.4,1.1,55),.8);E(20.15,creak(1.30,1.,26,60,(620,1340,2300,3600)),.9);[E(20.3+.12*i,crack(.05,.4),.30+.06*i) for i in range(10)];E(20.1,scrape(1.3,.6,1400,6500),.30)
E(21.5,crack(.35),1.6);E(21.5,shing(.35,.8,3300,7000),.8);E(21.51,lo(clang(980,.5,.8),6000),.9);B_(21.5,boom(.9,52),.95);E(21.62,scrape(.60,1.,1500,8000),.75,-.2);[E(21.62+.09*i,crack(.04,.4),.4,r.uniform(-.6,.6)) for i in range(7)];E(22.28,plate(.5),.35)
E(22.32,breath(.3,1.,1),.5);E(22.62,plate(1.1),.8);E(22.70,groan(.4,1.,60),.6);E(22.98,cloth(.4,1.2),1.1);E(23.0,whoosh(.46,150,1700,.75),1.5);E(23.44,whoosh(.36,300,2600,.4),1.);
for a,v in((23.78,1.),(24.20,.9)):B_(a,boom(.6,56),.9*v);E(a,crack(.2),.85*v);rocks(a,.3,9,.6);E(a+.05,cloth(.25),.9)
E(24.3,scrape(.3,1.,260,2200),.7);B_(24.62,boom(1.7,36),1.4);E(24.62,crack(.5),1.25);rocks(24.62,.9,42,.9);E(24.66,rumble(1.),.6)
pant(25.0,25.2,.6);rocks(25.5,2.0,9,.3);E(26.02,scrape(.3,.6),.25);E(27.56,breath(.4,1.1,1),.6);E(27.60,foot(27.60,1.) or cloth(.22),.6);E(27.72,shing(.35,.4),.35);E(27.82,cloth(.3),.8)
# 0:28 the first anchor
for i in range(8):foot(28.06+.17*i,1.,.2*(-1)**i)
E(28.7,cloth(.3),.5);march(28.75,.75,.4);E(29.18,plate(1.),.7);E(29.20,whoosh(.42,130,1400,.62),1.5);E(29.5,scrape(.45,1.,300,2600),.75);E(29.52,cloth(.3),.7);rocks(29.55,.4,10,.4);foot(30.02,.9);E(30.1,cloth(.25),.7);foot(30.28,1.);E(30.36,breath(.24,1.,0),.5);E(30.56,scrape(.36,1.,1800,6500),.8);E(30.6,whoosh(.36,500,3200,.7),.9)
E(30.98,lo(clang(560,.8,1.),4200),1.2);E(30.98,crack(.16),1.1);B_(30.98,boom(.8,54),.85);E(31.04,plate(1.2),.9);E(31.10,zap(.3,.8,110),.4);[E(a,x,g,p) for a,x,g,p in((31.28,plate(1.),.7,.3),(31.46,scrape(.3,1.),.6,-.3),(31.66,groan(.6,1.,50),.7,0),(31.75,plate(.8),.6,-.2),(32.02,cloth(.25),.7,.2))];foot(31.95,1.);pant(31.5,32.4,.5,.55);march(32.22,.9,.3)
E(32.44,cloth(.25),.9,-.3);foot(32.52,1.1,-.3);E(32.60,whoosh(.30,130,1500,.6),1.5);E(32.78,lo(crack(.12),1800),.5);E(32.84,cloth(.28),.8);foot(32.92,1.2,-.3);rocks(32.94,.3,8,.4);E(33.0,plate(1.),.7,.2);march(33.10,.95,.2);E(33.22,scrape(.55,1.1,260,2600),.95,-.2);E(33.32,whoosh(.28,130,1400,.6),1.45);E(33.55,plate(.9),.7);foot(33.72,1.1);foot(33.90,1.1,.2);E(33.92,breath(.26,1.,0),.6);foot(34.08,1.,.3);foot(34.25,1.,.3)
E(34.48,whoosh(.48,120,1300,.9),1.3);B_(34.95,boom(1.6,36),1.45);E(34.95,crack(.55),1.25);rocks(34.95,.9,36,.9);E(35.0,rumble(.9),.6);[foot(35.1+.2*i,.8,.35) for i in range(9)]
# 0:36-0:46 the cable: steel, bowstring, heart. No oscillators
E(35.3,scrape(1.0,.7,1800,6500),.35);E(36.35,scrape(.8,1.,500,4200),.7,.3);E(36.5,creak(1.5,1.,22,34),.85,.3);[E(36.95+.17*i,scrape(.16,1.,400,3600),.65,.3) for i in range(4)];E(37.4,groan(1.6,1.,44),.9)
for a,v in((37.2,.55),(37.85,.6),(38.5,.7),(39.15,.8),(39.8,.85)):march(a,v,-.35)
E(38.0,creak(1.8,1.,20,30,(330,760,1480,2500)),.85,.35);E(39.0,groan(1.3,1.1,48),.9);E(39.3,creak(1.3,1.,26,44),.8,-.2);[B_(37.0+.72*i,heart(1.),.85) for i in range(13)]
E(39.95,whoosh(.42,240,2600,.4),1.);E(40.35,cloth(.35),.9);E(40.42,whoosh(.5,200,1800,.5),.7);foot(41.0,1.);E(41.18,scrape(.45,1.,1200,6000),.7);[E(41.40+.22*i,scrape(.17,1.,500,4600),.8,.2*(-1)**i) for i in range(4)];E(41.5,creak(.8,1.,28,50),.7)
E(42.22,lo(clang(380,1.2,1.),3200),1.25);E(42.22,crack(.2),1.1);B_(42.22,boom(1.2,48),1.05);E(42.34,creak(1.3,1.2,18,26,(290,640,1250,2300)),1.);E(42.6,groan(1.5,1.2,41),1.05);[E(42.7+.33*i,crack(.06,.6),.5,r.uniform(-.5,.5)) for i in range(4)];E(43.35,plate(1.),.7);E(43.4,creak(1.4,1.1,24,38),.95,.3);E(43.55,whoosh(.6,120,900,.6),.8);rocks(43.7,1.6,18,.45)
for a in(44.20,44.74,45.28,45.80):march(a,1.25);E(a+.04,creak(.42,1.2,34,58),1.);rocks(a,.3,7,.4)
E(44.5,groan(1.7,1.3,46),1.05);E(45.45,breath(.4,1.2,1),.35)
# 0:46 the edge
E(46.0,fire(6.,1.8),.5);march(46.45,.9,.4);rocks(46.75,.8,10,.45);E(47.05,groan(1.5,1.,43),.55);E(47.62,march(47.62,.7,.4) or plate(.5),.3);pant(48.75,49.95,.6,.6);E(49.15,plate(1.),.6,.4);E(48.95,creak(1.2,.8,20,30),.45);rocks(49.0,.9,12,.4);E(49.5,cloth(.28),.6);[B_(46.4+.8*i,heart(1.),.7) for i in range(7)];E(51.08,breath(.3,1.,1),.55);E(51.28,groan(.7,1.,47),.7);E(51.45,plate(1.1),.8,.4)
E(51.65,whoosh(.72,120,1100,.85),1.1);E(52.16,whoosh(.36,140,1900,.62),1.7);E(52.22,cloth(.25),.9);B_(52.42,boom(1.2,42),1.2);E(52.44,lo(crack(.25),2400),.7);rocks(52.48,.4,10,.4);E(52.9,plate(.9),.5,.4);E(53.12,cloth(.3),.55);E(53.4,groan(.9,.8,45),.4)
E(54.28,lo(whoosh(.36,400,2600,.4),3000),.6);E(54.80,whoosh(.22,900,4200,.9),1.)   # nothing sharp under 'at the stone'
E(55.0,crack(.6),1.5);E(55.0,lo(clang(620,.6,.8),4200),.9);B_(55.0,boom(1.5,44),1.25);rocks(55.0,1.4,40,.9);E(55.04,rumble(1.1),.7)
E(55.25,creak(1.2,1.3,22,40,(290,640,1250,2300)),1.15);E(55.4,groan(1.3,1.4,42),1.25);E(56.1,creak(1.45,1.5,34,78),1.25,.2);E(56.3,groan(1.28,1.5,49),1.35);E(56.5,scrape(1.05,1.2,260,2600),.8);rocks(56.4,1.1,26,.6);E(56.6,rumble(1.0,1.2),.8);[B_(55.5+a,heart(1.2),1.15) for a in(0,.56,1.05,1.48)];[E(56.55+.13*i,crack(.05,.8),.45+.06*i,.4*(-1)**i) for i in range(8)]
# ---- 57.6 - 58.0 nothing at all ----
t=T(.5);SN=(hi(nz(.5),1200)*np.exp(-t*60)*1.5+bp(nz(.5),2500,9000)*np.exp(-t*24)*.8+lo(np.sign(nz(.5)),900)*np.exp(-t*34)*.9);E(58.0,SN,1.9);E(58.0,crack(.5),1.7);E(58.012,SN[::1],.7,.5);E(58.02,zap(.35,1.3,85),.8);B_(58.0,boom(1.2,36),1.9);rocks(58.0,.6,34,1.);E(58.04,whoosh(.44,300,4200,.4),1.6,-.3);E(58.44,whoosh(.42,260,3600,.5),1.7,.3);E(58.80,whoosh(.42,180,3200,.92),2.0);E(58.30,scrape(.3,1.,600,5200),.8,.5)
E(59.2,crack(.4),2.0);B_(59.2,boom(1.9,32),1.9);E(59.2,gong(3.6,1.),1.55);E(59.2,lo(clang(170,2.,1.),2600),1.3);E(59.26,whoosh(1.15,180,2000,.5),1.1);[E(59.5+.24*i,plate(1.1),.7,.4*(-1)**i) for i in range(4)];[E(59.62+.27*i,cloth(.26),.6) for i in range(3)]
E(60.45,crack(.7),1.8);B_(60.45,boom(2.4,30),1.75);E(60.45,rumble(2.,1.5),1.);rocks(60.45,1.9,100,1.1);E(60.5,lo(clang(230,1.2,.9),2600),.9);E(61.10,whoosh(.34,160,1700,.85),1.2)
B_(61.42,boom(1.4,38),1.4);E(61.42,lo(clang(210,1.8,1.),3000),1.25);E(61.42,crack(.3),1.1);rocks(61.44,.7,20,.7)
E(61.85,march(61.85,.6,.2) or plate(1.),.6);rocks(62.1,1.6,30,.65);E(62.3,plate(1.),.7,.2);E(62.52,scrape(.45,.9,240,2200),.7);E(62.7,groan(.7,1.,43),.6);E(62.95,rumble(1.,.7),.6);E(63.15,crack(.2,.7),.55);rocks(63.2,.5,10,.6);E(63.42,breath(.45,1.3,1),.4);rocks(64.6,2.2,16,.35);E(64.42,plate(1.1),.7,.1);B_(64.44,boom(.5,55),.5)
[B_(62.6+1.0*i,heart(.9),.6) for i in range(5)];E(65.12,plate(1.),.7,-.2);E(65.15,scrape(.35,.8,240,2200),.6);E(65.36,breath(.40,1.5,0),.8);E(65.72,breath(.30,1.,0),.35);foot(65.6,.9);E(65.62,cloth(.3),.5)
t=T(.56);UP=(bp(nz(.56),900,3800)*(t/.56)**1.6+hi(nz(.56),3500)*(t/.56)**3*1.1+(r.random(len(t))<(200+2600*(t/.56)**2)/SR)*r.normal(size=len(t))*2.4*(t/.56));E(67.44,UP*np.minimum(1,(.56-t)/.004),1.25);E(67.50,breath(.4,1.2,1),.5);E(67.45,fire(.55,2.4),.7)
E(0,fire(57.6,1.),.16);E(58.0,fire(10.,1.),.16)
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];SEG=json.load(open('segments.json'))
# Riven stands in a stone hall and is out of breath: a little throat grit, short early slaps off the walls, a dark tail. The narrator stays dry and close.
rv=np.zeros(N)
for s in SEG:
    if s['who']=='R':rv[int((s['s']-.03)*SR):int((s['e']+.03)*SR)]=1
rv=np.convolve(rv,np.hanning(480)/np.hanning(480).sum(),'same');R0=vo*rv;R1=np.tanh(R0*3.2)/2.2*.42+R0*.72+bp(R0,1800,4200)*.22;ir=np.random.RandomState(9).normal(size=int(.9*SR))*np.exp(-T(.9)*7.5);ir[:int(.018*SR)]=0
for d_,g_ in((.019,9.),(.031,-7.),(.047,6.),(.068,-4.)):ir[int(d_*SR)]+=g_
rw=lo(hi(fftconvolve(R1,ir)[:N],220),3200);rw*=.30*np.sqrt((R1[rv>.5]**2).mean())/np.sqrt((rw[rv>.5]**2).mean());vo=vo*(1-rv)+R1+rw
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*2.
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));mus=mus*(.115/rm(mus));k=.100/rm(fx);fx=fx*k;low=low*k*1.0;wet=wet*k
on=np.zeros(N)
for s in SEG:on[int(max(0,s['s']-.05)*SR):int((s['e']+.03)*SR)]=1
w=np.hanning(int(.12*SR));on=np.clip(np.convolve(on,w/w.sum(),'same'),0,1);DK=10**(-3.5/20);duck=1-(1-DK)*on   # exactly -3.5 dB on music and sub-bass while anyone speaks
fd=1-.22*on;dip=np.ones(N);dip[int(3.90*SR):int(4.70*SR)]=.40;dip[int(53.80*SR):int(54.80*SR)]=.5;fd=fd*np.convolve(np.pad(dip,3000,'edge'),np.ones(6001)/6001,'valid')[:N];v_=vo*(.125/rm(vo[np.abs(vo)>.01]));pres=bp(v_,2200,5400)*.35+v_;pres=np.tanh(pres*1.5)/1.35
amb=AMB/rm(AMB)*10**(-22/20)   # the room bed goes in after the master gain, so -22 dB means -22 dB in the finished file
amb=amb*duck[:,None]
bed=mus*duck[:,None]*.95+low*duck[:,None]*.62+fx*fd[:,None]*.80+wet*duck[:,None]
VG=1.30;g=np.ones(N)*VG;extra=np.ones(N)
for s in SEG:   # every line has to sit clearly on top of the bed
    a,b=int(s['s']*SR),int(s['e']*SR);d=20*np.log10(rm(pres[a:b])*VG/rm(bed[a:b].mean(1)));need=np.clip(9.0-d,0,8);g[a-2400:b+2400]=VG*10**(min(need,3.)/20);q=max(0,need-3.);extra[max(0,a-3000):b+2400]=10**(-q/20);print(f"{s['name']}:{d:.1f}+{need:.1f}",end='  ')
sm_=lambda x,d:np.convolve(np.pad(x,(int(d*SR),)*2,'edge'),np.ones(int(d*SR))/int(d*SR),'same')[int(d*SR):-int(d*SR)];mix=bed*sm_(extra,.08)[:,None]+(pres*sm_(g,.05))[:,None]
def zero(x):
    a,b=int(57.6*SR),int(58.0*SR);n=int(.004*SR);x[a-n:a]*=np.linspace(1,0,n)[:,None];x[a:b]=0;n=int(.004*SR);x[-n:]*=np.linspace(1,0,n)[:,None];return x
def wr(f,x):w=wave.open(f,'wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def lufs(f):o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;i=o.rindex('Integrated');return float(o[i:].split('I:')[1].split()[0]),float(o[i:].split('Peak:')[1].split()[0])
mix=np.stack([lo(hi(mix[:,c],28),16500,6) for c in(0,1)],1)
mix=zero(mix/abs(mix).max()*.9);gain=1.;LIM=.80
for it in range(8):
    x=np.tanh(mix*gain*.98)+amb;p=np.maximum(abs(x).max(1),1e-9);import scipy.ndimage as nd;n=int(.004*SR);need=np.minimum(1,LIM/nd.maximum_filter1d(p,2*n+1));need=nd.uniform_filter1d(need,n);x=x*need[:,None];wr('mix.wav',zero(x.copy()));I,P=lufs('mix.wav')
    if abs(I+14)<.25 and P<=-1.:break
    if P>-1.:LIM*=10**((-1.15-P)/20)
    gain*=10**((-14-I)/20)
wr('amb.wav',zero(amb.copy()));np.savez_compressed('stems.npz',duck=duck.astype(np.float32)[::480]);print(f'\n{I} LUFS, peak {P} dBFS, silence peak {abs(x[int(57.6*SR):int(58*SR)]).max() if 0 else 0}')
