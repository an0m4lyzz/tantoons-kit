# quick look for one-frame jumps: hips, chest and head height, both fighters. python3 hipz.py a b (film s)
import sys,numpy as np
from multiprocessing import Pool
import os;os.environ['BAKE']='1'
import show
def one(f):
    S=None;t=show.story(f/60+1e-6);show.C.film=f/60;show.C.t=t;show.HEADS[:]=[];show.C.fr=fr=show.Frame();show.C.F=fr.fx;S=show.shot(t);o={}
    for n in'KV':
        if S[n] is None:continue
        p=show.dress(n,t,S[n],S,smooth=False);b=show.wb(n,p);o[n]=np.r_[b['hip'],b['ch'],b['hc'],b['L']['an'],b['R']['an'],b['L']['h'],b['R']['h']]
    return f,o
if __name__=='__main__':
    a,b=(float(x) for x in sys.argv[1:3]);C=show.FCUTS;seg=lambda f:sum(f/60+1e-6>=c for c in C)
    with Pool(2) as p:R=dict(p.map(one,range(int(a*60),int(b*60)),20))
    N=['hip','chest','head','ankL','ankR','handL','handR'];L=[.018,.03,.04,.13,.13,.16,.16];out=[]
    for f in sorted(R):
        for n in'KV':
            if all(n in R.get(g,{}) and seg(g)==seg(f) for g in(f-1,f,f+1)):
                d=np.abs(R[f+1][n]-2*R[f][n]+R[f-1][n]).reshape(-1,3).max(1)
                for k,x in enumerate(d):
                    if x>L[k]:out.append(f'{f/60:.2f}({show.story(f/60):.2f}){n}{N[k]}:{x*1000:.0f}')
    print('JUMPS',len(out));print(' '.join(out))
