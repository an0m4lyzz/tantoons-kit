exec(open('film.py').read().split("if __name__")[0]);warm()
M,o=sword(41.);print('grip',o+M[:,2]*.2)
for w,f in(('R',RP_),('V',VP_)):
    J=[]
    for i in range(int(43.1*60)):
        g=wb(w,f(i/60));J.append(np.array([g['hip'],g['ch'],g['hc'],*[g[L][k] for L in'LR' for k in('h','el','kn','an')]]))
    J=np.array(J);a=np.linalg.norm(J[2:]-2*J[1:-1]+J[:-2],axis=2);n=['hip','chest','head','hL','eL','kL','aL','hR','eR','kR','aR']
    q=[(float(round(a[i,k],2)),round((i+1)/60,2),n[k]) for i in range(len(a)) for k in (0,3,4,5,7,8,9) if a[i,k]>(.24 if k>2 else .10)];q.sort(key=lambda x:x[1]);print(w,q)
