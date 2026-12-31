# KOVA and VANE, built from the Episode 18 brief. Pure numpy: pose in, meshes out.
# A character faces -Y, +X is its own left.
import numpy as np,math
import rig
from rig import ring,tube,shell,sphere,curve3,Surf,strip,plate,collar,hsec,headparts,blade,hcap,yoke,shoe2,hand2,chinshade,body,gridf,nz,RX,RY,RZ,A,soots,scoop,ribbon,bareArm,panel
from geo import Mesh,mat,tris,join,Build,MN,MT,lin
from math import sin,cos,pi
PI=pi;DOWN=A([0,0,-1.])
rig.D0.update(grav=DOWN.copy())
# ---------------------------------------------------------------- palette: hexes from the brief (hex = lit side, or the dark side for near-blacks so they stay readable)
for n_,a_,b_ in(('k','#F6C39A','#D08C62'),('v','#F6DDCB','#C99E88')):
    mat(n_+'face',a_,b_,soft=.55,tex=1,recv=0,rim=.25);mat(n_+'skin',a_,b_,soft=.10,recv=.05,rim=.45);mat(n_+'neck',a_,b_,soft=.1,recv=0,rim=.2);mat(n_+'line',b_,b_,soft=1,recv=0,rim=0);mat(n_+'shade',b_,b_,soft=1,recv=0,rim=0)
mat('nink','#0D0D12','#0D0D12',soft=1,recv=0,rim=0)
mat('khair','#DC2626','#9a1a20',soft=.08,rim=.20);mat('kshine','#f98a80','#DC2626',soft=.3,rim=0)
mat('kjack','#F8FAFC','#b9c4da',soft=.05,rim=.12);mat('kjack2','#aebad2','#94a1bd',rim=0);mat('kin','#8f9cb8','#76839f',rim=0);mat('kzip','#8a94a6','#667085',rim=.2)
mat('kslv','#34435c','#1E293B',soft=.05,rim=.45);mat('kslv2','#17202e','#111824',rim=0);mat('krib','#253248','#18212f',rim=.35);mat('kstr','#F8FAFC','#b9c4da',rim=.1);mat('kscuff','#a9b6c8','#94A3B8',rim=0)
mat('ktee','#1E293B','#141c29',soft=.05,rim=.3);mat('ktee2','#0f1620','#0b1119',rim=0)
mat('kpant','#42516a','#334155',soft=.05,rim=.45);mat('kpant2','#232f42','#1b2536',rim=0)
mat('kshoe','#2d3b52','#1E293B',rim=.4);mat('kshoe2','#17202e','#111824',rim=.1);mat('ksole','#F8FAFC','#b9c4da',rim=.1);mat('klace','#e6ebf3','#aab5c9',rim=0)
mat('kwrap','#84CC16','#5a8f0c',soft=.05,rim=.3);mat('kwrap2','#558a0b','#40690a',rim=0)
mat('vhair','#9fb0c8','#7585a0',soft=.10,rim=.25);mat('vhair2','#64748c','#55657d',soft=.1,rim=0);mat('vshine','#e4edf7','#b4c3d8',soft=.3,rim=0)
mat('vcoat','#2b2b31','#18181B',soft=.05,rim=.65);mat('vcoat2','#0f0f12','#0b0b0e',rim=0);mat('vlin','#1d2027','#131519',rim=0);mat('vtrim','#565d6b','#3c424e',rim=.25);mat('vpan','#3a3f4a','#282c35',rim=.35)
mat('vturt','#24272f','#17191f',rim=.4);mat('vscarf','#4b5b73','#334155',soft=.06,rim=.40);mat('vscarf2','#283447','#1f2939',rim=0)
mat('vpant','#404d62','#2e3a4c',soft=.05,rim=.45);mat('vpant2','#232d3d','#1b2331',rim=0);mat('vbelt','#20242d','#15181f',rim=.3);mat('vbuck','#CBD5E1','#8d99ab',gloss=.4,rim=.4)
mat('vboot','#2b2e37','#191b21',rim=.55);mat('vboot2','#3f434e','#282b33',rim=.35);mat('vlant','#CBD5E1','#8794a8',gloss=.75,rim=.6);mat('vglass','#eef6ff','#b8cbe6',gloss=.8,rim=.5);mat('vcrack','#0D0D12','#0D0D12',soft=1,rim=0)
_Z=rig.ZW[0];JAWK=(_Z,[.07,.155,.245,.375,.490,.560,.612,.640,.655,.655,.595,.455,.300,.03]);JAWV=(_Z,[.05,.110,.190,.318,.438,.525,.588,.620,.636,.640,.580,.445,.290,.03])   # outlines traced from the sheet
DYN=()
SK0=5
class Fig:   # who: which half of the face atlas
    def __init__(s,cfg,mats,fn,ink,flat=(),who=0,**kw):s.ac=rig.Actor(cfg,{k:k for k in mats});s.mats=mats;s.fn=fn;s.ink=ink;s.flat=set(flat);s.T={};s.cfg=cfg;s.kw=kw;s.who=who
    def pose(s,p):
        for q in DYN:   # cracks grow, so their faces are rebuilt every frame
            if q in s.ac.parts:s.ac.parts[q].F=[];s.ac.parts[q].done=False;s.T.pop(q,None)
        G,vs=s.fn(s.ac,p,**s.kw);R,T=p.get('xf',(np.eye(3),np.zeros(3)));L=[]
        for k,v in vs.items():
            if k not in s.T:s.T[k]=tris(s.ac.parts[k].F)
            uv=None
            if k=='head':u=s.ac.parts[k].uv0;uv=np.stack([np.clip(u[:,0]*500/720+.5,.01,.99),np.clip(u[:,2]*500/1050+.5,.01,.99)],1);bk=u[:,1]>.02;uv[bk,0]=np.where(u[bk,0]>0,.985,.015);uv[:,0]=uv[:,0]*.5+.5*s.who
            L.append(Mesh(v@R.T+T,s.T[k],s.mats[k],s.ink.get(k,1.),k in s.flat,uv,cast=k!='head'))
        xfG(G,R,T);return G,L
def fistaxis(f,n,k):   # a closed fist sits on the axis of the forearm. The curled fingers put all their mass on the palm side, so the back of the hand moves out and tips back a little
    f=nz(f);n=nz(n-f*(n@f));m=(4.3 if k=='fist' else 0.) if isinstance(k,str) else float(np.mean(k));q=min(1.,max(0.,(m-1.4)/2.4));f2=nz(f-n*.13*q);return f2,nz(n-f2*(n@f2)),-n*.016*q
def xfG(G,M,T):
    pt=lambda q:M@A(q,float)+T
    if 'cp' in G:q0=G['cp'];G['cp']=lambda x,z,o=0.,q0=q0:pt(q0(x,z,o));G['cM']=M@G['cM']
    for k in('ch','nk','hc','hip','clasp','collar','core'):
        if k in G:G[k]=pt(G[k])
    for k in('RT','CM','HM','HMx'):G[k]=M@G[k]
    for L in'LR':
        for k in('sh','el','h','hj','kn','an','sole','palm','cuff','knuck','tip','thumb','spark'):
            if k in G[L]:G[L][k]=pt(G[L][k])
        for k in('f','n','xh'):
            if k in G[L]:G[L][k]=M@G[L][k]
        if 'jets' in G[L]:G[L]['jets']=[pt(a) for a in G[L]['jets']]
        if 'vents' in G[L]:G[L]['vents']=[(pt(a),M@b) for a,b in G[L]['vents']]
        G[L]['FM']=M@G[L]['FM']
def strand(X0,d0,g,wv,wt,L,n=14,stiff=2.2,ph=0.,wob=.25):   # a chain that leaves along d0, then gravity and wind take it (g, wv in the body's own axes)
    X=[A(X0,float)];st=L/(n-1);d0=nz(d0);s=nz(np.cross(g+A([.01,.02,0]),d0+A([.03,.0,.01])))
    for i in range(1,n):u=i/(n-1);m=min(1.,u*stiff);X.append(X[-1]+nz(d0*(1-m)+(g+wv*5.5)*m+s*sin(wt*.6-u*4.2+ph)*wob*u+d0*.12)*st)
    return A(X)
def lockc(P,part,C,w,out,fl=.42,m=10,k=(.80,1.06,.92,.46,.0)):   # a lock of hair along any centre line
    u=np.linspace(0,1,len(C));rr=w*np.interp(u,[0,.30,.6,.84,1],k)+.0006;P[part].add(*tube(C,np.stack([rr,rr*fl],1),out,m))
def spike(P,G,r,b,m,t,w,frost=0.,fl=.42,wv=0,k=(1.10,1.02,.68,.34,.0)):   # hair spike, the last part of it frosted silver
    h=lambda v:G['hc']+G['HM']@(A(v,float)*r);b,m,t=h(b),h(m),h(t)+wv;u=np.linspace(0,1,13);B=lambda u:(1-u)[:,None]**2*b+(2*u*(1-u))[:,None]*m+u[:,None]**2*t;W=lambda u:w*r*np.interp(u,[0,.35,.6,.82,1],k)+.0006;out=nz(B(A([.4]))[0]-G['hc'])
    rr=W(u);P['hair'].add(*tube(B(u),np.stack([rr,rr*fl],1),out,10))
    if frost:v=np.linspace(1-frost,1,8);q=W(v)*1.07+.0009*(1-(v-1+frost)/frost);q[0]*=.55;P['frost'].add(*tube(B(v),np.stack([q,q*fl*1.12],1),out,10))
def flame(P,G,r,q,w,part='hair',fl=.40,wv=0,frost=None,face=None,k=(1.,.98,.76,.44,.20,.0)):   # frost: silver rim round the dark lock. face: which way the flat side looks (head axes)
    h=lambda v:G['hc']+G['HM']@(A(v,float)*r);a,b,c,t=[h(v) for v in q];c=c+wv*.45;t=t+wv;B=lambda u:(1-u)[:,None]**3*a+(3*u*(1-u)**2)[:,None]*b+(3*u*u*(1-u))[:,None]*c+u[:,None]**3*t;W=lambda u:w*r*np.interp(u,[0,.25,.5,.75,.9,1],k)+.0005;u=np.linspace(0,1,18);C=B(u);out=nz(C[8]-G['hc']) if face is None else nz(G['HM']@A(face,float))
    if frost:P[frost].add(*tube(C[6:],np.stack([W(u),W(u)*fl*.45],1)[6:],out,10));v=np.linspace(0,.86,14);rr=W(v)*np.interp(v,[0,.45,.72,.86],[1.,.97,.80,.0])+.0004;P[part].add(*tube(B(v),np.stack([rr,rr*fl],1),out,10))
    else:rr=W(u);P[part].add(*tube(C,np.stack([rr,rr*fl],1),out,12))
def ears(P,G,r,part):
    for s in(1,-1):
        E_=lambda v:G['hc']+G['HM']@(A([s*v[0],v[1],v[2]])*r);X=G['HM']@A([1.,0,0]);P['skin'].add(*tube([E_(v) for v in((.575,.02,-.46),(.650,.05,-.36),(.720,.09,-.16),(.745,.11,.02),(.700,.10,.12),(.640,.08,.12))],[(r*.04,r*.04),(r*.085,r*.045),(r*.115,r*.05),(r*.105,r*.05),(r*.070,r*.045),(r*.03,r*.03)],X,14))
        P[part].add(*tube([E_(v) for v in((.665,-.010,-.30),(.735,.020,-.12),(.725,.040,.03),(.665,.030,.06))],[(r*.010,r*.012),(r*.050,r*.016),(r*.046,r*.016),(r*.008,r*.01)],X,8))
        P['nink'].add(*tube([E_(v) for v in((.790,.018,-.14),(.790,.030,-.02),(.745,.030,.07),(.690,.022,.05))],[(r*.002,r*.004),(r*.011,r*.006),(r*.011,r*.006),(r*.002,r*.004)],X,6))
def chinink(P,G,r,J,k=1.):   # solid ink crescent under the jaw, as on the sheet
    z=A([-.60,-.68,-.78,-.88,-.95,-1.0]);x=np.interp(z,*J);d=A([.002,.010,.020,.030,.036,.038])*(.02+.98*k);y=A([-.10,-.16,-.22,-.28,-.32,-.34]);L=[]
    for i in range(6):n=nz(A([x[i],z[i]+.40]));L.append((A([x[i],y[i],z[i]])+A([n[0],0,n[1]])*(d[i]/2-.012),d[i]/2))
    R=[(q*A([-1,1,1]),w) for q,w in L];L=L+[(A([0,-.35,-1.0-.046/2+.010]),.023*(.02+.98*k))]+R[::-1]   # from the side the outline draws the jaw by itself: the crescent is tucked away inside the head
    IN=A([.55,.0,.62]) if k<.12 else 1.
    P['nink'].add(*tube([G['hc']+G['HM']@(q*r*IN) for q,_ in L],[(w*r,r*.02) for _,w in L],G['HM']@A([0,1.,0]),8))
def armhole(P,part,g,s,CM,r=.084):
    o=g['sh']+CM@A([s*.002,0,.004]);ad=nz(g['el']-g['sh']);ah=nz(CM@A([s*1.,0,.12])*1.3+ad*.55);sv=CM@A([0,1.,0]);P[part].add(*tube([o-ah*.075,o-ah*.040,o-ah*.012,o-ah*.004],[(.078,.064),(r,r*.95),(r,r),(r*.94,r*.94)],sv,18,False));return o,ah
def tallboot(P,G,g,c,h,lace=0):
    an=g['an'];u=nz(g['kn']-an);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);x=np.cross(f,uu);shoe2(P['boot'],P['boot2'],so,f,uu,fs,1.06)
    q=[an-u*.03,an+u*.05,an+u*(h-.045),an+u*(h-.010),an+u*h];kb=.88 if lace else .97;R_=tuple(kb*v for v in(.055,.056,.064,.069,.063));P['boot'].add(*tube(q,R_,ft,18,False));bt=Surf(q[:4],[(v,v) for v in R_[:4]],ft)
    strip(P,'boot2',bt,[(2.55,a) for a in np.linspace(-PI,PI,11)],.0125,.007,.001,3)
    if lace:
        for k in range(5):e=an+u*(.012+.027*k)+ft*(.0500+.0013*k);P['boot2'].add(*tube([e-x*.026-u*.008,e+ft*.004,e+x*.026+u*.006],[.0046]*3,u,6))
        strip(P,'boot2',bt,[(1.95,a) for a in np.linspace(-PI,PI,11)],.0095,.009,.001,3)
    else:
        for z in(.050,.100):ce=so+f*z*fs+uu*(.112-.42*(z-.05))*fs;P['boot2'].add(*tube([ce-x*.058-uu*.045,ce-x*.046-uu*.010,ce+uu*.010,ce+x*.046-uu*.010,ce+x*.058-uu*.045],[(.0075,.004)]*5,f,8,False))
    return an,u,ft

def fl(P,part,rows,cap=1,sel=None):   # faceted loft through rings (k points each). sel: which columns get faces
    n,k=len(rows),len(rows[0]);V=np.concatenate([np.asarray(r,float) for r in rows]);sel=range(k) if sel is None else sel
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in sel]
    if cap:F+=[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]
    P[part].add(V,F)
def sheet(P,part,grid,N,th):   # thick plate from a grid of points [rows][cols], N: outward normals (same shape or one vector)
    X=np.asarray(grid,float);n,k,_=X.shape;Y=X-np.asarray(N,float)*th;V=np.concatenate([X.reshape(-1,3),Y.reshape(-1,3)]);o=n*k;F=[]
    for i in range(n-1):
        for j in range(k-1):a=i*k+j;F+=[(a,a+1,a+k+1,a+k),(o+a,o+a+k,o+a+k+1,o+a+1)]
        a=i*k;F+=[(a,a+k,o+a+k,o+a),(a+k-1,o+a+k-1,o+a+2*k-1,a+2*k-1)]
    for j in range(k-1):F+=[(j,o+j,o+j+1,j+1),(o-k+j,o-k+j+1,2*o-k+j+1,2*o-k+j)]
    a,b,c=V[0],V[1],V[k];nn=np.cross(b-a,c-a);P[part].V.append(V)
    if not P[part].done:
        if nn@(N if np.ndim(N)==1 else np.asarray(N)[0,0])<0:F=[f[::-1] for f in F]
        P[part].F+=[tuple(q+P[part].n for q in f) for f in F]
    P[part].n+=len(V)
def bezl(q,n=14):q=[A(v,float) for v in q];u=np.linspace(0,1,n)[:,None];return (1-u)**3*q[0]+3*u*(1-u)**2*q[1]+3*u*u*(1-u)*q[2]+u**3*q[3]
def hairshell(P,part,G,r,lo,top,wide=1.03,puff=.12,back=.03,m=44,n=10):   # rounded mass of hair over the skull
    def at(f,b):l=lo(b);v=hsec(min(.55,l),b);k=(wide+puff*sin(min(f*2.2,PI/2)))*cos(f)**.60;k2=1.-.16*max(0.,-sin(b))**2*max(0.,1-f/.30);return A([v[0]*k,((v[1]-.03)*k+back)*k2,l+(top-l)*sin(f)])
    P[part].add((A([at(i/(n-1)*pi/2*.985,2*PI*j/m) for i in range(n) for j in range(m)])*r)@G['HM'].T+G['hc'],gridf(n,m));return at
def _front(q,R_,fw,CM,x,z,o):   # a point on the front of the chest: x sideways, z up from the ribs
    sf=Surf(q,R_,fw);t=max(.2,min(7.6,4.6+z*11));a=-PI/2-math.asin(max(-.95,min(.95,x/.15)));return sf.at(t,a,o)[0]
def flap(P,out,inn,X,th=.007):   # cloth from a grid [rows][cols]: outside and lining
    X=np.asarray(X,float);du=np.gradient(X,axis=1);dv=np.gradient(X,axis=0);N=np.cross(du,dv);N/=np.linalg.norm(N,axis=2)[...,None]+1e-9;n,k,_=X.shape;ix=lambda o,i,j:o*n*k+i*k+j
    for part,A_,B_,sg in((out,X+N*th*.5,X,1),(inn,X-N*th*.5,X,-1)):
        V=np.concatenate([A_.reshape(-1,3),B_.reshape(-1,3)]);F=[]
        for i in range(n-1):
            for j in range(k-1):F.append((ix(0,i,j),ix(0,i,j+1),ix(0,i+1,j+1),ix(0,i+1,j))[::sg])
            for a,b in((0,1),):
                F+=[(ix(0,i,0),ix(0,i+1,0),ix(1,i+1,0),ix(1,i,0))[::sg],(ix(0,i,k-1),ix(1,i,k-1),ix(1,i+1,k-1),ix(0,i+1,k-1))[::sg]]
        F+=[(ix(0,n-1,j),ix(0,n-1,j+1),ix(1,n-1,j+1),ix(1,n-1,j))[::sg] for j in range(k-1)]
        P[part].V.append(V)
        if not P[part].done:P[part].F+=[tuple(q+P[part].n for q in f) for f in F]
        P[part].n+=len(V)
# ================================================================ KOVA: street-boxer, compact
KO=dict(name='kova',hipz=.905,th=.420,sh=.407,torso=.490,neck=.068,nw=1.04,ua=.272,fa=.250,shx=.206,hx=.094,head=.142,hs=.92,fs=.96)
_kp='skin neck line nshade nink hair shine jack jack2 in zip slv slv2 rib str scuff tee tee2 pant pant2 shoe shoe2 sole lace wrap wrap2'.split()
KOM=dict(head='kface',**{k:'k'+k for k in _kp});KOM.update(nshade='kshade',nink='nink')
KOI=dict(nshade=0,nink=0,line=0,shine=0,jack2=0,zip=.4,slv2=0,str=0,tee2=0,pant2=0,shoe2=.5,sole=.65,lace=.3,wrap2=0,scuff=0,skin=.95,rib=.8);KOI['in']=0
KH=[]   # spiky crop: (4 curve points, width, facing). Front row stands up and leans to his left, sides kick out, back is layered down to the nape
for x0,x1,z,w,y in((-.50,-1.02,1.26,.25,-.20),(-.34,-.62,1.56,.27,-.22),(-.12,-.16,1.70,.29,-.20),(.12,.36,1.74,.28,-.22),(.32,.80,1.54,.27,-.20),(.50,1.12,1.20,.24,-.18)):KH.append((((x0,-.22,.66),(x0*1.2,-.34,1.12),(x0*.45+x1*.62,-.30,z*.90),(x1+.10,y+.02,z)),w,(0,-1,.25)))
for x0,x1,z,w in((-.55,-1.22,.98,.25),(-.30,-.66,1.48,.27),(-.05,.02,1.66,.28),(.22,.66,1.54,.27),(.52,1.26,.94,.25)):KH.append((((x0,.10,.70),(x0*1.4,.16,1.14),(x0*.6+x1*.62,.30,z*.92),(x1+.08,.42,z)),w,(0,-1,.35)))
for s_ in(-1,1):
    for q,w in((((.50,-.06,.66),(.86,-.10,.72),(1.06,-.06,.56),(1.34,-.02,.62)),.20),(((.50,.04,.50),(.90,.06,.50),(1.08,.12,.30),(1.32,.20,.24)),.20),(((.48,.20,.36),(.88,.28,.30),(1.02,.40,.06),(1.16,.52,-.08)),.19)):KH.append((tuple((s_*v[0],v[1],v[2]) for v in q),w,None))
for x,z,w in((-.72,1.02,.27),(-.26,1.24,.29),(.22,1.24,.29),(.70,1.00,.27)):KH.append((((x*.5,.30,.74),(x*.9,.60,1.04),(x*1.04,.90,z),(x*1.20,1.18,z+.04)),w,None))
for x,z,w in((-.80,.50,.25),(-.38,.58,.28),(.04,.60,.29),(.44,.56,.28),(.82,.48,.25)):KH.append((((x*.7,.42,.72),(x*1.0,.82,.74),(x*1.08,1.04,z+.08),(x*1.18,1.24,z-.04)),w,None))
for x,z,w in((-.66,.02,.24),(-.22,.04,.27),(.24,.04,.27),(.66,.02,.24)):KH.append((((x*.9,.46,.40),(x*1.04,.80,.34),(x*1.06,.96,z+.10),(x*1.12,1.08,z-.10)),w,None))
for x,w in((-.52,.20),(-.18,.21),(.18,.21),(.52,.20)):KH.append((((x*.9,.46,.10),(x*1.02,.74,.02),(x*.98,.78,-.24),(x*.94,.72,-.50)),w,None))
for s_ in(-1,1):KH.append((((s_*.46,-.26,.66),(s_*.78,-.38,.58),(s_*.79,-.42,.24),(s_*.70,-.42,-.20)),.105,None))
KB_=[(-.34,.80,-.56,.40,-.640,-.04,.150),(-.22,.86,-.38,.46,-.400,.00,.170),(-.06,.90,-.12,.46,-.150,-.10,.180),(.14,.90,.14,.44,.110,.02,.165),(.30,.86,.38,.44,.360,-.06,.170),(.38,.80,.56,.36,.620,-.02,.145)]   # brow-skimming bangs
KS_=[(-2.05,.34,.50,.032),(-1.92,.30,.52,.040),(-1.52,.32,.48,.032),(-1.40,.36,.46,.018),(-1.02,.32,.50,.034),(-.90,.36,.48,.020)]
def thumb(c,f,n,s,kind,left):   # the same thumb hand2 draws, as a line
    f=nz(f);n=nz(n-f*(n@f));x=np.cross(f,n)*(1 if left else -1);w=.0215*s
    o=c+x*.040*s-f*.012*s;tu=(1. if kind in('fist','relax') else 0.) if isinstance(kind,str) else min(1.,max(0.,(kind[0]-1.2)/2.6));tu=max(tu,rig.tuck(kind));tu=tu*tu*(3-2*tu)
    P0=[o,o+x*.035*s+f*.016*s+n*.012*s,o+x*.060*s+f*.042*s+n*.022*s,o+x*.072*s+f*.074*s+n*.03*s];P1=[o,o+x*.022*s+f*.03*s+n*.012*s,o+f*.056*s+n*.05*s-x*.006*s,o+f*.052*s+n*.066*s-x*.04*s];Q=[a*(1-tu)+b*tu+n*.022*s*4*tu*(1-tu)*(i>1) for i,(a,b) in enumerate(zip(P0,P1))]
    return A(Q),w
def fine(P_,R_,n=26):   # the same tube with many thin rings: where cloth meets skin the seam is a clean line, not teeth
    P_=A([A(v,float) for v in P_]);R_=A([(v,v) if np.isscalar(v) else v for v in R_],float);u=np.linspace(0,1,len(P_));w=np.linspace(0,1,n)
    def c(X):
        d=np.gradient(X,u,axis=0);i=np.minimum((w*(len(u)-1)).astype(int),len(u)-2);h=u[1]-u[0];t=((w-u[i])/h)[:,None];return X[i]*(2*t**3-3*t**2+1)+X[i+1]*(3*t**2-2*t**3)+d[i]*h*(t**3-2*t**2+t)+d[i+1]*h*(t**3-t**2)
    return [v for v in c(P_)],[tuple(v) for v in c(R_)]
def kova(ac,p,scf=0):   # scf 1: the grey graze on the right sleeve
    rig.ZW=JAWK;c=KO;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);ears(P,G,r,'line');fr_=p.get('front',1.);chinink(P,G,r,JAWK,fr_);chinshade(P,'nshade',G,c,1.10,.36);wv=p['wind'];wt=p['wt'];g_=p['grav'];flo=p.get('flo',0.)
    hcap(P,G,r,'hair',1.03,lambda b:(-.56 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.62,.56,.14,-.06,-.56])))
    hs_=hairshell(P,'hair',G,r,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.50,.46,.18,-.12]),1.14,1.02,.10)
    sag=lambda i:wv*(.060+.038*sin(i*2.1+wt)+.09*flo)
    for i,(q,w,fc) in enumerate(KH):flame(P,G,r,q,w,'hair',.50 if fc is None else .58,sag(i),None,fc,(.95,1.04,.80,.42,.18,.0))
    for i,(x0,z0,x1,z1,x2,z2,w) in enumerate(KB_):
        h_=lambda z,x,k:(lambda b:hsec(z,b)*A([k,k,1.]))(-PI/2+math.asin(max(-.97,min(.97,x/np.interp(z,*JAWK)))))
        q=(h_(z0,x0,1.02),h_(z0*.55+z1*.45+.10,x0*.4+x1*.6,1.25),h_(z1,x1,1.21),h_(z2,x2,1.075));flame(P,G,r,q,w,'hair',.24,sag(i+30)*.55,None,(x2*.7,-1,.1),(1.05,1.10,.88,.48,.22,.0))
    for b_,f0,f1,w in KS_:
        X=A([hs_(f0+(f1-f0)*u_,b_+.10*u_)*1.012 for u_ in np.linspace(0,1,7)]);X=(X*r)@G['HM'].T+G['hc'];rr=w*r*np.array([.05,.55,1.,.9,.6,.3,.02]);P['shine'].add(*tube(X,np.stack([rr,rr*.10],1),nz(X[3]-G['hc']),6))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.026]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2-s*a
    # ---- neck, collar bones
    fo=CM@A([0,-.012,0]);P['skin'].add(*tube(*fine([pt[4]+fo,pt[5]+fo,pt[6]+fo,ex+fo],[(.136,.084),(.146,.086),(.130,.068),(.076,.054)],24),fw,64,False))
    for s in(1,-1):
        a=G['ch']+CM@A([s*.042,-.006,.012]);b=G['L' if s>0 else 'R']['sh']+CM@A([-s*.030,.000,.016]);P['skin'].add(*tube(*fine([a,(a+b)/2+CM@A([0,.000,.004]),b],[(.040,.052),(.044,.060),(.040,.054)]),fw,44))
        a=G['ch']+CM@A([s*.018,-.068,-.012]);P['line'].add(*tube([a,a+CM@A([s*.048,-.004,.006]),a+CM@A([s*.098,.020,.012])],[(.0020,.003),(.0036,.003),(.0006,.001)],fw,6))
        a=G['ch']+CM@A([s*.034,-.060,.052]);P['line'].add(*tube([a,a+CM@A([-s*.006,-.008,-.026]),a+CM@A([-s*.018,-.010,-.050])],[(.0006,.001),(.0026,.003),(.0006,.001)],fw,6))
    # ---- charcoal crewneck tee, a hand longer than the jacket
    tp=[L(0,-.34),L(0,-.1),L(0,.4),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex+CM@A([0,-.004,-.030])];tr=A([(.152,.114),(.150,.111),(.141,.105),(.138,.103),(.138,.103),(.147,.111),(.159,.120),(.163,.116),(.128,.084),(.090,.066)]);P['tee'].add(*tube(tp,tr,fw,36,False));ts=Surf(tp,tr,fw)
    nk_=[ex+CM@A([cos(a)*.091,sin(a)*.070-.004,-.026-.026*max(0,-sin(a))]) for a in np.linspace(0,2*PI,29)];P['tee2'].add(*tube(nk_,[(.0095,.0075)]*29,CM@A([0,0,1.]),8))
    for s in(1,-1):strip(P,'tee2',ts,[(5.7,an(s,.08)),(5.35,an(s,.42)),(5.7,an(s,.80))],[.0006]*3+[.0036]*5+[.0008]*3,.002);strip(P,'tee2',ts,[(3.0,an(s,.46)),(2.1,an(s,.20))],[.0006,.003,.0046,.004,.002,.0006],.002);strip(P,'tee2',ts,[(1.0,an(s,.52)),(1.8,an(s,.16)),(2.0,an(s,.03))],[.0006]*3+[.0044]*5+[.0006]*3,.002)
    # ---- open cropped white bomber: charcoal ribs at hem, cuffs and collar
    JP=[L(1,-.10),L(1,.10),L(1,.44),pt[2],L(2,.9),L(3,.85),L(4,.8),L(5,.72),pt[6]+CM@A([0,0,.010]),ex+CM@A([0,0,-.006])];jr=A([(.166,.128),(.169,.131),(.184,.146),(.186,.148),(.189,.149),(.192,.150),(.190,.145),(.178,.130),(.148,.116),(.104,.096)]);op=A([.46,.46,.46,.47,.48,.50,.54,.66,.95,1.35])+.06*min(1.,float(np.linalg.norm(wv))*1.6)+.22*flo*A([1,1,.9,.7,.5,.3,.15,0,0,0])
    jf_=fine(JP[2:],jr[2:],34);of_=np.interp(np.linspace(0,1,34),np.linspace(0,1,len(op)-2),op[2:]);P['jack'].add(*shell(jf_[0],A(jf_[1]),-PI/2+of_-2*PI,-PI/2-of_,.014,fw,72));P['rib'].add(*shell(JP[:3],jr[:3]-A([[0,0],[0,0],[.007,.007]]),(-PI/2+op-2*PI)[:3],(-PI/2-op)[:3],.012,fw,40));P['in'].add(*shell(JP,jr-.0160,-PI/2+op-2*PI,-PI/2-op,.004,fw,40));sf=Surf(JP,jr,fw);o_=lambda t:float(np.interp(t,range(10),op))
    for a_ in np.linspace(o_(0)+.10,2*PI-o_(0)-.10,34):strip(P,'slv2',sf,[(.12,an(1,a_)),(1.80,an(1,a_))],.0014,.002,.0002,2)
    for s in(1,-1):
        strip(P,'zip',sf,[(t,an(s,o_(t)+.035)) for t in(.05,1.,2.,3.,4.,5.,6.,7.)],.0050,.006,.002,3)
        q=[sf.at(t,an(s,a),.0035)[0] for t,a in((2.9,.98),(3.8,1.14))];xx=nz(q[1]-q[0]);x_,n_=sf.at(3.35,an(s,1.06),.000);P['kpk' if 0 else 'jack2'].add(*tube([q[0],(q[0]+q[1])/2+n_*.001,q[1]],[(.0056,.003)]*3,n_,8));P['tee2'].add(*tube([q[0]*.9+q[1]*.1+n_*.003,q[0]*.1+q[1]*.9+n_*.003],[.0016,.0016],n_,6))   # welt pocket
        strip(P,'jack2',sf,[(2.6,an(s,1.7)),(4.4,an(s,1.62))],[.0006,.003,.0050,.0046,.003,.0006],.003,.001);strip(P,'jack2',sf,[(2.5,an(s,2.45)),(5.0,an(s,2.30))],[.0006,.003,.0050,.0046,.003,.0006],.003,.001);strip(P,'jack2',sf,[(4.6,an(s,.86)),(5.4,an(s,1.24))],[.0006,.003,.0052,.0046,.003,.0006],.003,.001)
        g=G['L' if s>0 else 'R'];a=G['ch']+CM@A([s*.056,.010,.010]);b=g['sh']+CM@A([-s*.008,.004,.026]);P['slv'].add(*tube(*fine([a,(a+b)/2+CM@A([0,.002,.006]),b],[(.034,.070),(.044,.082),(.056,.084)]),fw,48,False));P['slv'].add(*sphere(g['sh']+CM@A([-s*.004,.002,.004]),(.080,.088,.078),CM,22,40))
        for e_ in(-1,1):P['str'].add(*tube([a+CM@A([s*.010,.004+e_*.013,.0355]),(a+b)/2+CM@A([0,.002+e_*.013,.0510]),b+CM@A([0,e_*.013,.057])],[(.0050,.0025)]*3,CM@A([0,0,1.]),6))
    nc=21;a_=np.linspace(-2.30,2.30,nc);RC=[]   # ribbed stand collar, open at the throat
    for k,(z,rx,ry) in enumerate(((-.034,.116,.106),(.004,.113,.103),(.044,.107,.097),(.050,.099,.090))):RC.append([ex+CM@A([sin(a)*rx,cos(a)*ry+.010,z-.020*(abs(a)/2.3)**3*(k>0)]) for a in a_])
    RC=A(RC);sheet(P,'rib',RC,(RC-(ex+CM@A([0,.010,.004])))/(np.linalg.norm(RC-(ex+CM@A([0,.010,.004])),axis=2)[...,None]+1e-9),.013)
    G['collar']=ex;G['cM']=CM;G['cp']=lambda x,z,o=0.,q=[v.copy() for v in tp[:9]],R_=tr[:9].copy():_front(q,R_,fw,CM,x,z,o)
    # ---- slate joggers
    P['pant'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.052,.030,.0,-.030,-.062,-.090,-.104)],[(.140,.105),(.148,.111),(.156,.115),(.160,.117),(.142,.105),(.090,.074),(.02,.02)],fw,28,False));ws=Surf([pt[0]+hx@A([0,0,z]) for z in(.018,.052)],[(.152,.113),(.140,.105)],fw);strip(P,'pant2',ws,[(.1,a) for a in np.linspace(-PI,PI,17)],.0018,.002,.001,2)
    for s in(1,-1):
        a=pt[0]+hx@A([s*.012,-.117,.026]);sw=wv*.08;P['str'].add(*tube([a,a+hx@A([s*.008,-.010,-.022]),a+hx@A([s*.012,-.012,-.062])+sw*.5,a+hx@A([s*.014,-.010,-.098])+sw],[.0040]*4,fw,6))
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);H=g['h'];q=curve3(g['sh'],g['el'],H,17,.24);qa=lambda k:A([np.interp(k,range(17),q[:,e_]) for e_ in range(3)])
        P['skin'].add(*tube([qa(13),qa(14.5),H],[.040,.038,.034],fw,14))
        ks=[-.35,.9,2.6,4.6,6.6,8.0,9.6,11.6,13.2,13.9];sq=[g['sh']+CM@A([-s*.018,0,.006])]+[qa(k) for k in ks[1:]];sr=A([(.076,.082),(.082,.091),(.083,.090),(.077,.081),(.071,.074),(.069,.071),(.072,.073),(.068,.069),(.059,.060),(.048,.048)]);P['slv'].add(*tube(sq,sr,fw,22));ss=Surf(sq,sr,fw)
        P['rib'].add(*tube([qa(k) for k in(13.3,13.5,14.8,15.0)],[.046,.0500,.0465,.040],fw,18,False));OX=CM@A([s*1.,.10,.12]);oa=lambda i:math.atan2(OX@ss.U[int(i)],OX@ss.S[int(i)])
        for e_ in(-1,1):   # twin stripes along the outside of the arm
            T_=[];pa=None
            for t in(0,1,2,3,4,5,6,7,8,8.5):
                a=oa(min(9,t));a=a if pa is None else pa+((a-pa+PI)%(2*PI)-PI);pa=a;T_.append((t,a+e_*.155))
            strip(P,'str',ss,T_,.0052,.003,.0015,3)
        F_=[.0006,.002,.0036,.0042,.0036,.0022,.0016,.0012,.0010,.0008,.0006]
        for L_ in([(2.2,.3),(2.6,1.2),(2.3,2.2)],[(4.2,3.6),(3.8,4.6),(4.3,5.6)],[(5.2,.6),(4.8,1.7),(5.3,2.7)],[(7.0,2.4),(7.4,3.6),(7.1,4.6)],[(7.6,-.4),(7.9,.7),(7.6,1.8)]):strip(P,'slv2',ss,L_,F_,.002)
        if Ls=='R' and scf:
            o1=oa(2)
            for t0,a0,t1,a1,w in((.5,.10,4.1,.62,.044),(1.0,1.05,3.6,1.50,.028),(1.6,-.45,4.4,.05,.026),(.2,.70,1.7,1.10,.022)):strip(P,'scuff',ss,[(t0,o1+a0),((t0+t1)/2,o1+(a0+a1)/2+.10),(t1,o1+a1)],w*A([.10,.55,.70,1.,.82,.95,.70,.74,.45,.38,.05]),.003,.0045,5)
        G[Ls]['cuff']=H-d*.06;fn,nn,fo=fistaxis(g['f'],g['n'],p['k'+Ls]);hs=c['hs'];hc=H+fn*.030+fo;hand2(P['skin'],P['skin'],hc,fn,nn,hs,p['k'+Ls],Ls=='L','K'+Ls,1.05);G[Ls]['palm']=H+fo+fn*.042+nn*.036;G[Ls]['knuck']=H+fn*.080
        if Ls=='L':   # lime wrap: this hand and thumb only
            x_=np.cross(fn,nn);W_=[hc-fn*.062*hs,hc-fn*.050*hs,hc-fn*.026*hs,hc,hc+fn*.026*hs,hc+fn*.040*hs,hc+fn*.044*hs];Wr=[(.040,.036),(.045,.037),(.055,.0375),(.0605,.0385),(.0600,.0365),(.0575,.0340),(.052,.029)];W_=[w_-fo*k_ for w_,k_ in zip(W_,(1.,.85,.60,.30,.1,0,0))];Wr=[(b*hs*m_,a*hs*(1+(m_-1)*.4)) for (a,b),m_ in zip(Wr,(1.12,1.18,1.22,1.14,1.05,1.,1.))];P['wrap'].add(*tube(W_,Wr,x_,20,False));Ws=Surf(W_,A(Wr)*1.02,x_)
            for t,k in((.7,.5),(1.7,-.6),(2.5,.6),(3.4,-.7),(4.3,.4)):strip(P,'wrap2',Ws,[(t+k*sin(a)*.5,a) for a in np.linspace(-PI,PI,13)],.0015,.0014,.0002,2)
            Q,w=thumb(hc,fn,nn,hs,p['kL'],True);T=Surf(curve3(Q[1],Q[2],Q[3],9,.2),[(w*1.30,)*2]*9,nn);P['wrap'].add(*tube(np.concatenate([[Q[0]*.45+Q[1]*.55],T.C[0:6]]),[w*1.30]+[w*1.33]*4+[w*1.32,w*1.28],nn,14,False));P['wrap'].add(*sphere(T.C[0],(w*1.33,)*3,np.eye(3),8,14))
            for t in(.6,2.0,3.4,4.6):strip(P,'wrap2',Surf(T.C,T.r*1.045,nn),[(t,-PI),(t+.35,-PI/2),(t+.7,0),(t+.35,PI/2),(t,PI)],.0012,.0012,.0002,4)
            G[Ls]['tape']=hc
        an_=g['an'];u=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);ft=nz(ft-u*(ft@u)+f*.35);x=nz(np.cross(f,uu))
        P['skin'].add(*tube([an_+u*.03,an_+u*.10,an_+u*.17],[.044,.041,.044],ft,14))
        pp=curve3(g['hj'],g['kn'],an_+u*.110,15,.26);pr=np.interp(np.linspace(0,1,15),[0,.18,.42,.58,.76,.90,1],[.090,.098,.086,.080,.086,.076,.056]);P['pant'].add(*tube(pp,np.stack([pr,pr*1.02],1),ft,24));ps=Surf(pp,np.stack([pr,pr*1.02],1),ft)
        e=an_+u*.112;P['pant'].add(*tube([e-u*.034,e-u*.030,e+u*.008,e+u*.014],[.047,.0535,.0545,.049],ft,18,False));cs=Surf([e-u*.030,e+u*.008],[(.0535,)*2,(.0545,)*2],ft)
        for a in np.linspace(-PI,PI,17)[:-1]:strip(P,'pant2',cs,[(.05,a),(.95,a)],.0010,.002,.0003,1)
        OX=G['RT']@A([s*1.,.05,0]);pa=None;T_=[]
        for t in range(0,14):
            a=math.atan2(OX@ps.U[t],OX@ps.S[t]);a=a if pa is None else pa+((a-pa+PI)%(2*PI)-PI);pa=a;T_.append((t+.1*(t==0),a))
        strip(P,'str',ps,T_[1:],.0058,.003,.0012,2)
        for a,t0 in((-.5,12.0),(.6,12.6),(2.2,12.2),(-1.2,11.2)):strip(P,'pant2',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0036]*4+[.0006]*4,.002)
        for a,t0 in((-.5,2.2),(.6,3.0),(.1,6.4),(-.9,7.2)):strip(P,'pant2',ps,[(t0,PI/2+a),(t0+1.4,PI/2+a+.35)],[.0006,.0036,.0050,.0040,.0020,.0006],.002)
        # high-tops: white sole, white toe cap, white laces
        shoe2(P['shoe'],P['sole'],so,f,uu,fs*1.03,1.04);bq=[an_-u*.035,an_+u*.02,an_+u*.058,an_+u*.066];P['shoe'].add(*tube(bq,[.050,.0525,.055,.049],ft,18,False));P['sole'].add(*sphere(so+f*.146*fs+uu*.036*fs,(.050*fs,.046*fs,.043*fs),np.stack([x,f,uu],1),8,14))
        for k in range(5):
            if k<4:e=so+f*(.100-.026*k)*fs+uu*(.088+.018*k)*fs;w_=.024+.002*k;up=nz(uu+f*.5)
            else:e=an_+u*.030+ft*.054;w_=.026;up=ft
            for sg in(1,-1):P['lace'].add(*tube([e-x*w_-u*.008*sg-up*.010,e-x*w_*.5-u*.004*sg+up*.002,e+up*.0050,e+x*w_*.5+u*.004*sg+up*.002,e+x*w_+u*.008*sg-up*.010],[.0030,.0040,.0042,.0040,.0030],up,6))
    return G,ac.end()
# ================================================================ VANE: shadow striker, angular
VA=dict(name='vane',hipz=1.040,th=.488,sh=.470,torso=.520,neck=.084,nw=.88,ua=.298,fa=.274,shx=.196,hx=.090,head=.133,hs=.94,fs=1.00)
_vp='skin neck line nshade nink hair hair2 shine coat coat2 lin trim pan turt scarf scarf2 pant pant2 belt buck boot boot2 lant glass crack'.split()
VAM=dict(head='vface',**{k:'v'+k for k in _vp});VAM.update(nshade='vshade',nink='nink')
VAI=dict(nshade=0,nink=0,line=0,shine=0,hair2=0,coat2=0,lin=.6,trim=.45,pan=.6,scarf2=0,pant2=0,buck=.5,boot2=.5,lant=.8,glass=.4,crack=0,coat=.95)
VT=[]   # tapered sheets of hair from a slightly off-centre parting, swept back at the temples, ending on the shoulders
for s_ in(1,-1):
    VT+=[(((s_*.03,-.44,1.02),(s_*.36,-.94,.98),(s_*.64,-.80,.42),(s_*.70,-.66,-.10+.05*s_)),.150,(s_*.5,-1,.1)),(((s_*.05,-.42,1.05),(s_*.58,-.84,1.06),(s_*.92,-.60,.44),(s_*.94,-.42,-.30)),.190,(s_*.8,-1,.1)),
         (((s_*.06,-.26,1.08),(s_*.78,-.46,1.10),(s_*1.06,-.24,.40),(s_*1.04,-.10,-.50)),.225,None),(((s_*.08,-.04,1.10),(s_*.88,-.08,1.10),(s_*1.10,.10,.30),(s_*1.06,.20,-.78)),.240,None),
         (((s_*.08,.16,1.08),(s_*.86,.34,1.02),(s_*1.00,.52,.20),(s_*.98,.52,-.96)),.245,None),(((s_*.06,.34,1.02),(s_*.60,.76,.92),(s_*.66,.92,.10),(s_*.66,.82,-1.08)),.250,None),
         (((s_*.10,-.14,1.04),(s_*.94,-.20,.86),(s_*1.06,-.06,.06),(s_*1.26,.02,-.36)),.150,None),(((s_*.10,.24,1.02),(s_*.90,.44,.80),(s_*1.04,.52,-.10),(s_*1.22,.62,-.78)),.165,None)]
VT+=[(((x*.4,.42,.98),(x*.9,.96,.80),(x*1.0,1.04,.0),(x*1.12,1.04,-1.02-.14*(i%2))),.215,None) for i,x in enumerate((-.42,-.10,.22,.46))]
VT+=[(((.10,-.46,1.02),(-.06,-1.00,.92),(-.20,-.92,.40),(-.26,-.80,.02)),.120,(-.2,-1,.1)),(((-.06,-.46,1.04),(-.34,-.98,.98),(-.52,-.86,.42),(-.48,-.76,-.02)),.130,(-.4,-1,.1)),(((.12,-.46,1.04),(.32,-.98,.96),(.40,-.88,.44),(.34,-.80,.12)),.115,(.3,-1,.1)),
     (((.0,-.10,1.10),(-.44,-.16,1.30),(-.88,-.06,1.00),(-1.08,.02,.50)),.185,None),(((.04,.10,1.10),(.50,.10,1.30),(.92,.18,.98),(1.10,.26,.44)),.185,None),(((.0,.30,1.06),(-.24,.62,1.26),(-.44,.96,.86),(-.56,1.14,.34)),.180,None),(((.10,.34,1.04),(.38,.66,1.20),(.58,.94,.80),(.76,1.10,.26)),.180,None)]
VT=[(tuple(tuple(v+(.06*math.sin(i*5.1+j) if n_==3 else 0)*(1 if j<2 else .8) for j,v in enumerate(c)) for n_,c in enumerate(q)),w,f_) for i,(q,w,f_) in enumerate(VT)]
VS_=[(-2.10,.40,.62,.040),(-1.96,.36,.64,.026),(-1.16,.38,.62,.040),(-1.02,.36,.66,.026),(-.60,.34,.60,.030)]
def coattail(P,bs,G,p,Lf,Lb,n0=.30):   # split tails of the coat: two cloth sheets that hang from the belt, are carried by wind and never cut the legs
    hx=G['HMx'];RT=G['RT'];wv=p['wind'];wt=p['wt'];g_=p['grav'];flo=p.get('flo',0.);an=lambda s,a:-PI/2-s*a;R=[]
    for s in(1,-1):
        A_=np.linspace(n0,PI+.10,11);nr=14;X=np.zeros((nr,11,3))
        for j,a in enumerate(A_):
            x0,n_=bs.at(1.0,an(s,a),.004);u=j/10;Ln=Lf+(Lb-Lf)*u**.8;d0=nz(n_*(.20-.06*u)+hx@A([0,0,-1.]));st=Ln/(nr-1);q=x0;gl=nz(g_+hx@A([s*sin(a)*.24,-cos(a)*.24,0])*(1-.30*flo));X[0,j]=x0+n_*(.003 if s>0 else 0)
            for i in range(1,nr):
                v=i/(nr-1);m=min(1.,v*1.7);w_=wv*3.0*(1+.25*sin(wt*.7+a*2.));d=nz(d0*(1-m)+(gl+w_)*m+nz(np.cross(n_,hx@A([0,0,1.])))*sin(wt*.75-v*3.4+a*1.9)*(.08+.16*flo)*v+n_*sin(wt*.62-v*4.2+a*2.6+s)*(.11+.16*flo)*v+d0*.12);q=q+d*st;X[i,j]=q
        O_=np.stack([bs.at(1.,an(s,a),.0)[1] for a in A_]);O_=O_+(hx@A([s*.35,0,0]))[None];O_/=np.linalg.norm(O_,axis=1)[:,None]
        def push(X,rw=None):
            rw=np.arange(len(X)) if rw is None else rw
            for Ls in'LR':
                g=G[Ls]
                for a0,b0,rd,*ot in((g['hj'],g['kn'],.150),(g['kn'],g['an']*1.1-g['kn']*.1,.132))+(tuple(p.get('legs2',())) if Ls=='R' else ()):v=b0-a0;t=np.clip(((X-a0)@v)/(v@v),0,1);E=X-(a0+t[...,None]*v);r_=rd*(1.-.10*t)*np.interp(rw,[0,1,4],[.0,.72,1.])[:,None];al=(E*O_[None]).sum(2);pe=np.linalg.norm(E-al[...,None]*O_[None],axis=2);nd=np.sqrt(np.maximum(0,r_*r_-pe*pe));w=np.clip(nd-al,0,.13 if ot else .42)*(pe<r_)*(al>(-.10 if ot else -.40));X=X+O_[None]*w[...,None]
            return X
        X=push(X)
        for _ in range(4):Y_=X.copy();Y_[1:]=X[1:]*.5+.25*(np.concatenate([X[1:,:1],X[1:,:-1]],1)+np.concatenate([X[1:,1:],X[1:,-1:]],1));Y_[1:-1]=Y_[1:-1]*.7+.15*(X[:-2]+X[2:]);X=push(Y_)
        from scipy.interpolate import CubicSpline as CS_   # finer cloth, then one last look at the legs: they never show through it
        X=CS_(np.arange(11),X,axis=1)(np.linspace(0,10,25));O_=CS_(np.arange(11),O_,axis=0)(np.linspace(0,10,25));O_/=np.linalg.norm(O_,axis=1)[:,None];X=CS_(np.arange(nr),X,axis=0)(np.linspace(0,nr-1,24));rw_=np.linspace(0,nr-1,24);X=push(X,rw_)
        flap(P,'coat','lin',X[:,::-1] if s>0 else X,.010);N=nz(np.cross(X[1,1]-X[1,0],X[2,0]-X[1,0]))*(-s)
        for E_ in(X[:,0],X[:,-1],X[-1]):P['trim'].add(*tube(E_,[.0055]*len(E_),hx@A([0,1.,0]),6))
        R.append(X)
    return R
def vane(ac,p,lan=1):   # lan 1: the lantern hangs on the right hip. 0: it has snapped off
    rig.ZW=JAWV;c=VA;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);ears(P,G,r,'line');fr_=p.get('front',1.);chinink(P,G,r,JAWV,fr_);wv=p['wind'];wt=p['wt'];g_=p['grav'];HM=G['HM'];flo=p.get('flo',0.)
    hcap(P,G,r,'hair',1.03,lambda b:(-.50 if sin(b)>.25 else np.interp(sin(b),[-1,-.46,-.32,.05,.25],[.80,.64,.10,-.10,-.50])));hs_=hairshell(P,'hair',G,r,lambda b:np.interp(sin(b),[-1,-.6,-.1,.3,1],[.80,.62,.34,.10,-.30]),1.27,1.04,.13,.05)
    sag=lambda i,q:(wv*(.10+.045*sin(i*2.1+wt)+.16*flo)+HM@A([0,0,0]))*(1.+.9*max(0.,-q[3][2]))
    for i,(q,w,fc) in enumerate(VT):
        s0=1 if q[3][0]>0 else -1;flame(P,G,r,q,w,'hair',.36 if fc is None else .24,sag(i,q),None,fc,(.80,1.06,1.06,.74,.38,.0))
    H_=lambda v:G['hc']+HM@(A(v,float)*r)
    for i,(q,w,fc) in enumerate(VT[:6]+VT[8:14]):   # strand lines
        B=bezl([H_(v) for v in q],12)+np.linspace(0,1,12)[:,None]**2*sag(i if i<6 else i+2,q);o=nz(B[5]-G['hc']);C=B[2:-2]+o*w*r*(.38 if fc is None else .26);P['hair2'].add(*tube(C,[.0004,.0014,.0018,.0018,.0016,.0012,.0008,.0003],o,6))
    for b_,f0,f1,w in VS_:
        X=A([hs_(f0+(f1-f0)*u_,b_+.06*u_)*1.10 for u_ in np.linspace(0,1,7)]);X=(X*r)@HM.T+G['hc'];rr=w*r*np.array([.05,.55,1.,.9,.6,.3,.02]);P['shine'].add(*tube(X,np.stack([rr,rr*.10],1),nz(X[3]-G['hc']),6))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.005,.030]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2-s*a
    # ---- graphite turtleneck
    tp=[L(0,-.10),L(0,.5),L(2,0),L(3,0),pt[4],pt[5],pt[6],ex,G['nk']+CM@A([0,.008,.004]),G['nk']+CM@A([0,.008,.020])];tr=A([(.132,.100),(.126,.096),(.122,.094),(.130,.099),(.142,.108),(.150,.108),(.130,.088),(.078,.070),(.064,.063),(.060,.060)]);P['turt'].add(*tube(tp,tr,fw,30,False))
    # ---- long coat: fitted, open lapels, slate panels
    yoke(P,'coat',G,CM,.086);[P['coat'].add(*sphere(G[q_]['sh']+CM@A([(-.006 if q_=='L' else .006),.002,.004]),(.078,.080,.074),CM,10,18)) for q_ in 'LR'];CPb=[L(0,-.10),L(0,.5),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6]+CM@A([0,0,.006]),ex+CM@A([0,0,-.004])];cr=A([(.156,.122),(.146,.113),(.140,.108),(.146,.112),(.158,.122),(.172,.132),(.178,.132),(.150,.108),(.096,.084)]);op=A([.26,.20,.16,.16,.20,.28,.40,.52,.70])+.10*flo;opL=op+A([.02,.06,.12,.20,.26,.28,.20,.10,0]);opR=op-A([.02,.06,.14,.24,.26,.20,.10,.0,0])   # the right side crosses over, the left lies open
    P['coat'].add(*shell(CPb,cr,-PI/2+opL-2*PI,-PI/2-opR,.013,fw,48));P['lin'].add(*shell(CPb,cr-.0150,-PI/2+opL-2*PI,-PI/2-opR,.004,fw,48));sf=Surf(CPb,cr,fw)
    for s in(1,-1):
        o_=(lambda t,q=(opL if s>0 else opR):float(np.interp(t,range(9),q)));strip(P,'trim',sf,[(t,an(s,o_(t)+.03)) for t in(.05,1.,2.,3.,4.)],.0050,.005,.002,4)
        panel(P,'coat',sf,[(3.4,*sorted((an(s,o_(3.4)+.02),an(s,o_(3.4)+.12)))),(4.3,*sorted((an(s,o_(4.3)-.02),an(s,.66)))),(5.0,*sorted((an(s,o_(5)),an(s,.92)))),(5.35,*sorted((an(s,o_(5.35)),an(s,.80)))),(6.6,*sorted((an(s,o_(6.6)),an(s,.66))))],.018,.012,'trim',.0045,9,3,fw)
        strip(P,'coat2',sf,[(1.2,an(s,.95)),(2.6,an(s,.98)),(4.4,an(s,1.12))],[.0006]*3+[.0026]*5+[.0006]*3,.002);strip(P,'coat2',sf,[(1.0,an(s,1.95)),(2.6,an(s,2.0)),(4.6,an(s,2.15))],[.0006]*3+[.0022]*5+[.0006]*3,.002)
        strip(P,'coat2',sf,[(3.6,an(s,.50)),(3.1,an(s,.86))],[.0006,.003,.0052,.0046,.003,.0006],.003,.001);strip(P,'coat2',sf,[(2.2,an(s,.40)),(2.7,an(s,.78))],[.0006,.003,.0046,.004,.003,.0006],.003,.001)
        strip(P,'trim',sf,[(6.0,an(s,1.30)),(6.0,an(s,2.1)),(6.0,an(s,PI))],.0022,.003,.001,5)
    for t_ in(2.2,3.3):x_,n_=sf.at(t_,an(-1,.10),.004);P['buck'].add(*sphere(x_,(.0080,)*3,CM,6,8))
    x_,n_=sf.at(4.25,an(1,.50),.032);plate(P,'buck',x_,np.cross(CM@A([0,0,1.]),n_),CM@A([0,0,1.]),[(-.009,.013),(.009,.013),(.007,-.006),(0,-.015),(-.007,-.006)],.006)
    # ---- scarf: three loose rolls and two ends
    for k,(z,rx,ry,t1,t2,tl,tw,ph) in enumerate(((-.022,.128,.112,.038,.034,.16,.10,.3),(.022,.112,.100,.036,.032,-.10,-.12,1.7),(.056,.098,.092,.031,.028,.08,.06,2.9))):
        a=np.linspace(0,2*PI,33);C=A([ex+CM@A([cos(q)*rx,sin(q)*ry+.004-.018*(sin(q)<0)*(-sin(q)),z+.030*sin(q)*(1 if k<2 else .7)+tl*.12*cos(q)-.030*(k==0)*max(0,-sin(q))**2]) for q in a]);rr=A([(t1*(1+.12*sin(q*3+ph)),t2*(1+.10*sin(q*2+ph))) for q in a]);rr[-1]=rr[0];P['scarf'].add(*tube(C,rr,CM@A([0,0,1.]),14,False))
        for e_ in(-.7,.5):   # folds
            i0=[int(v) for v in np.linspace(17,31,9)] if e_<0 else [int(v) for v in np.linspace(16,29,9)];Q=[C[i]+nz(C[i]-ex-CM@A([0,0,z]))*rr[i][1]*.92*cos(e_)+CM@A([0,0,1.])*rr[i][0]*.92*sin(e_+.25*sin(i*.5+ph)) for i in i0];P['scarf2'].add(*tube(Q,[.0004,.0020,.0030,.0034,.0030,.0026,.0020,.0012,.0003],CM@A([0,0,1.]),6))
    b=ex+CM@A([.072,-.118,-.034]);dn=nz(g_+CM@A([.02,-.10,0]));T_=[b,b+dn*.05+CM@A([0,-.016,0]),b+dn*.12+wv*.10,b+dn*.19+wv*.30,b+dn*.27+wv*.62];sw=sin(wt*.8)*.012;T_=A(T_);T_[2:]+=CM@A([sw,0,0]);ribbon(P,'scarf',T_,A([.030,.040,.046,.048,.050]),np.repeat((CM@A([1.,.15,0]))[None],5,0),.007);P['scarf2'].add(*tube(T_[:4]+fw*-.013+CM@A([.012,0,0]),[.0004,.0022,.0026,.0004],fw,6))
    rig.tail(P,'scarf',ex+CM@A([.070,.104,-.010]),CM@A([.25,.8,-.5]),wv*1.2+g_*.10,wt,.46+.20*min(1.,float(np.linalg.norm(wv))*2.),.050,18,.55,.4,.9,3)
    G['collar']=ex;G['cM']=CM;G['cp']=lambda x,z,o=0.,q=[v.copy() for v in tp[:8]],R_=tr[:8].copy():_front(q,R_,fw,CM,x,z,o)
    # ---- hips, belt, tails, lantern
    P['pant'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.060,.02,-.03,-.070,-.096,-.110)],[(.124,.095),(.130,.100),(.130,.100),(.112,.088),(.076,.062),(.02,.02)],fw,26,False))
    bz=[L(0,.20),L(0,.62),L(0,.90),L(0,.96)];br=[(.150,.117),(.1475,.115),(.146,.113),(.136,.104)];bs=Surf(bz,br,hx@A([0,1.,0]));P['belt'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(-.004,.0,.034,.038)],[(.134,.103),(.142,.110),(.138,.107),(.130,.100)],fw,28,False));e=pt[0]+hx@A([.012,-.112,.017]);plate(P,'buck',e,hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.030,-.021),(.030,-.021),(.030,.021),(-.030,.021)],.010)
    G['tails']=coattail(P,bs,G,p,.72,.76)
    up=-nz(g_);fx_=nz(hx@A([0,-1.,0])-up*(up@(hx@A([0,-1.,0]))));sx=np.cross(up,fx_);hk=pt[0]+hx@A([-.082,-.110,.004]);G['hook']=hk
    P['buck'].add(*tube([hk+sx*.010-fx_*.0,hk+fx_*.006+up*.006,hk-sx*.010],[.0040]*3,up,6))
    if lan:lc=hk+fx_*.036+up*-.125;lantern(P,lc,np.stack([sx,-fx_,up],1)*1.28);G['lantern']=lc;P['buck'].add(*tube([hk,(hk+lc+up*.080)/2+fx_*.004,lc+up*.080],[.0034]*3,sx,6))
    # ---- arms and legs
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;q=curve3(g['sh'],g['el'],g['h'],15,.26);sr=np.interp(np.linspace(0,1,15),[0,.12,.38,.55,.75,.93,1],[.070,.074,.062,.057,.056,.050,.046]);d=nz(g['h']-g['el']);P['coat'].add(*tube(q[:14],sr[:14],fw,22,False));ss=Surf(q,np.stack([sr,sr],1),fw);P['skin'].add(*tube([q[12],q[13],g['h']],[.034,.033,.031],fw,14))
        for t0,b0 in((3.0,.4),(6.2,.4),(7.4,2.6),(6.8,-1.6),(9.5,1.0)):strip(P,'coat2',ss,[(t0,b0),(t0+.7,b0+.5),(t0+1.2,b0+1.1)],[.0006]*3+[.0036]*4+[.0006]*4,.002)
        OX=CM@A([s*1.,-.2,0]);oa=lambda i:math.atan2(OX@ss.U[i],OX@ss.S[i])
        x_,n_=ss.at(4.0,oa(4),-.002);ad=nz(g['el']-g['sh']);plate(P,'pan',x_,np.cross(-ad,n_),-ad,[(-.030,-.040),(.030,-.040),(.036,.030),(0,.046),(-.036,.030)],.010,7.,'trim',.0034)
        ou=nz(-g['n']+d*(g['n']@d));x_=g['h']-d*.130+ou*.050;plate(P,'pan',x_,np.cross(-d,ou),-d,[(-.026,-.060),(.026,-.060),(.034,.050),(0,.072),(-.034,.050)],.010,8.,'trim',.0034)
        P['coat'].add(*tube([g['h']-d*z for z in(.072,.066,.030,.024)],[.052,.0590,.0560,.047],fw,18,False));P['trim'].add(*tube([g['h']-d*.030,g['h']-d*.024],[.0572,.0560],fw,18,False))
        fn,nn,fo=fistaxis(g['f'],g['n'],p['k'+Ls]);hand2(P['skin'],P['skin'],g['h']+fn*.030+fo,fn,nn,c['hs']*.96,p['k'+Ls],Ls=='L','V'+Ls,1.05);g['palm']=g['h']+fo+fn*.042+nn*.036;g['knuck']=g['h']+fn*.082;g['cuff']=g['h']-d*.05
        an_=g['an'];u=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);ft=nz(ft-u*(ft@u)+f*.35);x=nz(np.cross(f,uu));shoe2(P['boot'],P['boot2'],so,f,uu,fs*1.04,1.16)
        bh=.205;bq=[an_-u*.03,an_+u*.05,an_+u*(bh-.050),an_+u*(bh-.010),an_+u*bh];bR=(.056,.056,.064,.068,.060);P['boot'].add(*tube(bq,bR,ft,18,False));bt=Surf(bq[:4],[(v,v) for v in bR[:4]],ft);strip(P,'boot2',bt,[(2.6,a) for a in np.linspace(-PI,PI,11)],.0100,.006,.001,3)
        for k in range(6):
            if k<2:e=so+f*(.105-.030*k)*fs+uu*(.112+.020*k)*fs;up_=nz(uu+f*.5)
            else:e=an_+u*(.010+.028*(k-2))+ft*(.0575+.0018*(k-2));up_=ft
            P['boot2'].add(*tube([e-x*.026-up_*.008,e+up_*.004,e+x*.026-up_*.008],[.0042]*3,u,6))
        for k in range(5):y=.110-.050*k;ce=so+f*y*fs+uu*.012;P['boot2'].add(*tube([ce-x*.056,ce-x*.052-uu*.010,ce+x*.052-uu*.010,ce+x*.056],[.0070]*4,f,5))   # heavy lugs
        pp=curve3(g['hj'],g['kn'],an_+u*(bh-.02),15,.26);pr=np.interp(np.linspace(0,1,15),[0,.2,.5,.72,.88,.96,1],[.066,.080,.074,.076,.080,.074,.064]);P['pant'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft)
        for a,t0 in((-.5,12.4),(.6,12.8),(2.2,12.4),(.1,6.2),(-.8,3.2)):strip(P,'pant2',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0036]*4+[.0006]*4,.002)
        kn_f=nz(g['kn']-(g['hj']+an_)/2+ft*.10);td=nz(nz(pp[5]-pp[9])-kn_f*(nz(pp[5]-pp[9])@kn_f));plate(P,'pan',g['kn']+kn_f*.052,np.cross(td,kn_f),td,[(-.028,-.050),(.028,-.050),(.040,-.010),(.032,.044),(-.032,.044),(-.040,-.010)],.018,7.,'trim',.0036,2.5,.004)
        if s<0:[strip(P,'belt',ps,[(t_,a) for a in np.linspace(-PI,PI,11)],.0100,.005,.001,3) for t_ in(4.3,5.5)]
    return G,ac.end()
def lantern(P,o,M,cracked=1):   # steel prism lantern: six sides, pointed foot, cracked glass. M: its own axes, always level while it hangs
    row=lambda z,R_,k=6:[o+M@A([cos(PI/6+i*2*PI/k)*R_,sin(PI/6+i*2*PI/k)*R_,z]) for i in range(k)]
    fl(P,'glass',[row(-.030,.026),row(.030,.026)]);fl(P,'lant',[row(-.072,.004),row(-.034,.032),row(-.026,.032)]);fl(P,'lant',[row(.026,.032),row(.034,.032),row(.050,.016),row(.058,.013)]);P['lant'].add(*ring(o+M@A([0,0,.064]),.010,.0030,M@RX(PI/2),12,6))
    for a,b in zip(row(-.030,.0285),row(.030,.0285)):P['lant'].add(*tube([a,b],[.0034]*2,M@A([0,1.,0]),6))
    if cracked:
        for z in((-.024,.004,-.002,.026),):
            for k in(3,4):a0,a1=row(0,.0262)[k],row(0,.0262)[(k+1)%6];q=lambda u,z:a0+(a1-a0)*u+M@A([0,0,z])+nz((a0+a1)/2-o)*.0012;P['crack'].add(*tube([q(.15,.026),q(.45,.010),q(.35,-.002),q(.80,-.026)],[.0006,.0018,.0018,.0006],M@A([0,0,1.]),5));P['crack'].add(*tube([q(.42,.004),q(.85,.014)],[.0014,.0004],M@A([0,0,1.]),5))
KOVA={d:Fig(KO,KOM,kova,KOI,(),0,scf=d) for d in(0,1)}
VANE={d:Fig(VA,VAM,vane,VAI,('buck','lant','glass','pan'),1,lan=d) for d in(1,0)}
for n_ in list(MN):   # the cast keeps its exact palette through the haze
    if n_!='ink':MT[MN[n_]][12]=.10
