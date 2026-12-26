# soft glowing things: per-vertex coloured, additive. plus the galaxy and the red storm as big static objects
from fxl import *
import timing
from timing import sm,eo,ei,back,kf,pk,pulse,nse,cl,P_
def gmat(name,k=1.):
    m,n,l=newm(name);a=n.new('ShaderNodeAttribute');a.attribute_name='c';e=n.new('ShaderNodeEmission');e.name='E';l.new(a.outputs['Color'],e.inputs[0]);e.inputs[1].default_value=k;t=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeAddShader');l.new(t.outputs[0],x.inputs[0]);l.new(e.outputs[0],x.inputs[1]);o=n.new('ShaderNodeOutputMaterial');l.new(x.outputs[0],o.inputs[0]);return m
C=lambda h:np.array(rgb(h)[:3])
CY,CB_,WH_,VI_,IN_=C('#00E5FF'),C('#2979FF'),np.array([1.,1.,1.]),C('#7a4dff'),C('#2a35b8');RD,RD2,OR,DR=C('#E63946'),C('#ff2038'),C('#ff8a2a'),C('#8a0f28');GO,GO2=C('#FFB800'),C('#E0A82E')
class GMesh:
    def __init__(s):s.v=[];s.f=[];s.c=[];s.n=0
    def add(s,v,f,c):s.v.append(np.asarray(v,float));s.c.append(np.asarray(c,float));s.f+=[tuple(i+s.n for i in q) for q in f];s.n+=len(v)
    def ribbon(s,Q,w,col,k=1.,up=None,fade=(.0,.0)):   # 3 vertices across: dark, bright, dark
        Q=np.asarray(Q,float);n=len(Q);T=np.gradient(Q,axis=0);up=np.array([0,0,1.]) if up is None else np.asarray(up,float);S=np.cross(T,np.broadcast_to(up,T.shape) if up.ndim==1 else up);S/=np.linalg.norm(S,axis=1)[:,None]+1e-9;w=np.broadcast_to(w,(n,))[:,None];u=np.linspace(0,1,n);k=np.broadcast_to(k,(n,)).copy()
        if fade[0]:k*=np.clip(u/fade[0],0,1)
        if fade[1]:k*=np.clip((1-u)/fade[1],0,1)
        col=np.broadcast_to(col,(n,3));V=np.stack([Q-S*w,Q,Q+S*w],1).reshape(-1,3);c=np.zeros((n,3,3));c[:,1]=col*k[:,None];F=[]
        for i in range(n-1):a=i*3;F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
        s.add(V,F,c.reshape(-1,3))
    def disc(s,c,x,y,R,col,k=1.,n=28,p=3):   # radial falloff
        c=np.asarray(c,float);V=[c];K=[col*k];rs=(.18,.45,.72,1.)[:4];ks=(.62,.24,.07,0.)
        for r_,q in zip(rs,ks):
            for j in range(n):a=2*pi*j/n;V.append(c+(x*math.cos(a)+y*math.sin(a))*R*r_);K.append(col*k*q)
        F=[(0,1+j,1+(j+1)%n) for j in range(n)]
        for i in range(3):
            for j in range(n):a=1+i*n;F.append((a+j,a+n+j,a+n+(j+1)%n,a+(j+1)%n))
        s.add(V,F,K)
    def star(s,c,x,y,R,col,k=1.,rot=0,n=4,inn=.075):
        V=[c];K=[col*k]
        for i in range(2*n):r_=R if i%2==0 else R*inn;a=rot+pi*i/n;V.append(c+(x*math.cos(a)+y*math.sin(a))*r_);K.append(col*k*(.12 if i%2==0 else .75))
        s.add(V,[(0,1+i,1+(i+1)%(2*n)) for i in range(2*n)],K)
    def obj(s,name,m):
        me=D.meshes.new(name);me.from_pydata(np.concatenate(s.v).tolist(),[],s.f);at=me.attributes.new('c','FLOAT_COLOR','POINT');c=np.concatenate(s.c);at.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel());me.materials.append(m);me.update();o=link(D.objects.new(name,me));noinfluence(o);return o
class GDyn(GMesh):
    def __init__(s,name,k=1.):super().__init__();s.m=gmat(name,k);s.me=D.meshes.new(name);s.o=link(D.objects.new(name,s.me));s.me.materials.append(s.m);noinfluence(s.o)
    def flush(s):
        s.me.clear_geometry()
        if s.n:
            s.me.from_pydata(np.concatenate(s.v).tolist(),[],s.f);c=np.concatenate(s.c);at=s.me.attributes.get('c') or s.me.attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype(np.float32).ravel())
        s.me.update();s.o.hide_render=s.n==0;s.v=[];s.f=[];s.c=[];s.n=0
X=GDyn('X',1.15)
# ---------------------------------------------------------------- energy strokes
def arc(c,x,y,R,a0,a1,w,col,k=1.,n=36,core=True,taper=.75,sq=1.):   # crescent cut in the plane x,y
    a=np.linspace(a0,a1,n);u=np.linspace(0,1,n);pr=np.sin(pi*u)**taper*(.35+.65*u);Q=c+np.cos(a)[:,None]*x*R+np.sin(a)[:,None]*y*R*sq;N_=CB[0][:,2];X.ribbon(Q,w*2.6*pr+1e-4,col,.55*k,N_);X.ribbon(Q+N_*.004,w*pr+1e-4,col*1.0,1.5*k,N_)
    if core:X.ribbon(Q+N_*.008,w*.42*pr+1e-4,WH_,2.2*k,N_)
def streak(a,b,w,col,k=1.,core=True):Q=np.linspace(A(a,float),A(b,float),10);u=np.linspace(0,1,10);pr=np.sin(pi*u)**.6;N_=CB[0][:,2];X.ribbon(Q,w*pr+1e-4,col,1.1*k,N_);(X.ribbon(Q+N_*.004,w*.35*pr+1e-4,WH_,2.*k,N_) if core else None)
def shock(c,n,R,w,col,k=1.,nn=64):n=nz(A(n,float));s=nz(np.cross(n,A([.12,.9,.3])));u=np.cross(n,s);a=np.linspace(0,2*pi,nn);X.ribbon(c+(np.cos(a)[:,None]*s+np.sin(a)[:,None]*u)*R,w,col,k,n if abs(n@CB[0][:,2])>.35 else CB[0][:,2])
def glow(p,R,col,k=1.):M=CB[0];X.disc(A(p,float),M[:,0],M[:,1],R,col,k)
def spark(p,s,col,k=1.5,rot=0):M=CB[0];X.star(A(p,float),M[:,0],M[:,1],s,col,k,rot)
def flare(p,s,col,k=1.):M=CB[0];p=A(p,float);X.disc(p,M[:,0],M[:,1],s,col,k*.85);X.star(p,M[:,0],M[:,1],s*1.5,WH_*.7+col*.3,1.5*k,.12,4,.028);X.ribbon(np.linspace(p-M[:,0]*s*2.4,p+M[:,0]*s*2.4,12),s*.035*np.sin(np.linspace(.05,pi-.05,12)),col*.6+.4,1.4*k,M[:,2])
def motes(t,c,n,ext,col,s=.02,up=.4,seed=0,k=1.2):   # drifting light dust
    for i in range(n):
        q=random.Random(seed*977+i);ph=(t*q.uniform(.12,.3)*abs(up)*2+q.random())%1;p=A(c,float)+A([q.uniform(-1,1)*ext[0]+.15*math.sin(t*1.3+i),q.uniform(-1,1)*ext[1],((ph if up>0 else 1-ph)-.5)*2*ext[2]]);d=(CB[1]-p)@CB[0][:,2]
        if d<.5:continue
        spark(p,s*q.uniform(.5,1.5)*min(1,d*.5),col[i%len(col)] if isinstance(col,list) else col,k*math.sin(pi*ph)*(.7+.3*math.sin(t*9+i)),q.random())
HEADS=[]
def clearface(p,r_):
    for h in HEADS:
        v=h-CB[1];d=np.linalg.norm(v);e=p-CB[1];z=e@v/d
        if .2<z<d+.15 and np.linalg.norm(e*(d/z)-v)<.24+r_*d/z*1.3:return False
    return True
def debris(t,seed,n,box,v,k='conc',s=(.05,.2),spin=2.,g=0.):
    for i in range(n):
        q=random.Random(seed*131+i);p=A([q.uniform(*box[0]),q.uniform(*box[1]),q.uniform(*box[2])])+A(v,float)*t*q.uniform(.5,1.4)-A([0,0,g*t*t/2])
        sz=q.uniform(*s);an_=t*spin*q.uniform(.5,1.5)+i
        if np.linalg.norm(p-CB[1])>.8 and p[2]>.02 and clearface(p,sz):chunk(p,sz,an_,k)
def sparks(c,n,t0,t,col,d=(0,0,1),sp=.7,v=(2,7),life=.5,seed=1,g=6.,w=.012):
    s=t-t0
    if 0<=s<life:
        for i,p,ve,a,z in spray(seed,n,c,s,d,sp,v[0],v[1],g):
            L_=nz(ve)*(.05+.030*np.linalg.norm(ve));streak(p-L_,p+L_*.3,w*(1-s/life)*(.6+z),col if i%3 else WH_,1.4*(1-s/life),False)
