import json,re,numpy as np
from align import *
from lines_all import L
for w,p in {"riven's":'R IH V AH N Z','riven':'R IH V AH N','unarmed':'AH N AA R M D','bare-handed':'B EH R HH AE N D AH D','three-hundred-pound':'TH R IY HH AH N D R AH D P AW N D'}.items():
    if D.lookup_word(w) is None:D.add_word(w,p,True)
def db(x,t,h=.01):q=x[max(0,int((t-h)*SR)):int((t+h)*SR)];return 20*np.log10(np.sqrt((q**2).mean()+1e-12)) if len(q) else -99
O={}
for k in('N0','N1','R0','R1','R2'):
    x=load(f'raw_{k}.mp3');W=[(w['text'],w['start'],w['end']) for w in json.load(open(f'raw_{k}.json')) if w['text'].strip()];
    # words without the [direction] tags
    V=[];tag=0
    for t,a,b in W:
        if t.startswith('['):tag=1
        if not tag:V.append((t,a,b))
        if t.endswith(']') :tag=0
    i=0
    for n,who,at,lim,txt,_ in L:
        if who!=k[0]:continue
        c=len(txt.replace('—',' ').split());w=V[i:i+c];pe=V[i-1][2] if i else 0;nx=V[i+c][1] if i+c<len(V) else len(x)/SR;i+=c
        a=max(pe+.02,w[0][1]-.35);b=min(nx,w[-1][2]+.35);h=[(q,s+a,e+a) for q,s,e in align(x[int(a*SR):int(b*SR)],txt)]
        s=h[0][1]
        while s>a and db(x,s)>-55:s-=.01
        e=h[-1][2]
        while e<b and db(x,e)>-50:e+=.01
        O.setdefault(n,{})[k]=dict(s=round(s,3),e=round(e,3));nw=c+(2 if 'three-hundred' in txt else 1 if 'bare-h' in txt else 0)
        print(f"{n:8s}{k} {s:6.2f}-{e:6.2f} len {e-s:.2f} wps {c/(e-s):.2f} slot {lim-at:.2f}",' '.join(f'{q}:{r-p:.2f}' for q,p,r in h),'heard:',' '.join(t for t,_,_ in w))
json.dump(O,open('spans.json','w'),indent=0)
