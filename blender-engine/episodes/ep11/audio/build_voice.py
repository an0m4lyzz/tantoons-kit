import numpy as np,subprocess,json,wave
SR=48000;DU=49.0
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice_raw.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
RAW=json.load(open('raw_words.json'))
# name, who, raw start, raw end, place at, tempo, exact script words
S=[('hook','N',.0,3.27,.10,1.18,'Two worlds collided overhead, tearing the city apart.'),('open','N',3.66,5.02,3.0,1.1,'Vael opened his hands.'),('sky','N',5.13,7.43,4.35,1.12,'A whole galaxy swallowed the sky.'),
('laugh','N',7.88,9.95,6.62,1.08,'Morvath laughed, and swung once.'),('split','N',10.04,11.96,8.75,1.08,'The galaxy split in half.'),('red','N',12.38,14.76,10.75,1.15,"Red blades tore across Vael's white jacket."),('step','N',15.12,16.82,13.0,1.12,'Morvath stepped forward, grinning.'),
('bigger','M',17.28,19.10,14.72,1.05,'Bigger just means easier to hit.'),('fin','M',19.46,20.35,16.65,1.0,"You're finished."),('brush','N',20.78,23.02,17.80,1.14,'Vael brushed dust off his collar and smirked.'),('who','V',23.33,24.62,19.92,1.03,'Who said I need a big one?'),
('crush','N',24.98,28.44,21.40,1.12,'He clapped, crushing the entire galaxy down into his palm.'),('tiny','N',28.83,29.42,24.70,1.0,'Tiny.'),('unb','N',29.68,30.55,25.42,1.0,'Unbreakable.'),('hit','N',30.80,32.72,26.50,1.1,'Morvath hit it a hundred times.'),('scratch','N',32.88,34.06,28.40,1.05,'Not one scratch.'),
('final','N',34.45,35.70,29.85,1.08,'One final strike.'),('loses','N',35.95,37.64,31.25,1.08,"Whoever's slower loses."),('lunge','N',38.10,39.28,33.15,1.0,'Morvath lunged.'),('slow','N',39.70,40.38,34.55,1.0,'Too slow.'),
('beat','N',40.77,43.56,35.68,1.10,'Vael beat him by zero point zero one seconds.'),('burst','N',43.62,47.36,38.40,1.12,'The galaxy burst, and blasted Morvath straight through a ruined tower.'),('vic','N',47.68,48.42,42.10,1.0,'Victory.'),('until','N',48.78,50.46,43.20,1.0,'Until the smoke glowed gold'),('eye','N',50.66,53.80,45.10,1.05,'and an armored titan opened its single blazing eye.')]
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
    if c in'MV':
        for fr in range(int(at*30),min(NF,int(end*30)+1)):
            j=int((fr/30-at)*SR);v=np.sqrt((x[max(0,j-400):max(1,j+800)]**2).mean()) if 0<=j<len(x) else 0;env[fr]=v;who[fr]=c
assert k==len(RAW);out=np.tanh(out*1.1);pk=abs(out).max();o=out[:int(DU*SR)]/pk*.95
w=wave.open('voice.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w'),indent=0);json.dump(seg,open('segments.json','w'),indent=1);json.dump(dict(env=[round(float(v/env.max()),3) for v in env],who=who),open('talk.json','w'))
print(len(W),'words');print(' '.join(f"{w['w']}@{w['s']:.2f}" for w in W))
