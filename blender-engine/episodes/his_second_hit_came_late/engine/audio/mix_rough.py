# HIS SECOND HIT CAME LATE: original 150 bpm score and every effect, all synthesised here, locked to the picture.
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
# ================================================================ ROUGH SOUND for version 2: beat, hits, air
engine(0,1.0,(28,31),.8);engine(3.65,7.0,(28,31,33),.9);engine(7.8,10.6,(31,29),.8);M(1.9,low_((28,35,40),1.7,.2),1.2);M(10.8,low_((28,35),3.4,.6),1.1);M(14.3,low_((28,34),4.6,.8),.9);[M(a,heart(1.),.8) for a in(15.6,16.4,17.2,18.0)]
[M(19.05+.2*i,kick(1.),.9) for i in range(0,11,2)];[M(19.25+.4*i,snare(.8),.7) for i in range(5)];engine(21.4,22.6,(28,29),.7);M(23.4,low_((28,35,40),2.7,.6),1.1);engine(26.2,29.6,(28,29,31),.85);[M(29.0+.1*i,snare(.2+.6*i/7),.7) for i in range(8)]
M(31.8,strs((64,65,71),2.3,1.8),1.3);[M(a,heart(1.1),1.) for a in(31.9,32.7,33.5)]
hit(34.60,(28,40,43,47),1.6,2.0);[M(34.6+.2*i,kick(1.),1.1) for i in range(0,24,2)];[M(34.8+.4*i,snare(1.),.9) for i in range(12)];M(34.62,choir((52,59,64,67,71),2.0,.05),1.9);M(36.6,choir((55,60,64,67,72),2.6,.04),2.1);[M(34.6+.4*i,brass(ms,.40,2800,.012),1.) for i,ms in enumerate(((28,40,47,52),)*4+((36,48,55,64),)*4+((40,52,59,67),)*4)];hit(39.02,(28,40,47,52),.9,1.4);engine(40.7,42.,(28,),.8)
for a,v in((.13,.6),(1.25,1.2),(4.35,1.1),(5.35,.9),(5.95,1.1),(7.25,1.8),(7.76,1.4),(10.0,.7),(15.0,.6),(19.40,.6),(19.90,.9),(20.45,1.4),(21.40,1.5),(22.72,.8),(27.92,.25),(28.78,.3),(34.60,2.4),(35.36,1.7),(35.75,1.7),(39.02,2.1),(8.28,.6),(8.62,.5),(10.44,.6),(12.70,.8),(24.88,.7)):X_(a,smack(1.2),1.5*v,0,.4);B_(a,boom(.9+.5*v,44),1.1*v);E(a,crack(.2+.15*v),.7*v)
for a in(0,3.95,4.25,5.2,5.8,6.7,7.05,10.4,14.8,19.25,19.75,20.3,22.45,26.3,27.86,28.29,28.70,29.62,34.65,36.0,38.7,40.25,41.62,8.95,9.2,14.86,30.98):E(a,whoosh(.32,300,4200,.55),1.6)
X_(7.76,glass_(.8,80,1.5),1.8);E(8.2,wind(1.4,.6),.6);X_(10.0,clang(196,1.4,1.),1.3);E(10.8,screech(1.1,1.4),2.) if 'screech' in globals() else None;E(10.8,rumble(1.,1.),.8);X_(35.36,clang(232,1.3,1.5),1.8);X_(35.75,clang(210,1.3,1.5),1.8);E(35.8,wind(6.,1.2),1.4);[foot(26.24+.204*i,1.4,0) for i in range(8)];[foot(q,1.,0) for q in(15.44,28.12,28.55,29.0,40.58)];[X_(q,smack(.5),.55,0,.2) for q in(39.70,39.94,15.86,16.20,31.08)];X_(39.30,glass_(.5,60,1.2),1.2);[foot(14.32+.185*i,1.2,-.4) for i in range(3)]
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N].copy();SEG=json.load(open('segments.json'))
rv=np.zeros(N)
for s in SEG:
    if s['who']!='N':rv[int((s['s']-.03)*SR):int((s['e']+.03)*SR)]=1
rv=np.convolve(rv,np.hanning(480)/np.hanning(480).sum(),'same');ir=np.random.RandomState(9).normal(size=int(.22*SR))*np.exp(-T(.22)*22);ir[:int(.012*SR)]=0;R0=vo*rv   # a big hall, but only a short slap, so no tail reaches the silence
rw=lo(hi(fftconvolve(R0,ir)[:N],250),3400);k_=(R0**2).sum();rw*=.20*np.sqrt(k_/max(1e-9,(rw**2).sum())) if k_>0 else 0
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*1.5;hall=np.stack([fftconvolve(SND[:,c],np.random.RandomState(13+c).normal(size=int(1.25*SR))*np.exp(-T(1.25)*4.2)*np.minimum(1,T(1.25)/.018),'full')[:N+PADN] for c in(0,1)],1);hall=np.stack([lo(hi(hall[:,c],220),6200) for c in(0,1)],1);wet=wet+hall*.20*rm(SND[:N])/rm(hall[:N])*1.35   # bright, airy, short enough to stay clear
a34=int(MUTE[1]*SR);wet[a34:a34+int(.3*SR)]*=np.linspace(0,1,int(.3*SR))[:,None]**.5
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));MG=np.interp(np.arange(N)/SR,(0,8.,10.9,11.0,12.5,14.0,16.3,18.5,18.6,21.2,23.7,26.2,28.8,29.75,29.85,31.6,34.2,34.59,34.6,36.8,39.2,39.6,42.),(1.05,1.05,1.05,.75,.75,.95,.70,.70,1.10,1.10,.85,1.05,1.05,1.05,.45,.55,.60,.60,1.7,1.7,1.45,.90,1.05));mus=mus*MG[:,None];mus=mus*(.120/rm(mus));k=.098/rm(fx);fx=fx*k;low=low*k;wet=wet*k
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
