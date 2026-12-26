from cosmos import *
import sys
os.makedirs('look',exist_ok=True)
def go(nm,md,c,lk,fov,mo=(20,60,26),mr=9):
    cam(c,lk,fov);cambasis();mood(md);setbam(1.+len(nm)*.1,.5,set());swing(1.);moon(mo,mr,c);
    for L_ in LAN:glow(L_['p'],.9,OR,.35)
    if mo:glow(mo,mr*2.6,C('#8fc0ff'),.5)
    for y in Y.values():y.flush()
    X.flush();S.cycles.transparent_max_bounces=48;z=__import__('time').time();shoot('look/'+nm+'.png');print(nm,__import__('time').time()-z)
go('w0','cold',(0,-12,1.2),(0,0,2.2),50)
go('w1','cold',(1.5,3,.8),(0,14,3),52,(-14,60,22),8)
go('w2','gold',(-1,4,.7),(0,-6,2.4),55,None)
go('w3','red',(0,-3,1.3),(0,6,5),55,(6,50,40),8)
broken(True);go('w0b','cold',(0,-12,1.2),(0,0,2.2),50);go('w4','inside',(.6,15.2,1.7),(0,18,1.4),50,None);go('w5','cold',(2,7,3.),(0,14.4,2),45,None)
