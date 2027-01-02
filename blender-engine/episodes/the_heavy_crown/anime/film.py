# THE HEAVY CROWN, made new. python3 film.py strip out.jpg a b step cols W | film out.mp4 a b fps W
exec(open('hero.py').read())
for _f in('a_cast.py','a_fall.py'):exec(open(_f).read())
for _f in('b_cast.py','c_cast.py','d_cast.py'):exec(open(_f).read())
TALK=json.load(open('audio/talk.json'))
# ---------------------------------------------------------------- cameras: (start, end, f(t)->pos,look,fov,roll,side)
def avg(f,t,w=.12,lo=None,hi=None):return np.mean([A(f(cl(q,lo if lo is not None else -9,hi if hi is not None else 99)),float) for q in np.linspace(t-w,t+w,7)],0)
Rh=lambda t:wb('R',RP_(t))['ch'];Rhd=lambda t:wb('R',RP_(t))['hc'];Vh=lambda t:wb('V',VP_(t))['ch'];Vhd=lambda t:wb('V',VP_(t))['hc']
CAMS=[]
def shot(a,b,**k):
    def d(f):CAMS.append((a,b,f,k));return f
    return d
U=lambda t,a,b:cl((t-a)/(b-a))
@shot(0.,.70)
def _(t):u=U(t,0,.7);return (-.92+.10*u,.72,1.34),(.22+.05*u,2.3,1.40),58-3*u,-4+3*u
@shot(.70,1.42)
def _(t):u=eo(t,.70,1.42);return (-1.30-.45*u,.95-.25*u,.52),(.12-.10*u,2.3,1.52-.12*u),62,5-3*u
@shot(1.42,2.38)
def _(t):u=sm(t,1.42,2.38);return (-.98+.10*u,1.30,1.12),(.42,2.3,1.76+.03*u),50-5*u,-3
@shot(2.38,2.68)
def _(t):u=U(t,2.38,2.68);return (-.20-.1*u,-.95,.85),(.10-.1*u,2.3,1.22),58,-3
@shot(2.68,3.10)
def _(t):c=avg(Rh,t,.05,2.68,3.10);return (c[0]-.95,c[1]-2.35,c[2]-.42),(c[0]+.18,c[1],c[2]-.02),64,-9
@shot(3.10,3.84,anchor=1)
def _(t):u=eo(t,3.10,3.8);z=float(avg(Rh,t,.16,3.10,3.84)[2]);return (-1.62+.10*u,.25,.62),(-3.02,2.25,.35+.72*z),58-4*u,4-3*u
@shot(3.84,4.44)
def _(t):u=sm(t,3.84,4.44);return (-4.05,.72-.05*u,.36),(-2.15,2.25,1.42+.30*u),66,6
@shot(4.44,5.00)
def _(t):u=eo(t,4.44,4.80);return (-2.75,-2.55+.25*u,.72),(-2.62+.05*u,2.3,1.62),66,-2
@shot(5.00,5.36)
def _(t):c=avg(Rh,t,.1,5.0,5.36);return (c[0]+1.15,c[1]-1.55,c[2]-.95),(c[0]+.10,c[1],c[2]+.16),62,-10
@shot(5.36,6.00)
def _(t):u=sm(t,5.36,5.95);c=avg(Rh,t,.12,5.36,6.0);return (-1.55+.75*u,-1.25,1.30-.2*u),(-1.98+1.15*u,2.3,1.74-.35*u),62,3
@shot(6.00,6.62)
def _(t):u=eo(t,6.0,6.62);return (2.35+.15*u,1.15,.42),(.02+.35*u,2.3,.98),62,-5+3*u
@shot(6.62,7.50)
def _(t):u=U(t,6.62,7.5);return (-3.25,-.45+.12*u,.52),(-1.95,2.3,1.08),58-3*u,5
@shot(7.50,8.62)
def _(t):u=sm(t,7.5,8.62);return (.30-.12*u,.62,.40+.1*u),(-1.62+.15*u,2.3,1.30+.18*u),58,-4
@shot(8.62,9.74)
def _(t):u=sm(t,8.62,9.74);c=avg(Vhd,t,.3,8.62,9.74);return (-.02+.25*u,.92-.1*u,1.42),(c[0]+.08,2.3,c[2]-.30),52-2*u,3
@shot(9.74,11.40)
def _(t):u=sm(t,9.74,11.2);return (-.42+.10*u,1.18,1.18),(.92,2.3,1.26),50-6*u,-3
CAMS.sort(key=lambda c:c[0])
def camat(t):
    for a,b,f,k in CAMS[::-1]:
        if t>=a-1e-6:return a,f(t),k
SHK=[(0.,.05),(.25,.04),(31/60,.05),(.9,.09),(TBH,.16),(TPI,.20),(TSL,.26),(THM,.14),(TLN,.06),(6.76,.03),(7.24,.05),(7.62,.03)]
def shake(t):
    o=A([math.sin(t*2.1),0,math.sin(t*1.7+1)])*.006
    for h,k in SHK:
        d=t-h
        if -1e-6<=d<.5:o=o+A([.5,.1,-.8])*k*math.exp(-d*9)*math.cos(d*44)
    return o
# ---------------------------------------------------------------- effects
WHC='#ffffff';GO=L_('#ffb443') if 'L_' in globals() else None
def impact(c,t,h,d,s,seed,cols=None):   # one bite: torn star, slivers that fly the way the force goes, sparks that fall
    a=t-h
    if a<-1e-6 or a>.6:return
    c=A(c,float);d=nz(A(d,float));n=nz(C.cam['pos']-c);cols=cols or (WH,EH,INKC)
    if a<.085:flash(c+n*.12,.24*s,1-a/.13,cols,seed+int(a*60),seed*.7)
    ring(c,t,h,.62*s,d,.20,.030)
    if a<.24:
        q=np.random.RandomState(seed+3);m=18;X=nz(np.cross(d,A([.1,.2,1.])));Y=np.cross(d,X);b=q.uniform(0,2*pi,m);r=q.uniform(.1,.55,m);D=d+(X*np.cos(b)[:,None]+Y*np.sin(b)[:,None])*r[:,None];D/=np.linalg.norm(D,axis=1)[:,None];e=1-(1-a/.24)**2.4;P_=c+D*(.18+1.1*e*q.uniform(.5,1.,m))[:,None]*s;l=.42*s*(1-a/.24)*q.uniform(.5,1.2,m);ok=clear_(P_,.2);darts(P_[ok],D[ok],l[ok],.016*s,np.where((np.arange(m)%3==0)[:,None],INKC,WH)[ok],1.,0,.3)
    sparks(c,t,h,int(16*s),d*.5+A([0,0,.6]),.7,(1.5,5.),.40,seed+5,9.,.008,(WH,EH,WH))
def chunks(o,tau):
    if 0<=tau<6:C.fr.add(o.mesh(tau))
_CH={}
def once(k,f):
    if k not in _CH:_CH[k]=f()
    return _CH[k]
def trail(t,s,n=9,dt=1/120,col=L_('#8B5CF6'),w=1.):   # the path of a dagger tip: a torn blade of light, only while it is fast
    Q=[];
    for i in range(n):
        q=t-i*dt;p=RP_(q);o,z=bframe(p,s);Q.append(o+z*cast.DL)
    Q=A(Q);v=np.linalg.norm(Q[0]-Q[-1])/((n-1)*dt)
    if v<4.5:return
    k=cl((v-4.5)/4);B=[];
    for i in range(n):q=t-i*dt;o,z=bframe(RP_(q),s);B.append(o+z*cast.DL*.35)
    B=A(B);m=len(Q);sh=np.linspace(1,0,m)[:,None]**.7;In=Q*(1-sh)+B*sh;V=np.concatenate([Q,In]);F=[f for i in range(m-1) for f in((i,i+1,m+i+1),(i,m+i+1,m+i))];al=np.r_[np.linspace(.95,.0,m),np.linspace(.75,0,m)]*k;C.F.put(V,np.c_[np.tile(col,(2*m,1)),al],F,0);C.F.put(np.concatenate([Q,Q*.8+In*.2]),np.c_[np.tile(WH,(2*m,1)),np.r_[np.linspace(1,0,m),np.linspace(.8,0,m)]*k],F,0)
_wall=lambda x,y,z:A([x,y,z])
def backcracks(t):   # what his back leaves in the pillar
    a=t-TPI
    if 0<=a and t<TSL:
        k=eo(t,TPI,TPI+.10);q=random.Random(5);cz=1.02;cx=PA[0]+.462
        for i in range(12):
            an=2*pi*i/12+q.uniform(-.2,.2);L=q.uniform(.30,.62)*k;P_=[]
            for j in range(5):u=j/4;r=L*u;aa=an+q.uniform(-.25,.25)*(j>0);y=math.cos(aa)*r;z=cz+math.sin(aa)*r*1.25;y_=max(-.40,min(.40,y));P_.append((PA[0]+.475-max(0,abs(y_)-.17)*.85,PA[1]+y_,z))
            w=[.024,.019,.014,.008,.001];ribbon_(P_,w,INKC)
def ribbon_(P_,w,col):
    P_=A(P_);n=len(P_);V=[]
    for i in range(n):d=nz(P_[min(n-1,i+1)]-P_[max(0,i-1)]);s=nz(np.cross(d,A([1.,0,0])));V+=[P_[i]+s*w[i],P_[i]-s*w[i]]
    C.F.put(A(V),np.r_[col,1.],[f for i in range(n-1) for f in((2*i,2*i+1,2*i+3),(2*i,2*i+3,2*i+2))],0)
def fxA(t,GR,GV,S):
    for i,(h,L) in enumerate(SL):   # steel on steel: a shower that follows the edge
        if -.001<=t-h<.55:
            p=RP_(h);
            for s in('LR' if L=='D' else L):c=bmid(p,s);sg=1 if s=='R' else -1;impact(c+A([-.05,-.03,0]),t,h,(-.75,-.5*sg,.3),.85+.5*(L=='D'),5+i*3);sparks(c,t,h,34+20*(L=='D'),(-.7,.45*sg-.4,.45),.55,(2.5,7.5),.5,40+i,8.,.010,(EM,EH,WH))
    if t<1.12:[trail(t,s) for s in'LR']
    if t<.12 and 0:pass
    if TBH-.001<=t<TBH+.8:c=_CZ[0] if _CZ[0] is not None else wb('V',vb(TBH))['L']['h'];impact(A(c)+A([-.12,-.06,.0]),t,TBH,(-1,-.15,.25),2.0,21);lines(t,(-1,0,.1),A(c),30,a=.9*pulse(t,TBH,5),col=WH,seed=3)
    if TBH+.04<=t<TPI:   # the air he is thrown through
        c=Rh(t);lines(t,(-1,0,.05),c,34,(1.6,1.6),(.7,2.2),.009,WH,.9,5,14.,5.,0,.45);dust((0.0,Y0,0),t,TBH+.02,10,.20,.8,1.8,.4,(-1.2,0,0),3)
    if TPI-.001<=t<TSL:
        c=A([PA[0]+.50,Y0,1.02]);impact(c+A([.06,-.12,.1]),t,TPI,(1,-.35,.25),2.0,31);puffd((PA[0]+.55,Y0-.1,.9),t,TPI,16,.17,.9,2.0,.3,(1.0,-.4,0),6);backcracks(t);chunks(once('pa1',lambda:Chunks(30,12,lambda q,n:A([PA[0]+.47,Y0,1.0])+q.normal(0,1,(n,3))*A([.02,.26,.32]),lambda q,n,p:A([2.0,-.4,1.2])+q.normal(0,1.1,(n,3)),(.02,.085),'pil',9.8,0.,.5,(.6,1.3,.5))),t-TPI)
    if 3.0<t<4.5:   # his point ploughs the floor
        M,o=swo(t);tip=o-M[:,2]*1.62
        if tip[2]<.16:sparks(tip*A([1,1,0])+A([0,0,.03]),t,math.floor(t/.08)*.08,9,(.5,-.2,.7),.7,(1.5,4),.3,int(t/.08),8.,.008,(EM,EH,WH))
    if 4.44<t<TSL+.02:   # the falling blade drags the air with it
        n=9;q=[swo(min(TSL-.001,t-i/200)) for i in range(n)];Q=A([o-M[:,2]*1.62 for M,o in q]);B=A([o-M[:,2]*.9 for M,o in q]);v=np.linalg.norm(Q[0]-Q[-1])*200/(n-1)
        if v>6:F=[f for i in range(n-1) for f in((i,i+1,n+i+1),(i,n+i+1,n+i))];C.F.put(np.concatenate([Q,B]),np.c_[np.tile(L_('#ffd9b0'),(2*n,1)),np.r_[np.linspace(.9,0,n),np.linspace(.0,0,n)]],F,0)
    if TLO-.02<=t<TLO+.7:dust((XK,YK,0),t,TLO,12,.16,.6,1.6,.3,(0,0,0),8);
    if TSL-.001<=t<TSL+2.4:
        c=A([PA[0]+.52,Y0,.60]);impact(c+A([0,-.3,.05]),t,TSL,(.3,-.5,1),3.0,17);shockwave((c[0],Y0,.04),t,TSL,3.6,.45,.5,WH,1.,46,3);puffd((c[0],Y0,.1),t,TSL,26,.26,1.2,2.6,.55,(0,0,0),18);spikes((c[0]+.2,Y0,0),t,TSL,1.6,16,.42,.6,DUST,7);sparks(c,t,TSL,60,(.4,-.4,1),.9,(3,9),.7,71,9.,.011,(EM,EH,WH))
        lines(t,(0,0,1),c,30,a=.9*pulse(t,TSL,5),col=WH,seed=11)
        chunks(once('pa2',lambda:Chunks(31,46,lambda q,n:A([PA[0],Y0,.0])+np.c_[q.normal(0,.22,n),q.normal(0,.22,n),q.uniform(.6,3.4,n)],lambda q,n,p:(p-A([PA[0]+.3,Y0,1.2]))*A([2.2,2.2,.3])+q.normal(0,1.0,(n,3))+A([-.4,-.3,2.4]),(.06,.24),'pil',9.8,0.,.7,(.7,1.3,.8))),t-TSL)
    if TLO<t<THM-.02 and t>5.0:c=Rh(t);lines(t,(.2,0,1),c,26,(1.4,1.4),(.5,1.6),.008,WH,.8,9,6.,4.,0,.5);[glow(bframe(RP_(t),s)[0]+bframe(RP_(t),s)[1]*cast.DL*.9,.10+.16*pulse(t,5.06,9),VC) for s in'LR']
    if THM-.12<t<THM+.14:[trail(t,s) for s in'LR']
    if THM-.001<=t<THM+.8:
        c=A(wb('V',vb(THM))['hc'])+A([-.05,-.06,.24]);impact(c,t,THM,(.2,-.4,1),1.9,41);sparks(c,t,THM,46,(.2,-.4,.9),.9,(2.5,7),.55,77,8.,.010,(EM,EH,WH));lines(t,(0,0,1),c,26,a=.9*pulse(t,THM,5),col=WH,seed=13)
    if TLN-.01<t<7.2:x=XL(t);dust((x-.1,Y0,0),t,TLN,14,.18,.9,1.4,.35,(.9,0,0),12);[dust((XL(q)+.2,Y0-.15,0),t,q,4,.12,.6,.8,.3,(.6,0,0),20+i) for i,q in enumerate((6.12,6.24,6.36))]
    for h in(6.76,7.24):   # he pulls: grit runs out of the crack
        if 0<=t-h<.5:M,o=swo(t);g=o-M[:,2]*.75;chips(t,g,(.18,.16,.10),10,(.010,.03),int(h*10));sparks(g,t,h-.04,10,(.2,-.3,.6),.8,(.8,2.4),.35,int(h*7),8.,.007,(DUST,WH,EM));dust(g*A([1,1,1]),t,h-.04,5,.10,.5,.7,.2,(0,0,0),int(h*3))
    if 7.62<=t<8.1:M,o=swo(t);sparks(o+M[:,2]*.3,t,7.62,8,(0,-.3,.6),.9,(.6,1.6),.3,4,8.,.006,(DUST,WH,DUST))
    if 8.96<t<9.6:
        for h in(9.0,9.26):
            if 0<=t-h<.10:w=wb('V',VP_(t));flash((w['L']['h']+w['R']['h'])/2+nz(C.cam['pos']-w['L']['h'])*.2,.13,1-(t-h)/.12,(WH,EH,INKC),int(h*9))
FXL=[fxA]
# ---------------------------------------------------------------- his face
FACES=[(-1,'snarl'),(1.0,'snarl'),(1.12,'shock'),(1.9,'shock'),(2.3,'shock'),(2.46,'strain'),(TBH,'pain'),(3.6,'pain'),(3.86,'pant'),(4.06,'focus'),(4.3,'angry'),(5.9,'angry'),(6.2,'strain'),(6.7,'focus'),(7.6,'focus'),(7.9,'smirk'),(9.6,'smirk'),(9.9,'cocky'),(11.3,'cocky'),(11.6,'focus')]
def facef(t):
    i=max(j for j,(a,_) in enumerate(FACES) if a<=t);a,n=FACES[i];f=dict(EX[n])
    if i:f=mixf(EX[FACES[i-1][1]],f,sm(t,a,a+.10))
    b=(t*.37)%1
    if b>.955 and n in('focus','smirk','cocky','pant'):f['eo']*=.1
    j=min(len(TALK['env'])-1,int(t*60));v=TALK['env'][j] if TALK['who'][j]=='R' else 0
    if v>.03:f=dict(f);f['mo']=max(f['mo'],.12+.62*min(1,v*1.5));f['te']=0
    return f
def dmg(t):return 0 if t<TPI else 1
STATE=[]   # other parts add their own state here: f(t,S)
def scene(t):
    a,(pos,look,fov,ro),k=camat(t);sh=shake(t);S=dict(t=t,R=RP_(t),V=VP_(t),cam=(A(pos)+sh,A(look)+sh*.8,fov),roll=ro,dgL='full',dgR='full',sword=sword(t),pa='whole' if t<TSL else 'broken',face=facef(t),soot=dmg(t),torn=0 if t<TPI else 1,dR=0,side=k.get('side',-1),skip=k.get('skip',()))
    S.update({q:v for q,v in k.items() if q in('light','dgL','dgR')})
    S['fx']=lambda GR,GV,S:[f(t,GR,GV,S) for f in FXL]
    for f in STATE:f(t,S)
    return S
INKH=[(TBH,(.42,.44),0),(TSL,(.45,.60),0),(THM,(.48,.42),0)]
exec(open('film_b.py').read())
hx=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
def rays2(ctr,pal,seed,W,H,n=140):
    s=W/1080;su=CA.ImageSurface(CA.FORMAT_ARGB32,W,H);g=CA.Context(su);g.set_source_rgb(*hx(pal[0]));g.paint();q=random.Random(seed);cx,cy=ctr[0]*W,ctr[1]*H
    for i in range(n):
        an=2*math.pi*(i+q.random())/n;r=q.uniform(260,640)*s;w=q.uniform(.004,.022);P=lambda R,a:(cx+math.cos(a)*R,cy+math.sin(a)*R*1.15);g.move_to(*P(r,an));g.line_to(*P(2700*s,an-w));g.line_to(*P(2700*s,an+w));g.close_path();g.set_source_rgb(*hx(pal[1][i%len(pal[1])]));g.fill()
    return np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].astype(np.float32)
def frame_(t,W,H,ss=2):
    for h,ac,ngt in INKH:
        if -.004<t-h<5/60-.004:   # one ink drawing, held for five frames. Never black and white in turns
            q=h+1/60;S=scene(q);S['cam']=scene(h)['cam'];f,a=cutout(dict(S,skip=tuple(WD.PIL)+()),W,H,ss) if 0 else inkcut(S,W,H,ss);L=(f@A([.299,.587,.114]))[...,None];hot=((f[...,0]>190)&(f[...,2]<90)&(f[...,1]<120))[...,None];P_,I_=A([246.,242.,232.]),A([13.,13.,18.]);fig_=np.where(L>112,P_,I_);fig_=np.where(hot,A([220.,38.,38.]),fig_);bg=rays2(ac,('#F6F2E8',('#0D0D12','#F6F2E8')),int(1000*h),W,H,70);return bg*(1-a)+fig_*a
    return render(scene(t),W,H,ss)
def inkcut(S,W,H,ss):
    w=WD.world;WD.world=lambda *a,**k:None
    try:return cutout(S,W,H,ss)
    finally:WD.world=w
def warm():[(RP_(q),VP_(q)) for q in(1.,12.,25.,35.)];ttr();swo(5.)
def _sh(a):t,W,H,ss=a;im=np.clip(frame_(t,W,H,ss),0,255).astype(np.uint8)[...,::-1].copy();cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(0,0,0),4);cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(255,255,255),1);return im
if __name__=='__main__':
    import multiprocessing as mp
    a=sys.argv[1:];warm()
    if a[0]=='strip':
        o,x,y,st,n,W=a[1],*map(float,a[2:5]),int(a[5]),int(a[6]);ts=[float(q) for q in np.arange(x,y-1e-6,st)]
        with mp.get_context('fork').Pool(2) as p:T=p.map(_sh,[(t,W,W*16//9,2) for t in ts],chunksize=2)
        T+=[T[0]*0]*(-len(T)%n);cv2.imwrite(o,np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,90])
    elif a[0]=='film':
        o,x,y,fps,W=a[1],*map(float,a[2:5]),int(a[5]);H=W*16//9;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf',os.environ.get('CRF','12'),'-preset',os.environ.get('PRE','medium'),'-pix_fmt','yuv420p',o],stdin=subprocess.PIPE);ss=int(os.environ.get('SSB','2'))
        for i in range(int(round(x*fps)),int(round(y*fps))):p.stdin.write(np.clip(frame_(i/fps,W,H,ss),0,255).astype(np.uint8).tobytes())
        p.stdin.close();p.wait()
