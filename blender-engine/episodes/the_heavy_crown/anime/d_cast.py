# ================================================================ THE LOADED BLADE, THE CANNON, THE THRONE
BK0=lambda t:(lambda w:w['ch']+w['CM']@A([0,-.34,-.16]))(wb('V',VP_(t)))   # the middle of his chest plate
PIV=None
_ANG=track([(0,0.),(25.0,0.),(26.4,.03),(26.7,.10,'o'),(27.2,.10),(27.5,.24,'o'),(28.0,.24),(28.3,.42,'o'),(28.8,.42),(29.15,.62,'o'),(29.6,.63),(33.2,.66)])   # every step turns it a little further in the stone
_LIF=track([(0,0.),(26.4,0.),(29.2,.16),(33.2,.18)])
def swL(t):   # still held by the stone
    M,o=swo(max(8.,min(t,20.)));b=-M[:,2];tip=o+b*1.05;a=_ANG(t);j=.012*math.sin(t*83)*sm(t,28.9,29.3)*(1-sm(t,32.9,33.2))+.004*math.sin(t*61)*sm(t,26.5,27.)
    for h in STP:
        if 0<t-h<.4:j+=.05*math.sin((t-h)*40)*math.exp(-(t-h)*12)
    R=RZ(a+j)@rot(np.cross(M[:,2],A([0,0,1.])),_LIF(t)+j*.5);return R@M,tip+R@(o-tip)
def swF(t):   # torn loose: the grip first, straight along the cable into his back
    M0,o0=swL(TBU);u=cl((t-TBU-.03)/(TSW-TBU-.03));e=u**1.6;tg=BK0(TSW);d=nz(tg-(o0+M0[:,2]*.52));z=nz(M0[:,2]*(1-sm(u,0,.45))+d*sm(u,0,.45));x=M0[:,0];x=nz(x-z*(x@z));sp=rot(z,2*pi*1.0*e);x=sp@x;M=np.stack([x,np.cross(z,x),z],1);p0=o0+M0[:,2]*.52;p=p0*(1-e)+(tg+d*.02)*e;return M,p-z*.52
SREST=A([-.52,4.55,0.])
def swD(t):   # it has done its work: it turns over in the air and stands in the stone
    M0,o0=swF(TSW);a=t-TSW-.10;T_=1.62
    if a<=0:return M0,o0+(BK0(min(t,TSW+.08))-BK0(TSW))
    u=cl(a/T_);z0=M0[:,2];ax=nz(np.cross(z0,A([0,0,1.])));an=math.acos(max(-1,min(1,z0[2])));R=rot(ax,(an-.16+4*pi)*u);M=R@M0;end=SREST+A([0,0,1.18]);p=o0*(1-u)+end*u+A([0,0,4*2.0*u*(1-u)])
    if a>T_:j=.05*math.sin((a-T_)*38)*math.exp(-(a-T_)*7);M=rot(A([.6,.8,0]),j)@M
    return M,p
def sword(t):return swo(t) if t<20 else swL(t) if t<TBU+.03 else swF(t) if t<TSW else swD(t)
# ---- the flight of the man. A limp, heavy body, over the fire, into his own chair
YW=8.98
def simD():
    p=_VP2(TSW+.08);P0=rag.points(wb('V',p));c=P0.mean(0);D=A([0.,8.95,1.75])-c;Tf=.62;V0=A([D[0]/Tf,D[1]/Tf,(D[2]+.5*9.81*Tf*Tf)/Tf]);V=np.tile(V0,(15,1));om=A([-1.5,.3,.3]);V=V+np.cross(om,P0-c);I=rag.I
    for k,f in(('kL',.88),('kR',.82),('aL',.74),('aR',.64),('hL',.62),('hR',.54),('eL',.84),('eR',.78),('h',.90),('c',1.04)):V[I[k]]*=A([f,f,1])
    l=rag.Limp(rig,cast.VK,V_(VFO,kL='relax',kR='relax'),P0,V,.75,floor=.0,tone=4.);return l.R,l.K
_LD=[None]
TAIR=.62
def phD(t):   # seconds of flight: stretched over the fire
    q=np.linspace(TSW+.08,max(TSW+.08,t),50);k=[float(glide(a,[(TSW+.08,[1.15]),(TSW+.20,[.95]),(TSW+.36,[.52]),(TSW+.58,[.52]),(TSW+.76,[1.0]),(TSW+1.2,[1.15])])[0]) for a in q];return float(np.trapezoid(k,q))
def ragD(t):
    if _LD[0] is None:l=rag.Limp.__new__(rag.Limp);l.R,l.K=cached('sd',simD,'d_cast.py','c_cast.py',*SRC);_LD[0]=l
    a=min(phD(t),.74);p=dict(_LD[0].pose(a));R0,X0=p['xf'];i=max(0,min(len(_LD[0].R)-1,int(a*240)));v=_LD[0].R[i][1].mean(0);p['limp']=True;p['wind']=R0.T@(-v*.22+A([0,0,.05]));p['wt']=t*13;p['grav']=R0.T@A([0,0,-1.]);p['flo']=0.;return p
TTR=None
def ttr():
    global TTR
    if TTR is None:
        q=TSW+.3
        while phD(q)<TAIR-.02:q+=1/120
        TTR=q
    return TTR
SIT=P(FL=(.34,-.62,0),FR=(-.36,-.50,0),fyL=.38,fyR=-.46,knL=(.5,-1,.4),knR=(-.6,-1,.4),hip=(.02,.0,-.60),hpit=-.24,bend=.44,twist=.14,side=.10,hp=-.30,hy=-.22,hr=.16,HL=(.52,-.10,-.42),HR=(-.54,-.16,-.40),kL='relax',kR='relax',fL=None,fR=None,nL=(-.6,.4,-.6),nR=(.6,.4,-.6),eL=(1.,.6,-.3),eR=(-1.,.6,-.3))
SPL=V_(SIT,bend=-.10,hp=.44,hy=.10,hr=-.1,HL=(.58,-.24,.16),HR=(-.60,-.20,.20),hpit=-.36,hip=(.02,.06,-.52),twist=0.)
SEAT=A([0,8.92,.74])
def sitp(t):
    a=ttr();q=chain(t,[(a,SPL),(a+.10,SPL,'o'),(a+.42,V_(SIT,bend=.30,hp=.10)),(a+.80,V_(SIT,bend=.56,hp=-.36),'o'),(a+1.3,V_(SIT,bend=.50)),(a+2.4,SIT),(a+20,SIT)],.03,.015);q=react(q,t,[(a,(.0,.0),1.0,0)]);return fig(heave(q,t,.4,1.6),t,SEAT,0.,(.0,.0,.0))
def rD(t):
    a=ttr()
    if t<TSW+.08:return VP_(t)
    if t<a+.12:return blendV(ragD(t),sitp(t),sm(t,a-.05,a+.12))
    return sitp(t)
def blendV(p,q,u):
    if u<=0:return p
    if u>=1:return q
    p,q=an.canon(p,cast.VK),an.canon(q,cast.VK);a={k:v for k,v in p.items() if k in q};b={k:q[k] for k in a};o=dict(q)
    for k in a:
        x,y=a[k],b[k]
        if k=='xf':continue
        if isinstance(x,(float,int,np.floating)) and isinstance(y,(float,int,np.floating)):o[k]=x*(1-u)+y*u
        elif isinstance(x,np.ndarray) and isinstance(y,np.ndarray) and x.shape==y.shape:o[k]=x*(1-u)+y*u
        else:o[k]=y if u>.5 else x
    X0=rag.points(wb('V',p));X1=rag.points(wb('V',q));R=slerpR(p['xf'][0],q['xf'][0],u);o['xf']=(R,A([0,0,0.]));o['wL']=o['wR']=None;o['xf']=(R,X0[0]*(1-u)+X1[0]*u-wb('V',o)['hip']);return o
_VP2=VP_
def VP_(t):return _VP2(t) if t<TSW+.08 else rD(t)
