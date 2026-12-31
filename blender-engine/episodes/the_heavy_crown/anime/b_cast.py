exec(open('b_poses.py').read())
YB=YR(TLN);TB0=10.2;TB1=20.3
H1,H2,H3,H4,H5=11.80,12.16,12.52,12.88,13.26   # slip, guard, his steel on the arm, body, backhand
TGR=14.46;TSH=15.50;TPU=15.94
def face(w,q,t,x,y,yaw,wind=(0,.03,.02)):return fig(q,t,(x,y,0),yaw,wind)
STV=lambda y:VO(y);STR_=lambda y:(RZ(y)@A([.20,-.34,0]),RZ(y)@A([-.22,.34,0]))
# ---- where each stands. Riven first, the knight is measured on him
RXB=track([(10.2,1.02),(11.62,1.02),(H1,1.20),(12.0,1.26),(H2,1.26),(H2+.14,1.56,'o'),(12.36,1.58),(H3,1.36,'i'),(12.70,1.42),(H4,1.44),(H4+.12,1.60),(H5,1.62),(H5+.20,2.02),(13.62,2.20,'o'),(13.86,2.20),(14.04,2.12),(14.26,1.76),(TGR,1.50,'i'),(14.66,1.50),(14.86,1.57,'o'),(15.0,1.51),(15.22,1.60,'o'),(15.36,1.52),(TSH,1.54),(15.62,1.66),(TPU,1.64)])
KRB=[(10.2,V_(GD,bend=.28)),(11.36,V_(GD,bend=.28)),(11.60,V_(GD,hip=(0,.04,-.26),bend=.34,hp=.0)),(H1-.03,SLP,'o'),(H1+.08,V_(SLP,twist=-.56)),(H2-.06,GUP),(H2,V_(GUP,bend=.34)),(H2+.05,GUH,'o'),(12.34,V_(S1W,hip=(-.03,.06,-.30))),(H3,S1H,'i'),(H3+.07,S1F),(H4-.06,V_(GD,twist=.30,hy=-.30)),(H4,V_(GD,twist=.24,hy=-.24)),(H4+.09,FLD,'o'),(H5-.02,V_(FLD,bend=.70,hp=.0)),(H5+.09,STG,'o'),(13.52,V_(LND,HL=(.40,-.16,.04))),(13.72,V_(LND,bend=.62,hp=-.36),'o'),(13.90,V_(CRL,hip=(0,.04,-.44),bend=.70),'o'),(14.04,RUN),(14.22,THW),(TGR,THH,'i'),(14.56,THH),(14.80,PUL,'o'),(14.96,V_(PUL,bend=.14,hip=(0,.06,-.24))),(15.20,PU2,'o'),(15.34,V_(PUL,bend=.10,hip=(0,.08,-.24))),(TSH,V_(PU2,bend=-.02)),(TSH+.10,V_(PU2,bend=-.20,hip=(0,.16,-.20),HR=(-.20,-.34,.14),HL=(.24,-.30,.06),hp=.10),'o'),(TPU,V_(PU2,bend=-.10,hip=(0,.10,-.18),HR=(-.24,-.30,.06),HL=(.22,-.28,-.02)))]
RHB=[(H2,(0,-.02),.9,0),(H4,(-.06,-.24),1.3,0),(H5,(.10,.10),1.4,0),(TPU,(0,.0),1.0,0)]
_FB=[None]
def rfb():
    if _FB[0] is None:o=STR_(YB);a,b=rfeet2()(TB0)[:2];_FB[0]=Feet(lambda t:(RXB(t),Y0),lambda t:o,TB0,TPU+.2,dict(L=A(a),R=A(b)),.20,.13,.05,skid=((H2,H2+.16,1.),(H5+.05,13.62,1.)),fast=((13.9,14.5,.8),))
    return _FB[0]
def rB0(t):
    q=chain(t,KRB,.030,.015);q=react(q,t,RHB[:3]);q=heave(q,t,.8,4.);j=sm(t,14.55,14.75)*(1-sm(t,TSH-.02,TSH+.03));q['HR']=A(q['HR'],float)+A([.006*math.sin(t*97),0,.006*math.sin(t*83)])*j
    p=face('R',q,t,RXB(t),Y0,YB);f=rfb()(t);p=feetat('R',p,f[0],f[1],.2*f[2]+.05,.45*f[3]+float(q['fpR']))
    if TGR-.14<t<TSH+.08:   # the point goes where his palm will be, and stays in it
        w=sm(t,TGR-.14,TGR-.01)*(1-sm(t,TSH,TSH+.08));c=cpt(t)
        for _ in range(2):o,z=bframe(p,'R');g=wb('R',p)['R']['h'];p=reach(p,'R',g+(c-(o+z*.2))*w)
    return p
def cpt(t):return A([RXB(t)-.47,Y0-.10,1.20])+A([0,0,.012*math.sin(t*41)+.05*sm(t,14.9,15.4)])
def solveV(q,yaw,side,tgt,back=.13):   # where he must stand so that this fist ends on tgt
    g=wb('V',fig(q,0.,(0,0,0),yaw))[side];h=g['h']+nz(g['f'])*back;return float(tgt[0]-h[0])
VYB=pi/2
_XV=[None]
def rch(t,z=0.,fr=-.12):w=wb('R',rB0(t));return w['ch']+w['CM']@A([0,fr,z])
def vxb():
    if _XV[0] is None:
        a1=solveV(VRH,VYB-.05,'R',rch(H1)+A([.10,0,0]));a2=solveV(VLH,VYB-.05,'L',rch(H2,.0,-.30));a4=solveV(VUH,VYB,'R',rch(H4,-.24));a5=solveV(VBH,VYB,'L',wb('R',rB0(H5))['hc']-A([.12,0,0]));a6=solveV(VRH,VYB,'R',rch(TPU,.0,-.13))
        print('knight stands',[round(x,2) for x in(a1,a2,a4,a5,a6)]);_XV[0]=track([(10.2,-1.40),(11.28,-1.44),(11.40,-1.32),(11.60,-.52),(H1,a1),(H1+.08,a1+.05),(H2,a2,),(12.34,a2-.02),(H3,a2-.06),(H4,a4),(H5,a5),(H5+.12,a5+.04,'o'),(14.0,a5+.02),(14.38,a5-.10),(TGR,a5-.16,'o'),(TSH,a5-.14),(15.66,a5-.18),(TPU,a6,'i'),(TPU+.10,a6+.06,'o'),(16.6,a6+.04),(17.4,a6-.02),(18.4,a6-.22),(20.3,a6-.28)])
    return _XV[0]
KVB=[(10.2,VGD),(11.14,V_(VGD,bend=.28)),(11.36,V_(VGD,hip=(0,.10,-.34),bend=.44,hp=-.04),'o'),(11.62,V_(VRW,hip=(-.02,.0,-.22))),(H1,VRH,'i'),(H1+.06,VRH),(12.02,VLW,'o'),(H2,VLH,'i'),(H2+.06,VLH),(12.36,V_(VBL,HR=(-.16,-.44,.04))),(H3,VBL,'o'),(12.60,V_(VBL,twist=-.16)),(12.74,VUW,'o'),(H4,VUH,'i'),(H4+.05,VUH),(13.10,VBW,'o'),(H5,VBH,'i'),(H5+.16,VBF,'o'),(13.62,V_(VST,bend=.16)),(14.02,V_(VST,hp=-.04)),(14.28,V_(VCA,HL=(.30,-.44,-.06))),(TGR,VCA,'o'),(TGR+.05,VCG),(14.9,V_(VCG,bend=.14,hr=.12)),(15.30,V_(VCC,HR=(-.46,-.02,-.36))),(TSH-.03,VCC),(TSH+.07,V_(VCC,HL=(.12,-.50,.02),bend=.26)),(15.76,VRW,'o'),(TPU,VRH,'i'),(TPU+.10,V_(VRH,bend=.42),'o'),(16.36,V_(VRH,bend=.36,twist=.56)),(16.80,V_(VPI,twist=.10)),(17.4,VPI),(18.0,V_(VPI,hy=.10,hr=.10,bend=.04)),(18.8,V_(VPI,twist=.04,HR=(-.44,-.16,-.42))),(20.3,V_(VPI,bend=.10))]
_VB=[None]
def vfb():
    if _VB[0] is None:o=STV(VYB);a,b=VF(TB0)[:2];_VB[0]=Feet(lambda t:(vxb()(t),Y0),lambda t:STV(lpf(pi/2-.45,VYB-.10,sm(t,11.2,11.5))),TB0,TB1+.1,dict(L=A(a),R=A(b)),.26,.20,.11,fast=((11.3,11.9,.45),(12.6,13.3,.8)))
    return _VB[0]
def vyb(t):return lpf(pi/2-.45,VYB-.05,sm(t,11.25,11.52))
def fistW(p,L,c,w,back=.13):   # the knuckles on a point of the world, the wrist straight
    if w<=0:return p
    g=wb('V',p)[L];f=nz(A(c)-g['el']);h=A(c)-f*back;return reach(p,L,g['h']*(1-w)+h*w)
def vB0(t):
    q=heave(chain(t,KVB,.045,.022),t,1.,2.8);p=fig(q,t,(vxb()(t),Y0,0),vyb(t),(.05*math.sin(t*3),.05,.02));f=vfb()(t);p=feetat('V',p,f[0],f[1],float(q['fpL'])*.3*(1-f[2])+.25*f[2],float(q['fpR'])*(1-f[3])+.25*f[3])
    for h,L,z in((H2,'L',None),(H4,'R',-.24),(TPU,'R',.0)):
        w=sm(t,h-.05,h)*(1-sm(t,h+.03,h+.14))
        if w>0:
            r=wb('R',rB0(min(t,TPU+.04)));c=(r['L']['h']+r['R']['h'])/2+A([-.02,0,0]) if z is None else r['ch']+r['CM']@A([0,-.12,z]);p=fistW(p,L,c,w)
    if H3-.10<t<H3+.12:   # the vambrace meets the edge
        w=sm(t,H3-.10,H3-.01)*(1-sm(t,H3+.05,H3+.12));c=bmid(rB0(min(t,H3+.05)),'R');g=wb('V',p)['R'];m=(g['h']+g['el'])/2;d=c-m+A([-.05,0,0]);d=d*min(1,.24/(np.linalg.norm(d)+1e-9));p=reach(p,'R',g['h']+d*w)
    if TGR-.12<t<TSH+.12:   # his palm closes round the blade, and stays there
        w=sm(t,TGR-.12,TGR)*(1-sm(t,TSH,TSH+.12));o,z=bframe(rB0(min(t,TSH)),'R');c=o+z*.21;g=wb('V',p)['L'];p=reach(p,'L',g['h']*(1-w)+(c-nz(c-g['el'])*.11)*w)
    return p
# ---- the straight right: he flies, slides, stays on one knee
def simB():
    p=react_(TPU+.05);P0=rag.points(wbR(p));c=P0.mean(0);V=np.tile(A([3.1,-1.9,2.0]),(15,1));om=A([0,2.6,-.8]);V=V+np.cross(om,P0-c);I=rag.I
    for k,f in(('kL',.80),('kR',.72),('aL',.60),('aR',.50),('hL',.36),('hR',.30),('eL',.72),('eR',.66),('h',.95),('c',1.12)):V[I[k]]*=A([f,1,f])
    l=rag.Limp(rig,cast.RV,V_(GUH,kL='fist',kR='fist'),P0,V,1.3,solid=.05,tone=10.,mu=.85);return l.R,l.K
def react_(t):
    q=chain(min(t,TPU),KRB,.03,.015);q=react(q,t,RHB[3:]);p=face('R',q,t,RXB(TPU)+max(0,t-TPU)*4.,Y0,YB);f=rfb()(TPU);return feetat('R',p,f[0]+A([max(0,t-TPU)*3.2,0,0]),f[1]+A([max(0,t-TPU)*3.2,0,0]),.1,.4)
_LB=[None]
def ragB(t):
    if _LB[0] is None:l=rag.Limp.__new__(rag.Limp);l.R,l.K=cached('sb',simB,'b_cast.py','b_poses.py','a_poses.py','rag.py','core.py');_LB[0]=l
    p=dict(_LB[0].pose(t-TPU-.05));R0,X0=p['xf'];i=max(0,min(len(_LB[0].R)-1,int((t-TPU-.05)*240)));v=_LB[0].R[i][1].mean(0);p['limp']=True;p.update({'k'+L:'fist' for L in'LR'});p['wind']=R0.T@(-v*.30+A([0,0,.05]));p['wt']=t*13;p['grav']=R0.T@A([0,0,-1.]);p['flo']=0.;return p
KRK=[(16.4,KNB),(17.12,V_(KNB,bend=.76,hp=-.36),'o'),(17.42,V_(KNB,bend=.62,hp=-.22)),(17.60,FIN),(17.95,V_(FIN,hr=.02)),(18.22,V_(FIN,hy=.02,hr=-.06)),(18.50,V_(FIN,HR=(-.27,-.34,-.12))),(18.70,FI2,'o'),(19.1,V_(FI2,hp=.14)),(19.55,V_(FI2,hp=.16,hr=.06,bend=.16),'o'),(19.95,V_(FIN,hp=.06,bend=.34,kR='fist')),(20.3,V_(RISE,FL=KNB['FL'],FR=KNB['FR']))]
KPOS=[None]
def kpos():
    if KPOS[0] is None:X=_LBx();KPOS[0]=(float(X[0]),float(X[1]))
    return KPOS[0]
def _LBx():ragB(17.0);i=int((16.80-TPU-.05)*240);return _LB[0].R[min(i,len(_LB[0].R)-1)][0].mean(0)
YKN=YB+.16
def rKn(t):q=heave(chain(t,KRK,.03,.015),t,1.8*(1-sm(t,18.8,19.4))+.6,6.);x,y=kpos();return grounded(q,t,x,y,YKN)
def rBB(t):
    if t<TPU:return rB0(t)
    if t<TPU+.05:return react_(t)
    if t<17.10:return blendp(ragB(t),rKn(t),sm(t,16.62,17.10))
    return rKn(t)
def tail(f,a,b,w,hits):   # hips never drop for one frame because a foot is late: their height is smoothed, the feet stay where they are
    n=int(round((b-a)*60))+4;R_=[f(a+i/60) for i in range(n)];h=np.array([p['hip'][2] for p in R_]);nl=np.array([i for i,p in enumerate(R_) if not p.get('limp')]);h=np.array([h[i] if not R_[i].get('limp') else h[nl[np.argmin(abs(nl-i))]] for i in range(n)]);k=np.exp(-.5*(np.arange(-6,7)/2.4)**2);k/=k.sum();hs=np.convolve(np.pad(h,6,'edge'),k,'valid')
    for p,z,o in zip(R_,hs,h):
        if not p.get('limp'):p['hip']=A(p['hip'],float).copy();p['hip'][2]=z
    return an.bake(lambda t:dict(R_[max(0,min(n-1,int(round(t*60))))]),w,CFG[w],b-a,(),[q-a for q in hits])
SRC=('b_cast.py','b_poses.py','a_cast.py','a_fall.py','a_poses.py','core.py','anatomy.py','human.py','rag.py')
_PB={}
def part(k,f,a,b,w,hits,src=SRC):
    if k not in _PB:_PB[k]=cached(k,lambda:tail(f,a,b,w,hits),*src)
    return lambda t:dict(_PB[k][max(0,min(len(_PB[k])-1,int(round((t-a)*60))))])
RHB_=[H2,H4,H5,TPU,H3,TGR];VHB_=[H1,H2,H4,H5,TPU,TSH]
def rbB(t):return part('rB',rBB,TB0,TB1,'R',RHB_)(t)
def vbB(t):return part('vB',vB0,TB0,TB1,'V',VHB_)(t)
def RP_(t):return rb(t) if t<11.38-1e-6 else rbB(t)
def VP_(t):return vA(t) if t<TB0+.1 else vbB(t)
