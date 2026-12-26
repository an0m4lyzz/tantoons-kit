from show import *
import time
if __name__=='__main__' or True:
    SV=Show(rig.K,rig.KM,rig.vael);SM_=Show(rig.T,rig.TM,rig.morvath);SB=Show(rig.B,rig.BM_,rig.titan)
def setf(f,half=None):
    t=f/30+1e-6;hide_cosmos();floats([]);hidepanes();goldgal(None);mirrors([]);carsat();setgold((0,0,-999),0);setwgold((0,0,-999),0);setdz(1e5);NUM[0].location=NUMB.location=(0,0,-90);setl('flash',(0,0,0),(0,0,-50),6);setl('stage',(0,0,0),(0,0,-50),6);s=scene(t);setmode(s['mode']);s['pre']();S.cycles.transparent_max_bounces=60 if 34.7<t<36.3 else 14;sp=s['split'];pos,look,fov=s['cam'] if half!='b' else sp['cam'];sh,rs=shake(t);pos=A(pos,float);look=A(look,float);dist=np.linalg.norm(look-pos);k=min(1.3,dist/4)
    cam(pos+sh*k,look+sh*k*.8,fov,s['roll']+rs,s['foc'],s['fs']);cambasis();mood(*s['md']);(mood(*sp['md']) if half=='b' else None);tl(**(LT[sp['tl']] if half=='b' else s['tl']))
    ink=lambda d:.0020*d*math.tan(math.radians(fov)/2)/.42+.0006;G={}
    for key,S1,h in(('V',SV,1.),('M',SM_,1.2),('B',SB,3.)):
        p=s[key]
        if p is None or (sp and key!=(sp['b'] if half=='b' else sp['a'])):S1.hide(True) if S1.ob else None;G[key]=None
        else:
            c_=p['root']+A([0,0,h]) if p.get('xf') is None else p['xf'][0]@(p['root']+A([0,0,h]))+p['xf'][1];d=np.linalg.norm(CB[1]-c_);S1.hide(False);G[key]=S1.set(p,ink(min(d,34))/p['scl']);S1.hide(False)
    if sp:
        for key,fn,c in(('V',rig.vael,rig.K),('M',rig.morvath,rig.T),('B',rig.titan,rig.B)):
            if G[key] is None and s[key] is not None:
                G[key]=rig.body(c,dict(s[key]))
                if key=='B':q=s[key];k_=q['scl'];G[key]['hc']=(G[key]['hc']-q['root'])*k_+q['root'];G[key]['halo']=G[key]['hc']
    for q in('smoke','smokel','wat','shard','metal','ice','conc','goldm'):Y[q].q.thickness=ink(min(9,dist))*.8;Y[q].q.show_render=not(q in('smoke','smokel') and dist>9)
    if s['mode']!='wall':
        for key in'VM':
            g=G[key];z0=s['gz']
            if g is not None and g['hip'][2]-z0<2.4:
                for L in'LR':
                    z=g[L]['sole'][2]-z0
                    if z<.6:blob(g[L]['sole'][0],g[L]['sole'][1]-.03,.17*(1-min(1,max(0,z))/.7),z0+(.012 if s['mode']=='street' else .034))
                blob(g['hip'][0],g['hip'][1],.36*(1-max(0,g['hip'][2]-z0-1.)/2.),z0+(.010 if s['mode']=='street' else .032))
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
        z=time.time();sp=SPL[0]<=f/30+1e-6<SPL[1]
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
