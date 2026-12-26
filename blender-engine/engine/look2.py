exec(open('look.py').read().split("w=sys.argv[1:]")[0])
import math
for i,(y,ms) in enumerate(((0,0),(-1.25,0),(3.1416,0),(.4,1.),(3.5,1.))):
    b=dict(base);b['scf']=ms;b['wind']=A([.10,.16,.02]);go(f'j{i}',P(**b,yaw=y,face=6),None,(0,-5,1.0),(0,0,.93),24);go(f'u{i}',None,P(**b,yaw=y,face=6),(0,-5,1.0),(0,0,.95),24)
for i,(y,f) in enumerate(((.35,0),(0,6),(-.6,2),(1.4,6),(.3,7))):
    b=dict(base);b['scf']=1.*(i==4);go(f'jh{i}',P(**b,yaw=y,face=f),None,(0,-3,1.56),(0,0,1.56),17);go(f'uh{i}',None,P(**b,yaw=y,face=f),(0,-3,1.66),(0,0,1.66),17)
