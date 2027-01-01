exec(open('film.py').read().split("if __name__")[0]);warm()
cu=[c[0] for c in CAMS]+[39.86]
for w,f in(('C',CP_),('Z',ZP_)):
    J=[]
    for i in range(2520):
        p=f(i/60+1e-6)
        if p is None:J.append(np.full((11,3),np.nan));continue
        g=wb(w,p);J.append(np.array([g['hip'],g['ch'],g['hc'],*[g[L][k] for L in'LR' for k in('h','el','kn','an')]]))
    J=np.array(J);a=np.linalg.norm(J[2:]-2*J[1:-1]+J[:-2],axis=2);n=['hip','chest','head','hL','eL','kL','aL','hR','eR','kR','aR'];q=[]
    for i in range(len(a)):
        t=(i+1)/60
        if min(abs(t-c) for c in cu)<.035:continue
        b=[(n[k],float(round(a[i,k],2))) for k in range(11) if a[i,k]>(.22 if k>2 else .11)]
        if b:q.append((round(t,2),b))
    print(w,len(q));[print('  ',x) for x in q]
