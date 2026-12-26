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
for i,(x_,y_) in enumerate(((-4.9,-901.5),(4.9,-901.5),(-4.9,-911),(4.9,-911))):_pt('lamp%d'%i,(x_,y_,5.7),(1.1,.42,.10,1),3.2)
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
def fogged(m,n,l,b,near=14,far=85,mx=.72):
    cd_=n.new('ShaderNodeCameraData');mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=near;mr.inputs[2].default_value=far;mr.inputs[4].default_value=mx;l.new(cd_.outputs['View Distance'],mr.inputs[0]);e=n.new('ShaderNodeEmission');FG.append(e.inputs[0]);x=n.new('ShaderNodeMixShader');l.new(mr.outputs[0],x.inputs[0]);l.new(b.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);o=n.new('ShaderNodeOutputMaterial');l.new(x.outputs[0],o.inputs[0]);return m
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
W['floor']=stonem('floor','#ecd6b0','#dcc094','#a07f52',.42);W['sst']=blockm('sst','#e3c898','#d6b884','#b08c5a');W['sst2']=blockm('sst2','#d2b17c','#c6a26c','#9a7748');W['sstp']=stonem('sstp','#e8cfa2','#d8ba88','#b8945f',.55,True,.03);W['sstd']=pbr('sstd','#b08d5c',.7,.1);W['shade']=pbr('shade','#6e5236',.7,.05);W['shad']=None
SHAD=emit('shad','#a98754',1.);SHAD2=emit('shad2','#8f7048',1.)
SUN=rig.nz(np.array([-.52,-.46,.95]))
def bmesh_(name,v,f,m,ink=0,k=1.):   # curved wall piece with block coordinates (arc length, height)
    o=mesh(name,v,f,m,ink);me=o.data;uv=me.uv_layers.new(name='b');P=np.array([a for a in v],float);N=[np.cross(P[q[1]]-P[q[0]],P[q[2]]-P[q[0]]) for q in f];co=[]
    for q,nn in zip(f,N):
        up=abs(nn[2])>.7*np.linalg.norm(nn)
        c_=P[list(q)].mean(0);a0=math.atan2(c_[1],c_[0])
        for i in q:
            x,y,z=P[i];a=math.atan2(y,x);a=a0+((a-a0+math.pi)%(2*math.pi)-math.pi);R_=math.hypot(x,y);co.append((a*30.,(R_ if up else z)))
    uv.data.foreach_set('uv',np.array(co).ravel());return o
AR=24.   # arena radius
ground=mesh('ground',[(0,0,0)]+[(60*math.cos(2*math.pi*i/64),60*math.sin(2*math.pi*i/64),0) for i in range(64)],[(0,1+i,1+(i+1)%64) for i in range(64)],W['floor'])
def ringw(R0,R1,z0,z1,n=72):   # solid ring block
    v=[];f=[]
    for i in range(n):
        a=2*math.pi*i/n
        for R_,z in((R0,z0),(R0,z1),(R1,z1),(R1,z0)):v.append((R_*math.cos(a),R_*math.sin(a),z))
    for i in range(n):
        j=(i+1)%n;f+=[(4*i,4*i+1,4*j+1,4*j),(4*i+1,4*i+2,4*j+2,4*j+1)]
    return v,f
class Bk:
    def __init__(s):s.v=[];s.f=[]
    def add(s,vf):n=len(s.v);s.v+=vf[0];s.f+=[tuple(i+n for i in q) for q in vf[1]]
G1=Bk();G2=Bk();G1.add(ringw(AR,AR+1.2,0,3.4));G2.add(ringw(AR-.18,AR+1.3,3.4,3.75));G2.add(ringw(AR-.14,AR,0,.5))
for k in range(9):(G1 if k%2 else G2).add(ringw(AR+1.2+1.25*k,AR+2.5+1.25*k,3.3,4.3+.62*k))
bmesh_('podium',G1.v,G1.f,W['sst']);bmesh_('ledge',G2.v,G2.f,W['sst2'])
def archring(R0,dep,z0,h,nseg,ow,spring,name,mat,skip=(),top=None,pil=True):   # a storey of arches on a circle; the openings show the sky
    B1=Bk();B2=Bk();st=2*math.pi/nseg;L_=R0*st;r_=ow/2;K=10
    for s in range(nseg):
        if s in skip:continue
        hh=h if top is None else top[s];ac=st*s;P=lambda x,z,d:((R0+d)*math.cos(ac+x/R0),(R0+d)*math.sin(ac+x/R0),z0+z);arc=[(r_*math.cos(math.pi*i/K),spring+r_*math.sin(math.pi*i/K)) for i in range(K+1)];ok=hh>=spring+r_+.25
        for d,fl in((0,1),(dep,-1)):
            Q=[]
            def q4(a,b,c_,e):
                n=len(B1.v);B1.v+=[P(*a,d),P(*b,d),P(*c_,d),P(*e,d)];B1.f.append((n,n+1,n+2,n+3) if fl>0 else (n+3,n+2,n+1,n))
            zt=min(hh,spring)
            q4((-L_/2,0),(-r_,0),(-r_,zt),(-L_/2,zt));q4((r_,0),(L_/2,0),(L_/2,zt),(r_,zt))
            if ok:
                for i in range(K):
                    (x0,y0),(x1,y1)=arc[i],arc[i+1];X0=L_/2*(1 if i==0 else x0/r_*1.) if i==0 else x0*1.;q4((x1,y1),(x0,y0),(x0 if i else r_,hh),(x1 if i<K-1 else -r_,hh))
                q4((-L_/2,spring),(-r_,spring),(-r_,hh),(-L_/2,hh));q4((r_,spring),(L_/2,spring),(L_/2,hh),(r_,hh))
        # reveals
        pts=[(r_,0)]+(arc if ok else [(r_,zt)])+([(-r_,0)] if ok else [])
        if ok:
            for a,b in zip(pts,pts[1:]):n=len(B2.v);B2.v+=[P(*a,0),P(*b,0),P(*b,dep),P(*a,dep)];B2.f.append((n,n+1,n+2,n+3))
        n=len(B2.v);B2.v+=[P(-L_/2,hh,0),P(L_/2,hh,0),P(L_/2,hh,dep),P(-L_/2,hh,dep)];B2.f.append((n,n+1,n+2,n+3))
        if pil:   # half column between arches and a cornice
            x0=-L_/2;w_=.38
            for (xa,xb,za,zb,o_) in((x0-w_,x0+w_,0,hh-.3,-.34),(x0-w_*1.45,x0+w_*1.45,0,.55,-.50),(x0-w_*1.45,x0+w_*1.45,hh-.75,hh-.3,-.50),(-L_/2,L_/2,hh-.32,hh+.06,-.42)):
                if ok or xb-xa<L_*.5:
                    n=len(B1.v);c8=[P(x,z,d) for z in(za,zb) for d in(o_,0) for x in(xa,xb)];B1.v+=c8;B1.f+=[(n,n+1,n+5,n+4),(n+1,n+3,n+7,n+5),(n+2,n,n+4,n+6),(n+4,n+5,n+7,n+6),(n+1,n,n+2,n+3)]
    return [bmesh_(name,B1.v,B1.f,W[mat]),bmesh_(name+'r',B2.v,B2.f,W['sstd'])]
q=random.Random(17);R2=AR+12.6;NSG=40
archring(R2,1.6,9.2,6.2,NSG,3.9,2.8,'tier1','sst');tp=[max(1.6,5.6*(.5+.5*math.sin(s*.55+1.2))+q.uniform(-.6,1.2)) if 1 else 0 for s in range(NSG)];archring(R2+.1,1.5,15.5,6.2,NSG,3.5,2.6,'tier2','sst',(),[6.2 if t_>3.4 else t_ for t_ in tp])
g=Geo()   # broken blocks along the crown
for s in range(NSG):
    for k in range(3):
        a=2*math.pi*(s+q.uniform(-.5,.5))/NSG;z=15.5+(6.2 if tp[s]>3.4 else tp[s])+.35;x,y=(R2+.8)*math.cos(a),(R2+.8)*math.sin(a);M=rig.RZ(a);sz=q.uniform(.4,1.0);v_,f_=boxg(0,0,0,1.3,1.6*sz,1.0*sz);g.add(([M@np.array(p)+np.array([x,y,z-.1]) for p in v_],f_),(x,y,z-.1))
mesh('crown',g.v,g.f,W['sstp'])
# gates in the podium wall
g=Geo();gd=Geo()
for a in(math.pi/2,-math.pi/2,0,math.pi,math.pi*.25,math.pi*.75,-math.pi*.25,-math.pi*.75):
    M=rig.RZ(a-math.pi/2);c_=np.array([math.cos(a),math.sin(a),0])*(AR-.10);P2=[(-1.0,0),(1.0,0)]+[(1.0*math.cos(t_),1.7+1.0*math.sin(t_)) for t_ in np.linspace(0,math.pi,11)];gd.add(([c_+M@np.array([x,0,z]) for x,z in P2],[tuple(range(len(P2)))]),c_*1.2)
    for k in range(5):v_,f_=boxg(-.8+.4*k,-.05,1.3,.06,.06,2.6);g.add(([c_+M@np.array(p) for p in v_],f_),c_+M@np.array([-.8+.4*k,-.05,1.3]))
    for (x,z,w_,h_) in((-1.25,1.0,.5,2.0),(1.25,1.0,.5,2.0)):v_,f_=boxg(x,-.05,z,w_,.3,h_);g.add(([c_+M@np.array(p) for p in v_],f_),c_+M@np.array([x,-.05,z]))
mesh('gated',gd.v,gd.f,W['shade']);mesh('gateb',g.v,g.f,W['sstd'],.02)
# the ring of standing pillars the run goes around
PR=11.5;NP_=12;PIL=[];q=random.Random(23)
def shadowpoly(P3,m=SHAD,z=.006):   # flat sun shadow of a convex point cloud
    from mathutils.geometry import convex_hull_2d
    Q=[(p[0]-SUN[0]*p[2]/SUN[2],p[1]-SUN[1]*p[2]/SUN[2]) for p in P3];h=convex_hull_2d(Q);o=mesh('shd',[(Q[i][0],Q[i][1],z) for i in h],[tuple(range(len(h)))],m);noinfluence(o);return o
for i in range(NP_):
    a=2*math.pi*(i+.5)/NP_;x,y=PR*math.cos(a),PR*math.sin(a);brk=i in(2,7,10);h=[3.2,4.4,2.2][(2,7,10).index(i)] if brk else 7.4;B_=Geo()
    v_,f_=rig.tube([(x,y,.45),(x,y,h*.5),(x,y,h)],[.62,.60,.54],(0,1,0),16,False);B_.add((v_.tolist(),f_),(x,y,h/2));B_.box(x,y,.12,1.9,1.9,.24).box(x,y,.36,1.55,1.55,.26)
    if not brk:B_.box(x,y,h+.12,1.35,1.35,.26).box(x,y,h+.42,1.75,1.75,.36)
    else:
        for k in range(4):b=k*1.57+.4;B_.add(([(x+.45*math.cos(b-.5),y+.45*math.sin(b-.5),h-.05),(x+.45*math.cos(b+.5),y+.45*math.sin(b+.5),h-.05),(x,y,h-.05),(x+.22*math.cos(b),y+.22*math.sin(b),h+q.uniform(.3,.9))],[(0,1,3),(1,2,3),(2,0,3)]))
    o=mesh('pillar',B_.v,B_.f,W['sstp'],.03);PIL.append((x,y,h,brk));g=Geo()
    for k in range(10):b=2*math.pi*k/10;v_,f_=rig.tube([(x+.60*math.cos(b),y+.60*math.sin(b),.5),(x+.54*math.cos(b),y+.54*math.sin(b),h-.05)],[.030,.030],(0,1,0),5,False);g.add((v_.tolist(),f_))
    mesh('flute',g.v,g.f,W['sstd']);shadowpoly([(x+r_*math.cos(b),y+r_*math.sin(b),z) for b in np.linspace(0,6.28,12) for r_,z in((.8,.0),(.60 if brk else .95,h+(0 if brk else .6)))])
# the tall free-standing gate at +Y: he lands on top of it
GY,GH=17.6,9.4;g=Geo();gt=Geo();K=12;rw=2.2
for s in(-1,1):g.box(s*(rw+.75),GY,GH*.32,1.5,1.7,GH*.64).box(s*(rw+.75),GY,.3,1.9,2.1,.6).box(s*(rw+.75),GY,GH*.62,1.8,2.0,.32)
for i in range(K):
    a0,a1=math.pi*i/K,math.pi*(i+1)/K;zc=GH*.62;Z=lambda a,r_:(r_*math.cos(a),zc+r_*math.sin(a));p=[Z(a0,rw),Z(a1,rw),(rw+1.5)*np.array([math.cos(a1),0])+np.array([0,GH-.5]),(rw+1.5)*np.array([math.cos(a0),0])+np.array([0,GH-.5])];v_=[(x,GY+s_*.75,z) for s_ in(-1,1) for x,z in p];g.add((v_,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)]))
    am=(a0+a1)/2;c_=np.array([(rw+.22)*math.cos(am),GY,zc+(rw+.22)*math.sin(am)]);M=rig.RY(-(am-math.pi/2));v_,f_=boxg(0,0,0,.52,1.74,.62);gt.add(([c_+M@np.array(p_) for p_ in v_],f_),c_)
g.box(0,GY,GH-.28,2*(rw+1.6),1.9,.56);gt.box(0,GY,GH+.10,2*(rw+1.9),2.2,.24);mesh('gate',g.v,g.f,W['sstp'],.03);mesh('gatet',gt.v,gt.f,W['sstp'],.025);GTOP=GH+.22
for s in(-1,1):shadowpoly([(s*(rw+.75)+a*.75,GY+b*.85,z) for a in(-1,1) for b in(-1,1) for z in(0,GH*.64)])
shadowpoly([(a*(rw+1.9),GY+b*1.1,z) for a in(-1,1) for b in(-1,1) for z in(GH-1.4,GTOP)])
# loose stones on the floor
g=Geo();q=random.Random(41)
for i in range(110):
    a=q.uniform(0,6.28);R_=q.uniform(5,23)**1.0;x,y=R_*math.cos(a),R_*math.sin(a);z=q.uniform(.05,.26)*(1+(R_>18));M=rig.RZ(q.uniform(0,6))@rig.RX(q.uniform(-.5,.5));v_=[np.array([x,y,z*.35])+M@(np.array([a_*q.uniform(.7,1.2),b*q.uniform(.7,1.1),c*q.uniform(.5,.8)])*z) for a_,b,c in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))];g.add((v_,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]))
mesh('stones',g.v,g.f,W['sstd'],.014)
w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0]);SKY=n.new('ShaderNodeValToRGB');l.new(sx.outputs[2],SKY.inputs[0]);E=SKY.color_ramp.elements;E[0].position=0;E[1].position=.09
for p in(.22,.45,.9):E.new(p)
l.new(SKY.outputs[0],n['Background'].inputs[0]);BG=n['Background']
clouds=[]
CLM=emit('cloud','#b0628f',.8)
for i in range(16):
    a=R.uniform(-1,1);yy=R.choice([120,-120]);g=Geo();x0=a*75
    for j in range(5):v,f=rig.sphere(np.array([x0+(j-2)*6+R.uniform(-1,1),yy,26+abs(a)*8+R.uniform(0,22)*0+ (i%4)*8]),(R.uniform(5,8),2,R.uniform(1.6,2.8)));g.add((v.tolist(),f))
    clouds.append(mesh('cloud',g.v,g.f,CLM,0,True))
MOOD=dict(noon=dict(sky=['#fdf3dc','#dff3fb','#a6e0fb','#6cc4f4','#3f9fe4'],fog='#f0e2c4',cloud='#ffffff',bg=1.,amb0=(.36,.31,.36),amb1=(.50,.52,.62),sunc=(.66,.52,.30),neonc=(0,0,0),stagec=(0,0,0),key2c=(0,0,0)),
 storm=dict(shad='#5f6e54',sky=['#8fe6cf','#4db8ae','#1f7f8c','#125068','#0c2c48'],fog='#5a9c94',cloud='#7fd0be',bg=1.,amb0=(.13,.19,.25),amb1=(.27,.37,.42),sunc=(.20,.30,.24),neonc=(0,0,0),stagec=(0,0,0),key2c=(0,0,0)),
clash=dict(sky=['#ff9a5a','#e8607a','#8a4a9c','#3f3a8a','#161a4c'],fog='#8a5a94',cloud='#7a4a94',bg=1.,amb0=(.13,.11,.27),amb1=(.36,.32,.62),sunc=(1.0,.50,.30),neonc=(0,0,0),stagec=(0,0,0),key2c=(.28,.26,.46)),
 cane=dict(sky=['#2f9aa6','#24759a','#22508a','#1a336c','#0e1a48'],fog='#2a7c94',cloud='#2a6a94',bg=1.,amb0=(.06,.14,.26),amb1=(.20,.44,.60),sunc=(.10,.34,.44),neonc=(0,0,0),stagec=(.2,1.0,1.0),key2c=(.22,.46,.58)),
 war=dict(sky=['#ff7a3a','#d8403a','#8a2a4a','#4a1c48','#1e1034'],fog='#96404a',cloud='#8a2f48',bg=1.,amb0=(.16,.07,.14),amb1=(.48,.24,.34),sunc=(1.25,.48,.20),neonc=(0,0,0),stagec=(0,0,0),key2c=(.46,.22,.26)),
 calm=dict(sky=['#ffc98a','#f0957a','#a8709a','#5a5a9c','#2a3070'],fog='#a884a4',cloud='#d08a94',bg=1.,amb0=(.17,.14,.28),amb1=(.48,.42,.62),sunc=(1.2,.74,.44),neonc=(0,0,0),stagec=(0,0,0),key2c=(.30,.28,.42)),
 omen=dict(sky=['#5a4a9a','#3f3a86','#2a2a6c','#1a1c50','#0c0e30'],fog='#3a3a78',cloud='#33336c',bg=1.,amb0=(.08,.08,.22),amb1=(.24,.26,.52),sunc=(.24,.24,.52),neonc=(0,0,0),stagec=(1.3,.85,.30),key2c=(.26,.28,.52)),
 white=dict(sky=['#dff8ff','#bfeaff','#9ad6f4','#7cb8e6','#5a94d0'],fog='#a8dcf0',cloud='#d6f4ff',bg=1.,amb0=(.40,.50,.62),amb1=(.80,.92,1.0),sunc=(.3,.3,.3),neonc=(0,0,0),stagec=(0,0,0),key2c=(.2,.3,.4)))
def lerpc(a,b,t):return tuple(x+(y-x)*t for x,y in zip(rgb(a) if isinstance(a,str) else tuple(a)+(1,)*(len(a)==3),rgb(b) if isinstance(b,str) else tuple(b)+(1,)*(len(b)==3)))
def mood(a,b=None,t=0):
    A_,B_=MOOD[a],MOOD[b or a]
    for i in range(5):E[i].color=lerpc(A_['sky'][i],B_['sky'][i],t)
    fc=lerpc(A_['fog'],B_['fog'],t)
    for s in FG:s.default_value=fc
    CLM.node_tree.nodes['E'].inputs[0].default_value=lerpc(A_['cloud'],B_['cloud'],t);BG.inputs[1].default_value=A_['bg']+(B_['bg']-A_['bg'])*t
    SHAD.node_tree.nodes['E'].inputs[0].default_value=lerpc(A_.get('shad','#a98754'),B_.get('shad','#a98754'),t)
    for k in('amb0','amb1','sunc','neonc','stagec','key2c'):_n[k].outputs[0].default_value=lerpc(A_[k],B_[k],t)
