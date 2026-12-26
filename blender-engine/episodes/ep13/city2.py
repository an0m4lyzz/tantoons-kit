# Part 2 sets: glass skyscraper, its rooftop with the antenna spire, the city around it, gold galaxy, the ten thousand windows
from cosmos import *
LAMPN=[tuple(world_n.nodes['lamp%d'%i].inputs[j].default_value for j in range(3)) for i in range(4)] if (world_n:=SG) else None
MAT['goldm']=toon('goldm','#ffb92e',0,1.);Y['goldm']=Dyn('goldm',MAT['goldm'],.012);Y['golds']=Dyn('golds',MAT['goldm'],0)
BASEOBJ=[o for o in D.objects if o.parent is None and o.name not in('c',) and o not in(WH,) and not o.name.startswith(('flo','gal','red','orbshell','X','cloud'))]
_dyn={y.o for y in Y.values()}|{X.o,SHELL,RED,*GAL,*clouds,*NUM,NUMB}
CITY=D.objects.new('CITY',None);link(CITY)
for o in BASEOBJ:
    if o not in _dyn:o.parent=CITY
for o in TT:o.hide_render=True   # its top fell in part one
for o in TMID+[TB[-1]]:o.hide_render=True
W['scr']=pbr('scr','#3b4f86',.4,.10);W['scr2']=pbr('scr2','#7f8fc4');W['roofd']=pbr('roofd','#565a78',.6,.16,True,2.);W['rooft']=pbr('rooft','#8a90b4');GL['blueb2']=emit('g_blueb2','#7fc4ff',.9);GL['neon']=emit('g_neon','#18e6ff',1.6);GL['neonp']=emit('g_neonp','#ff3f8e',1.5)
# ---- the glass skyscraper: west face at x=10.2, 20 x 24, 75 high
SX,SY,SW,SD,SH=20.2,-8.,20.,24.,75.;q=random.Random(21);g=Geo();gw=Geo();gl_=Geo();gb_=Geo();gs=Geo();g.box(SX,SY,SH/2,SW,SD,SH);SCRW=[]
for ax,sg,L_,O_ in((0,-1,SW,SD),(0,1,SW,SD),(1,-1,SD,SW),(1,1,SD,SW)):
    nx=int(L_/2.0)
    for j in range(24):
        z=3.4+3.0*j
        for i in range(nx):
            u=-L_/2+(i+.5)*L_/nx;k=q.random();G_=gl_ if k<.52 else gb_ if k<.62 else gw
            if ax==0:G_.box(SX+u,SY+sg*(O_/2+.02),z,1.56,.06,2.25)
            else:
                G_.box(SX+sg*(O_/2+.02),SY+u,z,.06,1.56,2.25)
                if sg<0:SCRW.append((SX-O_/2-.06,SY+u,z,k<.62))
        if ax==0:gs.box(SX,SY+sg*(O_/2+.07),z-1.42,L_+.2,.20,.22)
        else:gs.box(SX+sg*(O_/2+.07),SY,z-1.42,.20,L_+.2,.22)
    for i in range(0,nx+1,2):
        u=-L_/2+i*L_/nx
        if ax==0:gs.box(SX+u,SY+sg*(O_/2+.10),SH/2,.24,.26,SH)
        else:gs.box(SX+sg*(O_/2+.10),SY+u,SH/2,.26,.24,SH)
SCR=[mesh('scr',g.v,g.f,W['scr'])]
for G_,mm in((gw,W['glassd']),(gl_,GL['win']),(gb_,GL['blueb2']),(gs,W['scr2'])):SCR.append(mesh('scrw',G_.v,G_.f,mm))
# buildings it replaces
OLD=[o for o in D.objects if o.name.startswith('bld') and len(o.data.vertices) and (lambda v:10<v[:,0].mean()<24 and v[:,1].max()>-21 and v[:,1].min()<5)(np.array([w.co for w in o.data.vertices]))]
# ---- the rest of the city, to the horizon (cheap blocks)
FAR=[];gA={k:Geo() for k in BM};gW=Geo();q=random.Random(77)
def block(x,y,w,d,h,k,fl=4.4,cw=3.4,lit=.42):
    gA[k].box(x,y,h/2,w,d,h);v=gW.v;f=gW.f
    for ax,sg,L_,O_ in((0,-1,w,d),(0,1,w,d),(1,-1,d,w),(1,1,d,w)):
        nx=max(1,int(L_/cw))
        for j in range(int((h-3)/fl)):
            for i in range(nx):
                if q.random()>lit:continue
                u=-L_/2+(i+.5)*L_/nx;z=3.4+fl*j;a,b=L_/nx*.30,fl*.29;n0=len(v)
                for du,dz in((-a,-b),(a,-b),(a,b),(-a,b)):v.append((x+u+du,y+sg*(O_/2+.06),z+dz) if ax==0 else (x+sg*(O_/2+.06),y+u+du,z+dz))
                f.append((n0,n0+1,n0+2,n0+3))
for ix in range(-13,15):
    for iy in range(-12,14):
        x=ix*26.+(13 if ix>=0 else -13)*0+3;y=iy*27.+8;r_=math.hypot(x-20,y+8)
        if (abs(x)<46 and -66<y<62) or r_>330:continue
        t_=q.random();h=q.uniform(16,46)*(1.0 if t_<.80 else 1.75)
        block(x+q.uniform(-2,2),y+q.uniform(-2,2),q.uniform(14,20),q.uniform(14,20),h,BM[(ix*3+iy)%6],4.4+(r_>150)*2.2,3.4+(r_>150)*2.)
for x,y,h in((62,40,104),(78,-30,92),(-58,44,110),(-74,-22,98),(-52,-70,88),(40,-84,96),(96,20,118),(10,96,102),(-100,60,112),(70,84,90),(-20,-104,104),(-96,-66,92)):block(x,y,17,17,h,BM[int(abs(x))%6],3.6,2.8,.5)
for k,G_ in gA.items():FAR.append(mesh('far2',G_.v,G_.f,W[k]))
FAR.append(mesh('far2w',gW.v,gW.f,GL['win']));FAR.append(mesh('far2g',[(-500,-500,-.05),(500,-500,-.05),(500,500,-.05),(-500,500,-.05)],[(0,1,2,3)],W['roofd']))
for o in SCR+FAR:o.parent=CITY
# ---- rooftop, in its own space: deck at z=0, avenue side is -Y
ROOF=[]
def R_(name,G_,m,ink=0,smooth=False):o=mesh(name,G_.v,G_.f,m,ink,smooth);ROOF.append(o);return o
dk_=mesh('deck',[(-12,-10,.02),(12,-10,.02),(12,10,.02),(-12,10,.02)],[(0,1,2,3)],W['ground']);ROOF.append(dk_)
g=Geo()
for x,y,w,d in((0,-9.8,24.4,.45),(0,9.8,24.4,.45),(-11.9,0,.45,20),(11.9,0,.45,20)):g.box(x,y,.40,w,d,.8)
R_('para',g,W['rooft'],.02);g=Geo()
for x in np.arange(-10,10.1,2.5):g.box(x,-10.2,-.6,.30,.5,1.2)
g.box(8.2,6.4,1.3,4.6,3.6,2.6).box(-8.6,6.8,.9,3.2,2.6,1.8).box(-4.2,8.0,.6,2.2,1.6,1.2);R_('acs',g,W['steel'],.022);g=Geo()
for k in range(5):g.box(8.2,4.56,.5+.42*k,3.8,.06,.16)
for k in range(4):g.box(-8.6,5.46,.4+.36*k,2.6,.06,.14)
R_('vents',g,W['dark'])
SPX,SPY,BZ=0.,-7.4,9.;g=Geo();a_=.42
def bar(G_,p,r_,w=.06):v_,f_=rig.tube([p,r_],[w,w],(0.1,.9,.2),6,False);G_.add((v_.tolist(),f_))
for sx in(-1,1):
    for sy in(-1,1):bar(g,(SPX+sx*a_,SPY+.55+sy*a_,0),(SPX+sx*.16,SPY+.55+sy*.16,17.),.065)
for k in range(12):
    z0,z1=k*1.4,(k+1)*1.4;w0,w1=a_-(a_-.16)*z0/17,a_-(a_-.16)*z1/17
    for sx,sy,tx,ty in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1)):bar(g,(SPX+sx*w0,SPY+.55+sy*w0,z0),(SPX+tx*w1,SPY+.55+ty*w1,z1),.030);bar(g,(SPX+sx*w1,SPY+.55+sy*w1,z1),(SPX+tx*w1,SPY+.55+ty*w1,z1),.030)
bar(g,(SPX,SPY+.55,16.6),(SPX,SPY+.55,21),.05);R_('mast',g,W['rust'],.014);g=Geo().box(SPX,SPY,BZ-.13,7.6,.62,.26);R_('beam',g,W['crimson'],.02);g=Geo()
for s_ in(-1,1):bar(g,(SPX+s_*2.6,SPY,BZ-.2),(SPX,SPY+.55,BZ-2.6),.05)
R_('stay',g,W['iron_'],.01)
for p in((SPX-3.8,SPY,BZ),(SPX+3.8,SPY,BZ),(SPX,SPY+.55,21)):v_,f_=rig.sphere(A(p,float),(.13,)*3);o=mesh('blink',v_,f_,GL['red'],0,True);noinfluence(o);ROOF.append(o)
PX=-1.75
def setmode(m):   # 'street' | 'wall' | 'roof'
    ro=m=='roof'
    if ro:CITY.rotation_euler=(0,0,pi/2);CITY.location=(-8.,-20.2,-75.)
    else:CITY.rotation_euler=(0,0,0);CITY.location=(0,0,0)
    for o in ROOF:o.hide_render=not ro
    for o in FAR:o.hide_render=m=='street'
    for o in SCR:o.hide_render=m=='street'
    for o in OLD:o.hide_render=m!='street'
    for i in range(4):
        for j in range(3):SG.nodes['lamp%d'%i].inputs[j].default_value=LAMPN[i][j] if not ro else -900.
CAR0=[(tuple(e.location),tuple(e.rotation_euler)) for e in CARS]
def carsat(L=None):
    for i,e in enumerate(CARS):
        p,r_=(L[i] if L and i<len(L) and L[i] else CAR0[i]);e.location=p;e.rotation_euler=r_
# ---- the galaxy, frozen into solid gold (radius 1, disc in XY)
def build_gg():
    v=[];f=[];n0=0
    def add(v_,f_):
        nonlocal n0
        v.extend(np.asarray(v_).tolist());f.extend([tuple(i+n0 for i in q_) for q_ in f_]);n0=len(v)
    q=random.Random(4)
    for arm in range(4):
        for j,(o_,w0) in enumerate(((0,1.),(.34,.5),(-.30,.42))):
            r_=np.linspace(.10+.10*abs(o_),1.-.12*j,30);a=arm*pi/2+o_-3.3*np.log(r_/.06)/2.2;u=np.linspace(0,1,30);P=np.stack([r_*np.cos(a),r_*np.sin(a),.03*np.sin(u*9+arm+j)*u],1);w=(.022+.075*np.sin(pi*np.clip(u*1.02,0,1))**.8)*w0;add(*rig.tube(P,[(x,x*.42+.008) for x in w],(0,0,1),9))
    add(*rig.sphere(np.zeros(3),(.20,.20,.12),np.eye(3),12,20))
    for i in range(70):
        r_=q.uniform(.25,1.12);a=q.uniform(0,6.28);c=A([r_*math.cos(a),r_*math.sin(a),q.uniform(-.06,.06)]);s=q.uniform(.010,.030);V=[c+A([s*1.6,0,0]),c+A([0,s*1.6,0]),c-A([s*1.6,0,0]),c-A([0,s*1.6,0]),c+A([0,0,s]),c-A([0,0,s])];add(V,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)])
    return mesh('ggal',v,f,MAT['goldm'],.012,True)
GGAL=build_gg();noinfluence(GGAL)
def goldgal(pos,n=(0,-1,0),R=1.,spin=0.,up=(0,0,1.)):
    if pos is None:GGAL.location=(0,0,-900);GGAL.hide_render=True;return
    n=nz(A(n,float));x=nz(np.cross(A(up,float),n));y=np.cross(n,x);M=np.stack([x,y,n],1)@rig.RZ(spin);GGAL.hide_render=False;GGAL.location=tuple(A(pos,float));GGAL.rotation_mode='QUATERNION';GGAL.rotation_quaternion=Matrix(M.tolist()).to_quaternion();GGAL.scale=(R,)*3;GGAL.modifiers['i'].thickness=.012/R*max(1,np.linalg.norm(CB[1]-A(pos,float))/9)
# ---- ten thousand windows
class Quads:
    def __init__(s,name,N,m):
        s.N=N;me=D.meshes.new(name);me.from_pydata(np.zeros((N*4,3)).tolist(),[],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(N)]);at=me.attributes.new('c','FLOAT_COLOR','POINT');me.materials.append(m);s.me=me;s.o=link(D.objects.new(name,me));noinfluence(s.o)
    def set(s,V,C_):
        s.o.hide_render=False;s.me.vertices.foreach_set('co',V.astype(np.float32).ravel());s.me.attributes['c'].data.foreach_set('color',np.concatenate([C_,np.ones(C_.shape[:-1]+(1,))],-1).astype(np.float32).ravel());s.me.update()
def cmat(name):m,n,l=newm(name);a=n.new('ShaderNodeAttribute');a.attribute_name='c';e=n.new('ShaderNodeEmission');l.new(a.outputs['Color'],e.inputs[0]);o=n.new('ShaderNodeOutputMaterial');l.new(e.outputs[0],o.inputs[0]);return m
NP=2600;QF=Quads('pnf',NP,cmat('pnf'));QI=Quads('pni',NP,cmat('pni'));QG=Quads('png',NP,cmat('png'));QE=Quads('pne',NP,cmat('pne'))
_r=np.random.RandomState(5);PW=_r.uniform(.30,.62,NP)*(1+.9*(_r.rand(NP)<.10));PHH=PW*_r.uniform(1.25,1.6,NP);PLIT=_r.rand(NP)<.42;PA=_r.uniform(0,2*pi,NP);PEL=np.arcsin(_r.uniform(.03,.97,NP));PR=_r.uniform(13,46,NP);PT0=_r.uniform(0,1.25,NP);PAX=_r.normal(size=(NP,3));PAX/=np.linalg.norm(PAX,axis=1)[:,None];PSP=_r.uniform(.5,2.2,NP)*np.where(_r.rand(NP)<.5,-1,1);PH0=_r.uniform(0,6.28,NP)
PST=np.stack([_r.uniform(-60,60,NP),np.where(_r.rand(NP)<.5,-10.6,-30.8)+_r.uniform(-.3,.3,NP)-(_r.rand(NP)<.25)*_r.uniform(10,40,NP),_r.uniform(-66,-8,NP)],1);PJ=_r.uniform(.6,1.4,NP)
def hidepanes():
    for q_ in(QF,QI,QG,QE):q_.o.hide_render=True
def panes(t,E0,t0=22.1,tm=1e9,fall=1e9,cen=(0,0,4.),rmin=0.,eyek=1.,sel=None,keep=1.):   # E0: what they turn to face
    t_=np.clip((t-t0-PT0)/1.6,0,1);u=(t_*t_*(3-2*t_))[:,None];a=PA+.10*(t-t0)*PJ+(1-u[:,0])*1.6;R1=PR+rmin;D1=np.stack([np.cos(a)*np.cos(PEL)*R1,np.sin(a)*np.cos(PEL)*R1,np.sin(PEL)*R1*.95+.35*np.sin(t*1.1*PJ+PH0)],1)+A(cen);P=PST*(1-u)+D1*u+A([0,0,1.])*(np.sin(pi*u)*6)
    if t>fall:g=t-fall;P=P+np.stack([np.sin(t*1.6+PH0)*.6*min(1,g),np.cos(t*1.3+PH0)*.6*min(1,g),-(1.6*g+1.1*g*g)*PJ],1)
    an=PH0+PSP*(t-t0);K=PAX;c_,s_=np.cos(an)[:,None],np.sin(an)[:,None];b0=np.array([0,-1.,0]);b1=np.array([0,0,1.]);rot=lambda v:v*c_+np.cross(K,v)*s_+K*(K@v)[:,None]*(1-c_);N0=rot(b0);U0=rot(b1)
    if t>tm:
        Nt=A(E0,float)-P;Nt/=np.linalg.norm(Nt,axis=1)[:,None]+1e-9;dl=np.linalg.norm(P-A(E0,float),axis=1)*.006;x=np.clip((t-tm-dl)/.26,0,1)-1;k=(1+2.4*x**3+1.4*x*x)[:,None];N0=N0*(1-k)+Nt*k;N0/=np.linalg.norm(N0,axis=1)[:,None]+1e-9;U0=U0*(1-k)+np.array([0,0,1.])*k
    S0=np.cross(U0,N0);S0/=np.linalg.norm(S0,axis=1)[:,None]+1e-9;U0=np.cross(N0,S0);vis=(PT0+t0<t)&(PJ<.6+.8*keep);d=(P-CB[1]);z=-(d@CB[0][:,2]);vis&=(np.linalg.norm(d,axis=1)>2.2)
    if sel is not None:vis&=sel(P)
    w=(PW*vis)[:,None];h=(PHH*vis)[:,None];V=nzr=-d/(np.linalg.norm(d,axis=1)[:,None]+1e-9);fc=np.abs((N0*V).sum(1));sd=np.sign((N0*V).sum(1))[:,None];gl=np.clip((np.abs((N0*A([-.35,-.5,.79])).sum(1))-.80)*5,0,1);L=A([1.15,.74,.30])
    q=lambda a_,b_,off:np.stack([P-S0*w*a_-U0*h*b_,P+S0*w*a_-U0*h*b_,P+S0*w*a_+U0*h*b_,P-S0*w*a_+U0*h*b_],1)+(N0*sd*off)[:,None,:]
    m=1. if t>tm+.05 else 0.;mr=np.clip((t-tm-.05)*8,0,1) if t>tm else 0.
    cg=A([.10,.20,.46])+fc[:,None]*A([.10,.22,.34])+gl[:,None]*A([.7,.8,.9]);cl_=np.where(PLIT[:,None],L*(.75+.35*fc[:,None]),cg);mirc=A([.34,.62,.90])*(.55+.55*fc[:,None])+gl[:,None]*.5;ci=cl_*(1-mr)+mirc*mr
    QF.set(q(1.10,1.07,0.),np.broadcast_to((A([.03,.03,.06])*(1-mr)+A([.62,.50,.24])*mr),(NP,4,3)));QI.set(q(.96,.96,.02),np.stack([ci*.72,ci*.86,ci*1.25,ci*1.05],1))
    G0=np.stack([P-S0*w*.75-U0*h*.96,P-S0*w*.35-U0*h*.96,P+S0*w*.60+U0*h*.96,P+S0*w*.20+U0*h*.96],1)+(N0*sd*.035)[:,None,:];QG.set(G0,np.broadcast_to((ci*1.3+.18)[:,None,:],(NP,4,3)))
    if t>tm+.1:
        ek=eyek*min(1,(t-tm-.1)*6);QE.set(np.stack([P-U0*h*.74*ek,P+S0*w*.26*ek,P+U0*h*.74*ek,P-S0*w*.26*ek],1)+(N0*sd*.06)[:,None,:],np.broadcast_to(A([2.4,1.6,.35]),(NP,4,3)))
    else:QE.o.hide_render=True
    return P,vis
# hero mirrors: real reflections
def mirm():
    m,n,l=newm('mir');g=n.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.0;g.inputs['Color'].default_value=(1.0,1.05,1.1,1);e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(.03,.06,.11,1);a=n.new('ShaderNodeAddShader');l.new(g.outputs[0],a.inputs[0]);l.new(e.outputs[0],a.inputs[1]);o=n.new('ShaderNodeOutputMaterial');l.new(a.outputs[0],o.inputs[0]);return m
v_,f_=boxg(0,0,0,2.,.06,2.);MIRM=mirm();MIRS=[]
for i in range(7):
    fr=mesh('mfr',*boxg(0,.24,0,2.10,.10,2.08),W['taxi']);o=mesh('mir',[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[(0,1,2,3)],MIRM);o.parent=fr;MIRS.append((fr,o))
def mirrors(L):   # [(pos, normal, half width, half height, roll)]
    for i,(fr,o) in enumerate(MIRS):
        if i<len(L):
            p,n_,w,h,ro=L[i];n_=nz(A(n_,float));x=nz(np.cross(A([0,0,1.]),-n_)) if abs(n_[2])<.98 else A([1.,0,0]);x=-x;z=np.cross(x,-n_);M=np.stack([x,-n_,z],1)
            if np.linalg.det(M)<0:M[:,0]*=-1
            M=M@rig.RY(ro);fr.location=tuple(A(p,float));fr.rotation_mode='QUATERNION';fr.rotation_quaternion=Matrix(M.tolist()).to_quaternion();fr.scale=(w,1,h);fr.hide_render=o.hide_render=False
        else:fr.hide_render=o.hide_render=True
def beam(e,p,w0,w1,col=None,k=1.):
    e=A(e,float);p=A(p,float);col=GO if col is None else col;j=np.linspace(0,1,16);Q=e+(p-e)*j[:,None];N_=nz(CB[1]-(e+p)/2);X.ribbon(Q,w0+(w1-w0)*j,col,.62*k,N_,(.0,.12));X.ribbon(Q+N_*.02,(w0+(w1-w0)*j)*.45,GO*.5+WH_*.5,.8*k,N_,(.0,.15));X.ribbon(Q+N_*.03,(w0+(w1-w0)*j)*.12+.01,WH_,1.5*k,N_,(.0,.2))
def twink(L,t,s=.2,k=1.8):   # glints on gold
    for i,p in enumerate(L):
        ph=(t*1.3+i*.37)%1;spark(p,s*math.sin(pi*ph),WH_*.7+GO*.3,k,i) if ph<1 else None
