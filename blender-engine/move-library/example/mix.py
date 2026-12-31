# Sound for the example, all made in code (audio/synth.py). Run inside <new folder>/audio
import os,sys;sys.path[:0]=[os.getcwd(),os.path.dirname(os.getcwd())]
exec(open('synth.py',encoding='utf-8').read())
import re
from pace import F as fl
from fps import EP
a,h=fl(1.37),fl(2.30);MUTE=tuple(EP['silence']);end=DUR;bed=T(DUR+.5);[E(0,lo(nz(DUR+.5),700)*(.7+.3*np.sin(tau*w*bed+p)),.12,q) for w,p,q in((.31,1,-.5),(.27,0,.5))]
E(0,whoosh(.26,500,3400,.55),1.2,-.2);E(.04,cloth(.26),.8,.3);foot(.08,.7,.2);E(.12,scrape(.30,.7,300,2200),.6,.3);foot(.44,.9,.4);E(.46,scrape(.20,.6,300,1800),.5,.4);E(.55,breath(.26,.8,0),.6,.3)
foot(fl(.88),.7,-.3);E(fl(1.02),cloth(.24),.7,.3);E(fl(1.14),whoosh(.30,260,2400,.78),1.3,.2);punch(a,1.3);E(a,crack(.32),1.,-.1);B_(a,boom(1.2,44),1.2);E(a+.10,breath(.40,1.,1),1.1,-.3);E(a+.12,scrape(.42,.9,260,2200),.8,-.4);foot(fl(1.70),.6,.3)
foot(fl(1.84),.9,.3);E(fl(1.90),cloth(.40),.9,.2);E(fl(1.96),whoosh(.24,240,1800,.8),.9,.3)
punch(h,1.6);E(h,crack(.5),1.5,-.1);B_(h,boom(2.1,35),1.7);E(h+.02,tear(.35),.5,-.2);E(h+.26,whoosh(.55,200,2400,.45),1.,-.3);E(fl(2.56),cloth(.34),.8,-.3);foot(fl(2.62),.9,.4)
t=fl(3.06);B_(t,boom(.9,48),1.3);E(t,lo(nz(.4),700)*np.exp(-T(.4)*12),1.2,-.2);E(t+.03,cloth(.36),1.,-.2);E(t+.12,lo(nz(.25),900)*np.exp(-T(.25)*18),.7,-.1);foot(fl(2.95),.7,.3);E(fl(3.36),cloth(.30),.6,.3);E(fl(3.42),breath(.42,.9,1),.7,.2)
engine(.0,fl(1.25),(38,41),.65);M(a,brass((50,57),.5),.7);hit(a,(38,45),.8,.8);engine(a+.15,MUTE[0],(38,36),.8,12);swell(MUTE[0],.55,.9);hit(h,(38,45,50),1.3,1.3);M(h,brass((50,57,62),.8),.9);hit(t,(36,43,48),.7,.8);M(t+.1,low_((26,33,38),end-t-.1,.2),.9)
n=int(DUR*SR);x=mus[:n]*.40+fx[:n]*.95+low[:n]*.62;x=np.stack([hi(x[:,c],28) for c in(0,1)],1);tm=np.arange(n)/SR;x*=(np.minimum(1,(DUR-tm)/.05))[:,None];x/=np.percentile(abs(x),99.7);x=np.where(abs(x)>.7,np.sign(x)*(.7+.5*np.tanh((abs(x)-.7)/.5)),x)*.6
def gate(x):g=np.ones(n);p,q=[int(v*SR) for v in MUTE];f=int(.008*SR);g[p-f:p]=np.linspace(1,0,f);g[p:q]=0;return x*g[:,None]
def save(x):w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
for _ in range(5):
    save(gate(x));L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]);x=x*10**((-13.2-L)/20);c=.86;x=np.where(abs(x)>.6,np.sign(x)*(.6+(c-.6)*np.tanh((abs(x)-.6)/(c-.6))),x)
save(gate(x));print('LUFS',L,'silence',MUTE)
