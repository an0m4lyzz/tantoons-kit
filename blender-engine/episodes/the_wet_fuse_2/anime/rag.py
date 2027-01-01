# rag.py: a limp body that really falls. 15 weights joined by bones, gravity 9.81, a floor with friction and very little bounce. The result is turned back into a pose of the rig for every 1/240 s.
import math,numpy as np
from scipy.optimize import least_squares
A=lambda v:np.array(v,float)
nz=lambda v:v/(np.linalg.norm(v)+1e-12)
N=['p','jL','jR','c','sL','sR','h','eL','eR','hL','hR','kL','kR','aL','aR'];I={n:i for i,n in enumerate(N)}
M=A([12,5,5,10,5,5,5,2.,2.,1.3,1.3,4,4,3.,3.]);RAD=A([.115,.105,.105,.115,.095,.095,.105,.052,.052,.05,.05,.065,.065,.07,.07])
CURL=dict(hL=('c',.75,.84,-.16,.9),hR=('c',-1.25,.62,-.24,.75),eL=('c',1.2,.40,-.22,.7),eR=('c',-1.45,.20,-.30,.7),kL=('p',.62,.92,-.16,1.),kR=('p',-.62,.66,-.44,.8),aL=('p',.7,1.36,-.60,.9),aR=('p',-.7,.98,-1.05,.75),h=('c',0.,.20,.34,1.))   # part: measured from, sideways (shoulder widths), forward, up (arm lengths), strength. Left and right are never the same
def points(G):   # joints of a posed body (world) -> weights
    return A([G['hip'],G['L']['hj'],G['R']['hj'],G['ch'],G['L']['sh'],G['R']['sh'],G['hc'],G['L']['el'],G['R']['el'],G['L']['h'],G['R']['h'],G['L']['kn'],G['R']['kn'],G['L']['an'],G['R']['an']])
def simulate(P0,V0,c,T,dt=1/960,out=240,mu=.75,rest=.27,g=9.81,drag=.25,floor=0.,push=(),solid=0.,brake=(),tone=0.,curl=None,wall=None):
    d=lambda a,b:np.linalg.norm(P0[I[a]]-P0[I[b]]);S=[]   # (i, j, min, max, stiffness)
    def st(a,b,lo=1.,hi=1.,k=1.,L=None):l=d(a,b) if L is None else L;S.append((I[a],I[b],l*lo,l*hi,k))
    for a,b in(('p','jL'),('p','jR'),('jL','jR'),('c','sL'),('c','sR'),('sL','sR'),('c','h')):st(a,b)
    to=c['torso'];st('p','c',.90,1.0,1.,to)
    for s in'LR':
        o='R' if s=='L' else 'L';w=math.hypot(to,c['shx']-c['hx']);st('j'+s,'s'+s,.80,1.06,.6,w);st('j'+s,'s'+o,.86,1.05,.6,math.hypot(to,c['shx']+c['hx']));st('h','s'+s,.80,1.14,.5,math.hypot(c['neck']+c['head']*.9,c['shx']))
        st('s'+s,'e'+s,L=c['ua']);st('e'+s,'h'+s,L=c['fa']);st('j'+s,'k'+s,L=c['th']);st('k'+s,'a'+s,L=c['sh']);st('s'+s,'h'+s,.42,.995,1.,c['ua']+c['fa']);st('j'+s,'a'+s,.40,.99,1.,c['th']+c['sh']);st('k'+s,'c',.55,9.,.5,to+.1)
    st('kL','kR',.9,9.,.6,.13);st('aL','aR',.9,9.,.6,.12);st('h','p',.80,9.,.6,to+c['neck'])
    X=P0.copy();V=V0.copy();W=1/M;res=[];n=int(round(T/dt));ev=int(round(1/dt/out));hits=[]
    fl=A([.0]*len(N))
    ns=240
    for q in range(-ns,n+1):   # first let the joints settle without any speed, then let go
        if q==0:V=V0.copy()
        if q<0:V=np.zeros_like(X)
        if q>=0 and q%ev==0:res.append((X.copy(),V.copy()))
        for tb,fx_,fz_ in brake:
            if abs(q*dt-tb)<dt*.5:kk=A([.75,.8,.8,fx_,fx_,fx_,fx_,fx_,fx_,fx_,fx_,.95,.95,1.,1.]);V=V*kk[:,None];V[:,2]=V[:,2]*.35+fz_*A([1.,1.1,1.1,.2,.2,.2,.2,.2,.2,.2,.2,1.2,1.2,1.3,1.3])   # the bench stops the shoulders, the legs go on over the top
        a=np.zeros_like(X);a[:,2]=-g*(q>=0);k=np.ones(len(N))*drag;k[[I['hL'],I['hR'],I['eL'],I['eR']]]=drag*2.6;a-=V*np.linalg.norm(V,axis=1)[:,None]*k[:,None]*.35
        if tone and q>=0:   # a living body is not a wet rag: weak muscles pull it into a loose curl round the blow. tone = how fast (8 = shocked, 14 = awake)
            Zt=nz(X[3]-X[0]);Xt=nz(X[4]-X[5]);Xt=nz(Xt-Zt*(Xt@Zt));Ft=-nz(np.cross(Zt,Xt))
            for n_,(b_,x_,f_,z_,w_) in (curl or CURL).items():
                i_,b_=I[n_],I[b_];tg=X[b_]+Xt*x_*c['shx']+Ft*f_*(c['ua']+c['fa'])+Zt*z_*(c['ua']+c['fa']);w=tone*w_;ac=w*w*(tg-X[i_])-1.3*w*(V[i_]-V[b_]);l_=np.linalg.norm(ac);ac=ac*min(1.,90./(l_+1e-9));a[i_]+=ac;a[b_]-=ac*M[i_]/M[b_]   # what pulls the hand also pulls the chest
        for t0,t1,i_,f in push:
            if t0<=q*dt<t1:a[I[i_]]+=A(f)
        V=V+a*dt;Y=X+V*dt
        for it in range(9):
            for i,j,lo,hi,s in S:
                v=Y[j]-Y[i];l=math.sqrt(v@v)+1e-12;e=l-hi if l>hi else l-lo if l<lo else 0.
                if e:u=v*(e/l*s/(W[i]+W[j]));Y[i]+=u*W[i];Y[j]-=u*W[j]
            Xp=nz(Y[1]-Y[2]);Zp=nz(Y[3]-Y[0]);F=-nz(np.cross(Zp,Xp))   # the way the hips look
            Xc=nz(Y[4]-Y[5]);Fc=-nz(np.cross(Zp,Xc))
            for s in(0,1):   # knees bend forwards, elbows backwards
                m=(Y[1+s]+Y[13+s])/2;b=(Y[11+s]-m)@F
                if b<.03:Y[11+s]+=F*(.03-b)*.5;Y[13+s]-=F*(.03-b)*.2
                m=(Y[4+s]+Y[9+s])/2;b=(Y[7+s]-m)@Fc
                if b>-.01:Y[7+s]-=Fc*(b+.01)*.25
                d_=Y[11+s]-Y[1+s];b=d_@F;m_=-.50*np.linalg.norm(d_)   # a thigh goes back about 30 degrees, no further
                if b<m_:Y[11+s]+=F*(m_-b)*.6;Y[13+s]+=F*(m_-b)*.4;Y[0]-=F*(m_-b)*.12
            for i_,mr in((9,.20),(10,.20),(7,.19),(8,.19)):   # arms stay outside the own chest
                d_=Y[i_]-Y[0];k_=d_@Zp;l_=np.linalg.norm(Y[3]-Y[0])
                if -.05<k_<l_+.05:
                    r_=d_-Zp*k_;q_=np.linalg.norm(r_)
                    if q_<mr:Y[i_]+=(r_/q_ if q_>.02 else F)*(mr-q_)*.7
            if wall is not None:
                w_=wall[0]+RAD-Y[:,0];u=(w_>0)&(Y[:,2]<9)
                if u.any():Y[u,0]+=w_[u]
            z=floor+RAD-Y[:,2];u=(z>0)&(q*dt>=solid)
            if u.any():
                dxy=(Y-X)[u][:,:2];l=np.linalg.norm(dxy,axis=1)+1e-12;Y[u,2]+=z[u];r=np.minimum(1.,mu*(z[u]+2e-5)/l*(3. if it==0 else 1.));Y[np.flatnonzero(u)[:,None],[0,1]]-=dxy*r[:,None]
        Vn=(Y-X)/dt;t_=(floor+RAD+1e-4>=Y[:,2])&(q*dt>=solid)
        for i in np.flatnonzero(t_):
            if V[i,2]<-.6:Vn[i,2]=max(Vn[i,2],-rest*V[i,2]*(1. if i<7 else .4))
            else:Vn[i,2]=max(0.,min(Vn[i,2],.4))
            Vn[i,:2]*=math.exp(-dt*9.)
        if wall is not None:
            for i in np.flatnonzero(wall[0]+RAD+1e-4>=Y[:,0]):Vn[i,0]=max(Vn[i,0],-wall[1]*V[i,0]);Vn[i,1:]*=math.exp(-dt*wall[2])
        X,V=Y,Vn
    return res
class Limp:   # pose(tau): the rig pose at that physical second
    def __init__(s,rig,c,base,P0,V0,T,**k):
        s.rig,s.c,s.base=rig,c,base;s.R=simulate(P0,V0,c,T,**k);s.x=A([.1,0.,0.,0.,0.,0.]);s.K={}
        for i in range(len(s.R)):s.K[i]=s.fit(s.R[i][0])
    def fit(s,X):
        c=s.c;Xp=nz(X[1]-X[2]);Zp=nz(X[3]-X[0]);Zp=nz(Zp);Y=nz(np.cross(Zp,Xp));Z=np.cross(Xp,Y);R=np.stack([Xp,Y,Z],1);p=dict(s.base);p.update(yaw=0.,tilt=0.,roll=0.,cen=0.,root=A([0,0,0]),hip=A([0,0,-c['hipz']]),hyaw=0.,hroll=0.,hpit=0.,sq=float(np.clip(np.linalg.norm(X[3]-X[0])/c['torso'],.9,1.02)));L=lambda i:R.T@(X[i]-X[0]);T=[L(3),L(4),L(5),L(6)]
        def set_(x):p.update(bend=x[0],twist=x[1],side=x[2],hp=x[3],hy=x[4],hr=x[5])
        def f(x):set_(x);G=s.rig.body(c,p);return np.r_[(G['ch']-T[0])*2,(G['L']['sh']-T[1])*2,(G['R']['sh']-T[2])*2,G['hc']-T[3],(x-s.x)*.012,x[3:]*.01]
        for k in'LR':p['w'+k]=None;p['H'+k]=A([.2 if k=='L' else -.2,-.1,-.4]);p['F'+k]=A([0,0,-.9])
        s.x=least_squares(f,s.x,max_nfev=12).x;set_(s.x);G=s.rig.body(c,p);CM=G['CM']
        for j,k in enumerate('LR'):
            sh,el,h=L(4+j),L(7+j),L(9+j);p['w'+k]=h;v=el-(sh+h)/2;ax=nz(h-sh);v=v-ax*(v@ax);p['e'+k]=nz(CM.T@v) if np.linalg.norm(v)>.02 else A([1. if j==0 else -1.,.6,-.2]);p['f'+k]=None;p['n'+k]=None;p['k'+k]=(.9,1.15,1.4,1.6)   # shocked hands open
            hj,kn,an=L(1+j),L(11+j),L(13+j);ax=nz(an-hj);v=kn-(hj+an)/2;v=v-ax*(v@ax);p['kn'+k]=nz(v) if np.linalg.norm(v)>.02 else A([0,-1.,0])
            sh_=nz(an-kn);fw=p['kn'+k]-sh_*(p['kn'+k]@sh_);fw=nz(fw) if np.linalg.norm(fw)>.15 else nz(A([0,0,1.])-sh_*sh_[2]);toe=nz(sh_*.75+fw*.80);zf=nz(-sh_*.80+fw*.75);yf=-toe;zf=nz(zf-yf*(zf@yf));xf=np.cross(yf,zf);p['FM'+k]=np.stack([xf,yf,zf],1);p['F'+k]=an-A([0,0,.085*c['fs']]);p['fy'+k]=0.;p['fp'+k]=0.
        return R,X[0].copy(),p
    def pose(s,tau):
        x=max(0.,min(len(s.R)-1.001,tau*240));i=int(x);u=x-i;R0,T0,p=s.K[i];R1,T1,q=s.K[i+1];o=dict(p)
        for k in p:
            a,b=p[k],q[k]
            if isinstance(a,np.ndarray) and isinstance(b,np.ndarray) and a.shape==b.shape:
                v=a*(1-u)+b*u;o[k]=v if v.ndim==1 else ortho(v)
            elif isinstance(a,(float,np.floating)) and isinstance(b,(float,np.floating)):o[k]=float(a*(1-u)+b*u)
        o['xf']=(ortho(R0*(1-u)+R1*u),T0*(1-u)+T1*u);return o
def ortho(M):u,_,v=np.linalg.svd(M);return u@v
