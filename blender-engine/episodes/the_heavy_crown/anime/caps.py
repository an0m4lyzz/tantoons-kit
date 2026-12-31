# captions: the brief's lines, word for word. One block = one phrase = one row = one gold word. One size, one baseline (Y 72 %), no pop, gone on the exact frame its words end.
import json,math,sys,subprocess;sys.path.insert(0,'audio')
import numpy as np
from fps import FPS
from lines import L
BASE=round(.72*1920);X0,X1=.08*1080,.84*1080;CX=(X0+X1)/2;W=json.load(open('audio/words.json'));GOLD='&H15CCFA&'
def head(sz):return ['[Script Info]','PlayResX: 1080','PlayResY: 1920','ScaledBorderAndShadow: yes','WrapStyle: 2','[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',f'Style: C,Lilita One,{sz},&H00FFFFFF,&H00120D0D,&H00120D0D,0,1,7,0,2,0,0,0,1','[Events]','Format: Layer, Start, End, Style, Text']
T=lambda t:f"{int(t//3600)}:{int(t//60%60):02d}:{t%60:05.2f}"
def ink(sz,y,text,o=7):   # pixel box of one row as libass really draws it
    open('/tmp/m.ass','w').write('\n'.join(head(sz)+[f'Dialogue: 0,0:00:00.00,0:00:01.00,C,{{\\bord{o}\\pos({CX},{y})}}{text}'])+'\n')
    z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','color=c=0x404040:s=1080x1920:r=60:d=0.02','-vf','ass=/tmp/m.ass:fontsdir=.','-frames:v','1','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,np.uint8).reshape(1920,1080).astype(int);yy,xx=np.where(abs(z-z[0,0])>70);return xx.min(),xx.max(),yy.min(),yy.max()
C=[];i=0
for n,who,at,lim,txt,caps in L:
    for cap in caps:
        P=[]
        for tk in cap.split():
            g='[' in tk;tk=tk.replace('[','').replace(']','');w=W[i];i+=1;assert w['w']==tk,(w,tk);P.append((tk,w['s'],w['e'],g))
        assert sum(p[3] for p in P)==1,cap;C.append(P)
assert i==len(W)
if __name__=='__main__':
    TX=[' '.join(x[0] for x in c) for c in C];sz=78
    while max((lambda b:b[1]-b[0])(ink(sz,BASE,t)) for t in sorted(TX,key=len)[-5:])>X1-X0-6:sz-=1
    y=BASE+(BASE-1-ink(sz,BASE,'HEN',0)[3]);o=head(sz);J=[]   # y puts the letters' feet, not the line box, on 72 %
    for k,c in enumerate(C):
        a=round(max(0,c[0][1]-.03)*FPS)/FPS;b=math.ceil(c[-1][2]*FPS-.05)/FPS;nx=round(max(0,C[k+1][0][1]-.03)*FPS)/FPS if k+1<len(C) else 99;b=min(b,nx)
        o.append(f'Dialogue: 0,{T(a+.002)},{T(b-.006)},C,{{\\pos({CX},{y})}}'+' '.join('{\\c'+GOLD+'}'+x[0]+'{\\c&HFFFFFF&}' if x[3] else x[0] for x in c));J.append(dict(a=round(a,4),b=round(b,4),text=TX[k],gold=[x[0] for x in c if x[3]],spoken_end=c[-1][2]))
    open('cap.ass','w').write('\n'.join(o)+'\n');json.dump(J,open('caps.json','w'),indent=0);print(len(C),'blocks, size',sz,'pos y',y);[print(j['a'],j['b'],j['text'],j['gold']) for j in J]
