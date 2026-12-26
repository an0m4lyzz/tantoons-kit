# per-frame effect meshes (everything is real geometry in the Blender scene)
from world import *
A=np.array;pi=math.pi;nz=rig.nz
def boltmat():
    m,n,l=newm('bolt');lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;mr=n.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';l.new(lw.outputs['Facing'],mr.inputs[0]);mr.inputs[1].default_value=.30;mr.inputs[2].default_value=.52;x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(mr.outputs[0],x.inputs[0]);x.inputs[6].default_value=(1.3,1.3,1.3,1);x.inputs[7].default_value=rgb('#12d684');e=n.new('ShaderNodeEmission');l.new(x.outputs[2],e.inputs[0]);o=n.new('ShaderNodeOutputMaterial');l.new(e.outputs[0],o.inputs[0]);return m
MAT['peb']=toon('peb','#e6c48e');MAT['peb2']=toon('peb2','#c09a66');MAT['dust']=toon('dust','#efe0c0');MAT['wat']=toon('wat','#a8e4f5',.6);MAT['smoke']=toon('smoke','#5b5468');MAT['smokel']=toon('smokel','#cfc8dc');MAT['shard']=toon('shard','#77738a');MAT['metal']=toon('metal','#b03246');MAT['ice']=toon('ice','#9ff2f0',.9);MAT['conc']=toon('conc','#8d92b6')
class Dyn:
    def __init__(s,name,m,ink=0,smooth=False,refl=True):
        me=D.meshes.new(name);s.o=link(D.objects.new(name,me));me.materials.append(m);s.me=me;s.sm=smooth;s.v=[];s.f=[];s.n=0;noinfluence(s.o)
        if not refl:s.o.visible_glossy=False
        if ink:me.materials.append(INK);q=s.o.modifiers.new('i','SOLIDIFY');q.thickness=ink;q.offset=1;q.use_flip_normals=True;q.use_rim=False;q.material_offset=1;s.q=q
    def add(s,v,f,fix=False):
        v=np.asarray(v,float)
        if fix:
            c_=v.mean(0);f=[q if np.cross(v[q[1]]-v[q[0]],v[q[2]]-v[q[0]])@(v[list(q)].mean(0)-c_)>=0 else q[::-1] for q in f]
        s.v.append(v);s.f+=[tuple(i+s.n for i in q) for q in f];s.n+=len(v)
    def flush(s):
        s.me.clear_geometry()
        if s.n:s.me.from_pydata(np.concatenate(s.v).tolist(),[],s.f);s.me.polygons.foreach_set('use_smooth',[s.sm]*len(s.f))
        s.me.update();s.o.hide_render=s.n==0;s.v=[];s.f=[];s.n=0
MAT['steam']=toon('steam','#fbf6ee')
Y=dict(steam=Dyn('steam',MAT['steam'],0,True),peb=Dyn('peb',MAT['peb'],.006),peb2=Dyn('peb2',MAT['peb2'],.006),dust=Dyn('dust',MAT['dust'],.012,True),bolt=Dyn('bolt',boltmat(),0,True),white=Dyn('white',GL['white']),cyan=Dyn('cyan',GL['cyan']),gold=Dyn('gold',GL['gold']),green=Dyn('green',GL['green']),teal=Dyn('teal',GL['teal']),tealD=Dyn('tealD',GL['tealD']),navy=Dyn('navy',GL['navy']),crim=Dyn('crim',GL['crim']),red=Dyn('red',GL['red']),black=Dyn('black',GL['black']),amber=Dyn('amber',GL['amber']),wat=Dyn('wat',MAT['wat'],.008,True),smoke=Dyn('smoke',MAT['smoke'],.012,True),smokel=Dyn('smokel',MAT['smokel'],.012,True),shard=Dyn('shard',MAT['shard'],.012),metal=Dyn('metal',MAT['metal'],.012),ice=Dyn('ice',MAT['ice'],.012),conc=Dyn('conc',MAT['conc'],.014),
 pil=Dyn('pil',emit('pil','#35ffa8',.15,add=True),0,True),pil2=Dyn('pil2',emit('pil2','#ffd84a',.24,add=True),0,True),glow=Dyn('glow',emit('glow','#6fe9ff',.30,add=True),0,True),blob=Dyn('blob',emit('blob','#07060f',1,alpha=.55)))
CB=[np.eye(3),np.zeros(3)]   # camera right/up/back, position
def cambasis():M=np.array(CO.rotation_euler.to_matrix());CB[0]=M;CB[1]=np.array(CO.location)
def rnd(*k):return random.Random(hash(tuple(int(x*1000) if isinstance(x,float) else x for x in k))&0xffffffff)
def bolt(a,b,seed,amp=.18,r=.03,n=12,br=2,taper=True,fork=True):
    a=A(a,float);b=A(b,float);q=rnd('b',seed) if False else random.Random(seed*7919+13);L=np.linalg.norm(b-a);u=(b-a)/(L+1e-9);s=nz(np.cross(u,A([.31,.77,.55])));w=np.cross(u,s);P=[]
    for i in range(n+1):
        t=i/n;k=amp*(0 if i in(0,n) else 1)*min(1,4*t*(1-t)+.35);P.append(a+(b-a)*t+s*q.uniform(-k,k)+w*q.uniform(-k,k))
    rr=[r*(1-.45*i/n if taper else 1) for i in range(n+1)];Q=[];R_=[]
    for i in range(n):Q+=[P[i],P[i]*.12+P[i+1]*.88];R_+=[rr[i],rr[i]]
    Q.append(P[-1]);R_.append(rr[-1]*.5);Y['bolt'].add(*rig.tube(Q,R_,(.3,.5,.8),7))
    if br and fork:
        for j in range(br):i=q.randrange(1,n);d=nz(u*q.uniform(.2,1)+s*q.uniform(-1,1)+w*q.uniform(-1,1));bolt(P[i],P[i]+d*L*q.uniform(.12,.3),seed*31+j+1,amp*.6,r*.5,5,0,True,False)
def octa(p,d,L,w,k):   # stretched spark
    d=nz(d);s=nz(np.cross(d,A([.2,.3,.9])));u=np.cross(d,s);v=[p-d*L/2,p+s*w,p+u*w,p-s*w,p-u*w,p+d*L/2];Y[k].add(v,[(0,2,1),(0,3,2),(0,4,3),(0,1,4),(5,1,2),(5,2,3),(5,3,4),(5,4,1)])
def flat(P2,c,z,k):   # polygon in camera plane
    M=CB[0];v=[c+M[:,0]*x+M[:,1]*y+M[:,2]*z for x,y in P2];Y[k].add(v,[tuple(range(len(v)))])
def star4(p,s,k,rot=0,n=4,inr=.24):
    P=[]
    for i in range(n*2):r=s if i%2==0 else s*inr;a=rot+pi*i/n+pi/2;P.append((r*math.cos(a),r*math.sin(a)))
    # fan so the concave shape fills correctly
    M=CB[0];v=[p]+[p+M[:,0]*x+M[:,1]*y for x,y in P];Y[k].add(v,[(0,i+1,(i+1)%(2*n)+1) for i in range(2*n)])
def burst(p,s,seed=1,c=('black','white','gold'),z=.0,n=11):   # comic impact star
    q=random.Random(seed);L=[q.uniform(.75,1.15) for _ in range(n)];ro=q.uniform(0,1);M=CB[0]
    for j,(k,sc) in enumerate(zip(c,(1.12,1.,.62))):
        P=[]
        for i in range(2*n):r=s*sc*(L[i//2] if i%2==0 else .52)+(.045*s if j==0 else 0);a=ro+pi*i/n;P.append(p+M[:,0]*r*math.cos(a)+M[:,1]*r*math.sin(a)+M[:,2]*(z+.012*j))
        Y[k].add([p+M[:,2]*(z+.012*j)]+P,[(0,i+1,(i+1)%(2*n)+1) for i in range(2*n)])
def ringd(c,nrm,R0,w,k,n=48,jag=0):
    nrm=nz(nrm);s=nz(np.cross(nrm,A([.12,.9,.3])));u=np.cross(nrm,s);v=[]
    for i in range(n):
        a=2*pi*i/n;j=1+jag*math.sin(a*12);d=s*math.cos(a)+u*math.sin(a);v+=[c+d*max(0,(R0-w))*j,c+d*R0*j]
    Y[k].add(v,[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)])
LUMPS=[]
def lumps_():   # billowing cloud shapes: a core with round lobes budding out of it
    q=random.Random(5);n,m=26,40;D_,F=rig.sphere(np.zeros(3),1.,np.eye(3),n,m);D_=D_/np.linalg.norm(D_,axis=1)[:,None]
    for k in range(10):
        R=np.full(len(D_),.70);N=17
        for j in range(N):
            z=1-2*(j+.5)/N;a=j*2.39996+q.uniform(-.35,.35);z=max(-1,min(1,z+q.uniform(-.1,.1)));s=math.sqrt(1-z*z);r_=q.uniform(.27,.47);c=A([s*math.cos(a),s*math.sin(a),z])*(q.uniform(.92,1.08)-r_)
            b=D_@c;e=b*b-c@c+r_*r_;R=np.maximum(R,np.where(e>=0,b+np.sqrt(np.maximum(e,0)),0))
        LUMPS.append(D_*R[:,None])
    return F
LF_=lumps_()
def ball(p,r,k,vel=None,st=1.,m=(7,10),id=None):
    if id is not None:
        a=id*2.4;c_,s_=math.cos(a),math.sin(a);V=LUMPS[id%10]*(r*1.06);Y[k].add(np.stack([V[:,0]*c_-V[:,1]*s_,V[:,0]*s_+V[:,1]*c_,V[:,2]],1)+A(p,float),LF_,fix=False);return
    if k in('smoke','smokel','dust','steam'):m=(9,14) if r<.3 else (13,20)
    M=np.eye(3)
    if vel is not None and np.linalg.norm(vel)>1e-3:z=nz(vel);x=nz(np.cross(z,A([.3,.9,.1])));M=np.stack([x,np.cross(z,x),z],1)
    Y[k].add(*rig.sphere(A(p,float),(r,r,r*st),M,*m),fix=False)
def cyl_(a,b,r,k,r2=None,n=20):
    a=A(a,float);b=A(b,float);u=nz(b-a);s=nz(np.cross(u,A([.2,.9,.1])));w=np.cross(u,s);r2=r if r2 is None else r2;v=[]
    for i in range(n):q=2*pi*i/n;d=s*math.cos(q)+w*math.sin(q);v+=[a+d*r,b+d*r2]
    Y[k].add(v,[(2*i,(2*i+2)%(2*n),(2*i+3)%(2*n),2*i+1) for i in range(n)])
def chunk(p,s,ang,k,asp=(1,.6,.4)):
    M=rig.RZ(ang)@rig.RX(ang*1.7)@rig.RY(ang*.6);v=[p+M@(A([x*asp[0],y*asp[1],z*asp[2]])*s) for x,y,z in((-1,-1,-1),(1,-.8,-1),(.7,1,-1),(-.8,.9,-1),(-.7,-.8,1),(.8,-.9,.9),(.9,.7,1),(-.9,.6,.8))];Y[k].add(v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],fix=True)
def spray(seed,n,p0,t,dirn,spread,v0,v1,g=9.8):   # ballistic particles -> (i,pos,vel,age,rand)
    q=random.Random(seed);o=[]
    for i in range(n):
        d=nz(A(dirn,float)+A([q.gauss(0,spread),q.gauss(0,spread),q.gauss(0,spread)]));v=d*q.uniform(v0,v1);z=q.random();p=A(p0,float)+v*t-A([0,0,g*t*t/2]);o.append((i,p,v-A([0,0,g*t]),t,z))
    return o
def note(p,s,k,rot=0):
    M=CB[0];f=lambda x,y:p+(M[:,0]*(x*math.cos(rot)-y*math.sin(rot))+M[:,1]*(x*math.sin(rot)+y*math.cos(rot)))*s
    for kk,g,z in(('black',.10,-.01),(k,0,.0)):
        b=M[:,2]*z;P=[f((.30+g)*math.cos(a)*1.15,(.22+g)*math.sin(a))+b for a in np.linspace(0,2*pi,13)[:-1]];Y[kk].add(P,[tuple(range(12))]);Y[kk].add([f(.24-g,0)+b,f(.35+g,0)+b,f(.35+g,1.25+g)+b,f(.24-g,1.25+g)+b],[(0,1,2,3)]);Y[kk].add([f(.24-g,1.25+g)+b,f(.35,1.25+g)+b,f(.86+g,.86+g)+b,f(.80+g,.55-g)+b,f(.35,.88-g)+b],[(0,1,2,3,4)])
def blob(x,y,r,z=.012):Y['blob'].add([(x+r*1.15*math.cos(a),y+r*.8*math.sin(a),z) for a in np.linspace(0,2*pi,21)[:-1]],[tuple(range(20))])

# ---- small stone debris: thousands of chips drawn in one go
_q=np.random.RandomState(9);_B=A([(-1,-1,-1),(1,-.8,-1),(.7,1,-1),(-.8,.9,-1),(-.7,-.8,1),(.8,-.9,.9),(.9,.7,1),(-.9,.6,.8)],float);CHIP=[_B*_q.uniform(.55,1.15,(8,3))*A([1.,_q.uniform(.6,.95),_q.uniform(.45,.8)]) for _ in range(12)];_CF=A([(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
def chips(P,s,ang,k='peb'):   # P (N,3), s (N,), ang (N,3)
    P=np.asarray(P,float);N=len(P)
    if N==0:return
    s=np.broadcast_to(s,(N,));V=np.stack([CHIP[i%12] for i in range(N)])*s[:,None,None];ax,ay,az=ang[:,0],ang[:,1],ang[:,2]
    c_,s_=np.cos(ax)[:,None],np.sin(ax)[:,None];V=np.stack([V[...,0],V[...,1]*c_-V[...,2]*s_,V[...,1]*s_+V[...,2]*c_],-1);c_,s_=np.cos(ay)[:,None],np.sin(ay)[:,None];V=np.stack([V[...,0]*c_+V[...,2]*s_,V[...,1],-V[...,0]*s_+V[...,2]*c_],-1);c_,s_=np.cos(az)[:,None],np.sin(az)[:,None];V=np.stack([V[...,0]*c_-V[...,1]*s_,V[...,0]*s_+V[...,1]*c_,V[...,2]],-1)
    V+=P[:,None,:];y=Y[k];F=(_CF[None]+(np.arange(N)*8)[:,None,None]+y.n).reshape(-1,4);y.v.append(V.reshape(-1,3));y.f+=[tuple(q) for q in F.tolist()];y.n+=N*8
def stream(Q,w,n,t,seed=0,s=(.012,.045),speed=.35,dust=True,big=.06):   # a river of chips flowing along the curve Q, w: radius along it
    r_=np.random.RandomState(seed+100);Q=np.asarray(Q,float);m=len(Q);L=np.linspace(0,1,m);u=(r_.rand(n)+t*speed*r_.uniform(.7,1.3,n))%1;C_=np.stack([np.interp(u,L,Q[:,i]) for i in range(3)],1);T=np.gradient(Q,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;Tu=np.stack([np.interp(u,L,T[:,i]) for i in range(3)],1);S_=np.cross(Tu,A([.21,.33,.92]));S_/=np.linalg.norm(S_,axis=1)[:,None]+1e-9;U_=np.cross(Tu,S_);wu=np.interp(u,L,np.broadcast_to(w,(m,)));a=r_.uniform(0,6.28,n)+t*2.2*r_.uniform(.5,1.5,n);rr=np.sqrt(r_.rand(n))*wu
    P=C_+S_*(np.cos(a)*rr)[:,None]+U_*(np.sin(a)*rr)[:,None];z=r_.uniform(*s,n)*(1+.9*(r_.rand(n)<big));z=z*np.clip(np.minimum(u/.06,(1-u)/.08),0,1)+1e-4;an=r_.uniform(0,6.28,(n,3))+t*r_.uniform(-4,4,(n,3));h=r_.rand(n)<.62;chips(P[h],z[h],an[h],'peb');chips(P[~h],z[~h],an[~h],'peb2')
    return P
