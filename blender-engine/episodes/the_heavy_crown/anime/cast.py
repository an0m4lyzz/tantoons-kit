# RIVEN and VARKOS, built to the turnaround sheets. Pure numpy: pose in, meshes out.
import numpy as np,math
import rig
from rig import tube,shell,sphere,curve3,Surf,strip,plate,panel,collar,hsec,headparts,blade,hcap,yoke,shoe2,hand2,chinshade,body,gridf,nz,RX,RY,RZ,A,frame,soots
from geo import Mesh,mat,tris,join,Build,lib,MN
from math import sin,cos,pi
PI=pi
rig.D0.update(dgL=0,dgR=0)
G_=dict(gloss=0.)
# ---------------------------------------------------------------- palette (exact hexes from the brief; names in the sheets)
mat('rface','#F2D2BD','#CFA38A',soft=.55,tex=1,recv=0,rim=.35);mat('rskin','#F2D2BD','#CFA38A',soft=.12,recv=.05,rim=.6);mat('rneck','#F2D2BD','#CFA38A',soft=.1,recv=0,rim=.3);mat('rnshade','#B98A72','#A87A63',soft=1,recv=0,rim=0)
mat('rhair','#17171f','#0D0D12',rim=.0);mat('rshine','#34374a','#23242f',rim=.0);mat('rfade','#2b2b36','#1d1d26',rim=.6);mat('rviol','#8B5CF6','#6636d0',soft=.15,rim=.0)
mat('rhood','#252834','#161822',rim=.42);mat('rcol','#252834','#161822',rim=.0);mat('rhood2','#343849','#1f2230',rim=.25);mat('rlin','#5B34B8','#3b1f80',rim=.4);mat('rshirt','#16171e','#0f1015',rim=.12);mat('rstrap','#12131a','#0d0d12',rim=.15);mat('rmetal','#5a5f6d','#3a3e4a',gloss=.4,rim=.2);mat('rpant','#1A1B24','#101118',rim=.42);mat('rpant2','#262834','#181a22',rim=.25);mat('rboot','#1A1B24','#101118',gloss=.12,rim=.45);mat('rboot2','#2b2d39','#1a1b24',rim=.25);mat('rglove','#17181f','#0f1014',rim=.3);mat('rhouse','#4a4d5c','#2c2e3a',gloss=.4,rim=.35)
mat('vglow','#8B5CF6',em=1,k=1.25);mat('vcore','#DDD6FE',em=1,k=1.1);mat('dblade','#1b1b24','#0e0e14',gloss=.8,rim=.6);mat('dsteel','#8b90a0','#4d5160',gloss=.5,rim=.4);mat('dspine','#2a2b36','#191a22');mat('soot','#0f0e10','#0b0a0c',rim=0);mat('dust1','#5f5a58','#3f3b3c',rim=.2)
mat('vcrim','#991B1B','#5C0F0F',rim=.0);mat('vcrim2','#991B1B','#5C0F0F',rim=.0);mat('vgun','#2E323D','#1A1D24',rim=.34);mat('vgun2','#444957','#262a34',rim=.34);mat('vgun3','#646b7a','#383d49',rim=.34);mat('vmail','#1b1c22','#111216',rim=.25);mat('vleath','#3a2620','#221512',rim=.2);mat('vplume','#B91C1C','#7a1010',rim=.12);mat('vplume2','#8a1414','#560a0a',rim=.0);mat('vhorn','#8d8372','#5b5247',rim=.8);mat('vhorn2','#6d6354','#443c33');mat('vslot','#08080b',em=1)
mat('eye','#FF9E00',em=1,k=1.25);mat('eyec','#FFE7A0',em=1,k=1.3);mat('eyedim','#8a4300',em=1);mat('vcloth','#6b1212','#3d0909',rim=.4);mat('scorch','#8B5CF6','#4a2a9a',soft=.6,rim=0);mat('crackd','#0b0a0e',em=1)
mat('mag','#FF5500',em=1,k=1.25);mat('maghot','#FFAE00',em=1,k=1.3);mat('sblade','#23212b','#141219');mat('sedge','#9aa0ae','#575c6b');mat('sguard','#3a3e4a','#20232c')
class Fig:
    def __init__(s,cfg,mats,fn,ink,flat=(),**kw):s.ac=rig.Actor(cfg,{k:k for k in mats});s.mats=mats;s.fn=fn;s.ink=ink;s.flat=set(flat);s.T={};s.cfg=cfg;s.kw=kw
    def pose(s,p):
        G,vs=s.fn(s.ac,p,**s.kw);R,T=p.get('xf',(np.eye(3),np.zeros(3)));L=[]
        for k,v in vs.items():
            if k not in s.T:s.T[k]=tris(s.ac.parts[k].F)
            uv=None
            if k=='head':u=s.ac.parts[k].uv0;uv=np.stack([np.clip(u[:,0]*500/720+.5,.01,.99),np.clip(u[:,2]*500/1050+.5,.01,.99)],1);bk=u[:,1]>.02;uv[bk]=(.03,.30)
            m=s.mats[k];m=m if isinstance(m,tuple) else (m,);L.append(Mesh(v@R.T+T,s.T[k],m[0],s.ink.get(k,1.),k in s.flat,uv,cast=k not in('head',)))
        xfG(G,R,T);return G,L
def xfG(G,M,T):
    pt=lambda q:M@A(q,float)+T
    for k in('ch','nk','hc','hip','back'):
        if k in G:G[k]=pt(G[k])
    for k in('RT','CM','HM','HMx'):G[k]=M@G[k]
    if 'backn' in G:G['backn']=M@G['backn']
    for L in'LR':
        for k in('sh','el','h','hj','kn','an','sole','emit'):
            if k in G[L]:G[L][k]=pt(G[L][k])
        for k in('f','n','gx'):
            if k in G[L]:G[L][k]=M@G[L][k]
        G[L]['FM']=M@G[L]['FM']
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
# ================================================================ RIVEN
RV=dict(name='riven',hipz=.865,th=.395,sh=.385,torso=.505,neck=.070,nw=.98,ua=.262,fa=.246,shx=.182,hx=.086,head=.134,hs=.86,fs=1.02)
RVM={k:k for k in()}
RVM=dict(col='rcol',head='rface',skin='rskin',neck='rneck',nshade='rnshade',fade='rfade',hair='rhair',shine='rshine',streak='rviol',hood='rhood',lin='rlin',seam='rhood2',shirt='rshirt',strap='rstrap',metal='rmetal',pants='rpant',pock='rpant2',boot='rboot',boot2='rboot2',glove='rglove',hand='rskin',house='rhouse',glow='vglow',core='vcore',lace='rhood2',soot='soot',dust='dust1')
RVI=dict(shine=0,seam=.35,glow=.3,core=0,nshade=0,lace=.5,soot=0,dust=0,metal=.7,pock=.7,streak=.9,skin=.85,strap=.6,house=.8,fade=.3)
K1=(1.05,1.10,.92,.55,.0);K3=(1.0,1.05,.86,.50,.0);K2=(1.15,1.05,.80,.42,.0)
# base, bend, tip (head units; -y is the face), width, part. Bangs start inside the cap, on the hairline
RH_=[((-.16,-.50,1.02),(-.58,-1.14,.98),(-.60,-.84,-.12),.215,'streak',(.85,1.05,1.0,.60,0.)),((-.34,-.40,1.0),(-.84,-1.00,.92),(-.84,-.66,.06),.215,'hair',K1),
 ((-.02,-.52,1.0),(-.24,-1.14,.98),(-.28,-.94,.22),.205,'hair',K1),((.14,-.52,1.0),(.10,-1.14,.98),(-.02,-.94,.34),.200,'hair',K1),((.26,-.46,1.0),(.42,-1.08,.98),(.28,-.92,.26),.215,'hair',K1),((.36,-.36,1.0),(.76,-.94,.96),(.64,-.76,.26),.220,'hair',K1),((.44,-.20,.98),(.96,-.66,.92),(.86,-.52,.12),.220,'hair',K1),
 ((-.46,-.18,.98),(-1.00,-.56,.86),(-.94,-.40,-.02),.220,'hair',K1),((-.50,.06,.96),(-1.02,-.18,.86),(-.99,-.10,.16),.230,'hair',K1),((.50,.06,.96),(1.02,-.20,.86),(.99,-.12,.18),.230,'hair',K1)]
# the volume itself is one shell (hcap); these are only the sharp tips that break its outline, combed towards his left
_TIP=[(.05,-.62,1.18,.52,-.94,1.12),(-.34,-.58,1.16,-.72,-.86,1.20),(.38,-.34,1.24,.92,-.46,1.30),(-.22,-.16,1.32,-.40,-.34,1.58),(.16,.04,1.34,.50,-.02,1.60),(-.56,-.12,1.14,-1.02,-.22,1.24),(.68,-.10,1.08,1.20,-.12,1.08),(-.42,.30,1.22,-.80,.46,1.40),(.40,.36,1.24,.88,.48,1.36),(.0,.45,1.28,.12,.86,1.40),
 (-.80,.12,.88,-1.24,.12,.84),(.84,.18,.82,1.26,.24,.72),(-.66,.56,.90,-1.02,.86,.84),(.62,.62,.90,.96,.92,.82),(.0,.84,.96,.04,1.20,.88),(-.88,.02,.58,-1.14,.0,.38),(.90,.06,.56,1.16,.08,.36),(-.72,.62,.58,-.96,.84,.38),(.70,.66,.58,.94,.88,.38)]
RH_+=[((x*.55,y*.55,z*.80),(x*1.02,y*1.02,z*1.02),(x1,y1,z1),.32 if z>1.05 else .27,'hair',K3) for x,y,z,x1,y1,z1 in _TIP]+[((x*.6,.50,.80),(x*.86,.88,.50),(x*.80,.82+.08*(1-x*x),.06),.230,'hair',K1) for x in np.linspace(-.90,.90,6)]
def hairshell(P,G,r):   # rounded, slightly lifted volume above the undercut
    m,n=44,10;V=[]
    for i in range(n):
        f=i/(n-1)*pi/2*.985
        for j in range(m):
            b=2*PI*j/m;lo=np.interp(sin(b),[-1,-.5,0,1],[.78,.64,.40,.18]);v=hsec(min(.55,lo),b);k=1.10*cos(f)**.72;V.append(A([v[0]*k,(v[1]-.03)*k+.03,lo+(1.36-lo)*sin(f)+.035*sin(b*5+1.)*sin(2*f)]))
    P['hair'].add((A(V)*r)@G['HM'].T+G['hc'],gridf(n,m))
def bootR(P,G,g,c):
    an_=g['an'];u_=nz(g['kn']-an_);f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];fs=c['fs'];ft=G['RT']@A([0,-1.,0]);shoe2(P['boot'],P['boot2'],so,f,uu,fs,1.08)
    P['boot'].add(*tube([an_-u_*.03,an_+u_*.05,an_+u_*.13,an_+u_*.165,an_+u_*.175],[.056,.057,.062,.067,.062],ft,18,False));bt=Surf([an_-u_*.03,an_+u_*.05,an_+u_*.13,an_+u_*.165],[(.056,)*2,(.057,)*2,(.062,)*2,(.067,)*2],ft)
    for t in(1.0,1.9,2.75):strip(P,'boot2',bt,[(t,a) for a in np.linspace(-PI,PI,9)],.0105,.007,.001,3)
    x=np.cross(f,uu)
    for q in(.05,.085):ce=so+f*q*fs+uu*(.112-.35*(q-.05))*fs;P['boot2'].add(*tube([ce-x*.064-uu*.050,ce-x*.050-uu*.010,ce+uu*.012,ce+x*.050-uu*.010,ce+x*.064-uu*.050],[(.011,.006)]*5,f,8,False))
    return an_,u_,ft
def riven(ac,p,torn=0,dmg=0):
    c=RV;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];headparts(P,G,c);chinshade(P,'nshade',G,c);wv=p['wind'];wt=p['wt']
    # undercut: dark fade on the sides and back, chunky top on a cap that sits on the skull
    hcap(P,G,r,'fade',1.030,lambda b:(-.55 if sin(b)>.25 else np.interp(sin(b),[-1,-.42,-.30,.05,.25],[.78,.64,.06,-.10,-.55])));hairshell(P,G,r)
    lo_=.10 if dmg>1 else 0
    for i,h in enumerate(RH_):
        tp=A(h[2],float)
        if dmg>1 and i<10:tp=tp+A([.02*(-1)**i if i else -.03,-.02,-.07-.04*(i%3)])   # loosened by the beating, still rooted
        blade(P,G,r,h[0],h[1],tuple(tp),h[3],h[4],.26 if h[5] is K3 else .34,wv*(.085+.05*sin(i*2.1+wt)),10,h[5])
    H_=lambda v:G['hc']+G['HM']@(A(v,float)*r)
    for x,z,l_ in((.16,.92,.20),(.34,.86,.24),(.42,.92,.14),(-.72,.72,.20),(.78,.70,.22),(.04,.98,.12)):
        q=[A([x*.94,-.60-.36*(1-x*x),z+.12]),A([x,-.66-.38*(1-x*x),z]),A([x*1.05,-.68-.36*(1-x*x),z-l_])];P['shine'].add(*tube([H_(v) for v in q],[(.0008,.0008),(.0036,.0014),(.0006,.0006)],G['HM']@A([0,-1.,0]),6))
    S=G['SP'];pt=[a for a,_ in S];CM=G['CM'];fw=CM@A([0,1.,0]);hx=G['HMx'];ex=G['ch']+CM@A([0,.004,.028]);L=lambda i,f:pt[i]+(pt[i+1]-pt[i])*f;an=lambda s,a:-PI/2+s*a
    # turtleneck and undershirt
    P['shirt'].add(*tube([L(0,-.35),L(0,.1),pt[1],pt[2],pt[3],pt[4],pt[5],pt[6],ex],[(.122,.094),(.114,.087),(.111,.085),(.115,.088),(.125,.097),(.137,.104),(.146,.104),(.118,.070),(.064,.060)],fw,28,False))
    P['shirt'].add(*tube([ex-CM@A([0,0,.02]),ex+CM@A([0,-.004,.018]),G['nk']+CM@A([0,.006,.030]),G['nk']+CM@A([0,.006,.036])],[(.092,.092),(.076,.076),(.068,.067),(.063,.062)],fw,20,False))
    # cropped hoodie, zipped at the chest, split towards the hem
    yoke(P,'hood',G,CM,.092);JP=[L(2,.05),L(2,.55),L(3,.2),L(4,.0),L(4,.8),L(5,.7),pt[6]+CM@A([0,0,.012]),ex+CM@A([0,0,-.004])];sw_=wv*.12;JP[0]=JP[0]+sw_;JP[1]=JP[1]+sw_*.5
    jr=A([(.150,.124),(.156,.129),(.164,.135),(.172,.140),(.176,.140),(.166,.126),(.128,.098),(.086,.078)]);op=A([.62,.50,.34,.16,.05,.05,.16,.34])
    P['hood'].add(*shell(JP,jr,-PI/2+op-2*PI,-PI/2-op,.013,fw,40));sf=Surf(JP,jr,fw)
    strip(P,'seam',sf,[(.16,an(1,op[0]+.02)),(.16,an(1,1.7)),(.16,PI/2),(.16,an(-1,1.7)-0*PI)] if 0 else [(.16,a) for a in np.linspace(-PI/2+op[0]+.03,-PI/2+2*PI-op[0]-.03,13)],.0125,.005)
    for s in(1,-1):
        ed=[sf.at(t,an(s,np.interp(t,range(8),op)),.001)[0] for t in np.linspace(0,6.4,12)];P['seam'].add(*tube(ed,[.0062]*12,fw,6))
        strip(P,'seam',sf,[(4.6,an(s,.95)),(3.2,an(s,1.15)),(.4,an(s,1.10))],[.0012]*3+[.0030]*5+[.0012]*3,.003)
    # hood: bag resting on the shoulders behind, raised collar with violet lining
    bc=G['ch']+CM@A([0,.092,.055]);sg=wv*.10
    P['hood'].add(*tube([bc+CM@A([-.150,-.045,.010]),bc+CM@A([-.105,.012,.000])+sg*.4,bc+CM@A([0,.046,-.030])+sg,bc+CM@A([.105,.012,.000])+sg*.4,bc+CM@A([.150,-.045,.010])],[(.034,.050),(.050,.074),(.058,.096),(.050,.074),(.034,.050)],CM@A([0,0,1.]),16))
    strip2=[bc+CM@A([x,.046+.056-.35*x*x*6*.35,.030-.02*abs(x)*6])+sg for x in np.linspace(-.12,.12,9)];P['seam'].add(*tube(strip2,[.004]*9,fw,6))
    collar(P,'col','lin','col',ex+CM@A([0,.010,-.020]),CM,(.104,.092),(.150,.118),.070,2.30,.020,.022,.012)
    for s in(1,-1):   # drawstrings
        a=ex+CM@A([s*.050,-.092,.006]);q=[a,a+CM@A([s*.006,-.030,-.05]),a+CM@A([s*.004,-.034,-.11])+wv*.10,a+CM@A([s*.0,-.034,-.165])+wv*.25];P['lace'].add(*tube(q,[.0052]*4,fw,6));P['metal'].add(*tube([q[-1],q[-1]+nz(q[-1]-q[-2])*.022],[.0066,.0066],fw,6))
    # asymmetrical utility strap: over the right shoulder, buckle on the sternum, second band under the arm
    dg=[(6.3,an(-1,1.25)),(5.4,an(-1,.98)),(4.4,an(-1,.55)),(3.5,an(1,.02)),(2.4,an(1,.62)),(1.4,an(1,1.15)),(1.0,an(1,1.7)),(1.3,an(1,2.4)),(3.0,an(1,PI)),(5.0,an(1,PI+1.0)),(6.3,an(1,2*PI-1.45))];strip(P,'strap',sf,dg,.0165,.008,.006);strip(P,'strap',sf,[(3.45,an(-1,.02)),(2.5,an(-1,.70)),(1.9,an(-1,1.4)),(2.0,an(-1,2.2)),(3.0,an(-1,PI))],.0135,.007,.005)
    x2,n2=sf.at(3.0,an(1,PI),.012);plate(P,'metal',x2,CM@A([1.,0,0]),CM@A([0,0,1.]),[(-.026,-.018),(0,-.034),(.026,-.018),(.026,.018),(0,.034),(-.026,.018)],.010)
    x_,n_=sf.at(5.2,an(-1,.92),.012);plate(P,'strap',x_,np.cross(CM@A([.5,0,.85]),n_),CM@A([.5,0,.85]),[(-.024,-.034),(.024,-.034),(.024,.034),(-.024,.034)],.016)
    if dmg:   # soot and dust, never blood
        soots(P,'soot',sf,(([(5.0,an(1,.70)),(3.4,an(1,1.0))],.046),([(2.4,an(-1,1.0)),(.9,an(-1,1.3))],.050),([(4.6,an(-1,2.3)),(2.6,an(-1,2.7))],.056))[:3 if dmg>1 else 2],.0030);soots(P,'dust',sf,(([(3.6,an(1,1.35)),(2.2,an(1,1.7))],.034),([(1.6,an(1,.75)),(.5,an(1,1.0))],.030)),.0042)
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;d=nz(g['h']-g['el']);u0=nz(g['el']-g['sh']);H0=g['h'];tn=torn and s>0
        a0=g['sh']-u0*.020+CM@A([-s*.012,0,.006]);end=.40 if not tn else -.42   # sleeve pushed up to mid forearm; the left one rips off above the elbow
        full=curve3(a0,g['el'],H0,17,.30);ln=np.r_[0,np.cumsum(np.linalg.norm(np.diff(full,axis=0),axis=1))];eL=np.linalg.norm(g['el']-a0);Ls_=eL+(np.linalg.norm(H0-g['el'])*end if end>0 else eL*end);tt=np.linspace(0,Ls_,12);q=np.stack([np.interp(tt,ln,full[:,k]) for k in range(3)],1)
        rr=A([.066,.074,.074,.070,.066,.063,.064,.066,.066,.069,.067,.058]) if not tn else A([.066,.074,.074,.072,.070,.069,.068,.068,.069,.070,.071,.070]);rr=rr*(1+.018*np.sin(np.arange(12)*2.4+s))
        P['hood'].add(*tube(q,rr,fw,18,not tn));ss=Surf(q,np.stack([rr,rr],1),fw)
        if not tn:strip(P,'seam',ss,[(10.2,a) for a in np.linspace(-PI,PI,9)],.0095,.005,.001,3);strip(P,'seam',ss,[(8.4,a+.3) for a in np.linspace(-.9,1.2,5)],[.0008]*3+[.003]*14+[.0008]*4,.002)
        else:   # ragged edge and hanging threads
            e=nz(q[-1]-q[-2]);X0=ss.S[-1];Y0=ss.U[-1]
            for i in range(9):b=2*PI*i/9;o=q[-1]+(X0*cos(b)+Y0*sin(b))*.068;ln_=.030+.030*((i*7)%4)/3;P['hood'].add(*tube([o-e*.02,o+e*ln_*.5,o+e*ln_+wv*.06+A([0,0,-.012])],[(.020,.007),(.013,.005),(.0012,.001)],nz(o-q[-1]),6))
        # upper sleeve pocket and strap
        x_,n_=ss.at(3.4,np.arctan2((CM@A([s,0,0]))@ss.U[3],(CM@A([s,0,0]))@ss.S[3]),.001);td=-u0;plate(P,'seam',x_,np.cross(td,n_),td,[(-.030,-.040),(.030,-.040),(.030,.040),(-.030,.040)],.010,3.);plate(P,'strap',x_+n_*.008+td*.024,np.cross(td,n_),td,[(-.033,-.010),(.033,-.010),(.033,.012),(-.033,.012)],.007,3.)
        aq=curve3(g['sh'],g['el'],H0,11,.25);P['skin'].add(*tube(aq,np.interp(np.linspace(0,1,11),[0,.3,.5,.62,.85,1],[.045,.047,.041,.044,.034,.030]),fw,14))
        # tether-reel emitter: housing on the outer forearm, glowing bar, ring where the cable leaves
        o=nz(-g['n']+d*(g['n']@d));xx=np.cross(-d,o);base=H0-d*.105
        for z,rd in((.150,.047),(.052,.040)):P['strap'].add(*tube([H0-d*(z+.013),H0-d*(z-.013)],[rd,rd*.97],o,16,False))
        plate(P,'house',base+o*.036,xx,d,[(-.026,-.082),(.026,-.082),(.034,-.050),(.034,.056),(.022,.086),(-.022,.086),(-.034,.056),(-.034,-.050)],.022,5.);plate(P,'glow',base+o*.060,xx,d,[(-.014,-.056),(.014,-.056),(.017,-.040),(.017,.046),(.010,.060),(-.010,.060),(-.017,.046),(-.017,-.040)],.006,4.);plate(P,'core',base+o*.0665,xx,d,[(-.006,-.040),(.006,-.040),(.006,.044),(-.006,.044)],.002,4.)
        for q_ in(-1,1):P['house'].add(*tube([base+o*.052+xx*q_*.022-d*.070,base+o*.066+xx*q_*.022-d*.040,base+o*.066+xx*q_*.022+d*.044,base+o*.050+xx*q_*.018+d*.078],[.0072]*4,o,6))
        em=base+o*.058+d*.090;RM=np.stack([xx,o,d],1);P['house'].add(*tube([em-d*.012,em+d*.002],[.020,.018],o,12,False));P['glow'].add(*rig.ring(em+d*.004,.0145,.0042,RM,16,6));g['emit']=em+d*.006
        hand2(P['glove'],P['hand'],H0+g['f']*.028,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L','R'+Ls,1.05);f_=nz(g['f']);n__=nz(g['n']-f_*(g['n']@f_));g['gx']=np.cross(f_,n__)*(1 if Ls=='L' else -1);P['glove'].add(*tube([H0-d*.035,H0-d*.018,H0+d*.006],[.035,.037,.034],o,14,False))
        an_,u_,ft=bootR(P,G,g,c);pp=curve3(g['hj'],g['kn'],an_+u_*.150,15,.28);pr=np.interp(np.linspace(0,1,15),[0,.2,.46,.60,.80,.93,1],[.090,.089,.074,.077,.086,.084,.062]);pr=pr*(1+.015*np.sin(np.arange(15)*2.2));P['pants'].add(*tube(pp,pr,ft,20));ps=Surf(pp,np.stack([pr,pr],1),ft);X=G['RT']@A([s*1.,0,0]);pc,pn=ps.at(4.6,np.arctan2(X@ps.U[4],X@ps.S[4]),-.004);td=nz(g['kn']-g['hj']);xx=np.cross(-td,pn)
        plate(P,'pock',pc,xx,-td,[(-.044,.058),(.044,.058),(.044,-.072),(-.044,-.072)],.024,2.);plate(P,'pock',pc+pn*.018-td*.040,xx,-td,[(-.049,.024),(.049,.024),(.049,-.018),(-.049,-.018)],.012,2.)
        for a,t0 in((-.5,12.0),(.7,12.4),(2.4,12.0),(.2,8.6)):strip(P,'pock',ps,[(t0,PI/2+a),(t0-.9,PI/2+a+.35),(t0-1.5,PI/2+a+.95)],[.0006]*3+[.0034]*4+[.0006]*4,.002)
        if s<0:strip(P,'strap',ps,[(3.5,a) for a in np.linspace(-PI,PI,11)],.0125,.008,.002,3);x_,n_=ps.at(3.5,PI/2-.2,.008);plate(P,'metal',x_,np.cross(-td,n_),-td,[(-.016,-.016),(.016,-.016),(.016,.016),(-.016,.016)],.008)
        # empty dagger sheath on the hip (both blades are in his hands)
        hb=pt[0]+hx@A([s*.158,.006,-.022]);hd=nz(td*.85+hx@A([s*.20,.10,-.30]));plate(P,'strap',hb+hd*.10+hx@A([s*.012,0,0]),nz(np.cross(hd,hx@A([s,0,0]))),hd,[(-.020,-.10),(.020,-.10),(.022,.09),(0,.165),(-.022,.09)],.016);P['strap'].add(*tube([hb+hd*.02,hb+hd*.05],[.028,.028],hx@A([0,1.,0]),8,False));P['metal'].add(*tube([hb-hd*.002,hb+hd*.010],[(.030,.020),(.030,.020)],hx@A([s,0,0]),8,False))
        if dmg:soots(P,'dust',ps,(([(8.6,PI/2-.8),(10.2,PI/2-.4)],.028),([(3.4,PI/2+.5),(5.,PI/2+.2)],.024)),.003)
    P['pants'].add(*tube([pt[0]+hx@A([0,0,z]) for z in(.060,.02,-.02,-.055,-.080,-.092)],[(.120,.092),(.130,.100),(.136,.105),(.115,.090),(.075,.062),(.02,.02)],fw,24,False))
    P['strap'].add(*tube([L(0,.06),L(0,.12),L(0,.56),L(0,.62)],[(.132,.104),(.139,.111),(.137,.109),(.130,.103)],fw,28,False));x0=pt[0]+hx@A([0,-.114,.034]);plate(P,'metal',x0,hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.030,-.022),(.030,-.022),(.030,.022),(-.030,.022)],.010);plate(P,'strap',x0+hx@A([0,-.009,0]),hx@A([1.,0,0]),hx@A([0,0,1.]),[(-.016,-.012),(.016,-.012),(.016,.012),(-.016,.012)],.008)
    return G,ac.end()
# ---------------------------------------------------------------- daggers (origin in the fist, blade along +z, cutting edge +x)
DL=.300   # tip of the blade above the fist: short and straight, like the sheet
def dagger(kind='full'):
    b=Build();cut=.165;W=.0195;zs=dict(full=(.040,DL),half=(.040,cut),tip=(cut,DL))[kind];sh=DL-.062   # straight edges, then a plain point
    def slab(o,th,m,ink):n=len(o);cx,cz=np.mean(o,0);V=[(x,y*th*.18,z) for y in(-1,1) for x,z in o]+[(0.,-th,cz),(0.,th,cz)];b.add(V,[((i+1)%n,i,2*n) for i in range(n)]+[(n+i,n+(i+1)%n,2*n+1) for i in range(n)]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,ink)
    lo=[(-W,zs[0]),(W,zs[0])] if kind!='tip' else [(-W,cut-.010),(-.004,cut+.007),(.006,cut-.004),(W,cut+.009)]
    hi=[(W,sh),(0.,DL),(-W,sh)] if kind!='half' else [(W,cut+.009),(.006,cut-.004),(-.004,cut+.007),(-W,cut-.010)]
    slab(lo+hi,.0085,'dblade',.9)
    e=[(W,z) for z in(max(zs[0]+.006,.046),min(sh,zs[1]))] if kind!='tip' else [(W,cut+.012),(W,sh)]
    if kind!='half':e.append((.001,DL-.002))
    v,f=tube([(x,0,z) for x,z in e],[(.0050,.0042)]*len(e),(0,1,0),6);b.add(v,f,'vglow',.3,False);v,f=tube([(x+.0022,0,z) for x,z in e],[(.0020,.0046)]*len(e),(0,1,0),6);b.add(v,f,'vcore',0,False)
    if kind!='tip':
        v,f=tube([(-.040,0,.036),(.040,0,.036)],[(.0085,.013)]*2,(0,1,0),8);b.add(v,f,'rhouse',.7);v,f=tube([(0,0,.036),(0,0,-.055)],[.0115,.0115],(0,1,0),8,False);b.add(v,f,'rstrap',.6);v,f=sphere((0,0,-.062),.015,n=5,m=7);b.add(v,f,'rhouse',.7)
    return b.mesh()
# ================================================================ VARKOS
VK=dict(name='varkos',hipz=1.17,th=.545,sh=.525,torso=.640,neck=.075,nw=1.3,ua=.370,fa=.335,shx=.300,hx=.132,head=.158,hs=1.42,fs=1.55)
VKM=dict(crim='vcrim',crim2='vcrim2',gun='vgun',gun2='vgun2',gun3='vgun3',mail='vmail',leath='vleath',plume='vplume',plume2='vplume2',horn='vhorn',horn2='vhorn2',slot='vslot',eye='eye',eyec='eyec',cloth='vcloth',hexg='vgun3',scorch='scorch',crk='crackd',line='ink')
VKI=dict(plume2=.7,slot=0,eye=0,eyec=0,scorch=0,crk=0,line=0,horn2=.3,hexg=.9,leath=.6,gun3=.8)
SX=[(0,-1.16),(.42,-1.02),(.80,-.66),(1.,-.10),(.92,.52),(.52,.90),(0,.96),(-.52,.90),(-.92,.52),(-1.,-.10),(-.80,-.66),(-.42,-1.02)]   # angular body section, ridge in front
def hwarp(z):return np.interp(z,[-1.02,-.80,-.30,.15,.55,.85,1.05],[.50,.60,.66,.68,.60,.40,.06]),np.interp(z,[-1.02,-.80,-.30,.15,.55,.85,1.05],[.78,.88,.92,.88,.70,.42,.05]),np.interp(z,[-1.02,-.80,-.30,.15,.55,.85,1.05],[.42,.52,.66,.76,.70,.46,.06])
def hpt(z,a,k=1.):   # helm surface: a from -1 (his right) over 0 (ridge) to 1; |a|>1 goes to the back, 2 = nape
    w,f,b=hwarp(z);X=[(0,-f*1.06),(w*.62,-f*.74),(w*1.02,-.10*f),(w*.86,b*.62),(0,b)];s=1 if a>=0 else -1;q=min(3.999,abs(a)*2);i=int(q);u=q-i;x=X[i][0]*(1-u)+X[i+1][0]*u;y=X[i][1]*(1-u)+X[i+1][1]*u;return A([s*x*k,y*k,z])
def varkos(ac,p,dmg=0):
    c=VK;G=body(c,p);P=ac.parts;ac.begin();r=c['head'];wv=p['wind'];wt=p['wt'];S=G['SP'];CM=G['CM'];hx=G['HMx'];fw=CM@A([0,1.,0]);HM=G['HM'];H_=lambda v:G['hc']+HM@(A(v,float)*r);eo_=float(p.get('eyeo',1.));dim=p.get('eyek',1.)
    def ringu(u,rx,ry,dz=None,off=(0,0,0)):   # section on the spine at u (0 hips .. 6 chest top)
        i=int(min(5,max(0,math.floor(u))));f=u-i;C_=S[i][0]*(1-f)+S[i+1][0]*f;M=S[i+1][1] if f>.5 else S[i][1];return [C_+M@(A([x*rx,y*ry,0. if dz is None else dz(x,y)])+A(off)) for x,y in SX]
    # ---- helm: pointed visor, brow ridge, dark Y slot with one burning slit
    zs=(-1.02,-.80,-.30,.15,.55,.85,1.05);as_=np.linspace(-2,2,17)[:-1];P['gun'].add(A([H_(hpt(z,a)+A([0,0,(-.16*max(0,1-abs(a)) if z<-.7 else 0)])) for z in zs for a in as_]),gridf(len(zs),16))
    def patch(part,top,bot,o,am,n=9,k=1.02):   # overlay on the helm between two edge curves
        a=np.linspace(-am,am,n);V=[H_(hpt(top(q),q,k)+A([0,-o,0])) for q in a]+[H_(hpt(bot(q),q,k)+A([0,-o,0])) for q in a];P[part].add(A(V),[(j,j+1,n+j+1,n+j) for j in range(n-1)])
    patch('slot',lambda a:.20+.20*abs(a),lambda a:-.10+.16*abs(a),.010,.62);P['slot'].add(A([H_(A([x,y,z])) for x,y,z in((-.060,-1.045,.02),(.060,-1.045,.02),(.085,-.985,-.55),(.105,-.90,-1.10),(-.105,-.90,-1.10),(-.085,-.985,-.55))]),[(0,1,2,5),(5,2,3,4)])
    h_=.060*eo_;patch('eye',lambda a:.045+.21*abs(a)+h_*(1-.6*abs(a)),lambda a:.045+.21*abs(a)-h_*(1-.6*abs(a)),.024,.52);patch('eyec',lambda a:.045+.21*abs(a)+h_*.42*(1-.8*abs(a)),lambda a:.045+.21*abs(a)-h_*.42*(1-.8*abs(a)),.032,.42)
    # brow plate, cheek guards, crest
    bt=[H_(hpt(z,a,1.075)+A([0,0,0])) for z,a in((.30,0),(.42,.30),(.50,.62),(.46,.95),(.74,.80),(.95,.45),(1.10,0),(.95,-.45),(.74,-.80),(.46,-.95),(.50,-.62),(.42,-.30))]
    P['gun2'].add(A(bt+[H_(A([0,-.60,.78])*1.0)]),[(i,(i+1)%12,12) for i in range(12)])
    for s in(1,-1):
        P['gun2'].add(A([H_(hpt(z,s*a,1.06)) for z,a in((-.16,.13),(.02,.50),(.16,.92),(-.20,1.02),(-.78,.90),(-1.0,.42),(-1.10,.14))]+[H_(hpt(-.45,s*.5,1.10))]),[(i,(i+1)%7,7) if s>0 else ((i+1)%7,i,7) for i in range(7)])
        P['gun3'].add(*tube([H_(hpt(.10,s*1.05,1.0)),H_(hpt(.10,s*1.05,1.16))],[r*.15,r*.13],HM@A([0,0,1.]),8,False))
        hb=A([s*.60,-.06,.52]);P['gun'].add(*tube([H_(hb*.86),H_(hb+A([s*.12,0,.02]))],[r*.24,r*.20],HM@A([0,1.,0]),8,False))
        C_=[hb+A([s*x,y,z]) for x,y,z in((.05,0,0),(.34,-.06,.08),(.50,-.10,.38),(.46,-.10,.76),(.34,-.12,1.10),(.36,-.14,1.40),(.42,-.16,1.58))];P['horn'].add(*tube([H_(q) for q in C_],[r*q for q in(.19,.185,.16,.125,.085,.045,.006)],HM@A([0,1.,0]),8,False))
        for i in(1,2):q=A(C_[i])*.5+A(C_[i+1])*.5;P['horn2'].add(*tube([H_(A(C_[i])*.6+A(C_[i+1])*.4),H_(A(C_[i])*.4+A(C_[i+1])*.6)],[r*(.186-.028*i),r*(.180-.030*i)],HM@A([0,1.,0]),8,False))
    P['gun3'].add(*tube([H_(A([0,-.62,.86])),H_(A([0,-.28,1.10])),H_(A([0,.20,1.08]))],[(r*.05,r*.09),(r*.07,r*.10),(r*.05,r*.06)],HM@A([1.,0,0]),6))
    # ---- tattered horsehair plume
    pb=H_((0,.10,1.06));P['gun3'].add(*tube([pb-HM@A([0,0,.03]),pb+HM@A([0,.012,.045])],[r*.20,r*.24],HM@A([0,1.,0]),8,False));wn=np.linalg.norm(wv);w_=nz(wv*1.0+HM@A([0,.16,0])+A([0,0,-.10]));sd=nz(np.cross(w_,A([0,0,1.])))
    for i in range(11):
        q=np.random.RandomState(i);d0=nz(HM@A([(i-5)*.085,-.05+.10*(i%3),1.]));X=[pb+HM@A([(i-5)*.004,.0,.03])];n=9;Ln=(.52+.22*q.random())*(1.0 if i%2 else 1.1);st=Ln/(n-1);ph=i*.9
        for k in range(1,n):u=k/(n-1);a=wt*.8-u*4.+ph;d=nz(d0*max(0,1.15-u*3.0)+w_*min(1.,u*2.6)*(.6+min(1.,wn*2.5))+A([0,0,-1.])*u*max(.10,.8-wn*2.2)+(sd*sin(a)*.42+A([0,0,1.])*cos(a*.9)*.34)*u);X.append(X[-1]+d*st)
        w0=.026 if i%2 else .034;P['plume' if i%3 else 'plume2'].add(*tube(X,[(w0*k_,w0*.55*k_) for k_ in(.8,1.2,1.3,1.25,1.15,1.0,.78,.45,.02)],sd,6))
    # ---- torso: mail core, crimson breastplate with a ridge, gunmetal back with the hexagonal lock, chevron lames
    fl(P,'mail',[ringu(-.1,.19,.15),ringu(1.,.185,.145),ringu(3.,.20,.155),ringu(6.,.15,.12),ringu(6.6,.10,.095)])
    che=lambda k:(lambda x,y:-k*max(0,-y)**1.6*(1-min(1,abs(x)*1.0)))
    for i,(u0,u1,rx,ry) in enumerate(((2.55,3.5,.238,.188),(1.80,2.75,.224,.176),(1.05,2.0,.216,.170),(.35,1.25,.222,.174))):fl(P,'gun' if i%2 else 'gun2',[ringu(u0,rx*1.02,ry*1.03,che(.065)),ringu(u0+.18,rx*1.045,ry*1.06,che(.065)),ringu(u1,rx*.94,ry*.93,che(.05))])
    br=[ringu(2.95,.262,.206,che(.085)),ringu(3.2,.280,.222,che(.080)),ringu(4.3,.312,.242),ringu(5.3,.300,.222),ringu(6.05,.205,.150),ringu(6.25,.150,.120)]
    fl(P,'crim',br,0,[0,1,2,9,10,11]);fl(P,'gun',br,0,[3,4,5,6,7,8]);fl(P,'gun2',[ringu(2.9,.268,.211,che(.088)),ringu(3.12,.284,.226,che(.084))],0)
    fp=lambda x,z,o=0.:S[5][0]+M5@A([x,-(np.interp(abs(x),[0,.126,.24,.30],[1.16,1.02,.66,.1])*np.interp(z,[-.23,-.12,.03,.14,.20],[.212,.240,.225,.165,.12])+o),z])
    M5=S[5][1]
    P['gun2'].add(A([fp(x,z,.040) for x,z in((-.235,.075),(-.12,.120),(0,.150),(.12,.120),(.235,.075),(.200,.018),(.10,-.045),(0,-.115),(-.10,-.045),(-.200,.018))]+[fp(x,z,-.01) for x,z in((-.235,.075),(-.12,.120),(0,.150),(.12,.120),(.235,.075),(.200,.018),(.10,-.045),(0,-.115),(-.10,-.045),(-.200,.018))]+[fp(0,.02,.062)]),[(i,(i+1)%10,20) for i in range(10)]+[((i+1)%10,i,10+i,10+(i+1)%10) for i in range(10)])
    P['line'].add(*tube([fp(0,z,.004) for z in(-.12,-.17,-.225,-.27)],[.0045,.0055,.0055,.004],CM@A([0,1.,0]),4))
    for s_ in(1,-1):P['line'].add(*tube([fp(s_*x,z,.004) for x,z in((.205,.010),(.225,-.06),(.200,-.14),(.13,-.215))],[.003,.0045,.0045,.002],CM@A([0,1.,0]),4))
    b0=S[4][0]*.55+S[5][0]*.45;M5=S[5][1];bn=M5@A([0,1.,0]);hc_=b0+bn*.222;hp=[(cos(PI/6+i*PI/3),sin(PI/6+i*PI/3)) for i in range(6)];X_,Z_=M5@A([-1.,0,0]),M5@A([0,0,1.])
    plate(P,'gun2',hc_-bn*.02,X_,Z_,[(x*.135,z*.135) for x,z in hp],.030);plate(P,'hexg',hc_+bn*.010,X_,Z_,[(x*.095,z*.095) for x,z in hp],.018);plate(P,'gun',hc_+bn*.026,X_,Z_,[(x*.056,z*.056) for x,z in hp],.012);G['back']=hc_+bn*.050;G['backn']=bn
    for s in(1,-1):   # back plates sweeping from the lock
        plate(P,'gun2',hc_+M5@A([s*.16,-.030,.10]),nz(X_*-s*1.),Z_,[(-.05,-.10),(.09,-.03),(.10,.09),(-.02,.12)] if s>0 else [(.05*-1,-.10),(.09,-.03),(.10,.09),(-.02,.12)],.016)
    # gorget: tall angular collar, open in front
    n=9;gr=[]
    for h,rx,ry in((-.03,.150,.125),(.055,.158,.140),(.125,.172,.160)):gr.append([G['ch']+CM@A([sin(a)*rx,cos(a)*ry-.005,h+.035-(.10 if h>.1 else .05)*max(0,-cos(a))]) for a in np.linspace(-2.55,2.55,n)])
    GN=[[nz(q-(G['ch']+CM@A([0,0,.05]))) for q in row] for row in gr];sheet(P,'gun2',gr,GN,.016)
    plate(P,'gun2',G['ch']+CM@A([0,-.165,-.045]),CM@A([1.,0,0]),nz(CM@A([0,.42,1.])),[(0,-.105),(.078,-.010),(.095,.062),(0,.030),(-.095,.062),(-.078,-.010)],.018,2.,peak=.014)
    # ---- belt, tassets, loin plate, torn cloth
    fl(P,'gun2',[ringu(-.35,.215,.172),ringu(-.15,.232,.186),ringu(.45,.226,.180),ringu(.6,.212,.168)]);pb_=S[0][0];X1,Z1=hx@A([1.,0,0]),hx@A([0,0,1.])
    plate(P,'gun3',pb_+hx@A([0,-.206,.045]),X1,Z1,[(0,-.075),(.060,-.020),(.060,.030),(0,.055),(-.060,.030),(-.060,-.020)],.020,peak=.012)
    q_=pb_+hx@A([0,-.196,-.020]);plate(P,'crim',q_+hx@A([0,-.004,-.10]),X1,nz(hx@A([0,.10,1.])),[(0,-.155),(.062,-.085),(.082,.085),(-.082,.085),(-.062,-.085)],.018,peak=.012,trim='gun2',tw=.0085)
    for s in(1,-1):
        th_=nz(G['L' if s>0 else 'R']['kn']-G['L' if s>0 else 'R']['hj'])
        for ang,wd,ln in((.62,.088,.235),(1.36,.098,.265),(2.25,.092,.235)):
            a=-PI/2+s*ang;out_=hx@A([cos(a),sin(a),0]);ct=pb_+hx@A([cos(a)*.222,sin(a)*.180,-.030]);dz=nz(A([0,0,-1.])@np.eye(3)*0+(-Z1)*.62+th_*.42+out_*.40);xx=nz(np.cross(dz,out_));nn=nz(np.cross(xx,dz));nn=nn if nn@out_>0 else -nn;xx=np.cross(-dz,nn)
            for k in range(3):o=ct+dz*(ln*(.18+.30*k))+out_*(.014*k);w1=wd*(1+.08*k);plate(P,'crim' if k!=1 else 'gun2',o,xx,-dz,[(-w1*.55,-ln*.24),(0,-ln*.30),(w1*.55,-ln*.24),(w1,ln*.14),(w1*.86,ln*.20),(-w1*.86,ln*.20),(-w1,ln*.14)] if k==2 else [(-w1,-ln*.18),(0,-ln*.25),(w1,-ln*.18),(w1*.92,ln*.20),(-w1*.92,ln*.20)],.014,1.6,peak=.006)
    for j,(x0,L_) in enumerate(((-.05,.52),(.055,.60),(.0,.46))):   # torn crimson cloth under the faulds, behind
        a=pb_+hx@A([x0,.17,-.06]);Q=[a+(-Z1*.9+hx@A([0,.10,0]))*L_*u+wv*u*u*.45+hx@A([.02*sin(wt*.7+u*4+j),0,0]) for u in np.linspace(0,1,8)];P['cloth'].add(*tube(Q,[(w,.006) for w in A([.085,.095,.10,.10,.092,.070,.045,.004])],hx@A([0,1.,0]),6,False))
    # ---- arms
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;sh,el,h=g['sh'],g['el'],g['h'];u0=nz(el-sh);d=nz(h-el);o=nz(-g['n']+d*(g['n']@d));xx=np.cross(-d,o)
        P['mail'].add(*tube([sh,sh+u0*.12,el-u0*.06,el,el+d*.08],[.088,.094,.078,.076,.080],fw,10));P['leath'].add(*tube([el-u0*.150,el-u0*.115],[.090,.088],fw,10,False))
        # pauldron: three overlapping angular lames, crimson with gunmetal caps, fin by the neck
        ad=nz(u0*.70+CM@A([s*.75,0,-.10]));yy=CM@A([0,1.,0]);N=CM@A([s*.30,0,1.]);N=nz(N-ad*(N@ad));N=nz(N-yy*(N@yy));C0=sh+CM@A([s*.010,0,.012]);an=A([-1.95,-1.10,-.42,.42,1.10,1.95]);nr=[[N*cos(a)+yy*sin(a) for a in an]]
        for k,(d0,d1,r0,r1,m,tip) in enumerate(((.130,.255,.128,.142,'gun2',.035),(.045,.190,.140,.156,'gun',.030),(-.125,.140,.118,.182,'crim',.020))):
            row=lambda dd,rr,e:[C0+ad*(dd+e*tip*(1.2-abs(a)*.9))+(N*cos(a)+yy*sin(a)*1.05)*rr for a in an];sheet(P,m,[row(d0,r0,0),row(d0*.5+d1*.5,r0*.35+r1*.65,.4),row(d1,r1,1)],[nr[0]]*3,.018)
        E=[C0+ad*(.140+.020*(1.2-abs(a)*.9))+(N*cos(a)+yy*sin(a)*1.05)*.183 for a in an];P['gun3'].add(*tube([q for a_,b_ in zip(E,E[1:]) for q in(a_,a_*.5+b_*.5)]+[E[-1]],[.0105]*11,ad,6))
        for e in(-1,1):   # diamond bosses on the front and back of the pauldron
            nn=nz(yy*e+N*.35);cc=C0+ad*.045+nn*.172;plate(P,'gun3',cc,nz(np.cross(ad,nn)),ad,[(cos(PI/8+i*PI/4)*.050,sin(PI/8+i*PI/4)*.050) for i in range(8)],.020,peak=.012)
        fb=G['ch']+CM@A([s*.190,-.02,.035]);plate(P,'gun2',fb,nz(CM@A([s*.45,1.,0]))*s,nz(CM@A([s*.30,-.05,1.])),[(-.120,-.03),(.120,-.03),(.080,.085),(.0,.200),(-.075,.085)],.026,2.,peak=.012);sheet(P,'gun',[[fb+CM@A([s*-.03,y,-.05]) for y in(-.12,0,.12)],[fb+CM@A([s*.09,y,.012]) for y in(-.12,0,.12)]],CM@A([0,0,1.]),.03)
        # vambrace with a flared, pointed cuff at the elbow; crimson face plate
        fr=np.stack([xx,o,d],1);sec=lambda c_,rr,k=1.:[c_+(xx*x*rr+o*y*rr*k) for x,y in((0,1.12),(.62,.86),(1.,.2),(.72,-.72),(0,-.92),(-.72,-.72),(-1.,.2),(-.62,.86))]
        fl(P,'gun',[sec(el+d*.045,.112),sec(el+d*.075,.118),sec(h-d*.065,.074),sec(h-d*.040,.080)]);plate(P,'crim',el+d*.170+o*.103,xx,-d,[(-.050,-.095),(0,-.125),(.050,-.095),(.082,.070),(.046,.145),(0,.205),(-.046,.145),(-.082,.070)],.018,4.,peak=.012,trim='gun3',tw=.0085)
        plate(P,'gun3',el+o*.080-d*.005,xx,-d,[(-.070,-.045),(0,-.085),(.070,-.045),(.050,.050),(0,.095),(-.050,.050)],.030,4.,peak=.030)
        hand2(P['gun'],P['gun2'],h+g['f']*.040,g['f'],g['n'],c['hs'],p['k'+Ls],Ls=='L','V'+Ls,1.0);f_=nz(g['f']);n__=nz(g['n']-f_*(g['n']@f_));g['gx']=np.cross(f_,n__)*(1 if Ls=='L' else -1);bk=-n__;plate(P,'gun3',h+f_*.048+bk*.036,np.cross(f_,bk),f_,[(-.050,-.045),(.050,-.045),(.060,.016),(.040,.044),(-.040,.044),(-.060,.016)],.022,4.,peak=.008);P['mail'].add(*tube([h-d*.06,h+d*.03],[.050,.046],o,10,False))
        if dmg:   # cracked pauldrons
            for i in range(4):
                a0=(-1.2,-.4,.5,1.2)[i];Q=[C0+ad*(.135-.05*k+.012*((k+i)%2))+(N*cos(a0+.12*((k*7+i)%3-1))+yy*sin(a0+.12*((k*7+i)%3-1))*1.05)*np.interp(.135-.05*k,[-.125,.0075,.140],[.121,.163,.186]) for k in range(5)];P['crk'].add(*tube(Q,[.0075,.0065,.0055,.004,.001],ad,5))
    # ---- legs
    for Ls in'LR':
        g=G[Ls];s=1 if Ls=='L' else -1;ft=G['RT']@A([0,-1.,0]);hj,kn,an_=g['hj'],g['kn'],g['an'];td=nz(kn-hj);sd_=nz(an_-kn);f1=nz(ft-td*(ft@td));kf=nz(g['kn']-(hj+an_)/2+ft*.25);kf=nz(kf-td*(kf@td));x1=np.cross(td,kf)
        P['mail'].add(*tube(curve3(hj,kn,an_,13,.2),[.118,.118,.112,.100,.090,.080,.078,.074,.072,.070,.066,.062,.060],ft,10))
        sec=lambda c_,rr,ff,x_,k=1.:[c_+x_*x*rr+ff*y*rr*k for x,y in((0,1.10),(.62,.82),(1.,.15),(.72,-.70),(0,-.90),(-.72,-.70),(-1.,.15),(-.62,.82))]
        fl(P,'gun2',[sec(hj+td*.130,.146,kf,x1),sec(hj+td*.165,.152,kf,x1),sec(hj+td*.330,.134,kf,x1),sec(kn-td*.115,.108,kf,x1)]);plate(P,'crim',hj+td*.400+kf*.138,x1,-td,[(0,-.075),(.075,-.010),(.075,.045),(0,-.015),(-.075,.045),(-.075,-.010)],.016,3.)
        kk=nz(kf*1.);plate(P,'gun3',kn+kk*.082,x1,nz(-td+-sd_),[(0,-.105),(.072,-.040),(.085,.030),(0,.110),(-.085,.030),(-.072,-.040)],.040,3.,peak=.034)
        for e in(-1,1):plate(P,'gun',kn+x1*e*.090+kk*.010,kk*-e,nz(-td-sd_),[(-.055,-.05),(.055,-.05),(.065,.02),(0,.075),(-.065,.02)],.020,peak=.01)
        f2=nz(kf-sd_*(kf@sd_));x2=np.cross(sd_,f2);fl(P,'gun2',[sec(kn+sd_*.085,.112,f2,x2),sec(kn+sd_*.115,.118,f2,x2),sec(kn+sd_*.250,.106,f2,x2),sec(an_-sd_*.075,.078,f2,x2),sec(an_-sd_*.035,.084,f2,x2)]);plate(P,'crim',kn+sd_*.130+f2*.120,x2,-sd_,[(0,-.110),(.070,-.030),(.078,.050),(0,.010),(-.078,.050),(-.070,-.030)],.016,3.,peak=.008);plate(P,'gun3',kn+sd_*.310+f2*.108,x2,-sd_,[(0,-.150),(.030,-.02),(.022,.110),(-.022,.110),(-.030,-.02)],.012,3.,peak=.012)
        f=g['FM']@A([0,-1.,0]);uu=g['FM']@A([0,0,1.]);so=g['sole'];X3=np.cross(f,uu);k=1.55
        def fs_(x,w,hh):return [so+f*x*k+X3*a*w*k+uu*b*hh*k for a,b in((0,1.),(.62,.80),(1.,.30),(1.,.0),(0,0),(-1.,.0),(-1.,.30),(-.62,.80))]
        fl(P,'gun',[fs_(-.080,.040,.070),fs_(-.045,.054,.100),fs_(.030,.058,.100),fs_(.075,.060,.078)]);fl(P,'crim',[fs_(.050,.062,.086),fs_(.095,.063,.070)]);fl(P,'gun2',[fs_(.085,.060,.064),fs_(.130,.055,.052),fs_(.215,.012,.022)]);P['mail'].add(*tube([an_-sd_*.03,so+uu*.10],[.066,.070],f,8))
    for i in range(3 if dmg else 0):   # violet scorch marks across the breastplate
        z=.16-.11*i;Q=[S[4][0]+S[5][1]@A([x,-np.interp(abs(x),[0,.126,.24],[.288,.252,.165])-.004,z+.30*x-.06]) for x in np.linspace(-.17,.17,9)];P['scorch'].add(*tube(Q,[(w,.004) for w in A([.001,.006,.010,.012,.013,.011,.008,.004,.001])],CM@A([0,1.,0]),5))
    if p.get('hcrack'):
        for k,Q in enumerate((((.50,.10),(.34,.18),(.40,.30),(.20,.34),(.22,.50)),((.34,.18),(.12,.10),(-.05,.16)),((.62,-.35),(.45,-.25),(.30,-.36)))):P['crk'].add(*tube([H_(hpt(z,a,1.10)+A([0,-.02,0])) for z,a in Q],[r*.034*(1-i/len(Q)*.8) for i in range(len(Q))],HM@A([0,1.,0]),5))
    return G,ac.end()
# ---------------------------------------------------------------- greatsword: crossguard at the origin, blade down -z (tip at -1.62), flat faces +-y
def greatsword():
    b=Build();pts=[(-.115,-.03),(-.120,-.30),(-.105,-.55),(-.128,-.95),(-.135,-1.28),(-.0,-1.66),(.135,-1.28),(.128,-.95),(.105,-.55),(.120,-.30),(.115,-.03)]
    n=len(pts);V=[(x,y,z) for y in(-.006,.006) for x,z in pts]+[(x*.72,y,z*(.965 if z<-1.4 else 1)) for y in(-.030,.030) for x,z in pts];ed=[(i,i+1,2*n+i+1,2*n+i) for i in range(n-1)]+[(n+i+1,n+i,3*n+i,3*n+i+1) for i in range(n-1)];b.add(V,ed,'sedge',1.);b.add(V,[tuple(2*n+i for i in range(n))[::-1],tuple(3*n+i for i in range(n))],'sblade',0);b.add(V,[(i+1,i,n+i,n+i+1) for i in range(n-1)]+[(0,n-1,2*n-1,n)],'sedge',1.)
    for y in(-1,1):   # glowing core channel and veins
        Y=y*.0315;core=[(-.022,-.10),(-.030,-.55),(-.022,-1.05),(0,-1.36),(.022,-1.05),(.030,-.55),(.022,-.10)];b.add([(x,Y,z) for x,z in core],[tuple(range(7))],'mag',0);b.add([(x*.45,Y*1.03,z*.97-.02) for x,z in core],[tuple(range(7))],'maghot',0)
        for i,(z0,s) in enumerate(((-.24,1),(-.40,-1),(-.62,1),(-.80,-1),(-1.0,1),(-1.12,-1),(-.95,-1),(-.50,1))):
            q=np.random.RandomState(i+(y>0)*20);L=[(s*.02,z0),(s*.045,z0-.05+.02*q.random()),(s*.062,z0-.035-.03*q.random()),(s*.086,z0-.10-.03*q.random())];w=[.0085,.007,.0055,.001];P=[(x,Y,z+k) for (x,z),k in zip(L,w)]+[(x,Y,z-k) for (x,z),k in zip(L[::-1],w[::-1])];b.add(P,[(0,1,6,7),(1,2,5,6),(2,3,4,5)],'mag',0)
    for s in(1,-1):v,f=tube([(s*.02,0,.0),(s*.13,0,.012),(s*.22,0,-.020),(s*.285,0,-.085),(s*.30,0,-.150)],[(.052,.050),(.046,.044),(.040,.036),(.028,.024),(.003,.003)],(0,1,0),6);b.add(v,f,'sguard',1.)
    v,f=tube([(0,0,-.075),(0,0,.075)],[(.066,.058),(.060,.052)],(0,1,0),8,False);b.add(v,f,'sguard',1.)
    for y in(-1,1):b.add([(.0,y*.068,.052),(.040,y*.064,.0),(0,y*.068,-.052),(-.040,y*.064,0),(0,y*.080,0)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'maghot',.6)
    v,f=tube([(0,0,.07),(0,0,.50)],[.027,.025],(0,1,0),8,False);b.add(v,f,'vleath',1.)
    for i in range(9):z=.095+.045*i;v,f=tube([(0,0,z),(0,0,z+.012)],[.0305,.0305],(0,1,0),8,False);b.add(v,f,'rstrap',.3)
    v,f=tube([(0,0,.49),(0,0,.525),(0,0,.575),(0,0,.60)],[.034,.046,.040,.012],(0,1,0),6,False);b.add(v,f,'sguard',1.);return b.mesh()
def place(m,R,T):
    o=Mesh.__new__(Mesh);R=np.asarray(R,np.float32);o.P=np.ascontiguousarray(m.P@R.T+np.asarray(T,np.float32),np.float32);o.N=np.ascontiguousarray(m.N@R.T,np.float32);o.UV,o.IK,o.T,o.M,o.FL=m.UV,m.IK,m.T,m.M,m.FL;return o
def _massive(m):   # one mesh, one size, for the whole film: a slab of a blade, as wide as his thigh
    P=m.P.copy();z=P[:,2];k=np.interp(z,[-1.66,-.18,-.10,.09,.10,.6],[1.46,1.46,1.30,1.30,1.12,1.12]);P[:,0]*=k;P[:,1]*=np.interp(z,[-1.66,-.18,-.10,.6],[1.75,1.75,1.25,1.12]);return Mesh.remake(m,P)
DAG={k:dagger(k) for k in('full','half','tip')};TIPM=dagger('tip');TIPM=join([TIPM]);TIPM.M=np.where(TIPM.M==MN['dblade'],MN['dsteel'],TIPM.M).astype(np.int16);SWORD=_massive(greatsword())
FLATV=('crim','crim2','gun','gun2','gun3','mail','hexg','eye','eyec','slot','horn2','crk')
RIV={(t,d):Fig(RV,RVM,riven,RVI,(),torn=t,dmg=d) for t in(0,1) for d in(0,1,2)};VAR={d:Fig(VK,VKM,varkos,VKI,FLATV,dmg=d) for d in(0,1)}
def fistframe(g):   # x: cutting edge (away from the palm side), z: blade direction (thumb side)
    z=nz(g['gx']);y=nz(g['n']-z*(g['n']@z));x=np.cross(y,z);return np.stack([x,y,z],1)
for _n in list(MN):   # the cast keeps its exact palette: only a trace of the ember haze reaches it
    from geo import MT as _MT
    if _n!='ink' and not _n.startswith('st'):_MT[MN[_n]][12]=.30
