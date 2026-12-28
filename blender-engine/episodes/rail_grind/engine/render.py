# THE RAIL GRIND: full render, start to finish, in one visible window. Safe to stop and start again: finished frames are kept.
#   render.py night    every core, best quality          render.py gentle   half the cores, low priority
# Stop: close the window, press Ctrl+C, or make a file called STOP in this folder.
import sys,os,time,subprocess,glob,json,ctypes,re
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,HERE)
from fps import FPS,DUR,NF
STUDIO=os.path.dirname(HERE);MODE=(sys.argv[1:] or ['night'])[0];NIGHT=MODE=='night';CORES=os.cpu_count() or 8;CH=60;HF=290
env=dict(os.environ,PYTHONUTF8='1',TEMP=STUDIO+r'\temp',TMP=STUDIO+r'\temp',BLENDER_USER_RESOURCES=STUDIO+r'\blender',STRICT='1',SS='4',SPP='48',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1');PY=STUDIO+r'\env\Scripts\python.exe'
k32=ctypes.windll.kernel32
class MS(ctypes.Structure):_fields_=[('n',ctypes.c_ulong),('load',ctypes.c_ulong)]+[(q,ctypes.c_ulonglong) for q in('tot','free','a','b','c','d','e')]
def freegb():m=MS();m.n=ctypes.sizeof(m);k32.GlobalMemoryStatusEx(ctypes.byref(m));return m.free/2**30
def say(*a):
    s=time.strftime('%H:%M:%S ')+' '.join(map(str,a));print(s,flush=True);open('render_log.txt','a',encoding='utf-8').write(s+'\n')
# one render at a time: a lock that Windows drops by itself when this window closes
k32.CreateMutexW.restype=ctypes.c_void_p;MX=k32.CreateMutexW(None,False,'TantoonsRailGrind')
if k32.GetLastError()==183:print('This render is already running in another window.');sys.exit(3)
k32.SetThreadExecutionState(0x80000001)   # keep the laptop awake only while this window works
if os.path.exists('STOP'):os.remove('STOP')
for d in('hero','chunks'):
    os.makedirs(d,exist_ok=True)
    for f in glob.glob(d+'/*.lock')+glob.glob(d+'/*.tmp.mkv')+glob.glob(d+'/*_t.png')+glob.glob(d+'/_tex*'):os.remove(f)
VL=[(141,261),(330,459),(1293,1419),(1464,1572)]   # Vexia's lines: her mouth needs her recorded voice
seg={s['name'] for s in json.load(open('audio/segments.json'))} if os.path.exists('audio/segments.json') else set()
VOK={'trapped','midair','riding','down'}<=seg
def waits(a,b):return not VOK and any(a<v1+75 and b>v0-12 for v0,v1 in VL)
hn=lambda f:f'hero/f{f:04d}.png';cn=lambda c:f'chunks/c{c:03d}.mkv';NC=(NF+CH-1)//CH
P=[];FLG=0x4000 if NIGHT else 0x40   # below normal keeps the laptop usable, idle for gentle
def spawn(kind,args,**e):P.append((kind,args,subprocess.Popen([PY]+args,env=dict(env,**e),creationflags=FLG,stdout=open(f'{STUDIO}/temp/w_{kind}_{args[1] if len(args)>1 else 0}_{args[2] if len(args)>2 else 0}.txt','w'),stderr=subprocess.STDOUT)))
def stopall():
    for _,_,p in P:
        if p.poll() is None:subprocess.run(['taskkill','/PID',str(p.pid),'/T','/F'],capture_output=True)
def reap():
    for q in P[:]:
        if q[2].poll() is not None:
            P.remove(q)
            if q[2].returncode:fails.append(q);say('PROBLEM: a worker stopped early',q[0],q[1][1:],'code',q[2].returncode)
fails=[];H=[f for f in range(HF) if not waits(f,f+1)];C=[c for c in range(NC) if not waits(c*CH,(c+1)*CH)]
def runs(fr,n=8):   # short jobs of neighbouring frames
    o=[]
    for f in fr:
        if o and o[-1][1]==f and f-o[-1][0]<n:o[-1][1]=f+1
        else:o.append([f,f+1])
    return o
try:
    say(f'THE RAIL GRIND, {MODE} render: 1080x1920, 60 fps, {NF} frames.',f'{len(C)} of {NC} parts can be drawn now'+('' if VOK else "; the rest wait for Vexia's voice"))
    BW,BT=(4,max(2,CORES//4)) if NIGHT else (2,max(2,CORES//5));z0=time.time();last=0;tot=len(H)*4+sum(CH for c in C if c*CH>=0);start=None
    bq=runs([f for f in H if not os.path.exists(hn(f))],24)
    while 1:
        reap()
        if os.path.exists('STOP'):raise KeyboardInterrupt
        if len(fails)>6:raise SystemExit('Too many problems, stopped. See studio\\temp\\w_*.txt')
        hd=sum(os.path.exists(hn(f)) for f in H);cd=[c for c in C if os.path.exists(cn(c))];kinds=[q[0] for q in P]
        while bq and sum(k=='bl' for k in kinds)<BW and freegb()>1.6:a,b=bq.pop(0);spawn('bl',['bl.py',str(a),str(b)],TH=str(BT));kinds.append('bl')
        if not bq and 'bl' not in kinds and hd<len(H):bq=runs([f for f in H if not os.path.exists(hn(f))],24)
        if not bq and 'bl' not in kinds or not NIGHT and not H:
            busy={int(q[1][2])//CH for q in P if q[0]=='ch'};want=[c for c in C if c not in cd and c not in busy];mx=(max(2,CORES-6) if NIGHT else max(2,CORES//3))
            while want and len(busy)<mx and freegb()>1.9:
                c=want.pop(0);spawn('ch',['post.py','frames',str(c*CH),str(min(NF,(c+1)*CH))]);busy.add(c);time.sleep(2.5)
                reap()
            if not want and not busy:break
        if time.time()-last>20:
            last=time.time();done=hd*4+len(cd)*CH;start=start or (time.time(),done);r=(done-start[1])/max(1,time.time()-start[0]);left=(tot-done)/r/60 if r>0 else 0
            say(f'{100*done/tot:5.1f}%  Blender frames {hd}/{len(H)}  parts {len(cd)}/{len(C)}  workers {len(P)}  free memory {freegb():.1f} GB'+(f'  about {left:.0f} min left' if r>0 else ''))
        time.sleep(1)
    say(f'Pictures done in {(time.time()-z0)/60:.1f} min.')
    if len(C)<NC:say("Everything except Vexia's talking shots is finished. Run this again once her voice is in.");sys.exit(0)
    if not(os.path.exists('audio/mix.wav') and os.path.exists('cap.ass')):say('Pictures are complete. Sound mix or captions are not ready yet.');sys.exit(0)
    os.makedirs('out',exist_ok=True);say('Joining pictures, sound and captions...');subprocess.run([PY,'post.py','final','out/Tantoons_The_Rail_Grind.mp4'],env=env,check=True);say('FINISHED: out/Tantoons_The_Rail_Grind.mp4')
except KeyboardInterrupt:say('Stopped. Finished frames are kept.')
finally:
    stopall()
    if os.path.exists('STOP'):os.remove('STOP')
