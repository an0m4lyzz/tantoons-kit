# quick film strip: python strip2.py out.jpg width cols t t t ...   (or a:b:step)
import sys,cv2,numpy as np,os
from multiprocessing import Pool
def one(t):
    import show,post
    w=int(sys.argv[2]);im=show.frame(t+1e-6,w,w*16//9,2) if round(t*60) not in post.INKF else cv2.resize(post.finish(round(t*60),False),(w,w*16//9),interpolation=3)
    im=im.copy();cv2.putText(im,f'{t:.2f}',(5,17),0,.5,(0,0,0),4);cv2.putText(im,f'{t:.2f}',(5,17),0,.5,(255,255,255),1);return im
if __name__=='__main__':
    T=[]
    for a in sys.argv[4:]:
        if ':' in a:x,y,s=map(float,a.split(':'));T+=list(np.arange(x,y-1e-6,s))
        else:T.append(float(a))
    os.environ['WIDTH']='540'
    with Pool(2) as p:L=p.map(one,T,1)
    c=int(sys.argv[3])
    while len(L)%c:L.append(np.zeros_like(L[0]))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)])[:,:,::-1],[1,90])
