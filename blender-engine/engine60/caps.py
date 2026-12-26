# captions: the brief's lines, word for word, one gold word per line, one row inside Y 70-74 %, off on the exact frame the phrase ends
import json,math,sys;sys.path.insert(0,'audio')
from PIL import ImageFont
from fps import FPS,DUR
from lines import L
import re
CUTS=eval(re.search(r'^CUTS=(\[.*?\])',open('show.py').read(),re.M).group(1));W=json.load(open('audio/words.json'));SZ=77;MAXW=770
F=ImageFont.truetype('LilitaOne.ttf',int(SZ*.875*1.0));w_=lambda s:F.getlength(s)+16
def split(P):   # balanced phrases that fit one row
    n=len(P);best=[(0,[])]+[None]*n;ORPH=('the','a','his','this','of','to','was','at','it','and','or')
    for b in range(1,n+1):
        for a in range(b):
            q=w_(' '.join(x[0] for x in P[a:b]))
            if q>MAXW*1.13 and b-a>1 or best[a] is None:continue
            c=best[a][0]+(max(0,MAXW-q)/MAXW)**2+.15+(.35 if P[b-1][0].lower() in ORPH and b<n else 0)+(.4 if b-a==1 and n>1 else 0)-(.45 if P[b-1][0][-1] in ',.—' else 0)
            if best[b] is None or c<best[b][0]:best[b]=(c,best[a][1]+[(a,b)])
    return [P[a:b] for a,b in best[n][1]]
C=[];i=0
for n,who,at,lim,txt,caps in L:
    for cap in caps:
        P=[]
        for tk in cap.split():
            g='[' in tk;tk=tk.replace('[','').replace(']','');w=W[i];i+=1;assert w['w']==tk,(w,tk);P.append((tk,w['s'],w['e'],g))
        assert sum(p[3] for p in P)==1,cap
        C+=[(c,k==len(split(P))-1) for k,c in enumerate(split(P))]
assert i==len(W)
T=lambda t:f"{int(t//3600)}:{int(t//60%60):02d}:{t%60:05.2f}"
o=['[Script Info]','PlayResX: 1080','PlayResY: 1920','ScaledBorderAndShadow: yes','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',f'Style: C,Lilita One,{SZ},&H00FFFFFF,&H00120D0D,&H00120D0D,0,1,8,0,5,0,0,0,1','[Events]','Format: Layer, Start, End, Style, Text'];J=[]
for k,(c,last) in enumerate(C):
    a=round(max(0,c[0][1]-.03)*FPS)/FPS;b=math.ceil(c[-1][2]*FPS-.05)/FPS;nx=C[k+1][0][0][1]-.03 if k+1<len(C) else 99
    if not last:b=round(nx*FPS)/FPS
    b=min(b,nx)
    for q in CUTS:
        if a+.1<q<b and c[-1][2]<=q+.12:b=q
    t=' '.join(('{\\c&H15CCFA&}'+x[0]+'{\\c&HFFFFFF&}') if x[3] else x[0] for x in c);wd=w_(' '.join(x[0] for x in c));J.append(dict(a=round(a,4),b=round(b,4),text=' '.join(x[0] for x in c),gold=[x[0] for x in c if x[3]],w=round(min(wd,MAXW)),spoken_end=c[-1][2]))
    z=min(1,MAXW/wd)
    o.append(f'Dialogue: 0,{T(a+.002)},{T(b-.006)},C,{{\\pos(497,1378)\\fscx{z*88:.0f}\\fscy{z*88:.0f}\\t(0,80,\\fscx{z*100:.0f}\\fscy{z*100:.0f})}}{t}')
open('cap.ass','w').write('\n'.join(o)+'\n');json.dump(J,open('caps.json','w'),indent=0);print(len(C),'chunks, widest',max(j['w'] for j in J));print(' | '.join(('*' if j['gold'] else '')+j['text'] for j in J))
