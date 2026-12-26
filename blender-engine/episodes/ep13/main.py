from show import *
import time
SR_=Show(rig.RJ,rig.RM,rig.renji);SK_=Show(rig.KZ,rig.KZM,rig.kazen)
def setf(f):
    t=f/30+1e-6;setgold((0,0,-999),0);setwgold((0,0,-999),0);setdz(1e5);s=scene(t);S.cycles.transparent_max_bounces=48;pos,look,fov=s['cam'];sh,rs=shake(t);pos=A(pos,float);look=A(look,float);dist=np.linalg.norm(look-pos);k=min(1.3,dist/4);HEADS[:]=[]
    cam(pos+sh*k,look+sh*k*.8,fov,s['roll']+rs,s['foc'],s['fs']);cambasis();mood(*s['md']);M=CB[0];kc,sh_,rc,au=LT[s['tl']];side=-1 if s.get('ks') is None else s['ks']
    tl(key=M[:,0]*.45*side+M[:,1]*.55+M[:,2]*.68,keyc=kc,shade=sh_,rim=-M[:,0]*.62*side+M[:,1]*.35-M[:,2]*.62,rimc=rc,aura=au)
    ink=lambda d:.0020*d*math.tan(math.radians(fov)/2)/.42+.0006;G={}
    for key,S1 in(('R',SR_),('K',SK_)):
        p=s[key]
        if p is None:S1.hide(True) if S1.ob else None;G[key]=None
        else:d=np.linalg.norm(CB[1]-((p['xf'][1] if p.get('xf') is not None else p['root'])+A([0,0,1.])));S1.hide(False);G[key]=S1.set(p,ink(min(d,30)));S1.hide(False)
    for q in('smoke','smokel','dust','core','cuffo','cuffk'):Y[q].q.thickness=ink(min(9,dist))*(.8 if q!='cuffk' else .5);Y[q].q.show_render=not(q in('smoke','smokel','dust') and dist>14)
    for q in('peb','peb2'):Y[q].q.thickness=ink(min(9,dist))*.62
    for key in'RK':
        g=G[key];z0=s['gz'] if key=='R' else 0.
        if g is not None and s['sh'+key]:
            hz=min(g[L]['sole'][2] for L in'LR')-z0
            for L in'LR':
                z=g[L]['sole'][2]-z0
                if z<.6:blob(g[L]['sole'][0],g[L]['sole'][1],.17*(1-min(1,max(0,z))/.7),z0+.012)
            if hz<2.2:blob(g['hip'][0]+.08,g['hip'][1]-.05,.36*(1-max(0,hz)/2.6),z0+.010)
    s['fx'](G['R'],G['K'])
    for y in Y.values():y.flush()
    X.flush();return s
def render(out,fr):
    for f in fr:
        fn=f'{out}/f{f:04d}.png'
        if os.path.exists(fn):continue
        lk=fn+'.lock'
        try:os.close(os.open(lk,os.O_CREAT|os.O_EXCL))
        except FileExistsError:continue
        z=time.time();setf(f);z1=time.time();tmp=fn.replace('.png','_tmp.png');shoot(tmp);os.rename(tmp,fn);os.remove(lk);print('FR',f,round(z1-z,2),round(time.time()-z,2),flush=True)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);fr=[]
    for p in sys.argv[2].split(','):
        a=p.split(':');st=int(a[1]) if len(a)>1 else 1;b=a[0].split('-');fr+=range(int(b[0]),int(b[-1])+1,st)
    render(out,fr)
