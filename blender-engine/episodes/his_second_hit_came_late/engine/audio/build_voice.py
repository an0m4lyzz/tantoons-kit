# Every line cut at its real sound edges, exactly 150 ms of digital silence front and back, tempo never over 1.05x, no silence removal filter:
# only the pauses BETWEEN sentences inside a take are shortened, with short fades, and no word is touched.
import sys,os;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path[:0]=[HERE,os.path.dirname(HERE)]
import numpy as np,subprocess,json,wave
from fps import FPS,DUR,NF
from lines import L
from align import align,toks,load
SR=48000;PAD=.150;PN=int(PAD*SR);os.makedirs('clips',exist_ok=True)
SP=json.load(open('spans.json'));CFG=json.load(open('takes.json'))   # name -> {take, at (frame), cap (longest pause kept), tempo}
def ff(x,*a):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-',*a,'-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
def tight(y,cap,thr=34):
    n=int(.005*SR);e=np.array([20*np.log10(np.sqrt((y[i:i+n]**2).mean())+1e-9) for i in range(0,len(y)-n,n)]);e=np.convolve(np.pad(e,2,'edge'),np.ones(5)/5,'valid');q=e<e.max()-thr;o=[];i=0;last=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if (j-i)*.005>cap and i>16 and j<len(q)-8:
                c=int(cap*SR/2);a=y[last:i*n+c].copy();a[-240:]*=np.linspace(1,0,240);o.append(a);last=j*n-c;y[last:last+240]*=np.linspace(0,1,240)
            i=j
        else:i+=1
    o.append(y[last:]);return np.concatenate(o)
db=lambda x,t,h=.006:20*np.log10(np.sqrt((x[max(0,int((t-h)*SR)):max(1,int((t+h)*SR))]**2).mean()+1e-12))
raw={};out=np.zeros(int(SR*DUR));W=[];SEG=[];miss=[]
for i,(n,who,a0,b0,txt,_) in enumerate(L):
    c=CFG.get(n,{});tk=c.get('take',who+'0')
    if tk not in SP.get(n,{}):miss.append(n);continue
    if tk not in raw:raw[tk]=load(f'raw_{tk[:2]}.mp3',SR)
    q=SP[n][tk];y=raw[tk][int(q['s']*SR):int(q['e']*SR)].copy();y=y-y.mean();y[:144]*=np.linspace(0,1,144);y[-960:]*=np.linspace(1,0,960)
    if 'trim' in c:n_=int(.06*SR);y=y[:len(y)-int(c['trim']*SR)].copy();y[-n_:]*=np.linspace(1,0,n_)**1.3   # a long hum at the end of a word
    if 'cap' in c:y=tight(y,c['cap'])
    if 'eq' in c:y=ff(y,'-af',','.join(f'equalizer=f={f}:t=q:w=1.1:g={g}' for f,g in c['eq']));y[:96]*=np.linspace(0,1,96);y[-240:]*=np.linspace(1,0,240)   # a small lift where a soft consonant lives
    if 'hold' in c:   # hold one soft consonant a few hundredths longer: [from, to, how much], crossfaded at both ends
        i_,j_,f_=int(c['hold'][0]*SR),int(c['hold'][1]*SR),c['hold'][2];m_=int(.012*SR);p=y[i_-m_:j_+m_];z=ff(np.pad(p,(4800,4800)),'-af',f'rubberband=tempo={1/f_:.4f}:pitchq=quality');c_=int(4800*f_);z=z[c_:c_+int(len(p)*f_)].copy();w=np.linspace(0,1,m_);z[:m_]=z[:m_]*w+p[:m_]*(1-w);z[-m_:]=z[-m_:]*(1-w)+p[-m_:]*w;y=np.concatenate([y[:i_-m_],z,y[j_+m_:]])
    tp=c.get('tempo',1.);assert 1/1.05-1e-6<=tp<=1.05+1e-6,(n,tp)
    if c.get('pitch'):y=ff(y,'-af',f"rubberband=pitch={c['pitch']}:pitchq=quality:transients=crisp,highshelf=f=3200:g=2.5");y[:144]*=np.linspace(0,1,144);y[-480:]*=np.linspace(1,0,480)
    if tp!=1:y=ff(y,'-af',f'rubberband=tempo={tp:.4f}:pitchq=quality:transients=crisp:formant=preserved');y[:144]*=np.linspace(0,1,144);y[-480:]*=np.linspace(1,0,480)
    rms=np.sqrt((y[np.abs(y)>.02]**2).mean());y=np.clip(y*(.165/rms),-.98,.98)
    clip=np.concatenate([np.zeros(PN),y,np.zeros(PN)]);w=wave.open(f'clips/{n}.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((clip*32767).astype('<i2').tobytes())
    f0=c.get('at',a0);s=f0/FPS;k=int(round(s*SR));assert k+len(y)<=len(out),(n,'runs past the end')
    assert abs(out[max(0,k-1):k+len(y)]).max()==0,('overlap',n);out[k:k+len(y)]+=y
    h=align(ff(y,'-ar','16000'),txt);T=toks(txt);end=len(y)/SR
    while db(y,end)<-40:end-=.004
    st=0.
    while db(y,st)<-40:st+=.004
    ws=[[x[1],x[2]] for x in h];ws[0][0]=st;ws[-1][1]=end
    for t_,(x0,x1) in zip(T,ws):W.append(dict(line=i,seg=n,who=who,w=t_,s=round(s+max(0,x0),3),e=round(s+min(end,x1),3)))
    SEG.append(dict(name=n,who=who,s=round(s+st,3),e=round(s+end,3),words=len(T),tempo=tp,take=tk));print(f"{n:10s}{tk} F{(s+st)*FPS:6.1f}-{(s+end)*FPS:6.1f}  brief {a0}-{b0}  {len(T)/(end-st):.2f} w/s  tempo {tp}")
for a,b in zip(SEG,SEG[1:]):
    if b['s']-a['e']<.15:print('TOO CLOSE',a['name'],b['name'],round(b['s']-a['e'],3))
w=wave.open('voice.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((out*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w',encoding='utf-8'),indent=0,ensure_ascii=False);json.dump(SEG,open('segments.json','w'),indent=1);print('missing:',miss or 'none')
