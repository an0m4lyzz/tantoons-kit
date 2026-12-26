# Sound: narration + original cinematic score + effects locked to the picture. Everything but the voice is synthesised here.
import re
s10=open('/home/claude/ep10/audio/mix.py').read();src=open('/home/claude/ep9/audio/mix.py').read()
a=src.index("# ---------- original score");b=src.index("# ---------- effects ----------");c=src.index("# hook\n")
exec(src[:a].replace("D=61.0","D=49.7").replace("default_rng(9)","default_rng(14)"));exec(src[b:c])
i0=s10.index("# ---- instruments");i1=s10.index("SC=np.ones(N+PAD)");exec("saw=lambda f:2*((np.cumsum(f)/SR)%1)-1\ndef ad(d,a,k):t=T(d);return np.minimum(1,t/a)*np.exp(-t*k)*np.minimum(1,(d-t)/.008)\n"+s10[i0:i1])
i0=s10.index("def thunder(");i1=s10.index("E_=lambda");exec(s10[i0:i1])
def choir(ms,d,a=.35,rel=.4,v='ah',b_=1.):   # voices: detuned saws through vowel formants
    t=T(d);x=0
    for m in ms:
        for q in(-.006,-.002,.003,.007):x=x+saw(F(m)*(1+q)*(1+.0035*np.sin(tau*(5+q*60)*t+m)))
    fm=((700,1100,2600) if v=='ah' else (420,820,2500));y=sum(bp(x,f*.86,f*1.16)*g for f,g in zip(fm,(1.,.7,.35)))+.10*lo(x,500);return y*np.minimum(1,t/a)*np.minimum(1,(d-t)/rel)/len(ms)**.6*.34*b_
def spic(m,d=.13,v=1.):t=T(d);x=saw(F(m)*np.ones(len(t)))+saw(F(m)*1.006*np.ones(len(t)))+.6*saw(F(m-12)*np.ones(len(t)));return (lo(x,2600)+.4*bp(x,1800,4200))*np.minimum(1,t/.006)*np.exp(-t*17)*.24*v
def strs(m,d,a=.12):t=T(d);x=sum(saw(F(m)*(1+q)*(1+.004*np.sin(tau*5.6*t+q*900))) for q in(-.005,0,.005));return lo(x,3200)*np.minimum(1,t/a)*np.minimum(1,(d-t)/.15)*.13
def taiko(v=1.,f=62,d=.7):t=T(d);return (sw(f*(1+1.2*np.exp(-t*30)))*np.exp(-t*6.5)+.5*lo(nz(d),500)*np.exp(-t*22)+.22*bp(nz(d),900,2600)*np.exp(-t*90))*v
def horn(ms,d,b_=2200,a=.03):
    t=T(d);x=0
    for m in ms:
        for q in(-.004,.004):x=x+saw(F(m)*(1+q)*(1-.02*np.exp(-t*40)))
    return (lo(x,b_)+.5*bp(x,500,1400))*np.minimum(1,t/a)*np.minimum(1,(d-t)/.12)*(.72+.28*np.exp(-t*6))/len(ms)**.65*.34
def bwaam(m,d,k=1.):t=T(d);x=sum(saw(F(m+o)*(1+q)) for o in(0,12,19) for q in(-.007,.007))*1.;e=np.minimum(1,t/.05)*np.exp(-t*1.1)*np.minimum(1,(d-t)/.3);return np.tanh(2.2*(lo(x,300+1500*0)*.8+lo(x,1100)*.5)*e*.35)*.9*k+.9*sw(F(m)*np.ones(len(t)))*e
def heart(v=1.):t=T(.5);return (sw(52*(1+.5*np.exp(-t*40)))*np.exp(-t*15)+np.where(t>.17,sw(46*np.ones(len(t)))*np.exp(-(t-.17)*17),0)*.75)*v
def shimmer(ms,d):t=T(d);return sum(sw(F(m)*(1+.002*np.sin(tau*(3+i)*t)))*(.6+.4*np.sin(tau*(.7+.3*i)*t+i)) for i,m in enumerate(ms))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.4)/len(ms)*.35
M_=lambda t,x,g=1,p=0:put(mus,t,x,g,p)
E_=lambda t,x,g=1,p=0:put(fx,t,x,g,p)
# ================= score, E minor
q=.105
def ost(t0,t1,root,v=1.,oc=(0,12,7,12),hi_=True):
    n=int((t1-t0)/q)
    for j in range(n):
        t_=t0+j*q;m=root[(j//8)%len(root)];M_(t_,spic(m+oc[j%4],.12),(1.05 if j%4==0 else .72)*v,-.25)
        if hi_:M_(t_,spic(m+12+[0,12,3,12][j%4],.10),.48*v,.3)
        if j%4==0:M_(t_,taiko(.95),.78*v);M_(t_,growl(m-12,.36,170,600),.45*v)
        if j%8==6:M_(t_,taiko(.6,90,.4),.55*v,.3)
def tense(t0,t1,m=28,st=.55,v=1.):
    t_=t0
    while t_<t1:M_(t_,heart(),.9*v);t_+=st
    t=T(t1-t0);M_(t0,lo(saw(F(m)*np.ones(len(t)))+saw(F(m)*1.008*np.ones(len(t))),260)*np.minimum(1,t/.1)*np.minimum(1,(t1-t0-t)/.1)*.42*v)

from scipy.signal import lfilter
def ks(f,d,g=.996,br=.5,seed=0):   # plucked string
    n=int(SR*d);N_=max(2,int(SR/f-.5));q=np.random.RandomState(seed+int(f));x=np.zeros(n);e=q.uniform(-1,1,N_);e=np.convolve(np.pad(e,(2,2),'wrap'),np.ones(3)/3,'valid')[:N_] if br<.6 else e;x[:N_]=e;a_=np.zeros(N_+2);a_[0]=1;a_[N_]=-g*(1-.5*(1-br)) *.5;a_[N_+1]=-g*(1-.5*(1-br))*.5;a_[N_]*=1/(1-.5*(1-br));a_[N_+1]*=1/(1-.5*(1-br));y=lfilter([1.],a_,x);return y/(abs(y).max()+1e-9)*np.minimum(1,(d-T(d))/.05)
def koto(m,d=1.3,v=1.):y=ks(F(m),d,.9965,.7);return (y+.35*hi(y,2500)*np.exp(-T(d)*9))*np.exp(-T(d)*1.5)*.30*v
def shami(m,d=.35,v=1.):y=ks(F(m),d,.985,1.);return (y*.7+bp(nz(d),900,3500)*np.exp(-T(d)*70)*.8)*np.exp(-T(d)*8)*.32*v
def twang(m,d=1.6,v=1.,wob=.03):   # a taut steel wire struck
    y=ks(F(m),d,.9988,1.)+.6*ks(F(m)*2.76,d,.9975,1.)+.35*ks(F(m)*5.4,d,.995,1.);return y*np.exp(-T(d)*2.2)*(1+.35*np.sin(tau*11*T(d))*np.exp(-T(d)*3))*.28*v
def sizzle(d,v=1.,a=.02,k=1.2):t=T(d);x=hi(nz(d),3800);c=np.repeat(r.random(int(d*240)+2)**3,SR//240+1)[:len(t)];return x*(.45+1.1*c)*np.minimum(1,t/a)*np.exp(-t*k)*np.minimum(1,(d-t)/.08)*.30*v
def splash(d=.55,v=1.):t=T(d);x=bp(nz(d),500,5200)*np.exp(-t*9)+.7*lo(nz(d),420)*np.exp(-t*18);o=np.zeros(len(t));o+=x;[o.__setitem__(slice(i,i+len(b)),o[i:i+len(b)]+b) for i,b in ((int(r.uniform(.03,d*.6)*SR),drip(r.uniform(700,2100))*.35) for _ in range(6)) if i+len(b)<=len(o)];return o*.62*v
def drip(f=1200,d=.09):t=T(d);return sw(f*(1+1.4*t/d))*np.exp(-t*38)*.6
def crackle(d,n,v=1.):   # hairline ice cracks
    o=np.zeros(int(SR*d)+4000)
    for _ in range(n):i=int(r.random()**.7*d*SR);b=hi(nz(.03),2600)*np.exp(-T(.03)*180)*r.uniform(.3,1.);o[i:i+len(b)]+=b
    return o*.8*v
def grindm(d,v=1.,f0=900,f1=2600):   # steel dragged over ridged brass
    t=T(d);f_=np.linspace(f0,f1,len(t));rd=.5+.5*np.sign(np.sin(tau*np.cumsum(46+30*np.sin(tau*2.3*t))/SR));x=bp(nz(d),700,6500)*(.35+.65*rd)+.30*sw(f_)*rd+.20*sw(f_*1.51)*rd+.15*hi(nz(d),5000);return x*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.10)*.40*v
def rainbed(d):x=hi(nz(d),1400)*.16+bp(nz(d),350,1500)*.10+lo(nz(d),180)*.12;k=np.repeat(r.random(int(d*90)+2)**6,SR//90+1)[:len(x)];return x+hi(nz(d),3500)*k*.55
def tear(d=.35):t=T(d);return hi(nz(d),1700)*np.repeat(r.random(int(d*400)+2),SR//400+1)[:len(t)]*np.exp(-t*7)*.7
def creak(d=.8,f=170):t=T(d);w_=.5+.5*np.sign(np.sin(tau*np.cumsum(f*.12*(1+1.5*t/d))/SR));return bp(saw(f*(1+.35*np.sin(tau*1.1*t)))*w_+nz(d)*.2,250,1700)*np.minimum(1,t/.1)*np.minimum(1,(d-t)/.15)*.30
def scream(m0,m1,d,v=1.):t=T(d);f=F(m0)*(F(m1)/F(m0))**(t/d)*(1+.010*np.sin(tau*7.5*t));x=sum(saw(f*(1+q_)) for q_ in(-.011,-.004,.003,.010,.018));return bp(x,700,6000)*(.75+.25*np.sin(tau*13*t))*np.minimum(1,t/(d*.6))*np.minimum(1,(d-t)/.004)*.16*v
def clus(ms,d,v=1.):t=T(d);x=sum(saw(F(m)*(1+.012*np.sin(tau*(4+.7*i)*t+i))) for i,m in enumerate(ms));return bp(x,300,4200)*np.minimum(1,t/(d*.4))*np.minimum(1,(d-t)/.2)/len(ms)**.6*.22*v
def timp(m,d=1.1):t=T(d);return (sw(F(m)*(1+.15*np.exp(-t*25)))*np.exp(-t*4)+lo(nz(d),300)*np.exp(-t*25)*.5)*.9
# ---------------- 1 the raindrop
for t_,m in((.0,64),(.42,71),(.84,67),(1.20,76),(1.50,79)):M_(t_,koto(m,1.6),.95,(-1)**int(t_*9)*.3)
M_(0,lo(saw(F(28)*np.ones(len(T(1.8)))),240)*np.minimum(1,T(1.8)/.3)*.4,.9);M_(0,shimmer((76,83,88),1.8),.6);M_(.95,riser(.85,300,9000),.55)
M_(1.80,shimmer((71,76,78,83,90),1.7),1.0);M_(1.80,sub(28,1.4),.8);M_(1.80,choir((64,71),1.6,.4,.3,'oo'),.7);M_(1.80,timp(28),.9);M_(2.70,koto(83,1.4),.6,.3);M_(2.95,koto(78,1.4),.5,-.3);M_(3.10,riser(.60,250,9500),.7)
# 2 the trap
M_(3.70,bwaam(28,1.3),.95);M_(3.70,taiko(1.6,42,1.2),1.1)
for j in range(24):M_(3.90+j*.1255,shami((40,47,52,47,43,47,55,47)[j%8]),.75 if j%4 else 1.,-.2)
M_(3.9,clus((71,72,78),2.9),.75);M_(4.82,horn((40,46,52),.8,2800,.01),1.05);M_(4.82,taiko(1.5,46),1.2);M_(5.74,horn((41,47,53,56),.9,3000,.01),1.1);M_(5.74,taiko(1.5,44),1.2);M_(6.35,riser(.55,300,8000),.6)
# 3 the charge
ost(6.90,9.66,(40,40,43,45),1.12)
for a_,m,d_ in((6.94,64,.40),(7.36,67,.40),(7.78,71,.50),(8.32,76,.36),(8.70,74,.36),(9.08,79,.58)):M_(a_,strs(m,d_+.1,.03),1.2,-.15);M_(a_,strs(m+12,d_+.1,.03),.5,.25);M_(a_,horn((m-12,m-5,m-24),d_,3200,.01),.62)
for j in range(20):M_(6.95+j*.1365,shami((52,59,64,59)[j%4]),.55,.35)
M_(8.32,taiko(1.5,46),1.1);M_(9.0,riser(.76,300,9000),.65)
# 4 the blade snaps
M_(9.78,horn((28,35,40,46),1.0,4200,.005),1.3);M_(9.78,taiko(1.8,38,1.5),1.4);M_(9.78,sub(28,1.6),1.);M_(9.85,clus((76,77,82),1.6),.75);tense(10.1,11.45,28,.62,.95);M_(10.2,strs(64,1.2,.5),.5)
# 5 Sable
tense(11.50,16.45,28,.78,.75);M_(11.5,clus((59,60,66),2.7),.85);M_(11.5,bwaam(28,1.2),.75);M_(12.42,strs(76,1.7,.6),.55,.3);M_(12.42,strs(77,1.7,.7),.45,-.3)
for t_,m in((12.0,88),(12.5,83),(12.68,89),(12.86,84),(13.04,90),(13.5,95)):M_(t_,twang(m-12,1.2),.40,(-1)**int(t_*7)*.4)
M_(14.2,clus((52,58,64),2.3),.55);M_(15.65,timp(28),.8);M_(16.05,riser(.45,200,6000),.4)
# 6 the cage: everything tightens
t_=16.5;k=0
while t_<19.55:
    M_(t_,heart(),1.);M_(t_,taiko(.8+.05*k,60,.5),.7+.03*k);k+=1;t_+=max(.24,.62-.032*k)
M_(16.5,scream(59,76,3.1),.95);M_(16.5,lo(saw(F(28)*(1+.25*T(3.1)/3.1)),300)*np.minimum(1,T(3.1)/1.5)*.45,1.);M_(17.4,clus((64,65,70,71),2.1),.85);M_(18.9,riser(.68,300,9500),.7);M_(18.30,horn((40,46,52,57),.35,3400,.005),.9)
# 7 no way out / half a sword
for t_ in(19.62,19.98,20.30,20.62,20.94,21.26,21.58):M_(t_,taiko(1.15,56,.8),1.0);M_(t_+.16,taiko(.55,84,.4),.55,.2)
M_(20.82,strs(59,1.1,.4),.45);M_(21.42,shimmer((83,88,95),.8),.6);M_(21.42,koto(88,1.),.7);M_(21.45,riser(.50,300,7000),.45)
# 8 the scrape, 9 sparks down the wires
ost(21.95,22.50,(40,),.9);M_(22.54,horn((40,47,52,56),.6,4200,.005),1.25);M_(22.54,taiko(1.8,42,1.3),1.35);M_(23.05,sub(33,1.7),.8);M_(23.05,strs(64,1.9,.5),.7,-.2);M_(23.05,strs(71,1.9,.7),.7,.2);M_(23.7,choir((64,71,76),1.25,.6),.8);M_(24.1,riser(.86,250,9500),.75)
for j in range(9):M_(23.1+j*.21,spic(52+[0,7,12][j%3],.14),.7,-.2)
ost(25.0,27.10,(45,47),1.12);M_(25.0,horn((33,45,52,57,60),.9,4200,.005),1.2);M_(25.0,taiko(1.7,42,1.2),1.3);M_(25.0,choir((69,72,76),1.1,.03),1.)
for a_,m,d_ in((25.0,69,.5),(25.52,72,.5),(26.04,74,.5),(26.56,76,.52)):M_(a_,strs(m,d_+.1,.03),1.1,-.15);M_(a_,strs(m+12,d_+.1,.03),.5,.25)
# 10 red, orange, white
for t_,ms,v in((27.20,(40,47,52),.8),(27.79,(40,47,52,55),1.),(28.62,(43,50,55,59),1.15),(29.67,(47,54,59,63,66),1.35)):M_(t_,horn(ms,.80 if t_<29 else .5,3600,.01),v);M_(t_,taiko(1.5,44,1.2),v*1.05);M_(t_,choir(tuple(m+24 for m in ms[-3:]),.7,.03),.85*v)
ost(27.20,30.10,(40,43,47),.95);M_(29.2,riser(.92,250,9800),.7)
# 11 the raindrop: strings climb until they cannot
M_(30.15,scream(71,95,3.01),1.35);M_(30.15,strs(64,3.0,.9),.5,-.2);M_(30.15,strs(76,3.0,1.4),.5,.2)
for j,t_ in enumerate((30.2,30.95,31.65,32.25,32.70,33.0)):M_(t_,heart(),1.1+.06*j)
M_(31.9,riser(1.26,200,9800),.75);M_(30.4,koto(88,1.2),.4,.3);M_(31.68,koto(95,1.2),.6)
# 12 silence, then everything
M_(33.58,horn((28,40,47,52,56),1.2,4600,.004),1.4);M_(33.58,taiko(2.,38,1.6),1.55);M_(33.58,choir((64,68,71,76,80),1.5,.02),1.25);M_(33.58,sub(28,1.4),1.);ost(33.90,35.10,(40,45),1.15)
for t_,ms in((34.36,(45,52,57,61)),(34.72,(47,54,59,63))):M_(t_,horn(ms,.34,4400,.005),1.15);M_(t_,taiko(1.5,46,1.),1.15)
M_(35.0,riser(.62,300,9500),.75)
# 13 the spiral
ost(35.62,37.20,(40,45,47,49),1.28);M_(35.62,horn((40,47,52,56,59),.7,4600,.004),1.35);M_(35.62,taiko(1.9,40,1.5),1.45);M_(35.62,choir((64,68,71,76),1.5,.02),1.15)
for a_,m,d_ in((35.62,76,.52),(36.14,80,.26),(36.40,83,.52),(36.92,81,.30),(37.24,83,.75),(38.0,85,.40),(38.42,88,.80),(39.24,85,.38),(39.62,90,.70),(40.32,92,.62)):M_(a_,strs(m-12,d_+.12,.03),1.35,-.15);M_(a_,strs(m,d_+.12,.03),.65,.25);M_(a_,horn((m-24,m-17),d_,3800,.01),.72)
M_(37.22,shimmer((80,83,88,92),1.2),.9);M_(37.22,choir((68,71,76,80),1.0,.1),1.);ost(38.0,40.90,(45,47,52,54),1.25);M_(38.40,horn((33,45,52,57,61),1.0,4600,.004),1.35);M_(38.40,taiko(1.9,40,1.5),1.45);M_(38.40,choir((69,73,76,81),1.2,.02),1.2);M_(39.62,horn((35,47,54,59,63),1.0,4600,.004),1.4);M_(39.62,taiko(1.9,40,1.5),1.45);M_(39.62,choir((71,75,78,83),1.25,.02),1.25);M_(40.2,riser(.74,300,9800),.8)
# 14 the blast, the wall, the pillar
M_(40.95,horn((28,40,47,52,56,59),1.0,4800,.004),1.5);M_(40.95,taiko(2.,36,1.7),1.65);M_(40.95,choir((64,68,71,76,80),1.2,.02),1.25);M_(40.95,sub(28,1.1),1.1);M_(41.95,horn((33,40,45,52,57),.6,4600,.004),1.4);M_(41.95,taiko(2.,36,1.6),1.55);M_(42.45,horn((28,35,40,47),1.5,2600,.004),1.35);M_(42.45,taiko(2.,34,1.8),1.6);M_(42.45,sub(28,1.6),1.1)
M_(43.0,strs(52,1.6,.5),.7);M_(43.0,strs(59,1.6,.6),.55);tense(43.1,44.4,28,.65,.5)
# 15 home
for t_,m in((44.62,64),(45.02,68),(45.42,71),(45.95,76),(46.45,75),(46.95,71),(47.45,68)):M_(t_,koto(m,1.9),.95,(-1)**int(t_*5)*.25)
M_(44.6,strs(52,3.0,.8),.55,-.2);M_(44.6,strs(59,3.0,.9),.45,.2);M_(46.2,strs(64,2.6,.8),.5);M_(46.2,strs(68,2.6,.9),.42,.3)
for t_ in(46.5,47.4):M_(t_,timp(28,1.2),.6)
M_(48.90,horn((28,40,47,52,56),.95,2400,.03),1.05);M_(48.90,taiko(1.5,42,1.4),1.15);M_(48.90,strs(64,.9,.04),.8,-.2);M_(48.90,strs(68,.9,.04),.7,.2);M_(48.90,strs(71,.9,.04),.7);M_(48.92,koto(76,.9),1.,.2);M_(48.92,shimmer((88,92,95),.85),.5)
# ================= effects
def rocks(t0,d,n,v=.2,f=140,up=False):   # tumbling pebbles
    for j in range(n):t_=t0+d*(r.random()**(.7 if up else 1.));E_(t_,wood(f*(1+3*r.random()),.10),v*(.4+.9*r.random()),r.uniform(-.8,.8));(E_(t_,hi(nz(.07),2500)*np.exp(-T(.07)*60),v*.5,r.uniform(-.8,.8)) if j%2 else None)
def grind(d,a=120,b_=900):t=T(d);return (lo(nz(d),a)*1.6+bp(nz(d),200,b_)*(.6+.4*np.sign(np.sin(tau*23*t+3*np.sin(tau*7*t)))))*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.15)
def glassb(t0,n,d,v=.12,lo_=88):
    for j in range(n):t_=t0+d*r.random()**1.7;E_(t_,ding(lo_+int(r.integers(0,26)),.45),v*(.4+.8*r.random()),r.uniform(-.9,.9));(E_(t_,hi(nz(.10),4200)*np.exp(-T(.10)*45),v*2.2*(.4+r.random()*.7),r.uniform(-.9,.9)))
wd=lambda t0,d,g=.12:E_(t0,bp(nz(d),220,760)*(.55+.45*np.sin(tau*.4*T(d)))*np.minimum(1,T(d)/.2)*np.minimum(1,(d-T(d))/.2),g)

# the rain never stops: it goes dull and far away whenever time slows down
rb=rainbed(50.2);n_=len(rb);tt=np.arange(n_)/SR;rk_=np.interp(tt,[0,1.75,1.85,3.25,3.35,3.75,9.75,9.85,11.45,11.55,23.0,23.1,24.9,25.0,30.1,30.25,33.1,33.2,33.56,33.6,37.2,37.3,37.85,37.95,38.42,38.5,39.2,39.3,41.9,42.05,44.5,44.6,49.7],[.55,.55,.08,.08,.6,1.,1.,.10,.10,.8,.8,.10,.10,.7,.7,.10,.06,0,0,.8,.8,.15,.15,.8,.8,.2,.2,.8,.8,.42,.42,1.,1.]);dl=lo(rb,520)*2.4
E_(0,rb*rk_*1.0+dl*np.clip(.55-rk_,0,1)*.6,.95);E_(.0,np.roll(rb,7919)*rk_*.6,.6,.7)
# 1
E_(0,whoosh(1.75,250,1600)*np.linspace(.3,1.,len(whoosh(1.75,250,1600))),.55);E_(.02,drip(900,.12),.5,.2);E_(1.55,whoosh(.26,500,6000),.8);E_(1.80,shing(1.6),.95);E_(1.80,twang(86,2.0),1.1,.1);E_(1.80,drip(700,.16),1.1);E_(1.81,snap(),.45);E_(1.84,boom(1.3,40),.7);E_(2.12,drip(1500,.10),.8,-.3);E_(2.30,drip(1900,.08),.6,.3);E_(2.34,ding(93,1.4),.12);E_(2.5,twang(81,1.4),.25,.4);E_(2.75,drip(2200,.07),.4,-.4);E_(3.26,whoosh(.55,300,9500),1.5);E_(3.60,snap(),.5)
# 2
E_(3.66,whoosh(.85,250,7500),1.4);
for j,t_ in enumerate((3.78,3.90,4.02,4.12,4.24,4.40)):E_(t_,twang(74+[0,5,2,9,7,12][j],.9),.42,(-1)**j*.6)
E_(4.82,snap(),.8);E_(4.82,thunder(2.0,1.5),1.35);E_(4.9,boom(1.6,34),.9);E_(4.84,shing(1.3),.5);[E_(4.84+.03*j,twang(79+j*2,1.4),.26,(-1)**j*.7) for j in range(6)];E_(5.74,thunder(1.8,1.7),1.2);E_(5.74,shing(1.1),.45);[E_(5.76+.03*j,twang(83-j*2,1.2),.24,(-1)**j*.7) for j in range(6)]
E_(3.9,hum(3.0,210,240),.10);E_(3.9,hum(3.0,317,350),.07,.5)
E_(5.16,shing(.5),.7,-.3);E_(5.18,creak(.55,240),1.0,-.3);E_(5.62,whoosh(.55,180,2200),.9,-.2);E_(6.20,thunk(80,.45,1.1),1.4);E_(6.21,splash(.8,1.6),1.4);E_(6.21,wood(240,.18),.9);E_(6.30,wood(330,.12),.5,.3);E_(6.45,splash(.4),.9,-.4);E_(6.45,whoosh(.45,250,6500),1.3);E_(6.72,whoosh(.32,180,4200),1.5);E_(6.76,splash(.5,1.3),1.2)
# 3 boots, water blade, wires whipping past
for j in range(6):t_=6.9+(j*np.pi+.25-.4)/(2*np.pi*2.35);(E_(t_,splash(.38,1.),1.15,(-1)**j*.25),E_(t_,thunk(92,.12,.7),.9,(-1)**j*.2)) if t_>6.9 else None
E_(6.92,bp(nz(1.2),500,2600)*(.6+.4*np.sin(tau*7*T(1.2)))*np.minimum(1,(1.2-T(1.2))/.2)*.5,.8);[E_(t_,whoosh(.20,600,7000),.55,p_) for t_,p_ in((7.1,.6),(7.36,-.6),(7.62,.5),(7.84,-.5))];[E_(t_,twang(84,.6),.22,p_) for t_,p_ in((7.12,.6),(7.64,-.5))]
E_(8.05,splash(.35),1.);E_(8.32,thunk(70,.3,1.),1.3);E_(8.32,splash(.6,1.4),1.3);E_(8.32,whoosh(.75,250,4200),1.25);E_(8.52,whoosh(.72,350,7000),1.35);E_(8.55,bp(nz(.70),450,3600)*np.sin(np.pi*T(.70)/.70)*.7,1.2);E_(8.62,splash(.5,1.),.6,.4);E_(9.22,whoosh(.52,300,9500),1.6);E_(9.24,bp(nz(.55),400,3800)*np.linspace(.2,1,int(SR*.55))*.6,1.1);E_(9.6,shing(.5),.5)
# 4 snap
E_(9.78,clank(700,.9),1.2);E_(9.78,snap(),1.4);E_(9.78,twang(64,2.2),1.5);E_(9.78,boom(1.8,34),1.6);E_(9.78,thunk(55,.5,1.2),1.4);E_(9.80,splash(.9,1.4),1.2);E_(9.82,shing(2.0),.8)
E_(9.84,crackle(.30,26),1.1);E_(10.02,snap(),1.2);E_(10.02,clank(1300,1.1),.8);E_(10.03,ding(88,2.2),.30);[E_(10.45+.26*j,whoosh(.24,200,1300),.55,(-1)**j*.5) for j in range(4)];[E_(10.5+.21*j,drip(900+230*j,.12),.40,(-1)**j*.5) for j in range(5)];E_(10.7,ding(95,1.2),.12)
# 5 Sable
E_(11.44,whoosh(.35,250,6500),.9);E_(11.6,creak(1.0,120),.55,-.3);E_(13.1,creak(.9,130),.40,.3)
for j,t_ in enumerate((12.0,12.46,12.60,12.74,12.88,13.05,13.45,13.62)):E_(t_,clank(2100+180*(j%4),.16),.38,(-1)**j*.3);E_(t_+.01,twang(88+[0,3,7,5][j%4],1.1),.34,(-1)**j*.5)
for t_ in(15.05,15.75):E_(t_,twang(76,1.3),.20,.4)
# 6 the cage: ratchets, zings, friction
t_=16.55;k=0
while t_<19.5:E_(t_,clank(1500+40*k,.06),.24+.012*k,(-1)**k*.5);(E_(t_,twang(78+(k*5)%17,.7),.26,(-1)**k*.6) if k%2==0 else None);k+=1;t_+=max(.065,.20-.006*k)
E_(16.5,grindm(3.05,.5,500,1900)*np.linspace(.2,1,int(SR*3.05)),.5);E_(17.0,hum(2.6,90,260),.5);E_(17.92,whoosh(.50,300,6500),1.2,.4);E_(18.28,zap(.35,150),.35);E_(18.30,tear(.28),1.1,.2);E_(18.32,sizzle(.6),.8,.2);[E_(17.4+.31*j,sizzle(.35,.7),.55,(-1)**j*.6) for j in range(7)];E_(18.05,splash(.35),.8);E_(19.40,thunk(60,.3,1.),1.1);E_(19.40,clank(900,.4),.5)
# 7 boots and fist
E_(19.66,hum(2.2,110,120),.40);E_(20.24,splash(.5),1.2);E_(20.24,thunk(95,.15,.7),.8);[E_(19.7+.27*j,sizzle(.3,.7),.5,(-1)**j*.6) for j in range(4)];E_(20.82,skid(.16),.35);E_(20.86,shing(.6),.35);[E_(20.95+.2*j,drip(1300+150*j,.08),.45) for j in range(4)];E_(21.42,ding(96,1.),.22);E_(21.42,shing(.5),.25)
# 8 the scrape
E_(22.22,whoosh(.36,300,8000),1.4);E_(22.54,clank(420,.8),1.5);E_(22.54,boom(1.5,38),1.6);E_(22.54,snap(),1.2);E_(22.54,thunk(65,.4,1.1),1.2);E_(22.55,grindm(.55,1.4,1200,3000),1.5);E_(22.58,splash(.5),.8);E_(22.6,bp(nz(.5),2500,9000)*np.exp(-T(.5)*5)*.6,1.)
E_(23.05,grindm(1.9,1.1,340,760),1.35);E_(23.05,lo(grindm(1.9,1.,200,420),900),1.2);E_(23.05,sizzle(1.9,1.2,.05,.15),1.2);E_(23.1,crackle(1.75,70,.5),.8);[E_(23.3+.33*j,ding(88+(j*5)%12,.8),.09,(-1)**j*.5) for j in range(5)];E_(24.55,whoosh(.42,250,9500)[::-1],1.1)
# 9
E_(25.0,boom(2.0,34),1.8);E_(25.0,snap(),1.);E_(25.0,whoosh(1.0,300,9000),1.4);E_(25.02,bp(nz(1.6),2400,9000)*np.exp(-T(1.6)*1.6)*.7,1.);[E_(25.05+.075*j,twang(70+(j*7)%24,.8),.38,(-1)**j*.7) for j in range(14)];[E_(25.05+.09*j,zap(.16,130+20*(j%5)),.18,(-1)**j*.6) for j in range(12)]
E_(26.05,whoosh(.85,300,9500),1.4);E_(26.05,sizzle(.9,1.3,.05,.2),1.);E_(26.05,bp(nz(.9),1800,8000)*np.linspace(.4,1,int(SR*.9))*.5,.8);E_(26.90,snap(),.9);E_(26.90,zap(.4,150),.4);E_(26.92,clank(1700,.4),.4)
# 10 the steel heats: three breaths of fire, rain boiling
for t_,v in((27.79,.8),(28.62,1.),(29.67,1.4)):E_(t_-.10,whoosh(.50,160,2600+2400*v),1.1*v);E_(t_,boom(1.5,40),1.0*v);E_(t_,sizzle(1.0,1.2),1.0*v);E_(t_,hum(.9,120*v,300*v),.45*v);E_(t_+.02,twang(64+int(6*v),1.4),.45*v)
E_(27.9,sizzle(2.2,.8,.4,.05),.9);E_(28.6,lo(nz(1.6),300)*np.minimum(1,T(1.6)/.4)*np.minimum(1,(1.6-T(1.6))/.2)*.9,.8);E_(29.60,shing(1.0),.35)
# 11
E_(30.12,whoosh(.45,200,3000)[::-1],.6);E_(30.2,hum(2.95,180,420),.35);E_(30.5,drip(500,.25),.25);E_(31.72,drip(1100,.14),1.2);E_(31.72,ding(98,1.6),.35);E_(31.73,sizzle(1.4,1.5,.005,1.0),1.3);E_(32.45,crackle(.70,40,.9),1.1);E_(32.5,creak(.6,320),.35);E_(32.9,crackle(.25,22),1.2);E_(33.05,snap(),.5)
# 12 it cracks like ice
E_(33.575,snap(),1.8);E_(33.58,boom(2.6,28),2.5);E_(33.58,twang(57,2.4),2.0);E_(33.58,twang(45,2.6),1.6);E_(33.58,thunk(46,.7,1.5),1.8);E_(33.58,hi(nz(.7),2400)*np.exp(-T(.7)*6),1.3);glassb(33.58,120,1.2,.13);E_(33.6,shing(1.6),.7);E_(33.6,crackle(.6,60),1.2);E_(33.62,thunder(1.2,1.4),.8)
E_(34.30,whoosh(.36,400,9500),1.4);[E_(34.60+.025*j,twang(80-3*j,.8),.55,(-1)**j*.6) for j in range(7)];E_(34.62,snap(),1.3);E_(34.62,clank(1500,.5),.6);E_(34.64,whoosh(.4,500,9000),.9,.5);glassb(34.64,30,.4,.10)
# 13 the spiral: a wall of roaring water and steam
E_(35.12,whoosh(.50,150,1800),.9);E_(35.2,splash(.45),.7);E_(35.62,boom(2.4,30),2.2);E_(35.62,splash(1.1,1.8),1.9);E_(35.62,whoosh(1.4,250,9500),1.6);E_(35.62,thunk(50,.6,1.3),1.5)
rw=lo(nz(5.4),700)*1.3+bp(nz(5.4),500,3200)*.55+hi(nz(5.4),3000)*.16;tq=T(5.4)+35.62;rw=rw*np.interp(tq,[35.6,35.9,37.2,37.3,37.85,37.95,38.4,38.5,39.2,39.3,40.9,41.0],[0,1.,1.,.35,.35,1.1,1.1,.40,.40,1.2,1.4,0])*(.75+.25*np.sin(tau*2.6*tq));E_(35.62,rw,1.05,-.25);E_(35.62,np.roll(rw,SR//9),.95,.35)
for j in range(20):t_=35.72+.075*j;E_(t_,twang(72+(j*5)%22,.7),.42,(-1)**j*.7);(E_(t_,snap(),.40,(-1)**j*.5),glassb(t_,5,.2,.09)) if j%2==0 else None
[E_(35.9+.33*j,whoosh(.36,300,7500),1.1,(-1)**j*.8) for j in range(4)];E_(37.22,whoosh(.5,300,6500)[::-1],.9);E_(37.24,boom(1.4,36),.9);[E_(37.35+.12*j,drip(700+260*(j%4),.12),.4,(-1)**j*.6) for j in range(5)];E_(37.80,whoosh(.55,250,9500),1.4)
E_(38.38,snap(),1.5);E_(38.40,boom(2.4,30),2.2);[E_(38.44+.022*j,twang(76-(j*3)%19,1.6),.55,(-1)**j*.7) for j in range(14)];glassb(38.42,90,.9,.13);E_(38.42,shing(1.5),.7);E_(39.22,whoosh(.45,300,9000),1.3)
E_(39.60,snap(),1.6);E_(39.62,boom(2.4,28),2.3);[E_(39.62+.02*j,twang(80-(j*5)%23,1.3),.5,(-1)**j*.7) for j in range(12)];glassb(39.62,120,1.0,.14);E_(39.62,thunder(1.1,1.4),.9);[E_(39.95+.22*j,whoosh(.30,300,9000),1.2,(-1)**j*.7) for j in range(4)];E_(40.52,clank(600,.2),.5);E_(40.52,whoosh(.18,400,4000),.7)
# 14
E_(40.94,snap(),1.8);E_(40.95,boom(3.0,26),2.8);E_(40.95,thunk(46,.8,1.6),2.2);E_(40.95,splash(1.2,2.),1.9);E_(40.95,clank(380,1.),1.3);E_(40.95,hi(nz(.8),2000)*np.exp(-T(.8)*5),1.1);glassb(40.95,60,.6,.12);E_(40.98,sizzle(.9,1.5),1.);E_(41.12,whoosh(.85,250,8500),1.7);E_(41.15,bp(nz(.8),200,900)*np.linspace(.5,1.2,int(SR*.8)),.9)
E_(41.94,snap(),1.6);E_(41.95,boom(2.6,30),2.5);E_(41.95,thunk(60,.6,1.4),2.);[E_(41.95+r.random()**1.6*.75,wood(150+500*r.random(),.16),.75,r.uniform(-.8,.8)) for _ in range(34)];[E_(41.95+.05*j,tear(.34),1.1,(-1)**j*.5) for j in range(5)];E_(41.96,creak(.5,260),.9);E_(41.97,lo(nz(.9),600)*np.exp(-T(.9)*5),1.4)
E_(42.45,boom(2.4,30),2.3);E_(42.45,thunk(44,.8,1.6),2.2);E_(42.45,wood(120,.35),1.6);E_(42.46,creak(.9,150),1.2);E_(42.5,crackle(.5,24),.9);[E_(42.5+r.random()**1.4*1.1,wood(260+700*r.random(),.10),.45,r.uniform(-.8,.8)) for _ in range(22)];E_(42.85,thunk(80,.35,.9),1.3);E_(42.86,lo(nz(.4),500)*np.exp(-T(.4)*9),.8)
E_(43.12,wood(200,.22),.9,.3);E_(43.30,wood(260,.14),.5,.3);[E_(43.05+.31*j+.05*r.random(),wood(900+260*(j%3),.10),.22,(-1)**j*.6) for j in range(5)];[E_(43.15+.29*j,zap(.10,170),.16,(-1)**j*.4) for j in range(4)];E_(43.55,clank(2400,.30),.35,-.3);E_(43.68,clank(2700,.20),.22,-.2);E_(43.3,creak(1.0,110),.35)
# 15 rain on hot steel
E_(44.55,sizzle(3.2,1.3,.08,.35),1.35);E_(46.8,sizzle(2.6,.7,.3,.7),.8)
for j in range(26):t_=44.62+j*.171;E_(t_,drip(1500+500*r.random(),.05),.28,r.uniform(-.4,.4));E_(t_+.01,sizzle(.26,1.,.004,9.),.75*(1-j/40),r.uniform(-.4,.4))
E_(45.8,whoosh(1.2,120,900),.45);E_(46.9,shing(.9),.35);E_(47.0,splash(.35,.7),.7);E_(47.05,thunk(110,.12,.5),.5);E_(48.90,boom(1.4,40),.9);E_(48.92,shing(.8),.18)
# ================= balance
vo=load('voice.wav')[:N];vo=np.pad(vo,(0,N-len(vo)));mus=mus[:N];fx=fx[:N]
e=np.sqrt(np.convolve(vo**2,np.ones(2400)/2400,'same'));on=np.clip(e/.035,0,1);k=int(.12*SR);on=np.convolve(on,np.hanning(k)/np.hanning(k).sum(),'same')
tl=np.arange(N)/SR;lv=np.interp(tl,[0,1.7,1.85,3.2,3.7,6.8,7.,9.7,9.8,10.2,11.5,14.2,14.3,16.4,17,19.5,19.7,21.9,22.5,23.1,25,27.1,27.2,30.1,30.3,33.1,33.6,35.1,35.6,41,42.5,43.2,44.5,44.7,47.3,48.8,48.95,49.7],[.85,.95,.75,.75,.95,1.,1.1,1.15,1.35,.8,.85,.8,.62,.62,.9,1.15,.85,.85,1.2,.9,1.15,1.15,.95,1.15,.8,1.25,1.4,1.2,1.35,1.4,1.3,.7,.6,.75,.7,.75,1.15,1.])
duck=(1-.58*on)*lv;fd=1-.42*on;rm=lambda x:np.sqrt((x**2).mean());mus*=.120/rm(mus);vo=vo*(.120/rm(vo[np.abs(vo)>.01]));fx*=.105/rm(fx);vh=vo+.38*bp(vo,2200,5200)
SG_=dict(drop=0.82,web=0.98,charge=0.91,snap=1.15,flex=0.78,cant=0.77,cage=1.0,noway=1.05,half=1.7,slam=0.91,blast=1.2,red=1.22,orange=1.16,white=2.12,touch=2.66,crack=2.45,spun=1.35,shatter=2.13,launch=1.67,hiss=0.76,plenty=1.09);gv=np.ones(N)
for q_ in json.load(open('segments.json')):gv[int(q_['s']*SR):int(q_['e']*SR)]=SG_.get(q_['name'],1.)
vh=vh*gv;mixd=mus*duck[:,None]*.80+fx*fd[:,None]*.72+vh[:,None]*1.42
ga=np.ones(N);a_,b_=int(33.165*SR),int(33.565*SR);n=int(.006*SR);ga[a_-n:a_]=np.linspace(1,0,n);ga[a_:b_]=0;mixd*=ga[:,None]
n=int(.10*SR);mixd[-n:]*=np.linspace(1,0,n)[:,None];np.save('/tmp/fxmus.npy',np.stack([np.sqrt((fx[i*SR//2:(i+1)*SR//2]**2).mean()) if 0 else [np.sqrt((fx[i*SR//2:(i+1)*SR//2]**2).mean()),np.sqrt((mus[i*SR//2:(i+1)*SR//2]**2).mean())] for i in range(99)]));mixd=np.tanh(mixd*1.05)/1.05
def wr(f,x):
    w=wave.open(f,'wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
wr('raw.wav',mixd/abs(mixd).max()*.9)
j=subprocess.run(['ffmpeg','-hide_banner','-i','raw.wav','-af','loudnorm=I=-14:TP=-1.3:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(j[j.rindex('{'):])
gdb=-14-float(j['input_i']);x=mixd/abs(mixd).max()*.9*10**(gdb/20)
from scipy.ndimage import minimum_filter1d,uniform_filter1d
p=np.abs(x).max(1);th=10**(-2.6/20);g=np.minimum(1,th/np.maximum(p,1e-9));g=uniform_filter1d(minimum_filter1d(g,int(.008*SR)),int(.008*SR));x=x*g[:,None];wr('mix0.wav',x)
subprocess.run(['ffmpeg','-v','error','-y','-i','mix0.wav','-af','lowpass=f=17500,aresample=192000,alimiter=limit=0.80:level=0:attack=3:release=60,aresample=48000','-c:a','pcm_s16le','mix.wav'],check=True)
print('gain',round(gdb,1),'min limiter',round(float(g.min()),2))
for s in json.load(open('segments.json')):
    i,q_=int(s['s']*SR),int(s['e']*SR);v=20*np.log10(rm(vh[i:q_])*1.42+1e-9);b_=20*np.log10(rm((mus*duck[:,None]*.80+fx*fd[:,None]*.72)[i:q_].mean(1))+1e-9);print(s['name'],round(v-b_,1),end=' | ')
