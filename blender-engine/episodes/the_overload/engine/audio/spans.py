# where every line sits in every raw take, from forced alignment of the whole take; edges walked outwards to real silence
import json,os,glob,re,numpy as np
from align import *
from lines import L
_n=['split','anymore','full','brighter','blow'];SUB={'B1':['free'],'N1':['stores','holds'],'N2':_n,'N3':_n}   # short retakes hold only these lines
def db(x,t,h=.01):q=x[max(0,int((t-h)*SR)):int((t+h)*SR)];return 20*np.log10(np.sqrt((q**2).mean()+1e-12)) if len(q) else -99
if __name__=='__main__':
    O={}
    for f in sorted(glob.glob('raw_*.mp3')):
        k=re.search(r'raw_(\w+)\.mp3',f).group(1);x=load(f);x=x/abs(x).max()*.8;l=[q for q in L if q[1]==k[0] and (k not in SUB or q[0] in SUB[k])];l=l*(2 if k=='B1' else 1);h=align(x,' '.join(q[4].replace('—',' ').strip() for q in l));i=0
        for j,(n,who,a,b,tx,_) in enumerate(l):
            c=len(toks(tx));w=h[i:i+c];lo=h[i-1][2] if i else 0;hi=h[i+c][1] if i+c<len(h) else len(x)/SR;i+=c;s=w[0][1];e=w[-1][2]
            while s>lo and db(x,s)>-46:s-=.005
            while e<hi and db(x,e)>-44:e+=.005
            O.setdefault(n,{})[k+('b' if k=='B1' and j else '')]=dict(s=round(max(0,s-.012),3),e=round(min(len(x)/SR,e+.03),3));d=e-s;sl=(b-a)/60
            print(f"{n:10s}{k} {s:6.2f}-{e:6.2f} len {d:.2f} slot {sl:.2f} ratio {d/sl:.2f} gap before {s-lo:.2f}",' '.join(f'{q}:{r-p:.2f}' for q,p,r in w))
    json.dump(O,open('spans.json','w'),indent=0)
