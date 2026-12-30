# body2.py: how a body takes a blow, and how feet carry it.
# ---------------------------------------------------------------- the blow travels: hit spot, spine, head, arms
JOLT=[]   # (who, time, spine(bend,side,twist), head(hp,hy,hr), arms(HL,HR), hip, wobble speed, how fast it dies)
def jl(w,t0,sp=(0,0,0),hd=(0,0,0),HL=(0,0,0),HR=(0,0,0),hip=(0,0,0),w_=8.,d=4.6):JOLT.append((w,t0,sp,hd,A(HL,float),A(HR,float),A(hip,float),w_,d))
def _ring(a,w,d):return 0. if a<=0 else (1-math.exp(-a*52))*math.exp(-a*d)*math.cos(a*w)
def jolt(nm,t,p):
    for w,t0,sp,hd,HL,HR,hip,w_,d in JOLT:
        if w!=nm or not t0<t<t0+1.4:continue
        a=t-t0;p=dict(p);h0=_ring(a,w_,d);s0=_ring(a-1.4/60,w_,d);n0=_ring(a-3.4/60,w_*1.15,d*.85);m0=_ring(a-5./60,w_*.9,d*.8)
        p['hip']=A(p['hip'],float)+hip*h0
        for k,v in zip(('bend','side','twist'),sp):p[k]=p[k]+v*s0
        for k,v in zip(('hp','hy','hr'),hd):p[k]=p[k]+v*n0
        p['HL']=A(p['HL'],float)+HL*m0;p['HR']=A(p['HR'],float)+HR*m0
    return p
# ---------------------------------------------------------------- feet that step by themselves: the body goes somewhere, the feet have to keep up
_WK={}
def _raw(nm,t):
    S=newS(t);[f for a,f in SHOTS if t>=a-1e-7][-1](t,S);p=S[nm]
    if p is None or not p.get('auto'):return None
    return jolt(nm,t,alive(nm,t,p,S['live'].get(nm,())))
def _walk(nm,k):
    a=([0.]+list(CUTS))[k];b=(list(CUTS)+[DUR])[k];n=max(2,int(round((b-a)*60))+1);N={L:np.full((n,3),np.nan) for L in'LR'}
    for i in range(n):
        p=_raw(nm,min(b-1e-4,a+i/60+1e-5))
        if p is None:continue
        G=rig.body(CFG[nm],dict(p));R,T=p['xf']
        for L in'LR':N[L][i]=R@G[L]['sole']+T
    P={L:N[L].copy() for L in'LR'};U={L:np.zeros(n) for L in'LR'};st={L:None for L in'LR'}   # st: planted point, or a running step (from, to, start, frames)
    for i in range(n):
        for L in'LR':
            q=N[L][i];o='R' if L=='L' else 'L'
            if np.isnan(q[0]):st[L]=None;continue
            if q[2]>.07:st[L]=None;P[L][i]=q;continue   # in the air: the pose decides
            if st[L] is None:st[L]=('p',q*A([1,1,0]))
            if st[L][0]=='p':
                e=np.linalg.norm((q-st[L][1])[:2]);j=min(n-1,i+3);v=np.linalg.norm((N[L][j]-q)[:2]) if not np.isnan(N[L][j][0]) else 0.;busy=st[o] is not None and st[o][0]=='s'
                if (e>(.15 if v>.02 else .07) and not busy) or e>.42:
                    m=int(np.clip(round(12-e*11),5,11));j=min(n-1,i+m);tg=N[L][j] if not np.isnan(N[L][j][0]) else q;j2=min(n-1,i+m+4);t2=N[L][j2] if not np.isnan(N[L][j2][0]) else tg;tg=tg*.5+t2*.5
                    st[L]=('s',st[L][1],tg*A([1,1,0]),i,m)
            if st[L][0]=='s':
                _,A0,B0,i0,m=st[L];u=(i-i0)/m
                if u>=1:st[L]=('p',B0);P[L][i]=B0
                else:l=np.linalg.norm(B0-A0);e=u*u*(3-2*u);P[L][i]=A0+(B0-A0)*e+A([0,0,min(.17,.045+.26*l)*math.sin(pi*u)]);U[L][i]=u
            else:P[L][i]=st[L][1]
    return a,P,U
def autofeet(nm,t,p,S):
    if not p.get('auto'):return p
    k=sum(t>=c-1e-6 for c in CUTS)
    if (nm,k) not in _WK:_WK[nm,k]=None;_WK[nm,k]=_walk(nm,k)
    if _WK[nm,k] is None:return p
    a,P,U=_WK[nm,k];x=(t-a)*60;i=int(max(0,min(len(U['L'])-2,math.floor(x))));f=min(1.,max(0.,x-i));Rm,T=p['xf'];p=dict(p)
    for L in'LR':
        g=P[L][i]*(1-f)+P[L][i+1]*f
        if np.isnan(g[0]):continue
        u=U[L][i]*(1-f)+U[L][i+1]*f if U[L][i+1]>=U[L][i] else U[L][i]
        if g[2]<.07 or u>0:
            if u>0:p['fp'+L]=.75*(1-u)**1.5*min(1,u*5)-.22*u*(1-u)*4*(u>.5)
            for _ in range(2):G=rig.body(CFG[nm],dict(p));p['F'+L]=A(p['F'+L],float)+G['RT'].T@(Rm.T@(g-T)-G[L]['sole'])
    G=rig.body(CFG[nm],dict(p));c=CFG[nm];dz=0.   # legs never stretch: the hips sink instead
    for L in'LR':
        l=np.linalg.norm(G[L]['an']-G[L]['hj']);m=(c['th']+c['sh'])*.985
        if l>m:v=G[L]['hj']-G[L]['an'];h=math.hypot(v[0],v[1]);dz=max(dz,v[2]-math.sqrt(max(.04,m*m-h*h)))
    if dz>0:p['hip']=A(p['hip'],float)-A([0,0,min(.30,dz)])
    return p
def go(p):p=dict(p);p['auto']=True;return p
# ---------------------------------------------------------------- cameras
def fly(t,K):   # keys: (time, position, look, fov, roll[, ease])
    v=kf(t,[(k[0],np.r_[A(k[1],float),A(k[2],float),k[3],k[4]],*k[5:]) for k in K]);return v[:3],v[3:6],float(v[6]),float(v[7])
def shoot(S,t,K):a,b,f,r=fly(t,K);S['cam']=(a,b,f);S['roll']=r
def orbit(c,r,az,z):return A([c[0]+r*math.sin(az),c[1]-r*math.cos(az),z])
def fallen(v0,t,g=9.8):return v0*t-.5*g*t*t
DARK=dict(keyc=lin('#8fa3c4')*.62,shade='#4a5a7c',rimc='#f2f7ff',rimk=1.25,rim2c='#9fb6d8',rim2k=.8,fog=(5,26,.55),foglo='#5a6f90',foghi='#31415f')
def shaft(p0,p1,w0,w1,col,a):   # a beam of light, always facing the lens
    p0,p1=A(p0,float),A(p1,float);T=nz(p1-p0);N=nz(np.cross(T,view((p0+p1)/2)));C.F.put(A([p0-N*w0,p0+N*w0,p1+N*w1,p1-N*w1]),np.r_[lin(col)*a,1.],[(0,1,2),(0,2,3)],1)

# ---------------------------------------------------------------- the operator: nobody important leaves the picture. S['keep']='KV' (or {'K':('hc','hip')}) pulls the camera back and sideways just enough
def _need(S):
    pos,look,fov=S['cam'];cm=camera(pos,look,fov,S['roll']);R=cm['R'];hy=math.tan(cm['fov']/2)*S.get('fill',.90);hx=hy*9/16;Q=[]
    for nm in S['keep']:
        if S[nm] is None:continue
        b=wb(nm,S[nm]);ks=S['keep'][nm] if isinstance(S['keep'],dict) else ('hc','hip')
        for k in ks:q=b[k] if k in('hc','hip','ch') else b[k[0]][k[1:]];d=R.T@(q-cm['pos']);Q.append((d[0],d[1],-d[2],.17 if k=='hc' else .13))
    if not Q:return np.zeros(3)
    a=max(Q,key=lambda q:(q[0]+q[3])/hx-q[2]);c=max(Q,key=lambda q:(-q[0]+q[3])/hx-q[2]);s=((a[0]+a[3])+(c[0]-c[3])-hx*(a[2]-c[2]))/2;bk=(a[0]+a[3]-s)/hx-a[2]
    e1=(a[0]+a[3])/hx-a[2];e2=(-c[0]+c[3])/hx-c[2]   # overshoot on each side without any help
    if bk<=0:s=e1*hx if e1>0 else -e2*hx if e2>0 else 0.;bk=0.
    top=max(q[1]+q[3]*1.1-(q[2]+bk)*hy for q in Q);bot=max(-q[1]+q[3]-(q[2]+bk)*hy for q in Q);u=max(0,top)-max(0,min(bot,.3)) if top>0 else -max(0,min(bot,.3))
    return R[:,0]*s+R[:,2]*bk+R[:,1]*u
def operate(t,S,fn,a,b):
    if not S.get('keep'):return
    D=[]
    for d in(-.075,-.05,-.025,0,.025,.05,.075):
        q=min(max(t+d,a),b-1e-4)
        if d==0:Z=S
        else:Z=newS(q);fn(q,Z)
        D.append(_need(Z) if Z.get('keep') else np.zeros(3))
    v=sum(w*x for w,x in zip((.06,.12,.2,.24,.2,.12,.06),D));p,l,f=S['cam'];p=A(p,float)+v
    if p[2]<.10 and S['zone']!='S':p[2]=.10
    S['cam']=(p,A(l,float)+v,f)
