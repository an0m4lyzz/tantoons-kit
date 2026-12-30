# puts mix_v2.py together: instruments and mixing desk from mix.py, version 2 score and effects from score_v2.py, rough sound after the finished part
m=open('mix.py',encoding='utf-8').read();ro=open('mix_rough.py',encoding='utf-8').read()
i=m.index('# ================================================================ SCORE');j=m.index('# ================================================================ MIX')
a=ro.index('# ================================================================ ROUGH');b=ro.index('# ================================================================ MIX')
wrap="""
FIN=8.2;DONE=((0.,99.),)   # finished up to 8.2 and inside DONE, the rough sound plays everywhere else
_M,_E,_X,_B=M,E,X_,B_
def _late(f):return lambda t,*a,**k:f(t,*a,**k) if t>=FIN and not any(a<=t<b for a,b in DONE) else None
M,E,X_,B_=map(_late,(_M,_E,_X,_B))
"""
open('mix_v2.py','w',encoding='utf-8').write(m[:i]+open('score_v2.py',encoding='utf-8').read()+wrap+ro[a:b]+"\nM,E,X_,B_=_M,_E,_X,_B\n"+m[j:])
# the big hits are never pushed down under the narrator, and the quiet count of two carries a little more music
s=open('mix_v2.py',encoding='utf-8').read()
def r(o,n):
    global s;assert s.count(o)==1,(s.count(o),o);s=s.replace(o,n)
r("mix=bed*sm_(extra,.05)[:,None]","""
SPARE=((1.235,1.40,-1.),(4.34,4.45,-1.),(5.94,6.06,-1.),(7.24,7.58,0.),(14.99,15.12,-2.),(19.39,19.52,-1.),(19.89,20.04,-1.),(20.44,20.68,0.),(21.395,21.46,-2.),(24.87,25.0,-2.),(27.92,28.03,-2.),(28.35,28.46,-2.),(29.64,29.80,-1.))
for a_,b_,db_ in SPARE:extra[int(a_*SR):int(b_*SR)]=np.maximum(extra[int(a_*SR):int(b_*SR)],10**(db_/20))
mix=bed*sm_(extra,.03)[:,None]""")
r("need=np.clip(10.5+{}.get(s['name'],0)-d,0,14)","need=np.clip(10.5+{'three':-2.}.get(s['name'],0)-d,0,11)")
r("(0,8.,10.9,","(0,1.7,1.9,3.55,3.65,8.,10.9,");r("(1.05,1.05,1.05,.75,","(1.05,1.05,1.55,1.55,1.05,1.05,1.05,.75,")
r("34.2,34.59,34.6,36.8,","34.2,34.59,34.6,35.78,35.8,37.0,");r(".60,.60,1.7,1.7,",".60,.60,1.3,1.3,1.5,1.6,")
r("a34:a34+int(.3*SR)","a34:a34+int(.18*SR)");r("np.linspace(0,1,int(.3*SR))[:,None]**.5","0.")
open('mix_v2.py','w',encoding='utf-8').write(s)
