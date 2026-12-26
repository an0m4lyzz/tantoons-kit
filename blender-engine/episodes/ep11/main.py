from show import *
import time
if __name__=='__main__' or True:
    SV=Show(rig.K,rig.KM,rig.vael);SM_=Show(rig.T,rig.TM,rig.morvath);SB=Show(rig.B,rig.BM_,rig.titan)
def setf(f,half=None):
    t=f/30+1e-6;hide_cosmos();floats([]);NUM[0].location=NUMB.location=(0,0,-90);setl('flash',(0,0,0),(0,0,-50),6);setl('stage',(0,0,0),(0,0,-50),6);s=scene(t);pos,look,fov=s['cam'] if half!='b' else s['split'];sh,rs=shake(t);pos=A(pos,float);look=A(look,float);dist=np.linalg.norm(look-pos);k=min(1.3,dist/4)
    cam(pos+sh*k,look+sh*k*.8,fov,s['roll']+rs,s['foc'],s['fs']);cambasis();st=s['md'];keep={q:tuple(_n_[q+'c'].outputs[0].default_value) for q in('flash',)};mood(*st);(mood('redsky') if half=='b' else None);tl(**(LT['red'] if half=='b' else s['tl']))
    ink=lambda d:.0020*d*math.tan(math.radians(fov)/2)/.42+.0006;G={}
    for key,S1,h in(('V',SV,1.),('M',SM_,1.2),('B',SB,3.)):
        p=s[key]
        if p is None or (s['split'] and (key=='V')==(half=='b')) :S1.hide(True) if S1.ob else None;G[key]=None
        else:d=np.linalg.norm(CB[1]-(p['root']+A([0,0,h])));S1.hide(False);G[key]=S1.set(p,ink(min(d,34))/p['scl']);S1.hide(False)
    if s['split']:   # effects need both figures
        for key,S1,fn,c in(('V',SV,rig.vael,rig.K),('M',SM_,rig.morvath,rig.T)):
            if G[key] is None:G[key]=rig.body(c,dict(s[key]))
    for q in('smoke','smokel','wat','shard','metal','ice','conc'):Y[q].q.thickness=ink(min(9,dist))*.8;Y[q].q.show_render=not(q in('smoke','smokel') and t>41.95)
    for key in'VM':
        g=G[key]
        if g is not None and g['hip'][2]<2.4:
            for L in'LR':
                z=g[L]['sole'][2]
                if z<.6:blob(g[L]['sole'][0],g[L]['sole'][1]-.03,.17*(1-min(1,max(0,z))/.7))
            blob(g['hip'][0],g['hip'][1],.36*(1-max(0,g['hip'][2]-1.)/2.),.010)
    fall=t-41.32
    for o in TMID:o.hide_render=t>=41.20 or t<1.62
    for o in TB+TT:o.hide_render=t<1.62
    if t<41.32:ETOP.location=(TX,TY,20.);ETOP.rotation_euler=(0,0,0)
    elif t<42.6:u=cl(fall/1.1);ETOP.location=(TX+1.6*u*u,TY-1.*u,20.-7.*min(1,(fall/.55)**2)-9*max(0,fall-.55)**2*3);ETOP.rotation_euler=(-.10*u-.35*max(0,fall-.4),.42*u*u,0)
    else:ETOP.location=(0,0,-300)
    HEADS[:]=[G[q]['hc'] for q in'VM' if G[q] is not None];whale((0,0,0),(0,0,0),1,0,True);s['fx'](G['V'],G['M'],G['B'])
    for y in Y.values():y.flush()
    X.flush();return s
import world;_n_=world.SG.nodes
def render(out,fr):
    for f in fr:
        fn=f'{out}/f{f:04d}.png'
        if os.path.exists(fn):continue
        lk=fn+'.lock'
        try:os.close(os.open(lk,os.O_CREAT|os.O_EXCL))
        except FileExistsError:continue
        z=time.time();sp=31.15<=f/30+1e-6<33.05
        if sp:
            H=r.resolution_y
            for h in'ab':setf(f,h);r.resolution_y=H//2;fn2=f'{out}/s{f:04d}{h}.png';shoot(fn2);r.resolution_y=H
            os.system(f"python3 {HERE}/stack.py {out} {f}")
        else:setf(f);z1=time.time();tmp=fn.replace('.png','_tmp.png');shoot(tmp);os.rename(tmp,fn)
        os.remove(lk);print('FR',f,round(time.time()-z,2),flush=True)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);fr=[]
    for p in sys.argv[2].split(','):
        a=p.split(':');st=int(a[1]) if len(a)>1 else 1;b=a[0].split('-');fr+=range(int(b[0]),int(b[-1])+1,st)
    render(out,fr)
