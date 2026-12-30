#!/usr/bin/env python3
"""flicker.py: things that blink for one frame. python3 flicker.py film.mp4
A pixel blinks when the frame before and the frame after agree and the one between does not. Movement never does that, two surfaces fighting for the same depth do.
Only calm frames count (72 % of the picture still); in an explosion nobody sees it. One-frame sparks can show up: look and decide. Writes flicker.jpg with the worst ones (before, blink, after)."""
import sys,cv2,numpy as np
c=cv2.VideoCapture(sys.argv[1]);fps=c.get(5);W=270;H=480;p=q=None;f=0;R=[]
while 1:
    ok,i=c.read()
    if not ok:break
    s=cv2.resize(i,(W,H),interpolation=cv2.INTER_AREA).astype(np.int16)
    if p is not None:
        a=np.abs(s-p).max(2);same=(a<14).mean();K=np.ones((9,9),np.uint8);u=[x.astype(np.uint8) for x in(p,q,s)];rg=[(cv2.erode(x,K).astype(int),cv2.dilate(x,K).astype(int)) for x in u]
        out=lambda x,r:np.maximum(r[0]-x,x-r[1]).max(2)>22                      # this colour is nowhere near in the other frame: not something that moved a little
        new=out(q.astype(int),rg[0])&out(q.astype(int),rg[2]);gone=out(p.astype(int),rg[1])&out(s.astype(int),rg[1]);m=(new|gone)&(same>.72)
        m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8));R.append((f-1,float(m.mean()),same,p,q,s) if m.mean()>.0012 else (f-1,float(m.mean()),same))
    p,q=q,s;f+=1
if len(sys.argv)>2:print([(r[0],round(100*r[1],2)) for r in R if len(r)>3])
B=[r for r in R if len(r)>3];print(f'{f} frames, {len(B)} with a blink over 0.12 % of the picture')
g=[]
for r in B:
    if g and r[0]-g[-1][-1][0]<=20:g[-1].append(r)
    else:g.append([r])
for x in g:print(f'   {x[0][0]/fps:6.2f}-{x[-1][0]/fps:5.2f} s  {len(x):3d} frames, worst {100*max(r[1] for r in x):.1f} %')
B=sorted(B,key=lambda r:-r[1])[:12]
if B:cv2.imwrite('flicker.jpg',np.vstack([np.hstack([z.astype(np.uint8) for r in B[k:k+4] for z in r[3:6]]+[np.zeros((H,W*3*(4-len(B[k:k+4])),3),np.uint8)]) for k in range(0,len(B),4)]))
