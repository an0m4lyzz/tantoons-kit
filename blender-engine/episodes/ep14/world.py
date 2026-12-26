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
def wetfloor():
    m,n,l=newm('floor');g=n.new('ShaderNodeNewGeometry');vo=n.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=.62;l.new(g.outputs['Position'],vo.inputs[0]);vc=n.new('ShaderNodeTexVoronoi');vc.inputs['Scale'].default_value=.62;l.new(g.outputs['Position'],vc.inputs[0]);bw=n.new('ShaderNodeSeparateColor');l.new(vc.outputs['Color'],bw.inputs[0])
    no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.4;no.inputs['Detail'].default_value=5;l.new(g.outputs['Position'],no.inputs[0]);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';l.new(bw.outputs[0],a.inputs[0]);a.inputs[1].default_value=.55;l.new(no.outputs[0],a.inputs[2]);cr=n.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].position=.45;e[1].position=.92;e[0].color=rgb('#4a5870');e[1].color=rgb('#7d8ca6');l.new(a.outputs[0],cr.inputs[0])
    mr=n.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';l.new(vo.outputs['Distance'],mr.inputs[0]);mr.inputs[1].default_value=.012;mr.inputs[2].default_value=.045;x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(mr.outputs[0],x.inputs[0]);x.inputs[6].default_value=rgb('#27303f');l.new(cr.outputs[0],x.inputs[7]);em=setshade(n,l,x.outputs[2])
    # puddles: a mirror with moving ripples
    pn=n.new('ShaderNodeTexNoise');pn.inputs['Scale'].default_value=.42;pn.inputs['Detail'].default_value=2;l.new(g.outputs['Position'],pn.inputs[0]);pm=n.new('ShaderNodeMapRange');pm.interpolation_type='SMOOTHSTEP';l.new(pn.outputs[0],pm.inputs[0]);pm.inputs[1].default_value=.47;pm.inputs[2].default_value=.52;pm.inputs[3].default_value=.10;pm.inputs[4].default_value=.74
    rp=n.new('ShaderNodeTexNoise');rp.noise_dimensions='4D';rp.inputs['Scale'].default_value=5.5;rp.inputs['Detail'].default_value=1.;l.new(g.outputs['Position'],rp.inputs[0]);rv=n.new('ShaderNodeValue');rv.name='rip';l.new(rv.outputs[0],rp.inputs['W']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=.05;l.new(rp.outputs[0],bp.inputs['Height'])
    gl=n.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=0.;gl.inputs[0].default_value=(.92,.96,1.,1);l.new(bp.outputs[0],gl.inputs['Normal']);mx=n.new('ShaderNodeMixShader');l.new(pm.outputs[0],mx.inputs[0]);l.new(em.outputs[0],mx.inputs[1]);l.new(gl.outputs[0],mx.inputs[2])
    o=fogged(m,n,l,mx,9.,34.,.90);return m
W['floor']=wetfloor();W['bam']=fpbr('bam','#4f9a68',.5,.10,1.6);W['bamn']=fpbr('bamn','#b5d6a4');W['bamf']=fpbr('bamf','#3f7f62');W['leaf']=fpbr('leaf','#4fa565');W['leaf2']=fpbr('leaf2','#2f7a55');W['moss']=fpbr('moss','#3c6a4c',.9,.20,2.2);W['wood']=fpbr('wood','#6b4634',.7,.14,2.4);W['wood2']=fpbr('wood2','#4a3029',.7,.12,2.4);W['roof']=fpbr('roof','#3a4a6c',.6,.08);W['stonew']=fpbr('stonew','#7b8798',.8,.16,2.);W['mossy']=fpbr('mossy','#5b7f5c',.9,.2,3.)
GL['paper']=emit('g_paper','#ffd27a',1.0);GL['paper2']=emit('g_paper2','#ffb84e',.95);GL['pap3']=emit('g_pap3','#e89a3a',.9);GL['ink']=GL['black']
def mst(m,near,far,mx):pass
# ---- ground
mesh('ground',[(0,0,0)]+[(60*math.cos(2*math.pi*i/64),60*math.sin(2*math.pi*i/64),0) for i in range(64)],[(0,1+i,1+(i+1)%64) for i in range(64)],W['floor'])
def openz(x,y):   # how far a point is from the paved clearing (0 inside)
    d1=math.hypot(x,y)-5.0;d2=max(abs(x)-2.5,y-13.);d3=max(abs(x)-5.6,abs(y-17)-6.);return min(d1,d2,d3)
q=random.Random(3);N_=84;v=[];ext=34.
for i in range(N_):
    for j in range(N_):
        x=-ext+2*ext*i/(N_-1);y=-ext+2*ext*j/(N_-1);o=openz(x,y)+.35*math.sin(x*1.7+y*.6)+.3*math.sin(y*2.1-x);v.append((x+q.uniform(-.12,.12),y+q.uniform(-.12,.12),-.06+min(.34,max(0,o)*.22)+(.07*math.sin(x*2.3)*math.cos(y*1.9) if o>.5 else 0)))
mesh('mossbed',v,[(i*N_+j,(i+1)*N_+j,(i+1)*N_+j+1,i*N_+j+1) for i in range(N_-1) for j in range(N_-1)],W['moss'],0,True)
g=Geo();q=random.Random(8);g2=Geo()
def rock(x,y,s,h):v_,f_=rig.sphere(np.zeros(3),1.,np.eye(3),6,9);v_=np.array([p*np.array([s*q.uniform(.85,1.15),s*q.uniform(.75,1.05),h*q.uniform(.85,1.1)]) for p in v_])+np.array([x,y,h*.25]);return v_.tolist(),f_
ROCKS=[]
for i in range(46):
    a=q.uniform(0,6.28);R_=q.uniform(5.3,8.);x,y=R_*math.cos(a),R_*math.sin(a)
    if i>18:x,y=random.Random(i).choice((-1,1))*q.uniform(2.9,3.6),q.uniform(-24,-4.5)
    if openz(x,y)<.2 or y>9:continue
    (g if i%2 else g2).add(rock(x,y,q.uniform(.18,.5),q.uniform(.14,.42)))
g2.add(rock(.55,-8.2,.62,.52))   # the mossy rock he vaults from
mesh('rocks',g.v,g.f,W['stonew'],.018);mesh('rocks2',g2.v,g2.f,W['mossy'],.018)
# ---- bamboo
CULM=[];q=random.Random(29)
while len(CULM)<190:
    r_=25*math.sqrt(q.random());a=q.uniform(0,6.28);x,y=r_*math.cos(a),r_*math.sin(a)
    if openz(x,y)<.35 or any((x-c['x'])**2+(y-c['y'])**2<(.55 if r_<11 else .9)**2 for c in CULM):continue
    CULM.append(dict(x=x,y=y,r=q.uniform(.055,.105),h=q.uniform(10.5,15),lx=q.uniform(-.8,.8),ly=q.uniform(-.8,.8),ph=q.uniform(0,6.28),sp=q.uniform(.40,.56),near=(openz(x,y)<4.6)))
for i in range(400):   # walls of bamboo along the path and round the clearing
    if len(CULM)>262:break
    if i%5<3:x,y=(1 if i%2 else -1)*q.uniform(2.9,4.6),q.uniform(-25,11.5)
    else:a=q.uniform(0,6.28);r_=q.uniform(5.3,7.);x,y=r_*math.cos(a),r_*math.sin(a)
    if openz(x,y)<.22 or any((x-c['x'])**2+(y-c['y'])**2<.42**2 for c in CULM) or (abs(x)<6 and y>10.5):continue
    CULM.append(dict(x=x,y=y,r=q.uniform(.060,.120),h=q.uniform(11,15.5),lx=q.uniform(-1.1,.5)*(1 if x>0 else -1),ly=q.uniform(-.8,.8),ph=q.uniform(0,6.28),sp=q.uniform(.42,.58),near=True))
def culmline(c,z):k=(z/12.)**2;return np.stack([c['x']+c['lx']*k,c['y']+c['ly']*k,z],1)
def leafv(o,d,L,w,s):   # one drooping blade, 6 points, 4 faces
    d=rig.nz(d);u=rig.nz(np.cross(d,s));dn=np.array([0,0,-1.]);m1=o+d*L*.30;m2=o+d*L*.66+dn*L*.07;t=o+d*L+dn*L*.22;return [o,m1+u*w,m1-u*w+dn*w*.4,m2+u*w*.72,m2-u*w*.72+dn*w*.3,t],[(0,2,1),(1,2,4,3),(3,4,5)]
def bunch(q,o,out,n,L=.40,w=.030):
    V_=[];F_=[]
    for i in range(n):
        d=rig.nz(out*q.uniform(.4,1.2)+np.array([q.uniform(-.8,.8),q.uniform(-.8,.8),q.uniform(-.75,.15)]));v_,f_=leafv(o+out*q.uniform(0,.35),d,L*q.uniform(.7,1.25),w*q.uniform(.8,1.2),np.array([q.uniform(-.4,.4),q.uniform(-.4,.4),1.]));k=len(V_);V_+=v_;F_+=[tuple(a+k for a in b) for b in f_]
    return V_,F_
class Swayer:   # bamboo that bends with the wind: vertices are refilled every frame
    def __init__(s,name,mats):s.name=name;s.mats=mats;s.V=[];s.F=[];s.M=[];s.own=[];s.n=0;s.lf=[]
    def add(s,v,f,mi,ci,lf=0.):
        s.V.append(np.asarray(v,float));s.F+=[tuple(a+s.n for a in b) for b in f];s.M+=[mi]*len(f);s.own+=[ci]*len(v);s.lf+=[lf]*len(v);s.n+=len(v)
    def make(s,ink=0):
        s.V=np.concatenate(s.V);s.own=np.array(s.own);s.lf=np.array(s.lf);s.o=mesh(s.name,s.V,s.F,s.mats[0],0,True);s.me=s.o.data
        for m in s.mats[1:]:s.me.materials.append(m)
        s.me.polygons.foreach_set('material_index',s.M)
        if ink:s.me.materials.append(INK);k=s.o.modifiers.new('i','SOLIDIFY');k.thickness=ink;k.offset=1;k.use_flip_normals=True;k.use_rim=False;k.material_offset=len(s.mats);s.q=k
        s.ph=np.array([c['ph'] for c in CULM])[s.own];s.k=(np.maximum(s.V[:,2],0)/10.)**2
    def set(s,t,amp,hide,gust=None):
        P=s.V.copy();a=np.sin(t*1.7+s.ph)*.6+np.sin(t*3.9+s.ph*2.3)*.25+.55;P[:,0]+=amp*s.k*a;P[:,1]+=amp*.45*s.k*np.sin(t*2.1+s.ph*1.7);P[:,2]+=s.lf*(.05+.05*amp)*np.sin(t*9+s.ph*5+s.V[:,0]*7+s.V[:,1]*5)*1.
        if gust is not None:   # pushed away from a point
            c,k=gust;d=P-np.asarray(c);r_=np.linalg.norm(d[:,:2],axis=1)+.5;f=k*s.k**.5*np.exp(-r_/7);P[:,0]+=d[:,0]/r_*f;P[:,1]+=d[:,1]/r_*f
        if hide:P[np.isin(s.own,list(hide)),2]-=80.
        s.me.vertices.foreach_set('co',P.astype(np.float32).ravel());s.me.update()
def buildculm(S_,i,c,sides,det):
    z=np.arange(.0,c['h'],c['sp']);r0=c['r'];Zs=[];Rs=[]
    for k,zz in enumerate(z):
        r_=r0*(1-.55*zz/c['h'])
        if det:Zs+=[zz-.020,zz,zz+.024];Rs+=[r_*.98,r_*1.17,r_*.97]
        else:Zs+=[zz,zz+.05];Rs+=[r_*1.12,r_*.97]
    Zs=np.array(Zs);P=culmline(c,Zs);an=np.linspace(0,6.2832,sides,endpoint=False);V_=(P[:,None]+np.stack([np.cos(an),np.sin(an),an*0],1)[None]*np.array(Rs)[:,None,None]).reshape(-1,3);n=len(Zs)
    for a in range(n-1):
        pass
    F_=[(a*sides+j,a*sides+(j+1)%sides,(a+1)*sides+(j+1)%sides,(a+1)*sides+j) for a in range(n-1) for j in range(sides)];b0=S_.n;S_.V.append(V_);S_.F+=[tuple(x+b0 for x in f) for f in F_];S_.M+=[(1 if det and a%3 in(0,1) else 0) for a in range(n-1) for j in range(sides)];S_.own+=[i]*len(V_);S_.lf+=[0.]*len(V_);S_.n+=len(V_)
    q=random.Random(i*7+1)
    for zz in z:
        if zz<(3.2 if det else 4.)+q.uniform(0,1.5) or q.random()<(.30 if det else .45):continue
        a=q.uniform(0,6.28);out=np.array([math.cos(a),math.sin(a),.25]);o=culmline(c,np.array([zz]))[0];tip=o+out*q.uniform(.5,1.1)
        if det:
            v_,f_=rig.tube([o,o+out*.4+np.array([0,0,.05]),tip],[.012,.009,.005],(0,0,1),4,False);S_.add(v_,f_,0,i)
        for e in((tip,),(tip,o+out*.45))[det and 1]:
            v_,f_=bunch(q,e,out,7 if det else 5,.46 if det else .62,.036 if det else .055);S_.add(v_,f_,2 if q.random()<.55 else 3,i,1.)
BN=Swayer('bamN',[W['bam'],W['bamn'],W['leaf'],W['leaf2']]);BF=Swayer('bamF',[W['bamf'],W['bamn'],W['leaf'],W['leaf2']])
for i,c in enumerate(CULM):buildculm(BN if c['near'] else BF,i,c,8 if c['near'] else 5,c['near'])
BN.make(.010);BF.make()
g=Geo();q=random.Random(77);gl=Bk() if 0 else None;FV=[];FF_=[]
for i in range(330):   # the deep forest: flat stems and masses of leaves
    a=2*math.pi*i/330+q.uniform(-.01,.01);R_=q.uniform(19,31);x,y=R_*math.cos(a),R_*math.sin(a)
    if abs(x)<8 and 11<y<24 or (abs(x)<2.6 and y<0):continue
    w_=q.uniform(.07,.15);s_=np.array([-math.sin(a),math.cos(a)])*w_;lx=q.uniform(-1.4,1.4);k=len(FV);FV+=[(x-s_[0],y-s_[1],-.3),(x+s_[0],y+s_[1],-.3),(x+s_[0]*.8+lx*.3*-math.sin(a),y+s_[1]*.8+lx*.3*math.cos(a),8),(x-s_[0]*.8+lx*.3*-math.sin(a),y-s_[1]*.8+lx*.3*math.cos(a),8),(x+s_[0]*.4-lx*math.sin(a),y+s_[1]*.4+lx*math.cos(a),16),(x-s_[0]*.4-lx*math.sin(a),y-s_[1]*.4+lx*math.cos(a),16)];FF_+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4,k+5)]
    for _ in range(9):
        z_=q.uniform(4,16);o=np.array([x,y,z_])+np.array([-math.sin(a),math.cos(a),0])*q.uniform(-1.3,1.3);v_,f_=bunch(q,o,np.array([-math.sin(a),math.cos(a),0])*q.choice((-1,1)),6,1.05,.10);k=len(FV);FV+=[tuple(p) for p in v_];FF_+=[tuple(b+k for b in c_) for c_ in f_]
mesh('deep',FV,FF_,W['bamf'])
def setbam(t,amp,hide,gust=None):
    BN.set(t,amp,hide,gust);h=frozenset(hide)
    if getattr(BF,'h',None)!=h or gust is not None:BF.set(1.,.4,hide,gust);BF.h=h if gust is None else None
print('bamboo',len(BN.V),len(BF.V),sum(c['near'] for c in CULM))
# ---- shrine
SY=14.4;g=Geo();gr=Geo();gs=Geo();gp=Geo();gk=Geo()
g.box(0,SY+3.,.42,10.6,7.2,.20).box(0,SY-.52,.50,10.6,.16,.36)
for x in np.arange(-5.,5.1,1.25):g.box(x,SY-.3,.18,.18,.18,.40)
for k in range(4):gs.box(0,SY-.75-.42*k,.42-.11*k-.055,3.8+.3*k,.46,.11+.02).box(0,SY-.75-.42*k,.15-.06*k,3.7+.3*k,.44,max(.05,.42-.12*k))
PX=(-4.7,-1.75,1.75,4.7)
for x in PX:
    for y in(SY,SY+5.8):g.box(x,y,2.25,.26,.26,3.5)
g.box(0,SY,3.72,10.2,.22,.30).box(0,SY,3.20,10.,.14,.14).box(0,SY+5.8,3.72,10.2,.22,.30)
for x in PX:g.box(x,SY-.62,3.74,.20,1.5,.22)
for sx_ in(-1,1):g.box(sx_*4.75,SY+2.9,3.72,.22,6.0,.30)
def shoji(gp,gk,x0,x1,z0=.55,z1=3.13,y=SY,nx=6,nz=6,frame=True):   # glowing paper in a wooden lattice
    gp.box((x0+x1)/2,y+.03,(z0+z1)/2,x1-x0,.012,z1-z0)
    for i in range(nx+1):gk.box(x0+(x1-x0)*i/nx,y,(z0+z1)/2,.030 if 0<i<nx and i!=nx//2 else .085,.05,z1-z0)
    for j in range(nz+1):gk.box((x0+x1)/2,y,z0+(z1-z0)*j/nz,x1-x0,.05,.030 if 0<j<nz else .085)
    gk.box((x0+x1)/2,y-.01,z0+.30,x1-x0,.05,.60)
shoji(gp,gk,-4.57,-1.88);shoji(gp,gk,1.88,4.57)
for sx_ in(-1,1):gk.box(sx_*4.72,SY+2.9,1.9,.05,5.6,2.6)
mesh('shpaper',gp.v,gp.f,GL['paper']);mesh('shgrid',gk.v,gk.f,W['wood2'],.012)
gp=Geo();gk=Geo();shoji(gp,gk,-1.62,1.62,nx=8);SHC=[mesh('shpC',gp.v,gp.f,GL['paper']),mesh('shkC',gk.v,gk.f,W['wood2'],.012)]
# the same bay after the crash: torn paper and snapped bars around a hole
gp=Geo();gk=Geo();q=random.Random(6);HC=np.array([.0,1.75])
for i in range(9):
    x=-1.62+3.24*i/8
    for (za,zb) in((.55,3.13),):
        dx=abs(x-HC[0])/1.28;h_=1.12*math.sqrt(max(0,1-dx*dx))
        lo_,hi_=HC[1]-h_*q.uniform(.8,1.1),HC[1]+h_*q.uniform(.8,1.1)
        if h_<=.05:gk.box(x,SY,(za+zb)/2,.04,.05,zb-za)
        else:
            if lo_>za:gk.box(x,SY+q.uniform(0,.1),(za+lo_)/2,.04,.05,lo_-za)
            if hi_<zb:gk.box(x,SY+q.uniform(0,.1),(hi_+zb)/2,.04,.05,zb-hi_)
for j in range(7):
    z=.55+2.58*j/6;dz=abs(z-HC[1])/1.12;w_=1.28*math.sqrt(max(0,1-dz*dz))
    for s_ in(-1,1):
        e=s_*w_*q.uniform(.85,1.1)
        if abs(e)<1.62:gk.box((e+s_*1.62)/2,SY,z,1.62-abs(e),.05,.04)
for i in range(26):   # jagged paper edge
    a0,a1=2*math.pi*i/26,2*math.pi*(i+1)/26;f=lambda a,k:np.array([HC[0]+1.28*k*math.cos(a),SY+.03,HC[1]+1.12*k*math.sin(a)]);
    def edge(a):
        c_,s__=math.cos(a),math.sin(a);k=min((1.62)/(abs(c_)+1e-6),((3.13-HC[1]) if s__>0 else (HC[1]-.55))/(abs(s__)+1e-6));return np.array([c_*k,SY+.03,HC[1]+s__*k])
    k=q.uniform(.80,1.12);gp.v+=[tuple(edge(a0)),tuple(edge(a1)),tuple(f(a1,1.02)),tuple(f((a0+a1)/2,k)),tuple(f(a0,1.02))];n=len(gp.v)-5;gp.f.append((n,n+1,n+2,n+3,n+4))
SHB=[mesh('shpB',gp.v,gp.f,GL['paper']),mesh('shkB',gk.v,gk.f,W['wood2'],.012)]
def broken(b):
    for o in SHC:o.hide_render=b
    for o in SHB:o.hide_render=not b
broken(False)
# interior
gi=Geo();gi.box(0,SY+5.75,2.1,9.4,.10,3.4);mesh('backwall',gi.v,gi.f,W['wood'],0);gi=Geo()
for x in np.arange(-4.4,4.5,.55):gi.box(x,SY+5.68,2.1,.05,.06,3.3)
for z in(.9,3.2):gi.box(0,SY+5.66,z,9.3,.08,.14)
gi.box(-3.6,SY+5.2,1.0,1.4,.6,.9).box(3.6,SY+5.2,1.0,1.4,.6,.9);mesh('inner',gi.v,gi.f,W['wood2'],.012)
PILY=SY+3.3;gi=Geo();gi.box(0.,PILY,2.1,.40,.40,3.3);mesh('pillar',gi.v,gi.f,W['wood'],.016);CRK=[]
for k,(a,b_) in enumerate((((-.10,2.35),(.02,2.12)),((.02,2.12),(-.05,1.92)),((-.05,1.92),(.09,1.72)),((.02,2.12),(.15,2.02)),((-.05,1.92),(-.17,1.80)),((.09,1.72),(.02,1.50)))):
    v_=[(a[0]-.012,PILY-.206,a[1]),(a[0]+.014,PILY-.206,a[1]),(b_[0]+.008,PILY-.206,b_[1]),(b_[0]-.008,PILY-.206,b_[1])];CRK.append(mesh('crk',v_,[(0,1,2,3)],GL['black']))
# roof with lifted corners
NX,NY=33,13
def rz(x,u):   # u: 0 front eave .. .5 ridge .. 1 back eave
    d=abs(u-.5)*2;return 6.9-2.75*d**.72+.62*(abs(x)/6.3)**3.2*(.25+.75*d)
v=[];
for th_ in(0,-.16):
    for i in range(NX):
        for j in range(NY):x=-6.3+12.6*i/(NX-1);u=j/(NY-1);v.append((x*(1+.02*math.cos(u*6.28)),SY-2.1+u*10.,rz(x,u)+th_))
ix=lambda s_,i,j:s_*NX*NY+i*NY+j;f=[]
for i in range(NX-1):
    for j in range(NY-1):f+=[(ix(0,i,j),ix(0,i+1,j),ix(0,i+1,j+1),ix(0,i,j+1)),(ix(1,i,j),ix(1,i,j+1),ix(1,i+1,j+1),ix(1,i+1,j))]
    f+=[(ix(0,i,0),ix(1,i,0),ix(1,i+1,0),ix(0,i+1,0)),(ix(0,i,NY-1),ix(0,i+1,NY-1),ix(1,i+1,NY-1),ix(1,i,NY-1))]
for j in range(NY-1):f+=[(ix(0,0,j),ix(0,0,j+1),ix(1,0,j+1),ix(1,0,j)),(ix(0,NX-1,j),ix(1,NX-1,j),ix(1,NX-1,j+1),ix(0,NX-1,j+1))]
mesh('roof',v,f,W['roof'],.03)
gt=Geo()
for i in range(0,27):
    x=-6.1+12.2*i/26;Q=[(x,SY-2.14+u*10.,rz(x,u)+.05) for u in np.linspace(0,.5,8)];v_,f_=rig.tube(Q,[.065]*8,(1,0,0),6,True);gt.add((v_.tolist(),f_))
Q=[(x,SY+2.9,rz(x,.5)+.12) for x in np.linspace(-6.5,6.5,13)];v_,f_=rig.tube(Q,[.17]*13,(0,0,1),8,True);gt.add((v_.tolist(),f_));Q=[(x,SY-2.10,rz(x,0)-.03) for x in np.linspace(-6.35,6.35,21)];v_,f_=rig.tube(Q,[.085]*21,(0,0,1),6,True);gt.add((v_.tolist(),f_));mesh('tiles',gt.v,gt.f,W['roof'],.018)
for x in np.arange(-5.8,5.9,.72):g.add((lambda V_:(V_[0].tolist(),V_[1]))(rig.tube([(x,SY-1.95,rz(x,.015)-.24),(x,SY-.6,rz(x,.15)-.24),(x,SY+.2,rz(x,.23)-.26)],[.05]*3,(1,0,0),4,False)))
mesh('shrine',g.v,g.f,W['wood'],.02);mesh('steps',gs.v,gs.f,W['mossy'],.018)
# ---- lanterns: every one hangs from a point and swings
LAN=[]
def lantern(h,s=1.,cord=.30):
    gb=Geo();gc=Geo();gr_=Geo();n=9
    v_,f_=rig.tube([(0,0,-cord-.54*s),(0,0,-cord-.50*s),(0,0,-cord-.38*s),(0,0,-cord-.27*s),(0,0,-cord-.16*s),(0,0,-cord-.04*s),(0,0,-cord)],np.array([.10,.145,.190,.205,.190,.145,.10])*s,(0,1,0),16,False);gb.add((v_.tolist(),f_))
    for k in range(1,7):z=-cord-.54*s*k/7;r_=np.interp(k/7,[0,.1,.3,.5,.7,.93,1],np.array([.10,.145,.190,.205,.190,.145,.10])*s);v_,f_=rig.ring(np.array([0,0,z]),r_*1.005,.0065*s,np.eye(3),16,4);gr_.add((v_.tolist(),f_))
    for z in(-cord+.012,-cord-.555*s):v_,f_=rig.tube([(0,0,z-.022),(0,0,z+.022)],[.115*s]*2,(0,1,0),12,False);gc.add((v_.tolist(),f_))
    v_,f_=rig.tube([(0,0,0),(0,0,-cord)],[.008]*2,(0,1,0),4,False);gc.add((v_.tolist(),f_));v_,f_=rig.tube([(0,0,-cord-.57*s),(0,0,-cord-.80*s)],[.018,.030],(0,1,0),6,False);gc.add((v_.tolist(),f_))
    O=[mesh('lanb',gb.v,gb.f,GL['paper'],.010*s,True),mesh('lanr',gr_.v,gr_.f,GL['pap3']),mesh('lanc',gc.v,gc.f,W['wood2'],.006)]
    for o in O:o.location=h
    LAN.append(dict(o=O,h=np.array(h,float),s=s,c=cord+.27*s,ph=len(LAN)*1.7))
for x in(-5.4,-3.2,-1.35,1.35,3.2,5.4):lantern((x,SY-1.9,rz(x,.01)-.20),1.15 if abs(x)<4 else 1.,.22)
PG=Geo()
for x,y,h in((-3.15,-19,3.4),(3.05,-15.5,3.3),(-3.2,-11.5,3.5),(3.15,-6.6,3.3),(-4.7,-2.6,3.5),(4.9,1.8,3.6),(-4.4,4.4,3.7),(3.1,8.4,3.5),(-3.1,10.6,3.4)):
    s_=-np.sign(x);v_,f_=rig.tube([(x,y,0),(x,y,h*.6),(x+s_*.06,y,h),(x+s_*.32,y,h+.26),(x+s_*.62,y,h+.20)],[.05,.045,.036,.028,.018],(0,1,0),7,True);PG.add((v_.tolist(),f_));lantern((x+s_*.60,y,h+.19),1.,.16)
mesh('lpoles',PG.v,PG.f,W['wood2'],.012)
def swing(t,amp=.12,gust=0.):
    for L_ in LAN:
        a=amp*(.6*math.sin(t*2.1+L_['ph'])+.4*math.sin(t*3.7+L_['ph']*2))+gust*math.sin(t*11+L_['ph'])*.5;b=amp*.7*math.sin(t*1.7+L_['ph']*1.3);M=rig.RY(a)@rig.RX(b);L_['p']=L_['h']+M@np.array([0,0,-L_['c']])
        for o in L_['o']:o.rotation_euler=Matrix(M.tolist()).to_euler()
# ---- moon
def moonmat():
    m,n,l=newm('moon');tc=n.new('ShaderNodeTexCoord');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.1;no.inputs['Detail'].default_value=3;l.new(tc.outputs['Object'],no.inputs[0]);cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.44;cr.color_ramp.elements[1].position=.54;cr.color_ramp.elements[0].color=rgb('#d3e2f6');cr.color_ramp.elements[1].color=rgb('#f4f9ff');l.new(no.outputs[0],cr.inputs[0]);x=n.new('ShaderNodeMix');x.data_type='RGBA';x.name='tint';x.blend_type='MULTIPLY';x.inputs[0].default_value=1.;l.new(cr.outputs[0],x.inputs[6]);x.inputs[7].default_value=(1,1,1,1);e=n.new('ShaderNodeEmission');l.new(x.outputs[2],e.inputs[0]);e.inputs[1].default_value=1.05;o=n.new('ShaderNodeOutputMaterial');l.new(e.outputs[0],o.inputs[0]);return m
MOONM=moonmat();MOON=mesh('moon',[(0,0,0)]+[(math.cos(2*math.pi*i/64),math.sin(2*math.pi*i/64),0) for i in range(64)],[(0,1+i,1+(i+1)%64) for i in range(64)],MOONM);noinfluence(MOON)
def moon(pos,r,cam_,tint=(1,1,1,1)):
    MOON.hide_render=pos is None
    if pos is None:return
    p=V(tuple(map(float,pos)));MOON.location=p;MOON.scale=(r,r,r);MOON.rotation_euler=(V(tuple(map(float,cam_)))-p).to_track_quat('Z','Y').to_euler();MOONM.node_tree.nodes['tint'].inputs[7].default_value=tint
w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0]);SKY=n.new('ShaderNodeValToRGB');l.new(sx.outputs[2],SKY.inputs[0]);E=SKY.color_ramp.elements;E[0].position=0;E[1].position=.09
for p in(.22,.45,.9):E.new(p)
l.new(SKY.outputs[0],n['Background'].inputs[0]);BG=n['Background']
Z0=(0,0,0)
MOOD=dict(
 deep=dict(sky=['#1a3a6c','#173361','#12274e','#0c1b3a','#081228'],fog='#1a3a6c',amb0=Z0,amb1=Z0,sunc=Z0,backc=Z0,neonc=Z0,stagec=Z0,key2c=Z0),
 cold=dict(sky=['#2f5c94','#27508a','#1b3a72','#122a58','#0c1c40'],fog='#2a5288',amb0=(.10,.15,.28),amb1=(.24,.34,.54),sunc=(.40,.56,.82),backc=(.05,.10,.20),neonc=Z0,stagec=Z0,key2c=(.05,.08,.16)),
 flash=dict(sky=['#d8ecff','#b8d8ff','#8fb8f4','#6a94dc','#4a70b8'],fog='#a8ccf8',amb0=(.10,.14,.26),amb1=(.55,.68,.95),sunc=(1.2,1.4,1.7),backc=(.3,.4,.6),neonc=Z0,stagec=Z0,key2c=(.2,.25,.4)),
 red=dict(sky=['#6a2452','#54204e','#3a1a46','#22143a','#120e2a'],fog='#571f4c',amb0=(.16,.05,.12),amb1=(.20,.16,.34),sunc=(.26,.24,.44),backc=(.10,.02,.06),neonc=Z0,stagec=(.9,.10,.22),key2c=(.16,.04,.10)),
 gold=dict(sky=['#ffc04a','#ff9a24','#f06a10','#a83a0c','#4a180c'],fog='#ff8a1c',fm=.62,amb0=(.030,.016,.022),amb1=(.07,.035,.035),sunc=(.03,.015,.01),backc=(.03,.012,.0),neonc=Z0,stagec=(.45,.17,.03),key2c=(.10,.04,.01)),
 orange=dict(sky=['#c8521c','#9c3a20','#682634','#3a1838','#1c1028'],fog='#a84422',amb0=(.12,.05,.06),amb1=(.20,.12,.18),sunc=(.24,.14,.18),backc=(.08,.03,.02),neonc=Z0,stagec=(1.3,.42,.08),key2c=(.34,.13,.05)),
 after=dict(sky=['#4a6690','#38558a','#26407a','#182c5a','#0e1c40'],fog='#405c88',amb0=(.14,.14,.24),amb1=(.28,.34,.50),sunc=(.42,.54,.76),backc=(.06,.08,.14),neonc=Z0,stagec=(.5,.22,.06),key2c=(.12,.09,.12)),
 inside=dict(sky=['#4a6690','#38558a','#26407a','#182c5a','#0e1c40'],fog='#6a5a70',amb0=(.26,.15,.12),amb1=(.62,.40,.24),sunc=(.40,.36,.40),backc=(.1,.06,.04),neonc=Z0,stagec=(1.1,.60,.20),key2c=(.4,.24,.12)),
 dark=dict(sky=['#0a0a12','#08080f','#07070d','#06060b','#05050a'],fog='#0a0a14',amb0=(.02,.02,.03),amb1=(.05,.05,.07),sunc=(.05,.05,.07),backc=Z0,neonc=Z0,stagec=Z0,key2c=Z0))
def lerpc(a,b,t):return tuple(x+(y-x)*t for x,y in zip(rgb(a) if isinstance(a,str) else tuple(a)+(1,)*(len(a)==3),rgb(b) if isinstance(b,str) else tuple(b)+(1,)*(len(b)==3)))
def mood(a,b=None,t=0):
    A_,B_=MOOD[a],MOOD[b or a]
    for i in range(5):E[i].color=lerpc(A_['sky'][i],B_['sky'][i],t)
    fc=lerpc(A_['fog'],B_['fog'],t)
    for s in FG:s.default_value=fc
    fm=A_.get('fm',1.)+(B_.get('fm',1.)-A_.get('fm',1.))*t
    for mr_,mx_ in FR:mr_.inputs[4].default_value=mx_*fm
    for k in('amb0','amb1','sunc','backc','neonc','stagec','key2c'):_n[k].outputs[0].default_value=lerpc(A_[k],B_[k],t)
def ripple(w):W['floor'].node_tree.nodes['rip'].outputs[0].default_value=w
