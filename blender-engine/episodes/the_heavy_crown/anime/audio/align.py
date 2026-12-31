import numpy as np,subprocess,re
from pocketsphinx import Decoder
SR=16000
def load(f,a=None,b=None):
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
    return x[int((a or 0)*SR):int(b*SR) if b else None]
D=Decoder(samprate=SR,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
EX={"tyrant's":'T AY R AH N T S','aurelius':'AO R IY L IY AH S','bell-tower':'B EH L T AW ER'}
for w,p in EX.items():D.add_word(w,p,True)
def align(x,text):   # x float mono 16k; returns [(word,start,end)]
    x=np.concatenate([np.zeros(int(.2*SR)),x/max(1e-6,abs(x).max())*.8,np.zeros(int(.2*SR))]);x=x+np.random.default_rng(0).normal(0,.0006,len(x))
    ws=[re.sub(r"[^a-z'\-]",'',w.lower()).strip('-') for w in text.replace('—',' ').replace('closed-loop','closed loop').split()];pcm=(x*32767).clip(-32768,32767).astype('<i2').tobytes()
    D.set_align_text(' '.join(ws));D.start_utt();D.process_raw(pcm,full_utt=True);D.end_utt()
    h=[(re.sub(r'\(\d\)','',s.word),s.start_frame/100-.2,s.end_frame/100+.01-.2) for s in D.seg() if s.word[0] not in '<[+']
    return h
