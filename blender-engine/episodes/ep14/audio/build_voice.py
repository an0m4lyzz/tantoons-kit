import numpy as np,subprocess,json,wave
SR=48000;DU=49.7
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice_raw.mp3','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).copy()
RAW=[(p.rsplit(' ',2)[0],float(p.rsplit(' ',2)[1]),float(p.rsplit(' ',2)[2])) for p in open('words_raw.txt').read().strip().split('|')]
# name, who, raw start, raw end, place at, tempo, exact script words
S=[('drop','N',.19,4.14,.10,1.10,'One raindrop fell, and got sliced cleanly in half.'),('web','N',4.20,7.66,3.78,1.12,'The whole forest was rigged with invisible steel wires.'),
('charge','N',7.70,10.00,6.94,1.08,'Kairo charged with his water-wrapped blade,'),('snap','N',10.01,12.54,9.12,1.08,'and the wires snapped it clean in two.'),('flex','N',12.57,15.43,11.52,1.07,'Sable flexed his brass fingers, smirking.'),
('cant','S',15.49,17.72,14.26,1.0,"Water can't cut tension steel."),('cage','N',17.80,21.12,16.56,1.10,'The wires tightened from every side like a closing cage.'),('noway','N',21.16,22.34,19.64,1.03,'No way out.'),('half','N',22.40,23.50,20.82,1.0,'Half a sword.'),
('slam','N',23.64,26.82,21.98,1.08,'So Kairo slammed his broken steel across his flint-brace,'),('blast','N',26.85,29.13,24.96,1.06,'blasting sparks down every wire.'),('red','N',29.17,30.26,27.20,1.0,'They glowed red.'),('orange','N',30.28,31.30,28.34,1.0,'Then orange.'),('white','N',31.33,31.965,29.40,1.0,'Then white.'),
('touch','N',32.46,35.53,30.20,1.05,'And one cold raindrop touched the tightest wire.'),('crack','N',35.645,37.13,33.60,1.0,'It cracked like ice.'),('spun','N',37.17,40.50,35.12,1.06,'Kairo spun into a roaring spiral of rain and steam,'),('shatter','N',40.52,42.49,38.32,1.04,'shattering the entire cage.'),
('launch','N',42.50,45.94,40.72,1.06,'The blast launched Sable crashing through a glowing shrine wall.'),('hiss','N',45.985,48.80,44.62,1.06,"Rain hissed off Kairo's steaming half-blade."),('plenty','K',48.86,50.36,47.45,1.0,'Half a sword was plenty.')]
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
    if c in'KS':
        for fr in range(int(at*30),min(NF,int(end*30)+1)):
            j=int((fr/30-at)*SR);v=np.sqrt((x[max(0,j-400):max(1,j+800)]**2).mean()) if 0<=j<len(x) else 0;env[fr]=v;who[fr]=c
assert k==len(RAW),k;out=np.tanh(out*1.1);pk=abs(out).max();o=out[:int(DU*SR)]/pk*.95
w=wave.open('voice.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
json.dump(W,open('words.json','w'),indent=0);json.dump(seg,open('segments.json','w'),indent=1);json.dump(dict(env=[round(float(v/env.max()),3) for v in env],who=who),open('talk.json','w'))
print(len(W),'words');print(' '.join(f"{w['w']}@{w['s']:.2f}" for w in W))
