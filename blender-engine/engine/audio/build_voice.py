# every line: found by its true sound edges, padded with 150 ms of silence, never front-trimmed
import numpy as np,subprocess,json,wave,os
import align as AL
SR=48000;DU=78.0;PAD=.150;os.makedirs('clips',exist_ok=True)
def rd(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
SP=json.load(open('spans.json'));raw={k:rd(f'raw_{k}.mp3') for k in'NJA'}
NEW=dict(zero='z1.mp3',ghost='n2.mp3',imp='n3.mp3',shot='n4.mp3',fist='n7.mp3',half='h1.mp3')
# name, who, onset, latest end, longest pause kept, exact words
L=[('zero','N',.90,2.66,.10,'Zero rank. Zero chance.'),('grav','N',2.72,4.68,.05,'Against a tyrant who bends gravity.'),('rat','A',5.86,7.90,.06,'A street rat challenging a king?'),('place','A',8.10,9.30,.1,'Know your place.'),
('floor','N',11.44,13.52,.06,'One flick cracked the entire floor.'),('swing','N',16.40,18.32,.1,'Yet the underdog kept swinging—'),('ghost','A',18.42,20.32,.08,"You're punching at ghosts, boy."),('shot','N',20.36,21.76,.07,'Missing every single shot.'),
('end','A',27.95,30.10,.18,"Still breathing? Let's end this."),('trap','J',31.2,33.45,.2,'Thanks for standing inside my trap.'),('tether','N',38.75,40.50,.1,'A closed-loop kinetic tether.'),('half','N',40.74,43.02,.08,"Splitting the tyrant's power right in half."),
('miss','N',43.30,45.28,.1,"Those missed swings weren't mistakes—"),('wired','N',45.36,47.24,.1,'He wired the entire bell-tower.'),('mine','J',47.60,50.10,.1,'Every ounce of your strength is mine now.'),('imp','A',50.34,52.07,.07,'Impossible—you took half my power!'),
('hands','N',53.42,55.70,.1,'No more tricks. Just equal hands.'),('real','J',55.97,58.25,.12,'Come on, king—fight me for real!'),('fist','J',66.18,68.00,.06,'Hit me harder—charge my fist!'),('own','N',68.20,70.50,.1,'Your own force just charged his counter.'),('nobody','N',75.50,77.50,.1,'Never count out a nobody.')]
db=lambda x,t,h=.008:20*np.log10(np.sqrt((x[max(0,int((t-h)*SR)):int((t+h)*SR)]**2).mean()+1e-12)) if int((t+h)*SR)>0 and int((t-h)*SR)<len(x) else -99
out=np.zeros(int(SR*(DU+1)));W=[];seg=[];NF=int(DU*30);env=np.zeros(NF+1);who=['']*(NF+1)
ds=lambda x:np.asarray(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','16000','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout and np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','16000','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32))
for n,k,at,lim,mg,txt in L:
    if n in NEW:
        a=rd(NEW[n]);h=AL.align(ds(a),txt);s=max(0,h[0][1]-.04)
        while s>0 and db(a,s)>-60:s-=.01
        e=min(len(a)/SR,h[-1][2]);
    else:
        q=SP[n];a=raw[q['k']];h=q['w'];s=q['s'];e=q['e']
    # tail: stop where the sound has really died away
    while e>h[-1][1]+.12 and db(a,e)<-46:e-=.01
    e=min(e+.05,len(a)/SR);s=max(0,s-.01)
    # pauses inside the line longer than mg are shortened, only where it is truly quiet
    P=[];last=s;lv=np.array([db(a,t) for t in np.arange(s,e,.01)]);qt=lv<-38;i=0
    while i<len(qt):
        if qt[i]:
            j=i
            while j<len(qt) and qt[j]:j+=1
            t0,t1=s+i*.01,s+j*.01
            if i>3 and j<len(qt)-3 and t1-t0>max(mg,.07)+.05:P.append(a[int(last*SR):int((t0+max(mg,.07)*.5)*SR)].copy());last=t1-max(mg,.07)*.5
            i=j
        else:i+=1
    P.append(a[int(last*SR):int(e*SR)].copy());f=int(.008*SR);y=P[0]
    for z in P[1:]:r=np.linspace(0,1,f);y=np.concatenate([y[:-f],y[-f:]*(1-r)+z[:f]*r,z[f:]])
    y[-f*3:]*=np.linspace(1,0,f*3);y[:96]*=np.linspace(0,1,96)
    tp=max(1.,len(y)/SR/(lim-at));y=np.concatenate([np.zeros(int(PAD*SR)),y,np.zeros(int(PAD*SR))])
    if tp>1.004:y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={tp:.4f}:pitchq=quality:transients=crisp','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy()
    rms=np.sqrt((y[np.abs(y)>.02]**2).mean());y=y*np.clip(.16/rms,.5,2.6);w=wave.open(f'clips/{n}.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    p0=PAD/tp;i=int((at-p0)*SR);m=min(len(y),len(out)-i);assert abs(out[i:i+m][np.abs(y[:m])>.002]).max(initial=0)<.02,('overlap',n);out[i:i+m]+=y[:m]
    h=AL.align(ds(y),txt);toks=[t for t in txt.replace('—','— ').split()];j=0;ws=[]
    for tk in toks:
        c=max(1,len([q_ for q_ in tk.replace('closed-loop','closed loop').split() if q_]));ws.append((h[j][1],h[j+c-1][2]));j+=c
    assert j==len(h),(n,h)
    end=len(y)/SR
    while db(y,end)<-42:end-=.005
    seg.append(dict(name=n,who=k,s=at,e=round(at-p0+end,3)))
    for tk,(x0,x1) in zip(toks,ws):W.append(dict(w=tk,seg=n,s=round(at-p0+x0,3),e=round(at-p0+min(x1,end),3)))
    print(f'{n:7s} tempo {tp:.2f}  {at:.2f}-{at-p0+end:.2f} (limit {lim})  front {db(y,p0-.03):.0f} dB',' '.join(f'{x1-x0:.2f}' for x0,x1 in ws))
    if k in'JA':
        for fr in range(int(at*30),min(NF,int(seg[-1]['e']*30)+1)):
            j=int((fr/30-at+p0)*SR);v=np.sqrt((y[max(0,j-400):max(1,j+800)]**2).mean()) if 0<=j<len(y) else 0;env[fr]=v;who[fr]=k
out=np.tanh(out*1.1);pk=abs(out).max();o=out[:int(DU*SR)]/pk*.95;assert abs(o[int(37.6*SR):int(38.*SR)]).max()==0
w=wave.open('voice.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w'),indent=0);json.dump(seg,open('segments.json','w'),indent=1);json.dump(dict(env=[round(float(v/env.max()),3) for v in env],who=who),open('talk.json','w'))
