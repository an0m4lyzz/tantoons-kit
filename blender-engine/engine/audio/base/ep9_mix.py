# Ep 9 sound: narration + original 1930s-style score + effects, all locked to the picture. Everything here is synthesised except squawk + kerplunk (ElevenLabs).
import numpy as np,wave,subprocess,json
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
SR=48000;D=61.0;N=int(SR*D);PAD=SR*3;r=np.random.default_rng(9);tau=2*np.pi
mus=np.zeros((N+PAD,2));fx=np.zeros((N+PAD,2));T=lambda d:np.arange(int(SR*d))/SR
def put(b,t,x,g=1,pan=0):
    i=int(round(t*SR));
    if i<0:x=x[-i:];i=0
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.41;b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.41
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x);lo=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=SR,output='sos'),x);hi=lambda x,a,o=2:sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
nz=lambda d:r.normal(size=int(SR*d));sw=lambda fr:np.sin(tau*np.cumsum(fr)/SR);F=lambda m:440*2**((m-69)/12)
load=lambda f:np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
def trim(x,th=.03):e=np.abs(x);i=np.argmax(e>e.max()*th);return x[max(0,i-200):]/e.max()
# ---------- instruments ----------
def banjo(m,d=.6,g=.992):
    f=F(m);n=int(SR/f-.5);x=np.zeros(int(SR*d));b=r.uniform(-1,1,n);b=b-np.convolve(b,np.ones(5)/5,'same')*.35;x[:n]=b;a=np.zeros(n+2);a[0]=1;a[n]=-g*.5;a[n+1]=-g*.5;y=lfilter([1],a,x);t=T(d);return (y+.5*bp(y,900,2600))*np.exp(-t*5.5)*.55
def tuba(m,d=.32):t=T(d);f=F(m)*(1-.03*np.exp(-t*60));return sum(sw(f*h)*a for h,a in((1,1),(2,.55),(3,.3),(4,.13),(5,.06)))*np.minimum(1,t/.018)*np.minimum(1,(d-t)/.07)*.5
def clar(m,d,v=1):t=T(d);f=F(m)*(1+.004*np.sin(tau*5.2*t)*np.minimum(1,t/.25))*(1-.02*np.exp(-t*70));return (sum(sw(f*h)*a for h,a in((1,1),(2,.05),(3,.42),(4,.04),(5,.2),(7,.1),(9,.05)))+.012*bp(nz(d),1500,5000))*np.minimum(1,t/.025)*np.minimum(1,(d-t)/.05)*.34*v
def brass(m,d,mute=1,v=1):
    t=T(d);f=F(m)*(1+.005*np.sin(tau*5.6*t)*np.minimum(1,t/.2))*(1-.035*np.exp(-t*50));x=sum(sw(f*h)/h**.75 for h in range(1,13) if F(m)*h<9000);x=lfilter([1],[1],x);x=(bp(x,900,2600)*1.5+.15*x) if mute else lo(x,3200)*.7;return x*np.minimum(1,t/.022)*np.minimum(1,(d-t)/.06)*.2*v
def brush(d=.12,b=3000,g=1):t=T(d);return bp(nz(d),b,b*2.6)*np.minimum(1,t/.012)*np.exp(-t*24)*g
def kickd():t=T(.16);return sw(62+70*np.exp(-t*50))*np.exp(-t*24)
def violin(ms,d):   # a sighing line
    t=T(d);k=np.interp(t,[a for a,_ in ms],[m for _,m in ms]);f=F(k)*(1+.007*np.sin(tau*5.8*t));x=sum(sw(f*h)/h for h in range(1,14));return (lo(x,3600)+.4*bp(x,900,1700))*np.minimum(1,t/.18)*np.minimum(1,(d-t)/.35)*.16
# ---------- original score: F major, swing, 132 bpm ----------
B=60/132
CH={'F':(41,(57,60,65)),'F7':(41,(57,60,63)),'Bb':(46,(58,62,65)),'Bo':(47,(59,62,65)),'C7':(48,(58,60,64)),'Dm':(50,(57,62,65)),'Gm':(43,(58,62,67)),'G7':(43,(59,62,65))}
def groove(t0,bars,prog,vol=1,mel=None,lead='clar',full=0,drum=1):
    for b in range(bars):
        c=prog[b%len(prog)];root,tr=CH[c];tb=t0+b*4*B
        for q in range(4):
            t=tb+q*B
            if q%2==0:put(mus,t,tuba(root if q==0 else root-5+(12 if root<43 else 0)),.62*vol,-.1);drum and put(mus,t,kickd(),.3*vol)
            else:
                for j,m in enumerate(tr):put(mus,t+j*.009,banjo(m,.3),.36*vol,.25)
                drum and put(mus,t,brush(.13,2600),.5*vol,-.2)
            put(mus,t+B*.66,banjo(tr[(q+b)%3]+12*(q%2),.34),.24*vol,.25)
            if drum:put(mus,t+B*.66,brush(.06,5000),.22*vol,.3)
    if mel:
        for bt,m,l in mel:
            t=t0+bt*B;d=l*B*.92
            if t>t0+bars*4*B-.02:break
            put(mus,t,clar(m,d) if lead=='clar' else brass(m,d,1),.5*vol,-.25)
            if full:put(mus,t,brass(m-12 if lead=='clar' else m+3-(1 if (m%12)in(5,0,7)else 0),d,0),.42*vol,.3)
s=2/3
M1=[(0,72,s),(s,74,.33),(1,72,1),(2,69,s),(2+s,65,1.3),(4,67,s),(4+s,69,.33),(5,70,1),(6,67,1.6),(8,64,s),(8+s,65,.33),(9,67,1),(10,70,s),(10+s,72,1.3),(12,74,s),(12+s,72,.33),(13,69,1),(14,65,1.6),
 (16,77,s),(16+s,76,.33),(17,75,1),(18,72,1.6),(20,74,s),(20+s,75,.33),(21,77,1),(22,74,1.6),(24,72,s),(24+s,69,.33),(25,67,1),(26,69,s),(26+s,70,1.3),(28,69,1),(29,67,1),(30,65,1.8),
 (32,72,s),(32+s,74,.33),(33,72,1),(34,69,s),(34+s,65,1.3),(36,67,s),(36+s,69,.33),(37,70,1),(38,67,1.6),(40,64,1),(41,67,1),(42,70,1.8)]
P1=['F','F','C7','F','F7','Bb','C7','F'];T1=5.24
groove(T1,7,P1,.8,M1)                                   # quiet pier, sign, "ten votes" (to 17.97)
groove(T1+7*4*B,1,['F'],.85,[(0,77,.33),(.33,79,.33),(s,81,.33),(1,84,1),(2,81,s),(2+s,77,1)])
for i,m in enumerate((65,64,63,62)):put(mus,19.86+i*.42,clar(m-5,.42),.42,-.2);put(mus,19.86+i*.42,tuba(m-29,.3),.4)   # nobody came: it droops
for i in range(3):put(mus,21.1+i*B,banjo((57,60,65)[i],.3),.34,.2)
groove(23.2,3,['Dm','Gm','C7'],.62,[(0,62,1),(1,65,s),(1+s,64,.33),(2,62,1.6),(4,58,1),(5,62,s),(5+s,61,.33),(6,58,1.6),(8,60,1),(9,64,1),(10,63,1),(11,60,.8)],'brass')   # sneer
put(mus,28.95,violin([(0,69),(.55,69),(.7,68),(1.2,68),(1.35,65),(2.3,64)],2.4),.55,-.15);put(mus,28.95,violin([(0,60),(.7,60),(1.35,57),(2.3,56)],2.4),.38,.2)
t=T(2.1);put(mus,31.05,.6*lo(sum(sw(F(m)*(1+.012*t/2.1*k)+3*np.sin(tau*6*t)) for k,m in enumerate((41,48,53,56,60))),1500)*(t/2.1)**1.6*.16,1)   # swell with the bell
for k in range(8):put(mus,33.05+k*.245,tuba(41+(k%2)*1,.12),.42)
# low rumble while he gets ready, whisper stays clear on top
t=T(6.0);put(mus,35.05,lo(sw(36+0*t)+.6*sw(54+.5*np.sin(tau*.4*t))+.5*lo(r.normal(size=len(t)),70)*5,130)*np.minimum(1,t/.6)*np.minimum(1,(6.0-t)/.15)*.34,1)
t=T(3.7);put(mus,41.08,lo(sum(sw(F(m)*(1+.018*t/3.7)) *(.7 if m>50 else 1) for m in(29,36,41,48,53)),900)*np.minimum(1,t/.05)*(.55+.45*t/3.7)*np.minimum(1,(3.7-t)/.1)*.17,1)
for k in range(46):put(mus,42.9+k*.042,brush(.05,1400)+.8*kickd()[:int(SR*.05)],.10+.012*k)      # drum roll
put(mus,44.86,sum(brass(m,.5,0) for m in(53,59,62,68)),.42);put(mus,44.86,kickd(),.9)
# reveal: full band
P2=['F','F','C7','F','Bb','F','C7','F'];T2=47.02
M2=[(0,72,s),(s,72,.33),(1,77,1),(2,76,s),(2+s,74,1.3),(4,72,s),(4+s,74,.33),(5,72,1),(6,69,1.6),(8,70,s),(8+s,72,.33),(9,74,1),(10,70,s),(10+s,67,1.3),(12,69,s),(12+s,72,.33),(13,77,1),(14,81,1.6),(16,82,s),(16+s,81,.33),(17,79,1),(18,77,1.6),(20,81,1)]
groove(T2,5,P2,.98,M2,'clar',1)
for m,p in((65,-.3),(69,0),(72,.3),(77,.1)):put(mus,54.24,brass(m,.62,0),.6,p)
put(mus,54.24,kickd(),.8);groove(54.24+2*B,1,['C7'],.9,[(0,79,s),(s,81,.33),(1,82,1)],'clar',1)
groove(58.2,1,['C7'],.72,[(0,72,s),(s,74,.33),(1,76,s),(1+s,79,.33),(2,82,1)],'clar',0)
for m,p in((53,0),(65,-.3),(69,.2),(72,.35),(77,-.1)):put(mus,60.60,brass(m,.3,0),.62,p);put(mus,60.60,banjo(m,.4),.5,p)
put(mus,60.60,tuba(41,.3),.8);put(mus,60.60,kickd(),.7)
# ---------- effects ----------
def whoosh(d,a=300,b=2600):t=T(d);n=nz(d);k=np.sin(np.pi*t/d)**2;return (bp(n,a,a*3)*(1-k)+bp(n,a*2,b)*k)*k
def creak(d,f0,up=.5):t=T(d);f=f0*(1+up*t/d+.12*np.sin(31*t)+.06*np.sin(83*t));p=(np.cumsum(f)/SR)%1;x=np.exp(-p*9)-.1;return (bp(x,350,1500)+.6*bp(x,1500,3800))*np.sin(np.pi*t/d)**.6
def thunk(f=95,d=.3,c=.35):t=T(d);return sw(f*(1+1.2*np.exp(-t*45)))*np.exp(-t*15)+c*bp(nz(d),600,2500)*np.exp(-t*70)
def wood(f=420,d=.12):t=T(d);return (sw(f*(1+.3*np.exp(-t*90))+0*t)+.5*sw(f*2.31+0*t)*np.exp(-t*30))*np.exp(-t*42)+.3*bp(nz(d),900,3800)*np.exp(-t*110)
def pop(f=420):t=T(.12);return sw(f+1500*t*8)*np.exp(-t*30)
def ding(m,d=1.1):t=T(d);return sum(sw(F(m)*h+0*t)*np.exp(-t*(3+2.6*i))/(1+.6*i) for i,h in enumerate((1,2.76,5.4,8.9)))
def bell(d=2.6,f=310):t=T(d);return sum(a*sw(f*h+0*t)*np.exp(-t*k) for h,a,k in((.5,.5,.9),(1,1,1.3),(1.19,.6,1.7),(1.5,.45,2),(2,.6,2.4),(2.74,.3,3.4),(3.8,.18,5)))*np.minimum(1,t/.002)
def splash(d=.5,g=1):
    t=T(d);x=bp(nz(d),450,6500)*np.minimum(1,t/.012)*np.exp(-t*(3.4/d))
    for _ in range(int(16*d*g)):a=r.uniform(.03,d*.75);q=T(.07);b=sw(r.uniform(500,1500)+r.uniform(4000,12000)*q)*np.exp(-q*50);i=int(a*SR);b=b[:len(x)-i];x[i:i+len(b)]+=b*.55*(1-a/d)
    return x
def gull(f=1500,n=3):
    o=[]
    for k in range(n):t=T(.2);u=t/.2;q=f*(1+.32*np.sin(np.pi*u**.6)-.2*u);o+=[(sw(q)+.45*sw(2*q)+.2*sw(3*q))*np.sin(np.pi*u)**.7*(1-.2*k),np.zeros(int(SR*.05))]
    return np.concatenate(o)
def gasp(d=.32,a=900,b=3400):t=T(d);return bp(nz(d),a,b)*np.minimum(1,t/(d*.7))**2*np.minimum(1,(d-t)/.03)
def boom(d=1.3,f=42):t=T(d);return (sw(f*(1+1.6*np.exp(-t*14)))+.4*lo(nz(d),160)*2.2)*np.exp(-t*3)
def tick(f=2100):t=T(.05);return (sw(f+0*t)+.5*sw(f*1.62+0*t))*np.exp(-t*110)
def paper(d=.12):t=T(d);return bp(nz(d),1800,7000)*np.exp(-((t-d*.4)/(d*.22))**2)
def squeak(d=.4):t=T(d);return sw(900+900*t/d+90*np.sin(tau*22*t))*np.sin(np.pi*t/d)**.6
def boop():t=T(.14);return sw(520*np.exp(-t*2.2))*np.exp(-t*16)*np.minimum(1,t/.004)
def chuckle(f=118,n=4):   # pompous "heh heh": buzzy voice through two mouth resonances
    o=[]
    for k in range(n):d=.13;t=T(d);q=f*(1.12-.05*k)*(1-.12*t/d);p=(np.cumsum(np.full(len(t),1)*q)/SR)%1;x=np.exp(-p*7)-.14;x=bp(x,480,760)*1.4+bp(x,1050,1500)*.8+.25*bp(nz(d),700,2600);o+=[x*np.sin(np.pi*t/d)**.8*(1-.12*k),np.zeros(int(SR*.045))]
    return np.concatenate(o)
def tromb(pts,d):t=T(d);k=np.interp(t,[a for a,_ in pts],[m for _,m in pts]);f=F(k)*(1+.012*np.sin(tau*5.5*t));x=sum(sw(f*h)/h**.9 for h in range(1,16));w=.5+.5*np.sin(tau*2.6*t-1.4);return (lo(x,700)*.6+bp(x,500,1500)*w)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)*.3
# hook
t=T(1.4);put(fx,0,lo(sw(41+0*t)+.7*sw(61.5+0*t),150)*np.minimum(1,t/.25)*np.minimum(1,(1.4-t)/.2),.5)
put(fx,.42,ding(100,.5),.06,-.3);put(fx,1.33,whoosh(.28,250,1500),.35);put(fx,1.66,thunk(72,.55,.3),1.35);put(fx,1.66,boom(.7,55),.5);put(fx,1.72,creak(.2,90),.18);put(fx,1.95,splash(.35,.5),.14,.4)
put(fx,2.52,whoosh(.3,250,3200),.8);put(fx,2.64,boom(1.7,40),1.25)
for k in range(6):put(fx,2.72+k*.022,wood(300+25*k),.22,(-1)**k*.5)
put(fx,2.95,gasp(),.6);put(fx,3.0,pop(520),.5);put(fx,3.02,squeak(.3),.10);put(fx,3.25,gull(1500),.16,-.6);put(fx,3.6,gull(1250,2),.13,.6);put(fx,4.13,thunk(190,.1),.3)
put(fx,4.35,whoosh(.75,220,3800),1.1);put(fx,4.62,splash(1.05,1.8),1.0)
# quiet pier, sign
put(fx,5.7,gull(1350,2),.07,.6)
for k in range(5):put(fx,6.42+k*.24,wood(210,.1),.28,.35-.08*k)
put(fx,7.7,whoosh(.24,300,2000),.5);put(fx,7.95,thunk(105,.4,.9),1.5);put(fx,7.95,wood(330,.2),.8);put(fx,8.0,creak(.4,130,-.3),.28);
for k in range(5):put(fx,8.16+k*.075,wood(380-20*k,.08),.26*.75**k)
put(fx,8.05,gasp(.26,1300,4200),.42,-.3);put(fx,9.75,gasp(.3,1200,3600),.22,-.2);put(fx,9.95,wood(250),.15)
put(fx,10.72,chuckle(),.42)
for k in range(5):put(fx,11.1+k*.42,tick(2300-300*(k%2)),.16,.2)
put(fx,12.35,ding(98,.4),.05);put(fx,13.55,paper(.14),.5,-.3);put(fx,14.62,sum(brass(m,.34,1) for m in(60,63,66)),.5);put(fx,14.4,ding(101,.4),.05)
# sprint
for k in range(17):
    q=15.08+k*np.pi/15.5
    if q<18.95:put(fx,q,wood(185+22*(k%2),.1),.62,.2*(-1)**k);put(fx,q,thunk(120,.09),.2)
for k in range(8):put(fx,16.95+k*.26,paper(.1),.34,-.35)
put(fx,16.72,whoosh(.9,250,1700),.3);put(fx,17.95,splash(.4,.5),.14,.4)
t=T(.42);put(fx,19.02,bp(nz(.42),900,3600)*np.exp(-t*5)*(.6+.4*np.sign(np.sin(tau*46*t))),.42);put(fx,19.02,creak(.35,210,-.4),.4)
t=T(2.0);put(fx,19.7,bp(nz(2.0),260,900)*(.5+.5*np.sin(tau*.7*t-1))*np.sin(np.pi*t/2.0),.32)
put(fx,20.92,whoosh(.26,300,3000),.5);sq=trim(load('squawk.mp3'))[:int(SR*.75)];sq*=np.minimum(1,(len(sq)-np.arange(len(sq)))/(SR*.1));put(fx,22.10,sq,.95,.15)
put(fx,22.95,whoosh(.26,300,2600),.4);put(fx,23.98,paper(.2),.35,.2);put(fx,24.42,chuckle(112,4),.42,-.2)
for q in(25.38,25.98,26.58):put(fx,q,boop(),.5,.1)
t=T(1.9);put(fx,25.1,lo(sw(55+0*t),110)*(.5+.5*np.sin(tau*2*t))*np.sin(np.pi*t/1.9),.45)
put(fx,27.42,whoosh(.35,250,1400),.32);
for k in range(3):put(fx,28.0+k*.32,tick(1700),.12)
t=T(1.8);put(fx,29.3,bp(nz(1.8),300,1000)*np.sin(np.pi*t/1.8)**2,.2)
put(fx,30.98,whoosh(.25,300,2600),.22);put(fx,31.12,creak(.4,95,.3),.42);put(fx,31.42,bell(),.3);put(fx,32.12,bell(2.2),.42);put(fx,32.4,creak(.25,110),.16)
for q,g in((33.3,.9),(33.95,1.0),(34.6,1.15)):put(fx,q,tick(1500),.55*g);put(fx,q,thunk(90,.2),.55*g)
for q in(33.62,34.28):put(fx,q,tick(2100),.28)
# bow tie, stomp
put(fx,35.42,paper(.1),.28);put(fx,36.38,paper(.07),.7);put(fx,36.38,pop(700),.22);put(fx,36.42,ding(102,.5),.07);put(fx,37.12,whoosh(.2,250,1400),.3)
put(fx,37.31,thunk(62,.8,.6),1.7);put(fx,37.31,boom(1.5,48),1.0)
for k in range(4):put(fx,37.62+k*.24,thunk(66,.4,.1),.5*.52**k,.3*(-1)**k)
put(fx,39.72,boom(1.2,36),.45)
# twelve shadows
put(fx,40.95,whoosh(.6,220,3600),1.2);put(fx,41.14,boom(2.0,38),1.35)
for k in range(12):put(fx,41.2+k*.03,wood(230+14*(k%5),.12),.36,-.7+k*.125);put(fx,41.2+k*.03,thunk(110,.12),.2)
put(fx,43.2,gull(1500),.14,-.6);put(fx,43.6,gull(1300,2),.12,.6)
put(fx,44.86,squeak(.45),.42);put(fx,44.92,pop(560),.5)
for k in range(12):put(fx,45.5+k*.085,wood(560+90*(k%2),.05),.30,.1*(-1)**k)
SIL=(46.6,47.0)
# fishermen
for k in range(4):put(fx,49.3+k*.5,wood(240+30*k,.1),.2,.5*(-1)**k)
put(fx,48.95,splash(.5,.6),.14,-.3);put(fx,50.4,splash(.5,.6),.12,.3)
for k,(f,p) in enumerate(((128,-.4),(150,.3),(112,0),(170,.5))):put(fx,50.95+k*.05,chuckle(f,4),.2,p)
put(fx,51.18,whoosh(.35,400,3600),.42);put(fx,51.32,ding(96,.7),.06)
for k in range(7):put(fx,51.75+k*.22,bp(nz(.07),900,2600)*np.exp(-T(.07)*45),.2,.4*(-1)**k)
t=T(.62);put(fx,53.05,hi(nz(.62),3200)*np.sin(np.pi*t/.62)**.7,.13);put(fx,53.38,pop(900),.16)
put(fx,53.86,whoosh(.25,300,3000),.4);put(fx,54.12,whoosh(.2,500,4200),.8)
for k in range(8):put(fx,54.3+k*.012,wood(700+30*k,.07),.28,-.7+k*.2);put(fx,54.3+k*.012,paper(.06),.3,-.7+k*.2)
for i,m in enumerate((93,96,100)):put(fx,54.4+.08*i,ding(m,.6),.05,.3*i-.3)
# sign overboard
put(fx,56.6,wood(300),.3);put(fx,56.62,tromb([(0,58),(.1,58),(1.0,43)],1.02),1.15);kp=trim(load('kerplunk.mp3'))[:int(SR*1.5)];kp*=np.minimum(1,(len(kp)-np.arange(len(kp)))/(SR*.4));put(fx,57.60,kp,1.05);put(fx,57.62,boom(.6,70),.6)
put(fx,58.78,whoosh(.2,500,3500),.4);put(fx,58.95,wood(420,.12),.5);put(fx,58.98,ding(98,.7),.08,-.3);put(fx,59.98,paper(.06),.25);put(fx,60.60,ding(91,1.0),.42)
# sea air under everything
for ch in(0,1):
    w=lo(r.normal(size=N+PAD),520);tt=np.arange(N+PAD)/SR;fx[:,ch]+=w/abs(w).max()*(.05+.026*np.sin(tt*2.1+ch))
# ---------- mix ----------
ir=np.exp(-T(.5)*9)*r.normal(size=int(SR*.5))*.02;ir[0]=1
for b in(mus,fx):
    for ch in(0,1):b[:,ch]=fftconvolve(b[:,ch],np.roll(ir,0) if ch==0 else np.concatenate([ir[:1],ir[:0:-1][::-1]*-1]))[:len(b)]
w=wave.open('voice.wav');v=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768;v=np.pad(v,(0,N+PAD-len(v)))[:N+PAD]
v=hi(v,85);e=np.sqrt(np.maximum(0,lo(v*v,9)));v=v/(np.maximum(e,.02)/.16)**.55*.95     # even out loud and whispered words
ve=np.sqrt(np.maximum(0,lo(v*v,5)));dk=1-.58*np.clip(ve/.10,0,1);fe=np.sqrt(np.maximum(0,lo((fx**2).sum(1),6)));dk*=1-.35*np.clip(fe/.25,0,1)
mus/=abs(mus[:N]).max();o=v[:,None]*1.0+mus*.42*dk[:,None]+fx*.36*(1-.32*np.clip(ve/.10,0,1))[:,None]
m=np.ones(N+PAD);a,b=int(SIL[0]*SR),int(SIL[1]*SR);k=int(.012*SR);m[a:b]=0;m[a-k:a]=np.linspace(1,0,k);m[b:b+k]=np.linspace(0,1,k);o*=m[:,None]
o=o[:N];o*=np.minimum(1,(N-np.arange(N))/(SR*.09))[:,None];o=np.tanh(o*1.1)/1.1
f=wave.open('raw.wav','wb');f.setparams((2,2,SR,0,'NONE',''));f.writeframes((o/max(1,abs(o).max()*1.02)*32767).astype('<i2').tobytes())
J=lambda p:json.loads((lambda s:s[s.rindex('{'):s.rindex('}')+1])(subprocess.run(['ffmpeg','-i',p,'-af','loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr))
g=-14-float(J('raw.wav')['input_i'])
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.82:attack=2:release=60:level=disabled','-ar','48000','mix.wav'],check=True);j=J('mix.wav');g+=-14-float(j['input_i'])
print('LUFS',j['input_i'],'peak',j['input_tp'])
seg=json.load(open('segments.json'));bed=(mus*.42*dk[:,None]+fx*.36*(1-.32*np.clip(ve/.10,0,1))[:,None])
for s_ in seg:
    a,b=int(s_['s']*SR),int(s_['e']*SR);q=lambda x:20*np.log10(np.sqrt((bp(x,300,4000)**2).mean())+1e-9);print(f"{s_['name']:9s} voice {q(v[a:b]):6.1f}  bed {q(bed[a:b].mean(1)):6.1f}  margin {q(v[a:b])-q(bed[a:b].mean(1)):5.1f} dB")
print('music only level',20*np.log10((mus[int(17*SR):int(17.9*SR)]*.36).std()),'fx rms',[(t_,round(20*np.log10(np.abs(fx[int(t_*SR):int((t_+.5)*SR)]*.36).max()),1)) for t_ in(1.6,2.6,4.6,7.9,22.2,37.3,41.1,54.3,57.6,60.5)])
