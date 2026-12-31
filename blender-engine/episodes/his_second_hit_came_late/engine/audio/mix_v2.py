# HIS SECOND HIT CAME LATE: original 150 bpm score and every effect, all synthesised here, locked to the picture.
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path[:0]=[HERE,os.path.dirname(HERE)]
import numpy as np,json,wave,subprocess,scipy.ndimage as nd
from scipy.signal import fftconvolve
exec(open('synth.py',encoding='utf-8').read())   # the studio's own drums, brass, strings, stone, steel (no samples)
from fps import SILENCE as MUTE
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
SND=np.zeros((N+PADN,2))   # send to the open: the heaviest hits ring out over the bay
def X_(t,x,g=1.,p=0.,w=.5):E(t,x,g,p);put(SND,t,x,g*w,p)
def smack(v=1.):t=T(.18);return (bp(nz(.18),700,4200)*np.exp(-t*46)*1.1+lo(nz(.18),420)*np.exp(-t*24)*1.2+sw(120*np.exp(-t*24)+58)*np.exp(-t*17)*.9)*np.minimum(1,t/.0008)*v   # knuckles on a hide of rubber and shell
def glass_(d,n,v=1.):   # a pane going: one hard break, then pieces that ring at random pitches
    x=np.zeros(int((d+.6)*SR));t=T(.12);x[:len(t)]+=hi(nz(.12),3000)*np.exp(-t*40)*1.2
    for _ in range(n):t=T(.34);f=r.uniform(1900,7600);i=int(r.random()**1.8*d*SR);x[i:i+len(t)]+=(np.sin(tau*f*t)+.5*np.sin(tau*f*1.53*t))*np.exp(-t*r.uniform(14,34))*r.uniform(.05,.22)
    return x*v
def hiss(d,v=1.):t=T(d);return hi(bp(nz(d),1500,8000),1800)*env(t,d,.01,d*.6)*np.exp(-t*2.6/d)*.8*v
def timber(t0,v=1.,n=22):
    E(t0,crack(.35),1.2*v)
    for _ in range(n):t=T(.10);f=r.uniform(260,1500);E(t0+.7*r.random()**1.9,(np.sin(tau*f*t)*np.exp(-t*55)+bp(nz(.10),f,f*4)*np.exp(-t*70))*np.minimum(1,t/.0006),v*r.uniform(.15,.7),r.uniform(-.8,.8))
# ---------------- the sounds of this film
def snap_(v=1.):   # flint on brass: a hard, bright click
    t=T(.12);return (hi(nz(.12),3200)*np.exp(-t*160)*1.2+sum(np.sin(tau*f*t+i)*np.exp(-t*(60+16*i)) for i,f in enumerate((2130,3340,4870)))*.30+bp(nz(.12),900,2600)*np.exp(-t*90)*.7)*np.minimum(1,t/.0005)*v
def bang(t0,v=1.,p=0.,d=.9):   # dry air going off: crack, thump, rolling tail
    t=T(d);E(t0-.018,snap_(1.),.9*v,p);X_(t0,np.tanh((hi(nz(d),1600)*np.exp(-t*42)*1.3+bp(nz(d),260,1900)*np.exp(-t*15)*1.5+lo(nz(d),320)*np.exp(-t*8)*1.9)*1.4)*np.minimum(1,(d-t)/.05),1.35*v,p,.5);B_(t0,boom(1.15,44),1.35*v);E(t0+.03,whoosh(.42,240,2600,.22),.75*v,p-.2)
def link(v=1.):   # one steel link striking another
    t=T(.16);f=r.uniform(900,2600);return (sum(np.sin(tau*f*k*t+i)*np.exp(-t*(34+14*i)) for i,k in enumerate((1.,1.72,2.63)))*.34+hi(nz(.16),3000)*np.exp(-t*120)*.45+bp(nz(.16),500,1700)*np.exp(-t*70)*.4)*np.minimum(1,t/.0006)*v
def rattle(t0,d,n,v=1.,p=0.,w=0.,up=1.):   # a run of links. w: how much it moves across the stereo field
    for i in range(n):u=(i+r.random()*.7)/n;E(t0+d*u**up,link(r.uniform(.35,1.)),.55*v,np.clip(p+w*u+r.uniform(-.15,.15),-1,1))
def splash(t0,d=1.6,v=1.,p=0.):   # a body of water breaking open
    t=T(d);x=hi(nz(d),1400)*np.exp(-t*3.4/d*1.6)*np.minimum(1,t/.012)*.9+bp(nz(d),350,2200)*np.exp(-t*4.2)*1.4+lo(nz(d),300)*np.exp(-t*6)*1.6;X_(t0,x*np.minimum(1,(d-t)/.2),v,p,.35)
    for _ in range(int(26*d)):tt=T(.07);f=r.uniform(700,3600);E(t0+.08+(d-.1)*r.random()**1.4,(np.sin(tau*f*tt*(1+tt*4))*np.exp(-tt*60)+hi(nz(.07),4000)*np.exp(-tt*120)*.4),.22*v*r.random(),r.uniform(-.8,.8))
def bloop(f=420,v=1.,d=.11):t=T(d);return np.sin(tau*(f*t+f*3.2*t*t))*np.sin(np.pi*np.minimum(1,t/d))**1.2*v   # one bubble
def bubbles(t0,d,n,v=1.,lo_=260,hi_=1100,p=0.):
    for _ in range(n):E(t0+d*r.random()**1.2,bloop(r.uniform(lo_,hi_),1.,r.uniform(.035,.085)),v*r.uniform(.06,.30),np.clip(p+r.uniform(-.6,.6),-1,1))
def under(d,v=1.,a=.1,rel=.3):t=T(d);w=np.interp(t,np.arange(0,d+.6,.25),.6+.6*r.random(len(np.arange(0,d+.6,.25))));return (lo(nz(d),160)*2.0*w+bp(nz(d),160,620)*.55*w+bp(nz(d),620,1500)*.10)*env(t,d,a,rel)*v   # the hush of being under water
def surge(d,v=1.,pk=.3):t=T(d);e=np.interp(t/d,[0,pk,1],[0,1,0])**1.3;return (lo(nz(d),380)*2.2+bp(nz(d),380,1500)*.9+bp(nz(d),1500,4200)*.25)*e*v   # a body driving through water
def thud(t0,v=1.,p=0.,f=52):B_(t0,boom(.9,f),1.2*v);E(t0,lo(smack(1.2),1500,3),1.7*v,p);E(t0+.01,surge(.36,.8,.12),1.0*v,p)
def jetn(d,v=1.):t=T(d);c=np.repeat(r.random(int(d*180)+2)**4,SR//180+1)[:len(t)];return (bp(nz(d),220,1500)*.9+hi(nz(d),1500)*(.25+c)*.8+lo(nz(d),220)*1.3)*env(t,d,.012,.12)*v
def geyserr(d,v=1.):t=T(d);w=np.interp(t,np.arange(0,d+.4,.08),.7+.5*r.random(len(np.arange(0,d+.4,.08))));return (lo(nz(d),200)*2.4+bp(nz(d),200,1400)*1.2*w+hi(nz(d),1400)*.75*w)*env(t,d,.03,1.1)*np.exp(-t*.9/d)*v
# ---------------- the sounds of this film
def fistair(v=1.,d=.22):t=T(d);u=t/d;return (bp(nz(d),900,5200)*np.exp(-((u-.6)/.16)**2)+bp(nz(d),240,900)*np.exp(-((u-.55)/.22)**2)*.7)*np.minimum(1,(d-t)/.02)*v
def peel(d=.34,v=1.):   # the shadow letting go of the floor: a pitch that drops while wet ink tears
    t=T(d);u=t/d;f=np.interp(u,[0,.35,1],[420,190,52]);x=np.tanh(sw(f)*1.8)*.55+np.tanh(sw(f*1.51)*1.5)*.22;return (x*np.minimum(1,t/.02)+lo(tear(d,1.),2600)*.9*u+bp(nz(d),120,520)*u**2*.9)*np.minimum(1,(d-t)/.03)*v
def inkhit(t0,v=1.,p=0.,f=40):   # it lands: a sub punch with a dark, wet edge
    B_(t0,boom(1.1,f),1.45*v);X_(t0,smack(1.5),2.1*v,p,.4);E(t0,lo(crack(.3),2400),1.0*v,p);E(t0+.01,peel(.26,.5),.8*v,p)
def rib_(t0,v=1.,p=0.):X_(t0,smack(1.5),2.1*v,p,.35);B_(t0,boom(.7,52),1.25*v);E(t0,cloth(.16,1.3),.9*v,p);E(t0,crack(.14),.55*v,p)
def squeak(d=.12,v=1.,f=1500):t=T(d);return sw(f*(1+.35*t/d+.04*np.sin(tau*70*t)))*(.5+.5*lo(np.repeat(r.random(int(d*300)+2),SR//300+1)[:len(t)],600))*env(t,d,.006,.03)*.30*v+hi(nz(d),3500)*env(t,d,.01,.05)*.12*v   # rubber sole
def screech(d=.7,v=1.):t=T(d);k=lo(np.repeat(r.random(int(d*150)+2),SR//150+1)[:len(t)],260);f=1250*(1+.10*np.interp(t,np.arange(0,d+.2,.05),r.random(len(np.arange(0,d+.2,.05))))-.25*t/d);return (sw(f)*.16*k+bp(nz(d),700,3800)*(.3+k)*.55+bp(nz(d),160,600)*.4)*env(t,d,.03,.18)*v
def tick_(v=1.):t=T(.14);return (np.sin(tau*(260*t+900*t*t))*np.exp(-t*34)*.6-lo(nz(.14),700)*np.exp(-t*50)*.5+hi(nz(.14),5000)*np.exp(-t*260)*.5)*v   # the air sucked out for a moment
def tunnel(d,v=1.):t=T(d);w=np.interp(t,np.arange(0,d+.8,.4),.7+.5*r.random(len(np.arange(0,d+.8,.4))));return (lo(nz(d),140)*1.7*w+bp(nz(d),140,420)*.35*w+bp(nz(d),900,1500)*.025)*env(t,d,.25,.5)*v
def drip(v=1.):t=T(.22);f=r.uniform(900,1600);return np.sin(tau*(f*t+f*1.8*t*t))*np.exp(-t*26)*.5*v
def goldring(v=1.):t=T(2.6);return sum(np.sin(tau*f*t+i*.7)*np.exp(-t*(1.1+.5*i))/(1+.5*i) for i,f in enumerate((587.3,880.,1174.7,1760.,2349.3)))*np.minimum(1,t/.003)*.20*v
def birds(t0,v=1.,n=20):
    for i in range(n):E(t0+.05*i*r.uniform(.6,1.3),bp(nz(.05),900,3600)*np.hanning(int(.05*SR))*r.uniform(.3,.8),v,np.clip(-.6+.06*i+r.uniform(-.2,.2),-1,1))

# ---------------- the choreography clock -> the film clock (pace.py)
import sys as _s;_s.path.insert(0,'..')
from pace import F as F_,HIT as _H
_TC=sorted([h[0] for h in _H]+[1.607,34.6,34.78,35.06,35.24,35.46,35.8,24.88]);_AN=sorted([0.,8.2,10.8,14.3,19.05,26.2,30.4,33.0,34.2,42.]+[t for t in _TC if t not in(36.18,36.57,7.76,6.84)]);_AF=[F_(a) for a in _AN]
def FM_(t):return float(np.interp(t,_AN,_AF))                       # music: even beats between the hits
def FX_(t,d):
    for c in _TC:
        if c-.0015<=t<=c+.0125:return F_(c)+(t-c)                      # everything that belongs to a contact stays on it
    for c in _TC:
        if c-.45<t<c<t+d+.06:return F_(c)-(c-t)                       # a whoosh or a grunt that leads into a hit still ends there
    return F_(t)
_raw=[0];_M0,_E0,_X0,_B0=M,E,X_,B_
def _mu(f):return lambda t,x,*a,**k:f(t if _raw[0] else FM_(t),x,*a,**k)
def _ef(f):return lambda t,x,*a,**k:f(t if _raw[0] else FX_(t,len(x)/SR),x,*a,**k)
M,E,X_,B_=_mu(_M0),_ef(_E0),_ef(_X0),_ef(_B0)
def RAW(f,*a,**k):
    _raw[0]+=1
    try:return f(*a,**k)
    finally:_raw[0]-=1
_en,_hi,_sw,_fo,_ro,_bi,_ti,_ri,_in,_th=engine,hit,swell,foot,rocks,birds,timber,rib_,inkhit,None
def engine(a,b,*r_,**k):RAW(_en,FM_(a),FM_(b),*r_,**k)
def hit(t,*r_,**k):RAW(_hi,F_(t),*r_,**k)
def swell(t,*r_,**k):RAW(_sw,F_(t),*r_,**k)
def foot(t,*r_,**k):RAW(_fo,F_(t),*r_,**k)
def rocks(t,*r_,**k):RAW(_ro,F_(t)+(.10 if any(0<=t-c<.05 for c in _TC) else 0.),*r_,**k)   # the pieces fly when the freeze lets go
def birds(t,*r_,**k):RAW(_bi,F_(t),*r_,**k)
def timber(t,*r_,**k):RAW(_ti,F_(t),*r_,**k)
def rib_(t,*r_,**k):RAW(_ri,F_(t),*r_,**k)
def inkhit(t,*r_,**k):RAW(_in,F_(t),*r_,**k)
_lo,_st,_ch,_tu,_wi=low_,strs,choir,tunnel,wind
def _long(d):return d*1.16 if d>.8 else d
def low_(m_,d,*r_,**k):return _lo(m_,_long(d),*r_,**k)
def strs(m_,d,*r_,**k):return _st(m_,_long(d),*r_,**k)
def choir(m_,d,*r_,**k):return _ch(m_,_long(d),*r_,**k)
def tunnel(d,*r_,**k):return _tu(_long(d),*r_,**k)
def wind(d,*r_,**k):return _wi(_long(d),*r_,**k)
# ================================================================ SCORE, version 2 picture. E minor, 150 bpm
hit(0,(28,35,40),.5,1.0);engine(0,1.0,(28,31),.80);[M(a,snare(.35+.12*i),.55) for i,a in enumerate((.70,.80,.90))]
swell(1.23,.24,1.0);hit(1.25,(28,40,43,47),.6,1.3);M(1.29,choir((52,55,59),.55,.03),.7)
# he counts it out: the beat steps back, one low chord, a pulse, two bells for two fingers
M(1.70,low_((40,43,47),2.0,.15),1.25);[M(1.9+.4*i,subp(28,.34),.85) for i in range(4)];[M(2.1+.4*i,rim(),.40,.4*(-1)**i) for i in range(3)];M(2.30,strs((59,66),1.4,.3),1.5)
[M(a,heart(1.),.95) for a in(2.86,3.25)];M(2.80,strs((58,59),.85,.2),1.3);swell(3.63,.40,1.0)
hit(3.65,(28,35,40),.4,.95);engine(3.65,5.0,(28,31),.82);swell(4.33,.30,.8);hit(4.35,(33,40,45,52),.5,1.25);M(4.35,brass((45,52,57),.34),.9)
engine(5.0,6.45,(28,31,33),.92);swell(5.33,.22,.6);M(5.35,brass((40,47,52),.30),.95);swell(5.93,.22,.6);M(5.95,brass((43,50,55),.32),1.1)
engine(6.45,7.05,(33,35),1.);[M(6.45+.1*i,snare(.25+.5*i/6),.72) for i in range(7)];M(6.86,choir((52,55,58,64),.40,.10),1.2);swell(7.23,.38,1.1)
hit(7.25,(24,36,43,48),.8,1.6);[M(7.45+.1*i,taiko(1.,(60,52,70)[i%3]),.7) for i in range(3)];hit(7.76,(31,38,43),.5,1.15);engine(7.8,10.6,(31,29),.88)
# ================================================================ EFFECTS, version 2 picture, 0 to 8.2 s
E(0,wind(7.6,.7),.75,.2)
# the slip: a fist goes over his head, cloth, sole, breath, the load for the left hook
E(0,fistair(1.25,.26),2.4,-.1);E(.02,whoosh(.34,240,2600,.35),1.1,.3);E(.06,cloth(.24,1.3),1.0,.25);E(.17,squeak(.12,1.1,1450),.8,.2);foot(.20,1.0,.2);E(.33,cloth(.20,1.1),.8,-.3);E(.50,breath(.22,1.0,0),.8,.3);E(.55,cloth(.16,1.1),.8,.2);foot(.60,1.,.1);foot(.76,.9,-.35);E(.86,cloth(.20,1.3),1.0,.2);E(.93,fistair(1.0,.24),1.6,.1);foot(.98,1.1,.1);E(1.05,cloth(.14,1.2),.8,0)
# the shadow stands up and hits
E(1.00,peel(.28,1.25),1.9,-.35);E(1.09,whoosh(.17,240,1700,.85),1.6,-.2);inkhit(1.25,1.45,.05,38);X_(1.25,crack(.35),1.1,.05,.4);rocks(1.27,.6,18,.35);E(1.27,breath(.24,1.4,1),1.1,.2);E(1.30,cloth(.26,1.4),1.1,.2);E(1.48,peel(.28,.5)[::-1].copy(),.6,-.3)
E(1.36,whoosh(.20,300,1400,.4),.8,.2);foot(1.607,1.9,.2);E(1.62,screech(.26,1.1),1.15,.3);X_(1.685,lo(smack(.8),1500),1.2,.15,.2);rocks(1.62,.3,10,.25);E(1.60,cloth(.20,1.4),1.0,.2);E(1.74,breath(.30,.9,0),.8,.2)
# he strolls in
[foot(a,.95,p) for a,p in((2.155,-.3),(2.50,-.1))];[E(a,link(.45),.5,-.25) for a in(1.94,2.17,2.51)];E(2.10,cloth(.2,.8),.55,-.3);E(2.36,cloth(.14,1.),.7,.1);E(2.42,snap_(.55),.7,.1);M(2.42,chime(76,.6),.35);M(2.54,chime(83,.6),.35)
# from above: only his shadow swings, twice
for a,p in((2.98,.1),):E(a-.10,fistair(.6,.16),.8,p);E(a-.03,peel(.18,.8),1.2,p);X_(a,lo(smack(.7),900),1.1,p,.4)
E(3.25,tick_(1.),1.5,0);E(3.33,cloth(.08,.7),.4,.2);E(3.44,breath(.2,.9,0),.6)
# the sprint, the slide under the jab, the rib shot
[foot(a,1.3,p) for a,p in((3.70,.5),(3.96,.35))];E(3.66,whoosh(.42,220,2600,.75),1.4,.3);E(3.92,fistair(1.05,.18),1.7,-.1);E(4.02,screech(.16,1.),1.2,.15);foot(4.11,1.4,.05);E(4.16,squeak(.10,1.,1600),.8,.1);E(4.21,fistair(1.,.17),1.7,0)
rib_(4.35,1.45,-.1);X_(4.35,crack(.26),1.2,-.1,.4);B_(4.35,boom(1.1,42),1.1);E(4.37,breath(.42,1.7,1),1.6,-.35);E(4.38,cloth(.24,1.4),1.2,-.3);[foot(a,1.2,-.45) for a in(4.52,4.69,4.82)];E(4.51,screech(.20,.7),.7,-.4);foot(4.84,.8,.3)
# down onto the guard
foot(5.08,1.1,-.1);E(5.10,cloth(.2,1.2),.9,.1);E(5.21,fistair(1.25,.19),2.0,.1);X_(5.35,smack(1.45),2.1,.05,.4);E(5.35,crack(.18),1.1);B_(5.35,boom(.8,54),1.0);E(5.37,screech(.34,1.3),1.7,.2);foot(5.30,1.2,-.1);E(5.38,breath(.18,1.1,1),.8)
# the one he does not see
E(5.76,peel(.22,1.1),1.8,-.1);E(5.84,cloth(.12,1.1),.8,-.4);E(5.93,snap_(.5),.7,-.4);E(5.86,whoosh(.12,260,1700,.85),1.4,.1);inkhit(5.95,1.35,.25,42);E(5.96,crack(.24),1.0,.25);E(5.97,breath(.28,1.6,1),1.3,.3);rocks(5.97,.5,18,.45);E(6.02,screech(.28,.9),1.0,.35);E(6.12,peel(.22,.5)[::-1].copy(),.5,0);foot(6.18,1.1,.3);X_(6.33,lo(smack(.9),1500),1.3,.3,.25);rocks(6.33,.3,8,.3)
# two black shapes and a third
foot(6.49,1.2,.2);E(6.52,cloth(.26,1.3),1.0,.25);foot(6.66,1.0,.3);E(6.70,fistair(1.5,.24),2.3,.2);X_(6.84,lo(smack(1.0),900),1.1,-.1,.6);B_(6.84,boom(.9,46),1.0);foot(6.84,1.5,.1);rocks(6.86,.4,16,.4);E(6.84,peel(.28,1.6),2.4,.3);B_(6.86,rumble(.40,1.4),1.3)
E(7.06,whoosh(.20,170,1300,.88),2.4);inkhit(7.25,2.0,.1,30);X_(7.25,crack(.60),2.0,.1,.7);X_(7.25,smack(1.7),2.0,.1,.4);B_(7.25,boom(2.0,28),2.0);rocks(7.27,1.0,64,1.0);E(7.28,whoosh(.44,300,4400,.32),2.6,.6);E(7.28,breath(.24,1.6,1),1.0,.3);birds(7.36,.6)
# the door: it rattles, it goes, he goes over our heads
E(7.60,wind(.2,.35),.3);E(7.62,whoosh(.16,140,900,.92),1.3);E(7.69,link(.5),.6);E(7.72,link(.7),.7)
X_(7.76,glass_(.9,90,1.7),2.1,-.1,.7);X_(7.76,smack(1.6),2.0,-.1,.8);B_(7.76,boom(1.2,46),1.6);X_(7.76,plate(1.1) if 'plate' in globals() else crack(.4),1.0,0,.8);timber(7.77,.9,20);E(7.80,whoosh(.42,260,3600,.62),2.0,.2);E(8.00,cloth(.2,1.4),1.1,.3)
# ================================================================ THE LATE HIT, 31.8 to 38.4 s: the climb, silence, a dry slap, nothing, then the black flash
def zap(d,v=1.,rate=70,f=0.):   # tearing electricity: a torn buzz that switches on and off, never a tone
    t=T(d);n=int(d*rate)+3;g=np.repeat((r.random(n)>.42)*r.uniform(.4,1.,n),SR//rate+1)[:len(t)];g=lo(g,1800);fq=np.repeat(r.uniform(55,140,n),SR//rate+1)[:len(t)]*(1+f*t/d)
    x=np.tanh(saw(fq)*3.)*.5+bp(nz(d),1200,7500)*.9+(r.random(len(t))<260/SR)*r.normal(size=len(t))*3.;return hi(np.tanh(x*g*1.6),160)*env(t,d,.002,.05)*.62*v
def thunder(t0,v=1.):   # low, wide, and it takes its time to leave
    B_(t0,boom(2.2,27),2.3*v);B_(t0+.01,rumble(1.1,1.5),1.3*v);X_(t0,crack(.8),2.1*v,-.1,.6);X_(t0,smack(1.8),2.0*v,.1,.4);E(t0,lo(tear(.5,1.4),3600),1.5*v)
M(31.8,strs((52,59,60),1.5,1.0),1.2);[M(a,heart(1.05),.95) for a in(31.9,32.55)]
# he breathes out: everything else steps back for it
M(33.0,low_((28,35),1.2,.5),.95);M(33.08,strs((52,53,59),1.10,.40),2.7);M(33.72,heart(.95),1.5);M(34.02,heart(1.),1.5);   # nearly nothing, but never a hole: one held note and his heart, until the real silence
E(33.10,breath(.36,1.5,1),2.0,.05);E(33.24,cloth(.22,.7),.55,.1);M(33.30,heart(.8),.7)
# four fingers, one after the other, then the squeeze
[E(33.49+.045*k,bp(nz(.05),500,2600)*np.exp(-T(.05)*70),1.5+.25*k,.05) for k in range(4)];E(33.64,bp(nz(.14),220,1300)*np.hanning(int(.14*SR))*(.5+.5*np.sin(tau*46*T(.14))),2.4,.05);B_(33.69,boom(.35,48),.55);E(33.62,zap(.16,.7,45),.55,.1)
# heel, hip, cloth, air
E(33.83,screech(.14,.9),1.2,.3);foot(33.85,.9,.3);E(33.90,cloth(.20,1.2),1.0,.1);E(33.93,whoosh(.27,160,2200,.92),2.0,0);M(33.80,choir((52,53,59),.40,.3),.9)
X_(34.60,smack(1.5),2.9,.05,.02);X_(34.60,crack(.16),1.0,.05,.02);B_(34.60,boom(.30,62),1.0);E(34.60,cloth(.10,1.),.6)   # knuckles on a jaw, dry. That is all. For a moment
E(34.665,tick_(1.1)[::-1].copy()[-int(.11*SR):],.9)   # the air goes out
thunder(34.78,2.1);E(34.78,zap(.80,1.6),2.2,-.2);E(34.80,zap(.70,1.3,55),1.2,.4);rocks(34.80,.8,24,.6);M(34.78,brass((28,29,35,41),.60,1500,.005),1.5);M(34.78,choir((40,46,52),1.5,.02),1.4)
# his eyes: the noise steps back, two heartbeats and a breath
E(35.06,zap(.56,.40,40),.45,.5);M(35.065,heart(1.3),1.7);M(35.16,heart(1.1),1.4);E(35.09,breath(.42,.9,1),1.0);M(35.06,low_((28,34),.75,.1),1.0)
# and his own eyes: the storm is far away, one slow heartbeat, one quiet breath through the nose
M(35.25,heart(.9),1.5);E(35.31,breath(.34,.5,1),.9)
# the wide one
thunder(35.46,2.4);E(35.46,zap(.78,1.8,85,.8),2.4,-.3);E(35.47,zap(.72,1.6,60,.9),1.4,.35);rocks(35.47,.8,46,.9);M(35.46,brass((28,34,40,47),.75,2300,.005),1.6);swell(35.80,.60,1.4);RAW(E,F_(35.80)-.62,noiseup(.62,1.),1.2)
# he goes up, the tune finally opens, and Kova only lets his arm down
hit(35.80,(28,40,43,47),1.4,1.6);[M(35.8+.2*i,kick(1.),1.1) for i in range(0,16,2)];[M(36.0+.4*i,snare(1.),.9) for i in range(8)];M(35.82,choir((52,59,64,67,71),1.4,.05),1.9);M(37.12,choir((55,60,64,67,72),2.0,.04),2.1);[M(35.8+.4*i,brass(ms,.40,2800,.012),1.) for i,ms in enumerate(((28,40,47,52),)*3+((36,48,55,64),)*3+((40,52,59,67),)*2)]
B_(35.80,boom(1.2,42),1.6);X_(35.80,crack(.3),1.2);E(35.80,whoosh(.44,300,5200,.30),2.6);[E(a,zap(.05,.8),.6,p) for a,p in((35.88,-.4),(35.99,.3),(36.10,-.1),(36.64,.3),(36.78,-.2))];E(36.12,cloth(.3,.8),.6,.35)
X_(36.18,clang(232,1.3,1.5),2.0);X_(36.18,smack(1.6),1.9,0,.5);B_(36.18,boom(1.3,42),1.7);rocks(36.19,.8,50,1.0);X_(36.20,glass_(.5,30,.7),.8);E(36.30,breath(.24,1.,1),.8,.4)
E(36.42,wind(.4,.5),.5);X_(36.57,clang(210,1.3,1.5),2.0);X_(36.57,smack(1.6),1.9,0,.5);X_(36.57,crack(.6),1.5);B_(36.57,boom(1.6,36),1.8);rocks(36.58,1.0,70,1.1);E(36.59,whoosh(.55,260,4600,.28),2.4);E(36.6,wind(5.1,1.2),1.4);birds(36.8,.5,14);E(36.95,cloth(.4,1.2),.8)
X_(37.577,glass_(.35,40,1.1),1.2,.3,.4);M(37.58,chime(83,.8),.6);M(37.70,chime(76,.6),.4);E(37.3,cloth(.5,1.1),.8,-.2);E(37.85,whoosh(.6,160,1400,.9),1.3)
# ================================================================ 8.2 to 10.8: down the stairs, warm echo, he runs on purpose
hit(8.98,(28,35,40),.35,.9);swell(9.98,.30,.9);hit(10.0,(31,38,43),.4,1.1);swell(10.80,.30,1.2);M(10.0,brass((43,47,52),.3),.8)
X_(8.28,lo(smack(1.1),1600),1.5,-.1,.4);E(8.28,cloth(.24,1.4),1.1,0);timber(8.30,.8,16);foot(8.60,1.5,.1);E(8.62,screech(.18,.9),1.1,.15);E(8.62,breath(.2,1.3,1),.9,.1);[foot(8.46+.19*i,.9,-.4+.1*i) for i in range(4)];foot(8.97,1.5,.1);E(8.98,whoosh(.55,240,2400,.45),1.6,.1);E(9.02,cloth(.36,1.4),1.1,.1);foot(9.21,1.2,-.3);E(9.22,whoosh(.5,200,1800,.6),1.1,-.3)
E(9.80,fistair(1.1,.2),1.5,-.2);X_(10.0,clang(196,1.2,1.2),1.9,.1,.6);X_(10.0,smack(.9),1.2,.1);E(10.04,clang(147,.9,.5),.8,.15);E(10.10,whoosh(.32,260,2600,.5),1.4,.2);B_(10.32,boom(.6,56),.8);foot(10.32,1.6,-.3);foot(10.44,1.7,.2);E(10.46,screech(.34,1.2),1.5,.3);X_(10.56,lo(smack(1.2),1200),1.4,.5,.5);E(10.57,clang(98,.7,.6),.7,.5)
# ================================================================ 10.8 to 14.3: out of the sun. Everything warm is gone, only the big cold room is left
M(10.80,low_((28,35),3.5,.7),1.2);B_(10.82,boom(1.6,34),1.2);E(10.8,tunnel(5.0,1.),1.1);E(10.8,screech(.80,1.3),1.7,.2);[E(a,hi(nz(.10),2500)*np.hanning(int(.10*SR)),.5,.2) for a in(11.1,11.3)];foot(11.62,1.4,.1);E(11.66,cloth(.22,1.2),.9,0);foot(11.80,1.2,-.1);E(12.0,breath(.40,1.1,1),1.0,0);[E(a,drip(),.8,p) for a,p in((11.95,.6),(12.45,-.7),(13.52,.5),(14.05,-.4))];[M(a,subp(28,.5),.8) for a in(12.0,12.8,13.6)]
B_(12.70,boom(.9,44),1.2);X_(12.70,lo(smack(1.2),1400),1.6,-.5,.9);E(12.72,cloth(.24,1.2),.8,-.5);E(13.02,cloth(.12,.8),.7,.5);E(13.26,cloth(.12,.8),.7,.5);M(13.0,rim(),.5,.4);M(13.26,rim(),.5,-.4);X_(13.60,lo(smack(.35),1800),.8,.1,.3);X_(13.98,lo(smack(.45),1800),1.0,.1,.3);E(13.6,cloth(.12,.7),.6,.1)
# ================================================================ 14.3 to 16.6: the parry. Then he snaps his fingers, and the room does not answer
[M(14.3+.2*i,kick(1.),.9) for i in range(4)];M(14.3,strs((52,59),.75,.4),1.2);swell(14.98,.45,1.1);[foot(14.32+.13*i,1.2,-.6+.12*i) for i in range(4)];E(14.80,fistair(1.2,.22),2.0,-.1);X_(15.0,smack(1.3),2.0,.05,.6);X_(15.0,crack(.2),1.1,.05,.5);B_(15.0,boom(.7,54),1.0);hit(15.0,(28,35,40),.35,1.1);E(15.03,whoosh(.24,500,3400,.3),1.4,-.2);E(15.05,breath(.22,1.4,1),1.0,-.3);foot(15.14,1.1,.3);foot(15.44,1.6,.4);E(15.46,screech(.20,.8),.8,.4);E(15.5,tunnel(3.6,.8),1.0)
M(15.30,low_((28,34),1.4,.4),.9)
for a in(15.86,16.20):X_(a,snap_(1.5),1.9,-.2,.9);M(a+.02,chime(83,.5),.5)
E(16.02,cloth(.14,.7),.6,.4);E(16.30,cloth(.16,.7),.6,.4);M(16.44,subp(28,.5),.8)
# ================================================================ 16.6 to 19.05: he understands slowly
M(16.6,strs((58,59),2.35,1.4),1.5);[M(a,heart(1.05),1.) for a in(16.7,17.35,17.95,18.5)];E(17.08,breath(.26,1.3,0),1.1,-.1);E(17.40,breath(.30,.9,1),.8,-.1);E(17.66,cloth(.26,1.),.9,.2);E(18.14,bp(nz(.16),220,1400)*np.hanning(int(.16*SR)),2.0,.2);E(18.36,cloth(.22,1.),.8,-.1);E(18.42,drip(),.9,.6);E(18.88,cloth(.2,1.2),.9,0);foot(18.95,1.,-.2);swell(19.30,.40,1.0)
# ================================================================ 19.05 to 21.2: jab, cross, liver. Clean and heavy
engine(19.2,21.2,(28,31),.72);[M(19.2+.4*i,snare(.8),.7) for i in range(1,5)]
foot(19.22,1.2,.3);E(19.27,fistair(1.1,.18),1.7,.1);rib_(19.40,1.0,0.);X_(19.40,crack(.22),1.2,0,.5);hit(19.40,(33,40,45),.3,.9);foot(19.64,1.1,.2);E(19.72,cloth(.16,1.2),.9,.2);E(19.76,fistair(1.2,.2),1.9,.1);rib_(19.90,1.3,-.05);X_(19.90,crack(.28),1.4,0,.5);hit(19.90,(31,38,43),.35,1.1);E(19.92,breath(.18,1.3,1),1.,-.3);foot(20.02,1.1,.2);E(20.20,cloth(.18,1.3),1.0,.1);E(20.30,fistair(1.4,.22),2.2,.05);X_(20.45,smack(1.8),2.4,-.05,.6);B_(20.45,boom(1.4,40),1.9);X_(20.45,crack(.4),1.6,0,.6);hit(20.45,(28,35,40,47),.6,1.5);E(20.48,breath(.34,1.9,1),1.7,-.3);E(20.52,screech(.24,.9),1.0,-.4);foot(20.74,1.2,-.4);X_(21.03,lo(smack(.9),1200),1.2,-.4,.4)
E(18.80,breath(.26,1.6,0),2.1,-.1);E(18.93,cloth(.20,1.6),2.2,.1);foot(18.98,1.6,.2);B_(18.84,rumble(.34,1.3),1.2);E(20.72,breath(.34,1.7,1),1.8,-.3);foot(20.80,1.2,-.3);foot(21.00,1.4,-.2);E(21.03,cloth(.18,1.5),1.7,-.2);E(21.08,whoosh(.34,150,1500,.9),2.0,-.3);E(21.12,screech(.22,1.2),2.0,-.3);E(21.21,cloth(.20,1.6),2.4,-.2);B_(21.10,rumble(.34,1.4),1.3);E(22.10,breath(.26,1.7,1),2.0,-.2);E(22.18,cloth(.22,1.6),2.2,-.2);E(22.27,screech(.16,1.2),1.8,-.2);B_(22.16,rumble(.34,1.4),1.3);E(16.33,cloth(.22,1.5),2.1,.1);B_(16.30,rumble(.4,1.2),1.);M(17.30,low_((28,34),.55,.12),2.2);B_(17.36,rumble(.34,1.2),1.1);E(11.74,cloth(.24,1.4),1.7,.1);B_(11.74,rumble(.60,1.2),1.9);E(11.90,breath(.26,1.5,0),1.9,.1);M(31.10,low_((28,34),.42,.05),2.4);E(31.22,cloth(.20,1.4),2.,-.2);B_(31.12,rumble(.44,1.2),1.1);E(33.30,cloth(.26,1.3),1.8,.1);E(31.56,breath(.28,1.6,0),2.1,-.2);E(31.64,cloth(.24,1.5),2.0,-.1);B_(31.56,rumble(.34,1.3),1.1)   # the breath of the man who was hit, his feet looking for the floor
# ================================================================ 21.2 to 23.4: the pillar, the scream, the elbow
E(21.22,whoosh(.20,240,2400,.8),1.8,-.2);X_(21.40,smack(1.7),2.2,-.2,.8);X_(21.40,crack(.6),1.9,-.2,.7);B_(21.40,boom(1.6,36),1.9);rocks(21.41,.8,46,1.0);hit(21.40,(28,34,40),.7,1.4);M(21.6,low_((29,35),.9,.3),1.1)
swell(22.70,.34,1.1);foot(22.40,1.6,-.4);E(22.44,whoosh(.32,260,3200,.75),2.4,0);E(22.48,cloth(.26,1.6),1.4,0);X_(22.72,smack(1.5),2.1,.15,.6);X_(22.72,crack(.3),1.3,.15,.5);B_(22.72,boom(.9,46),1.3);hit(22.72,(28,35,41),.5,1.3);E(22.74,breath(.2,1.6,1),1.2,.2);E(22.86,screech(.26,.9),1.1,.2);foot(23.06,1.1,.3);foot(22.98,1.0,-.3)
# ================================================================ 23.4 to 26.2: it hurts. Then one breath, and it does not matter any more
M(23.05,low_((28,35,40),3.1,.6),1.05);E(23.2,tunnel(3.0,.9),1.0);E(23.56,cloth(.22,1.1),1.0,.1);E(23.70,breath(.22,1.2,0),.9,.1);E(23.90,cloth(.22,1.5),1.7,-.1);[M(a,heart(1.05),.9) for a in(23.7,24.3)];E(24.46,breath(.42,1.6,1),1.7,-.1);E(24.60,cloth(.2,1.),.7,0);foot(24.88,2.0,.1);B_(24.88,boom(1.0,44),1.6);X_(24.88,crack(.3),1.2,.1,.6);rocks(24.90,.4,18,.6);hit(24.88,(28,35),.5,1.0)
E(25.08,bp(nz(.55),180,900)*(.5+.5*np.sign(np.sin(tau*12*T(.55))))*np.linspace(1,.1,int(.55*SR)),1.1,.1);M(25.14,strs((52,59,64),1.15,.6),1.1);M(25.2,heart(1.),.9);E(25.52,breath(.36,1.5,1),1.9,0);M(25.70,heart(.9),.75);E(26.00,bp(nz(.14),220,1300)*np.hanning(int(.14*SR)),2.2,.1);B_(26.03,boom(.3,48),.5)
# ================================================================ 26.2 to 29.7: he comes screaming out of the dark, and hits nothing
engine(26.2,27.8,(28,29),.70);engine(27.8,29.0,(29,31),.85);engine(29.0,29.6,(33,35),.95);[M(29.0+.1*i,snare(.2+.6*i/6),.75) for i in range(6)];M(26.2,choir((52,53,59),1.5,1.2),1.0)
[foot(26.60+.271*i,1.1+.16*i,-.3+.07*i) for i in range(5)];[E(26.60+.271*i,cloth(.14,1.1),.6+.08*i,0) for i in range(5)];swell(27.70,.40,1.1)
for a,p in((27.95,.2),(28.80,.1)):E(a-.16,fistair(1.6,.24),2.7,p);E(a-.10,whoosh(.26,300,3600,.5),1.9,p);foot(a-.03,1.6,-.3);E(a,cloth(.18,1.5),1.2,p);M(a,taiko(1.,58),1.0)
[foot(a,1.,p) for a,p in((28.05,.3),(28.90,.4))];E(28.30,breath(.18,1.2,1),.9,-.3);E(28.98,breath(.24,1.5,1),1.2,-.3);foot(29.05,1.,-.2);foot(29.46,1.1,-.1);E(29.44,cloth(.2,1.2),.9,-.2)
E(29.58,fistair(1.9,.28),3.2,0);E(29.62,whoosh(.36,260,4200,.45),2.6,0);E(29.80,cloth(.24,1.6),1.4,0);foot(29.74,1.7,-.3);E(29.84,breath(.16,.9,1),.6,.3)
# ================================================================ 29.8 to 31.8: same duck, and the room stays empty
M(29.9,low_((28,34),2.0,.5),.9);E(29.9,tunnel(2.2,.9),1.0);M(30.4,strs((64,65),1.4,.9),1.2);[M(a,heart(1.05),1.) for a in(30.5,31.25)];foot(30.72,1.,-.2);X_(31.08,snap_(1.6),2.1,-.1,1.);M(31.10,chime(83,.6),.6);E(31.42,cloth(.16,.8),.7,-.2);E(31.60,drip(),.8,.5)
# ================================================================ 38.4 to 42: down, a hand on the edge, and back to the first punch
RAW(E,F_(39.02)-.55,whoosh(.55,300,4600,.95),2.6,0);RAW(E,F_(39.02)-.42,cloth(.40,1.7),1.4,0);X_(39.02,smack(2.),2.6,0,.6);X_(39.02,crack(.8),2.2,0,.6);B_(39.02,boom(2.0,30),2.4);rocks(39.03,1.,70,1.2);hit(39.02,(28,40,47,52),1.4,1.8);M(39.04,choir((52,59,64,71),2.2,.04),1.5);RAW(X_,F_(39.02)+.20,lo(smack(1.1),1300),1.5,.1,.4);RAW(E,F_(39.02)+.26,cloth(.26,1.7),1.5,.1);X_(39.30,glass_(.4,50,1.2),1.4,.3,.4);E(39.31,clang(420,.5,.5),.6,.3)
M(39.6,strs((52,59,64),1.9,.5),1.2);X_(39.70,smack(.6),1.1,.1,.2);E(39.72,rail(.12,.5),.6,.1);X_(39.94,smack(.6),1.1,-.1,.2);E(40.00,breath(.26,1.3,0),1.0,0);E(40.06,cloth(.3,1.4),1.1,0);E(40.24,breath(.24,1.2,1),.9,0);foot(40.42,1.3,.1);foot(40.58,1.4,.2);foot(40.95,1.,.1);foot(41.20,1.,0.)
[E(40.98+.067*i,cloth(.05,.8),.5,.1) for i in range(3)];E(41.20,bp(nz(.14),220,1300)*np.hanning(int(.14*SR)),2.0,.1);M(41.22,taiko(.8,60),.8);engine(40.7,41.98,(28,31),.75);E(41.42,wind(.6,1.2),1.6);swell(41.98,.45,1.2);E(41.62,cloth(.36,1.8),1.9,0);E(41.66,whoosh(.32,240,2400,.7),2.2,0)

FIN=8.2;DONE=((0.,99.),)   # finished up to 8.2 and inside DONE, the rough sound plays everywhere else
_M,_E,_X,_B=M,E,X_,B_
def _late(f):return lambda t,*a,**k:f(t,*a,**k) if t>=FIN and not any(a<=t<b for a,b in DONE) else None
M,E,X_,B_=map(_late,(_M,_E,_X,_B))
# ================================================================ ROUGH SOUND for version 2: beat, hits, air
engine(0,1.0,(28,31),.8);engine(3.65,7.0,(28,31,33),.9);engine(7.8,10.6,(31,29),.8);M(1.9,low_((28,35,40),1.7,.2),1.2);M(10.8,low_((28,35),3.4,.6),1.1);M(14.3,low_((28,34),4.6,.8),.9);[M(a,heart(1.),.8) for a in(15.6,16.4,17.2,18.0)]
[M(19.05+.2*i,kick(1.),.9) for i in range(0,11,2)];[M(19.25+.4*i,snare(.8),.7) for i in range(5)];engine(21.4,22.6,(28,29),.7);M(23.4,low_((28,35,40),2.7,.6),1.1);engine(26.2,29.6,(28,29,31),.85);[M(29.0+.1*i,snare(.2+.6*i/7),.7) for i in range(8)]
M(31.8,strs((64,65,71),2.3,1.8),1.3);[M(a,heart(1.1),1.) for a in(31.9,32.7,33.5)]
hit(39.02,(28,40,47,52),.9,1.4);engine(40.7,42.,(28,),.8)
for a,v in((.13,.6),(1.25,1.2),(4.35,1.1),(5.35,.9),(5.95,1.1),(7.25,1.8),(7.76,1.4),(10.0,.7),(15.0,.6),(19.40,.6),(19.90,.9),(20.45,1.4),(21.40,1.5),(22.72,.8),(27.92,.25),(28.78,.3),(34.60,2.4),(35.36,1.7),(35.75,1.7),(39.02,2.1),(8.28,.6),(8.62,.5),(10.44,.6),(12.70,.8),(24.88,.7)):X_(a,smack(1.2),1.5*v,0,.4);B_(a,boom(.9+.5*v,44),1.1*v);E(a,crack(.2+.15*v),.7*v)
for a in(0,3.95,4.25,5.2,5.8,6.7,7.05,10.4,14.8,19.25,19.75,20.3,22.45,26.3,27.86,28.29,28.70,29.62,34.65,36.0,38.7,40.25,41.62,8.95,9.2,14.86,30.98):E(a,whoosh(.32,300,4200,.55),1.6)
X_(7.76,glass_(.8,80,1.5),1.8);E(8.2,wind(1.4,.6),.6);X_(10.0,clang(196,1.4,1.),1.3);E(10.8,screech(1.1,1.4),2.) if 'screech' in globals() else None;E(10.8,rumble(1.,1.),.8);X_(35.36,clang(232,1.3,1.5),1.8);X_(35.75,clang(210,1.3,1.5),1.8);E(35.8,wind(6.,1.2),1.4);[foot(26.24+.204*i,1.4,0) for i in range(8)];[foot(q,1.,0) for q in(15.44,28.12,28.55,29.0,40.58)];[X_(q,smack(.5),.55,0,.2) for q in(39.70,39.94,15.86,16.20,31.08)];X_(39.30,glass_(.5,60,1.2),1.2);[foot(14.32+.185*i,1.2,-.4) for i in range(3)]

M,E,X_,B_=_M,_E,_X,_B
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N].copy();SEG=json.load(open('segments.json'))
rv=np.zeros(N)
for s in SEG:
    if s['who']!='N':rv[int((s['s']-.03)*SR):int((s['e']+.03)*SR)]=1
rv=np.convolve(rv,np.hanning(480)/np.hanning(480).sum(),'same');ir=np.random.RandomState(9).normal(size=int(.22*SR))*np.exp(-T(.22)*22);ir[:int(.012*SR)]=0;R0=vo*rv   # a big hall, but only a short slap, so no tail reaches the silence
rw=lo(hi(fftconvolve(R0,ir)[:N],250),3400);k_=(R0**2).sum();rw*=.20*np.sqrt(k_/max(1e-9,(rw**2).sum())) if k_>0 else 0
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*1.5;hall=np.stack([fftconvolve(SND[:,c],np.random.RandomState(13+c).normal(size=int(1.25*SR))*np.exp(-T(1.25)*4.2)*np.minimum(1,T(1.25)/.018),'full')[:N+PADN] for c in(0,1)],1);hall=np.stack([lo(hi(hall[:,c],220),6200) for c in(0,1)],1);wet=wet+hall*.20*rm(SND[:N])/rm(hall[:N])*1.35   # bright, airy, short enough to stay clear
a34=int(MUTE[1]*SR);wet[a34:a34+int(.18*SR)]*=0.
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));MG=np.interp(np.arange(N)/SR,[F_(q) for q in (0,1.7,1.9,3.55,3.65,8.,10.9,11.0,12.5,14.0,16.3,18.5,18.6,21.2,23.7,26.2,28.8,29.75,29.85,31.6,34.2,34.59,34.6,35.78,35.8,37.0,39.2,39.6,42.)],(1.05,1.05,1.55,1.55,1.05,1.05,1.05,.75,.75,.95,.70,.70,1.10,1.10,.85,1.05,1.05,1.05,.45,.55,.60,.60,1.3,1.3,1.5,1.6,1.45,.90,1.05));mus=mus*MG[:,None];mus=mus*(.120/rm(mus));k=.098/rm(fx);fx=fx*k;low=low*k;wet=wet*k
DK=10**(-3.5/20);tg=np.zeros(N,bool)
for s in SEG:tg[int(max(0,s['s'])*SR):int(s['e']*SR)]=1
AT,RL=int(.025*SR),int(.180*SR);idx=np.arange(N);nx=np.full(N,10**9);on=np.flatnonzero(tg);j=np.searchsorted(on,idx);nx[j<len(on)]=on[j[j<len(on)]]-idx[j<len(on)];pv=np.where(j>0,idx-on[np.maximum(j-1,0)],10**9)
g_=np.maximum(np.clip(1-nx/AT,0,1),np.clip(1-pv/RL,0,1));g_[tg]=1;duck=10**(-3.5*g_/20)   # exactly -3.5 dB, 25 ms in, 180 ms out
v_=vo*(.125/rm(vo[np.abs(vo)>.01]));q_=.125/rm(vo[np.abs(vo)>.01]);pres=np.tanh((v_+bp(v_,2200,5400)*.35)*1.5)/1.35+rw*q_
bed=mus*duck[:,None]*.95+low*duck[:,None]*.72+fx*(1-.36*g_)[:,None]*.80+wet*duck[:,None]
VG=1.30;g=np.ones(N)*VG;extra=np.ones(N)
for s in SEG:   # every word has to sit clearly on top
    a,b=int(s['s']*SR),int(s['e']*SR);d=20*np.log10(rm(pres[a:b])*VG/rm(bed[a:b].mean(1)));need=np.clip(10.5+{'three':-2.}.get(s['name'],0)-d,0,11);g[max(0,a-2400):b+2400]=VG*10**(min(need,3.)/20);q=max(0,need-3.);extra[max(0,a-1200):b+2400]=10**(-q/20);print(f"{s['name']}:{d:.1f}+{need:.1f}",end='  ')
sm_=lambda x,d:np.convolve(np.pad(x,(int(d*SR),)*2,'edge'),np.ones(int(d*SR))/int(d*SR),'same')[int(d*SR):-int(d*SR)];
SPARE=((1.235,1.40,-1.),(4.34,4.45,-1.),(5.94,6.06,-1.),(7.24,7.58,0.),(14.99,15.12,-2.),(19.39,19.52,-1.),(19.89,20.04,-1.),(20.44,20.68,0.),(21.06,21.32,0.),(21.395,21.46,-2.),(24.87,25.0,-2.),(27.92,28.03,-2.),(29.64,29.80,-1.))
for a_,b_,db_ in SPARE:
    a_,b_=F_(a_),F_(a_)+(b_-a_)+.10
    extra[int(a_*SR):int(b_*SR)]=np.maximum(extra[int(a_*SR):int(b_*SR)],10**(db_/20))
mix=bed*sm_(extra,.03)[:,None]+(pres*sm_(g,.05))[:,None];mix=np.stack([lo(hi(mix[:,c],28),16500,6) for c in(0,1)],1)
def mute(x):a,b=int(MUTE[0]*SR),int(MUTE[1]*SR);n=int(.004*SR);x[a-n:a]*=np.linspace(1,0,n)[:,None];x[a:b]=0;return x
def wr(f,x):w=wave.open(f,'wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def lufs(f):o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr;i=o.rindex('Integrated');return float(o[i:].split('I:')[1].split()[0]),float(o[i:].split('Peak:')[1].split()[0])
mix=mute(mix/abs(mix).max()*.9);gain=1.8;LIM=.80;n=int(.004*SR)
for it in range(10):
    x=np.tanh(mix*gain);p=np.maximum(abs(x).max(1),1e-9);need=nd.uniform_filter1d(np.minimum(1,LIM/nd.maximum_filter1d(p,2*n+1)),n);wr('mix.wav',mute(x*need[:,None]));I,P=lufs('mix.wav')
    if abs(I+14)<.2 and P<=-1.1:break
    if P>-1.1:LIM*=10**((-1.3-P)/20)
    gain*=10**((-14-I)/20)
np.savez_compressed('stems.npz',duck=duck[::480].astype(np.float32));y=np.frombuffer(wave.open('mix.wav').readframes(-1),'<i2').reshape(-1,2);print(f'\n{I} LUFS, true peak {P} dB, gain {gain:.2f}, silence peak {abs(y[int(MUTE[0]*SR):int(MUTE[1]*SR)]).max()}, passes {it+1}')
