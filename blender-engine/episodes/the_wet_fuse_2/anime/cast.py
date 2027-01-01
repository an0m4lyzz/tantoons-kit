# COLE and ZARA, built to the user's sheets. Pure numpy: pose in, meshes out.
# A character faces -Y, +X is its own left.
import numpy as np,math
import rig
from rig import tube,shell,sphere,curve3,Surf,strip,plate,collar,hsec,headparts,blade,hcap,yoke,shoe2,hand2,chinshade,body,gridf,nz,RX,RY,RZ,A,soots,scoop,ribbon,bareArm,panel
from geo import Mesh,mat,tris,join,Build,MN,MT,lin
from math import sin,cos,pi
PI=pi;DOWN=A([0,0,-1.])
rig.D0.update(grav=DOWN.copy())
# ---------------------------------------------------------------- palette: exact hexes from the brief (hex = lit side unless the sheet shows it as the dark side)
for n_,a_,b_ in(('c','#F9C595','#D4935F'),('z','#FCE0CB','#DDA78E')):
    mat(n_+'face',a_,b_,soft=.55,tex=1,recv=0,rim=.25);mat(n_+'skin',a_,b_,soft=.10,recv=.05,rim=.45);mat(n_+'neck',a_,b_,soft=.1,recv=0,rim=.2);mat(n_+'line',b_,b_,soft=1,recv=0,rim=0);mat(n_+'shade',b_,b_,soft=1,recv=0,rim=0)
mat('nink','#0D0D12','#0D0D12',soft=1,recv=0,rim=0)
mat('chair','#2B2D38','#18181B',soft=.08,rim=.22);mat('cshine','#6a6f84','#4b5061',soft=.3,rim=0);mat('chair2','#18181B','#121215',rim=0)
mat('crash','#F8FAFC','#bcc6dd',rim=0);mat('crash2','#b6c0d8','#9aa5c2',rim=0);mat('cjack','#2563EB','#1a449f',soft=.05,rim=.35);mat('cjin','#1b439c','#143273',rim=0);mat('croll','#6b98f5','#4470cf',rim=.2);mat('cseam','#173a8a','#122e6e',rim=0);mat('czip','#aab4c4','#7d889b',rim=.2)
mat('cshort','#2c3b52','#1E293B',rim=.35);mat('cshort2','#17202e','#111824',rim=0);mat('cboot','#28344a','#1b2434',rim=.35);mat('cboot2','#141c29','#0f151f',rim=.1);mat('csole','#FACC15','#c99a0d',rim=.1);mat('clace','#4a5872','#36425a',rim=0)
mat('csteel','#64748B','#3f4b5e',gloss=.55,rim=.55);mat('csteel2','#4b586b','#333d4c',rim=.3);mat('cchar','#1c2333','#141926',rim=0);mat('cburn','#1b2f63','#14234b',rim=0)
mat('steelc','#64748B','#3d4859',gloss=.75,rim=.55)
mat('zhair','#E2E8F0','#aab5cf',soft=.10,rim=.12);mat('zhair2','#a4afca','#8d99b8',soft=.1,rim=0);mat('zshine','#ffffff','#E2E8F0',soft=.3,rim=0);mat('ztie','#27272A','#17171a',rim=.3)
mat('zvest','#DC2626','#94191c',soft=.05,rim=.25);mat('zvest2','#8d181b','#6b1215',rim=0);mat('ztail','#DC2626','#9c1a1d',soft=.05,rim=.25);mat('ztailin','#8a171a','#661013',rim=0);mat('zzip','#9ea3ad','#737884',rim=.2)
mat('zsuit','#36363b','#212124',soft=.05,rim=.60);mat('zsuit2','#18181a','#121214',rim=0);mat('zpad','#424248','#2a2a2e',rim=.4);mat('zboot','#2b2b2f','#19191b',rim=.55);mat('zboot2','#3d3d43','#26262a',rim=.35);mat('zbuck','#9a9fa9','#6d727d',rim=.3)
mat('zbrass','#F59E0B','#a8620a',gloss=.5,soft=.04,rim=.5);mat('zbrass2','#a5640c','#78350F',rim=.2);mat('zjoint','#3a2a1c','#251a11',rim=.2);mat('zvent','#FB923C',em=1,k=1.25);mat('zventw','#FFE3B8',em=1);mat('zglove','#232327','#151517',rim=.45);mat('zscuff','#5c1013','#470c0e',rim=0)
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
# ================================================================ COLE
CO=dict(name='cole',hipz=.935,th=.434,sh=.420,torso=.492,neck=.070,nw=1.00,ua=.276,fa=.254,shx=.200,hx=.092,head=.139,hs=.98,fs=.98)
_cp='skin neck line nshade nink hair hair2 shine rash rash2 jack jin roll seam zip short short2 boot boot2 sole lace steel steel2 char burn'.split()
COM=dict(head='cface',**{k:'c'+k for k in _cp});COM.update(nshade='cshade',nink='nink')
COI=dict(nshade=0,nink=0,line=0,shine=0,hair2=0,rash2=0,jin=0,seam=0,zip=.4,short2=0,boot2=.5,sole=.65,lace=.3,steel=.8,steel2=.4,char=0,burn=0,skin=.95,roll=.8)
CH_=[]   # hair: (4 curve points, width, facing). Tips traced from the sheet, front view
def _c(x,z,cx,cz,w,y=.0,rx=.42,rz=.62,f=(0,-1,.2)):CH_.append((((x*rx,-.10,rz),(x*.62,-.20,rz+.30*(z>.6)),(cx,-.12+y,cz),(x,y,z)),w,f))
for a in((.24,1.60,.02,1.40,.24,.02),(-.51,1.64,-.62,1.26,.27,.05),(.92,1.13,.70,1.26,.22,-.06),(-1.08,1.22,-.86,1.02,.27,.02),(-1.25,.50,-1.02,.76,.25,-.02),(1.10,.70,.92,.92,.23,-.04),(1.16,.31,1.00,.56,.22,-.02),(1.02,.03,.94,.30,.20,.02),(-1.07,.02,-.97,.34,.21,.02),(-.90,-.10,-.86,.20,.16,-.10)):_c(*a)
for x,z,w in((-.86,1.36,.28),(-.36,1.52,.30),(.18,1.50,.30),(.66,1.32,.28)):CH_.append((((x*.4,.10,.70),(x*.8,.16,1.10),(x*.95,.34,z-.10),(x,.58,z)),w,(0,-1,.3)))
for x,z,w in((-.84,1.02,.27),(-.30,1.14,.30),(.28,1.16,.30),(.82,.98,.27)):CH_.append((((x*.5,.30,.76),(x*.9,.58,1.02),(x*1.04,.88,z-.04),(x*1.12,1.12,z-.24)),w,None))
for x,z,w in((-.86,.44,.25),(-.44,.42,.28),(.0,.38,.29),(.44,.42,.28),(.86,.44,.25)):CH_.append((((x*.7,.42,.72),(x*1.0,.80,.72),(x*1.06,1.0,.50),(x*1.12,1.10,z-.12)),w,None))
for x,w in((-.62,.21),(-.22,.23),(.20,.23),(.60,.21)):CH_.append((((x*.9,.46,.30),(x*1.05,.78,.16),(x*1.02,.80,-.18),(x*.96,.66,-.52)),w,None))
for s_ in(-1,1):CH_.append((((s_*.46,.10,.60),(s_*.80,.14,.56),(s_*.94,.30,.26),(s_*.86,.44,-.10)),.20,None));CH_.append((((s_*.44,-.30,.66),(s_*.78,-.42,.60),(s_*.80,-.44,.22),(s_*.665,-.42,-.34)),.125,None))
CB=[(-.30,.78,-.52,.34,-.670,-.20,.165),(-.30,.86,-.44,.44,-.520,.02,.150),(-.06,.90,-.13,.44,-.085,-.22,.215),(.14,.88,.20,.42,.170,.02,.170),(.32,.86,.42,.44,.470,-.02,.165),(.36,.78,.56,.30,.665,-.26,.150)]   # bangs: root x,z  middle x,z  tip x,z  width. The brow line stays clear of the eyes
CS_=[(-2.10,.30,.50,.030),(-1.98,.26,.52,.040),(-1.86,.34,.50,.018),(-1.60,.24,.46,.036),(-1.48,.32,.48,.018),(-1.22,.28,.52,.036),(-1.10,.32,.50,.024)]   # pale strokes on the crown: angle, from, to, width
def cuffcoil(P,part,c0,c1,up,R,turns,n,r):   # links wound round the shackle
    ax=nz(c1-c0);u=nz(up-ax*(up@ax));v=np.cross(ax,u)
    pt=lambda a,k:c0+(c1-c0)*k+(u*cos(a)+v*sin(a))*R
    for i in range(n):
        k=(i+.5)/n;a=2*PI*turns*k;c=pt(a,k);t=nz(pt(a+.05,k+.05/(2*PI*turns))-c);o=nz(c-(c0+(c1-c0)*k));w=np.cross(t,o);X,Y=(w,o) if i%2 else (nz(o*.75+w*.66),nz(w*.75-o*.66));P[part].add(*linkmesh(c,t,X,Y,.0300,.0165,r))
def linkmesh(c,t,x,n,L=.036,W=.020,r=.0070,m=6,k=12):   # one oval chain link: half length L along t, half width W along x
    a=np.arange(k)*2*PI/k;s_=L-W;C=c+t*(np.cos(a)*W+np.sign(np.cos(a))*s_)[:,None]+x*(np.sin(a)*W)[:,None];O=nz(t)*0+(t*np.cos(a)[:,None]+x*np.sin(a)[:,None]);b=np.arange(m)*2*PI/m;V=C[:,None]+r*(O[:,None]*np.cos(b)[None,:,None]+n*np.sin(b)[None,:,None]);return V.reshape(-1,3),LF
LF=[(i*6+j,((i+1)%12)*6+j,((i+1)%12)*6+(j+1)%6,i*6+(j+1)%6) for i in range(12) for j in range(6)]
def cole(ac,p,dmg=0):   # dmg 1: burnt shoulder. dmg 2: and a charred, torn hem
    rig.ZW=JAWK;c=CO;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);ears(P,G,r,'line');fr_=p.get('front',1.);chinink(P,G,r,JAWK,fr_);chinshade(P,'nshade',G,c,1.10,.36);wv=p['wind'];wt=p['wt'];g_=p['grav'];flo=p.get('flo',0.)
    hcap(P,G,r,'hair',1.03,lambda b:(-.52 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.62,.56,.10,-.10,-.52])))
    hs_=hairshell(P,'hair',G,r,lambda b:np.interp(sin(b),[-1,-.5,0,1],[.50,.46,.22,-.05]),1.30,1.04,.22)
    sag=lambda i:wv*(.070+.045*sin(i*2.1+wt)+.10*flo)
    for i,(q,w,fc) in enumerate(CH_):flame(P,G,r,q,w,'hair',.46 if fc is None else .66,sag(i),None,fc,(1.,1.02,.86,.54,.26,.0))
    for i,(x0,z0,x1,z1,x2,z2,w) in enumerate(CB):
        h_=lambda z,x,k:(lambda b:hsec(z,b)*A([k,k,1.]))(-PI/2+math.asin(max(-.97,min(.97,x/np.interp(z,*JAWK)))))
        q=(h_(z0,x0,1.02),h_(z0*.55+z1*.45+.10,x0*.4+x1*.6,1.26),h_(z1,x1,1.22),h_(z2,x2,1.075));flame(P,G,r,q,w,'hair',.24,sag(i+30)*.55,None,(x2*.7,-1,.1),(1.05,1.10,.92,.56,.26,.0))
    for b_,f0,f1,w in CS_:
        X=A([hs_(f0+(f1-f0)*u_,b_+.10*u_)*1.012 for u_ in np.linspace(0,1,7)]);X=(X*r)@G['HM'].T+G['hc'];rr=w*r*np.array([.05,.55,1.,.9,.6,.3,.02]);P['shine'].add(*tube(X,np.stack([rr,rr*.10],1),nz(X[3]-G['hc']),6))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.026]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2-s*a
    # ---- neck and collar bones
    fo=CM@A([0,-.012,0]);P['skin'].add(*tube([pt[4]+fo,pt[5]+fo,pt[6]+fo,ex+fo],[(.140,.094),(.150,.094),(.126,.066),(.072,.052)],fw,30,False))
    for s in(1,-1):
        a=G['ch']+CM@A([s*.042,-.006,.012]);b=G['L' if s>0 else 'R']['sh']+CM@A([-s*.030,.000,.016]);P['skin'].add(*tube([a,(a+b)/2+CM@A([0,.000,.004]),b],[(.040,.052),(.044,.060),(.040,.054)],fw,16))
        a=G['ch']+CM@A([s*.018,-.068,-.012]);P['line'].add(*tube([a,a+CM@A([s*.048,-.004,.006]),a+CM@A([s*.098,.020,.012])],[(.0020,.003),(.0036,.003),(.0006,.001)],fw,6))
        a=G['ch']+CM@A([s*.034,-.060,.052]);P['line'].add(*tube([a,a+CM@A([-s*.006,-.008,-.026]),a+CM@A([-s*.018,-.010,-.050])],[(.0006,.001),(.0026,.003),(.0006,.001)],fw,6))
    # ---- white rashguard, longer than the jacket
    tp=[L(0,-.42),L(0,-.1),L(0,.4),pt[1],pt[2],pt[3],pt[4],pt[5],L(5,.78)];tr=A([(.150,.112),(.147,.109),(.137,.102),(.133,.099),(.133,.099),(.143,.108),(.155,.117),(.160,.114),(.146,.096)])
    v_,f_=tube(tp,tr,fw,36,False);P['rash'].add(*scoop(v_,f_,36,L(5,.78),CM@A([0,0,1.]),CM@A([0,-1.,0]),.040));ts=Surf(tp,tr,fw)
    for s in(1,-1):strip(P,'rash2',ts,[(6.0,an(s,.12)),(5.6,an(s,.40)),(5.8,an(s,.74))],[.0006]*3+[.0044]*5+[.0008]*3,.002);strip(P,'rash2',ts,[(1.1,an(s,.46)),(2.0,an(s,.18)),(2.3,an(s,.05))],[.0006]*3+[.0050]*5+[.0006]*3,.002);strip(P,'rash2',ts,[(3.2,an(s,.40)),(2.5,an(s,.22))],[.0006,.003,.0045,.004,.002,.0006],.002)
    strip(P,'rash2',ts,[(.35,a) for a in np.linspace(-PI,PI,17)],.0018,.002,.001,2)
    # ---- cropped cobalt jacket, open, zip edges, stand collar
    JP=[L(0,.80),L(1,.10),pt[2],L(2,.9),L(3,.85),L(4,.8),L(5,.72),pt[6]+CM@A([0,0,.010]),ex+CM@A([0,0,-.006])];jr=A([(.166,.128),(.170,.131),(.176,.138),(.183,.143),(.188,.146),(.187,.142),(.176,.128),(.146,.114),(.104,.096)]);op=A([.50,.50,.50,.52,.55,.57,.62,1.05,1.40])+.06*min(1.,float(np.linalg.norm(wv))*1.6)+.22*flo*A([1,.9,.7,.5,.3,.15,0,0,0])
    v_,f_=shell(JP,jr,-PI/2+op-2*PI,-PI/2-op,.013,fw,40)
    if dmg>1:v_=rig.ragged(v_,len(JP),80,0,nz(JP[1]-JP[0]),.020,5)
    P['jack'].add(v_,f_);P['jin'].add(*shell(JP[1:] if dmg>1 else JP,(jr-.0155)[1:] if dmg>1 else jr-.0155,(-PI/2+op-2*PI)[1:] if dmg>1 else -PI/2+op-2*PI,(-PI/2-op)[1:] if dmg>1 else -PI/2-op,.004,fw,40));sf=Surf(JP,jr,fw);o_=lambda t:float(np.interp(t,range(9),op))
    for s in(1,-1):
        strip(P,'zip',sf,[(t,an(s,o_(t)+.045)) for t in(.12,1.,2.,3.,4.,5.,6.,7.)],.0062,.006,.002,3)
        strip(P,'seam',sf,[(.62,an(s,a)) for a in np.linspace(o_(.6)+.10,PI-.02,14)],.0020,.002,.001,2)
        strip(P,'seam',sf,[(5.0,an(s,o_(5)+.12)),(5.35,an(s,1.05)),(5.6,an(s,1.45))],.0020,.002,.001,4);strip(P,'seam',sf,[(4.75,an(s,o_(5)+.12)),(5.10,an(s,1.05)),(5.35,an(s,1.45))],.0014,.002,.001,4)   # yoke seams
        strip(P,'seam',sf,[(3.95,an(s,.76)),(4.15,an(s,1.22))],[.004]*2+[.0062]*2+[.004]*2,.003,.001);strip(P,'seam',sf,[(1.3,an(s,.80)),(2.5,an(s,1.12))],[.004]*2+[.0058]*2+[.004]*2,.003,.001)
        strip(P,'seam',sf,[(.7,an(s,1.62)),(4.2,an(s,1.60))],.0014,.002,.001,4);strip(P,'seam',sf,[(.7,an(s,2.45)),(4.9,an(s,2.35))],.0016,.002,.001,4);strip(P,'seam',sf,[(4.9,an(s,2.0)),(4.9,an(s,2.6)),(4.9,an(s,PI))],.0018,.002,.001,4)
    if dmg>1:
        q=np.random.RandomState(8);a_=np.linspace(o_(0)+.02,2*PI-o_(0)-.02,34)
        for i in range(33):strip(P,'char',sf,[(.0,an(1,a_[i])),(.10+q.uniform(.10,.95),an(1,(a_[i]+a_[i+1])/2)),(.0,an(1,a_[i+1]))],[.0170,.0170,.013,.0075,.0010,.0010,.0010,.0075,.013,.0170,.0170],.0025,.0012,5)
    collar(P,'jack','jin','zip',ex+CM@A([0,.006,-.016]),CM,(.088,.082),(.122,.104),.098,2.42,.026,.012,.020)
    for s in(1,-1):
        g=G['L' if s>0 else 'R'];a=G['ch']+CM@A([s*.056,.010,.010]);b=g['sh']+CM@A([-s*.008,.004,.026]);P['jack'].add(*tube([a,(a+b)/2+CM@A([0,.002,.006]),b],[(.042,.080),(.050,.090),(.056,.084)],fw,18,False))
    if dmg:
        for t0,a0,t1,a1,w in((5.75,1.10,5.05,1.42,.030),(5.35,1.02,4.75,1.24,.018),(5.9,1.36,5.45,1.62,.017)):strip(P,'burn',sf,[(t0,an(-1,a0)),(t0*.5+t1*.5,an(-1,a0*.5+a1*.5+.05)),(t1,an(-1,a1))],w*A([.10,.55,.70,1.,.82,.95,.70,.74,.45,.38,.05]),.003,.0035,5)
    G['collar']=ex;G['cM']=CM;G['cp']=lambda x,z,o=0.,q=[v.copy() for v in tp],R_=tr.copy():_front(q,R_,fw,CM,x,z,o)
    # ---- cargo shorts
    P['short'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.052,.030,.0,-.030,-.062,-.090,-.104)],[(.139,.104),(.149,.111),(.158,.116),(.165,.119),(.146,.106),(.090,.074),(.02,.02)],fw,28,False))
    w_=[pt[0]+hx@A([0,0,z]) for z in(.024,.052)];ws=Surf(w_,[(.151,.113),(.140,.105)],fw);strip(P,'short2',ws,[(.1,a) for a in np.linspace(-PI,PI,17)],.0018,.002,.001,2)
    P['short2'].add(*tube([pt[0]+hx@A([0,-.118,.022]),pt[0]+hx@A([0,-.121,-.024]),pt[0]+hx@A([0,-.106,-.060])],[.0012,.0030,.0010],hx@A([0,-1.,0]),6))
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);H=g['h'];q=curve3(g['sh'],g['el'],H,17,.24);uq=np.linspace(0,1,17)[4:];aq=np.interp(uq,[0,.10,.20,.36,.47,.54,.64,.80,1],[.066,.076,.072,.060,.052,.049,.055,.044,.034]);P['skin'].add(*tube(q[4:],np.stack([aq*.94,aq],1),CM@A([s*1.,.2,0]),20));u0=nz(g['el']-g['sh'])
        # rolled jacket sleeve
        qa=lambda k:A([np.interp(k,range(17),q[:,e_]) for e_ in range(3)]);sq=[g['sh']+CM@A([-s*.018,0,.006]),qa(.9),qa(2.6),qa(4.4),qa(5.8),qa(6.8)];sr=[(.074,.080),(.080,.089),(.081,.088),(.077,.081),(.074,.077),(.071,.074)];P['jack'].add(*tube(sq,sr,fw,22));ss=Surf(sq,sr,fw)
        P['roll'].add(*tube([qa(k) for k in(5.7,5.85,6.6,7.5,7.7)],[(.070,.073),(.0775,.0805),(.0795,.0825),(.0755,.0785),(.066,.069)],fw,22,False))
        strip(P,'seam',ss,[(2.2,.3),(2.6,1.2),(2.3,2.2)],[.0006,.002,.0036,.0042,.0036,.0022,.0016,.0012,.0010,.0008,.0006],.002);strip(P,'seam',ss,[(3.6,3.6),(3.2,4.6),(3.7,5.6)],[.0006,.002,.0036,.0042,.0036,.0022,.0016,.0012,.0010,.0008,.0006],.002)
        e1=nz(-g['n']+d*(g['n']@d));P['line'].add(*tube([g['el']+d*.050+e1*.048,g['el']+d*.090+e1*.047,g['el']+d*.135+e1*.040],[(.0006,.001),(.0026,.002),(.0006,.001)],e1,6))
        if Ls=='L':   # gunmetal shackle, two heavy rims, links wound round it
            ue=e1;b=lambda z,R_,w,pr:P[pr].add(*tube([H-d*(z+w),H-d*(z+w-.004),H-d*(z-w+.004),H-d*(z-w)],[R_*.90,R_,R_,R_*.90],ue,18,False))
            P['steel2'].add(*tube([H-d*.158,H-d*.040],[.052,.046],ue,16,False));b(.146,.0665,.019,'steel');b(.052,.0590,.017,'steel');cuffcoil(P,'steel',H-d*.124,H-d*.074,ue,.0610,2.0,15,.0066)
            for z,R_ in((.146,.0665),(.052,.0590)):
                for a in(.4,2.5,4.6):v=np.cross(d,ue);P['steel2'].add(*sphere(H-d*z+(ue*cos(a)+v*sin(a))*R_,(.0075,)*3,CM,5,8))
            G[Ls]['cuff']=H-d*.098+ue*.062
        else:G[Ls]['cuff']=H-d*.10
        fn=nz(g['f']);nn=nz(g['n']-fn*(g['n']@fn));hand2(P['skin'],P['skin'],H+fn*.030,fn,nn,c['hs'],p['k'+Ls],Ls=='L','C'+Ls,1.05);G[Ls]['palm']=H+fn*.042+nn*.036;G[Ls]['knuck']=H+fn*.080
        # ---- legs: wide shorts to the knee, bare shin, boot
        an_=g['an'];u=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);ft=nz(ft-u*(ft@u)+f*.35);x=nz(np.cross(f,uu))
        pp=curve3(g['hj'],g['kn'],an_+u*.10,17,.26);kr=np.interp(np.linspace(0,1,17),[0,.30,.46,.54,.70,.86,1],[.070,.066,.057,.053,.060,.047,.041]);P['skin'].add(*tube(pp[SK0:],np.stack([kr*.94,kr],1)[SK0:],ft,18))   # skin starts under the shorts, so it can never poke through at the hip
        kn_f=nz(g['kn']-(g['hj']+an_)/2+ft*.10);up_=nz(g['hj']-g['kn'])
        P['line'].add(*tube([g['kn']-u*.055+kn_f*.040+x*.020,g['kn']-u*.066+kn_f*.050,g['kn']-u*.055+kn_f*.040-x*.020],[(.0008,.001),(.0028,.002),(.0008,.001)],kn_f,6))
        k_=int(np.argmin(np.linalg.norm(pp-g['kn'],axis=1)));sp=[pp[0]+up_*.01,pp[1],pp[3],pp[5],pp[k_]*.75+pp[k_-1]*.25,pp[k_]*.4+pp[k_+1]*.6];sr=A([.088,.100,.102,.099,.101,.103]);P['short'].add(*tube(sp,np.stack([sr,sr*1.03],1),ft,24,False));ps=Surf(sp,np.stack([sr,sr*1.03],1),ft)
        P['short2'].add(*tube([sp[-1]*.97+sp[-2]*.03,sp[-1]*.90+sp[-2]*.10],[.098,.060],ft,24,False))
        OX=G['RT']@A([s*1.,0,0]);oa=lambda i:math.atan2(OX@ps.U[i],OX@ps.S[i])
        strip(P,'short2',ps,[(4.75,a) for a in np.linspace(-PI,PI,13)],.0018,.002,.001,2)
        # cargo pocket on the outer thigh
        cx,cn=ps.at(3.15,oa(3),-.004);td=nz(sp[4]-sp[2]);sd=nz(np.cross(-td,cn));plate(P,'short',cx,sd,-td,[(-.050,-.062),(.050,-.062),(.052,.030),(-.052,.030)],.026,4.);plate(P,'short',cx+cn*.002-td*.036,sd,-td,[(-.056,-.018),(0,-.030),(.056,-.018),(.056,.022),(-.056,.022)],.032,4.)
        P['short2'].add(*tube([cx+cn*.033-td*.010+sd*.050,cx+cn*.040-td*.004,cx+cn*.033-td*.010-sd*.050],[.0008,.0022,.0008],cn,6))
        for a,t0 in((-.5,1.2),(.5,1.5),(2.6,1.3)):strip(P,'short2',ps,[(t0,PI/2+a),(t0+1.1,PI/2+a+.5)],[.0006,.0036,.0050,.0040,.0020,.0006],.002)
        # boots
        shoe2(P['boot'],P['sole'],so,f,uu,fs*1.06,1.16);bq=[an_-u*.035,an_+u*.04,an_+u*.095,an_+u*.120,an_+u*.128];P['boot'].add(*tube(bq,[.055,.056,.061,.064,.056],ft,18,False));P['sole'].add(*tube([so-f*.074*fs+uu*.030*fs,so-f*.055*fs+uu*.030*fs],[(.040,.018),(.044,.020)],uu,10));bt=Surf(bq[:4],[(v,v) for v in(.055,.056,.061,.064)],ft)
        strip(P,'boot2',bt,[(1.75,a) for a in np.linspace(-PI,PI,13)],.0120,.007,.001,3)
        for k in range(5):
            if k<3:e=so+f*(.126-.030*k)*fs+uu*(.102+.018*k)*fs;w_=.026+.002*k;up=nz(uu+f*.5)
            else:e=an_+u*(.002+.026*(k-3))+ft*(.0560+.0020*(k-3));w_=.032;up=ft
            for sg in(1,-1):P['lace'].add(*tube([e-x*w_-u*.009*sg-up*.012,e-x*w_*.5-u*.005*sg+up*.003,e+up*.0070,e+x*w_*.5+u*.005*sg+up*.003,e+x*w_+u*.009*sg-up*.012],[.0034,.0044,.0046,.0044,.0034],up,6))
    return G,ac.end()
def _front(q,R_,fw,CM,x,z,o):   # a point on the front of the chest: x sideways, z up from the ribs
    sf=Surf(q,R_,fw);t=max(.2,min(7.6,4.6+z*11));a=-PI/2-math.asin(max(-.95,min(.95,x/.15)));return sf.at(t,a,o)[0]
# ================================================================ ZARA
ZA=dict(name='zara',hipz=1.030,th=.482,sh=.466,torso=.468,neck=.076,nw=.80,ua=.274,fa=.250,shx=.160,hx=.086,head=.124,hs=1.0,fs=.84)
_zp='skin neck line nshade nink hair hair2 shine tie vest vest2 tail tailin zip suit suit2 pad boot boot2 buck brass brass2 joint vent ventw glove scuff'.split()
ZAM=dict(head='zface',**{k:'z'+k for k in _zp});ZAM.update(nshade='zshade',nink='nink')
ZAI=dict(nshade=0,nink=0,line=0,shine=0,hair2=0,vest2=0,tail=.9,tailin=.5,zip=.35,suit2=0,pad=.6,boot2=.5,buck=.5,brass2=.35,joint=0,vent=.3,ventw=0,scuff=0,tie=.7)
ZT=A([.02,.30,1.30])   # where the ponytail is tied
ZB_=[((.24,.86),(.00,.52),(-.10,-.14),.175),((.16,.90),(-.14,.50),(-.32,.03),.165),((.06,.92),(-.34,.46),(-.55,.02),.175),((.32,.86),(.50,.42),(.61,-.10),.165)]   # bangs: root, middle, tip (x,z), width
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
def hand3(P,c,f,n,s,kind,left,G):   # jointed brass gauntlet hand. kind: curl of the 4 fingers + thumb (-1 over the fist, 0 open, 1 pressed on the middle finger)
    if isinstance(kind,str):kind={'fist':(4.2,4.3,4.3,4.2,-1.),'open':(.35,.25,.25,.45,0.),'relax':(1.1,1.4,1.6,1.8,.35),'claw':(1.5,1.2,1.3,1.6,.1)}.get(kind,(1.1,1.4,1.6,1.8,.35))
    f=nz(f);n=nz(n-f*(n@f));x=np.cross(f,n)*(1 if left else -1);B,J,D=P['brass'],P['joint'],P['brass2']
    B.add(*tube([c-f*.052*s,c-f*.046*s,c-f*.010*s,c+f*.030*s,c+f*.040*s],[(.036*s,.026*s),(.042*s,.031*s),(.054*s,.034*s),(.057*s,.031*s),(.050*s,.024*s)],n,14,False,.35))
    plate(P,'brass',c-n*.026*s-f*.004*s,np.cross(f,-n),f,[(-.034*s,-.030*s),(.034*s,-.030*s),(.042*s,.020*s),(.026*s,.034*s),(-.026*s,.034*s),(-.042*s,.020*s)],.016*s,5.)
    tips=[]
    for i in range(4):
        k=1.5-i;o=c+f*.040*s+x*(k*.0275*s);sp=.10*k*(1. if kind[i]<2 else .2);d=nz(f+x*sp);L=(.118,.130,.120,.102)[i]*(1. if kind[i]<2.4 else .90)*s;w=.0170*s;Q=[o];a=0;seg=(.42,.31,.27);wt_=(.34,.38,.28)
        for q in range(3):a+=kind[i]*wt_[q]*(1.0 if q else .95);Q.append(Q[-1]+(d*cos(a)+n*sin(a))*L*seg[q])
        J.add(*sphere(o,(w*.86,)*3,np.eye(3),7,10))
        for q in range(3):
            u=nz(Q[q+1]-Q[q]);l=np.linalg.norm(Q[q+1]-Q[q]);w0=w*(1.12,1.02,.94)[q];up=np.cross(u,x)
            if q<2:B.add(*tube([Q[q]+u*l*.06,Q[q]+u*l*.12,Q[q]+u*l*.80,Q[q]+u*l*.88],[w0*.86,w0,w0*.98,w0*.84],up,12,False));J.add(*sphere(Q[q+1],(w0*.70,)*3,np.eye(3),7,10))
            else:B.add(*tube([Q[q]+u*l*.05,Q[q]+u*l*.12,Q[q]+u*l*.70,Q[q]+u*l*.95],[w0*.86,w0,w0*.90,w0*.60],up,12))
        # ember vent on the knuckle
        kn=o-n*.0165*s-f*.002*s;P['vent'].add(*sphere(kn,(.0088*s,.0125*s,.0052*s),np.stack([x,f,n],1),7,10));P['brass2'].add(*tube([kn+n*.004*s,kn+n*.0005*s],[(.0125*s,.0165*s),(.0118*s,.0158*s)],f,12,False));tips.append(Q[-1])
    o=c+x*.044*s-f*.020*s+n*.006*s;t=kind[4];op=o+x*.052*s+f*.070*s+n*.040*s;fi=o+f*.066*s+n*.074*s-x*.034*s;mt=tips[1]-f*.004*s-n*.006*s+x*.012*s;tp=op+(mt-op)*t if t>=0 else op+(fi-op)*(-t);v=tp-o;l=np.linalg.norm(v);mL=.128*s;tp=o+v*min(1.,mL/l);md=(o+tp)/2+nz(x*.8-n*.1-f*.05-nz(v)*((x*.8-n*.1-f*.05)@nz(v)))*math.sqrt(max(1e-6,(mL*.5)**2-(min(l,mL)/2)**2));w=.0195*s
    J.add(*sphere(o,(w*1.05,)*3,np.eye(3),6,8));up=np.cross(nz(md-o),n);B.add(*tube([o,o*.9+md*.1,o*.15+md*.85,md],[w*.95,w*1.12,w*1.02,w*.85],n,10,False));J.add(*sphere(md,(w*.84,)*3,np.eye(3),6,8));B.add(*tube([md*.94+tp*.06,md*.85+tp*.15,md*.2+tp*.8,tp],[w*.85,w*1.0,w*.88,w*.58],n,10))
    vb=md*.72+o*.28;ou=nz(vb-(c+f*.02*s));P['vent'].add(*sphere(vb+ou*w*.80,(.0080*s,.0080*s,.0080*s),np.eye(3),6,8))
    G['tip']=tips[1];G['thumb']=tp;G['spark']=(tips[1]+tp)/2
def pony(P,G,tc,HM,wv,wt,g_,flo):
    for i,(x,y,Ln,w,ph) in enumerate(((-.50,.10,.58,.034,0.),(-.22,.34,.68,.044,.5),(.06,.50,.74,.050,1.0),(.36,.38,.72,.046,1.6),(.66,.16,.62,.036,2.2),(.14,.06,.66,.042,2.9))):
        d0=HM@A([.10+x*.34,.62+y*.5,.62]);C=strand(tc,d0,nz(g_+HM@A([.06+x*.05,.10,0])),wv*(1.05+.10*(i%3)),wt,Ln,26,3.0,ph,.20+.10*flo);uu=np.linspace(0,1,26);C=C+(HM@A([1.,0,0]))*(x*.050*np.sin(uu*PI*.8)+.018*np.sin(uu*5.2+ph)*uu)[:,None];lockc(P,'hair',C,w,HM@A([0,1.,.2]),.50,10,(.62,1.10,1.04,.66,.0))
        for sg in(-1,1):lockc(P,'hair2',C[5:-2]+sg*nz(HM@A([.4*sg*(-1)**i,1.,.2]))*w*.46,w*.10,HM@A([0,1.,0]),.6,6)
def zara(ac,p,brk=0,sc=0):   # brk: gauntlets smashed. sc: scuffed vest
    rig.ZW=JAWV;c=ZA;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);ears(P,G,r,'line');fr_=p.get('front',1.);chinink(P,G,r,JAWV,fr_);wv=p['wind'];wt=p['wt'];g_=p['grav'];HM=G['HM'];flo=p.get('flo',0.);H_=lambda v:G['hc']+HM@(A(v,float)*r)
    # ---- silver hair, combed up to a high tie
    hcap(P,G,r,'hair',1.03,lambda b:(-.50 if sin(b)>.25 else np.interp(sin(b),[-1,-.46,-.32,.05,.25],[.78,.62,.02,-.14,-.50])))
    m,n=48,12;V=[];lo=lambda b:float(np.interp(sin(b),[-1,-.7,-.2,.3,1],[.80,.66,.40,.24,.12]))
    pt_=lambda f,b:(lambda v,l,e:A([v[0]*1.07*cos(f)**.62*(1+.12*sin(2*f))+ZT[0]*e,v[1]*1.07*cos(f)**.62*(1+.12*sin(2*f))+ZT[1]*e,l+(ZT[2]+.02-l)*sin(f)])*A([1.,1.-.20*max(0.,-sin(b))**2*max(0.,1-f/.34),1.]))(hsec(min(.55,lo(b)),b),lo(b),sin(f)**2)
    for i in range(n):
        for j in range(m):V.append(pt_(i/(n-1)*PI/2*.985,2*PI*j/m))
    P['hair'].add((A(V)*r)@HM.T+G['hc'],gridf(n,m))
    for b,f0,w in((-2.45,.16,.013),(-2.10,.30,.015),(-1.25,.26,.013),(-.85,.18,.015),(-.35,.25,.012),(.35,.25,.012),(1.0,.2,.014),(1.57,.2,.014),(2.2,.2,.014),(2.9,.22,.012),(3.4,.25,.012)):
        L=A([pt_(f,b)*1.006 for f in np.linspace(f0,1.30,9)]);L=(L*r)@HM.T+G['hc'];rr=w*r*np.sin(np.linspace(.1,PI-.1,9))+.0002;P['hair2'].add(*tube(L,np.stack([rr,rr*.5],1),nz(L[4]-G['hc']),6))
    sag=lambda i:wv*(.05+.035*sin(i*2.1+wt)+.12*flo)
    for i,((x0,z0),(x1,z1),(x2,z2),w) in enumerate(ZB_):
        h_=lambda z,x,k:(lambda b:hsec(z,b)*A([k,k,1.]))(-PI/2+math.asin(max(-.97,min(.97,x/np.interp(z,*JAWV)))))
        q=(h_(z0,x0*.9,1.10),h_(z0*.5+z1*.5+.12,x0*.45+x1*.55,1.30),h_(z1*.7+z2*.3,x1*.7+x2*.3,1.22),h_(z2,x2,1.09));flame(P,G,r,q,w,'hair',.26,sag(i)*.6,None,(x2*.6,-1,.1),(.95,1.10,1.0,.62,.30,.0))
    for s in(1,-1):   # long locks framing the face
        X=strand(H_((s*.80,-.24,.14)),HM@A([s*.02,-.06,-1.]),nz(g_*.9+HM@A([-s*.16,-.14,-.45])),wv*.55,wt,.160+.02*(s<0),12,2.4,s*.7,.10+.10*flo);X=np.concatenate([[H_((s*.46,-.36,.90)),H_((s*.70,-.34,.66)),H_((s*.78,-.28,.40))],X[1:]]);out=HM@A([s*.7,-1.,0]);lockc(P,'hair',X,.0185,out,.50,10,(.7,1.15,1.10,.70,.0));lockc(P,'hair2',X[3:-2]+out*.0096+HM@A([-s*.004,0,0]),.0030,out,.5,6)
    flame(P,G,r,((-.44,-.22,.80),(-.82,-.36,.70),(-.96,-.30,.10),(-1.24,-.26,-.18)),.155,'hair',.40,sag(9),None,(-.6,-1,0),(.7,1.1,1.0,.60,.28,.0))
    for b_,f0,f1,w in((-2.20,.34,.62,.034),(-2.06,.30,.66,.042),(-1.92,.36,.60,.022),(-1.74,.34,.64,.036),(-1.10,.34,.62,.034),(-.98,.38,.58,.020)):
        X=A([pt_(f0+(f1-f0)*u_,b_+.08*u_)*1.012 for u_ in np.linspace(0,1,7)]);X=(X*r)@HM.T+G['hc'];rr=w*r*np.array([.05,.55,1.,.9,.6,.3,.02]);P['shine'].add(*tube(X,np.stack([rr,rr*.10],1),nz(X[3]-G['hc']),6))
    tz=nz(HM@A([.02,.30,.95]));tc=H_(ZT);P['tie'].add(*tube([tc-tz*.012,tc-tz*.008,tc+tz*.012,tc+tz*.016],[.030,.036,.034,.028],HM@A([1.,0,0]),14,False));tc=tc+tz*.012
    uq=np.linspace(0,1,13);lp=A([[np.interp(v,[0,.25,.5,.75,1],q) for q in((0,0,.002,.006,.008),(0,.016,.050,.086,.112),(0,.032,.050,.044,.018))] for v in uq]);lp[1:-1]=(lp[:-2]+2*lp[1:-1]+lp[2:])/4;lp[1:-1]=(lp[:-2]+2*lp[1:-1]+lp[2:])/4;P['hair'].add(*tube([tc+HM@v for v in lp],[(np.interp(v,[0,.2,.5,.75,1],[.026,.043,.049,.042,.014]),np.interp(v,[0,.2,.5,.75,1],[.028,.037,.038,.031,.012])) for v in uq],HM@A([1.,0,0]),20));pony(P,G,tc+HM@A([0,.030,.020]),HM,wv,wt,g_,flo)
    # ---- graphite suit
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.026]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2-s*a
    tp=[L(0,-.30),L(0,.3),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex+CM@A([0,0,.004]),G['nk']+CM@A([0,.008,.012])];tr=A([(.140,.106),(.128,.098),(.112,.086),(.105,.083),(.116,.092),(.131,.101),(.134,.094),(.110,.076),(.072,.064),(.060,.058)]);P['suit'].add(*tube(tp,tr,fw,32,False));ts=Surf(tp,tr,fw)
    for s in(1,-1):P['suit'].add(*sphere(pt[4]+CM@A([s*.054,-.058,.002]),(.060,.052,.054),CM,10,16));strip(P,'suit2',ts,[(7.2,an(s,.10)),(6.6,an(s,.55)),(6.7,an(s,1.2))],[.0006]+[.0018]*9+[.0006],.002);strip(P,'suit2',ts,[(.6,an(s,.9)),(2.0,an(s,.72)),(3.0,an(s,.95))],.0016,.002,.001,5)
    yoke(P,'suit',G,CM,.064);P['zip'].add(*tube([ts.at(t,-PI/2,.002 if t<3.2 or t>5.6 else .006)[0] for t in(.4,1.2,2.,2.8,3.4,4.,4.6,5.2,5.8,6.5,7.2,8.0,8.6,9.0)],[(.0040,.0040)]*14,fw,6))
    # ---- crimson flight vest: cropped, open, tall collar, harness clips
    vp=[L(2,.55),L(2,.75),L(3,.3),pt[4],pt[5],L(5,.86),ex];vr=A([(.134,.110),(.138,.114),(.148,.126),(.153,.130),(.150,.114),(.126,.090),(.078,.070)]);op=A([.46,.46,.50,.54,.56,.60,.74])+.04*min(1.,float(np.linalg.norm(wv))*1.4)+.16*flo*A([1,.9,.7,.4,.1,0,0])
    P['vest'].add(*shell(vp,vr,-PI/2+op-2*PI,-PI/2-op,.012,fw,40));P['vest2'].add(*shell(vp,vr-.0145,-PI/2+op-2*PI,-PI/2-op,.004,fw,40));vs=Surf(vp,vr,fw);o_=lambda t:float(np.interp(t,range(7),op))
    for s in(1,-1):
        strip(P,'zip',vs,[(t,an(s,o_(t)+.045)) for t in(.05,1.,2.,3.,4.,5.)],.0055,.005,.002,3);strip(P,'vest2',vs,[(.75,an(s,a)) for a in np.linspace(o_(.7)+.10,PI,12)],.0022,.002,.001,2)
        strip(P,'vest2',vs,[(1.,an(s,1.25)),(3.6,an(s,1.10))],.0016,.002,.001,5);strip(P,'vest2',vs,[(4.0,an(s,2.0)),(3.9,an(s,2.6)),(3.9,an(s,PI))],.0018,.002,.001,4);strip(P,'vest2',vs,[(1.8,an(s,o_(2)+.14)),(2.1,an(s,1.15))],.0018,.002,.001,5)
        # shoulder of the vest, harness strap and clip
        g=G['L' if s>0 else 'R'];a=G['ch']+CM@A([s*.046,.006,.012]);b=g['sh']+CM@A([-s*.010,.004,.026]);P['vest'].add(*tube([a,(a+b)/2+CM@A([0,.002,.007]),b],[(.036,.076),(.042,.084),(.046,.080)],fw,16,False));P['vest'].add(*tube([b-CM@A([s*.004,0,0]),b+CM@A([s*.010,0,-.004]),b+CM@A([s*.018,0,-.010])],[(.048,.084),(.052,.088),(.046,.080)],fw,16,False))
        q=[vs.at(t,an(s,.98),.006)[0] for t in(4.05,4.3,4.6,4.9)]+[(a+b)/2+CM@A([0,-.030,.048]),(a+b)/2+CM@A([0,.030,.052])];sd=np.repeat((CM@A([s*1.,0,0]))[None],6,0);ribbon(P,'pad',q,.024,sd,.006);x_,n_=vs.at(4.05,an(s,.98),.012);plate(P,'buck',x_,np.cross(CM@A([0,0,1.]),n_),CM@A([0,0,1.]),[(-.024,-.011),(.024,-.011),(.024,.011),(-.024,.011)],.009)
    collar(P,'vest','vest2','vest2',ex+CM@A([0,.006,-.016]),CM,(.078,.072),(.114,.096),.092,2.40,.024,.011,.018)
    if sc:soots(P,'scuff',vs,(([(3.4,an(1,.90)),(2.2,an(1,1.3))],.034),([(2.8,an(-1,.86)),(1.4,an(-1,1.2))],.034)),.004)
    G['collar']=vs.at(5.2,an(1,.80),.02)[0];G['cM']=CM;G['cp']=lambda x,z,o=0.,q=[v.copy() for v in tp[:8]],R_=tr[:8].copy():_front(q,R_,fw,CM,x,z,o)
    # ---- hips, belt, coat-tails
    P['suit'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.060,.02,-.02,-.060,-.085,-.098)],[(.128,.096),(.150,.110),(.160,.116),(.140,.106),(.088,.072),(.02,.02)],fw,26,False))
    bz=[L(0,.18),L(0,.24),L(0,.60),L(0,.66)];br=[(.136,.104),(.146,.114),(.134,.104),(.124,.094)];bs=Surf(bz,br,hx@A([0,1.,0]));Yb=hx@A([0,1.,0]);RT=G['RT']
    for s in(1,-1):
        panel(P,'tail',bs,[(1.05,*sorted((an(s,.62),an(s,PI)))),(1.95,*sorted((an(s,.62),an(s,PI))))],.004,.014,None,k=16,sub=1,up=Yb);x_,n_=bs.at(1.5,an(s,.66),.010);plate(P,'buck',x_,np.cross(hx@A([0,0,1.]),n_),hx@A([0,0,1.]),[(-.020,-.022),(.016,-.026),(.022,.018),(-.014,.022)],.010)
        A_=np.linspace(.70,PI-.03,9);nr=13;X=np.zeros((nr,9,3))
        for j,a in enumerate(A_):
            x0,n0=bs.at(1.0,an(s,a),.004);u=j/8;Ln=np.interp(u,[0,.25,.6,.88,1.],[.66,.63,.57,.55,.52]);d0=nz(n0*(.44-.06*u)+hx@A([0,0,-1.]));st=Ln/(nr-1);q=x0
            gl=nz(g_*1.+hx@A([s*sin(a)*.34,-cos(a)*.34,0])*(1-.30*flo));X[0,j]=x0
            for i in range(1,nr):
                v=i/(nr-1);m=min(1.,v*1.7);w_=wv*3.0*(1+.25*sin(wt*.7+a*2.));d=nz(d0*(1-m)+(gl+w_)*m+nz(np.cross(n0,hx@A([0,0,1.])))*sin(wt*.75-v*3.4+a*1.9)*(.10+.16*flo)*v+n0*sin(wt*.62-v*4.2+a*2.6+s)*(.13+.16*flo)*v+d0*.12);q=q+d*st;X[i,j]=q
        O_=np.stack([bs.at(1.,an(s,a),.0)[1] for a in A_]);O_=O_+(hx@A([s*.35,0,0]))[None];O_/=np.linalg.norm(O_,axis=1)[:,None]
        def push(X):   # the cloth always lies outside the legs: it is lifted off them along the outward direction of its own fold
            for Ls in'LR':
                g=G[Ls]
                for a0,b0,rd in((g['hj'],g['kn'],.128),(g['kn'],g['an']*1.1-g['kn']*.1,.092)):
                    v=b0-a0;t=np.clip(((X-a0)@v)/(v@v),0,1);E=X-(a0+t[...,None]*v);r_=rd*(1.-.10*t);al=(E*O_[None]).sum(2);pe=np.linalg.norm(E-al[...,None]*O_[None],axis=2);nd=np.sqrt(np.maximum(0,r_*r_-pe*pe));w=np.clip(nd-al,0,.42)*(pe<r_)*(al>-.40);X=X+O_[None]*w[...,None]
            return X
        X=push(X)
        for _ in range(4):Y_=X.copy();Y_[1:]=X[1:]*.5+.25*(np.concatenate([X[1:,:1],X[1:,:-1]],1)+np.concatenate([X[1:,1:],X[1:,-1:]],1));Y_[1:-1]=Y_[1:-1]*.7+.15*(X[:-2]+X[2:]);X=push(Y_)
        flap(P,'tail','tailin',X[:,::-1] if s>0 else X)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);H=g['h'];q=curve3(g['sh'],g['el'],H,17,.24);u=np.linspace(0,1,17);ar=np.interp(u,[0,.10,.20,.36,.47,.54,.64,.80,1],[.052,.062,.060,.052,.044,.043,.045,.038,.032]);P['suit'].add(*tube(q,ar,CM@A([s*1.,.2,0]),18));P['suit'].add(*sphere(g['sh']+CM@A([s*.006,0,.004])+nz(g['el']-g['sh'])*.016,(.056,.062,.060),CM,9,14))
        as_=Surf(q,np.stack([ar,ar],1),CM@A([s*1.,.2,0]));strip(P,'suit2',as_,[(3.2,a) for a in np.linspace(-PI,PI,13)],.0016,.002,.001,2);strip(P,'suit2',as_,[(3.3,1.2),(6.2,1.5)],.0014,.002,.001,5)
        fn=nz(g['f']);nn=nz(g['n']-fn*(g['n']@fn));hs=1.16;hc=H+fn*.060
        ou=nz(-nn-d*(-nn@d));
        if np.linalg.norm(-nn-d*(-nn@d))<.2:ou=nz(np.cross(d,CM@A([0,0,1.])))
        sd=np.cross(d,ou)
        if not brk:
            hand3(P,hc,fn,nn,hs,p['k'+Ls],Ls=='L',g);g['palm']=hc+nn*.045;g['knuck']=hc+fn*.09
            # flared brass forearm with heavy rims, a glowing zigzag seam and two exhaust nubs
            zs=[.236,.230,.150,.060,.050];rs=[.072,.0790,.0700,.0560,.050];P['brass'].add(*tube([H-d*z for z in zs],rs,ou,20,False,.12))
            for z,R_,w in((.226,.0850,.017),(.044,.0645,.017)):P['brass'].add(*tube([H-d*(z+w),H-d*(z+w-.004),H-d*(z-w+.004),H-d*(z-w)],[R_*.90,R_,R_,R_*.90],ou,20,False,.12))
            P['joint'].add(*tube([H-d*.030,H+fn*.022],[.040,.040],ou,14));gs=Surf([H-d*.206,H-d*.064],[(.0772,)*2,(.0566,)*2],ou);zg=[(.34+.26*(abs(((k/2.)%2)-1)*2-1),2*PI*k/12) for k in range(13)];strip(P,'vent',gs,zg,.0036,.0030,.0012,2);strip(P,'brass2',gs,[(t+.10,a) for t,a in zg],.0022,.0024,.0008,2)
            g['jets']=[]
            for e_ in(1,-1):
                o=H-d*.150+(sd*e_*.86+ou*.30)*.078;P['brass'].add(*tube([o+d*.044,o+d*.036,o-d*.030,o-d*.038],[.013,.0190,.0205,.018],ou,12,False));P['vent'].add(*tube([o-d*.034,o-d*.0395],[.0150,.0140],ou,10,False));g['jets'].append(o-d*.040)
        else:
            hand2(P['glove'],P['glove'],H+fn*.030,fn,nn,.86,p['k'+Ls] if isinstance(p['k'+Ls],str) else 'relax',Ls=='L','Z'+Ls,1.05);g['palm']=H+fn*.04;g['tip']=g['thumb']=g['spark']=H+fn*.10;g['jets']=[H-d*.12]*2
            q_=np.random.RandomState(3 if s>0 else 9);m=20;R0=[(.226,.0790),(.205,.0800),(.150,.0740)];V=[];jg=.034*q_.uniform(-1.,1.,m)
            for z,R_ in((.243,.074),(.238,.0830),(.212,.0830),(.206,.0760),(.150,.0700)):
                for j in range(m):a=2*PI*j/m;V.append(H-d*(z-(jg[j]+.01 if z==.150 else 0))+(ou*cos(a)+sd*sin(a))*R_)
            for z,R_ in((.150,.0610),(.206,.0660),(.243,.066)):
                for j in range(m):a=2*PI*j/m;V.append(H-d*(z-(jg[j]+.008 if z==.150 else 0))+(ou*cos(a)+sd*sin(a))*R_)
            P['brass'].add(A(V),gridf(8,m,False));
            for k in range(3):a=1.+2.1*k;o=H-d*.196+(ou*cos(a)+sd*sin(a))*.084;P['joint'].add(*tube([o,o+d*.026+sd*.010,o+d*.050-sd*.004],[.0030,.0044,.0008],ou,5))
            P['brass'].add(*tube([H-d*.050,H-d*.046,H-d*.022,H-d*.018],[.043,.0480,.0470,.041],ou,14,False));x_=H+fn*.030-nn*.020;plate(P,'brass',x_,np.cross(fn,-nn),fn,[(-.030,-.020),(.018,-.026),(.030,.004),(.010,.012),(.004,.026),(-.022,.018)],.010,5.)
        g['cuff']=H-d*.14
        # ---- legs: panel lines, knee pads, buckled boots
        an_=g['an'];u=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=RT@A([0,-1.,0]);ft=nz(ft-u*(ft@u)+f*.35);x=nz(np.cross(f,uu));shoe2(P['boot'],P['boot2'],so,f,uu,fs*1.04,1.10)
        bh=.205;bq=[an_-u*.03,an_+u*.05,an_+u*(bh-.050),an_+u*(bh-.010),an_+u*bh];bR=(.050,.050,.057,.062,.055);P['boot'].add(*tube(bq,bR,ft,18,False));bt=Surf(bq[:4],[(v,v) for v in bR[:4]],ft)
        for t_ in(2.55,1.75):strip(P,'boot2',bt,[(t_,a) for a in np.linspace(-PI,PI,11)],.0110,.006,.001,3);x_,n_=bt.at(t_,PI/2+s*.9,.007);plate(P,'buck',x_,np.cross(u,n_),u,[(-.012,-.011),(.012,-.011),(.012,.011),(-.012,.011)],.005)
        ce=so+f*.060*fs+uu*.094*fs;P['boot2'].add(*tube([ce-x*.050-uu*.045,ce-x*.040-uu*.010,ce+uu*.008,ce+x*.040-uu*.010,ce+x*.050-uu*.045],[(.0075,.004)]*5,f,8,False))
        pp=curve3(g['hj'],g['kn'],an_+u*(bh-.02),17,.24);pr=np.interp(np.linspace(0,1,17),[0,.18,.44,.56,.72,.90,1],[.074,.092,.071,.062,.065,.054,.050]);P['suit'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft);OX=RT@A([s*1.,0,0])
        def oa(t,k):i=int(min(15,max(0,round(t))));a=math.atan2(OX@ps.U[i],OX@ps.S[i]);a=(a-PI/2+PI)%(2*PI)-PI;return PI/2+a*k
        strip(P,'suit2',ps,[(t,oa(t,k)) for t,k in((1.0,.45),(2.8,.62),(4.2,.40),(5.6,.52))],.0018,.002,.001,4);strip(P,'suit2',ps,[(t,oa(t,k)) for t,k in((1.4,1.25),(3.4,1.10),(4.2,.75))],.0016,.002,.001,4);strip(P,'suit2',ps,[(t,oa(t,k)) for t,k in((11.,.6),(13.,.5),(15.,.6))],.0016,.002,.001,4)
        kn_f=nz(g['kn']-(g['hj']+an_)/2+ft*.10);x_=g['kn']+kn_f*.050;td=nz(nz(pp[6]-pp[10])-kn_f*(nz(pp[6]-pp[10])@kn_f));plate(P,'pad',x_-kn_f*.010,np.cross(td,kn_f),td,[(-.028,-.050),(.028,-.050),(.040,-.010),(.032,.044),(-.032,.044),(-.040,-.010)],.022,7.,None,.007,2.5,.004)
    return G,ac.end()
COLE={d:Fig(CO,COM,cole,COI,(),0,dmg=d) for d in(0,1,2)}
ZARA={(b,q):Fig(ZA,ZAM,zara,ZAI,('buck',),1,brk=b,sc=q) for b,q in((0,0),(0,1),(1,1))}
BRASS={k:(MT[MN[k]][:],None) for k in('zbrass','zbrass2','zvent','zventw')}
def brass(g,wet=0.):   # g 1: burning vents and bright brass ... 0: flooded, dull dark bronze
    mixl=lambda a,b:tuple(a*(1-g)+b*g);T=dict(zbrass=(lin('#8a4a12'),lin('#4e240b')),zbrass2=(lin('#5a2b0c'),lin('#38190a')),zvent=(lin('#2a1206'),lin('#2a1206')),zventw=(lin('#2a1206'),lin('#2a1206')))
    for k,(a,b) in T.items():
        r=list(BRASS[k][0]);r[0:3]=a*(1-g)+A(r[0:3])*g;r[3:6]=b*(1-g)+A(r[3:6])*g
        if k=='zbrass':r[7]=.5*(.25+.75*g)
        MT[MN[k]]=r
for n_ in list(MN):   # the cast keeps its exact palette through the haze
    if n_!='ink':MT[MN[n_]][12]=.10
