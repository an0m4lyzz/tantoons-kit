# Blender side: cel-shaded materials, ink outlines, actor meshes that are refilled every frame, render settings
import bpy,math,os,sys,numpy as np
from mathutils import Vector as V,Matrix
sys.path.insert(0,'/home/claude/ep10');import rig
D=bpy.data;S=bpy.context.scene
for o in list(D.objects):D.objects.remove(o)
COL=S.collection;HERE='/home/claude/ep10'
def rgb(h):
    if not isinstance(h,str):return tuple(h)[:3]+(1,)
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(1,)
# ---- one shared toon light: changing it relights both fighters at once
TG=D.node_groups.new('TOON','ShaderNodeTree');I=TG.interface;I.new_socket('Color',in_out='INPUT',socket_type='NodeSocketColor');I.new_socket('Soft',in_out='INPUT',socket_type='NodeSocketFloat');I.new_socket('Gloss',in_out='INPUT',socket_type='NodeSocketFloat');I.new_socket('Shader',in_out='OUTPUT',socket_type='NodeSocketShader')
n=TG.nodes;l=TG.links;gi=n.new('NodeGroupInput');go=n.new('NodeGroupOutput');ge=n.new('ShaderNodeNewGeometry')
def vm(op,a,b=None):
    x=n.new('ShaderNodeVectorMath');x.operation=op;l.new(a,x.inputs[0]) if hasattr(a,'node') else setattr(x.inputs[0],'default_value',a)
    if b is not None:l.new(b,x.inputs[1]) if hasattr(b,'node') else setattr(x.inputs[1],'default_value',b)
    return x
def ma(op,a,b=0.,c=None):
    x=n.new('ShaderNodeMath');x.operation=op
    for i,q in enumerate((a,b,c)):
        if q is None:continue
        l.new(q,x.inputs[i]) if hasattr(q,'node') else setattr(x.inputs[i],'default_value',q)
    return x.outputs[0]
def val(name,v):
    x=n.new('ShaderNodeCombineXYZ' if len(v)==3 else 'ShaderNodeRGB');x.name=name
    if len(v)==3:
        for i in range(3):x.inputs[i].default_value=v[i]
    else:x.outputs[0].default_value=v
    return x.outputs[0]
LD=val('key',(.4,-.6,.7));LC=val('keyc',(1,1,1,1));SC=val('shade',(.45,.42,.62,1));RD=val('rim',(-.6,.7,.2));RC=val('rimc',(.2,.9,1,1));AU=val('aura',(0,0,0,1))
def step(v,a,b):
    x=n.new('ShaderNodeMapRange');x.interpolation_type='SMOOTHSTEP';l.new(v,x.inputs[0]);x.inputs[1].default_value=a;x.inputs[2].default_value=b;return x.outputs[0]
def mixc(f,a,b,bt='MIX'):
    x=n.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=bt;l.new(f,x.inputs[0]) if hasattr(f,'node') else setattr(x.inputs[0],'default_value',f)
    for i,q in((6,a),(7,b)):l.new(q,x.inputs[i]) if hasattr(q,'node') else setattr(x.inputs[i],'default_value',q)
    return x.outputs[2]
N_=ge.outputs['Normal'];dk=vm('DOT_PRODUCT',N_,LD).outputs['Value'];lit=step(dk,-.02,.10);col=gi.outputs['Color']
c1=mixc(1.,col,SC,'MULTIPLY');c2=mixc(1.,col,LC,'MULTIPLY');sh=mixc(lit,c1,c2)
dr=vm('DOT_PRODUCT',N_,RD).outputs['Value'];fr=vm('DOT_PRODUCT',N_,ge.outputs['Incoming']).outputs['Value'];edge=ma('SUBTRACT',1.,ma('ABSOLUTE',fr));rm=ma('MULTIPLY',step(edge,.52,.60),step(dr,.12,.26));sh=mixc(ma('MULTIPLY',rm,.85),sh,RC)
sh=mixc(step(edge,.45,1.),sh,AU,'ADD')
hv=vm('NORMALIZE',vm('ADD',ge.outputs['Incoming'],LD).outputs[0]).outputs[0];sp=step(vm('DOT_PRODUCT',N_,hv).outputs['Value'],.955,.972);sh=mixc(ma('MULTIPLY',sp,gi.outputs['Gloss']),sh,(1,1,1,1))
em=n.new('ShaderNodeEmission');l.new(sh,em.inputs[0]);l.new(em.outputs[0],go.inputs[0])
def tl(key=None,keyc=None,shade=None,rim=None,rimc=None,aura=None):
    for nm,v in(('key',key),('rim',rim)):
        if v is not None:
            v=rig.nz(v);x=TG.nodes[nm]
            for i in range(3):x.inputs[i].default_value=v[i]
    for nm,v in(('keyc',keyc),('shade',shade),('rimc',rimc),('aura',aura)):
        if v is not None:TG.nodes[nm].outputs[0].default_value=rgb(v)
def newm(name):
    m=D.materials.new(name);m.use_nodes=True;m.node_tree.nodes.clear();return m,m.node_tree.nodes,m.node_tree.links
def toon(name,c,gloss=0.):
    m,n,l=newm(name);g=n.new('ShaderNodeGroup');g.node_tree=TG;g.inputs[0].default_value=rgb(c);g.inputs[2].default_value=gloss;o=n.new('ShaderNodeOutputMaterial');l.new(g.outputs[0],o.inputs[0]);return m
def facem(name,imgs):
    m,n,l=newm(name);uv=n.new('ShaderNodeUVMap');uv.uv_map='f';ad=n.new('ShaderNodeVectorMath');ad.name='off';l.new(uv.outputs[0],ad.inputs[0]);g=n.new('ShaderNodeGroup');g.node_tree=TG;pr=None
    for i in imgs:
        t=n.new('ShaderNodeTexImage');t.image=D.images.load(f'{HERE}/tex/{i}.png');t.interpolation='Cubic';l.new(ad.outputs[0],t.inputs[0])
        if pr is None:pr=t.outputs[0]
        else:
            x=n.new('ShaderNodeMix');x.data_type='RGBA';x.name='scuff';x.inputs[0].default_value=0;l.new(pr,x.inputs[6]);l.new(t.outputs[0],x.inputs[7]);pr=x.outputs[2]
    l.new(pr,g.inputs[0]);o=n.new('ShaderNodeOutputMaterial');l.new(g.outputs[0],o.inputs[0]);return m
def emit(name,c,k=1.,fres=0,alpha=1.,add=False):   # glowing things. add: light only, no body
    m,n,l=newm(name);e=n.new('ShaderNodeEmission');e.name='E';e.inputs[0].default_value=rgb(c);e.inputs[1].default_value=k;o=n.new('ShaderNodeOutputMaterial');s=e.outputs[0]
    if add or alpha<1:
        t=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeAddShader' if add else 'ShaderNodeMixShader')
        if add:l.new(t.outputs[0],x.inputs[0]);l.new(s,x.inputs[1])
        else:x.name='A';x.inputs[0].default_value=alpha;l.new(t.outputs[0],x.inputs[1]);l.new(s,x.inputs[2])
        s=x.outputs[0]
    l.new(s,o.inputs[0]);return m
def inkmat():
    m,n,l=newm('ink');o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=rgb('#0b080d');t=n.new('ShaderNodeBsdfTransparent');g=n.new('ShaderNodeNewGeometry');x=n.new('ShaderNodeMixShader');l.new(g.outputs['Backfacing'],x.inputs[0]);l.new(e.outputs[0],x.inputs[1]);l.new(t.outputs[0],x.inputs[2])
    # the hull has flipped faces: its far side shows as a line, its near side is see-through
    x.inputs[0].default_value=0;l.new(x.outputs[0],o.inputs[0]);return m
INK=inkmat()
CM_=dict(white='#fdfbf7',amber='#c8691d',band='#e8b13a',gold='#eab63c',cream='#f1e2c2',charcoal='#3b3a44',olive='#6b7050',olive2='#5c6145',white2='#f6f3ee',silver='#b9bfca',violet='#4a2d78',brass='#c98f3c',lens='#7fe0e6',navy='#26304f',rain='#f0b429',rain2='#c98d1b',slate='#3f4757',teal='#1f8f8c',bootm='#2b2a33',rubber='#8f8577',iron='#6f7a8c',rope='#8c6a45')
MAT={k:toon(k,c,.55 if k in('band','gold','silver','brass','lens','iron','amber','violet') else 0) for k,c in CM_.items()}
MAT['kface']=facem('kface',('kade','kade_scuff'));MAT['tface']=facem('tface',('torren',))
v=MAT['visor']=newm('visor')[0];n2=v.node_tree.nodes;l2=v.node_tree.links;e=n2.new('ShaderNodeEmission');e.inputs[0].default_value=rgb('#19c98a');t=n2.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.55,1,.75,1);x=n2.new('ShaderNodeMixShader');x.inputs[0].default_value=.62;o=n2.new('ShaderNodeOutputMaterial');l2.new(t.outputs[0],x.inputs[1]);l2.new(e.outputs[0],x.inputs[2]);l2.new(x.outputs[0],o.inputs[0])
# tank top: scorch mark that can burn in and wipe away
m,n3,l3=newm('tankm');a=n3.new('ShaderNodeAttribute');a.attribute_name='sc';th=n3.new('ShaderNodeMapRange');th.name='sc';th.inputs[1].default_value=2;th.inputs[2].default_value=2.2;l3.new(a.outputs['Fac'],th.inputs[0]);mx=n3.new('ShaderNodeMix');mx.data_type='RGBA';l3.new(th.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=rgb('#f1e2c2');mx.inputs[7].default_value=rgb('#241d24');g=n3.new('ShaderNodeGroup');g.node_tree=TG;l3.new(mx.outputs[2],g.inputs[0]);o=n3.new('ShaderNodeOutputMaterial');l3.new(g.outputs[0],o.inputs[0]);MAT['tankm']=m
rig.KM['tank']='tankm'
def link(o):COL.objects.link(o);return o
def noinfluence(o):o.visible_diffuse=False;o.visible_volume_scatter=False
class Show:
    def __init__(s,cfg,mats,fn):s.ac=rig.Actor(cfg,mats);s.fn=fn;s.ob={};s.sol=[];s.face=mats['head']
    def hide(s,h):
        for o in s.ob.values():o.hide_render=h
    def set(s,p,ink):
        G,vs=s.fn(s.ac,p)
        for k,v in vs.items():
            if k not in s.ob:
                me=D.meshes.new(k);me.from_pydata(v.tolist(),[],s.ac.parts[k].F);me.polygons.foreach_set('use_smooth',[k!='anchor' or len(q.vertices)==4 and i<10**9 for i,q in enumerate(me.polygons)]);o=link(D.objects.new(s.ac.c['name']+'_'+k,me));me.materials.append(MAT[s.ac.parts[k].mat]);me.materials.append(INK);noinfluence(o)
                if k!='visor':q=o.modifiers.new('i','SOLIDIFY');q.offset=1;q.use_flip_normals=True;q.use_rim=False;q.material_offset=1;s.sol.append((q,k))
                if k=='head':
                    uv=me.uv_layers.new(name='f');u0=s.ac.parts[k].uv0/(s.ac.c['head']*1.05);co=np.zeros((len(me.loops),2));vi=np.zeros(len(me.loops),int);me.loops.foreach_get('vertex_index',vi);fc=np.repeat([len(set())],1)
                    bk=u0[:,1]>.0;co[:,0]=np.clip(-u0[vi,0]*-1*.5+.5,.02,.98)/4;co[:,1]=np.clip(u0[vi,2]*.5+.5,.02,.98)/4;co[bk[vi]]=(.004,.004);
                    # faces seen from the front only: any face touching the back half is blank
                    for q in me.polygons:
                        if any(bk[a] for a in q.vertices):
                            for li in q.loop_indices:co[li]=(.004,.004)
                    uv.data.foreach_set('uv',co.ravel())
                if k=='tank':
                    at=me.attributes.new('sc','FLOAT','POINT');s.scv=None
                s.ob[k]=o
            else:
                me=s.ob[k].data;me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.update()
            if k=='tank':
                c=G['ch']+G['CM']@np.array([0,-.14,-.13]);d=np.linalg.norm((v-c)*1.,axis=1);R_=np.linalg.inv(G['CM']);q=(v-c)@R_.T;d=np.sqrt((q[:,0]/.115)**2+(q[:,2]/.13)**2)+(q[:,1]>.08)*3;an=np.arctan2(q[:,2],q[:,0]);d=1.6-d-.16*np.sin(an*5+1)-.1*np.sin(an*9);me.attributes['sc'].data.foreach_set('value',d.astype(np.float32))
                z=MAT['tankm'].node_tree.nodes['sc'];z.inputs[1].default_value=1.62-1.0*p['scorch'];z.inputs[2].default_value=1.72-1.0*p['scorch']
        for q,k in s.sol:q.thickness=ink*(.62 if k in('steel','trim','lens','gog','sole','grip') else 1)
        of=MAT[s.face].node_tree.nodes['off'].inputs[1];i=int(p['face']);of.default_value=(i%4/4,1-(i//4+1)/4,0)
        if s.face=='kface':MAT['kface'].node_tree.nodes['scuff'].inputs[0].default_value=p['scuff']
        return G
cd=D.cameras.new('c');CO=link(D.objects.new('c',cd));S.camera=CO;cd.sensor_fit='VERTICAL';cd.clip_end=900;cd.clip_start=.05
def cam(pos,look,fov,roll=0,focus=None,fstop=None):
    pos=V(pos);d=V(look)-pos;CO.location=pos;CO.rotation_euler=(d.to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(math.radians(roll),3,'Z')).to_euler();cd.angle=math.radians(fov);cd.dof.use_dof=fstop is not None
    if fstop:cd.dof.focus_distance=focus or d.length;cd.dof.aperture_fstop=fstop
r=S.render;r.engine='CYCLES';r.resolution_x,r.resolution_y=1080,1920;r.resolution_percentage=int(os.environ.get('PCT','50'))
if os.environ.get('HD'):r.resolution_x,r.resolution_y,r.resolution_percentage=720,1280,100
r.threads_mode='FIXED' if os.environ.get('TH') else 'AUTO';r.threads=int(os.environ.get('TH','2'))
r.use_persistent_data=True;r.image_settings.file_format='JPEG' if os.environ.get('JPG') else 'PNG';r.image_settings.quality=95
try:r.image_settings.compression=20
except Exception:pass
c=S.cycles;c.device='CPU';c.samples=int(os.environ.get('SPP','6'));c.use_denoising=not os.environ.get('NODN');c.denoiser='OPENIMAGEDENOISE';c.max_bounces=3;c.diffuse_bounces=0;c.glossy_bounces=1;c.transmission_bounces=0;c.transparent_max_bounces=14;c.caustics_reflective=c.caustics_refractive=False;c.use_adaptive_sampling=False;c.sample_clamp_indirect=3
S.view_settings.view_transform='Standard'
def shoot(fn):r.filepath=fn;bpy.ops.render.render(write_still=True)
