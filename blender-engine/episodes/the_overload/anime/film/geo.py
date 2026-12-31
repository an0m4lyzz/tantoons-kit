# One frame of geometry, renderer-neutral: opaque meshes (toon material + ink) and effect meshes (vertex colours).
import numpy as np,ctypes as ct,math,os
HERE=os.path.dirname(os.path.abspath(__file__));A=np.array;pi=math.pi
lib=ct.CDLL(HERE+'/cel.so');fp=np.ctypeslib.ndpointer(np.float32,flags='C');ip=np.ctypeslib.ndpointer(np.int32,flags='C')
lib.vnorm.argtypes=[ct.c_int,fp,ct.c_int,ip,fp]
lib.render.argtypes=[ct.c_int,ct.c_int,fp,ct.c_int,fp,fp,fp,fp,ct.c_int,ip,np.ctypeslib.ndpointer(np.int16,flags='C'),np.ctypeslib.ndpointer(np.uint8,flags='C'),ct.c_int,fp,fp,np.ctypeslib.ndpointer(np.uint8,flags='C'),ct.c_int,ct.c_int,ct.c_int,fp,fp,ct.c_int,ip,np.ctypeslib.ndpointer(np.uint8,flags='C'),np.ctypeslib.ndpointer(np.uint8,flags='C'),ct.c_int]
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v)+1e-9)
def lin(h,k=1.):
    if not isinstance(h,str):return A(h,float)
    h=h.lstrip('#');c=A([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)*k
# ---- materials: name -> 16 floats (base, shadow, emissive, gloss, softness, shadow bias (0 = receives none), rim, texture, fog)
MN={};MT=[]
def mat(name,base,shadow=None,em=0,gloss=0.,soft=0.,recv=.02,rim=1.,tex=0,fog=1.,k=1.):
    b=lin(base,k);s=lin(shadow,k) if shadow is not None else b*A([.42,.40,.50]);row=[*b,*s,em,gloss,soft,recv,rim,tex,fog,0,0,0]
    if name in MN:MT[MN[name]]=row
    else:MN[name]=len(MT);MT.append(row)
mat('ink','#0D0D12',em=1)
_tri={}
def tris(F):   # polygons -> triangles
    return A([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)],np.int32).reshape(-1,3)
class Mesh:   # static geometry: ready arrays
    __slots__=('P','N','UV','IK','T','M','FL')
    def __init__(s,P,T,m,ink=1.,flat=False,uv=None,cast=True):
        s.P=np.ascontiguousarray(P,np.float32);s.T=np.ascontiguousarray(T,np.int32);s.N=np.empty_like(s.P);lib.vnorm(len(s.P),s.P,len(s.T),s.T,s.N);s.IK=np.full(len(s.P),ink,np.float32);s.UV=np.zeros((len(s.P),2),np.float32) if uv is None else np.ascontiguousarray(uv,np.float32);s.M=np.full(len(s.T),MN[m],np.int16);s.FL=np.full(len(s.T),(1 if flat else 0)|(0 if cast else 4),np.uint8)
    @staticmethod
    def remake(m,P):
        o=Mesh.__new__(Mesh);o.P=np.ascontiguousarray(P,np.float32);o.N=np.empty_like(o.P);lib.vnorm(len(o.P),o.P,len(m.T),m.T,o.N);o.UV,o.IK,o.T,o.M,o.FL=m.UV,m.IK,m.T,m.M,m.FL;return o
def join(L):
    o=Mesh.__new__(Mesh);n=np.cumsum([0]+[len(m.P) for m in L])
    for k in('P','N','UV','IK','M','FL'):setattr(o,k,np.concatenate([getattr(m,k) for m in L]))
    o.T=np.concatenate([m.T+n[i] for i,m in enumerate(L)]).astype(np.int32);return o
class Build:   # collects polygons by material, then makes one Mesh
    def __init__(s):s.d={}
    def add(s,V,F,m,ink=1.,flat=True,cast=True):
        q=s.d.setdefault((m,ink,flat,cast),[[],[],0]);q[0].append(np.asarray(V,float).reshape(-1,3));q[1].append(tris(F)+q[2]);q[2]+=len(q[0][-1])
    def mesh(s):return join([Mesh(np.concatenate(v),np.concatenate(t),m,i,f,cast=c) for (m,i,f,c),(v,t,_) in s.d.items()])
class Fx:   # effect triangles, linear colour + alpha per vertex. add=1 light, add=0 paint
    def __init__(s):s.V=[];s.C=[];s.T=[];s.B=[];s.n=0
    def put(s,V,C,T,add):V=np.asarray(V,float).reshape(-1,3);s.V.append(V);s.C.append(np.broadcast_to(np.asarray(C,float),(len(V),4)));T=np.asarray(T,int).reshape(-1,3);s.T.append(T+s.n);s.B.append(np.full(len(T),add,np.uint8));s.n+=len(V)
class Frame:
    def __init__(s):s.L=[];s.fx=Fx();s.top=Fx()
    def add(s,m):s.L.append(m)
    def poly(s,V,F,m,ink=0.,flat=True,cast=False):s.L.append(Mesh(np.asarray(V,float).reshape(-1,3),tris(F) if not isinstance(F,np.ndarray) else F,m,ink,flat,cast=cast))
def fxarr(*F):
    V=[v for f in F for v in f.V];n=0
    if not V:return np.zeros((1,3),np.float32),np.zeros((1,4),np.float32),np.zeros((0,3),np.int32),np.zeros(0,np.uint8)
    T=[]
    for f in F:T+=[t+n for t in f.T];n+=f.n
    return np.concatenate(V).astype(np.float32),np.concatenate([c for f in F for c in f.C]).astype(np.float32),np.concatenate(T).astype(np.int32),np.concatenate([b for f in F for b in f.B])
def camera(pos,look,fov,roll=0.):
    pos=A(pos,float);b=nz(pos-A(look,float));r=nz(np.cross(A([0,0,1.]),b));u=np.cross(b,r);a=math.radians(roll);c,s=math.cos(a),math.sin(a);r2=r*c+u*s;u2=u*c-r*s;return dict(pos=pos,R=np.stack([r2,u2,b],1),fov=math.radians(fov),look=A(look,float))
def lightarr(l):
    o=np.zeros(72,np.float32);o[0:3]=nz(l['key']);o[3:6]=lin(l['keyc']);o[6:9]=lin(l['shade']);o[9:12]=nz(l['rim']);o[12:15]=lin(l['rimc']);o[15]=l['rimk'];o[16:19]=nz(l['rim2']);o[19:22]=lin(l['rim2c']);o[22]=l['rim2k'];o[23:26]=lin(l['foglo']);o[26:29]=lin(l['foghi']);o[29:32]=l['fog'];o[32:35]=l['focus'];o[35]=l['shadow']
    for i,(p,c,rg,k) in enumerate(l['pts'][:4]):o[36+8*i:39+8*i]=p;o[39+8*i:42+8*i]=lin(c);o[42+8*i]=rg;o[43+8*i]=k
    o[68]=l.get('inkw',.0046);o[69]=l.get('inkb',.0004);return o
def draw(fr,cam,light,tex,W=1080,H=1920,ss=2):
    m=join(fr.L);cv=np.concatenate([cam['pos'],cam['R'].ravel(),[cam['fov']]]).astype(np.float32);FP,FC,FT,FB=fxarr(fr.fx,fr.top);out=np.empty((H,W,3),np.uint8);mt=A(MT,np.float32)
    lib.render(W,H,cv,len(m.P),m.P,m.N,m.UV,m.IK,len(m.T),m.T,m.M,m.FL,len(mt),mt,lightarr(light),tex,tex.shape[1],tex.shape[0],len(FP),*(np.ascontiguousarray(q) if not isinstance(q,int) else q for q in (FP,FC,len(FT),FT,FB)),out,ss);return out
