# Part 2 sound: narration + original cinematic score + effects locked to the picture. Everything but the voice is synthesised here.
import re
s10=open('/home/claude/ep10/audio/mix.py').read();src=open('/home/claude/ep9/audio/mix.py').read()
a=src.index("# ---------- original score");b=src.index("# ---------- effects ----------");c=src.index("# hook\n")
exec(src[:a].replace("D=61.0","D=52.5").replace("default_rng(9)","default_rng(12)"));exec(src[b:c])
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
q=.107
def ost(t0,t1,root,v=1.,oc=(0,12,7,12),hi_=True):
    n=int((t1-t0)/q)
    for j in range(n):
        t_=t0+j*q;m=root[(j//8)%len(root)];M_(t_,spic(m+oc[j%4],.12),(1.05 if j%4==0 else .72)*v,-.25)
        if hi_:M_(t_,spic(m+12+[0,12,3,12][j%4],.10),.48*v,.3)
        if j%4==0:M_(t_,taiko(.95),.78*v);M_(t_,growl(m-12,.36,170,600),.45*v)
        if j%8==6:M_(t_,taiko(.6,90,.4),.55*v,.3)
def heart2(t0,t1,st=.8):
    t_=t0
    while t_<t1:M_(t_,heart(),1.0);t_+=st
# 1 the eye (0-1.42)  2 gold (1.42-3.66)
M_(0,horn((26,38,45,50),1.0,2400,.02),.95);M_(0,taiko(1.4,44,1.2),1.1);M_(0,choir((50,57,62),1.1,.06),.6);M_(.05,riser(.92,200,7000),.45);M_(.98,bwaam(26,1.0),1.15);M_(.98,choir((62,65,69,74),1.1,.02),1.1);M_(.98,taiko(1.6,42,1.4),1.2)
M_(1.42,choir((50,57,62,65,69,74),2.3,.08),1.25);M_(1.42,horn((34,41,46,50,58),1.1,3000,.03),1.0);M_(2.5,horn((36,43,48,52,60),1.15,3200,.03),1.0);M_(1.42,sub(22,2.2),.8);M_(1.42,shimmer((86,89,93,98),2.2),.65)
for j in range(20):M_(1.45+j*.107,ding([86,89,93,98,101,105][j%6],.6),.055,(-1)**j*.6);M_(1.45+j*.107,spic([46,53,58,62][j%4]+(2 if j>9 else 0),.11),.9,-.2)
for t_ in(1.42,1.95,2.5,2.77,3.04):M_(t_,taiko(1.,52),.9)
# 3 the throw  4 frozen
ost(3.68,5.08,(38,41),1.);M_(4.28,horn((38,45,50,54),.8,3600,.005),1.0);M_(4.28,taiko(1.4,50),1.);M_(4.3,riser(1.2,300,8000),.40)
M_(5.52,bwaam(25,1.4),1.15);M_(5.52,strs(85,1.5,.02),.5,.2);M_(5.52,strs(86,1.5,.02),.42,-.2);M_(5.52,shimmer((85,88,92,97),1.6),.7);M_(5.52,ding(97,2.4),.4);M_(5.52,sub(25,1.3),.7)
# 5-7 Morvath; two against one
M_(6.92,riser(.22,300,3000),.3);M_(7.13,horn((26,38,45,50),1.2,3600,.01),1.25);M_(7.13,taiko(1.6,42,1.3),1.2);M_(7.13,choir((58,62,65,70),1.7,.03),1.0);ost(7.13,8.95,(38,37),1.)
M_(8.10,taiko(1.5,44,1.2),1.1);M_(8.10,bwaam(26,.9),.9);t=T(1.35);M_(8.92,lo(saw(F(26)*np.ones(len(t)))+saw(F(26)*1.01*np.ones(len(t))),280)*np.minimum(1,(1.35-t)/.1)*.5)
for t_ in(9.02,9.29,9.67,9.95):M_(t_,taiko(1.1,48,1.),.95)
M_(9.67,horn((26,33,38,44),.6,2000),.8)
# 8-10 up the skyscraper: the chase
ost(10.22,13.52,(38,38,41,43,45,45,46,48),1.12)
for a_,m,d_ in((10.3,62,.4),(10.73,65,.4),(11.16,69,.8),(12.0,70,.4),(12.43,74,.4),(12.86,77,.66)):M_(a_,strs(m,d_+.1,.03),1.2,-.15);M_(a_,strs(m+12,d_+.1,.03),.5,.25);M_(a_,horn((m-12,m-5),d_,3000,.01),.55)
M_(10.22,horn((38,45,50,53),.9,3400,.01),1.0);M_(11.85,horn((41,48,53,57),1.4,3600,.01),1.05);M_(12.6,riser(.95,200,8000),.45)
ost(13.52,14.4,(38,),.75,hi_=False);M_(13.94,ding(97,1.4),.30);M_(13.94,strs(85,.6,.02),.35)
# 11 can't look: held breath
M_(14.42,choir((62,63,69),1.35,.25,.1,'oo'),.9);M_(14.42,strs(86,1.35,.3),.6,.2);M_(14.42,strs(87,1.35,.5),.4,-.2);M_(14.42,sub(26,1.25),.6);M_(14.45,riser(1.25,400,6000),.22)
for t_ in(14.45,14.9,15.3):M_(t_,heart(),1.1)
# 12-13 the spire
M_(15.72,riser(1.0,300,7000),.3)
for j in range(9):M_(15.74+j*q,spic([50,57,62,65,69,74,77,81,86][j],.12),.95,(-1)**j*.3)
M_(16.80,horn((38,45,50,54,57),1.0,3000,.01),.9);M_(16.80,taiko(1.2,50),.9);M_(17.0,shimmer((74,78,81,86),2.0),.40)
gb=.231
for j in range(17):
    t_=17.10+j*gb
    if j%8 in(0,3,6):M_(t_,slap([26,26,29,26,31,29][j//3%6]+12,.22,0),1.0)
    if j%4==2:M_(t_,snap(),.40,.2)
    if j%2:M_(t_,hat(.04),.09,.3)
for a_,m in((18.25,62),(18.48,65),(18.71,69)):M_(a_,stab((m,m+3,m+7),.16,2600),.45,.15)
# 14 the last galaxy
M_(19.05,riser(.55,250,6000),.3);M_(19.62,choir((50,57,62,66,69,74),2.0,.04,.5),1.6);M_(19.62,horn((38,45,50,54,57),1.7,3400,.02),1.1);M_(19.62,sub(26,1.5),.95);M_(19.62,taiko(1.5,48,1.2),1.15)
for a_,m,d_ in((19.7,69,.36),(20.07,74,.36),(20.44,78,.36),(20.81,81,.75)):M_(a_,strs(m,d_+.12,.04),1.25,-.15);M_(a_,strs(m-12,d_+.12,.04),.8,.25);M_(a_,lead(m+12,d_),.14,.3)
for j in range(15):M_(19.66+j*.107,ding(86+[0,4,7,12,16,19][j%6],.6),.045,(-1)**j*.6)
# 15-16 cars, windows: climbing
for k,(t_,ch) in enumerate(((21.22,(43,50,55,59,62,67)),(22.44,(45,52,57,61,64,69)))):M_(t_,choir(tuple(x+12 for x in ch[1:]),1.25 if k==0 else 2.3,.04,.2),1.2+.2*k);M_(t_,horn(ch[:5],1.2 if k==0 else 2.2,3200,.02),.95);M_(t_,taiko(1.4,48),1.05)
for j in range(32):M_(21.24+j*.108,spic([55,62,67,71,74,71,67,62][j%8]+(2 if j>=11 else 0),.11),.85+.012*j,(-1)**j*.35);M_(21.24+j*.108,chip([79,83,86,91][j%4]+(2 if j>=11 else 0),.09),.10+.003*j,(-1)**(j+1)*.5)
for j in range(12):M_(22.55+2.1*(1-(1-j/12)**1.6),taiko(.6+.05*j,56,.4),.8)
M_(23.0,riser(1.7,250,8000),.5)
# 17-18 his eyes / don't look up
M_(24.72,strs(86,1.5,.1),.7,.2);M_(24.72,strs(87,1.5,.3),.55,-.2);M_(24.75,choir((57,58,63),1.5,.3,.1,'oo'),.8);M_(25.36,horn((37,43,49),.5,3000,.005),.8)
for t_ in(24.8,25.2,25.6,25.9,26.15):M_(t_,heart(),1.0)
M_(26.32,horn((25,37,43,49),.95,3000,.01),1.0);M_(26.32,riser(.98,300,9000),.5)
for j in range(9):M_(26.34+j*q,taiko(.6+.06*j,60,.3),.8)
# 19 snap
for j,(o,m) in enumerate(((0,38),(.35,38),(.69,41),(1.04,38))):M_(27.40+o,slap(m,.22),1.0)
M_(27.63,snap(),.4,.2);M_(28.56,shimmer((86,93,98),.8),.4);M_(28.7,riser(.94,300,9000),.55)
# 20 every window a mirror: the drop, D major
bt=.366
M_(29.64,choir((50,57,62,66,69,74,78),3.2,.02,.4),1.7);M_(29.64,horn((38,50,57,62,66),1.5,3800,.02),1.15);M_(31.10,horn((43,50,59,62,67),1.0,3800,.02),1.0);M_(29.64,sub(26,1.45),1.05);M_(31.10,sub(31,1.0),.95)
for k in range(9):
    t_=29.64+k*bt;M_(t_,kick(1.),.9);M_(t_,taiko(1.1 if k%2==0 else .7,54),.8);(M_(t_,clap(),.55) if k%2 else None);M_(t_+bt/2,ohat(),.15,.3)
    for j in range(4):M_(t_+j*bt/4,spic([50,62,57,62][j]+(5 if k>=4 else 0),.09),.8,(-1)**j*.35);M_(t_+j*bt/4,chip([74,78,81,86][j]+(5 if k>=4 else 0),.09),.16,(-1)**(j+1)*.5)
for o,m,l in((0,74,1.),(1,78,.5),(1.5,81,.5),(2,86,1.5),(3.5,85,.5),(4,83,1.),(5,81,1.),(6,78,1.),(7,83,1.8)):M_(29.64+o*bt,lead(m,l*bt),.55,.05);M_(29.64+o*bt,strs(m,l*bt+.1,.02),1.15,-.2)
M_(32.1,riser(.95,300,9000),.45)
# 22 statue  23 dust
M_(33.10,choir((50,57,62,66,69,74),1.7,.02,.6),1.6);M_(33.10,horn((26,38,50,57,62),1.6,3600,.01),1.3);M_(33.10,taiko(1.7,42,1.4),1.3);M_(33.10,sub(26,1.4),1.0);M_(33.12,ding(98,2.4),.30);M_(33.12,ding(86,2.4),.25)
M_(34.80,shimmer((93,89,86,81),1.7),.65);M_(34.80,choir((57,62,66),1.6,.2,.8,'oo'),.6)
for j in range(16):M_(34.95+j*.085,ding(105-j,.7),.06,-.6+j*.08)
# 24 he'd won
for a_,m,d_ in((36.24,66,.7),(36.94,69,.45),(37.40,74,.9)):M_(a_,strs(m,d_+.25,.12),1.0,-.1);M_(a_,strs(m-12,d_+.25,.12),.6,.2)
M_(36.24,choir((50,57,62,66),1.95,.25,.4),.75);M_(37.47,ding(98,1.4),.14)
# 25 gone
M_(38.24,strs(74,1.5,.3),.5,.2);M_(38.6,strs(73,1.1,.3),.5,-.2)
for j in range(6):M_(38.35+j*.12,ding(93-2*j,.5),.08,(-1)**j*.4)
t=T(1.5);M_(39.05,lo(saw(F(26)*np.ones(len(t))),200)*np.minimum(1,t/.3)*np.minimum(1,(1.5-t)/.1)*.45)
# 26 the dash
t_=40.12;k=0
while t_<41.62:M_(t_,taiko(.6+.5*(t_-40.12)/1.5,58+(k%2)*22,.3),.85);M_(t_,spic(38+12*(k%2)+int((t_-40.12)*6),.10),1.1,(-1)**k*.3);t_+=.135-.045*(t_-40.12)/1.5;k+=1
M_(40.12,riser(1.53,200,9000),.60);M_(40.12,horn((26,37,38),1.5,1600,.3),.8)
# 27 0.01 the other way: minor
M_(42.07,taiko(1.5,44,1.4),1.2);M_(42.07,choir((50,56,57,62,65),1.95,.05,.03),1.3);M_(42.07,sub(26,1.9),.75);M_(42.07,horn((38,44,50,53),1.4,1800,.05),.8)
for t_ in(42.8,43.2,43.5,43.7,43.84):M_(t_,taiko(.9,60,.4),.95)
for a_,m,d_ in((42.3,69,.6),(42.9,68,.6),(43.45,74,.55)):M_(a_,strs(m,d_+.12,.12),1.2,-.1);M_(a_,strs(m+12,d_+.12,.12),.6,.25)
M_(42.6,riser(1.4,150,9000),.7)
# 28 the hit
M_(44.0,bwaam(26,1.8,1.2),1.6);M_(44.0,choir((50,57,62,65,69,74),1.7,.02,.8),1.6);M_(44.0,horn((26,38,45,50,53),1.5,3600,.01),1.3);M_(44.0,taiko(1.7,40,1.4),1.3);M_(44.0,sub(26,1.2),1.0)
# 29-33 respect: slow strings, dawn, D major at the clasp
for t0,ms,d_ in((45.6,(50,57,62,65),1.9),(47.3,(46,53,58,62,65),1.5),(48.5,(48,55,60,64,67),1.3),(49.6,(43,50,55,59,62),1.0),(50.4,(45,52,57,61,64),1.1)):
    for m in ms:M_(t0,strs(m,d_+.35,.35),.62,(m-56)*.03)
for a_,m,d_ in((46.5,69,.8),(47.32,65,1.1),(48.45,67,.55),(48.95,72,.7),(49.62,71,.75),(50.37,73,.9)):M_(a_,strs(m+0,d_+.2,.15),.85,.1);M_(a_,ding(m+12,1.6),.10,-.2)
M_(47.30,taiko(1.1,42,1.2),1.0);M_(50.85,riser(.5,300,6000),.22)
M_(51.36,choir((50,57,62,66,69,74,78),1.15,.04,.45),1.75);M_(51.36,horn((38,45,50,57,62,66),1.15,3400,.03),1.2);M_(51.36,sub(26,1.1),.9);M_(51.36,taiko(1.5,46,1.2),1.1);M_(51.36,strs(86,1.14,.05),.9,-.15);M_(51.36,strs(78,1.14,.05),.8,.2);M_(51.40,shimmer((86,90,93,98),1.1),.55)
# ================= effects
E_(0,boom(1.2,42),1.0);E_(0,hum(.7,200,420),.14);E_(.36,whoosh(.55,250,6000),.9);E_(.98,shing(1.6),.60);E_(.98,boom(1.8,32),1.8);E_(.98,clank(150,1.4),.5);E_(1.05,hum(2.2,60,260),.35)
E_(1.42,whoosh(1.7,140,4200),1.0);E_(1.5,screech(1.4),.05)
for j in range(34):E_(1.5+j*.05,clank(700+260*(j%6),.35),.085,r.uniform(-.8,.8));E_(1.52+j*.05,ding(88+int(r.integers(0,16)),.5),.045,r.uniform(-.8,.8))
for t_ in(1.75,2.2,2.6):E_(t_,clank(190,.9),.35,r.uniform(-.4,.4))
E_(2.64,whoosh(.24,300,2600),.5);E_(3.04,thunk(80,.25,.7),.9);E_(3.05,skid(.25),.18)
E_(3.68,hum(.6,140,800),.30);E_(3.75,zap(.5,120),.18);E_(4.16,whoosh(.18,400,6500),1.1);E_(4.28,boom(1.4,44),1.3);E_(4.28,whoosh(1.0,300,5200),1.0);E_(4.28,shing(1.),.25)
E_(5.1,whoosh(.42,300,5000),.8);E_(5.22,screech(.35),.09);E_(5.52,clank(110,2.),1.3);E_(5.52,clank(330,1.6),.7);E_(5.52,ding(79,2.4),.45);E_(5.52,boom(1.6,38),1.5);E_(5.52,shing(1.6),.45)
for j in range(12):E_(5.66+j*.08,clank(1300+300*(j%5),.25),.08*.93**j,r.uniform(-.7,.7))
E_(6.3,clank(240,.8),.12)
E_(6.95,lo(nz(.2),300),.5);E_(7.13,boom(2.4,30),2.3);E_(7.13,thunder(2.,1.2),1.0);E_(7.15,thunk(55,.6,1.1),1.3);E_(7.2,whoosh(.9,300,5000),.9)
for j in range(20):E_(7.18+j*.05,wood(80+60*(j%6),.14),.30*.97**j,r.uniform(-.8,.8))
E_(7.95,whoosh(.16,300,5000),.8);E_(8.10,boom(1.8,34),1.9);E_(8.10,thunk(50,.6,1.1),1.4);E_(8.12,clank(260,.8),.4)
for j in range(10):E_(8.16+j*.05,clank(900+250*(j%4),.25),.08,r.uniform(-.7,.7))
E_(8.3,hum(1.7,70,190),.18,-.3);E_(9.1,clank(120,.9),.30,.3);E_(9.55,shing(.8),.28,.3);E_(9.0,hum(1.2,60,120),.16,.3)
E_(10.22,whoosh(3.3,200,2600),.55);E_(10.22,whoosh(.3,300,6000),.8)
for k in range(16):E_(10.32+k*.2094,thunk(110+20*(k%2),.12,.5),.70,(-1)**k*.2)
for i in range(30):
    if i%2==0:E_(10.42+i*.105,hi(nz(.25),2600)*np.exp(-T(.25)*16),.34,r.uniform(-.7,.7));E_(10.44+i*.105,ding(98+int(r.integers(0,12)),.35),.10,r.uniform(-.7,.7))
for j in range(20):E_(10.6+j*.145,clank(600+240*(j%5),.3),.06,r.uniform(-.8,.8))
for i,h in enumerate((12.0,12.55,13.1)):s_=(-1)**i;E_(h-.08,whoosh(.2,500,6500),1.0,-.6*s_);E_(h,shing(.6),.36,.2*s_);E_(h+.05,boom(.8,50),.95);E_(h+.05,clank(300,.5),.35,.2*s_)
for t_ in(12.2,12.7,13.2):E_(t_,thunk(45,.5,1.),.9)
E_(13.60,zap(.3,140),.3);E_(13.60,whoosh(.36,500,6000),.9);E_(13.86,screech(.2),.08);E_(13.94,clank(420,1.2),.9);E_(13.94,ding(91,1.8),.40);E_(13.94,boom(.8,55),.7)
for j in range(9):E_(14.02+j*.06,ding(100+int(r.integers(0,10)),.4),.09,r.uniform(-.6,.6))
E_(14.55,whoosh(1.1,200,3000),.55);E_(14.55,hum(1.15,220,520),.22);E_(14.55,shing(1.1),.18)
for j in range(8):E_(14.8+j*.1,clank(800+200*(j%4),.3),.06,r.uniform(-.7,.7))
E_(15.72,whoosh(.45,300,4800),.9);E_(16.05,whoosh(.35,400,3600),.5);E_(16.35,whoosh(.35,400,3600),.5);E_(16.80,clank(170,1.4),.75);E_(16.80,thunk(80,.35,.7),1.1)
t=T(4.2);E_(16.9,bp(nz(4.2),250,900)*(.6+.4*np.sin(tau*.45*t))*np.minimum(1,t/.4)*np.minimum(1,(4.2-t)/.4),.22);E_(18.55,ding(103,.9),.16,.15)
E_(18.95,hum(.7,160,700),.26);E_(19.52,whoosh(.2,300,5200),.9);E_(19.62,boom(2.2,34),1.7);E_(19.62,whoosh(1.5,160,5200),1.1);E_(19.65,shing(2.),.24)
E_(21.22,hum(3.4,45,190),.40);E_(21.24,boom(1.6,36),1.2);E_(21.3,screech(.6),.05)
for j in range(12):E_(21.3+j*.09,clank(240+80*(j%4),.4),.16,r.uniform(-.7,.7));E_(21.35+j*.09,wood(100+50*(j%5),.12),.18,r.uniform(-.7,.7))
E_(21.9,taiko(.3,40)*0+lo(nz(.7),200),.4)
for j in range(46):
    t_=22.44+j*.045;E_(t_,hi(nz(.18),2800)*np.exp(-T(.18)*20),.24*(1-.4*j/46),r.uniform(-.9,.9));E_(t_+.02,ding(94+int(r.integers(0,18)),.35),.055,r.uniform(-.9,.9))
E_(22.44,boom(1.8,38),1.4);E_(22.5,whoosh(2.1,200,6500),.9)
E_(25.36,shing(.5),.18);E_(25.38,pop(500),.10);E_(26.32,thunk(90,.3,.4),.8);E_(26.5,clank(140,.9),.30,.0);E_(26.4,hum(.9,80,260),.2)
E_(27.62,whoosh(.3,400,1800),.12);E_(28.1,hum(.45,300,900),.12);E_(28.55,snap(),1.6);E_(28.56,clap(),.7);E_(28.56,ding(100,1.6),.30);E_(28.57,boom(1.2,46),1.0);E_(28.6,shing(1.),.25)
E_(29.62,whoosh(.5,500,9000),1.1);E_(29.66,boom(2.4,30),2.0);E_(29.66,shing(2.2),.60)
for j in range(40):E_(29.68+j*.022,ding(90+(j*5)%24,.6),.075,r.uniform(-.9,.9));(E_(29.68+j*.022,clank(1500+200*(j%6),.2),.06,r.uniform(-.9,.9)) if j%2 else None)
E_(31.22,whoosh(.3,300,4000),.6);E_(31.5,clank(200,.9),.25);E_(31.9,hum(1.1,120,900),.35);E_(32.02,screech(.6),.10);E_(32.15,boom(1.4,38),1.3);E_(32.2,shing(1.2),.35)
for j in range(14):E_(32.25+j*.055,clank(500+220*(j%5),.4),.13,r.uniform(-.6,.6))
E_(33.12,clank(80,2.),1.4);E_(33.12,clank(260,1.8),.9);E_(33.12,ding(74,2.4),.45);E_(33.12,boom(2.2,30),2.1);E_(33.12,shing(1.8),.5)
E_(34.82,clank(700,.3),.35);E_(34.95,whoosh(1.3,300,4200)[::-1],.6);E_(34.95,bp(nz(1.4),900,5200)*np.minimum(1,T(1.4)/.2)*np.exp(-T(1.4)*1.6),.45)
t=T(2.2);E_(36.1,bp(nz(2.2),220,760)*(.55+.45*np.sin(tau*.4*t))*np.minimum(1,t/.5)*np.minimum(1,(2.2-t)/.5),.14)
for j in range(8):E_(36.3+j*.2,ding(98+int(r.integers(0,10)),.6),.035,r.uniform(-.7,.7))
for t_ in(38.45,38.62,38.74,38.86,38.95):E_(t_,zap(.07,150),.16)
E_(39.05,pop(180),.45);E_(39.05,whoosh(.4,300,2600)[::-1],.35);E_(39.08,ding(84,.8),.10)
E_(40.12,boom(1.2,44),1.2);E_(40.15,whoosh(1.45,160,7000),1.05);E_(40.2,zap(1.2,75),.22)
for k in range(8):E_(40.22+k*.18,thunk(70,.25,.7),.8,(-1)**k*.2)
E_(41.52,whoosh(.13,400,7000),1.0)
E_(42.06,boom(2.4,30),2.1);E_(42.06,clank(130,1.6),.7);E_(42.06,ding(86,2.),.22);E_(42.08,whoosh(1.5,150,3000),.6);E_(42.2,hum(1.75,45,520),.45)
for j in range(8):E_(42.3+j*.2,zap(.14,100+20*r.random()),.12+.012*j,r.uniform(-.6,.6))
E_(43.7,whoosh(.3,200,8000),.8);E_(44.0,boom(3.0,27),2.6);E_(44.0,thunder(2.4,1.4),1.2);E_(44.0,thunk(55,.7,1.2),1.6);E_(44.0,whoosh(1.4,200,6500),1.1);E_(44.02,shing(1.2),.30)
for j in range(12):E_(44.1+j*.07,wood(90+50*(j%4),.12),.24,r.uniform(-.7,.7))
E_(45.05,skid(.75),.45);E_(45.05,whoosh(.8,200,2600)[::-1],.6);E_(45.08,clank(300,.5),.12);E_(45.8,thunk(80,.25,.7),.7)
t=T(7.);E_(45.4,bp(nz(7.),220,760)*(.55+.45*np.sin(tau*.33*t))*np.minimum(1,t/.8)*np.minimum(1,(7.-t)/.6),.13)
E_(47.30,thunk(60,.4,.9),1.5);E_(47.30,boom(.8,48),.8);E_(48.45,bp(nz(.4),500,1800)*np.hanning(int(SR*.40)),.20)
E_(51.28,whoosh(.10,500,3000),.3);E_(51.36,clap(),.8);E_(51.36,thunk(110,.25,.5),1.1);E_(51.36,boom(1.1,44),1.1);E_(51.38,ding(98,1.1),.24);E_(51.38,shing(1.),.2)
# ================= balance
vo=load('voice.wav')[:N];vo=np.pad(vo,(0,N-len(vo)));mus=mus[:N];fx=fx[:N]
e=np.sqrt(np.convolve(vo**2,np.ones(2400)/2400,'same'));on=np.clip(e/.035,0,1);k=int(.12*SR);on=np.convolve(on,np.hanning(k)/np.hanning(k).sum(),'same')
tl=np.arange(N)/SR;lv=np.interp(tl,[0,1.4,3.7,5.5,6.9,8.9,10.2,13.5,14.4,15.7,17.0,19.0,19.6,22.4,24.7,27.3,28.4,29.6,33.0,34.7,36.2,38.2,40.1,41.6,42.1,43.9,44.0,45.4,46.5,51.2,51.36,52.5],[1.05,1.1,1.,1.05,1.05,.9,1.05,1.05,.85,.95,.8,.9,1.2,1.15,.9,.75,.9,1.3,1.25,.85,.85,.75,1.,1.05,1.05,1.12,1.12,1.0,.85,.85,1.3,1.25])
duck=(1-.60*on)*lv;fd=1-.40*on;rm=lambda x:np.sqrt((x**2).mean());mus*=.120/rm(mus);vo=vo*(.120/rm(vo[np.abs(vo)>.01]));fx*=.100/rm(fx);vh=vo+.38*bp(vo,2200,5200)
SG_=dict(eye=1.25,threw=1.1,froze=1.15,burst=1.35,two=1.15,run=1.5,hit=1.15,land=1.15,hung=1.4,cars=1.4,wind=1.6,dont=1.35,mirror=1.7,saw=1.6,statue=1.45,moving=1.5,slower=1.25,by=2.35,late=1.1);gv=np.ones(N)
for q_ in json.load(open('segments.json')):gv[int(q_['s']*SR):int(q_['e']*SR)]=SG_.get(q_['name'],1.)
vh=vh*gv;mixd=mus*duck[:,None]*.80+fx*fd[:,None]*.72+vh[:,None]*1.42
ga=np.ones(N);a_,b_=int(41.645*SR),int(42.055*SR);n=int(.006*SR);ga[a_-n:a_]=np.linspace(1,0,n);ga[a_:b_]=0;mixd*=ga[:,None]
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
