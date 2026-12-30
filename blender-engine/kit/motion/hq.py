# full-quality single frames (the real finishing pass) side by side: python hq.py out.jpg <width> t t t ...
import sys,os;os.environ['WIDTH']=sys.argv[2];os.environ['SS']='2'
from multiprocessing import Pool
import numpy as np
def one(t):
    import post;return post.finish(int(round(float(t)*60)),True)
if __name__=='__main__':
    import cv2
    with Pool(2) as p:F=p.map(one,sys.argv[3:],1)
    F=[f[...,:3] for f in F];cv2.imwrite(sys.argv[1],np.concatenate(F,1)[...,::-1],[1,93])
