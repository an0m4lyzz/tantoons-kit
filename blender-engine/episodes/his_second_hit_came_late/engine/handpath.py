# handpath.py: does the wrist travel with the body? Lists moments where a hand jerks or trembles against the chest although nothing hits it.
import pickle,json,numpy as np,pace
R=pickle.load(open('/tmp/hand.pkl','rb'));C=[round(c*60) for c in json.load(open('episode.json'))['cuts']]
for k in('KL','KR','VL','VR'):
    X={f:R[f][1][k]['CM'].T@(R[f][1][k]['h']-R[f][1][k]['ch']) for f in R if R[f] and k in R[f][1]};o=[]
    for f in X:
        if all(g in X for g in(f-2,f-1,f+1,f+2)) and not any(f-2<=c<=f+2 for c in C):
            a=(X[f+1]-2*X[f]+X[f-1])*1000;v=np.linalg.norm(X[f+1]-X[f-1])*500;t=R[f][0];n=min(abs(t-h[0]) for h in pace.HIT)
            if np.linalg.norm(a)>22 and n>.05:o.append((f,np.linalg.norm(a),v,t))
    g=[]
    for q in o:
        if g and q[0]-g[-1][-1][0]<=5:g[-1].append(q)
        else:g.append([q])
    print('==',k,' '.join(f"{G[0][0]/60:.2f}-{G[-1][0]/60:.2f}({G[0][3]:.2f}):{max(x[1] for x in G):.0f}/{max(x[2] for x in G):.0f}" for G in g))
