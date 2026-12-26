# Ep 10 sound: narration + original score (dark arcade build -> 130 bpm funk-pop) + effects locked to the picture. All synthesised here except the narration.
import re
src=open('/home/claude/ep9/audio/mix.py').read()
a=src.index("# ---------- original score");b=src.index("# ---------- effects ----------");c=src.index("# hook\n")
exec(src[:a].replace("D=61.0","D=56.0").replace("default_rng(9)","default_rng(10)"));exec(src[b:c])
BT=60/130;B0=23.8;K=lambda k:B0+k*BT
saw=lambda f:2*((np.cumsum(f)/SR)%1)-1
def ad(d,a,k):t=T(d);return np.minimum(1,t/a)*np.exp(-t*k)*np.minimum(1,(d-t)/.008)
# ---- instruments
def kick(p=1.):t=T(.30);return (sw(48+150*np.exp(-t*42))*np.exp(-t*9)+.35*bp(nz(.30),1500,5000)*np.exp(-t*220))*p
def clap():
    t=T(.24);x=bp(nz(.24),900,4200);e=np.exp(-t*26)*.8
    for o in(0,.011,.022):e=e+np.where(t>=o,np.exp(-(t-o)*240),0)
    return x*e
def hat(d=.05,k=90):t=T(d);return hi(nz(d),7500)*np.exp(-t*k)
def ohat():t=T(.17);return hi(nz(.17),6500)*np.exp(-t*17)*np.minimum(1,(.17-t)/.03)
def slap(m,d=.22,pop=0):   # slap bass: bright click, filter closing fast
    t=T(d);f=np.full(len(t),F(m));x=.6*saw(f)+.4*np.sign(sw(f));l=lo(x,420);h=bp(x,500,2600 if not pop else 3800);return (l*1.3+h*np.exp(-t*(20 if not pop else 13))*(1.0 if not pop else 1.5)+.5*bp(nz(d),1800,5200)*np.exp(-t*170)+.55*sw(f))*ad(d,.003,4)
def stab(ms,d=.2,b_=3200):   # brass section hit
    t=T(d);o=0
    for m in ms:
        for dt in(-.006,.005):f=F(m)*(1+dt)*(1-.03*np.exp(-t*60));o=o+saw(f*np.ones(len(t)))
    x=lo(o,b_)+.5*bp(o,1200,3000);return x*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.04)*(.75+.25*np.exp(-t*12))/len(ms)**.7*.55
def lead(m,d):   # shiny synth-brass lead
    t=T(d);v=1+.006*np.sin(tau*5.8*t)*np.minimum(1,t/.18);f=F(m)*v*(1-.025*np.exp(-t*80));x=saw(f*1.004)+saw(f*.996)+.6*np.sign(sw(f*2))*.5;return (lo(x,4200)*.7+.4*bp(x,1500,4200))*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.03)*(.7+.3*np.exp(-t*7))*.42
def chip(m,d=.10):t=T(d);x=np.where((np.cumsum(np.full(len(t),F(m)))/SR)%1<.25,1.,-1.);return lo(x,7000)*np.exp(-t*14)*np.minimum(1,(d-t)/.01)*.5
def pad(ms,d):t=T(d);return sum(lo(saw(F(m)*(1+q)*np.ones(len(t))),1500) for m in ms for q in(-.004,.004))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.08)/len(ms)*.3
def tom(f=80,d=.4):t=T(d);return (sw(f*(1+.9*np.exp(-t*22)))*np.exp(-t*8)+.25*lo(nz(d),900)*np.exp(-t*40))
def sub(m,d):t=T(d);x=sw(F(m)*np.ones(len(t)));return np.tanh(1.6*x)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.05)*.7
def growl(m,d,c0,c1):t=T(d);x=saw(F(m)*np.ones(len(t)))+saw(F(m)*1.007*np.ones(len(t)));k=np.linspace(0,1,len(t))**1.5;return (lo(x,c0)*(1-k)+lo(x,c1)*k)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.02)*.4
def riser(d,a_,b_):t=T(d);n=nz(d);k=(t/d)**2;return (bp(n,a_,a_*2.5)*(1-k)+bp(n,b_*.6,b_)*k)*k+.25*sw(a_*.6*(b_/a_)**(t/d))*k
SC=np.ones(N+PAD)   # sidechain pump from the kick
def drum(k,vol=1.):
    i=int(K(k)*SR);put(mus,K(k),kick(),.80*vol);n=int(.24*SR);SC[max(0,i):i+n]=np.minimum(SC[max(0,i):i+n],np.linspace(.50,1,n)**.7)
MB=np.zeros((N+PAD,2))
def pb(t,x,g=1,p=0):put(MB,t,x,g,p)
# ---- part 1: dark dock percussion (0 .. 5)
for k in range(-51,-41):
    if (k+51)%4 in(0,):put(mus,K(k),tom(58,.6),.75)
    if (k+51)%4==2:put(mus,K(k),tom(74,.4),.42,.2);put(mus,K(k),clap(),.12,-.2)
    for h in(0,.5):put(mus,K(k+h),hat(),.05,.4)
    pb(K(k),growl(28,BT*.9,140,260),.42);pb(K(k+.5),growl(28,BT*.45,140,300),.30)
put(mus,2.6,riser(2.0,180,2600),.20)
# ---- part 2: the reels rise (5.0 .. 8.3): bright arcade arpeggios
ARP=[(64,67,71,76),(60,64,67,72),(62,66,69,74),(59,63,66,71)]
for k in range(-41,-34):
    ch=ARP[((k+41)//2)%4]
    for j in range(4):pb(K(k+j/4),chip(ch[j]+12,.12),.30,(-1)**j*.45);pb(K(k+j/4)+.17,chip(ch[j]+12,.10),.10,(-1)**(j+1)*.6)
    drum(k,.75);pb(K(k),sub([40,36,38,35][((k+41)//2)%4],BT*.9),.42);put(mus,K(k+.5),ohat(),.09,.3)
    if k%2==0:put(mus,K(k),clap(),.30)
# ---- part 3: fight beat (8.3 .. 23.4), tension climbs with the slot ticks
RT=[28,28,31,26]
for k in range(-34,-1):
    if K(k)>23.36:break
    u=(k+34)/33;r_=RT[((k+34)//4)%4];brk=K(k)>21.95
    if not brk:
        drum(k,.70)
        for h,w in((0,1),(.5,.8),(.75,.6)):pb(K(k+h),growl(r_+(12 if h==.75 else 0),BT*(.45 if h<.75 else .22),180+300*u,420+1500*u),.40*w)
        if k%2==1:put(mus,K(k),clap(),.34)
        for h in(0,.25,.5,.75):put(mus,K(k+h),hat(.04),.055*(1.3 if h==.5 else .8),.35)
        if (k+34)%8 in(0,3,6):put(mus,K(k),stab((52,55,59),.16,1800),.30,.15)
        if u>.45:
            for j in range(4):pb(K(k+j/4),chip([64,67,71,74][(j+k)%4]+(12 if u>.75 else 0),.07),.10+.07*u,(-1)**j*.5)
    else:pb(K(k),sub(28,BT*.8),.22);put(mus,K(k),tom(50,.5),.20)
put(mus,17.0,riser(1.4,300,3500),.14);put(mus,21.3,riser(2.08,220,5200),.20)
# ---- part 4: FEVER
CH=[(41,(60,65,69)),(43,(59,62,67)),(40,(59,64,67)),(45,(60,64,69))]   # F G Em Am
H1=[(0,72,.45),(.5,69,.45),(1.5,72,.45),(2,74,.45),(2.5,72,.45),(3.5,67,.45),(4,71,.45),(4.5,74,.45),(5.5,76,.45),(6,74,.9),(7.5,71,.45),(8,67,.45),(8.5,71,.45),(9.5,76,.45),(10,74,.45),(10.5,71,.45),(11.5,67,.45),(12,69,.45),(12.5,72,.45),(13.5,76,.45),(14,81,.95),(15.5,79,.45)]
H2=[(0,77,.45),(.5,76,.45),(1.5,74,.45),(2,72,.45),(2.5,74,.45),(3.5,76,.45),(4,74,.45),(4.5,71,.45),(5.5,67,.45),(6,71,.45),(6.5,74,.9),(8,76,.45),(8.5,79,.45),(9.5,76,.45),(10,74,.45),(10.5,76,.45),(11.5,71,.45),(12,72,.45),(12.5,76,.45),(13,81,.45),(13.5,79,.45),(14,76,.45),(14.5,74,.45),(15,72,.9)]
BL=[(0,0,0),(.5,12,1),(.75,0,0),(1.25,0,0),(1.5,12,1),(2,0,0),(2.5,7,0),(2.75,12,1),(3.25,10,0),(3.5,12,1)]
# the drop: bells and one held chord, then the band
for i,k in enumerate(range(0,4)):
    drum(k,.95);put(mus,K(k),clap(),.42) if k%2 else None
    for j in range(4):pb(K(k+j/4),chip([77,81,84,89][j]+(0 if k<2 else 2),.12),.26,(-1)**j*.5)
put(mus,K(0),stab((53,60,65,69,72),1.5,3600),.62);put(mus,K(0),sub(29,1.5),.9);put(mus,K(2),stab((55,62,67,71,74),.8,3600),.60);put(mus,K(2),sub(31,.8),.8)
for j in range(6):put(mus,K(3+j/6),tom(150-14*j,.2),.42,(-1)**j*.4)
END=66
for bar in range(16):
    k0=4+bar*4
    if k0>=END:break
    rt,tr=CH[bar%4];full=not(K(k0)>=41.0 and K(k0)<42.6)
    for q in range(4):
        k=k0+q
        if k>=END:break
        drum(k,1.);put(mus,K(k+.5),ohat(),.17,.3)
        if q%2:put(mus,K(k),clap(),.62);put(mus,K(k),bp(nz(.12),180,900)*np.exp(-T(.12)*30),.35)
        for h in(.25,.75):put(mus,K(k+h),hat(.04),.075,-.3)
        for j in range(4):pb(K(k+j/4),chip((tr+(tr[0]+12,))[(j*3+q)%4]+12,.09),.085,(-1)**j*.6)
    for h,m,p_ in BL:
        if k0+h<END:pb(K(k0+h),slap(rt-12+m if rt>43 else rt+m,.20 if h%1 else .24,p_),.80)
    for h,l in((0,.20),(.75,.12),(2.5,.24)) if bar%2==0 else((0,.20),(1.5,.12),(1.75,.12),(3,.30)):
        if k0+h<END:put(mus,K(k0+h),stab(tr+(tr[0]+12,),l),.50,-.2);put(mus,K(k0+h),stab((tr[1]+12,tr[2]+12),l,4200),.22,.35)
    pb(K(k0),pad([m for m in tr],BT*4),.30)
for rep in range(4):
    for bt,m,l in(H1 if rep%2==0 else H2):
        k=4+rep*16+bt
        if k+l<=END+.01:put(mus,K(k),lead(m,l*BT),.50,.05);put(mus,K(k)+.19,lead(m,l*BT*.6),.09,-.5);(put(mus,K(k),lead(m+12,l*BT),.16,.3) if rep>=2 else None)
for j in range(8):put(mus,K(END-2+j/4),tom(170-13*j,.16),.36,(-1)**j*.4)
put(mus,K(END),stab((53,60,65,69,72,77),.55,5000),1.0);put(mus,K(END),slap(29,.5),1.1);put(mus,K(END),kick(),1.);put(mus,K(END),clap(),.7);put(mus,K(END),hi(nz(1.6),5000)*np.exp(-T(1.6)*3.2),.20)
for j,m in enumerate((77,81,84,89,93)):put(mus,K(END)+.10+j*.055,ding(m,1.4),.09,(-1)**j*.4)
MB*=SC[:,None];mus=mus*(.35+.65*SC[:,None])+MB
# ---- effects
def thunder(d=1.6,cr=1.):t=T(d);x=nz(d);c_=hi(x,1800)*np.exp(-t*16)*(1+.8*np.sign(np.sin(tau*37*t+3*np.sin(tau*11*t))));return cr*c_+2.4*lo(x,170)*np.exp(-t*2.6)*np.minimum(1,t/.02)+bp(x,300,1400)*np.exp(-t*7)
def zap(d=.3,f=95):t=T(d);g=(r.random(int(d*120)+2)>.35).repeat(SR//120)[:len(t)];x=np.tanh(4*saw(f*(1+.25*np.sin(tau*23*t))));return (bp(x,700,6000)*.8+.5*hi(nz(d),3000))*g*np.sin(np.pi*np.minimum(1,t/d+.05))**.5
def hum(d,f0,f1):t=T(d);f=f0+(f1-f0)*(t/d)**1.6;return (sw(f)+.6*sw(f*2.01)+.35*saw(f*1.5))*(t/d)**1.3*np.minimum(1,(d-t)/.05)
def clank(f=310,d=.7):t=T(d);return sum(a_*sw(f*h+0*t)*np.exp(-t*k) for h,a_,k in((1,1,14),(2.41,.7,11),(3.9,.6,9),(5.3,.4,13),(7.7,.25,18)))+1.2*bp(nz(d),500,3000)*np.exp(-t*60)+1.3*sw(70*(1+np.exp(-t*30)))*np.exp(-t*12)
def screech(d=.6):t=T(d);f=1500+500*np.sin(tau*9*t)+700*np.exp(-t*5);return bp(np.tanh(3*saw(f)+.8*nz(d)),1200,5200)*np.exp(-t*4.5)
def shing(d=.8):t=T(d);return sum(sw(F(m)*(1+.10*(1-np.exp(-t*16))))*np.exp(-t*(4+i)) for i,m in enumerate((88,95,100,107)))*np.minimum(1,t/.01)
def snap():t=T(.10);return bp(nz(.10),1500,4500)*np.exp(-t*85)+.7*sw(1250+0*t)*np.exp(-t*70)
def buzzer(d=.34):t=T(d);return lo(np.sign(sw(118+0*t))+np.sign(sw(125+0*t)),2400)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)*.5
def skid(d=.9):t=T(d);return (bp(nz(d),900,3200)+.6*bp(np.tanh(2*saw(620+90*np.sin(tau*31*t))),900,2600))*np.exp(-t*2.6)*np.minimum(1,t/.02)
E_=lambda t,x,g=1,p=0:put(fx,t,x,g,p)
E_(0,thunder(1.5,1.1),.85);E_(0,clank(150,.9),.55);E_(.01,screech(.7),.20,.2);E_(0,boom(1.2,44),1.1)
for j in range(7):E_(.12+j*.09,clank(480+90*(j%3),.3),.10,(-1)**j*.6)
E_(.62,splash(.8,1.),.45);E_(.60,skid(1.5),.34);E_(.62,thunk(80,.4),.8);E_(2.25,skid(.35),.16);E_(2.42,splash(.4,.6),.18,.2)
E_(2.78,whoosh(.2,500,2600),.16);E_(3.24,ding(100,.5),.08,-.3);E_(3.42,whoosh(.3,300,2400),.30)
for j in range(3):E_(3.80+j*.13,whoosh(.4,700,4800)[::-1],.13,(-1)**j*.5)
E_(4.33,sum(clap()[:int(.2*SR)]*g_ for g_ in(1,)),1.1);E_(4.33,thunk(170,.25,.5),1.0);E_(4.33,sum(sw(F(m)*np.ones(int(SR*1.6)))*np.exp(-T(1.6)*(2.2+i)) for i,m in enumerate((48,55,60,67))),.18)
E_(4.38,hum(.62,110,880),.20);E_(4.45,whoosh(.75,260,5200),1.1);E_(4.62,boom(1.5,46),1.0)
for j,m in enumerate((72,76,79,84,88,91,96)):E_(4.62+j*.055,ding(m,.7),.10,(-1)**j*.4)
E_(4.98,hum(.95,40,95),.55)
def whir(t0,t1,rate0,rate1,g=.12,p=0,f=1500):
    t=t0
    while t<t1:u=(t-t0)/(t1-t0);E_(t,tick(f+240*(int(t*50)%3)),g*(.8+.4*r.random()),p+.25*(r.random()-.5));t+=1/(rate0*(1-u)+rate1*u)
whir(5.1,8.4,26,30,.10);whir(8.4,12.9,22,22,.030);whir(12.95,17.2,22,24,.045);whir(17.7,21.9,24,30,.05)
for j in range(8):E_(5.4+j*.23,ding(84+2*(j*3%7),.4),.045,(-1)**j*.6)
# Torren charges, leaps
E_(8.5,hum(3.7,90,520),.075,-.2)
for j,q in enumerate(np.arange(8.6,12.3,.31)):E_(q,zap(.14+.10*r.random(),70+50*r.random()),.10+.10*min(1,(q-8.6)/2),r.uniform(-.6,.6))
E_(9.6,whoosh(.35,300,2200),.35);E_(9.95,thunder(.8,.6),.22);E_(12.36,whoosh(.45,250,2400),.55);E_(12.85,thunk(62,.5,.6),1.3);E_(12.85,splash(.6,1.1),.45);E_(12.86,zap(.35,80),.30)
# rule
for j in range(3):E_(13.75+j*.13,ding(84+4*j,.9),.16,-.3+.3*j);E_(13.75+j*.13,pop(500+150*j),.22)
E_(14.95,shing(.9),.09);E_(14.95,whoosh(.6,400,3000),.20);E_(16.08,hum(.3,200,900),.15);E_(16.12,clank(260,.6),.35)
for j in range(4):E_(16.4+j*.2,tick(1200),.25)
E_(17.22,buzzer(),.42);E_(17.22,thunk(90,.3,.5),.7);E_(17.70,whoosh(.75,200,4200),.9,-.3);E_(17.74,zap(.62,110),.26,-.2);E_(17.72,skid(.6),.14,-.4)
for j in range(5):E_(17.74+j*.14,thunk(95,.12,.4),.45,-.6+.2*j)
# slam
E_(18.9,whoosh(.55,180,1200),.32,-.3);E_(19.45,zap(.45,85),.22,-.3);E_(19.88,whoosh(.24,300,4200),1.0);E_(20.10,clank(120,1.1),1.2);E_(20.10,boom(1.9,38),1.6);E_(20.10,thunder(1.4,.8),.65)
for j in range(12):E_(20.18+j*.06,wood(150+40*(j%4),.09),.32*.88**j,(-1)**j*.5)
E_(20.14,splash(.9,1.4),.5,.2);E_(20.3,zap(.6,120),.18,.2);E_(21.58,screech(.4),.10);E_(21.6,clank(200,.5),.35)
E_(22.13,clank(330,.35),.55);E_(22.13,ding(84,1.2),.20);E_(22.13,boom(.35,55),.40);E_(22.92,clank(370,.35),.55);E_(22.92,ding(88,.45),.20);E_(22.92,boom(.35,55),.40)
tt=22.25;dt=.05
while tt<23.36:E_(tt,tick(1900),.26);E_(tt,wood(300,.05),.10);tt+=dt;dt*=1.16
# jackpot (picture lock 23.87)
E_(23.80,clank(420,1.),.65);E_(23.80,boom(1.8,42),.9)
for j in range(17):
    for m,p_ in((84,-.4),(91,.4)):E_(23.80+j*.10,ding(m+(j%2)*3,.5),.085,p_)
for j in range(26):E_(24.0+j*.055+r.uniform(0,.03),ding(95+int(r.integers(0,12)),.35),.035,r.uniform(-.8,.8))
for q in(24.0,24.26,24.52,24.78,25.04):E_(q,pop(300),.20,r.uniform(-.6,.6));E_(q+.05,bp(nz(.4),2000,8000)*np.exp(-T(.4)*9),.06,r.uniform(-.6,.6))
E_(25.05,riser(.38,300,5000),.35);E_(25.42,boom(2.,40),1.2);E_(25.42,whoosh(1.3,240,4200),.8);E_(25.5,skid(1.0),.22,-.4);E_(25.55,splash(.8,1.),.25,-.4);E_(25.42,shing(1.4),.12)
E_(28.04,squeak(.26),.10,.2);E_(28.04,pop(480),.30,.2)
# dance: finger snaps on the off-beat hats, healing
for k in range(13,22):E_(K(k),snap(),.26,(-1)**k*.4)
for j in range(9):E_(32.4+j*.10,ding(91+[0,3,7,10,12,15,12,19,24][j],.6),.075,(-1)**j*.5)
E_(33.1,shing(.9),.10)
# point blank
E_(33.98,whoosh(.65,220,3600),.75,-.4)
for j in range(5):E_(34.0+j*.13,thunk(95,.12,.4),.5,-.6+.13*j)
E_(34.70,skid(.3),.22,-.2);E_(34.72,hum(.52,160,1500),.22);E_(34.8,zap(.42,130),.25,-.1);E_(35.25,thunder(1.9,1.4),1.05);E_(35.25,boom(1.9,38),1.5);E_(35.25,zap(.7,70),.55,.1);E_(35.7,hi(nz(1.4),2500)*np.exp(-T(1.4)*2.6),.06,.3)
E_(37.36,whoosh(.4,300,1800),.25)
for bs in(30,31):E_(K(bs),snap(),.95,.2);E_(K(bs),wood(900,.06),.25,.2)
E_(38.62,ding(103,.7),.12,.1)
for j in range(6):E_(39.92+j*.075,ding(84+3*j,.5),.08,.1)
E_(K(36),shing(1.1),.30);E_(K(36),clap(),.4);E_(40.46,pop(420),.35,-.4);E_(40.46,squeak(.2),.06,-.4)
# louder
E_(41.8,tick(1100),.35);E_(42.02,tick(900),.35);E_(42.28,gasp(.4,700,2600),.22);E_(42.6,ding(105,.6),.09)
E_(42.7,hum(3.3,60,420),.12)
for j,q in enumerate(np.arange(43.0,45.9,.36)):E_(q,zap(.12+.10*r.random(),80+60*r.random()),.08+.03*j/2,r.uniform(-.5,.5))
E_(45.66,whoosh(.42,260,3800),.7);E_(46.05,clank(140,1.3),1.3);E_(46.05,boom(2.,40),1.6);E_(46.05,thunder(1.7,1.2),.9);E_(46.12,splash(.8,1.2),.35);E_(46.1,zap(.8,90),.45)
# storm vs fever
for i,q in enumerate((47.22,47.92,48.62)):E_(q-.16,hum(.16,300,1500),.16);E_(q,zap(.36,100+20*i),.80,(-.2,.1,.3)[i]);E_(q,thunder(.8,1.1),.42,(-.2,.1,.3)[i]);E_(q+.10,shing(.6),.12)
E_(47.72,whoosh(.55,400,3600),.35);E_(49.0,whoosh(.5,200,5200),1.0);E_(49.05,hum(.44,120,900),.25)
E_(49.50,boom(2.3,36),2.1);E_(49.50,clank(110,1.3),1.2);E_(49.50,thunk(60,.6,1.1),1.6);E_(49.50,stab((41,48,53,60),.35,5000),.5);E_(49.6,whoosh(1.1,240,3600)[::-1],.6)
for q in(50.08,50.46):E_(q,splash(.5,1.2),.50,.1);E_(q,thunk(110,.18,.6),.5)
E_(50.86,clank(95,1.2),.95);E_(50.86,boom(1.4,44),1.1);E_(50.88,splash(1.,1.4),.45);E_(50.95,screech(.3),.06)
for j in range(5):E_(51.0+j*.09,clank(330+60*(j%3),.25),.08*.85**j,(-1)**j*.6)
E_(K(66),ding(108,1.2),.16,.2);E_(54.74,ding(103,.9),.13);E_(54.26,shing(1.2),.12)
# ---- balance
vo=load('voice.wav')[:N];vo=np.pad(vo,(0,N-len(vo)));mus=mus[:N];fx=fx[:N]
e=np.sqrt(np.convolve(vo**2,np.ones(2400)/2400,'same'));on=np.clip(e/.035,0,1);k=int(.12*SR);on=np.convolve(on,np.hanning(k)/np.hanning(k).sum(),'same')
tl=np.arange(N)/SR;lv=np.interp(tl,[0,4.9,5.1,8.2,8.5,20,23.4,23.8,25.4,25.6,29.4,29.6,41.0,41.15,42.25,42.7,45.9,46.1,51.2,56],[.9,.9,.85,.85,.70,.80,.95,1.05,1.05,1.15,1.15,1.05,1.05,.42,.42,.80,.95,1.25,1.15,1.2])
# he freezes: the track goes behind a wall, then opens up again
wet=np.stack([lo(mus[:,c],420) for c in(0,1)],1);w=np.interp(tl,[41.0,41.12,42.3,45.7,46.02],[0,1,1,.35,0])[:,None];mus=mus*(1-w)+wet*1.5*w
duck=(1-.62*on)*lv;fd=1-.38*on
rm=lambda x:np.sqrt((x**2).mean());mus*=.115/rm(mus);vo=vo*(.120/rm(vo[np.abs(vo)>.01]));fx*=.105/rm(fx)
vh=vo+.35*bp(vo,2200,5200)
SG_=dict(s1=2.3,s2=1.9,s3=1.45,jack=1.3,loud=1.6,groove=1.18,fire=1.18,miss=1.15,swing=1.08)
gv=np.ones(N);xd=np.ones(N)
for q in json.load(open('segments.json')):
    i,j_=int(q['s']*SR),int(q['e']*SR);gv[i:j_]=SG_.get(q['name'],1.);xd[i:j_]=.72 if q['name'] in('s1','s2','s3','loud','groove','jack') else 1.
kk=np.hanning(int(.05*SR));xd=np.convolve(xd,kk/kk.sum(),'same');vh=vh*gv;fd=fd*xd;duck=duck*(.4+.6*xd)
mixd=mus*duck[:,None]*.80+fx*fd[:,None]*.72+vh[:,None]*1.42
ga=np.ones(N);a_,b_=int(23.401*SR),int(23.80*SR);n=int(.006*SR);ga[a_-n:a_]=np.linspace(1,0,n);ga[a_:b_]=0;mixd*=ga[:,None]
n=int(.35*SR);mixd[-n:]*=np.linspace(1,0,n)[:,None]
mixd=np.tanh(mixd*1.05)/1.05
def wr(f,x):
    w=wave.open(f,'wb');w.setparams((2,2,SR,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
wr('raw.wav',mixd/abs(mixd).max()*.9)
j=subprocess.run(['ffmpeg','-hide_banner','-i','raw.wav','-af','loudnorm=I=-14:TP=-1.3:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(j[j.rindex('{'):])
gdb=-14-float(j['input_i']);x=mixd/abs(mixd).max()*.9*10**(gdb/20)
# look-ahead limiter at -1.4 dBFS
from scipy.ndimage import minimum_filter1d,uniform_filter1d
p=np.abs(x).max(1);th=10**(-2.6/20);g=np.minimum(1,th/np.maximum(p,1e-9));g=uniform_filter1d(minimum_filter1d(g,int(.008*SR)),int(.008*SR));x=x*g[:,None];wr('mix.wav',x)
print('gain',round(gdb,1),'min limiter',round(float(g.min()),2))
for s in json.load(open('segments.json')):
    i,q=int(s['s']*SR),int(s['e']*SR);v=20*np.log10(rm(vh[i:q])*1.42+1e-9);b=20*np.log10(rm((mus*duck[:,None]*.80+fx*fd[:,None]*.72)[i:q].mean(1))+1e-9);print(s['name'],round(v-b,1),end=' | ')
