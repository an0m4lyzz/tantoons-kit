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
    def star(s,c,x,y,R,col,k=1.,rot=0,n=4,inn=.16):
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
# ---------------------------------------------------------------- the galaxy, radius 1 in its own XY plane, cut in two along x=0
def build_galaxy():
    q=np.random.RandomState(7);H=[GMesh(),GMesh()]
    def put(fn,xm):fn(H[0 if xm<0 else 1])
    def rib(Q,w,col,k):   # chop long ribbons where they cross the cut
        Q=np.asarray(Q);n=len(Q);w=np.broadcast_to(w,(n,));k=np.broadcast_to(k,(n,));col=np.broadcast_to(col,(n,3));sg=np.sign(Q[:,0]);i=0
        while i<n-1:
            j=i+1
            while j<n-1 and sg[j]==sg[i]:j+=1
            H[0 if sg[i]<0 else 1].ribbon(Q[i:j+1],w[i:j+1],col[i:j+1],k[i:j+1]);i=j
    sp=lambda a0,r,tw=3.3:a0-tw*np.log(np.maximum(r,.02)/.06)/2.2
    for arm in range(4):   # nebula: broad soft arms, several shades
        for j in range(5):
            r_=np.linspace(.07,1.,46);a=sp(arm*pi/2+(j-2)*.17+q.uniform(-.05,.05),r_);z=(j-2)*.006;w=.030+.115*r_**1.1*(1-.12*abs(j-2));t_=r_[:,None];col=(WH_*.7+CY*.3)*(1-t_)**2+CY*2*t_*(1-t_)+(CB_ if j%2 else VI_)*t_**2;rib(np.stack([r_*np.cos(a),r_*np.sin(a),z+0*r_],1),w,col,.46*(1-r_)**.55*(1-.17*abs(j-2))+.03)
    for i in range(150):   # bright streaks following the swirl
        r0=q.uniform(.08,.92);L_=q.uniform(.06,.28);r_=np.linspace(r0,min(1.02,r0+L_),12);arm=q.randint(4);a=sp(arm*pi/2+q.normal(0,.24),r_);col=[CY,WH_,CB_*1.3,VI_*1.2,CY][q.randint(5)];u=np.linspace(0,1,12);rib(np.stack([r_*np.cos(a),r_*np.sin(a),0*r_+q.uniform(-.02,.03)],1),(.0035+.006*q.random_sample())*(.5+r0),col,1.25*np.sin(pi*u)**.8)
    ex,ey=np.array([1.,0,0]),np.array([0,1.,0])
    for i in range(620):   # stars
        r_=q.uniform(.05,1.12)**.8;a=(sp(q.randint(4)*pi/2+q.normal(0,.30),max(.06,r_)) if q.random_sample()<.7 else q.uniform(0,2*pi));c_=np.array([r_*math.cos(a),r_*math.sin(a),q.uniform(-.05,.06)]);s=q.uniform(.0035,.010)*(1.9 if q.random_sample()<.06 else 1);H[0 if c_[0]<0 else 1].star(c_,ex,ey,s*1.5,[WH_,WH_,CY*.6+.4,VI_*.4+.6][q.randint(4)],1.6,q.uniform(0,1.5))
    for h in(0,1):   # core: two half discs
        for R_,col,k in((.34,CY*.5+CB_*.5,.55),(.17,CY*.4+.6,.9),(.075,WH_,1.6)):
            G_=H[h];n=14;V=[np.zeros(3)];K=[col*k];a0=pi/2 if h==0 else -pi/2
            for r_,q_ in zip((.18,.45,.72,1.),(.62,.24,.07,0.)):
                for j in range(n+1):a=a0+pi*j/n;V.append(np.array([math.cos(a),math.sin(a),0])*R_*r_);K.append(col*k*q_)
            F=[(0,1+j,2+j) for j in range(n)]
            for i in range(3):
                for j in range(n):b=1+i*(n+1);F.append((b+j,b+n+1+j,b+n+2+j,b+1+j))
            G_.add(V,F,K)
    return [h.obj('gal%d'%i,gmat('galm%d'%i,1.)) for i,h in enumerate(H)]
GAL=build_galaxy()
def galaxy(pos,n,R,spin=0.,k=1.,gap=0.,fall=0.,up=(0,0,1.),cut=.6,sep=0.):   # n: which way the disc looks. cut: angle of the split line on screen
    if pos is None:
        for o in GAL:o.location=(0,0,-900);o.scale=(.001,)*3
        return
    n=nz(A(n,float));x=nz(np.cross(A(up,float),n));y=np.cross(n,x);B_=np.stack([x,y,n],1)
    for i,o in enumerate(GAL):
        s=-1 if i==0 else 1;c_,s_=math.cos(cut),math.sin(cut);dx=x*c_+y*s_;M=B_@rig.RZ(cut+spin+s*fall*.30)@rig.RX(fall*.35);o.location=tuple(A(pos,float)+dx*s*gap*R+A([0,0,-1.])*fall*R*.42);o.rotation_mode='QUATERNION';o.rotation_quaternion=Matrix(M.tolist()).to_quaternion();o.scale=(R,)*3;o.active_material.node_tree.nodes['E'].inputs[1].default_value=k
def cutline(pos,n,cut,up=(0,0,1.)):n=nz(A(n,float));x=nz(np.cross(A(up,float),n));y=np.cross(n,x);return -x*math.sin(cut)+y*math.cos(cut)   # direction of the split
def build_red():
    q=np.random.RandomState(11);G_=GMesh();ex,ey=np.array([1.,0,0]),np.array([0,1.,0])
    for i in range(70):
        r0=q.uniform(.12,.95);a0=q.uniform(0,2*pi);L_=q.uniform(.7,1.9)*(1.1-r0*.5);u=np.linspace(0,1,22);a=a0+L_*u;r_=r0*(1+.18*u*q.choice((-1,1)));col=[RD,RD2,OR,DR*1.6,RD][q.randint(5)];G_.ribbon(np.stack([r_*np.cos(a),r_*np.sin(a),0*u+q.uniform(-.04,.04)],1),q.uniform(.012,.05)*np.sin(pi*u)**.7+.0005,col,q.uniform(.5,1.1)*np.sin(pi*u)**.6)
        if i%3==0:G_.ribbon(np.stack([r_*np.cos(a),r_*np.sin(a),0*u+.05],1),.006*np.sin(pi*u)**.7+.0002,WH_*.9+OR*.1,1.5*np.sin(pi*u))
    for i in range(6):
        r_=np.linspace(.05,1.,40);a=i*pi/3+2.1*np.log(r_/.05)/1.6;G_.ribbon(np.stack([r_*np.cos(a),r_*np.sin(a),0*r_-.02],1),.05+.15*r_,RD*.6+DR*.6,.42*(1-r_)**.5)
    for i in range(240):r_=q.uniform(.1,1.1);a=q.uniform(0,2*pi);G_.star(np.array([r_*math.cos(a),r_*math.sin(a),q.uniform(-.05,.05)]),ex,ey,q.uniform(.004,.011),OR*.6+RD*.5,1.4,a)
    G_.disc(np.zeros(3),ex,ey,.32,RD2,.8);G_.disc(np.zeros(3),ex,ey,.12,OR*.5+.5,1.1);return G_.obj('red',gmat('redm',1.))
RED=build_red()
def redstorm(pos,n,R,spin=0.,k=1.,up=(0,0,1.)):
    if pos is None:RED.location=(0,0,-900);RED.scale=(.001,)*3;return
    n=nz(A(n,float));x=nz(np.cross(A(up,float),n));y=np.cross(n,x);M=np.stack([x,y,n],1)@rig.RZ(spin);RED.location=tuple(A(pos,float));RED.rotation_mode='QUATERNION';RED.rotation_quaternion=Matrix(M.tolist()).to_quaternion();RED.scale=(R,)*3;RED.active_material.node_tree.nodes['E'].inputs[1].default_value=k
# glass shell round the crushed galaxy
def shellmat():
    m,n,l=newm('orbshell');lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;mr=n.new('ShaderNodeMapRange');l.new(lw.outputs['Facing'],mr.inputs[0]);mr.inputs[1].default_value=.25;mr.inputs[2].default_value=.95;mr.inputs[3].default_value=.05;mr.inputs[4].default_value=1.5;e=n.new('ShaderNodeEmission');e.inputs[0].default_value=rgb('#19d8ff');l.new(mr.outputs[0],e.inputs[1]);t=n.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.16,.22,.42,1);x=n.new('ShaderNodeAddShader');l.new(t.outputs[0],x.inputs[0]);l.new(e.outputs[0],x.inputs[1]);o=n.new('ShaderNodeOutputMaterial');l.new(x.outputs[0],o.inputs[0]);return m
v_,f_=rig.sphere(np.zeros(3),(1,1,1),np.eye(3),18,28);SHELL=mesh('orbshell',v_,f_,shellmat(),0,True);noinfluence(SHELL)
def orb(p,r_,t,k=1.,shell=True):   # the crushed galaxy hovering at p, turned towards the lens
    M=CB[0];f=nz(M[:,2]*.80+M[:,1]*.55+M[:,0]*.12);galaxy(p,f,r_*.98,t*2.4,1.25*k,up=M[:,1]);SHELL.location=tuple(p) if shell else(0,0,-900);SHELL.scale=(r_,)*3;X.disc(p+M[:,2]*r_,M[:,0],M[:,1],r_*4.2,CY*.6+CB_*.4,.50*k);X.disc(p+M[:,2]*r_*1.02,M[:,0],M[:,1],r_*.55,WH_,.8*k)
    for j,(ti,rr,s_) in enumerate(((.35,1.45,1),(-.45,1.75,-1),(1.3,1.6,1))):
        T_=M@rig.RZ(ti)@rig.RX(1.18);a=np.linspace(0,3.9,34)+t*5*s_+j*2;X.ribbon(np.stack([p+T_@A([rr*r_*math.cos(b),rr*r_*math.sin(b),0]) for b in a]),r_*.075,WH_*.5+CY*.6,1.5,M[:,2],(.35,.35))
def hide_cosmos():galaxy(None,None,0);redstorm(None,None,0);SHELL.location=(0,0,-900)
# ---------------------------------------------------------------- energy strokes
def arc(c,x,y,R,a0,a1,w,col,k=1.,n=36,core=True,taper=.75,sq=1.):   # crescent cut in the plane x,y
    a=np.linspace(a0,a1,n);u=np.linspace(0,1,n);pr=np.sin(pi*u)**taper*(.35+.65*u);Q=c+np.cos(a)[:,None]*x*R+np.sin(a)[:,None]*y*R*sq;N_=CB[0][:,2];X.ribbon(Q,w*2.6*pr+1e-4,col,.55*k,N_);X.ribbon(Q+N_*.004,w*pr+1e-4,col*1.0,1.5*k,N_)
    if core:X.ribbon(Q+N_*.008,w*.42*pr+1e-4,WH_,2.2*k,N_)
def streak(a,b,w,col,k=1.,core=True):Q=np.linspace(A(a,float),A(b,float),10);u=np.linspace(0,1,10);pr=np.sin(pi*u)**.6;N_=CB[0][:,2];X.ribbon(Q,w*pr+1e-4,col,1.1*k,N_);(X.ribbon(Q+N_*.004,w*.35*pr+1e-4,WH_,2.*k,N_) if core else None)
def shock(c,n,R,w,col,k=1.,nn=64):n=nz(A(n,float));s=nz(np.cross(n,A([.12,.9,.3])));u=np.cross(n,s);a=np.linspace(0,2*pi,nn);X.ribbon(c+(np.cos(a)[:,None]*s+np.sin(a)[:,None]*u)*R,w,col,k,n if abs(n@CB[0][:,2])>.35 else CB[0][:,2])
def glow(p,R,col,k=1.):M=CB[0];X.disc(A(p,float),M[:,0],M[:,1],R,col,k)
def spark(p,s,col,k=1.5,rot=0):M=CB[0];X.star(A(p,float),M[:,0],M[:,1],s,col,k,rot)
def flare(p,s,col,k=1.):M=CB[0];p=A(p,float);X.disc(p,M[:,0],M[:,1],s,col,k*.85);X.star(p,M[:,0],M[:,1],s*1.5,WH_*.7+col*.3,1.6*k,0,4,.05);X.ribbon(np.linspace(p-M[:,0]*s*2.4,p+M[:,0]*s*2.4,12),s*.035*np.sin(np.linspace(.05,pi-.05,12)),col*.6+.4,1.4*k,M[:,2])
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
# loose pieces of the city that can hang in the air
FLO=[]
for i,(w,d,h,mt) in enumerate(((5,4,6,'brick'),(4,5,4.5,'stone'),(6,4,5,'blueb'),(3.5,3.5,7,'greenb'),(5,5,4,'brick2'),(4,4,5.5,'stone2'))):
    e=D.objects.new('flo',None);link(e)
    for o in tower(0,0,w,d,h/2,mt,900+i,1.1,'flo',-h/2,2.0,1.6,.4):o.parent=e
    FLO.append(e)
def floats(L):   # [(x,y,z,rx,ry,rz,scale)]
    for i,e in enumerate(FLO):
        if i<len(L):e.location=L[i][:3];e.rotation_euler=L[i][3:6];e.scale=(L[i][6],)*3
        else:e.location=(0,0,-500)
NUM=[text('0.01s',.42,GL['white'],0,0,-90,.03)];NUMB=text('0.01s',.42,GL['black'],0,0,-90,.02);NUMB.data.offset=.018
