# Kazen's stone debris and Renji's lightning
from cosmos import *
EM,EM2=C('#10B981'),C('#8df7c8')
MAT['core']=toon('core','#80603a');MAT['glassy']=toon('glassy','#9fe8cf',.9)
for _k in('cuffo','cuffk'):Y[_k]=Dyn('d'+_k,MAT[_k],.006)
Y['cuffm']=Dyn('dcuffm',MAT['cuffs_'],.003)
Y['core']=Dyn('core',MAT['core'],.012,True)
from cosmos import X
class _Col:   # collects a mesh without drawing it
    def __init__(s):s.V=[];s.F=[];s.n=0
    def add(s,v,f):s.V.append(np.asarray(v,float));s.F+=[tuple(i+s.n for i in q) for q in f];s.n+=len(v)
GK=dict(open=(.10,.06,.06,.12,.12),claw=(1.15,1.0,1.0,1.15,.7),grip=(2.5,2.6,2.6,2.6,1.5),fist=(4.2,4.3,4.3,4.3,2.2))
def handmesh(c,f,n,s,kind,left=False,curl=None):   # long-fingered giant hand. kind can be a name, or (a,b,t) to blend while it closes
    h=_Col();cu=np.array(GK[kind]) if isinstance(kind,str) else np.array(GK[kind[0]])*(1-kind[2])+np.array(GK[kind[1]])*kind[2]
    f=nz(f);n=nz(n-f*(A(n,float)@f));x=np.cross(f,n)*(1 if left else -1);c=A(c,float);sp=np.clip(1-cu[1]/2.6,0,1)
    h.add(*rig.tube([c-f*.075*s,c-f*.045*s,c,c+f*.040*s,c+f*.058*s],[(.034*s,.026*s),(.044*s,.029*s),(.054*s,.029*s),(.056*s,.026*s),(.050*s,.021*s)],n,16,True))
    for i in range(4):
        k=1.5-i;o=c+f*.050*s+x*(k*.0335*s);d=nz(f+x*k*.22*sp);L=(.112,.128,.120,.094)[i]*s;P_=[o-d*.02*s];a=0;P_.append(o)
        for q in range(4):a+=cu[i]/4;P_.append(P_[-1]+(d*math.cos(a)+n*math.sin(a))*L/4)
        h.add(*rig.tube(P_,np.array([.0125,.0130,.0125,.0118,.0108,.0085])*s,n,12))
    o=c+x*.040*s-f*.030*s;d=nz(x*(1.-.5*min(1,cu[4]/2))+f*.62);P_=[o];a=0
    for q in range(4):a+=cu[4]/4;P_.append(P_[-1]+(nz(d*math.cos(a)+(n*.8-x*.35)*math.sin(a)))*.110*s/4)
    h.add(*rig.tube(P_,np.array([.0215,.0205,.0180,.0165,.0130])*s,n,12));return np.concatenate(h.V),h.F
def stonehand(c,f,n,s,kind,t,left=False,wrist=None,seed=3,k=1.,glass=False,loose=.0,num=3600):
    """a giant hand built out of small stones: dark core, chips packed on it, more chips streaming around"""
    V,F=handmesh(c,f,n,s,kind,left);c=A(c,float);q=np.random.RandomState(seed);nf=nz(A(f,float))
    P0=np.concatenate([V[[a for a in g[:3]]].mean(0)[None] for g in F]);N_=np.stack([np.cross(V[g[1]]-V[g[0]],V[g[2]]-V[g[0]]) for g in F]);ar=np.linalg.norm(N_,axis=1);N_/=ar[:,None]+1e-9
    i=q.choice(len(F),num,p=ar/ar.sum());u=q.rand(num,1);T=np.stack([V[F[a][0]] for a in i])*(1-u)+np.stack([V[F[a][2]] for a in i])*u;sg=np.sign(((T-c)*N_[i]).sum(1))[:,None]
    sz=s*(.0026+.0036*q.rand(num)**2.0);wob=.006*s*np.sin(t*5+q.rand(num)*6.28)[:,None];T=T+N_[i]*sg*(wob+q.rand(num,1)**3*s*.05*(.25+loose*6));an=q.uniform(0,6.28,(num,3))+(t*q.uniform(-1.2,1.2,(num,3)) if not glass else 0);h=q.rand(num)<.66
    Y['ice' if glass else 'core'].add(V,F);chips(T[h],sz[h],an[h],'ice' if glass else 'peb');chips(T[~h],sz[~h],an[~h],'ice' if glass else 'peb2')
    if wrist is not None:
        Q=np.asarray(wrist,float);stream(Q,np.linspace(.05,.052*s,len(Q)),int(1300*k),t,seed+5,(.010,.0046*s),.5)
def arcs(P,Q,t,n=3,r=.02,amp=.15,seed=0,g=.5):   # lively lightning between two points, new shape every 2 frames
    z=int(t*15)
    for i in range(n):bolt(P,Q,seed*101+z*7+i,amp*(1+.4*i),r*(1-.30*i),20,3 if i==0 else 1)
    glow((A(P,float)+A(Q,float))/2,np.linalg.norm(A(P,float)-A(Q,float))*.75,EM,g)
def bl(a,b,*k):
    if all(clearface(a+(b-a)*u,.10) for u in(0,.33,.66,1)):bolt(a,b,*k)
def charge(G,t,k=1.,seed=0,parts='LR'):   # lightning crawling over Renji
    z=int(t*15);q=random.Random(seed*77+z)
    for L in parts:
        g=G[L]
        for a,b in((g['sh'],g['el']),(g['el'],g['h'])):
            if q.random()<.75*k:o=A([q.uniform(-.08,.08) for _ in range(3)]);bl(a+o,b+o*1.2,q.randrange(9999),.060,.0095*k,10,1)
        if q.random()<.6*k:o=A([q.uniform(-.10,.10) for _ in range(3)]);bl(g['kn']+o,g['an']+o,q.randrange(9999),.07,.0095*k,10,1)
    p=G['hip'];
    for _ in range(3):d=nz(A([q.uniform(-1,1),q.uniform(-1,1),q.uniform(-.2,1)]));bl(p+d*.16,p+d*q.uniform(.5,.9),q.randrange(9999),.10,.012*k,8,2)
# ---- fused glass
def glassmat(name,al,c0,c1):
    m,n,l=newm(name);lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';l.new(g.outputs['Normal'],d.inputs[0]);d.inputs[1].default_value=(-.35,.25,.90);ab=n.new('ShaderNodeMath');ab.operation='ABSOLUTE';l.new(d.outputs['Value'],ab.inputs[0]);cr=n.new('ShaderNodeValToRGB');l.new(ab.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.0;e[0].color=rgb(c0);e[1].position=.80;e[1].color=rgb(c1);q=e.new(.93);q.color=(1.6,1.6,1.6,1);cr.color_ramp.interpolation='EASE'
    em=n.new('ShaderNodeEmission');l.new(cr.outputs[0],em.inputs[0]);t=n.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.80,.98,.92,1);mr=n.new('ShaderNodeMapRange');l.new(lw.outputs['Facing'],mr.inputs[0]);mr.inputs[1].default_value=.25;mr.inputs[2].default_value=.95;mr.inputs[3].default_value=al;mr.inputs[4].default_value=1.;x=n.new('ShaderNodeMixShader');l.new(mr.outputs[0],x.inputs[0]);l.new(t.outputs[0],x.inputs[1]);l.new(em.outputs[0],x.inputs[2]);o=n.new('ShaderNodeOutputMaterial');l.new(x.outputs[0],o.inputs[0]);return m
Y['glass']=Dyn('glass',glassmat('glass','.0' and .42,'#2f9f8d','#d8fff2'),0);Y['glassc']=Dyn('glassc',glassmat('glassc',.40,'#1f8577','#9fead2'),0,True);Y['molt']=Dyn('molt',emit('molt','#ffb040',1.2),0)
def surfpts(c,f,n,s,kind,left,seed,num):
    V,F=handmesh(c,f,n,s,kind,left);q=np.random.RandomState(seed);N_=np.stack([np.cross(V[g[1]]-V[g[0]],V[g[2]]-V[g[0]]) for g in F]);ar=np.linalg.norm(N_,axis=1);N_/=ar[:,None]+1e-9
    ctr=np.stack([V[list(g)].mean(0) for g in F]);i=q.choice(len(F),num,p=ar/ar.sum());u=q.rand(num,1);w=q.rand(num,1);A0=np.stack([V[F[a][0]] for a in i]);A1=np.stack([V[F[a][1]] for a in i]);A2=np.stack([V[F[a][2]] for a in i]);T=A0+(A1-A0)*u*w+(A2-A0)*(1-u);return T,N_[i],q,V,F
_GH={}
GHAND=dict(c=A([.35,-2.25,2.35]),f=A([.10,.05,1.]),n=A([-.10,1.,-.10]),s=7.6,kind=('open','claw',.55),left=True)
def _gh(num=950):
    if 'T' not in _GH:
        T,N_,q,V,F=surfpts(GHAND['c'],GHAND['f'],GHAND['n'],GHAND['s'],GHAND['kind'],GHAND['left'],3,num);w=GHAND['c']-GHAND['f']*GHAND['s']*.07;C_=np.stack([A([w[0]+.10*(1-u),w[1]-.35*(1-u)**2,w[2]*u]) for u in np.linspace(0,1,7)]);rr=np.interp(np.linspace(0,1,7),[0,.25,1],[.62,.36,.27]);AV,AF=rig.tube(C_,rr,(0,1,0),16,False);u=q.rand(420);a=q.uniform(0,6.28,420);P_=np.stack([np.interp(u,np.linspace(0,1,7),C_[:,j]) for j in range(3)],1);R_=np.interp(u,np.linspace(0,1,7),rr);P_=P_+np.stack([np.cos(a)*R_,np.sin(a)*R_,0*a],1)
        T=np.concatenate([T,P_]);M_=len(T);_GH.update(T=T,V=V,F=F,AV=AV,AF=AF,sz=GHAND['s']*(.0045+.0075*q.rand(M_)**2),an=q.uniform(0,6.28,(M_,3)),r=q.rand(M_,4))
    return _GH
def glasshand(mode='glass'):   # mode glass | stone | molten
    g=_gh()
    if mode=='glass':Y['glassc'].add(g['V'],g['F']);Y['glassc'].add(g['AV'],g['AF']);chips(g['T'],g['sz'],g['an'],'glass')
    else:
        Y['core' if mode=='stone' else 'molt'].add(g['V'],g['F']);Y['core' if mode=='stone' else 'molt'].add(g['AV'],g['AF']);h=g['r'][:,0]<.62;chips(g['T'][h],g['sz'][h]*.8,g['an'][h],'peb');chips(g['T'][~h],g['sz'][~h]*.8,g['an'][~h],'peb2' if mode=='stone' else 'molt')
def shatter(tau,p0,dirn,k=1.,keep=1.):   # every piece flies from the kick point. tau: seconds of flight (already time-warped)
    g=_gh();T=g['T'];r_=g['r'];d=T-A(p0,float);L=np.linalg.norm(d,axis=1)[:,None];dl=np.clip(L[:,0]*.018,0,.12);tt=np.clip(tau-dl,0,None)[:,None];v=(d/(L+.25))*(2.2+3.2*r_[:,:1])*k+A(dirn,float)*(2.2+5.5*r_[:,1:2])*np.exp(-L*.35)*k+np.stack([r_[:,2]-.5,r_[:,3]-.5,r_[:,0]*1.6],1)*2.2*k;P=T+v*tt-A([0,0,4.9])*tt**2;fl=P[:,2]<.04;P[fl,2]=.04;an=g['an']+tt*(r_[:,:3]*14-7);m=r_[:,3]<=keep;chips(P[m],g['sz'][m]*1.15,an[m],'glass');return P
