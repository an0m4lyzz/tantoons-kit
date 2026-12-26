import json
from PIL import ImageFont
W=json.load(open('audio/words.json'))
i0=[k for k,w in enumerate(W) if w['w']=='zero'][0];assert [w['w'] for w in W[i0:i0+4]]==['zero','point','zero','one'];W[i0]=dict(w='0.01',s=W[i0]['s'],e=W[i0+3]['e'],seg=W[i0]['seg']);del W[i0+1:i0+4]
L=["The titan opened its [eye,]","and everything it saw turned to [gold.]","Vael threw his [galaxy.]","It froze [solid] in mid air.","Morvath [burst] from the tower, grinning.","[Two] against one.","Vael ran straight up a [skyscraper,]","[gold] chasing his heels.","He couldn't [hit] it.","He couldn't even [look] at it.","So he landed on a rooftop [spire,]","and [stopped] running.","He hung one last [galaxy] over the city.","Cars [floated.]","Ten thousand [windows] ripped loose.","Morvath's eyes went [wide.]","[Don't] look up!","Too [late.]","Vael [snapped.]","Every window became a [mirror.]","The titan saw [itself.]","One [golden] statue.","Then [dust.]","Vael [smiled.]","He'd [won.]","But his galaxy was [gone,]","and Morvath was [already] moving.","This time, Vael was [slower.]","By [0.01] seconds.","He dropped to one [knee.]","Morvath held out his [hand.]","[One] each.","Best of [three?]"]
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
    a=max(0,c[0][1]-.03);n=C[k+1][0][1]-.03 if k+1<len(C) else 52.5;b=min(n,c[-1][2]+.45)
    if a<41.6:b=min(b,41.63)
    if n-b<.12 and not(b>=41.6 and a<41.65):b=n
    wd=w_(' '.join(x[0] for x in c));mx=max(mx,wd);big=len(c)==1 and c[0][0] in('Tiny.');z=min(1,800/wd)*100*(1.3 if big else 1)
    t=' '.join(('{\\c&H3AC8FF&}'+x[0]+'{\\c&HFFFFFF&}') if x[3] else x[0] for x in c)
    o.append(f'Dialogue: 0,{T(a)},{T(b)},C,{{\\pos(497,1400)\\fscx{z*.86:.0f}\\fscy{z*.86:.0f}\\t(0,90,\\fscx{z:.0f}\\fscy{z:.0f})}}{t}')
open('cap.ass','w').write('\n'.join(o)+'\n');print(len(C),'chunks, widest',round(mx));print(' | '.join(' '.join('*'+x[0]+'*' if x[3] else x[0] for x in c) for c in C))
