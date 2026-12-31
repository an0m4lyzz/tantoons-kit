import os,sys;sys.path.insert(0,'.');sys.argv=['x'];exec(open('film2.py').read().split("if __name__=='__main__'")[0])
kb(6);bb(6)
def seg(p,a,b):u=b-a;return np.linalg.norm(p-a-u*min(1,max(0,(p-a)@u/(u@u))))
for a,b in((5.7,8.2),(12.9,14.2),(15.4,18.),(29.8,31.3),(34.3,36.0)):
    o=[]
    for i in range(int(a*60),int(b*60)):
        t=i/60;B=wb('B',bb(t));K=wb('K',kb(t));r=[]
        for L in'LR':
            f=K[L]['h']+nz(K[L]['h']-K[L]['el'])*.12;r+=[(np.linalg.norm(B['hc']-f)-.17-.21,'fist'+L),(seg(B['hc'],K[L]['el'],K[L]['h'])-.17-.17,'arm'+L),(seg((B['ch']+B['hip'])/2,K[L]['el'],f)-.16-.18,'body'+L),(seg(B['ch'],K[L]['el'],f)-.15-.18,'chest'+L)]
        o.append((t,*min(r)))
    bad=[x for x in o if x[1]<0];print(a,b,'min',min(o,key=lambda x:x[1]));print('   ',[(round(x[0],2),round(x[1],2),x[2]) for x in bad][::2])
