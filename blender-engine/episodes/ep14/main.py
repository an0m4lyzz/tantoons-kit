from show import *
import show
import time
SR_=Show(rig.KR,rig.KRM,rig.kairo);SK_=Show(rig.SB,rig.SBM,rig.sable)
DYN={y.o.name for y in Y.values()}|{X.o.name,'moon','c'};SETO=[o for o in COL.objects if o.type=='MESH' and o.name not in DYN];ST={'macro':None,'broken':None}
CL_={}
def cleared(k):   # stems that would stand between the lens and the action are left out for the whole shot
    if k not in CL_:
        a=CUTS[k-1] if k else 0;b=CUTS[k] if k<len(CUTS) else DUR;H=set()
        for t in np.linspace(a+.01,b-.02,9):
            s=scene(t)
            if s['macro']:break
            p,l=A(s['cam'][0],float),A(s['cam'][1],float);d=l-p;L=np.linalg.norm(d);n=max(2,int(L/.25))
            for u in np.linspace(0,1.03,n):
                q=p+d*u;rr=s['clear']*(1 if u<.9 else .75)
                if rr<=0:continue
                for i,c in enumerate(CULM):
                    kz=(max(0,q[2])/12)**2
                    if (c['x']+c['lx']*kz-q[0])**2+(c['y']+c['ly']*kz-q[1])**2<rr*rr:H.add(i)
        CL_[k]=H
    return CL_[k]
def lamps(c):
    L=sorted(LAN,key=lambda q:np.linalg.norm(q['p']-A(c)))[:4]
    for i,q in enumerate(L):setl('lamp%d'%i,pos=q['p'])
def setf(f):
    t=f/30+1e-6;setgold((0,0,-999),0);setwgold((0,0,-999),0);setdz(1e5);S.cycles.transparent_max_bounces=48;k=SHOT(t);hid=cleared(k);s=scene(t);pos,look,fov=s['cam'];sh,rs=shake(t);pos=A(pos,float);look=A(look,float);dist=np.linalg.norm(look-pos);kk=min(1.3,dist/4);HEADS[:]=[]
    if s['macro']!=ST['macro']:
        for o in SETO:o.hide_render=bool(s['macro'])
        ST['macro']=s['macro'];ST['broken']=None
    if not s['macro'] and s['broken']!=ST['broken']:broken(bool(s['broken']));ST['broken']=s['broken'];[setattr(o,'hide_render',not s['broken']) for o in CRK]
    cam(pos+sh*kk,look+sh*kk*.8,fov,s['roll']+rs);cambasis();mood(*s['md']);M=CB[0];kc,sh_,rc,au=s['tl'];side=s['ks'];w=clock(t)
    if s['macro']:cd.clip_start=.02
    else:cd.clip_start=.05
    tl(key=M[:,0]*.45*side+M[:,1]*.55+M[:,2]*.68,keyc=kc,shade=sh_,rim=-M[:,0]*.62*side+M[:,1]*.35-M[:,2]*.62,rimc=rc,aura=au)
    if not s['macro']:setbam(w,s['bam'],hid,s['gust']);swing(w,.12,s['lang']);ripple(w*1.6);lamps(CL2.setdefault(k,look))
    moon(s['moon'],s['moonr'],pos,s['mtint']) if s['moon'] is not None and not s['macro'] else moon(None,1,pos)
    if s['stage'] is not None:setl('stage',pos=s['stage'][0],rng=s['stage'][1])
    else:setl('stage',pos=(0,0,-60),rng=1.)
    wirecol(s['wcol'],s['wk']);watercol(s['warm']);eyes(s['eye']);setcol('kasteel',lerpc('#cbd5e1','#ff8c2e',s['hot']));setcol('kaedge',lerpc('#f8fbff','#ffe9a8',s['hot']));setcol('kafull',lerpc('#8d9bb0','#c8541a',s['hot']))
    ink=lambda d:.0020*d*math.tan(math.radians(fov)/2)/.42+.0005;G={}
    for key,S1 in(('R',SR_),('K',SK_)):
        p=s[key]
        if p is None:S1.hide(True) if S1.ob else None;G[key]=None
        else:d=np.linalg.norm(CB[1]-(p['xf'][1]+A([0,0,1.])));S1.hide(False);G[key]=S1.set(p,ink(min(d,30)))
    for q in('cable','bam','plank','steelb','fst','dust'):Y[q].q.thickness=ink(min(9,dist))*.8
    for key in'RK':
        g=G[key];z0=s['gz']
        if g is not None and s['sh'+key]:
            for L in'LR':
                z=g[L]['sole'][2]-z0
                if z<.6:blob(g[L]['sole'][0],g[L]['sole'][1],.17*(1-min(1,max(0,z))/.7),z0+.014)
            hz=min(g[L]['sole'][2] for L in'LR')-z0
            if hz<2.2:blob(g['hip'][0]+.08,g['hip'][1]-.05,.36*(1-max(0,hz)/2.6),z0+.012)
    s['fx'](G['R'],G['K'])
    for y in Y.values():y.flush()
    X.flush();return s
CL2={}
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
                X.v=[];X.f=[];X.c=[];X.n=0;SR_.ac.begin();SK_.ac.begin();os.remove(lk);continue
        else:setf(f)
        z1=time.time();tmp=fn.replace('.png','_tmp.png');shoot(tmp);os.rename(tmp,fn);os.remove(lk);print('FR',f,round(z1-z,2),round(time.time()-z,2),flush=True)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);fr=[]
    for p in sys.argv[2].split(','):
        a=p.split(':');st=int(a[1]) if len(a)>1 else 1;b=a[0].split('-');fr+=range(int(b[0]),int(b[-1])+1,st)
    render(out,fr)
