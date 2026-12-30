# START AN EPISODE.  python3 kit/new_episode.py "Shadow Duel" --seconds 44 [--example]
# Makes episodes/<name>/engine: the newest engine + the shared upgrades from this folder + a clean episode.json.
# --example keeps The Rail Grind's voices and captions, to try the tools before the new voices exist.
import sys,os,shutil,json,re,argparse,glob
K=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(K);BASE=ROOT+'/episodes/rail_grind/engine'
ap=argparse.ArgumentParser();ap.add_argument('name');ap.add_argument('--seconds',type=float,default=44);ap.add_argument('--to');ap.add_argument('--example',action='store_true');a=ap.parse_args()
assert a.example or 38<=a.seconds<=48,'The growth plan says 38-48 seconds.'
slug=re.sub(r'[^a-z0-9]+','_',a.name.lower()).strip('_');D=(a.to or ROOT+'/episodes/'+slug)+'/engine';assert not os.path.exists(D),D+' already exists'
shutil.copytree(BASE,D,ignore=shutil.ignore_patterns('__pycache__','out','hero','chunks','still','render_log.txt','faces.py','*.wav' if not a.example else '_none_','stems.npz' if not a.example else '_none_'))
for f in('retention.py','grade.py','fps.py','caps.py','audio_gate.py','qa.py','render.py'):shutil.copy(K+'/'+f,D)
shutil.copy(ROOT+'/anime-studio/hits.py',D)   # hits with a real freeze, switched on by "hits" in episode.json
for d in('out','hero','chunks','still'):os.makedirs(D+'/'+d,exist_ok=True)
if not a.example:
    for f in glob.glob(D+'/audio/raw_*')+[D+'/audio/'+q for q in('words.json','segments.json','spans.json','takes.json')]+[D+'/cap.ass',D+'/caps.json']:
        if os.path.exists(f):os.remove(f)
    json.dump({},open(D+'/audio/takes.json','w'))
try:   # the laptop used a stand-in for the drawing library; where the real one is installed, use that
    sys.path=[p for p in sys.path if os.path.abspath(p or '.')!=os.path.abspath(D)];import cairocffi;os.remove(D+'/cairocffi.py')
except ImportError:pass
def edit(f,*R):
    s=open(D+'/'+f,encoding='utf-8').read()
    for x,y in R:assert x in s,(f,x[:60]);s=s.replace(x,y)
    open(D+'/'+f,'w',encoding='utf-8').write(s)
edit('post.py',("import show\n","import show,grade\nfrom fps import EP,HERO_F\nGR=float(EP.get('grade',0))   # brighter shadows for phones, never touches ink frames\n"),("os.environ.get('SS','3')","os.environ.get('SS',str(EP.get('supersample',3)))"),("W,H=1080,1920;HERO=290/60","W=int(os.environ.get('WIDTH',EP.get('width',2160)));H=W*16//9;K=W/1080;HERO=HERO_F/FPS   # K: everything measured in pixels is multiplied by this"),("q.uniform(520,900)","q.uniform(520,900)*K"),("*p(2600,an-w)","*p(2600*K,an-w)"),("*p(2600,an+w)","*p(2600*K,an+w)"),("w=WHIP[f]*2+1;","w=int(WHIP[f]*K)*2+1;"),("'-crf','13','-maxrate','60M','-bufsize','75M','-level','4.2'","'-crf','14','-maxrate',f'{round(20*K*K)}M','-bufsize',f'{round(25*K*K)}M'"),("-.0005) for a,n,_,_ in INKS)\n","-.0005) for a,n,_,_ in INKS)\nimport hits;hits.install(show,sys.modules[__name__])\n"),("    u=cv2.multiply(u,VG8,scale=1/255)\n","    if GR>0:u=grade.apply(u,GR)\n    u=cv2.multiply(u,VG8,scale=1/255)\n"))
edit('bl.py',("int(os.environ.get('PCT','100'))","int(os.environ.get('PCT','200'))"))
ex=a.example;sheet={1:'frame 1',100:'first beat',290:'debris wipe',312:'after the wipe',450:'threat',560:'power display',840:'slow beat',1005:'the trick',1098:'contact',1200:'hero shot',1350:'reaction',1960:'before the hit',2041:'hit-stop',2110:'launch',2185:'aftermath',2399:'loop'} if ex else {}
json.dump(dict(name=a.name,seconds=40.0 if ex else a.seconds,fps=60,width=2160,silence=[33.6,34.0] if ex else [],blender_frames=290,blender_samples=12,supersample=2,grade=0.0,caption_size=120,caption_min=112,title='He Surfed Her Own Laser Beam' if ex else '',hashtags=['#anime','#animation','#shorts'],sheet=sheet,cuts=[],hits={'34.00':'final'} if ex else {},same_words={'mid air':'midair','check mate':'checkmate'} if ex else {}),open(D+'/episode.json','w',encoding='utf-8'),indent=1)
print('Ready:',D);print('Next: read kit/README.md, write audio/lines.py and shots_*.py, then audio, check.py, render.py, qa.py.')
