# every footstep on the boards, for the sound: audio/steps.json
import sys;sys.argv=['x'];exec(open('film.py').read().split("if __name__")[0]);warm();o=[]
def ad(nm,F,a0,a1):
    for L,j in(('L',2),('R',3)):
        for i in range(1,len(F.o)):
            a,b=F.o[i-1],F.o[i];t=F.t0+i/60
            if a and b and a[j]>0 and b[j]==0 and a0<t<a1:o.append((round(t,3),nm,L))
ad('C',cA1.F,0,1.9);ad('C',cA2.F,3.95,5.2);ad('C',cTm.F,5.17,5.45);ad('Z',zA_.F,0,5.05);ad('C',cDl.F,40.52,42)
for f,a,b in((cph,3.5,T_R1),(cphB,RUB0,RUB1)):o+=[(round(float(t),3),'C','x') for t in np.arange(a,b,1/240) if int(f(t)-.14)!=int(f(t-1/240)-.14)]
o.sort();json.dump(o,open('audio/steps.json','w'));print(o)
