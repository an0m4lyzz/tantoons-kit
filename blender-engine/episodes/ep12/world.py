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
_dir('sun',(-.55,-.62,.42),(1,.45,.2,1));_dir('back',(.3,.8,.2),(0,0,0,1));_pt('neon',(0,27,13),(1,.2,.6,1),16);_pt('flash',(0,0,-50),(0,0,0,1),6);_pt('stage',(0,0,9),(0,0,0,1),9);_pt('key2',(0,-4,5),(.25,.2,.4,1),10)
for i,(x_,y_) in enumerate(((-4.9,-1.5),(4.9,-1.5),(-4.9,11),(4.9,11))):_pt('lamp%d'%i,(x_,y_,5.7),(1.1,.42,.10,1),3.2)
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
# asphalt: dark, damp patches, faded lines
m,n,l=newm('ground');g=n.new('ShaderNodeNewGeometry');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.33;no.inputs['Detail'].default_value=3;l.new(g.outputs['Position'],no.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';mr.inputs[1].default_value=.46;mr.inputs[2].default_value=.56;l.new(no.outputs[0],mr.inputs[0])
n4=n.new('ShaderNodeTexNoise');n4.inputs['Scale'].default_value=2.6;n4.inputs['Detail'].default_value=5;l.new(g.outputs['Position'],n4.inputs[0]);cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[1].position=.7;cr.color_ramp.elements[0].color=rgb('#423f58');cr.color_ramp.elements[1].color=rgb('#625e7c');l.new(n4.outputs[0],cr.inputs[0]);e0=setshade(n,l,cr.outputs[0])
gl=n.new('ShaderNodeBsdfGlossy');rr_=n.new('ShaderNodeMapRange');l.new(mr.outputs[0],rr_.inputs[0]);rr_.inputs[3].default_value=.22;rr_.inputs[4].default_value=.05;l.new(rr_.outputs[0],gl.inputs['Roughness']);fa=n.new('ShaderNodeMapRange');l.new(mr.outputs[0],fa.inputs[0]);fa.inputs[3].default_value=.10;fa.inputs[4].default_value=.42;mxg=n.new('ShaderNodeMixShader');l.new(fa.outputs[0],mxg.inputs[0]);l.new(e0.outputs[0],mxg.inputs[1]);l.new(gl.outputs[0],mxg.inputs[2])
fogged(m,n,l,mxg,26,110,.75);W['ground']=m;ground=mesh('ground',[(-120,-120,0),(120,-120,0),(120,160,0),(-120,160,0)],[(0,1,2,3)],m);ground.visible_diffuse=False
W['paint']=pbr('paint','#d8d2c4',.6,.3,True,5);W['painty']=pbr('painty','#d6a02c',.6,.3,True,5)
DASH=[]
for k in range(-14,16):
    for x in(-3.6,3.6):DASH.append(mesh('dash',*boxg(x,k*4.2,.004,.15,2.0,.006),W['paint']))
for x in(-.16,.16):mesh('mid',*boxg(x,10,.004,.10,150,.006),W['painty'])
for s in(-1,1):mesh('kerb',*boxg(s*8.7,10,.09,3.2,150,.18),W['kerb'])
# buildings with real window openings and torn-off tops
def tower(cx,cy,w,d,h,mat,seed,torn=1.,name='bld',z0=0.,fl=2.7,cw=2.0,lit=.35):
    q=random.Random(seed);g=Geo();gw=Geo();gl_=Geo();gs=Geo();nz_=max(1,int((h-z0-1.2)/fl));g.box(cx,cy,(z0+h)/2,w,d,h-z0)
    if z0==0:g.box(cx,cy,1.6,w+.25,d+.25,3.2)
    for (ax,sg,L_,O_) in((0,-1,w,d),(0,1,w,d),(1,-1,d,w),(1,1,d,w)):
        nx=max(1,int((L_-.8)/cw));st=L_/nx
        for i in range(nx):
            for j in range(nz_):
                u=-L_/2+st*(i+.5);z=z0+1.2+fl*(j+.5)+(2.6 if z0==0 else 0)
                if z+1>h-.6:continue
                t_=gl_ if q.random()<lit else gw;off=sg*(O_/2+.02)
                if ax==0:t_.box(cx+u,cy+off,z,st*.58,.05,fl*.62);gs.box(cx+u,cy+off*1.0+sg*.05,z-fl*.36,st*.70,.16,.12)
                else:t_.box(cx+off,cy+u,z,.05,st*.58,fl*.62);gs.box(cx+off+sg*.05,cy+u,z-fl*.36,.16,st*.70,.12)
    if torn:   # jagged crown of broken wall and bent steel
        for k in range(int((w+d)/1.1)):
            a=q.random();side=q.randrange(4);x=cx+(a-.5)*w if side<2 else cx+(side*2-5)*w/2*.96;y=cy+(a-.5)*d if side>1 else cy+(side*2-1)*d/2*.96;hh=q.uniform(.5,3.6)*torn;s_=q.uniform(.6,1.2);g.add(([(x-s_/2,y-.18,h-.1),(x+s_/2,y-.18,h-.1),(x+s_/2,y+.18,h-.1),(x-s_/2,y+.18,h-.1),(x+q.uniform(-.2,.2),y,h+hh)],[(3,2,1,0),(0,1,4),(1,2,4),(2,3,4),(3,0,4)]))
        for k in range(5):x=cx+q.uniform(-.45,.45)*w;y=cy+q.uniform(-.45,.45)*d;gs.box(x,y,h+1.4*torn,.07,.07,2.8*torn)
    o=[mesh(name,g.v,g.f,W[mat])]
    for G_,mm in((gw,W['glassd']),(gl_,GL['win']),(gs,W['iron_'])):
        if G_.v:o.append(mesh(name+'w',G_.v,G_.f,mm))
    return o
BM=['brick','stone','blueb','brick2','greenb','stone2'];q=random.Random(5)
for s in(-1,1):
    y=-62.
    k=0
    while y<44:
        d=q.uniform(7,11);w=q.uniform(8,11);h=q.uniform(11,27);tower(s*(10.4+w/2),y+d/2,w,d-.5,h,BM[(k*2+(s>0)*3+q.randrange(2))%6],k*7+(s>0)*100,q.uniform(.6,1.3));y+=d;k+=1
for i in range(26):   # far blocks closing the horizon
    a=i/25*2*math.pi;R_=q.uniform(78,105);x,y=R_*math.sin(a),10+R_*math.cos(a)
    if abs(x)<17 and y<0 or True:tower(x,y,q.uniform(11,18),q.uniform(11,18),q.uniform(16,46),BM[i%6],300+i,1.2,'far',0,5.2,4.,.25)
# the hero tower, in three parts: base, the bay he goes through, and the top that comes down
TX,TY,TW=0.,46.,12.
TB=tower(TX,TY,TW,TW,13.,'tower',77,0,'tb',0,3.0,2.4,.45);TMID=tower(TX,TY,TW,TW,20.,'tower',78,0,'tm',13.,3.0,2.4,.45);TT=tower(TX,TY,TW,TW,44.,'tower',79,1.3,'tt',20.,3.0,2.4,.45)
g=Geo()
for z in(13.,20.):g.box(TX,TY,z,TW+.5,TW+.5,.5)
TB.append(mesh('band',g.v,g.f,W['tower2']))
ETOP=D.objects.new('etop',None);link(ETOP);ETOP.location=(TX,TY,20.)
for o in TT:o.parent=ETOP;o.location=(-TX,-TY,-20.)
# street furniture
lampo=[]
for s in(-1,1):
    for i,y in enumerate((-20,-6,8,22)):
        rz=q.uniform(-.10,.10);e=D.objects.new('e',None);link(e);e.location=(s*7.5,y,0);e.rotation_euler=(q.uniform(-.05,.05),rz,0);g=Geo().box(0,0,3.0,.13,.13,6.0).box(-s*.75,0,6.0,1.6,.11,.11).box(0,0,.3,.32,.32,.6);o=mesh('post',g.v,g.f,W['iron_'],.018);o.parent=e;o=mesh('lamp',*boxg(-s*1.45,0,5.93,.62,.26,.14),GL['lamp']);o.parent=e;lampo.append(o);noinfluence(o)
def car(x,y,rz,mat,tilt=0,z=0):
    P=[(-2.1,.35),(-2.15,.85),(-1.25,.98),(-.85,1.50),(.75,1.50),(1.25,.98),(2.1,.88),(2.15,.35)];k=len(P);v=[(sx*(.88 if zz<1.2 else .70),u,zz) for sx in(-1,1) for u,zz in P];f=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)];e=D.objects.new('e',None);link(e);e.location=(x,y,z);e.rotation_euler=(0,tilt,rz);g=Geo();g.add((v,f));o=mesh('car',g.v,g.f,W[mat],.022);o.parent=e
    g=Geo()
    for s in(-1,1):
        g.add(([(s*.885,-1.12,1.0),(s*.885,-.1,1.0),(s*.735,-.1,1.42),(s*.735,-.80,1.42)],[(0,1,2,3)]),(0,0,1.2));g.add(([(s*.885,.02,1.0),(s*.885,1.10,1.0),(s*.735,.68,1.42),(s*.735,.02,1.42)],[(0,1,2,3)]),(0,0,1.2))
    g.add(([(-.78,-1.235,1.02),(.78,-1.235,1.02),(.62,-.90,1.46),(-.62,-.90,1.46)],[(0,1,2,3)]),(0,0,1.));g.add(([(-.78,1.225,1.02),(.78,1.225,1.02),(.62,.83,1.46),(-.62,.83,1.46)],[(0,1,2,3)]),(0,0,1.));o=mesh('carw',g.v,g.f,W['glassd']);o.parent=e
    g=Geo()
    for sx in(-1,1):
        for u in(-1.35,1.35):v_,f_=rig.tube([(sx*.72,u,.36),(sx*.95,u,.36)],[.36,.36],(0,0,1),14,False);g.add((v_.tolist(),f_))
    o=mesh('whl',g.v,g.f,W['dark'],.018);o.parent=e
    if mat=='taxi':o=mesh('sign',*boxg(0,-.05,1.60,.62,.26,.18),GL['win']);o.parent=e;noinfluence(o)
    return e
CARS=[car(-6.2,4.5,.12,'taxi'),car(6.3,-3.2,3.0,'steel'),car(6.0,15,.5,'awr',.9,.55),car(-6.0,21,2.8,'greenb'),car(-6.4,-14,.05,'mustard'),car(6.2,-19,3.2,'brick')]
# his bicycle, leaning on a hydrant
g=Geo();gb=Geo()
for u in(-.52,.52):
    v_,f_=rig.ring(np.array([0,u,.34]),.32,.026,rig.RY(math.pi/2),26,6);g.add((v_.tolist(),f_),(0,u,.34))
    for a in range(6):aa=a*math.pi/6;v_,f_=rig.tube([(0,u+.31*math.cos(aa),.34+.31*math.sin(aa)),(0,u-.31*math.cos(aa),.34-.31*math.sin(aa))],[.005]*2,(1,0,0),4,False);g.add((v_.tolist(),f_))
for a,b in(((0,-.52,.34),(0,-.36,.84)),((0,-.38,.74),(0,.16,.70)),((0,-.38,.70),(0,.06,.30)),((0,.06,.30),(0,.20,.86)),((0,.06,.30),(0,.52,.34)),((0,.18,.72),(0,.52,.34))):v_,f_=rig.tube([a,b],[.024]*2,(1,0,0),8);gb.add((v_.tolist(),f_))
for a,b in(((-.22,-.36,.86),(.22,-.36,.86)),((0,.10,.87),(0,.32,.88))):v_,f_=rig.tube([a,b],[.028,.036],(0,0,1),8);g.add((v_.tolist(),f_))
EB=D.objects.new('eb',None);link(EB);EB.location=(-5.9,-6.6,0);EB.rotation_euler=(0,-.16,.35)
for G_,mm in((g,'dark'),(gb,'taxi')):o=mesh('bike',G_.v,G_.f,W[mm],.010);o.parent=EB
g=Geo()
for y,rr,z0,z1 in((0,.16,0,.62),(0,.20,.10,.20),(0,.19,.5,.58)):v_,f_=rig.tube([(-6.35,-6.7,z0),(-6.35,-6.7,z1)],[rr]*2,(0,1,0),12,False);g.add((v_.tolist(),f_))
v_,f_=rig.sphere(np.array([-6.35,-6.7,.64]),(.15,.15,.12));g.add((v_.tolist(),f_));mesh('hyd',g.v,g.f,W['awr'],.014)
# subway stairs with green globes: a hint of what is underneath
for s in(-1,1):
    x=s*8.2;y=11.5 if s<0 else -9.5;g=Geo()
    for u in(-1,1):g.box(x+u*.9,y,.75,.08,3.0,.08).box(x+u*.9,y,.42,.06,3.0,.06)
    for u in(-1,1):
        for v0 in(-1.5,-.5,.5,1.5):g.box(x+u*.9,y+v0,.5,.07,.07,.7)
        g.box(x+u*.9,y-1.5,1.0,.10,.10,2.0)
    mesh('rail',g.v,g.f,W['greenb'],.014);mesh('hole',*boxg(x,y,.185,1.7,2.9,.012),GL['black'])
    for u in(-1,1):v_,f_=rig.sphere(np.array([x+u*.9,y-1.5,2.15]),(.20,)*3);o=mesh('globe',v_,f_,GL['green'],0,True);noinfluence(o)
# rubble along the kerbs
g=Geo()
for i in range(90):
    s=q.choice((-1,1));x=s*q.uniform(5.2,9.6);y=q.uniform(-30,42);z=q.uniform(.08,.42);M=rig.RZ(q.uniform(0,6))@rig.RX(q.uniform(-.5,.5));v_=[np.array([x,y,z*.4+(abs(x)>7.1)*.18])+M@(np.array([a*q.uniform(.7,1.2),b*q.uniform(.7,1.1),c*q.uniform(.5,.8)])*z) for a,b,c in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))];g.add((v_,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]))
mesh('rubble',g.v,g.f,W['stone2'],.014)
# ---------------------------------------------------------------- the train whale: every plank of its hide is a subway car
WH=D.objects.new('whale',None);link(WH);WJ=D.objects.new('wjaw',None);link(WJ);WJ.parent=WH
WHM=dict(car=pbr('wcar','#8fa0b8',.4,.05,False),car2=pbr('wcar2','#6f82a0',.4,.05,False),dark=pbr('wdark','#262a42',.6,.05,False),st1=pbr('wst1','#d8533a',.5,.05,False),st2=pbr('wst2','#e2a332',.5,.05,False),steel=pbr('wsteel','#b9c3d2',.4,.05,False))
WL=30.
def prof(s):return np.interp(s,[0,.03,.10,.22,.40,.58,.78,1.],[1.5,2.35,3.5,4.7,5.2,4.8,3.5,1.7])
def wpt(s,a,out=0.):   # along the body (0 nose .. 1), angle a round it (0 = left side, pi/2 = back); body axis is +Z of the empty, belly towards -Y
    R_=prof(s)+out;return np.array([math.cos(a)*R_*1.06,math.sin(a)*R_*(.92 if math.sin(a)>0 else .80)+.55*(1-(2*s-1)**2),-s*WL])
NST=14;GW={k:Geo() for k in('car','car2','dark','st1','st2','steel','win')};GJ={k:Geo() for k in GW}
q=random.Random(8)
def panel(G_,k,s0,s1,a0,a1,o0,o1,sub=3):
    v=[];f=[]
    for o_ in(o0,o1):
        for i in range(sub+1):
            s_=s0+(s1-s0)*i/sub
            for a in(a0,(a0+a1)/2,a1):v.append(wpt(s_,a,o_))
    ix=lambda o_,i,j:(o_*(sub+1)+i)*3+j
    for i in range(sub):
        for j in range(2):f+=[(ix(1,i,j),ix(1,i,j+1),ix(1,i+1,j+1),ix(1,i+1,j)),(ix(0,i,j),ix(0,i+1,j),ix(0,i+1,j+1),ix(0,i,j+1))]
        f+=[(ix(0,i,0),ix(1,i,0),ix(1,i+1,0),ix(0,i+1,0)),(ix(0,i,2),ix(0,i+1,2),ix(1,i+1,2),ix(1,i,2))]
    for i in(0,sub):f+=[(ix(0,i,j),ix(0,i,j+1),ix(1,i,j+1),ix(1,i,j)) for j in range(2)]
    G_[k].add((v,f),wpt((s0+s1)/2,(a0+a1)/2,-1.5))
for j in range(NST):
    a0=2*math.pi*j/NST;a1=a0+2*math.pi/NST*.93;am=(a0+a1)/2;jw=math.sin(am)<-.30;s=.035+.02*(j%2)
    while s<.97:
        L_=.135*q.uniform(.9,1.1);e=min(.99,s+L_);G_=GJ if jw and s<.36 else GW
        if jw and s<.36:e=min(e,.37)
        ck='car' if (j+int(s*9))%2 else 'car2';panel(G_,ck,s,e-.008,a0,a1,-.35,.0);w_=a1-a0;panel(G_,'st1' if j%3 else 'st2',s+.004,e-.012,a0+w_*.10,a0+w_*.24,0.,.03)
        nW=4
        for i in range(nW):
            u0=s+(e-.008-s)*(i+.14)/nW;u1=s+(e-.008-s)*(i+.86)/nW
            if i==2:panel(G_,'steel',u0,u1,a0+w_*.34,a0+w_*.92,0.,.035,1);panel(G_,'dark',u0+.004,u1-.004,a0+w_*.55,a0+w_*.86,.035,.05,1)
            else:panel(G_,'win' if q.random()<.8 else 'dark',u0,u1,a0+w_*.44,a0+w_*.82,0.,.035,1)
        s=e
# dark core so nothing shows through the gaps
for G_,(s0,s1,A0,A1) in((GW,(.03,1.,0,2*math.pi)),):
    v=[];f=[];n1,m1=18,28
    for i in range(n1):
        for j in range(m1):v.append(wpt(s0+(s1-s0)*i/(n1-1),2*math.pi*j/m1,-.40))
    f=[(i*m1+j,i*m1+(j+1)%m1,(i+1)*m1+(j+1)%m1,(i+1)*m1+j) for i in range(n1-1) for j in range(m1)]+[tuple(range(m1))];G_['dark'].add((v,f))
# nose: the front of a train, with a cab window and a route sign
def slab(G_,k,x,y,z,w,d,h,tilt=0):
    c_=np.array([x,y,z]);M=rig.RX(tilt);v,f=boxg(0,0,0,w,d,h);G_[k].add(([c_+M@np.array(a) for a in v],f))
slab(GW,'car',0,.25,-.55,2.9,2.5,1.1);slab(GW,'dark',0,-.35,.02,2.2,.95,.10);slab(GW,'st1',0,-1.06,-.45,2.95,.12,.5);slab(GW,'steel',0,1.52,-.45,2.95,.12,.6);slab(GW,'win',0,.72,.03,1.5,.46,.10)
for s in(-1,1):slab(GW,'win',s*1.05,.72,.03,.30,.30,.10)
# teeth: grab poles
for i in range(9):a=-math.pi*(.12+.76*i/8);c_=wpt(.075,a,-.55);slab(GJ,'st2',c_[0],c_[1]*.92,c_[2]+.75,.13,.13,1.5)
for G_,par in((GW,WH),(GJ,WJ)):
    for k,gg in G_.items():
        if gg.v:o=mesh('wh_'+k,gg.v,gg.f,GL['win'] if k=='win' else WHM[k],.035 if k in('car','car2') else 0);o.parent=par;(noinfluence(o) if k=='win' else None)
# eyes: two huge headlamps behind steel lids
WEYE=[];EYM=emit('eye','#ffe27a',1.15);EYR=emit('eyer','#ff8a1e',1.05)
for s in(1,-1):
    a=.16 if s>0 else math.pi-.16;c_=wpt(.150,a,.10);nn=np.array([math.cos(a)*.60,-.10,.80]);nn/=np.linalg.norm(nn);e=D.objects.new('eye',None);link(e);e.parent=WH;e.scale=(1.22,)*3;e.location=tuple(c_);u=rig.nz(np.cross(np.array([0,1.,.0]),nn));M=np.stack([u,np.cross(nn,u),nn],1);e.rotation_euler=Matrix(M.tolist()).to_euler()
    def part(v_,f_,mm,ink=0,par=e):o=mesh('eyep',v_,f_,mm,ink,True);o.parent=par;noinfluence(o);return o
    part(*rig.ring(np.zeros(3),1.42,.24,np.eye(3),36,8),WHM['steel'],.035);part(*rig.sphere(np.array([0,0,-.25]),(1.36,1.36,.62),np.eye(3),10,28),EYM);part(*rig.sphere(np.array([0,0,.16]),(.62,.62,.30),np.eye(3),9,24),EYR);part(*rig.sphere(np.array([0,0,.36]),(.24,.42,.16),np.eye(3),8,18),GL['black']);part(*rig.sphere(np.array([.42,.42,.36]),(.17,.17,.08),np.eye(3),7,14),GL['white'])
    lids=[]
    for sg in(1,-1):
        v=[];n1,m1=9,22
        for i in range(n1):
            for j in range(m1):ph=math.pi*.5*i/(n1-1);th=math.pi*j/(m1-1);v.append((1.50*math.cos(th),sg*1.50*math.sin(th)*math.cos(ph),1.50*math.sin(th)*math.sin(ph)*.72))
        f=[(i*m1+j,i*m1+j+1,(i+1)*m1+j+1,(i+1)*m1+j) for i in range(n1-1) for j in range(m1-1)];o=part(v,f,WHM['car2'],0);lids.append(o)
    WEYE.append((e,lids,s))
# fins: folded doors
for s in(1,-1):
    a=-.55 if s>0 else math.pi+.55;b=wpt(.42,a,0);g=Geo();v=[];
    for i in range(6):
        u=i/5;c_=b+np.array([s*(.2+5.2*u),-1.2*u*u,-1.6*u-2.2*u*u]);w_=1.5*(1-.45*u);g.box(c_[0],c_[1],c_[2],1.12,.42,w_*2)
    o=mesh('fin',g.v,g.f,WHM['car'],.035);o.parent=WH
def whale(pos,rot,lid=1.,jaw=0.,hide=False):   # lid 0 shut .. 1 open
    WH.location=pos if not hide else(0,0,-300);WH.rotation_euler=rot;h_=np.array([0,-.8,-.37*WL]);o_=h_-rig.RX(jaw)@h_;WJ.rotation_euler=(jaw,0,0);WJ.location=tuple(o_)
    for e,L_,s in WEYE:
        for o,sg in zip(L_,(1,-1)):o.rotation_euler=(sg*(-1.30*lid),0,0)
whale((0,0,0),(0,0,0),1,0,True)
w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0]);SKY=n.new('ShaderNodeValToRGB');l.new(sx.outputs[2],SKY.inputs[0]);E=SKY.color_ramp.elements;E[0].position=0;E[1].position=.09
for p in(.22,.45,.9):E.new(p)
l.new(SKY.outputs[0],n['Background'].inputs[0]);BG=n['Background']
clouds=[]
CLM=emit('cloud','#b0628f',.8)
for i in range(16):
    a=R.uniform(-1,1);yy=R.choice([120,-120]);g=Geo();x0=a*75
    for j in range(5):v,f=rig.sphere(np.array([x0+(j-2)*6+R.uniform(-1,1),yy,26+abs(a)*8+R.uniform(0,22)*0+ (i%4)*8]),(R.uniform(5,8),2,R.uniform(1.6,2.8)));g.add((v.tolist(),f))
    clouds.append(mesh('cloud',g.v,g.f,CLM,0,True))
MOOD=dict(clash=dict(sky=['#ff9a5a','#e8607a','#8a4a9c','#3f3a8a','#161a4c'],fog='#8a5a94',cloud='#7a4a94',bg=1.,amb0=(.13,.11,.27),amb1=(.36,.32,.62),sunc=(1.0,.50,.30),neonc=(0,0,0),stagec=(0,0,0),key2c=(.28,.26,.46)),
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
    for k in('amb0','amb1','sunc','neonc','stagec','key2c'):_n[k].outputs[0].default_value=lerpc(A_[k],B_[k],t)
