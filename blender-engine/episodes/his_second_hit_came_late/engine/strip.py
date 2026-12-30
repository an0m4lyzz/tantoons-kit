# strip.py out cols width t0 t1 step : graded frames incl. hit-stops, two workers
import sys,cv2,numpy as np;from multiprocessing import Pool
def job(a):
    global post
    import post,show
    t,w=a;h=w*16//9;f=round(t*60)
    if f in post.INKF:i=cv2.resize(post.finish(f),(w,h),interpolation=cv2.INTER_AREA)[:,:,::-1].copy()
    else:i=show.frame(f/60+1e-6,w,h,2)[:,:,::-1].copy()
    cv2.putText(i,f'{f/60:.2f}',(3,12),0,.42,(0,0,0),3);cv2.putText(i,f'{f/60:.2f}',(3,12),0,.42,(0,255,255),1);return i
if __name__=='__main__':
    o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=np.arange(float(sys.argv[4]),float(sys.argv[5])-1e-6,float(sys.argv[6]))
    with Pool(2) as p:R=p.map(job,[(t,w) for t in T],8)
    while len(R)%c:R.append(R[0]*0)
    cv2.imwrite(o,np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),[1,86])
