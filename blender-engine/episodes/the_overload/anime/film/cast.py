# BRANT and KRAG, built to the user's two sheets. Pure numpy: pose in, meshes out.
# A character faces -Y, +X is its own left.
import numpy as np,math
import rig
from rig import tube,shell,sphere,curve3,Surf,strip,plate,collar,hsec,headparts,blade,hcap,yoke,shoe2,hand2,chinshade,body,gridf,nz,RX,RY,RZ,A,soots,scoop,ribbon,bareArm,panel
from geo import Mesh,mat,tris,join,Build,MN,MT
from math import sin,cos,pi
PI=pi;DOWN=A([0,0,-1.])
rig.D0.update(grav=DOWN.copy())
# ---------------------------------------------------------------- palette from the brief and the sheets
BS,BSS='#F6C79C','#D2935F'
mat('bface',BS,BSS,soft=.55,tex=1,recv=0,rim=.25);mat('bskin',BS,BSS,soft=.10,recv=.05,rim=.5);mat('bneck',BS,BSS,soft=.1,recv=0,rim=.2);mat('bline','#b87a4c','#a0683c',soft=1,recv=0,rim=0);mat('nink','#0D0D12','#0D0D12',soft=1,recv=0,rim=0);mat('bshade',BSS,BSS,soft=1,recv=0,rim=0)
mat('bhair','#F3C64F','#C98B2C',soft=.10,rim=.25);mat('bhair2','#B97A24','#9c641b',soft=.1,rim=0);mat('bshine','#FCE795','#F3C64F',soft=.3,rim=0);mat('bfade','#4b3a30','#33271f',rim=.25)
mat('btank','#FFFFFF','#c3c8dc',rim=.0);mat('btank2','#b9bfd6','#a2a8c2',rim=0);mat('bjack','#FBFBFD','#bfc5da',rim=0);mat('bjin','#b51f28','#7d141c',rim=0);mat('bred','#DC2626','#961a20',rim=.2);mat('bred2','#a11b22','#7d141c',rim=0);mat('bgold','#FACC15','#c48a12',rim=.2);mat('bgold2','#c48a12','#9a6a0c',rim=0)
mat('bbelt','#4a3023','#2f1d15',rim=.3);mat('bbuck','#d9dee8','#8f98aa',rim=.3);mat('bpant','#2456d6','#173a96',rim=.35);mat('bpant2','#163a94','#112c72',rim=0);mat('bboot','#DC2626','#8f171d',rim=.35);mat('bsole','#33241f','#201612',rim=.2);mat('blace','#FFFFFF','#cfd3e2',rim=0)
mat('bcuff','#F7F7FA','#b9bfd2',rim=.2);mat('bcuff2','#5b6070','#3b3f4c',rim=0);mat('brivet','#d6a336','#9a7220',rim=0);mat('bscuff','#8d8794','#6f6a78',rim=0);mat('bscuffb','#143078','#102860',rim=0)
KH,KHS='#625279','#352b49'   # the brief's #332A45 is the shade side; the lit side follows the sheet so he stays readable on a phone
mat('kshell',KH,KHS,soft=.06,rim=.95);mat('kshell2','#75639a','#41355a',soft=.05,rim=.7);mat('kseam','#241c33','#1b1526',rim=0);mat('kgrey','#7a7f93','#474b5e',rim=.6);mat('kdark','#343748','#1f212d',rim=.5);mat('kteal','#2DD4BF','#1b9384',rim=.25);mat('kteal2','#137567','#0e5a4f',rim=0);mat('kbolt','#4a3d62','#2a2239',rim=.2)
mat('kvb','#17121f','#17121f',soft=1,recv=0,rim=0);mat('kvis','#A98BFF',em=1);mat('kvisw','#F4EEFF',em=1);mat('kvo','#FF6B00',em=1,k=1.1);mat('kvow','#FFF0C0',em=1);mat('kcr','#FF6B00',em=1,k=1.15);mat('kcrw','#FFF3C4',em=1);mat('kcrd','#7a2606',em=1)
_Z=rig.ZW[0];JAWK=(_Z,[.10,.235,.345,.455,.545,.600,.640,.668,.678,.670,.605,.462,.300,.03])   # square jaw from the sheet
DYN=('cr','crw','crd')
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
def xfG(G,M,T):
    pt=lambda q:M@A(q,float)+T
    if 'cp' in G:q0=G['cp'];G['cp']=lambda x,z,o=0.,q0=q0:pt(q0(x,z,o));G['cM']=M@G['cM']
    for k in('ch','nk','hc','hip','clasp','collar','core'):
        if k in G:G[k]=pt(G[k])
    for k in('RT','CM','HM','HMx'):G[k]=M@G[k]
    for L in'LR':
        for k in('sh','el','h','hj','kn','an','sole','palm','cuff','knuck'):
            if k in G[L]:G[L][k]=pt(G[L][k])
        for k in('f','n','xh'):
            if k in G[L]:G[L][k]=M@G[L][k]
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
# ================================================================ BRANT
def loft(P,part,rows,cap0=1,cap1=1):   # smooth loft through rings of k points
    R=A(rows);n,k=R.shape[:2];V=[*R.reshape(-1,3)];F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]
    if cap0:V.append(R[0].mean(0));F+=[(n*k,(j+1)%k,j) for j in range(k)]
    if cap1:V.append(R[-1].mean(0));c=len(V)-1;F+=[(c,(n-1)*k+j,(n-1)*k+(j+1)%k) for j in range(k)]
    P[part].add(A(V),F)
_bump=lambda th,c,w:np.exp(-((np.angle(np.exp(1j*(th-c))))/w)**2)
def musclearm(P,G,g,s,CM,pole,k=1.,line=1):   # a trained arm: deltoid, biceps, triceps, elbow point, brachioradialis, flexors, flat wrist
    sh,el,h=g['sh'],g['el'],g['h'];ua=nz(el-sh);fa=nz(h-el);lu,lf=np.linalg.norm(el-sh),np.linalg.norm(h-el);th=np.linspace(0,2*PI,28,endpoint=False)
    bend=float(np.clip(1-(ua@fa),0,1.6)/1.6)   # 0 straight, 1 folded
    ps=nz(pole-ua*(pole@ua));bi=-ps;sd=np.cross(ua,bi);sd=sd*(1 if sd@(CM@A([s*1.,0,0]))>0 else -1)   # bi: biceps side, sd: the outer side
    fl_=lambda x,X,Y:float(np.interp(x,X,Y));rows=[]
    for u in np.linspace(-.02,.93,13):
        c=sh+(el-sh)*u;B=fl_(u,[0,.2,.45,.62,.80,.95],[.0,.006,.020+.012*bend,.024+.016*bend,.010+.004*bend,.0]);T=fl_(u,[0,.18,.38,.55,.80,1.],[.004,.016,.024,.018,.004,.004]);r0=fl_(u,[0,.15,.4,.7,.88,1.],[.046,.047,.044,.041,.038,.037])
        r=r0+B*_bump(th,0,.95)+T*_bump(th,PI,1.05)+.008*_bump(th,PI/2,.7)*fl_(u,[.3,.55,.85,1],[0,1,1,.6]);r*=k;rows.append([c+(bi*math.cos(a)*q+sd*math.sin(a)*q*.92) for a,q in zip(th,r)])
    c=sh+(el-sh)*.985;rows.append([c+(bi*math.cos(a)*.034+sd*math.sin(a)*.033)*k for a in th]);c=el+ua*.014;rows.append([c+(bi*math.cos(a)*.020+sd*math.sin(a)*.020)*k for a in th])
    loft(P,'skin',rows)
    # forearm: its own frame. flexor belly inside, brachioradialis outside and up to the elbow crease
    pf=nz(ps-fa*(ps@fa)) if np.linalg.norm(ps-fa*(ps@fa))>.12 else nz(np.cross(fa,sd));inn=-pf;sf=np.cross(fa,inn);sf=sf*(1 if sf@sd>0 else -1);rows=[]
    for u in np.linspace(-.055,1.03,14):
        c=el+(h-el)*u;r0=fl_(u,[-.06,0,.12,.30,.55,.80,1.],[.026,.036,.041,.040,.034,.027,.025]);O=fl_(u,[0,.10,.26,.45,.75,1],[.002,.013,.019,.011,.002,0]);I=fl_(u,[0,.10,.26,.5,.8,1],[.0,.010,.016,.009,.002,0]);E=fl_(u,[-.06,-.02,.08,.2],[.010,.013,.006,.0])
        r=(r0+O*_bump(th,PI/2,.85)+I*_bump(th,-PI/2+.5,1.0)+E*_bump(th,PI,.55))*k;fl2=fl_(u,[0,.5,1],[1.,1.,.82]);rows.append([c+(inn*math.cos(a)*q*fl2+sf*math.sin(a)*q) for a,q in zip(th,r)])
    loft(P,'skin',rows)
    # deltoid: a cap that starts on the collar bone and ends in a point on the outside of the arm
    up=CM@A([0,0,1.]);o0=nz(sd*.75+up*.35+CM@A([s*.35,0,0]));top=sh+CM@A([-s*.030,.002,.030]);end=sh+(el-sh)*.56+sd*.040*k;D=[]
    for u in np.linspace(0,1,12):
        c=top*(1-u)**2+2*u*(1-u)*(sh+o0*.040*k+up*.012*(1-abs(ua@up)))+u*u*end;t=nz((sh+o0*.04-top)*(1-u)+(end-sh-o0*.04)*u);w=fl_(u,[0,.12,.30,.50,.72,.90,1],[.040,.058,.068,.062,.044,.022,.004])*k;d=fl_(u,[0,.15,.35,.6,.85,1],[.030,.046,.050,.040,.020,.003])*k;n=nz(o0-t*(o0@t));x=np.cross(t,n);D.append([c+x*math.cos(a)*w+n*math.sin(a)*d for a in th[::1]])
    loft(P,'skin',D)
    if line:
        at=lambda u,a,e=0.:None
        def ln(pts,w,part='line',up_=None):P[part].add(*tube(pts,[(q,q*.7) for q in w],nz(sd) if up_ is None else up_,6))
        # shadow lines: under the deltoid, between biceps and triceps, biceps edge at the elbow crease, forearm muscle
        U=lambda u,a,o=0.:(lambda c,B,T,r0:c+(bi*math.cos(a)+sd*math.sin(a)*.92)*((r0+B*float(_bump(A([a]),0,.95)[0])+T*float(_bump(A([a]),PI,1.05)[0])+.008*float(_bump(A([a]),PI/2,.7)[0])*fl_(u,[.3,.55,.85,1],[0,1,1,.6]))*k+.0012+o))(sh+(el-sh)*u,fl_(u,[0,.2,.45,.62,.80,.95],[.0,.006,.020+.012*bend,.024+.016*bend,.010+.004*bend,.0]),fl_(u,[0,.18,.38,.55,.80,1.],[.004,.016,.024,.018,.004,.004]),fl_(u,[0,.15,.4,.7,.88,1.],[.046,.047,.044,.041,.038,.037]))
        ln([U(.44,1.9),U(.56,1.72),U(.70,1.55),U(.84,1.42)],[.0006,.0036,.0034,.0005]);ln([U(.36,-1.5),U(.54,-1.55),U(.72,-1.5),U(.86,-1.3)],[.0006,.0034,.0034,.0005])
        ln([U(.70,.75),U(.82,.45),U(.88,.0),U(.84,-.4)],[.0005,.0034*min(1,bend*2),.0034*min(1,bend*2),.0005])
        W=lambda u,a:(lambda c,r0,O,I:c+(inn*math.cos(a)+sf*math.sin(a))*((r0+O*float(_bump(A([a]),PI/2,.85)[0])+I*float(_bump(A([a]),-PI/2+.5,1.)[0]))*k+.0012))(el+(h-el)*u,fl_(u,[-.06,0,.12,.30,.55,.80,1.],[.026,.036,.041,.040,.034,.027,.025]),fl_(u,[0,.10,.26,.45,.75,1],[.002,.013,.019,.011,.002,0]),fl_(u,[0,.10,.26,.5,.8,1],[.0,.010,.016,.009,.002,0]))
        ln([W(.05,.55),W(.18,.72),W(.34,.95),W(.50,1.2)],[.0005,.0034,.0030,.0004]);ln([W(.10,2.5),W(.26,2.35),W(.44,2.2)],[.0005,.0030,.0004]);ln([W(.02,PI-.5),W(-.02,PI),W(.03,PI+.5)],[.0005,.0026,.0005])
def muscleleg(P,g,ft,an_top,s,part='pant'):   # cloth over a real leg: quads, knee cap, calf. Returns path and radii for the seams
    hj,kn=g['hj'],g['kn'];pp=curve3(hj,kn,an_top,21,.20);t=np.linspace(0,1,21);pr=np.interp(t,[0,.10,.26,.40,.50,.58,.70,.84,1],[.088,.098,.089,.076,.067,.068,.072,.062,.062])
    fw=nz(kn-(hj+an_top)/2+ft*.10);th=np.linspace(0,2*PI,28,endpoint=False);rows=[];bd=float(np.clip(np.linalg.norm(kn-(hj+an_top)/2)/.22,0,1))
    for i in range(21):
        tg=nz(pp[min(20,i+1)]-pp[max(0,i-1)]);f=nz(fw-tg*(fw@tg));x=np.cross(tg,f);u=t[i]
        Q=np.interp(u,[0,.12,.26,.40,.47],[.0,.014,.012,.003,.0]);H=np.interp(u,[0,.14,.28,.38],[.012,.014,.006,0]);C=np.interp(u,[.50,.60,.70,.86,1],[0,.024,.030,.010,0]);N=np.interp(u,[.42,.49,.55],[0,.010,0])
        fold=.0045*np.sin(th*3+u*9+s)*np.interp(u,[.36,.46,.54,.62,.80,.95,1],[0,1,1,0,0,1.6,1.]);r=pr[i]+Q*_bump(th,0,.9)+H*_bump(th,PI,.9)+C*_bump(th,PI,.8)+N*_bump(th,0,.6)+fold;rows.append([pp[i]+f*math.cos(a)*q+x*math.sin(a)*q for a,q in zip(th,r)])
    loft(P,part,rows,0,0);return pp,pr,fw,bd
BR=dict(name='brant',hipz=1.000,th=.462,sh=.448,torso=.520,neck=.084,nw=1.16,ua=.296,fa=.272,shx=.236,hx=.092,head=.134,hs=1.02,fs=.93)
_bp='skin neck line nshade nink hair fringe hair2 shine fade tank tank2 jack jin red red2 gold gold2 belt buck pant pant2 boot sole lace cuff cuff2 rivet scuff scuffb'.split()
BRM=dict(head='bface',**{k:'b'+k for k in _bp});BRM['fringe']='bhair';BRM.update(nshade='bshade',nink='nink')
BRI=dict(nshade=0,nink=0,line=0,shine=0,hair2=0,fringe=.45,fade=.35,tank2=0,red2=0,gold=.45,gold2=0,pant2=0,sole=.6,lace=.25,cuff2=0,rivet=0,scuff=0,scuffb=0,skin=.95,jin=.5,buck=.6)
BRF=('buck',)
BH=[]   # hair: (4 curve points, width, facing). Tips traced from the front view: swept up and back, falling to his left
for x,z,cx,cz,w,y in((-1.00,.50,-.90,.66,.17,-.02),(-1.02,.84,-.90,.80,.20,.0),(-.86,1.20,-.90,.98,.23,.02),(-.52,1.50,-.76,1.18,.24,.02),(-.10,1.62,-.46,1.34,.25,.04),(.30,1.66,-.06,1.44,.25,.04),(.70,1.50,.36,1.42,.25,.02),(1.00,1.22,.70,1.24,.23,.0),(1.14,.88,.90,1.00,.20,-.02),(1.06,.54,.90,.74,.17,-.04)):
    BH.append((((x*.34-.03,-.42,.58),(x*.60-.10,-.60,.78+.22*(z-.6)),(cx,-.42,cz),(x,y-.06,z)),w,(0,-1,.25)))
for x,z,cx,cz,w in((-.92,1.08,-.94,.86,.23),(-.40,1.58,-.72,1.24,.25),(.10,1.70,-.26,1.42,.26),(.52,1.66,.14,1.46,.26),(.90,1.40,.54,1.34,.25)):BH.append((((x*.4,.0,.76),(x*.74,-.02,1.0),(cx,.12,cz),(x,.40,z)),w,(0,-1,.4)))
for x,z,w in((-.72,1.16,.26),(-.26,1.42,.28),(.26,1.44,.28),(.72,1.20,.26)):BH.append((((x*.5,.30,.76),(x*.9,.50,1.06),(x*1.04,.78,z+.02),(x*1.12,1.06,z-.10)),w,None))
for x in(-.60,-.30,.0,.30,.60):BH.append((((x*.9,.46,.68),(x*1.05,.84,.78),(x*1.05,.98,.52),(x*1.0,.98,.20-.10*(x==0))),.22,None))
for s_ in(-1,1):
    for q,w in((((.42,-.10,.66),(.76,-.12,.76),(.92,.06,.62),(1.02,.26,.44)),.17),(((.42,.16,.66),(.76,.24,.76),(.90,.44,.56),(.98,.66,.34)),.18)):BH.append((tuple((s_*v[0],v[1],v[2]) for v in q),w,None))
BH=[(tuple((v[0]*(.90 if v[2]>.6 else .94),v[1],v[2] if v[2]<.6 else .6+(v[2]-.6)*.66) for v in q),w*.94,f) for q,w,f in BH]
BL=[(((-.10,-.58,.56),(-.20,-.80,.62),(-.26,-.86,.44),(-.21,-.76,.17)),.050),(((.02,-.58,.56),(-.02,-.84,.62),(-.10,-.90,.42),(-.12,-.78,.24)),.042),(((.12,-.58,.56),(.22,-.82,.64),(.29,-.86,.46),(.25,-.76,.20)),.050)]   # the loose strands over his brow
BT=[(-.52,-.44,.40,.105),(-.27,-.16,.33,.115),(.0,.12,.41,.095),(.24,.38,.31,.115),(.50,.60,.42,.095)]
BS_=[(((x*.70,-.62,.60),(x*.88-.04,-.76,.78),(x*.98+q*.4,-.72,.98),(x*1.06+q,-.52,1.16-.35*x*x)),w) for x,q,w in((-.52,-.02,.032),(-.14,.04,.030),(.30,.12,.034),(.62,.12,.022))]
BD_=[(((x*.70,-.61,.60),(x*.90-.02,-.77,.76),(x*.98+q*.4,-.73,.94),(x*1.06+q,-.55,1.10-.35*x*x)),w) for x,q,w in((-.36,.0,.024),(.08,.08,.022),(.46,.13,.024))]
def bshell(P,G,r):
    m,n=44,10;V=[]
    for i in range(n):
        f=i/(n-1)*pi/2*.985
        for j in range(m):b=2*PI*j/m;lo=np.interp(sin(b),[-1,-.5,0,1],[.555,.56,.40,.14]);v=hsec(min(.55,lo),b);k=(1.03+.10*sin(min(f*2.2,PI/2)))*cos(f)**.60;V.append(A([v[0]*k+.02*sin(f),(v[1]-.03)*k+.03,lo+(1.14-lo)*sin(f)]))
    P['hair'].add((A(V)*r)@G['HM'].T+G['hc'],gridf(n,m))
def brant(ac,p,dmg=0):
    rig.ZW=JAWK;c=BR;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);ears(P,G,r,'line');chinink(P,G,r,JAWK,p.get('front',1.));chinshade(P,'nshade',G,c,1.10,.36);wv=p['wind'];wt=p['wt']
    hcap(P,G,r,'fade',1.028,lambda b:(-.50 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.80,.66,.02,-.12,-.50])));bshell(P,G,r);sag=lambda i:wv*(.060+.035*sin(i*2.1+wt))
    for i,(q,w,fc) in enumerate(BH):flame(P,G,r,q,w,'hair',.42 if fc is None else .74,sag(i),None,fc)
    fr_=p.get('front',1.);sk=1. if fr_>.02 else .3;zq=lambda q:tuple(tuple(c*sk for c in v) for v in q)
    for q,w in BS_:flame(P,G,r,zq(q),w*fr_,'shine',.30,0,None,(0,-1,.3),(.0,.7,1.,.55,.25,.0))
    for q,w in BD_:flame(P,G,r,zq(q),w*fr_,'hair2',.30,0,None,(0,-1,.3),(.0,.7,1.,.55,.25,.0))
    for i,(x0,x1,z1,w) in enumerate(BT):   # short, flat points of the hairline that lie on his brow
        h_=lambda z,x,k:(lambda v:(v[0]*k,v[1]*k,z))(hsec(z,-PI/2+x));flame(P,G,r,(h_(.80,x0,1.10),h_(.66,x0*.9+x1*.1,1.10),h_(.52,x0*.5+x1*.5,1.045),h_(z1,x1,1.022)),w,'fringe',.16,0,None,(sin(x0)*.8,-1,.15),(1.,1.,.80,.48,.22,.0))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.028]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2-s*a
    # ---- neck, collar bones
    P['skin'].add(*tube([pt[4],pt[5],pt[6],ex],[(.160,.116),(.170,.116),(.144,.084),(.082,.070)],fw,30,False))
    for s in(1,-1):
        a=G['ch']+CM@A([s*.046,.012,.022]);b=G['L' if s>0 else 'R']['sh']+CM@A([-s*.022,.006,.024]);P['skin'].add(*tube([a,(a+b)/2+CM@A([0,.004,.006]),b],[(.050,.066),(.054,.076),(.052,.070)],fw,16))
        a=G['ch']+CM@A([s*.018,-.076,-.012]);P['line'].add(*tube([a,a+CM@A([s*.052,-.004,.008]),a+CM@A([s*.108,.022,.014])],[(.0020,.003),(.0038,.003),(.0006,.001)],fw,6))
        a=G['ch']+CM@A([s*.020,-.066,.060]);P['line'].add(*tube([a,a+CM@A([-s*.004,-.008,-.030]),a+CM@A([-s*.012,-.012,-.056])],[(.0006,.001),(.0030,.003),(.0006,.001)],fw,6))
    # ---- white tank, scoop neck
    tp=[L(0,-.30),L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],L(5,.74)];tr=A([(.090,.066),(.100,.076),(.112,.088),(.124,.100),(.148,.116),(.170,.132),(.180,.132),(.164,.108)])
    v_,f_=tube(tp,tr,fw,36,False);P['tank'].add(*scoop(v_,f_,36,L(5,.74),CM@A([0,0,1.]),CM@A([0,-1.,0]),.046));ts=Surf(tp,tr,fw)
    for s in(1,-1):
        strip(P,'tank2',ts,[(5.05,an(s,.10)),(4.72,an(s,.40)),(4.95,an(s,.80))],[.0006]*3+[.0050]*5+[.0008]*3,.002);strip(P,'tank2',ts,[(3.6,an(s,.34)),(2.6,an(s,.30)),(1.4,an(s,.38))],[.0006]*3+[.0032]*5+[.0006]*3,.002);strip(P,'tank2',ts,[(1.2,an(s,.50)),(1.7,an(s,.20))],[.0006,.004,.006,.005,.003,.0006],.002)
    strip(P,'tank2',ts,[(4.6,-PI/2),(3.4,-PI/2),(1.9,-PI/2)],[.0006]*3+[.0026]*5+[.0006]*3,.002)
    # ---- waist-length sleeveless jacket: white body, crimson hem, lapels and collar, gold edge
    JP=[L(0,.62),L(0,.95),pt[2],L(2,.9),L(3,.85),L(4,.8),L(5,.72),pt[6]+CM@A([0,0,.014]),ex+CM@A([0,0,-.002])];jr=A([(.158,.124),(.156,.122),(.158,.126),(.172,.140),(.194,.156),(.212,.166),(.208,.148),(.158,.116),(.100,.088)]);op=A([.62,.60,.58,.60,.64,.66,.62,.56,.62])+.05*min(1.,float(np.linalg.norm(wv))*1.6)
    P['jack'].add(*shell(JP,jr,-PI/2+op-2*PI,-PI/2-op,.014,fw,40));P['jin'].add(*shell(JP,jr-.0165,-PI/2+op-2*PI,-PI/2-op,.004,fw,40));sf=Surf(JP,jr,fw)
    o_=lambda t:float(np.interp(t,range(9),op))
    for s in(1,-1):
        panel(P,'red',sf,[(.02,*sorted((an(s,o_(0)+.0),an(s,PI)))),(.62,*sorted((an(s,o_(.6)),an(s,PI))))],.004,.010,None,k=22,sub=1);strip(P,'gold',sf,[(.66,an(s,a)) for a in np.linspace(o_(.6),PI,12)],.0045,.007,.004,2)
        # lapel folded back over the chest, gold edged, two studs
        X=[sf.at(t,an(s,a),.012) for t,a in((2.15,o_(2.1)-.02),(3.3,o_(3.3)),(4.6,o_(4.6)),(5.7,o_(5.7)),(6.6,o_(6.6)),(7.9,o_(7.9)-.06),(7.5,1.25),(6.35,1.16),(5.35,1.34),(5.05,1.10),(4.70,1.24),(3.3,.92))];k=len(X);V=[x+n*(.010+.006*(i in(8,9,10))) for i,(x,n) in enumerate(X)]+[x-n*.016 for x,n in X];cn=A(V[:k]).mean(0)+X[2][1]*.010
        P['red'].add(A(V+[cn]),[(i,(i+1)%k,2*k) for i in range(k)]+[((i+1)%k,i,k+i,k+(i+1)%k) for i in range(k)]);E_=[]
        for i in range(k):a_,b_=V[i],V[(i+1)%k];E_+=[a_*.96+b_*.04,a_*.5+b_*.5,a_*.04+b_*.96]
        P['gold'].add(*tube(E_+[E_[0]],[.0058]*(len(E_)+1),fw,6))
        for t,a in((5.55,1.02),(3.55,.80)):x,n=sf.at(t,an(s,a),.026);P['gold'].add(*sphere(x,(.0085,)*3,CM,6,8))
        strip(P,'gold',sf,[(t,an(s,o_(t)+.012)) for t in(.05,1.,2.1)],.0050,.006,.004)
        strip(P,'red',sf,[(2.55,an(s,1.02)),(2.35,an(s,1.42))],.0070,.004,.003);strip(P,'jin',sf,[(4.2,an(s,2.3)),(1.0,an(s,2.4))],.0016,.003,.002)
        # epaulet: ribbed gold plate over the shoulder
        g=G['L' if s>0 else 'R'];sh=g['sh'];ad=nz(CM@A([s*1.,0,-.10])+nz(g['el']-g['sh'])*.18);yy=fw;N=nz(np.cross(ad,yy))*s;N=N if N@CM@A([0,0,1.])>0 else -N;ca=A([-1.75,-1.2,-.6,0,.6,1.2,1.75])
        nr=[N*cos(a)+yy*sin(a) for a in ca];row=lambda d,R_:[sh+ad*(d+.010*cos(a))+N*(.004)+(N*cos(a)*.86+yy*sin(a)*1.0)*R_ for a in ca]
        sheet(P,'gold',[row(-.075,.074),row(-.030,.092),row(.020,.101),row(.052,.103),row(.060,.098)],[nr]*5,.012)
        for d_,R_ in((-.040,.092),(-.004,.100)):P['gold2'].add(*tube([q+n_*.0015 for q,n_ in zip(row(d_,R_),nr)],[.0030]*7,ad,5))
        for d_,R_,k_ in((.058,.103,.0072),):P['gold'].add(*tube(row(d_,R_),[k_]*7,ad,6))
    collar(P,'red','red','gold',ex+CM@A([0,.004,-.012]),CM,(.098,.088),(.116,.098),.088,2.34,.020,.012,.016)
    for s in(1,-1):
        g=G['L' if s>0 else 'R'];a=G['ch']+CM@A([s*.062,.010,.014]);b=g['sh']+CM@A([-s*.010,.004,.030]);P['red'].add(*tube([a,(a+b)/2+CM@A([0,.002,.006]),b],[(.046,.088),(.056,.098),(.060,.092)],fw,18,False))
    G['collar']=ex
    if dmg:soots(P,'scuff',ts,(([(2.3,an(1,.30)),(1.5,an(1,.05))],.018),),.004)
    for sg in(1,-1):
        for t0,t1,a0,a1,w_ in((1.0,3.6,2.75,2.15,.0050),(1.6,4.4,1.75,2.25,.0042),(.8,2.4,1.45,1.25,.0044),(3.4,5.6,2.9,2.55,.0040),(2.2,3.4,2.45,2.95,.0036)):strip(P,'tank2',sf,[(t0,an(sg,a0)),((t0+t1)/2,an(sg,(a0+a1)/2+.06)),(t1,an(sg,a1))],[.0006]*3+[w_]*5+[.0006]*3,.0022)
    ax_=nz(pt[3]-pt[0]);wl=wv-ax_*(wv@ax_);sp_=float(np.linalg.norm(wv));am=min(.16,sp_*.075);wd=nz(wl) if np.linalg.norm(wl)>1e-6 else fw;of0=pt[1]
    for part in('jack','jin','red','gold','tank2'):
        for q_,V in enumerate(P[part].V):
            V=np.asarray(V,float);h_=(V-pt[0])@ax_;d_=V-pt[0]-np.outer(h_,ax_);rn=np.linalg.norm(d_,axis=1)
            if part=='tank2' and q_<len(P[part].V)-10:continue
            w=np.clip((.30-h_)/.26,0,1)**1.5*(rn<.26);side=np.clip(.35+.65*(d_@wd)/(rn+1e-6),0,1);ang=np.arctan2(d_@fw,d_@np.cross(ax_,fw));P[part].V[q_]=V+(w*side)[:,None]*(wd*am+ax_*am*.55)+(w*.006*(1+sp_*1.2)*np.sin(ang*4+wt*.9))[:,None]*(d_/(rn[:,None]+1e-6))
    # ---- belt and jeans top
    w0=[L(0,-.10),L(0,-.04),L(0,.30),L(0,.36)];wr=[(.142,.112),(.150,.119),(.148,.117),(.136,.106)];P['belt'].add(*tube(w0,wr,fw,32,False));plate(P,'buck',pt[0]+hx@A([0,-.1225,.012]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.034,-.026),(.034,-.026),(.034,.026),(-.034,.026)],.012)
    ws=Surf(w0,wr,fw)
    for a in(.62,1.6,2.6):
        for s in(1,-1):strip(P,'pant',ws,[(.2,an(s,a)),(2.8,an(s,a))],.0085,.007,.002,3)
    P['pant'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.030,.0,-.030,-.062,-.090,-.104)],[(.138,.106),(.150,.116),(.160,.124),(.146,.112),(.092,.078),(.02,.02)],fw,26,False))
    P['pant2'].add(*tube([pt[0]+hx@A([0,-.124,.004]),pt[0]+hx@A([0,-.127,-.030]),pt[0]+hx@A([0,-.112,-.066])],[.0012,.0030,.0010],hx@A([0,-1.,0]),6))
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);H=g['h'];musclearm(P,G,g,s,CM,CM@A(p['e'+Ls],float),1.12);e1=nz(-g['n']+d*(g['n']@d))
        # chunky white forearm cuff: vents that puff steam, brass rivets
        ue=nz(e1);cR=lambda z:np.interp(z,[.028,.120],[.0480,.0560]);P['cuff'].add(*tube([H-d*.124,H-d*.119,H-d*.030,H-d*.025],[.050,cR(.12),cR(.03),.044],ue,24,False))
        for z in(.113,.036):P['cuff'].add(*tube([H-d*(z+.008),H-d*(z+.005),H-d*(z-.005),H-d*(z-.008)],[cR(z),cR(z)+.0055,cR(z)+.0055,cR(z)],ue,24,False))
        cs=Surf([H-d*.104,H-d*.046],[(cR(.104),)*2,(cR(.046),)*2],ue);G[Ls]['vents']=[]
        for a in(PI/2,PI/2+2.1,PI/2-2.1):
            strip(P,'cuff2',cs,[(.5,a-.34),(.5,a),(.5,a+.34)],.0165,.0030,.0006,4);x_,n_=cs.at(.5,a);G[Ls]['vents'].append((x_,n_))
            for e in(-.16,0.,.16):strip(P,'cuff',cs,[(.28,a+e),(.72,a+e)],.0020,.0050,.001,2)
            for t in(.12,.88):x_,_n=cs.at(t,a+1.05,.002);P['rivet'].add(*sphere(x_,(.0062,)*3,CM,5,8))
        G[Ls]['cuff']=H-d*.075
        fn=nz(g['f']);nn=nz(g['n']-fn*(g['n']@fn));hand2(P['skin'],P['skin'],H+fn*.032,fn,nn,c['hs'],p['k'+Ls],Ls=='L','B'+Ls,1.05);G[Ls]['palm']=H+fn*.045+nn*.040;G[Ls]['knuck']=H+fn*.085
        # boots: laced, crimson, dark sole
        an_=g['an'];u=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);ft=nz(ft-u*(ft@u)+f*.35);x=nz(np.cross(f,uu));shoe2(P['boot'],P['sole'],so,f,uu,fs*1.02,1.04)
        bq=[an_-u*.035,an_+u*.05,an_+u*.150,an_+u*.182,an_+u*.190];P['boot'].add(*tube(bq,[.058,.060,.069,.073,.067],ft,18,False));P['sole'].add(*tube([so-f*.074*fs+uu*.030*fs,so-f*.055*fs+uu*.030*fs],[(.040,.018),(.044,.020)],uu,10))
        lf=nz(f*.8+uu*.6)
        for k in range(6):
            if k<2:e=so+f*(.122-.032*k)*fs+uu*(.104+.020*k)*fs;w_=.030+.002*k;up=nz(uu+f*.5)
            else:e=an_+u*(-.002+.034*(k-2))+ft*(.0585+.0030*(k-2));w_=.040;up=ft
            for sg in(1,-1):P['lace'].add(*tube([e-x*w_-u*.011*sg-up*.013,e-x*w_*.55-u*.006*sg+up*.004,e+up*.0085,e+x*w_*.55+u*.006*sg+up*.004,e+x*w_+u*.011*sg-up*.013],[.0050,.0068,.0070,.0068,.0050],up,7))
        kn_=an_+u*.142+ft*.074
        for sg in(1,-1):P['lace'].add(*tube([kn_,kn_+x*sg*.030+u*.016+ft*.012,kn_+x*sg*.052+u*.002+ft*.014,kn_+x*sg*.034-u*.012+ft*.012,kn_],[(.0050,.0040)]*5,ft,6));P['lace'].add(*tube([kn_,kn_+x*sg*.018-u*.024+ft*.012,kn_+x*sg*.024-u*.046+ft*.006],[.0046,.0044,.0036],ft,6))
        # tapered jeans with stitched knee pads
        pp,pr,fw_,bd_=muscleleg(P,g,ft,an_+u*.166,s);pr=pr+.006;pi_=np.linspace(0,20,17);pp=np.stack([np.interp(pi_,range(21),A(pp)[:,k]) for k in range(3)],1);pr=np.interp(pi_,range(21),pr);ps=Surf(pp,np.stack([pr,pr],1),ft)
        kf=nz(g['kn']-(g['hj']+an_)/2+ft*.10);
        def ka(t):i=int(round(t));return math.atan2(kf@ps.U[i],kf@ps.S[i])
        for t0,t1,a0,a1 in((6.3,6.3,-.52,.52),(9.9,9.9,-.46,.46),(6.3,9.9,-.60,-.50),(6.3,9.9,.60,.50)):strip(P,'pant2',ps,[(t0+(t1-t0)*q,ka(8)+a0+(a1-a0)*q) for q in(0,.34,.67,1)],.0026,.002,.002,2)
        for o in(-.22,0.,.22):strip(P,'pant2',ps,[(9.5,ka(8)+o),(8.9,ka(8)+o)],[.0006,.0022,.0024,.0022,.0014,.0006],.002)
        for a,t0,k in((-.60,14.8,1.),(.55,15.0,1.),(2.6,14.6,1.),(1.6,13.4,.8),(3.2,12.4,.8)):strip(P,'pant2',ps,[(t0,ka(14)+a),(t0-.9,ka(14)+a+.35),(t0-1.7,ka(13)+a+.85)],A([.0006]*3+[.0050]*4+[.0006]*4)*k,.002)
        strip(P,'pant2',ps,[(1.2,PI/2-s*.9),(2.6,PI/2-s*.5),(4.2,PI/2-s*.2)],[.0006]*3+[.0044]*5+[.0006]*3,.002)
        if dmg:soots(P,'scuffb',ps,(([(4.2,ka(5)+.7),(5.8,ka(6)+1.0)],.024),([(11.6,ka(12)-.5),(13.2,ka(13)-.2)],.020)),.006)
    return G,ac.end()
BRANT={d:Fig(BR,BRM,brant,BRI,BRF,0,dmg=d) for d in(0,1)}
# ================================================================ KRAG
KG=dict(name='krag',hipz=1.150,th=.520,sh=.470,torso=.800,neck=.020,nw=1.7,ua=.440,fa=.420,shx=.455,hx=.200,head=.190,hs=1.,fs=1.70)
_kp='shell shell2 seam grey dark teal teal2 bolt vb vis visw vo vow cr crw crd'.split()
KGM={k:'k'+k for k in _kp};KGI=dict(shell2=.8,seam=0,grey=.8,teal=.5,teal2=0,bolt=.5,vb=.4,vis=0,visw=0,vo=0,vow=0,cr=0,crw=0,crd=0,dark=.8)
HZ=[-1.06,-.98,-.80,-.50,-.18,.10,.40,.70,.92,1.04,1.08];HW=[.24,.33,.46,.62,.74,.79,.80,.70,.48,.22,.03];HFr=[.74,.84,.92,.95,.96,.95,.88,.70,.46,.20,.03];HB=[.10,.24,.46,.66,.80,.88,.90,.78,.54,.24,.03]
def hk(z,b,k=1.):   # helm surface. b=0: the ridge in front, +-pi/2 the sides, pi the back
    w,f,bk=np.interp(z,HZ,HW),np.interp(z,HZ,HFr),np.interp(z,HZ,HB);c_,s_=cos(b),sin(b);px=np.interp(z,[-.9,-.3,.2],[1.15,1.0,.92]);x=w*np.sign(s_)*abs(s_)**px;y=-f*abs(c_)**np.interp(z,[-.9,-.3,.2],[.80,.85,.95]) if c_>0 else bk*abs(c_)**.9;return A([x*k,y*k,z+(k-1)*.3*z])
# chest front: one smooth function, so plates, cracks, dents and fists all agree where the surface is
CX=.500;CZ0,CZ1=-.40,.215
def chy(x,z,dn=()):
    u=(z-CZ0)/(CZ1-CZ0);rx=CX*np.interp(u,[0,.25,.6,.85,1],[.72,.90,1.,.95,.74]);ry=np.interp(u,[0,.25,.6,.85,1],[.235,.275,.300,.262,.185]);q=min(1.,abs(x)/rx);y=ry*(1-q**2.5)**(1/2.5)
    pc=math.exp(-((abs(x)-.215)/.170)**2)*math.exp(-((z+.02)/.150)**4);y+=.058*pc-.030*math.exp(-(x/.030)**2)*sm_(z,-.26,-.12)*(1-sm_(z,.10,.20))
    for (dx,dz,dep,ph) in dn:
        d=math.hypot(x-dx,z-dz);y+=-dep*math.exp(-(d/.115)**2)+dep*.42*math.cos(d*26-ph)*math.exp(-(d/.26)**2)*sm_(d,.05,.16)
    return y
def sm_(x,a,b):x=min(1.,max(0.,(x-a)/(b-a)));return x*x*(3-2*x)
def _net(seed=12,o=(-.105,-.115),dirs=((1.15,11),(.05,13),(2.45,9),(-.75,9),(-2.2,7),(3.35,8),(.60,12))):   # crack network on the chest front, grown outwards from the first pop on his right rib. Each branch: points, birth, width
    q=np.random.RandomState(seed);o=A(o);B=[];lim=lambda p:abs(p[0])<.40 and -.35<p[1]<.17
    def walk(p,a,n,b0,w,dep):
        L=[A(p,float)];
        for i in range(n):
            a+=q.uniform(-.55,.55);s=q.uniform(.030,.052);r=L[-1]+A([cos(a),sin(a)])*s
            if not lim(r):break
            L.append(r)
            if dep<3 and q.random()<(.34 if dep<2 else .20):walk(r,a+q.choice([-1,1])*q.uniform(.6,1.15),int(n*.62),b0+(i+1)*.030,w*.66,dep+1)
        if len(L)>2:B.append((A(L),b0,w,dep))
    for a,n in dirs:walk(o,a,n,0. if a==1.15 else .10+.03*len(B)%.12,.0135,0)
    return B
KNET=[(B*A([-1.,1.]),b0,w,dep) for B,b0,w,dep in _net()];KNET2=[(B,b0,w*.9,dep) for B,b0,w,dep in _net(31,(-.150,.030),((2.7,8),(3.7,9),(4.6,9),(1.9,6),(.5,5)))]   # his own left, the side the camera sees
def knuckles(P,G,g,c_,f,n,s,curl,left,K):   # heavy armoured fist or grabbing hand. c_ = palm centre. curl 0 open .. 1 fist
    f=nz(f);n=nz(n-f*(n@f));x=np.cross(f,n)*(1 if left else -1);w=.052*s;bk=-n
    P['dark'].add(*tube([c_-f*.085*s,c_-f*.02*s,c_+f*.060*s],[(.090*s,.056*s),(.104*s,.060*s),(.100*s,.052*s)],n,16,True,.6))
    q_=c_+bk*.034*s;P['shell'].add(*tube([q_-f*.085*s,q_-f*.072*s,q_-f*.005*s,q_+f*.055*s,q_+f*.074*s],[(.070*s,.030*s),(.096*s,.046*s),(.114*s,.052*s),(.108*s,.048*s),(.090*s,.032*s)],n,18,True,.45));plate(P,'shell2',c_-f*.010*s+bk*.082*s,x,f,[(-.046*s,-.046*s),(.046*s,-.046*s),(.062*s,.014*s),(.040*s,.044*s),(-.040*s,.044*s),(-.062*s,.014*s)],.010*s,3./s,peak=.006*s)
    for i in range(4):
        k=1.5-i;L=(.074,.082,.078,.066)[i]*s;o=c_+f*.066*s+x*(k*.053*s)+bk*.010*s;d=nz(f+x*.16*k*(1-curl));pr=o;a=0;an=(.95,1.55,1.35) if curl>.99 else tuple(v*curl+(1-curl)*q for v,q in zip((.95,1.55,1.35),(.10,.25,.25)))
        for j in range(3):
            a+=an[j];dd=d*cos(a)+n*sin(a);up=-d*sin(a)*-1+n*0;nn=nz(np.cross(np.cross(dd,bk if j<1 else (-n*cos(a)+d*sin(a))),dd));ln=L*(1.,.86,.72)[j];e=pr+dd*ln
            P['dark'].add(*tube([pr-dd*.012*s,pr+dd*.018*s],[w*.44,w*.44],nn,8,True));P['shell' if j else 'shell2'].add(*tube([pr+dd*.010*s,pr+dd*.018*s,e-dd*.016*s,e-dd*.006*s],[(w*.42,w*.42),(w*.50,w*.52),(w*.48,w*.50),(w*.38,w*.40)],nn,12,False,.7));pr=e
    o=c_+x*.092*s-f*.030*s+n*.018*s;Q=[o,o+x*.030*s+f*.052*s+n*.030*s,o+f*.095*s+n*(.075+.0*curl)*s-x*.010*s,o+f*.085*s+n*.100*s-x*.070*s] if curl>.5 else [o,o+x*.050*s+f*.030*s+n*.010*s,o+x*.085*s+f*.085*s+n*.030*s,o+x*.080*s+f*.130*s+n*.070*s]
    P['dark'].add(*tube(Q[:2],[w*.52,w*.50],n,8))
    for a_,b_,rr in((Q[0]*.4+Q[1]*.6,Q[2]*.92+Q[1]*.08,.56),(Q[2],Q[3],.50)):d_=nz(b_-a_);P['shell'].add(*tube([a_,a_+d_*.010*s,b_-d_*.010*s,b_],[w*rr*.85,w*rr,w*rr*.95,w*rr*.75],n,12,False,.6))
def krag(ac,p,brk=0):   # brk: the outer shell is gone, the dark undersuit and its cracked core show
    c=KG;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];hx=G['HMx'];HM=G['HM'];fw=CM@A([0,1.,0]);wt=p['wt'];ck=float(p.get('crk',0.));vz=p.get('vz',(0.,0.,0.,0.));dn=p.get('dent',());H_=lambda v:G['hc']+HM@(A(v,float)*r);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;SH_='dark' if brk else 'shell'
    # ---------------- helm: smooth dome, faceted mask, one slit
    m=36;zs=np.concatenate([np.linspace(-1.06,-.5,7),np.linspace(-.36,1.0,14),[1.06,1.08]]);P['shell'].add(A([H_(hk(z,2*PI*j/m)) for z in zs for j in range(m)]),gridf(len(zs),m))
    def patch(part,edge,k=1.02,th=0.):   # closed outline of (z,b) points laid on the helm, triangulated from its middle
        E=[H_(hk(z,b,k)) for z,b in edge];cz,cb=np.mean([e[0] for e in edge]),np.mean([e[1] for e in edge]);P[part].add(A(E+[H_(hk(cz,cb,k))]),[(i,(i+1)%len(E),len(E)) for i in range(len(E))])
    def band(part,top,bot,b0,b1,k,n=15):
        a=np.linspace(b0,b1,n);V=[H_(hk(top(q),q,k)) for q in a]+[H_(hk(bot(q),q,k)) for q in a];P[part].add(A(V),[(j,j+1,n+j+1,n+j) for j in range(n-1)])
    ang,tall,hot,flk=vz   # angry, shocked, orange, flicker
    vc=lambda q:.0+(.075+.13*ang)*(abs(q)/.95)**1.25-.015*tall;vh=lambda q:(.066+.036*tall)*(1-.74*(abs(q)/.98)**1.7)*(1-.45*flk)+.004
    band('vb',lambda q:vc(q)+vh(q)+.060,lambda q:vc(q)-vh(q)-.060,-1.06,1.06,1.022);band('vo' if hot>.5 else 'vis',lambda q:vc(q)+vh(q),lambda q:vc(q)-vh(q),-.98,.98,1.034);band('vow' if hot>.5 else 'visw',lambda q:vc(q)+vh(q)*(.44+.22*min(1.,tall)),lambda q:vc(q)-vh(q)*(.44+.22*min(1.,tall)),-.86,.86,1.044)
    for s in(1,-1):
        patch('dark',[(-.20,s*b) for b in(.80,1.10,1.38)]+[(-.52,s*1.36),(-.86,s*1.16),(-.84,s*.94),(-.50,s*.72)][::1],1.022)   # dark cheek vents
        for z0,z1,b0,b1 in((1.02,.22,.34,.62),(.20,-.20,1.62,1.50),(-.20,-1.0,1.50,1.40)):Q=[H_(hk(z0+(z1-z0)*u,s*(b0+(b1-b0)*u),1.012)) for u in np.linspace(0,1,9)];P['seam'].add(*tube(Q,[(.0036,.0030)]*9,HM@A([s*.6,-1.,0]),5))
        e0=A([s*.80,.12,-.02]);X=HM@A([s*1.,0,0]);P['shell2'].add(*tube([H_(e0),H_(e0+A([s*.10,0,0])),H_(e0+A([s*.14,0,0]))],[r*.24,r*.24,r*.19],HM@A([0,0,1.]),18,False));P['bolt'].add(*tube([H_(e0+A([s*.13,0,0])),H_(e0+A([s*.165,0,0]))],[r*.13,r*.11],HM@A([0,0,1.]),14,False))
    # chin block and mask edges
    cb=[(-.72,-.36),(-.72,.36),(-.90,.44),(-1.03,.34),(-1.03,-.34),(-.90,-.44)];E=[H_(hk(z,b,1.10)) for z,b in cb]+[H_(hk(z,b,1.0)) for z,b in cb]+[H_(hk(-.90,0,1.13))];P['shell2'].add(A(E),[(i,(i+1)%6,12) for i in range(6)]+[((i+1)%6,i,6+i,6+(i+1)%6) for i in range(6)])
    for s in(1,-1):Q=[H_(hk(z,s*b,1.014)) for z,b in((-.12,.62),(-.40,.56),(-.68,.48))];P['seam'].add(*tube(Q,[(.0040,.0030)]*3,HM@A([0,-1.,0]),5))
    # ---------------- neck and collar ring
    P['dark'].add(*tube([pt[6]-CM@A([0,0,.06]),G['nk']+CM@A([0,.0,.02]),H_((0,.16,-.52))],[(.22,.19),(.155,.145),(.125,.125)],fw,22,False))
    n=19;aa=np.linspace(-2.45,2.45,n)
    if not brk:gr=[[G['ch']+CM@A([sin(a)*rx,cos(a)*ry+.02,h+.03*cos(a)]) for a in aa] for h,rx,ry in((-.045,.262,.215),(.050,.250,.215),(.125,.232,.205),(.150,.216,.190))];sheet(P,'shell',gr,[[nz(CM@A([sin(a),cos(a),.1])) for a in aa]]*4,.030)
    # ---------------- barrel of the torso
    f0=S[4][0];M5=S[4][1];cp=lambda x,z,o=0.:f0+M5@A([x,-(chy(x,z,dn)+o),z+.045]);G['cp']=cp;G['cM']=M5
    up=M5@A([0,1.,0]);TB=[f0+M5@A([0,.0,z+.045]) for z in(-.40,-.30,-.15,0.,.12,.20,.245)];P[SH_].add(*tube(TB,A([(.350,.215),(.430,.250),(.485,.275),(.492,.285),(.455,.265),(.360,.220),(.24,.17)])*(.88 if brk else 1.),up,40,False,.12))
    nx,nz_=41,25;X=np.linspace(-1,1,nx);Z=np.linspace(CZ0,CZ1,nz_);V=[]
    for z in Z:
        u=(z-CZ0)/(CZ1-CZ0);rx=CX*np.interp(u,[0,.25,.6,.85,1],[.72,.90,1.,.95,.74])*.985
        for x in X:V.append(cp(x*rx*(.90 if brk else 1.),z,-.05 if brk else 0.))
    V=A(V);I_=V+up*.10;o=len(V);F=[(i*nx+j,i*nx+j+1,(i+1)*nx+j+1,(i+1)*nx+j) for i in range(nz_-1) for j in range(nx-1)]+[(o+i*nx+j,o+(i+1)*nx+j,o+(i+1)*nx+j+1,o+i*nx+j+1) for i in range(nz_-1) for j in range(nx-1)]
    F+=[(j+1,j,o+j,o+j+1) for j in range(nx-1)]+[((nz_-1)*nx+j,(nz_-1)*nx+j+1,o+(nz_-1)*nx+j+1,o+(nz_-1)*nx+j) for j in range(nx-1)];P[SH_].add(np.concatenate([V,I_]),F)
    def line(L_,w,part='seam',o=.0035,sub=4):
        Q=[]
        for (x0,z0),(x1,z1) in zip(L_,L_[1:]):Q+=[(x0+(x1-x0)*i/sub,z0+(z1-z0)*i/sub) for i in range(sub)]
        Q.append(L_[-1]);k=len(Q);ww=w*np.sin(np.linspace(.35,PI-.35,k));P[part].add(*tube([cp(x,z,o) for x,z in Q],np.stack([ww,ww*.45],1),up,6))
    if not brk:line([(0,.15),(0,0),(0,-.17)],.0075)
    for s in((1,-1) if not brk else ()):
        line([(s*.004,-.17),(s*.12,-.215),(s*.27,-.205),(s*.40,-.12)],.0085);line([(s*.40,-.12),(s*.43,.0),(s*.39,.11)],.0065);line([(s*.05,.16),(s*.17,.135),(s*.30,.15)],.0050);line([(s*.12,-.215),(s*.13,-.30),(s*.10,-.37)],.0060)
        # teal shock-gel blocks between collar and shoulder, and round the ribs
        c0=cp(s*.262,.165,.0);X1=M5@A([1.,0,0]);Zt=nz(M5@A([0,.75,1.]))
        plate(P,'dark',c0-Zt*.006,X1,Zt,[(-.066,-.062),(.066,-.062),(.066,.062),(-.066,.062)],.016);plate(P,'teal',c0+up*-.012,X1,Zt,[(-.054,-.050),(.054,-.050),(.054,.050),(-.054,.050)],.018)
        for e in(-.026,0,.026):Q=c0-up*.032+X1*e;P['teal2'].add(*tube([Q-Zt*.050,Q+Zt*.050],[.0036,.0036],up,5))
    # waist: grey plates in front, teal gel bands on the flanks, shell behind
    W=[L(0,.05),L(0,.9),L(1,.8),L(2,.7),L(3,.5)];wr=[(.300,.215),(.290,.205),(.292,.206),(.312,.222),(.345,.240)];P['dark'].add(*tube(W,wr,fw,36,False));wf=Surf(W,wr,fw)
    for t0,t1,a in((.10,1.05,.62),(1.15,2.10,.68),(2.20,3.2,.74)):panel(P,'grey',wf,[(t0,-PI/2-a*.72,-PI/2+a*.72),((t0+t1)/2,-PI/2-a,-PI/2+a),(t1,-PI/2-a*.86,-PI/2+a*.86)],.030,.036,None,k=11,sub=3)
    for s in(1,-1):
        for t0,t1 in((.45,1.35),(1.55,2.55),(2.75,3.8)):
            a0,a1=.82,1.95;panel(P,'teal',wf,[(t0,*sorted((-PI/2+s*a0,-PI/2+s*a1))),(t1,*sorted((-PI/2+s*a0,-PI/2+s*a1)))],.026,.030,None,k=11,sub=2)
            for e in np.linspace(a0+.14,a1-.14,5):strip(P,'teal2',wf,[(t0+.06,-PI/2+s*e),(t1-.06,-PI/2+s*e)],.0042,.030,.001,3)
        panel(P,SH_,wf,[(.1,*sorted((-PI/2+s*2.05,-PI/2+s*PI))),(3.9,*sorted((-PI/2+s*2.05,-PI/2+s*PI)))],.034,.040,None,k=9,sub=5)
    # pelvis
    pz=lambda x,y,z:pt[0]+hx@A([x,y,z]);P['shell'].add(*tube([pz(0,0,.075),pz(0,0,.045),pz(0,0,-.03),pz(0,0,-.09),pz(0,0,-.15)],[(.300,.215),(.322,.235),(.316,.232),(.225,.190),(.10,.12)],fw,32,False,.15))
    plate(P,'shell2',pz(0,-.236,-.015),hx@A([1.,0,0]),hx@A([0,.10,1.]),[(-.105,.065),(.105,.065),(.120,.010),(.050,-.120),(-.050,-.120),(-.120,.010)],.026,2.,peak=.012)
    # ---------------- arms
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;sh,el,h=g['sh'],g['el'],g['h'];u0=nz(el-sh);d=nz(h-el);yy=CM@A([0,1.,0])
        P['dark'].add(*tube([sh-u0*.02,sh+u0*.10,el-u0*.09,el,el+d*.09],[.150,.155,.118,.112,.118],fw,18));P['grey'].add(*tube([sh+u0*.150,sh+u0*.165,sh+u0*.285,sh+u0*.300],[.140,.158,.142,.128],fw,20,False,.2))
        # rounded pauldron: a closed dome over the shoulder, open only underneath, with an angular lower lip and a bolt in front
        ot=CM@A([s*1.,0,0]);uv=CM@A([0,0,1.]);ax=nz(ot*.80+uv*.66-u0*.22);fr_=nz(-yy-ax*(-yy@ax));sd_=np.cross(ax,fr_);C0=sh+ax*.012;m=28;aa=np.arange(m)*2*PI/m
        def dome(R_,th,k=(1.,1.10)):   # polar angle th from the axis, around angle a (0 = front)
            return [C0+(ax*cos(th)*.98+(fr_*cos(a)*k[1]+sd_*sin(a)*k[0])*sin(th))*R_*(1+.05*abs(cos(2*a))) for a in aa]
        g['dome']=(C0,ax,fr_,sd_)
        if brk:P['dark'].add(*tube([sh-ot*.06,sh+ot*.02,sh+ot*.09,sh+ot*.13],[.15,.17,.14,.07],yy,20,True));P['grey'].add(*tube([sh+ot*.10,sh+ot*.145],[.075,.06],yy,14,True))
        else:
            TH=[.05,.30,.60,.90,1.18,1.42,1.60,1.72];V=[]
            for th in TH:V+=dome(.232 if th<1.55 else .232-.10*(th-1.55),th)
            for th in TH[::-1]:V+=dome(.206,th)
            P['shell'].add(A(V),gridf(2*len(TH),m))
            V=[]   # the lower lame peeking out underneath
            for R_,th in((.214,1.60),(.222,1.74),(.214,1.92),(.196,1.92),(.194,1.62)):V+=dome(R_,th)
            P['shell2'].add(A(V),[(i*m+j,i*m+(j+1)%m,((i+1)%5)*m+(j+1)%m,((i+1)%5)*m+j) for i in range(5) for j in range(m)])
            bn=nz(ax*.36+fr_*.93);bq=C0+bn*.243;P['bolt'].add(*tube([bq-bn*.02,bq+bn*.012,bq+bn*.016],[.036,.036,.028],ax,14,False))
            for a_ in(.75,-.75):Q=[C0+(ax*cos(th)*.98+(fr_*cos(a_)*1.10+sd_*sin(a_))*sin(th))*.2355*(1+.05*abs(cos(2*a_))) for th in(.45,.75,1.05,1.35,1.55)];P['seam'].add(*tube(Q,[(v,v*.7) for v in(.0008,.0040,.0046,.0044,.0036)],ax,5))
        # big club forearm
        ob=nz(-g['n']+d*(g['n']@d));P['shell'].add(*tube([el+d*.035,el+d*.060,el+d*.150,el+d*.290,h-d*.055,h-d*.035],[(.118,.118),(.150,.152),(.178,.186),(.176,.182),(.142,.146),(.120,.124)],ob,26,False,.30));fs_=Surf([el+d*.060,el+d*.150,el+d*.290,h-d*.055],[(.150,.152),(.178,.186),(.176,.182),(.142,.146)],ob)
        plate(P,'shell2',el+d*.190+ob*.176,np.cross(-d,ob),-d,[(-.070,-.130),(.070,-.130),(.094,-.02),(.066,.120),(0,.155),(-.066,.120),(-.094,-.02)],.026,2.2,peak=.012);P['grey'].add(*tube([el-d*.045-u0*.0,el+d*.030],[.128,.122],ob,18,True))
        for a in(.9,2.4,4.2,5.4):strip(P,'seam',fs_,[(.3,a),(2.6,a)],[.0006,.0040,.0050,.0050,.0040,.0006],.0025)
        if ck>.45:   # late cracks run down the forearms
            q_=min(1.,(ck-.45)/.35);rs=np.random.RandomState(3+(Ls=='L'))
            for a,t0 in((1.0,2.75),(2.1,2.5),(4.6,2.7)):
                m_=3+int(5.99*q_);L_=[(t0-.30*i,a+.10*i*(1 if a<2 else -1)*.6+rs.uniform(-.13,.13)) for i in range(9)][:m_];n_=5*(m_-1)+1;ww=.0105*(.6+.4*q_)*(1+.6*float(p.get('heat',.2)))*np.linspace(1,0,n_)**.6*(1+.2*np.sin(np.arange(n_)*2.1))+.0005;strip(P,'cr',fs_,L_,ww,.004,.003);strip(P,'crw',fs_,L_,ww*.42,.003,.0062)
            xo=np.cross(-d,ob);hz=float(p.get('heat',.2))   # and break across the guard plate he hides behind
            def FP_(a,q,o):w_=.182*sin(a);return el+d*q+xo*w_*(1 if Ls=='L' else -1)+ob*((.2135 if abs(w_)<.088 else .186*cos(a))+o)
            for t0,Q in((0.,((.80,.06),(.52,.10),(.40,.15),(.13,.18),(.20,.235),(-.10,.275),(-.24,.335))),(.25,((.13,.18),(-.20,.165),(-.42,.115),(-.78,.095))),(.40,((.20,.235),(.44,.262),(.58,.32),(.86,.33))),(.55,((-.10,.275),(-.40,.255),(-.72,.29),(-1.0,.275)))):
                gq=min(1.,max(0.,(q_-t0)/.40))
                if gq<=0:continue
                m_=len(Q);cut=max(1.05,1+(m_-1)*gq);K_=[i for i in range(m_) if i<=cut-1];fr2=cut-1-K_[-1];q2=[Q[i] for i in K_]
                if fr2>.02 and K_[-1]+1<m_:u_,v_=Q[K_[-1]],Q[K_[-1]+1];q2.append((u_[0]+(v_[0]-u_[0])*fr2,u_[1]+(v_[1]-u_[1])*fr2))
                if len(q2)<2:continue
                ww=np.array([.0092 if (i or t0) else .002 for i in range(len(q2))])*np.linspace(1.1,.7,len(q2))*(.75+.35*q_+.4*hz);ww[-1]=.0015
                P['cr'].add(*tube([FP_(a_,b_,.004) for a_,b_ in q2],np.stack([ww,ww*.45],1),ob,6));P['crw'].add(*tube([FP_(a_,b_,.011) for a_,b_ in q2],np.stack([ww*.5,ww*.25],1),ob,6))
        P['dark'].add(*tube([h-d*.060,h+d*.010],[(.112,.112),(.100,.090)],ob,16,False))
        if ck>.30 and Ls=='L' and p.get('wr',0.)>0:   # the wrist seam Brant breaks
            pass
        fn=nz(g['f']);nn=nz(g['n']-fn*(g['n']@fn));cu={'fist':1.,'open':.12,'claw':.42,'relax':.6}.get(p['k'+Ls],1.) if isinstance(p['k'+Ls],str) else float(p['k'+Ls]);knuckles(P,G,g,h+fn*.135,fn,nn,1.72,cu,Ls=='L',None);g['palm']=h+fn*.165+nn*.110;g['knuck']=h+fn*.300;g['cuff']=h-d*.06;g['xh']=np.cross(fn,nn)*(1 if Ls=='L' else -1)
    # ---------------- legs
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;ft=G['RT']@A([0,-1.,0]);hj,kn,an_=g['hj'],g['kn'],g['an'];td=nz(kn-hj);sd_=nz(an_-kn);kf=nz(kn-(hj+an_)/2+ft*.25);kf=nz(kf-td*(kf@td));P['dark'].add(*tube(curve3(hj,kn,an_,13,.2),np.interp(np.linspace(0,1,13),[0,.3,.5,.8,1],[.165,.150,.120,.105,.095]),ft,16))
        P['shell'].add(*tube([hj+td*.045,hj+td*.080,hj+td*.200,kn-td*.130,kn-td*.105],[(.170,.170),(.196,.196),(.202,.202),(.158,.164),(.138,.142)],kf,24,False,.30));x1=np.cross(td,kf)
        ps=Surf([hj+td*.080,hj+td*.200,kn-td*.130],[(.196,.196),(.202,.202),(.158,.164)],kf);strip(P,'seam',ps,[(.1,PI/2-s*.75),(1.9,PI/2-s*.55)],[.0006,.004,.005,.005,.004,.0006],.0025);strip(P,'seam',ps,[(1.45,PI/2+a) for a in(-.9,-.3,.3,.9)],.0045,.0025,.002,3)
        bz=nz(-td-sd_);plate(P,'shell2',kn+kf*.112,x1,bz,[(-.070,-.115),(.070,-.115),(.108,-.02),(.080,.100),(-.080,.100),(-.108,-.02)],.050,2.4,peak=.022)
        for e in(-1,1):P['grey'].add(*tube([kn+x1*e*.105,kn+x1*e*.140],[.066,.056],kf,14,False))
        f2=nz(kf-sd_*(kf@sd_));P['shell'].add(*tube([kn+sd_*.085,kn+sd_*.110,kn+sd_*.215,an_-sd_*.105,an_-sd_*.080],[(.128,.132),(.154,.162),(.164,.176),(.134,.138),(.116,.118)],f2,24,False,.30))
        plate(P,'shell2',kn+sd_*.225+f2*.172,np.cross(sd_,f2),-sd_,[(-.056,-.125),(.056,-.125),(.080,.03),(.056,.105),(-.056,.105),(-.080,.03)],.018,2.6,peak=.010)
        P['teal'].add(*tube([an_-sd_*.085,an_-sd_*.075,an_-sd_*.030,an_-sd_*.020],[(.112,.116),(.124,.128),(.124,.128),(.112,.116)],f2,22,False))
        f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];k=1.70;tb=lambda L_,part,sq=.45:P[part].add(*tube([so+f*x*k+uu*z*k for x,z,_,_ in L_],[(w*k,h*k) for _,_,w,h in L_],uu,20,True,sq))
        tb(((-.085,.045,.060,.045),(-.03,.055,.070,.055),(.055,.052,.074,.052),(.090,.044,.072,.044)),'shell');tb(((.075,.040,.076,.040),(.130,.036,.074,.036),(.180,.026,.058,.025)),'shell2');P['teal'].add(*tube([so+f*.062*k+uu*.050*k,so+f*.074*k+uu*.046*k],[(.078*k,.054*k),(.077*k,.050*k)],uu,20,False,.45))
        P['dark'].add(*tube([so+f*x*k+uu*.010*k for x in(-.095,0,.10,.185)],[(w*k,.012*k) for w in(.060,.076,.080,.056)],uu,16,True,.5))
    # ---------------- overload cracks: born on his ribs, forking outwards. ck 0..1
    if ck>0:
        ht=float(p.get('heat',.2));wm=(1.+.75*ht)*np.interp(ck,[.1,.3,.6,.85,1.],[.85,1.,1.15,1.6,1.9]);cw=min(.80,.34+.12*ck+.32*ht);bo=-.05 if brk else 0.;roots=[k for k,q in enumerate(KNET) if q[3]==0];nr=1 if ck<.15 else 4 if ck<.46 else 99
        def seam_(Q,w_,n_=6):   # one molten fissure: dark lip, orange body, white-hot middle
            for part,kk,o in(('crd',1.24,.0004),('cr',1.,.0052),('crw',cw,.0084)):P[part].add(*tube([cp(x,z,o+bo) for x,z in Q],np.stack([w_*kk,w_*kk*.10+.0004],1),up,n_))
        wk=np.interp(ck,[.1,.3,.6,.85,1.],[.72,.95,.98,1.20,1.45])*(1+.38*ht)
        for N_,b_ in((KNET,0.),(KNET2,.50)):   # from stage three it covers both sides of the chest
            if ck<=b_:continue
            for kb,(B,b0,w,dep) in enumerate(N_):
                if b_==0 and dep==0 and roots.index(kb)>=nr:continue
                if dep==1 and ck<.30 or dep>1 and ck<.80:continue
                if b_==0 and nr<99 and dep>0 and next(j for j in roots if j>=kb) not in roots[:nr]:continue
                seg=np.linalg.norm(np.diff(B,axis=0),axis=1);cum=np.concatenate([[0],np.cumsum(seg)]);full=cum[-1];g_=ck-b_
                m_=min(full,.20 if ck<.15 else (.16+1.05*max(0,ck-.15) if dep==0 else 1.15*max(0,ck-.28-.05*dep)) if b_==0 else 1.9*max(0,g_-.06*dep))
                if m_<.012:continue
                q=np.linspace(0,m_,max(4,int(m_/.016)));Q=np.stack([np.interp(q,cum,B[:,k]) for k in(0,1)],1);u=q/m_;W_=w*wk*(1. if dep==0 else .8)*(1.7 if .10<ck<.15 else 1.)*(1-u)**.55*(1+.18*np.sin(np.arange(len(q))*2.4))+.0006;seam_(Q,W_)
        if ck>.88:   # stage four: whole flakes are open
            q_=min(1.,(ck-.88)/.10);rs=np.random.RandomState(44)
            for i in range(15):
                x0,z0=rs.uniform(-.36,.36),rs.uniform(-.30,.13);n_=rs.randint(5,7);a_=np.sort(rs.uniform(0,2*PI,n_));rr=rs.uniform(.022,.050)*q_*rs.uniform(.7,1.2,n_)
                for part,k_,o in(('crd',1.18,.0020),('cr',1.,.0060),('crw',.62,.0092)):V=[cp(x0+cos(a)*b*k_,z0+sin(a)*b*k_*.8,o+bo) for a,b in zip(a_,rr)];P[part].add(A(V+[cp(x0,z0,o+bo+.002)]),[(i_,(i_+1)%n_,n_) for i_ in range(n_)])
        G['core']=cp(.105,-.115,.02+bo)
        if ck>.50 and not brk:   # over the shoulders
            q_=min(1.,(ck-.50)/.32)
            for Ls in'LR':
                C0,ax,fr_,sd_=G[Ls]['dome'];rs=np.random.RandomState(8+(Ls=='L'))
                for a0,t0 in((.25,1.45),(-.65,1.40),(1.05,1.35)):
                    m_=3+int(4.99*q_);Q=[];a_=a0
                    for i in range(m_):th=t0-.17*i;a_+=rs.uniform(-.24,.24);Q.append(C0+(ax*cos(th)*.98+(fr_*cos(a_)*1.10+sd_*sin(a_))*sin(th))*.2365*(1+.05*abs(cos(2*a_))))
                    ww=.0105*wm*.72*np.linspace(1,.05,m_)**.7
                    for part,kk,o in(('crd',1.2,-.001),('cr',1.,.0025),('crw',cw,.005)):P[part].add(*tube([v+nz(v-C0)*o for v in Q],np.stack([ww*kk,ww*kk*.3+.0004],1),ax,6))
        if ck>.62:   # down the belly
            q_=min(1.,(ck-.62)/.30)
            for a0,s_ in((-.42,1),(.10,-1),(.50,1),(-.05,1)):
                m_=3+int(4.99*q_);L_=[(3.7-.42*i,-PI/2+a0+.11*(i%2)*s_+.03*i*s_) for i in range(m_)];n_=5*(m_-1)+1;ww=.0095*wm*.8*np.linspace(1,.05,n_)**.6;strip(P,'cr',wf,L_,ww,.004,.040);strip(P,'crw',wf,L_,ww*cw,.003,.0432)
        if ck>.55:   # it climbs over helm and mask, and along the jaw
            q_=min(1.,(ck-.55)/.35)
            for s,L_ in((1,((.30,.95),(.48,.80),(.66,.95),(.86,.70))),(-1,((.34,.30),(.52,.44),(.70,.30)))):
                n_=2+int(2.99*q_);Q=[H_(hk(z,b,1.030)) for z,b in L_[:n_]]
                if len(Q)>1:P['cr'].add(*tube(Q,[(v,v*.4) for v in np.linspace(.0085,.0015,len(Q))],HM@A([0,-1.,0]),6));P['crw'].add(*tube([H_(hk(z,b,1.042)) for z,b in L_[:n_]],[(v,v*.4) for v in np.linspace(.0040,.0008,len(Q))],HM@A([0,-1.,0]),6))
        if ck>.86:   # the jaw seam itself
            q_=min(1.,(ck-.86)/.10)
            for sg in(1,-1):
                J_=[(-.22,.66),(-.36,.60),(-.46,.63),(-.60,.52),(-.71,.50),(-.82,.40),(-.94,.40),(-1.00,.24),(-1.04,.0)];kk_=[1.03,1.03,1.03,1.03,1.05,1.10,1.115,1.115,1.115];ww=q_*np.array([.001,.008,.0115,.0125,.0140,.0150,.0150,.0140,.0130])
                for part,kk,o in(('cr',1.,.006),('crw',.60,.020)):P[part].add(*tube([H_(hk(z,sg*b,k+o)) for (z,b),k in zip(J_,kk_)],np.stack([ww*kk,ww*kk*.4],1),HM@A([0,-1.,0]),6))
    return G,ac.end()
KRAG=Fig(KG,KGM,krag,KGI,('shell2','bolt'),0);KRAGB=Fig(KG,KGM,krag,KGI,('shell2','bolt'),0,brk=1)   # the same giant with his outer shell blown off
kbase=dict(HL=(.62,-.12,-.72),HR=(-.62,-.12,-.72),nL=(-1.,.25,0),nR=(1.,.25,0),kL='fist',kR='fist',FL=(.30,-.06,0),FR=(-.30,.06,0),fyL=.35,fyR=-.35,eL=(.8,.8,-.2),eR=(-.8,.8,-.2),bend=.26,hp=-.05,hip=(0,.03,-.06),wt=1.,cen=1.1)
