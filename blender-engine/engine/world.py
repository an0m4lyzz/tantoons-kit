# a broken downtown avenue along Y; the tall tower stands at the far end (+Y)
from core import *
import random
R=random.Random(11);W={}
FG=[]   # fog colour nodes, driven per frame
# painted light: every light is computed in the shader (no sampling noise), values are driven per frame
SG=D.node_groups.new('SET','ShaderNodeTree');SG.interface.new_socket('Color',in_out='INPUT',socket_type='NodeSocketColor');SG.interface.new_socket('Out',in_out='OUTPUT',socket_type='NodeSocketColor')
_n=SG.nodes;_l=SG.links;_gi=_n.new('NodeGroupInput');_go=_n.new('NodeGroupOutput');_ge=_n.new('ShaderNodeNewGeometry')
def _m(op,*a):
    x=_n.new('ShaderNodeMath');x.operation=op
    for i,q in enumerate(a):
        if hasattr(q,'node'):_l.new(q,x.inputs[i])
        else:x.inputs[i].default_value=q
    return x.outputs[0]
def _v(op,*a,o=0):
    x=_n.new('ShaderNodeVectorMath');x.operation=op
    for i,q in enumerate(a):
        k=3 if op=='SCALE' and i==1 else i
        if hasattr(q,'node'):_l.new(q,x.inputs[k])
        else:x.inputs[k].default_value=q
    return x.outputs[o]
def _c(name,v):x=_n.new('ShaderNodeRGB');x.name=name;x.outputs[0].default_value=v;return x.outputs[0]
def _p(name,v):
    x=_n.new('ShaderNodeCombineXYZ');x.name=name
    for i in range(3):x.inputs[i].default_value=v[i]
    return x.outputs[0]
_N=_ge.outputs['Normal'];_P=_ge.outputs['Position'];_sz=_n.new('ShaderNodeSeparateXYZ');_l.new(_N,_sz.inputs[0]);_up=_m('ADD',_m('MULTIPLY',_sz.outputs[2],.5),.5)
_am=_n.new('ShaderNodeMix');_am.data_type='RGBA';_l.new(_up,_am.inputs[0]);_l.new(_c('amb0',(.1,.08,.2,1)),_am.inputs[6]);_l.new(_c('amb1',(.3,.25,.5,1)),_am.inputs[7]);_T=_am.outputs[2]
def _dir(name,d,col):
    global _T
    k=_m('MAXIMUM',_v('DOT_PRODUCT',_N,_p(name,d),o=1),0.);ss=_n.new('ShaderNodeMapRange');ss.interpolation_type='SMOOTHSTEP';_l.new(k,ss.inputs[0]);ss.inputs[1].default_value=.02;ss.inputs[2].default_value=.35;_T=_v('ADD',_T,_v('SCALE',_c(name+'c',col),ss.outputs[0]))
def _pt(name,pos,col,rng):   # wrapped point light with a soft range
    global _T
    d=_v('SUBTRACT',_p(name,pos) if name else pos,_P);ln=_v('LENGTH',d,o=1);k=_m('MULTIPLY_ADD',_v('DOT_PRODUCT',_N,_v('NORMALIZE',d),o=1),.65,.35);k=_m('MAXIMUM',k,0.);r=_n.new('ShaderNodeValue');r.name=(name or 'x')+'r';r.outputs[0].default_value=rng;q=_m('DIVIDE',ln,r.outputs[0]);f=_m('DIVIDE',1.,_m('MULTIPLY_ADD',_m('MULTIPLY',q,q),1.6,1.));_T=_v('ADD',_T,_v('SCALE',_c((name or 'x')+'c',col),_m('MULTIPLY',k,f)))
_dir('sun',(-.44,-.39,.81),(1,.45,.2,1));_dir('back',(.3,.8,.2),(0,0,0,1));_pt('neon',(0,27,13),(1,.2,.6,1),16);_pt('flash',(0,0,-50),(0,0,0,1),6);_pt('stage',(0,0,9),(0,0,0,1),9);_pt('key2',(0,-4,5),(.25,.2,.4,1),10)
for i,(x_,y_) in enumerate(((-3,12.),(3,12.),(-3.4,2.5),(3.4,-4))):_pt('lamp%d'%i,(x_,y_,3.),(1.0,.46,.12,1),1.9)
_base=_v('MULTIPLY',_gi.outputs[0],_T);_wr=_n.new('ShaderNodeValue');_wr.name='wgr';_wr.outputs[0].default_value=0.
_no=_n.new('ShaderNodeTexNoise');_no.inputs['Scale'].default_value=.55;_no.inputs['Detail'].default_value=4;_l.new(_P,_no.inputs[0]);_dd=_m('SUBTRACT',_wr.outputs[0],_m('ADD',_v('LENGTH',_v('SUBTRACT',_P,_p('wgp',(0,0,-999))),o=1),_m('MULTIPLY',_no.outputs[0],3.)))
def _st(v,a,b):x=_n.new('ShaderNodeMapRange');x.interpolation_type='SMOOTHSTEP';_l.new(v,x.inputs[0]);x.inputs[1].default_value=a;x.inputs[2].default_value=b;return x.outputs[0]
def _mx(f,a,b):
    x=_n.new('ShaderNodeMix');x.data_type='RGBA';_l.new(f,x.inputs[0])
    for i,q in((6,a),(7,b)):
        if hasattr(q,'node'):_l.new(q,x.inputs[i])
        else:x.inputs[i].default_value=q
    return x.outputs[2]
_gd=_m('ADD',_m('MULTIPLY_ADD',_v('DOT_PRODUCT',_N,_p('wgl',(-.45,-.62,.64)),o=1),.42,.40),_m('MULTIPLY',_m('SUBTRACT',_no.outputs[0],.5),.55));_gr=_n.new('ShaderNodeValToRGB');_l.new(_gd,_gr.inputs[0]);_e=_gr.color_ramp.elements;_e[0].position=0;_e[0].color=rgb('#3a1a08');_e[1].position=1;_e[1].color=rgb('#fff2b0')
for _q,_h in((.28,'#6e360c'),(.34,'#b06a12'),(.55,'#d98e18'),(.61,'#ffb92e'),(.82,'#ffd35a')):_x=_e.new(_q);_x.color=rgb(_h)
_out=_mx(_st(_dd,0.,.12),_base,_gr.outputs[0]);_bd=_m('MULTIPLY',_st(_dd,-.05,.05),_m('SUBTRACT',1.,_st(_dd,.10,1.6)));_out=_mx(_bd,_out,(3.0,2.1,.75,1));_l.new(_out,_go.inputs[0])
def setwgold(p,R):
    for i in range(3):_n['wgp'].inputs[i].default_value=p[i]
    _wr.outputs[0].default_value=R
def setl(name,col=None,pos=None,rng=None):
    if col is not None:_n[name+'c' if name+'c' in _n else name].outputs[0].default_value=rgb(col) if isinstance(col,str) else tuple(col)[:3]+(1,)
    if pos is not None:
        for i in range(3):_n[name].inputs[i].default_value=pos[i]
    if rng is not None:_n[name+'r'].outputs[0].default_value=rng
def setshade(n,l,col):
    g=n.new('ShaderNodeGroup');g.node_tree=SG
    if hasattr(col,'node'):l.new(col,g.inputs[0])
    else:g.inputs[0].default_value=rgb(col)
    e=n.new('ShaderNodeEmission');l.new(g.outputs[0],e.inputs[0]);return e
def pbr(name,c,rough=.55,vary=.07,fog=True,noise=1.2):
    m,n,l=newm(name);tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.35);l.new(tc.outputs['Object'],mp.inputs[0]);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=noise*1.4;no.inputs['Detail'].default_value=5;l.new(mp.outputs[0],no.inputs[0])
    cr=n.new('ShaderNodeValToRGB');q=rgb(c);cr.color_ramp.elements[0].position=.40;cr.color_ramp.elements[1].position=.56;cr.color_ramp.elements[0].color=tuple(x*(1-vary*3) for x in q[:3])+(1,);cr.color_ramp.elements[1].color=tuple(min(1,x*(1+vary)) for x in q[:3])+(1,);l.new(no.outputs[0],cr.inputs[0]);return fogged(m,n,l,setshade(n,l,cr.outputs[0]))
FR=[]
def fogged(m,n,l,b,near=14,far=85,mx=.72):
    cd_=n.new('ShaderNodeCameraData');mr=n.new('ShaderNodeMapRange');FR.append((mr,mx));mr.inputs[1].default_value=near;mr.inputs[2].default_value=far;mr.inputs[4].default_value=mx;l.new(cd_.outputs['View Distance'],mr.inputs[0]);e=n.new('ShaderNodeEmission');FG.append(e.inputs[0]);x=n.new('ShaderNodeMixShader');l.new(mr.outputs[0],x.inputs[0]);l.new(b.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);o=n.new('ShaderNodeOutputMaterial');l.new(x.outputs[0],o.inputs[0]);return m
for k,c in dict(crimson='#a5283a',mustard='#c98a22',steel='#35598f',teal='#1f7a78',rust='#a8512a',grey='#6b6f80').items():W[k]=pbr(k,c);W[k+'_f']=pbr(k+'_f','#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.42) for i in(1,3,5)))
W['dark']=pbr('dark','#2a2838',.7);W['iron_']=pbr('iron_','#4a4d5e',.45);W['conc']=pbr('conc','#6e6a80',.8,.2,True,2.5)
def mesh(name,v,f,m,ink=0,smooth=False):
    me=D.meshes.new(name);me.from_pydata([tuple(map(float,a)) for a in v],[],f);me.update();o=link(D.objects.new(name,me));me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if ink:me.materials.append(INK);q=o.modifiers.new('i','SOLIDIFY');q.thickness=ink;q.offset=1;q.use_flip_normals=True;q.use_rim=False;q.material_offset=1
    return o
def boxg(cx,cy,cz,w,d,h):
    v=[(cx+sx*w/2,cy+sy*d/2,cz+sz*h/2) for sz in(-1,1) for sy in(-1,1) for sx in(-1,1)];return v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
class Geo:
    def __init__(s):s.v=[];s.f=[]
    def add(s,vf,cen=None):   # faces always point away from the piece's own middle (or from cen)
        v,f=vf;P=np.asarray(v,float);c=P.mean(0) if cen is None else np.array(cen,float);o=[]
        for q in f:
            nn=np.cross(P[q[1]]-P[q[0]],P[q[2]]-P[q[0]]);o.append(q if nn@(P[list(q)].mean(0)-c)>=0 else tuple(q[::-1]))
        n=len(s.v);s.v+=[tuple(map(float,a)) for a in v];s.f+=[tuple(i+n for i in q) for q in o];return s
    def box(s,*a):return s.add(boxg(*a))
for k_,c_ in dict(brick='#8f4a48',brick2='#a8664a',stone='#8a86a0',stone2='#6d6a8a',blueb='#4a5c8c',greenb='#4c7a78',kerb='#8f8ba2',glassd='#2a2d48',taxi='#e8a92c',awr='#b8394a',awg='#2f8a78',tower='#7d86ad',tower2='#59618a').items():W[k_]=pbr(k_,c_)
GL={k:emit('g_'+k,c,s_) for k,(c,s_) in dict(lamp=('#ffc56a',1.4),city=('#ffc27a',1.),win=('#ffcf7a',1.05),amber=('#ff9d1e',1.05),gold=('#ffc62e',1.0),white=('#ffffff',1.1),cyan=('#5ff0ee',1.1),teal=('#1fd0c4',1.05),tealD=('#128a94',1.),navy=('#123a5c',1.),red=('#ff3a2a',1.05),crim=('#c81f35',1.),black=('#0b080d',1.),pink=('#ff8fd0',1.),green=('#2cf59a',1.0)).items()}
def text(s_,size,m,x,y,z,ext=.05,rx=math.pi/2):
    c_=D.curves.new('t','FONT');c_.body=s_;c_.font=LF;c_.size=size;c_.extrude=ext;c_.align_x='CENTER';c_.align_y='CENTER';o=link(D.objects.new('t',c_));c_.materials.append(m);o.location=(x,y,z);o.rotation_euler=(rx,0,0);noinfluence(o);return o
LF=D.fonts.load(HERE+'/LilitaOne.ttf')

# sandstone floor: irregular slabs with dark joints, painted from the world position
def stonem(name,c0,c1,joint,scale,fog=True,wj=.045,yk=1.):
    m,n,l=newm(name);g=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,yk);l.new(g.outputs['Position'],mp.inputs[0]);vo=n.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=scale;l.new(mp.outputs[0],vo.inputs[0]);vc=n.new('ShaderNodeTexVoronoi');vc.inputs['Scale'].default_value=scale;l.new(mp.outputs[0],vc.inputs[0]);bw=n.new('ShaderNodeSeparateColor');l.new(vc.outputs['Color'],bw.inputs[0])
    no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.9;no.inputs['Detail'].default_value=5;l.new(g.outputs['Position'],no.inputs[0]);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';l.new(bw.outputs[0],a.inputs[0]);a.inputs[1].default_value=.45;l.new(no.outputs[0],a.inputs[2]);cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.50;cr.color_ramp.elements[1].position=.86;cr.color_ramp.elements[0].color=rgb(c1);cr.color_ramp.elements[1].color=rgb(c0);l.new(a.outputs[0],cr.inputs[0])
    mr=n.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';l.new(vo.outputs['Distance'],mr.inputs[0]);mr.inputs[1].default_value=wj*.35;mr.inputs[2].default_value=wj;x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(mr.outputs[0],x.inputs[0]);x.inputs[6].default_value=rgb(joint);l.new(cr.outputs[0],x.inputs[7]);return fogged(m,n,l,setshade(n,l,x.outputs[2]),30,190,.55)
def blockm(name,c0,c1,joint):   # laid blocks for the curved walls: angle and height give the pattern
    m,n,l=newm(name);uv=n.new('ShaderNodeUVMap');uv.uv_map='b';br=n.new('ShaderNodeTexBrick');br.inputs['Scale'].default_value=1.;br.inputs['Mortar Size'].default_value=.030;br.inputs['Brick Width'].default_value=1.45;br.inputs['Row Height'].default_value=.58;br.inputs['Color1'].default_value=rgb(c0);br.inputs['Color2'].default_value=rgb(c1);br.inputs['Mortar'].default_value=rgb(joint);l.new(uv.outputs[0],br.inputs[0]);return fogged(m,n,l,setshade(n,l,br.outputs[0]),30,190,.55)

FN,FF,FM_=6.,30.,.93   # forest mist: near, far, strength
def fpbr(name,c,rough=.6,vary=.08,noise=1.2,**k):
    global fogged
    o=fogged;fogged=lambda m,n,l,b,*a:o(m,n,l,b,FN,FF,FM_)
    try:m=pbr(name,c,rough,vary,True,noise)
    finally:fogged=o
    return m

# ================================================================ THE BELL-TOWER
A_=np.array;SETS={};MOV={};CUR=['nave']
_mesh0=mesh
def mesh(*a,**k):o=_mesh0(*a,**k);SETS.setdefault(CUR[0],[]).append(o);return o
NEAR,FAR,FMX=16.,150.,.62
def tpbr(name,c,vary=.06,noise=.8):
    global fogged
    o=fogged;fogged=lambda m,n,l,b,*a:o(m,n,l,b,NEAR,FAR,FMX)
    try:m=pbr(name,c,.6,vary,True,noise)
    finally:fogged=o
    return m
def blockp(name,c0,c1,joint,bw=1.5,rh=.62,ms=.028):   # laid stone blocks, painted from the world position
    m,n,l=newm(name);g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Position'],s.inputs[0]);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';l.new(s.outputs[1],a.inputs[0]);a.inputs[1].default_value=.93;l.new(s.outputs[0],a.inputs[2]);c=n.new('ShaderNodeCombineXYZ');l.new(a.outputs[0],c.inputs[0]);l.new(s.outputs[2],c.inputs[1]);br=n.new('ShaderNodeTexBrick');br.inputs['Scale'].default_value=1.;br.inputs['Mortar Size'].default_value=ms;br.inputs['Mortar Smooth'].default_value=0.;br.inputs['Brick Width'].default_value=bw;br.inputs['Row Height'].default_value=rh;br.inputs['Color1'].default_value=rgb(c0);br.inputs['Color2'].default_value=rgb(c1);br.inputs['Mortar'].default_value=rgb(joint);l.new(c.outputs[0],br.inputs[0]);return fogged(m,n,l,setshade(n,l,br.outputs[0]),NEAR,FAR,FMX)
W['lime']=blockp('lime','#DDD8D0','#CFC8BE','#9b9186');W['lime2']=blockp('lime2','#C4BCB0','#B4ABA0','#857b70',1.2,.5);W['limes']=tpbr('limes','#DDD9D2',.05);W['limed']=tpbr('limed','#a79d92',.07)
W['brnz']=tpbr('brnz','#C2650F',.05,.6);W['brnz2']=tpbr('brnz2','#F0A021',.03,.6);W['brnzd']=tpbr('brnzd','#7a3a0a',.05,.6);W['ironb']=tpbr('ironb','#5a5560',.06);W['woodb']=tpbr('woodb','#8a5a34',.12,2.)
def marble():
    m,n,l=newm('marble');g=n.new('ShaderNodeNewGeometry');br=n.new('ShaderNodeTexBrick');br.offset=0.;br.inputs['Scale'].default_value=1.;br.inputs['Mortar Size'].default_value=.018;br.inputs['Mortar Smooth'].default_value=0.;br.inputs['Brick Width'].default_value=1.25;br.inputs['Row Height'].default_value=1.25;br.inputs['Color1'].default_value=rgb('#ECE7DE');br.inputs['Color2'].default_value=rgb('#C9C0B4');br.inputs['Mortar'].default_value=rgb('#8d8277');l.new(g.outputs['Position'],br.inputs[0]);return fogged(m,n,l,setshade(n,l,br.outputs[0]),NEAR,FAR,FMX)
W['marble']=marble();W['cloud']=None
def tubev(P,r,up=(0,0,1),m=10,rd=False,sq=0):v,f=rig.tube(P,r,up,m,rd,sq);return v.tolist(),f
def gbox(g,c,sz,M=None):   # rotated box
    v,f=boxg(0,0,0,*sz);v=[(np.array(c)+(M@np.array(x) if M is not None else np.array(x))).tolist() for x in v];g.add((v,f));return g
def lathe(prof,n=28,c=(0,0,0)):   # profile (r,z) spun around z
    V=[];k=len(prof)
    for r_,z_ in prof:
        for j in range(n):a=2*math.pi*j/n;V.append((c[0]+r_*math.cos(a),c[1]+r_*math.sin(a),c[2]+z_))
    return V,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]
# ---- sky: sun side is -Y/-X, clouds far below
CUR[0]='sky';CLZ=-34.
def lump(seed,n=15,m=24):
    q=random.Random(seed);D_,F=rig.sphere(np.zeros(3),1.,np.eye(3),n,m);D_=D_/np.linalg.norm(D_,axis=1)[:,None];R_=np.full(len(D_),.66);N=15
    for j in range(N):
        z=1-2*(j+.5)/N;a=j*2.39996+q.uniform(-.35,.35);z=max(-1,min(1,z+q.uniform(-.1,.1)));s=math.sqrt(1-z*z);r_=q.uniform(.30,.48);c=np.array([s*math.cos(a),s*math.sin(a),z])*(q.uniform(.92,1.08)-r_);b=D_@c;e=b*b-c@c+r_*r_;R_=np.maximum(R_,np.where(e>=0,b+np.sqrt(np.maximum(e,0)),0))
    return D_*R_[:,None],F
LP=[lump(i) for i in range(6)];q=random.Random(41);CV=[];CF=[];cn=0
def cloudput(x,y,z,r,sz=.62):
    global cn
    V_,F=LP[q.randrange(6)];a=q.uniform(0,6.28);c_,s_=math.cos(a),math.sin(a);V_=np.stack([V_[:,0]*c_-V_[:,1]*s_,V_[:,0]*s_+V_[:,1]*c_,V_[:,2]*sz],1)*r+np.array([x,y,z]);CV.append(V_);CF.extend(tuple(i+cn for i in f) for f in F);cn+=len(V_)
for i in range(150):R_=16+190*(i/150)**.85;a=i*2.39996+q.uniform(-.2,.2);cloudput(R_*math.cos(a),R_*math.sin(a),CLZ-4+q.uniform(-4,3),q.uniform(9,14)+R_*.085,.55)
for i in range(46):a=2*math.pi*i/46+q.uniform(-.06,.06);R_=q.uniform(170,250);cloudput(R_*math.cos(a),R_*math.sin(a),CLZ+q.uniform(0,30),q.uniform(16,34),.8)
def cloudm():
    m,n,l=newm('cloudm');g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';l.new(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=rig.nz((-.44,-.39,.81));r_=n.new('ShaderNodeValToRGB');l.new(d.outputs['Value'],r_.inputs[0]);r_.color_ramp.interpolation='EASE';e=r_.color_ramp.elements;e[0].position=.10;e[0].color=rgb('#c3d3ec');e[1].position=.62;e[1].color=rgb('#FFFBEB')
    for p,c in((.20,'#e6e4ea'),(.50,'#fdf1d6')):x=e.new(p);x.color=rgb(c)
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.name='ct';mx.inputs[0].default_value=1.;l.new(r_.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1,1,1,1);em=n.new('ShaderNodeEmission');l.new(mx.outputs[2],em.inputs[0]);return fogged(m,n,l,em,70,330,.80)
W['cloud']=cloudm();mesh('clouds',np.concatenate(CV),CF,W['cloud'],0,True)
def cloudtint(c):W['cloud'].node_tree.nodes['ct'].inputs[7].default_value=tuple(c)[:3]+(1,)
# ---- TIER 1: nave
CUR[0]='nave';RN_=9.
bodyp=[(10.4,-90),(10.4,-1.6),(11.,-1.4),(11.,-.7),(10.6,-.5),(10.6,-.02)];mesh('body',*lathe(bodyp,48),W['lime'],.05)
mesh('floor',[(0,0,0)]+[(10.55*math.cos(2*math.pi*i/64),10.55*math.sin(2*math.pi*i/64),0) for i in range(64)],[(0,1+i,1+(i+1)%64) for i in range(64)],W['marble'])
g=Geo()
for r_,w_ in((3.1,.16),(5.6,.10),(8.0,.16)):
    n_=72;v=[(rr*math.cos(2*math.pi*i/n_),rr*math.sin(2*math.pi*i/n_),.006) for i in range(n_) for rr in(r_-w_,r_+w_)];g.v+=v;b=len(g.v)-len(v);g.f+=[(b+2*i,b+2*i+1,b+(2*i+3)%(2*n_),b+(2*i+2)%(2*n_)) for i in range(n_)]
for i in range(8):a=2*math.pi*i/8;d=np.array([math.cos(a),math.sin(a),0]);s_=np.array([-d[1],d[0],0]);b=len(g.v);g.v+=[tuple(d*.4+np.array([0,0,.007])),tuple(d*1.7+s_*.34+np.array([0,0,.007])),tuple(d*2.8+np.array([0,0,.007])),tuple(d*1.7-s_*.34+np.array([0,0,.007]))];g.f.append((b,b+3,b+2,b+1)[::-1])
mesh('inlay',g.v,g.f,W['brnz'])
def pillarg(g,gc,x,y,z0,z1,cut0=None,cut1=None):   # clustered column
    zs=(z0,z1)
    g.add(tubev([(x,y,z0),(x,y,z1)],[.46]*2,(1,0,0),14))
    for k in range(6):a=k*math.pi/3+.3;g.add(tubev([(x+.44*math.cos(a),y+.44*math.sin(a),z0),(x+.44*math.cos(a),y+.44*math.sin(a),z1)],[.155]*2,(1,0,0),8))
def baseg(g,x,y,z):
    for r_,za,zb in((.86,0,.30),(.74,.30,.52),(.80,.52,.62)):g.add(tubev([(x,y,z+za),(x,y,z+zb)],[r_]*2,(1,0,0),10))
def capg(g,x,y,z):
    for r_,za,zb in((.72,0,.14),(.84,.14,.44),(.98,.44,.66)):g.add(tubev([(x,y,z+za),(x,y,z+zb)],[r_*(.86 if za==.14 else 1),r_],(1,0,0),10))
PH=7.4;PN=12;pp_=[(RN_*math.cos(2*math.pi*i/PN),RN_*math.sin(2*math.pi*i/PN)) for i in range(PN)];SK_=(9,)
g=Geo();gb=Geo()
for i,(x,y) in enumerate(pp_):
    if i in SK_ or i==0:continue
    pillarg(g,None,x,y,0,PH);baseg(gb,x,y,0);capg(gb,x,y,PH)
mesh('pillars',g.v,g.f,W['limes'],.03);
def arch(g,a,b,z,h,w,d,n=11):   # pointed arch rib between two points
    a=np.array([*a,z],float);b=np.array([*b,z],float);L=np.linalg.norm(b-a);u=(b-a)/L;s=np.cross(u,[0,0,1.]);P=[]
    R_=L*.92
    for k in range(n):   # left arc, centre on the right
        t=k/(n-1);am=math.acos((R_-L/2)/R_);an=math.pi-am*t;P.append(a+u*(R_+R_*math.cos(an))+np.array([0,0,1.])*R_*math.sin(an)*h)
    Q=P+[a+b-p+np.array([0,0,2*(p[2]-z)]) for p in P[-2::-1]];g.add(tubev(Q,[(w,d)]*len(Q),tuple(s),6,False,.8),None);return Q
for i in range(PN):
    if i in(8,9):continue
    Q=arch(gb,pp_[i],pp_[(i+1)%PN],PH+.62,1.,.30,.42);arch(gb,pp_[i],pp_[(i+1)%PN],PH+.62,.86,.12,.24)
mesh('arches',gb.v,gb.f,W['limes'],.03)
# spandrels: wall above the arches up to the ring course
g=Geo();ZT=13.2
for i in range(PN):
    if i in(8,9):continue
    Q=arch(Geo(),pp_[i],pp_[(i+1)%PN],PH+.62,1.,.3,.42);o_=len(g.v);n_=len(Q);nrm=rig.nz(np.array([*(np.array(pp_[i])+np.array(pp_[(i+1)%PN])),0]))
    for sd in(-.22,.22):
        for p in Q:g.v+=[tuple(p+nrm*sd),(p[0]+nrm[0]*sd,p[1]+nrm[1]*sd,ZT)]
    for s_ in(0,1):
        b=o_+s_*2*n_
        for k in range(n_-1):f=(b+2*k,b+2*k+2,b+2*k+3,b+2*k+1);g.f.append(f if s_ else f[::-1])
mesh('spandrel',g.v,g.f,W['lime'])
mesh('course',*lathe([(8.3,13.0),(8.2,13.1),(8.2,13.5),(8.5,13.7),(10.2,13.7),(10.5,13.5),(10.5,13.1),(10.3,13.0),(8.3,13.0)],48),W['limes'],.04)
# the rose window wall
RY_=-7.9;RC=np.array([0,RY_,7.6]);RR=3.3;g=Geo();n_=48
def rect(a,x0,x1,z0,z1):c_,s_=math.cos(a),math.sin(a);k=min((x1-RC[0])/max(c_,1e-6) if c_>0 else (x0-RC[0])/min(c_,-1e-6),(z1-RC[2])/max(s_,1e-6) if s_>0 else (z0-RC[2])/min(s_,-1e-6));return RC[0]+c_*k,RC[2]+s_*k
for sd,y_ in((0,RY_-.35),(1,RY_+.35)):
    b=len(g.v)
    for i in range(n_):a=2*math.pi*(i+.5)/n_;x_,z_=rect(a,-4.7,4.7,0,ZT+.4);g.v+=[(RC[0]+RR*math.cos(a),y_,RC[2]+RR*math.sin(a)),(x_,y_,z_)]
    for i in range(n_):j=(i+1)%n_;f=(b+2*i,b+2*i+1,b+2*j+1,b+2*j);g.f.append(f if sd==0 else f[::-1])
mesh('rosewall',g.v,g.f,W['lime'])
g=Geo()
for r_,w_,d_ in((RR+.10,.20,.62),(RR+.52,.13,.50)):
    P=[(RC[0]+r_*math.cos(a),RY_,RC[2]+r_*math.sin(a)) for a in np.linspace(0,2*math.pi,49)];v_,f_=rig.tube(P,[(w_,d_)]*49,(0,1,0),8,False,.7);g.add((v_.tolist(),f_),None)
q=random.Random(9)
for i in range(12):   # snapped tracery round the hole
    a=2*math.pi*i/12+.13;L_=q.uniform(.35,1.05);p0=np.array([RC[0]+RR*math.cos(a),RY_,RC[2]+RR*math.sin(a)]);d=np.array([-math.cos(a),0,-math.sin(a)]);g.add(tubev([p0,p0+d*L_*.8,p0+d*L_],[(.10,.13),(.085,.12),(.02,.08)],(0,1,0),6))
    if i%3!=1:e=p0+d*L_*.35;t_=np.array([-math.sin(a),0,math.cos(a)]);g.add(tubev([e,e+t_*.45+d*.10,e+t_*.75+d*.02],[(.06,.09),(.055,.08),(.01,.05)],(0,1,0),6))
mesh('tracery',g.v,g.f,W['limes'],.025)
g=[Geo(),Geo(),Geo()]
for i in range(30):   # stained glass still hanging in the frame
    a=2*math.pi*i/30+q.uniform(-.05,.05);r0=RR-.02;r1=RR-q.uniform(.25,.95);w0=q.uniform(.07,.13);P=[(r0,a-w0),(r0,a+w0),(r1+.15,a+w0*.5),(r1,a+q.uniform(-.05,.05)),(r1+.25,a-w0*.7)];G_=g[i%3];b=len(G_.v);G_.v+=[(RC[0]+r_*math.cos(b_),RY_+.02,RC[2]+r_*math.sin(b_)) for r_,b_ in P];G_.f.append(tuple(range(b,b+5)))
for k,c_ in zip(range(3),('#DC2626','#F59E0B','#2563EB')):GL['sg%d'%k]=emit('g_sg%d'%k,c_,1.1);mesh('sglass',g[k].v,g[k].f,GL['sg%d'%k],.018)
g=Geo();ga=Geo()
for x in(-3.6,-1.8,0,1.8):arch(g,(x+.1,RY_+.38),(x+1.7,RY_+.38),1.6,1.,.09,.12,7);g.add(tubev([(x+.1,RY_+.42,.3),(x+.1,RY_+.42,1.6)],[.10]*2,(1,0,0),8))
g.box(0,RY_+.42,3.45,9.2,.34,.26).box(0,RY_+.5,.18,9.2,.5,.36);g.box(0,RY_-.42,3.3,9.4,.4,.3).box(0,RY_-.42,12.2,9.4,.4,.3);mesh('blind',g.v,g.f,W['limes'],.025)
g=Geo()   # buttresses beside the window, and the iron gargoyle beam above it
for sx_ in(-1,1):
    for z0,z1,d_ in((-14,3,1.5),(3,9.,1.1),(9,14.5,.75)):g.box(sx_*5.1,RY_-d_/2,(z0+z1)/2,1.0,d_,z1-z0)
    g.add(([(sx_*5.1+a*.5,RY_-.75+.75*b,14.5) for a,b in((-1,0),(1,0),(1,1),(-1,1))]+[(sx_*5.1,RY_-.3,17.)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)]))
mesh('butt',g.v,g.f,W['lime'],.03)
GB=np.array([1.6,RY_-3.1,13.0]);g=Geo();g.box(1.6,RY_-1.3,13.0,.30,3.4,.34).box(1.6,RY_-3.0,13.0,.52,.5,.52);g.add(tubev([(1.6,RY_-.4,11.6),(1.6,RY_-2.4,12.8)],[.11]*2,(1,0,0),6));g.add(tubev([(1.6,RY_-3.0,13.15),(1.6,RY_-3.5,13.5),(1.6,RY_-4.0,13.35),(1.6,RY_-4.25,13.1)],[(.24,.26),(.30,.30),(.22,.20),(.06,.05)],(1,0,0),8,True))
for s_ in(-1,1):g.add(tubev([(1.6+s_*.14,RY_-3.45,13.7),(1.6+s_*.24,RY_-3.35,14.02),(1.6+s_*.20,RY_-3.1,14.2)],[.07,.05,.01],(1,0,0),6));g.add(([(1.6+s_*.2,RY_-2.9,13.3),(1.6+s_*1.0,RY_-2.5,14.1),(1.6+s_*1.15,RY_-2.3,13.4),(1.6+s_*.7,RY_-2.4,12.9),(1.6+s_*.2,RY_-2.7,12.9)]+[(1.6+s_*.2,RY_-2.84,13.3),(1.6+s_*1.0,RY_-2.44,14.1),(1.6+s_*1.15,RY_-2.24,13.4),(1.6+s_*.7,RY_-2.34,12.9),(1.6+s_*.2,RY_-2.64,12.9)],[(0,1,2,3,4),(9,8,7,6,5)]))
mesh('gargoyle',g.v,g.f,W['ironb'],.03)
g=Geo();q=random.Random(5)
def rockv(c,s,q,fl=.8):v_=np.array([(-1,-1,-1),(1,-.8,-1),(.7,1,-1),(-.8,.9,-1),(-.7,-.8,1),(.8,-.9,.9),(.9,.7,1),(-.9,.6,.8)],float)*np.array([[q.uniform(.6,1.1) for _ in range(3)] for _ in range(8)])*np.array([1,.8,fl*.7])*s;M=rig.RZ(q.uniform(0,6.28));return (v_@M.T+np.array(c)).tolist(),[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
for i in range(60):
    a=q.uniform(0,6.28);R_=q.uniform(6.6,9.6);s_=q.uniform(.08,.42)
    if abs(math.atan2(math.sin(a),math.cos(a)))<.32:continue
    g.add(rockv((R_*math.cos(a),R_*math.sin(a),s_*.4),s_,q))
mesh('rubble',g.v,g.f,W['limes'],.02)
# pillar 0 (at +X): whole, or smashed through
def part(name,fn,mat,ink=.03):g=Geo();fn(g);o=mesh(name,g.v,g.f,mat,ink);return o
def p_whole(g):pillarg(g,None,RN_,0,0,PH);baseg(g,RN_,0,0);capg(g,RN_,0,PH)
P0A=[part('p0a',p_whole,W['limes'])]
def p_low(g):
    baseg(g,RN_,0,0);n=14;q=random.Random(3)
    for r_,cx,cy in [(.46,0,0)]+[(.155,.44*math.cos(k*math.pi/3+.3),.44*math.sin(k*math.pi/3+.3)) for k in range(6)]:
        v=[];m=n if r_>.3 else 7
        for zz in(0,1):
            for j in range(m):a=2*math.pi*j/m;v.append((RN_+cx+r_*math.cos(a),cy+r_*math.sin(a),.5 if zz==0 else q.uniform(1.0,1.55)))
        v.append((RN_+cx,cy,1.15));g.add((v,[(j,(j+1)%m,m+(j+1)%m,m+j) for j in range(m)]+[(m+j,m+(j+1)%m,2*m) for j in range(m)]))
    capg(g,RN_,0,PH);
    for r_,cx,cy in [(.46,0,0)]+[(.155,.44*math.cos(k*math.pi/3+.3),.44*math.sin(k*math.pi/3+.3)) for k in range(6)]:
        v=[];m=n if r_>.3 else 7
        for zz in(0,1):
            for j in range(m):a=2*math.pi*j/m;v.append((RN_+cx+r_*math.cos(a),cy+r_*math.sin(a),PH if zz==0 else q.uniform(4.4,5.2)))
        v.append((RN_+cx,cy,4.9));g.add((v,[(j,m+j,m+(j+1)%m,(j+1)%m) for j in range(m)]+[(m+(j+1)%m,m+j,2*m) for j in range(m)]))
P0B=[part('p0b',p_low,W['limes'])]
def broken(b):
    for o in P0A:o.hide_render=b
    for o in P0B:o.hide_render=not b
# ---- the outer ledge at +X, hanging over the clouds
CUR[0]='ledge';q=random.Random(12);LX=15.4
edge=[(9.6,-3.6),(12.2,-3.75),(13.4,-3.2),(14.3,-3.0),(14.9,-2.2),(15.6,-1.6),(15.2,-.9),(15.5,-.2),(15.25,.5),(15.7,1.2),(14.9,1.9),(14.6,2.7),(13.3,3.1),(12.1,3.7),(9.6,3.6)]
def slab(name,E,z,th,mat,ink=.03,top=None):
    n=len(E);cx=np.mean([e[0] for e in E]);cy=np.mean([e[1] for e in E]);v=[(cx,cy,z)]+[(x,y,z) for x,y in E]+[(cx+(x-cx)*q.uniform(.80,.95),cy+(y-cy)*q.uniform(.80,.95),z-th*q.uniform(.7,1.2)) for x,y in E]+[(cx,cy,z-th*1.1)];F=[(0,1+i,1+(i+1)%n) for i in range(n)]
    o1=mesh(name+'t',v[:n+1],F,top or mat);F2=[(1+(i+1)%n,1+i,1+n+i,1+n+(i+1)%n) for i in range(n)]+[(1+2*n,1+n+(i+1)%n,1+n+i) for i in range(n)];return o1,mesh(name,v,F2,mat,ink)
slab('ledge',edge,0.,1.5,W['lime2'],.04,W['marble'])
g=Geo()
for x,y,h in((10.6,3.45,.95),(11.5,3.5,.70),(12.6,3.25,.95)):g.add(tubev([(x,y,0),(x,y,h*.5),(x,y,h)],[.15,.10,.14],(1,0,0),8))
g.box(10.9,3.47,1.04,1.3,.36,.20);[g.add(rockv((q.uniform(10,14),q.choice((-1,1))*q.uniform(1.9,2.8),.08),q.uniform(.08,.26),q)) for _ in range(20)];mesh('balus',g.v,g.f,W['limes'],.025)
g=Geo()
for y in(-2.4,0,2.4):g.add(tubev([(10.2,y,-3.6),(12.6,y,-1.3)],[(.28,.35)]*2,(0,1,0),6))
mesh('corbel',g.v,g.f,W['limed'],.03)
# ---- TIER 2: the clockwork shaft
CUR[0]='shaft';g=Geo();gi=Geo();Z2=(13.7,20.,26.5,33.)
for i in range(PN):
    x,y=pp_[i];M=rig.RZ(math.atan2(y,x));gbox(g,(x*1.03,y*1.03,(13.7+33.)/2),(1.1,1.0,33.-13.7),M)
for z in Z2[1:]:
    v,f=lathe([(8.5,z-.35),(8.4,z-.2),(8.4,z+.2),(8.6,z+.4),(10.1,z+.4),(10.3,z+.1),(10.1,z-.35),(8.5,z-.35)],36);o_=len(g.v);g.v+=v;g.f+=[tuple(i+o_ for i in q_) for q_ in f]
mesh('piers',g.v,g.f,W['lime'],.04);g=Geo()
for z in(13.7,20.,26.5):
    for i in range(PN):arch(g,np.array(pp_[i])*1.02,np.array(pp_[(i+1)%PN])*1.02,z+3.0,.72,.16,.22,6)
mesh('lancets',g.v,g.f,W['limes'],.025)
def truss(g,a,b,h=.8,w=.13):
    a=np.array(a,float);b=np.array(b,float);L=np.linalg.norm(b-a);u=(b-a)/L;s=np.cross(u,[0,0,1.]);U_=np.array([0,0,h]);n=max(3,int(L/1.3));tb=lambda p,q_,r_:g.add(tubev([p,q_],[(r_,r_)]*2,tuple(s),4,False,1.))
    for of in(-.28,.28):
        o=s*of;tb(a+o,b+o,w);tb(a+o+U_,b+o+U_,w)
        for k in range(n):p=a+u*L*k/n+o;r_=a+u*L*(k+1)/n+o;(tb(p,r_+U_,w*.6),tb(p+U_,r_,w*.6))
for a,b in(((-8.6,-2.6,16.6),(8.6,-2.6,16.6)),((-8.6,3.4,19.2),(8.6,3.4,19.2)),):truss(gi,a,b)
mesh('truss',gi.v,gi.f,W['ironb'],.022);gi=Geo();CUR[0]='trussup'
for a,b in(((-3.4,-8.4,22.6),(-3.4,8.4,22.6)),((8.,-3.6,24.8),(-8.,2.6,24.8)),((3.6,-8.4,27.6),(3.6,8.4,27.6))):truss(gi,a,b)
mesh('truss2',gi.v,gi.f,W['ironb'],.022);CUR[0]='shaft'
# gears
def gear(name,c,R_,n,th,ax,sp,ph=0.,spokes=6):
    q_=[];V=[]
    for i in range(n):
        for da,r_ in((0.,.90),(.22,.905),(.32,1.),(.68,1.),(.78,.905)):q_.append((2*math.pi*(i+da)/n,R_*r_))
    m=len(q_);ri=R_*.68
    for z in(-th/2,th/2):
        for a,r_ in q_:V+=[(r_*math.cos(a),r_*math.sin(a),z),(ri*math.cos(a),ri*math.sin(a),z)]
    F=[];ix=lambda s,i,k:s*2*m+2*(i%m)+k
    for i in range(m):F+=[(ix(1,i,0),ix(1,i+1,0),ix(1,i+1,1),ix(1,i,1)),(ix(0,i,1),ix(0,i+1,1),ix(0,i+1,0),ix(0,i,0)),(ix(0,i,0),ix(0,i+1,0),ix(1,i+1,0),ix(1,i,0)),(ix(1,i,1),ix(1,i+1,1),ix(0,i+1,1),ix(0,i,1))]
    g=Geo();g.v=[tuple(v) for v in V];g.f=F;g2=Geo()
    for k in range(spokes):a=2*math.pi*k/spokes;d=np.array([math.cos(a),math.sin(a),0]);s_=np.array([-d[1],d[0],0]);Q=[d*R_*.10,d*R_*.40,d*R_*.71];g.add(tubev(Q,[(R_*.075,th*.36),(R_*.045,th*.32),(R_*.070,th*.36)],tuple(np.cross(d,s_)),4,False,1.) if 0 else tubev(Q,[(R_*.075,th*.36),(R_*.045,th*.32),(R_*.070,th*.36)],(0,0,1),6,False,.9))
    g.add(tubev([(0,0,-th*.75),(0,0,th*.75)],[R_*.17]*2,(1,0,0),18))
    for r_,w_ in((.74,.022),(.865,.018)):
        for s_ in(-1,1):v,f=rig.ring(np.array([0,0,s_*th*.5]),R_*r_,R_*w_,np.eye(3),40,5);g2.v+=[tuple(x) for x in v];b=len(g2.v)-len(v);g2.f+=[tuple(i+b for i in t) for t in f]
    for s_ in(-1,1):v,f=tubev([(0,0,s_*th*.70),(0,0,s_*th*.98)],[R_*.10,R_*.08],(1,0,0),14);g2.add((v,f))
    for k in range(spokes):a=2*math.pi*(k+.5)/spokes;[g2.add(tubev([(R_*.80*math.cos(a+d_),R_*.80*math.sin(a+d_),s_*th*.48),(R_*.80*math.cos(a+d_),R_*.80*math.sin(a+d_),s_*th*.60)],[R_*.020]*2,(1,0,0),8)) for s_ in(-1,1) for d_ in(-.2,0,.2)]
    O=[mesh(name,g.v,g.f,W['brnz'],min(.035,.012+R_*.006)),mesh(name+'2',g2.v,g2.f,W['brnz2'],.012)];z=rig.nz(ax);x=rig.nz(np.cross([.13,.97,.2],z));M=np.stack([x,np.cross(z,x),z],1);MOV[name]=dict(o=O,c=np.array(c,float),M=M,sp=sp,ph=ph,R=R_,th=th);return MOV[name]
gear('G0',(0,-2.6,14.6),4.3,26,.55,(0,0,1),.55);gear('G1',(5.0,3.6,17.6),3.2,20,.5,(0,0,1),-.75,.1);gear('G2',(-4.6,4.2,20.6),3.5,22,.5,(0,0,1),.65,.2)
gear('V0',(0,8.0,19.),5.4,30,.7,(0,1,0),.40);gear('V1',(-6.6,5.2,25.2),3.4,20,.6,(.7,-.7,0),-.62,.1);gear('V2',(6.9,4.6,25.),3.8,22,.6,(-.75,-.66,0),.55,.3);gear('V3',(-8.2,-1.,17.8),3.0,18,.55,(1,0,0),-.7);gear('V4',(8.2,-1.6,20.),3.4,20,.55,(-1,0,0),.62)
# bells
BPR=[(.0,1.02),(.20,1.02),(.34,.95),(.44,.80),(.50,.55),(.56,.20),(.66,-.16),(.80,-.46),(.96,-.66),(1.0,-.74),(.97,-.80),(.86,-.78),(.74,-.50),(.58,-.10),(.46,.40),(.30,.78),(.0,.84)]
def bell(name,h,s,axis=(1,0,0),amp=.15,sp=1.6,ph=0.,L_=.55):   # h: pivot, s: size
    top=-L_;g=Geo();v,f=lathe([(r_*s,(z_-1.02)*s+top) for r_,z_ in BPR],32);g.v=v;g.f=f;g2=Geo()
    for zz,rr,w_ in((-.62,.945,.045),(-.40,.79,.030),(.42,.535,.030),(.56,.505,.022)):v,f=rig.ring(np.array([0,0,(zz-1.02)*s+top]),rr*s,w_*s,np.eye(3),32,6);b=len(g2.v);g2.v+=[tuple(x) for x in v];g2.f+=[tuple(i+b for i in t) for t in f]
    g3=Geo();g3.add(tubev([(0,0,.05),(0,0,top)],[.09*s+.03]*2,(1,0,0),8));v,f=rig.ring(np.array([0,0,top+.02]),.15*s,.045*s,rig.RX(math.pi/2),14,6);g3.add(([tuple(x) for x in v],f));g3.add(tubev([(0,0,top-.2*s),(0,0,top-1.72*s)],[.04*s,.05*s],(1,0,0),6));v,f=rig.sphere(np.array([0,0,top-1.80*s]),.15*s,np.eye(3),8,12);g3.add(([tuple(x) for x in v],f))
    O=[mesh(name,g.v,g.f,W['brnz'],.03,True),mesh(name+'2',g2.v,g2.f,W['brnz2'],.012,True),mesh(name+'3',g3.v,g3.f,W['ironb'],.014)]
    for o in O:o.location=h
    MOV[name]=dict(o=O,h=np.array(h,float),ax=rig.nz(axis),amp=amp,sp=sp,ph=ph,s=s,L=L_);return MOV[name]
CUR[0]='bells';bell('B0',(0,1.6,13.0),1.25,(1,0,0),.12,1.5);bell('B1',(-4.2,-1.5,12.4),.95,(0,1,0),.15,1.8,1.);bell('B2',(4.4,-.4,12.6),1.05,(0,1,0),.13,1.65,2.)
g=Geo();g.box(0,1.6,13.15,17.,.42,.42).box(-4.2,0,12.62,.34,15.6,.36).box(4.4,0,12.82,.34,15.4,.36);mesh('bbeam',g.v,g.f,W['woodb'],.03)
CUR[0]='shaft';bell('B3',(2.4,2.2,25.2),1.7,(1,0,0),.16,1.3,.5,.5);bell('B4',(-3.4,-4.6,22.9),1.25,(0,1,0),.18,1.5,1.7,.5)
# hanging iron chains
def linkg(g,c,d,s,k,L_=.17,w=.075,r_=.026):   # one oval link
    d=rig.nz(d);x=rig.nz(np.cross(d,s));x=x*math.cos(k*math.pi/2)+np.cross(d,x)*math.sin(k*math.pi/2);P=[c+d*(L_*.5*math.sin(a)*(1. if abs(math.sin(a))<.7 else 1.))+x*w*.5*math.cos(a)*1.25 for a in np.linspace(0,2*math.pi,11)[:-1]];n_=np.cross(d,x);m=5;V=[]
    for i,a in enumerate(np.linspace(0,2*math.pi,11)[:-1]):
        o=rig.nz(P[i]-c)
        for j in range(m):b=2*math.pi*j/m;V.append(tuple(P[i]+(o*math.cos(b)+n_*math.sin(b))*r_))
    b0=len(g.v);g.v+=V;g.f+=[(b0+i*m+j,b0+i*m+(j+1)%m,b0+((i+1)%10)*m+(j+1)%m,b0+((i+1)%10)*m+j) for i in range(10) for j in range(m)]
def chainobj(name,h,L_,s=1.,amp=.08,ph=0.):
    g=Geo();n=int(L_/(.34*s))
    for i in range(n):linkg(g,np.array([0,0,-.34*s*(i+.5)]),np.array([0,0,1.]),np.array([.3,.9,.1]),i%2,.44*s,.24*s,.045*s)
    o=mesh(name,g.v,g.f,W['ironb'],.012*s**.5);o.location=h;MOV[name]=dict(o=[o],h=np.array(h,float),ax=np.array([1.,0,0]),amp=amp,sp=1.1,ph=ph,s=s,L=0);return o
CUR[0]='bells'
for i,(x,y,z,L_) in enumerate(((-2.6,4.9,13.2,5.5),(2.8,5.4,13.2,6.5),(-6.6,2.2,13.2,5.),(6.4,-4.4,13.2,4.6),(-5.6,-4.6,13.2,5.6),(1.4,-5.6,13.2,3.6),(6.8,3.2,13.2,5.2))):chainobj('CH%d'%i,(x,y,z),L_,1.35,.05,i*1.1)
CUR[0]='shaft'
for i,(x,y,z,L_) in enumerate(((-1.8,-6.2,27.,9.),(2.2,6.4,27.,8.),(-6.4,-3.4,26.5,10.),(6.2,-5.0,26.5,9.),(.8,.5,33.,8.))):chainobj('CI%d'%i,(x,y,z),L_,1.5,.06,i*1.7)
# ---- TIER 3: the open belfry, z = 40
CUR[0]='spire';ZS=40.;q=random.Random(23);E_=[(r_*math.cos(a),r_*math.sin(a)) for i in range(26) for a in(2*math.pi*i/26,) for r_ in(7.4*q.uniform(.90,1.03) if not 5<i<9 else 7.4*q.uniform(.80,.9),)]
slab('sp',E_,ZS,1.3,W['lime2'],.05,W['marble']);mesh('spbody',*lathe([(6.0,ZS-1.),(5.6,ZS-2.2),(5.4,ZS-3.),(5.4,ZS-40)],32),W['lime'],.05)
g=Geo()
for r_,w_ in((2.4,.10),(5.4,.12)):
    n_=60;v=[(rr*math.cos(2*math.pi*i/n_),rr*math.sin(2*math.pi*i/n_),ZS+.006) for i in range(n_) for rr in(r_-w_,r_+w_)];b=len(g.v);g.v+=v;g.f+=[(b+2*i,b+2*i+1,b+(2*i+3)%(2*n_),b+(2*i+2)%(2*n_)) for i in range(n_)]
mesh('spin',g.v,g.f,W['brnz']);g=Geo();gt=Geo()
for i in range(22):   # broken parapet
    a=2*math.pi*(i+.5)/22;h=q.choice((.0,.35,.55,.85,.85,1.0));
    if h<=0 or 4<i<8:continue
    M=rig.RZ(a);gbox(g,(6.62*math.cos(a),6.62*math.sin(a),ZS+h/2),(.42,1.55,h),M@rig.RX(q.uniform(-.03,.03)))
    if h>.8:gbox(g,(6.62*math.cos(a),6.62*math.sin(a),ZS+h+.09),(.58,1.62,.18),M)
for i in range(4):   # corner posts carry the bell frame; two have lost their tops
    a=math.pi/4+i*math.pi/2;x,y=6.0*math.cos(a),6.0*math.sin(a);M=rig.RZ(a);h=6.2;gbox(g,(x,y,ZS+h/2),(.85,.85,h),M);gbox(gt,(x,y,ZS+.35),(1.15,1.15,.7),M);gbox(gt,(x,y,ZS+h+.1),(1.1,1.1,.28),M)
    if i in(1,2):v=[tuple(np.array([x,y,ZS+h+.24])+M@np.array([sx_*.42,sy_*.42,0])) for sx_,sy_ in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x,y,ZS+h+2.6)];gt.add((v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)]))
    else:gt.add(rockv((x,y,ZS+h+.4),.4,q))
for i in range(44):a=q.uniform(0,6.28);R_=q.uniform(4.6,6.6);s_=q.uniform(.06,.28);gt.add(rockv((R_*math.cos(a),R_*math.sin(a),ZS+s_*.4),s_,q))
mesh('parapet',g.v,g.f,W['lime'],.03);mesh('spst',gt.v,gt.f,W['limes'],.025);g=Geo();s2=6*math.sqrt(.5)
for y in(-s2,s2):g.box(0,y,ZS+6.0,9.4,.36,.40)
for x in(-s2,0,s2):g.box(x,0,ZS+6.36,.34,9.4,.36)
mesh('frame',g.v,g.f,W['woodb'],.03);bell('S0',(0,1.9,ZS+6.2),1.35,(1,0,0),.20,1.7,0.,.45);bell('S1',(-3.7,-1.2,ZS+6.0),1.05,(0,1,0),.22,1.95,1.2,.45);bell('S2',(3.7,-.8,ZS+6.0),1.12,(0,1,0),.22,1.85,2.3,.45)
CUR[0]='peak';g=Geo();q=random.Random(31)   # the last jagged tooth of the spire
for i,(x,y,z,s_) in enumerate(((0,0,.30,.80),(.75,.35,.15,.60),(-.80,.2,.18,.62),(.1,.8,.1,.7),(.45,-.55,.05,.42),(-.5,-.55,.02,.40))):g.add(rockv((x,6.0+y,ZS+z),s_,q,1.2))
g.box(0,6.0,ZS+.52,1.05,.95,.34);mesh('peakst',g.v,g.f,W['limes'],.025);PEAK=np.array([0,6.0,ZS+.69])
def rotto(o,M):o.rotation_euler=Matrix(M.tolist()).to_euler()
def machines(w,k=1.,sw=None):   # turn the gears, swing the bells and chains. sw: extra swing {name:angle}
    sw=sw or {}
    for n_,d in MOV.items():
        if 'M' in d:
            M=d['M']@rig.RZ(d['ph']+w*d['sp']*k)
            for o in d['o']:o.location=d['c'];rotto(o,M)
        else:
            a=d['amp']*math.sin(w*d['sp']+d['ph'])+sw.get(n_,sw.get('*',0.)*math.sin(w*3.1+d['ph']));x=d['ax'];K_=np.array([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]]);M=np.eye(3)+math.sin(a)*K_+(1-math.cos(a))*K_@K_;d['p']=d['h']+M@np.array([0,0,-(d['L']+1.0*d['s'])])
            for o in d['o']:rotto(o,M)
VIS=[None]
def showsets(names,b0):
    key=(tuple(sorted(names)),b0)
    if VIS[0]==key:return
    VIS[0]=key
    for k,L_ in SETS.items():
        for o in L_:o.hide_render=k not in names
    if 'nave' in names:broken(b0)
    else:
        for o in P0A+P0B:o.hide_render=True
print('tower',sum(len(o.data.vertices) for L_ in SETS.values() for o in L_))
mesh=_mesh0
w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0]);SKY=n.new('ShaderNodeValToRGB');l.new(sx.outputs[2],SKY.inputs[0]);E=SKY.color_ramp.elements;E[0].position=0;E[1].position=.09
for p in(.22,.45,.9):E.new(p)
l.new(SKY.outputs[0],n['Background'].inputs[0]);BG=n['Background']
Z0=(0,0,0)
MOOD=dict(
 day=dict(sky=['#ffe6ae','#ffeac0','#b4def0','#54bff6','#2a9fea'],fog='#fbe7c4',amb0=(.33,.31,.46),amb1=(.46,.46,.58),sunc=(.74,.62,.40),backc=(.05,.06,.08),neonc=Z0,stagec=Z0,key2c=Z0,cl=(1,1,1)),
 high=dict(sky=['#ffe9b4','#fff0cc','#a6dcf6','#45b8f5','#1f95e6'],fog='#fdecc8',amb0=(.36,.35,.50),amb1=(.48,.49,.62),sunc=(.76,.64,.42),backc=(.06,.07,.09),neonc=Z0,stagec=Z0,key2c=Z0,cl=(1,1,1)),
 shaft=dict(sky=['#ffe0a0','#ffe4b0','#d8e0d8','#7cc8ee','#3aa6e8'],fog='#f6d8a0',fm=1.1,amb0=(.28,.23,.32),amb1=(.40,.35,.40),sunc=(.78,.58,.32),backc=(.10,.06,.02),neonc=Z0,stagec=Z0,key2c=Z0,cl=(1,1,1)),
 grav=dict(sky=['#f58a86','#e8748a','#b4648e','#7e5a96','#54508e'],fog='#d8788a',amb0=(.32,.17,.26),amb1=(.44,.30,.40),sunc=(.46,.28,.26),backc=(.12,.02,.05),neonc=Z0,stagec=(.55,.06,.14),key2c=Z0,cl=(1.,.72,.78)),
 gold=dict(sky=['#fff0a8','#ffd968','#ffba48','#f48a38','#c85c30'],fog='#ffd070',amb0=(.42,.24,.18),amb1=(.60,.42,.28),sunc=(.60,.42,.20),backc=(.14,.07,.02),neonc=Z0,stagec=(.70,.34,.06),key2c=Z0,cl=(1.,.90,.70)),
 stop=dict(sky=['#6a5a86','#5a5084','#463f74','#322f5e','#221f48'],fog='#5a4c78',amb0=(.12,.09,.18),amb1=(.20,.15,.28),sunc=(.24,.16,.22),backc=Z0,neonc=Z0,stagec=(.5,.26,.04),key2c=Z0,cl=(.42,.36,.56)),
 memo=dict(sky=['#ffd58a','#ffc870','#f0a850','#c87838','#8a4a28'],fog='#f0b060',amb0=(.26,.16,.10),amb1=(.40,.26,.16),sunc=(.52,.34,.14),backc=(.06,.03,.01),neonc=Z0,stagec=(.30,.16,.04),key2c=Z0,cl=(1.,.80,.55)),
 web=dict(sky=['#8a5a34','#744a30','#583a2c','#3c2a28','#261d24'],fog='#6a4830',amb0=(.12,.08,.07),amb1=(.19,.13,.11),sunc=(.24,.15,.08),backc=(.04,.02,.01),neonc=Z0,stagec=(.40,.20,.04),key2c=Z0,cl=(.55,.42,.32)),
 end=dict(sky=['#fff2c0','#fff0b8','#ffe08c','#a8d8ec','#4cb6f2'],fog='#ffeec0',amb0=(.36,.32,.44),amb1=(.48,.45,.52),sunc=(.78,.64,.38),backc=(.12,.09,.05),neonc=Z0,stagec=Z0,key2c=Z0,cl=(1.,.97,.90)))
def lerpc(a,b,t):return tuple(x+(y-x)*t for x,y in zip(rgb(a) if isinstance(a,str) else tuple(a)+(1,)*(len(a)==3),rgb(b) if isinstance(b,str) else tuple(b)+(1,)*(len(b)==3)))
def mood(a,b=None,t=0):
    A_,B_=MOOD[a],MOOD[b or a];cloudtint([x+(y-x)*t for x,y in zip(A_['cl'],B_['cl'])])
    for i in range(5):E[i].color=lerpc(A_['sky'][i],B_['sky'][i],t)
    fc=lerpc(A_['fog'],B_['fog'],t)
    for s in FG:s.default_value=fc
    fm=A_.get('fm',1.)+(B_.get('fm',1.)-A_.get('fm',1.))*t
    for mr_,mx_ in FR:mr_.inputs[4].default_value=mx_*fm
    for k in('amb0','amb1','sunc','backc','neonc','stagec','key2c'):_n[k].outputs[0].default_value=lerpc(A_[k],B_[k],t)
