import bpy,math,sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Euler,Vector,Quaternion,Matrix
import blender_body as bb
bpy.ops.wm.read_factory_settings(use_empty=True)
J=dict(pelvis=((0,0,1.0),(0,0,1.12),None),spine_01=((0,0,1.12),(0,0,1.25),'pelvis'),spine_03=((0,0,1.25),(0,0,1.48),'spine_01'),head=((0,0,1.56),(0,0,1.78),'spine_03'))
for s,x in(('l',1),('r',-1)):J.update({f'upperarm_{s}':((x*.18,0,1.45),(x*.46,0,1.45),'spine_03'),f'lowerarm_{s}':((x*.46,0,1.45),(x*.72,0,1.45),f'upperarm_{s}'),f'hand_{s}':((x*.72,0,1.45),(x*.86,0,1.45),f'lowerarm_{s}'),f'thigh_{s}':((x*.09,0,.98),(x*.09,0,.52),'pelvis'),f'calf_{s}':((x*.09,0,.52),(x*.09,0,.09),f'thigh_{s}'),f'foot_{s}':((x*.09,0,.09),(x*.09,-.16,.02),f'calf_{s}')})
d=bpy.data.armatures.new('man');o=bpy.data.objects.new('man',d);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT')
for n,(a,b,p) in J.items():
    e=d.edit_bones.new(n);e.head=a;e.tail=b
    if p:e.parent=d.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT');sc=bpy.context.scene;sc.frame_start=1;sc.frame_end=40;sc.render.fps=60;B=bb.Body(o)
def key(f,**r):   # world turns relative to rest: axis letters X left, Y back, Z up
    sc.frame_set(f)
    for p in o.pose.bones:p.rotation_mode='QUATERNION';p.rotation_quaternion=(1,0,0,0)
    for n in J:
        if n in r:p=o.pose.bones[n];R=d.bones[n].matrix_local.to_3x3();M=Euler([math.radians(v) for v in r[n]]).to_matrix();p.rotation_quaternion=(R.transposed()@M@R).to_quaternion()
    for p in o.pose.bones:p.keyframe_insert('rotation_quaternion',frame=f)
good=dict(thigh_l=(-50,0,0),calf_l=(60,0,0),thigh_r=(10,0,0),calf_r=(25,0,0),lowerarm_l=(0,0,-90),lowerarm_r=(0,0,90),head=(5,0,20))
key(1,**good);key(12,**good)
key(20,thigh_l=(-50,0,0),calf_l=(-45,0,0),thigh_r=(10,0,0),calf_r=(25,25,0),lowerarm_l=(0,0,60),lowerarm_r=(0,0,90),head=(0,0,125),hand_r=(0,0,95),spine_03=(0,0,80));key(28,**good);key(40,**good)
print('--- good part');g=bb.check(o,1,12)
print('--- with planted mistakes');x=bb.check(o)
def pos(f):sc.frame_set(f);return {p.name:p.tail.copy() for p in o.pose.bones}
p0=pos(5);bb.fix(o);p1=pos(5);print('--- after fix');y=bb.check(o);print('a good pose moved by at most',round(max((p0[k]-p1[k]).length for k in p0)*1000,2),'mm')
want=('knee bends the wrong way L','knee breaks sideways R','elbow bends the wrong way L','head turned too far','wrist broken R','trunk twisted too far');print('found all planted mistakes:',all(any(w==q[2] for q in x) for w in want));bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('t.blend'))
# second test: the palm is keyed the other way round, the arm is wrung (the last-second twist of The Overload)
o.animation_data_clear();key(1,**good);key(16,**good);key(20,**{**good,'hand_r':(150,0,0)});key(40,**{**good,'hand_r':(150,0,0)})
print('--- wrung arm');x=bb.check(o);bb.fix(o);print('--- after fix');y=bb.check(o);print('found the wrung arm:',any('forearm spins R'==q[2] for q in x),'  gone after the repair:',not any('spins' in q[2] for q in y))
# third test: a punch from the whole body against a punch with the arm alone
def swing(kind):
    o.animation_data_clear();kf=dict(good)
    if kind=='body':P=((1,0,0,0),(14,0,0,0),(17,-30,0,0),(20,-32,-50,20),(24,-32,-55,95))
    else:P=((1,0,0,0),(14,0,0,0),(17,0,0,60),(20,0,0,90),(24,0,0,95))
    for f,h,c,a in P:key(f,**{**good,'pelvis':(0,0,h),'spine_01':(0,0,c),'upperarm_r':(0,0,a)})
    return bb.punch(o,24,'R')
print('whole body:',swing('body'));arm_only=swing('arm');print('arm only is caught:',any('hips' in q[0] for q in arm_only) and any('chest' in q[0] for q in arm_only))
