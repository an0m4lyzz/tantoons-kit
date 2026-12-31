# rocks from Infinigen (BSD-3) -> small meshes for our engine.   python rock.py out.npz 1 2 3 ...
import sys,time;z=time.time()
import bpy,numpy as np
from infinigen.assets.objects.rocks.boulder import BoulderFactory
O={}
for s in map(int,sys.argv[2:]):
    bpy.ops.wm.read_factory_settings(use_empty=True);f=BoulderFactory(s);p=f.create_placeholder();o=f.create_asset(placeholder=p,i=0,face_size=.05,distance=8);n0=len(o.data.polygons);bpy.context.view_layer.objects.active=o;o.select_set(True)
    d=o.modifiers.new('d','DECIMATE');d.ratio=min(1.,260/max(1,len(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh().polygons)));m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();m.calc_loop_triangles()
    V=np.array([v.co[:] for v in m.vertices],np.float32);V=np.c_[V,np.ones(len(V))]@np.array(o.matrix_world).T;V=V[:,:3];T=np.array([t.vertices[:] for t in m.loop_triangles],np.int32);V-=V.mean(0);V/=np.ptp(V,0).max();O[f'v{s}'],O[f't{s}']=V.astype(np.float32),T;print('rock',s,n0,'->',len(T),np.ptp(V,0).round(2),round(time.time()-z,1),'s',flush=True)
np.savez_compressed(sys.argv[1],**O)
