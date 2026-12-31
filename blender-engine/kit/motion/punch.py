# punch.py: is it a punch or a wave? python3 punch.py            Measures every strike and every wobble of the whole film (or a b in seconds)
#  WIND   how long the loaded pose is held before the fist goes (fist nearly still, pulled back)     anime: .12 s and more, .30 and more for a big one
#  GO     time from leaving the wind-up to contact                                                     .05 to .10 s
#  TOP    fastest fist speed (m/s against his own chest)                                               9 and more
#  HOLD   how long the fist stays where it hit                                                         .08 s small, .15 to .35 s big
#  CHAIN  which part peaks first: hip, chest, fist. In that order or it is only an arm
#  WOBBLE chest, head or hands that change direction more than twice in .4 s by more than 8 mm
import sys,json,numpy as np
from multiprocessing import Pool
from feel import *
def table(a,b):
    F=range(int(a*60),int(b*60))
    with Pool(2) as p:return dict(p.map(one,F,20))
def wobble(R,F,seg):
    out=[]
    for nm in'KV':
        for k in('hc','ch','hL','hR','hip'):
            last=-99
            for f0 in range(F[0],F[-1]-24,6):
                fr=[f for f in range(f0,f0+25) if f in R and nm in R[f] and seg(f)==seg(f0)]
                if len(fr)<25:continue
                P=np.array([R[f][nm][k]-(R[f][nm]['ch'] if k[0]=='h' and k[-1] in'LR' else 0) for f in fr]);P=P-np.linspace(P[0],P[-1],25);n=0
                for ax in range(3):
                    x=P[:,ax];e=[x[0]];d=0;c=0
                    for v in x[1:]:
                        if d>=0 and v<e[-1]-.008:c+=d>0;d=-1;e.append(v)
                        elif d<=0 and v>e[-1]+.008:c+=d<0;d=1;e.append(v)
                        elif (d>0 and v>e[-1]) or (d<0 and v<e[-1]):e[-1]=v
                    n=max(n,c)
                if n>=3 and f0-last>18:out.append((round(f0/60,2),nm,k,n));last=f0
    return out
if __name__=='__main__':
    a,b=(float(sys.argv[1]),float(sys.argv[2])) if len(sys.argv)>2 else (0,FDUR-.1);R=table(a,b);seg=lambda f:sum(f/FPS+1e-6>=c for c in FCUTS);import pickle;pickle.dump(R,open('/tmp/joints.pkl','wb'))
    ST=json.load(open('episode.json')).get('strikes',[])
    for t,nm,L in ST:   # story moments
        t0=t;t=film(t)
        if nm=='S' or not a<=t<b:continue
        c=int(np.ceil(t*60-1e-6));s=[f for f in range(c-60,c+40) if f in R and nm in R[f]];rel={f:R[f][nm]['h'+L]-R[f][nm]['ch'] for f in s};v={f:np.linalg.norm(rel[f]-rel[f-1])*60 for f in s if f-1 in rel and seg(f)==seg(f-1)}
        pk=max((f for f in v if c-14<=f<=c+3),key=lambda f:v[f],default=c);g=pk
        while g-1 in v and v[g-1]>1.6:g-=1
        w=g
        while w-1 in v and v[w-1]<=1.6:w-=1
        h=c
        while h+1 in R and nm in R[h+1] and np.linalg.norm(R[h+1][nm]['h'+L]-R[c][nm]['h'+L])<.05:h+=1
        sp=lambda k:max((f for f in range(c-26,c+2) if f in v and f-1 in R),key=lambda f:np.linalg.norm(R[f][nm][k]-R[f-1][nm][k]),default=c)
        print(f"{t0:6.2f} at {t:5.2f} {nm}{L}  WIND {(g-w)/60:.2f}  GO {(c-g)/60:.2f}  TOP {v.get(pk,0):4.1f}  HOLD {(h-c)/60:.2f}  CHAIN hip {(sp('hip')-c)/60:+.2f} chest {(sp('ch')-c)/60:+.2f} fist {(pk-c)/60:+.2f}")
    W=wobble(R,range(int(a*60),int(b*60)),seg);print('WOBBLES',len(W));print(' '.join(f"{t}{n}:{k}x{c}" for t,n,k,c in W));print('story:',' '.join(f'{story(t):.2f}{n}{k}' for t,n,k,c in W))
