import numpy as np,subprocess,re
from pocketsphinx import Decoder
SR=16000
def load(f,sr=SR):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-']),np.float32).copy()
D=Decoder(samprate=SR,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
for w_,p_ in {'midair':'M IH D EH R','polarity':'P AH L EH R AH T IY','point-blank':'P OY N T B L AE NG K','checkmate':'CH EH K M EY T','plasma':'P L AE Z M AH','lethal':'L IY TH AH L',"shell's":'SH EH L Z','piling':'P AY L IH NG','budge':'B AH JH'}.items():
    if D.lookup_word(w_) is None:D.add_word(w_,p_,True)
clean=lambda w:re.sub(r"[^a-z'\-]",'',w.lower()).strip('-')
def toks(text):return text.replace('—','— ').split()
def align(x,text):   # x float mono 16k -> [(word,start,end)]
    x=np.concatenate([np.zeros(int(.2*SR)),x/max(1e-6,abs(x).max())*.8,np.zeros(int(.2*SR))]);x=x+np.random.default_rng(0).normal(0,.0006,len(x))
    ws=[clean(w) for w in toks(text)];pcm=(x*32767).clip(-32768,32767).astype('<i2').tobytes()
    D.set_align_text(' '.join(ws));D.start_utt();D.process_raw(pcm,full_utt=True);D.end_utt()
    h=[(re.sub(r'\(\d\)','',s.word),s.start_frame/100-.2,s.end_frame/100+.01-.2) for s in D.seg() if s.word[0] not in '<[+']
    assert len(h)==len(ws),(ws,h);return h
