# zoom into finished frames: python crop.py out.jpg x0 y0 x1 y1 t t t   (fractions of the frame)
import sys,os;os.environ['WIDTH']='1080';os.environ['SS']='2'
from multiprocessing import Pool
import numpy as np
def one(t):
    import post;return post.finish(int(round(float(t)*60)),True)
if __name__=='__main__':
    import cv2;x0,y0,x1,y1=map(float,sys.argv[2:6])
    with Pool(2) as p:F=p.map(one,sys.argv[6:],1)
    F=[f[int(y0*1920):int(y1*1920),int(x0*1080):int(x1*1080),:3] for f in F];cv2.imwrite(sys.argv[1],np.concatenate(F,1)[...,::-1],[1,93])
