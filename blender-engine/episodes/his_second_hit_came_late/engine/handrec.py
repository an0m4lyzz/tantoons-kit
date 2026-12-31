# for every film frame: wrist flex / side bend / forearm roll, hand turn speed, wrist speed
import os,sys,numpy as np,pickle
def one(f):
    import show,human;show.BARE=1
    try:S,G=show.setf(f/60+1e-5)[4:]
    except Exception as e:return f,None
    o={}
    for n in 'KV':
        g=G.get(n)
        if g is None:continue
        for L in 'LR':
            q=g[L];o[n+L]={k:np.asarray(q[k],float) for k in q if k in('sh','el','h','f','n','knuck')};o[n+L]['ch']=np.asarray(g['ch'],float);o[n+L]['CM']=np.asarray(g['CM'],float);k_=S[n].get('k'+L);o[n+L]['k']=k_ if k_ is None or isinstance(k_,str) else tuple(np.ravel(k_).astype(float))
    return f,(show.C.t,o)
if __name__=='__main__':
    from multiprocessing import Pool
    from fps import NF
    with Pool(2) as p:R=dict(p.map(one,range(NF),20))
    pickle.dump(R,open('/tmp/hand.pkl','wb'));print(len(R),[k for k in next(v for v in R.values() if v)[1]['KL']])
