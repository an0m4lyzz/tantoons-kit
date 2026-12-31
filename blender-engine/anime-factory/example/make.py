# Builds the example from Episode 18's engine without touching that episode.   python3 make.py <new folder> [feint_v1.py | feint.py]
import os,sys,shutil,json,subprocess,math
H=os.path.dirname(os.path.abspath(__file__));SRC=H+'/../../episodes/his_second_hit_came_late/engine';D=os.path.abspath(sys.argv[1]);F=H+'/'+(sys.argv[2] if len(sys.argv)>2 else 'feint.py');C0=[float(x) for x in open(F).readlines()[2].split(':')[1].split()]   # third line of the shot file
if os.path.exists(D):sys.exit(D+' is there already')
shutil.copytree(SRC,D,ignore=shutil.ignore_patterns('__pycache__','clips','raw_*','*.wav','words.json','segments.json','caps.json','joints.npz','*.so','*.pkl'))
def sub(f,*R):
    s=open(D+'/'+f,encoding='utf-8').read()
    for a,b in R:assert s.count(a)==1,(f,a[:50],s.count(a));s=s.replace(a,b)
    open(D+'/'+f,'w',encoding='utf-8').write(s)
def cut(f,a,b,new):
    s=open(D+'/'+f,encoding='utf-8').read();i=s.index(a);j=s.index(b,i);open(D+'/'+f,'w',encoding='utf-8').write(s[:i]+new+s[j:])
sub('show.py',("exec(open(HERE+'/shots.py',encoding='utf-8').read())","exec(open(HERE+'/shots.py',encoding='utf-8').read());exec(open(HERE+'/feint.py',encoding='utf-8').read())"));shutil.copy(F,D+'/feint.py')
cut('show.py','OPENH=dict','   # the only moments','OPENH=dict(K=(),V=())');cut('pace.py','HIT=[','G=1920;',"HIT=[(.16,.02,.05,1.,.14,1.15),(2.85,2.55,2.66,2.0,.28,1.25)]\nSLOW=[]\n")
cut('pace.py','CRUSH={','\nfor t0,*_',"CRUSH={.16:.022,2.85:.055}")
cut('post.py','INKS=(','\n',"INKS=((.16,2,'#94A3B8',(.55,.42)),(2.85,3,'#FACC15',(.44,.38)))")
cut('hands.py','FREE=dict','STRIKE=','FREE={}\nSUP={}\n');cut('hands.py','STRIKE=','REST=',"STRIKE=dict(KL=(),KR=(2.85,),VR=(.16,),VL=())\n");cut('hands.py','REST=','def path','REST=dict(KL=(),KR=(),VR=(),VL=())\n');cut('hands.py','GRIP=','def one','GRIP={}\n')
ep=json.load(open(SRC+'/episode.json',encoding='utf-8'));ep.update(name='The Low Lie',title='The Low Lie',story_seconds=4.5,story_cuts=C0,dropped_cuts=[],strikes=[[.16,'V','R'],[2.85,'K','R']],sheet={},hits={},width=1080);json.dump(ep,open(D+'/episode.json','w'),indent=1)
q=subprocess.run([sys.executable,'-c',"import json,math;from pace import F;e=json.load(open('episode.json'));e['seconds']=round(math.ceil(F(4.5)*60-1e-6)/60,6);e['cuts']=[round(F(c),6) for c in e['story_cuts']];h=round(F(2.85)*60)/60;e['silence']=[round(h-.36,4),h];json.dump(e,open('episode.json','w'),indent=1);print(e['seconds'],'s, cuts',e['cuts'],'hits',F(.16),F(2.85))"],cwd=D,check=True)
subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','cel.c','-o','cel.so','-lm'],cwd=D,check=True);print('Ready:',D)
