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
clock_="""
# ---------------- the choreography clock -> the film clock (pace.py)
import sys as _s;_s.path.insert(0,'..')
from pace import F as F_,HIT as _H
_TC=sorted([h[0] for h in _H]+[1.607,34.6,34.78,35.06,35.24,35.46,35.8,24.88]);_AN=sorted([0.,8.2,10.8,14.3,19.05,26.2,30.4,33.0,34.2,42.]+[t for t in _TC if t not in(36.18,36.57,7.76,6.84)]);_AF=[F_(a) for a in _AN]
def FM_(t):return float(np.interp(t,_AN,_AF))                       # music: even beats between the hits
def FX_(t,d):
    for c in _TC:
        if c-.0015<=t<=c+.0125:return F_(c)+(t-c)                      # everything that belongs to a contact stays on it
    for c in _TC:
        if c-.45<t<c<t+d+.06:return F_(c)-(c-t)                       # a whoosh or a grunt that leads into a hit still ends there
    return F_(t)
_raw=[0];_M0,_E0,_X0,_B0=M,E,X_,B_
def _mu(f):return lambda t,x,*a,**k:f(t if _raw[0] else FM_(t),x,*a,**k)
def _ef(f):return lambda t,x,*a,**k:f(t if _raw[0] else FX_(t,len(x)/SR),x,*a,**k)
M,E,X_,B_=_mu(_M0),_ef(_E0),_ef(_X0),_ef(_B0)
def RAW(f,*a,**k):
    _raw[0]+=1
    try:return f(*a,**k)
    finally:_raw[0]-=1
_en,_hi,_sw,_fo,_ro,_bi,_ti,_ri,_in,_th=engine,hit,swell,foot,rocks,birds,timber,rib_,inkhit,None
def engine(a,b,*r_,**k):RAW(_en,FM_(a),FM_(b),*r_,**k)
def hit(t,*r_,**k):RAW(_hi,F_(t),*r_,**k)
def swell(t,*r_,**k):RAW(_sw,F_(t),*r_,**k)
def foot(t,*r_,**k):RAW(_fo,F_(t),*r_,**k)
def rocks(t,*r_,**k):RAW(_ro,F_(t)+(.10 if any(0<=t-c<.05 for c in _TC) else 0.),*r_,**k)   # the pieces fly when the freeze lets go
def birds(t,*r_,**k):RAW(_bi,F_(t),*r_,**k)
def timber(t,*r_,**k):RAW(_ti,F_(t),*r_,**k)
def rib_(t,*r_,**k):RAW(_ri,F_(t),*r_,**k)
def inkhit(t,*r_,**k):RAW(_in,F_(t),*r_,**k)
_lo,_st,_ch,_tu,_wi=low_,strs,choir,tunnel,wind
def _long(d):return d*1.16 if d>.8 else d
def low_(m_,d,*r_,**k):return _lo(m_,_long(d),*r_,**k)
def strs(m_,d,*r_,**k):return _st(m_,_long(d),*r_,**k)
def choir(m_,d,*r_,**k):return _ch(m_,_long(d),*r_,**k)
def tunnel(d,*r_,**k):return _tu(_long(d),*r_,**k)
def wind(d,*r_,**k):return _wi(_long(d),*r_,**k)
"""
open('mix_v2.py','w',encoding='utf-8').write(m[:i]+clock_+open('score_v2.py',encoding='utf-8').read()+wrap+ro[a:b]+"\nM,E,X_,B_=_M,_E,_X,_B\n"+m[j:])
# the big hits are never pushed down under the narrator, and the quiet count of two carries a little more music
s=open('mix_v2.py',encoding='utf-8').read()
def r(o,n):
    global s;assert s.count(o)==1,(s.count(o),o);s=s.replace(o,n)
r("mix=bed*sm_(extra,.05)[:,None]","""
SPARE=((1.235,1.40,-1.),(4.34,4.45,-1.),(5.94,6.06,-1.),(7.24,7.58,0.),(14.99,15.12,-2.),(19.39,19.52,-1.),(19.89,20.04,-1.),(20.44,20.68,0.),(21.06,21.32,0.),(21.395,21.46,-2.),(24.87,25.0,-2.),(27.92,28.03,-2.),(29.64,29.80,-1.))
for a_,b_,db_ in SPARE:
    a_,b_=F_(a_),F_(a_)+(b_-a_)+.10
    extra[int(a_*SR):int(b_*SR)]=np.maximum(extra[int(a_*SR):int(b_*SR)],10**(db_/20))
mix=bed*sm_(extra,.03)[:,None]""")
r("need=np.clip(10.5+{}.get(s['name'],0)-d,0,14)","need=np.clip(10.5+{'three':-2.}.get(s['name'],0)-d,0,11)")
r("(0,8.,10.9,","(0,1.7,1.9,3.55,3.65,8.,10.9,");r("(1.05,1.05,1.05,.75,","(1.05,1.05,1.55,1.55,1.05,1.05,1.05,.75,")
r("34.2,34.59,34.6,36.8,","34.2,34.59,34.6,35.78,35.8,37.0,");r(".60,.60,1.7,1.7,",".60,.60,1.3,1.3,1.5,1.6,")
r("a34:a34+int(.3*SR)","a34:a34+int(.18*SR)");r("np.linspace(0,1,int(.3*SR))[:,None]**.5","0.")
r("MUTE=(34.20,34.60)","from fps import SILENCE as MUTE")
i=s.index("MG=np.interp(np.arange(N)/SR,(")+len("MG=np.interp(np.arange(N)/SR,");j=s.index(")",i)+1;s=s[:i]+"[F_(q) for q in "+s[i:j]+"]"+s[j:]
open('mix_v2.py','w',encoding='utf-8').write(s)
