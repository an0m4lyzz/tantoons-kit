import numpy as np,subprocess,json,wave
SR=48000;DU=43.0
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice_raw.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
RAW=[(p.rsplit(' ',2)[0],float(p.rsplit(' ',2)[1]),float(p.rsplit(' ',2)[2])) for p in open('words_raw.txt').read().strip().split('|')]
# name, who, raw start, raw end, place at, tempo, exact script words
S=[('threw','N',.0,2.74,.10,1.06,'Renji threw both his weapons, and missed.'),('plan','N',3.05,4.02,2.80,1.0,'That was the plan.'),('stone','N',4.36,5.85,4.05,1.03,'Kazen controls stone.'),('swung','N',6.29,10.37,5.85,1.06,'Renji swung first, and a giant hand of rubble snatched him out of the air.'),
('beats','K',10.60,12.24,10.15,1.0,'Stone beats lightning.'),('arch','N',12.55,14.74,12.05,1.04,'Then it threw him onto the highest arch.'),('clip','N',15.11,18.09,14.95,1.05,'So Renji unclipped his wrist cuffs, and threw them both.'),('flew','N',18.41,19.97,18.15,1.03,'They flew right past Kazen.'),('serious','K',20.25,21.35,19.95,1.0,'Seriously?'),
('aim','N',21.70,23.20,21.35,1.03,"But Renji wasn't aiming at him."),('rods','N',23.55,25.30,23.65,1.03,'The cuffs were lightning rods.'),('ran','N',25.66,28.26,25.75,1.03,'He ran until the whole arena turned white.'),
('called','N',28.66,30.88,30.25,1.03,'Kazen called his stones one last time.'),('moved','N',31.28,32.13,32.80,1.0,'Nothing moved.'),('glass','N',32.51,33.96,34.05,1.0,'They had turned to glass.'),('kick','N',34.27,35.92,35.95,1.02,'One kick shattered it all.'),('last','R',36.25,37.97,39.95,1.0,'Still think stone beats lightning?')]
out=np.zeros(int(SR*(DU+1)));W=[];seg=[];NF=int(DU*30);env=np.zeros(NF+1);who=['']*(NF+1);k=0
norm=lambda q:''.join(c for c in q.lower() if c.isalpha())
for n,c,s,e,at,tp,txt in S:
    x=a[int(s*SR):int(e*SR)].copy();f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    if abs(tp-1)>.005:x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={tp}:pitchq=quality','-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True).stdout,np.float32)
    rms=np.sqrt((x[np.abs(x)>.02]**2).mean()) if (np.abs(x)>.02).any() else .1
    x=x*np.clip(.16/rms,.7,2.4)
    i=int(at*SR);out[i:i+len(x)]+=x;end=at+len(x)/SR
    if seg and seg[-1]['e']>at+.02:print('overlap',n,seg[-1]['e'],at)
    seg.append(dict(name=n,who=c,s=at,e=round(end,3)))
    for w in txt.split():
        rw=[];need=norm(w)
        got=''
        while norm(got)!=need:rw.append(RAW[k]);got+=RAW[k][0];k+=1;assert len(got)<30,(w,got)
        W.append(dict(w=w,seg=n,s=round(at+(rw[0][1]-s)/tp,3),e=round(at+(rw[-1][2]-s)/tp,3)))
    if c in'KR':
        for fr in range(int(at*30),min(NF,int(end*30)+1)):
            j=int((fr/30-at)*SR);v=np.sqrt((x[max(0,j-400):max(1,j+800)]**2).mean()) if 0<=j<len(x) else 0;env[fr]=v;who[fr]=c
assert k==len(RAW),k;out=np.tanh(out*1.1);pk=abs(out).max();o=out[:int(DU*SR)]/pk*.95
w=wave.open('voice.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w'),indent=0);json.dump(seg,open('segments.json','w'),indent=1);json.dump(dict(env=[round(float(v/env.max()),3) for v in env],who=who),open('talk.json','w'))
print(len(W),'words');print(' '.join(f"{w['w']}@{w['s']:.2f}" for w in W))
