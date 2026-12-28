# KAEL and VEXIA, built to the turnaround sheet. Pure numpy: pose in, meshes out.
# A character faces -Y, +X is its own left. Kael's waist gash: own right. Vexia's bangs: own right, shaved temple: own left.
import numpy as np,math
import rig
from rig import tube,shell,sphere,curve3,Surf,strip,plate,collar,hsec,headparts,blade,hcap,yoke,shoe2,hand2,chinshade,body,gridf,nz,RX,RY,RZ,A,soots,scoop,ribbon,bareArm
from geo import Mesh,mat,tris,join,Build,MN,MT
from math import sin,cos,pi
PI=pi;DOWN=A([0,0,-1.])
rig.D0.update(grav=DOWN.copy())
# ---------------------------------------------------------------- palette: exact hexes from the brief
KS,KSS,VS,VSS='#F2CBB0','#C99878','#EAB89B','#BE8667'
for n_,a_,b_ in(('k',KS,KSS),('v',VS,VSS)):
    mat(n_+'face',a_,b_,soft=.55,tex=1,recv=0,rim=.35);mat(n_+'skin',a_,b_,soft=.10,recv=.05,rim=.6);mat(n_+'neck',a_,b_,soft=.1,recv=0,rim=.3);mat(n_+'line',b_,b_,soft=1,recv=0,rim=0)
mat('nink','#0D0D12','#0D0D12',soft=1,recv=0,rim=0);mat('kshade',KSS,KSS,soft=1,recv=0,rim=0);mat('vshade',VSS,VSS,soft=1,recv=0,rim=0)
mat('khair','#161822','#0B0C12',rim=.10);mat('kfrost','#DCE8F5','#94A8C4',soft=.05,rim=.1);mat('kfade','#2b2f3a','#1b1e27',rim=.4);mat('kshine','#4b526a','#30364a',rim=0)
mat('ktank','#2B2F3A','#181B22',rim=.35);mat('ktank2','#181B22','#101218',rim=0);mat('ksash','#D97706','#92400E',rim=.35);mat('ksash2','#92400E','#6b2f0a',rim=0)
mat('kpant','#334155','#1E293B',rim=.40);mat('kpant2','#1E293B','#141c29',rim=0);mat('kboot','#14161D','#090A0F',rim=.55);mat('kboot2','#23262f','#14161D',rim=.4)
mat('kcuff','#CBD5E1','#7f8b9c',rim=.5);mat('kcuff2','#94a1b3','#5d6878',rim=.3);mat('kring','#38BDF8',em=1,k=1.2);mat('ksinge','#0f0d0e','#0b0a0b',rim=0)
mat('vhair','#A3E635','#4D7C0F',soft=.10,rim=.25);mat('vhair2','#5f9413','#3f660c',soft=.1,rim=0);mat('vshine','#d5f78f','#A3E635',soft=.3,rim=0);mat('vtemple','#1F242D','#14181f',rim=.4);mat('vtie','#14161D','#0b0c11',rim=.3);mat('vstud','#CBD5E1','#7f8b9c',rim=0)
mat('vvest','#1E1B24','#0F0D14',rim=.55);mat('vvest2','#332e3d','#1E1B24',rim=.4);mat('vfin','#DC2626','#7F1D1D',rim=.12);mat('vfin2','#7F1D1D','#4f1010',rim=.2)
mat('vclasp','#FF1E42',em=1,k=1.1);mat('vclaspg','#FACC15',em=1,k=1.15);mat('vclaspw','#FFFFFF',em=1)
mat('vleg','#27272A','#161618',rim=.55);mat('vleg2','#3a3a40','#27272A',rim=.4);mat('vpipe','#A3E635',em=1);mat('vbelt','#3a3a40','#222226',rim=.3);mat('vbuck','#5b5f69','#3a3d45')
mat('vgaunt','#B91C1C','#6b1010',rim=.5);mat('vgaunt2','#7F1D1D','#4a0f0f',rim=.3);mat('vvent','#FF2A4B',em=1,k=1.2);mat('vglove','#1b1b20','#101013',rim=.4);mat('vwrap','#3F3F46','#27272b',rim=.3);mat('vscuff','#18181B','#101012',rim=0);mat('vsoot','#1c1a1d','#131214',rim=0)
mat('vboot','#1b1b20','#0f0f13',rim=.55);mat('vboot2','#34343b','#1f1f25',rim=.4)
_Z=rig.ZW[0];JAWK=(_Z,[.07,.150,.235,.365,.480,.555,.610,.645,.662,.665,.600,.460,.300,.03]);JAWV=(_Z,[.05,.110,.185,.310,.425,.515,.580,.620,.640,.645,.585,.450,.290,.03])   # outlines traced from the sheet
class Fig:   # who: which half of the face atlas
    def __init__(s,cfg,mats,fn,ink,flat=(),who=0,**kw):s.ac=rig.Actor(cfg,{k:k for k in mats});s.mats=mats;s.fn=fn;s.ink=ink;s.flat=set(flat);s.T={};s.cfg=cfg;s.kw=kw;s.who=who
    def pose(s,p):
        G,vs=s.fn(s.ac,p,**s.kw);R,T=p.get('xf',(np.eye(3),np.zeros(3)));L=[]
        for k,v in vs.items():
            if k not in s.T:s.T[k]=tris(s.ac.parts[k].F)
            uv=None
            if k=='head':u=s.ac.parts[k].uv0;uv=np.stack([np.clip(u[:,0]*500/720+.5,.01,.99),np.clip(u[:,2]*500/1050+.5,.01,.99)],1);bk=u[:,1]>.02;uv[bk,0]=np.where(u[bk,0]>0,.985,.015);uv[:,0]=uv[:,0]*.5+.5*s.who
            L.append(Mesh(v@R.T+T,s.T[k],s.mats[k],s.ink.get(k,1.),k in s.flat,uv,cast=k!='head'))
        xfG(G,R,T);return G,L
def xfG(G,M,T):
    pt=lambda q:M@A(q,float)+T
    for k in('ch','nk','hc','hip','clasp','collar'):
        if k in G:G[k]=pt(G[k])
    for k in('RT','CM','HM','HMx'):G[k]=M@G[k]
    for L in'LR':
        for k in('sh','el','h','hj','kn','an','sole','palm','cuff'):
            if k in G[L]:G[L][k]=pt(G[L][k])
        for k in('f','n'):G[L][k]=M@G[L][k]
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
def chinink(P,G,r,J):   # solid ink crescent under the jaw, as on the sheet
    z=A([-.60,-.68,-.78,-.88,-.95,-1.0]);x=np.interp(z,*J);d=A([.004,.022,.048,.072,.088,.094]);y=A([-.10,-.16,-.22,-.28,-.32,-.34]);L=[]
    for i in range(6):n=nz(A([x[i],z[i]+.40]));L.append((A([x[i],y[i],z[i]])+A([n[0],0,n[1]])*(d[i]/2-.012),d[i]/2))
    R=[(q*A([-1,1,1]),w) for q,w in L];L=L+[(A([0,-.35,-1.0-.094/2+.012]),.047)]+R[::-1];P['nink'].add(*tube([G['hc']+G['HM']@(q*r) for q,_ in L],[(w*r,r*.02) for _,w in L],G['HM']@A([0,1.,0]),8))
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
# ================================================================ KAEL
KA=dict(name='kael',hipz=1.030,th=.478,sh=.460,torso=.505,neck=.072,nw=.97,ua=.280,fa=.258,shx=.204,hx=.090,head=.127,hs=.84,fs=.90)
KAM=dict(head='kface',skin='kskin',neck='kneck',nshade='kshade',nink='nink',line='kline',hair='khair',frost='kfrost',shine='kshine',fade='kfade',tank='ktank',strap='ktank',tank2='ktank2',gash='kskin',sash='ksash',sash2='ksash2',pants='kpant',pants2='kpant2',boot='kboot',boot2='kboot2',cuff='kcuff',cuff2='kcuff2',ring='kring',singe='ksinge')
KAI=dict(strap=0,nshade=0,nink=0,line=0,shine=0,fade=.35,tank2=0,gash=.55,sash2=0,pants2=0,boot2=.6,ring=.3,cuff2=.6,singe=0,skin=.95,frost=.8)
KF=[]   # (4 curve points, width, silver rim, facing).  tips read off the front view of the sheet
for x,z,cx,cz,w,y,fr in((-.92,1.14,-.98,.86,.24,.05,1),(-.74,1.52,-.86,1.16,.27,.10,1),(-.24,1.58,-.52,1.36,.28,.02,1),(.28,1.80,-.10,1.52,.30,.10,1),(.74,1.52,.44,1.42,.28,.06,1),(1.06,1.20,.80,1.20,.25,.10,1),(1.10,.82,.92,.98,.21,.12,0)):
    KF.append((((x*.34,-.16,.74),(x*.70-.08,-.34,.92+.16*(z-1)),(cx,-.22,cz),(x,y,z)),w,fr,(0,-1,.25)))
for x,z,cx,cz,w in((-.86,1.30,-.94,1.00,.25),(-.46,1.50,-.70,1.28,.27),(.06,1.60,-.26,1.42,.28),(.52,1.62,.20,1.46,.27),(.94,1.32,.66,1.26,.25)):KF.append((((x*.4,.14,.78),(x*.74,.10,1.02),(cx,.20,cz),(x,.52,z)),w,1,(0,-1,.3)))
for x,z,w in((-.70,1.16,.26),(-.24,1.30,.28),(.26,1.32,.28),(.70,1.14,.26)):KF.append((((x*.5,.36,.76),(x*.9,.56,1.08),(x*1.04,.82,z+.06),(x*1.10,1.06,z-.06)),w,0,None))
for s_ in(-1,1):   # sharp spikes over the fade
    for q,w in((((.40,-.30,.70),(.74,-.42,.80),(.96,-.36,.62),(1.02,-.30,.32)),.17),(((.42,-.36,.62),(.66,-.46,.66),(.82,-.40,.48),(.86,-.36,.16)),.13),(((.42,-.10,.72),(.80,-.16,.86),(1.02,-.10,.70),(1.08,-.02,.46)),.19),(((.42,.14,.70),(.80,.18,.82),(1.02,.28,.62),(1.06,.40,.36)),.20),(((.42,.34,.66),(.76,.50,.76),(.92,.64,.54),(.92,.78,.26)),.20)):KF.append((tuple((s_*v[0],v[1],v[2]) for v in q),w,0,(s_*.55,-1,.1) if q[3][1]<.1 else None))
for x in(-.56,-.28,.0,.28,.56):KF.append((((x*.9,.46,.70),(x*1.05,.86,.82),(x*1.05,.94,.52),(x*.92,.84,.14-.12*(x==0))),.22,0,None))
KS_=[(((x*.70,-.60,.66),(x*.92-.02,-.80,.86),(x*1.05+q*.4,-.82,1.06),(x*1.10+q,-.64,1.28-.3*x*x)),w) for x,q,w in((-.60,-.10,.022),(-.42,-.08,.030),(-.24,-.05,.024),(-.06,.00,.032),(.12,.06,.026),(.32,.12,.032),(.52,.16,.024))]   # pale strokes combed back from the hairline
KB=[(((-.03,-.60,.54),(-.26,-.98,.86),(-.52,-.92,.50),(-.43,-.78,.10)),.070,'hair'),(((.03,-.60,.54),(.26,-.98,.90),(.52,-.92,.50),(.41,-.78,.08)),.074,'hair'),(((.30,-.62,.58),(.54,-.86,.74),(.80,-.76,.80),(1.02,-.42,.72)),.034,'frost'),(((-.32,-.62,.57),(-.56,-.86,.72),(-.80,-.76,.76),(-1.00,-.42,.66)),.034,'frost')]
def kshell(P,G,r):
    m,n=44,10;V=[]
    for i in range(n):
        f=i/(n-1)*pi/2*.985
        for j in range(m):b=2*PI*j/m;lo=np.interp(sin(b),[-1,-.5,0,1],[.565,.57,.42,.12]);v=hsec(min(.55,lo),b);k=(1.03+.24*sin(min(f*2.2,PI/2)))*cos(f)**.62;V.append(A([v[0]*k,(v[1]-.03)*k+.03,lo+(1.36-lo)*sin(f)]))
    P['hair'].add((A(V)*r)@G['HM'].T+G['hc'],gridf(n,m))
def kael(ac,p,dmg=0):
    rig.ZW=JAWK;c=KA;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);ears(P,G,r,'line');chinink(P,G,r,JAWK);chinshade(P,'nshade',G,c,1.10,.40);wv=p['wind'];wt=p['wt'];g_=p['grav']
    hcap(P,G,r,'fade',1.028,lambda b:(-.55 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.80,.66,.04,-.12,-.55])));kshell(P,G,r)
    sag=lambda i:wv*(.075+.045*sin(i*2.1+wt))
    for i,(q,w,fr,fc) in enumerate(KF):flame(P,G,r,q,w,'hair',.42,sag(i),'frost' if fr else None,fc)
    for q,w in KS_:flame(P,G,r,q,w,'shine',.30,0,None,(0,-1,.3),(.0,.7,1.,.55,.25,.0))
    for i,(q,w,part) in enumerate(KB):flame(P,G,r,q,w,part,.45,sag(i+40)*.8,None,(0,-1,.1),(.55,1.,1.,.62,.30,.0))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.028]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2-s*a
    # bare chest, trapezius and collar bones above the scoop neck
    sk=[pt[4],pt[5],pt[6],ex];sr=[(.146,.108),(.158,.108),(.132,.076),(.072,.062)];P['skin'].add(*tube(sk,sr,fw,30,False))
    for s in(1,-1):
        a=G['ch']+CM@A([s*.046,.012,.018]);b=G['L' if s>0 else 'R']['sh']+CM@A([-s*.010,.006,.026]);P['skin'].add(*tube([a,(a+b)/2+CM@A([0,.004,.004]),b+CM@A([-s*.010,0,-.004]),b+CM@A([s*.030,0,-.024]),b+CM@A([s*.052,0,-.050])],[(.046,.062),(.049,.070),(.050,.068),(.040,.056),(.020,.030)],fw,16))
        a=G['ch']+CM@A([s*.018,-.070,-.014]);P['line'].add(*tube([a,a+CM@A([s*.050,-.004,.006]),a+CM@A([s*.105,.020,.012])],[(.0020,.003),(.0036,.003),(.0006,.001)],fw,6))
    tp=[L(0,-.35),L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],L(5,.78)];tr=A([(.136,.106),(.126,.096),(.120,.092),(.127,.098),(.144,.110),(.159,.119),(.166,.118),(.153,.099)])
    v_,f_=tube(tp,tr,fw,36,False);P['tank'].add(*scoop(v_,f_,36,L(5,.78),CM@A([0,0,1.]),CM@A([0,-1.,0]),.050));ts=Surf(tp,tr,fw)
    for s in(1,-1):   # shoulder straps, wrapped to the chest, front to back over the trapezius
        X1=CM@A([1.,0,0]);Q=[];D_=[]
        def on(t,a,o):Q.append(ts.at(t,an(s,a),o)[0]);D_.append(nz(ts.at(t,an(s,a+.05))[0]-ts.at(t,an(s,a-.05))[0])*s*(1 if a<PI/2 else -1))
        def ov(x,y,z):Q.append(G['ch']+CM@A([s*x,y,z]));D_.append(X1)
        on(4.9,.72,-.006);on(5.6,.77,.002);on(6.4,.83,.005);ov(.118,-.074,.016);ov(.120,-.030,.042);ov(.120,.034,.048);ov(.116,.088,.030);on(6.4,PI-.72,.018);on(5.6,PI-.64,.007);on(4.9,PI-.62,-.006)
        Q=A(Q);D_=A(D_);u=np.linspace(0,len(Q)-1,34);I_=lambda q:np.stack([np.interp(u,range(len(q)),q[:,k]) for k in range(3)],1);C_=I_(Q);W_=I_(D_)
        for _ in range(5):C_[1:-1]=(C_[:-2]+C_[1:-1]*2+C_[2:])/4;W_[1:-1]=(W_[:-2]+W_[1:-1]*2+W_[2:])/4
        ribbon(P,'strap',C_,np.interp(u,[0,2,4,5,7,9],[.070,.050,.041,.041,.058,.076]),W_,.006)
    for s in(1,-1):   # pecs, ribs and folds, cut as flat shadow shapes
        strip(P,'tank2',ts,[(5.05,an(s,.10)),(4.72,an(s,.42)),(4.95,an(s,.88)),(5.35,an(s,1.10))],[.0006]*3+[.0044]*5+[.0040]*5+[.0008]*3,.002)
        strip(P,'tank2',ts,[(3.6,an(s,.36)),(2.6,an(s,.34)),(1.6,an(s,.42))],[.0006]*3+[.0030]*5+[.0006]*3,.002)
        strip(P,'tank2',ts,[(1.4,an(s,1.10)),(1.9,an(s,.72)),(2.1,an(s,.40))],[.0006]*3+[.0050]*5+[.0006]*3,.002);strip(P,'tank2',ts,[(4.9,an(s,PI-.40)),(3.6,an(s,PI-.52)),(2.4,an(s,PI-.36))],[.0006]*3+[.0050]*5+[.0006]*3,.002)
    strip(P,'tank2',ts,[(4.6,-PI/2),(3.4,-PI/2),(1.9,-PI/2)],[.0006]*3+[.0026]*5+[.0006]*3,.002)
    # tears: own right side of the waist, own left strap, and the same ones seen from behind
    for L_,w in(([(2.05,an(-1,1.45)),(2.45,an(-1,1.05)),(2.95,an(-1,.62))],.024),([(5.55,an(1,.98)),(5.05,an(1,.72)),(4.75,an(1,.56))],.017),([(2.1,an(-1,1.65)),(2.55,an(-1,2.05)),(2.95,an(-1,2.45))],.020),([(5.5,an(1,PI-.98)),(5.0,an(1,PI-.74))],.014)):
        n=5*(len(L_)-1)+1;u=np.linspace(0,1,n);jw=w*np.sin(PI*u**.62)**.9*(1+.10*np.where(np.arange(n)%2,1,-1))+.0004;strip(P,'tank2',ts,L_,jw+.0045,.0022,.0012);strip(P,'gash',ts,L_,jw,.003,.0026)
    G['collar']=ts.at(6.6,an(-1,.62),.01)[0]
    if dmg:soots(P,'singe',ts,(([(6.8,an(-1,.50)),(5.9,an(-1,.98))],.040),([(6.2,an(-1,.86)),(5.3,an(-1,1.18))],.026)),.0045)
    # sash: three folded bands, a knot in front, two torn tails
    w0=[L(0,-.12),L(0,.02),L(0,.55),L(0,.70)];wr=[(.166,.120),(.176,.128),(.168,.124),(.150,.112)];P['sash'].add(*tube(w0,wr,fw,32,False));ss=Surf(w0,wr,fw)
    for t,d in((.95,.10),(1.45,-.12),(1.95,.08)):strip(P,'sash2',ss,[(t+d*sin(a*1.5),a) for a in np.linspace(-PI,PI,17)],.0018,.002,.001,3)
    kn=pt[0]+hx@A([0,-.137,.024]);P['sash'].add(*sphere(kn,(.034,.026,.032),hx,9,14))
    for s in(1,-1):P['sash'].add(*tube([kn+hx@A([s*.018,-.008,.012]),kn+hx@A([s*.050,.002,.010]),kn+hx@A([s*.074,.016,.004])],[(.014,.020),(.019,.026),(.012,.018)],hx@A([0,-1.,0]),10));P['sash2'].add(*tube([kn+hx@A([s*.008,-.026,.018]),kn+hx@A([s*.012,-.028,-.004]),kn+hx@A([s*.006,-.024,-.022])],[.0008,.0028,.0008],hx@A([0,-1.,0]),6))
    for j,(x,Ln,w,ph) in enumerate(((.022,.36,.030,0.),(-.024,.41,.032,1.7))):
        X=strand(kn+hx@A([x,-.012,-.018]),hx@A([x*9,-.34,-1.]),g_,wv*1.25,wt+j,Ln,16,2.,ph,.20);n=len(X);u=np.linspace(0,1,n);sd=np.repeat((hx@A([1.,.12 if j else -.10,0]))[None],n,0)*np.cos(.5*np.sin(u*3+wt*.4+ph))[:,None]+np.repeat((hx@A([0,1.,0]))[None],n,0)*np.sin(.5*np.sin(u*3+wt*.4+ph))[:,None];ribbon(P,'sash',X,w*np.interp(u,[0,.15,.6,1],[.55,.92,1.12,1.22]),sd)
        T=nz(X[-1]-X[-2]);S1=nz(sd[-1]-T*(sd[-1]@T))
        for o,l,ww in((-.40,.040,.66),(.46,.018,.60)):q=X[-1]-T*.010+S1*o*w*1.22;ribbon(P,'sash',[q,q+T*l*.35,q+T*l*.75,q+T*l],A([1.,.75,.32,.03])*w*1.22*ww,np.repeat(S1[None],4,0))
        ribbon(P,'sash2',X[2:-2]+S1*w*.25+hx@A([0,-.0045,0]),.0022,sd[2:-2],.002)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);q=bareArm(P,g,s,CM,g['h'],1.04)
        P['skin'].add(*sphere(g['sh']+CM@A([s*.010,0,.006])+nz(g['el']-g['sh'])*.022,(.066,.074,.074),CM,10,16))
        u0=nz(g['el']-g['sh']);fr_=nz(CM@A([0,-1.,0])-u0*(CM@A([0,-1.,0])@u0));P['line'].add(*tube([g['sh']+u0*.090+fr_*.074+CM@A([s*.030,0,0]),g['sh']+u0*.128+fr_*.076+CM@A([s*.006,0,0]),g['sh']+u0*.200+fr_*.062+CM@A([-s*.004,0,0])],[(.0006,.001),(.0034,.002),(.0006,.001)],fr_,6))
        # silver forearm cuff: tapered shell, two heavy rims, cyan ring under the upper one
        H=g['h'];ue=fw;P['cuff'].add(*tube([H-d*.178,H-d*.170,H-d*.030,H-d*.022],[.056,.0640,.0480,.043],ue,20,False))
        for z,w,R_ in((.170,.017,.0705),(.034,.014,.0550)):e=H-d*z;P['cuff'].add(*tube([e-d*w,e-d*(w-.004),e+d*(w-.004),e+d*w],[R_*.94,R_,R_*.98,R_*.92],ue,20,False))
        e=H-d*.146;P['ring'].add(*tube([e-d*.0048,e-d*.0030,e+d*.0030,e+d*.0048],[.060,.0665,.0660,.060],ue,20,False))
        cs=Surf([H-d*.138,H-d*.048],[(.0612,)*2,(.0497,)*2],ue)
        for a in(.6,2.7,4.6):strip(P,'cuff2',cs,[(.02,a),(.98,a)],.0052,.0016,.0006,3)
        G[Ls]['cuff']=H-d*.10
        fn=nz(g['f']);nn=nz(g['n']-fn*(g['n']@fn));hand2(P['skin'],P['skin'],H+fn*.030,fn,nn,c['hs'],p['k'+Ls],Ls=='L','K'+Ls,1.05);G[Ls]['palm']=H+fn*.040+nn*.036
        an_,u_,ft=tallboot(P,G,g,c,.255);pp=curve3(g['hj'],g['kn'],an_+u_*.236,17,.28);pr=np.interp(np.linspace(0,1,17),[0,.18,.44,.58,.78,.90,.97,1],[.078,.098,.086,.086,.097,.099,.084,.060]);pr=pr*(1+.014*np.sin(np.arange(17)*2.3+s));P['pants'].add(*tube(pp,pr,ft,24));ps=Surf(pp,np.stack([pr,pr],1),ft)
        for a,t0,k in((-.50,14.6,1.),(.55,15.0,1.),(2.4,14.6,1.),(-.2,12.6,.8),(.9,12.0,.8),(3.0,12.4,.8)):strip(P,'pants2',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.7,PI/2+a+.95)],A([.0006]*3+[.0050]*4+[.0006]*4)*k,.002)
        for a,t0 in((.0,7.6),(.9,7.0),(-.8,8.6)):strip(P,'pants2',ps,[(t0,PI/2+a),(t0+1.1,PI/2+a+.55)],[.0006,.0040,.0052,.0040,.0020,.0006],.002)
        strip(P,'pants2',ps,[(1.2,PI/2-s*.9),(2.6,PI/2-s*.5),(4.2,PI/2-s*.2)],[.0006]*3+[.0044]*5+[.0006]*3,.002)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.040,.01,-.025,-.060,-.085,-.098)],[(.150,.108),(.166,.118),(.172,.120),(.150,.108),(.090,.074),(.02,.02)],fw,26,False))
    return G,ac.end()
# ================================================================ VEXIA
VX=dict(name='vexia',hipz=1.005,th=.466,sh=.448,torso=.455,neck=.074,nw=.80,ua=.262,fa=.240,shx=.154,hx=.086,head=.121,hs=.72,fs=.82)
VXM=dict(head='vface',skin='vskin',neck='vneck',nshade='vshade',nink='nink',line='vline',hair='vhair',hair2='vhair2',shine='vshine',temple='vtemple',tie='vtie',stud='vstud',vest='vvest',vest2='vvest2',fin='vfin',fin2='vfin2',clasp='vclasp',claspg='vclaspg',claspw='vclaspw',leg='vleg',leg2='vleg2',pipe='vpipe',belt='vbelt',buck='vbuck',gaunt='vgaunt',gaunt2='vgaunt2',vent='vvent',ventw='vclaspw',glove='vglove',wrap='vwrap',scuff='vscuff',soot='vsoot',boot='vboot',boot2='vboot2')
VXI=dict(nshade=0,nink=0,line=0,shine=0,hair2=0,temple=.3,stud=.4,vest2=.35,fin2=.4,clasp=.8,claspg=0,claspw=0,ventw=0,pipe=0,leg2=.6,belt=.8,buck=.7,vent=.3,gaunt2=.6,scuff=0,soot=0,boot2=.6,tie=.7)
VXF=('fin','fin2','clasp','claspg','claspw')
VB=[(((-.02,-.54,.66),(-.40,-.92,1.24),(-1.00,-.92,.44),(-.84,-.64,-1.00)),.27,(-.30,-1,0)),(((-.14,-.44,.84),(-.62,-.76,1.42),(-1.14,-.72,.86),(-1.62,-.50,.02)),.25,(-.20,-1,.1)),(((-.08,-.48,.76),(-.56,-.84,1.34),(-1.12,-.82,.60),(-1.32,-.56,-.52)),.26,(-.25,-1,0)),(((.00,-.57,.62),(-.22,-.94,1.02),(-.66,-.96,.36),(-.56,-.72,-.66)),.13,(-.15,-1,0)),(((-.36,.02,.84),(-.90,.00,1.10),(-1.10,.10,.10),(-1.08,.18,-1.10)),.24,(-1,-.6,0)),(((.05,-.57,.60),(.00,-.88,1.00),(-.22,-.96,1.12),(-.52,-.88,.84)),.11,(0,-1,.2))]   # (curve, width, facing)
VP=[((-.62,.20,2.10),.19,(-.10,.0,.46)),((-.10,.26,2.36),.19,(-.04,.0,.46)),((.74,.36,2.50),.23,(.08,.05,.56)),((1.50,.50,2.04),.23,(.34,.08,.54)),((1.84,.62,1.42),.22,(.50,.12,.48)),((1.90,.72,.72),.22,(.58,.16,.40)),((1.66,.80,.04),.22,(.56,.20,.30))]
VTIE=A([.05,.36,1.46])
def vshell(P,G,r,lo):   # hair combed up from the hairline to the tie
    m,n=48,12;V=[];ln=[]
    pt_=lambda f,b:(lambda v,l,e:A([v[0]*1.06*cos(f)**.72*(1+.10*sin(2*f))+VTIE[0]*e,(v[1]*1.06)*cos(f)**.72*(1+.10*sin(2*f))+VTIE[1]*e,l+(VTIE[2]-l)*sin(f)]))(hsec(min(.55,lo(b)),b),lo(b),sin(f)**2)
    for i in range(n):
        for j in range(m):V.append(pt_(i/(n-1)*PI/2*.97,2*PI*j/m))
    P['hair'].add((A(V)*r)@G['HM'].T+G['hc'],gridf(n,m))
    for b,f0,w in((-2.05,.30,.012),(-1.80,.20,.015),(-1.50,.24,.012),(-1.24,.18,.016),(-1.00,.26,.012),(-.72,.22,.014),(-.35,.25,.012),(.2,.25,.012),(.9,.2,.014),(1.5,.2,.014),(2.2,.2,.014),(2.9,.22,.012)):
        L=A([pt_(f,b)*1.006 for f in np.linspace(f0,1.36,9)]);L=(L*r)@G['HM'].T+G['hc'];rr=w*r*np.sin(np.linspace(.1,PI-.1,9))+.0002;P['hair2'].add(*tube(L,np.stack([rr,rr*.5],1),nz(L[4]-G['hc']),6))
def vexia(ac,p,gl=1,dmg=0):   # gl 1: gauntlets on. dmg 1: soot, loosened hair
    rig.ZW=JAWV;c=VX;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);ears(P,G,r,'line');chinink(P,G,r,JAWV);chinshade(P,'nshade',G,c,1.10,.40);wv=p['wind'];wt=p['wt'];g_=p['grav'];HM=G['HM'];H_=lambda v:G['hc']+HM@(A(v,float)*r)
    # shaved left temple and nape, lime hair pulled up to the crown
    hcap(P,G,r,'temple',1.028,lambda b:(-.52 if sin(b)>.25 else np.interp(sin(b),[-1,-.46,-.32,.05,.25],[.80,.66,.02,-.14,-.52])))
    def lo(b):
        l=np.interp(cos(b),[-1,-.4,.3,1],[-.06,.42,.62,.60]);return float(np.interp(sin(b),[-1,-.55,.2,1],[.70,.56*.4+l*.6,l,.30]))
    vshell(P,G,r,lo);sag=lambda i:wv*(.10+.05*sin(i*2.1+wt));rt=VTIE
    for i,(q,w,fc) in enumerate(VB):
        q=[A(v,float) for v in q];q[3]=q[3]+(A([.05*(-1)**i,-.03,-.10-.05*(i%3)]) if dmg else 0);flame(P,G,r,q,w,'hair',.30,sag(i),None,fc,(.62,1.,.94,.56,.26,.0))
        if w>.28:
            for a_,b_,c_ in((.42,.95,-.30),(.50,.90,.34)):   # shadow slits near the tips
                Q=lambda u:(1-u)**3*q[0]+3*u*(1-u)**2*q[1]+3*u*u*(1-u)*q[2]+u**3*q[3];sd=nz(np.cross(q[3]-q[2],A(fc,float)));fo=nz(A(fc,float))*w*.31;L=[Q(a_+(b_-a_)*v)+sd*w*c_*(1-v)+fo*(1.02-.75*v) for v in(0,.33,.66,1.)];flame(P,G,r,L,.030,'hair2',.35,sag(i)*.8,None,fc,(.0,.8,1.,.7,.3,.0))
    tz=nz(HM@A([.10,.45,.90]));tc=H_(rt);P['tie'].add(*tube([tc-tz*.012,tc-tz*.008,tc+tz*.010,tc+tz*.014],[.027,.032,.031,.026],HM@A([1.,0,0]),14,False));tc=tc+tz*.010;r0=rt+A([.01,.05,.07])
    for i,(t,w,c1) in enumerate(VP):t=A(t);b1=r0+A(c1);flame(P,G,r,(r0,b1,b1*.45+t*.55+A([.05*np.sign(t[0]),0,.12]),t),w,'hair',.40,wv*(.14+.05*i),None,(0,-1,.1),(.50,1.,.90,.52,.24,.0))
    for i,(x,Ln,w,ph) in enumerate(((.20,.34,.042,.0),(.46,.42,.050,.7),(.72,.44,.050,1.3),(.98,.38,.044,2.0),(1.20,.29,.036,2.8))):
        C=strand(tc,HM@A([x*.95,.55,.40-.06*(i%2)]),nz(g_+HM@A([x*.06,.08,0])),wv*(1.05+.1*(i%3)),wt,Ln*(1.06 if dmg else 1.),15,2.0,ph,.20);C=C+(HM@A([1.,0,0]))*(x*.020*np.sin(np.linspace(0,PI,15)))[:,None];lockc(P,'hair',C,w,HM@A([0,1.,.2]),.42)
        for sg in(-1,1):lockc(P,'hair2',C[4:-1]+HM@A([.012*(-1)**i,.0,0])+sg*nz(HM@A([0,1.,.25]))*w*.40,w*.13,HM@A([0,1.,0]),.6,6)
    for v,q in(((.800,.075,-.22),.036),((.850,.10,-.04),.034),((.840,.11,.08),.032),((.665,.02,-.44),.046)):P['stud'].add(*sphere(H_(v),(r*q,)*3,HM,6,8))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.026]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2-s*a
    # midriff
    mp=[L(0,.0),L(0,.6),L(1,.4),L(2,.2),L(3,.2)];mr=[(.140,.102),(.120,.092),(.098,.080),(.099,.082),(.112,.090)];P['skin'].add(*tube(mp,mr,fw,28,False));ms=Surf(mp,mr,fw)
    strip(P,'line',ms,[(1.55,-PI/2),(1.25,-PI/2)],[.0006,.0024,.0034,.0034,.0024,.0006],.002);strip(P,'line',ms,[(3.2,-PI/2),(2.0,-PI/2)],[.0006,.0012,.0016,.0016,.0010,.0006],.002)
    for s in(1,-1):strip(P,'line',ms,[(3.0,an(s,.60)),(2.0,an(s,.62)),(1.0,an(s,.80))],[.0006]*3+[.0024]*5+[.0006]*3,.002)
    # cropped armoured vest
    vp=[L(2,.45),L(2,.62),pt[3],pt[4],pt[5],L(5,.90),ex];vr=[(.112,.090),(.118,.098),(.124,.106),(.137,.114),(.139,.104),(.118,.074),(.070,.062)];P['vest'].add(*tube(vp,vr,fw,32,False));vs=Surf(vp,vr,fw);yoke(P,'vest',G,CM,.070)
    for s in(1,-1):P['vest'].add(*sphere(pt[4]+CM@A([s*.056,-.062,.004]),(.066,.060,.058),CM,10,16))
    plate(P,'vest2',L(2,.62)+CM@A([0,-.100,.012]),CM@A([1.,0,0]),CM@A([0,0,1.]),[(-.070,-.026),(-.036,-.040),(.036,-.040),(.070,-.026),(.062,.024),(-.062,.024)],.012,3.)
    for s in(1,-1):
        plate(P,'vest2',vs.at(1.35,an(s,.98),.002)[0],np.cross(CM@A([0,0,1.]),vs.at(1.35,an(s,.98))[1]),CM@A([0,0,1.]),[(-.036,-.018),(.036,-.018),(.036,.018),(-.036,.018)],.011,2.)
        strip(P,'vest2',vs,[(1.3,an(s,1.30)),(3.0,an(s,1.12)),(4.4,an(s,.98))],.0030,.004,.002);strip(P,'vest2',vs,[(1.0,an(s,PI-.86)),(2.4,an(s,PI-.80)),(3.2,an(s,PI-.42)),(3.2,an(s,PI-.02))],.0026,.004,.002)
    strip(P,'vest2',vs,[(.9,a) for a in np.linspace(-PI,PI,15)],.0060,.005,.001,3)
    cl=pt[5]+CM@A([0,-.112,-.018]);G['clasp']=cl+CM@A([0,-.02,0]);cx,cz=CM@A([1.,0,0]),nz(CM@A([0,-.22,1.]));sh_=[(-.044,.028),(.044,.028),(.060,.004),(0,-.052),(-.060,.004)]
    plate(P,'fin2',cl,cx,cz,[(a*1.22,b*1.22) for a,b in sh_],.013);plate(P,'clasp',cl+CM@A([0,-.011,0]),cx,cz,sh_,.007);plate(P,'claspg',cl+CM@A([0,-.0165,0]),cx,cz,[(a*.68,b*.68) for a,b in sh_],.004);plate(P,'claspw',cl+CM@A([0,-.0200,0]),cx,cz,[(a*.40,b*.40) for a,b in sh_],.003)
    collar(P,'vest','vest2','vest2',ex+CM@A([0,.004,-.012]),CM,(.074,.068),(.092,.082),.082,2.55,.010,.012,.010)
    if dmg:soots(P,'soot',vs,(([(4.6,an(1,.60)),(3.4,an(1,1.0))],.046),([(3.6,an(-1,.70)),(2.0,an(-1,1.1))],.050),([(2.2,an(1,.5)),(1.1,an(1,.9))],.034)),.006)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);H=g['h'];q=bareArm(P,g,s,CM,H,.78);armhole(P,'vest',g,s,CM,.062)
        # shoulder fins: cap, long side fin, upright spike, front clamp
        o=g['sh'];M=lambda v:o+CM@A([s*v[0],v[1],v[2]]);P['fin2'].add(*tube([M((-.044,0,.030)),M((-.012,0,.038)),M((.022,0,.026))],[(.018,.050),(.024,.058),(.018,.050)],fw,10))
        P['fin'].add(*tube([M((-.020,0,.044)),M((.024,.002,.038)),M((.070,.006,.036)),M((.158,.012,.056))],[(.026,.060),(.044,.066),(.034,.046),(.001,.001)],fw,6,False));P['fin'].add(*tube([M((-.046,.018,.046)),M((-.036,.030,.092)),M((-.006,.056,.186))],[(.026,.036),(.021,.028),(.001,.001)],fw,5,False))
        plate(P,'fin',M((-.050,-.070,.018)),CM@A([1.,s*.35,0]),nz(CM@A([0,.45,1.])),[(-.026,-.036),(.026,-.036),(.030,.020),(.018,.036),(-.018,.036),(-.030,.020)],.018)
        fn=nz(g['f']);nn=nz(g['n']-fn*(g['n']@fn));xx=np.cross(fn,nn);hc=H+fn*.026
        hand2(P['glove'],P['skin'],hc,fn,nn,c['hs'],p['k'+Ls],Ls=='L','V'+Ls,1.05);pc=hc+fn*.020+nn*.030;G[Ls]['palm']=pc+nn*.006;G[Ls]['cuff']=H-d*.09
        if gl:   # long crimson gauntlets, vents on the forearm and in the palm
            ou=nz(-nn-d*(-nn@d));sd=np.cross(d,ou);P['gaunt'].add(*tube([H-d*.196,H-d*.188,H-d*.120,H-d*.036,H-d*.026],[.050,.0585,.0560,.0450,.040],ou,8,False))
            for z,R_,w in((.182,.0650,.015),(.030,.0510,.014)):e=H-d*z;P['gaunt2' if z>.1 else 'gaunt'].add(*tube([e-d*w,e-d*(w-.004),e+d*(w-.004),e+d*w],[R_*.92,R_,R_*.98,R_*.90],ou,8,False))
            plate(P,'gaunt',H-d*.112+ou*.048,sd,d,[(-.030,-.062),(.030,-.062),(.036,.010),(.020,.066),(-.020,.066),(-.036,.010)],.017,5.,peak=.006)
            for e_ in(-1,1):plate(P,'vent',H-d*.108+ou*.064+sd*e_*.016,sd,d,[(-.0050,-.036),(.0050,-.036),(.0050,.030),(-.0050,.030)],.005)
            plate(P,'gaunt',hc-nn*.026+fn*.010,np.cross(fn,-nn),fn,[(-.032,-.030),(.032,-.030),(.036,.012),(.024,.028),(-.024,.028),(-.036,.012)],.014,5.)
            for R_,part,z in((.027,'gaunt2',0.),(.0205,'vent',.004),(.0115,'ventw',.007)):P[part].add(*tube([pc+nn*(z-.004),pc+nn*(z+.002)],[R_,R_*.92],fn,14,False))
        else:
            P['wrap'].add(*tube([H-d*.150,H-d*.142,H-d*.080,H-d*.004],[.040,.0435,.0410,.0360],fw,16,False));ws=Surf([H-d*.142,H-d*.006],[(.0440,)*2,(.0366,)*2],fw)
            for k in range(4):strip(P,'scuff',ws,[(.12+.22*k,-PI),(.05+.22*k,0),(.15+.22*k,PI)],.0018,.003,.001,8)
        # leggings with lime piping, knee pads, laced boots
        an_,u_,ft=tallboot(P,G,g,c,.235,1);pp=curve3(g['hj'],g['kn'],an_+u_*.215,17,.24);pr=np.interp(np.linspace(0,1,17),[0,.18,.44,.56,.72,.90,1],[.074,.093,.071,.063,.067,.055,.051]);P['leg'].add(*tube(pp,pr,ft,22));ps=Surf(pp,np.stack([pr,pr],1),ft)
        def oa(t,k):i=int(min(15,max(0,round(t))));X=G['RT']@A([s*1.,0,0]);a=math.atan2(X@ps.U[i],X@ps.S[i]);a=(a-PI/2+PI)%(2*PI)-PI;return PI/2+a*k   # k 0: front, 1: outer side
        strip(P,'pipe',ps,[(t,oa(t,k)) for t,k in((.9,.50),(2.6,.50),(4.6,.46),(5.4,.20),(6.4,-.34))],.0040,.003,.0015,3);strip(P,'pipe',ps,[(t,oa(t,k)) for t,k in((10.4,.80),(11.4,.64),(13.0,.66),(15.6,.70))],.0036,.003,.0015,3)
        strip(P,'pipe',ps,[(t,oa(t,k)) for t,k in((1.2,1.36),(3.4,1.40),(5.4,1.34),(7.2,1.10),(9.0,1.02),(10.4,.80))],.0036,.003,.0015,3)
        x_,n_=ps.at(8.5,PI/2,-.004);td=nz(pp[10]-pp[6]);plate(P,'leg2',x_,np.cross(-td,n_),-td,[(-.034,-.040),(0,-.056),(.034,-.040),(.040,.022),(.024,.050),(-.024,.050),(-.040,.022)],.018,6.,peak=.006)
    P['leg'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.052,.02,-.02,-.060,-.085,-.098)],[(.136,.101),(.153,.112),(.163,.117),(.142,.106),(.088,.072),(.02,.02)],fw,26,False))
    P['belt'].add(*tube([L(0,.30),L(0,.36),L(0,.72),L(0,.78)],[(.137,.101),(.145,.107),(.133,.101),(.123,.094)],fw,30,False));x0=L(0,.54)+hx@A([0,-.101,0])
    plate(P,'buck',x0,hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.034,-.020),(.034,-.020),(.034,.020),(-.034,.020)],.012);plate(P,'belt',x0+hx@A([0,-.011,0]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.014,-.012),(.014,-.012),(.014,.012),(-.014,.012)],.006)
    return G,ac.end()
KAEL={d:Fig(KA,KAM,kael,KAI,(),0,dmg=d) for d in(0,1)}
VEX={(g,d):Fig(VX,VXM,vexia,VXI,VXF,1,gl=g,dmg=d) for g,d in((1,0),(0,1),(1,1))}
for n_ in list(MN):   # the cast keeps its exact palette through the haze
    if n_!='ink':MT[MN[n_]][12]=.25
