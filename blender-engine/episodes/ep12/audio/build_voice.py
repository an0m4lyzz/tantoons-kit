import numpy as np,subprocess,json,wave
SR=48000;DU=52.5
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice_raw.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
RAW=json.load(open('raw_words.json'))
# name, who, raw start, raw end, place at, tempo, exact script words
S=[('eye','N',.0,4.12,.10,1.18,'The titan opened its eye, and everything it saw turned to gold.'),('threw','N',4.53,6.04,3.72,1.1,'Vael threw his galaxy.'),('froze','N',6.24,8.08,5.15,1.1,'It froze solid in mid air.'),
('burst','N',8.40,10.56,7.0,1.12,'Morvath burst from the tower, grinning.'),('two','N',10.75,11.95,9.0,1.05,'Two against one.'),('run','N',12.31,15.80,10.3,1.1,'Vael ran straight up a skyscraper, gold chasing his heels.'),
('hit','N',16.08,16.91,13.6,1.05,"He couldn't hit it."),('look','N',17.10,18.37,14.45,1.05,"He couldn't even look at it."),('land','N',18.68,21.95,15.85,1.12,'So he landed on a rooftop spire, and stopped running.'),
('hung','N',22.42,24.77,19.0,1.1,'He hung one last galaxy over the city.'),('cars','N',25.10,26.26,21.3,1.05,'Cars floated.'),('wind','N',26.45,28.80,22.5,1.1,'Ten thousand windows ripped loose.'),
('wide','N',29.16,30.81,24.8,1.1,"Morvath's eyes went wide."),('dont','M',30.97,31.80,26.4,1.0,"Don't look up!"),('late','N',32.10,32.81,27.4,1.0,'Too late.'),('snap','N',33.15,34.16,28.2,1.0,'Vael snapped.'),
('mirror','N',34.41,36.14,29.5,1.08,'Every window became a mirror.'),('saw','N',36.35,38.01,31.3,1.05,'The titan saw itself.'),('statue','N',38.29,39.76,33.1,1.0,'One golden statue.'),('dust','N',40.05,41.19,34.9,1.0,'Then dust.'),
('smiled','N',41.65,42.61,36.4,1.0,'Vael smiled.'),('won','N',42.88,43.50,37.45,1.0,"He'd won."),('gone','N',43.81,45.24,38.4,1.05,'But his galaxy was gone,'),('moving','N',45.61,47.44,39.95,1.1,'and Morvath was already moving.'),
('slower','N',47.86,49.71,42.12,1.05,'This time, Vael was slower.'),('by','N',49.94,52.28,43.95,1.08,'By zero point zero one seconds.'),('knee','N',52.66,53.81,46.5,1.0,'He dropped to one knee.'),('hand','N',54.19,55.58,48.0,1.05,'Morvath held out his hand.'),
('each','M',55.96,56.59,49.6,1.0,'One each.'),('best','M',56.83,57.50,50.35,1.0,'Best of three?')]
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
