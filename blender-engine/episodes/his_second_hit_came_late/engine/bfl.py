from pace import F
import subprocess,sys
T=[]
for a,b,n in((34.34,34.6,4),(34.6,34.78,3),(34.78,35.06,1),(35.06,35.24,3),(35.24,35.46,1)):
    A,B=F(a),F(b);T+=[f'{A+(B-A)*(k+.5)/n+.0:.3f}' for k in range(n)]
subprocess.run(['python3','hq.py','/tmp/bf1.jpg','540',*T[:7]]);subprocess.run(['python3','hq.py','/tmp/bf2.jpg','540',*T[7:]])
