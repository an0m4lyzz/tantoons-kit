# smooth body movement, copied from kit/motion/flow.py (runs inside show's names)
def _pch(t,T,X,E):
    n=len(T)
    if t<=T[0]:return X[0]
    if t>=T[-1]:return X[-1]
    i=max(j for j in range(n) if T[j]<=t);h=T[i+1]-T[i];u=(t-T[i])/h;D=lambda j:(X[j+1]-X[j])/(T[j+1]-T[j])
    def tan(j,side):   # side -1: arriving at j, +1: leaving j
        e=E[j]
        if e=='i':return D(j-1)*2.4 if side<0 and j>0 else (D(j)*.35 if j<n-1 else D(j-1)*0.)
        if e in('o','h') :return X[j]*0.
        if j==0:return D(0)*.8
        if j==n-1:return D(j-1)*.45
        a,b=D(j-1),D(j);ha,hb=T[j]-T[j-1],T[j+1]-T[j];w1,w2=2*hb+ha,hb+2*ha;s=a*b>1e-12
        return np.where(s,(w1+w2)/(w1/np.where(s,a,1.)+w2/np.where(s,b,1.)),0.)
    a,b=tan(i,1)*h,tan(i+1,-1)*h
    if E[i+1]=='i':a=np.minimum(np.abs(a),np.abs(D(i)*h)*.7)*np.sign(D(i))   # the strike starts slowly and ends fast
    return (2*u**3-3*u*u+1)*X[i]+(u**3-2*u*u+u)*a+(3*u*u-2*u**3)*X[i+1]+(u**3-u*u)*b
def glide(t,K):return _pch(t,[k[0] for k in K],[A(k[1],float) for k in K],[k[2] if len(k)>2 else '' for k in K])
def flow0(t,K):
    if t<=K[0][0]:return dict(K[0][1])
    if t>=K[-1][0]:o=dict(K[-1][1]);i=len(K)-1
    else:i=max(j for j in range(len(K)) if K[j][0]<=t);u=(t-K[i][0])/(K[i+1][0]-K[i][0]);o=mixp(K[i][1],K[i+1][1],u*u*(3-2*u))
    if t<K[-1][0]:
        lo_,hi_=max(0,i-1),min(len(K),i+3);Q=K[lo_:hi_];T=[k[0] for k in Q];E=[k[2] if len(k)>2 else '' for k in Q]
        if lo_>0 and E[0]=='':pass
        nm=[c for c in o if all(isinstance(k[1].get(c),(float,np.ndarray)) for k in Q)];sh=[np.size(Q[0][1][c]) for c in nm]
        X=[np.concatenate([np.ravel(k[1][c]) for c in nm]).astype(float) for k in Q];y=_pch(t,T,X,E);p=0
        for c,n in zip(nm,sh):o[c]=float(y[p]) if n==1 and isinstance(Q[0][1][c],float) else y[p:p+n].copy();p+=n
    for j in range(max(1,i-1),min(len(K),i+2)):   # the give after a strike
        if len(K[j])>2 and K[j][2]=='i':
            dt=t-K[j][0]
            if 0<=dt<.34:
                g=min(16.,3.4/(K[j][0]-K[j-1][0]))*dt*math.exp(-dt*15)   # the fist goes on through him a little, once
                for f in('HL','HR','bend','twist','side','hy','hp','hr'):o[f]=o[f]+(K[j][1][f]-K[j-1][1][f])*g
    for j in range(max(1,i),min(len(K),i+2)):   # a strike starts in the floor: hips first, then the chest, then the shoulder. The fist is the last to know
        if len(K[j])>2 and K[j][2]=='i' and K[j-1][0]<=t<K[j][0] and K[j][0]-K[j-1][0]<.40:
            T0,T1=K[j-1][0],K[j][0];u=(t-T0)/(T1-T0);a_,b_=K[j-1][1],K[j][1]
            for ch,w_ in((('hip','hyaw','hroll','hpit','fpL','fpR'),min(1.,u/.55)),(('twist','bend','side'),min(1.,max(0.,(u-.12)/.66))),(('HL','HR','fL','fR','nL','nR'),max(0.,(u-.30)/.70)**1.35)):
                w_=w_*w_*(3-2*w_) if ch[0]!='HL' else w_
                for c in ch:
                    if isinstance(a_.get(c),(float,int,np.ndarray)) and isinstance(b_.get(c),(float,int,np.ndarray)):o[c]=a_[c]*(1-w_)+b_[c]*w_
    return o
_LG=((('bend','twist','side'),1.4),(('HL','HR','fL','fR'),2.8),(('hy','hp','hr'),2.2))
def flow(t,K):   # the hips lead, the chest answers, hands and head follow. The delay is gone at the moment of a strike
    o=flow0(t,K);w=1.
    for k in K:
        if len(k)>2 and k[2]=='i':
            d=k[0]-t
            if 0<=d<.13:w=min(w,d/.13)
            elif -.16<d<0:w=min(w,sm(-d,.05,.16))
    if w<=0 or t-K[0][0]<1e-6:return o
    w*=sm(t,K[0][0],K[0][0]+.12)
    for ch,f in _LG:
        q=flow0(max(K[0][0],t-w*f/60),K)
        for c in ch:
            if c in o and o[c] is not None and q.get(c) is not None:o[c]=q[c]
    return o
# ---------------------------------------------------------------- a real walk: one foot stands on one spot while the body goes over it
def feetat(nm,p,gl,gr,rl=0.,rr=0.):   # both soles on given points of the world. rl, rr: foot pitch
    p=dict(p);R,T=p['xf'];p['fpL'],p['fpR']=float(rl),float(rr)
    for _ in range(2):
        G=rig.body(CFG[nm],dict(p))
        for L,g in(('L',gl),('R',gr)):p['F'+L]=A(p['F'+L],float)+G['RT'].T@(R.T@(A(g,float)-T)-G[L]['sole'])
    G=rig.body(CFG[nm],dict(p));c=CFG[nm];dz=0.
    for L in'LR':
        l=np.linalg.norm(G[L]['an']-G[L]['hj']);m=(c['th']+c['sh'])*.985
        if l>m:v=G[L]['hj']-G[L]['an'];h=math.hypot(v[0],v[1]);dz=max(dz,v[2]-math.sqrt(max(.04,m*m-h*h)))
    p['hip']=A(p['hip'],float)-A([0,0,min(.25,dz)]);return p
def walk(nm,p,t,ph,x0,y0,yaw,Ls,sw=1.,first='L',wd=.085,**k):   # ph: how many steps he has taken (a number that grows). The body is at x0+ph*Ls along his forward direction
    n=math.floor(ph);u=ph-n;f=A([math.sin(yaw),-math.cos(yaw),0]);l=A([math.cos(yaw),math.sin(yaw),0]);B=A([x0,y0,0])+f*(ph*Ls);e=u*u*(3-2*u);st='L' if (n%2==0)==(first=='L') else 'R'
    pos=lambda j,L:A([x0,y0,0])+f*((j+.5)*Ls)+l*(wd if L=='L' else -wd);sf=pos(n,st);o='R' if st=='L' else 'L';wf=pos(n-1,o)*(1-e)+pos(n+1,o)*e+A([0,0,.085*math.sin(pi*u)**1.2])
    sg=1 if st=='L' else -1;c_=math.cos(pi*u);q=dict(p);q['hip']=A(p['hip'],float)+A([sg*.045*math.sin(pi*u),0,-.030*c_*c_-.015])
    q['hroll']=p['hroll']+sg*.075*math.sin(pi*u)*sw;q['hyaw']=p['hyaw']-sg*.17*c_*sw;q['twist']=p['twist']+sg*.34*c_*sw;q['side']=p['side']-sg*.05*math.sin(pi*u)*sw;q['hy']=p['hy']-sg*.10*c_*sw
    for L,s in(('L',1),('R',-1)):
        if 'arm'+L not in k.get('off',''):q['H'+L]=A(p['H'+L],float)+A([0,s*sg*.15*c_*sw,.03*abs(c_)*sw])
    hs=max(0.,1-u*5);to=max(0.,(u-.62)/.38);fs=-.34*hs+.42*to;fw=.62*max(0.,1-u*2.6)-.34*max(0.,(u-.7)/.3)   # heel first, roll, push off the toe
    q=put_(q,t,B,yaw,k);return feetat(nm,q,sf if st=='L' else wf,wf if st=='L' else sf,fs if st=='L' else fw,fw if st=='L' else fs)
def put_(q,t,B,yaw,k):return fig(q,t,(B[0],B[1],0.),yaw,k.get('wind',(.0,.0,.0)))
