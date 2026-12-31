# Builds the example from Episode 18's engine without touching that episode.   python3 make.py <new folder>
import os,sys,shutil,json,subprocess,math
H=os.path.dirname(os.path.abspath(__file__));SRC=H+'/../../episodes/his_second_hit_came_late/engine';D=os.path.abspath(sys.argv[1]);F=H+'/kicks.py';h={l[2:].split(':')[0]:l.split(':',1)[1].split() for l in open(F) if l.startswith('# ') and l[2:].split(':')[0] in('cuts','hits','inks','seconds')}
if os.path.exists(D):sys.exit(D+' is there already')
C=[float(x) for x in h['cuts']];SEC=float(h['seconds'][0]);HT=[[float(v) for v in x.split(',')] for x in h['hits']];IK=[x.split(',') for x in h['inks']]
shutil.copytree(SRC,D,ignore=shutil.ignore_patterns('__pycache__','clips','raw_*','*.wav','words.json','segments.json','caps.json','joints.npz','*.so','*.pkl'));[shutil.copy(H+'/../'+f,D) for f in('movelib.py','moves.npz')];shutil.copy(F,D+'/kicks.py')
def cut(f,a,b,new):s=open(D+'/'+f,encoding='utf-8').read();i=s.index(a);j=s.index(b,i);open(D+'/'+f,'w',encoding='utf-8').write(s[:i]+new+s[j:])
x="exec(open(HERE+'/shots.py',encoding='utf-8').read())";s=open(D+'/show.py',encoding='utf-8').read();assert s.count(x)==1;open(D+'/show.py','w',encoding='utf-8').write(s.replace(x,x+";exec(open(HERE+'/kicks.py',encoding='utf-8').read())"))
cut('world.py','    tb(b,[(-7,-2.55,.10)','\n','')   # the pipe in front would hide the feet
cut('show.py','OPENH=dict','   # the only moments','OPENH=dict(K=(),V=())');cut('pace.py','HIT=[','G=1920;','HIT='+repr([tuple(x) for x in HT])+'\nSLOW=[]\n');cut('pace.py','CRUSH={','\nfor t0,*_','CRUSH={'+','.join(f'{x[0]}:.045' for x in HT)+'}');cut('post.py','INKS=(','\n','INKS=('+','.join(f"({a},{b},'{c}',({x},{y}))" for a,b,c,x,y in IK)+')')
ep=json.load(open(SRC+'/episode.json',encoding='utf-8'));ep.update(name='Give Him Space',title='Give Him Space',story_seconds=SEC,story_cuts=C,dropped_cuts=[],strikes=[],sheet={},hits={},width=1080);json.dump(ep,open(D+'/episode.json','w'),indent=1)
subprocess.run([sys.executable,'-c',f"import json,math;from pace import F;e=json.load(open('episode.json'));e['seconds']=round(math.ceil(F({SEC})*60-1e-6)/60,6);e['cuts']=[round(F(c),6) for c in e['story_cuts']];h=round(F({HT[-1][0]})*60)/60;e['silence']=[round(h-.36,4),h];json.dump(e,open('episode.json','w'),indent=1);print(e['seconds'],'s, cuts',e['cuts'])"],cwd=D,check=True)
subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','cel.c','-o','cel.so','-lm'],cwd=D,check=True);print('Ready:',D)
