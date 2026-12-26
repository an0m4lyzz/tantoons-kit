# Every line found by its real sound edges, padded with 150 ms of silence, never front-trimmed. FPS comes from fps.py.
import sys;sys.path.insert(0,'..')
import numpy as np,subprocess,json,wave,os
from fps import FPS,DUR
from lines import L
import spans as SP_
from align import align
SR=48000;PAD=.150;os.makedirs('clips',exist_ok=True)
ff=lambda x,*a:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-',*a,'-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
rd=lambda f:np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
SP=json.load(open('spans.json'));raw={k:rd(f'raw_{k}.mp3') for k in('N0','N1','R0','R2')};TAKE=dict(hidden='1',swung='1',tin='2',mine='2',this='2')   # cleanest takes; Riven's are the breathless ones
AT=dict(scratch=.13,hidden=34.36,swung=2.79,crown=63.78,stone=52.26,cannon=59.60);TEMPO=dict(tin=1.28,scratch=1.046,swung=.955,stone=.815,cannon=.94,hidden=.93,loaded=.92,crown=.87,pierce=.97);GAP=dict(dropped=('dropped',.05),crown=('crown',.26),cannon=('steel',.12),stone=('blade',.05))   # extra breath after a word
CAP=dict(tin=.10,mine=.20,this=.08)   # longest silence kept inside a line
def tight(y,cap):   # shorten long pauses inside a take, never the words
    n=int(.01*SR);e=np.array([20*np.log10(np.sqrt((y[i:i+n]**2).mean())+1e-9) for i in range(0,len(y)-n,n)]);q=e<e.max()-34;o=[];i=0;last=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if (j-i)*.01>cap and i>8 and j<len(q)-4:c=int(cap*SR/2);a=y[last:i*n+c].copy();a[-96:]*=np.linspace(1,0,96);o.append(a);last=j*n-c;y[last:last+96]*=np.linspace(0,1,96)
            i=j
        else:i+=1
    o.append(y[last:]);return np.concatenate(o)
db=lambda x,t,h=.008:20*np.log10(np.sqrt((x[max(0,int((t-h)*SR)):max(1,int((t+h)*SR))]**2).mean()+1e-12))
out=np.zeros(int(SR*(DUR+1)));W=[];seg=[];NF=int(round(DUR*FPS));env=np.zeros(NF+1);who=['']*(NF+1)
for n,k,at,lim,txt,_ in L:
    at=AT.get(n,at);tk_=k+TAKE.get(n,'0');q=SP[n][tk_];a=raw[tk_];s=max(0,q['s']-.01);e=min(len(a)/SR,q['e']+.04);y=a[int(s*SR):int(e*SR)].copy();y[-960:]*=np.linspace(1,0,960);y[:96]*=np.linspace(0,1,96)
    if n=='tin':i,j=int((1.33-s)*SR),int((1.665-s)*SR);p,r=y[:i].copy(),y[j:].copy();p[-240:]*=np.linspace(1,0,240);r[:240]*=np.linspace(0,1,240);y=np.concatenate([p,r])   # the breath before 'tin' is long
    if n in CAP:y=tight(y,CAP[n])
    if GAP.get(n,(0,0))[1]:
        w_,g=GAP[n];h=align(ff(y,'-ar','16000'),txt);j=[i for i,x in enumerate(h) if x[0]==w_][0];lo,hi=h[j][2]-.06,h[j+1][1]+.05;c=min(np.arange(lo,hi,.004),key=lambda t:db(y,t));i=int(c*SR);f=240;p,r=y[:i].copy(),y[i:].copy();p[-f:]*=np.linspace(1,0,f);r[:f]*=np.linspace(0,1,f);y=np.concatenate([p,np.zeros(int(g*SR)),r])
    y=np.concatenate([np.zeros(int(PAD*SR)),y,np.zeros(int(PAD*SR))]);tp=TEMPO.get(n,1.)
    if tp!=1:y=ff(y,'-af',f'rubberband=tempo={tp:.4f}:pitchq=quality:transients=crisp')
    rms=np.sqrt((y[np.abs(y)>.02]**2).mean());y=y*np.clip(.165/rms,.5,2.6);w=wave.open(f'clips/{n}.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    p0=PAD/tp;i=int((at-p0)*SR);y0=y
    if i<0:y=y[-i:];i=0          # only silence is cut: the padding reaches back before 0:00
    m=min(len(y),len(out)-i);assert abs(out[i:i+m][np.abs(y[:m])>.002]).max(initial=0)<.02,('overlap',n);out[i:i+m]+=y[:m];y=y0
    h=align(ff(y,'-ar','16000'),txt);toks=txt.replace('—','— ').split();assert len(toks)==len(h),(n,h);end=len(y)/SR
    while db(y,end)<-42:end-=.005
    ws=[(x[1],min(x[2],end)) for x in h];ws[-1]=(ws[-1][0],end);seg.append(dict(name=n,who=k,s=at,e=round(at-p0+end,3),words=len(toks),lim=lim))
    for tk,(x0,x1) in zip(toks,ws):W.append(dict(w=tk,seg=n,s=round(at-p0+x0,3),e=round(at-p0+x1,3)))
    d=at-p0+end-at;print(f"{n:8s} {at:5.2f}-{at-p0+end:5.2f} (limit {lim})  {len(toks)/d:.2f} words/s  front {db(y,p0-.03):.0f} dB")
    if k=='R':
        for fr in range(int(at*FPS),min(NF,int(seg[-1]['e']*FPS)+1)):
            j=int((fr/FPS-at+p0)*SR);v=np.sqrt((y[max(0,j-500):max(1,j+700)]**2).mean()) if 0<=j<len(y) else 0;env[fr]=v;who[fr]=k
out=np.tanh(out*1.1);o=out[:int(DUR*SR)]/abs(out).max()*.95;assert abs(o[int(57.6*SR):int(58.*SR)]).max()==0
w=wave.open('voice.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w'),indent=0);json.dump(seg,open('segments.json','w'),indent=1);json.dump(dict(fps=FPS,env=[round(float(v/env.max()),3) for v in env],who=who),open('talk.json','w'))
