# Score and effects for the example, all synthesised with the studio's own instruments (audio/synth.py). Run inside <new folder>/audio.
import os,sys;sys.path[:0]=[os.getcwd(),os.path.dirname(os.getcwd())]
exec(open('synth.py',encoding='utf-8').read())
import re
MUTE=(3.05,3.45)
def wood(t0,n,d,v=1.):   # planks: a dull knock with a short ring each
    for _ in range(n):f=r.uniform(170,620);t=T(.14);x=(np.sin(tau*f*t)*np.exp(-t*46)+.6*np.sin(tau*f*2.7*t)*np.exp(-t*70)+bp(nz(.14),f,min(9000,f*7))*np.exp(-t*80)*.8);E(t0+d*r.random()**.8,x,v*r.uniform(.25,.7),r.uniform(-.7,.7))
def snap(t0,v=1.):E(t0-.006,clang(1500,.25,.5),.7*v,.3);E(t0,crack(.35),1.1*v,.2);B_(t0,boom(.9,46),1.1*v);E(t0,whoosh(.5,200,2200,.2),.8*v,-.2)
bed=T(DUR+.5);sea=(lo(nz(DUR+.5),900)*.55+bp(nz(DUR+.5),1500,4500)*.10)*(.7+.3*np.sin(tau*.31*bed+1));E(0,sea,.16,-.4);E(0,(lo(nz(DUR+.5),900)*.55+bp(nz(DUR+.5),1500,4500)*.10)*(.7+.3*np.sin(tau*.27*bed)),.16,.4)
# 1
snap(-.02,.8);snap(.30,1.15);E(.30,tear(.5),.8,-.1);wood(.32,26,.45,.8);E(.46,whoosh(.6,120,900,.55),1.1,-.3);wood(.84,60,.34,1.25);B_(.90,boom(1.2,42),1.1);E(.92,lo(nz(.7),900)*np.exp(-T(.7)*5),.55)
# 2: she relaxes, the pile does not
E(1.36,cloth(.26),.5,.3);E(1.62,clang(900,.3,.25),.35,.35);E(1.70,foot and cloth(.22),.35,.3);creak_=creak(.8,.5,16,24,(210,430,760,1200));E(1.75,creak_,.55,-.4)
wood(2.42,3,.04,1.);E(2.44,scrape(.32,.8,350,2600),.7,-.1);wood(2.78,4,.05,1.5);B_(2.78,boom(.4,60),.45);E(2.58,cloth(.20),.55,.3);E(2.66,breath(.34,1.,0),.9,.3)
for t0 in(1.55,2.18,2.70):B_(t0,heart(1.),.65)
# 4
E(3.45,crack(.5),1.5);punch(3.45,1.35);B_(3.45,boom(2.0,36),1.6);E(3.45,clang(330,.5,.6),.6);wood(3.46,70,.55,1.15);E(3.50,tear(.5),.7);E(3.52,whoosh(.8,240,3400,.35),1.3,.2);E(3.60,cloth(.4),.7,.4);E(3.95,whoosh(.45,300,2600,.75),1.,-.4)
# 5
punch(4.30,1.1);B_(4.30,boom(1.4,40),1.3);E(4.30,crack(.4),1.1);wood(4.31,34,.5,1.1);E(4.36,scrape(.62,1.,260,2400),1.1,.2);wood(4.75,16,.8,.45)
E(4.70,whoosh(.28,300,2000,.7),.7,-.5);E(4.92,foot and boom(.4,58),.9,-.3);wood(4.92,8,.08,.9);[E(4.95+k*.045+r.uniform(0,.02),clang(r.uniform(900,1700),.16,.3),.45,-.3) for k in range(7)];E(5.20,cloth(.22),.45,-.3)
# score
engine(0.,1.2,(38,36),.55);M(1.2,low_((26,33,38),1.85,.25),1.1);M(1.9,bow(38,1.15,.55,1300),.5,.2);swell(3.05,.7,.9)
hit(3.45,(38,45,50),1.2,1.25);engine(3.65,5.05,(38,41),.75,12);M(3.45,brass((50,57,62),.75),.9);hit(4.30,(36,43,48),.7,.8);hit(5.05,(38,45,50,57),.55,1.25)
n=int(DUR*SR);x=mus[:n]*.40+fx[:n]*.95+low[:n]*.62;x=np.stack([hi(x[:,c],28) for c in(0,1)],1)
tm=np.arange(n)/SR;x*=(np.minimum(1,(DUR-tm)/.05))[:,None];x/=np.percentile(abs(x),99.7);x=np.where(abs(x)>.7,np.sign(x)*(.7+.5*np.tanh((abs(x)-.7)/.5)),x)*.6
def gate(x):
    g=np.ones(n);a,b=[int(q*SR) for q in MUTE];f=int(.008*SR);g[a-f:a]=np.linspace(1,0,f);g[a:b]=0;return x*g[:,None]
def save(x):w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
for _ in range(5):   # to -14 LUFS with a soft ceiling at -1.2 dB
    y=gate(x);save(y);L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]);x=x*10**((-14-L)/20);c=.86;x=np.where(abs(x)>.6,np.sign(x)*(.6+(c-.6)*np.tanh((abs(x)-.6)/(c-.6))),x)
save(gate(x));print('LUFS before last step',L,'peak',abs(gate(x)).max().round(3),'silence',abs(gate(x)[int(3.06*SR):int(3.44*SR)]).max())
