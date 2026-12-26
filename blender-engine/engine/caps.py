import json,math,re
CUTS=eval(re.search(r'CUTS=(\[.*?\])',open('show.py').read()).group(1))
from PIL import ImageFont
W=json.load(open('audio/words.json'))
L=["Zero rank. Zero [chance.]","Against a tyrant who bends [gravity.]","A street rat challenging a [king?]","Know your [place.]","One flick cracked the entire [floor.]","Yet the underdog kept [swinging—]","You're punching at [ghosts,] boy.","Missing every single [shot.]","Still breathing? Let's [end] this.","Thanks for standing inside my [trap.]","A closed-loop kinetic [tether.]","Splitting the tyrant's power right in [half.]","Those missed swings weren't [mistakes—]","He wired the entire [bell-tower.]","Every ounce of your strength is [mine] now.","Impossible— you took half my [power!]","No more tricks. Just equal [hands.]","Come on, king— fight me for [real!]","Hit me harder— charge my [fist!]","Your own force just charged his [counter.]","Never count out a [nobody.]"]
F=ImageFont.truetype('LilitaOne.ttf',102);w_=lambda s:F.getlength(s);i=0;C=[]
def split(P):
    n=len(P);wd=lambda a,b:w_(' '.join(x[0] for x in P[a:b]));best=[(0,[])]+[None]*n
    for b in range(1,n+1):
        for a in range(max(0,b-4),b):
            q=wd(a,b)
            if (q>770 and b-a>1) or best[a] is None:continue
            c=best[a][0]+((770-q)/770)**2+.18+(.5 if b-a==1 and n>1 and q<330 else 0)
            if best[b] is None or c<best[b][0]:best[b]=(c,best[a][1]+[(a,b)])
    return [P[a:b] for a,b in best[n][1]]
for l in L:
    P=[]
    for t in l.split():
        gold='[' in t;t=t.replace('[','').replace(']','');w=W[i];i+=1;assert w['w']==t,(w['w'],t);P.append((t,w['s'],w['e'],gold))
        if t[-1] in '.,:?!—':C+=split(P);P=[]
    if P:C+=split(P)
assert i==len(W)
T=lambda t:f"{int(t//3600)}:{int(t//60%60):02d}:{t%60:05.2f}"
o=['[Script Info]','PlayResX: 1080','PlayResY: 1920','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: C,Lilita One,102,&H00FFFFFF,&H00120D0D,&H77700000,0,1,9,4,5,0,0,0,1','[Events]','Format: Layer, Start, End, Style, Text'];mx=0
for k,c in enumerate(C):
    a=max(0,c[0][1]-.04);n=C[k+1][0][1]-.03 if k+1<len(C) else 77.95;b=c[-1][2]
    b=min(n,math.ceil(b*30-.15)/30)   # off on the very frame the phrase ends
    for q in CUTS:
        if c[-1][2]-.12<q<b+.001:b=q
    if a<37.5:b=min(b,37.55)
    if 0<n-b<.10 and c[-1][0][-1] not in '.?!—':b=n   # inside a phrase the next words follow without a flicker
    wd=w_(' '.join(x[0] for x in c));mx=max(mx,wd);big=False;z=min(1,770/wd)*100*(1.3 if big else 1)
    t=' '.join(('{\\c&H15CCFA&}'+x[0]+'{\\c&HFFFFFF&}') if x[3] else x[0] for x in c)
    o.append(f'Dialogue: 0,{T(a)},{T(b-.02)},C,{{\\pos(497,1400)\\fscx{z*.86:.0f}\\fscy{z*.86:.0f}\\t(0,90,\\fscx{z:.0f}\\fscy{z:.0f})}}{t}')
open('cap.ass','w').write('\n'.join(o)+'\n');print(len(C),'chunks, widest',round(mx));print(' | '.join(' '.join('*'+x[0]+'*' if x[3] else x[0] for x in c) for c in C))
