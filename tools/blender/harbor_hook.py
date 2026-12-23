# Blender hook renderer for harbor episodes. The fast engine plans everything (camera, poses, dock, ropes); this only makes it prettier.
# usage: python harbor_hook.py <plan.json> <cards_dir> <out_dir> <frames e.g. 0-149>    env: PCT (size % of 720x1280), SPP (samples)
# cards_dir: p0_0000.png, p1_0000.png ... = transparent cards from the HookCard composition (the real character rig).
# Runs with the `bpy` package (pip install bpy) or: blender -b -P harbor_hook.py -- <args>. Already rendered frames are skipped (resume).
import bpy,math,random,json,sys,time,os
from mathutils import Vector as V,Euler
R=random.Random(7);D=bpy.data;S=bpy.context.scene;ARG=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:];PLAN=json.load(open(ARG[0]));CARDS=ARG[1];OUT=ARG[2];L=PLAN['layout'];
for o in list(D.objects):D.objects.remove(o)
COL=S.collection
def rgb(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(1,)
FOG=rgb('#f0a184')
def mat(name,col,rough=.75,kind=None,emit=0,fog=True,vary=.0):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();out=n.new('ShaderNodeOutputMaterial')
    if emit:
        sh=n.new('ShaderNodeEmission');sh.inputs[0].default_value=rgb(col);sh.inputs[1].default_value=emit
    else:
        sh=n.new('ShaderNodeBsdfPrincipled');sh.inputs['Base Color'].default_value=rgb(col);sh.inputs['Roughness'].default_value=rough
        if kind:
            tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');l.new(tc.outputs['Object'],mp.inputs[0]);no=n.new('ShaderNodeTexNoise');l.new(mp.outputs[0],no.inputs['Vector'])
            sc,det,k={'woodx':((1.2,14,14),5,.55),'woody':((14,1.2,14),5,.55),'woodz':((14,14,1.2),5,.55),'soft':((1.6,1.6,1.6),4,.35),'leaf':((5,5,5),3,.6),'grass':((.8,.8,.8),6,.5)}[kind]
            mp.inputs['Scale'].default_value=sc;no.inputs['Scale'].default_value=1;no.inputs['Detail'].default_value=det
            oi=n.new('ShaderNodeObjectInfo');ad=n.new('ShaderNodeVectorMath');ad.operation='ADD';l.new(tc.outputs['Object'],ad.inputs[0]);l.new(oi.outputs['Random'],ad.inputs[1]);l.new(ad.outputs[0],mp.inputs[0])
            cr=n.new('ShaderNodeValToRGB');c=rgb(col);cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.7
            cr.color_ramp.elements[0].color=tuple(x*(1-k) for x in c[:3])+(1,);cr.color_ramp.elements[1].color=tuple(min(1,x*(1+k*.5)) for x in c[:3])+(1,);l.new(no.outputs[0],cr.inputs[0])
            hs=n.new('ShaderNodeHueSaturation');mr=n.new('ShaderNodeMapRange');mr.inputs[3].default_value=1-vary;mr.inputs[4].default_value=1+vary;l.new(oi.outputs['Random'],mr.inputs[0]);l.new(mr.outputs[0],hs.inputs['Value']);l.new(cr.outputs[0],hs.inputs['Color']);l.new(hs.outputs[0],sh.inputs['Base Color'])
            bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.03;l.new(no.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],sh.inputs['Normal'])
    last=sh
    if fog:
        cd=n.new('ShaderNodeCameraData');mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=16;mr.inputs[2].default_value=150;mr.inputs[4].default_value=.78;l.new(cd.outputs['View Distance'],mr.inputs[0])
        e=n.new('ShaderNodeEmission');e.inputs[0].default_value=FOG;e.inputs[1].default_value=.85;mx=n.new('ShaderNodeMixShader');l.new(mr.outputs[0],mx.inputs[0]);l.new(sh.outputs[0],mx.inputs[1]);l.new(e.outputs[0],mx.inputs[2]);last=mx
    l.new(last.outputs[0],out.inputs[0]);return m
def inkmat():
    m=D.materials.new('ink');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=rgb('#24151a');t=n.new('ShaderNodeBsdfTransparent');g=n.new('ShaderNodeNewGeometry');lp=n.new('ShaderNodeLightPath');a=n.new('ShaderNodeMath');a.operation='SUBTRACT';a.use_clamp=True
    l.new(lp.outputs['Is Camera Ray'],a.inputs[0]);l.new(g.outputs['Backfacing'],a.inputs[1]);x=n.new('ShaderNodeMixShader');l.new(a.outputs[0],x.inputs[0]);l.new(t.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0]);return m
INK=inkmat()
W=dict(plank=mat('plank',L['colors']['plank'],.6,'woodx',vary=.28),beam=mat('beam','#8a5733',.7,'woodz',vary=.15),beamy=mat('beamy','#7a4b2d',.7,'woody'),cap=mat('cap',L['colors']['cap']),rope=mat('rope',L['colors']['rope'],.9,'soft'),red=mat('red',L['colors']['red'],.4),cream=mat('cream',L['colors']['cream'],.6,'soft'),navy=mat('navy',L['colors']['navy'],.4),teal=mat('teal',L['colors']['teal'],.6,'soft'),yel=mat('yel',L['colors']['yel'],.5,'soft'),orange=mat('orange',L['colors']['orange'],.4),white=mat('white',L['colors']['white'],.5),rock=mat('rock',L['colors']['rock'],.9,'leaf',vary=.2),sand=mat('sand',L['colors']['sand'],.95,'grass'),grass=mat('grass',L['colors']['grass'],.95,'grass'),leaf=mat('leaf',L['colors']['leaf'],.9,'leaf',vary=.25),leaf2=mat('leaf2',L['colors']['leaf2'],.9,'leaf',vary=.25),pink=mat('pink',L['colors']['pink'],.6,'soft'),roof=mat('roof',L['colors']['roof'],.8,'woodx',vary=.1),trunk=mat('trunk',L['colors']['trunk'],.9,'woodz'),iron=mat('iron',L['colors']['iron'],.35),glow=mat('glow',L['colors']['glow'],emit=5),win=mat('win',L['colors']['win'],emit=1.7),mount=mat('mount',L['colors']['mount'],.9,'grass'),snow=mat('snow',L['colors']['snow']),cloud=mat('cloud',L['colors']['cloud'],emit=.0),lily=mat('lily',L['colors']['lily'],.4))
def fin(o,m,ink=.018,bev=0,smooth=False,parent=None):
    o.data.materials.clear();o.data.materials.append(W[m] if isinstance(m,str) else m)
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    if ink:
        o.data.materials.append(INK);s=o.modifiers.new('i','SOLIDIFY');s.thickness=ink;s.offset=1;s.use_flip_normals=True;s.use_rim=False;s.material_offset=1
    if parent:o.parent=parent
    return o
CACHE={}
def prim(kind,*a,**k):
    key=(kind,a,tuple(k.items()))
    if key not in CACHE:
        getattr(bpy.ops.mesh,'primitive_'+kind+'_add')(*a,**k);o=bpy.context.object;CACHE[key]=o.data;o.data.use_fake_user=True;D.objects.remove(o)
    o=D.objects.new(kind,CACHE[key].copy());COL.objects.link(o);return o
def box(w,d,h,x,y,z,m,ink=.018,bev=.015,parent=None,rot=(0,0,0)):
    o=prim('cube',size=1);o.data.transform(__import__('mathutils').Matrix.Diagonal((w,d,h,1)));o.location=(x,y,z);o.rotation_euler=rot;return fin(o,m,ink,bev,parent=parent)
def cyl(r,h,x,y,z,m,ink=.018,r2=None,parent=None,rot=(0,0,0),v=20,bev=0):
    o=prim('cone',vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h);o.location=(x,y,z);o.rotation_euler=rot;return fin(o,m,ink,bev,v>10,parent)
def sph(r,x,y,z,m,ink=.018,s=(1,1,1),parent=None):
    o=prim('ico_sphere',subdivisions=3,radius=r);o.data.transform(__import__('mathutils').Matrix.Diagonal((*s,1)));o.location=(x,y,z);return fin(o,m,ink,0,True,parent)
def tor(R_,r,x,y,z,m,ink=.012,parent=None,rot=(0,0,0)):
    o=prim('torus',major_radius=R_,minor_radius=r,major_segments=36,minor_segments=10);o.location=(x,y,z);o.rotation_euler=rot;return fin(o,m,ink,0,True,parent)
def empty(x=0,y=0,z=0,rz=0,parent=None):
    o=D.objects.new('e',None);COL.objects.link(o);o.location=(x,y,z);o.rotation_euler[2]=rz;o.parent=parent;return o
def mesh(v,f,m,ink=.02,smooth=False,parent=None):
    me=D.meshes.new('m');me.from_pydata(v,[],f);me.update();o=D.objects.new('m',me);COL.objects.link(o);return fin(o,m,ink,0,smooth,parent)
def light(x,y,z,p,col='#ffb050',r=.12,parent=None):
    l=D.lights.new('l','POINT');l.energy=p;l.color=rgb(col)[:3];l.shadow_soft_size=r;o=D.objects.new('l',l);COL.objects.link(o);o.location=(x,y,z);o.parent=parent;return o
DK=L['deck']
def lantern(x,y,z,parent=None,p=28):
    e=empty(x,y,z,0,parent);cyl(.11,.05,0,0,.02,'iron',.01,parent=e);cyl(.075,.2,0,0,.14,'glow',0,parent=e)
    for a in range(4):cyl(.011,.22,.09*math.cos(a*1.571+.78),.09*math.sin(a*1.571+.78),.14,'iron',0,parent=e,v=6)
    cyl(.13,.1,0,0,.29,'iron',.01,r2=.03,parent=e);tor(.04,.01,0,0,.37,'iron',0,e,(1.571,0,0));light(0,-.16,.2,p,parent=e);return e
def planks(w,y0,y1,parent=None):
    y=y0+.14;
    while y<y1:
        box(w+R.uniform(-.09,.09),.262,.09,R.uniform(-.03,.03),y,DK-.045,'plank',.012,.018,parent,(0,0,R.uniform(-.018,.018)))
        for s in(-1,1):cyl(.017,.012,s*1.05,y,DK+.003,'iron',0,parent=parent,v=8)
        y+=.29
def post(x,y,z0,z1,r=.13,parent=None):cyl(r*1.08,z1-z0,x,y,(z0+z1)/2,'beam',.018,r,parent);cyl(r*1.14,.09,x,y,z1,'cap',.014,parent=parent,bev=.015);tor(r*1.09,.028,x,y,z1-.26,'rope',.008,parent)
# --- pier
planks(2.6,1.72,12)
for x in(-1.05,1.05):box(.2,10.3,.24,x,6.9,DK-.22,'beamy')
for x,z in L['pierPosts']:post(x,-z,-1.5,1.35)
for x,l,a in((-.7,.7,.25),(.1,.45,-.2),(.75,.8,.12)):box(.24,l,.08,x,1.75-l/2+.1,DK-.09,'plank',.012,rot=(.35,0,a))
for x,z in L['pierLamps']:lantern(x,-z,1.4)
for x,a,b in L['strings']:
    for i in range(1,8):
        t=i/8;sph(.05,x,-(a+(b-a)*t),1.32-.9*t*(1-t),['glow','win'][i%2],0)
def sign(lines):
    e=empty(-1.6,2.1,0,.12);box(.1,.1,1.7,.15,0,1.6,'beam',parent=e);box(1.6,.08,.78,0,-.04,2.35,'cream',.02,.03,e)
    f=D.fonts.load(os.environ['FONT']) if os.environ.get('FONT') else None
    for i,t in enumerate(lines):
        c=D.curves.new('t','FONT');c.body=t
        if f:c.font=f
        c.size=.19;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.004;o=D.objects.new('t',c);COL.objects.link(o);o.location=(0,-.088,2.35+(.5*(len(lines)-1)-i)*.235);o.rotation_euler=(1.571,0,0);o.data.materials.append(W['iron']);o.parent=e
sign(PLAN.get('sign',['DOCK RENTAL','NO REFUNDS']))
# --- shore
sv=[];n=90
for i in range(n+1):
    x=-60+120*i/n;w=.2*math.sin(x*.9)+.1*math.sin(x*2.3)
    sv+=[(x,9.2+w,-.6),(x,10.6+w,.38),(x,13+w*.6,.62),(x,60,.7)]
mesh(sv,[(i*4+j,i*4+4+j,i*4+5+j,i*4+1+j) for i in range(n) for j in(0,1)],'sand',0,True);mesh(sv,[(i*4+2,i*4+6,i*4+7,i*4+3) for i in range(n)],'grass',0,True)
trees=[]
for t in L['trees']:
    s=t['s'];h=t['h'];e=empty(t['x'],-t['z'],.6);cyl(.2*s,h,0,0,h/2,'trunk',.02,.12*s,e)
    for i,q in enumerate(t['puffs']):sph(q['r'],math.cos(q['a'])*.62*s,-math.sin(q['a'])*.55*s,h+q['y'],['leaf','leaf2'][i%2],.022,(1,1,.85),e)
    sph(.85*s,0,0,h+1.15*s,'leaf',.022,(1,1,.9),e);trees.append(e)
def house(x,y,w,d,h,c,rc,rz=0):
    e=empty(x,y,.6,rz);box(w,d,h,0,0,h/2,c,.03,.03,e)
    for i in range(1,int(h/.3)):box(w+.05,d+.05,.035,0,0,i*.3,c,.008,0,e)
    rh=w*.48;a=math.atan2(rh,w/2+.35);L=math.hypot(rh,w/2+.35)
    mesh([(-w/2,-d/2,h),(w/2,-d/2,h),(0,-d/2,h+rh*.93),(-w/2,d/2,h),(w/2,d/2,h),(0,d/2,h+rh*.93)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],c,.02,parent=e)
    for s in(-1,1):
        for k in range(7):t=(k+.5)/7;box(L/7+.07,d+.6,.09,s*(w/2+.35)*(1-t),0,h+rh*t+.03,rc,.018,.02,e,(0,s*(a+.1),0))
    F=-d/2;box(.95,.1,1.75,0,F-.02,.87,'white',.018,.02,e);box(.75,.1,1.6,0,F-.06,.8,'navy',.012,.02,e);sph(.045,.26,F-.13,.8,'yel',.006,parent=e);box(1.2,.5,.12,0,F-.3,.06,'plank',parent=e)
    for s in(-1,1):
        X=s*w*.32;box(.92,.1,1.0,X,F-.02,h*.56,'white',.018,.02,e);box(.72,.1,.8,X,F-.05,h*.56,'win',0,0,e);box(.72,.12,.05,X,F-.06,h*.56,'white',0,0,e);box(.05,.12,.8,X,F-.06,h*.56,'white',0,0,e);box(.98,.28,.18,X,F-.16,h*.56-.6,'beam',.015,.02,e)
        for k in range(5):sph(.09,X-.36+k*.18,F-.2,h*.56-.46,['red','yel','pink'][k%3],.008,parent=e)
        for q in(-1,1):box(.2,.06,.95,X+q*.6,F-.04,h*.56,rc,.012,.02,e)
    box(.5,.5,1.3,w*.24,.3,h+rh*.95,'rock',.022,.03,e);light(0,F-1,1.6,40,parent=e);return e
for x,z,w,d,h,c,rc,ry in L['houses']:house(x,-z,w,d,h,c,rc,ry)
le=empty(L['lighthouse'][0],-L['lighthouse'][1],.6)
for i in range(7):cyl(1.6-i*.12,1.7,0,0,.85+i*1.7,['red','white'][i%2],.035,1.6-(i+1)*.12,le,v=32)
cyl(1.15,.2,0,0,12,'navy',.03,parent=le);cyl(.6,1.1,0,0,12.6,'glow',0,parent=le);cyl(1,1,0,0,13.6,'red',.03,.05,le)
for i,q in enumerate(L['hills']):sph(q['r'],q['x'],-q['z'],-3,['leaf2','leaf'][i%2],0,(1,1,q['k']))
for q in L['mounts']:cyl(46,q['h'],q['x'],-q['z'],q['h']/2-3,'mount',0,0,v=8);cyl(46*.29,q['h']*.29,q['x'],-q['z'],q['h']*.858-2.6,'snow',0,0,v=8)
for i,q in enumerate(L['bushes']):sph(q['r'],q['x'],-q['z'],.85,['leaf','leaf2'][i%3>0],.018,(1.15,1,.8))
for q in L['rocks']:
    o=prim('ico_sphere',subdivisions=1,radius=q['r']);o.location=(q['x'],-q['z'],.08);o.rotation_euler=(q['a'],0,q['a']*2);fin(o,'rock',.018,.04)
reeds=[]
for i,q in enumerate(L['reeds']):
    h=q['h'];o=cyl(.032,h,0,0,0,['leaf','leaf2'][i%2],.008,.004,v=6);o.data.transform(__import__('mathutils').Matrix.Translation((0,0,h/2)));o.location=(q['x'],-q['z'],-.02);reeds.append((o,q['p']))
    if i%5==0:cyl(.055,.24,0,0,h,'trunk',.008,parent=o,v=10)
for i,q in enumerate(L['flowers']):sph(.075,q['x'],-q['z'],.76,['yel','pink','white'][i%3],.007)
for i,q in enumerate(L['lilies']):
    x,y=q['x'],-q['z'];cyl(.24,.03,x,y,.045,'lily',.01,v=18)
    if i%3==0:
        for k in range(6):sph(.055,x+.06*math.cos(k*1.05),y+.06*math.sin(k*1.05),.11,'pink',.006,(1,1,1.5))
buoys=[]
for q in L['buoys']:
    e=empty(q['x'],-q['z'],0);sph(.28,0,0,.06,q['c'],.016,parent=e);cyl(.288,.09,0,0,.08,'white',.01,parent=e,v=28);cyl(.03,.4,0,0,.45,'iron',.008,parent=e,v=8);sph(.05,0,0,.68,'glow',0,parent=e);buoys.append((e,q['p']))
for c in L['clouds']:
    for q in c['puffs']:sph(q['r'],c['x']+q['x'],-c['z'],c['y']+q['y'],'cloud',0,(1.3,.7,.62))
# --- raft
RA=empty();planks(2.7,-1.45,1.45,RA)
for x in(-1.05,1.05):box(.2,2.9,.24,x,0,DK-.22,'beamy',parent=RA)
for y in(-1,0,1):
    for i,x in enumerate((-.88,0,.88)):
        cyl(.29,.76,x,y,.12,['orange','navy','orange'][i],.018,parent=RA,rot=(0,1.571,0),v=28,bev=.03)
        for q in(-.22,.22):cyl(.303,.07,x+q,y,.12,'cap',.008,parent=RA,rot=(0,1.571,0),v=28)
for x,y in((-1.3,-1.25),(-1.3,1.25),(1.3,1.25)):post(x,y,-.3,1.25,parent=RA)
lantern(1.3,1.25,1.3,RA,22)
KN=V((1.02,-.42,DK));post(KN.x,KN.y,-.3,1.38,.15,RA)
for i in range(8):tor(.2+.02*(i%2),.046,KN.x,KN.y,.84+i*.063,'rope',.012,RA,(R.uniform(-.17,.17),R.uniform(-.17,.17),0))
def knot():
    c=D.curves.new('k','CURVE');c.dimensions='3D';c.bevel_depth=.046;c.bevel_resolution=4;s=c.splines.new('POLY');n=90;s.points.add(n-1);s.use_cyclic_u=True
    for i in range(n):
        t=i/n*2*math.pi;r=.1*(2+math.cos(3*t))/2+.02;s.points[i].co=(r*math.cos(2*t),.07*math.sin(3*t),r*math.sin(2*t),1)
    o=D.objects.new('k',c);COL.objects.link(o);dg=bpy.context.evaluated_depsgraph_get();me=D.meshes.new_from_object(o.evaluated_get(dg));D.objects.remove(o);o=D.objects.new('k',me);COL.objects.link(o);o.location=(KN.x-.02,KN.y-.25,1.12);o.scale=(1.35,)*3;fin(o,'rope',.012,0,True,RA)
knot()
box(.62,.5,.45,-.85,.75,DK+.23,'beam',parent=RA);box(.68,.56,.07,-.85,.75,DK+.47,'red',parent=RA);cyl(.13,.32,-.23,.65,DK+.16,'navy',.014,.16,RA);tor(.155,.02,-.23,.65,DK+.31,'white',.008,RA)
g=empty(-1.3,-1.43,1.0,0,RA)
for i in range(8):
    vs=[];fs=[];a0=i*math.pi/4
    for a in range(7):
        t=a0+a/6*math.pi/4
        for b in range(10):p=b/10*2*math.pi;r=.24+.078*math.cos(p);vs.append((r*math.cos(t),.078*math.sin(p),r*math.sin(t)))
    for a in range(6):
        for b in range(10):fs.append((a*10+b,a*10+(b+1)%10,a*10+10+(b+1)%10,a*10+10+b))
    mesh(vs,fs,['white','red'][i%2],.012,True,g)
def gull(parent,x,y,z,fly=False):
    e=empty(x,y,z,0,parent);sph(.14,0,0,.07,'white',.012,(1,1.75,.95),e);h=empty(0,-.18,.2,0,e);sph(.105,0,0,.05,'white',.012,parent=h);cyl(.038,.15,0,-.15,.03,'orange',.008,.004,h,(1.571,0,0),10)
    for s in(-1,1):sph(.02,s*.055,-.082,.08,'iron',0,parent=h)
    w=[]
    if fly:
        for s in(-1,1):q=empty(s*.08,0,.1,0,e);box(.62,.2,.03,s*.3,0,0,'white',.012,.01,q);box(.16,.18,.035,s*.67,0,0,'iron',.008,.01,q);w.append((q,s))
    else:
        for s in(-1,1):sph(.1,s*.09,.06,.09,'mount',.01,(.45,2,.8),e)
        for s in(-1,1):cyl(.012,.1,s*.05,0,-.06,'orange',.006,parent=e,v=6)
    return e,h,w
sit=gull(RA,-1.3,1.25,1.4);fl=[gull(None,0,0,0,True) for _ in range(4)]
# --- rowboat
BO=empty()
def hull():
    n=30;J=8
    def P(t,u,k):
        w=.64*math.sin(math.pi*min(1,t*.94+.06))**.62*(.55+.45*u**.6)*k;return w,(t-.5)*3*(.86+.14*u),-.18+u*.68+.26*abs((t-.5)*2)**2.4*u
    for a,b,m,k in((0,.45,'navy',1),(.45,.74,'white',1.005),(.74,1,'red',1.02)):
        v=[];f=[]
        for s in(-1,1):
            for i in range(n+1):
                for j in range(J+1):w,y,z=P(i/n,a+(b-a)*j/J,k);v.append((s*w,-y,z))
        o=(n+1)*(J+1)
        for h in(0,1):
            for i in range(n):
                for j in range(J):
                    q=h*o+i*(J+1)+j;r=q+J+1;fc=(q,r,r+1,q+1);f.append(fc if h==0 else fc[::-1])
        ob=mesh(v,f,m,0,True,BO);s=ob.modifiers.new('t','SOLIDIFY');s.thickness=.04;s.offset=-1;ob.data.materials.append(INK);s=ob.modifiers.new('i','SOLIDIFY');s.thickness=.016;s.offset=1;s.use_flip_normals=True;s.use_rim=False;s.material_offset=1
hull();o=cyl(1,.03,0,0,.02,'plank',0,parent=BO,v=30);o.scale=(.5,1.3,1)
for y in(-.8,-.05,.75):box(1.08,.28,.07,0,y,.3,'plank',.012,.02,BO)
for s in(-1,1):
    cyl(.03,2,s*.25,-.1,.42,'beam',.01,parent=BO,rot=(1.571-.08,0,s*.12),v=10);box(.18,.45,.035,s*.14,.95,.5,'yel',.01,.01,BO)
# --- water
def water():
    m=D.materials.new('water');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=rgb('#0c6f86');b.inputs['Roughness'].default_value=.07;b.inputs['IOR'].default_value=1.4
    g=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1.5,1);l.new(g.outputs['Position'],mp.inputs[0])
    a=n.new('ShaderNodeTexNoise');a.noise_dimensions='4D';a.inputs['Scale'].default_value=1.0;a.inputs['Detail'].default_value=2.5;l.new(mp.outputs[0],a.inputs['Vector'])
    bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.22;l.new(a.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
    cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[0].color=rgb('#085a76');cr.color_ramp.elements[1].position=.68;cr.color_ramp.elements[1].color=rgb('#2aa8a8');l.new(a.outputs[0],cr.inputs[0]);l.new(cr.outputs[0],b.inputs['Base Color'])
    o=prim('plane',size=500);fin(o,m,0);return a
WN=water()
# --- cards
def card(img,order):
    m=D.materials.new('card');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');t=n.new('ShaderNodeTexImage');t.image=img;e=n.new('ShaderNodeEmission');mu=n.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;mu.inputs[7].default_value=(1,.93,.86,1);l.new(t.outputs[0],mu.inputs[6]);l.new(mu.outputs[2],e.inputs[0]);tr=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');l.new(t.outputs[1],x.inputs[0]);l.new(tr.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0])
    me=D.meshes.new('c');w,h,ft=PLAN['card']['w'],PLAN['card']['h'],PLAN['card']['foot'];me.from_pydata([(-w/2,0,-ft),(w/2,0,-ft),(w/2,0,h-ft),(-w/2,0,h-ft)],[],[(0,1,2,3)]);uv=me.uv_layers.new();
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=c
    ob=D.objects.new('c',me);COL.objects.link(ob);me.materials.append(m);return ob
NP=len(PLAN['frames'][0]['people']);IM=[D.images.load(f'{CARDS}/p{i}_0000.png') for i in range(NP)];CD=[card(q,i) for i,q in enumerate(IM)]
# --- ropes
def rope():
    c=D.curves.new('r','CURVE');c.dimensions='3D';c.bevel_depth=.026;c.use_fill_caps=True;c.bevel_resolution=3;s=c.splines.new('NURBS');s.points.add(9);s.use_endpoint_u=True;s.order_u=4;o=D.objects.new('r',c);COL.objects.link(o);c.materials.append(W['rope']);return s
RO=[rope() for _ in PLAN['frames'][0]['ropes']]
def cat(P,n=10):
    out=[];m=len(P)-1
    for i in range(n):
        u=i/(n-1)*m;k=min(m-1,int(u));t=u-k;a,b,c,d=P[max(0,k-1)],P[k],P[k+1],P[min(m,k+2)];out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out
def setr(s,P):
    for p,q in zip(s.points,cat(P)):p.co=(*q,1)
# --- light, sky
sun=D.lights.new('s','SUN');sun.energy=4.2;sun.color=(1,.66,.38);sun.angle=.03;so=D.objects.new('s',sun);COL.objects.link(so);so.rotation_euler=Euler((math.radians(58),0,math.radians(-52)))
w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0]);cr=n.new('ShaderNodeValToRGB');l.new(sx.outputs[2],cr.inputs[0]);E=cr.color_ramp.elements;E[0].position=0;E[0].color=rgb('#ffbe7d');E[1].position=1;E[1].color=rgb('#3a4f9e')
for p,c in((.1,'#ff9d7c'),(.25,'#e88aa0'),(.5,'#8d79bf')):e=E.new(p);e.color=rgb(c)
l.new(cr.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=.85
# --- motion: straight from the engine's plan
from mathutils import Matrix
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)));Ci=C.inverted()
conv=lambda q:V((q[0],-q[2],q[1]))
def pose(o,q):o.matrix_world=C@(Matrix.Translation(q['p'])@Euler(q['r'],'ZYX').to_matrix().to_4x4())@Ci
cd=D.cameras.new('c');CO=D.objects.new('c',cd);COL.objects.link(CO);S.camera=CO;cd.sensor_fit='VERTICAL';cd.clip_end=600;cd.dof.use_dof=True
def setf(f):
    P=PLAN['frames'][f];pose(RA,P['raft']);pose(BO,P['boat'])
    m=P['m'];CO.matrix_world=C@Matrix([[m[c*4+r_] for c in range(4)] for r_ in range(4)]);cd.angle=math.radians(P['fov']);cd.dof.focus_distance=P['focus'];cd.dof.aperture_fstop=max(1.0,min(5.0,22/max(4,P['cInf'])))
    for i,(q,o,im) in enumerate(zip(P['people'],CD,IM)):
        o.location=conv(q['p']);o.rotation_euler=(0,0,q['yaw']);im.filepath=f'{CARDS}/p{i}_{f:04d}.png';im.reload()
    for s_,q in zip(RO,P['ropes']):setr(s_,[conv(x) for x in q])
    WN.inputs['W'].default_value=f*.022
    for e,ph in buoys:e.location.z=.07*math.sin(f*.09+ph);e.rotation_euler=(.1*math.sin(f*.08+ph),.18*math.sin(f*.07+ph),0)
    for i,(o,ph) in enumerate(reeds):o.rotation_euler=(0,-math.sin(ph)*.08,0)
    sit[1].rotation_euler=(0,0,.3*math.sin(f*.1))
    for i,(e,h,wg) in enumerate(fl):
        t=f*.011+i*1.4;r_=6+i*1.7;e.location=(math.cos(t)*r_,11-math.sin(t)*4,5+i*.8+.3*math.sin(t*3));e.rotation_euler=(0,0,-t)
        for z,s_ in wg:z.rotation_euler=(0,-s_*(.12+.5*math.sin(f*.33+i)),0)
r=S.render;r.engine='CYCLES';r.resolution_x,r.resolution_y=720,1280;r.resolution_percentage=int(os.environ.get('PCT','100'));r.use_persistent_data=True;r.image_settings.file_format='PNG'
c=S.cycles;c.device='CPU';c.samples=int(os.environ.get('SPP','20'));c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.transparent_max_bounces=12;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=3;c.use_light_tree=True;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.adaptive_min_samples=6;S.view_settings.view_transform='Standard'
W['cloud'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1
out=OUT;os.makedirs(out,exist_ok=True);fr=[]
for p in ARG[3].split(','):
    if '-' in p:a,b=map(int,p.split('-'));fr+=range(a,b+1)
    else:fr.append(int(p))
for f in fr:
    fn=f'{out}/f{f:04d}.png'
    if os.path.exists(fn):continue
    t=time.time();setf(f);r.filepath=fn;bpy.ops.render.render(write_still=True);print('FR',f,round(time.time()-t,1),flush=True)
