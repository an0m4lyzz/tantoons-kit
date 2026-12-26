import sys;from core import *;A=np.array
D.worlds.new('w');S.world=D.worlds['w'];S.world.use_nodes=True;S.world.node_tree.nodes['Background'].inputs[0].default_value=rgb('#9fd0f0')
P=rig.pose
k=Show(rig.JX,rig.JXM,rig.jax);s=Show(rig.AU_,rig.AUM,rig.aurelius)
base=dict(HL=(.33,-.10,-.47),HR=(-.33,-.10,-.47),kL='relax',kR='relax',FL=(.15,0,0),FR=(-.15,0,0),eL=(.45,1.,-.2),eR=(-.45,1.,-.2),wind=A([.05,.10,0]),wt=1.)
os.makedirs('look',exist_ok=True)
def go(name,pk_,ps_,camp,look,fov,ks=-1):
    if pk_ is None:k.hide(True)
    else:k.hide(False);k.set(pk_,.0032)
    if ps_ is None:s.hide(True)
    else:s.hide(False);s.set(ps_,.0032)
    cam(camp,look,fov);M=np.array(CO.rotation_euler.to_matrix());tl(key=M[:,0]*.45*ks+M[:,1]*.55+M[:,2]*.68,keyc='#ffffff',shade='#8f97c0',rim=-M[:,0]*.62*ks+M[:,1]*.35-M[:,2]*.62,rimc='#cfe2ff',aura=(0,0,0));shoot('look/'+name+'.png')
w=sys.argv[1:]
if 'turn' in w:
    for i,y in enumerate((0,-1.25,PI:=math.pi)):
        go(f'k{i}',P(**base,yaw=y,face=6,swd=(-.15,-.25,-1.) if i==0 else None),None,(0,-5,1.0),(0,0,.93),24);go(f's{i}',None,P(**base,yaw=y,face=6),(0,-5,1.0),(0,0,.95),24)
if 'head' in w:
    for i,f in enumerate((0,2,3)):
        go(f'kh{i}',P(**base,yaw=.35*(1-i),face=f),None,(0,-3,1.60),(0,0,1.60),17);go(f'sh{i}',None,P(**base,yaw=.35*(1-i),face=(0,4,3)[i]),(0,-3,1.66),(0,0,1.66),17)
