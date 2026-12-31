# JSON from dump.mjs -> moves.npz (small).   python3 pack.py moves.json name name ...
import json,sys,numpy as np
J=json.load(open(sys.argv[1]));want=sys.argv[2:] or list(J);B=J[want[0]]['names'];keep=[i for i,n in enumerate(B) if not any(k in n for k in('_02_','_03_l','_03_r','_04_','leaf')) or n.startswith('spine')]
keep=[i for i in keep if not (B[i].split('_')[0] in('ring','thumb'))];ix={o:k for k,o in enumerate(keep)};names=[B[i] for i in keep]
def slerp(a,b,u):
    a,b=np.array(a),np.array(b);d=a@b
    if d<0:b,d=-b,-d
    if d>.9995:q=a+(b-a)*u
    else:th=np.arccos(d);q=(np.sin((1-u)*th)*a+np.sin(u*th)*b)/np.sin(th)
    return q/np.linalg.norm(q)
O={}
for n in want:
    M=J[n];mp={x:i for i,x in enumerate(M['names'])};T=max((c['x'][-1] for c in M['ch']));ts=np.arange(0,T+1e-6,1/24);ts=np.append(ts,T) if T-ts[-1]>1e-3 else ts;q=np.zeros((len(ts),len(names),4),np.float32);pv=np.zeros((len(ts),3),np.float32);ch={(c['n'],c['p']):c for c in M['ch']}
    for k,b in enumerate(names):
        i=mp[b];c=ch.get((i,'rotation'))
        for j,t in enumerate(ts):
            if c is None:q[j,k]=M['r'][i];continue
            x=c['x'];e=min(len(x)-1,max(0,int(np.searchsorted(x,t+1e-6))-1));q[j,k]=c['v'][e] if e==len(x)-1 or c['step'] else slerp(c['v'][e],c['v'][e+1],(t-x[e])/(x[e+1]-x[e]))
        if b=='pelvis':
            c=ch.get((i,'translation'))
            for j,t in enumerate(ts):pv[j]=M['t'][i] if c is None else [np.interp(t,c['x'],[v[a] for v in c['v']]) for a in range(3)]
    r=mp['root'];rt=ch.get((r,'translation'))
    if rt is not None and np.ptp(np.array(rt['v']),axis=0).max()>1e-3:O['r_'+n]=np.array([[np.interp(t,rt['x'],[v[a] for v in rt['v']]) for a in range(3)] for t in ts],np.float32)
    O['q_'+n]=q.astype(np.float16);O['p_'+n]=pv;O['t_'+n]=ts.astype(np.float32)
M=J['rest-pose'] if 'rest-pose' in J else J[want[0]];mp={x:i for i,x in enumerate(M['names'])};par=[]
for b in names:
    i=M['par'][mp[b]]
    while i>=0 and M['names'][i] not in names:i=M['par'][i]
    par.append(names.index(M['names'][i]) if i>=0 else -1)
order=[];left=list(range(len(names)))
while left:
    for i in list(left):
        if par[i]<0 or par[i] in order:order.append(i);left.remove(i)
rq=np.array([M['r'][mp[b]] for b in names]);rp=M['t'][mp['pelvis']]
for c in M['ch']:   # the rest pose is a one-key clip
    b=M['names'][c['n']]
    if b in names and c['p']=='rotation':rq[names.index(b)]=c['v'][0]
    if b=='pelvis' and c['p']=='translation':rp=c['v'][0]
np.savez_compressed('moves.npz',bones=names,par=par,order=order,off=np.array([M['t'][mp[b]] for b in names],np.float32),restq=rq.astype(np.float32),restp=np.array(rp,np.float32),**O);print(len(want),'moves',len(names),'bones',[k for k in O if k.startswith('r_')])
