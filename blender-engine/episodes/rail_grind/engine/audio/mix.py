# THE RAIL GRIND: original 150 bpm score and every effect, all synthesised here, locked to the picture.
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path[:0]=[HERE,os.path.dirname(HERE)]
import numpy as np,json,wave,subprocess,scipy.ndimage as nd
from scipy.signal import fftconvolve
exec(open('synth.py',encoding='utf-8').read())   # the studio's own drums, brass, strings, stone, steel (no samples)
MUTE=(33.60,34.00)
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
# ================================================================ SCORE
M(0,war(1.,44,.3),.8);engine(0,4.8,(26,26,29,27),.74);[M(.8*i,rim(1.3),.5) for i in range(6)];M(0,low_((38,41,45),4.8,.2),.8)
for a,ms in((0.,(26,38)),(1.6,(26,38,41)),(3.2,(29,41,44))):M(a,stab(ms,.5 if a else .16),.75 if a else .4)
M(4.8,low_((26,33,39,44),1.9,.35),1.35);M(5.1,braam(26,1.4,.5),.6);[M(4.8+.4*i,subp(26,.34),.7) for i in range(4)];[M(4.8+.8*i,war(.8,42),.6) for i in range(2)]
hit(6.60,(26,38,41),.8,.9);engine(6.8,8.4,(26,27),.62);swell(8.49,.8,1.1)
hit(8.50,(24,36,39,43),1.6,1.35);engine(8.8,12.,(24,24,27),.86);M(8.8,choir((48,51,55),3.1,.3),.8);M(8.8,low_((36,39,43),3.1,.2),1.1)
# slow motion: a heartbeat, a drone, glass
[M(12.+.8*i,heart(1.25),1.25) for i in range(8)];M(12.,lo(low_((26,33),6.1,.3),420),1.9);M(12.,subp(26,3.),.55);M(15.,subp(26,3.),.6)
[M(12.3+i*.8,chime(m),.8,.5*(-1)**i) for i,m in enumerate((86,93,89,98,91,86,94))];M(15.,low_((38,45,50),3.2,2.2),1.0)
[M(17.1+.1*i,snare(.25+.75*(i/9)**1.6),.75) for i in range(9)];swell(18.0,.9,.9);M(18.0,war(1.,40),.9)
# climax: choir + guitar + taiko
hit(18.30,(26,38,41,45),.9,1.4);engine(18.4,24.,(26,26,29,24),1.);engine(24.,28.8,(27,27,29,31),.96)
for b0,rt in enumerate((26,26,29,24,26,29,24,27,27,29,31,31,31)):
    t0=18.4+.8*b0
    if t0>=28.8:break
    M(t0,choir((rt+24,rt+31,rt+36),.82,.05),1.15,(-1)**b0*.15);M(t0,brass((rt+12,rt+19,rt+24),.7),.55)
    for q,(dt,ln,mu) in enumerate(((0,.19,0),(.2,.09,1),(.3,.09,1),(.4,.19,0),(.6,.09,1),(.7,.09,1))):M(t0+dt,guitar(rt+12+(0,0,0,3,0,1)[q],ln,1.,mu),.95,.35*(-1)**q)
hit(24.0,(27,39,42),.7,1.);swell(28.98,.9,1.)
# the vault: strings climb in steps, then hold their breath
hit(29.0,(26,38,45),.8,.95);engine(29.2,31.6,(26,27,29),.66)
for i,ms in enumerate(((38,45),(41,46),(43,50),(45,53))):M(29.2+.6*i,strs(ms,.72,.08),2.4)
M(31.6,low_((26,33,38,44),2.,.4),1.5);[M(31.7+.4*i,heart(1.),.75+.07*i) for i in range(5)];M(31.7,strs((50,57,62,68),1.88,1.2),1.8)
# 33.60 - 34.00: nothing at all
hit(34.0,(26,38,41,45),1.2,1.6);M(34.0,braam(26,2.4),1.2);M(34.0,gong(3.2),.9);M(34.0,choir((50,53,57,62),3.1,.03),1.6)
for a,ms in((34.75,(24,36,39,43)),(35.60,(22,34,38,41))):hit(a,ms,1.1,1.45);M(a,brass(tuple(x+12 for x in ms),.8),.9)
engine(34.4,36.8,(26,24,22),1.);M(36.8,low_((26,33,38),1.8,.2),1.3);M(37.1,war(.9,40),.8);[M(37.2+.4*i,subp(26,.34),.75) for i in range(3)];[M(37.2+.8*i,heart(1.),.7) for i in range(2)]
engine(38.4,40.,(26,),.60);M(38.4,low_((38,41,45),1.7,.5),1.);M(39.2,choir((50,53,57),.8,.5),.7)
# ================================================================ EFFECTS
E(0,crack(.10),3.4);E(.004,lance(1.,.09),2.6);B_(0,boom(.12,70),1.3);rocks(.13,.8,16,.30);E(.17,column(1.2,.5,.12,.5),.28);E(.62,lance(.8),.45,-.5);E(1.05,lance(.8),.45,.5)
E(1.38,whoosh(.30,300,3200,.4),1.3);E(1.64,lance(1.1),1.2,.5);E(1.65,whoosh(.34,900,6500,.35),1.2,-.6);t=T(.5);E(1.67,hi(nz(.5),3200)*np.exp(-t*7)*.5,.8,.2)
E(2.28,cloth(.3),.7);E(2.34,plate(.8),.6);E(2.5,zap(.3,.7),.35);[E(a,lance(1.1),1.1,p) for a,p in((2.95,-.7),(3.12,.7),(3.34,-.3),(3.52,.4))]
B_(3.,boom(1.,44),1.2);E(3.,crack(.3),1.1);rocks(3.02,.7,20,.7);E(3.02,whoosh(.6,160,1600,.3),1.1);E(3.9,column(.8,.5,.1,.3),.28)
E(4.55,whoosh(.55,120,1600,.5),1.9);B_(4.80,boom(.8,40),1.25);E(4.78,crack(.35),.9);rocks(4.72,.6,46,.9);E(4.72,rumble(.7,1.2),.8)
E(5.05,wind(1.6),1.15);E(5.2,cloth(.4),.45,.4);rocks(5.4,1.,6,.2);E(6.46,whoosh(.32,300,3000,.35),1.3)
B_(6.60,boom(1.2,42),1.4);E(6.60,crack(.5),1.3);rooks=None;rocks(6.62,.8,34,.8);E(6.64,rumble(1.1),.7);E(7.0,scrape(.25,.8),.4)
E(7.65,noiseup(.85,1.,2.2),1.25);E(7.55,column(.95,.9,.12,.02),.85);[E(7.65+.09*i,zap(.09,.5+.05*i,120+20*(i%3)),.5,r.uniform(-.6,.6)) for i in range(9)]
B_(8.50,boom(2.6,30),1.9);E(8.50,crack(.7),1.6);E(8.50,column(3.3,1.25,.01,.25),1.05);rocks(8.5,1.6,70,.9);E(8.52,rumble(2.,1.3),.8);E(10.18,whoosh(.4,160,1800,.3),1.2);E(11.62,whoosh(.42,300,5200,.88),1.7)
t=T(6.1);E(12.0,lo(nz(6.1),170)*(.8+.3*np.sin(tau*.7*t))*env(t,6.1,.3,.2)*1.7,.75);B_(12.02,boom(1.6,34),.9);E(12.5,breath(.6,1.,0),.45);E(14.8,whoosh(.7,200,1800,.5),.7);E(14.9,cloth(.4),.45)
E(15.0,hum(3.,1.),.75);[E(15.1+.31*i,zap(.1,.5,90),.3,.4*(-1)**i) for i in range(7)];B_(15.95,boom(.7,52),.7);E(15.95,plate(1.),.5)
[E(17.1+.115*i,shing(.16,.5,2400+170*(i%4),5200),.55,.5*(-1)**i) for i in range(8)];[E(17.12+.115*i,crack(.05,.6),.5) for i in range(8)]
B_(18.30,boom(2.,34),1.7);E(18.30,crack(.5),1.5);E(18.30,lo(clang(420,1.,1.),4200),1.1);E(18.30,rail(.55,1.1),.80);E(18.80,rail(1.85,1.),.42);E(20.6,rail(3.4,1.1),.80);E(18.32,column(5.7,.8,.05,.2),.5);E(18.36,whoosh(.8,240,3600,.35),1.7);E(20.0,whoosh(.6,200,2400,.5),1.0,.4)
[E(18.6+.27*i,scrape(.2,1.,1700,7200),.16 if i<8 else .42,r.uniform(-.7,.7)) for i in range(19)];E(21.38,whoosh(.25,300,2600,.4),.8);rocks(21.5,2.,10,.3)
E(24.0,column(2.8,1.25,.02,.2),.95);E(24.0,noiseup(.45,1.,1.4,500,4200),1.0);B_(24.0,boom(1.2,40),1.3);E(24.02,crack(.4),1.);E(24.40,scrape(1.3,1.2,240,2400),1.0,-.2);rocks(24.45,1.2,30,.7);E(24.0,rail(2.7,.7),.4);[E(24.2+.2*i,zap(.12,.8,110),.45,r.uniform(-.7,.7)) for i in range(12)]
E(26.60,whoosh(.55,420,6200,.35),1.9);E(26.70,rail(2.3,1.),.8);E(26.7,column(2.3,.8,.04,.1),.5);E(27.3,noiseup(1.68,.9,2.),1.1);[E(27.2+.36*i,whoosh(.3,300,3200,.5),.8,.6*(-1)**i) for i in range(5)];rocks(28.55,.4,14,.5)
E(28.97,whoosh(.34,420,5200,.32),1.9);E(29.04,cloth(.4,1.2),1.2);E(29.06,crack(.12),.8);E(29.2,column(2.4,.5,.05,.6),.4);[E(a,cloth(.3),.8,p) for a,p in((29.6,-.4),(30.1,.4),(30.6,-.3),(31.1,.2))];E(30.2,whoosh(.8,180,2200,.5),1.);E(31.2,whoosh(.5,300,1800,.8),1.)
E(31.72,lo(wind(1.88,1.),700),.8);E(32.0,noiseup(1.59,.9,2.6,2200,8000),1.1);E(32.0,hum(1.58,.8),.5);E(31.9,breath(.5,1.,0),.4)
B_(34.0,boom(2.4,29),2.2);B_(34.0,boom(.9,56),1.2);E(34.0,crack(.8),2.);E(34.0,lance(1.4,.3),1.2);E(34.02,column(.75,1.3,.01,.2),1.1);[E(34.01+.016*i,plate(1.2),.75,r.uniform(-.8,.8)) for i in range(20)];E(34.02,lo(clang(690,.8,1.),5200),1.0);rocks(34.02,.8,60,1.)
B_(34.75,boom(1.4,36),2.);E(34.75,crack(.5),1.8);E(34.78,scrape(.85,1.4,150,1700),1.5);E(34.78,rumble(.9,1.5),1.2);rocks(34.76,1.,80,1.1)
B_(35.60,boom(2.8,27),2.2);E(35.60,crack(.9),1.8);E(35.62,rumble(1.5,1.6),1.1);rocks(35.62,1.5,110,1.1);E(35.95,lo(boom(1.6,44),300),.6);E(36.3,wind(2.4,.9),1.0)
B_(37.62,boom(.7,48),1.1);E(37.62,crack(.25),.8);E(37.62,foot(37.62,1.2) or cloth(.25),.7);t=T(.9);E(37.72,hi(nz(.9),2600)*np.exp(-t*3.4)*np.minimum(1,t/.03)*.5,.85,.3);rocks(37.7,1.2,12,.35);E(38.40,whoosh(.4,200,1800,.4),.6);E(38.9,plate(.7),.35);E(39.0,cloth(.3),.4)
E(39.62,noiseup(.38,1.,1.5,900,7000),1.2);E(39.78,whoosh(.22,700,7000,.92),2.);[E(39.80+.05*i,lance(.6+.1*i,.09),.6,.5*(-1)**i) for i in range(4)]
# ================================================================ MIX
rm=lambda x:float(np.sqrt((x**2).mean()));vo=np.frombuffer(wave.open('voice.wav').readframes(-1),'<i2')/32768.;vo=np.pad(vo,(0,max(0,N-len(vo))))[:N].copy();SEG=json.load(open('segments.json'))
rv=np.zeros(N)
for s in SEG:
    if s['who']!='N':rv[int((s['s']-.03)*SR):int((s['e']+.03)*SR)]=1
rv=np.convolve(rv,np.hanning(480)/np.hanning(480).sum(),'same');ir=np.random.RandomState(9).normal(size=int(.22*SR))*np.exp(-T(.22)*22);ir[:int(.012*SR)]=0;R0=vo*rv   # open air: only a short slap off the monoliths, so no tail reaches the silence
rw=lo(hi(fftconvolve(R0,ir)[:N],250),3400);k_=(R0**2).sum();rw*=.20*np.sqrt(k_/max(1e-9,(rw**2).sum())) if k_>0 else 0
wet=np.stack([fftconvolve(fx[:,c]*.9+mus[:,c]*.6,np.random.RandomState(3+c).normal(size=int(1.7*SR))*np.exp(-T(1.7)*3.6),'full')[:N+PADN] for c in(0,1)],1);wet=np.stack([lo(hi(wet[:,c],260),4600) for c in(0,1)],1);wet*=.16*rm(fx[:N])/rm(wet[:N])*1.8
a34=int(34*SR);wet[a34:a34+int(.3*SR)]*=np.linspace(0,1,int(.3*SR))[:,None]**.5
mus,fx,low,wet=(b[:N] for b in(mus,fx,low,wet));mus=mus*(.120/rm(mus));k=.098/rm(fx);fx=fx*k;low=low*k;wet=wet*k
DK=10**(-3.5/20);tg=np.zeros(N,bool)
for s in SEG:tg[int(max(0,s['s'])*SR):int(s['e']*SR)]=1
AT,RL=int(.025*SR),int(.180*SR);idx=np.arange(N);nx=np.full(N,10**9);on=np.flatnonzero(tg);j=np.searchsorted(on,idx);nx[j<len(on)]=on[j[j<len(on)]]-idx[j<len(on)];pv=np.where(j>0,idx-on[np.maximum(j-1,0)],10**9)
g_=np.maximum(np.clip(1-nx/AT,0,1),np.clip(1-pv/RL,0,1));g_[tg]=1;duck=10**(-3.5*g_/20)   # exactly -3.5 dB, 25 ms in, 180 ms out
v_=vo*(.125/rm(vo[np.abs(vo)>.01]));q_=.125/rm(vo[np.abs(vo)>.01]);pres=np.tanh((v_+bp(v_,2200,5400)*.35)*1.5)/1.35+rw*q_
bed=mus*duck[:,None]*.95+low*duck[:,None]*.72+fx*(1-.36*g_)[:,None]*.80+wet*duck[:,None]
VG=1.30;g=np.ones(N)*VG;extra=np.ones(N)
for s in SEG:   # every word has to sit clearly on top
    a,b=int(s['s']*SR),int(s['e']*SR);d=20*np.log10(rm(pres[a:b])*VG/rm(bed[a:b].mean(1)));need=np.clip(10.5-d,0,10);g[max(0,a-2400):b+2400]=VG*10**(min(need,3.)/20);q=max(0,need-3.);extra[max(0,a-1200):b+2400]=10**(-q/20);print(f"{s['name']}:{d:.1f}+{need:.1f}",end='  ')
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
np.savez_compressed('stems.npz',duck=duck[::480].astype(np.float32));y=np.frombuffer(wave.open('mix.wav').readframes(-1),'<i2').reshape(-1,2);print(f'\n{I} LUFS, true peak {P} dB, gain {gain:.2f}, silence peak {abs(y[int(33.6*SR):int(34*SR)]).max()}, passes {it+1}')
