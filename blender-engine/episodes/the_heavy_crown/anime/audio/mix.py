# THE HEAVY CROWN: original 150 bpm score and every effect, all synthesised here, locked to the picture.
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path[:0]=[HERE,os.path.dirname(HERE)]
import numpy as np,json,wave,subprocess,scipy.ndimage as nd
from scipy.signal import fftconvolve
exec(open('synth.py',encoding='utf-8').read())   # the studio's own drums, brass, strings, stone, steel (no samples)
MUTE=(33.28,33.66)
# ---------------- new instruments for this film
def choir(ms,d,a=.12,v=1.,vow=((620,1.),(1080,.6),(2600,.22))):
    t=T(d);x=sum(saw(F(m)*(1+q)*(1+.005*np.sin(tau*(5.1+q*40)*t+m)),len(t)) for m in ms for q in(-.007,-.002,.003,.008));x=x+nz(d)*.5
    return sum(bp(x,f*.86,f*1.16,1)*g for f,g in vow)*env(t,d,a,.25)*.20*v/len(ms)**.5
def guitar(m,d,v=1.,mute=0):
    t=T(d);x=sum(saw(F(m+o)*(1+q),len(t))*g for o,g in((0,1.),(7,.8),(12,.6)) for q in(-.003,.004));x=np.tanh(x*2.6)*np.exp(-t*(16 if mute else 2.2));return hi(lo(x,3800,4),110)*np.minimum(1,t/.002)*np.minimum(1,(d-t)/.012)*.30*v
def snare(v=1.):t=T(.2);return (bp(nz(.2),900,7000)*np.exp(-t*30)*.8+sw(190*np.ones(len(t)))*np.exp(-t*34)*.5)*v
def lance(v=1.,d=.16):t=T(d);return (hi(nz(d),2600)*np.exp(-t*55)*1.1+bp(nz(d),700,3200)*np.exp(-t*34)*.7+np.sign(nz(d))*np.exp(-t*220)*.5)*np.minimum(1,t/.0008)*v
def column(d,v=1.,a=.02,r_=.2,lo1=120,hi1=2400):   # the beam: roaring jet with crackling crust, no pitch
    t=T(d);w=np.interp(t,np.arange(0,d+.2,.06),.7+.6*r.random(len(np.arange(0,d+.2,.06))));c=(r.random(len(t))<90/SR)*r.normal(size=len(t));c=fftconvolve(c,np.exp(-T(.01)*600)*r.normal(size=len(T(.01))))[:len(t)]
    return (lo(nz(d),lo1)*2.6+bp(nz(d),160,900)*.9*w+bp(nz(d),900,hi1)*.35*w+hi(c,1500)*1.6)*env(t,d,a,r_)*.6*v
def noiseup(d,v=1.,p=2.4,a=700,b=6000):t=T(d);u=t/d;return (bp(nz(d),a,b)*u**p+hi(nz(d),5000)*u**(p+1.4)*.6+(r.random(len(t))<(40+1500*u**2)/SR)*r.normal(size=len(t))*2.*u)*np.minimum(1,(d-t)/.004)*v
def wind(d,v=1.):t=T(d);w=np.interp(t,np.arange(0,d+.6,.3),.5+.7*r.random(len(np.arange(0,d+.6,.3))));return (bp(nz(d),180,900)*w+bp(nz(d),900,2600)*.25*w**2)*env(t,d,.35,.45)*v
def chime(m,v=1.):t=T(1.6);return sum(np.sin(tau*F(m)*k*t)*np.exp(-t*(2.4+i*2.2))/(1+i) for i,k in enumerate((1.,2.76,5.4)))*np.minimum(1,t/.002)*.16*v
def hum(d,v=1.):t=T(d);x=np.tanh(sum(np.sin(tau*f*t+i) for i,f in enumerate((73.4,146.8,220.2)))*1.4);return (x*.6+bp(nz(d),1800,2600)*(np.sin(tau*73.4*t)>.2)*.35)*(t/d)**1.4*np.minimum(1,(d-t)/.05)*.5*v
def rail(d,v=1.):   # steel on solid light: rough scrape + sparks, chopped irregularly so it never whistles
    t=T(d);k=lo(np.repeat(r.random(int(d*170)+2),SR//170+1)[:len(t)],300);return (bp(nz(d),1100,5200)*(.25+1.1*k)+sum(bp(nz(d),f*.94,f*1.06,1)*g for f,g in((730,1.4),(1290,1.),(2210,.7)))*(.3+k)+bp(nz(d),160,600)*.7)*env(t,d,.02,.12)*.5*v
def krag(d,v=1.,f0=62.,f1=52.,op=1.,rasp=.5,a=.05,rel=.18,pk=.25):   # the giant: a chest-deep growl heard through a sealed helmet. op: how wide the 'mouth' is
    t=T(d);u=t/d;n=len(t);jit=lo(np.repeat(r.normal(size=int(d*90)+2),SR//90+1)[:n],40);f=np.interp(u,[0,pk,1],[f0*.82,f0,f1])*(1+.05*jit)
    x=sum(saw(f*k*(1+.006*q))*g for q,(k,g) in enumerate(((1.,1.),(.5,.9),(1.5,.35),(2.01,.4))));am=.62+.38*np.sign(np.sin(ph(f*.25,n)))*np.clip(lo(nz(d),30)*9+.6,0,1);x=np.tanh((x*am+nz(d)*rasp*1.5)*1.3)
    o=op*np.sin(np.pi*np.clip(u*.92+.05,0,1))**.5;y=(bp(x,300,620)*1.3+bp(x,620,1150)*(.35+.9*op)+bp(x,1700,2900)*.32*op)*(.35+.65*o)+lo(x,190)*.8
    y=y+sum(bp(y,q*.97,q*1.03,1)*.35 for q in(410,980,1630));e=np.interp(u,[0,pk*.6,pk,.7,1.],[.0,.75,1.,.82,.0])**1.1*env(t,d,a,rel);return np.tanh(y*e*1.5)*.62*v
SND=np.zeros((N+PADN,2))   # send to the atrium: heavy hits, breaking glass and roars ring in the big sunlit hall
def X_(t,x,g=1.,p=0.,w=.5):E(t,x,g,p);put(SND,t,x,g*w,p)
def smp(f,semi=0.,a=0.,b=9.,fast=1.,air=0.):   # a recorded layer (ElevenLabs sound effect), cut, pitched and given some bite for phone speakers
    y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'sfx/{f}.mp3','-af',f'rubberband=pitch={2**(semi/12):.4f}:tempo={fast}','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float);y=y[int(a*SR):int(b*SR)].copy();y[:240]*=np.linspace(0,1,240);n=min(len(y)//3,int(.09*SR));y[-n:]*=np.linspace(1,0,n)**1.5
    y=y+bp(y,900,3600)*air;y=np.tanh(y/np.sqrt((y**2).mean())*.42)
    return y*.62
def roar(t0,v,semi,a=.05,b=.70,fast=1.,p=.2,air=1.6,f='roar'):
    y=smp(f,semi,a,b,fast,air);X_(t0,y,v,p,.55);X_(t0+.012,smp(f,semi-7,a,b,fast,.6),v*.55,p-.3,.4);put(low,t0,lo(smp(f,semi-12,a,b,fast),170),v*.5)   # the beast, its bigger shadow and its chest
def smack(v=1.):t=T(.18);return (bp(nz(.18),700,4200)*np.exp(-t*46)*1.1+lo(nz(.18),420)*np.exp(-t*24)*1.2+sw(120*np.exp(-t*24)+58)*np.exp(-t*17)*.9)*np.minimum(1,t/.0008)*v   # knuckles on a hide of rubber and shell
def shell(v=1.,d=.4):t=T(d);return (sum(np.sin(tau*f*t+i)*np.exp(-t*(20+9*i)) for i,f in enumerate((640,1130,1870,2710)))*.20+hi(nz(d),2400)*np.exp(-t*60)*.7+bp(nz(d),700,2600)*np.exp(-t*30)*.6)*v   # ceramic plate splitting
def glass_(d,n,v=1.):   # a pane going: one hard break, then pieces that ring at random pitches
    x=np.zeros(int((d+.6)*SR));t=T(.12);x[:len(t)]+=hi(nz(.12),3000)*np.exp(-t*40)*1.2
    for _ in range(n):t=T(.34);f=r.uniform(1900,7600);i=int(r.random()**1.8*d*SR);x[i:i+len(t)]+=(np.sin(tau*f*t)+.5*np.sin(tau*f*1.53*t))*np.exp(-t*r.uniform(14,34))*r.uniform(.05,.22)
    return x*v
def hiss(d,v=1.):t=T(d);return hi(bp(nz(d),1500,8000),1800)*env(t,d,.01,d*.6)*np.exp(-t*2.6/d)*.8*v
def timber(t0,v=1.,n=22):
    E(t0,crack(.35),1.2*v)
    for _ in range(n):t=T(.10);f=r.uniform(260,1500);E(t0+.7*r.random()**1.9,(np.sin(tau*f*t)*np.exp(-t*55)+bp(nz(.10),f,f*4)*np.exp(-t*70))*np.minimum(1,t/.0006),v*r.uniform(.15,.7),r.uniform(-.8,.8))
def frac(t0,v,semi=0.,p=0.):X_(t0,smp('fracture',semi,.0,.34,1.,.8),v,p,.35)
def blow(t0,v=1.,p=0.,ck=0.):   # one landed punch
    E(t0-.11,whoosh(.17,300,3400,.62),.75*v,p-.2);E(t0,smack(),1.7*v,p*.4);B_(t0,boom(.6,50),.85*v)
    if ck:E(t0+.012,shell(1.),ck*v,p*.5);rocks(t0+.02,.35,int(8*ck),.35*ck)
# ================================================================ SCORE  (D minor, 150 bpm)
hit(0,(26,38,41),.8,1.15);engine(.2,2.4,(26,26),.66);swell(2.60,.5,.8);hit(2.62,(26,38,41),.7,1.2);engine(2.8,4.4,(27,27),.7);hit(3.12,(27,39),.4,.7);swell(4.71,.5,.9);hit(4.72,(24,36,39,43),1.1,1.3);engine(4.8,5.4,(26,),.7);hit(5.40,(26,38,45),.7,1.1);engine(5.6,6.6,(29,31),.72)
M(6.5,low_((26,33,38),2.4,.4),1.3);[M(6.6+.4*i,subp(26,.34),.75) for i in range(8)];hit(6.76,(26,),.4,.55);hit(7.24,(27,),.4,.65);hit(7.62,(24,36),.9,.75);[M(8.2+.4*i,war(.8,42),.6+.06*i) for i in range(4)];M(8.6,low_((26,33,38,39),1.6,.5),1.3);M(9.75,strs((50,57),1.6,.5),1.6);[M(9.8+.4*i,subp(26,.34),.6) for i in range(4)];swell(11.46,.6,.9)
hit(11.46,(26,38,41),.4,.9);engine(11.6,14.4,(26,29,24,27),.95)
for a,ms in((12.16,(38,41)),(12.88,(41,45)),(13.26,(43,48))):M(a,brass(ms,.34),.6)
hit(14.46,(26,33,38,45),.8,1.0);M(14.6,low_((27,34,39,46),1.0,.4),1.5);[M(14.6+.2*i,snare(.25+.1*i),.6) for i in range(5)];M(14.6,strs((57,58),.95,.7),1.9);hit(15.50,(26,38,44),.5,1.15);hit(15.94,(24,36,39,43),.9,1.3)
M(16.9,low_((26,33),3.1,.5),1.2);[M(a,heart(1.2),1.) for a in(17.0,17.9,18.8)];M(18.7,strs((50,57,62),1.3,.7),1.8);swell(20.0,.7,1.)
hit(20.0,(26,38,41),.5,1.0);engine(20.2,24.6,(26,29,24,31),.98)
for b0,rt in enumerate((26,29,24,31,26)):
    t0=20.2+.8*b0+(.0);M(t0,brass((rt+12,rt+19,rt+24),.55),.5);M(t0,choir((rt+24,rt+31),.75,.06),.6,(-1)**b0*.2)
    for q,(dt,ln,mu) in enumerate(((0,.19,0),(.2,.09,1),(.3,.09,1),(.4,.19,0),(.6,.09,1),(.7,.09,1))):M(t0+dt,guitar(rt+12+(0,0,0,3,0,1)[q],ln,1.,mu),.7,.35*(-1)**q)
for a in(22.72,23.58,24.46):hit(a,(26,38,45),.4,.85)
hit(25.02,(26,38,41),.5,.9);M(25.2,low_((26,33,38,41),1.6,.3),1.3);[M(25.2+.4*i,subp(26,.34),.75) for i in range(3)]
for i,a in enumerate((26.55,27.35,28.15,28.95)):hit(a,((26,38),(27,39),(29,41),(31,43,46))[i],.6,.85+.12*i);M(a+.1,strs(((50,53),(51,55),(53,57),(55,58,62))[i],.75,.2),1.7+.15*i);[M(a+.2*k,subp((26,27,29,31)[i],.18),.75) for k in range(4)];[M(a+.1*k,snare(.15+.06*i),.5) for k in range(1,8)]
M(29.7,low_((26,33,38,44),1.9,.4),1.4);[M(a,heart(1.2),1.05) for a in(29.8,30.5,31.2)];M(30.2,strs((50,56,62),1.2,.8),1.9);M(31.6,low_((26,33),1.2,.2),.8);swell(32.86,.5,1.);hit(32.86,(38,45),.35,.9)
# 33.28 - 33.66: nothing at all
hit(33.66,(26,38,41,45),.4,1.7);[M(33.66+.1*i,taiko(1.,(52,60,70)[i%3]),(1.4,.7,1.1,1.6)[i%4],(-.4,.4,0)[i%3]) for i in range(12)];hit(33.98,(24,36,43,48),.9,1.9);M(33.98,brass((36,43,48,55),.8,2600),1.3);M(34.0,choir((48,55,60,63),.9,.04),1.6)
hit(34.86,(26,38,41,45),1.4,1.9);M(34.86,braam(26,2.2),1.1);[M(34.86+.4*i,brass((26,33,38,45),.36,2200),1.) for i in range(2)];hit(35.70,(22,34,41),.9,1.1)
engine(36.0,38.4,(26,24,22),.62);M(35.8,choir((50,53,57),2.4,.3),1.0);M(38.3,low_((26,33,38,41),2.4,.5),1.3);[M(38.4+.4*i,subp((26,26,29,24)[i//2%4],.34),.7) for i in range(9)];[M(38.4+.8*i,war(.8,42),.65) for i in range(5)]
M(40.2,choir((50,57,62,65),2.4,.5),1.3);M(40.3,strs((50,57,62,65),2.4,.7),2.0);[M(40.4+.8*i,war(.9,40),.8) for i in range(3)];engine(41.6,43.0,(26,),.72);swell(43.09,.7,1.2)
# ================================================================ EFFECTS
def steel(t0,v=1.,f=620,p=0.):E(t0,clang(f,.9,1.),.8*v,p);E(t0,shing(.4,.9,3000,6500),.9*v,-p);E(t0,crack(.18),.8*v,p);E(t0+.02,scrape(.16,1.4,1800,7000),.7*v,p)
def heavy(t0,v=1.,p=0.):   # an iron fist
    E(t0-.13,whoosh(.20,200,3000,.62),1.0*v,p-.2);X_(t0,smack(1.2),1.9*v,p*.4,.3);B_(t0,boom(.8,44),1.15*v);E(t0+.004,lo(clang(210,.4,1.),2600),.7*v,p);E(t0,crack(.2),.8*v)
for a,v,f in((0.,1.2,560),(15/60,1.1,690),(31/60,1.15,610),(54/60,1.6,520)):steel(a,v,f,.15*(-1)**int(a*10));B_(a,boom(.4,60),.55*v);a>0 and E(a-.09,whoosh(.13,700,5200,.6),.9)
E(1.02,cloth(.2),.6,-.2);foot(1.1,.5,-.2);E(1.5,krag(.9,.5,60,54,.25,.6,.2,.3),.8,.2);E(1.45,creak(.5,.5),.3,.2);E(2.2,creak(.22,.8),.4,.3);E(2.30,whoosh(.42,110,1500,.75),1.9,.3)
heavy(2.62,1.7,.1);frac(2.62,.6,2);E(2.72,whoosh(.44,300,3600,.3),1.9,-.3);E(2.75,cloth(.34),.8,-.3);B_(3.12,boom(1.1,40),1.7);X_(3.12,smack(1.1),1.7,-.3);E(3.12,crack(.45),1.7,-.3);frac(3.13,1.2,-2,-.3);rocks(3.14,.8,30,.7);E(3.4,cloth(.2),.5,-.3);foot(3.62,.7,-.3);E(3.7,breath(.36,1.,1),.6,-.2)
E(3.0,scrape(1.0,1.1,500,5200),.75,.35);E(3.3,grind(.9,700,4200,.6),.5,.35);E(4.0,whoosh(.42,100,1300,.7),1.4,.3);roar(4.02,1.3,-5,.05,.55,1.05,.3);E(4.44,cloth(.2),.7,-.3);foot(4.46,.8,-.3);E(4.50,whoosh(.26,110,2600,.80),2.6,.1)
B_(4.72,boom(1.8,32),2.2);X_(4.72,crack(.6),2.0);frac(4.72,2.0,-3);frac(4.75,1.3,2,-.4);E(4.72,clang(300,1.4,1.),1.3);rocks(4.74,1.0,70,1.);B_(4.78,rumble(1.,1.),.9);E(5.02,shing(.6,.8,3200,7600),.7,-.2);E(5.16,whoosh(.26,400,4600,.8),1.6)
steel(5.40,1.9,470);B_(5.40,boom(.7,46),1.3);X_(5.40,smack(1.),1.2);E(5.5,whoosh(.3,300,2600,.4),1.,.2);E(5.62,whoosh(.32,120,1500,.6),1.5,-.1);foot(6.0,1.,.2);B_(6.0,boom(.4,58),.6);E(6.02,scrape(.62,1.2,260,2600),1.1,.2)
for a,v in((6.70,1.),(7.18,1.3)):E(a,creak(.42,1.1,20,40,(230,520,980,1700)),1.2*v);E(a,grind(.36,300,1800,1.),1.*v);rocks(a+.04,.4,10,.4*v);E(a-.06,krag(.42,.9,64,74,.4,.7,.05,.1),1.2*v,.1)
E(7.62,lo(clang(260,.9,1.),2400),1.1,-.2);E(7.64,plate(1.),.7);rocks(7.66,.3,6,.3);E(8.96,creak(.10,1.4,60,90,(700,1500,2600,3400)),1.8);[E(a,crack(.06),1.5,.1) for a in(9.0,9.04,9.07,9.26,9.29,9.33)];E(9.5,krag(.4,.5,58,50,.2,.6),.7,.2);E(9.9,whoosh(.16,900,5200,.6),.7,.2);E(10.0,shing(.4,.5),.5,.2)
# the rush
E(11.40,whoosh(.4,120,1700,.7),1.8,-.2);roar(11.36,1.1,-4,.05,.5,1.1,-.2);E(11.68,whoosh(.22,180,4200,.65),2.4);heavy(12.16,1.3);E(12.2,scrape(.2,1.,260,2600),.8,.2);steel(12.52,1.1,720,.1);heavy(12.88,1.5,.1);E(12.9,breath(.22,1.4,1),1.,.2);heavy(13.26,1.7,.1);E(13.3,scrape(.32,1.2,260,2600),1.,.3);E(13.34,cloth(.24),.7,.3);E(13.75,breath(.3,1.,1),.6,.2)
[foot(a,.8,.2) for a in(13.95,14.08,14.20,14.32)];E(14.30,whoosh(.2,900,6800,.75),1.8);X_(14.46,clang(430,.7,1.),1.5,0.,.2);E(14.46,crack(.16),1.2);B_(14.46,boom(.5,54),1.)
E(14.6,creak(.9,1.,22,60,(900,1700,2900,4200)),.9);E(14.65,scrape(.8,.8,1800,7200),.6);E(15.2,krag(.5,.9,54,66,.3,.7),.9,-.2);X_(15.50,glass_(.5,40,1.),1.3);steel(15.50,1.5,900);E(15.50,crack(.3),1.6);B_(15.50,boom(.6,56),.9);heavy(15.94,2.0,.1);frac(15.94,.8,1,.2);E(16.02,whoosh(.4,300,3600,.3),1.9,.3);foot(16.42,1.4,.3);B_(16.42,boom(.6,52),1.);E(16.44,scrape(.45,1.4,240,2600),1.3,.3);E(16.5,cloth(.3),.7,.3)
E(16.95,breath(.36,1.,1),.8,.1);E(17.32,breath(.26,1.,0),.6,.1);E(18.62,cloth(.1),.4);t_=18.62+.30;[E(t_+d,clang(1500-160*i,.4,1.),.6*g,.2) for i,(d,g) in enumerate(((0,1.),(.18,.5),(.28,.28)))]
# the trap
E(20.0,cloth(.2),.6,.2);E(20.56,whoosh(.26,120,2200,.65),2.0,-.1);E(20.70,scrape(.66,1.5,240,3200),1.4);E(20.78,shing(.3,.6,3600,5200),.6);X_(20.88,clang(760,.5,1.),1.1,.1,.2);E(20.88,crack(.12),1.);E(20.90,zap(.2,1.),.6);E(21.0,scrape(.5,.6,2600,8000),.35);E(21.3,krag(.5,.8,60,48,.4,.6),.9,.1)
for a,v in((22.72,1.),(24.46,1.05)):E(a-.24,whoosh(.28,110,2200,.75),2.0*v);B_(a,boom(1.3,36),1.9*v);X_(a,smack(1.2),1.6*v);E(a,crack(.5),1.7*v);frac(a+.004,1.3*v,-3);rocks(a+.02,.8,40,.8*v)
E(23.36,whoosh(.26,150,2800,.7),2.0);X_(23.58,crack(.3),1.5,-.2);frac(23.58,1.2,1,-.2);rocks(23.6,.7,26,.6);E(23.50,cloth(.3),.8);E(23.92,cloth(.12),.5,-.2);foot(23.93,1.,-.2);E(24.36,scrape(.34,1.3,240,2800),1.1)
[E(a,scrape(.4,.6,2600,8200),.4,p) for a,p in((22.9,.2),(23.6,-.2),(24.5,.2))];E(24.76,scrape(.3,1.2,2200,8800),.9);X_(25.02,clang(880,.6,1.),1.3,0.,.2);E(25.02,crack(.14),1.2);E(25.04,creak(.5,1.,30,70,(700,1500,2600,3900)),1.1);E(25.04,zap(.25,1.),.6)
for i,a in enumerate((26.55,27.35,28.15,28.95)):
    v=.8+.18*i;march(a,1.1*v,.1);E(a+.02,creak(.62,1.,18+5*i,42+10*i,(300+60*i,740,1400,2500)),(1.1+.35*i),-.3);E(a+.05,grind(.42,260,1900,1.),(.7+.25*i),-.4);frac(a+.05,.35+.2*i,-1,-.4);rocks(a+.06,.5,10+5*i,.35*v,B=E);E(a+.0,groan(.7,1.,50+5*i),.9*v)
E(26.1,whoosh(.16,900,4200,.6),.5,.2);E(29.2,hum(4.0,.55),.5);E(29.40,scrape(.2,.8,260,2200),.7);rocks(29.45,.3,5,.4);E(29.88,hiss(.7,1.),.9);E(29.6,fire(3.4,.7),.7,.3);E(30.7,creak(.8,.8),.7);E(30.7,krag(.9,1.,52,70,.6,.7,.3),1.2,.1)
E(32.0,shing(.4,.5,3600,7200),.6);E(32.76,whoosh(.18,700,6800,.6),2.0);E(32.88,whoosh(.40,1200,8200,.35),1.5,-.3);X_(33.255,crack(.03),1.4,-.3,0.)
B_(33.66,boom(1.2,34),2.2);X_(33.66,crack(.6),2.2,-.2);frac(33.66,2.2,-3,-.2);rocks(33.68,.7,60,1.);E(33.68,creak(.24,1.2,60,120),1.3);E(33.70,whoosh(.30,150,5200,.85),3.0);E(33.72,shing(.4,1.,2200,6400),1.1)
B_(33.98,boom(2.2,28),2.5);X_(33.98,smack(1.7),2.7);X_(33.98,clang(240,1.4,1.2),1.7,0.,.4);frac(33.98,1.8,-4);E(33.98,crack(.6),2.0);roar(34.02,2.6,-3,.04,.62,1.0,.1);E(34.1,wind(.9,1.),1.5);E(34.1,whoosh(.8,120,1700,.5),1.6)
B_(34.86,boom(2.6,26),2.6);X_(34.86,crack(.8),2.3);frac(34.86,2.4,-5);frac(34.90,1.7,-1,.4);frac(34.98,1.2,2,-.4);rocks(34.88,1.5,110,1.1);B_(34.9,rumble(1.8,1.2),1.1);[E(34.87+.03*i,plate(1.2),.8,r.uniform(-.6,.6)) for i in range(10)]
[E(a,whoosh(.26,200,2600,.5),1.,p) for a,p in((35.05,.3),(35.30,-.2),(35.50,.1))];B_(35.70,boom(1.3,38),1.7);X_(35.70,clang(330,2.2,1.),1.7,0.,.4);E(35.70,crack(.4),1.6);rocks(35.72,.6,24,.6);[E(35.74+.07*i,lo(clang(330,.4,1.),3200),.5*.7**i) for i in range(5)]
rocks(36.0,1.6,18,.35);E(37.1,lo(plate(1.),1600),.5,.1);E(37.2,krag(.8,.6,50,38,.15,.6,.1,.5),.9,.1);E(36.2,fire(6.6,.6),.5);E(38.35,cloth(.2),.4,-.2);E(40.32,lo(clang(520,.6,1.),4200),.6,.2);E(40.3,cloth(.2),.5);E(42.4,noiseup(.68,.7,2.0,900,7000),1.0);E(42.95,whoosh(.15,700,5200,.9),1.2)
for a,w_,L_ in json.load(open('steps.json')):
    if any(abs(a-q)<.1 for q in(26.55,27.35,28.15,28.95)) or 33.2<a<34:continue
    foot(a,1.1 if w_=='V' else .40,.2 if w_=='V' else -.15)
    if w_=='V':B_(a,boom(.35,56),.45);E(a+.01,plate(.5),.35,.2)
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N].copy();SEG=json.load(open('segments.json'))
rv=np.zeros(N)
for s in SEG:
    if s['who']!='N':rv[int((s['s']-.03)*SR):int((s['e']+.03)*SR)]=1
rv=np.convolve(rv,np.hanning(480)/np.hanning(480).sum(),'same');ir=np.random.RandomState(9).normal(size=int(.22*SR))*np.exp(-T(.22)*22);ir[:int(.012*SR)]=0;R0=vo*rv   # a big hall, but only a short slap, so no tail reaches the silence
rw=lo(hi(fftconvolve(R0,ir)[:N],250),3400);k_=(R0**2).sum();rw*=.20*np.sqrt(k_/max(1e-9,(rw**2).sum())) if k_>0 else 0
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*1.5;hall=np.stack([fftconvolve(SND[:,c],np.random.RandomState(13+c).normal(size=int(1.25*SR))*np.exp(-T(1.25)*4.2)*np.minimum(1,T(1.25)/.018),'full')[:N+PADN] for c in(0,1)],1);hall=np.stack([lo(hi(hall[:,c],220),6200) for c in(0,1)],1);wet=wet+hall*.20*rm(SND[:N])/rm(hall[:N])*1.35   # bright, airy, short enough to stay clear
a34=int(33.66*SR);wet[a34:a34+int(.3*SR)]*=np.linspace(0,1,int(.3*SR))[:,None]**.5
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));MG=np.interp(np.arange(N)/SR,(0,2.6,6.,8.6,9.7,11.3,11.5,16.9,17.2,19.9,20.1,25.9,29.3,31.4,31.6,32.8,33.28,33.65,33.66,35.6,36.4,38.4,39.,42.,43.1),(1.,1.05,.85,.9,.65,.7,1.0,1.0,.55,.6,.95,.95,1.15,.9,.6,.95,.95,.95,1.7,1.5,1.1,.9,1.0,1.1,1.1));mus=mus*MG[:,None];mus=mus*(.120/rm(mus));k=.098/rm(fx);fx=fx*k;low=low*k;wet=wet*k
DK=10**(-3.5/20);tg=np.zeros(N,bool)
for s in SEG:tg[int(max(0,s['s'])*SR):int(s['e']*SR)]=1
AT,RL=int(.025*SR),int(.180*SR);idx=np.arange(N);nx=np.full(N,10**9);on=np.flatnonzero(tg);j=np.searchsorted(on,idx);nx[j<len(on)]=on[j[j<len(on)]]-idx[j<len(on)];pv=np.where(j>0,idx-on[np.maximum(j-1,0)],10**9)
g_=np.maximum(np.clip(1-nx/AT,0,1),np.clip(1-pv/RL,0,1));g_[tg]=1;duck=10**(-3.5*g_/20)   # exactly -3.5 dB, 25 ms in, 180 ms out
v_=vo*(.125/rm(vo[np.abs(vo)>.01]));q_=.125/rm(vo[np.abs(vo)>.01]);pres=np.tanh((v_+bp(v_,2200,5400)*.35)*1.5)/1.35+rw*q_
bed=mus*duck[:,None]*.95+low*duck[:,None]*.72+fx*(1-.36*g_)[:,None]*.80+wet*duck[:,None]
VG=1.30;g=np.ones(N)*VG;extra=np.ones(N)
for s in SEG:   # every word has to sit clearly on top
    a,b=int(s['s']*SR),int(s['e']*SR);d=20*np.log10(rm(pres[a:b])*VG/rm(bed[a:b].mean(1)));need=np.clip(10.5+{}.get(s['name'],0)-d,0,14);g[max(0,a-2400):b+2400]=VG*10**(min(need,3.)/20);q=max(0,need-3.);extra[max(0,a-1200):b+2400]=10**(-q/20);print(f"{s['name']}:{d:.1f}+{need:.1f}",end='  ')
sm_=lambda x,d:np.convolve(np.pad(x,(int(d*SR),)*2,'edge'),np.ones(int(d*SR))/int(d*SR),'same')[int(d*SR):-int(d*SR)];mix=bed*sm_(extra,.05)[:,None]+(pres*sm_(g,.05))[:,None];mix=np.stack([lo(hi(mix[:,c],28),16500,6) for c in(0,1)],1)
def mute(x):a,b=int(MUTE[0]*SR),int(MUTE[1]*SR);n=int(.004*SR);x[a-n:a]*=np.linspace(1,0,n)[:,None];x[a:b]=0;return x
def wr(f,x):w=wave.open(f,'wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def lufs(f):o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr;i=o.rindex('Integrated');return float(o[i:].split('I:')[1].split()[0]),float(o[i:].split('Peak:')[1].split()[0])
mix=mute(mix/abs(mix).max()*.9);gain=1.8;LIM=.80;n=int(.004*SR)
for it in range(10):
    x=np.tanh(mix*gain);p=np.maximum(abs(x).max(1),1e-9);need=nd.uniform_filter1d(np.minimum(1,LIM/nd.maximum_filter1d(p,2*n+1)),n);wr('mix.wav',mute(x*need[:,None]));I,P=lufs('mix.wav')
    if abs(I+14)<.2 and P<=-1.1:break
    if P>-1.1:LIM*=10**((-1.3-P)/20)
    gain*=10**((-14-I)/20)
np.savez_compressed('stems.npz',duck=duck[::480].astype(np.float32));y=np.frombuffer(wave.open('mix.wav').readframes(-1),'<i2').reshape(-1,2);print(f'\n{I} LUFS, true peak {P} dB, gain {gain:.2f}, silence peak {abs(y[int(33.28*SR):int(33.66*SR)]).max()}, passes {it+1}')
