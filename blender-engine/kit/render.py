# FULL RENDER, start to finish, on Windows or Linux. Safe to stop and start again: finished frames are kept.
#   python render.py night     every core          python render.py gentle   half the cores, low priority
# Stop: Ctrl+C, close the window, or make a file called STOP here. Opens no extra windows.
import sys,os,time,subprocess,glob,re
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,HERE)
from fps import FPS,NF,EP,HERO_F
WIN=os.name=='nt';NIGHT=(sys.argv[1:] or ['night'])[0]!='gentle';CORES=os.cpu_count() or 4;CH=60;USE=CORES if NIGHT else max(1,CORES//2);PY=sys.executable;BPY=os.environ.get('BPY') or PY
env=dict(os.environ,PYTHONUTF8='1',STRICT='1',SS=str(EP.get('supersample',2)),SPP=str(EP.get('blender_samples',12)),WIDTH=str(EP.get('width',2160)),PCT=str(round(EP.get('width',2160)/10.8)),OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1');out='out/'+re.sub(r'[^A-Za-z0-9]+','_',EP['name'])+'.mp4'
def say(*a):s=time.strftime('%H:%M:%S ')+' '.join(map(str,a));print(s,flush=True);open('render_log.txt','a',encoding='utf-8').write(s+'\n')
LK=open('render.lock','a+')   # one render at a time: the system frees this by itself when the program ends
try:
    if WIN:import msvcrt;LK.seek(0);msvcrt.locking(LK.fileno(),msvcrt.LK_NBLCK,1)
    else:import fcntl;fcntl.flock(LK,fcntl.LOCK_EX|fcntl.LOCK_NB)
except OSError:sys.exit('This render is already running.')
for d in('hero','chunks','out'):
    os.makedirs(d,exist_ok=True)
    for f in glob.glob(d+'/*.lock')+glob.glob(d+'/*.tmp.mkv')+glob.glob(d+'/*_t.png'):os.remove(f)
if os.path.exists('STOP'):os.remove('STOP')
import post   # the ink hit-stop frames are drawn by the fast engine, so Blender skips them
hn=lambda f:f'hero/f{f:04d}.png';cn=lambda c:f'chunks/c{c:03d}.mkv';NC=(NF+CH-1)//CH;need=[f for f in range(HERO_F) if f not in post.INKF];P=[];fails=0
def spawn(kind,key,cmd,**e):
    k=dict(creationflags=0x08000000|(0x4000 if NIGHT else 0x40)) if WIN else dict(preexec_fn=lambda:os.nice(5 if NIGHT else 15));P.append((kind,key,subprocess.Popen(cmd,env=dict(env,**e),stdout=open(f'out/log_{kind}_{key}.txt','w'),stderr=subprocess.STDOUT,**k)))
try:
    say(EP['name'],f'{NF} frames at {FPS} fps, {USE} of {CORES} cores');z=time.time();last=0
    while 1:
        for q in P[:]:
            if q[2].poll() is not None:
                P.remove(q)
                if q[2].returncode:fails+=1;say('PROBLEM in',q[0],q[1],'see out/log_%s_%s.txt'%q[:2])
        if os.path.exists('STOP'):raise KeyboardInterrupt
        if fails>4:raise SystemExit('Too many problems, stopped.')
        left=[f for f in need if not os.path.exists(hn(f))];todo=[c for c in range(NC) if not os.path.exists(cn(c))];bl=sum(p[0]=='bl' for p in P);ch={p[1] for p in P if p[0]=='ch'}
        if left:
            w=max(1,USE//4)   # each worker takes whatever frame is still free (lock files), so they never clash
            while bl<w:spawn('bl',bl+int(time.time())%100000,[BPY,'bl.py',str(left[0]),str(left[-1]+1)],TH=str(max(1,USE//w)));bl+=1
        else:
            for c in [c for c in todo if c not in ch][:max(0,USE-len(ch)-bl)]:spawn('ch',c,[PY,'post.py','frames',str(c*CH),str(min(NF,(c+1)*CH))])
            if not todo and not P:break
        if time.time()-last>30:last=time.time();say(f'Blender {len(need)-len(left)}/{len(need)}   parts {NC-len(todo)}/{NC}   {(last-z)/60:.0f} min')
        time.sleep(1)
    say('Pictures done. Joining picture, sound and captions...');subprocess.run([PY,'post.py','final',out],env=env,check=True);say('FINISHED',out,'- now run: python qa.py film',out)
except KeyboardInterrupt:say('Stopped. Finished frames are kept.')
finally:
    for _,_,p in P:
        if p.poll() is None:p.kill()
