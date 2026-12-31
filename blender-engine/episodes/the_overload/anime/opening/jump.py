import os,sys;sys.path.insert(0,os.getcwd())
src=open('open1.py').read().split("if __name__")[0]
sys.argv=['x','-'];exec(src)
def J(w,p):
    b=wb(w,p);return {**{k:b[k] for k in('hc','ch','hip')},**{L+k:b[L][k] for L in'LR' for k in('el','h','kn','sole')}}
CUT=(1.02,1.9,2.6,2.92,4.30,4.66)
for w,f in(('B',brantp),('K',kragp)):
    T=np.arange(0,5.7,1/60);P=[]
    for t in T:P.append(J(w,f(t)))
    for k in P[0]:
        X=A([q[k] for q in P]);v=np.linalg.norm(np.diff(X,axis=0),axis=1);a=np.linalg.norm(np.diff(X,2,axis=0),axis=1)
        bad=[(round(T[i+1],2),round(float(a[i]),2)) for i in range(len(a)) if a[i]>(.16 if w=='B' else .13)]
        if bad:print(w,k,bad[:14])
    m=[min(q['Lsole'][2],q['Rsole'][2]) for q in P];print(w,'lowest sole',round(min(m),3),'at',round(T[int(np.argmin(m))],2))
