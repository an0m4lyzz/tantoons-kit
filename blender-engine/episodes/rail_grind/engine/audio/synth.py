# studio instruments (from engine60 The Heavy Crown), run inside mix.py
import numpy as np,json,wave,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
from fps import DUR
SR=48000;N=int(DUR*SR);PADN=SR*4;tau=2*np.pi;r=np.random.default_rng(17);mus=np.zeros((N+PADN,2));fx=np.zeros((N+PADN,2));low=np.zeros((N+PADN,2))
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
