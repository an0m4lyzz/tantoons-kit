# THE WET FUSE: original 150 bpm score and every effect, all synthesised here, locked to the picture.
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path[:0]=[HERE,os.path.dirname(HERE)]
import numpy as np,json,wave,subprocess,scipy.ndimage as nd
from scipy.signal import fftconvolve
exec(open('synth.py',encoding='utf-8').read())   # the studio's own drums, brass, strings, stone, steel (no samples)
MUTE=(34.20,34.60)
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
# ================================================================ SCORE. D minor, 150 bpm; the sea opens it up, the silence closes it
M(0,war(1.,44,.4),1.);hit(0,(26,33,38),.6,.8);engine(.2,1.8,(26,26),.72);hit(1.05,(26,38,41),.4,.9)
M(1.8,low_((38,41,45),.8,.1),1.2);[M(1.8+.4*i,subp(26,.34),.8) for i in range(4)];swell(3.34,.6,.8);hit(3.35,(29,41,44),.3,.9)
engine(3.6,4.4,(31,29),.7);swell(4.39,.3,.7);hit(4.40,(26,38,41,45),.6,1.3)
engine(5.0,7.0,(26,29,31),.95);[M(a,brass(ms,.34),.75) for a,ms in((5.05,(38,45,50)),(5.85,(41,48,53)),(6.25,(43,50,55)),(6.65,(45,53,57)))]
M(7.0,lo(strs((50,57,62),.75,.2),2200),2.4);[M(a,heart(1.2),1.) for a in(7.0,)];M(7.6,snare(.6),.6);[M(7.6+.1*i,snare(.25+.5*i/9),.7) for i in range(9)];swell(8.49,.7,1.);hit(8.50,(24,36,43,48),.7,1.3)
engine(8.8,9.6,(24,27),.8);swell(9.59,.35,.8);hit(9.60,(26,38,41,45),.6,1.2);engine(9.8,10.8,(26,29),.95);hit(10.78,(31,43,46),.3,.8);hit(11.02,(26,38,41),.4,1.0)
M(10.8,low_((26,33,38,45),1.8,.15),1.5);[M(10.8+.4*i,subp(26,.34),.8) for i in range(4)];M(11.2,strs((57,62,65),1.3,.5),1.7);[M(12.2+.1*i,snare(.2+.5*i/4),.7) for i in range(4)]
hit(12.64,(26,38,45,50),1.0,1.25);M(12.64,choir((50,57,62,65),1.3,.05),1.6);engine(12.8,14.0,(26,29,31),.85)
engine(14.0,16.2,(31,29,27,26),1.);M(14.0,strs((62,65,69),2.2,.8),2.2);[M(a,brass(ms,.3),.7) for a,ms in((14.55,(43,50)),(15.25,(41,48)))];swell(16.39,.9,1.1)
hit(16.40,(26,33,38),1.8,1.2);M(16.5,choir((50,53,57,62),2.0,.5),1.3);M(16.6,low_((26,33,41),1.9,.4),1.2)
[M(18.4+.8*i,heart(1.1),.9) for i in range(3)];M(18.4,low_((29,36,41),1.4,.3),1.2);[M(18.4+.4*i,subp(29 if i<4 else 26,.34),.75) for i in range(6)];M(19.0,strs((53,60),.75,.4),1.6);M(19.76,low_((25,31),1.2,.05),1.2)
[M(21.0+.4*i,subp(26,.34),.8) for i in range(3)];M(21.0,strs((56,57),1.2,.3),1.9);[M(21.7+.1*i,snare(.2+.5*i/5),.7) for i in range(5)];swell(22.19,.45,.9);hit(22.20,(26,38,41,45),.6,1.3);engine(22.4,23.2,(26,29),.85)
engine(23.2,25.4,(29,31,33),1.);hit(23.55,(24,36,43),.5,1.25);[M(24.1+.4*i,choir((53+i,60+i,65+i),.42,.04),1.0) for i in range(3)];swell(25.44,.4,.8);hit(25.45,(33,45,48,52),.4,1.15)
engine(25.8,27.0,(26,27),.85);hit(26.35,(26,38,42),.4,1.0);M(27.0,low_((26,32,38,44),1.4,.3),1.5);[M(27.0+.4*i,subp(26,.34),.8) for i in range(4)];M(27.0,strs((56,62,68),1.4,.9),1.9)
engine(28.4,29.4,(26,29),.72);hit(29.50,(26,33,38,45),.5,1.15)
for i,ms in enumerate(((38,45),(41,48),(43,50))):M(29.7+.5*i,strs(ms,.6,.08),2.3);M(29.7+.5*i,choir(tuple(x+12 for x in ms),.58,.06),.9)
[M(29.8+.4*i,war(.9,42),.75) for i in range(4)];[M(30.4+.1*i,snare(.2+.6*i/8),.75) for i in range(8)]
[M(31.2+.5*i,heart(1.),1.05) for i in range(6)];M(31.2,lo(low_((26,33),2.0,.4),500),1.0);M(31.6,strs((57,62),1.4,.6),.8)
# 34.20 - 34.60: nothing at all
hit(34.60,(26,38,41,45),1.6,2.0);[M(34.60+.1*i,taiko(1.,(52,60,70)[i%3]),(1.5,.5,.7,1.1,.5,.8,1.3,.6,.8,1.2,.7,.9,1.1,.8,1.2,.6,.8,1.1,.6,.9,1.3)[i],(-.4,.4,0)[i%3]) for i in range(21)];[M(a,brass((26,33,38,45),.42,2200,.012),1.25) for a in(34.6,35.0,35.4,35.8,36.2)];[M(a,brass(ms,.40,3000,.012),.85) for a,ms in((35.0,(50,57,62)),(35.4,(53,57,62)),(35.8,(53,60,65)),(36.2,(55,62,67)))];M(34.6,braam(26,2.0),1.2);M(34.6,choir((50,53,57,62),2.0,.03),2.0);swell(36.79,.6,1.1)
hit(36.80,(29,41,45,48),1.2,1.7);M(36.8,choir((53,57,60,65,69),2.3,.04),2.1);[M(36.8+.4*i,subp((29,29,31,31,33,33)[i],.34),.9) for i in range(6)];[M(36.8+.4*i,brass(ms,.40,3000,.012),1.0) for i,ms in enumerate(((41,53,57),(41,53,60),(43,55,62),(43,55,62),(45,57,64),(45,57,64)))];[M(36.8+.1*i,snare(.7 if i%4==0 else .25),.8) for i in range(24)];M(36.8,gong(3.),.7)
hit(39.50,(26,38,45,50),.8,1.2);M(39.6,low_((26,33,38),1.6,.3),1.2);[M(39.8+.4*i,subp(26,.34),.8) for i in range(4)];M(39.7,strs((50,57,62),1.5,.5),1.3);engine(41.4,42.0,(26,),.75);swell(41.98,.5,1.)
# after every long freeze the body leaves with a rush of its own
[E(t_,whoosh(.26,180,2600,.35),g_,p_) for t_,g_,p_ in((1.20,.9,-.4),(4.60,1.1,.3),(8.64,.7,0.),(9.79,1.1,-.2),(18.90,.9,0.),(22.39,1.1,.3),(25.60,.8,.3),(34.80,1.5,.1))]
hit(7.28,(29,41),.25,.6);swell(8.06,.4,.6)
# ================================================================ EFFECTS
wood=lambda t0,v=1.,n=26:timber(t0,v,n)
bang(0,1.5,-.1,1.1);wood(.02,1.2,34);E(.04,scrape(.58,1.5,260,2600),1.2,-.4);rocks(.1,.7,20,.35);E(.88,cloth(.2),.5,.3);E(.80,whoosh(.26,260,2600,.7),.8,.3);bang(1.05,1.35,-.1);wood(1.08,.8,20);E(1.20,scrape(.48,1.5,260,2600),1.15,-.4);B_(1.48,boom(.4,58),.6)
E(1.80,wind(2.3,1.3),3.6);E(1.82,whoosh(.32,900,6500,.7),.8,.4);E(2.09,hiss(.55,1.5),1.7,.1);E(2.08,plate(.5),.35,.1);bubbles(2.1,.2,4,.4,900,2000);E(2.58,cloth(.2),.7,.1);E(2.70,hiss(.14,.8),.7,.2);E(2.95,plate(.4),.35);E(3.18,creak(.16,.5,60,90),.35);bang(3.35,1.35,-.3)
E(3.62,whoosh(.62,180,2600,.62),1.8,-.1);E(3.92,cloth(.2),.8,-.3);E(3.94,scrape(.28,1.3,240,2400),1.1,-.3);E(4.02,hiss(.25,.8),.5,-.3);rattle(4.08,.30,16,1.0,-.6,.9,.8);E(4.22,whoosh(.22,400,4600,.8),1.7);X_(4.40,clang(410,1.1,1.1),1.6,.25,.5);X_(4.40,smack(1.5),2.2,.2);B_(4.40,boom(1.1,44),1.6);rattle(4.44,.2,6,.6,.0,.3);E(4.60,scrape(.28,1.1,300,2400),.9,.4);E(4.98,whoosh(.20,300,4200,.7),1.5,.1)
E(5.0,rattle(5.02,.12,5,.5) or cloth(.1),.3);X_(5.12,jetn(.62,1.6),2.0,.3,.4);B_(5.12,boom(.9,50),1.3);E(5.14,whoosh(.6,260,3600,.35),1.4,.3);E(5.4,whoosh(.4,300,2400,.5),.7,.4);E(5.7,jetn(1.4,.6),.45,.3);E(6.28,scrape(.22,1.,260,2200),.8,-.2);foot(6.30,1.5,-.2);X_(6.66,whoosh(.42,220,3600,.35),1.5,-.2);[foot(t_,{'Z':.75}.get(w_,1.15),{'Z':.35}.get(w_,-.25)) for t_,w_,_ in json.load(open('steps.json'))]
for i,(a,p) in enumerate(((5.85,-.1),(6.25,-.3),(6.65,-.2))):E(a-.10,snap_(1.2),1.0,.3);E(a-.10,whoosh(.12,600,5200,.8),1.0,.2);bang(a,1.25+.2*i,p,1.1);wood(a+.02,1.3+.2*i,34);rocks(a+.05,.7,22,.5)
E(7.0,wind(1.6,.8),.8);[E(7.06+.13*i,plate(.4),.25,(-1)**i*.5) for i in range(3)];E(7.10,whoosh(.16,400,4200,.8),1.0,.2);X_(7.28,smack(1.1),1.5,0.);E(7.29,plate(1.1),.8,.2);E(7.06,hum(.20,.7),.4,.2);rattle(7.62,.46,26,.62,-.6,1.1,.85);E(7.68,whoosh(.5,300,2600,.6),1.0);X_(8.06,link(1.4),1.0,.1,.4);rattle(8.1,.36,16,.5,.2,-.3,.7);E(8.2,creak(.28,.8,40,90),.7);B_(8.50,boom(1.1,44),1.6);X_(8.50,smack(1.4),2.3);X_(8.50,clang(530,.7,.9),.9,0.,.4);E(8.6,cloth(.2),.6)
E(8.8,wind(1.0,.6),.7);rattle(8.9,.6,7,.4);[(E(a,lo(smack(1.),2200),1.1,-.1),E(a,plate(.6),.4,.1)) for a in(8.98,9.26)];[(E(a,lo(smack(1.1),2600),1.3,-.3),E(a,plate(.7),.5,-.2)) for a in(10.15,10.40)];E(9.34,hum(.26,.8),.5,-.1);B_(9.60,boom(1.3,38),1.8);bang(9.60,1.45,-.2,1.2);E(9.60,lo(smack(1.4),1400),1.6,-.2);E(9.66,cloth(.4,1.4),.9);E(9.66,wind(1.15,2.0),2.0,-.3);E(9.8,fire(.7,.7),.5,-.3);E(10.35,whoosh(.45,180,2600,.8),1.5,-.4)
X_(10.78,clang(520,.6,1.1),1.2,.3,.4);wood(10.80,.9,18);wood(11.02,1.5,34);E(10.9,wind(2.3,1.2),2.0);B_(11.02,boom(1.,46),1.6);X_(11.02,smack(1.4),2.0,.3);rattle(10.82,.3,12,1.1,.2);[E(a,creak(d,1.,18,40,(180,360,720,1300)),v,.3) for a,d,v in((11.16,.45,1.0),(11.72,.5,1.),(12.22,.45,1.3))];[E(a,crack(.10),.55,.35) for a in(11.3,11.75,12.15,12.4)];[foot(11.22+.24*i,.45,.1) for i in range(5)];[E(a,link(.6),.35,.2) for a in(11.15,11.9,12.3)];E(12.3,scrape(.3,.7,180,1200),.5,.3)
wood(12.64,1.9,46);B_(12.64,boom(1.1,42),1.7);X_(12.64,crack(.4),1.6,.2);E(12.64,whoosh(1.3,160,1900,.4),1.8,-.2);E(12.74,wind(1.3,1.6),1.6,-.2);rattle(12.8,.9,9,.4);[splash(a,.7,.5,.3) for a in(13.52,13.70)]
E(14.0,wind(2.3,2.2),1.9);[ (bang(a,1.15,.2),splash(a+.10,.9,.75,.2)) for a in(14.55,15.25)];rattle(14.05,2.0,30,.75,-.3);E(15.0,whoosh(1.4,140,2600,.92),2.4);E(15.6,surge(.8,1.6,.95),1.2)
splash(16.40,2.2,2.0);B_(16.40,boom(2.0,34),2.1);E(16.40,crack(.3),.8);E(16.5,surge(1.6,1.6,.1),2.0);bubbles(16.5,1.9,70,1.5);E(16.45,under(18.0,1.,.2,.2)[:int(17.74*SR)],1.7);E(20.2,under(1.4,1.,.2,.3),2.6);E(22.4,under(1.4,1.,.3,.4),4.2)
bubbles(18.4,2.4,14,.7);rattle(18.5,.5,12,.7,0.);thud(18.76,.9,-.1,58);E(18.95,surge(.5,1.,.4),1.0,.3);E(18.0,under(2.0,1.,.3,.3),2.0);E(19.60,surge(.2,.6,.6),.7);E(19.75,lo(snap_(1.6),2600),1.6,.2);E(19.79,lo(snap_(1.4),2600),1.2,.3);E(19.80,lo(hiss(.8,1.7),3200),1.5,.2);bubbles(19.8,.9,16,1.3,400,1300,.2);E(20.3,lo(plate(.5),1400),.5,.3);E(20.44,lo(snap_(1.4),2400),1.3,.2);bubbles(20.46,.4,7,1.1,400,1100,.2)
bubbles(21.1,.8,5,1.,420,900);thud(21.60,1.0,-.5,50);E(21.62,surge(.58,2.2,.9),2.3,-.3);thud(22.20,2.1,0.,40);B_(22.20,boom(1.6,34),1.7);E(22.20,crack(.25),.9);E(22.24,surge(.9,2.0,.1),2.0,.2);bubbles(22.24,1.1,46,1.6)
E(23.2,surge(.36,1.8,.8),1.8,.1);thud(23.55,1.9,.3,42);E(23.55,lo(crack(.6),3400),2.2,.3);rocks(23.57,1.0,60,1.0);E(23.6,rumble(1.,1.4),1.);bubbles(23.6,.9,30,1.1);rattle(24.14,.36,22,1.1,-.6,1.2);X_(24.50,clang(620,.6,1.),1.0,.5,.3);[rattle(24.62+.17*i,.13,10,1.25,-.5+.2*i,.2) for i in range(5)];E(24.66,surge(.80,2.3,.95),2.2,-.2);thud(25.45,1.6,.2,46);bubbles(25.45,.4,20,1.2);E(25.46,rocks(25.47,.4,12,.5) or cloth(.1),.2)
E(26.10,surge(.27,1.9,.85),2.0,.3);E(26.35,lo(smack(1.2),2600),2.0,-.2);B_(26.35,boom(.6,54),1.1);E(26.34,whoosh(.24,300,2400,.4),1.2,-.3);bubbles(26.36,.5,18,1.2);E(26.80,cloth(.2,1.2),.8);E(26.82,lo(plate(.8),1800),.6);[E(a,lo(creak(.34,1.,30,60,(420,800,1500)),2600),.9,.2) for a in(27.15,27.6,28.0)]
rattle(28.62,1.0,40,1.2,.1,-.2);E(28.7,surge(.9,.8,.5),.8);thud(29.50,1.2,-.1,44);E(29.50,lo(crack(.3),3000),1.3);rocks(29.52,.6,20,.7);X_(29.64,clang(480,.5,1.),1.1,-.2,.3);rattle(29.66,.2,6,.9);t=T(1.5);B_(29.7,np.sin(ph(np.interp(t,[0,1.5],[34,62]),len(t)))*(t/1.5)**1.6*np.minimum(1,(1.5-t)/.03),1.6);E(30.2,creak(.8,.8,20,60,(260,520,980)),.7,-.2)
bubbles(31.3,1.0,4,.7,300,700);E(31.2,under(3.0,1.,.3,.01),1.5);E(31.9,lo(creak(.36,.7,30,60,(500,900,1700)),2600),.5,.3);[(E(a,snap_(1.),v,.25),E(a+.01,lo(plate(.6),1500),.5,.25)) for a,v in((32.42,1.1),(33.14,1.1))];[E(a,bloop(f,1.,.12),1.5,.25) for a,f in((33.20,470),(33.36,360),(33.54,560))]
B_(34.60,boom(2.6,28),2.6);B_(34.60,boom(1.,54),1.5);E(34.60,crack(.7),2.0);X_(34.60,smack(1.8),2.7);X_(34.60,clang(360,1.2,1.4),2.0,0.,.5);X_(34.61,glass_(.6,60,1.3),1.3,.2);[E(34.61+.02*i,plate(1.3),.8,r.uniform(-.8,.8)) for i in range(16)];E(34.62,rumble(1.6,1.6),1.1);E(34.64,surge(1.9,2.6,.12),2.8);bubbles(34.7,1.8,90,1.9,240,1300);E(34.7,whoosh(1.2,180,4200,.25),2.0);[E(35.3+.17*i,lo(link(.7),2600),.35,.4*(-1)**i) for i in range(6)];E(36.1,surge(.7,1.8,.95),1.8)
splash(36.80,2.4,2.4);B_(36.80,boom(1.8,34),2.2);E(36.8,geyserr(2.7,1.6),2.6);E(36.9,whoosh(1.0,220,3600,.4),1.4);E(37.6,wind(2.3,1.3),1.5);[splash(a,.8,.5,p) for a,p in((37.7,.5),(38.2,-.5),(38.7,.3))]
B_(39.50,boom(.9,44),1.7);E(39.6,wind(2.4,1.3),1.8);X_(39.50,smack(1.4),2.2,.3);splash(39.50,1.2,1.7,.1);B_(39.62,boom(.4,58),.8);E(39.50,scrape(.5,1.3,220,2000),1.2,.2);wood(39.44,.6,14);E(40.0,whoosh(.46,220,2200,.8),.9,-.4);foot(40.52,1.7,-.3);B_(40.52,boom(.4,56),.8);splash(40.53,.4,.5,-.3);rattle(40.62,.30,14,1.0,-.2);X_(40.97,clang(460,.8,1.1),1.35,-.2,.4);rattle(40.95,.18,8,1.1,-.2);[E(a,hi(cloth(.12),900),.5,-.3) for a in(41.13,41.23,41.34)];[E(40.7+.21*i,bloop(r.uniform(900,1600),1.,.04),.22,-.3) for i in range(5)];splash(41.44,.6,1.9,.2);E(41.38,whoosh(.60,300,5200,.92),2.4,.1);X_(41.955,snap_(1.),.7,0.,.1)
# ---- the third sky bomb is the biggest: a breath of air in front of it, then real weight
_a,_b=int((6.65-.07)*SR),int(6.65*SR);_d=np.linspace(1,.22,_b-_a)[:,None]
for _x in(fx,mus,low):_x[_a:_b]*=_d
B_(6.65,boom(.45,42),2.3);X_(6.65,smack(1.3),1.3,-.1)   # short: the word "chained" starts at 7.6
# ---- below the surface everything loses its edge, the blow at 34.6 cuts through it
_tt=np.arange(N+PADN)/SR;_wk=np.interp(_tt,[16.55,16.9,34.2,34.6,34.61,35.2,36.76,36.80],[0,1,1,1,.25,.8,.9,0])[:,None]
fx=fx*(1-_wk*.62)+np.stack([lo(fx[:,c],1900) for c in(0,1)],1)*_wk*.62;_mk=np.interp(_tt,[16.5,16.8,18.6,20.5,34.5,34.6],[0,.85,.75,.45,.45,0])[:,None];mus=mus*(1-_mk)+np.stack([lo(mus[:,c],1500) for c in(0,1)],1)*_mk
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N].copy();SEG=json.load(open('segments.json'))
rv=np.zeros(N)
for s in SEG:
    if s['who']!='N':rv[int((s['s']-.03)*SR):int((s['e']+.03)*SR)]=1
rv=np.convolve(rv,np.hanning(480)/np.hanning(480).sum(),'same');ir=np.random.RandomState(9).normal(size=int(.22*SR))*np.exp(-T(.22)*22);ir[:int(.012*SR)]=0;R0=vo*rv   # a big hall, but only a short slap, so no tail reaches the silence
rw=lo(hi(fftconvolve(R0,ir)[:N],250),3400);k_=(R0**2).sum();rw*=.20*np.sqrt(k_/max(1e-9,(rw**2).sum())) if k_>0 else 0
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*1.5;hall=np.stack([fftconvolve(SND[:,c],np.random.RandomState(13+c).normal(size=int(1.25*SR))*np.exp(-T(1.25)*4.2)*np.minimum(1,T(1.25)/.018),'full')[:N+PADN] for c in(0,1)],1);hall=np.stack([lo(hi(hall[:,c],220),6200) for c in(0,1)],1);wet=wet+hall*.20*rm(SND[:N])/rm(hall[:N])*1.35   # bright, airy, short enough to stay clear
a34=int(MUTE[1]*SR);wet[a34:a34+int(.3*SR)]*=np.linspace(0,1,int(.3*SR))[:,None]**.5
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));MG=np.interp(np.arange(N)/SR,(0,7.,7.05,7.6,8.5,10.8,10.85,12.6,12.72,16.4,18.,21.,23.2,27.,28.4,31.2,31.4,34.2,34.59,34.6,36.8,39.2,39.6,42.),(1.05,1.05,.65,.85,1.05,1.05,.75,.8,1.05,1.15,.80,.80,1.05,.95,1.2,1.3,.42,.36,.36,1.7,1.75,1.45,.85,1.0));mus=mus*MG[:,None];mus=mus*(.120/rm(mus));k=.098/rm(fx);fx=fx*k;low=low*k;wet=wet*k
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
np.savez_compressed('stems.npz',duck=duck[::480].astype(np.float32));y=np.frombuffer(wave.open('mix.wav').readframes(-1),'<i2').reshape(-1,2);print(f'\n{I} LUFS, true peak {P} dB, gain {gain:.2f}, silence peak {abs(y[int(MUTE[0]*SR):int(MUTE[1]*SR)]).max()}, passes {it+1}')
