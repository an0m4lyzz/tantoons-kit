import sys,cv2,numpy as np
from multiprocessing import Pool
def one(t):
    import show,post
    im=show.frame(t+1e-6,720,1280,2).copy();cv2.putText(im,f'{t:.2f}',(9,30),0,.9,(255,60,60),2);return im
if __name__=='__main__':
    with Pool(2) as p:L=p.map(one,[float(a) for a in sys.argv[2:]],1)
    cv2.imwrite(sys.argv[1],np.hstack(L)[:,:,::-1],[1,92])
