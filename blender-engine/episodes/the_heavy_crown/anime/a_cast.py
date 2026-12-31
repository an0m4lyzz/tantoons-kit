exec(open('core.py').read());exec(open('a_poses.py').read())
Y0=2.3;RYAW=pi/2-.42;VYAW=-pi/2+.40;PAX=-3.8
SEC=10.4
def bframe(p,s,tilt=.62):   # where the blade of this fist is
    g=rig.body(cast.RV,dict(p))[s];R,T=p['xf'];f_=nz(g['f']);n_=nz(g['n']-f_*(g['n']@f_));gx=np.cross(f_,n_)*(1 if s=='L' else -1);M=fistframe(dict(f=g['f'],n=g['n'],gx=gx,h=g['h']));z=nz(M[:,2]*.80+f_*tilt);o=g['h']+f_*.03;return R@o+T,R@z
# ================================================================ KRAG'S PLACE IS TAKEN BY THE KNIGHT
VX=track([(-1,.62),(2.05,.62),(2.40,.66),(2.60,.50),(2.95,.44,'o'),(3.05,.44),(4.42,-1.50),(4.72,-1.80),(5.0,-1.84,'o'),(5.40,-1.84),(5.58,-1.92),(5.95,-1.86),(7.7,-1.84),(8.5,-1.72),(9.2,-1.68),(9.7,-1.40,'o'),(11,-1.40)])
VYW=track([(-1,VYAW),(3.0,VYAW),(4.3,-pi/2+.22),(5.46,-pi/2+.22),(5.73,-pi/2-.20),(6.12,-pi/2+.15),(7.75,-pi/2+.2),(8.65,pi/2-.45,'o'),(11,pi/2-.45)])   # he turns round over the side the lens sees
VO=lambda a:(RZ(a)@A([.27,-.32,0]),RZ(a)@A([-.29,.32,0]))
def vstart():
    a,b=VO(VYAW);return dict(L=A([.62,Y0,0])+a,R=A([.62,Y0,0])+b)
VF=Feet(lambda t:(VX(t),Y0),lambda t:VO(VYW(t)),-.2,SEC+.2,vstart(),.30,.26,.13,fast=((3.0,4.75,.80),(7.7,8.8,1.1)))
SL=((0.,'R'),(15/60,'L'),(31/60,'R'),(54/60,'D'))   # four cuts that do nothing
TBH=2.62;TPI=3.12;TSL=4.72;THM=5.40
VK_=[(-1,VST),(1.0,VST),(1.42,VLK,'o'),(1.86,VLK),(2.10,V_(VLK,twist=-.40,hp=.16)),(2.42,VBW,'o'),(2.47,V_(VBW,twist=-.76)),(TBH,VBH,'i'),(2.80,VBF,'o'),(3.08,V_(VST,bend=.24,twist=.10)),(3.6,V_(VST,bend=.30,twist=-.08,HL=(.40,-.30,-.30),HR=(-.40,-.20,-.30))),(4.06,V_(VSW,HL=(.12,-.40,.26),HR=(-.10,-.26,.32),bend=.06)),(4.40,VSW,'o'),(4.50,V_(VSW,bend=-.16)),(TSL,VSH,'i'),(TSL+.10,V_(VSH,bend=.66)),(4.98,VTG,'o'),(5.14,V_(VTG,bend=.36,hp=.10,hy=.10)),(THM-.04,V_(VTG,bend=.28,hp=.46,hy=.06),'o'),(THM+.09,VNK,'o'),(5.62,V_(VTG,bend=.44,twist=-.14)),(5.82,VEL,'o'),(5.92,V_(VEL,twist=-.60)),(6.30,V_(VSH,bend=.50)),(6.50,V_(VTG,bend=.62,hip=(0,-.04,-.36),hp=-.06),'o'),(6.74,V_(VTG,bend=.02,hip=(0,.34,-.40),hp=.34,hyaw=-.10),'o'),(6.86,V_(VTG,bend=.10,hip=(0,.30,-.38),hp=.30)),(7.00,V_(VTG,bend=.66,hip=(0,-.04,-.36),hp=.0),'o'),(7.24,V_(VTG,bend=-.08,hip=(0,.42,-.46),hp=.42,side=.08),'o'),(7.36,V_(VTG,bend=.0,hip=(0,.38,-.44),hp=.40,side=.05)),(7.60,V_(VSH,bend=.50,hp=.20)),(7.95,V_(VUP,bend=.20,HL=(.34,-.36,-.40),HR=(-.42,-.24,-.44))),(8.35,VUP),(8.74,VKN),(8.98,V_(VKN,HL=(.05,-.40,-.06),HR=(-.04,-.40,-.08),hr=.16,bend=.20)),(9.24,V_(VKN,hr=-.12)),(9.56,V_(VGD,twist=-.20)),(9.9,VGD),(11,V_(VGD,bend=.30))]
def v0(t):
    q=chain(t,VK_,.050,.026);q=heave(q,t,1.1,2.8);p=fig(q,t,(VX(t),Y0,0),VYW(t),(.10*math.sin(t*3),.05,.02));f=VF(t);return feetat('V',p,f[0],f[1],float(q['fpL'])*.3*(1-f[2])+.25*f[2],float(q['fpR'])*(1-f[3])+.25*f[3])
HIT=[a for a,_ in SL]+[TBH,TPI,TSL,THM,6.76,7.24]
_c=['']
def bakeV():return an.bake(v0,'V',cast.VK,SEC+.1,(),[TBH,TSL,THM])
_PV=[None]
def cached(name,fn,*src):
    f=name+'_'+hashlib.md5((''.join(open(x).read() for x in src)).encode()).hexdigest()[:12]+'.pkl'
    if not os.path.exists(f):pickle.dump(fn(),open(f,'wb'))
    return pickle.load(open(f,'rb'))
def vb(t):
    if _PV[0] is None:_PV[0]=cached('va',bakeV,'a_cast.py','a_poses.py','core.py','anatomy.py','human.py')
    P_=_PV[0];return dict(P_[max(0,min(len(P_)-1,int(round(t*60))))])
def vpt(t,x,y,z):w=wb('V',vb(t));return w['ch']+w['CM']@A([x,y,z])   # a point on his chest plate
CHF=-.27
# ================================================================ RIVEN
KR=[(-.13,S1W),(0.,S1H,'i'),(.05,S1F),(.17,S2W),(SL[1][0],S2H,'i'),(.30,S2F),(.43,S1W),(SL[2][0],S1H,'i'),(.565,S1F),(.76,SDW,'o'),(SL[3][0],SDH,'i'),(.93,SDH),(1.08,BNC,'i'),(1.30,SHK,'o'),(1.62,V_(SHK,hp=.22,bend=.02)),(2.10,V_(SHK,hp=.16)),(2.42,GUP,'o'),(TBH-.02,GUP),(TBH+.05,GUH),(3.0,GUH)]
_X=[None]
def bmid(p,L):o,z=bframe(p,L);return o+z*.17
def xs_():
    if _X[0] is None:
        o=[]
        for h,L in SL:
            p=fig(chain(h,KR,.030,.015),h,(0,Y0,0),RYAW);L_='R' if L=='D' else L;c=vpt(max(h,0),0,CHF,-.16);o.append(float(c[0]-bmid(p,L_)[0]))
        _X[0]=o
    return _X[0]
_D=[None]
def DX_():   # he stands exactly where the back of that fist will be
    if _D[0] is None:
        _D[0]=0.;q,x=r_a(TBH);b=wb('R',fig(q,TBH,(x,Y0,0),RYAW));v=wb('V',vb(TBH))['L'];c=v['h']+nz(v['h']-v['el'])*.09;_D[0]=float(c[0]-.10-(b['L']['h'][0]+b['R']['h'][0])/2);_CZ[0]=c;print('stand off',_D[0],c)
    return _D[0]
_CZ=[None]
def r_a(t):   # 0 - lift off
    X=xs_();x=glide(t,[(-.1,[X[0]-.05]),(0.,[X[0]]),(.05,[X[0]+.03]),(.16,[X[1]-.05]),(SL[1][0],[X[1]]),(.42,[X[2]-.06]),(SL[2][0],[X[2]]),(.74,[X[3]-.16]),(SL[3][0],[X[3]]),(.95,[X[3]+.02]),(1.20,[X[3]-.34+DX_()],'o'),(2.3,[X[3]-.36+DX_()]),(TBH,[X[3]-.36+DX_()]),(TBH+.10,[X[3]-1.06+DX_()])])[0]
    q=chain(t,KR,.030,.015);q=heave(q,t,.8*sm(t,1.2,1.5),4.4);return q,float(x)
RO=(RZ(RYAW)@A([.17,-.32,0]),RZ(RYAW)@A([-.20,.33,0]))
_F=[None]
def rfeet():
    if _F[0] is None:
        x=r_a(-.2)[1];_F[0]=Feet(lambda t:(r_a(t)[1],Y0),lambda t:RO,-.2,TBH+.2,dict(L=A([x,Y0,0])+RO[0],R=A([x,Y0,0])+RO[1]),.20,.13,.05)
    return _F[0]
def rA(t):
    q,x=r_a(t);p=fig(q,t,(x,Y0,0),RYAW,(-.1+.4*(t>TBH),.05,.02));f=rfeet()(min(t,TBH));p=feetat('R',p,f[0],f[1],.25*f[2],.22+.4*max(0,float(q['hyaw']))+.2*f[3])
    for h,L in SL:   # the edge stays on the steel while it scrapes across
        for s in('LR' if L=='D' else L):
            w=cl((t-h+.09)/.09)**2*(1-sm(t,h+.03,h+.16)) if h>0 else 1-sm(t,.03,.16)
            if w>0:
                a=cl((t-h+.03)/.09);sg=1 if s=='R' else -1;c=vpt(max(0,min(t,h+.1)),sg*(.10-.24*a),CHF-.02,-.10-.10*a+(.06 if s=='L' else 0));o,z=bframe(p,s);b=bmid(p,s);g=wb('R',p)[s]['h'];p=reach(p,s,g+(c-b)*w)
    return p
