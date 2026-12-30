# READABILITY GRADE. Phones are watched in daylight: a night or cave set still needs bright subjects.
#   python3 grade.py cube <strength 0..1.2> out.cube      then ffmpeg -vf "format=gbrp,lut3d=out.cube"
#   post.py applies it by itself when episode.json has "grade": <strength>. Ink stays ink, white stays white, hues do not move.
import sys,numpy as np
from scipy.interpolate import PchipInterpolator
LW=np.array([.299,.587,.114],np.float32)
def curve(s):   # luminance only: outlines (below 6 %) stay put, shadows and mid-tones come up
    a=np.array([(0,0),(.055,.055),(.14,.14),(.30,.30),(.55,.55),(1,1)],float);b=np.array([(0,0),(.055,.060),(.14,.34),(.30,.58),(.55,.78),(1,1)],float);p=a+(b-a)*s;return PchipInterpolator(p[:,0],p[:,1])
def apply(rgb,s):   # uint8 RGB in, uint8 RGB out
    l=(curve(s)(np.arange(256)/255)*255).clip(0,255).astype(np.float32);h=rgb.astype(np.float32);Y=h@LW;g=(l[np.minimum(255,Y).astype(np.uint8)]+1)/(Y+1);return (h*g[...,None]).clip(0,255).astype(np.uint8)
def cube(s,fn,n=65):
    k=np.arange(n)/(n-1);B,G,R=np.meshgrid(k,k,k,indexing='ij');c=np.stack([R,G,B],-1).reshape(-1,3);Y=c@LW;o=(c*((curve(s)(Y)+.004)/(Y+.004))[:,None]).clip(0,1)
    open(fn,'w').write(f'LUT_3D_SIZE {n}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(q) for q in o)+'\n')
if __name__=='__main__':cube(float(sys.argv[2]),sys.argv[3])
