# THE HEAVY CROWN: original score + effects, all synthesised here, locked to the picture. Voices ducked under by exactly 3.5 dB.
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
def anvil(f=1150,d=.5,v=1.):t=T(d);return sum(np.sin(tau*f*k*t+i)*np.exp(-t*(7+4*i))/(1+.5*i) for i,k in enumerate((1.,1.52,2.41,3.17,4.3)))*.30*v+hi(nz(d),5000)*np.exp(-t*120)*.3*v
def brass(ms,d,b=2600,a=.018,v=1.):
    t=T(d);x=0
    for m in ms:
        for q in(-.006,.0,.006):x=x+saw(F(m)*(1+q)*(1-.025*np.exp(-t*38)))
    x=x/len(ms)**.7;e=env(t,d,a,.12)*(.62+.38*np.exp(-t*5));return np.tanh((lo(x,420)*.9+lo(x,b)*.55*np.exp(-t*1.2)+.35*bp(x,600,1700))*e*.8)*.62*v
def braam(m,d,v=1.):t=T(d);x=sum(saw(F(m+o)*(1+q)*(1-.012*t/d)) for o in(0,7,12,24) for q in(-.008,.007));return (np.tanh(1.6*lo(x,900)*env(t,d,.03,.4)*np.exp(-t*.9)*.35)+.8*sw(F(m)*np.ones(len(t)))*env(t,d,.02,.4)*np.exp(-t*.8))*.8*v
def spic(m,d=.15,v=1.):t=T(d);x=saw(F(m),len(t))+saw(F(m)*1.007,len(t))+.7*saw(F(m-12),len(t));return (lo(x,2800)+.45*bp(x,1800,4600))*np.minimum(1,t/.005)*np.exp(-t*16)*.22*v
def strs(ms,d,a=.25,v=1.):t=T(d);x=sum(saw(F(m)*(1+q)*(1+.003*np.sin(tau*5.3*t+m))) for m in ms for q in(-.006,.0,.005));return lo(x,2600)*env(t,d,a,.3)*.085*v/len(ms)**.5
def choir(ms,d,a=.35,v=1.):
    t=T(d);x=sum(saw(F(m)*(1+q)*(1+.004*np.sin(tau*(4.6+.3*i)*t+i))) for i,m in enumerate(ms) for q in(-.004,.004));return (bp(x,520,820)+.7*bp(x,980,1250)+.35*bp(x,2400,3000))*env(t,d,a,.45)*.17*v/len(ms)**.5
def sub(m,d,v=1.):t=T(d);return sw(F(m),len(t))*env(t,d,.02,.2)*.55*v
def riser(d,a=200,b=8000,v=1.):t=T(d);x=nz(d);o=np.zeros(len(t));k=24;e=np.linspace(0,1,k+1);[o.__setitem__(slice(int(e[i]*len(t)),int(e[i+1]*len(t))),bp(x,a*(b/a)**e[i],min(21000,1.9*a*(b/a)**e[i]))[int(e[i]*len(t)):int(e[i+1]*len(t))]) for i in range(k)];return (o*(t/d)**2.2+.35*saw(F(38)*2**(2*(t/d)**2),len(t))*(t/d)**3*.4)*np.minimum(1,(d-t)/.012)*.7*v
def heart(v=1.):t=T(.6);return (sw(50*(1+.6*np.exp(-t*40)))*np.exp(-t*14)+np.where(t>.19,sw(44*np.ones(len(t)))*np.exp(-np.maximum(0,t-.19)*15),0)*.8)*v
def tick(v=1.,f=3200):t=T(.05);return (np.sin(tau*f*t)*np.exp(-t*130)+hi(nz(.05),6000)*np.exp(-t*200)*.5)*.4*v
def lead(L,v=1.):   # synth brass line: (time, midi, length)
    t0=L[0][0];t1=L[-1][0]+L[-1][2];t=T(t1-t0);k=np.zeros(len(t));e=np.zeros(len(t))
    for i,(a,m,d) in enumerate(L):
        i0,i1=int((a-t0)*SR),min(len(t),int((a-t0+d)*SR));u=np.arange(i1-i0)/SR;pm=L[i-1][1] if i else m-1;k[i0:]=m;k[i0:i1]=m+(pm-m)*np.exp(-u*60)+.13*np.sin(tau*5.6*u)*np.clip((u-.15)/.25,0,1);e[i0:i1]=np.minimum(1,u/.012)*np.exp(-u*.5)*np.minimum(1,(i1-i0-np.arange(i1-i0))/(SR*.03))
    f=F(k);x=saw(f)+saw(f*1.005)+.6*saw(f*.5);M(t0,np.tanh((lo(x,3200)+.4*bp(x,900,2600))*e*.7)*.42*v,1.,.05)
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
def reel(d=.5,v=1.):t=T(d);f=np.linspace(38,120,len(t));k=(np.mod(np.cumsum(f)/SR,1)<.28).astype(float);return (bp(nz(d),1800,7000)*k*.8+sw(np.linspace(700,2400,len(t)))*.18)*env(t,d,.01,.02)*v
def chirp(v=1.):x=np.zeros(int(.3*SR));[x.__setitem__(slice(int(a*SR),int(a*SR)+int(.07*SR)),x[int(a*SR):int(a*SR)+int(.07*SR)]+np.sin(tau*f*T(.07))*np.exp(-T(.07)*30)) for a,f in((0,1900),(.07,2500),(.14,3300))];return x*.4*v
def grind(d=1.,a=500,b=3800,v=1.,rt=46):t=T(d);return bp(nz(d),a,b)*(.35+.65*(np.sin(ph(rt*(1+.3*np.sin(tau*1.7*t)),len(t)))>0))*env(t,d,.03,.1)*.7*v
def whine(d,f0,f1,v=1.,p=1.5):t=T(d);f=f0*(f1/f0)**((t/d)**p);tr=1+.25*np.sin(tau*(11+8*t/d)*t);return (sw(f)+.55*sw(f*2.01)+.3*sw(f*3.03)+.25*bp(nz(d),max(200,f0),min(12000,f1*3)))*tr*env(t,d,.25,.004)*(.25+.75*(t/d)**1.4)*.20*v
def fire(d,v=1.):t=T(d);c=np.repeat(r.random(int(d*160)+2)**7,SR//160+1)[:len(t)];return (lo(nz(d),260)*.55+bp(nz(d),300,1500)*.12+hi(nz(d),1800)*c*1.3)*env(t,d,.4,.4)*v
def tear(d=.35,v=1.):t=T(d);return hi(nz(d),1600)*np.repeat(r.random(int(d*420)+2),SR//420+1)[:len(t)]*np.exp(-t*6)*np.minimum(1,t/.01)*.8*v
def gong(d=3.5,v=1.):t=T(d);return sum(np.sin(tau*f*(1-.004*np.exp(-t*3))*t+i)*np.exp(-t*(1.0+.45*i))/(1+.25*i) for i,f in enumerate((92,147,211,318,447,611,873,1290)))*.30*np.minimum(1,t/.004)*v
def hitfx(t0,v=1.,f=520):E(t0,clang(f,1.1,1.),.95*v);E(t0,crack(.4),.75*v);B_(t0,boom(1.5,40),1.15*v)
# ================================================================ SCORE  (D minor, dark orchestral-synth)
def drums(t0,t1,b,v=1.,pat=0):   # taiko ensemble on a grid of eighth notes b
    n=int(round((t1-t0)/b))
    for j in range(n):
        t_=t0+j*b;k=j%8;P=((1.,0,.45,.6,0,.5,.85,.5),(1.,.4,.5,.9,.4,.5,1.,.7),(1.,0,0,0,.8,0,0,.4))[pat]
        if P[k]:M(t_,taiko(1.,(52,62,74)[j%3 if P[k]<.9 else 0]),.72*P[k]*v,(-.35,.35,0)[j%3])
        if k%2==0:M(t_,tick(1.,3400),.35*v,.4)
        if k in(2,6):M(t_,anvil(980 if k==2 else 1240,.35),.42*v,.3 if k==2 else -.3)
        if k==0:M(t_,kick(),.75*v)
def ost(t0,t1,b,L,v=1.,up=0):   # staccato string engine
    n=int(round((t1-t0)/b))
    for j in range(n):m=L[(j//8)%len(L)];o=(0,0,12,0,7,0,3,10)[j%8];g=.8+.35*(j%4==0);u=1+up*j/max(1,n);M(t0+j*b,spic(m+12+o,b*1.4),.85*g*v*u,-.25);M(t0+j*b,spic(m+o,b*1.4),.8*g*v*u,.25)
bt=60/150/2
# hook
M(0,brass((26,38,45),1.1,3600,.004),1.1);M(0,sub(26,1.4),.9);drums(.30,2.45,.2150,1.0,1);ost(.30,2.45,.1075*2,(38,),.8);M(2.0,riser(.78,300,9000),.55)
M(2.80,brass((27,39,46),.8,3800,.004),1.15);drums(2.95,3.62,.168,1.,1);M(3.66,braam(26,1.6),1.1);M(3.66,taiko(2.,38,1.5),1.);M(4.45,riser(.62,250,9500),.6)
# the disrespect
M(5.1,sub(26,2.8),.8);M(5.1,braam(26,2.6,.6),.8);M(5.1,strs((50,53,57),2.8,.8),.9);M(5.6,choir((50,57),2.2,.8),.7)
for a in(5.62,6.25,6.85):M(a,taiko(1.2,44,1.1),.7)
M(7.2,riser(.74,200,7000),.7);M(7.95,braam(24,2.0),1.35);M(7.95,taiko(2.2,36,1.8),1.2);M(7.95,brass((24,36,43,48),1.3,3600,.004),1.1);M(8.3,strs((48,51,55),1.5,.5),.8)
M(9.5,sub(26,2.6),.7);M(9.5,strs((50,51,57),2.4,.6),.8);[M(9.6+.6*i,tick(1.4,2400),.6,.3*(-1)**i) for i in range(5)];M(9.98,brass((38,45,50),.7,3000,.01),.7)
for i,a in enumerate((10.95,11.25)):M(a,taiko(1.4,48),.6)
b=.30;t_=12.0
while t_<14.85:M(t_,spic(50+(0,3,7,8)[int(t_*7)%4],.16),.95,-.2);M(t_,spic(38,.16),.9,.2);t_+=b;b=max(.10,b*.93)
M(12.7,strs((50,53,57,62),2.2,1.),.75);M(14.1,riser(.88,250,9800),.8);M(14.95,taiko(2.,40,1.2),1.)
# phase one
drums(15.0,18.4,bt,1.05,1);ost(15.0,18.4,bt/2*2,(38,39,38,41),1.);M(15.0,brass((26,38,45),.5,3400,.005),1.);M(16.6,brass((27,39,46),.45,3400,.005),.9);M(17.4,brass((29,41,48),.5,3400,.005),.9)
t=T(1.45);M(18.5,np.tanh(sw(130*np.exp(-t*2.3)+27)*np.exp(-t*1.1)*2)*.7,1.2);M(18.5,lo(brass((38,41,45),1.4,1400,.004),700),1.);M(18.7,strs((62,63,69),1.3,.4),.65)
M(20.0,strs((62,63,68,69),1.5,1.1),1.05);M(20.0,sub(27,1.5),.7);M(20.6,riser(.88,300,9500),.7);[M(20.1+.35*i,heart(.9),.55) for i in range(4)]
M(21.50,brass((26,33,38,45,50),1.0,4400,.004),1.25);M(21.5,taiko(2.,38,1.4),1.1);drums(21.9,23.9,bt,.95,1);ost(21.9,23.9,bt,(36,39),.9);M(23.1,riser(.88,250,9000),.7)
M(24.0,brass((29,41),.45,3200,.005),.8);M(24.62,braam(24,2.2),1.25);M(24.62,taiko(2.2,36,1.6),1.1)
for a in(25.35,26.15,26.95,27.75):M(a,heart(1.2),.85)
M(25.2,sub(26,2.7),.55);M(25.2,strs((50,57),2.6,.9),.6);M(27.0,strs((62,65,69),1.2,.5),.7);M(27.38,choir((69,74,81),.8,.05),.6);M(27.3,riser(.72,300,9000),.5)
# phase two: the heist
drums(28.0,30.4,bt,.95,1);ost(28.0,30.4,bt,(38,41),.95);M(29.5,brass((29,41,48),.5,3600,.005),1.)
M(30.98,brass((38,45,50,57),.9,3800,.004),1.1);M(30.98,taiko(1.8,44),.8);drums(31.4,34.0,bt,.72,2);ost(31.4,34.0,bt,(38,),.72);M(33.3,riser(.68,300,8000),.5)
drums(34.0,40.0,bt,.85,0);ost(34.0,40.0,bt,(38,36,41,39),.85);M(34.95,brass((26,38,45),.9,3600,.004),1.1);M(34.95,taiko(2.,38,1.3),1.)
for i,(a,m) in enumerate(((36.0,62),(36.8,65),(37.6,69),(38.4,68),(39.2,70))):M(a,strs((m,m-12),.85,.08),.95+.1*i)
M(39.4,riser(.62,300,9000),.6);M(40.0,brass((29,41,48),.6,3400,.005),.9);drums(40.0,41.15,bt,.95,1);ost(40.0,41.15,bt,(41,),.9);M(41.2,sub(26,2.2),.7);M(41.2,strs((57,62,65),2.2,.8),.9);M(42.22,brass((38,50,57),.9,4200,.004),1.1);M(42.22,taiko(1.8,46),.8)
for a in(44.20,44.74,45.28,45.80):M(a,taiko(1.9,40,1.2),1.);M(a,brass((26,38),.42,2600,.006),.95)
ost(43.6,46.0,bt,(38,39),.8,.6);M(43.6,strs((62,65,69,74),2.4,1.6),.95)
# false defeat: everything climbs
M(46.0,sub(26,5.8),.75);M(46.0,choir((50,53,57),3.,1.),.9);M(48.6,choir((53,57,62),3.4,.9),1.);M(46.2,strs((50,57,62),5.6,2.),1.);[M(46.2+.75*i,taiko(1.2,44),.40+.05*i) for i in range(8)];ost(48.4,52.0,bt,(38,38,39,41),.42,1.0);M(51.3,riser(.95,300,9500),.7)
M(52.42,brass((26,33,38,45),.9,4000,.004),1.2);M(52.42,taiko(2.2,38,1.5),1.1);drums(53.1,57.5,bt,.85,1);ost(53.1,57.5,bt,(38,39,41,43),.85,.45);M(55.0,brass((38,45,50,57),.9,4200,.004),1.15);M(55.0,taiko(2.,42),.9);M(55.4,choir((62,65,69,74),2.2,1.2),1.05);M(55.8,riser(1.8,200,11000),1.0);M(56.55,strs((74,77,81),1.05,.5),1.)
# the slingshot
M(58.0,brass((26,38,45,50),.9,4600,.003),1.35);M(58.0,sub(26,1.2),1.);drums(58.12,59.1,.0975*2,1.1,1);M(58.35,riser(.84,400,12000),1.0)
M(59.2,brass((26,38,45,50,57),1.2,5000,.003),1.5);M(59.2,taiko(2.4,34,1.9),1.3);M(59.2,braam(26,2.2),1.2)
drums(59.6,62.9,bt,1.1,1);ost(59.6,62.9,bt,(38,34,41,36),1.0)
for a,ms in((59.6,(38,45,50,53)),(60.45,(34,46,50,53)),(61.2,(41,48,53,57)),(62.0,(36,48,52,55))):M(a,brass(ms,.8,4400,.006),1.05);M(a,choir(tuple(m+12 for m in ms[1:]),.95,.04),.9)
lead(((59.62,62,.38),(60.02,65,.38),(60.45,69,.70),(61.2,72,.38),(61.6,70,.38),(62.0,69,.40),(62.42,67,.50)),1.05)
M(62.95,taiko(2.,40,1.6),.9);M(62.95,braam(26,2.6,.8),.8);M(63.0,strs((50,57,62),2.8,.4),.7);M(65.55,strs((50,57,62,65),2.1,.5),.95);M(65.55,choir((62,65,69),1.9,.5),.85);M(65.55,sub(26,1.9),.6);M(66.5,strs((69,74),1.1,.4),.7)
M(67.60,taiko(2.6,36,.42),1.35);M(67.60,brass((26,38,45,50),.36,3800,.004),1.15);M(67.42,riser(.57,400,12000),.85)
# ================================================================ EFFECTS
E(0,fire(57.6,1.),.18);E(58.0,fire(10.,1.),.18)
E(0,shing(.9,1.),1.1);E(0,clang(640,1.4,1.),1.15);B_(0,boom(1.9,40),1.3);E(.03,grind(1.76,1400,7600,1.,70),.36);[E(.15+.17*i,clang(1500+190*(i%4),.22,.3),.5,.3*(-1)**i) for i in range(9)];E(1.82,clang(700,1.3,1.),1.05);E(1.82,shing(.6,1.),.8);E(1.84,whoosh(.45,300,2200),.6)
E(2.60,whoosh(.26,220,1800,.8),1.3);hitfx(2.80,1.15,360);E(2.86,whoosh(.85,300,3200,.55),1.15);E(2.9,whoosh(.7,900,6000,.6),.5)
B_(3.66,boom(2.2,36),1.45);E(3.66,crack(.6),1.3);rocks(3.66,1.3,60,1.);E(3.7,rumble(1.5),.8);E(4.52,whoosh(.68,160,2400,.55),1.6);rocks(4.6,.55,34,1.1);E(4.62,rumble(.6),.9)
E(5.10,grind(.62,300,2400,.7,30),.5);E(5.85,whoosh(.14,500,1600,.4),.35);E(6.2,whoosh(.14,500,1600,.4),.3)
for a in(5.62,6.25,6.85):x,y=step();B_(a,x,.95);E(a,y,1.);E(a+.12,clang(900,.18,.25),.6,.3)
E(7.32,clang(420,.5,.3),.6);E(7.38,whoosh(.4,180,1500,.6),.7);E(7.72,whoosh(.25,200,2000,.85),1.2);B_(7.95,boom(2.6,32),1.6);E(7.95,clang(300,2.2,1.),1.0);E(7.95,crack(.7),1.35);rocks(7.98,1.2,44,.9);E(8.02,rumble(1.6),.8);E(8.1,fire(1.3,1.6),.5)
E(9.86,zap(.4,.8,90),.4);E(9.9,fire(.8,2.),.6)
for a in(10.95,11.25):E(a,clang(520,.5,.8),.85,.2);E(a+.02,grind(.22,700,4200,.9,60),.55);E(a+.03,crack(.12),.4)
[E(11.85+.24*i,clang(1300,.10,.18),.5) for i in range(3)];E(14.40,shing(.55,.8),.75);E(14.5,zap(.3,.6,220),.35);E(14.86,whoosh(.5,300,2800,.5),.9)
for a,p in((15.56,-.3),(16.48,.3)):E(a,whoosh(.30,500,4200,.5),1.15,p);E(a+.05,shing(.35,.5),.5,p)
E(17.06,whoosh(.26,150,1500,.7),1.2);E(18.24,whoosh(.28,500,4200,.7),1.1);E(18.5,clang(260,1.,1.),1.);E(18.5,crack(.25),1.);B_(18.5,boom(1.6,42),1.2);t=T(1.3);E(18.52,lo(nz(1.3),900)*np.exp(-t*2.2)*.7+sw(320*np.exp(-t*1.8)+40)*np.exp(-t*2)*.4,.7);[E(a,clang(2300,.12,.14),.4) for a in(18.9,19.3)]
E(20.15,whine(1.35,420,2700,1.1,1.8),1.);E(20.2,grind(1.25,1600,8000,.8,90),.30);[E(20.3+.13*i,crack(.05,.4),.35+.05*i) for i in range(9)]
E(21.5,crack(.3),1.5);E(21.5,shing(.8,1.,3300,9000),1.25);E(21.52,clang(2100,1.3,.7),1.);B_(21.5,boom(1.,55),.8);[E(21.7+r.random()*.7,clang(2600+900*r.random(),.25,.2),.5,r.uniform(-.7,.7)) for _ in range(9)];E(22.3,clang(1700,.4,.3),.7,.4);E(22.36,grind(1.05,2200,9000,.7,55),.30,.4)
E(22.14,tear(.4),1.1,.2);E(22.95,clang(480,.3,.4),.6);E(23.35,whoosh(.4,160,1300,.6),.8);E(23.80,whoosh(.85,200,2800,.45),1.35)
B_(24.62,boom(2.,36),1.4);E(24.62,crack(.6),1.25);rocks(24.62,1.2,46,.95);E(24.66,rumble(1.2),.7);E(24.96,grind(.45,300,2200,.7,28),.45);rocks(25.5,2.2,12,.35)
[E(25.02+.62*i,bp(nz(.32),500,1700)*np.sin(np.linspace(0,np.pi,int(.32*SR)))**2*.30,.22) for i in(0,)];E(27.40,shing(.8,.5,4200,8800),.55)
for i in range(7):E(28.42+.13*i,bp(nz(.09),120,1200)*np.exp(-T(.09)*40),.9,.15*(-1)**i)
E(29.18,clang(420,.3,.3),.5);E(29.36,whoosh(.4,300,2000,.4),.8);E(29.42,whoosh(.30,130,1500,.5),1.5);E(29.75,whoosh(.7,350,2400,.5),.6);E(30.60,reel(.38),1.05);E(30.98,clang(880,.8,1.),1.1);E(30.98,crack(.12),.8);E(31.06,chirp(),.75);E(30.99,zap(.5,.9,140),.6);B_(30.98,boom(.8,58),.7);[E(31.4+.33*i,zap(.12,.5,200),.25,r.uniform(-.5,.5)) for i in range(7)]
for a in(32.5,33.1):x,y=step(.8);B_(a,x,.7);E(a,y,.8)
E(33.6,reel(.5,.7),.5);E(34.5,whoosh(.42,130,1400,.85),1.3);B_(34.95,boom(2.,36),1.45);E(34.95,crack(.6),1.25);rocks(34.95,1.,40,.9);E(35.0,rumble(1.2),.7)
for i in range(19):E(35.05+.255*i,bp(nz(.08),150,1300)*np.exp(-T(.08)*42),.55,.2*(-1)**i)
E(35.2,reel(1.1,.8),.42);E(36.35,grind(2.4,500,4200,1.,52),.55,.3);E(36.3,whine(3.7,170,620,1.,1.2),.8);E(38.9,grind(1.0,600,4600,.8,60),.35,.3)
for a in(37.2,37.85,38.5,39.15,39.8):x,y=step(.8);B_(a,x,.55);E(a,y,.55,-.3)
E(39.95,whoosh(.42,300,3600,.4),1.2);E(40.35,whoosh(.75,250,2200,.5),.8);E(41.32,reel(.85),.9);E(41.4,whoosh(.7,700,3000,.6),.4);E(42.22,clang(760,1.2,1.),1.15);E(42.22,crack(.2),1.05);B_(42.22,boom(1.2,50),1.);E(42.3,chirp(),.6);E(42.3,zap(.8,.9,150),.5)
E(42.4,whine(3.6,300,1100,1.1,1.4),.95)
for a in(44.20,44.74,45.28,45.80):x,y=step(1.2);B_(a,x,1.15);E(a,y,1.1);rocks(a,.3,7,.4);E(a+.02,zap(.18,.7,260),.45)
E(46.0,whine(6.2,520,950,.8,1.),.42);E(46.0,fire(6.,1.6),.45);x,y=step(1.);B_(46.6,x,.9);E(46.6,y,.8);rocks(46.75,.6,9,.4);E(48.5,whoosh(1.0,120,900,.7),.8);E(49.1,clang(380,.4,.3),.5)
E(51.5,whoosh(.85,120,1100,.75),.9);E(52.22,whoosh(.36,150,2600,.58),1.9);B_(52.42,boom(1.6,42),1.35);E(52.44,crack(.3),.8);E(52.5,rumble(.9),.6)
E(53.6,whoosh(.5,300,1500,.5),.4);E(54.30,whoosh(.34,900,6500,.4),1.25);E(54.34,shing(.5,.7),.7);E(54.62,whoosh(.36,1200,7500,.85),.9);E(55.0,crack(.6),1.5);E(55.0,clang(1250,.8,.8),.9);E(55.0,shing(.5),.7);B_(55.0,boom(1.5,46),1.2);rocks(55.0,1.4,44,.9);E(55.05,rumble(1.),.6)
E(55.3,whine(2.3,700,3600,1.5,1.6),1.35);E(56.5,grind(1.1,300,2600,1.,40),.7);rocks(56.5,1.05,26,.6);[E(56.55+.12*i,zap(.12,.9,200+40*i),.35+.05*i,.4*(-1)**i) for i in range(9)];E(56.6,rumble(1.0,1.2),.8)
# ---- 57.6 - 58.0 nothing at all ----
E(58.0,crack(.5),1.7);E(58.0,zap(.5,1.5,110),1.1);E(58.0,shing(.7,1.,2000,9500),1.2);B_(58.0,boom(1.3,44),1.6);rocks(58.0,.7,36,1.);E(58.08,whoosh(1.12,250,5200,.80),1.9);E(58.35,grind(.35,800,6000,1.,70),.7,.5);E(58.5,whine(.7,500,4200,1.2,1.2),.9)
E(59.2,crack(.5),1.9);B_(59.2,boom(3.,32),1.9);E(59.2,gong(4.,1.),1.45);E(59.2,clang(210,2.4,1.),1.25);E(59.28,whoosh(1.15,200,2600,.45),1.2)
E(60.45,crack(.8),1.7);B_(60.45,boom(3.,30),1.7);E(60.45,rumble(2.6,1.5),1.1);rocks(60.45,2.4,130,1.15);E(60.47,shing(.6,.7,1500,5000),.5);E(60.5,clang(280,1.4,.7),.7)
rocks(62.4,2.6,30,.45);E(63.0,rumble(1.6,.5),.35);E(64.22,clang(340,.6,.6),.85,-.2);E(64.23,crack(.12),.4);B_(64.22,boom(.5,60),.5)
E(64.95,clang(430,1.8,1.),1.15,.1);E(65.06,clang(610,1.0,.5),.75,.2);E(65.16,clang(520,.8,.3),.55);B_(64.95,boom(.9,52),.7);E(64.98,grind(.4,700,4200,.5,40),.3);rocks(65.0,.5,8,.4)
E(65.62,bp(nz(.75),350,1300)*np.sin(np.linspace(0,np.pi,int(.75*SR)))**1.5*.30,.35);E(66.36,tear(.30,.4),.22);E(67.50,(whoosh(.5,700,9000,.5)[::-1]*np.linspace(0,1,int(.5*SR))**1.5),1.5);E(67.48,shing(.52,.9)[::-1]*1.,.9)
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N];SEG=json.load(open('segments.json'))
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*2.
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));mus=mus*(.115/rm(mus));k=.100/rm(fx);fx=fx*k;low=low*k*1.0;wet=wet*k
on=np.zeros(N)
for s in SEG:on[int(max(0,s['s']-.05)*SR):int((s['e']+.03)*SR)]=1
w=np.hanning(int(.12*SR));on=np.clip(np.convolve(on,w/w.sum(),'same'),0,1);DK=10**(-3.5/20);duck=1-(1-DK)*on   # exactly -3.5 dB on music and sub-bass while anyone speaks
fd=1-.22*on;v_=vo*(.125/rm(vo[np.abs(vo)>.01]));pres=bp(v_,2200,5400)*.35+v_;pres=np.tanh(pres*1.5)/1.35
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
    x=np.tanh(mix*gain*.98);p=np.maximum(abs(x).max(1),1e-9);import scipy.ndimage as nd;n=int(.004*SR);need=np.minimum(1,LIM/nd.maximum_filter1d(p,2*n+1));need=nd.uniform_filter1d(need,n);x=x*need[:,None];wr('mix.wav',zero(x.copy()));I,P=lufs('mix.wav')
    if abs(I+14)<.25 and P<=-1.:break
    if P>-1.:LIM*=10**((-1.15-P)/20)
    gain*=10**((-14-I)/20)
np.savez_compressed('stems.npz',duck=duck.astype(np.float32)[::480]);print(f'\n{I} LUFS, peak {P} dBFS, silence peak {abs(x[int(57.6*SR):int(58*SR)]).max() if 0 else 0}')
