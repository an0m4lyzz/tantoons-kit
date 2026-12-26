# Blender side: cel-shaded materials, ink outlines, actor meshes that are refilled every frame, render settings
import bpy,math,os,sys,numpy as np
from mathutils import Vector as V,Matrix
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import rig
D=bpy.data;S=bpy.context.scene
for o in list(D.objects):D.objects.remove(o)
COL=S.collection
def rgb(h):
    if not isinstance(h,str):return tuple(h)[:3]+(1,)
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(1,)
# ---- one shared toon light: changing it relights both fighters at once
TG=D.node_groups.new('TOON','ShaderNodeTree');I=TG.interface;I.new_socket('Color',in_out='INPUT',socket_type='NodeSocketColor');I.new_socket('Soft',in_out='INPUT',socket_type='NodeSocketFloat');I.new_socket('Gloss',in_out='INPUT',socket_type='NodeSocketFloat');I.new_socket('Gold',in_out='INPUT',socket_type='NodeSocketFloat');I.new_socket('Shader',in_out='OUTPUT',socket_type='NodeSocketShader')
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
N_=ge.outputs['Normal'];dk=vm('DOT_PRODUCT',N_,LD).outputs['Value'];lit=step(ma('ADD',dk,gi.outputs['Soft']),-.02,.10);col=gi.outputs['Color']
c1=mixc(1.,col,SC,'MULTIPLY');c2=mixc(1.,col,LC,'MULTIPLY');sh=mixc(lit,c1,c2)
dr=vm('DOT_PRODUCT',N_,RD).outputs['Value'];fr=vm('DOT_PRODUCT',N_,ge.outputs['Incoming']).outputs['Value'];edge=ma('SUBTRACT',1.,ma('ABSOLUTE',fr));rm=ma('MULTIPLY',step(edge,.52,.60),step(dr,.12,.26));sh=mixc(ma('MULTIPLY',rm,.85),sh,RC)
sh=mixc(step(edge,.45,1.),sh,AU,'ADD')
hv=vm('NORMALIZE',vm('ADD',ge.outputs['Incoming'],LD).outputs[0]).outputs[0];sp=step(vm('DOT_PRODUCT',N_,hv).outputs['Value'],.955,.972);sh=mixc(ma('MULTIPLY',sp,gi.outputs['Gloss']),sh,(1,1,1,1))
GP=val('gp',(0,0,-999));gv_=n.new('ShaderNodeValue');gv_.name='gr';gv_.outputs[0].default_value=0.
P_=ge.outputs['Position'];ns_=n.new('ShaderNodeTexNoise');ns_.inputs['Scale'].default_value=2.2;ns_.inputs['Detail'].default_value=2;l.new(P_,ns_.inputs[0]);ds_=vm('LENGTH',vm('SUBTRACT',P_,GP).outputs[0]).outputs['Value'];dd=ma('SUBTRACT',gv_.outputs[0],ma('ADD',ds_,ma('MULTIPLY',ns_.outputs[0],.5)));gm=ma('MAXIMUM',step(dd,0.,.05),gi.outputs['Gold'])
def ramp(v,K):
    x=n.new('ShaderNodeValToRGB');l.new(v,x.inputs[0]);e=x.color_ramp.elements;e[0].position,e[0].color=K[0][0],rgb(K[0][1]);e[1].position,e[1].color=K[-1][0],rgb(K[-1][1])
    for p,c in K[1:-1]:q=e.new(p);q.color=rgb(c)
    return x.outputs[0]
GK_=((.0,'#4a2408'),(.30,'#7c3f0c'),(.36,'#c77a12'),(.58,'#e79a18'),(.63,'#ffc53a'),(.84,'#ffd866'),(.89,'#fff6c8'),(1.,'#ffffff'))
gc=ramp(ma('MULTIPLY_ADD',ma('ADD',dk,ma('MULTIPLY',edge,.35)),.5,.42),GK_);sh=mixc(gm,sh,gc);bd=ma('MULTIPLY',step(dd,-.02,.03),ma('SUBTRACT',1.,step(dd,.05,.45)));sh=mixc(bd,sh,(2.2,1.7,.7,1))
DG=D.node_groups.new('DISS','ShaderNodeTree');DG.interface.new_socket('f',in_out='OUTPUT',socket_type='NodeSocketFloat')
def _diss():
    q=DG.nodes;k=DG.links;g=q.new('ShaderNodeNewGeometry');sx=q.new('ShaderNodeSeparateXYZ');k.new(g.outputs['Position'],sx.inputs[0]);no=q.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=3;k.new(g.outputs['Position'],no.inputs[0]);v=q.new('ShaderNodeValue');v.name='dz';v.outputs[0].default_value=1e5
    a=q.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';k.new(no.outputs[0],a.inputs[0]);a.inputs[1].default_value=2.4;k.new(sx.outputs[2],a.inputs[2]);c=q.new('ShaderNodeMath');c.operation='GREATER_THAN';k.new(a.outputs[0],c.inputs[0]);k.new(v.outputs[0],c.inputs[1]);o=q.new('NodeGroupOutput');k.new(c.outputs[0],o.inputs[0])
_diss()
def setdz(z):DG.nodes['dz'].outputs[0].default_value=z
def setgold(p,R):
    for i in range(3):TG.nodes['gp'].inputs[i].default_value=p[i]
    TG.nodes['gr'].outputs[0].default_value=R
em=n.new('ShaderNodeEmission');l.new(sh,em.inputs[0]);dsn=n.new('ShaderNodeGroup');dsn.node_tree=DG;tr_=n.new('ShaderNodeBsdfTransparent');mx_=n.new('ShaderNodeMixShader');l.new(dsn.outputs[0],mx_.inputs[0]);l.new(em.outputs[0],mx_.inputs[1]);l.new(tr_.outputs[0],mx_.inputs[2]);l.new(mx_.outputs[0],go.inputs[0])
def tl(key=None,keyc=None,shade=None,rim=None,rimc=None,aura=None):
    for nm,v in(('key',key),('rim',rim)):
        if v is not None:
            v=rig.nz(v);x=TG.nodes[nm]
            for i in range(3):x.inputs[i].default_value=v[i]
    for nm,v in(('keyc',keyc),('shade',shade),('rimc',rimc),('aura',aura)):
        if v is not None:TG.nodes[nm].outputs[0].default_value=rgb(v)
def newm(name):
    m=D.materials.new(name);m.use_nodes=True;m.node_tree.nodes.clear();return m,m.node_tree.nodes,m.node_tree.links
def toon(name,c,gloss=0.,gold=0.):
    m,n,l=newm(name);g=n.new('ShaderNodeGroup');g.node_tree=TG;g.inputs[0].default_value=rgb(c);g.inputs[2].default_value=gloss;g.inputs[3].default_value=gold;o=n.new('ShaderNodeOutputMaterial');l.new(g.outputs[0],o.inputs[0]);return m
def facem(name,imgs):
    m,n,l=newm(name);uv=n.new('ShaderNodeUVMap');uv.uv_map='f';ad=n.new('ShaderNodeVectorMath');ad.name='off';l.new(uv.outputs[0],ad.inputs[0]);g=n.new('ShaderNodeGroup');g.node_tree=TG;g.inputs[1].default_value=.62;pr=None
    for i in imgs:
        t=n.new('ShaderNodeTexImage');t.image=D.images.load(f'{HERE}/tex/{i}.png');t.interpolation='Cubic';l.new(ad.outputs[0],t.inputs[0])
        if pr is None:pr=t.outputs[0]
        else:
            x=n.new('ShaderNodeMix');x.data_type='RGBA';x.name='scuff';x.inputs[0].default_value=0;l.new(pr,x.inputs[6]);l.new(t.outputs[0],x.inputs[7]);pr=x.outputs[2]
    l.new(pr,g.inputs[0]);o=n.new('ShaderNodeOutputMaterial');l.new(g.outputs[0],o.inputs[0]);return m
def emit(name,c,k=1.,fres=0,alpha=1.,add=False,diss=False):   # glowing things. add: light only, no body
    m,n,l=newm(name);e=n.new('ShaderNodeEmission');e.name='E';e.inputs[0].default_value=rgb(c);e.inputs[1].default_value=k;o=n.new('ShaderNodeOutputMaterial');s=e.outputs[0]
    if add or alpha<1:
        t=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeAddShader' if add else 'ShaderNodeMixShader')
        if add:l.new(t.outputs[0],x.inputs[0]);l.new(s,x.inputs[1])
        else:x.name='A';x.inputs[0].default_value=alpha;l.new(t.outputs[0],x.inputs[1]);l.new(s,x.inputs[2])
        s=x.outputs[0]
    if diss:
        g=n.new('ShaderNodeGroup');g.node_tree=DG;t=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');l.new(g.outputs[0],x.inputs[0]);l.new(s,x.inputs[1]);l.new(t.outputs[0],x.inputs[2]);s=x.outputs[0]
    l.new(s,o.inputs[0]);return m
def inkmat():
    m,n,l=newm('ink');o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=rgb('#0b080d');t=n.new('ShaderNodeBsdfTransparent');g=n.new('ShaderNodeNewGeometry');x=n.new('ShaderNodeMixShader');l.new(g.outputs['Backfacing'],x.inputs[0]);l.new(e.outputs[0],x.inputs[1]);l.new(t.outputs[0],x.inputs[2])
    # the hull has flipped faces: its far side shows as a line, its near side is see-through
    d_=n.new('ShaderNodeGroup');d_.node_tree=DG;mx=n.new('ShaderNodeMath');mx.operation='MAXIMUM';l.new(g.outputs['Backfacing'],mx.inputs[0]);l.new(d_.outputs[0],mx.inputs[1]);l.new(mx.outputs[0],x.inputs[0]);l.new(x.outputs[0],o.inputs[0]);return m
INK=inkmat()
CM_=dict(jxskin='#F4CBA2',jxhair='#2a2e38',jxhair2='#191b21',jxor='#F97316',jxtank='#4a5568',jxtank2='#2c3543',jxjack='#2b303d',jxcop='#EA580C',jxwrap='#4B5563',jxwrap2='#262c36',jxbrass='#D98a12',jxbrass2='#8f520e',jxwire='#ffb45a',jxglove='#20242d',jxpant='#3f495a',jxpant2='#262d39',jxbelt='#15181f',jxbelt2='#33302c',jxbuck='#9aa1ad',jxboot='#1a2130',jxboot2='#39424f',jxsoot='#8b7d70',jxsoot2='#15110f',jxskinS='#C08A62',jxsinge='#15100e',ausoot2='#7a6a62',auskin='#FCEEE3',auhair='#1b1e27',auhair2='#4a5068',aublk='#232328',aublk2='#0f0f12',aucoat='#F8FAFC',aucoat2='#CBD5E1',aulin='#9F1239',aulin2='#6b0a26',augold='#EAB308',augold2='#a86f08',auboot='#1c1d24',auboot2='#3a3c46',ausoot='#9a8f88',kanavy='#22305a',kanavy2='#141c34',kachar='#23282f',kachar2='#1a1d23',kaslate='#48536a',kaslate2='#2a3242',kascarf='#0a8fd6',kascarf2='#0369a1',kawrap='#ece7dc',kawrap2='#b3aa9a',kabrass='#d98a1c',kabrassd='#8f520e',kapant='#353f55',kapant2='#232a3a',kapock='#2d3548',kabelt='#1f2229',kabelt2='#3a404b',kabuck='#8b93a0',kaboot='#272b34',kaboot2='#434a57',kasteel='#cbd5e1',kaedge='#f8fbff',kafull='#8d9bb0',kaguard='#7a828e',skinp='#f4dfcd',sablk='#22252d',sablk2='#2a2d36',sablk3='#17191f',sasil='#e2e8f0',sasil2='#9aa5b8',sawht='#f1f5f9',sacrim='#9f1239',saobs='#20232c',satrim='#c2ab84',sabrs='#b98a2c',sabrsf='#eab308',sabelt='#23262e',sabelt2='#4a3a2c',sacrease='#b9c3d2',sared='#ff3a5c',saboot='#24272f',saboot2='#3c4049',kdust='#b99a6c',skint='#F6DFC8',rhair='#1f242c',streakg='#10B981',rvest='#F1F5F9',rgreen='#16A34A',rtrim='#b9c4d2',rtank='#1F2429',rwrap='#F4F4F0',rwrap2='#c9ced6',rglove='#1C1F24',rbelt='#15181d',rpant='#343c48',rpant2='#252b34',cuffo='#F97316',cuffk='#272C34',cuffs_='#9aa3ae',khair='#D9B982',kunder='#2E2926',kteal='#224952',kblack='#24262e',kivory='#E6DCC8',kgold='#C9A24B',kbelt='#5a4030',kbelt2='#3e2c21',kbrac='#343842',kbrac2='#9A7B47',kpant='#282a31',kboot='#1f2126',kstrap='#8C7A5B',kcan='#B3945B',kcan2='#2A2D34',white='#F8F8FA',silverh='#DCE7F2',undercut='#3a4668',mock='#1c2438',bomber='#EEF2F7',eblue='#2f74e6',jgrey='#aab4c6',charc='#2b3240',charc2='#20262f',gloved='#1b1c26',pantv='#333b49',pantv2='#282f3b',beltc='#565b63',steelc='#b4bcc8',cobalt='#2462d8',
 obsid='#1d1a24',obsh='#25202c',crimh='#e0303c',wcoat='#8c1a2e',coatd='#5e1222',wlapel='#4d1a30',bronze='#94683c',sashg='#a5791f',sashg2='#7c5a18',scarr='#E63946',forged='#d29a34',forged2='#9a6a1e',graph2='#35333f',wrapb='#5a3a2a',graph='#2c2831',bootk='#3a3742',bootp='#4c4956',
 alab='#EAE6DC',alab2='#d2ccbf',tframe='#2b2f38',tframe2='#1a1c22',halog='#E8AC34',bannerc='#8a1c2e')
MAT={k:toon(k,c,.45 if k in('steelc','jxbrass','kasteel') else (.14 if k in('auboot','jxboot') else 0)) for k,c in CM_.items()}
MAT['visg']=emit('visg','#FFC93a',1.25,diss=True)
MAT['jxface']=facem('jxface',('jax','jax_s'));MAT['auface']=facem('auface',('aurelius','aurelius_s'))
def setcol(name,c):MAT[name].node_tree.nodes['Group'].inputs[0].default_value=rgb(c)
def scuffs(j,a):MAT['jxface'].node_tree.nodes['scuff'].inputs[0].default_value=j;MAT['auface'].node_tree.nodes['scuff'].inputs[0].default_value=a
INKS=dict(shine=0.,wire=.4,crease3=.3,gold2=.5,jin=.6,lin=.7,edge=.35,fuller=.0,brass2=.45,scarf2=.3,wrap2=.3,trim=.45,buckk=.55,belt2=.5,steel=.8,gripw=.3,hand=.8,thim=.8,green=.4,gwrap2=.35,cuffk=.6,gold=.4,bstrap=.45,streak=.8,buckg=.6,can2=.6,trimj=.45,trimb=.45,bracg=.5,ear=.5,blue=.4,stripe=.4,belt=.6,buck=.6,goldt=.6,sash2=.35,strap=.6,shoeb=.6,fing=.7,skin=.85)
NOINK=('nshade','soot2','shine','crease3','fuller','wrap2','crease2','cloak2','gwrap2','scar','vis','scuffp')
def link(o):COL.objects.link(o);return o
def noinfluence(o):o.visible_diffuse=False;o.visible_volume_scatter=False
def xfG(G,M,T):
    for k in('ch','nk','hc','hip','halo'):
        if k in G:G[k]=M@G[k]+T
    for k in('RT','CM','HM','HMx'):G[k]=M@G[k]
    for L in'LR':
        for k in('sh','el','h','hj','kn','an','sole'):G[L][k]=M@G[L][k]+T
        for k in('f','n'):G[L][k]=M@G[L][k]
        G[L]['FM']=M@G[L]['FM']
def xfE(G,M,T):   # extra attachment points of the new cast
    pt=lambda q:M@np.asarray(q,float)+T
    if 'sw' in G:o,x,z,n_=G['sw'];G['sw']=(pt(o),M@x,M@z,M@n_)
    if 'gau' in G:o,x,z,n_=G['gau'];G['gau']=(pt(o),M@x,M@z,M@n_)
    for k in('swg','spoolL','spoolR'):
        if k in G:G[k]=pt(G[k])
    for k in('tipsL','tipsR'):
        if k in G:G[k]=[pt(q) for q in G[k]]
    if 'tail' in G:G['tail']=np.asarray(G['tail'])@M.T+T
class Show:
    def __init__(s,cfg,mats,fn):s.ac=rig.Actor(cfg,mats);s.fn=fn;s.ob={};s.sol=[];s.face=mats.get('head')
    def hide(s,h):
        for o in s.ob.values():o.hide_render=h
    def set(s,p,ink):
        G,vs=s.fn(s.ac,p);xf=p.get('xf')
        if xf is not None:vs={a:v@xf[0].T+xf[1] for a,v in vs.items()};xfG(G,*xf);xfE(G,*xf)
        for k,v in vs.items():
            if k not in s.ob:
                me=D.meshes.new(k);me.from_pydata(v.tolist(),[],s.ac.parts[k].F);me.polygons.foreach_set('use_smooth',[k not in rig.FLAT]*len(me.polygons));o=link(D.objects.new(s.ac.c['name']+'_'+k,me));me.materials.append(MAT[s.ac.parts[k].mat]);me.materials.append(INK);noinfluence(o)
                if k not in NOINK:q=o.modifiers.new('i','SOLIDIFY');q.offset=1;q.use_flip_normals=True;q.use_rim=False;q.material_offset=1;s.sol.append((q,k))
                if k=='head':
                    uv=me.uv_layers.new(name='f');u0=s.ac.parts[k].uv0;co=np.zeros((len(me.loops),2));vi=np.zeros(len(me.loops),int);me.loops.foreach_get('vertex_index',vi)
                    co[:,0]=np.clip(u0[vi,0]*500/720+.5,.01,.99)/3;co[:,1]=np.clip(u0[vi,2]*500/1050+.5,.01,.99)/4;bk=u0[:,1]>.02
                    for q in me.polygons:
                        if any(bk[a] for a in q.vertices):
                            for li in q.loop_indices:co[li]=(.5/3-.08,.30/4)
                    uv.data.foreach_set('uv',co.ravel())
                s.ob[k]=o
            else:
                me=s.ob[k].data;me.vertices.foreach_set('co',v.astype(np.float32).ravel());me.update()
        for q,k in s.sol:q.thickness=ink*INKS.get(k,1)*p['scl']
        of=MAT[s.face or 'vface'].node_tree.nodes['off'].inputs[1];i=int(p['face']);of.default_value=(i%3/3,1-(i//3+1)/4,0)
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
c=S.cycles;c.device='CPU';c.samples=int(os.environ.get('SPP','6'));c.use_denoising=not os.environ.get('NODN');c.denoiser='OPENIMAGEDENOISE';c.denoising_quality='FAST';c.denoising_prefilter='NONE';c.max_bounces=3;c.diffuse_bounces=0;c.glossy_bounces=1;c.transmission_bounces=0;c.transparent_max_bounces=14;c.caustics_reflective=c.caustics_refractive=False;c.use_adaptive_sampling=False;c.sample_clamp_indirect=3
if os.environ.get('GPU'):   # GPU=1: render on an NVIDIA card (OptiX, then CUDA). GPU=force: stop instead of falling back to the CPU
    _p=bpy.context.preferences.addons['cycles'].preferences;_g=[]
    for _t in('OPTIX','CUDA'):
        try:_p.compute_device_type=_t;_p.refresh_devices()
        except Exception as e:print('GPU',_t,'not available:',e,flush=True);continue
        _g=[x for x in _p.devices if x.type==_t]
        if _g:break
    if _g:
        for x in _p.devices:x.use=x.type==_t
        c.device='GPU';c.denoising_use_gpu=True;print('DEVICE GPU',_t,', '.join(x.name for x in _g),flush=True)
    elif os.environ['GPU']=='force':sys.exit('DEVICE NONE: Blender found no NVIDIA GPU. Update the NVIDIA driver, or render on the CPU.')
    else:print('DEVICE CPU (no NVIDIA GPU found)',flush=True)
S.view_settings.view_transform='Standard'
def shoot(fn):r.filepath=os.path.abspath(fn);bpy.ops.render.render(write_still=True)
