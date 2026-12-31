import os,sys;sys.path.insert(0,'.');sys.argv=['x'];exec(open('film2.py').read().split("if __name__=='__main__'")[0])
bx(6);o=[]
for w,F,c in(('K',KFT_,k2),('B',bfeet(),None)):
    for L,j in(('L',2),('R',3)):
        for i in range(1,len(F.o)):
            a,b=F.o[i-1],F.o[i];t=F.t0+i/60
            if a and b and a[j]>0 and b[j]==0 and 5.62<t<39.98:o.append((round(t,3),w,L))
o.sort();json.dump(o,open('audio/steps.json','w'));print(len(o),[x for x in o if x[1]=='K'],'\nB',[x[0] for x in o if x[1]=='B'])
