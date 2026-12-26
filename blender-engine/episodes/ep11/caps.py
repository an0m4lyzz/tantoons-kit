import json
from PIL import ImageFont
W=json.load(open('audio/words.json'))
i0=[k for k,w in enumerate(W) if w['w']=='zero'][0];assert [w['w'] for w in W[i0:i0+4]]==['zero','point','zero','one'];W[i0]=dict(w='0.01',s=W[i0]['s'],e=W[i0+3]['e'],seg=W[i0]['seg']);del W[i0+1:i0+4]
L=["Two worlds [collided] overhead,","tearing the city [apart.]","Vael opened his [hands.]","A whole galaxy [swallowed] the sky.","Morvath [laughed,]","and swung [once.]","The galaxy [split] in half.","Red blades [tore] across Vael's white jacket.","Morvath stepped forward, [grinning.]","Bigger just means [easier] to hit.","You're [finished.]","Vael brushed dust off his collar and [smirked.]","Who said I need a [big] one?","He clapped, [crushing] the entire galaxy down into his palm.","[Tiny.]","[Unbreakable.]","Morvath hit it a [hundred] times.","Not one [scratch.]","One final [strike.]","Whoever's slower [loses.]","Morvath [lunged.]","Too [slow.]","Vael beat him by [0.01] seconds.","The galaxy [burst,]","and [blasted] Morvath straight through a ruined tower.","[Victory.]","Until the smoke glowed [gold]","and an armored titan opened its single blazing [eye.]"]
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
    a=max(0,c[0][1]-.03);n=C[k+1][0][1]-.03 if k+1<len(C) else 49;b=min(n,c[-1][2]+.45)
    if a<35.25:b=min(b,35.24)
    if n-b<.12 and not(b>=35.2 and a<35.25):b=n
    wd=w_(' '.join(x[0] for x in c));mx=max(mx,wd);big=len(c)==1 and c[0][0] in('Tiny.','Unbreakable.','Victory.');z=min(1,800/wd)*100*(1.3 if big else 1)
    t=' '.join(('{\\c&H3AC8FF&}'+x[0]+'{\\c&HFFFFFF&}') if x[3] else x[0] for x in c)
    o.append(f'Dialogue: 0,{T(a)},{T(b)},C,{{\\pos(497,1400)\\fscx{z*.86:.0f}\\fscy{z*.86:.0f}\\t(0,90,\\fscx{z:.0f}\\fscy{z:.0f})}}{t}')
open('cap.ass','w').write('\n'.join(o)+'\n');print(len(C),'chunks, widest',round(mx));print(' | '.join(' '.join('*'+x[0]+'*' if x[3] else x[0] for x in c) for c in C))
