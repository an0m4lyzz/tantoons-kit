# finished frames (ink panels, blur, vignette, Blender opening if present): psheet.py out.jpg w cols f f f
import sys,cv2,numpy as np,time
import post
if __name__=='__main__':
    out,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);z=time.time();L=[]
    for f in sys.argv[4:]:
        im=cv2.resize(post.finish(int(f)),(w,w*16//9),interpolation=cv2.INTER_AREA).copy();cv2.putText(im,'F%04d'%int(f),(6,18),0,.5,(0,0,0),3);cv2.putText(im,'F%04d'%int(f),(6,18),0,.5,(255,255,255),1);L.append(im)
    while len(L)%c:L.append(np.zeros_like(L[0]))
    cv2.imwrite(out,np.vstack([np.hstack(L[i:i+c]) for i in range(0,len(L),c)])[:,:,::-1],[1,92]);print(out,round(time.time()-z,1),'s')
