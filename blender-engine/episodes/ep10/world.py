# the dockyard: container canyon along Y, wet concrete, slot reels at the far end (+Y), moods per phase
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
_dir('sun',(-.55,-.62,.42),(1,.45,.2,1));_dir('back',(.3,.8,.2),(0,0,0,1));_pt('neon',(0,27,13),(1,.2,.6,1),16);_pt('flash',(0,0,-50),(0,0,0,1),6);_pt('stage',(0,0,9),(0,0,0,1),9);_pt('key2',(0,-4,5),(.25,.2,.4,1),10)
for i,(x_,y_) in enumerate(((-4.9,-1.5),(4.9,-1.5),(-4.9,11),(4.9,11))):_pt('lamp%d'%i,(x_,y_,5.7),(1.1,.42,.10,1),3.2)
_l.new(_v('MULTIPLY',_gi.outputs[0],_T),_go.inputs[0])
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
CL,CW,CH=6.06,2.44,2.6
def corr(L,H,amp=.045,n=22):   # corrugated wall in (u along L, out)
    P=[];x=-L/2+.12;st=(L-.24)/n
    for i in range(n):P+=[(x,0),(x+st*.32,0),(x+st*.5,-amp),(x+st*.82,-amp)];x+=st
    return P+[(L/2-.12,0)]
def contgeo(open_=False):
    g=Geo();L,Wd,H=CL,CW,CH;P=corr(L,H);k=len(P)
    for s in(1,-1):
        v=[(s*(Wd/2-.03+o),u,z) for z in(.13,H-.13) for u,o in P];f=[(i,i+1,k+i+1,k+i) if s>0 else (i+1,i,k+i,k+i+1) for i in range(k-1)];g.add((v,f),(0,0,H/2))
    Q=corr(Wd-.1,H,.045,8);k=len(Q)
    if not open_:
        for s in(1,-1):
            v=[(u,s*(L/2-.03+o),z) for z in(.13,H-.13) for u,o in Q];f=[(i+1,i,k+i,k+i+1) if s>0 else (i,i+1,k+i+1,k+i) for i in range(k-1)];g.add((v,f),(0,0,H/2))
            if s<0:
                for x in(-.62,-.22,.22,.62):g.box(x,-L/2-.035,H/2,.045,.05,H-.3)
                g.box(0,-L/2-.01,H/2,.03,.05,H-.2)
    g.nw=len(g.f)
    g.box(0,0,H-.09,Wd-.06,L-.06,.06);g.box(0,0,.12,Wd-.06,L-.06,.06)
    for x in(-1,1):
        for y in(-1,1):g.box(x*(Wd/2-.06),y*(L/2-.06),H/2,.13,.13,H)
        for z in(.08,H-.07):g.box(x*(Wd/2-.05),0,z,.11,L-.2,.14)
    for y in(-1,1):
        for z in(.08,H-.07):g.box(0,y*(L/2-.05),z,Wd-.2,.11,.14)
    return g
CG=contgeo();CMESH={}
def container(x,y,z,m,rz=0,g=None):
    if g is None and m in CMESH:o=link(D.objects.new('ct',CMESH[m]))
    else:
        q=g or CG;o=mesh('ct',q.v,q.f,W[m]);o.data.materials.append(W[m+'_f']);nw=q.nw+2;o.data.polygons.foreach_set('material_index',[0 if i<q.nw else 1 for i in range(len(q.f))])
        if g is None:CMESH[m]=o.data
    o.location=(x,y,z);o.rotation_euler=(0,0,rz);return o
cols=['crimson','mustard','steel','teal','rust','grey'];TOP={}
for s in(-1,1):
    for iy,y in enumerate(np.arange(-26,33,6.35)):
        hts=[2,3,3,4,3,4,3,4,3,2][iy%10]+(s>0)*(iy%2)
        for k in range(hts):container(s*(7.6+R.uniform(-.12,.12)+(k>1)*R.uniform(0,.3)),y+R.uniform(-.15,.15),k*CH,cols[(iy*2+k*3+(s>0)*2+R.randrange(2))%6],R.uniform(-.012,.012))
        TOP[(s,iy)]=(y,hts*CH)
        for k in range(hts+1+R.randrange(2)):container(s*10.6,y+3,k*CH,cols[(iy+k*2+3)%6])
hero=container(-4.35,8.2,0,'steel',math.pi/2*0+.0)   # the one Torren stands on
back=[container(x,29.5+abs(x)*.1,k*CH,cols[(int(x*2)+k)%6],math.pi/2) for x in(-3.2,3.2) for k in range(2)]
# ground: wet concrete with puddles
m,n,l=newm('ground');g=n.new('ShaderNodeNewGeometry');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.42;no.inputs['Detail'].default_value=3;l.new(g.outputs['Position'],no.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';mr.inputs[1].default_value=.44;mr.inputs[2].default_value=.54;l.new(no.outputs[0],mr.inputs[0])
n4=n.new('ShaderNodeTexNoise');n4.inputs['Scale'].default_value=3.2;n4.inputs['Detail'].default_value=5;l.new(g.outputs['Position'],n4.inputs[0]);cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[0].color=rgb('#3a3648');cr.color_ramp.elements[1].color=rgb('#5c5870');l.new(n4.outputs[0],cr.inputs[0]);e0=setshade(n,l,cr.outputs[0])
gl=n.new('ShaderNodeBsdfGlossy');rr_=n.new('ShaderNodeMapRange');l.new(mr.outputs[0],rr_.inputs[0]);rr_.inputs[3].default_value=.03;rr_.inputs[4].default_value=.20;l.new(rr_.outputs[0],gl.inputs['Roughness']);lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;fa=n.new('ShaderNodeMapRange');l.new(mr.outputs[0],fa.inputs[0]);fa.inputs[3].default_value=.78;fa.inputs[4].default_value=.26;f2=n.new('ShaderNodeMath');f2.operation='MULTIPLY_ADD';l.new(lw.outputs['Facing'],f2.inputs[0]);f2.inputs[1].default_value=.35;l.new(fa.outputs[0],f2.inputs[2]);f3=n.new('ShaderNodeMath');f3.operation='MINIMUM';l.new(f2.outputs[0],f3.inputs[0]);f3.inputs[1].default_value=.86;mxg=n.new('ShaderNodeMixShader');l.new(f3.outputs[0],mxg.inputs[0]);l.new(e0.outputs[0],mxg.inputs[1]);l.new(gl.outputs[0],mxg.inputs[2])
fogged(m,n,l,mxg,24,95,.75);W['ground']=m;ground=mesh('ground',[(-90,-90,0),(90,-90,0),(90,140,0),(-90,140,0)],[(0,1,2,3)],m)
for k in range(-6,8):mesh('seam',*boxg(0,k*4.5,.002,13,.035,.004),W['dark'])
W['paint']=pbr('paint','#c9a12e',.6,.35,True,5)
for x in(-5.6,5.6):mesh('line',*boxg(x,4,.004,.14,62,.006),W['paint'])
# cranes, lamps, chains, far city lights
def crane(x,y,s,lean=1):
    g=Geo()
    for a in(-1,1):
        for b_ in(-1,1):g.box(a*3,b_*2,11,.55,.55,22)
        g.box(a*3,0,14,.4,4,.4);g.box(a*3,0,7,.4,4,.4)
    g.box(0,0,22,7,4.6,.9);g.box(lean*9,0,23.2,30,1.1,1.0);g.box(0,0,27,.6,.6,9);g.box(lean*-4,0,21,2.2,2.2,2)
    for i in range(7):g.box(lean*(-2+i*3.6),0,23.9+(6-i)*.5,.2,.2,1.2+(6-i)*.9)
    g.box(lean*15,0,17,.1,.1,12);g.box(lean*15,0,11,2.4,1,.5);o=mesh('crane',[(a*s,b_*s,c_*s) for a,b_,c_ in g.v],g.f,W['dark']);o.location=(x,y,0);return o
crane(-26,48,1.25,1);crane(27,62,1.5,-1);crane(-34,-46,1.3,1);crane(24,-58,1.5,-1)
GL={k:emit('g_'+k,c,s) for k,(c,s) in dict(lamp=('#ffa64a',1.5),city=('#ffc27a',1.),magenta=('#ff3fae',1.05),amber=('#ffa51e',1.05),blue=('#2f8bff',1.05),green=('#2cf59a',1.0),gold=('#ffc62e',1.0),white=('#ffffff',1.1),cyan=('#42e6ff',1.1),red=('#ff2440',1.05),black=('#0b080d',1.),pink=('#ff8fd0',1.)).items()}
lampo=[]
for s in(-1,1):
    for y in(-14,-1.5,11,23):
        g=Geo().box(s*6.25,y,3.1,.09,.09,6.2).box(s*5.85,y,6.2,.9,.09,.09);mesh('post',g.v,g.f,W['iron_'],.015);o=mesh('lamp',*boxg(0,0,0,.42,.24,.16),GL['lamp']);o.location=(s*5.45,y,6.08);lampo.append(o)
chains=[]
for i in range(6):
    s=-1 if i%2 else 1;g=Geo()
    for k in range(11):g.box(0,0,-.16*k,.05+.06*(k%2),.11-.06*(k%2),.13)
    o=mesh('chain',g.v,g.f,W['iron_']);o.location=(s*(6.1),-9+i*6.6,5.4);chains.append(o)
for i in range(150):
    a=R.uniform(-1,1);y=R.choice([R.uniform(70,130),R.uniform(-130,-75)]);q=R.uniform(.12,.38);o=mesh('city',*boxg(a*70,y,R.uniform(.5,9)*(1+abs(a)),q,q,q),GL[R.choice(['city','city','lamp','blue','pink'])])
# ---- slot reels
RY_,RZ_,RR,RWd,RS=35.,14.6,5.4,4.9,5.55
REEL=[];RM=[]
for i in range(3):
    m,n,l=newm('reel%d'%i);uv=n.new('ShaderNodeUVMap');ts=[]
    for nm in('reel','reel_blur1','reel_blur2'):t=n.new('ShaderNodeTexImage');t.image=D.images.load(f'{HERE}/tex/{nm}.png',check_existing=True);l.new(uv.outputs[0],t.inputs[0]);ts.append(t.outputs[0])
    a=n.new('ShaderNodeMix');a.data_type='RGBA';a.name='b1';l.new(ts[0],a.inputs[6]);l.new(ts[1],a.inputs[7]);b=n.new('ShaderNodeMix');b.data_type='RGBA';b.name='b2';l.new(a.outputs[2],b.inputs[6]);l.new(ts[2],b.inputs[7]);tn=n.new('ShaderNodeMix');tn.data_type='RGBA';tn.blend_type='MULTIPLY';tn.name='tint';tn.inputs[0].default_value=1;tn.inputs[7].default_value=(1,1,1,1);l.new(b.outputs[2],tn.inputs[6])
    e=n.new('ShaderNodeEmission');e.name='E';e.inputs[1].default_value=1.;l.new(tn.outputs[2],e.inputs[0]);tr=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');x.name='A';x.inputs[0].default_value=1.;l.new(tr.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);o=n.new('ShaderNodeOutputMaterial');l.new(x.outputs[0],o.inputs[0]);RM.append(m)
    v=[];f=[];uvs=[];N_=96
    for j in range(N_+1):
        th=2*math.pi*j/N_
        for sx in(-1,1):v.append((sx*RWd/2,-RR*math.cos(th),RR*math.sin(th)))
    f=[(j*2,j*2+1,j*2+3,j*2+2) for j in range(N_)];me=D.meshes.new('drum');me.from_pydata(v,[],f);u=me.uv_layers.new()
    for q in me.polygons:
        for li,vi in zip(q.loop_indices,q.vertices):u.data[li].uv=(vi%2,(vi//2)/N_)
    me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*N_);d=link(D.objects.new('drum',me));d.location=((i-1)*RS,RY_,RZ_);REEL.append(d)
def tubeo(name,P,r,m,closed=False):
    v,f=rig.tube(P,[r]*len(P),(0.1,1,.2),8,not closed);o=mesh(name,v,f,m,0,True);return o
FRM=[];WH=4.75   # window half height
for i in range(3):
    x=(i-1)*RS;y=RY_-RR-.25;w=RWd/2+.22;P=[(x-w,y,-WH),(x+w,y,-WH),(x+w,y,WH),(x-w,y,WH),(x-w,y,-WH)];Q=[]
    for a,b in zip(P,P[1:]):Q+=[tuple(np.array(a)*(1-t)+np.array(b)*t) for t in(0.03,.35,.65,.97)]
    o=tubeo('frm',Q+[Q[0]],.16,GL['magenta']);o.location=(0,0,RZ_);FRM.append(o)
    m_=mesh('mask',*boxg(x,y+.35,WH+2.2,RWd+.5,.2,4.2),W['dark']);m_.location=(0,0,RZ_);FRM.append(m_);m_=mesh('mask',*boxg(x,y+.35,-WH-2.2,RWd+.5,.2,4.2),W['dark']);m_.location=(0,0,RZ_);FRM.append(m_)
pay=[tubeo('pay',[(s*8.55,RY_-RR-.4,0),(s*9.6,RY_-RR-.4,0)],.3,GL['amber']) for s in(-1,1)]
for p in pay:p.location=(0,0,RZ_);FRM.append(p)
FRMX=[o.location.z for o in FRM]
ARCH=[]
for i,(y,rr,c_) in enumerate(((17,6.2,'magenta'),(23,6.7,'amber'),(29,7.4,'blue'))):
    o=tubeo('arch',[(rr*math.cos(a),y,2.2+rr*.95*math.sin(a)) for a in np.linspace(-.35,math.pi+.35,40)],.10,GL[c_]);ARCH.append(o)
LF=D.fonts.load(HERE+'/LilitaOne.ttf')
def text(s,size,m,x,y,z,ext=.12,rx=math.pi/2):
    c_=D.curves.new('t','FONT');c_.body=s;c_.font=LF;c_.size=size;c_.extrude=ext;c_.align_x='CENTER';c_.align_y='CENTER';o=link(D.objects.new('t',c_));c_.materials.append(m);o.location=(x,y,z);o.rotation_euler=(rx,0,0);noinfluence(o);return o
CLK=text('04:00',4.6,GL['green'],0,RY_-RR-.5,RZ_+8.6);JP=text('JACKPOT!',4.3,GL['gold'],0,RY_-RR-.8,RZ_+13.6)
H777=[text('7',.95,GL['gold'],(i-1)*.78,0,0,.05) for i in range(3)];BANG=text('!',.62,GL['gold'],0,0,0,.03);BANGB=text('!',.62,GL['black'],0,0,0,.02);BANGB.data.offset=.045
for o in(ground,):o.visible_diffuse=False
for o in REEL+FRM+ARCH+lampo:noinfluence(o)
# equaliser bars on top of the stacks, floating speakers
EQ=[]
for s in(-1,1):
    for i in range(16):
        o=mesh('eq',*boxg(0,0,.5,.62,.62,1),GL[['green','gold','magenta','cyan'][i%4]]);y=-4+i*2.0;o.location=(s*6.55,y,0);noinfluence(o);EQ.append((o,s,i,y))
SPK=[]
for s in(-1,1):
    for i,(y,z) in enumerate(((9,8.6),(19,10.5))):
        e=D.objects.new('e',None);link(e);e.location=(s*4.9,y,z);b1=mesh('spk',*boxg(0,0,0,1.7,1.1,2.7),W['dark'],.03);b1.parent=e;cs=[]
        for zz,rr in((-.5,.62),(.72,.36)):
            v,f=rig.sphere(np.array([0,-.55,zz]),(rr,.10,rr));o=mesh('cone',v,f,GL['magenta' if i else 'green'],0,True);v,f=rig.sphere(np.array([0,-.62,zz]),(rr*.72,.12,rr*.72));o2=mesh('cone',v,f,W['iron_'],0,True);o.parent=o2.parent=e;cs+=[o,o2];noinfluence(o)
        SPK.append((e,s,i,cs))
# spotlights: additive beams from the sky
BEAM=[]
for i in range(6):
    m=emit('beam%d'%i,['#29f59a','#ffd23a'][i%2],.10,add=True);v,f=[],[]
    for j in range(24):a=2*math.pi*j/24;v+=[(.25*math.cos(a),.25*math.sin(a),0),(2.0*math.cos(a),2.0*math.sin(a),-26)]
    f=[(j*2,j*2+1,(j*2+3)%48,(j*2+2)%48) for j in range(24)];o=mesh('beam',v,f,m,0,True);noinfluence(o);o.visible_glossy=False;BEAM.append((o,m))
# the crimson container Kade is blown through
HG=contgeo(True);hc=container(0,0,0,'crimson',0,HG);hc.location=(0,5.2,0);W['inside']=pbr('inside','#3c1420',.8)
door=[]
for s in(-1,1):
    g=Geo();Q=corr(1.12,CH,.05,5);k=len(Q);bx=lambda u:.20*(1-min(1,abs(u*1.0)/.56))   # dented in the middle
    v=[(u,o-.03-bx(u)*(1-abs(z-1.2)/1.3),z-1.2) for z in(0,.5,1.2,1.9,2.4) for u,o in Q];f=[(r_*k+i,r_*k+i+1,(r_+1)*k+i+1,(r_+1)*k+i) for r_ in range(4) for i in range(k-1)];f+=[q[::-1] for q in f];g.add((v,f))
    for x in(-.25,.25):g.box(x,-.09,0,.05,.05,2.3)
    door.append(mesh('door',g.v,g.f,W['crimson'],.018))
# sky
w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0]);SKY=n.new('ShaderNodeValToRGB');l.new(sx.outputs[2],SKY.inputs[0]);E=SKY.color_ramp.elements;E[0].position=0;E[1].position=.09
for p in(.22,.45,.9):E.new(p)
l.new(SKY.outputs[0],n['Background'].inputs[0]);BG=n['Background']
clouds=[]
CLM=emit('cloud','#b0628f',.8)
for i in range(16):
    a=R.uniform(-1,1);yy=R.choice([120,-120]);g=Geo();x0=a*75
    for j in range(5):v,f=rig.sphere(np.array([x0+(j-2)*6+R.uniform(-1,1),yy,26+abs(a)*8+R.uniform(0,22)*0+ (i%4)*8]),(R.uniform(5,8),2,R.uniform(1.6,2.8)));g.add((v.tolist(),f))
    clouds.append(mesh('cloud',g.v,g.f,CLM,0,True))
MOOD=dict(dusk=dict(sky=['#ff8a4a','#f0607a','#a8488f','#4d3080','#1d1850'],fog='#a85a86',cloud='#c2607f',bg=1.,amb0=(.16,.10,.26),amb1=(.42,.30,.62),sunc=(1.15,.52,.30),neonc=(0,0,0),stagec=(0,0,0),key2c=(.30,.22,.42)),
 neon=dict(sky=['#7a2f86','#5a2a8c','#36206f','#1f1652','#0e0c32'],fog='#4a2a78',cloud='#4b2d78',bg=1.,amb0=(.12,.09,.30),amb1=(.30,.22,.62),sunc=(.10,.07,.30),neonc=(1.5,.35,1.15),stagec=(0,0,0),key2c=(.45,.28,.70)),
 fever=dict(sky=['#1f8f84','#1c6478','#2a3a80','#1c2464','#0c1440'],fog='#1f6a72',cloud='#2f5a86',bg=1.,amb0=(.06,.16,.24),amb1=(.18,.42,.50),sunc=(.10,.20,.28),neonc=(1.2,.80,.25),stagec=(.35,1.5,.80),key2c=(.25,.55,.50)),
 storm=dict(sky=['#1f7a94','#1c4f86','#23307c','#161f5c','#0a1038'],fog='#1f5480',cloud='#33538c',bg=1.,amb0=(.06,.12,.28),amb1=(.16,.32,.62),sunc=(.10,.18,.34),neonc=(1.0,.70,.30),stagec=(.25,1.2,.70),key2c=(.20,.42,.62)))
def lerpc(a,b,t):return tuple(x+(y-x)*t for x,y in zip(rgb(a) if isinstance(a,str) else tuple(a)+(1,)*(len(a)==3),rgb(b) if isinstance(b,str) else tuple(b)+(1,)*(len(b)==3)))
def mood(a,b=None,t=0):
    A_,B_=MOOD[a],MOOD[b or a]
    for i in range(5):E[i].color=lerpc(A_['sky'][i],B_['sky'][i],t)
    fc=lerpc(A_['fog'],B_['fog'],t)
    for s in FG:s.default_value=fc
    CLM.node_tree.nodes['E'].inputs[0].default_value=lerpc(A_['cloud'],B_['cloud'],t);BG.inputs[1].default_value=A_['bg']+(B_['bg']-A_['bg'])*t
    for k in('amb0','amb1','sunc','neonc','stagec','key2c'):_n[k].outputs[0].default_value=lerpc(A_[k],B_[k],t)
