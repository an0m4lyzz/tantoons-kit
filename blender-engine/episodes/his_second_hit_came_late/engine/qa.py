# QUALITY GATE. Everything episode-specific comes from episode.json.   qa.py audio          checks the clips and the mix
#                                    qa.py film <mp4>     reads the finished file, frame by frame.   Any FAIL exits with code 1.
import sys,os,json,re,subprocess,wave,glob
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path[:0]=[HERE,HERE+'/audio']
import numpy as np
from fps import FPS,DUR,NF,EP,SILENCE,HERO_F
from lines import L
from align import toks
SR=48000;R=[];S0,S1=SILENCE;MODE=sys.argv[1];F=sys.argv[2] if MODE=='film' else 'audio/mix.wav'
def ck(n,ok,info=''):R.append((n,bool(ok),info));print(('PASS ' if ok else 'FAIL ')+n+(f'  [{info}]' if info else ''),flush=True)
db=lambda y:20*np.log10(np.sqrt((np.asarray(y,float)**2).mean())+1e-9)
rd=lambda f:np.frombuffer(wave.open(f).readframes(-1),'<i2')/32768
SEG=json.load(open('audio/segments.json'));W=json.load(open('audio/words.json',encoding='utf-8'));names=[l[0] for l in L]
# ---------------------------------------------------------------- sound
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',F,'-ac','2','-ar',str(SR),'-f','f32le','-']),np.float32).reshape(-1,2);m=x.mean(1)
o=subprocess.run(['ffmpeg','-hide_banner','-i',F,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr;o=o[o.rindex('Integrated'):];I=float(o.split('I:')[1].split()[0]);P=float(o.split('Peak:')[1].split()[0])
ck(f'all {len(L)} lines are in the film',[s['name'] for s in SEG]==names,'missing '+', '.join(n for n in names if n not in [s['name'] for s in SEG]) if len(SEG)<len(L) else '')
ck('loudness -14 LUFS +/- 0.5, true peak <= -1 dBTP',abs(I+14)<=.5 and P<=-1.,f'{I} LUFS, {P} dBTP')
s=x[int(S0*SR):int(S1*SR)] if S1>S0 else np.zeros((4800,2));i=s[int(.024*SR):-int(.024*SR)]   # brief: whole window < -60 dBFS RMS. AAC smears one packet (21 ms) at each edge, so peak is judged inside that; the WAV must be all zeros
ck(f'dead silence {S0:.2f}-{S1:.2f} s, 0.35-0.45 s, below -60 dBFS',.349<=S1-S0<=.451 and db(s)<-60 and 20*np.log10(abs(i).max()+1e-9)<-60 and (MODE=='film' or abs(s).max()==0),f'rms {db(s):.0f} dB')
bad=[]
for q in SEG:y=rd(f"audio/clips/{q['name']}.wav");n=int(.15*SR);bad+=[q['name']] if abs(y[:n]).max()>0 or abs(y[-n:]).max()>0 or abs(y[n:n+int(.03*SR)]).max()==0 else []
ck('exactly 150 ms digital silence front and back of every clip',not bad,str(bad) if bad else f'{len(SEG)} clips');gp=[(b['s']-a['e'],a['name']) for a,b in zip(SEG,SEG[1:])]
ck('no overlapping voices, at least 0.15 s apart',min(gp)[0]>=.15,f'smallest gap {min(gp)[0]:.2f} s after "{min(gp)[1]}"');ck('no voice stretched over 1.05x',all(1/1.0501<=q['tempo']<=1.0501 for q in SEG))
dk=np.load('audio/stems.npz')['duck'];ck('music and sub ducked -3.5 dB under every voice',all(abs(20*np.log10(dk[int((q['s']+.03)*100):int((q['e']-.01)*100)].max())+3.5)<.1 for q in SEG))
from audio_gate import sirens,floor
sr_=sirens(m,0,DUR);ck('no siren or sliding whine',not sr_,str(sr_[:4]) if sr_ else '');fl=floor(m,silence=SILENCE);ck('no dead air outside the scripted silence',fl[0][0]>-32,f'quietest quarter second {fl[0][0]:.1f} dB at {fl[0][1]} s')
if not glob.glob((os.environ.get('ASR') or EP.get('whisper') or os.path.dirname(HERE)+'/download/whisper')+'/**/*encoder.int8.onnx',recursive=True):sys.exit('Speech checker missing: download sherpa-onnx-whisper-small.en and put its folder in episode.json as "whisper" (see kit/README.md).')
import sherpa_onnx
from scipy.signal import resample_poly
d=os.environ.get('ASR') or EP.get('whisper') or os.path.dirname(HERE)+'/download/whisper';G=lambda k:glob.glob(d+'/**/*'+k,recursive=True)[0];rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=G('encoder.int8.onnx'),decoder=G('decoder.int8.onnx'),tokens=G('tokens.txt'),num_threads=4)
SAME=EP.get('same_words',{})   # {'mid air':'midair'}: spellings the listener writes differently
def norm(t):
    t=re.sub(r"[^a-z' ]",' ',t.lower().replace('—',' ').replace('’',"'").replace('-',' '))
    for a,b in SAME.items():t=re.sub(r'\b'+a+r'\b',b,re.sub(' +',' ',t))
    return t.split()
def stt(y):y=resample_poly(y,1,3).astype(np.float32);st=rec.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(6400,np.float32),y,np.zeros(8000,np.float32)]));rec.decode_stream(st);return st.result.text
mis=[];mm=[];TX={l[0]:l[4] for l in L}
for q in SEG:
    w=norm(TX[q['name']]);h=stt(rd(f"audio/clips/{q['name']}.wav"));mis+=[(q['name'],h.strip())] if norm(h)!=w else [];h=stt(m[int(max(0,q['s']-.08)*SR):int((q['e']+.10)*SR)]);mm+=[(q['name'],h.strip())] if norm(h)!=w else []
ck('speech-to-text of every clip equals the script',not mis,str(mis) if mis else f'{len(SEG)} lines');ck('speech-to-text through the finished mix equals the script',not mm,str(mm) if mm else 'every word heard over music and effects')
# ---------------------------------------------------------------- captions
if os.path.exists('caps.json'):
    J=json.load(open('caps.json',encoding='utf-8'));sp={q['name']:[w for w in W if w['seg']==q['name']] for q in SEG};BY={n:[j for j in J if j['name']==n] for n in sp};ck('captions equal the spoken words',all(' '.join(' '.join(r for j in BY[n] for r in j['rows']).replace('—','— ').split())==' '.join(toks(TX[n])) for n in sp))
    ck('captions on and off within one frame of the speech, no gap between phrases',all(abs(BY[n][0]['fa']-sp[n][0]['s']*FPS)<=1.05 and abs(BY[n][-1]['fb']-sp[n][-1]['e']*FPS)<=1.05 and all(a['fb']==b['fa'] for a,b in zip(BY[n],BY[n][1:])) for n in sp));ck('one gold word per line, one row at a time',all(sum(len(j['gold']) for j in BY[n])==1 for n in sp) and all(len(j['rows'])==1 for j in J))
    ck('pill inside X 10-82 % and Y 70-75 %',all(j['box'][0]>=108-1 and j['box'][2]<=885.6+1 and j['box'][1]>=.70*1920-1 and j['box'][3]<=.75*1920+1 for j in J));ck('no caption over the silence',not any(j['a']<S1 and j['b']>S0 for j in J))
# ---------------------------------------------------------------- picture
if MODE=='film':
    import cv2,post
    p=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,codec_type,width,height,r_frame_rate,nb_read_frames,duration,pix_fmt,bit_rate','-of','json',F]))['streams'];v=[s for s in p if s['codec_type']=='video'][0]
    VW=int(EP.get('width',2160));VH=VW*16//9;ck(f'{VW}x{VH}, 60 fps, H.264',(v['width'],v['height'],v['r_frame_rate'],v['codec_name'],v['pix_fmt'])==(VW,VH,'60/1','h264','yuv420p'),f"{int(v.get('bit_rate',0))/1e6:.1f} Mbit/s");ck(f'exactly {NF} frames, {DUR:.2f} s',int(v['nb_read_frames'])==NF and abs(float(v['duration'])-DUR)<.002,f"{v['nb_read_frames']} frames, {v['duration']} s")
    want=[int(k) for k in EP['sheet']];lab={int(k):v for k,v in EP['sheet'].items()};assert len(want)==16,'episode.json needs 16 sheet frames';want.sort()
    cap=cv2.VideoCapture(F);black=[];flat=[];froz=[];prev=None;keep={};i=0
    while 1:
        ok,f=cap.read()
        if not ok:break
        s=cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA)
        if s.mean()<8:black.append(i)
        if s.reshape(-1,3).std(0).max()<9:flat.append(i)
        if prev is not None and np.abs(s.astype(int)-prev).mean()<.03 and i not in post.INKF and i not in getattr(post,'STOPF',()) and not S0*FPS<=i<S1*FPS:froz.append(i)
        prev=s.astype(int)
        if i in want:keep[i]=f.copy()
        i+=1
    ck('no black frames',not black,str(black[:5]) if black else '');ck('no flat colour frames',not flat,str(flat[:5]) if flat else '');ck('no frozen frames outside hit-stops and the silence',not froz,str(froz[:8]) if froz else f'{i} frames read')
    T=[]
    if HERO_F in keep:ck(f'debris wipe covers the whole lens at F{HERO_F}',(keep[HERO_F].max(2)<6).mean()<.02)
    mb=os.path.getsize(F)/1e6;ck('high-quality upload file, under the 500 MB Metricool limit',mb<495 and int(v.get('bit_rate',0))>=(30e6 if VW>=2160 else 12e6),f'{mb:.0f} MB')
    for k in want:q=cv2.resize(keep[k],(540,960),interpolation=cv2.INTER_AREA);cv2.rectangle(q,(0,0),(540,34),(18,13,13),-1);cv2.putText(q,f'F{k:04d}  {k/FPS:05.2f}  {lab[k]}',(10,24),cv2.FONT_HERSHEY_SIMPLEX,.62,(21,204,250),1,cv2.LINE_AA);T.append(q)
    cv2.imwrite('out/qa_sheet.png',np.vstack([np.hstack(T[k:k+4]) for k in range(0,16,4)]))
if MODE=='film':   # the checks that come from how our real videos performed
    import retention
    for n,ok,hard,i_ in retention.gate(F,EP)[1]:
        if hard or ok:ck(n,ok,i_)
        else:print('LOOK '+n+f'  [{i_}]')
bad=[n for n,ok,_ in R if not ok];os.makedirs('out',exist_ok=True);open(f'out/qa_{MODE}.txt','w',encoding='utf-8').write('\n'.join(('PASS ' if ok else 'FAIL ')+n+(f'  [{q}]' if q else '') for n,ok,q in R)+'\n');print(f'\n{len(R)-len(bad)}/{len(R)} checks passed');sys.exit(1 if bad else 0)
