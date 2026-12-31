# loads.py out.jpg w t t t ...  (story seconds): for each strike, the loaded pose, half way, the contact, and just after, from the side
import sys,subprocess
from pace import F,HIT
H={h[0]:h for h in HIT};q=[]
for t in map(float,sys.argv[3:]):
    h=H.get(t);a=F(h[2]) if h else F(t-.12);b=F(t)
    for x in(F(t-.20),F(t-.08),F(t-.03),b+.005,F(t+.075),F(t+.20)):q+=[f'{x:.4f}',f'{x+.0011:.4f}','900']
subprocess.run([sys.executable,'stage.py',sys.argv[1],sys.argv[2],"6","side",*q])
