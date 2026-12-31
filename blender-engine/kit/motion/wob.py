# wob.py: real shaking only. A part that turns round at least three times in a row, each time after less than .14 s, by 6 to 70 mm. A wind-up, a blow and a recoil do not count
import pickle,sys,numpy as np
from fps import EP
from pace import story
R=pickle.load(open(sys.argv[1] if len(sys.argv)>1 else '/tmp/joints.pkl','rb'));C=EP['cuts'];seg=lambda f:sum(f/60+1e-6>=c for c in C);out=[]
for nm in'KV':
    for k in('hc','ch','hL','hR','hip','knL','knR'):
        F=sorted(f for f in R if nm in R[f]);runs=[];cur=[]
        for f in F:
            if cur and(f!=cur[-1]+1 or seg(f)!=seg(cur[-1])):runs.append(cur);cur=[]
            cur.append(f)
        runs.append(cur)
        for r in runs:
            if len(r)<8:continue
            P=np.array([R[f][nm][k]-(R[f][nm]['ch'] if k[0]=='h' and k[-1] in'LR' else 0) for f in r])
            for ax in range(3):
                x=P[:,ax];e=[(0,x[0])];d=0
                for i,v in enumerate(x[1:],1):
                    if d>=0 and v<e[-1][1]-.006:
                        d=-1;e.append((i,v))
                    elif d<=0 and v>e[-1][1]+.006:
                        d=1;e.append((i,v))
                    elif (d>0 and v>=e[-1][1]) or (d<0 and v<=e[-1][1]):e[-1]=(i,v)
                n=0
                for a,b in zip(e,e[1:]):
                    if b[0]-a[0]<=8 and abs(b[1]-a[1])<.07:n+=1
                    else:n=0
                    if n==3:t=(r[0]+b[0])/60;out.append((round(t,2),round(story(t),2),nm+k,'xyz'[ax]))
out.sort();print('SHAKES',len(out));print(' '.join(f'{t}({s}){k}{a}' for t,s,k,a in out))
