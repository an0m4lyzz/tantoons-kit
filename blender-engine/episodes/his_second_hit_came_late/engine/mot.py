# close-spaced motion strip: python mot.py out.jpg <width> <cols> a b fps [a b fps ...]
import sys,subprocess
q=sys.argv[4:];T=[]
for i in range(0,len(q),3):
    a,b,f=map(float,q[i:i+3]);n=int(round((b-a)*f));T+=[f'{a+k/f:.3f}' for k in range(n)]
subprocess.run([sys.executable,'strip2.py',sys.argv[1],sys.argv[2],sys.argv[3],*T])
