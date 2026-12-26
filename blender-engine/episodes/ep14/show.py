# the episode. scene(t) -> who stands where, camera, light; fx runs after the figures are posed
from gfx import *
from gfx import X
import json
TALK=json.load(open(HERE+'/audio/talk.json'));P=rig.pose;mix=rig.mix;DUR=49.7
CUTS=[3.70,6.90,8.05,9.72,10.40,11.50,12.42,14.22,16.50,19.60,20.80,21.95,23.05,24.95,26.10,27.15,30.15,33.16,33.56,34.35,35.12,38.30,39.95,40.72,41.15,42.02,42.85,44.55,47.40]
SHOT=lambda t:sum(t>=c-1e-6 for c in CUTS)
# world clock: how fast rain, steam and cloth move
RT=[(0,1.05),(1.78,1.05),(1.82,.14),(3.26,.14),(3.30,1.25),(9.76,1.15),(9.80,.18),(11.48,.18),(11.50,1.),(23.03,1.),(23.07,.22),(24.93,.22),(24.95,1.15),(30.13,1.),(30.17,.12),(33.14,.12),(33.16,0),(33.55,0),(33.57,1.3),(34.35,1.1),(37.18,1.2),(37.24,.28),(37.86,.28),(37.92,1.3),(38.44,1.3),(38.48,.30),(39.20,.30),(39.26,1.3),(44.5,1.),(49.7,1.)]
rate=lambda t:float(np.interp(t,[a for a,_ in RT],[b for _,b in RT]))
_ts=np.arange(0,50.5,1/240);_ws=np.cumsum(np.interp(_ts,[a for a,_ in RT],[b for _,b in RT]))/240
clock=lambda t:float(np.interp(t,_ts,_ws))
LT=dict(cold=('#e4eeff','#6678b4','#a8d0ff',(0,0,0)),face=('#f4f7ff','#8b97cc','#a8d0ff',(0,0,0)),flash=('#ffffff','#a8bce8','#e8f4ff',(.05,.07,.10)),red=('#f2dcec','#805490','#ff4a70',(.035,0,.012)),spark=('#fff0d4','#7e5a8c','#ffb45a',(.05,.025,0)),orange=('#ffe6c8','#9a5a58','#ff9a40',(.05,.02,0)),gold=('#ffeccc','#b06840','#ffd98a',(.07,.035,.005)),after=('#f3ecf2','#7c84b8','#b8d4ff',(0,0,0)),inside=('#fff0da','#a87a78','#ffd08a',(.02,.01,0)),dark=('#40404c','#101018','#707080',(0,0,0)),hit=('#ffffff','#7a5a50','#fff0c0',(.05,.03,0)))
def mixlt(a,b,u):A_,B_=LT[a],LT[b];return tuple(lerpc(x,y,u) if i<3 else tuple(p+(q-p)*u for p,q in zip(x,y)) for i,(x,y) in enumerate(zip(A_,B_)))
SHK=[(1.80,.02),(4.82,.05),(5.74,.05),(6.22,.08),(8.32,.08),(9.78,.26),(22.54,.22),(25.0,.14),(27.79,.10),(28.62,.13),(29.67,.17),(33.58,.26),(34.45,.12),(35.62,.24),(36.35,.12),(38.36,.26),(39.67,.22),(40.95,.36),(41.95,.38),(42.45,.30),(43.05,.10)]
def shake(t):
    a=sum(k*pulse(t,q,6.5) for q,k in SHK)+(.022 if 35.6<t<38.3 or 39.2<t<40.9 else 0)+(.010 if 23.05<t<24.95 else 0)+(.018*sm(t,18.2,19.6) if 16.5<t<19.6 else 0);a=0 if 33.12<=t<33.56 else a;a*=(.25 if t<3.3 or 30.1<t<33.2 else 1);return A([nse(t,1)*a,nse(t,2)*a*.5,nse(t,3)*a]),nse(t,4)*a*7
def talk(t,who,rest,a=4,b=5):
    f=min(int(t*30),len(TALK['env'])-1);e=TALK['env'][f];return rest if TALK['who'][f]!=who or e<.05 else(a if e>.24 else b)
def wnd(t,x,y,z,g=.35):w=clock(t);return A([x*(1+g*math.sin(w*9.1)+.5*g*math.sin(w*15.7+1)),y*(1+g*math.sin(w*8.3+2)),z+.05*math.sin(w*11+.5)])
def lp(a,b,u):return A(a,float)*(1-u)+A(b,float)*u
KC=A([0,-2.,0]);HITP=A([0,-2.9,0])
def figure(p,pos,yaw=0.,M=None,wind=None,t=0.):   # place a pose in the world; wind is given in world space
    R=rig.RZ(yaw) if M is None else M@rig.RZ(yaw);p=dict(p);p['xf']=(R,A(pos,float));p['wt']=clock(t)*13.
    if wind is not None:p['wind']=R.T@A(wind,float)
    return p
def gau(p):
    G=rig.body(rig.KR,p);g=G['L'];d=nz(g['h']-g['el']);o=nz(-g['n']+d*(g['n']@d));return g['h']-d*.100+o*.044+o*.030,-d,o
def grip(p,gp,D,E_=None):   # put the sword grip at gp (figure space) with the blade along D
    p=dict(p);D=nz(D);p['swd']=D;h=A(gp,float)
    if E_ is not None:p['swn']=A(E_,float)
    for _ in range(9):
        p['wR']=h;G=rig.body(rig.KR,p);g=G['R'];d=nz(g['h']-g['el']);f=nz(d-D*(d@D));n_=np.cross(f,D);h=h*.4+.6*(A(gp,float)-(f*.050+n_*.036))
    p['wR']=h;p['swp']=A(gp,float);return p
def slash(p,mid,D,E_=None):return grip(p,mid,D,E_)
# ---- stock poses (figure space: he faces -Y)
CR=P(FL=(.30,-.30,0),FR=(-.30,.24,0),fyL=.10,fyR=-.75,hip=(0,.02,-.24),bend=.30,twist=-.18,hp=-.12,HL=(.34,-.30,-.22),HR=(-.34,-.34,-.20),kL='claw',kR='fist',eL=(.8,.7,-.3),eR=(-.8,.7,-.3),knL=(.35,-1,0),knR=(-.7,-1,0),swd=(-.35,-.55,.75),face=6)
def run(t,ph,amp=.50,**k):
    st,ct=math.sin(ph),math.cos(ph);b=dict(hip=(0,0,-.13-.05*abs(ct)),tilt=.34,bend=.20,twist=.26*ct,HL=(.32,.34*ct-.12,-.18+.12*abs(ct)),HR=(-.40,.24-.10*ct,-.34),kL='fist',kR='fist',FL=(.11,-amp*ct,.05+.32*max(0,st)),FR=(-.11,amp*ct,.05+.32*max(0,-st)),fpL=-.4*ct,fpR=.4*ct,hp=-.36,swd=(-.42,.86,.16),face=6);b.update(k);return P(**b)
def perch(t,**k):   # crouched on the culm, one knee up, arms spread, wires on every finger
    w=clock(t);s=math.sin(w*2.0);b=dict(FL=(.235,-.02,0),FR=(-.170,.02,0),fyL=.35,fyR=-.45,hip=(.035,.10,-.47+.012*s),bend=.52,twist=.16,side=.07,hp=-.30,hy=-.10,HL=(.56,-.24,.02+.02*s),HR=(-.52,-.30,-.20-.02*s),fL=(.62,-.60,.45),nL=(-.10,-.62,-.78),fR=(-.62,-.72,-.05),nR=(.15,-.35,-.92),kL='pluck',kR='pluck2',eL=(.6,.8,-.5),eR=(-.6,.8,-.5),knL=(.55,-1,.45),knR=(-1.,-.55,-.10),face=0);b.update(k);return P(**b)
def curls(t,ph=0.,sp=5.,k=1.):return tuple(.75+.62*k*math.sin(t*sp+ph+i*1.25) for i in range(4))
def tipwires(G,ends,t,col,g=.6,r=1.,vib=.006,gl=0.):
    L=[]
    for i,(tp,e) in enumerate(zip(list(G['tipsL'][:4])+list(G['tipsR'][:4]),ends)):L.append((A(tp,float),A(e,float),i*1.3))
    wires(L,t,col,g,r,vib,gl);return L
def spoolglow(G,k=1.,col=CR2):
    for L_ in'LR':glow(G['spool'+L_],.22,col,.75*k)
def moonat(cam_,look_,dx=0.,dz=0.,r=11.,D_=70.):   # a moon exactly behind the subject, shifted by dx/dz degrees
    c=A(cam_,float);d=nz(A(look_,float)-c);s=nz(np.cross(d,A([0,0,1.])));u=np.cross(s,d);return c+(d+s*math.tan(math.radians(dx))+u*math.tan(math.radians(dz)))*D_,r
# corridor wires: from bamboo to bamboo across the path
def corridor(seed,n,y0,y1,z0=.35,z1=4.6):
    q=random.Random(seed);L=[]
    for i in range(n):y=y0+(y1-y0)*(i+.5)/n+q.uniform(-.5,.5);a=A([-3.1,y+q.uniform(-1.4,1.4),q.uniform(z0,z1)]);b=A([3.1,y+q.uniform(-1.4,1.4),q.uniform(z0,z1)]);L.append((a,b,q.uniform(0,6.28)))
    return L
W2=corridor(5,34,-19.5,7.);W3=[l for l in corridor(9,16,-19,-7,1.35,3.8)]
HW=(A([-3.2,-3.05,1.02]),A([3.2,-3.75,1.46]))   # the braided wire that breaks the sword
CG=lambda R_,n=42,seed=3:cage(KC+A([0,0,.95]),R_,n,seed)
def halfpt(sw,z):o,x,z_,n_=sw;return o+z_*z
def cam_orbit(c,r,a,z):return A([c[0]+r*math.sin(a),c[1]-r*math.cos(a),c[2]+z])   # a=0: in front of a figure with yaw 0 (at -Y)
def cassini(a,b,ax,n=26,m=36):   # drop pinched by the wire: ax = the direction the halves leave in
    V_,F_=rig.sphere(np.zeros(3),1.,np.eye(3),n,m);V_=V_/np.linalg.norm(V_,axis=1)[:,None];c2=2*(V_@ax)**2-1;s2=1-c2**2;r_=np.sqrt(np.maximum(1e-6,a*a*c2+np.sqrt(np.maximum(0,b**4-a**4*s2))));return V_*r_[:,None],F_
def lobe(R_,ax,tail_,wob,n=20,m=28):
    V_,F_=rig.sphere(np.zeros(3),1.,np.eye(3),n,m);V_=V_/np.linalg.norm(V_,axis=1)[:,None];c_=V_@ax;r_=R_*(1+tail_*np.exp(-(1-c_)*9)+wob*(1.5*c_**2-.5));return V_*r_[:,None],F_
def shine(p,R_,k=1.):   # moon caught in the water
    M=CB[0];q=p+M[:,2]*R_*1.05;X.disc(q+(-M[:,0]*.38+M[:,1]*.45)*R_,M[:,0],M[:,1]*1.25,R_*.24,WH_,1.9*k,20);X.disc(q+(M[:,0]*.42-M[:,1]*.50)*R_,M[:,0],M[:,1],R_*.13,ICE,1.3*k,14);X.disc(q+(M[:,0]*.10-M[:,1]*.62)*R_,M[:,0]*2.2,M[:,1],R_*.10,GLD,.8*k,14)
def bokeh(c,t,sp,n=16,ext=(1.7,1.6),r=(.10,.26),k=.5,warm=.45,seed=1,back=3.6):   # soft lights far behind, streaming up while the drop falls
    M=CB[0]
    for i in range(n):
        q=random.Random(seed*301+i);z=((q.random()+sp*q.uniform(.8,1.2)/(2*ext[1]))%1-.5)*2*ext[1];p=A(c,float)-M[:,2]*back+M[:,0]*q.uniform(-1,1)*ext[0]+M[:,1]*z;R_=q.uniform(*r);w_=q.random()<warm;col=(C('#ff9a1e') if q.random()<.6 else C('#ffc24a')) if w_ else C('#5f9bdc');a=np.linspace(0,2*pi,25);X.disc(p-M[:,2]*(.03+.011*i),M[:,0],M[:,1],R_*1.7,col,.22*k);p=p+M[:,2]*.011*i
        v=[p]+[p+(M[:,0]*math.cos(b)+M[:,1]*math.sin(b))*R_*q_ for q_ in(.80,1.12) for b in a[:-1]];X.add(v,[(0,1+j,1+(j+1)%24) for j in range(24)]+[(1+j,25+j,25+(j+1)%24,1+(j+1)%24) for j in range(24)],[col*.42*k]+[col*.62*k]*24+[col*0]*24)
def blurwood(c,t,sp,k=1.,seed=3,back=4.,col=None):   # bamboo stems far out of focus, their joints rushing by
    M=CB[0];col=C('#3f8f86') if col is None else col
    for i in range(22):
        q=random.Random(seed*77+i);x=q.uniform(-1.3,1.3)*(1 if i<9 else 3.6);w_=q.uniform(.05,.16);o=A(c,float)-M[:,2]*back+M[:,0]*x;lean_=q.uniform(-.12,.12);Q=[o+M[:,1]*y+M[:,0]*lean_*y for y in np.linspace(-9,9,12)];X.ribbon(Q,w_*1.5,col,.22*k,M[:,2]);X.ribbon(Q,w_*.8,col,.16*k,M[:,2])
        for j in range(3):y=((q.random()+j/3+sp*.24)%1-.5)*4.4;p=o+M[:,1]*y+M[:,0]*lean_*y;X.disc(p,M[:,0]*2.2,M[:,1],w_*1.0,C('#a8e0c8'),.20*k,20)
def cutculm(t,x,y,z0,t0,dirn=1.):   # a stalk whose top slides off a clean diagonal cut
    r_=.105;s=max(0,t-t0);sl=min(.36,.05*s+1.6*s*s);cutn=nz(A([.75*dirn,-.15,1.]));sd=nz(A([1.*dirn,-.1,-.75]));fall=ei(t,t0+.42,t0+1.10,2);H=5.2
    def tubecut(b,h,M=np.eye(3),piv=np.zeros(3),top=0,part='bam'):
        an=np.linspace(0,2*pi,17)[:-1];ringa=[]
        zs=[0.,h] if 0 else np.linspace(0,h,max(3,int(h/.46)+1));V_=[]
        for k,zz in enumerate(zs):
            for a in an:
                p=A([math.cos(a)*r_,math.sin(a)*r_,zz])
                if (top and k==0) or (not top and k==len(zs)-1):p[2]-=(p[0]*cutn[0]+p[1]*cutn[1])/cutn[2]
                V_.append(p)
        V_=A(V_)@M.T+b;F_=[(k*16+j,k*16+(j+1)%16,(k+1)*16+(j+1)%16,(k+1)*16+j) for k in range(len(zs)-1) for j in range(16)];Y['bam'].add(V_,F_);e=0 if top else len(zs)-1;Y['bamc'].add(V_[e*16:e*16+16]+(M@A([0,0,1.]))*(.003 if not top else -.003),[tuple(range(16)) if not top else tuple(range(15,-1,-1))])
        for zz in zs[1:-1]:o=b+M@A([0,0,zz]);d=M@A([0,0,1.]);Y['bamn'].add(*rig.tube([o-d*.022,o,o+d*.022],[r_*1.02,r_*1.16,r_*1.02],(0,1,0),14,False))
    tubecut(A([x,y,0]),z0)
    M=rig.RY(dirn*1.42*fall)@rig.RX(.10*fall);b=A([x,y,z0])+sd*sl+A([dirn*.55*fall,0,-(z0-.12)*ei(t,t0+.40,t0+1.05,2)]);tubecut(b,H,M,top=1)
    q=random.Random(3)
    for zz in(2.2,3.0,3.8,4.6):o=b+M@A([0,0,zz]);v_,f_=bunch(q,o,M@A([q.choice((-1,1))*.8,-.5,.2]),8,.46,.036);Y['leaf'].add([np.asarray(p_) for p_ in v_],f_)
    if 0<s<.5:quads([A([x,y-.12,z0])-sd*.5],[A([x,y-.12,z0])+sd*.5],.004,.012,WH_,0,2.*(1-s/.5));spark(A([x,y-.14,z0]),.35*(1-s/.5),ICE,1.6,.3)
    return b+M@A([0,0,1.5])
def trunkwipe(t,t0,t1,w_=.55):   # a wet trunk and a sheet of spray sweep across the lens
    u=(t-t0)/(t1-t0)
    if not -.05<=u<=1.05:return
    M=CB[0];hw=math.tan(cd.angle/2)*9/16*1.2;x=lp(-hw*1.2-w_,hw*1.2+w_,u);o=CB[1]-M[:,2]*1.2+M[:,0]*x;Y['bam'].add(*rig.tube([o-M[:,1]*1.6,o-M[:,1]*.5,o+M[:,1]*.5,o+M[:,1]*1.6],[w_]*4,M[:,2],20,False));q=random.Random(int(t*30))
    for s_ in(-.62,.31):c=o+M[:,1]*s_;Y['bamn'].add(*rig.tube([c-M[:,1]*.03,c,c+M[:,1]*.03],[w_*1.01,w_*1.07,w_*1.01],M[:,2],20,False))
    for i in range(60):p=o+M[:,0]*(w_*q.uniform(.7,1.7)*q.choice((-1,1)))+M[:,1]*q.uniform(-.9,.9)+M[:,2]*q.uniform(.0,.4);r_=q.uniform(.006,.040);Y['drop'].add(*rig.sphere(p,(r_*1.7,r_*.8,r_),M,6,9))
def scene(t):
    f=int(round(t*30));w=clock(t);rt=rate(t);R_=K_=None;fs=None;foc=None;roll=0.;fx=lambda *a:None;md=('cold',None,0);tlx=LT['cold'];S_=dict(gz=0.,shR=1,shK=1,macro=0,bam=.5,gust=None,lang=0.,moon=None,moonr=9.,mk=.5,mtint=(1,1,1,1),stage=None,broken=0,eye=0.,hot=0.,wcol=SIL,wk=1.,warm=0.,ks=-1,clear=.85,lamps=None,rainc=None,lens=0)
    if t<3.70:   # ================================================ 1 the raindrop
        hit=1.80;s=max(0,t-hit);M0=A([0,0,60.]);wa=math.radians(52);wd=A([math.cos(wa),math.sin(wa),.10]);wd=nz(wd);ax=nz(A([-math.sin(wa),math.cos(wa),0]))*-1
        pb=ei(t,3.26,3.70,2);d=kf(t,[(0,1.55),(1.2,1.12),(1.8,.92),(3.26,1.02),(3.70,4.6,'i')]);ang=kf(t,[(0,-.42),(1.8,-.10),(3.26,.16),(3.70,.30)]);cam_=(M0+A([d*math.sin(ang),-d*math.cos(ang),kf(t,[(0,.34),(1.8,.10),(3.26,.05),(3.70,.6)])]),M0+A([0,0,kf(t,[(0,-.02),(1.8,-.035),(3.26,-.055),(3.7,-.1)])]),kf(t,[(0,26),(1.8,24),(3.26,24),(3.70,46)]));roll=kf(t,[(0,-10),(1.8,4),(3.26,8),(3.70,-6)]);S_['macro']=1;md=('deep',None,0)
        def fx(G,K):
            sp=clock(min(t,99))*5.5;bokeh(M0,t,sp,15,(1.6,1.6),(.05,.17),.75,.7);blurwood(M0,t,sp);M=CB[0];R0=.074
            for i in range(26):   # rain falling alongside, drawn as streaks at speed and beads in slow motion
                q=random.Random(i*7+3);z=((q.random()-w*q.uniform(.10,.5))%1-.5)*1.6;p=M0+M[:,0]*q.uniform(-.55,.55)+M[:,1]*z-M[:,2]*q.uniform(-.25,1.8)
                if np.linalg.norm(p-CB[1])<.3 or abs((p-M0)@M[:,0])<.13 and (p-M0)@M[:,2]>-.1:continue
                L_=.02+.16*rt;quads([p],[p+A([.02,0,L_])],.0022,.0030,ICE,.2,.75);(Y['drop'].add(*rig.sphere(p,(.0065,.0065,.0080),np.eye(3),6,9)) if rt<.5 else None)
            zw=-1.9*(clock(hit)-w)*1.6 if t<hit else 0.;a_=.0045*math.sin(t*95)*pulse(t,hit,1.6)
            if zw>-.9:
                c=M0+A([0,0,zw+a_]);u=np.linspace(-1,1,40);Q=c+wd*(u*1.6)[:,None]+A([0,0,1.])*(.010*np.sin(u*14+t*70)*np.exp(-np.abs(u)*2)*pulse(t,hit,1.4))[:,None];Y['wire'].add(*rig.tube(Q,np.full(40,.0024),(0,0,1),8));X.ribbon(Q,.0065,SIL,.42,CB[0][:,2]);gl=((t*1.3)%1)*2-1;e=c+wd*gl*.6;spark(e,.05,WH_,1.5,.4);quads([e-wd*.22],[e],.0014,.0035,WH_,0,2.);quads([e],[e+wd*.22],.0035,.0014,WH_,2.,0)
            if t<hit:
                k=.10*math.sin(t*24)*(.6+.4*math.sin(t*7));V_,F_=lobe(R0,A([0,0,1.]),.16+.05*math.sin(t*11),k);Y['drop'].add(V_+M0,F_);shine(M0,R0)
                q=1-(hit-t)/hit;quads([M0+A([x,0,.10+abs(x)*.6]) for x in(-.05,-.02,.03,.06)],[M0+A([x*1.1,0,.34+.1*math.sin(x*99)]) for x in(-.05,-.02,.03,.06)],.004,.0005,ICE,.6,0)
            else:
                sl=s/1.46;a=eo(s,0,.52,2)*1.0;esc=ei(t,3.26,3.70,2)
                if a<.985:V_,F_=cassini(R0*a*.995,R0*(1+.06*a),ax);V_[:,2]*=1-.14*math.sin(pi*a);Y['drop'].add(V_+M0+A([0,0,-.010*a]),F_);[shine(M0+ax*q*R0*a*.85,R0*(1-.30*a),.9) for q in((-1,1) if a>.55 else (0,))]
                else:
                    sep=R0*1.02+.032*(s-.44)
                    for q in(-1,1):p=M0+ax*q*(sep+.9*esc)+A([0,0,-.012-.05*(s-.44)-.2*esc])+(CB[1]-M0)*(.75*esc if q>0 else .60*esc)*1.0;tl_=.75*math.exp(-(s-.44)*4.5);wb=.16*math.cos((s-.44)*13+q)*math.exp(-(s-.44)*1.1);V_,F_=lobe(R0*.80,ax*-q,tl_,wb);(Y['drop'].add(V_+p,F_),shine(p,R0*.78)) if np.linalg.norm(p-CB[1])>.16 else None
                    for i in range(9):q=random.Random(i+5);p=M0+ax*(q.uniform(-1,1)*(.02+.06*s))+wd*q.uniform(-.05,.05)*(1+s)+A([0,0,(.012+.05*q.random())*(s-.36)*2-.06*(s-.44)**2]);Y['drop'].add(*rig.sphere(p,q.uniform(.0035,.0105),np.eye(3),7,10))
                fl=pulse(t,hit,5);flare(M0+M[:,2]*.10,.075+.05*(1-fl),SIL,1.1*fl);spark(M0+M[:,2]*.11,.20*fl+.01,WH_,1.8*fl,.7);ring_scr(M0,.05+.55*eo(s,0,.5,2),.012,ICE,1.1*(1-cl(s/.5)))
    elif t<6.90:   # ============================================ 2 the whole forest is a trap
        y=kf(t,[(3.70,-1.6),(4.50,-16.6,'o'),(6.90,-17.9)]);z=kf(t,[(3.70,1.3),(4.5,1.75,'o'),(6.90,1.35)]);cam_=((kf(t,[(3.7,.1),(4.5,.55),(6.9,-.25)]),y,z),(kf(t,[(3.7,0),(4.5,-.1),(5.15,-.40),(6.9,-.35)]),kf(t,[(3.7,8),(4.5,3)]),kf(t,[(3.7,3.2),(4.5,3.3),(5.6,2.6),(6.9,2.0)])),kf(t,[(3.70,74),(4.5,60),(6.9,54)]));roll=kf(t,[(3.70,-12),(4.4,3),(6.9,-2)]);fl=max(pulse(t,4.82,5.),.8*pulse(t,4.98,7),pulse(t,5.74,5.),.75*pulse(t,5.90,7.));md=('cold','flash',min(1,fl));tlx=mixlt('cold','flash',min(1,fl));S_.update(moon=(26,60,34),moonr=8.5,bam=.8,lang=.2,clear=.75);sh_=fl
        if t>6.40:u=(t-6.40)/.5;R_=figure(P(FL=(.25,-.52,.35),FR=(-.20,.55,.30),hip=(0,0,-.05),tilt=.35,bend=.25,twist=.2,HL=(.40,-.30,.10),HR=(-.42,.25,-.05),kL='open',swd=(-.5,.8,.2),face=2),(lp(-2.4,2.2,u),y+1.75-.2*u,.35+1.5*u*(1-u)),2.0,wind=(-.55,-.1,.05),t=t)
        def fx(G,K):
            vis=.10+.90*min(1,sh_)+.25*sm(t,4.8,5.2);L=[l for l in W2 if (l[0]-CB[1])@-CB[0][:,2]>.6];wires(L,w,SIL,.40*vis,.85,.010,0,34,SIL,body=vis>.12,mn=.0010);wires(L[::2],w*1.,SIL,0,.01,0,.55+.9*sh_,body=False)
            if sh_>.2:lightning((lp(-9,-7,t%1),58,48),(-4 if t<5.3 else 9,60,6),int(t*15),.22,min(1.4,sh_*1.5));glow((-4 if t<5.3 else 8,60,24),40,C('#8fc4ff'),.35*sh_)
            c=cutculm(t,-1.15,-12.4,1.75,5.18,-1. if 0 else 1.);splashat((.35,-12.5,0),t,6.20,2.6,60,3);splashat((-.3,-12.4,0),t,6.24,1.7,30,4);splashat((1.2,-12.6,0),t,6.26,2.,36,5)
            rain(w,rt,1.);splashes(w,(0,-14.5),3.0,34);mist(w,(0,-6),(5,6),9,.055);halos();leaves(w,(0,y+3.,1.8),14);moonglow(S_['moon'],S_['moonr'],.42);shafts((0,-6,12),(.25,-.2,-1.),5,13,.7,.030)
            if G is not None:sheath(G['sw'],w);droplets(G['L']['sole'],t,6.45,30,(1,3.5),(-1,0,.6),.5,(.01,.03),.6,4)
            trunkwipe(t,6.70,7.02)
    elif t<8.05:   # ============================================ 3a the charge
        y=kf(t,[(6.90,-20.6),(8.05,-12.6,'l')]);ph=(t-6.9)*2*pi*2.35+.4;dk=math.sin(pi*cl((t-7.42)/.42));R_=run(t,ph);R_=P_(R_,hip=A(R_['hip'])+A([0,0,-.09*dk]),bend=.20+.42*dk,face=2 if t>7.5 else 6,roll=.05*math.sin(ph));R_=figure(R_,(.05,y,0),pi,wind=(0,-.62,.10),t=t)
        cam_=(kf(t,[(6.90,(1.25,y+1.55,.24)),(7.45,(1.10,y+2.2,.36)),(8.05,(.75,y+2.9,.42))]),(kf(t,[(6.9,.10),(8.05,0)]),y+.1,kf(t,[(6.90,.62),(7.4,.90),(8.05,1.02)])),kf(t,[(6.90,62),(8.05,52)]));roll=kf(t,[(6.90,17),(7.5,11),(8.05,15)]);S_.update(moon=(-24,-70,42),moonr=8,bam=.7,clear=1.05);md=('cold',None,0);tlx=LT['cold']
        def fx(G,K):
            sheath(G['sw'],w,1.,.02,.70,.070);wires([l for l in W3 if abs(l[0][1]-CB[1][1])>.6 or 1],w,SIL,.30,.9,.01,.8,34);rain(w,rt,1.);splashes(w,(0,y),3.2,30);mist(w,(0,y-5),(4,4),7,.05);halos();moonglow(S_['moon'],8,.4)
            for k in range(-1,9):   # every footfall kicks up a crown of water
                for side,off in((1,0.),(-1,pi)):
                    tk=6.9+(k*2*pi+off+.25-.4)/(2*pi*2.35)
                    if 0<=t-tk<.55:yk=kf(tk,[(6.90,-20.6),(8.05,-12.6,'l')]);splashat((-.11*side+.05,yk+.42,0),t,tk,1.35,20,k*2+side+9)
            for i in range(14):q=random.Random(i+int(t*30)*3);p=CB[1]-CB[0][:,2]*q.uniform(1.,3.5)+CB[0][:,0]*q.uniform(-1.6,1.6)+CB[0][:,1]*q.uniform(-1.8,1.8);(quads([p],[p+A([0,-.8,0])],.003,.006,ICE,0,.35) if clearface(p,.05) else None)
            trunkwipe(t,6.70,7.02)
    elif t<9.72:   # ============================================ 3b off the rock, blade overhead
        tr,te=8.32,9.72;y=kf(t,[(8.05,-10.1),(tr,-8.35,'l'),(te,-3.62,'l')]);u=cl((t-tr)/(te-tr));z=kf(t,[(8.05,.0),(tr,.50,'i')]) if t<tr else .50*(1-u)+1.55*4*u*(1-u)*.88
        L1=P(FL=(.16,-.55,.42),FR=(-.14,.50,.08),hip=(0,0,-.10),tilt=.18,bend=.14,twist=-.42,HL=(.40,-.34,.18),HR=(-.46,.20,.24),kL='open',swd=(-.35,.75,.55),hp=-.18,face=2,fpL=-.3,fpR=.5);L2=P(FL=(.24,-.42,.52),FR=(-.20,.42,.36),hip=(0,0,-.06),tilt=-.10,bend=-.22,twist=-.55,HL=(.42,-.40,.06),HR=(-.27,.12,.42),kL='open',swd=(-.30,.80,.52),hp=.10,face=2,fpL=-.2,fpR=.7);L3=P(FL=(.26,-.62,.05),FR=(-.24,.55,.06),hip=(0,-.06,-.30),tilt=.18,bend=.30,twist=.10,HL=(.44,.05,.02),HR=(-.20,-.34,.36),kL='fist',swd=(.05,-.55,.83),hp=-.28,face=2,fpR=.5)
        TK=P_(L2,FL=(.20,-.26,.58),FR=(-.18,.14,.50),knL=(.3,-1,.2),knR=(-.3,-1,.1),twist=-.35,bend=.18,HL=(.34,-.36,-.06),HR=(-.48,-.10,.06),swd=(-.94,-.10,.28),hp=-.06);spn=2*pi*sm(t,8.50,9.18);R_=run(t,(t-8.05)*2*pi*2.35+3.2) if t<8.05+1e-9 else pk(t,[(8.05,run(t,3.6)),(tr,L1),(8.46,L1),(8.66,TK),(9.02,TK),(9.24,P_(L2,twist=-.72,bend=-.30,HL=(.46,-.30,.16),FL=(.24,-.50,.44),FR=(-.20,.52,.28))),(9.66,L3,'i')]);R_=figure(R_,(kf(t,[(8.05,.1),(tr,.45),(te,0)]),y,z),pi+spn,wind=(.05,-.45,.10-.25*(z>.3)),t=t)
        cam_=(kf(t,[(8.05,(2.35,-8.0,.45)),(tr,(2.45,-6.7,.40)),(9.0,(2.1,-3.9,.66)),(te,(2.0,-1.35,1.0))]),(0,y+kf(t,[(8.05,-.15),(9.0,-.30),(9.72,.05)]),z*.80+kf(t,[(8.05,.9),(9.0,1.30),(te,1.05)])),kf(t,[(8.05,60),(8.8,54),(9.2,47),(te,50)]));roll=kf(t,[(8.05,14),(8.9,-9),(te,6)]);S_.update(moon=(-30,-46,30),moonr=8.5,bam=.7,clear=1.15);tlx=LT['cold']
        def fx(G,K):
            sw=G['sw'];sheath(sw,w,1.15,.02,.70,.075);rain(w,rt,1.);splashes(w,(0,y),3.,24);mist(w,(0,y-2),(4,4),6,.05);halos();moonglow(S_['moon'],8.5,.45);splashat((.45,-8.4,.5),t,tr,1.6,44,3)
            for i in range(12):q=random.Random(i);(quads([A([.45,-8.4,.5])+A([q.uniform(-.3,.3),q.uniform(-.3,.3),0])*eo(t,tr,tr+.5)*2],[A([.45,-8.4,.5])+A([q.uniform(-.4,.4),q.uniform(-.4,.4),q.uniform(.2,.6)])*eo(t,tr,tr+.5)*2],.003,.006,ICE,0,.8*(1-cl((t-tr)/.5))) if tr<t<tr+.5 else None)
            c=G['ch']+A([0,0,.02]);tip_=sw[0]+sw[2]*.60
            if 8.50<t<9.30:k=min(1,(t-8.50)*5)*min(1,(9.30-t)*7);swtrail(c+A([0,0,(tip_-c)[2]]),tip_,A([1.,0,0]),A([0,1.,0]),-min(4.6,spn*.95+.05),.17*k,t)
            if t>9.24:swtrail(c,tip_,A([.10,1.,0]),A([0,0,1.]),min(2.5,.1+7.5*(t-9.24)),.24*min(1,(t-9.24)*9),t)
            braid(*HW);wires([(HW[0]+A([0,.6,1.2]),HW[1]+A([0,1.2,.9]),1.),(HW[0]+A([0,1.6,-.5]),HW[1]+A([0,.9,-.8]),2.),(HW[0]+A([0,2.2,2.2]),HW[1]+A([0,2.,1.6]),3.)],w,SIL,.4,1.,.01,.9)
    elif t<10.40:   # ============================================ 4 the wire wins (close on the steel)
        hit=9.78;s=max(0,t-hit);B0=P(FL=(.26,-.62,0),FR=(-.26,.52,0),fpR=.4,hip=(0,-.06,-.32),bend=.34,twist=.16,HL=(.44,.05,-.05),kL='fist',hp=-.22,face=2);MX=A([.10,-.79,1.245]);D_=nz(A([.52,-.46,.40]));gp=MX-D_*(.075+.345)+A([0,-.10,.10])*(1-cl((t-9.72)/.06));B0=grip(B0,gp+A([0,.0,.0]),D_,(.25,-.75,-.60));bk=t>=10.02;tm=max(0,t-10.02)
        if bk:o=MX-D_*.345+A([.02,-.03,.045])*tm*4+A([0,0,.10])*tm;Rm=rig.RX(-1.5*tm)@rig.RY(.9*tm);E_=nz(A([.25,-.75,-.60])-D_*(A([.25,-.75,-.60])@D_));X_=E_;N_=np.cross(X_,D_);pv=MX+D_*.18;B0['tip']=(pv+A([.06,-.05,.16])*tm*1.5+Rm@(MX-D_*.345-pv),Rm@X_,Rm@D_,Rm@N_)
        R_=figure(B0,(0,-3.62,0),pi,wind=(0,-.40,.12),t=t);W_=lambda v:rig.RZ(pi)@A(v,float)+A([0,-3.62,0]);C_=W_(MX);cam_=(C_+kf(t,[(9.72,(1.02,.78,.42)),(9.85,(.62,.62,.20)),(10.40,(.40,.74,.10))]),C_+kf(t,[(9.72,(0,0,0)),(10.40,(-.02,0,.03))]),kf(t,[(9.72,40),(9.85,30),(10.4,27)]));roll=kf(t,[(9.72,10),(10.40,-6)]);S_.update(bam=.4,clear=1.2,moon=(-30,-46,20),moonr=7);tlx=LT['flash'] if s<.12 else LT['face']
        def fx(G,K):
            bw=A([0,.05,.0])*math.exp(-s*3)*math.cos(s*30) if t>=hit else A([0,0,0]);braid(HW[0],HW[1],.013,t,90,bw*0);sw=G['sw'];M=CB[0]
            if t<hit:sheath(sw,w,1.1,.02,.69,.070)
            else:
                k=max(0,1-s*3.0);sheath(sw,w,k,.02,.33,.075+.10*s);droplets(C_,t,hit,110,(.6,3.6),(.1,.2,.4),.9,(.003,.0105),1.2,7,2.,rate=.35);scrape(C_,(.2,.6,.5),t,.30,40,(1. if s<.5 else .5),(1.2,4.),.7,.5,.006,4)
                fl=pulse(t,hit,6);flare(C_+M[:,2]*.06,.085,CYN,1.2*fl);spark(C_+M[:,2]*.08,.26*fl,WH_,1.9*fl,.5);ring_scr(C_,.05+.9*eo(s,0,.5,2),.03,ICE,1.2*(1-cl(s/.5)))
                # cracks run through the steel until it lets go
                o,x_,z_,n_=sw;g_=eo(s,.02,.24,2);q=random.Random(6)
                for sd in(1,-1):
                    for b in range(5):
                        p=o+z_*.345+x_*(-.02+.01*b)+n_*sd*.0085;L_=[p];dr=nz(z_*q.choice((-1,1))*q.uniform(.5,1)+x_*q.uniform(-.6,.6))
                        for j in range(5):p=p+(dr*.022+x_*q.uniform(-.010,.010))*g_;L_.append(p)
                        X.ribbon(L_,.0035,WH_,2.2*(1-.3*bk)*max(0,1-tm*2),n_*sd)
                if bk:shards(C_,t,10.02,26,(.6,2.6),(0,.4,.6),.8,(.008,.030),1.2,9,2.,.4,0.)
            rain(w,rt,1.);halos(.8)
    elif t<11.50:   # ============================================ 4b the broken half turns past his eye
        s=t-10.40;B0=P(FL=(.26,-.55,0),FR=(-.26,.50,0),hip=(0,.0,-.28),bend=.20,twist=.10,HL=(.42,-.05,-.02),HR=(-.36,-.22,-.05),kL='open',hp=-.02,hy=.12-.10*s,face=3,sw=.5,swd=(-.3,-.7,.4));hy_=-3.62;u=s/1.1
        G0=rig.body(rig.KR,B0);HC=rig.RZ(pi)@G0['hc']+A([0,hy_,0]);cam_=(HC+kf(t,[(10.40,(.34,1.28,-.06)),(11.5,(-.10,1.16,.02))]),HC+A([.0,0,-.03]),kf(t,[(10.40,31),(11.5,26)]))
        fw_=nz(cam_[1]-cam_[0]);rt_=nz(np.cross(fw_,A([0,0,1.])));up_=np.cross(rt_,fw_);Wp=cam_[0]+fw_*.90+rt_*lp(.100,.050,u)+up_*lp(-.200,.150,u);cc=rig.RZ(pi).T@(Wp-A([0,hy_,0]))
        Mx=rig.RZ(.25)@rig.RY(-.35-1.9*u)@rig.RX(.25+.5*u);B0['tip']=(cc-Mx@A([0,0,.52]),Mx@A([1.,0,0]),Mx@A([0,0,1.]),Mx@A([0,-1.,0]))
        R_=figure(B0,(0,hy_,0),pi,wind=(.05,-.30,.10),t=t);roll=kf(t,[(10.4,-7),(11.5,3)]);S_.update(bam=.3,clear=1.2,moon=(14,-60,17),moonr=9);tlx=LT['face']
        def fx(G,K):
            HEADS[:]=[];rain(w,rt,1.3);halos(.8);moonglow(S_['moon'],9,.5);M=CB[0]
            for i in range(40):
                q=random.Random(i+2);p=G['hc']+M[:,0]*q.uniform(-.42,.42)+M[:,1]*(q.uniform(-.6,.6)+.10*u*q.uniform(-1,1.5))+M[:,2]*q.uniform(.28,.75)+M[:,0]*.10*u*q.uniform(-1,1);r_=q.uniform(.004,.015)
                if abs((p-G['hc'])@M[:,0])<.10 and abs((p-G['hc'])@M[:,1])<.16 and r_>.007:continue
                V_,F_=lobe(r_,A([0,0,1.]),.1,.18*math.sin(s*14+i));Y['drop'].add(V_+p,F_);(shine(p,r_,.8) if r_>.009 else None)
            p=rig.RZ(pi)@cc+A([0,hy_,0]);spark(p+M[:,2]*.03+M[:,1]*.05*math.sin(s*3),.025+.03*abs(math.sin(s*4)),WH_,1.6*abs(math.sin(s*4)),.4)
    elif t<16.50:   # ============================================ 5 Sable on the swaying culm
        zb=branchz(w,-.03);q=perch(t,face=0)
        if t<12.42:
            pl=sm(t,11.9,12.3);q=perch(t,HL=(.58,-.20,.06+.10*pl),HR=(-.54,-.28,-.14+.08*pl),hy=kf(t,[(11.5,.25),(12.3,-.05)]));q['kL']=curls(t,0,7);q['kR']=curls(t,2,7)
            an=kf(t,[(11.50,-.36),(12.42,.06)]);cam_=(A([0,6.4,0])+A([5.2*math.sin(an),-5.2*math.cos(an),kf(t,[(11.5,3.0),(12.42,3.9)])]),(0,6.4,7.12),kf(t,[(11.50,40),(12.42,33)]));roll=kf(t,[(11.5,9),(12.42,4)]);mo=moonat(cam_[0],cam_[1],kf(t,[(11.5,5),(12.42,-1)]),2.,17.);tlx=LT['cold']
        elif t<14.22:
            q=perch(t,HL=(.20,-.50,.06),HR=(-.46,-.30,-.16),fL=(-.30,-.35,.88),nL=(-.25,.95,.18),eL=(1.,.2,-.7),hy=.16,hp=-.10,hr=-.10,face=0,bend=.40);q['kL']=curls(t,0,8.5,1.1);q['kR']=curls(t,2,6);q['nL']=A([-.20,-.95,.25])*-1
            G0=rig.body(rig.SB,q);hd=G0['L']['h']+A([0,6.4,zb]);hc=G0['hc']+A([0,6.4,zb]);u=sm(t,13.0,14.22);cam_=(kf(t,[(12.42,hd+A([.30,-.78,-.10])),(13.2,hd+A([.16,-.66,-.02])),(14.22,hc+A([.22,-1.25,-.04]))]),kf(t,[(12.42,hd+A([-.05,.05,.07])),(13.2,hd*.6+hc*.4+A([0,0,.05])),(14.22,hc+A([-.03,0,.01]))]),kf(t,[(12.42,38),(14.22,30)]));roll=kf(t,[(12.42,-8),(14.22,-3)]);mo=moonat(cam_[0],cam_[1],-9,6,12);tlx=LT['face']
        else:
            q=perch(t,HL=(.30,-.44,-.10),HR=(-.48,-.30,-.20),fL=(.10,-.5,.85),nL=(.2,-.80,-.45),hy=kf(t,[(14.22,.10),(15.2,-.06),(16.5,.04)]),hp=kf(t,[(14.22,-.14),(15.1,-.02),(16.5,-.10)]),hr=kf(t,[(14.22,-.10),(16.5,.07)]),face=talk(t,'S',0,4,5) if t<16.42 else 0,bend=.40);q['kL']=curls(t,0,5);q['kR']=curls(t,2,4)
            G0=rig.body(rig.SB,q);hc=G0['hc']+A([0,6.4,zb]);cam_=(kf(t,[(14.22,hc+A([-.42,-1.55,-.26])),(16.5,hc+A([-.10,-1.18,-.14]))]),hc+A([0,0,-.055]),kf(t,[(14.22,31),(16.5,28)]));roll=kf(t,[(14.22,5),(16.5,-2)]);mo=moonat(cam_[0],cam_[1],kf(t,[(14.22,7),(16.5,3)]),7.,13);tlx=LT['face']
        K_=figure(q,(0,6.4,zb),0.,wind=wnd(t,.30,.16,.05),t=t);S_.update(moon=mo[0],moonr=mo[1],mk=.38,bam=.8,clear=.9,shK=0);bz=zb
        def fx(G,K):
            HEADS[:]=[K['hc']];branch(w,-.03);ends=[(3.4,3.2,9.5),(4.,1.,8.),(4.4,-.5,6.),(3.2,-2,3.),(-3.6,3.4,9.4),(-4.2,1.2,7.4),(-4.4,-1,5.2),(-3.,-2.2,2.6)];pk_=[pulse((t*2.1+i*.37)%1.,0,4) for i in range(8)]
            L=[(A(tp),A(e,float),i*1.3) for i,(tp,e) in enumerate(zip(list(K['tipsL'][:4])+list(K['tipsR'][:4]),ends))]
            for i,l in enumerate(L):wires([l],t,CR2*.45+SIL*.55,.30+.55*pk_[i],.8,.004+.022*pk_[i],.5,60,CR2)
            for i,l in enumerate(L):   # rain shaken off the plucked strings
                for j in range(5):
                    qq=random.Random(i*9+j);uu=qq.uniform(.03,.35);p=l[0]+(l[1]-l[0])*uu;fz=(t*1.4+qq.random())%1;p=p+A([.05*qq.uniform(-1,1)*fz,0,-.9*fz*fz]);(Y['drop'].add(*rig.sphere(p,.007*(1-fz*.6),np.eye(3),5,7)) if np.linalg.norm(p-CB[1])>.35 and clearface(p,.02) else None)
            bk_=[(A([-4,9,3.+i*.8]),A([4.5,7.5+i*.5,9.-i*.9]),i*2.) for i in range(6)];(wires(bk_,t,CR2*.4+SIL*.6,.25,.8,.006,.6) if t>12.42 else None);spoolglow(K,.8+.3*math.sin(t*9));rain(w,rt,1.);moonglow(mo[0],mo[1],.32);leaves(w,(0,5.2,7.),10,(2.5,1.6,2.));halos(.7)
            if t<12.42:shafts((2,8,13),(-.3,-.3,-1),4,12,.5,.03)
            for i,L_ in enumerate((K['tipsL'],K['tipsR'])):
                for j,tp in enumerate(L_[:4]):spark(tp,.03+.05*pk_[i*4+j],GLD,.6+1.2*pk_[i*4+j],j)
    elif t<19.60:   # ============================================ 6 the cage closes
        u=(t-16.50)/3.10;Rc=kf(t,[(16.50,4.6),(17.3,2.75),(18.3,1.75),(19.6,1.22)]);h_=sm(t,16.8,18.9);dk=math.sin(pi*cl((t-18.02)/.72));turn=kf(t,[(16.5,-.5),(17.3,.55),(17.9,-.45),(18.6,.15),(19.6,.30)])
        B0=P_(CR,hip=(0,.02,-.26-.22*dk),bend=.30+.42*dk,twist=-.15+.5*math.sin(t*2.6),hy=.35*math.sin(t*3.1),hp=-.12+.28*dk,face=3 if t<18.5 else 6,sw=.5,swd=(-.25,-.62,.70),HL=(.36,-.32,-.10+.10*dk),kL='claw',hr=.08*math.sin(t*4));R_=figure(B0,KC,pi+turn,wind=wnd(t,.26,-.24,.07),t=t)
        a=pi*1.02+u*2*pi*1.02;rr=kf(t,[(16.5,3.1),(18.0,2.35),(19.6,2.05)]);cam_=(cam_orbit(KC,rr,a,kf(t,[(16.5,2.35),(17.6,.55),(19.6,1.05)])),KC+A([0,0,kf(t,[(16.5,.95),(19.6,.92)])]),kf(t,[(16.5,58),(18.2,50),(19.6,46)]));roll=kf(t,[(16.5,-12),(17.6,12),(18.7,-10),(19.6,4)]);md=('cold','red',sm(t,16.7,18.3));tlx=mixlt('cold','red',sm(t,16.7,18.2));S_.update(bam=.5,clear=1.0,stage=(A([0,-2,1.0]),4.));bmp=.8+.2*math.sin(t*20)
        def fx(G,K):
            L=CG(Rc);col=SIL*(1-h_)+CRI*h_;S_['wcol']=tuple(lp((.75,.86,1.),(1.,.10,.22),h_));wires(L,t,col,(.35+.75*h_)*bmp,1.1,.012,.5*(1-h_),44,col)
            rain(w,rt,.8);splashes(w,(0,-2),2.6,26);halos(.6);mist(w,(0,-2),(4,4),6,.045,C('#c04a70') if h_>.5 else None)
            for i in range(0,len(L),2):   # friction sparks at the crossings, raindrops boiling off
                P0,Q0,ph,p=L[i];dd=nz(Q0-P0);e=p+dd*1.8*math.sin(t*2.4+ph*3)
                if h_>.15 and np.linalg.norm(e-CB[1])>.8:spark(e,.10,CR2,1.5*h_*(.5+.5*math.sin(t*31+i)),t*7+i)
                if h_>.4 and i%4==0:puff(p,(t*1.1+ph)%1*.8,0,.07,.8,(.1,0,.8),2,i+int(t*1.1+ph)*7)
            wt_=lp((.95,-1.55,1.62),(-.9,-1.75,1.36),0);xx=lp(1.7,-1.4,cl((t-17.95)/.62))   # the wire he ducks
            if 17.9<t<18.65:
                a_=A([-3.4,-2.+xx*.9,1.42+.05*xx]);b_=A([3.4,-2.0+xx*.9,1.55]);wires([(a_,b_,0.)],t,CRI,1.3,1.8,.01)
            tc=18.30;s=t-tc
            if s>0 and len(G['tail'])>5 :
                q0=rig.RZ(pi+turn)@G['tail'][-3]+KC if 0 else KC+A([.25,-.75,1.25]);p=q0+A([.7*s,-.25*s,.55*s-.9*s*s]);M_=rig.RX(s*9)@rig.RZ(s*6);Y['fst'].add([p+M_@A(v_) for v_ in((-.05,-.03,0),(.05,-.02,0),(.07,.03,0),(-.03,.035,0))],[(0,1,2,3)]);spark(q0,.34*pulse(t,tc,7),CR2,2.,.6);sparks(q0,22,tc,t,CR2,(0,0,.4),.9,(1,3.5),.5,5,5.,.008)
    elif t<20.80:   # ============================================ 7a no way out: his boots
        s=t-19.60;st_=sm(t,19.95,20.25);B0=P_(CR,FL=lp((.24,-.26,0),(.32,-.34,.0),st_)+A([0,0,.09*math.sin(pi*st_)]),FR=(-.26,.20,0),fyL=.1+.35*st_,sw=.5,face=6);R_=figure(B0,KC,pi,wind=wnd(t,.2,.2,.05),t=t)
        cam_=(KC+kf(t,[(19.6,(-1.25,2.05,.20)),(20.8,(.75,2.15,.16))]),KC+A([0,.10,.30]),kf(t,[(19.6,38),(20.8,34)]));roll=kf(t,[(19.6,-9),(20.8,8)]);md=('red',None,0);tlx=LT['red'];S_.update(bam=.4,stage=(A([0,-1.6,.6]),3.),wcol=(1.,.10,.22))
        def fx(G,K):
            q=random.Random(12);L=[]
            for i in range(16):y=.75-i*.115;cl_=kf(t,[(19.6,.30),(20.8,0)]);z=q.uniform(.05,.62)*(1+cl_);L.append((KC+A([-2.4,y+q.uniform(-.8,.8)+cl_*.5,max(.02,z+q.uniform(-.35,.35))]),KC+A([2.4,y+q.uniform(-.8,.8),max(.02,z+q.uniform(-.35,.35))]),q.uniform(0,6.28)))
            L=[l for l in L if min(np.linalg.norm(l[0]+(l[1]-l[0])*u-CB[1]) for u in np.linspace(.2,.8,9))>.8];wires(L,t,CRI,.65+.15*math.sin(t*22),.8,.010,0,50);rain(w,rt,.9);splashes(w,(0,-1.4),1.8,44,1.2,C('#ffb0c4'));splashat(KC+A([-.32,.34,0]),t,20.24,1.1,24,4);halos(.5)
            for i in range(5):puff(L[i*2][0]*.5+L[i*2][1]*.5,(t*1.3+i*.3)%1*.7,0,.05,.7,(0,0,.6),2,i+int(t*1.3+i*.3)*5)
    elif t<21.95:   # ============================================ 7b half a sword
        s=t-20.80;sm_=t>21.42;B0=P_(CR,hip=(0,.02,-.24),bend=.24,twist=.05,hy=.08,hp=-.05+.05*sm(t,21.2,21.5),sw=.5,face=6 if t<21.05 else (11 if not sm_ else 8),HL=(.30,-.30,-.30));D_=nz(A([.20,-.10,1.]));G0=rig.body(rig.KR,B0);hc=G0['hc'];gp=hc+A([-.20,-.36,-.40+.03*math.sin(t*3)]);B0=grip(B0,gp,D_,(1.,-.35,0));R_=figure(B0,KC,pi,wind=wnd(t,.22,.12,.05),t=t);W_=lambda v:rig.RZ(pi)@A(v,float)+KC;hw_=W_(hc);gw=W_(gp)
        cam_=(kf(t,[(20.80,gw+A([.22,.86,.02])),(21.30,gw+A([.14,.95,.18])),(21.95,hw_+A([.06,1.16,-.04]))]),kf(t,[(20.8,gw+A([0,0,.10])),(21.3,gw*.5+hw_*.5+A([0,0,.10])),(21.95,hw_+A([.0,0,-.03]))]),kf(t,[(20.8,32),(21.95,29)]));roll=kf(t,[(20.8,-8),(21.95,3)]);md=('red',None,0);tlx=LT['red'];S_.update(bam=.4,stage=(A([0,-1.6,.6]),3.),wcol=(1.,.10,.22),clear=1.1)
        def fx(G,K):
            HEADS[:]=[G['hc']];L=CG(1.22);L=[l for l in L if min(np.linalg.norm(l[0]+(l[1]-l[0])*u-CB[1]) for u in np.linspace(0,1,30))>.5 and not any(np.linalg.norm(np.cross(nz(l[1]-l[0]),h-l[0]))<.30 and ((l[0]+l[1])/2-CB[1])@(CB[0][:,2])>-9 and l[3][1]>-1.95 for h in(G['hc'],))];wires(L,t,CRI,.9,1.,.010,0,50);rain(w,rt,1.);halos(.5);o,x_,z_,n_=G['sw'];M=CB[0]
            for i in range(9):q=random.Random(i);fz=(t*1.5+q.random())%1;p=o+z_*(.34-.33*fz if i%2 else .02)+x_*q.uniform(-.022,.022)+M[:,2]*.012+A([0,0,-.5*fz*fz*(i%2==0)]);Y['drop'].add(*rig.sphere(p,.0065,np.eye(3),6,8))
            gl=(t*1.1)%1;spark(o+z_*.36*gl+M[:,2]*.03,.10,CR2,1.3*math.sin(pi*gl),.5);X.ribbon([o+z_*a+x_*.024+M[:,2]*.012 for a in(.02,.12,.24,.37)],.007,CR2,1.2,M[:,2]);[spark(o+z_*.345+x_*k+M[:,2]*.02,.045,WH_,1.2*abs(math.sin(t*6+k*90)),k*50) for k in(-.02,0,.02)]
            if sm_:spark(W_(hc)+M[:,2]*.16+M[:,0]*.058+M[:,1]*.0,.16*pulse(t,21.42,5),CYN,1.8,.3)
    elif t<24.95:   # ============================================ 8 the scrape
        hit=22.54;mac=t>=23.05
        fr=dict(FL=(.34,-.36,0),FR=(-.32,.28,0),hip=(0,-.02,-.30),bend=.30,hp=.05,hy=.05,HL=(-.02,-.42,-.22),eL=(1.,-.35,-.10),nL=(.05,.62,-.78),kL='fist',sw=.5)
        A0=P_(CR,HL=(.10,-.38,-.20),eL=(1.,-.2,-.2),nL=(.05,.62,-.78),kL='fist',twist=-.55,face=2,sw=.5,hp=0.);A1=P_(CR,twist=.12,face=2,**fr)
        k=kf(t,[(21.95,0),(hit-.06,.0),(hit,.35,'i'),(23.05,.55,'o')]) if not mac else kf(t,[(23.05,0),(24.95,1.,'l')])
        bd=mix(A0,A1,sm(t,21.95,22.42));g0,ga,go=gau(bd);D_=nz(A([.72,-.52,.10])) if not mac else nz(A([.70,-.60,.16]));sl=lp(.33,.13,cl(k)) if t>=hit else .33;cp=g0+ga*lp(.055,-.050,k if t>=hit else 0)
        tgt=cp+go*.012-D_*(.075+sl);pre=bd['root']+A([-.36,-.04,1.50])
        if t<hit:u=ei(t,22.30,hit,3);Dp=nz(lp((-.25,.30,.92),D_,u));bd=grip(bd,lp(pre,tgt,u)+A([0,-.22,.10])*math.sin(pi*u),Dp,-go)
        else:bd=grip(bd,tgt,D_,-go)
        bd['face']=2 if t<24.0 else 11;R_=figure(bd,KC,pi,wind=wnd(t,.25,-.25,.08),t=t);W_=lambda v:rig.RZ(pi)@A(v,float)+KC;Wd=lambda v:rig.RZ(pi)@A(v,float);C_=W_(cp);ga_w,go_w=Wd(ga),Wd(go)
        if not mac:cam_=(kf(t,[(21.95,KC+A([-1.15,1.75,1.75])),(hit,KC+A([-.55,1.55,1.40])),(23.05,C_+A([-.10,1.0,.30]),'s')]),kf(t,[(21.95,KC+A([0,0,1.12])),(hit,C_*.6+(KC+A([0,0,1.25]))*.4),(23.05,C_)]),kf(t,[(21.95,44),(hit,40),(23.05,34)]));roll=kf(t,[(21.95,-7),(hit,6),(23.05,-4)])
        else:cam_=(C_+kf(t,[(23.05,ga_w*.30+go_w*.42+A([.0,.10,.10])),(24.95,ga_w*-.26+go_w*.40+A([0,.14,.16]))]),C_+kf(t,[(23.05,ga_w*.03),(24.95,ga_w*-.02)])+go_w*.02,kf(t,[(23.05,36),(24.95,31)]));roll=kf(t,[(23.05,16),(24.95,-14)])
        spk=1. if t>=hit else 0.;fl=pulse(t,hit,3.)*.6+(.55 if t>=hit else 0);md=('red','orange',min(1,fl)*.75);tlx=mixlt('red','spark',min(1,fl+.2*spk));S_.update(bam=.4,stage=(C_+go_w*.25,2.2+3.*fl),wcol=(1.,.10,.22),clear=1.1,ks=1)
        def fx(G,K):
            M=CB[0];L=CG(1.22);L=[l for l in L if min(np.linalg.norm(l[0]+(l[1]-l[0])*u-CB[1]) for u in np.linspace(0,1,40))>(.55 if not mac else .35) and np.linalg.norm(np.cross(nz(l[1]-l[0]),C_-l[0]))>.45];wires(L,t,CRI,.8,1.,.010,0,50);rain(w,rt,.8);halos(.4)
            if t>=hit:
                dv=nz(-D_w(D_)*0+ga_w*-.55+go_w*.75+A([0,0,.2]));r1=1. if not mac else .20;HEADS[:]=[G['hc']];scrape(C_,dv,t,r1,150 if mac else 130,1.05,(1.2,6.5) if not mac else (1.,5.5),.42,.55,.0062 if not mac else .0040,3);scrape(C_,nz(ga_w*.8+go_w*.5),t+3,r1,40,.9,(1.,4.),.5,.45,.004,8)
                z=random.Random(int(t*30));fk=.8+.4*z.random();flare(C_+M[:,2]*.03,(.20 if not mac else .026)*fk,GLD,1.0);spark(C_+M[:,2]*.05,(.36 if not mac else .055)*fk,WH_,1.8,z.random());glow(C_,1.1 if not mac else .30,SPK,.5)
                if not mac:ring_scr(C_,.05+1.1*eo(t-hit,0,.4,2),.05,HOT,1.3*(1-cl((t-hit)/.4)));droplets(C_,t,hit,60,(1.,4.),(0,.6,.5),.8,(.006,.022),.8,6,6.)
                else:
                    for i in range(8):q=random.Random(i);p=C_+ga_w*q.uniform(-.10,.10)+go_w*q.uniform(.0,.05);steamcurl(p,t,.30,.016,.55,i,HOT*.5+WH_*.5,(.1,0,0),18,.5)
                    for i in range(26):q=random.Random(i+50);p=C_+M[:,0]*q.uniform(-.16,.16)+M[:,1]*q.uniform(-.26,.26)+M[:,2]*q.uniform(-.05,.18)+A([0,0,-.05*(t-23.05)*q.random()]);r_=q.uniform(.0012,.0052);(Y['drop'].add(*rig.sphere(p,r_,np.eye(3),7,9)),spark(p+M[:,2]*r_,r_*3.5,GLD,1.2,i)) if np.linalg.norm(p-C_)>.05 else None
    elif t<27.15:   # ============================================ 9 fire runs down every wire
        t0=25.0;L=CG(1.24);md=('red','orange',.25+.45*sm(t,25.0,26.4));tlx=mixlt('red','spark',.6)
        if t<26.10:
            bd=P_(CR,FL=(.36,-.38,0),FR=(-.34,.30,0),hip=(0,-.02,-.32),bend=.22,twist=.40,hp=-.10,HL=(.42,-.34,.02),kL='fist',nL=(.3,.6,-.7),sw=.5,face=2);bd=grip(bd,A([-.56,-.30,1.02]),(-.62,-.45,-.40),(-.2,-.8,.4));R_=figure(bd,KC,pi,wind=wnd(t,.20,-.42,.12),t=t)
            cam_=(kf(t,[(24.95,KC+A([.55,1.9,.85])),(25.35,KC+A([1.6,3.6,1.5]),'o'),(26.10,KC+A([2.6,5.0,2.9]))]),KC+kf(t,[(24.95,(0,0,.95)),(26.1,(0,0,1.25))]),kf(t,[(24.95,44),(26.1,54)]));roll=kf(t,[(24.95,-8),(26.1,6)]);S_.update(stage=(KC+A([0,.4,1.2]),6.),wcol=(1.,.12,.20),clear=1.0)
            def fx(G,K):
                wires(L,t,CRI,.8,1.,.02,0,60);runsparks(L,t,t0,5.2,1.25);p=KC+A([-.1,.35,1.15]);fl=pulse(t,t0,3.);flare(p,.45*fl+.05,GLD,1.1*fl);shock(p,A([0,.3,1.]),.2+4.5*eo(t-t0,0,.8,2),.16,SPK,1.2*(1-cl((t-t0)/.8)));scrape(p,(0,.4,.6),t,1.,90,fl,(2,8),.9,.6,.007,5);rain(w,rt,.8);splashes(w,(0,-2),3.,24);halos(.5);ring_(KC,t,t0,3.,.8,GLD,1.2,.08);steamfield(w,KC+A([0,-.4,.3]),(2.2,2.2,.3),8,(.10,.22),up=.8,seed=4,K=sm(t,25.2,25.8))
                embers(t,KC+A([0,0,1.4]),(2.5,2.5,1.6),26,1.)
        else:   # riding along one wire, up to Sable's hand
            u=eo(t,26.05,26.85,2);zb=branchz(w,-.03);q=perch(t,HL=(.46,-.42,.02),HR=(-.40,-.44,.02),fL=(.25,-.9,.30),fR=(-.25,-.9,.30),nL=(-.2,-.25,-.95),nR=(.2,-.25,-.95),kL='pluck',kR='pluck2',hp=-.22,hy=.05,face=0 if t<26.72 else 3,bend=.46);K_=figure(q,(0,6.4,zb),0.,wind=wnd(t,.2,.16,.05),t=t);G0=rig.body(rig.SB,q);e1=G0['L']['h']+A([0,6.4,zb])+A([.03,-.10,.06]);e2=G0['R']['h']+A([0,6.4,zb])+A([-.03,-.10,.06]);hc=G0['hc']+A([0,6.4,zb]);a0=KC+A([.5,.6,1.2])
            pt_=lp(a0,e1,kf(t,[(26.10,.18),(26.80,.93,'o'),(27.15,.955)]));cam_=(lp(pt_+A([.42,-.95,.34]),hc+A([.30,-1.45,-.05]),sm(t,26.45,26.95)),lp(e1,hc+A([0,0,-.04]),sm(t,26.45,26.95)),kf(t,[(26.1,60),(27.15,34)]));roll=kf(t,[(26.1,22),(27.15,-4)]);S_.update(stage=(pt_,4.),wcol=(1.,.14,.18),clear=1.2,shK=0);mo=moonat(cam_[0],cam_[1],8,9,11);S_.update(moon=mo[0],moonr=mo[1],mtint=(1.,.80,.72,1),mk=.3)
            def fx(G,K):
                branch(w,-.03);HEADS[:]=[K['hc']];tp=list(K['tipsL'][:4])+list(K['tipsR'][:4]);q=random.Random(4);LL=[(KC+A([(i-3.5)*.42,.8+q.uniform(-.4,.6),q.uniform(.7,2.0)]),A(p),i*1.1) for i,p in enumerate(tp)];wires(LL,t,CRI,.9,1.1,.012,0,60)
                for i,l in enumerate(LL):
                    x=cl(eo(t,26.05+.03*i,26.92+.02*i,2));a=l[0]+(l[1]-l[0])*x;b=l[0]+(l[1]-l[0])*max(0,x-.16);quads([b],[a],.004,.022,SPK,0,2.4);quads([b*.4+a*.6],[a],.003,.010,HOT,0,2.6);spark(a,.20,GLD,2.,t*9+i);scrape(a,-(l[1]-l[0]),t+i,1.,9,1.2,(1.,4.),.7,.35,.006,i+3)
                rain(w,rt,.9);moonglow(mo[0],mo[1],.28,C('#ffb090'));halos(.5);spoolglow(K,1.2);embers(t,cam_[1],(1.6,1.6,1.2),16,1.)
                if t>26.85:fl=pulse(t,26.90,4);[flare(tp[i]+CB[0][:,2]*.05,.22,GLD,1.*fl) for i in(1,5)]
    elif t<30.15:   # ============================================ 10 red, orange, white
        k1,k2,k3=sm(t,27.70,27.95),sm(t,28.52,28.82),sm(t,29.56,29.86);md=('red','orange',k2) if t<29.5 else ('orange','gold',k3);tlx=mixlt('red','orange',k2) if t<29.5 else mixlt('orange','gold',k3)
        bd=mix(P_(CR,hip=(0,0,-.34),bend=.42,twist=-.35,hp=.16,sw=.5,face=6,HL=(.40,-.28,-.28)),P_(CR,FL=(.36,-.40,0),FR=(-.36,.30,0),hip=(0,-.03,-.27),bend=.14,twist=-.30,hp=-.22,sw=.5,face=8,HL=(.42,-.26,-.36),kL='claw'),sm(t,28.3,29.0));bd=grip(bd,A([-.52,-.02,.92+.06*k3]),nz(lp((-.62,.62,-.30),(-.55,.75,.10),k3)),(-.4,-.2,-.9));R_=figure(bd,KC,pi,wind=wnd(t,.20,-.25-.25*k3,.10+.12*k3),t=t);R_['face']=6 if t<28.4 else (11 if t<29.6 else 8)
        a=pi+kf(t,[(27.15,-1.25),(30.15,.80)]);cam_=(cam_orbit(KC,kf(t,[(27.15,2.55),(30.15,2.2)]),a,kf(t,[(27.15,.32),(30.15,.40)])),KC+A([0,0,kf(t,[(27.15,.98),(30.15,1.10)])]),kf(t,[(27.15,54),(30.15,50)]));roll=kf(t,[(27.15,-8),(28.6,6),(30.15,-5)]);wc=lp((1.,.10,.16),(1.,.45,.06),k2);wc=lp(wc,(1.3,1.15,.85),k3);gc=(CRI*(1-k2)+ORG*k2)*(1-k3)+C('#ffc65a')*k3;pu=1+.8*(pulse(t,27.79,4)+pulse(t,28.62,4)+pulse(t,29.67,3.));S_.update(wcol=tuple(wc),stage=(KC+A([0,0,1.8]),lp(3.4,5.,k3)),eye=k2*.5+k3*.5,hot=.3*k2+.5*k3,bam=.5+.6*k3,gust=None,lang=.25*k3,clear=1.,warm=k3*.5)
        def fx(G,K):
            HEADS[:]=[G['hc']];L=[l for l in CG(1.26) if min(np.linalg.norm(l[0]+(l[1]-l[0])*u-CB[1]) for u in np.linspace(0,1,40))>.55];wires(L,t,gc,(.75+.35*k3)*pu,1.15+.35*k3,.008+.01*k3,0,60,gc);rain(w,rt,.8,HOT*.5+GLD*.5 if k3>.5 else None)
            for i,l in enumerate(L):   # rain boiling on the steel
                for j in range(2):
                    ph=(t*(1.2+.6*k3)+l[2]+j*.5)%1;n_=int(t*(1.2+.6*k3)+l[2]+j*.5);q=random.Random(i*31+j*7+n_);p=l[3]+nz(l[1]-l[0])*q.uniform(-1.6,1.6)
                    if np.linalg.norm(p-CB[1])>1.1 and p[2]>.2 and (i+j)%2==0:puff(p,ph*.9,0,.05+.09*k2+.05*k3,.9,(.1,0,.9),2,i*3+n_)
                    if ph<.25 and k1>.5:spark(p,.10*(1-ph*4),WH_,1.3,i)
            steamfield(w,KC+A([0,-1.4,.1]),(2.8,1.0,.2),int(4+10*k2),(.14,.38),up=1.3,seed=2,K=k2);glow(KC+A([0,-1.5,1.6]),3.8,gc,.10+.22*k3);halos(.6+.8*k3);embers(t,KC+A([0,0,1.4]),(2.4,2.4,1.6),int(12+30*k2),1.2);splashes(w,(0,-2),2.6,20,1.,gc)
            for tq in(27.79,28.62,29.67):shock(KC+A([0,0,1.1]),A([0,0,1.]),.4+4.*eo(t-tq,0,.6,2),.12,gc,1.*(1-cl((t-tq)/.6))) if t>=tq else None
    elif t<34.35:   # ============================================ 11 one cold raindrop on white-hot steel
        tc=31.72;s=t-30.15;fz=33.16<=t<33.56;br=33.58;M0=A([0,0,60.]);dist=kf(t,[(30.15,.78),(31.7,.66),(33.16,.42),(33.56,.42)]);an=kf(t,[(30.15,-.28),(33.16,.05)]);wd=nz(A([1.,.18,.20]));CT=M0+wd*0.;tt=min(t,33.16)
        # Kairo's eye waits behind the wire
        bd=P_(CR,hip=(0,0,-.2),bend=.1,twist=0.,hy=.0,hp=.02,face=11 if t<32.9 else 6,sw=.5,HR=(-.4,.1,-.4),HL=(.4,.1,-.4));G0=rig.body(rig.KR,bd);hc=rig.RZ(pi)@G0['hc'];KP_=M0+A([-.055,.66,-.015])-hc;KP_=M0+A([.050,-.80,.040])-hc
        R_=figure(bd,KP_,pi,wind=wnd(tt,.12,-.10,.05),t=tt) if t<br else figure(P_(bd,face=8),KP_+A([0,-.25*eo(t,br,34.35),0]),pi,wind=wnd(t,.1,-.5,.2),t=t)
        cam_=(M0+A([dist*math.sin(an),dist*math.cos(an),kf(t,[(30.15,.10),(33.16,.015)])]),M0+A([0,0,kf(t,[(30.15,.022),(33.16,0)])]),kf(t,[(30.15,27),(33.16,24)]));roll=kf(t,[(30.15,-9),(33.16,3)])
        if t>=33.56:cam_=(M0+A([0,0,0])+kf(t,[(33.56,(.02,.42,.015)),(33.70,(.07,.56,.05),'o'),(34.35,(-.09,.50,.075))]),M0+A([0,0,.012]),kf(t,[(33.56,24),(33.7,34),(34.35,30)]));roll=kf(t,[(33.56,3),(33.72,-14),(34.35,9)])
        S_['macro']=1;md=('gold',None,0) if not fz else ('dark',None,0);tlx=LT['gold'] if not fz else LT['dark'];S_.update(eye=1. if not fz else .3,wcol=(1.5,1.35,1.0) if not fz else (.16,.15,.17),wk=1.,shR=0,ks=1);cg=sm(t,32.45,33.16)
        def fx(G,K):
            HEADS[:]=[];M=CB[0];z=random.Random(int(t*30))
            if not fz:bokeh(M0,t,w*3.+2,16,(1.8,1.8),(.08,.26),.22,1.,5,4.2);blurwood(M0,t,w*.4+2,.0)
            if t<br:
                vb=.0012*math.sin(t*70) if not fz else 0;u=np.linspace(-1,1,60);Q=M0+wd*(u*1.1)[:,None]+A([0,0,1.])*(vb*np.cos(u*1.6))[:,None]
                Y['wire'].add(*rig.tube(Q,np.full(60,.0052),(0,0,1),10))
                if not fz:X.ribbon(Q,.019,ORG,.75+.1*math.sin(t*30),M[:,2]);X.ribbon(Q,.010,HOT,1.0,M[:,2])
                R0=.0165;zt=.0052+R0*.92;dp=lp(.165,zt,ei(t,30.15,tc,1.6)) if t<tc else zt
                if t<tc:p=M0+A([.006*math.sin(s*3),0,dp]);V_,F_=lobe(R0,A([0,0,1.]),.30,.10*math.sin(s*9));Y['drop'].add(V_+p,F_);shine(p,R0,1.);X.disc(p-A([0,0,R0*.7])+M[:,2]*R0,M[:,0]*1.3,M[:,1],R0*.8,GLD,.9*sm(t,30.8,tc),18)
                else:   # it lands, spreads, boils, and the steel starts to give
                    v=min(1,(tt-tc)/1.35);sq=1-.62*eo(tt,tc,tc+.35,2)-.28*v;V_,F_=rig.sphere(np.zeros(3),1.,np.eye(3),14,22);V_=V_*A([R0*(1+.75*(1-sq))*(1-.55*v),R0*(1-.35*v),R0*sq])*(1+.05*math.sin(t*50));(Y['drop'].add(V_+M0+A([0,0,.0052+R0*sq*.8]),F_) if v<.97 and not fz else None)
                    fl=pulse(tt,tc,3.);k_=(.6*fl+.35+.5*cg) if not fz else 1.
                    if not fz:
                        flare(M0+M[:,2]*.02,.022+.022*fl+.010*cg,GLD,1.0*k_);spark(M0+M[:,2]*.03,.055*k_+.015*z.random(),WH_,1.8*k_,.78);[steamcurl(M0+wd*x+A([0,0,.012]),tt+i,.22,.0065,.42*(1-.4*v),i,WH_*.8+GLD*.2,(.10*(i%2*2-1),0,0),20,.45) for i,x in enumerate((-.016,-.006,.004,.013))]
                        for i in range(10):q=random.Random(i);a_=(tt-tc)*q.uniform(.5,1.)*.5;p=M0+A([q.uniform(-1,1)*.10*a_*2,q.uniform(-.3,1)*.05*a_,.012+.16*a_*q.random()-.12*a_*a_]);Y['drop'].add(*rig.sphere(p,q.uniform(.0010,.0030),np.eye(3),6,8))
                    else:
                        flare(M0+M[:,2]*.02,.022,WH_,1.3);spark(M0+M[:,2]*.03,.085,WH_,2.4,.78);glow(M0,.09,HOT,.4)
                    if cg>0 or fz:   # hairline fractures, white in the steel
                        g_=1. if fz else cg
                        for i in range(9):
                            q=random.Random(i+3);x=(i-4)*.0135*g_+q.uniform(-.004,.004);p=M0+wd*x+M[:,2]*.0075+A([0,0,.0048*q.choice((-1,1))]);Lq=[p]
                            for j in range(6):p=p+(A([0,0,-1. if Lq[0][2]>M0[2] else 1.])*.0021+wd*q.uniform(-.0028,.0028));Lq.append(p)
                            X.ribbon(Lq,.0011,WH_ if fz else C('#7a2600'),(3.*max(0,1-abs(i-4)*.12) if fz else 0.),M[:,2])
                            if not fz:Y['black'].add(*rig.tube(Lq,np.full(7,.00045*g_),(0,1,0),4,False))
                        if fz:X.ribbon(M0+wd*(np.linspace(-.075,.075,20))[:,None]+M[:,2]*.007,.0045*np.sin(np.linspace(0,pi,20))**.5+1e-4,HOT,1.7*1.,M[:,2])
            else:   # it cracks like ice
                q=np.random.RandomState(3);s_=t-br;fl=pulse(t,br,5)
                for i in range(96):   # the whole wire comes apart into splinters
                    x=(i-48)*.018+q.uniform(-.01,.01);v=A([x*1.4*q.uniform(.6,1.3)+q.normal(0,.22),q.uniform(-.5,.9),q.normal(.12,.50)])*.9;a_=s_;p=M0+wd*x+v*min(a_,.10)*2.2+v*max(0,a_-.10)*.50-A([0,0,.35*a_*a_]);an_=a_*q.uniform(4,16);d_=A([math.cos(an_),math.sin(an_)*.5,math.sin(an_*1.2)]);L_=q.uniform(.008,.030)
                    if np.linalg.norm(p-CB[1])>.14:octa(p,d_,L_*3.2,L_*.42,'steelb');quads([p-nz(v)*.09],[p],.001,.004,GLD,0,1.6*max(0,1-s_));(spark(p,L_*1.8,HOT,1.7*max(0,1-s_*1.1),an_) if i%2==0 else None)
                flare(M0,.16*fl+.01,HOT,1.2*fl);ring_scr(M0,.05+1.3*eo(s_,0,.45,2),.05,HOT,1.6*(1-cl(s_/.45)));ring_scr(M0,.03+.8*eo(s_,.05,.55,2),.02,ICE,1.4*(1-cl((s_-.05)/.5)));scrape(M0,(0,.3,.5),t,1.,120,max(0,1-s_*.9),(1.,5.),1.,.5,.0045,6,3.)
                for i in range(7):puff(M0+wd*(i-3)*.12,t,br+.02*i,.030,1.1,(.12*(i-3),-.1,.35),3,i)
    elif t<35.12:   # ============================================ 12 the crack reaches Sable
        s=t-34.35;zb=branchz(w,-.05);q=perch(t,HL=lp((.36,-.46,.10),(.46,-.30,.26),sm(t,34.5,34.7)),HR=lp((-.36,-.46,.06),(-.46,-.28,.20),sm(t,34.5,34.7)),fL=(.2,-.7,.7),fR=(-.2,-.7,.7),nL=(-.1,-.7,-.7),nR=(.1,-.7,-.7),kL='claw',kR='open',hp=lp(-.18,.04,sm(t,34.45,34.65)),hy=-.10,face=6 if t<34.47 else 7,bend=lp(.46,.26,sm(t,34.45,34.7)));K_=figure(q,(0,6.4,zb),0.,wind=wnd(t,.10,.55,.15),t=t);G0=rig.body(rig.SB,q);hc=G0['hc']+A([0,6.4,zb])
        cam_=(kf(t,[(34.35,hc+A([-.55,-2.3,-.45])),(34.62,hc+A([-.12,-1.12,-.10]),'o'),(35.12,hc+A([.10,-.98,-.05]))]),hc+A([0,0,-.02]),kf(t,[(34.35,46),(34.62,30),(35.12,27)]));roll=kf(t,[(34.35,14),(34.62,-6),(35.12,-2)]);md=('gold',None,0);tlx=LT['gold'];S_.update(wcol=(1.4,1.2,.85),stage=(hc+A([0,-1.5,-.8]),3.),bam=1.2,lang=.4,shK=0,clear=1.2,warm=.5)
        def fx(G,K):
            HEADS[:]=[K['hc']];branch(w,-.05);tp=list(K['tipsL'][:4])+list(K['tipsR'][:4])
            for i,p in enumerate(tp):   # the break runs up each string and whips past his face
                e=hc+A([(i-3.5)*.62,-3.2,-2.4]);x=cl((t-34.38-.02*i)/.26);a=e+(A(p)-e)*x
                if x<1:wires([(a,A(p),i)],t,GLD,1.,1.2,.03,0,80);spark(a,.30,HOT,2.,t*20);scrape(a,(0,-.5,.4),t+i,1.,10,1.2,(1,4),.8,.35,.006,i)
                else:s_=t-34.64-.02*i;cutwires([(A(p),A(p)+nz(e-A(p))*1.1*max(.1,1-s_*1.7),i,A(p)+A([.001,0,0]))],t,34.64+.02*i,1,i,1.,None,None,.30)
            shards(hc+A([0,-.55,0]),t,34.60,60,(1.5,5.5),(0,.5,.25),.8,(.012,.045),.9,4,3.);rain(w,rt,.8,HOT*.4+GLD*.6);spark(K['tipsL'][1],.10*pulse(t,34.64,5),HOT,2.,.4);spoolglow(K,1.6*(.5+.5*math.sin(t*60)));embers(t,hc,(1.4,1.4,1.2),24,1.3);halos(1.);fl=pulse(t,34.62,7);flare(hc+A([.30,-.40,-.16]),.10*fl,HOT,1.3*fl)
    elif t<40.72:   # ============================================ 13 the spiral
        L0=35.62;pa=[(35.12,KC),(L0,KC),(36.4,KC+A([.0,.35,1.2])),(37.2,KC+A([.15,.9,2.55])),(37.9,KC+A([-.05,1.3,2.95])),(38.30,KC+A([0,1.9,3.35])),(39.20,KC+A([0,3.4,4.0])),(39.95,KC+A([0,4.9,4.5])),(40.72,A([0,5.05,5.75]))];pos=kf(t,[(a,b,'o' if i==2 else 'l') for i,(a,b) in enumerate(pa)]) if t>L0 else A(KC)
        for _ in(0,):
            if t>36.2 and t<40.6:pos=sum(kf(t+d_,[(a,b,'l') for a,b in pa]) for d_ in np.linspace(-.22,.10,9))/9
        co=lambda q:float(kf(q,[(35.12,-.55),(35.6,-.35),(38.30,4.36,'s')]))
        if t<L0:spin=float(kf(t,[(35.12,0),(35.42,-.55),(L0,.2,'i')]))
        elif t<37.2:spin=lp(.2,co(37.2)-.55+4*pi,(t-L0)/(37.2-L0))
        elif t<37.9:spin=co(t)+4*pi+lp(-.55,.40,(t-37.2)/.7)
        else:s0=co(37.9)+4*pi+.40;spin=float(kf(t,[(37.9,s0),(38.44,s0+5.2,'l'),(39.2,s0+7.7,'l'),(40.2,s0+18,'l'),(40.72,s0+24,'l')]))
        coil=P_(CR,hip=(0,0,-.40),bend=.50,twist=-.75,hp=.05,HL=(-.05,-.42,-.15),kL='fist',eL=(1,-.3,-.3),sw=.5,face=11,FL=(.32,-.30,0),FR=(-.32,.26,0));coil=P_(coil,HR=(-.36,.10,-.32),swd=(-.45,.80,-.25))
        air=P(FL=(.20,-.10,.40),FR=(-.16,.28,.16),fpL=.5,fpR=.8,hip=(0,0,-.05),bend=-.10,twist=.55,HL=(.46,.10,-.12),HR=(-.40,-.32,.18),kL='open',swd=(-.72,-.62,.25),hp=-.25,face=7,sw=.5,eR=(-1,.2,-.2));air2=P_(air,twist=.45,bend=-.05,hp=-.02,hy=-.1,HR=(-.50,-.16,-.08),HL=(.46,-.12,-.16),swd=(-.85,-.35,.40),FL=(.22,-.30,.52),FR=(-.18,.22,.22))
        dive=P(FL=(.16,.10,.18),FR=(-.18,.46,.40),fpL=.7,fpR=1.,hip=(0,0,0),bend=-.15,twist=-.50,HL=(.44,-.36,.05),HR=(-.42,.18,.30),kL='open',swd=(-.35,.55,.75),hp=-.55,face=7,sw=.5)
        bd=pk(t,[(35.12,P_(CR,sw=.5,face=11)),(35.42,coil),(L0,coil),(35.80,air,'o'),(37.0,air2),(37.5,air2),(38.3,air),(39.6,air2),(40.25,dive),(40.72,dive)]);bd['face']=11 if t<L0 else (7 if t<37.15 else (1 if t<38.0 else 7));lean_=kf(t,[(L0,0),(36.2,-.22),(38.3,-.35),(39.95,-.55),(40.72,-.75)]);M_=rig.RX(lean_)
        if t>39.95:spin=2*pi*6+kf(t,[(39.95,2.2),(40.4,6.283,'o')])
        R_=figure(bd,pos,pi+spin if t<39.95 else pi+spin,M_,wind=A([.10*math.sin(t*9),-.10,-.40]) if t>L0 else wnd(t,.2,-.2,.1),t=t);HP=pos+A([0,0,1.])
        w_=kf(t,[(L0,0),(36.1,.75,'o'),(37.2,1.),(40.72,1.)]);md=('gold',None,0);tlx=LT['gold'];S_.update(wcol=(1.35,1.15,.8),bam=1.3,lang=.6,warm=.0,eye=1.,clear=1.15,gust=((pos[0],pos[1],0),1.0*w_),shR=t<36.5)
        if t<38.30:
            a=pi+kf(t,[(35.12,-.55),(35.6,-.35),(38.30,4.36,'s')]);r_=kf(t,[(35.12,2.5),(35.62,2.8),(36.6,3.0),(37.4,2.15),(37.9,2.15),(38.3,2.8)]);cz=kf(t,[(35.12,.38),(35.62,.28),(36.4,.75),(37.25,3.7),(37.9,4.15),(38.3,4.9)]);cam_=(cam_orbit((pos[0]*.7,lp(KC[1],pos[1],.75),0),r_,a,cz),kf(t,[(35.12,KC+A([0,0,.85])),(35.7,pos+A([0,0,1.05])),(37.2,pos+A([0,0,1.22])),(38.3,pos+A([0,0,1.1]))]),kf(t,[(35.12,48),(35.62,56),(36.6,60),(37.5,46),(38.3,54)]));roll=kf(t,[(35.12,5),(36.2,-16),(37.4,12),(38.3,-10)])
        elif t<39.95:cam_=(kf(t,[(38.30,(4.6,-5.6,.55)),(39.2,(4.0,-5.0,.85)),(39.95,(3.0,-3.8,2.0))]),lp(KC+A([0,1.2,2.35]),pos+A([0,.1,.5]),sm(t,39.1,39.95)),kf(t,[(38.30,54),(39.2,46),(39.95,52)]));roll=kf(t,[(38.3,9),(39.95,-8)])
        else:cam_=(pos+kf(t,[(39.95,(1.5,-3.2,.2)),(40.72,(.75,-2.2,1.35))]),lp(pos+A([0,.6,1.]),A([0,6.2,7.3]),sm(t,40.0,40.6)),kf(t,[(39.95,58),(40.72,50)]));roll=kf(t,[(39.95,-10),(40.72,7)])
        if t>38.30:
            zb=branchz(w,-.05);gd=sm(t,40.35,40.65);q=perch(t,HL=lp((.46,-.30,.26),(-.10,-.40,.10),gd),HR=lp((-.46,-.28,.20),(.10,-.43,.02),gd),fL=(.2,-.5,.8) if gd<.5 else (-.75,-.2,.6),fR=(-.2,-.5,.8) if gd<.5 else (.75,-.2,.6),nL=(-.1,-.7,-.7),nR=(.1,-.7,-.7),kL='claw' if gd<.5 else 'fist',kR='claw' if gd<.5 else 'fist',eL=(1,-.2,-.4),eR=(-1,-.2,-.4),bend=.30,hp=-.10,face=7);K_=figure(q,(0,6.4,zb),0.,wind=(.1,.6,.2),t=t);S_['shK']=0
        def fx(G,K):
            HEADS[:]=[G['hc']]+([K['hc']] if K is not None else []);sw=G['sw'];M=CB[0];gold_=GLD;L=CG(1.30 if t<L0 else 1.30+.25*(t-L0),42);n=len(L)
            tb=lambda i:35.70+.055*i if i<30 else 38.36+.10*((i*7)%13)   # each wire has its own breaking moment: low ones first, the rest all at once
            order=sorted(range(n),key=lambda i:L[i][3][2]);alive=[];dead=[]
            for r_,i in enumerate(order):
                t_=35.72+.075*r_ if r_<20 else (38.44+.022*(r_-20) if r_<34 else 39.62)
                (alive if t<t_ else dead).append((L[i],t_))
            far=lambda l:min(np.linalg.norm(l[0]+(l[1]-l[0])*u-CB[1]) for u in np.linspace(0,1,30))>(.6 if t<35.9 or t>38.3 else 1.5)
            wires([l for l,_ in alive if far(l)],t,GLD,.75,1.4,.012,0,60,C('#ffc65a'))
            for l,t_ in dead:
                if t-t_<.95:
                    cutwires([l],t,t_,1,1,1.);a_=(t-t_)*(rt if rt<.5 else 1.);p=l[3];shards(p,t,t_,12,(1.5,5.5),nz(p-KC-A([0,0,1.])),.7,(.014,.055),.9,int(t_*37)%97,5.,rt if rt<.5 else 1.);f_=pulse(t,t_,6);(spark(p,.55*f_,HOT,2.*f_,t_*9),glow(p,.7,GLD,.5*f_)) if np.linalg.norm(p-CB[1])>.8 else None
            if t>38.3:HEADS.extend([A(G['ch']),A(G['hip'])])
            g_=kf(t,[(L0,0),(36.2,1.,'o')])
            if t>L0:
                P0=A(KC)+A([0,0,.05]);tp=pos+A([0,0,1.35])
                cv=lambda u:np.stack([np.interp(u,np.linspace(0,1,12),[ (sum(kf(max(L0,L0+(t-L0)*v+d_),[(a,b,'l') for a,b in pa])[k] for d_ in(-.15,0,.15))/3+(0 if k<2 else .55+.75*v)) if v>0 else (KC[k] if k<2 else .05) for v in np.linspace(max(0,1-(2.6 if t<38.3 else 5.6)/max(2.6 if t<38.3 else 5.6,(t-L0)*2.2)),1,12)]) for k in range(3)],1)
                vortex(P0,tp,VT(t),1.,.50,.86 if t<38.3 else 1.15,1.35 if t<38.3 else 2.1,.085 if t<38.3 else .15,96,2,9.,.9,3,g_,.9,cv);vortex(P0,tp,VT(t)*1.2+1.,.7,.80,1.22,1.0,.042,80,2,9.,.2,9,g_,.4,cv)
                sheath(sw,w,.9,.02,.33,.07);crescent(HP,M_@A([math.cos(-spin*0+t*11),math.sin(t*11),0]),M_@A([-math.sin(t*11),math.cos(t*11),.1]),1.05,-2.3,.1,.15,t,40,1,5);splashat(KC,t,L0,2.6,110,4);ring_(KC,t,L0,4.2,.9,GLD,1.6,.12);ring_(KC,t,L0+.10,2.8,.8,ICE,1.4,.08);steamfield(w,KC+A([0,0,.2]),(1.6,1.6,.2),14,(.18,.42),up=1.6,seed=7,K=sm(t,L0,36.0)*(1-.5*sm(t,39.5,40.2)))
                X.ribbon(cv(np.linspace(0,1,30)),1.2*np.sin(np.linspace(.1,pi-.1,30)),C('#ffb040'),.13,M[:,2])
            else:
                k=sm(t,35.12,L0);[X.ribbon(HP+A([0,0,-.2])+np.stack([np.cos(a_:=np.linspace(0,4.4,40)+t*9+j*2.1),np.sin(a_),a_*0+.10*(j-1)],1)*(1.7-1.0*k),.05*np.sin(np.linspace(0,pi,40)),ICE,.9*k,M[:,2]) for j in range(3)];ringrise(KC,t,k)
                sheath(sw,w,.9,.02,.33,.07)
            if 38.30<=t<39.95:
                for tq,R1 in((38.40,4.2),(39.62,6.5)):
                    if t>=tq:a_=(t-tq)*(.45 if t<39.2 else 1);shock(KC+A([0,.8,2.0]),A([.2,.3,1.]),.4+R1*eo(a_,0,.7,2),.07,HOT,1.4*(1-cl(a_/.7)));glow(KC+A([0,.8,2.4]),3.5,GLD,.45*pulse(a_,0,4));shards(KC+A([0,.8,1.8]),t,tq,170,(2.5,9.5),(0,.1,.3),1.2,(.07,.26),1.25,int(tq),4.,.45 if t<39.2 else 1.)
            if K is not None:branch(w,-.05);spoolglow(K,1.2);HEADS.append(K['hc'])
            rain(w,rt,.9,HOT*.5+GLD*.5);embers(t,HP,(3.,3.,2.4),44,1.4);halos(1.6,GLD,1.1);splashes(w,(0,-2),3.,16,1.,GLD);glow(KC+A([0,-3,2.5]),6.,C('#ff9a30'),.10)
            if t>39.95:[streak(HP+(M[:,0]*math.cos(a)+M[:,1]*math.sin(a))*1.6+M[:,2]*1.,HP+(M[:,0]*math.cos(a)+M[:,1]*math.sin(a))*2.6+M[:,2]*1.8,.02,HOT,.8) for a in np.random.RandomState(int(t*30)).uniform(0,6.28,10)]
    elif t<41.15:   # ============================================ 14 the blast lands
        hit=40.95;zb=branchz(w,-.05);s=max(0,t-hit);y=kf(t,[(40.72,4.95),(hit,5.62,'l'),(41.15,5.75)])
        bd=P(FL=(.20,-.20,.30),FR=(-.18,.46,.34),fpL=.4,fpR=1.,hip=(0,0,0),bend=kf(t,[(40.72,-.18),(hit,.35,'i')]),twist=kf(t,[(40.72,-.60),(hit,.40,'i')]),HL=(.46,.06,.05),kL='open',hp=-.30,face=7,sw=.5);u=ei(t,40.72,hit,2);bd=P_(bd,HR=lp((-.38,.16,.46),(-.02,-.50,.02),u),swd=nz(lp((-.35,.60,.70),(.55,-.80,.05),u)));R_=figure(bd,(-.05,y,5.80),pi,rig.RX(-.25),wind=(.1,-.6,.1),t=t)
        kb=eo(s,.10,.20,2);q=perch(t,HL=(-.10,-.40,.10),HR=(.10,-.43,.02),fL=(-.75,-.2,.6),fR=(.75,-.2,.6),nL=(-.1,-.7,-.7),nR=(.1,-.7,-.7),kL='fist',kR='fist',eL=(1,-.2,-.4),eR=(-1,-.2,-.4),bend=lp(.28,.60,kb),hp=lp(-.10,.10,kb),face=7);K_=figure(q,(0,6.4+1.3*kb*s*5,zb+.10*kb),0.,wind=(.1,.34,.08),t=t)
        CP_=A([0,5.98,zb+.86]);cam_=(kf(t,[(40.72,(3.1,5.55,zb+1.05)),(hit,(2.65,5.90,zb+.92)),(41.15,(2.95,6.1,zb+.85))]),CP_+A([0,.16,.06]),kf(t,[(40.72,52),(hit,44),(41.15,54)]));roll=kf(t,[(40.72,-12),(hit,8),(41.15,2)]);md=('gold',None,0);tlx=LT['hit'];S_.update(wcol=(1.4,1.2,.9),stage=(CP_,3.),bam=1.6,lang=.8,shR=0,shK=0,clear=1.4,warm=0.,eye=1.)
        def fx(G,K):
            HEADS[:]=[G['hc'],K['hc']];branch(w,-.05-.25*pulse(t,hit,3));M=CB[0];sheath(G['sw'],w,1.,.02,.33,.07);cv=lambda u:np.stack([u*0-.02,2.2+(y-1.9)*u,4.6+(6.9-4.6)*u],1);vortex(None,None,t,1.,.45,.80,1.5,.085,80,2,11.,.9,5,1.,.7,cv);crescent(CP_+A([-.02,-.55,-.02]),A([.3,1.,.1]),A([-.2,.1,1.]),.95,1.6,lp(1.5,-.55,u),.20,t,46,2,7);rain(w,rt,.7,HOT);embers(t,CP_,(2,2,1.6),30,1.3)
            if t>=hit:
                fl=pulse(t,hit,4);flare(CP_+M[:,2]*.2,.45*fl,HOT,1.3*fl);burst_(CP_,t,hit);ring_scr(CP_,.1+1.9*eo(s,0,.4,2),.06,GLD,1.5*(1-cl(s/.4)));ring_scr(CP_,.05+1.3*eo(s,0,.45,2),.025,ICE,1.5*(1-cl(s/.45)));shards(CP_,t,hit,60,(2,8),(0,-.3,.4),.9,(.02,.06),.8,6,5.);[puff(CP_+A([-.3+.45*math.cos(i),.1,.45*math.sin(i)]),t,hit,.15,.9,(3.*math.cos(i)-1.,.4,3.*math.sin(i)),2,i) for i in range(8)]
                for L_ in'LR':shards(K['spool'+L_],t,hit,18,(1,4),(0,-.4,.6),.8,(.015,.04),.7,3,6.)
    elif t<42.02:   # ============================================ 15 launched across the grove
        u=cl((t-41.15)/(41.95-41.15));im=t>=41.95;y=lp(7.2,SY-.10,u);z=lp(6.7,.60,u**.80)+.10*math.sin(pi*u);rx=kf(t,[(41.15,.35),(41.95,1.05)]);q=P(FL=(.24,-.62,.38),FR=(-.22,-.52,.62),hip=(0,.10,-.12),bend=.62,twist=.10+.1*math.sin(t*20),hp=.05,HL=(.46+.05*math.sin(t*19),-.40+.08*math.sin(t*15),.12+.12*math.sin(t*17)),HR=(-.46,-.38+.08*math.sin(t*16+1),.20+.12*math.sin(t*18+2)),fL=(.2,-1,.2),fR=(-.2,-1,.3),nL=(0,-.2,-1),nR=(0,-.2,-1),kL='open',kR='open',fpL=-.5+.2*math.sin(t*14),fpR=-.5-.2*math.sin(t*14),knL=(.4,-1,.3),knR=(-.4,-1,.3),face=7,scf=1.);q['FL']=q['FL']+A([0,0,.07*math.sin(t*15)]);q['FR']=q['FR']-A([0,0,.07*math.sin(t*15)]);K_=figure(q,(kf(t,[(41.15,-.05),(41.95,0)]),y,z-.15),lp(-.30,.55,u),rig.RY(.45*math.sin(pi*u))@rig.RX(-rx*.45),wind=(.12*math.sin(t*21),-.42+.10*math.sin(t*26),.16),t=t)
        cam_=(kf(t,[(41.15,(2.6,y+.9,z+1.2)),(41.6,(2.9,y-.9,z+.75)),(41.95,(2.5,SY-3.4,1.55)),(42.02,(2.55,SY-3.5,1.55))]),kf(t,[(41.15,(0,y-.1,z+.85)),(41.70,(0,y+.05,z+.85),'l'),(41.95,(-.1,SY-.6,1.65))]),kf(t,[(41.15,50),(41.95,54)]));roll=kf(t,[(41.15,-9),(41.95,8)]);md=('gold','inside',sm(t,41.2,41.95)*.4);tlx=LT['hit'];S_.update(stage=(A([0,y-1.5,z+1]),3.),bam=1.6,lang=.8,shK=0,clear=1.4,broken=im)
        def fx(G,K):
            HEADS[:]=[K['hc']];M=CB[0];p=K['hip'];d=nz(A([0,7.,-5.]));[quads([p-d*q_.uniform(.4,2.6)+A([q_.uniform(-.5,.5),q_.uniform(-.2,.2),q_.uniform(-.5,.5)])],[p-d*.2+A([q_.uniform(-.5,.5),0,q_.uniform(-.5,.5)])],.002,.018,HOT if i%3 else ICE,0,1.1) for i in range(18) for q_ in(random.Random(i+int(t*30)*7),)]
            for i in range(9):t_=t-.035*i;(puff(A([0,lp(7.2,SY,cl((t_-41.15)/.8)),lp(6.7,.6,cl((t_-41.15)/.8)**.80)+.9]),t,t_-.02,.12,.6,(0,-1.2,.5),2,int(t_*28.5)) if t_>41.15 else None)
            rain(w,rt,.8);halos(1.2);embers(t,p,(1.5,1.5,1.2),20,1.3)
            if im:crash(t,41.95,M)
            else:
                for i,L_ in enumerate((K['spoolL'],K['spoolR'])):sparks(L_,10,t-.1,t,GLD,(0,-1,.2),.6,(1,3),.4,i,5.)
    elif t<42.85:   # ============================================ 16 through the wall, into the pillar
        con=42.45;u=cl((t-42.02)/(con-42.02));y=lp(SY+.35,PILY-.42,u);s=t-con;q0=P(FL=(.24,-.62,.38),FR=(-.22,-.52,.62),hip=(0,.10,-.12),bend=.62,hp=.05,HL=(.46,-.42,.12),HR=(-.46,-.40,.20),kL='open',kR='open',fL=(.2,-1,.2),fR=(-.2,-1,.3),nL=(0,-.2,-1),nR=(0,-.2,-1),knL=(.4,-1,.3),knR=(-.4,-1,.3),face=7,scf=1.);q1=P_(q0,bend=-.12,hp=-.35,HL=(.50,-.20,.18),HR=(-.50,-.18,.10),hip=(0,.0,-.10),FL=(.22,-.35,.10),FR=(-.22,-.28,.22));q2=SLUMP(0.)
        q=pk(t,[(42.02,q0),(con-.03,q0),(con+.04,q1,'o'),(con+.12,q1),(42.85,q2,'s')]);z=kf(t,[(42.02,.62),(con,.72,'l'),(con+.16,.70),(42.85,.52,'i')]);yy=kf(t,[(42.02,SY+.35),(con,PILY-.36,'l'),(42.85,PILY-.40)]);K_=figure(q,(0,yy,z),0.,rig.RX(-kf(t,[(42.02,.42),(con,.05,'l'),(42.85,.0)])),wind=(.10*math.sin(t*23),-.26+.16*sm(t,con,42.8),.06),t=t);K_['face']=7 if t<con else 9 if t<42.7 else 10
        cam_=(kf(t,[(42.02,(-1.75,PILY-.55,1.05)),(con,(-1.85,PILY-1.75,1.20)),(42.85,(-1.15,PILY-2.35,1.15))]),(0,float(yy)-.05,kf(t,[(42.02,1.60),(con,1.62),(42.85,1.02)])),kf(t,[(42.02,62),(con,52),(42.85,44)]));roll=kf(t,[(42.02,12),(con,-7),(42.85,3)]);md=('inside',None,0);tlx=LT['inside'];S_.update(stage=(A([0,SY-.8,2.]),5.),broken=1,shK=0,clear=0,gz=.52)
        def fx(G,K):
            HEADS[:]=[K['hc']];crash(t,41.95,CB[0],1);[(ball_puff((0,PILY-.3,1.3),t,con,i)) for i in range(10)];chunks(t,con,(0,PILY-.25,1.7),24,(1,4.5),(0,-1,.4));halos(.6);fl=pulse(t,con,5);flare(A([0,PILY-.5,1.5]),.8*fl,HOT,1.2*fl);dustm(t,(0,PILY-1.,1.4),(2.,1.5,1.),24)
    elif t<44.55:   # ============================================ 17 sold: beaten under the cracked pillar
        s=t-42.85;q=SLUMP(s);K_=figure(q,(0,PILY-.40,.52),0.,wind=wnd(t,.05,-.05,.0),t=t);K_['face']=10 if t<43.35 else 11;G0=rig.body(rig.SB,q);hc=G0['hc']+A([0,PILY-.40,.52]);cam_=(kf(t,[(42.85,(-.95,PILY-3.0,1.35)),(44.55,(.22,PILY-1.95,1.10))]),kf(t,[(42.85,hc+A([0,0,-.30])),(44.55,hc+A([0,0,-.17]))]),kf(t,[(42.85,46),(44.55,38)]));roll=kf(t,[(42.85,-6),(44.55,2)]);md=('inside',None,0);tlx=LT['inside'];S_.update(stage=(A([0,SY-.8,2.]),5.),broken=1,shK=0,clear=0,gz=.52)
        def fx(G,K):
            HEADS[:]=[K['hc']];settled(t);halos(.6);dustm(t,(0,PILY-1.2,1.3),(1.6,1.2,1.),30)
            for i in range(5):ball_puff((0,PILY-.3,.9),t,42.45,i)
            chunks(t,42.45,(0,PILY-.25,1.7),24,(1,4.5),(0,-1,.4));tt_=(t-43.05)   # a last plank and one bent thimble come down
            zz=lambda h,t0:max(.54,h-4.9*max(0,t-t0)**2);p=A([.55,PILY-.75,zz(2.6,42.75)]);plankm(p,.5,.09,.02,(t-42.75)*3 if p[2]>.56 else .4);[spark(K['spool'+L_],.10+.08*random.Random(int(t*15)+j).random(),CR2,1.2*(random.Random(int(t*15)*3+j).random()>.45),j) for j,L_ in enumerate('LR')]
    else:   # ============================================ 18 half a sword was plenty
        KP2=A([0,-1.2,0]);up=sm(t,45.75,47.25);b0=P_(CR,FL=(.32,-.34,0),FR=(-.26,.36,.0),fpR=.5,hip=(0,.0,-.52),bend=.42,twist=-.10,side=0,hp=.12,hy=0.,HL=(.30,-.36,-.42),kL='relax',sw=.5,face=9,knL=(.3,-1,.3),knR=(-.4,-1,-.4));br_=.010*math.sin(t*2.6);b1=P(FL=(.15,-.05,0),FR=(-.24,-.20,0),fyL=.12,fyR=-.60,knR=(-.55,-1,0),hip=(.065,0,-.045+br_*.4),hroll=-.10,side=.16,bend=-.03,twist=-.30,hy=.36,hp=.02+br_,hr=-.08,HL=(.30,-.06,-.44),kL='relax',sw=.5,face=0)
        bd=mix(b0,b1,up);g0=lp((-.10,-.52,.66),(-.31,-.40,1.20),up);g0=lp(g0,(-.44,-.18,.86),sm(t,48.9,49.5)*.0);D_=nz(lp((.80,-.35,.22),(.10,-.34,.94),up));bd=grip(bd,A(g0),D_,nz(lp((.2,.5,-1.),(1.,-.2,-.3),up)))
        rf=9 if t<46.35 else (6 if t<46.9 else 0);bd['face']=talk(t,'K',rf,10,5) if t>47.4 else rf;R_=figure(bd,KP2,pi+.32,wind=wnd(t,.17,.02,-.03)*(1-.25*sm(t,46,49.5)),t=t);Mw=rig.RZ(pi+.32);W_=lambda v:Mw@A(v,float)+KP2;G0=rig.body(rig.KR,bd);hc=W_(G0['hc']);bl=W_(A(g0)+D_*(.075+.22))
        if t<47.40:cam_=(kf(t,[(44.55,bl+A([-.20,.66,-.17])),(45.70,bl+A([.10,.80,-.13])),(46.4,lp(bl,hc,.6)+A([.20,1.25,-.02])),(47.40,hc+A([.10,1.75,-.12]))]),kf(t,[(44.55,lp(bl,hc,.34)+A([0,0,-.03])),(45.70,lp(bl,hc,.40)+A([0,0,-.02])),(46.4,lp(bl,hc,.75)),(47.40,hc+A([.0,0,-.13]))]),kf(t,[(44.55,33),(45.7,37),(47.4,36)]));roll=kf(t,[(44.55,-9),(47.4,2)])
        else:cam_=(kf(t,[(47.40,hc+A([-.34,1.30,-.16])),(49.0,hc+A([-.14,1.18,-.11])),(49.7,hc+A([-.12,1.16,-.105]))]),hc+A([.0,0,-.075]),kf(t,[(47.4,33),(49.7,30.5)]));roll=kf(t,[(47.4,-5),(49.7,-1.5)])
        cool=1-sm(t,44.8,49.4)*.65;md=('gold','after',sm(t,44.0,45.9)*.92+.08) if 0 else ('after',None,0);tlx=mixlt('after','orange',.38*cool) if t<47.4 else mixlt('face','orange',.18*cool);mo=moonat(cam_[0],cam_[1],-12,11,8);S_.update(moon=mo[0],moonr=mo[1],mk=.42,stage=(bl,1.6),hot=cool,bam=.45,clear=1.1,lens=1,ks=1)
        def fx(G,K):
            HEADS[:]=[G['hc']];o,x_,z_,n_=G['sw'];M=CB[0];Q=[o+z_*a+M[:,2]*.010 for a in np.linspace(.02,.36,14)];fk=.85+.15*math.sin(t*17);X.ribbon(Q,np.linspace(.030,.055,14),ORG,.80*cool*fk,M[:,2]);X.ribbon(Q,np.linspace(.010,.022,14),GLD,.9*cool*fk,M[:,2]);glow(o+z_*.25,.42,ORG,.42*cool*fk);[spark(o+z_*(.33+.02*(k%2))+x_*k*.012+M[:,2]*.02,.035,HOT,1.2*cool,k) for k in(-2,-1,0,1,2)]
            rain(w,rt,1.);splashes(w,(0,-1.2),2.6,28);halos();moonglow(mo[0],mo[1],.36);mist(w,(0,-4),(5,4),8,.05)
            for i in range(9):   # cool drops strike the hot steel and hiss away
                T_=.42;a_=(t+i*.171)/T_;j=math.floor(a_);u=a_-j;q=random.Random(i*31+j*7);z0=q.uniform(.03,.35);p=o+z_*z0+x_*q.uniform(-.018,.018)+M[:,2]*.010
                if u<.35:e=p+A([-.05,0,.34])*(1-u/.35);V_,F_=lobe(.0085,A([0,0,1.]),.5,0.,8,10);Y['drop'].add(V_+e,F_);quads([e],[e+A([-.02,0,.09])],.003,.0005,ICE,.8,0)
                elif u<.62:spark(p+M[:,2]*.01,.07*(1-(u-.35)/.27),WH_,1.6,i);[quads([p],[p+A([math.cos(b)*.05,0,abs(math.sin(b))*.06])*((u-.35)/.27)],.001,.0035,ICE,0,1.2) for b in(.4,1.2,2.,2.8)]
            for i in range(6):z0=.04+.055*i;steamcurl(o+z_*z0+M[:,2]*.005,t+i*.7,.42,.012,.50*(.45+.55*cool),i,C('#c8d4e4'),(.22,0,0),24)
            for i in range(4):p=o+z_*(.06+.09*i);ph=(t*.9+i*.27)%1;puff(p+A([0,0,.05]),ph*1.1,0,.050,1.1,(.15,-.05,.55),2,i+int(t*.9+i*.27)*5)
            embers(t,lp(G['hc'],CB[1],.35),(1.2,1.0,.9),16,.7,up=.25)
    S_.update(R=R_,K=K_,cam=cam_,roll=roll,md=md,tl=tlx,fx=fx,fs=fs,foc=foc);return S_
D_w=lambda v:A(v,float)
VT=lambda t:float(np.interp(t,[35.,37.2,37.9,38.44,39.2,41.],[0,2.2,2.42,2.96,3.2,5.0]))
def swtrail(c,tip_,x,y,span,w,t):   # the water that hangs in the air where the blade has just been
    d=tip_-c;a1=math.atan2(d@y,d@x);R_=math.hypot(d@x,d@y);crescent(c,x,y,R_,a1+span,a1,w,t,46,1,3)
def ring_scr(c,R_,w_,col,k):   # ring that always faces the lens
    if k<=0:return
    M=CB[0];a=np.linspace(0,2*pi,49);X.ribbon(A(c,float)+(np.cos(a)[:,None]*M[:,0]+np.sin(a)[:,None]*M[:,1])*R_,w_,col,k,M[:,2])
def embers(t,c,ext,n=20,k=1.,up=1.1,s=.016):
    for i in range(n):
        q=random.Random(i*37+4);T_=q.uniform(1.,2.);a=(t*(.5+.5*min(1.,rate(t)))+q.random()*T_)/T_;u=a-math.floor(a);q=random.Random(i*37+math.floor(a)*11);p=A(c,float)+A([q.uniform(-1,1)*ext[0]+.2*math.sin(u*6+i),q.uniform(-1,1)*ext[1],(q.uniform(-1,.6))*ext[2]+up*u*T_]);d=np.linalg.norm(p-CB[1])
        if d<.4 or not clearface(p,.03):continue
        v=A([.3*math.cos(u*6+i),0,up]);quads([p-nz(v)*.06],[p],.002,.006*(.6+.3*d),SPK,0,1.5*k*math.sin(pi*u));spark(p,s*(1+.5*d)*math.sin(pi*u),GLD,1.7*k,i+u*3)
def ringrise(c,t,k):   # puddle water lifting before the launch
    for i in range(36):q=random.Random(i);a=q.uniform(0,6.28)+t*2.4*k;r_=q.uniform(.5,1.6)*(1-.35*k);p=A(c,float)+A([math.cos(a)*r_,math.sin(a)*r_,.04+q.uniform(.1,1.2)*k**1.5]);(Y['drop'].add(*rig.sphere(p,q.uniform(.008,.024)*min(1,k*3)+1e-4,np.eye(3),5,8)) if np.linalg.norm(p-CB[1])>.5 and clearface(p,.03) else None)
def plankm(p,L_,w_,th_,ang,k='plank'):
    M=rig.RZ(ang*.7)@rig.RX(ang)@rig.RY(ang*.5);v_,f_=boxg(0,0,0,L_*2,w_*2,th_*2);Y[k].add([A(p,float)+M@A(x) for x in v_],f_,fix=True)
def crash(t,t0,M,inside=0):   # wall bursting: planks, torn paper, lanterns, splinters, dust
    s=t-t0
    if s<0:return
    c=A([0,SY,1.75]);q=random.Random(21);dr=-1. if not inside else 1.;fl=pulse(t,t0,6);flare(c+A([0,-.2,0]),.7*fl,HOT,1.2*fl)
    for i in range(46):
        sd=q.choice((-1,1)) if i%3 else 1;v=A([q.gauss(0,2.6),(q.uniform(.6,5.5))*(1 if q.random()<.72 else -.6),q.uniform(-.5,3.8)]);p=c+A([q.uniform(-1.1,1.1),0,q.uniform(-1.,1.)])+v*s*(1/(1+.35*s))-A([0,0,4.6*s*s])
        gz=.56 if p[1]>SY-.6 else .06
        if p[2]<gz:p[2]=gz;an=i*.0
        else:an=s*q.uniform(5,12)+i
        if np.linalg.norm(p-CB[1])<.55 or p[1]>SY+5.5 or not clearface(p,.10):continue
        if i%4==3:M_=rig.RX(an)@rig.RZ(i);w_=q.uniform(.08,.22);Y['paper'].add([p+M_@A(x) for x in((-w_,-w_*.7,0),(w_*.9,-w_*.5,.02),(w_*.6,w_*.8,0),(-w_*.7,w_*.6,.03))],[(0,1,2,3)])
        else:plankm(p,q.uniform(.10,.42),q.uniform(.018,.04),.014,an if p[2]>gz else .0)
    for i in range(9):ball_puff(c+A([math.cos(i*.7)*.9,.2*dr,math.sin(i*.7)*.7]),t,t0,i+20,.34)
    sparks(c,40,t0,t,GLD,(0,.4*dr,.4),1.,(2,8),.7,4,6.,.012)
def ball_puff(p,t,t0,i,r=.26):
    s=t-t0
    if 0<=s<1.5:
        u=s/1.5;q=random.Random(i);a=i*2.4;o=A(p,float)+A([math.cos(a)*1.1,-.5+q.uniform(-.4,.3),abs(math.sin(a))*.8])*eo(u,0,1,3)*q.uniform(.6,1.4);R_=r*(.4+.9*eo(u,0,1,2))*(1-u**2.2)
        if R_>.01 and np.linalg.norm(o-CB[1])>R_+.6 and clearface(o,R_):ball(o,R_,'dust',id=i)
def chunks(t,t0,c,n,v,d,seed=6):
    s=t-t0
    if s<0:return
    for i,p,ve,_,z in spray(seed,n,c,min(s,1.1),d,.7,v[0],v[1],9.8):p=A(p);on=p[2]<.55;p[2]=max(.55,p[2]);(plankm(p,.03+.07*z,.018,.012,(0 if on else s*(5+z*8))+i) if clearface(p,.05) and np.linalg.norm(p-CB[1])>.4 and p[1]<PILY+2 else None)
def settled(t):   # what is left on the floor
    q=random.Random(14)
    for i in range(26):
        x,y=q.uniform(-1.9,1.9),PILY-q.uniform(.5,2.7)
        if abs(x)<.55 and y>PILY-1.5:x+=math.copysign(.6,x)
        if i%5==4:w_=q.uniform(.10,.22);a=q.uniform(0,6);M_=rig.RZ(a);Y['paper'].add([A([x,y,.545])+M_@A(v) for v in((-w_,-w_*.7,0),(w_*.9,-w_*.5,.03),(w_*.6,w_*.8,0),(-w_*.7,w_*.6,.02))],[(0,1,2,3)])
        else:M_=rig.RZ(q.uniform(0,6));v_,f_=boxg(0,0,0,q.uniform(.2,.8),q.uniform(.04,.09),.03);Y['plank'].add([A([x,y,.545])+M_@A(v) for v in v_],f_,fix=True)
def dustm(t,c,ext,n):
    for i in range(n):q=random.Random(i*5+1);p=A(c,float)+A([q.uniform(-1,1)*ext[0]+.12*math.sin(t*.8+i),q.uniform(-1,1)*ext[1],q.uniform(-1,1)*ext[2]+.10*math.sin(t*.6+i*2)]);(spark(p,.010+.010*q.random(),GLD,.7+.4*math.sin(t*3+i),i) if np.linalg.norm(p-CB[1])>.5 and clearface(p,.02) else None)
def burst_(c,t,t0):
    s=t-t0
    if 0<=s<.10:burst(A(c,float)-CB[0][:,2]*.9,1.0+4*s,int(s*30)//2+3,('black','amber','white'),0.,12)
def SLUMP(s):   # sitting against the pillar, legs loose, arms dropped, head coming up slowly
    b=.012*math.sin(s*5.5);return P(FL=(.30,-.74,.0),FR=(-.24,-.60,.0),fyL=.45,fyR=-.35,fpL=-.35,fpR=-.10,hip=(.03,.10,-.775),bend=.18+b,side=.16,twist=.10,hp=kf(s,[(0,.52),(.45,.42),(1.0,-.02),(1.7,-.08)]),hy=kf(s,[(0,.30),(1.,-.05)]),hr=.16,HL=(.36,-.10,-.50),HR=(-.32,-.20,-.52),fL=(.4,-.85,-.25),nL=(0,-.3,.95),fR=(-.3,-.9,-.2),nR=(.1,-.3,.95),kL='relax',kR='relax',eL=(.8,.5,-.2),eR=(-.8,.5,-.2),knL=(.30,-.6,1.),knR=(-.55,-.7,.9),face=10,scf=1.)
