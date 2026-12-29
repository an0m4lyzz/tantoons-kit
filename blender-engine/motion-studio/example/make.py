# Builds the example from The Wet Fuse's engine, without touching that episode.   python3 make.py <new folder>   then see README.md
import os,sys,shutil,json,subprocess
H=os.path.dirname(os.path.abspath(__file__));SRC=H+'/../../episodes/the_wet_fuse/engine';D=os.path.abspath(sys.argv[1])
if not os.path.exists(D):shutil.copytree(SRC,D,ignore=shutil.ignore_patterns('__pycache__','clips','raw_*','*.wav','stems.npz','words.json','*.so'))
sh=open(SRC+'/show.py',encoding='utf-8').read();a="exec(open(HERE+'/shots.py',encoding='utf-8').read())\n";assert a in sh
open(D+'/show.py','w',encoding='utf-8').write(sh.replace(a,a+f"MS={os.path.dirname(H)!r}\nexec(open({H+'/burst.py'!r},encoding='utf-8').read())\n"))
po=open(SRC+'/post.py',encoding='utf-8').read();i=po.index('INKS=(');j=po.index('\n',i);open(D+'/post.py','w',encoding='utf-8').write(po[:i]+"INKS=((.30,2,'#FB923C',(.44,.46)),(3.45,3,'#FACC15',(.50,.42)),(4.30,2,'#FACC15',(.44,.62)))"+po[j:])
ep=json.load(open(SRC+'/episode.json',encoding='utf-8'));ep.update(name='The Trap That Bursts',seconds=5.6,cuts=[1.2,3.05,3.45,4.05],silence=[3.05,3.45],width=1080);json.dump(ep,open(D+'/episode.json','w'),indent=1)
if not os.path.exists(D+'/cel.so'):subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','cel.c','-o','cel.so','-lm'],cwd=D,check=True)
if os.path.exists(D+'/caps.json'):os.remove(D+'/caps.json')
print('Ready:',D)
