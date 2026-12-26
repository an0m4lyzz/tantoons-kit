# building blocks for the bell-tower fight: rings, molten chain, fire strokes, glass, boulders, cracks, dust
from gfx import *
from gfx import X
import json
TALK=json.load(open(HERE+'/audio/talk.json'));P=rig.pose;mix=rig.mix
AMB_,CRM=C('#ffae1a'),C('#F43F5E')
def lp(a,b,u):return A(a,float)*(1-u)+A(b,float)*u
def cr(P_,u):   # smooth path through points, u 0..1
    P_=A(P_,float);n=len(P_)-1;x=cl(u)*n;i=min(n-1,int(x));f=x-i;p=[P_[max(0,i-1)],P_[i],P_[i+1],P_[min(n,i+2)]];return .5*((2*p[1])+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f**3)
def ribs(k,Q,w,N_,of=0.):   # flat stroke in a solid colour
    Q=np.asarray(Q,float);n=len(Q);T=np.gradient(Q,axis=0);S_=np.cross(T,np.broadcast_to(N_,T.shape));S_/=np.linalg.norm(S_,axis=1)[:,None]+1e-9;w=np.broadcast_to(w,(n,))[:,None];V_=np.stack([Q-S_*w,Q+S_*w],1).reshape(-1,3)+np.asarray(N_)*of;Y[k].add(V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)])
FIRE=('fl1','fl2','fl3');CRIM=('cr1','cr2','cr3')
def stroke(Q,w,K_=FIRE,gl=.5,head=1.,t=0.):   # thick painted energy stroke: tail first, head last
    Q=np.asarray(Q,float);n=len(Q);u=np.linspace(0,1,n);N_=CB[0][:,2];pr=(u**.8)*np.interp(u,[0,.9,1],[1,1,.55*head]);wv=1+.22*np.sin(u*17-t*40)+.12*np.sin(u*31+t*23);ribs(K_[0],Q,w*pr*wv+1e-4,N_,0.);m=int(n*.25);ribs(K_[1],Q[m:],(w*.62*pr*wv)[m:]+1e-4,N_,.012);m=int(n*.45);ribs(K_[2],Q[m:],(w*.27*pr)[m:]+1e-4,N_,.024)
    if gl:X.ribbon(Q,w*2.6*pr+1e-4,ORG if K_ is FIRE else CRM,gl,N_)
def cres(c,x,y,R_,a0,a1,w,K_=FIRE,t=0.,gl=.5,n=34):
    c=A(c,float);x=nz(x);y=nz(A(y,float)-x*(A(y,float)@x));a=np.linspace(a0,a1,n);stroke(c+(np.cos(a)[:,None]*x+np.sin(a)[:,None]*y)*R_,w,K_,gl,1.,t)
def flecks(c,t,t0,n=24,v=(2,7),d=(0,0,1),sp=.8,life=.6,seed=1,g=6.,s=(.012,.045),K_=('fl2','fl1','fl3'),rate=1.,near=.35):   # solid bright sparks, readable on white stone
    a=(t-t0)*rate
    if not 0<=a<life:return
    for i,p,ve,_,z in spray(seed,n,c,a,d,sp,v[0],v[1],g):
        r_=(s[0]+(s[1]-s[0])*z)*(1-(a/life)**2)
        if r_<.002 or np.linalg.norm(p-CB[1])<near+r_ or not clearface(p,r_):continue
        L_=r_*(2.2+.55*np.linalg.norm(ve)*min(1,rate));octa(p,ve,L_*2,r_*.55,K_[i%3])
        if i%3==0:quads([p-nz(ve)*L_*2],[p],.004,r_*1.4,GLD if K_[0][0]=='f' else CR2,0,1.1)
def embers(t,c,ext,n=20,s=.016,up=1.1,seed=0,K_=('fl2','fl1'),clock_=None):   # rising copper embers
    w=t if clock_ is None else clock_
    for i in range(n):
        q=random.Random(i*37+4+seed);T_=q.uniform(1.,2.);a=(w+q.random()*T_)/T_;u=a-math.floor(a);q=random.Random(i*37+math.floor(a)*11+seed);p=A(c,float)+A([q.uniform(-1,1)*ext[0]+.2*math.sin(u*6+i),q.uniform(-1,1)*ext[1],(q.uniform(-1,.6))*ext[2]+up*u*T_]);d=np.linalg.norm(p-CB[1])
        if d<.5 or not clearface(p,.03):continue
        r_=s*q.uniform(.5,1.3)*math.sin(pi*u)*(.6+.22*d);octa(p,A([.4*math.cos(u*6+i),.2,up]),r_*3.2,r_*.55,K_[i%2]);(glow(p,r_*5,ORG if K_[0][0]=='f' else CRM,.5) if i%3==0 else None)
def dustm(t,c,ext,n,seed=0,s=.010):   # sunlit motes
    M=CB[0]
    for i in range(n):
        q=random.Random(i*5+1+seed*99);p=A(c,float)+A([q.uniform(-1,1)*ext[0]+.18*math.sin(t*.8+i),q.uniform(-1,1)*ext[1],q.uniform(-1,1)*ext[2]+.15*math.sin(t*.6+i*2)]);d=np.linalg.norm(p-CB[1])
        if d>.5 and clearface(p,.02):a=.5+.5*math.sin(t*3+i*1.7);X.disc(p,M[:,0],M[:,1],s*(1.2+.5*d)*(.6+.8*q.random()),HOT,.9*a,8)
def lines(c,d,t,n=26,ext=(2.,2.),L_=(.6,2.2),w=.010,k='wh',seed=0,z=(1.2,6.)):   # speed streaks parallel to d, around the line of sight
    d=nz(d);M=CB[0];q=random.Random(int(t*30)*7+seed)
    for i in range(n):
        dz=q.uniform(*z);hw=math.tan(cd.angle/2)*dz*1.1;p=CB[1]-M[:,2]*dz+M[:,0]*q.uniform(-1,1)*hw*.62+M[:,1]*q.uniform(-1,1)*hw;l=q.uniform(*L_)
        if not clearface(p,.20) or any(np.linalg.norm(np.cross(p-h,d))<.42 for h in HEADS):continue
        Q=np.stack([p-d*l*.5,p,p+d*l*.5]);ribs(k,Q,A([1e-4,w*dz*.16*q.uniform(.5,1.3),1e-4]),M[:,2])
def shock3(c,n,R_,w,K_,k=1.,nn=56,jag=.05,t=0.):   # solid shockwave ring
    if k<=.02:return
    n=nz(A(n,float));s=nz(np.cross(n,A([.12,.9,.3])));u=np.cross(n,s);a=np.linspace(0,2*pi,nn);r_=R_*(1+jag*np.sin(a*9+t*20)*.5+jag*np.sin(a*17-t*31)*.4);D_=np.cos(a)[:,None]*s+np.sin(a)[:,None]*u;Q=A(c,float)+D_*r_[:,None];up=n if abs(n@CB[0][:,2])>.35 else CB[0][:,2]
    ribs(K_[0],Q,w*k,up,0.);ribs(K_[1],Q+D_*w*.25*k,w*.55*k,up,.01);ribs(K_[2],Q+D_*w*.55*k,w*.20*k,up,.02)
def ring_scr(c,R_,w_,col,k):
    if k<=0:return
    M=CB[0];a=np.linspace(0,2*pi,49);X.ribbon(A(c,float)+(np.cos(a)[:,None]*M[:,0]+np.sin(a)[:,None]*M[:,1])*R_,w_,col,k,M[:,2])
# ---- gravity rings
def oring(c,M,R_=.17,r_=.036,cr_=1.,jx=0,k=1.,t=0.,crack=0.):
    d_=np.linalg.norm(c-CB[1]);k*=cl((d_-1.25)/.6)
    for h_ in HEADS:   # a halo never hangs in front of a face or a back that fills the frame
        hv=h_-CB[1];hl=np.linalg.norm(hv);e_=c-CB[1]
        if d_<hl-.12:s_=min(np.linalg.norm(np.cross(e_/d_,nz(hv+A([0,0,z_])))) for z_ in(0,-.35,-.7));k*=cl((s_-.16-.10/hl)/.12)
    if k<=.02:return
    a,b=('ringj','rcorej') if jx else ('ring','rcore');R1=R_*k;w=random.Random(int(t*30)*3+int(c[0]*99)).random()
    if crack<=0:Y[a].add(*rig.ring(c,R1,r_*k,M,30,10));Y[b].add(*rig.ring(c,R1-r_*.72*k,r_*.52*k,M,30,6))
    else:   # breaks into arcs that drift apart
        for i in range(6):
            a0=2*pi*i/6+.1;o=M@A([math.cos(a0+.45),math.sin(a0+.45),.5*math.sin(i*2.3)])*crack*.35;Mm=M@rig.RX(crack*1.6*math.sin(i*1.9))@rig.RY(crack*1.4*math.cos(i*2.7));Y[a].add(*rig.ring(c+o,R1,r_*k*(1-crack*.75),Mm,7,8,.86,a0));Y[b].add(*rig.ring(c+o,R1-r_*.72*k,r_*.55*k*(1-crack*.6),Mm,7,6,.86,a0))
    col=ORG if jx else CRM;a_=np.linspace(0,2*pi,31);Q=c+(np.cos(a_)[:,None]*M[:,0]+np.sin(a_)[:,None]*M[:,1])*(R1+r_*1.5);X.ribbon(Q,r_*2.6*cr_,col,.75*cr_*k,CB[0][:,2]);glow(c,R1*2.3,col,.34*cr_*k)
def ringpos(G,i,t,n=6,rad=(.86,.74),back=.40,sp=.55,up=-.16):
    a=2*pi*i/n+t*sp+.3;c=G['ch']+G['CM']@A([math.cos(a)*rad[0],back+.06*math.sin(t*1.7+i),up+math.sin(a)*rad[1]]);z=nz(G['CM']@A([math.cos(a)*.55,-1.,math.sin(a)*.45+.25*math.sin(t*1.3+i*2)]));x=nz(np.cross(A([.1,.2,.97]),z));return c,np.stack([x,np.cross(z,x),z],1)
def rings(G,t,ids=range(6),n=6,blaze=1.,jx=0,k=1.,crack=None,**kw):
    for i in ids:c,M=ringpos(G,i,t,n,**kw);oring(c,M,.17 if not jx else .155,.036,blaze*(.85+.15*math.sin(t*13+i)),jx,k,t,0. if crack is None else crack.get(i,0.))
# ---- the molten chain
def links(k,Q,s=1.,ro=0.,L_=.150,w_=.078,r_=.021):   # chain links along the polyline Q
    Q=np.asarray(Q,float);d=np.linalg.norm(np.diff(Q,axis=0),axis=1);S_=np.concatenate([[0],np.cumsum(d)]);st=L_*s*.76;n=max(1,int(S_[-1]/st));a=np.linspace(0,2*pi,11)[:-1];V=[];F=[];m=6
    for i in range(n):
        x=(i+.5)*S_[-1]/n;c=A([np.interp(x,S_,Q[:,j]) for j in range(3)]);c2=A([np.interp(min(S_[-1],x+.02),S_,Q[:,j]) for j in range(3)]);c1=A([np.interp(max(0,x-.02),S_,Q[:,j]) for j in range(3)]);D_=nz(c2-c1);u=nz(np.cross(D_,A([.23,.31,.92])));v=np.cross(D_,u);an=ro+(i%2)*pi/2;X_=u*math.cos(an)+v*math.sin(an);N_=np.cross(D_,X_);ct=np.cos(a);sn=np.sin(a);sq=np.sign(sn)*np.abs(sn)**.75;C_=c+D_*(sq*L_*.5*s)[:,None]+X_*(ct*w_*.5*s*1.12)[:,None];O_=D_*(sn*.9)[:,None]+X_*ct[:,None];O_/=np.linalg.norm(O_,axis=1)[:,None];b=np.linspace(0,2*pi,m,endpoint=False);W_=(C_[:,None]+(O_[:,None]*np.cos(b)[None,:,None]+N_[None,None]*np.sin(b)[None,:,None])*r_*s).reshape(-1,3);b0=len(V)*10*m;V.append(W_);F+=[(b0+p*m+q,b0+p*m+(q+1)%m,b0+((p+1)%10)*m+(q+1)%m,b0+((p+1)%10)*m+q) for p in range(10) for q in range(m)]
    Y[k].add(np.concatenate(V),F)
def molten(a,b,t,k=1.,sag=.15,amp=.03,s=1.,heat=1.,grow=1.,n=44,side=(0,0,0),flow=1.,spk=6):   # sternum to sternum
    a=A(a,float);b=A(b,float);u=np.linspace(0,grow,n);sd=nz(np.cross(b-a,A([.1,.2,.97])));Q=a+(b-a)*u[:,None]-A([0,0,1.])*(4*sag*u*(1-u))[:,None]+A(side,float)*(4*u*(1-u))[:,None]+(sd*amp)*(np.sin(pi*u)*(.55*np.sin(t*31-u*5.3)+.30*np.sin(t*47-u*9.1+1)+.25*np.sin(t*19+u*3.1)))[:,None]+A([0,0,amp])*(np.sin(pi*u)*(.55*np.sin(t*37-u*4.7+2)+.30*np.sin(t*53-u*8.3)+.25*np.sin(t*23+u*2.7)))[:,None];links('chain',Q,s,.5);M=CB[0];X.ribbon(Q,.12*s,ORG,.65*k*heat,M[:,2]);X.ribbon(Q,.07*s,GLD,.9*k*heat,M[:,2])
    if flow:   # white-hot pulses running along
        for j in range(4):
            x=(t*1.6+j/4)%1
            if x<grow:p=A([np.interp(x*(1),u,Q[:,i]) for i in range(3)]);spark(p,.10*s+.05*heat,HOT,1.5*k,t*7+j);octa(p,A([0,0,1.]),.09*s,.030*s,'chain2')
    q=random.Random(int(t*30)*13)
    for i in range(int(spk*heat)):
        j=q.randrange(2,n-2);p=Q[j];v=nz(A([q.gauss(0,1),q.gauss(0,1),q.gauss(.4,1)]))*q.uniform(.08,.30)
        if np.linalg.norm(p-CB[1])>.5 and clearface(p+v,.04):octa(p+v,v,.06+.05*q.random(),.007,'fl3' if i%2 else 'fl2');quads([p],[p+v],.004,.010,GLD,.2,1.4)
    return Q
def filament(Q,w=.006,k=1.,col=None,body='fl2'):   # thin copper line
    col=ORG if col is None else col;Q=np.asarray(Q,float);N_=CB[0][:,2];d=np.linalg.norm(Q-CB[1],axis=1);ww=np.maximum(w,.0012*d);ribs(body,Q,ww,N_);X.ribbon(Q,ww*7,col,.6*k,N_)
def tetherings(G,t,k=1.,col='fl2',z=(-.10,-.24,-.38),jit=0.,sz=1.):   # geometric lock snapping round the chest
    c0=G['ch'];M=G['CM'];N_=CB[0][:,2]
    for i,zz in enumerate(z):
        R_=(.30+.035*i+1.9*(1-k)*(1+.4*i))*sz;n=(6,8,6)[i%3];a=np.linspace(0,2*pi,n+1)+t*(2.6 if i%2 else -2.2)*(1-k)+i*.4;Q=c0+(np.cos(a)[:,None]*M[:,0]*R_+np.sin(a)[:,None]*M[:,1]*R_*.82)+M[:,2]*zz;Qd=np.concatenate([np.linspace(Q[j],Q[j+1],5)[:-1] for j in range(n)]+[Q[-1:]]);Y[col].add(*rig.tube(Qd,np.full(len(Qd),.0125),tuple(M[:,2]),6,False));X.ribbon(Qd,.075,ORG,.9,N_)
        for j in range(n):octa(Q[j],M[:,2],.11,.028,'fl3');(spark(Q[j],.09,HOT,1.1,t*5+j) if j%2==0 else None)
# ---- glass, stone, dust
def glassy(items,w):   # items: dict(p,v,s,ax,sp,poly,k,g); w: seconds of world time since the break
    for d in items:
        p=d['p']+d['v']*w/(1+.10*max(0,w))-A([0,0,.5*d['g']*w*w]);r_=d['s']
        if np.linalg.norm(p-CB[1])<.16+r_*.4 or not clearface(p,r_*.75):continue
        a=d['a']+d['sp']*w;x=d['ax'];K_=A([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]]);M=np.eye(3)+math.sin(a)*K_+(1-math.cos(a))*K_@K_;V=p+(d['poly']*r_)@M.T;n=len(V);N_=M[:,2]*.012*min(1,r_*4);Y[d['k']].add(np.concatenate([V+N_,V-N_]),[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)])
        g_=abs(M[:,2]@nz(CB[1]-p+A([-.4,-.4,.8])))   # a glint when the pane faces the light
        if g_>.93:Q=V[:2]*.65+V[2:4]*.35 if n>3 else V[:2];X.ribbon(np.linspace(Q[0],Q[1],5),r_*.30,WH_,2.2*(g_-.93)/.07,CB[0][:,2],(.3,.3));spark(V[0],r_*1.1,WH_,1.6*(g_-.93)/.07,.4)
def shatter(c,n,R_,v,seed=1,s=(.08,.5),d=(0,-1,0),sp=.6,g=1.2,spin=2.6,nrm=(0,1,0)):
    q=random.Random(seed);L=[];nrm=nz(nrm);x=nz(np.cross(nrm,A([.01,.02,1.])));y=np.cross(nrm,x)
    for i in range(n):
        a=q.uniform(0,6.28);r_=R_*math.sqrt(q.random());o=x*math.cos(a)*r_+y*math.sin(a)*r_;m=q.choice((3,4,4,5));an=sorted(q.uniform(0,6.28) for _ in range(m));an=[2*pi*j/m+q.uniform(-.45,.45) for j in range(m)];po=A([(math.cos(b)*q.uniform(.55,1.1),math.sin(b)*q.uniform(.4,1.),0.) for b in an]);ve=nz(A(d,float)+o/(R_+1e-6)*sp+A([q.gauss(0,.25),q.gauss(0,.25),q.gauss(0,.25)]))*q.uniform(*v);L.append(dict(p=A(c,float)+o,v=ve,s=q.uniform(*s)*(1. if q.random()<.8 else 1.5),ax=nz(A([q.gauss(0,1),q.gauss(0,1),q.gauss(0,1)])),a=q.uniform(0,6),sp=q.uniform(.5,1.6)*spin*q.choice((-1,1)),poly=po,k=('gr','ga','gb')[i%3],g=g))
    return L
def stones(c,t,t0,n,v,d,seed=6,s=(.04,.18),sp=.7,g=9.8,life=3.,floor=None,rate=1.,k='boul',near=.6,spin=6.):
    a=(t-t0)*rate
    if not 0<=a<life:return
    Ps=[];Ss=[];An=[]
    for i,p,ve,_,z in spray(seed,n,c,a,d,sp,v[0],v[1],g):
        r_=s[0]+(s[1]-s[0])*z**1.7;ag=a*spin*(.4+z)
        if floor is not None and p[2]<floor+r_*.35:p[2]=floor+r_*.35;ag=.6*z
        if np.linalg.norm(p-CB[1])<near+r_ or not clearface(p,r_*1.2):continue
        Ps.append(p);Ss.append(r_);An.append((ag+i,ag*.7+i*2,ag*.4+i))
    if Ps:
        Ps,Ss,An=A(Ps),A(Ss),A(An);h=np.arange(len(Ps))%3>0;(chips(Ps[h],Ss[h],An[h],k) if h.any() else None);(chips(Ps[~h],Ss[~h],An[~h],'boul2') if (~h).any() else None)
def ball_puff(p,t,t0,i,r=.26,life=1.5,sp=1.1,v=(0,0,0),k='dust',near=.6):
    s=t-t0
    if 0<=s<life:
        u=s/life;q=random.Random(i);a=i*2.4;o=A(p,float)+A([math.cos(a)*sp,math.sin(a)*sp*.8,abs(math.sin(a*1.7))*sp*.7])*eo(u,0,1,3)*q.uniform(.6,1.4)+A(v,float)*s;R_=r*q.uniform(.7,1.2)*(.4+.9*eo(u,0,1,2))*(1-u**2.2)
        if R_>.01 and np.linalg.norm(o-CB[1])>R_*1.05+near and clearface(o,R_):ball(o,R_,k,id=i)
def dustcloud(p,t,t0,n=10,r=.3,life=1.5,sp=1.1,v=(0,0,0),seed=0,near=.6):[ball_puff(p,t,t0,i+seed,r,life,sp,v,'dust',near) for i in range(n)]
def cracks(c,R_,k,seed=1,n=17,w=.045,z=.010,br=3):   # spiderweb in the marble, k: 0..1 growth
    if k<=.01:return
    q=random.Random(seed);V=[];F=[]
    def seg(a,b,wa,wb):
        d=b-a;l=math.hypot(*d);s_=A([-d[1],d[0]])/(l+1e-9);j=len(V);V.extend([(*(a-s_*wa),z),(*(a+s_*wa),z),(*(b+s_*wb),z),(*(b-s_*wb),z)]);F.append((j,j+3,j+2,j+1))
    c=A(c,float)[:2];rays=[]
    for i in range(n):
        a=2*pi*i/n+q.uniform(-.12,.12);L_=R_*q.uniform(.65,1.05);p=c.copy();pts=[p];m=9
        for j in range(m):a2=a+q.uniform(-.42,.42);p=p+A([math.cos(a2),math.sin(a2)])*L_/m;pts.append(p)
        rays.append(pts)
        for j in range(m):
            f0=j/m
            if f0<k:e=min(1,(k-f0)*m);seg(pts[j],pts[j]+(pts[j+1]-pts[j])*e,w*(1-f0*.8),w*(1-(j+1)/m*.8)*(1 if e>=1 else .3))
        for _ in range(br):
            j=q.randrange(2,m);b=a+q.choice((-1,1))*q.uniform(.5,1.1);p1=pts[j]+A([math.cos(b),math.sin(b)])*L_*q.uniform(.08,.2)
            if j/m+.1<k:seg(pts[j],p1,w*.5,.002)
    for r_ in(2,4,6):   # rings joining the rays
        if r_/9+.15<k:
            for i in range(n):
                if q.random()<.75:a_,b_=rays[i][r_],rays[(i+1)%n][r_];m_=(a_+b_)/2+(((a_+b_)/2)-c)*q.uniform(-.08,.10);seg(a_,m_,w*.35,w*.45);seg(m_,b_,w*.45,w*.35)
    Y['crk'].add(A(V),F)
def slabs(c,k,R_=2.2,n=22,seed=3,z=0.):   # tiles tilted round the crater
    if k<=0:return
    q=random.Random(seed);c=A(c,float)
    for i in range(n):
        a=2*pi*i/n+q.uniform(-.1,.1);r_=R_*q.uniform(.45,1.05);o=c+A([math.cos(a)*r_,math.sin(a)*r_,z]);M=rig.RZ(a)@rig.RY(-q.uniform(.12,.45)*k);v_,f_=boxg(0,0,0,q.uniform(.35,.6),q.uniform(.35,.7),.12);Y['boul' if i%3 else 'boul2'].add([o+M@A(x)+A([0,0,(.02+.12*q.random())*k]) for x in v_],f_,fix=True)
def aura(G,t,K_='aurj',k=1.,n=13,h=1.0,seed=0):   # flame-shaped power round the body
    if k<=.03:return
    N_=CB[0][:,2];R3=CB[0][:,0]
    for i in range(n):
        q=random.Random(i*7+seed);T_=q.uniform(.28,.5);a=(t+q.random()*T_)/T_;j=math.floor(a);u=a-j;q=random.Random(i*7+j*131+seed);x=q.uniform(-1,1);zz=q.uniform(-.55,.55);b=G['hip']+(G['ch']-G['hip'])*(.5+zz)+R3*x*.34-N_*.22;L_=h*q.uniform(.4,.9)*k*(1-abs(x)*.45);s=np.linspace(0,1,9);Q=b+A([0,0,1.])*(s*L_+u*.35)[:,None]+R3*(x*.10*s+.055*np.sin(s*5+t*19+i))[:,None];w_=.115*k*np.sin(pi*np.clip(s*.92+.08,0,1))**.8*(1-s*.55)*math.sin(pi*u)**.6;ribs(K_,Q,w_+1e-4,N_)
    glow(G['ch']-N_*.2,1.15*k,ORG if K_=='aurj' else CRM,.42*k)
def boulders(t,c,k=1.,n=24,fall=None,R_=(1.7,3.2),fz=0.,seed=9,sp=.45,sz=(.13,.40)):   # stone moons
    q=random.Random(seed);Ps=[];Ss=[];An=[]
    for i in range(n):
        a=2*pi*i/n*2.618+t*sp*(1 if i%2 else .7);r_=q.uniform(*R_);h=q.uniform(-.3,2.7);s_=q.uniform(*sz);lift=eo(k,i/n*.35,i/n*.35+.65,2);p=A(c,float)+A([math.cos(a)*r_*.72,math.sin(a)*r_*1.25,0])+A([0,0,(h+.08*math.sin(t*2+i))*lift-(1-lift)*.9]);ag=t*q.uniform(.4,1.1)
        if fall is not None and t>fall:f=t-fall-i*.008;f=max(0,f);p[2]-=4.9*f*f*1.25;p[0]+=.3*f*math.cos(a);ag+=f*3
        if np.linalg.norm(p-CB[1])<1.5+s_ or s_/np.linalg.norm(p-CB[1])>.085 or not clearface(p,s_*1.3):continue
        Ps.append(p);Ss.append(s_);An.append((ag+i,ag*.7+i,ag*.5+2*i))
    if Ps:Ps,Ss,An=A(Ps),A(Ss),A(An);h=np.arange(len(Ps))%3>0;chips(Ps[h],Ss[h],An[h],'boul');chips(Ps[~h],Ss[~h],An[~h],'boul2')
def sunbeams(k=1.,o=(-2,-3,13),d=(.36,.34,-1.),n=6,w=.55,L=16,seed=2):
    q=random.Random(seed);d=nz(d);N_=CB[0][:,2]
    for i in range(n):a=A(o,float)+A([q.uniform(-4,4),q.uniform(-3,3),0]);Q=np.linspace(a,a+d*L,8);X.ribbon(Q,w*q.uniform(.6,1.5),C('#ffdf9a'),.10*k*q.uniform(.5,1.2),N_,(.15,.45))
def sunflare(pos,r=30,k=1.):glow(pos,r,C('#fff2c0'),1.1*k);glow(pos,r*2.6,C('#ffd98a'),.35*k)
def cloudwisps(t,c,d,n=6,ext=3.,sp=6.,r=(.25,.7),seed=0,near=1.3):   # wind-torn cloud passing the lens
    d=nz(d);s=nz(np.cross(d,A([.1,.1,1.])));u_=np.cross(s,d)
    for i in range(n):
        q=random.Random(seed*51+i);a=(q.random()+t*sp/(ext*4))%1;p=A(c,float)+d*((a-.5)*ext*4)+s*q.uniform(-1,1)*ext+u_*q.uniform(-1,1)*ext;R_=q.uniform(*r)*math.sin(pi*a)
        if R_>.03 and np.linalg.norm(p-CB[1])>R_+near and clearface(p,R_*1.3):ball(p,R_,'cloudw',id=i)
def fistsun(p,k,t,R_=.12):   # the gauntlet swells into a small white-gold sun
    if k<=.02:return
    M=CB[0];p=A(p,float);r_=R_*k*(1+.05*math.sin(t*61));Y['sun'].add(*rig.sphere(p,(r_,)*3,np.eye(3),14,20));glow(p,r_*5.5,GLD,1.2*k);glow(p,r_*10,ORG,.55*k);X.star(p+M[:,2]*r_,M[:,0],M[:,1],r_*7.5,HOT,1.7*k,t*2.2,4,.05);X.star(p+M[:,2]*r_,M[:,0],M[:,1],r_*4.5,WH_,1.5*k,-t*3.1+.4,4,.07)
    for i in range(3):a=np.linspace(0,2*pi,41);ph=t*(5+i)+i*2;ax=nz(A([math.sin(ph),math.cos(ph*.7),math.sin(ph*1.3)]));s=nz(np.cross(ax,A([.3,.1,.9])));u=np.cross(ax,s);X.ribbon(p+(np.cos(a)[:,None]*s+np.sin(a)[:,None]*u)*r_*(1.5+.35*i),.018*k,GLD,1.5,M[:,2])
def burst_(c,t,t0,s=1.,K_=('black','amber','white'),d=.10):
    a=t-t0
    if 0<=a<d:burst(A(c,float)+CB[0][:,2]*.05,s*(1.+4*a),int(a*30)//2+3,K_,0.,12)

def lockring(G,t,k=1.):   # the golden ring on his breastbone that holds the chain
    if k<=.02:return
    CM=G['CM'];c=G['ch']+CM@A([0,-.128,-.085]);n=nz(CM@A([0,-1.,.12]));x=nz(CM@A([1.,0,0]));M=np.stack([x,np.cross(n,x),n],1);w=1+.05*math.sin(t*23)
    Y['chain'].add(*rig.ring(c+n*.006,.056*k*w,.0125*k,M,30,8));Y['chain2'].add(*rig.ring(c+n*.012,.036*k*w,.0060*k,M,24,6))
    for i in range(4):a=i*pi/2+pi/4;octa(c+n*.010+(M[:,0]*math.cos(a)+M[:,1]*math.sin(a))*.070*k,M[:,0]*math.cos(a)+M[:,1]*math.sin(a),.030*k,.010*k,'fl3')
    glow(c+n*.05,.30*k,GLD,.75*k)
def rings3(G,t,jx=0,k=1.,blaze=1.5,back=.44,h=.56,side=.0):   # exactly three, in an arc behind the back, turned so they read as rings
    for i,a in enumerate((.95,.0,-.95)):
        c=G['ch']+G['CM']@A([side+.05*math.sin(t*1.7+i*2),back+.16*math.cos(a)+.03*math.sin(t*1.3+i),-.02+h*math.sin(a)*1.15+.03*math.sin(t*2.1+i)]);n=nz(nz(CB[1]-c)*.75+G['CM']@A([0,-.55,0]));x=nz(np.cross(A([.1,.2,.97]),n));oring(c,np.stack([x,np.cross(n,x),n],1),.165,.036,blaze*(.9+.1*math.sin(t*13+i)),jx,k,t)
def shardsparks(p,t,t0,n,v,d,seed=0,life=1.2,sp=.8,s=(.010,.034),K_=('fl1','fl2','fl3'),g=3.):flecks(p,t,t0,n,v,d,sp,life,seed,g,s,K_)
def emberfall(c,t,ext,n=40,s=.022,seed=0,up=.9,wind=(.5,.1)):   # sharp amber sparks and thin ash streaks drifting on the wind
    N_=CB[0][:,2];ext=A(ext,float);c=A(c,float)
    for i in range(n):
        q=random.Random(seed*97+i);T_=q.uniform(1.6,3.4);a=t/T_+q.random();j=math.floor(a);u=a-j;q=random.Random(seed*97+i*13+j*7);p=c+A([q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1)])*ext+A([wind[0]*(u-.5)*T_,wind[1]*(u-.5)*T_,up*(u-.5)*T_*.8])+A([.05*math.sin(t*5+i),0,.04*math.sin(t*7+i*2)]);k=math.sin(pi*u)
        if k<.05 or np.linalg.norm(p-CB[1])<.55 or not clearface(p,.06):continue
        dv=nz(A([wind[0]+.25*math.sin(t*5+i),wind[1],up*.8+.3*math.cos(t*6+i*2)]))
        if i%3==2:octa(p,nz(dv+A([.4*math.sin(i),0,-.3])),s*4.2*k*q.uniform(.7,1.4),s*.16,'ash')   # ash
        else:octa(p,dv,s*2.6*k*q.uniform(.6,1.5),s*.30*k,('fl1','fl2','fl3')[i%3 if i%2 else 1]);quads([p],[p-dv*s*5],.0015,s*.4,GLD if i%2 else ORG,0,1.5*k)
