import numpy as np,subprocess,json,wave
SR=48000;DU=56.0
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice_raw.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
RAW=json.load(open('raw_words.json'))
# name, who, raw start, raw end, place at, tempo, exact script words
S=[('hook','N',.0,2.68,.03,1.15,'Lightning blew Kade straight through a steel container.'),('clap','N',3.04,5.24,2.50,1.08,'He just grinned and clapped his hands.'),
('reels','N',5.37,9.30,5.00,1.18,'Giant neon slot reels erupted across the entire dockyard.'),('rival','N',9.74,13.15,8.42,1.15,'His rival, Torren, charged a massive bolt, smirking.'),('over','T',13.52,14.90,11.45,1.0,'Game over, gambler.'),
('rule','N',15.37,20.28,12.95,1.15,'One rule: hit triple sevens, and Kade becomes unbreakable for four straight minutes.'),('miss','N',20.57,21.83,17.28,1.08,"Miss, and he's done."),
('swing','N',22.26,26.27,18.52,1.15,'Torren swung his crackling anchor, slamming Kade down as the reels locked.'),('s1','N',26.63,27.13,22.15,1.0,'Seven.'),('s2','N',27.46,27.90,22.94,1.0,'Seven.'),('s3','N',28.20,28.97,23.80,1.05,'Seven!'),('jack','N',28.97,29.80,24.60,1.0,'Jackpot!'),
('gold','N',30.10,34.56,25.50,1.12,'Blinding gold light exploded, and loud dance music blasted from the sky.'),('pop','N',34.74,39.62,29.55,1.15,'Kade popped up laughing, bouncing to the beat as emerald sparks healed every scratch.'),
('fire','N',39.95,43.42,34.00,1.12,"Torren fired a point-blank thunderbolt straight into Kade's chest."),('never','N',43.72,45.38,37.50,1.05,'Kade never stopped dancing.'),('scorch','N',45.63,47.22,39.20,1.0,'The scorch vanished on the beat.'),
('froze','N',47.60,50.24,41.10,1.08,'Torren froze, then cracked a wild grin.'),('wait','T',50.58,52.68,43.70,1.05,'Wait out the clock? No way.'),('loud','T',52.66,53.72,45.75,1.05,'Turn it louder!'),
('groove','N',53.99,58.42,47.00,1.05,'Kade grooved straight through a storm of lightning and blasted Torren across the yard.'),('fever','K',58.70,60.28,52.60,1.0,'Always bet on the fever!')]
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
    if c in'TK':
        for fr in range(int(at*30),min(NF,int(end*30)+1)):
            j=int((fr/30-at)*SR);v=np.sqrt((x[max(0,j-400):max(1,j+800)]**2).mean()) if 0<=j<len(x) else 0;env[fr]=v;who[fr]=c
assert k==len(RAW);out=np.tanh(out*1.1);pk=abs(out).max();o=out[:int(DU*SR)]/pk*.95
w=wave.open('voice.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w'),indent=0);json.dump(seg,open('segments.json','w'),indent=1);json.dump(dict(env=[round(float(v/env.max()),3) for v in env],who=who),open('talk.json','w'))
print(len(W),'words');print(' '.join(f"{w['w']}@{w['s']:.2f}" for w in W))
