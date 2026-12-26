# Ep 11 sound: narration + original cinematic score + effects locked to the picture. Everything but the voice is synthesised here.
import re
s10=open('/home/claude/ep10/audio/mix.py').read();src=open('/home/claude/ep9/audio/mix.py').read()
a=src.index("# ---------- original score");b=src.index("# ---------- effects ----------");c=src.index("# hook\n")
exec(src[:a].replace("D=61.0","D=49.0").replace("default_rng(9)","default_rng(11)"));exec(src[b:c])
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
# ================= score, D minor
# 1. two worlds (0 - 2.95)
q=.107
for j in range(27):
    n=[38,50,45,50,41,50,46,50][j%8];M_(j*q,spic(n+12,.12),1.05 if j%4==0 else .7,-.3);M_(j*q,spic(n+24,.10),.45,.35)
for t_,v in((0,1.),(.43,.55),(.64,.7),(.86,1.),(1.28,.6),(1.62,1.2),(1.93,.6),(2.14,.8),(2.35,1.1),(2.57,.8),(2.68,.8),(2.78,.9)):M_(t_,taiko(v),.95,r.uniform(-.2,.2))
M_(0,horn((38,45,50,53),1.5),.95);M_(1.62,horn((34,41,46,53,58),1.3),1.05);M_(0,choir((62,65,69),1.6,.06),.55);M_(1.62,choir((62,65,70,74),1.35,.05),.75)
# 2. hands open (2.95 - 4.35)
M_(2.95,shimmer((74,81,86,89),1.6),.55)
for j in range(12):M_(3.0+j*.115,chip([62,69,74,77,81,86,89,93,86,89,93,98][j],.16),.13+.012*j,(-1)**j*.5)
M_(3.3,riser(1.05,300,5200),.24);M_(3.0,sub(26,1.35),.40)
# 3. the sky is swallowed (4.35 - 6.6)
M_(4.35,choir((50,57,62,66,69,74),2.35,.05,.5),1.55);M_(4.35,horn((38,45,50,54,57),2.2,3000,.05),1.0);M_(4.35,sub(26,2.2),.95);M_(4.35,taiko(1.4,50,1.2),1.1)
for a_,m,d_ in((4.45,69,.42),(4.87,74,.42),(5.29,78,.42),(5.71,81,.85)):M_(a_,strs(m,d_+.12,.06),1.25,-.15);M_(a_,strs(m-12,d_+.12,.06),.8,.25);M_(a_,lead(m+12,d_),.12,.3)
for j in range(18):M_(4.4+j*.115,ding(86+[0,4,7,12,16,19][j%6],.6),.045,(-1)**j*.6)
# 4. Morvath (6.6 - 10.7)
M_(6.55,growl(26,1.45,130,420),1.0);M_(6.55,horn((26,38,41),1.4,900),.8)
for t_ in(6.6,7.02,7.44,7.65,7.80,7.90):M_(t_,taiko(.8,56),.8)
M_(7.35,riser(.72,150,3800),.42);M_(8.08,bwaam(26,1.3),1.15);M_(8.08,taiko(1.5,46,1.2),1.1);M_(8.7,riser(.80,240,6000),.30)
for j in range(7):M_(8.68+j*.107,spic(50+j,.12),.7,.2)
M_(9.52,bwaam(22,1.2),1.2);M_(9.52,choir((58,61,65,70),1.25,.03,.5,'oo'),1.0);M_(9.52,strs(82,1.1,.02),.5,.2)
# 5. red blades (10.7 - 14.7)
RT=[38,38,41,36,38,38,34,37]
for j in range(37):
    t_=10.72+j*q;n=RT[(j//4)%8];M_(t_,spic(n+[0,12,7,12][j%4],.12),1.1 if j%4==0 else .75,-.25);M_(t_,spic(n+12+[0,12,3,12][j%4],.10),.5,.3)
    if j%4==0:M_(t_,taiko(.95),.8);M_(t_,growl(n-12,.36,170,600),.55)
    if j%8==6:M_(t_,taiko(.6,90,.4),.6,.3)
for t_ in(11.02,11.60,12.18):M_(t_,horn((38,44,50),.30,3600,.005),.9)
for k in range(3):M_(12.98+k*.80*.5*2*.5,taiko(.9,50,.9),.8)
M_(13.0,horn((38,45),1.6,1100),.55)
# 6. his line (14.7 - 17.7)
t=T(3.0);M_(14.68,lo(saw(F(26)*np.ones(len(t)))+saw(F(26)*1.008*np.ones(len(t))),260)*np.minimum(1,t/.2)*np.minimum(1,(3.0-t)/.3)*.50);M_(14.7,choir((50,53,57),2.9,.6,.6,'oo'),.34)
for t_ in(14.72,15.58,16.44,17.0):M_(t_,taiko(.7,48,.9),.62)
# 7. unbothered (17.7 - 21.35): sly bass and finger snaps
gb=.231
for j in range(15):
    t_=17.80+j*gb
    if j%8 in(0,3,6):M_(t_,slap([26,26,29,26,24][j//3%5]+12,.22,0),1.05)
    if j%4==2:M_(t_,snap(),.45,.2)
    if j%2:M_(t_,hat(.04),.10,.3)
for a_,m in((19.42,62),(19.65,65),(19.88,69)):M_(a_,stab((m,m+3,m+7),.16,2600),.42,.15)
M_(20.95,stab((62,65,69,74),.30,3800),.55)
# 8. the clap and the crush (21.35 - 24.6)
M_(21.40,riser(.36,300,5000),.22);M_(21.76,horn((38,45,50,54),.7,3400,.01),1.0);M_(21.76,choir((62,66,69,74),1.0,.02,.4),.95);M_(21.76,taiko(1.5,46,1.2),1.1);M_(21.76,sub(26,.9),.8)
t_=22.2;k=0
while t_<23.9:
    u=(t_-22.2)/1.7;n=[50,57,62,66,69,74,78,81][k%8]+int(u*3)*2;M_(t_,spic(n,.10),.75+.5*u,(-1)**k*.4);M_(t_,chip(n+12,.08),.10+.14*u,(-1)**(k+1)*.5);k+=1;t_+=.125-.070*u
for j in range(9):u=j/8;M_(22.25+1.66*(1-(1-u)**1.7),taiko(.55+.7*u,54+14*u,.4),.8)
M_(22.2,riser(1.72,180,7000),.55);M_(22.2,choir((50,57,62,66),1.75,1.4,.03),1.0);M_(23.94,shimmer((86,90,93,98),1.4),.55);M_(23.94,ding(98,2.2),.30);M_(23.94,sub(38,.35),.6)
# 9. tiny. unbreakable. (24.6 - 26.45)
M_(24.55,shimmer((74,81,86,90),2.0),.42);M_(24.7,ding(86,1.4),.16);
for t_ in(25.46,25.86):M_(t_,taiko(.8,58),.7);M_(t_,horn((50,57,62),.22,3200,.005),.5)
# 10. a hundred hits (26.45 - 28.35)
for j in range(18):
    t_=26.46+j*q;n=[38,38,41,43][(j//4)%4];M_(t_,spic(n+[0,12,7,12][j%4],.11),1.15,-.25);M_(t_,spic(n+12,.10),.6,.3);M_(t_,taiko(.7 if j%2 else 1.,60+20*(j%2),.35),.72)
M_(26.46,horn((38,45,50,53),.8,2600),.85);M_(27.32,horn((41,48,53,57),.9,3000),.95);M_(26.46,choir((62,65,69),1.8,.05),.55)
# 11. not one scratch (28.35 - 29.75)
for j,(o,m) in enumerate(((0,38),(.35,38),(.69,41),(1.04,38))):M_(28.42+o,slap(m,.22),1.05)
for o in(.23,.69,1.15):M_(28.42+o,snap(),.45,.2)
M_(28.98,ding(98,1.2),.16,.2)
# 12. the duel (29.75 - 35.25)
t=T(3.4);M_(29.72,lo(saw(F(26)*np.ones(len(t))),220)*np.minimum(1,t/.4)*np.minimum(1,(3.4-t)/.2)*.40);M_(29.75,strs(74,1.7,.5),.7,-.2);M_(31.2,strs(77,1.9,.4),.85,.2);M_(31.2,strs(78,1.9,.8),.40,-.3)
for t_ in(29.9,30.75,31.5,32.05,32.5,32.85):M_(t_,heart(),1.1)
M_(31.3,riser(1.75,500,6500),.18)
t_=33.1;k=0
while t_<34.46:M_(t_,taiko(.6+.5*(t_-33.1)/1.4,58+(k%2)*22,.3),.85);M_(t_,spic(38+12*(k%2)+int((t_-33.1)*6),.10),1.1,(-1)**k*.3);t_+=.135-.045*(t_-33.1)/1.4;k+=1
M_(33.1,riser(1.42,200,8000),.55);M_(34.54,bwaam(38,.7),.55);M_(34.56,strs(93,.68,.02),.45);M_(34.56,shimmer((86,93),.7),.35)
# 13. time starts again (35.66 - 39.0)
M_(35.67,taiko(1.5,44,1.4),1.2);M_(35.67,choir((50,57,62,65,69),3.3,.05,.03),1.35);M_(35.67,sub(26,3.2),.75);M_(35.67,horn((38,45,50,53),1.5,1800,.05),.75)
for t_ in(36.45,37.15,37.75,38.2,38.5,38.68,38.82):M_(t_,heart() if t_<38 else taiko(.9,60,.4),1.0)
for a_,m,d_ in((35.9,69,.8),(36.7,70,.8),(37.5,74,.7),(38.2,77,.75)):M_(a_,strs(m,d_+.15,.15),1.25,-.1);M_(a_,strs(m+12,d_+.15,.15),.6,.25)
M_(37.3,riser(1.68,150,9000),.75)
# 14. the galaxy bursts: the drop (39.02 - 42.0), D major
bt=.366
M_(39.02,choir((50,57,62,66,69,74,78),3.0,.02,.5),1.75);M_(39.02,sub(26,1.45),1.1);M_(40.48,sub(31,.72),1.1);M_(41.20,sub(26,1.0),1.1);M_(39.02,horn((38,50,57,62,66),1.45,3800,.02),1.15);M_(40.48,horn((43,50,59,62,67),.72,3800,.02),1.1);M_(41.20,horn((38,45,50,57,62,66),1.3,4200,.01),1.35)
for k in range(8):
    t_=39.02+k*bt;M_(t_,kick(1.),.9);M_(t_,taiko(1.1 if k%2==0 else .7,54),.85)
    if k%2:M_(t_,clap(),.60)
    for j in range(4):M_(t_+j*bt/4,spic([50,62,57,62][j]+(5 if 4<=k<6 else 0),.09),.8,(-1)**j*.35);M_(t_+j*bt/4,chip([74,78,81,86][j]+(5 if 4<=k<6 else 0),.09),.17,(-1)**(j+1)*.5)
    M_(t_+bt/2,ohat(),.16,.3)
for o,m,l in((0,74,1.),(1,78,.5),(1.5,81,.5),(2,86,1.5),(3.5,85,.5),(4,83,1.),(5,81,1.),(6,86,2.)):M_(39.02+o*bt,lead(m,l*bt),.62,.05);M_(39.02+o*bt,strs(m,l*bt+.1,.02),1.2,-.2);M_(39.02+o*bt+.18,lead(m,l*bt*.5),.10,-.5)
M_(40.7,riser(.48,300,7000),.35)
# 15. victory, then gold (42.0 - 49)
M_(41.98,choir((50,57,62,66),1.35,.2,.6,'oo'),.55);M_(42.1,strs(78,1.0,.25),.55,.2);M_(42.1,strs(74,1.0,.25),.55,-.2);M_(42.15,ding(90,1.2),.10)
t=T(5.8);M_(43.1,lo(saw(F(21)*np.ones(len(t)))+.7*saw(F(21)*1.011*np.ones(len(t)))+.5*saw(F(28)*np.ones(len(t))),240)*np.minimum(1,t/.8)*np.minimum(1,(5.8-t)/.1)*.55)
M_(43.2,strs(81,2.0,.9),.38,.25);M_(43.2,strs(82,2.0,1.3),.32,-.25);M_(44.15,shimmer((69,74,81),1.1),.40);M_(44.3,choir((57,58,62),1.0,.6,.3,'oo'),.55)
M_(45.28,bwaam(26,1.1),.95);M_(46.18,bwaam(27,1.3),1.05)
for t_ in(45.28,45.75,46.18,46.65,47.05,47.3):M_(t_,taiko(1.,44,1.),.85)
M_(46.4,riser(1.2,120,5500),.45);M_(47.63,bwaam(26,1.35,1.2),1.55);M_(47.63,choir((50,57,62,65,69,74),1.30,.02,.06),1.65);M_(47.63,taiko(1.7,40,1.4),1.3);M_(47.63,horn((26,38,45,50,53),1.3,3600,.01),1.25)
# ================= effects
E_(0,boom(1.6,40),1.4);E_(0,thunder(1.4,1.1),.7);E_(0,zap(.7,110),.32,-.3);E_(0,shing(1.2),.16)
for j in range(9):E_(.15+j*.155,zap(.11+.08*r.random(),90+60*r.random()),.20,(-1)**j*.6);E_(.1+j*.16,clank(420+80*(j%3),.25),.07,(-1)**(j+1)*.6)
E_(1.56,whoosh(.3,300,4200),.6);E_(1.62,boom(1.9,38),1.6);E_(1.62,thunder(1.6,1.),.8)
for j in range(16):E_(1.75+j*.07,wood(120+60*(j%5),.10),.20,r.uniform(-.8,.8));E_(1.7+j*.075,clank(900+200*(j%4),.18),.045,r.uniform(-.8,.8))
E_(2.32,boom(1.,46),.8);E_(3.0,hum(1.35,90,700),.28);E_(3.32,shing(1.3),.16);E_(3.35,whoosh(.9,300,2600),.22)
E_(4.30,whoosh(1.5,160,5200),1.1);E_(4.40,boom(2.3,34),1.7);E_(4.42,shing(2.2),.24)
for j in range(20):E_(4.5+j*.09+r.uniform(0,.04),ding(90+int(r.integers(0,14)),.5),.040,r.uniform(-.8,.8))
E_(7.55,hum(.5,70,420),.30);E_(7.62,zap(.4,80),.16);E_(7.96,whoosh(.26,260,5200),1.2);E_(8.06,shing(1.),.45);E_(8.08,boom(1.4,42),1.4);E_(8.10,screech(.5),.10);E_(8.12,whoosh(1.2,400,3600),.5)
E_(8.62,whoosh(.85,200,6000),.9);E_(9.42,shing(1.4),.55);E_(9.42,screech(.7),.14);E_(9.52,boom(2.4,32),2.1);E_(9.52,thunder(2.,1.3),1.1);E_(9.54,clank(210,1.4),.55)
for j in range(26):E_(9.62+j*.04,clank(1400+300*(j%5),.22),.065*.97**j,r.uniform(-.8,.8));E_(9.7+j*.045,ding(100-j//2,.35),.040,r.uniform(-.8,.8))
for i,t_ in enumerate((11.02,11.60,12.18)):s_=(-1)**i;E_(t_-.12,whoosh(.2,500,6500),1.0,-.6*s_);E_(t_,shing(.6),.38,.2*s_);E_(t_,clank(260,.5),.45,.2*s_);E_(t_,boom(.8,54),.95);E_(t_+.02,hi(nz(.22),2500)*np.exp(-T(.22)*18),.30);E_(t_+.03,skid(.4),.16)
for j in range(11):E_(10.75+j*.19,whoosh(.16,900,6000),.16,(-1)**j*.7)
for k in range(3):t_=12.95+(k+.5)/1.25;E_(t_,thunk(58,.5,.7),1.15);E_(t_,boom(.6,50),.6);E_(t_+.02,clank(500,.25),.08)
E_(13.0,hum(1.6,60,180),.16);E_(14.92,zap(.5,70),.12,-.3);E_(15.0,hum(1.5,140,300),.09)
E_(18.60,bp(nz(.10),1200,5200)*np.hanning(int(SR*.10)),.55,-.1);E_(18.60,pop(260),.18);E_(18.92,bp(nz(.09),1400,6000)*np.hanning(int(SR*.09)),.50,-.1);E_(18.18,whoosh(.18,500,2200),.10);E_(20.98,ding(103,.9),.16,.15)
E_(21.62,whoosh(.16,300,3000),.45);E_(21.76,clap(),1.5);E_(21.76,boom(1.7,40),1.6);E_(21.78,whoosh(1.0,240,4800),.8);E_(21.80,shing(1.2),.16)
E_(22.2,hum(1.75,60,1150),.42);E_(22.2,whoosh(1.75,180,7500)[::-1][::-1],.75)
for j in range(20):E_(22.35+1.5*(j/20)**.8,whoosh(.14,800,5600),.12,(-1)**j*.7)
E_(23.93,thunk(120,.3,.4),1.1);E_(23.93,ding(93,2.4),.38);E_(23.93,ding(100,2.),.20);E_(23.95,boom(.8,58),.9);E_(24.0,shing(1.5),.14)
E_(24.6,hum(1.8,220,230),.06)
for i,t_ in enumerate((25.46,25.86)):s_=(-1)**i;E_(t_-.11,whoosh(.14,900,7000),.7,.7*s_);E_(t_,clank(620,1.2),.85,.3*s_);E_(t_,ding(96,1.4),.30,.3*s_);E_(t_,thunk(150,.2,.5),.7);E_(t_+.04,whoosh(.4,1200,5000)[::-1],.20,.6*s_)
for j in range(17):t_=26.48+j*.108;E_(t_,clank(430+90*(j%4),.30),.42,(-1)**j*.3);E_(t_,thunk(100+20*(j%3),.14,.5),.75);E_(t_-.03,whoosh(.10,900,6500),.35,(-1)**j*.5);(E_(t_,boom(.4,58),.55) if j%2==0 else None);(E_(t_,zap(.12,130),.14,.3) if j%3==0 else None)
E_(28.80,ding(105,.9),.20,.1);E_(28.4,whoosh(.5,400,1600),.12);E_(29.24,bp(nz(.35),300,1200)*np.hanning(int(SR*.35)),.22)
t=T(3.3);E_(29.75,bp(nz(3.3),250,900)*(.6+.4*np.sin(tau*.5*t))*np.minimum(1,t/.4)*np.minimum(1,(3.3-t)/.3),.16)
E_(30.3,hum(.8,150,420),.12,-.4);E_(30.3,hum(.8,70,190),.16,.3);E_(31.15,shing(.5),.20);E_(31.15,thunk(90,.3,.4),.7);E_(32.4,shing(.7),.10)
E_(33.18,boom(1.,46),1.1);E_(33.2,whoosh(1.35,160,6500),1.0);E_(33.25,zap(1.2,75),.22)
for k in range(8):E_(33.32+k*.16,thunk(70,.25,.7),.85,(-1)**k*.2)
E_(34.40,whoosh(.18,400,7000),1.0);E_(34.54,shing(.7),.40);E_(34.54,ding(98,.6),.22);E_(34.54,thunk(140,.2,.4),.8)
# after the silence
E_(35.66,boom(2.6,30),2.2);E_(35.66,clank(130,1.6),.8);E_(35.66,ding(86,2.4),.30);E_(35.68,whoosh(1.6,150,3000),.7);E_(35.8,hum(3.1,45,520),.45)
for j in range(12):E_(36.0+j*.24,zap(.14,110+20*r.random()),.10+.012*j,r.uniform(-.6,.6))
E_(38.45,whoosh(.5,200,8000),.8)
E_(39.02,boom(3.0,27),2.6);E_(39.02,thunder(2.6,1.4),1.3);E_(39.02,whoosh(1.9,200,6500),1.2);E_(39.03,shing(2.),.35);E_(39.05,clank(90,1.6),.9);E_(39.1,hum(1.3,300,90),.4)
for j in range(16):E_(39.15+j*.08,wood(90+50*(j%4),.12),.26,r.uniform(-.7,.7))
E_(40.32,whoosh(.92,240,5600),1.0,-.4);E_(41.20,boom(3.0,29),2.6);E_(41.20,thunder(2.4,1.2),1.2);E_(41.20,clank(75,1.5),1.2);E_(41.20,thunk(55,.7,1.2),1.6)
for j in range(34):E_(41.26+j*.05,wood(70+60*(j%6),.14),.34*.975**j,r.uniform(-.8,.8));(E_(41.3+j*.05,clank(700+200*(j%5),.2),.05,r.uniform(-.8,.8)) if j%2 else None)
E_(41.86,boom(1.8,34),1.3);E_(42.2,lo(nz(2.2),260)*np.exp(-T(2.2)*1.4),1.0)
t=T(5.);E_(42.6,bp(nz(5.),220,760)*(.55+.45*np.sin(tau*.33*t))*np.minimum(1,t/.8)*np.minimum(1,(5.-t)/.5),.13);E_(42.35,bp(nz(.55),500,1800)*np.hanning(int(SR*.55)),.14)
E_(43.5,hum(1.5,90,330),.18);E_(44.35,shing(1.6),.20);E_(44.4,ding(81,2.),.14)
for t_,g_ in((45.28,1.2),(46.12,1.35)):E_(t_,boom(1.5,34),g_);E_(t_,thunk(48,.7,1.),1.1);E_(t_+.02,clank(110,1.),.45)
for j in range(14):E_(45.3+j*.10,wood(80+50*(j%5),.12),.18,r.uniform(-.7,.7))
E_(46.0,screech(.9),.05);E_(46.95,clank(170,1.1),.50);E_(47.45,whoosh(.22,300,7000),.8);E_(47.63,boom(2.4,27),2.4);E_(47.63,shing(1.6),.60);E_(47.63,clank(140,1.5),.8);E_(47.63,thunder(1.4,1.),.6)
E_(48.24,ding(93,.8),.28,-.2);E_(48.22,hum(.6,200,420),.16,-.2);E_(48.24,shing(.7),.12,-.2)
# ================= balance
vo=load('voice.wav')[:N];vo=np.pad(vo,(0,N-len(vo)));mus=mus[:N];fx=fx[:N]
e=np.sqrt(np.convolve(vo**2,np.ones(2400)/2400,'same'));on=np.clip(e/.035,0,1);k=int(.12*SR);on=np.convolve(on,np.hanning(k)/np.hanning(k).sum(),'same')
tl=np.arange(N)/SR;lv=np.interp(tl,[0,2.9,3.,4.3,4.4,6.5,6.6,14.6,14.8,17.7,21.3,21.7,24.5,24.7,26.4,28.3,29.7,33.,35.2,35.6,38.9,39.0,42.0,42.2,45.2,47.5,47.6,49],[1.05,1.05,.85,.95,1.2,1.15,.95,.95,.72,.80,.85,1.05,1.05,.75,.95,.95,.85,1.,1.,1.05,1.2,1.3,1.25,.85,.85,1.,1.3,1.25])
duck=(1-.60*on)*lv;fd=1-.40*on;rm=lambda x:np.sqrt((x**2).mean());mus*=.120/rm(mus);vo=vo*(.120/rm(vo[np.abs(vo)>.01]));fx*=.100/rm(fx);vh=vo+.38*bp(vo,2200,5200)
SG_=dict(hook=1.12,split=1.15,crush=1.12,hit=1.18,lunge=2.3,slow=2.0,beat=1.18,burst=1.6,until=1.55,eye=2.0,vic=1.05,tiny=1.05);gv=np.ones(N)
for q_ in json.load(open('segments.json')):gv[int(q_['s']*SR):int(q_['e']*SR)]=SG_.get(q_['name'],1.)
vh=vh*gv;mixd=mus*duck[:,None]*.80+fx*fd[:,None]*.72+vh[:,None]*1.42
ga=np.ones(N);a_,b_=int(35.25*SR),int(35.655*SR);n=int(.006*SR);ga[a_-n:a_]=np.linspace(1,0,n);ga[a_:b_]=0;mixd*=ga[:,None]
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
