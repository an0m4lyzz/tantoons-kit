import json
from PIL import ImageFont
W=json.load(open('audio/words.json'))
L=["Renji threw both his [weapons,]","and [missed.]","That was the [plan.]","Kazen controls [stone.]","Renji swung [first,]","and a giant [hand] of rubble","[snatched] him out of the air.","[Stone] beats lightning.","Then it threw him onto the highest [arch.]","So Renji unclipped his wrist [cuffs,]","and threw them [both.]","They flew right [past] Kazen.","[Seriously?]","But Renji [wasn't] aiming at him.","The cuffs were lightning [rods.]","He [ran] until the whole arena","turned [white.]","Kazen called his [stones]","one [last] time.","[Nothing] moved.","They had turned to [glass.]","One [kick] shattered it all.","Still think stone beats [lightning?]"]
F=ImageFont.truetype('LilitaOne.ttf',102);w_=lambda s:F.getlength(s);i=0;C=[]
def split(P):
    n=len(P);wd=lambda a,b:w_(' '.join(x[0] for x in P[a:b]));best=[(0,[])]+[None]*n
    for b in range(1,n+1):
        for a in range(max(0,b-4),b):
            q=wd(a,b)
            if (q>800 and b-a>1) or best[a] is None:continue
            c=best[a][0]+((800-q)/800)**2+.18+(.5 if b-a==1 and n>1 and q<330 else 0)
            if best[b] is None or c<best[b][0]:best[b]=(c,best[a][1]+[(a,b)])
    return [P[a:b] for a,b in best[n][1]]
for l in L:
    P=[]
    for t in l.split():
        gold='[' in t;t=t.replace('[','').replace(']','');w=W[i];i+=1;assert w['w']==t,(w['w'],t);P.append((t,w['s'],w['e'],gold))
        if t[-1] in '.,:?!':C+=split(P);P=[]
    if P:C+=split(P)
assert i==len(W)
T=lambda t:f"{int(t//3600)}:{int(t//60%60):02d}:{t%60:05.2f}"
o=['[Script Info]','PlayResX: 1080','PlayResY: 1920','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: C,Lilita One,102,&H00FFFFFF,&H00140C10,&H78000000,0,1,9,4,5,0,0,0,1','[Events]','Format: Layer, Start, End, Style, Text'];mx=0
for k,c in enumerate(C):
    a=0 if k==0 else max(0,c[0][1]-.03);n=C[k+1][0][1]-.03 if k+1<len(C) else 43.0;b=min(n,c[-1][2]+.45)
    if a<9.95:b=min(b,9.93)
    if a<21.2:b=min(b,21.23)
    if a<22.7:b=min(b,22.80)
    if n-b<.12 and not(21.2<b<21.3 or 9.9<b<9.95):b=n
    wd=w_(' '.join(x[0] for x in c));mx=max(mx,wd);big=len(c)==1 and c[0][0] in('Seriously?',);z=min(1,800/wd)*100*(1.3 if big else 1)
    t=' '.join(('{\\c&H3AC8FF&}'+x[0]+'{\\c&HFFFFFF&}') if x[3] else x[0] for x in c)
    o.append(f'Dialogue: 0,{T(a)},{T(b)},C,{{\\pos(497,1400)\\fscx{z*.86:.0f}\\fscy{z*.86:.0f}\\t(0,90,\\fscx{z:.0f}\\fscy{z:.0f})}}{t}')
open('cap.ass','w').write('\n'.join(o)+'\n');print(len(C),'chunks, widest',round(mx));print(' | '.join(' '.join('*'+x[0]+'*' if x[3] else x[0] for x in c) for c in C))
