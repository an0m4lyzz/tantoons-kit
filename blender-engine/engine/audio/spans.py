from align import *
import json,re
src=open('build_voice.py').read();S=eval(src[src.index('S=[')+2:src.index("\nout=")])
RAW={k:[(w['text'],w['start'],w['end']) for w in json.load(open(f'raw_{k}.json')) if w['text'].strip() and w['text'][0]!='[' and not w['text'].endswith(']')] for k in'NJA'}
X={k:load(f'raw_{k}.mp3') for k in'NJA'}
def db(x,t,h=.01):q=x[max(0,int((t-h)*SR)):int((t+h)*SR)];return 20*np.log10(np.sqrt((q**2).mean()+1e-12)) if len(q) else -99
R={}
for n,k,i0,i1,at,tp,mg,txt in S:
    w=RAW[k][i0:i1+1];x=X[k];pe=RAW[k][i0-1][2] if i0 else 0.;nx=RAW[k][i1+1][1] if i1+1<len(RAW[k]) else len(x)/SR
    a=max(0,w[0][1]-.40) if i0 else 0.
    if i0:
        # begin the window at the last real silence before the word cluster
        t=a
        while t<w[0][1]-.05 and db(x,t)>-60:t+=.01
        a=t
    b=min(w[-1][2]+.30,len(x)/SR);h=align(x[int(a*SR):int(b*SR)],txt);h=[(q,s+a,e+a) for q,s,e in h]
    s=h[0][1]-.02
    while s>a and db(x,s)>-58:s-=.01
    e=h[-1][2]
    while e<b and db(x,e)>-55:e+=.01
    R[n]=dict(k=k,s=round(s,3),e=round(e,3),w=[(q,round(p,3),round(r,3)) for q,p,r in h],txt=txt,at=at)
    print(n,'window',round(a,2),'s',round(s,2),'(reported',round(w[0][1],2),') e',round(e,2),'len',round(e-s,2),' '.join(f'{q}:{r-p:.2f}' for q,p,r in h),'at',at)
json.dump(R,open('spans.json','w'),indent=0)
for f in('k1.mp3','k2.mp3','g1.mp3','g2.mp3'):print(f,align(load(f),"You're punching at ghosts, boy."))
