import sys;_a=sys.argv[:];sys.argv=['x'];exec(open('film.py').read().split("if __name__")[0]);INKH=[];T=[]
if _a[3]=='0':FX_=lambda GC,GZ,S:fistwrap_(GC,1.) if GC else None
for t in map(float,_a[2].split(',')):im=np.clip(frame_(t,int(_a[4]),int(_a[4])*16//9,2),0,255).astype(np.uint8)[...,::-1].copy();cv2.putText(im,f'{t:.2f}',(4,24),0,.8,(0,0,255),2);T.append(im)
cv2.imwrite(_a[1],np.hstack(T))
