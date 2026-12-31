# THE OVERLOAD: original 150 bpm score and every effect, all synthesised here, locked to the picture.
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path[:0]=[HERE,os.path.dirname(HERE)]
import numpy as np,json,wave,subprocess,scipy.ndimage as nd
from scipy.signal import fftconvolve
exec(open('synth.py',encoding='utf-8').read())   # the studio's own drums, brass, strings, stone, steel (no samples)
MUTE=(36.20,36.60)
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
# ================================================================ SCORE
M(0,war(1.,44,.4),.9);M(0,low_((26,33,38),1.9,.05),1.0);engine(0,1.9,(26,26),.58)
swell(2.68,.75,.9);M(1.9,low_((26,32,39),.8,.2),1.2);hit(2.70,(26,38,41),.8,1.1);[M(2.9+.2*i,subp(26,.18),.6-.05*i) for i in range(5)];M(2.8,low_((26,33),1.1,.3),.9);M(206/60,war(1.,42),.9);M(51/60,war(.9,44),.7);M(2.10,war(.9,38),.8)
engine(3.9,4.8,(29,31),.72);swell(4.89,.5,.8);hit(4.90,(26,38,41,45),.8,1.25);engine(5.1,8.2,(26,26,29,27),.88)
for a,ms in((5.7,(38,41)),(6.1,(41,45)),(6.5,(43,46)),(7.0,(45,50))):M(a,brass(tuple(ms),.30),.55)
swell(8.29,.6,.9);hit(8.30,(24,36,39,43),1.2,1.3);engine(8.5,9.6,(24,27),.82)
M(9.6,lo(low_((38,41,44),1.7,.6),600),1.0);[M(a,heart(1.2),.9) for a in(9.6,10.5)];[M(9.6+.4*i,subp(26,.34),.65) for i in range(4)];swell(11.19,.6,.8)
hit(11.20,(26,38,42),.6,1.05);engine(11.4,15.4,(26,26,29,31),.90);M(12.7,war(.8,40),.7)
engine(15.4,17.8,(27,27,29),.94)
for i,ms in enumerate(((50,57),(51,58),(53,60),(55,62))):M(15.4+.6*i,strs(ms,.7,.06),1.7)
M(17.8,low_((26,32,38,44),1.8,.3),1.4);M(18.0,war(.9,40),.8);[M(18.2+.4*i,subp(26,.34),.75) for i in range(4)];M(18.5,strs((50,56,62),1.05,.35),2.6);engine(18.2,19.4,(26,),.62);[M(18.8+.1*i,snare(.25+.5*(i/7)**1.5),.7) for i in range(8)]
hit(19.60,(26,38,41),.6,1.15);hit(20.14,(24,36,43),.5,.95)
engine(20.6,25.0,(26,26,29,24,26,29,31),1.)
for b0,rt in enumerate((26,29,24,26,29,31)):
    t0=20.6+.8*b0;M(t0,brass((rt+12,rt+19,rt+24),.62),.55);M(t0,choir((rt+24,rt+31,rt+36),.8,.05),.8,(-1)**b0*.15)
    for q,(dt,ln,mu) in enumerate(((0,.19,0),(.2,.09,1),(.3,.09,1),(.4,.19,0),(.6,.09,1),(.7,.09,1))):
        if t0+dt<24.95:M(t0+dt,guitar(rt+12+(0,0,0,3,0,1)[q],ln,1.,mu),.85,.35*(-1)**q)
engine(25.0,26.4,(32,33),.86);M(25.5,low_((32,39,44),1.05,.12),2.4);[M(25.6+.1*i,snare(.25+.5*(i/9)**1.5),.7) for i in range(10)];M(25.0,strs((56,63),1.5,.9),1.7);swell(26.59,.7,1.);hit(26.60,(26,38,41,45),.7,1.3);engine(26.8,27.4,(26,),.8)
M(27.4,lo(low_((29,36,41),1.25,.3),500),1.3);[M(a,war(.7,42),.6) for a in(27.5,28.5)];M(7.25,low_((26,33,38),.9,.1),1.6);swell(28.69,.6,.9)
for a,ms in((28.7,(26,38,41)),(29.1,(29,41,45)),(29.5,(31,43,46,50))):hit(a,ms,.36,1.05);M(a,choir(tuple(x+12 for x in ms[1:]),.36,.02),.9)
engine(29.8,31.4,(26,29),.78);M(29.8,strs((50,53,57),1.6,.5),1.6);hit(31.50,(24,36,39,43),.7,1.2);M(31.7,low_((36,43,48),.55,.1),1.)
# the wind-up: strings and choir climb in steps while the drums gather
for i,ms in enumerate(((38,45),(41,46),(43,50),(45,53))):M(32.2+.6*i,strs(ms,.72,.08),2.3);M(32.2+.6*i,choir(tuple(x+12 for x in ms),.7,.06),.75)
[M(32.2+.4*i,subp(26,.36),.8) for i in range(6)];[M(32.2+.8*i,war(.8,42),.7) for i in range(3)];[M(33.4+.1*i,snare(.2+.8*(i/11)**1.7),.75) for i in range(12)]
M(34.62,war(.9,40),.8);M(34.7,lo(low_((26,33,38,44),1.5,.5),700),1.8);[M(34.9+.32*i,heart(1.1),1.15) for i in range(4)];M(35.0,strs((50,57,62,68),1.2,1.0),1.9)
# 36.20 - 36.60: nothing at all
hit(36.60,(26,38,41,45),1.4,2.0);[M(36.60+.1*i,taiko(1.,(52,60,70)[i%3]),(1.5,.5,.7,1.1,.5,.8,1.3,.6,.8,1.2,.7,.9,1.1,.8)[i],(-.4,.4,0)[i%3]) for i in range(14)];[M(a,brass((26,33,38,45),.42,2200,.012),1.25) for a in(36.60,37.0,37.4,37.7)];[M(a,brass((50,57,62),.40,3000,.012),.8) for a in(37.0,37.4,37.7)];M(36.60,braam(26,2.2),1.2);M(36.60,gong(3.),.9);M(36.60,choir((50,53,57,62),1.5,.03),2.0);M(36.62,brass((38,45,50,57),1.3),1.0)
hit(38.0,(29,41,45,48),1.,1.2);M(38.0,choir((53,57,60,65),1.15,.04),1.5);[M(37.2+.4*i,subp(26 if i<2 else 29,.34),.75) for i in range(4)];[M(38.1+i*.13,chime(m),.55,.5*(-1)**i) for i,m in enumerate((89,93,96,91,98,93))]
hit(39.10,(26,38,41),.35,.95);engine(39.2,40.,(26,),.72);swell(39.98,.6,1.);M(39.4,choir((50,53,57),.6,.4),.9)
# ================================================================ EFFECTS
for a_,v_,p_ in((0.,1.25,-.1),(14/60,1.15,.1),(29/60,1.25,-.1)):
    E(a_,smack(1.1),1.9*v_,p_);B_(a_,boom(.5,56),.8*v_);E(a_+.01,lo(smack(.6),700),.7*v_);a_>0 and E(a_-.10,whoosh(.15,320,3600,.62),1.0,p_)
E(.60,cloth(.16),.6,-.3);E(.66,whoosh(.19,200,4200,.85),2.2,-.2);E(51/60,smack(1.4),2.6);B_(51/60,boom(1.2,40),1.8);E(51/60,crack(.3),1.0);t=T(.5);E(.87,lo(nz(.5),300)*np.exp(-t*9)*1.6,1.3);rocks(.88,.6,18,.35);E(1.0,lo(smack(.7),500),.9);E(1.02,cloth(.2),.6,-.3);E(1.16,scrape(.18,.9,300,2600),.5,-.4);E(1.24,krag(.62,.55,54,42,.15,.9,.18,.3,.3),.95,.25)
E(1.86,whoosh(.24,120,900,.7),1.0,.4);foot(2.10,2.6,.3);B_(2.10,boom(.9,36),1.7);X_(2.10,smack(.9),1.1,.3);E(2.11,crack(.3),.8,.2);rocks(2.12,.6,22,.5);E(2.16,creak(.34,.7),.5,.3);E(2.20,krag(.34,.5,58,70,.2,.7,.06,.06,.8),.7,.2);E(2.50,whoosh(.20,120,4200,.90),3.2,.35);B_(2.56,boom(.14,70),.6)
B_(2.70,boom(1.3,34),2.1);E(2.70,crack(.4),1.8);X_(2.70,smack(1.5),2.6);E(2.72,lo(smack(.8),500),1.0);E(2.80,scrape(.12,1.2,200,1800),.8,-.2);B_(2.90,boom(.5,60),1.0);E(2.88,whoosh(.50,300,3800,.22),2.0,-.4)
E(2.94,cloth(.46),.9,-.3);E(3.26,cloth(.16),.5,-.5);B_(206/60,boom(1.,46),1.6);timber(206/60,1.7,48);X_(206/60,smack(1.1),1.6,-.3);put(SND,206/60,crack(.35),.8,-.3);rocks(3.45,.8,26,.5)
timber(3.60,.6,14);E(3.62,whoosh(.26,400,4200,.3),.8,-.3);E(3.70,cloth(.2),.7,-.4);foot(3.84,1.6,-.4);B_(3.84,boom(.45,56),.8);E(3.86,scrape(.40,1.5,240,2600),1.3,-.4);timber(3.95,.4,10);E(4.60,whoosh(.26,110,1500,.7),1.2,.4);foot(4.44,1.3,-.3);B_(4.44,boom(.4,60),.7);E(4.44,whoosh(.46,220,4200,.90),2.2,-.3);B_(4.90,boom(1.1,42),1.5);X_(4.90,smack(1.3),2.3);E(4.90,crack(.35),1.1);roar(4.95,.55,-5,.10,.42,1.05,.35);E(5.16,scrape(.3,.9,200,1500),.6,.4);rocks(5.0,.6,16,.4);foot(5.32,1.5,-.2);B_(5.32,boom(.35,60),.6);E(5.35,cloth(.2),.5,-.2)
for a,v,p,c in((5.7,1.,-.3,0),(6.1,1.12,.1,0),(6.5,1.,-.2,0),(7.0,1.25,.1,1.)):blow(a,v,p,c)
E(6.34,whoosh(.36,140,1900,.5),1.5,.4);roar(6.36,.55,-6,.10,.44,1.05,.3);E(7.0,shing(.5,.6,3000,5200),.45);frac(7.0,1.0,2,.1);E(7.06,hiss(.5,.6),.35,.2);E(7.3,scrape(.3,.7,180,1400),.4,.4)
foot(7.92,1.7,.3);foot(7.95,1.3,.3);B_(7.92,boom(.5,50),.9);roar(7.72,2.0,-1,.04,.70,1.,.25);E(7.9,whoosh(.42,110,1500,.85),1.6,.3);B_(8.30,boom(1.9,32),2.0);E(8.30,crack(.6),1.7);X_(8.30,smack(1.4),2.4);put(SND,8.30,crack(.6),.7);B_(8.40,boom(1.,46),1.);E(8.32,rumble(1.,1.2),.8);rocks(8.32,1.1,46,.7);E(8.70,scrape(.3,1.,180,1600),.7,.4);X_(9.10,glass_(.9,60,1.3),1.5,.2,.6);E(9.10,crack(.2),.6,.2)
E(9.6,hiss(.6,.6),.32,.15);[E(9.62+.5*i,lo(hum(.46,.8),500),.4) for i in range(3)];E(10.2,krag(.4,.5,60,66,.3,.8,.08,.15),.45,.2);E(10.72,cloth(.16),.6,-.3);blow(11.20,1.3,.1,1.4);frac(11.20,1.1,0,.1);E(11.22,hiss(.35,.7),.5,.3);[E(11.3+.07*i,shell(.6,.2),.5,r.uniform(-.5,.5)) for i in range(4)]
blow(11.8,.72,-.25,.15);blow(12.3,1.1,.1,.5);[foot(a,1.6,.3) for a in(12.53,12.72)];B_(12.70,boom(.8,44),1.1);E(12.45,scrape(.3,1.,200,1700),.6,.3);E(12.0,glass_(1.,16,.5),.45,.2)
E(13.0,scrape(.32,1.,500,3600),.6,-.3);E(13.40,whoosh(.44,120,2400,.55),2.7,.2);roar(13.42,.6,-6,.10,.44,1.,.2);E(13.66,cloth(.24),.6,-.2);E(14.04,breath(.3,1.,1),.4,-.2);blow(14.6,1.15,-.1,.9);blow(15.1,1.2,.1,1.);None
for i,a in enumerate((15.7,16.1,16.5,16.9)):blow(a,1.05,.3*(-1)**i,.45);E(a+.12,hiss(.24,.7),.45,.3*(-1)**i)
E(17.06,whoosh(.34,140,1700,.5),1.6,-.3);E(17.46,whoosh(.32,140,1700,.55),1.5,.4);E(17.42,creak(.5,.9),.45);roar(17.50,2.5,-3,.05,.62,1.05,.1)
E(17.99,crack(.12),.9);E(18.0,smack(.9),1.2,.1);E(18.02,creak(.7,.9),.55,.1);roar(18.40,.5,-8,.06,.62,.95,.3);E(18.46,whoosh(.4,160,1500,.5),.9);E(19.0,cloth(.4,1.),.6,-.2);E(18.62,creak(.8,.9,18,38,(260,540,980,1700)),1.7,.15);E(18.78,grind(.34,200,1500,.8),.8,.2);[E(a,cloth(.14),.55,-.2) for a in(18.56,18.74,18.92)];E(18.60,creak(.4,.7),.4,.1);E(19.42,whoosh(.2,300,3600,.7),1.3);B_(19.60,boom(.9,46),1.2);X_(19.60,smack(1.3),1.9);frac(19.60,1.4,-2,.1);E(19.60,shell(1.3),1.8,.1);rocks(19.62,.7,26,.7);E(20.0,plate(.8),.4,.3)
M(20.05,war(.9,44),.8);E(20.08,scrape(.26,1.1,180,1700),.8,.3);foot(20.14,1.6,.4);E(20.12,plate(1.),.6,.3);B_(20.14,boom(.8,48),1.1);E(20.14,crack(.2),.7)
UP=(20.7,21.1,21.5,21.9,22.3,22.8,23.3,23.8,24.4,24.8)   # ten blows, each one lower, heavier and more broken than the last
for i,a in enumerate(UP):
    u=i/(len(UP)-1);blow(a,1.05+.45*u+(.15 if a==23.3 else 0),.12*(-1)**i,.5+.7*u);B_(a+.01,boom(.55+.4*u,46-10*u),.55+.75*u);frac(a+.004,.55+.95*u,3-5*u,.15*(-1)**i);put(SND,a,smack(),.35+.5*u)
    if a>22.6:E(a+.03,scrape(.26,1.1,260,2600),.8,.4);E(a+.05,shell(.5,.3),.45,-.3)
E(22.6,scrape(2.35,.55,260,2400),.55,.4)   # his boots never stop ploughing
roar(25.00,1.9,6,.05,.62,1.1,.25,2.2);roar(25.86,.6,7,.10,.36,1.15,.3,2.2);E(25.7,scrape(.28,.9,200,1700),.45,.3);E(25.98,plate(1.2),.8,.2);B_(26.0,boom(.4,60),.6);E(26.40,whoosh(.24,200,3600,.75),1.4,-.2);B_(26.60,boom(1.5,36),1.8);X_(26.60,smack(1.5),2.4);frac(26.60,1.7,-3,.15);E(26.60,crack(.5),1.4);E(26.61,shell(1.4),1.4,.2);rocks(26.62,.8,34,.7);[E(27.08+.08*i,hiss(.5,1.),.6,.4*(-1)**i) for i in range(3)]
E(27.8,lo(plate(1.),900),.3,.4);B_(27.82,boom(.6,46),.8);E(28.28,cloth(.3),.5,-.2)
for i,a in enumerate((28.7,29.1,29.5)):blow(a,1.45+.12*i,0,1.1+.25*i);B_(a,boom(.95,36-2*i),1.25+.15*i);frac(a+.004,1.5+.2*i,-2-i,.1);put(SND,a,smack(),.8+.1*i);timber(a+.04,.35,6)
E(30.1,whoosh(.8,120,1200,.5),.9,.2);None;[E(30.6+.17*i,plate(.7),.42,r.uniform(-.4,.6)) for i in range(7)];rocks(30.7,.9,22,.45);E(31.28,breath(.24,1.,1),.5,-.2);B_(31.50,boom(1.2,38),1.6);X_(31.50,smack(1.4),2.3);frac(31.50,1.6,-4,.2);E(31.50,whoosh(.4,160,2400,.2),1.4,.2);E(31.52,shell(1.),1.,.2);rocks(31.6,.8,24,.5);foot(31.84,1.7,.4);foot(32.02,1.7,.45)
E(32.4,creak(.4,.5),.25,-.2);E(33.15,noiseup(1.4,.55,1.7,500,4200),.8,-.15);E(33.2,hiss(1.0,.8),.5,-.3);[E(33.58+.13*i,zap(.08,.5,110),.35,.3) for i in range(4)];E(33.95,whoosh(.62,90,1600,.80),1.3,.3);roar(34.16,3.8,-2,.04,.70,1.0,.25)
E(34.40,whoosh(.26,260,5600,.55),2.8,-.2);E(34.72,cloth(.24),.5,-.4);[E(35.0+.17*i,chime(m),.22,.5*(-1)**i) for i,m in enumerate((93,98,96))];E(35.62,noiseup(.56,.8,2.2,500,6000),1.0);E(35.70,creak(.36,.6),.35,-.2);E(35.84,whoosh(.34,140,3200,.85),1.6)
B_(36.60,boom(2.6,28),2.4);B_(36.60,boom(1.,54),1.3);E(36.60,crack(.8),2.1);X_(36.60,smack(1.7),2.7);frac(36.60,2.2,-3,0.);frac(36.63,1.4,2,-.4);put(SND,36.60,crack(.8),1.2);E(36.61,shell(1.6,.6),1.6);[E(36.61+.018*i,plate(1.2),.7,r.uniform(-.8,.8)) for i in range(16)];rocks(36.62,.9,80,1.);timber(36.64,.8,20);roar(36.66,3.2,0,.04,.70,.9,.1);roar(36.70,4.0,1,.05,1.60,1.05,.0,2.4,'roar_long');E(36.95,whoosh(1.0,180,5200,.88),2.0,.1);E(36.66,whoosh(.9,220,3800,.3),1.6);E(36.62,rumble(1.3,1.5),1.);E(37.35,whoosh(.35,300,2600,.4),.7)
B_(38.0,boom(1.2,40),1.4);X_(38.0,glass_(1.1,170,1.8),2.3,0.,.55);E(38.0,crack(.4),1.3);E(38.02,glass_(.9,60,1.1),1.,-.5);E(38.1,wind(1.0,1.),1.);E(38.5,glass_(.5,36,.6),.7,.5)
B_(39.10,boom(.7,46),1.3);E(39.10,crack(.25),.9);foot(39.10,1.7);timber(39.12,.35,6);E(39.14,glass_(.4,16,.4),.5,-.2);E(39.30,hiss(.4,1.),.6,-.2);E(39.36,cloth(.18),.6);B_(39.46,boom(.4,54),1.1);foot(39.48,1.5,-.1);foot(39.66,1.3);E(39.46,whoosh(.34,260,5200,.80),2.3);E(39.70,cloth(.12),.6);E(39.74,crack(.10),.7);E(39.62,noiseup(.38,.9,1.8,900,7000),1.0);X_(39.95,crack(.05),.6,0.,.2)
# every step that is really on the screen: Krag heavy, Brant light. Swings of both bodies in between
for a,w_,L_ in json.load(open('steps.json')):
    if 36.1<a<36.7:continue
    foot(a,1.25 if w_=='K' else .42,.35 if w_=='K' else -.25)
    if w_=='K':B_(a,boom(.35,58),.42);E(a+.01,creak(.12,.35),.18,.3)
E(13.90,cloth(.2),.4,.3);E(27.78,cloth(.18),.45,-.3);E(28.04,cloth(.16),.4,-.3);E(30.12,cloth(.2),.5,-.3);E(35.9,cloth(.24),.45,-.2);E(36.70,whoosh(.5,200,5200,.25),1.6);E(38.72,wind(.38,.8),.8,-.1)
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N].copy();SEG=json.load(open('segments.json'))
rv=np.zeros(N)
for s in SEG:
    if s['who']!='N':rv[int((s['s']-.03)*SR):int((s['e']+.03)*SR)]=1
rv=np.convolve(rv,np.hanning(480)/np.hanning(480).sum(),'same');ir=np.random.RandomState(9).normal(size=int(.22*SR))*np.exp(-T(.22)*22);ir[:int(.012*SR)]=0;R0=vo*rv   # a big hall, but only a short slap, so no tail reaches the silence
rw=lo(hi(fftconvolve(R0,ir)[:N],250),3400);k_=(R0**2).sum();rw*=.20*np.sqrt(k_/max(1e-9,(rw**2).sum())) if k_>0 else 0
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*1.5;hall=np.stack([fftconvolve(SND[:,c],np.random.RandomState(13+c).normal(size=int(1.25*SR))*np.exp(-T(1.25)*4.2)*np.minimum(1,T(1.25)/.018),'full')[:N+PADN] for c in(0,1)],1);hall=np.stack([lo(hi(hall[:,c],220),6200) for c in(0,1)],1);wet=wet+hall*.20*rm(SND[:N])/rm(hall[:N])*1.35   # bright, airy, short enough to stay clear
a34=int(36.6*SR);wet[a34:a34+int(.3*SR)]*=np.linspace(0,1,int(.3*SR))[:,None]**.5
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));MG=np.interp(np.arange(N)/SR,(0,9.45,9.6,11.05,11.2,15.,17.8,20.2,24.,28.,32.,34.6,34.8,36.2,36.59,36.6,38.,39.,40.),(1.,.95,.50,.50,.92,.95,1.0,1.0,1.05,1.2,1.34,1.30,.80,.95,.95,1.75,1.5,1.05,1.1));mus=mus*MG[:,None];mus=mus*(.120/rm(mus));k=.098/rm(fx);fx=fx*k;low=low*k;wet=wet*k
DK=10**(-3.5/20);tg=np.zeros(N,bool)
for s in SEG:tg[int(max(0,s['s'])*SR):int(s['e']*SR)]=1
AT,RL=int(.025*SR),int(.180*SR);idx=np.arange(N);nx=np.full(N,10**9);on=np.flatnonzero(tg);j=np.searchsorted(on,idx);nx[j<len(on)]=on[j[j<len(on)]]-idx[j<len(on)];pv=np.where(j>0,idx-on[np.maximum(j-1,0)],10**9)
g_=np.maximum(np.clip(1-nx/AT,0,1),np.clip(1-pv/RL,0,1));g_[tg]=1;duck=10**(-3.5*g_/20)   # exactly -3.5 dB, 25 ms in, 180 ms out
v_=vo*(.125/rm(vo[np.abs(vo)>.01]));q_=.125/rm(vo[np.abs(vo)>.01]);pres=np.tanh((v_+bp(v_,2200,5400)*.35)*1.5)/1.35+rw*q_
bed=mus*duck[:,None]*.95+low*duck[:,None]*.72+fx*(1-.36*g_)[:,None]*.80+wet*duck[:,None]
VG=1.30;g=np.ones(N)*VG;extra=np.ones(N)
for s in SEG:   # every word has to sit clearly on top
    a,b=int(s['s']*SR),int(s['e']*SR);d=20*np.log10(rm(pres[a:b])*VG/rm(bed[a:b].mean(1)));need=np.clip(10.5+{'stores':7.}.get(s['name'],0)-d,0,14);g[max(0,a-2400):b+2400]=VG*10**(min(need,3.)/20);q=max(0,need-3.);extra[max(0,a-1200):b+2400]=10**(-q/20);print(f"{s['name']}:{d:.1f}+{need:.1f}",end='  ')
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
np.savez_compressed('stems.npz',duck=duck[::480].astype(np.float32));y=np.frombuffer(wave.open('mix.wav').readframes(-1),'<i2').reshape(-1,2);print(f'\n{I} LUFS, true peak {P} dB, gain {gain:.2f}, silence peak {abs(y[int(36.2*SR):int(36.6*SR)]).max()}, passes {it+1}')
