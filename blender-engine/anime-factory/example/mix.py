# Sound for the example, all made in code with the studio's instruments (audio/synth.py). Run inside <new folder>/audio. Times come from pace.py, so a new timing moves the sound with it.
import os,sys;sys.path[:0]=[os.getcwd(),os.path.dirname(os.getcwd())]
exec(open('synth.py',encoding='utf-8').read())
import re
from pace import F as fl
from fps import EP
a,h=fl(.16),fl(2.85);MUTE=tuple(EP['silence']);end=DUR
bed=T(DUR+.5);[E(0,lo(nz(DUR+.5),700)*(.7+.3*np.sin(tau*w*bed+p)),.12,q) for w,p,q in((.31,1,-.5),(.27,0,.5))]
# 1 the straight on the guard, he is pushed back
E(-.02,whoosh(.20,500,3200,.75),1.0,-.3);punch(a,1.0);E(a,crack(.22),.8,.1);B_(a,boom(.7,52),.8);E(a+.02,scrape(.46,.8,300,2400),.75,.35);E(a+.30,cloth(.26),.45,-.3);foot(fl(.60),.5,-.4);E(fl(.72),breath(.30,.8,0),.7,.3)
# 2 the dip and the lie
E(fl(1.18),cloth(.30),.7,.3);foot(fl(1.28),.8,.2);E(fl(1.40),scrape(.18,.5,300,1800),.4,.3);E(fl(1.62),whoosh(.26,350,2400,.7),1.15,.1);E(fl(1.80),cloth(.12),.8,-.1)
# 3 he buys it
E(fl(1.98),cloth(.24),.9,-.2);foot(fl(2.12),.35,-.3);B_(fl(2.02),heart(1.),.8);E(fl(2.20),breath(.24,.8,1),.5,-.2)
# 4 the real one
E(fl(2.50),cloth(.26),.7,.3);punch(h,1.5);E(h,crack(.5),1.4,-.1);B_(h,boom(2.0,36),1.6);E(h+.02,tear(.35),.45,-.2);E(h+.30,whoosh(.5,240,2600,.35),.9,-.3);E(fl(2.98),scrape(.40,.9,260,2200),.8,-.4)
# 5 down on one knee, and it is quiet
foot(fl(3.36),.6,-.4);foot(fl(3.74),1.0,-.3);B_(fl(3.74),boom(.5,58),.7);E(fl(3.76),cloth(.30),.8,-.3);E(fl(3.62),cloth(.24),.4,.4);E(fl(3.95),breath(.45,1.,0),.9,-.3);foot(fl(4.05),.35,.4)
# score: a pulse, a held breath, one big hit
engine(.0,fl(1.10),(38,36),.55);M(fl(1.10),low_((26,33,38),fl(2.45)-fl(1.10),.25),1.0);M(fl(1.62),bow(38,1.0,.45,1300),.5,.2);swell(MUTE[0],.7,.9)
hit(h,(38,45,50),1.2,1.25);M(h,brass((50,57,62),.75),.8);hit(fl(3.76),(36,43,48),.55,.8);M(fl(3.9),low_((26,33,38),end-fl(3.9),.2),.8)
n=int(DUR*SR);x=mus[:n]*.40+fx[:n]*.95+low[:n]*.62;x=np.stack([hi(x[:,c],28) for c in(0,1)],1);tm=np.arange(n)/SR;x*=(np.minimum(1,(DUR-tm)/.05))[:,None];x/=np.percentile(abs(x),99.7);x=np.where(abs(x)>.7,np.sign(x)*(.7+.5*np.tanh((abs(x)-.7)/.5)),x)*.6
def gate(x):g=np.ones(n);p,q=[int(v*SR) for v in MUTE];f=int(.008*SR);g[p-f:p]=np.linspace(1,0,f);g[p:q]=0;return x*g[:,None]
def save(x):w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
for _ in range(5):   # to -14 LUFS with a soft ceiling at -1.2 dB
    save(gate(x));L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]);x=x*10**((-14-L)/20);c=.86;x=np.where(abs(x)>.6,np.sign(x)*(.6+(c-.6)*np.tanh((abs(x)-.6)/(c-.6))),x)
save(gate(x));print('LUFS before the last step',L,'peak',abs(gate(x)).max().round(3),'silence',MUTE)
