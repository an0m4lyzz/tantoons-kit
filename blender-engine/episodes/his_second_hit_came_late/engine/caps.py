# captions: Poppins Black, white, 5 px ink outline, one gold word popping 1.08x, 65 % dark rounded pill (14 / 6 px padding), on and off on the exact speech frames. A row too long for BIG letters is split in two by itself: The Heavy Crown and The Rail Grind had captions too small to read on a phone.
import json,math,os,re,subprocess,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[HERE,HERE+'/audio']
from fps import FPS,EP
from lines import L
from PIL import ImageFont
FT=HERE+'/Poppins-Black.ttf';X0,X1=.10*1080,.82*1080;CX=(X0+X1)/2;Y0,Y1=.70*1920,.75*1920;CY=(Y0+Y1)/2;PX,PY=14,6;OUT=5
BIG=int(EP.get('caption_size',88));LEAST=int(EP.get('caption_min',76))   # libass font sizes on a 1920-high frame
GOLD='&H15CCFA&'   # #FACC15
W=json.load(open(HERE+'/audio/words.json',encoding='utf-8'))
for i_,(n_,who_,a_,b_,tx_,_r) in enumerate(L):   # a line without a voice take yet keeps its slot
    if any(w['seg']==n_ for w in W):continue
    q_=tx_.split();N_=sum(len(w)+2 for w in q_);x_=a_/FPS
    for w in q_:d_=(b_-a_)/FPS*(len(w)+2)/N_;W.append(dict(line=i_,seg=n_,who=who_,w=w,s=x_,e=x_+d_*.96));x_+=d_
W.sort(key=lambda w:w['s'])
def T(t):c=int(round(t*100));return f'{c//360000}:{c//6000%60:02d}:{c//100%60:02d}.{c%100:02d}'
def ass_scale(sz):   # libass sizes a font by ascent+descent, PIL by the em square
    return sz*1000/1762   # Poppins: Windows ascent 1135 + descent 627
def width(s,sz):return ImageFont.truetype(FT,1000).getlength(s)*ass_scale(sz)/1000
def rounded(x0,y0,x1,y1,r):
    k=r*.4477;p=lambda x,y:f'{x:.0f} {y:.0f}'
    return f"m {p(x0+r,y0)} l {p(x1-r,y0)} b {p(x1-k,y0)} {p(x1,y0+k)} {p(x1,y0+r)} l {p(x1,y1-r)} b {p(x1,y1-k)} {p(x1-k,y1)} {p(x1-r,y1)} l {p(x0+r,y1)} b {p(x0+k,y1)} {p(x0,y1-k)} {p(x0,y1-r)} l {p(x0,y0+r)} b {p(x0,y0+k)} {p(x0+k,y0)} {p(x0+r,y0)}"
def blocks():
    o=[]
    for i,(n,who,a,b,tx,rows) in enumerate(L):
        ws=[w for w in W if w['seg']==n]
        if not ws:continue
        j=0;R=[]
        for r in rows:
            q=[]
            for tk in re.findall(r'\[[^\]]+\]|[^\s\[\]]+(?:—(?=\S))?',re.sub('—(?=\\w)','— ',r)):q.append((tk.strip('[]'),tk[0]=='[',ws[j]['s'],ws[j]['e']));assert ws[j]['w']==tk.strip('[]'),(ws[j],tk);j+=1
            R.append(q)
        assert j==len(ws);o.append((n,R,math.floor(ws[0]['s']*FPS+.3)/FPS,math.ceil(ws[-1]['e']*FPS-.3)/FPS))
    return o
def split(q,room,join,sz):   # words of one line -> phrases that each fit one BIG row, shown one after the other as they are spoken
    n=len(q);fits=lambda w:width(join(w),sz)*1.012<=room;best=None
    for m in range(1<<(n-1)):
        P=[];p=[q[0]]
        for k in range(1,n):
            if m>>(k-1)&1:P.append(p);p=[]
            p.append(q[k])
        P.append(p)
        if not all(map(fits,P)):continue
        dur=[(P[k+1][0][2] if k+1<len(P) else P[k][-1][3])-P[k][0][2] for k in range(len(P))];c=len(P)*100+max(width(join(x),50) for x in P)*.1+sum(max(0,.34-d)*900 for d in dur)-sum(18 for x in P[:-1] if x[-1][0][-1] in ',.!?')
        if best is None or c<best[0]:best=(c,P)
    assert best,('a word is wider than the caption box',join(q));return best[1]
def main(out='cap.ass'):
    B=blocks();join=lambda q:''.join(w+('' if w.endswith('—') else ' ') for w,_,_,_ in q).strip();room=X1-X0-2*PX-2*OUT;sz=BIG;C_=[]
    for n,R,a,b in B:
        P=split([w for r in R for w in r],room,join,sz)
        for k,p in enumerate(P):C_.append((n,[p],a if k==0 else math.floor(p[0][2]*FPS+.3)/FPS,b if k==len(P)-1 else math.floor(P[k+1][0][2]*FPS+.3)/FPS))
    B=C_
    asc=.5;lh=sz*.66;h=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080','PlayResY: 1920','ScaledBorderAndShadow: yes','WrapStyle: 2','YCbCr Matrix: TV.709','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
     f'Style: C,Poppins Black,{sz},&H00FFFFFF,&H00FFFFFF,&H00120D0D,&H00120D0D,0,0,0,0,100,100,0,0,1,{OUT},0,5,0,0,0,1','Style: P,Poppins Black,20,&H59120D0D,&H59120D0D,&H00120D0D,&H00120D0D,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1','[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text'];J=[]
    for n,R,a,b in B:
        rows=len(R);ys=[CY+(k-(rows-1)/2)*lh for k in range(rows)];wd=max(width(join(q),sz) for q in R);cap=sz*.54
        box=(CX-wd/2-PX-OUT,ys[0]-cap/2-PY-OUT,CX+wd/2+PX+OUT,ys[-1]+cap/2+PY+OUT);A,E=T(a+.002),T(b-.004)
        h.append(f'Dialogue: 0,{A},{E},P,,0,0,0,,{{\\pos(0,0)\\p1}}{rounded(*box,18)}')
        for q,y in zip(R,ys):
            tx=''
            for w,g,s,e in q:
                sp='' if w.endswith('—') else ' '
                if g:
                    m=int((s-a)*1000);tx+=f'{{\\c{GOLD}\\t({max(0,m)},{max(0,m)+70},\\fscx108\\fscy108)\\t({m+170},{m+290},\\fscx100\\fscy100)}}{w}{{\\r}}{sp}'
                else:tx+=w+sp
            h.append(f'Dialogue: 1,{A},{E},C,,0,0,0,,{{\\pos({CX:.0f},{y:.0f})}}{tx.strip()}')
        J.append(dict(name=n,a=round(a,4),b=round(b,4),fa=round(a*FPS),fb=round(b*FPS),rows=[join(q) for q in R],gold=[w for q in R for w,g,_,_ in q if g],box=[round(v) for v in box]))
    open(HERE+'/'+out,'w',encoding='utf-8').write('\n'.join(h)+'\n');json.dump(J,open(HERE+'/caps.json','w',encoding='utf-8'),indent=0,ensure_ascii=False);print('size',sz);assert sz>=LEAST,f'a caption row is too long for a phone: size {sz}, needs {LEAST}. Shorten the line or split it in lines.py'
    for j in J:print(j['name'],j['fa'],j['fb'],j['rows'],j['gold'],'x %.1f-%.1f%%  y %.1f-%.1f%%'%(j['box'][0]/10.8,j['box'][2]/10.8,j['box'][1]/19.2,j['box'][3]/19.2),'chars',max(map(len,j['rows'])))
if __name__=='__main__':main()
