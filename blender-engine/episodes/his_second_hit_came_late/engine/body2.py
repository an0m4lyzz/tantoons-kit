# body2.py: how a body takes a blow, and how feet carry it.
# ---------------------------------------------------------------- the blow travels: hit spot, spine, head, arms
JOLT=[]   # (who, time, spine(bend,side,twist), head(hp,hy,hr), arms(HL,HR), hip, wobble speed, how fast it dies)
def jl(w,t0,sp=(0,0,0),hd=(0,0,0),HL=(0,0,0),HR=(0,0,0),hip=(0,0,0),w_=8.,d=4.6):JOLT.append((w,t0,sp,hd,A(HL,float),A(HR,float),A(hip,float),w_,d))
def _ring(a,w,d):   # one push and one long way back. A body has weight: it never swings to and fro like a spring
    return 0. if a<=0 else (1-math.exp(-a*60))*(1+a*d)*math.exp(-a*d)*max(0.,1-(a/1.35)**4)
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
    a=([0.]+list(CUTS))[k];b=(list(CUTS)+[DUR])[k];n=max(2,int(round((b-a)*60))+1);N={L:np.full((n,3),np.nan) for L in'LR'};BT=np.zeros((n,3));SK=np.zeros(n)
    for i in range(n):
        p=_raw(nm,min(b-1e-4,a+i/60+1e-5))
        if p is None:continue
        G=rig.body(CFG[nm],dict(p));R,T=p['xf'];BT[i]=T;SK[i]=p.get('skid',0.)
        for L in'LR':N[L][i]=R@G[L]['sole']+T
    P={L:N[L].copy() for L in'LR'};U={L:np.zeros(n) for L in'LR'};st={L:None for L in'LR'}   # st: planted point, or a running step (from, to, start, frames)
    for i in range(n):
        for L in'LR':
            q=N[L][i];o='R' if L=='L' else 'L'
            if SK[i]>0 and i>0 and st[L] is not None:   # shoved: the soles slide along with the body
                dv=(BT[i]-BT[i-1])*SK[i]*A([1,1,0]);st[L]=('p',st[L][1]+dv) if st[L][0]=='p' else ('s',st[L][1]+dv,st[L][2]+dv,*st[L][3:])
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
    c=CFG[nm];m=(c['th']+c['sh'])*.985;G=rig.body(c,dict(p))   # a leg that is too short for the lunge: the heel comes up first, then the toes are dragged along. The hips stay where the punch needs them, they never drop or jump
    for L in'LR':
        l=np.linalg.norm(G[L]['an']-G[L]['hj'])
        if l>m*.97:
            k=float(p.get('fp'+L) or 0.);x=(l-m*.97)*5.
            if k<.85:s0=G[L]['sole'];p['fp'+L]=k+(.85-k)*(1-math.exp(-x/(.85-k)));G=rig.body(c,dict(p));p['F'+L]=A(p['F'+L],float)+(s0-G[L]['sole'])*A([1.,1.,0]) if 0 else p['F'+L]
    for it in range(4):
        G=rig.body(c,dict(p));bad=0
        for L in'LR':
            v=G[L]['an']-G[L]['hj'];l=np.linalg.norm(v)
            if l<=m:continue
            bad=1;h=math.hypot(v[0],v[1]);r=math.sqrt(max(.0,m*m-v[2]*v[2]))
            if h>.05 and r<h:p['F'+L]=A(p['F'+L],float)-G['RT'].T@A([v[0]*(1-r/h),v[1]*(1-r/h),0.])
            l2=math.hypot(min(h,r),v[2])
            if l2>m:p['F'+L]=A(p['F'+L],float)+G['RT'].T@A([0,0,l2-m])
        if not bad:break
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
# ---------------------------------------------------------------- flow: a body never stops at a key unless it is told to
# Every number runs through its keys on one smooth curve (monotone cubic). It only rests where its direction turns round, so the hips, the chest and the hands all rest at different moments.
# key letters:  none  pass through     'o'  arrive softly and rest     'i'  strike: fastest at the key, then a short give     'h'  hold still here on purpose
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
def walk(nm,p,t,ph,x0,y0,yaw,Ls,sw=1.,first='L',**k):   # ph: how many steps he has taken (a number that grows). The body is at x0+ph*Ls along his forward direction
    n=math.floor(ph);u=ph-n;f=A([math.sin(yaw),-math.cos(yaw),0]);l=A([math.cos(yaw),math.sin(yaw),0]);B=A([x0,y0,0])+f*(ph*Ls);e=u*u*(3-2*u);st='L' if (n%2==0)==(first=='L') else 'R'
    pos=lambda j,L:A([x0,y0,0])+f*((j+.5)*Ls)+l*(.085 if L=='L' else -.085);sf=pos(n,st);o='R' if st=='L' else 'L';wf=pos(n-1,o)*(1-e)+pos(n+1,o)*e+A([0,0,.085*math.sin(pi*u)**1.2])
    sg=1 if st=='L' else -1;c_=math.cos(pi*u);q=dict(p);q['hip']=A(p['hip'],float)+A([sg*.045*math.sin(pi*u),0,-.030*c_*c_-.015])
    q['hroll']=p['hroll']+sg*.075*math.sin(pi*u)*sw;q['hyaw']=p['hyaw']-sg*.17*c_*sw;q['twist']=p['twist']+sg*.34*c_*sw;q['side']=p['side']-sg*.05*math.sin(pi*u)*sw;q['hy']=p['hy']-sg*.10*c_*sw
    for L,s in(('L',1),('R',-1)):
        if 'arm'+L not in k.get('off',''):q['H'+L]=A(p['H'+L],float)+A([0,s*sg*.15*c_*sw,.03*abs(c_)*sw])
    hs=max(0.,1-u*5);to=max(0.,(u-.62)/.38);fs=-.34*hs+.42*to;fw=.62*max(0.,1-u*2.6)-.34*max(0.,(u-.7)/.3)   # heel first, roll, push off the toe
    q=put_(q,t,B,yaw,k);return feetat(nm,q,sf if st=='L' else wf,wf if st=='L' else sf,fs if st=='L' else fw,fw if st=='L' else fs)
def put_(q,t,B,yaw,k):return fig(q,t,(B[0],B[1],0.),yaw,wind=k.get('wind',(.05,.05,.02)),flo=k.get('flo',0.))
