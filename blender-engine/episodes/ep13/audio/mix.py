# Sound: narration + original cinematic score + effects locked to the picture. Everything but the voice is synthesised here.
import re
s10=open('/home/claude/ep10/audio/mix.py').read();src=open('/home/claude/ep9/audio/mix.py').read()
a=src.index("# ---------- original score");b=src.index("# ---------- effects ----------");c=src.index("# hook\n")
exec(src[:a].replace("D=61.0","D=43.0").replace("default_rng(9)","default_rng(13)"));exec(src[b:c])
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
# 1 hook  2 missed  3 the plan
M_(0,horn((28,40,47,52),.6,2800,.02),.95);M_(0,taiko(1.4,44,1.2),1.1);ost(.0,1.35,(40,43),.9);M_(.15,horn((40,47,52,55),.5,3800,.005),1.0);M_(.15,taiko(1.5,46),1.1);M_(.64,horn((43,50,55,59),.7,3800,.005),1.1);M_(.64,taiko(1.6,44),1.2);M_(.64,riser(.72,300,8500),.5)
ost(1.35,2.45,(40,),.75,hi_=False);M_(1.62,taiko(1.3,50),1.);M_(1.90,taiko(1.3,46),1.);M_(2.2,strs(71,.45,.03),.7);M_(2.2,strs(76,.45,.03),.5,.3)
M_(2.72,strs(64,.75,.05),.8);M_(2.72,strs(67,.75,.05),.7,-.2);M_(2.9,riser(.56,300,6000),.35);M_(3.47,horn((40,47,52,56,59),.55,4200,.005),1.15);M_(3.47,taiko(1.5,46),1.1);M_(3.47,ding(95,1.2),.22)
# 4 Kazen (time jump)
M_(3.50,(horn((40,47,52,55),.45,3800,.005)[::-1])*1.,.9);M_(3.52,choir((64,67,71),.42,.02)[::-1],.6)
M_(3.95,bwaam(28,1.7),1.0);tense(4.0,5.7,28,.46);
for a_,ms in((4.05,(40,47,52)),(4.55,(41,48,53)),(5.02,(40,47,52,55,59))):M_(a_,horn(ms,.46 if a_<5 else .75,2400,.03),.8+.25*(a_>5));M_(a_,taiko(1.1,48,1.),.9)
M_(5.02,choir((64,67,71,76),.8,.03),1.0);M_(5.35,riser(.4,300,5000),.35)
# 5 the charge  6 the hand
ost(5.75,8.45,(40,40,43,45),1.12)
for a_,m,d_ in((5.8,64,.35),(6.2,67,.35),(6.62,71,.42),(7.05,72,.4),(7.45,76,.95)):M_(a_,strs(m,d_+.1,.03),1.15,-.15);M_(a_,strs(m+12,d_+.1,.03),.5,.25);M_(a_,horn((m-12,m-5),d_,3000,.01),.55)
M_(7.45,bwaam(28,1.),.9);M_(7.7,riser(.9,200,8000),.5)
M_(8.62,horn((29,36,41,48),1.2,3200,.005),1.25);M_(8.62,taiko(1.7,40,1.4),1.3);M_(8.62,choir((60,65,68,72),1.25,.02),1.05);ost(8.62,9.90,(41,40),.85,hi_=False)
# 7 stone beats lightning
tense(9.95,11.85,28,.62,.85);M_(9.95,strs(59,1.9,.3),.45,.2);M_(9.95,strs(60,1.9,.3),.36,-.2)
# 8 thrown  9 landed
M_(11.90,riser(.58,200,8000),.5);ost(12.48,13.7,(43,45),1.05);M_(12.48,horn((31,43,50,55),.6,3600,.005),1.15);M_(12.48,taiko(1.6,44,1.2),1.2);M_(12.5,choir((67,71,74,79),1.2,.1),.75)
M_(13.75,horn((28,40,47,52),.9,3000,.005),1.15);M_(13.75,taiko(1.7,40,1.4),1.3);tense(13.95,14.85,28,.46,.7)
# 10 cuffs off  11 thrown
ost(14.90,16.88,(40,43),.72,hi_=False)
for t_,m in((15.74,64),(16.02,67),(16.42,71)):M_(t_,stab((m-12,m-5,m),.22),.8);M_(t_,taiko(1.1,52),.9)
M_(16.45,riser(.6,300,8000),.45);ost(16.88,18.6,(45,47),1.05)
for t_,ms in((17.08,(45,52,57,60)),(17.48,(47,54,59,63))):M_(t_,horn(ms,.38,4000,.005),1.05);M_(t_,taiko(1.4,48),1.1)
for t_ in(18.72,19.02):M_(t_,taiko(1.5,44,1.),1.1)
M_(18.72,horn((40,47,52),.28,2600,.01),.8);M_(19.02,horn((40,46,52),.5,2600,.01),.8)
# 12 "Seriously?"
for j,(t_,m) in enumerate(((19.88,64),(20.10,62),(20.95,59),(21.10,52))):M_(t_,spic(m,.16),.9,(-1)**j*.2)
# 13 he was not aiming at him
for j in range(14):M_(21.27+j*.105,spic(52+[0,7,12,7][j%4],.10),.45+.05*j,-.2)
M_(21.27,strs(64,1.45,.6),.7,-.2);M_(21.27,strs(71,1.45,.6),.6,.2);M_(21.95,strs(76,.80,.3),.8);M_(21.5,riser(1.24,200,9000),.62);M_(22.2,choir((64,67,71),.55,.3),.7)
# 14 silence, then the drop
M_(23.22,horn((28,40,47,52),1.0,4200,.005),1.3);M_(23.22,taiko(1.8,40,1.4),1.4);M_(23.22,choir((64,67,71,76,79),1.4,.02),1.2);M_(23.22,sub(28,1.2),.9);ost(23.62,25.58,(40,36),1.1)
for t_,ms in((24.59,(36,43,48,52,55)),(24.95,(38,45,50,54,57))):M_(t_,horn(ms,.42 if t_<24.9 else .62,4200,.005),1.2);M_(t_,taiko(1.7,42,1.2),1.25);M_(t_,choir(tuple(m+24 for m in ms[1:4]),.6,.02),1.)
# 15 the run: climbing by steps until everything is white
ost(25.60,29.60,(40,43,45,47,48,50,52,54,55,57),1.2)
for a_,m,d_ in((25.6,64,.4),(26.02,67,.4),(26.44,71,.76),(27.2,72,.4),(27.62,74,.4),(28.04,76,.36),(28.4,78,.4),(28.82,79,.4),(29.24,83,.5)):M_(a_,strs(m,d_+.1,.03),1.25,-.15);M_(a_,strs(m+12,d_+.1,.03),.55,.25);M_(a_,horn((m-12,m-5,m-24),d_,3400,.01),.7)
M_(27.2,choir((64,67,71,76),1.2,.1),1.1);M_(28.4,choir((66,71,74,78),.7,.06),1.2);M_(29.05,choir((67,71,76,79,83),.85,.05),1.3);M_(28.2,riser(1.5,150,9500),.7);M_(29.05,taiko(1.6,42,1.2),1.2)
M_(29.66,bwaam(28,1.3),1.0)
# 16 one last time  17 nothing
tense(30.25,31.3,28,.52,.8);M_(30.3,strs(59,1.05,.3),.55);M_(30.9,riser(.48,300,5000),.35);M_(31.38,horn((40,46,52,55),.55,2600,.005),1.0);M_(31.38,taiko(1.5,46),1.1)
M_(32.95,spic(52,.16),.5);M_(33.42,spic(51,.18),.5)
# 18 glass
M_(33.95,shimmer((76,79,83,88,90),1.9),1.05);M_(34.05,choir((64,71,76),1.5,.4),.55);M_(35.0,riser(1.40,200,9500),.65)
for j in range(12):M_(35.10+j*.105,spic(52+[0,7,12,19][j%4],.10),.5+.05*j,-.2)
# 19 one kick
M_(36.42,horn((28,40,47,52,56),.5,4400,.005),1.3);M_(36.42,taiko(1.8,40,1.4),1.4);M_(36.42,choir((64,68,71,76,80),1.2,.02),1.2);M_(36.95,horn((33,40,45,52,57),.55,4400,.005),1.35);M_(36.95,taiko(1.9,38,1.5),1.5);M_(36.95,sub(33,.9),.9)
ost(37.5,38.7,(45,47),1.15);M_(37.5,horn((45,52,57,61),1.1,3800,.02),1.0);M_(37.5,choir((69,73,76,81),1.2,.05),.95);M_(38.72,horn((28,40,47,52,56,59),1.0,4000,.005),1.35);M_(38.72,taiko(1.9,38,1.6),1.5);M_(38.72,choir((64,68,71,76),1.2,.02),1.1)
# 20 E major, last word
M_(39.92,taiko(1.2,50),1.);M_(39.75,strs(64,1.9,.2),.5,-.2);M_(39.75,strs(68,1.9,.2),.45,.2);M_(39.75,strs(71,1.9,.2),.4);M_(39.75,shimmer((88,92,95),1.9),.5)
for j in range(4):M_(40.0+j*.42,taiko(.6,70,.4),.5)
M_(41.55,riser(.38,400,8000),.35);M_(41.92,horn((28,40,47,52,56,59),1.05,4400,.005),1.4);M_(41.92,taiko(1.9,40,1.4),1.5);M_(41.92,choir((64,68,71,76,80),1.05,.02),1.2);M_(41.92,stab((64,68,71,76),.4),.9);M_(41.95,shimmer((88,92,95,100),1.),.6)
# ================= effects
def rocks(t0,d,n,v=.2,f=140,up=False):   # tumbling pebbles
    for j in range(n):t_=t0+d*(r.random()**(.7 if up else 1.));E_(t_,wood(f*(1+3*r.random()),.10),v*(.4+.9*r.random()),r.uniform(-.8,.8));(E_(t_,hi(nz(.07),2500)*np.exp(-T(.07)*60),v*.5,r.uniform(-.8,.8)) if j%2 else None)
def grind(d,a=120,b_=900):t=T(d);return (lo(nz(d),a)*1.6+bp(nz(d),200,b_)*(.6+.4*np.sign(np.sin(tau*23*t+3*np.sin(tau*7*t)))))*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.15)
def glassb(t0,n,d,v=.12,lo_=88):
    for j in range(n):t_=t0+d*r.random()**1.7;E_(t_,ding(lo_+int(r.integers(0,26)),.45),v*(.4+.8*r.random()),r.uniform(-.9,.9));(E_(t_,hi(nz(.10),4200)*np.exp(-T(.10)*45),v*2.2*(.4+r.random()*.7),r.uniform(-.9,.9)))
wd=lambda t0,d,g=.12:E_(t0,bp(nz(d),220,760)*(.55+.45*np.sin(tau*.4*T(d)))*np.minimum(1,T(d)/.2)*np.minimum(1,(d-T(d))/.2),g)
wd(0,3.9,.14);wd(13.5,9.2,.12);wd(29.9,6.2,.10);wd(39.6,3.4,.10)
E_(0,whoosh(.42,300,7500)[int(.10*SR):],1.35,.4);E_(0,zap(.6,120),.28);E_(0,boom(1.0,44),1.0);E_(.12,whoosh(.50,300,7500),1.35,-.4);E_(.15,clank(520,.35),.25,-.3);E_(.16,zap(.4,140),.24);E_(.62,whoosh(.78,250,8500),1.35);E_(.62,hum(.74,160,520),.30);E_(.62,zap(.74,130),.26)
E_(1.40,whoosh(.26,400,8000),1.0,-.5);E_(1.68,whoosh(.26,400,8000),1.0,.5)
for t_,p in((1.62,-.4),(1.90,.4)):E_(t_,clank(240,1.0),.85,p);E_(t_,thunk(70,.4,.9),1.2,p);E_(t_,ding(84,1.1),.18,p);rocks(t_,.45,8,.18)
E_(3.42,whoosh(.18,500,6000),.6);E_(3.47,shing(.8),.30);E_(3.3,zap(.5,120),.12)
E_(3.42,whoosh(.52,300,9500)[::-1]*np.linspace(.2,1.3,int(SR*.52)),1.5);E_(3.60,shing(.34)[::-1],.5);E_(3.94,snap(),1.6);E_(3.945,clap(),.9);E_(3.95,boom(1.0,40),1.2);E_(3.95,grind(1.8),.75);rocks(4.05,1.6,60,.20,120,True);E_(4.6,whoosh(.45,200,2600),.7);E_(5.02,boom(1.4,38),1.5);E_(5.02,grind(.6,160,1600),.9);rocks(5.02,.6,24,.24)
for k in range(5):E_(5.82+k*.1848,thunk(105+20*(k%2),.12,.6),.75,(-1)**k*.2)
E_(5.75,whoosh(1.1,200,3200),.55);E_(6.62,thunk(70,.3,.9),1.1);E_(6.62,whoosh(.45,300,5200),1.0);E_(6.72,zap(.9,105),.24)
E_(7.40,grind(1.2,150,1400),1.15);E_(7.45,boom(1.5,36),1.3);rocks(7.45,1.1,70,.26,110);E_(7.9,whoosh(.65,150,2600),.8);E_(7.1,zap(1.3,115),.14)
E_(8.62,boom(2.0,32),2.1);E_(8.62,thunk(50,.6,1.3),1.6);E_(8.62,grind(.7,180,2200),1.2);rocks(8.62,.8,46,.30);E_(8.64,zap(.35,80),.30)
E_(9.0,grind(.95,120,700),.55);rocks(9.0,.95,30,.14);E_(9.95,grind(1.95,100,500),.32);rocks(9.95,1.9,40,.10)
E_(11.92,whoosh(.42,150,1800),.8);E_(12.05,grind(.5,150,1500),.8);E_(12.40,whoosh(.35,200,6000),1.25);E_(12.48,boom(1.8,34),1.8);rocks(12.48,.9,50,.26);E_(12.6,whoosh(1.1,300,3800)[::-1],.7)
E_(13.45,whoosh(.32,250,4200),.8);E_(13.75,boom(1.9,34),1.9);E_(13.75,thunk(60,.5,1.2),1.4);E_(13.80,skid(.50),.40);rocks(13.75,.9,40,.24)
for o in(15.74,16.02):E_(o-.03,clank(900,.18),.55);E_(o,snap(),.9);E_(o,pop(300),.35);E_(o,zap(.16,170),.24);E_(o+.03,whoosh(.36,500,4200),.45)
E_(16.42,clap(),.45);E_(16.42,clank(420,.5),.5);E_(16.42,thunk(120,.2,.6),.8);E_(16.5,zap(.35,150),.16)
for t_,p in((17.08,-.3),(17.48,.3)):E_(t_-.12,whoosh(.20,400,3600),.6,p);E_(t_,whoosh(.65,250,7500),1.25,p);E_(t_,zap(.35,130),.26,p)
E_(18.30,whoosh(.44,300,8000),1.0,-.5);E_(18.60,whoosh(.44,300,8000),1.0,.5)
for t_,p in((18.72,-.4),(19.02,.4)):E_(t_,clank(230,1.2),1.0,p);E_(t_,thunk(62,.45,1.),1.4,p);E_(t_,boom(.8,48),.9);E_(t_,ding(83,1.4),.20,p);rocks(t_,.5,12,.2)
E_(19.98,paper(.12),.30);E_(20.05,whoosh(.28,300,1600),.18)
E_(21.7,whoosh(.45,300,2600),.35);E_(21.95,hum(.78,90,700),.40);E_(22.0,zap(.72,100),.24);E_(22.35,zap(.36,150),.22)
E_(23.20,snap(),1.0);E_(23.22,thunder(2.2,1.3),1.35);E_(23.22,boom(2.4,30),2.2);E_(23.22,zap(2.3,85),.42);E_(23.24,shing(.8),.25);E_(23.3,hum(2.3,60,140),.35)
for t_ in(24.59,24.95):E_(t_-.06,whoosh(.12,800,9000),.9);E_(t_,thunder(2.0,1.6),1.5);E_(t_,boom(2.2,30),2.1);E_(t_,thunk(48,.6,1.2),1.4);E_(t_,zap(.6,70),.40);rocks(t_,.6,16,.2)
for c_,p in((25.60,0),(25.96,-.5),(26.28,.5),(26.60,-.4),(26.94,.3)):E_(c_-.05,whoosh(.34,350,9000),1.35,p);E_(c_,snap(),.8,p);E_(c_,thunk(60,.25,.8),1.0,p);M_(c_,taiko(1.4,52,.6),1.05)
for k in range(15):E_(26.0+k*.062,thunk(120+20*(k%2),.08,.6),.55,(-1)**k*.3)
E_(25.90,boom(1.5,36),1.7);E_(25.90,thunk(52,.4,1.1),1.4);E_(26.42,whoosh(.26,200,7000),1.3);E_(26.54,boom(.8,44),.9);E_(26.62,skid(.30),.35);rocks(26.62,.32,14,.2)
E_(25.6,zap(1.65,95),.34);E_(25.6,hum(1.6,90,320),.30);E_(26.94,whoosh(.30,300,9000)[::-1],.9)
for k in range(9):E_(27.2+k*.30*(1-.035*k),whoosh(.34,300,6500),1.0,(-1)**k*.75);E_(27.2+k*.30*(1-.035*k),zap(.2,110+12*k),.2,(-1)**k*.6)
E_(27.2,hum(2.6,120,900),.45);E_(27.62,whoosh(.80,400,9800),1.2);E_(28.36,boom(2.0,32),1.7);E_(28.36,bp(nz(.9),2600,8500)*np.exp(-T(.9)*3.2),.5);E_(28.36,shing(1.1),.35);E_(28.9,thunder(1.4,1.2),1.0);E_(29.05,boom(1.8,34),1.6);E_(29.05,whoosh(.9,400,7000),.8);E_(29.1,bp(nz(.9),2500,8000)*np.minimum(1,T(.9)/.3)*np.minimum(1,(.9-T(.9))/.1),.35)
E_(29.62,whoosh(.5,500,9500)[::-1],.9);E_(29.95,bp(nz(1.6),2600,7500)*np.exp(-T(1.6)*2.0),.34)
for j in range(9):E_(30.1+j*.16+r.random()*.06,ding(96+int(r.integers(0,14)),.5),.05,r.uniform(-.7,.7))
E_(31.28,whoosh(.24,300,3400),.9);E_(31.38,thunk(75,.3,.8),1.1);E_(31.38,boom(.9,46),.8);E_(32.9,whoosh(.16,400,2600),.45);E_(33.38,whoosh(.15,400,2600),.35)
E_(33.12,ding(99,.7),.12,.3);E_(33.5,clank(1900,.25),.10,.3);E_(33.96,shing(1.5),.42);E_(33.98,ding(91,1.8),.26)
for j in range(16):E_(34.1+j*.10,ding(92+[0,4,7,12,16,19][j%6],.7),.055,(-1)**j*.6)
E_(35.2,whoosh(1.15,150,5200),1.0);E_(35.35,zap(1.05,90),.30);E_(35.7,whoosh(.35,300,5200),.7,-.3);E_(36.05,whoosh(.33,350,6500),.9,.3)
E_(36.42,boom(2.4,30),2.2);E_(36.42,whoosh(1.0,500,9500)[::-1],.9);E_(36.42,hi(nz(.6),2600)*np.exp(-T(.6)*7),1.1);glassb(36.42,110,1.5,.13);E_(36.42,shing(1.6),.55);E_(36.42,clank(1500,.6),.35)
E_(36.95,boom(2.6,28),2.5);E_(36.95,thunk(50,.7,1.5),2.0);E_(36.95,thunder(1.3,1.2),.9);E_(36.95,zap(.35,75),.32)
E_(37.42,whoosh(1.25,200,6500),1.2);E_(38.28,whoosh(.36,300,8000),1.2,.4)
E_(38.72,boom(3.0,26),2.6);E_(38.72,thunk(45,.8,1.5),2.0);E_(38.72,grind(.8,200,2200),1.2);rocks(38.72,1.2,80,.34,90);E_(38.74,clank(120,1.),.35);E_(39.40,thunk(70,.35,.8),1.1);E_(39.40,lo(nz(.4),500)*np.exp(-T(.4)*9),.5);rocks(39.2,.5,14,.10)
E_(39.92,thunk(80,.3,.8),1.2);E_(39.92,boom(.8,48),.8);glassb(39.75,34,3.0,.05,94)
E_(41.72,whoosh(.20,400,5200),.8);E_(41.92,clap(),.7);E_(41.92,thunk(90,.3,.8),1.2);E_(41.92,boom(1.6,38),1.5);E_(41.92,zap(1.0,100),.24);E_(41.94,shing(.9),.3)
# ================= balance
vo=load('voice.wav')[:N];vo=np.pad(vo,(0,N-len(vo)));mus=mus[:N];fx=fx[:N]
e=np.sqrt(np.convolve(vo**2,np.ones(2400)/2400,'same'));on=np.clip(e/.035,0,1);k=int(.12*SR);on=np.convolve(on,np.hanning(k)/np.hanning(k).sum(),'same')
tl=np.arange(N)/SR;lv=np.interp(tl,[0,1.35,2.6,3.47,3.95,5.7,8.4,8.7,9.9,10.1,11.8,12.4,13.7,14.9,16.8,18.6,19.8,21.2,22.7,23.2,25.6,28.4,29.7,30.2,31.4,32.5,33.9,35.7,36.4,38.7,39.6,41.5,41.92,43],[1.1,.9,.85,1.05,1.,1.,1.1,1.2,1.,.75,.75,1.05,1.1,.8,1.05,1.,.7,.8,1.15,1.25,1.05,1.2,1.3,.8,.95,.6,.85,1.1,1.3,1.3,.85,.85,1.35,1.2])
duck=(1-.60*on)*lv;fd=1-.40*on;rm=lambda x:np.sqrt((x**2).mean());mus*=.120/rm(mus);vo=vo*(.120/rm(vo[np.abs(vo)>.01]));fx*=.100/rm(fx);vh=vo+.38*bp(vo,2200,5200)
SG_=dict(threw=1.45,plan=1.1,stone=1.35,swung=1.65,beats=1.3,arch=1.5,clip=1.3,flew=1.35,serious=1.3,aim=1.3,rods=1.9,ran=1.9,called=1.3,moved=1.05,glass=1.25,kick=2.2,last=1.25);gv=np.ones(N)
for q_ in json.load(open('segments.json')):gv[int(q_['s']*SR):int(q_['e']*SR)]=SG_.get(q_['name'],1.)
vh=vh*gv;mixd=mus*duck[:,None]*.80+fx*fd[:,None]*.72+vh[:,None]*1.42
ga=np.ones(N);a_,b_=int(22.815*SR),int(23.195*SR);n=int(.006*SR);ga[a_-n:a_]=np.linspace(1,0,n);ga[a_:b_]=0;mixd*=ga[:,None]
n=int(.10*SR);mixd[-n:]*=np.linspace(1,0,n)[:,None];mixd=np.tanh(mixd*1.05)/1.05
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
