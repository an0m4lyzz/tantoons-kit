# hands level with the star, shards on the exact frame, finishing values for this episode
R='C:/tantoons/studio/rail_grind/'
def rd(f):return open(R+f,encoding='utf-8').read()
def wr(f,s):open(R+f,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:90]);return s.replace(a,b)
b,s,p=rd('shots_b.py'),rd('show.py'),rd('post.py')
b=sub(b,"reach(p,L,w+A([x,-.115,.020*sg]))","reach(p,L,w+A([x,-.105,.085+.012*sg]))")
b=sub(b,"shards(c+A([0,-.10,-.10]),t,34.05,3,20,","None;")if 0 else b
b=sub(b,"shards(c+A([0,-.10,-.10]),t,34.05,3,20,(3.5,8.5),(-.4,.9,.35));","")
b=sub(b,"core(o,.10,w,1.4,1.4) if t>=34.05","shards(c+A([0,-.10,-.10]),t,33.95,3,20,(3.5,8.5),(-.4,.9,.35)) if C.real>=2041/60-1e-4 else None;core(o,.10,w,1.4,1.4) if t>=34.05")
s=sub(s,"real=t;t=hold(t);C.t=t;","real=t;t=hold(t);C.t=t;C.real=real;")
i=p.index("W,H=1080,1920;HERO=");j=p.index("INKF={")
p=p[:i]+"""W,H=1080,1920;HERO=290/60   # Blender up to the middle of the debris wipe, the fast engine from there
# hit-stops: (first moment, frames, accent, where the lines point)
INKS=((18.30,2,'#38BDF8',(.55,.42)),(34.00,3,'#38BDF8',(.50,.45)),(34.75,2,'#FACC15',(.42,.45)),(35.60,2,'#38BDF8',(.45,.42)))
"""+p[j:]
i=p.index("for t0,L_ in(");j=p.index("\n",i)
p=p[:i]+"for t0,L_ in((1.40,(34,26,18,10,5)),(6.50,(36,28,18,10,5)),(39.80,(4,9,16,24,32,38,40,38,32,24,16,8))):"+p[j:]
i=p.index("ACCM=[");j=p.index("\n",i)
p=p[:i]+"ACCM=[MN[k] for k in('vclasp','vvent','kring','corer','coreb','corew','mag','maghot','mol','molh') if k in MN]"+p[j:]
wr('shots_b.py',b);wr('show.py',s);wr('post.py',p)
for f in('shots_b.py','show.py','post.py'):compile(rd(f),f,'exec')
print('stage3 ok')
