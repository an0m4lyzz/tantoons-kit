from show import *
import show
import time
SJ_=Show(rig.JX,rig.JXM,rig.jax);SU_=Show(rig.AU_,rig.AUM,rig.aurelius);SIDE=int(os.environ.get('SIDE','0'))
def lampoff():
    for i in range(4):setl('lamp%d'%i,pos=(0,0,-90))
lampoff()
def setf(f):
    t=f/30+1e-6;setgold((0,0,-999),0);setwgold((0,0,-999),0);setdz(1e5);S.cycles.transparent_max_bounces=40;s=scene(t,SIDE);show.S_CUR=s;pos,look,fov=s['cam'];sh,rs=shake(t);pos=A(pos,float);look=A(look,float);dist=np.linalg.norm(look-pos);kk=min(1.3,dist/4);HEADS[:]=[];showsets(s['sets'],s['b0'])
    if t<4.9 and t<4.05:pass
    cam(pos+sh*kk,look+sh*kk*.8,fov,s['roll']+rs);cambasis();mood(*s['md']);M=CB[0];kc,sh_,rc,au=s['tl'];side=s['ks'];w=clock(t);cd.clip_start=s.get('clip',.05)
    tl(key=M[:,0]*.45*side+M[:,1]*.55+M[:,2]*.68,keyc=kc,shade=sh_,rim=-M[:,0]*.62*side+M[:,1]*.35-M[:,2]*.62,rimc=rc,aura=au);machines(w,s['gk'],s['sw'])
    if s['stage'] is not None:setl('stage',pos=s['stage'][0],rng=s['stage'][1])
    else:setl('stage',pos=(0,0,-60),rng=1.)
    scuffs(s['js'],s['us']);ink=lambda d:.0020*d*math.tan(math.radians(fov)/2)/.42+.0005;G={}
    for key,S1,off in(('R',SJ_,s.get('offR')),('K',SU_,s.get('offK'))):
        p=s[key]
        if p is None:S1.hide(True) if S1.ob else None;G[key]=None
        else:
            p['scf']=s['js'] if key=='R' else s['us'];d=np.linalg.norm(CB[1]-(p['xf'][1]+p['xf'][0]@A([0,0,1.])));S1.hide(False);G[key]=S1.set(p,ink(min(d,30)));T=p['xf']
            for k in('spoolL','spoolR'):
                if k in G[key] and key=='R' and 'spw' not in p:pass
            S1.hide(bool(off))
    for q in('peb','dust','boul','boul2','ga','gr','gb','ironc','chain','ring','ringj','pin'):Y[q].q.thickness=ink(min(9,dist))*.8
    for key in'RK':
        g=G[key];z0=s['gz']
        if g is not None and s['sh'+key]:
            for L in'LR':
                z=g[L]['sole'][2]-z0
                if -.3<z<.6:blob(g[L]['sole'][0],g[L]['sole'][1],.17*(1-min(1,max(0,z))/.7),z0+.016)
            hz=min(g[L]['sole'][2] for L in'LR')-z0
            if -.3<hz<3.4:blob(g['hip'][0]+.08,g['hip'][1]-.05,.40*(1-max(0,hz)/4.),z0+.014)
    if s['sun']:sunbeamcam=0
    s['fx'](G['R'],G['K'])
    if s.get('lock') and G['R'] is not None and not s.get('offR'):lockring(G['R'],t,s['lock'])
    for y in Y.values():y.flush()
    X.flush();return s
def render(out,fr):
    for f in fr:
        fn=f'{out}/f{f:04d}.png'
        if os.path.exists(fn):continue
        lk=fn+'.lock'
        try:os.close(os.open(lk,os.O_CREAT|os.O_EXCL))
        except FileExistsError:continue
        z=time.time()
        if os.environ.get('SAFE'):
            try:setf(f)
            except Exception as e:
                import traceback;print('ERR',f,repr(e));traceback.print_exc(limit=-3)
                for y in Y.values():y.v=[];y.f=[];y.n=0
                X.v=[];X.f=[];X.c=[];X.n=0;SJ_.ac.begin();SU_.ac.begin();os.remove(lk);continue
        else:setf(f)
        z1=time.time();tmp=fn.replace('.png','_tmp.png');shoot(tmp);os.rename(tmp,fn);os.remove(lk);print('FR',f,round(z1-z,2),round(time.time()-z,2),flush=True)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);fr=[]
    for p in sys.argv[2].split(','):
        a=p.split(':');st=int(a[1]) if len(a)>1 else 1;b=a[0].split('-');fr+=range(int(b[0]),int(b[-1])+1,st)
    render(out,fr)
