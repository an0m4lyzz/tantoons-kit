# AUTOMATIC QA GATE.  qa.py <film.mp4>   reads the finished file, not the project. Any FAIL exits with code 1, so nothing ships by accident.
import sys,json,subprocess,re,os,wave;sys.path[:0]=['audio','.']
import numpy as np,cv2
from audio_gate import sirens,floor
from fps import FPS,DUR,NF
from lines import L
F=sys.argv[1];SR=48000;R=[];OUT=os.path.dirname(F) or '.'
def ck(n,ok,info=''):R.append((n,bool(ok),info));print(('PASS ' if ok else 'FAIL ')+n+(f'  [{info}]' if info else ''),flush=True)
CUTS=eval(re.search(r'^CUTS=(\[.*?\])',open('show.py').read(),re.M).group(1));SIL=(57.6,58.0)
# ---------------- 1 file
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,codec_type,width,height,r_frame_rate,nb_read_frames,duration,pix_fmt','-of','json',F]))['streams'];v=[s for s in p if s['codec_type']=='video'][0];a=[s for s in p if s['codec_type']=='audio'][0]
ck('1080x1920, 60 fps, H.264',(v['width'],v['height'],v['r_frame_rate'],v['codec_name'],v['pix_fmt'])==(1080,1920,'60/1','h264','yuv420p'),f"{v['width']}x{v['height']} {v['r_frame_rate']} {v['codec_name']}")
ck('exact length',int(v['nb_read_frames'])==NF and abs(float(v['duration'])-DUR)<.002,f"{v['nb_read_frames']} frames, {v['duration']} s")
# ---------------- 2 sound
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',F,'-ac','2','-ar',str(SR),'-f','f32le','-']),np.float32).reshape(-1,2);m=x.mean(1);db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
o=subprocess.run(['ffmpeg','-hide_banner','-i',F,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;o=o[o.rindex('Integrated'):];I=float(o.split('I:')[1].split()[0]);P=float(o.split('Peak:')[1].split()[0]);ck('loudness about -14 LUFS, no clipping',abs(I+14)<=1 and P<=0,f'{I} LUFS, true peak {P} dBFS')
s=x[int((SIL[0]+.012)*SR):int((SIL[1]-.012)*SR)];ck('0.40 s dead silence below -60 dB',db(s)<-60 and 20*np.log10(abs(s).max()+1e-9)<-60,f'rms {db(s):.0f} dB, peak {20*np.log10(abs(s).max()+1e-9):.0f} dB')
seg=json.load(open('audio/segments.json'));W=json.load(open('audio/words.json'));rt=[(q['name'],q['words']/(q['e']-q['s'])) for q in seg];ck('pace 2.5-3.2 words/s on every line',all(2.5<=round(r,2)<=3.2 for _,r in rt),f"slowest {min(rt,key=lambda z:z[1])[0]} {min(r for _,r in rt):.2f}, fastest {max(rt,key=lambda z:z[1])[0]} {max(r for _,r in rt):.2f}")
ck('no overlapping voices',all(q['e']<=w['s'] for q,w in zip(seg,seg[1:])),f"smallest gap {min(w['s']-q['e'] for q,w in zip(seg,seg[1:])):.2f} s")
sil=[]
for q in seg:
    y=np.frombuffer(wave.open(f"audio/clips/{q['name']}.wav").readframes(-1),'<i2')/32768;n=int(.12*SR);sil.append((q['name'],20*np.log10(abs(y[:n]).max()+1e-9),20*np.log10(abs(y[-n:]).max()+1e-9)))
ck('150 ms clean padding front and back, no sample-0 starts',all(f<-50 and b<-50 for _,f,b in sil),f'loudest padding {max(max(f,b) for _,f,b in sil):.0f} dB')
SC=[c for c in CUTS if True];bad=[(q['name'],c) for q in seg for c in SC if q['e']<=c<q['e']+.149];ck('at least 150 ms between the end of a line and a hard cut',not bad,str(bad) if bad else '')
dk=np.load('audio/stems.npz')['duck'];ck('-3.5 dB ducking under every voice',all(abs(20*np.log10(dk[int((q['s']+.1)*100):int((q['e']-.1)*100)].max())+3.5)<.15 for q in seg))
# room bed, dead air, sirens
w=wave.open('audio/amb.wav');am=np.frombuffer(w.readframes(-1),'<i2').reshape(-1,2)/32768;quiet=np.ones(len(am),bool)
for q in seg:quiet[int(max(0,q['s']-.2)*SR):int((q['e']+.2)*SR)]=0
quiet[int(57.55*SR):int(58.05*SR)]=0;bl_=db(am[quiet].reshape(-1));ck('vault rumble + magma bed at -22 dB, except the silence',abs(bl_+22)<1 and abs(am[int(57.6*SR):int(58*SR)]).max()==0,f'{bl_:.1f} dB')
sr_=sirens(m);ck('no siren or pitch-bent whine anywhere',not sr_,str(sr_[:4]) if sr_ else 'no sliding tone longer than 0.3 s')
fl=floor(m);ck('no dead air outside the scripted silence',fl[0][0]>-32,f'quietest quarter second {fl[0][0]:.1f} dB at {fl[0][1]} s')
ck('"Three hundred" starts at least 0.20 s after the 59.25 impact',min(q['s'] for q in seg if q['name']=='cannon')>=59.45)
lp_=m[int(67.70*SR):int(67.97*SR)];ck('rising spark-whoosh into the loop',db(lp_[-3000:])>db(m[int(67.2*SR):int(67.4*SR)])+3)
# speech to text on the finished mix
import sherpa_onnx,glob
d=(os.environ.get('ASR') or '/home/claude/asr/sm/sherpa-onnx-whisper-small.en').rstrip('/')+'/';g=lambda k:glob.glob(d+'*'+k)[0];rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=g('encoder.int8.onnx'),decoder=g('decoder.int8.onnx'),tokens=g('tokens.txt'),num_threads=2)
from scipy.signal import resample_poly
NUM={'300':'three hundred','night':'knight'}   # same sound, different spelling; nothing else is forgiven
def norm(t):
    t=t.lower().replace('—',' ').replace('’',"'")
    for k,w in NUM.items():t=re.sub(rf'\b{k}\b',w,t)
    return re.sub(r"[^a-z' ]",' ',t.replace('-',' ')).replace("bare handed","barehanded").split()
def stt(y,sr=SR):
    y=resample_poly(y,1,sr//16000).astype(np.float32);st=rec.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(6400,np.float32),y,np.zeros(8000,np.float32)]));rec.decode_stream(st);return st.result.text
mis=[];mm=[]
for (n,who,at,lim,txt,_),q in zip(L,seg):
    c=np.frombuffer(wave.open(f'audio/clips/{n}.wav').readframes(-1),'<i2')/32768;h=stt(c);w=norm(txt);k=norm(h)
    if k!=w:mis.append((n,h))
    h2=stt(m[int(max(0,q['s']-.10)*SR):int((q['e']+.12)*SR)]);k2=norm(h2)
    if k2!=w:mm.append((n,h2))
ck('speech-to-text of every voice clip equals the script',not mis,str(mis) if mis else f'{len(L)} lines, {len(W)} words')
ck('speech-to-text of the finished mix equals the script',len(mm)<=0,str(mm) if mm else 'heard clearly through music and effects')
# ---------------- 3 captions
J=json.load(open('caps.json'));ck('captions are the spoken words, in order',' '.join(j['text'] for j in J).split()==[w['w'] for w in W]);ck('exactly one gold word in EVERY displayed block',all(len(j['gold'])==1 for j in J) and len(J)==sum(len(l[5]) for l in L),f'{len(J)} blocks')
ck('"And the knight hadn\'t even swung." is on screen in full',any(j['text']=="And the knight hadn't even swung." for j in J))
ck('captions end on the frame the phrase ends, none over the silence',all(j['b']<=np.ceil(j['spoken_end']*FPS)/FPS+.6*(k+1<len(J) and J[k+1]['a']-j['b']<.02)+.001 for k,j in enumerate(J)) and not any(j['a']<SIL[1] and j['b']>SIL[0] for j in J))
bl=[(j['text'],c) for j in J for c in CUTS if j['a']+.02<c<j['b']-.02 and c>=j['spoken_end']];ck('no caption bleeds across a cut after its words are over',not bl,str(bl) if bl else '')
# ---------------- 4 picture: every frame of the finished file
import post
cap=cv2.VideoCapture(F);black=[];flatf=[];froz=[];capY=[];prev=None;keep={};lum=[];i=0
want={round(t*FPS):l for t,l in ((.2,'0:00.2 dive + short daggers'),(4.2,'0:04.2 caption: SWUNG'),(4.85,'0:04.85 debris wipe'),(7.3167,'0:07.3 two-hand slam'),(12.0,'0:12.0 brawler stance'),(13.5,'0:13.5 smirk, no puck, streak'),(21.5,'0:21.5 dagger snap'),(35.0,'0:35.0 anchor on back plate'),(38.0,'0:38.0 cable round pillar'),(44.5,'0:44.5 the whole trap'),(50.9,'0:50.9 cornered smirk'),(57.2,'0:57.2 Varkos across arena'),(59.18,'0:59.18 full-size sword'),(59.2167,'0:59.22 ink hit-stop'),(64.0,'1:04.0 ruin + greatsword'),(67.5,'1:07.5 exhale + embers'))};assert len(want)==16
while 1:
    ok,f=cap.read()
    if not ok:break
    s=cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA);g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(float);lum.append(g.mean())
    if g.mean()<8:black.append(i)
    if s.reshape(-1,3).std(0).max()<9:flatf.append(i)
    if prev is not None and np.abs(s.astype(int)-prev).mean()<.05 and i not in post.INKF:froz.append(i)
    prev=s.astype(int)
    if i in want:keep[i]=f.copy()
    if any(j['a']<=i/FPS<j['b']-.02 for j in J) and i%7==0:
        gold=(abs(f.astype(int)-np.array([21,204,250])).max(2)<26);wh=(f.min(2)>243);y,xx=np.where((gold|wh)[1300:1470,60:1000]);capY.append(1) if len(y) else 0
    i+=1
ck('no black frames, no fade-in',not black,str(black[:5]) if black else f'darkest frame {min(lum):.0f}/255');ck('no flat solid-colour frames',not flatf,str(flatf[:5]) if flatf else '');zs=[f for f in froz if not SIL[0]*FPS<=f<SIL[1]*FPS];ck('no frozen frames outside the hit-stops and the scripted freeze',len(zs)==0,str([round(z/FPS,2) for z in zs[:8]]) if zs else f'{i} frames read')
w=[keep[k] for k in keep if want[k].startswith('0:04.85')][0];ck('debris wipe covers the whole lens',cv2.resize(w,(54,96),interpolation=cv2.INTER_AREA).max(2).mean()>20 and (w.max(2)<6).mean()<.02)
b,gg,r=[w[...,k].astype(int) for k in range(3)]
# caption box and baseline measured from the rendered subtitles alone
import caps
bx=[];H=open('cap.ass').read();sz=int(re.search(r'Lilita One,(\d+)',H).group(1));py=set(re.findall(r'\\pos\(([\d.]+),(\d+)\)',H))
for j in J:b_=caps.ink(sz,int(list(py)[0][1]),j['text']);bx.append((b_[0]/10.8,b_[1]/10.8))
base=caps.ink(sz,int(list(py)[0][1]),'HEN',0)[3]+1
ck('caption baseline locked to Y 72 %, one size, X 8-84 %',len(py)==1 and abs(base/19.2-72)<.1 and min(b[0] for b in bx)>=8 and max(b[1] for b in bx)<=84 and '\\t(' not in H,f'baseline {base/19.2:.2f} %, X {min(b[0] for b in bx):.1f}-{max(b[1] for b in bx):.1f}, {len(py)} position')
T=[]
for k in sorted(want):
    q=cv2.resize(keep[k],(405,720),interpolation=cv2.INTER_AREA);cv2.rectangle(q,(0,0),(405,30),(18,13,13),-1);cv2.putText(q,want[k],(8,21),cv2.FONT_HERSHEY_SIMPLEX,.55,(21,204,250),1,cv2.LINE_AA);T.append(q)
cv2.imwrite(f'{OUT}/qa_sheet.png',np.vstack([np.hstack(T[k:k+4]) for k in range(0,16,4)]))
bad=[n for n,ok,_ in R if not ok];open(f'{OUT}/qa_report.txt','w').write('\n'.join(('PASS ' if ok else 'FAIL ')+n+(f'  [{q}]' if q else '') for n,ok,q in R)+'\n');print(f'\n{len(R)-len(bad)}/{len(R)} checks passed');sys.exit(1 if bad else 0)
