# Blender hero opening ("Engine A"). Same models, camera, light and cel formula as cel.c, rendered by Cycles: ray-traced hard shadows, 16 samples a pixel.
# $BPY bl.py <a> <b> [step]   writes hero/fNNNN.png
import bpy,sys,os,numpy as np,math,time
from mathutils import Matrix
from show import *
import show
D=bpy.data;S=bpy.context.scene
for o in list(D.objects):D.objects.remove(o)
OSL=r'''
#include "stdosl.h"
float s_(float a,float b,float x){float u=clamp((x-a)/(b-a),0,1);return u*u*(3-2*u);}
shader cel(vector key=vector(0,0,1),color keyc=1,color shade=1,vector rim=vector(1,0,0),color rimc=1,float rimk=0,vector rim2=vector(1,0,0),color rim2c=1,float rim2k=0,
 color foglo=0,color foghi=0,float f0=6,float f1=30,float fmax=.9,float shadow=1,vector eye=vector(0,0,0),vector fwd=vector(0,1,0),
 vector p0=vector(0,0,0),color c0=0,float r0=0,float k0=0,vector p1=vector(0,0,0),color c1=0,float r1=0,float k1=0,color ink=0,vector N0=vector(0,0,1),vector base=vector(0,0,0),vector shad=vector(0,0,0),vector pA=vector(0,0,0),vector pB=vector(0,0,0),vector uvv=vector(0,0,0),float flt=0,float gl=0,int bg=0,string tex="",output closure color C=0){
 vector dir=normalize(-I)*-1;vector V=-dir;V=normalize(I)*-1;dir=-V;
 dir=-dir;V=-V;float fq=s_(-.12,.42,dir[2]);color fg=mix(foglo,foghi,fq);
 if(bg){C=fg*emission();}
 else{
 
 float d=dot(P-eye,fwd);float ft=clamp((d-f0)/(f1-f0),0,1);ft=ft*(2-ft)*fmax*pB[2];color c;
 if(flt>1.5){ // ink hull: only its far side shows
  if(backfacing()){c=mix(ink,fg,ft);C=c*emission();}else C=transparent();
 }else if(pA[0]>.5){c=mix((color)base,fg,ft*.6);C=c*emission();}
 else{
  normal G=normalize(Ng);if(backfacing())G=-G;normal nn=flt>.5?G:normalize((normal)N0);
  if(dot(G,V)<0){if(flt>.5)nn=-nn;}
  float gs=flt>.5?dot(G,V):0; if(flt<.5&&backfacing())nn=-nn; if(flt>.5&&dot(nn,V)<0)nn=-nn;
  float dk=dot(nn,key);float lit=s_(-.01,.045,dk+pA[1]);
  if(shadow>0&&pA[2]>0&&lit>0){if(trace(P+nn*.03+key*pA[2],key,"maxdist",shadow)){float hf=0;getmessage("trace","hit",hf);lit=0;}}
  color a=(color)base,s=(color)shad;
  if(pB[1]>.5){color t=texture(tex,uvv[0],uvv[1],"interp","linear");
   t=color(t[0]<=.04045?t[0]/12.92:pow((t[0]+.055)/1.055,2.4),t[1]<=.04045?t[1]/12.92:pow((t[1]+.055)/1.055,2.4),t[2]<=.04045?t[2]/12.92:pow((t[2]+.055)/1.055,2.4));s=t*((color)shad/(color)base);a=t;}
  c=s*shade*(1-lit)+a*keyc*lit;
  vector pp[2]={p0,p1};color cc[2]={c0,c1};float rr[2]={r0,r1};float kk[2]={k0,k1};
  for(int i=0;i<2;i++)if(kk[i]>0){vector dl=pp[i]-P;float r=length(dl);float nl=dot(nn,dl)/r;float at=((1-s_(rr[i]*.96,rr[i],r))*.45+(1-s_(rr[i]*.55,rr[i]*.58,r))*.55)*s_(.05,.12,nl)*kk[i];c+=(a*.75+.02)*cc[i]*at;}
  float ed=1-fabs(dot(nn,V)),ew=flt>.5?.006:.06;float r1_=s_(.50,.50+ew,ed)*s_(.12,.24,dot(nn,rim))*rimk*pB[0],r2_=s_(.49,.49+ew,ed)*s_(.12,.24,dot(nn,rim2))*rim2k*pB[0];
  c=mix(c,rim2c,r2_);c=mix(c,rimc,r1_);
  if(gl>0){float sp=s_(.965,.975,dot(nn,normalize(V+key)))*gl*lit;c=mix(c,color(1),sp);}
  C=mix(c,fg,ft)*emission();}}
}'''
open('cel.osl','w').write(OSL)
r=S.render;r.engine='CYCLES';c=S.cycles;c.shading_system=True;c.device='CPU';c.samples=int(os.environ.get('SPP','16'));c.use_denoising=False;c.max_bounces=2;c.transparent_max_bounces=64;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.adaptive_min_samples=4;c.sampling_pattern='BLUE_NOISE' if 0 else 'TABULATED_SOBOL';c.pixel_filter_type='BOX';c.filter_width=1.;c.diffuse_bounces=0;c.glossy_bounces=0
r.resolution_x,r.resolution_y,r.resolution_percentage=1080,1920,int(os.environ.get('PCT','100'));r.image_settings.file_format='PNG';r.image_settings.compression=15;S.view_settings.view_transform='Standard';S.view_settings.look='None';S.sequencer_colorspace_settings.name='sRGB' if hasattr(S,'sequencer_colorspace_settings') else 'sRGB';r.threads_mode='FIXED';r.threads=int(os.environ.get('TH','2'));r.use_persistent_data=False;r.dither_intensity=0
def osl(name,**k):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();s=n.new('ShaderNodeScript');s.mode='EXTERNAL';s.filepath=HERE+'/cel.osl';s.update();o=n.new('ShaderNodeOutputMaterial');l.new(s.outputs[0],o.inputs[0]);return m,s
# this bpy build has no oslquery, so the sockets are made by hand from the shader's own signature
import re,cycles.osl as _co,shutil
_ok,_oso=_co.osl_compile(HERE+'/cel.osl',lambda *a:print('OSL',*a));assert _ok;shutil.copy(_oso,HERE+'/cel.oso')
PAR=re.findall(r'(vector|color|float|int|string) (\w+)=',OSL[OSL.index('shader cel('):OSL.index('output closure')])
def sock(s):
    s.mode='EXTERNAL';s.filepath=HERE+'/cel.oso'
    for ty,n_ in PAR:s.inputs.new(dict(vector='NodeSocketVector',color='NodeSocketColor',float='NodeSocketFloat',int='NodeSocketInt',string='NodeSocketString')[ty],n_,identifier=n_)
    s.outputs.new('NodeSocketShader','C',identifier='C')
def osl(name,**k):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();s=n.new('ShaderNodeScript');sock(s);o=n.new('ShaderNodeOutputMaterial');l.new(s.outputs[0],o.inputs[0])
    for at,inp,out in(('nrm','N0','Vector'),('base','base','Vector'),('shad','shad','Vector'),('pA','pA','Vector'),('pB','pB','Vector'),('fuv','uvv','Vector'),('flt','flt','Fac'),('gls','gl','Fac')):q=n.new('ShaderNodeAttribute');q.attribute_name=at;l.new(q.outputs[out] if out in q.outputs else q.outputs['Factor'],s.inputs[inp])
    return m,s
MAT_,SC_=osl('cel');print('OSL inputs',len(SC_.inputs),[i.name for i in SC_.inputs][:4])
wd=D.worlds.new('w');S.world=wd;wd.use_nodes=True;wn=wd.node_tree.nodes;wn.clear();WS=wn.new('ShaderNodeScript');sock(WS);wo=wn.new('ShaderNodeOutputWorld');wd.node_tree.links.new(WS.outputs[0],wo.inputs[0]);WS.inputs['bg'].default_value=1
def fxm(add):
    m=D.materials.new('fx%d'%add);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();a=n.new('ShaderNodeAttribute');a.attribute_name='col';e=n.new('ShaderNodeEmission');l.new(a.outputs['Color'],e.inputs[0]);t=n.new('ShaderNodeBsdfTransparent');o=n.new('ShaderNodeOutputMaterial')
    if add:x=n.new('ShaderNodeAddShader');l.new(a.outputs['Alpha'],e.inputs[1]);l.new(e.outputs[0],x.inputs[0]);l.new(t.outputs[0],x.inputs[1])
    else:x=n.new('ShaderNodeMixShader');l.new(a.outputs['Alpha'],x.inputs[0]);l.new(t.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2])
    l.new(x.outputs[0],o.inputs[0]);return m
FXM={0:fxm(0),1:fxm(1)};cd=D.cameras.new('c');CO=D.objects.new('c',cd);S.collection.objects.link(CO);S.camera=CO;cd.sensor_fit='VERTICAL';cd.clip_start=.04;cd.clip_end=200
def tmesh(name,P,T):
    me=D.meshes.new(name);n,m=len(P),len(T);me.vertices.add(n);me.vertices.foreach_set('co',P.astype(np.float32).ravel());me.loops.add(m*3);me.loops.foreach_set('vertex_index',T.astype(np.int32).ravel());me.polygons.add(m);me.polygons.foreach_set('loop_start',np.arange(0,m*3,3,dtype=np.int32));me.update(calc_edges=True);return me
def attr(me,n,ty,dom,v,key='vector'):a=me.attributes.new(n,ty,dom);a.data.foreach_set(key,np.ascontiguousarray(v,np.float32).ravel())
def shootb(t,fn):
    z=time.time();fr,cam,lt,tex,S_,G=setf(t);m=join(fr.L);L=lightarr(lt);mt=A(MT,np.float32)
    for o in [o for o in D.objects if o.type=='MESH']:me=o.data;D.objects.remove(o);D.meshes.remove(me)
    # hull, exactly as in cel.c
    dist=np.maximum((m.P-cam['pos'])@(-cam['R'][:,2]),.05);k=m.IK>0;th=m.IK*(L[68]*dist*math.tan(cam['fov']/2)+L[69]);tk=k[m.T].all(1);HP=m.P+m.N*th[:,None];ok=dist>.041;used=np.zeros(len(m.P),bool);used[m.T[tk]]=1;ix=np.cumsum(used)-1
    n=len(m.P);P=np.concatenate([m.P,HP[used]]);T=np.concatenate([m.T,ix[m.T[tk]]+n]);N=np.concatenate([m.N,m.N[used]]);uv=np.concatenate([m.UV,m.UV[used]]);q=mt[m.M];h=np.tile(mt[0],(tk.sum(),1));q=np.concatenate([q,h]);fl=np.concatenate([(m.FL&1).astype(np.float32),np.full(tk.sum(),2.,np.float32)])
    me=tmesh('op',P,T);attr(me,'nrm','FLOAT_VECTOR','POINT',N);attr(me,'fuv','FLOAT_VECTOR','POINT',np.c_[uv,uv[:,0]*0]);attr(me,'base','FLOAT_VECTOR','FACE',q[:,0:3]);attr(me,'shad','FLOAT_VECTOR','FACE',q[:,3:6]);attr(me,'pA','FLOAT_VECTOR','FACE',q[:,[6,8,9]]);attr(me,'pB','FLOAT_VECTOR','FACE',q[:,10:13]);attr(me,'flt','FLOAT','FACE',fl,'value');attr(me,'gls','FLOAT','FACE',q[:,7],'value');me.materials.append(MAT_);o=D.objects.new('op',me);S.collection.objects.link(o)
    FP,FC,FT,FB=fxarr(fr.fx,fr.top)
    lay=np.concatenate([np.full(len(v),i) for i,v in enumerate([v for F_ in(fr.fx,fr.top) for v in F_.V])]) if len(FT) else np.zeros(len(FP));FP=(cam['pos']+(FP-cam['pos'])*(1-3e-5*np.minimum(lay,400))[:,None]).astype(np.float32)   # same place on screen, each layer a hair nearer than the one before: painter's order without z-fighting
    for ad in(0,1):
        s=FT[FB==ad]
        if len(s):u,inv=np.unique(s,return_inverse=True);me=tmesh('fx%d'%ad,FP[u],inv.reshape(-1,3));attr(me,'col','FLOAT_COLOR','POINT',FC[u],'color');me.materials.append(FXM[ad]);o=D.objects.new('fx%d'%ad,me);S.collection.objects.link(o)
    import cv2;tp=f'{HERE}/hero/_tex{os.getpid()}.png';cv2.imwrite(tp,tex[:,:,::-1])
    for s in(SC_,WS):
        I=s.inputs;v=lambda k_,x:setattr(I[k_],'default_value',x);col=lambda x:(float(x[0]),float(x[1]),float(x[2]),1.)
        v('key',L[0:3]);v('keyc',col(L[3:6]));v('shade',col(L[6:9]));v('rim',L[9:12]);v('rimc',col(L[12:15]));v('rimk',float(L[15]));v('rim2',L[16:19]);v('rim2c',col(L[19:22]));v('rim2k',float(L[22]));v('foglo',col(L[23:26]));v('foghi',col(L[26:29]));v('f0',float(L[29]));v('f1',float(L[30]));v('fmax',float(L[31]));v('shadow',float(L[35]*2));v('eye',cam['pos']);v('fwd',-cam['R'][:,2]);v('ink',col(mt[0]))
        for i in(0,1):v(f'p{i}',L[36+8*i:39+8*i]);v(f'c{i}',col(L[39+8*i:42+8*i]));v(f'r{i}',float(L[42+8*i]));v(f'k{i}',float(L[43+8*i]))
        v('tex',tp)
    M_=np.eye(4);M_[:3,:3]=cam['R'];M_[:3,3]=cam['pos'];CO.matrix_world=Matrix(M_.tolist());cd.angle=cam['fov'];r.filepath=fn;z1=time.time();bpy.ops.render.render(write_still=True);print('FR',fn,round(z1-z,2),round(time.time()-z,2),flush=True)
if __name__=='__main__':
    import post;os.makedirs('hero',exist_ok=True);a,b=int(sys.argv[1]),int(sys.argv[2]);st=int(sys.argv[3]) if len(sys.argv)>3 else 1
    for f in range(a,b,st):
        fn=f'{HERE}/hero/f{f:04d}.png'
        if f in post.INKF or os.path.exists(fn) or os.path.exists(fn+'.lock'):continue
        open(fn+'.lock','w').close();shootb(f/FPS+1e-6,fn.replace('.png','_t.png'));os.rename(fn.replace('.png','_t.png'),fn);os.remove(fn+'.lock')
