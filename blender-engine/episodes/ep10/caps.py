import json
from PIL import ImageFont
W=json.load(open('audio/words.json'))
L=["Lightning blew Kade straight through a steel [container.]","He just [grinned] and clapped his hands.","Giant neon slot reels [erupted] across the entire dockyard.","His rival, Torren, charged a massive [bolt,] smirking.","[Game] over, gambler.","One rule: hit [triple] sevens,","and Kade becomes [unbreakable] for four straight minutes.","Miss, and he's [done.]","Torren swung his crackling [anchor,]","slamming Kade down as the reels [locked.]","[Seven.]","[Seven.]","[Seven!]","[Jackpot!]","Blinding gold light [exploded,]","and loud [dance] music blasted from the sky.","Kade popped up [laughing,] bouncing to the beat","as emerald sparks [healed] every scratch.","Torren fired a point-blank [thunderbolt] straight into Kade's chest.","Kade never stopped [dancing.]","The scorch [vanished] on the beat.","Torren [froze,] then cracked a wild grin.","Wait out the [clock?] No way.","Turn it [louder!]","Kade [grooved] straight through a storm of lightning","and [blasted] Torren across the yard.","Always bet on the [fever!]"]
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
assert i==len(W)==148
T=lambda t:f"{int(t//3600)}:{int(t//60%60):02d}:{t%60:05.2f}"
o=['[Script Info]','PlayResX: 1080','PlayResY: 1920','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding','Style: C,Lilita One,102,&H00FFFFFF,&H00140C10,&H78000000,0,1,9,4,5,0,0,0,1','[Events]','Format: Layer, Start, End, Style, Text'];mx=0
for k,c in enumerate(C):
    a=max(0,c[0][1]-.03);n=C[k+1][0][1]-.03 if k+1<len(C) else 56;b=min(n,c[-1][2]+.45)
    if a<23.4:b=min(b,23.4) if b>23.35 else b
    if n-b<.12 and not(b>=23.39 and a<23.4):b=n
    wd=w_(' '.join(x[0] for x in c));mx=max(mx,wd);big=len(c)==1 and c[0][0] in('Seven.','Seven!','Jackpot!');z=min(1,800/wd)*100*(1.3 if big else 1)
    t=' '.join(('{\\c&H3AC8FF&}'+x[0]+'{\\c&HFFFFFF&}') if x[3] else x[0] for x in c)
    o.append(f'Dialogue: 0,{T(a)},{T(b)},C,{{\\pos(497,1400)\\fscx{z*.86:.0f}\\fscy{z*.86:.0f}\\t(0,90,\\fscx{z:.0f}\\fscy{z:.0f})}}{t}')
open('cap.ass','w').write('\n'.join(o)+'\n');print(len(C),'chunks, widest',round(mx));print(' | '.join(' '.join('*'+x[0]+'*' if x[3] else x[0] for x in c) for c in C))
