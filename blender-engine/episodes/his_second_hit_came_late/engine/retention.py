# RETENTION GATE. Finds the things that made people swipe on our own videos, on any finished MP4 (or a rough preview).
#   python3 retention.py film.mp4 [episode.json]        FAIL = fix before posting, WARN = look at it
# The limits come from measuring 16 Tantoons videos on 28 Dec 2026 (see VIDEO_REVIEW.md). They are guard rails, not proof of what YouTube rewards.
import sys,json,re,os,subprocess,numpy as np,cv2
W,H,FP=108,192,15
def read(f):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf',f'fps={FP},scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);b=p.stdout.read();return np.frombuffer(b[:len(b)//(W*H*3)*W*H*3],np.uint8).reshape(-1,H,W,3)
def runs(ix,least):   # frame numbers -> [(start s, length s)]
    o=[]
    for i in ix:
        if o and i-o[-1][1]<=2:o[-1][1]=i
        else:o.append([i,i])
    return [(float(round(a/FP,1)),float(round((b-a+1)/FP,1))) for a,b in o if (b-a+1)/FP>=least]
def measure(f,cuts=None):
    X=read(f);Y=(X@np.array([.299,.587,.114],np.float32)).astype(np.float32);C=Y[:,30:130].reshape(len(Y),-1);p5,p90,p95=np.percentile(C,(5,90,95),axis=1);k=np.clip(170/np.maximum(np.median(p95),40),1,3)   # dark films: scale so a cut still counts as a cut
    d=np.abs(np.diff(Y,axis=0)).mean((1,2))*k;hs=[np.concatenate([cv2.calcHist([(x*1.).clip(0,255).astype(np.uint8)],[c],None,[16],[0,256]).ravel() for c in range(3)])/(3*W*H) for x in X];hd=np.array([np.abs(a-b).sum()/2 for a,b in zip(hs,hs[1:])]);bl=np.array([[c.mean() for r in np.array_split(y,8) for c in np.array_split(r,6,1)] for y in Y]);bd=np.abs(np.diff(bl,axis=0)).mean(1)*k
    cut=[];prev=-9
    for i in range(len(d)):
        loc=np.median(d[max(0,i-6):i+7])+1
        if d[i]>12 and d[i]>loc*2.1 and (hd[i]>.10 or bd[i]>14) and i-prev>4:cut.append((i+1)/FP);prev=i
    if cuts:cut=[float(c) for c in cuts]
    dur=len(X)/FP;e=[0]+cut+[dur];sh=sorted(((round(b-a,1),round(a,1)) for a,b in zip(e,e[1:])),reverse=True)
    return dict(dur=dur,luma=float(C.mean()),luma8=float(C[:8*FP].mean()),p95=float(p95.mean()),dark=float((p90<75).mean()),dark10=runs(np.where(p90[:10*FP]<75)[0],.5),haze=runs(np.where((p95-p5<75)&(C.mean(1)>95))[0],.2),still=runs(np.where(d<1.0)[0],.6),cuts=cut,shots=sh,early=[s for s in sh if s[1]<10],zone=float(d[int(4.5*FP):8*FP].mean()/max(.1,d.mean())),motion=float(d.mean()))
def gate(f,ep={}):
    m=measure(f,ep.get('cuts'));R=[];real=bool(ep.get('cuts'));est='' if real else ', estimated: check by eye'
    def ck(n,ok,info,hard=True):R.append((n,bool(ok),hard,info))
    lo,hi=ep.get('seconds_range',(38,48));sil=ep.get('silence') or (0,0);ck('length 38-48 s (growth plan)',lo-.5<=m['dur']<=hi+.5,f"{m['dur']:.1f} s",ep.get('strict_length',False))
    ck('bright enough for a phone in daylight',m['p95']>=165 and m['dark']<=.15,f"highlights {m['p95']:.0f}/255 (need 165), {100*m['dark']:.0f} % of the film too dark (max 15)")
    ck('the first 8 seconds are bright',m['luma8']>=78,f"average {m['luma8']:.0f}/255 (need 78)")
    hz=[h for h in m['haze'] if h[0]<10];ck('no milky or one-colour screen in the first 10 s',not hz,f'{hz}' if hz else '')
    l=m['shots'][0];ck('no shot held longer than 4 s',l[0]<=4.,f'longest {l[0]:.1f} s, from {l[1]:.1f} s{est}',real);e=m['early'][0];ck('a new angle or beat at least every 2.6 s in the first 10 s',e[0]<=2.6,f'longest {e[0]:.1f} s, from {e[1]:.1f} s{est}',False)
    ck('0:04.5-0:08 is not calmer than the rest (where viewers left)',m['zone']>=.85,f"{m['zone']:.2f}x the film's average movement",False);st=[s for s in m['still'] if not(s[0]+s[1]>sil[0]-.1 and s[0]<sil[1]+.1)];ck('nobody stands still for 0.6 s',not st,f'{st[:5]}' if st else '',False)
    t=ep.get('title')
    if t:n=len(re.sub(r'#\w+|[^\w\s\'.-]','',t).split());ck('title is 4-6 words',4<=n<=6,f'{n} words: {t}',False)
    if ep.get('hashtags') is not None:ck('3 hashtags at most',len(ep['hashtags'])<=3,' '.join(ep['hashtags']))
    d_=os.path.dirname(os.path.abspath(sys.argv[2])) if len(sys.argv)>2 else '';w=d_+'/audio/words.json'
    if d_ and os.path.exists(w):
        q=json.load(open(w,encoding='utf-8'));ck('first word by 0.35 s',q[0]['s']<=.35,f"{q[0]['s']:.2f} s");tl=m['dur']-q[-1]['e'];ck('hard cut 0.2-0.7 s after the last word',.15<=tl<=.7,f'{tl:.2f} s',False)
    return m,R
if __name__=='__main__':
    ep=json.load(open(sys.argv[2],encoding='utf-8')) if len(sys.argv)>2 else {};m,R=gate(sys.argv[1],ep);bad=0
    for n,ok,hard,i in R:s='PASS' if ok else 'FAIL' if hard else 'WARN';bad+=s=='FAIL';print(s,n+(f'  [{i}]' if i else ''))
    print(f"\n{sum(r[1] for r in R)}/{len(R)} good, {bad} must be fixed. {len(m['cuts'])} cuts, one every {m['dur']/(len(m['cuts'])+1):.1f} s.");sys.exit(1 if bad else 0)
