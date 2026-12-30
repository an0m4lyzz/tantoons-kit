# puts mix_v2.py together: instruments and mixing desk from mix.py, version 2 score and effects from score_v2.py, rough sound after the finished part
m=open('mix.py',encoding='utf-8').read();ro=open('mix_rough.py',encoding='utf-8').read()
i=m.index('# ================================================================ SCORE');j=m.index('# ================================================================ MIX')
a=ro.index('# ================================================================ ROUGH');b=ro.index('# ================================================================ MIX')
wrap="""
FIN=8.2   # finished up to here, the rough sound plays after it
_M,_E,_X,_B=M,E,X_,B_
def _late(f):return lambda t,*a,**k:f(t,*a,**k) if t>=FIN else None
M,E,X_,B_=map(_late,(_M,_E,_X,_B))
"""
open('mix_v2.py','w',encoding='utf-8').write(m[:i]+open('score_v2.py',encoding='utf-8').read()+wrap+ro[a:b]+"\nM,E,X_,B_=_M,_E,_X,_B\n"+m[j:])
# the big hits are never pushed down under the narrator, and the quiet count of two carries a little more music
s=open('mix_v2.py',encoding='utf-8').read()
def r(o,n):
    global s;assert s.count(o)==1,(s.count(o),o);s=s.replace(o,n)
r("mix=bed*sm_(extra,.05)[:,None]","""
SPARE=((1.235,1.40,-1.),(4.34,4.45,-1.),(5.94,6.06,-1.),(7.24,7.58,0.))
for a_,b_,db_ in SPARE:extra[int(a_*SR):int(b_*SR)]=np.maximum(extra[int(a_*SR):int(b_*SR)],10**(db_/20))
mix=bed*sm_(extra,.03)[:,None]""")
r("need=np.clip(10.5+{}.get(s['name'],0)-d,0,14)","need=np.clip(10.5+{'three':-2.}.get(s['name'],0)-d,0,11)")
r("(0,8.,10.9,","(0,1.7,1.9,3.55,3.65,8.,10.9,");r("(1.05,1.05,1.05,.75,","(1.05,1.05,1.55,1.55,1.05,1.05,1.05,.75,")
open('mix_v2.py','w',encoding='utf-8').write(s)
