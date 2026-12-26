# rain, wires, water, sparks and steam for the Kairo episode
from cosmos import *
from cosmos import X
rib=lambda:None
CYN,ICE,SIL,CRI,CR2,ORG,GLD,HOT,SPK=C('#38BDF8'),C('#E0F2FE'),C('#cfe4ff'),C('#FF2A5F'),C('#ff6a86'),C('#FF7A00'),C('#ffb938'),C('#FEF08A'),C('#FB923C')
def alphamat(name,c,al,k=1.,fres=0.):   # see-through colour, denser at the rim
    m,n,l=newm(name);e=n.new('ShaderNodeEmission');e.name='E';e.inputs[0].default_value=rgb(c);e.inputs[1].default_value=k;t=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');x.name='A';lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4;mr=n.new('ShaderNodeMapRange');l.new(lw.outputs['Facing'],mr.inputs[0]);mr.inputs[3].default_value=al;mr.inputs[4].default_value=min(1,al+fres);l.new(mr.outputs[0],x.inputs[0]);l.new(t.outputs[0],x.inputs[1]);l.new(e.outputs[0],x.inputs[2]);o=n.new('ShaderNodeOutputMaterial');l.new(x.outputs[0],o.inputs[0]);return m
def dropmat():   # a big glossy raindrop: dark upper edge, bright lower crescent, moonlit rim
    m,n,l=newm('dropm');g=n.new('ShaderNodeNewGeometry');sp=n.new('ShaderNodeSeparateXYZ');vt=n.new('ShaderNodeVectorTransform');vt.vector_type='NORMAL';vt.convert_from='WORLD';vt.convert_to='CAMERA';l.new(g.outputs['Normal'],vt.inputs[0]);l.new(vt.outputs[0],sp.inputs[0]);a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';l.new(sp.outputs[1],a.inputs[0]);a.inputs[1].default_value=-.5;a.inputs[2].default_value=.5
    cr=n.new('ShaderNodeValToRGB');l.new(a.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0.;e[0].color=rgb('#d8f1ff');e[1].position=1.;e[1].color=rgb('#e8f7ff')
    for p,c in((.10,'#7cc4f2'),(.24,'#1d4f8e'),(.42,'#0e2a5c'),(.62,'#1c5fa6'),(.80,'#56b4ee'),(.92,'#b9e6ff')):q=e.new(p);q.color=rgb(c)
    lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;mr=n.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';l.new(lw.outputs['Facing'],mr.inputs[0]);mr.inputs[1].default_value=.60;mr.inputs[2].default_value=.92;x=n.new('ShaderNodeMix');x.data_type='RGBA';l.new(mr.outputs[0],x.inputs[0]);l.new(cr.outputs[0],x.inputs[6]);x.inputs[7].default_value=rgb('#bfe4ff');x.name='rim';em=n.new('ShaderNodeEmission');l.new(x.outputs[2],em.inputs[0]);t=n.new('ShaderNodeBsdfTransparent');al=n.new('ShaderNodeMapRange');l.new(lw.outputs['Facing'],al.inputs[0]);al.inputs[1].default_value=.1;al.inputs[2].default_value=.8;al.inputs[3].default_value=.66;al.inputs[4].default_value=1.;s=n.new('ShaderNodeMixShader');l.new(al.outputs[0],s.inputs[0]);l.new(t.outputs[0],s.inputs[1]);l.new(em.outputs[0],s.inputs[2]);o=n.new('ShaderNodeOutputMaterial');l.new(s.outputs[0],o.inputs[0]);return m
Y['drop']=Dyn('drop',dropmat(),0,True);Y['wtr']=Dyn('wtr',alphamat('wtr','#2aa7ee',.58),0,True);Y['wtr2']=Dyn('wtr2',alphamat('wtr2','#e6f6ff',.92),0,True);Y['wtr3']=Dyn('wtr3',alphamat('wtr3','#0a5fae',.55),0,True)
Y['wire']=Dyn('wire',emit('wirem','#cfe4ff',1.));Y['cable']=Dyn('cable',toon('cable','#9fb0c8',.9),.004,True);Y['mist']=Dyn('mist',alphamat('mistm','#f4f7fb',.30,1.,.0),0,True)
MAT['steam']=MAT['steam'];Y['steam2']=Dyn('steam2',toon('steam2','#ffe2b8'),.0,True)
Y['boul']=Dyn('boul',W['limes'],.018);Y['boul2']=Dyn('boul2',W['limed'],.018);Y['gr']=Dyn('gr',alphamat('grm','#e02a2a',.86,1.15),.006);Y['ga']=Dyn('ga',alphamat('gam','#ffae1a',.86,1.1),.006);Y['gb']=Dyn('gb',alphamat('gbm','#2f6cf5',.86,1.15),.006)
Y['ring']=Dyn('ringo',toon('ringo','#26242c',.5),.008,True);Y['rcore']=Dyn('rcore',emit('rcore','#F43F5E',1.25),0,True);Y['ringj']=Dyn('ringj',toon('ringj','#4a2016',.5),.008,True);Y['rcorej']=Dyn('rcorej',emit('rcorej','#ff8a2a',1.3),0,True)
Y['ash']=Dyn('ashd',emit('ashd','#b9aa9a',1.));Y['chain']=Dyn('chainh',emit('chainh','#ffb62e',1.15),.010,True);Y['chain2']=Dyn('chainh2',emit('chainh2','#FEF08A',1.3),0,True);Y['ironc']=Dyn('ironc',W['ironb'],.012);Y['crk']=Dyn('crkd',emit('crkd','#2a2026',1.));Y['cloudw']=Dyn('cloudw',alphamat('cloudw','#FFFBEB',.55),0,True);Y['fl1']=Dyn('fl1',alphamat('fl1','#F4600c',.90),0,True);Y['fl2']=Dyn('fl2',alphamat('fl2','#ffab1e',.95),0,True);Y['fl3']=Dyn('fl3',alphamat('fl3','#fff3b0',.98,1.1),0,True);Y['cr1']=Dyn('cr1',alphamat('cr1','#9F1239',.85),0,True);Y['cr2']=Dyn('cr2',alphamat('cr2','#F43F5E',.92),0,True);Y['cr3']=Dyn('cr3',alphamat('cr3','#ffd0d8',.98,1.1),0,True);Y['wh']=Dyn('wh',alphamat('wh','#ffffff',.92),0,True);Y['dome']=Dyn('dome',alphamat('domem','#F43F5E',.10,1.1,.55),0,True);Y['aurj']=Dyn('aurj',alphamat('aurj','#ff9a2e',.40),0,True);Y['auru']=Dyn('auru',alphamat('auru','#F43F5E',.38),0,True);Y['sun']=Dyn('sun',emit('sunm','#fff8dc',1.5),0,True)
Y['pin']=Dyn('pin',MAT['jxcop'],.006)
def wirecol(c,k=1.):e=MAT_W.node_tree.nodes['E'];e.inputs[0].default_value=tuple(c)[:3]+(1,);e.inputs[1].default_value=k
MAT_W=Y['wire'].o.data.materials[0]
def watercol(warm=0.):
    for n_,a,b in(('wtr','#2aa7ee','#ffa63c'),('wtr2','#e6f6ff','#fff6dc'),('wtr3','#0a5fae','#d8600e')):Y[n_].o.data.materials[0].node_tree.nodes['E'].inputs[0].default_value=lerpc(a,b,warm)
def quads(P,Q,wa,wb,col,ka,kb):   # many thin additive streaks in one go: P,Q (n,3)
    P=np.asarray(P,float);Q=np.asarray(Q,float);n=len(P)
    if not n:return
    d=Q-P;v=(P+Q)/2-CB[1];s=np.cross(d,v);s/=np.linalg.norm(s,axis=1)[:,None]+1e-9;wa=np.broadcast_to(wa,(n,))[:,None];wb=np.broadcast_to(wb,(n,))[:,None];col=np.broadcast_to(col,(n,3));ka=np.broadcast_to(ka,(n,))[:,None];kb=np.broadcast_to(kb,(n,))[:,None]
    V_=np.stack([P-s*wa,P,P+s*wa,Q-s*wb,Q,Q+s*wb],1).reshape(-1,3);c=np.zeros((n,6,3));c[:,1]=col*ka;c[:,4]=col*kb;F=[]
    for i in range(n):a=i*6;F+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    X.add(V_,F,c.reshape(-1,3))
_r=np.random.RandomState(4);RN=520;RS_=_r.rand(RN,3);RZ_=_r.rand(RN)
WIND=A([1.5,.35,-10.])
def rain(w,rate=1.,k=1.,col=None,box=(5.5,5.5,4.5),n=RN,c=None):   # w: world clock. streaks shorten to beads when time slows
    M=CB[0];c=(CB[1]-M[:,2]*3.6) if c is None else A(c,float);B=A(box)*2;p=(RS_[:n]*B+WIND*w*(.8+.4*RZ_[:n,None])-c)%B-A(box)+c;d=np.linalg.norm(p-CB[1],axis=1);z=-(p-CB[1])@M[:,2];ok=(z>.55)&(p[:,2]>.01);p=p[ok];d=d[ok];q=RZ_[:n][ok];L=nz(WIND)*(.05+.34*min(1.2,rate))*(.6+.8*q[:,None]);col=(ICE*.55+CYN*.45) if col is None else col;f=np.clip((d-.5)/1.2,0,1)*k*(.35+.65*q)
    quads(p,p+L,(.0022+.0011*d)*(1.+.8*(rate<.4)),(.0022+.0011*d)*(1.+.8*(rate<.4)),col,.10*f,.85*f)
    if rate<.45:
        for i in range(0,len(p),5):
            if 1.0<d[i]<3.6 and clearface(p[i],.03):Y['drop'].add(*rig.sphere(p[i]+L[i],(.009,.009,.012),np.eye(3),5,7))
def splashes(w,c,R_=3.2,n=34,k=1.,col=None):   # rings and little crowns where the rain meets the wet stones
    col=ICE if col is None else col
    for i in range(n):
        q=random.Random(i*13+5);T_=q.uniform(.35,.6);a=(w+q.random()*T_)/T_;j=math.floor(a);u=a-j;q=random.Random(i*977+j*31);r_=R_*math.sqrt(q.random());an=q.uniform(0,6.28);p=A([c[0]+r_*math.cos(an),c[1]+r_*math.sin(an),(c[2] if len(c)>2 else 0)+.012])
        if openz(p[0],p[1])>.2 or np.linalg.norm(p-CB[1])<.7:continue
        s=q.uniform(.6,1.25);a_=np.linspace(0,2*pi,15);X.ribbon(p+np.stack([np.cos(a_),np.sin(a_),a_*0],1)*(.02+.15*u*s),.006+.004*(1-u),col,.8*k*(1-u)**1.2,A([0,0,1.]))
        if u<.45:
            v=u/.45
            for m_ in range(3):b=m_*2.1+i;o=p+A([math.cos(b)*.05*v*s,math.sin(b)*.05*v*s,.09*s*4*v*(1-v)]);quads([o],[o+A([0,0,.022*s])],.005,.003,col,.9*k,.5*k)
def ring_(p,t,t0,R_=1.,life=.7,col=None,k=1.,w=.03):
    u=(t-t0)/life
    if 0<=u<1:a_=np.linspace(0,2*pi,49);X.ribbon(A(p,float)+A([0,0,.014])+np.stack([np.cos(a_),np.sin(a_),a_*0],1)*(.05+R_*eo(u,0,1,2)),w*(1-u*.6),ICE if col is None else col,1.2*k*(1-u)**1.3,A([0,0,1.]))
def droplets(c,t,t0,n=30,v=(1.5,4.5),d=(0,0,1),sp=.6,s=(.008,.028),life=.9,seed=1,g=9.8,k='drop',rate=1.,floor=0.):   # flying water, stretched along its path
    a=(t-t0)*rate
    if not 0<=a<life:return
    for i,p,ve,_,z in spray(seed,n,c,a,d,sp,v[0],v[1],g):
        r_=(s[0]+(s[1]-s[0])*z)*(1-(a/life)**3)
        if p[2]<floor+.01 or r_<.002 or np.linalg.norm(p-CB[1])<.25+r_ or not clearface(p,r_):continue
        sp_=min(2.6,1+.10*np.linalg.norm(ve)*min(1,rate));M=np.eye(3);zv=nz(ve);xv=nz(np.cross(zv,A([.3,.9,.1])));M=np.stack([xv,np.cross(zv,xv),zv],1);big=r_/np.linalg.norm(p-CB[1])>.011;Y[k].add(*rig.sphere(p,(r_/sp_**.5,r_/sp_**.5,r_*sp_),M,12 if big else 6,20 if big else 9))
def splashat(p,t,t0,s=1.,n=26,seed=1,rate=1.):droplets(A(p,float)+A([0,0,.03]),t,t0,n,(1.2*s,3.6*s),(0,0,1),.55,(.008*s,.030*s),.75*max(1,s*.8),seed,9.8,'drop',rate);ring_(p,t,t0,.7*s,.6);ring_(p,t,t0+.10,.45*s,.55)
def ribn(k,Q,w,up,th=.0):   # flat strip with real colour (Dyn)
    Q=np.asarray(Q,float);n=len(Q);T=np.gradient(Q,axis=0);S=np.cross(T,np.broadcast_to(up,T.shape));S/=np.linalg.norm(S,axis=1)[:,None]+1e-9;w=np.broadcast_to(w,(n,))[:,None];V_=np.stack([Q-S*w,Q+S*w],1).reshape(-1,3);Y[k].add(V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)])
def crescent(c,x,y,R_,a0,a1,w,t=0.,n=46,foam=1,seed=1,k3=True):   # a slash made of water: deep blue, blue, white edge and foam
    c=A(c,float);x=nz(x);y=nz(y-x*(A(y,float)@x)) if 1 else y;a=np.linspace(a0,a1,n);u=np.linspace(0,1,n);pr=np.sin(pi*u)**.6*(.30+.70*u);N_=CB[0][:,2];wav=1+.014*np.sin(a*5+t*11)+.008*np.sin(a*11-t*17);D_=np.cos(a)[:,None]*x+np.sin(a)[:,None]*y;Z=np.cross(x,y)
    P=lambda r_:c+D_*(R_*r_*wav)[:,None]
    if k3:
        for kk,ra,rb,of in(('wtr3',.80,1.02,0.),('wtr',.88,1.05,.006),('wtr2',1.005,1.055,.012)):
            A_=c+D_*((R_-w*(1-ra)*5*pr)*wav)[:,None]+N_*of;B_=c+D_*((R_+w*(rb-1)*5*pr)*wav)[:,None]+N_*of;Y[kk].add(np.stack([A_,B_],1).reshape(-1,3),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)])
        for j,(ra,ww) in enumerate(((.93,.05),(.86,.035))):Q=c+D_*((R_-w*(1-ra)*5*pr)*wav*(1+.01*np.sin(a*23+j)))[:,None]+N_*.016;ribn('wtr2',Q,w*ww*pr+1e-4,N_)
    X.ribbon(P(1.)+N_*.02,w*.5*pr+1e-4,CYN,.5,N_)
    q=np.random.RandomState(seed+int(t*30))
    for i in range(int(16*foam)):j=q.randint(4,n-1);p=c+D_[j]*(R_+w*q.uniform(.0,.7)*pr[j])+Z*q.normal(0,.04);Y['drop'].add(*rig.sphere(p,q.uniform(.008,.026),np.eye(3),5,8))
def sheath(sw,t,k=1.,L0=.02,L1=.69,R_=.060,ph=0.,speed=13.):   # rainwater ribbon spinning around the steel
    o,x,z,n_=sw;L1=L0+(L1-L0)*min(1,k)
    if k<=.02:return
    for j in range(3):
        u=np.linspace(0,1,44);a=u*13.5*(L1-L0)/.67-t*speed+j*2.094+ph;pr=(.45+.75*np.sin(pi*np.clip(u*.95+.06,0,1))**.7)*min(1.2,k);w=.024*pr*np.interp(u,[0,.1,.85,1],[.3,1,1,.1])*(.62+.38*np.sin(u*17+j*2.3-t*9))*(.8+.2*np.sin(u*41+t*23));pr=pr*(1+.13*np.sin(u*11-t*15+j));D_=np.cos(a)[:,None]*x+np.sin(a)[:,None]*n_;Q=o+z*(L0+(L1-L0)*u)[:,None]+D_*(R_*pr)[:,None];ribn('wtr' if j<2 else 'wtr3',Q,w,D_);ribn('wtr2',Q+D_*.004,w*.30,D_)
    u=np.linspace(0,1,14);X.ribbon(o+z*(L0+(L1-L0)*u)[:,None],R_*2.1,CYN,.30*k,CB[0][:,2],(.1,.1))
    q=np.random.RandomState(int(t*15))
    for i in range(7):a=q.uniform(0,6.28);p=o+z*q.uniform(L0,L1+.05)+(x*math.cos(a)+n_*math.sin(a))*R_*q.uniform(1.1,1.9);Y['drop'].add(*rig.sphere(p,q.uniform(.004,.011),np.eye(3),5,7))
# ---- wires
def wires(L,t,col=None,g=.6,r=1.,vib=.012,glint=0.,vf=38.,gc=None,core=.6,mn=.0011,body=True,seg=6):   # L: list of (a,b,phase)
    if not len(L):return
    P=np.array([l[0] for l in L],float);Q=np.array([l[1] for l in L],float);ph=np.array([l[2] for l in L]);n=len(L);u=np.linspace(0,1,seg+1);D_=Q-P;ln=np.linalg.norm(D_,axis=1)[:,None];s=np.cross(D_,A([.3,.2,1.]));s/=np.linalg.norm(s,axis=1)[:,None]+1e-9;v=np.sin(np.pi*u)[None]*np.sin(t*vf+ph*7)[:,None]*vib+np.sin(2*np.pi*u)[None]*np.sin(t*vf*1.7+ph*3)[:,None]*vib*.5
    C_=P[:,None]+D_[:,None]*u[None,:,None]+s[:,None]*v[...,None];d=np.linalg.norm(C_-CB[1],axis=2);w=np.maximum(.0026,mn*d)*r;vw=C_-CB[1];S=np.cross(np.gradient(C_,axis=1),vw);S/=np.linalg.norm(S,axis=2)[...,None]+1e-9
    F=[(i*(seg+1)*2+2*j,i*(seg+1)*2+2*j+1,i*(seg+1)*2+2*j+3,i*(seg+1)*2+2*j+2) for i in range(n) for j in range(seg)]
    if body:Y['wire'].add(np.stack([C_-S*w[...,None],C_+S*w[...,None]],2).reshape(-1,3),F)
    if g>0:
        gc=col if gc is None else gc;gw=w*6.5;V_=np.stack([C_-S*gw[...,None],C_,C_+S*gw[...,None]],2).reshape(-1,3);c=np.zeros((n*(seg+1),3,3));c[:,1]=gc*g;F3=[]
        for i in range(n):
            for j in range(seg):a=(i*(seg+1)+j)*3;F3+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
        X.add(V_,F3,c.reshape(-1,3))
    if glint:   # light running along the steel
        for i in range(n):
            uu=(t*.9+ph[i]*1.7)%1.6
            if uu<1:
                p=P[i]+D_[i]*uu;dd=np.linalg.norm(p-CB[1]);e=nz(D_[i])*(.10+.05*dd)
                if dd>.6:quads([p-e],[p],.0022*dd,.0022*dd,WH_,0,1.6*glint);quads([p],[p+e],.0022*dd,.0022*dd,WH_,1.6*glint,0);spark(p,.030*dd,WH_,1.*glint,.4)
def cage(c,R_,n=40,seed=3,L=9.,zmin=.12):   # straight wires that all graze a ball around c: tightening = smaller ball
    q=np.random.RandomState(seed);o=[]
    for i in range(n):
        z=1-1.12*(i+.5)/n;a=i*2.39996+.3;s_=math.sqrt(max(0,1-z*z));N_=A([s_*math.cos(a),s_*math.sin(a),z]);T1=nz(np.cross(N_,A([.13,.21,.96])));T2=np.cross(N_,T1);b=q.uniform(0,pi);D_=T1*math.cos(b)+T2*math.sin(b);p=A(c,float)+N_*R_*A([1,1,1.12]);La,Lb=L*q.uniform(.7,1.1),L*q.uniform(.7,1.1);P,Q=p-D_*La,p+D_*Lb
        for e in(0,1):   # ends stop at the ground
            E_=P if e==0 else Q
            if E_[2]<.02:k=(p[2]-.02)/(p[2]-E_[2]);E_=p+(E_-p)*k;P,Q=(E_,Q) if e==0 else (P,E_)
        if np.linalg.norm(Q-P)>.8:o.append((P,Q,q.uniform(0,6.28),p))
    return o
def braid(a,b,r=.012,t=0.,n=60,bow=(0,0,0)):   # three strands twisted together
    a=A(a,float);b=A(b,float);d=nz(b-a);s=nz(np.cross(d,A([.1,.2,1.])));w=np.cross(d,s);u=np.linspace(0,1,n);L=np.linalg.norm(b-a);C_=a+(b-a)*u[:,None]+A(bow,float)*(np.exp(-((u-.5)*L/.35)**2))[:,None]
    for j in range(3):an=u*L*26+j*2.094;Y['cable'].add(*rig.tube(C_+(np.cos(an)[:,None]*s+np.sin(an)[:,None]*w)*r*.62,np.full(n,r*.62),(0,0,1),6,False))
    return C_
def runsparks(L,t,t0,speed=9.,k=1.,col=None,tail_=1.1,frm=None,step=.03,wd=1.):   # fire runs outward along each wire from the point closest to Kairo
    col=SPK if col is None else col
    for i,l in enumerate(L):
        P,Q,ph,p=l[:4];s=t-t0-step*(i%9)
        if s<=0:continue
        for e in(P,Q):
            Lg=np.linalg.norm(e-p);x=s*speed*(.85+.3*((ph*3)%1));
            if x>Lg+tail_:continue
            d=nz(e-p);a=p+d*min(Lg,x);b=p+d*max(0,x-tail_);dd=np.linalg.norm(a-CB[1])
            if dd<.5:continue
            quads([b],[a],.004*wd,.010*wd+.0016*dd,col,.0,2.2*k);quads([b*.4+a*.6],[a],.003*wd,.006*wd+.0008*dd,HOT,.2,2.6*k)
            if x<Lg:
                spark(a,.05*wd+.016*dd,GLD,1.6*k,ph+t*9)
                z=random.Random(int(t*30)*51+i)
                for _ in range(3):v=nz(-d+A([z.gauss(0,.7),z.gauss(0,.7),z.gauss(.2,.7)]));quads([a],[a+v*z.uniform(.08,.30)*wd],.004*wd,.002*wd,GLD,1.8*k,.1)
def scrape(c,d,t,rate=1.,n=90,k=1.,v=(1.5,6.),sp=.38,life=.6,w=.007,seed=2,g=5.):   # continuous torrent of sparks (steady stream)
    P=[];Q=[];K1=[];cc=[];q=random.Random(seed)
    for i in range(n):
        T_=life*q.uniform(.5,1.);a=(t*rate+q.random()*T_)/T_;j=math.floor(a);s=(a-j)*T_;z=random.Random(i*7919+j*13);dd=nz(A(d,float)+A([z.gauss(0,sp),z.gauss(0,sp),z.gauss(0,sp)]));ve=dd*z.uniform(*v);p=A(c,float)+ve*s-A([0,0,g*s*s/2]);vv=ve-A([0,0,g*s]);l=(.022+.030*np.linalg.norm(vv))*min(1,s*18+.2)
        if np.linalg.norm(p-CB[1])<.18:continue
        P.append(p-nz(vv)*l);Q.append(p);K1.append((1-s/T_)**.7*2.4*k);cc.append(GLD if z.random()<.6 else (HOT if z.random()<.6 else SPK))
    if P:quads(P,Q,w*.4,w,np.array(cc),np.array(K1)*.15,np.array(K1));quads(np.array(Q)*.7+np.array(P)*.3,Q,w*.2,w*.45,WH_,0,np.array(K1)*.9)
def puff(p,t,t0,r=.2,life=1.2,v=(0,0,.7),n=5,seed=0,k='steam',rate=1.,spread=.5):   # curls of white steam
    s=(t-t0)*rate
    if not 0<=s<life:return
    u=s/life;q=random.Random(seed*17+3)
    for i in range(n):
        a=q.uniform(0,6.28);o=A(p,float)+A(v,float)*s*q.uniform(.6,1.3)+A([math.cos(a),math.sin(a),q.uniform(-.3,.5)])*r*spread*(1+2.2*u);R_=r*q.uniform(.5,1.)*(.35+1.1*eo(u,0,1,2))*(1-u**2.4)
        if R_>.004 and np.linalg.norm(o-CB[1])>R_+.25 and clearface(o,R_):ball(o,R_,k,id=i+seed)
def steamfield(w,c,ext,n=16,r=(.12,.34),k='steam',up=1.1,seed=0,K=1.):   # endless steam boiling up through a volume
    for i in range(n):
        q=random.Random(seed*991+i);T_=q.uniform(1.0,1.8);a=(w+q.random()*T_)/T_;j=math.floor(a);u=a-j;q=random.Random(seed*991+i*131+j);p=A(c,float)+A([q.uniform(-1,1)*ext[0]+.25*math.sin(u*5+i),q.uniform(-1,1)*ext[1],q.uniform(-1,.3)*ext[2]+up*u*T_]);R_=q.uniform(*r)*(.3+.9*u)*(1-u**2.6)*K
        if R_>.01 and np.linalg.norm(p-CB[1])>R_+.7 and clearface(p,R_):ball(p,R_,k,id=i+j)
def steamcurl(p,t,h=.6,w=.05,k=.8,seed=0,col=None,lean=(.15,0,0),n=22,speed=1.):   # thin ribbon of steam winding upwards
    u=np.linspace(0,1,n);a=u*7-t*3.2*speed+seed*2.1;Q=A(p,float)+np.stack([np.sin(a)*.10*u*h/.6+lean[0]*u*h,np.cos(a*.8)*.06*u+lean[1]*u*h,u*h],1);X.ribbon(Q,w*(.35+1.1*u),ICE if col is None else col,k*np.sin(pi*u**.6)*.55,CB[0][:,2]);X.ribbon(Q,w*.35*(.3+u),WH_,k*np.sin(pi*u**.6)*.5,CB[0][:,2])
def mist(w,c,ext=(5,5),n=9,k=.05,col=None,r=(1.2,2.6),z=(.2,.8)):
    col=C('#8fb4e8') if col is None else col;M=CB[0]
    for i in range(n):
        q=random.Random(i*41+2);x=((q.random()+w*q.uniform(.02,.06))%1-.5)*2;p=A([c[0]+x*ext[0],c[1]+q.uniform(-1,1)*ext[1],q.uniform(*z)]);d=-(p-CB[1])@M[:,2]
        if d>1.2:X.disc(p,M[:,0]*2.2,A([0,0,.55]),q.uniform(*r),col,k*math.sin(pi*(x+1)/2)*min(1,(d-1.2)),20)
def leaves(w,c,n=14,ext=(3,3,2.4),s=.13,seed=0):   # wet leaves in the wind
    for i in range(n):
        q=random.Random(seed*61+i);v=A([q.uniform(1.4,2.6),q.uniform(-.2,.6),-q.uniform(.4,.9)]);B=A(ext)*2;p=(A([q.random(),q.random(),q.random()])*B+v*w-A(c))%B-A(ext)+A(c,float);a=w*q.uniform(3,7)+i
        if np.linalg.norm(p-CB[1])<.45 or not clearface(p,.10):continue
        d=A([math.cos(a),math.sin(a*.7),math.sin(a)*.6]);v_,f_=leafv(p,d,s*q.uniform(.7,1.3),s*.13,A([math.sin(a),.4,math.cos(a)]));Y['leaf'].add([np.asarray(x) for x in v_],f_)
def halos(k=1.,col=None,r=.8):
    for L_ in LAN:
        d=np.linalg.norm(L_['p']-CB[1])
        if d>.8:glow(L_['p'],r*L_['s'],OR if col is None else col,.34*k*min(1,(d-.8)))
def moonglow(p,r,k=.5,col=None):glow(p,r*2.7,C('#8fc0ff') if col is None else col,k);glow(p,r*1.5,C('#bfe0ff') if col is None else col,k*.6)
def shafts(o,d,n=5,L=14,w=.5,k=.05,col=None,seed=0):   # moonlight falling through the leaves
    col=C('#9cc4ff') if col is None else col;q=random.Random(seed)
    for i in range(n):a=A(o,float)+A([q.uniform(-4,4),q.uniform(-3,3),0]);X.ribbon(np.linspace(a,a+A(d,float)*L,8),w*q.uniform(.5,1.4),col,k*q.uniform(.5,1.2),CB[0][:,2],(.2,.5))
def lightning(a,b,seed,w=.10,k=1.):
    q=random.Random(seed);P=[A(a,float)];n=16
    for i in range(1,n+1):P.append(A(a,float)+(A(b,float)-A(a,float))*i/n+A([q.gauss(0,1.0),0,q.gauss(0,.6)])*(1 if i<n else 0))
    X.ribbon(P,w*3.4,C('#7ab0ff'),1.1*k,CB[0][:,2]);X.ribbon(P,w,WH_,3.*k,CB[0][:,2])
    for j in range(4):i=q.randrange(3,n-2);e=[P[i]]
    for j in range(4):
        i=q.randrange(3,n-2);e=[P[i]]
        for _ in range(5):e.append(e[-1]+A([q.gauss(.0,1.3),0,-q.uniform(.4,1.8)]))
        X.ribbon(e,np.linspace(w*.7,.01,6),C('#cfe4ff'),2.*k,CB[0][:,2])
# ---- shattering steel: glassy splinters of wire
def shards(c,t,t0,n=40,v=(2,8),d=(0,0,1),sp=.8,s=(.02,.09),life=1.2,seed=5,g=6.,rate=1.,hot=1.):
    a=(t-t0)*rate
    if not 0<=a<life:return
    for i,p,ve,_,z in spray(seed,n,c,a,d,sp,v[0],v[1],g):
        L_=(s[0]+(s[1]-s[0])*z)*(1-(a/life)**3);an=a*(5+9*z)+i;u=A([math.cos(an),math.sin(an)*.6,math.sin(an*1.3)])
        if np.linalg.norm(p-CB[1])<.25 or not clearface(p,L_):continue
        octa(p,u,L_*2,L_*.16+.002,'wire')
        if hot>0 and i%2==0:quads([p-nz(ve)*(.06+.02*np.linalg.norm(ve)*min(1,rate))],[p],.004,.009,GLD,0,1.5*hot*(1-a/life));(spark(p,L_*1.3,HOT,1.4*hot*(1-a/life),i) if i%4==0 else None)
def cutwires(L,t,t0,n=10,seed=1,k=1.,col=None,cp=None,wd=1.):   # a severed wire curls away from the cut
    col=GLD if col is None else col
    for i,l in enumerate(L[:n]):
        P,Q,ph,p=l[:4];s=t-t0-.03*(i%5)
        if s<0:continue
        f=max(0,1-s/.9)
        for j,e in enumerate((P,Q)):
            Lg=np.linalg.norm(e-p);u=np.linspace(0,1,18);r_=Lg*(1-.55*eo(s,0,.7,2));d=nz(e-p);sd=nz(np.cross(d,A([.2,.3,.9])));w_=np.cross(d,sd);am=.55*wd**.5*eo(s,0,.25,2);a=u*9+s*16+ph;C_=e-d*(r_*u)[:,None]+(np.cos(a)[:,None]*sd+np.sin(a)[:,None]*w_)*(am*u**1.5)[:,None]
            X.ribbon(C_,(.018+.010*u)*wd,col,1.5*k*f,CB[0][:,2]);X.ribbon(C_,.006*wd,WH_,2.*k*f,CB[0][:,2])
            if f>.2:spark(C_[-1],.12*wd,HOT,1.6*f*k,s*9)
def lensclear(Q):   # ribbons thin out right at the lens and in front of a face
    e=Q-CB[1];d=np.linalg.norm(e,axis=1);k=np.clip((d-1.1)/.6,0,1)
    for h in HEADS:
        v=h-CB[1];L=np.linalg.norm(v);z=e@v/L;s_=np.linalg.norm(e-np.outer(z,v/L),axis=1)*L/np.maximum(z,.1);k=np.where((z>0)&(z<L+.1),k*np.clip((s_-.27)/.24,0,1),k)
    return np.convolve(np.pad(k,2,'edge'),np.ones(5)/5,'valid')
def vortex(P0,P1,t,k=1.,R0=.5,R1=1.0,turns=2.6,w=.13,n=90,arms=3,spin=9.,warm=.0,seed=0,grow=1.,steam=1.,curve=None):   # the roaring spiral: water ribbons, white edges, steam and spray
    u=np.linspace(0,1,n);C_=(A(P0,float)+(A(P1,float)-A(P0,float))*u[:,None]) if curve is None else curve(u);C_=np.stack([np.convolve(np.pad(C_[:,i],10,'reflect',reflect_type='odd'),np.hanning(23)[1:-1]/np.hanning(23).sum(),'valid') for i in range(3)],1);T=np.gradient(C_,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;S_=np.cross(T,A([.17,.31,.93]));S_/=np.linalg.norm(S_,axis=1)[:,None]+1e-9;U_=np.cross(T,S_);m=max(4,int(n*min(1,grow)))
    for j in range(arms):
        a=u*turns*2*pi-t*spin+j*2*pi/arms;r_=(R0+(R1-R0)*np.sin(pi*u)**.8*1.0)*(1+.06*np.sin(u*23+t*13+j));D_=np.cos(a)[:,None]*S_+np.sin(a)[:,None]*U_;pr=np.interp(u,[0,.12,.8,1],[.25,1,.9,.05])*(1+.25*np.sin(u*31-t*17+j*2));Q=C_+D_*r_[:,None];pr=pr*lensclear(Q)+1e-4
        ribn('wtr3',(Q-D_*.02)[:m],(w*1.35*pr)[:m],D_[:m]);ribn('wtr',Q[:m],(w*pr)[:m],D_[:m]);ribn('wtr2',(Q+T*(w*pr*.80)[:,None]+D_*.012)[:m],(w*.20*pr)[:m],D_[:m]);ribn('wtr2',(Q-T*(w*pr*.35)[:,None]+D_*.012)[:m],(w*.09*pr)[:m],D_[:m])
        X.ribbon((Q+T*(w*pr*1.05)[:,None]+D_*.03)[:m],(w*.55*pr)[:m],ORG if warm>.3 else CYN,.8*k,CB[0][:,2]);X.ribbon((Q+T*(w*pr*1.0)[:,None]+D_*.034)[:m],(w*.16*pr)[:m],HOT if warm>.3 else ICE,1.2*k,CB[0][:,2])
    q=random.Random(seed+int(t*15)*0)
    for i in range(int(26*steam)):
        q=random.Random(seed*53+i);v=(q.random()+t*.55*q.uniform(.7,1.3))%1
        if v>grow:continue
        i_=min(n-1,int(v*(n-1)));a=v*turns*2*pi-t*spin*.8+i*2.4;r_=(R0+(R1-R0)*math.sin(pi*v)**.8)*q.uniform(1.0,1.35);p=C_[i_]+(S_[i_]*math.cos(a)+U_[i_]*math.sin(a))*r_;R_=q.uniform(.07,.20)*(R1/1.0)**.5*math.sin(pi*min(1,v*1.1+.05))
        if R_>.02 and np.linalg.norm(p-CB[1])>R_+.6 and clearface(p,R_):ball(p,R_,'steam',id=i)
    for i in range(30):
        q=random.Random(seed*97+i);v=(q.random()+t*.9*q.uniform(.7,1.3))%1
        if v>grow:continue
        i_=min(n-1,int(v*(n-1)));a=v*turns*2*pi-t*spin+i*1.9;r_=(R0+(R1-R0)*math.sin(pi*v)**.8)*q.uniform(1.05,1.55);p=C_[i_]+(S_[i_]*math.cos(a)+U_[i_]*math.sin(a))*r_
        if np.linalg.norm(p-CB[1])>.5 and clearface(p,.03):Y['drop'].add(*rig.sphere(p,q.uniform(.010,.030),np.eye(3),5,8))
# ---- the bending culm Sable stands on
BRP=A([(-5.2,8.4,-.1),(-4.9,8.1,3.4),(-3.6,7.4,5.6),(-1.6,6.7,6.35),(0,6.4,6.5),(1.9,6.05,6.45),(3.9,5.6,6.05),(5.4,5.2,5.3)])
def brz(t,x=0.):return .085*math.sin(t*2.0)*math.exp(-((x-.6)/3.2)**2)*1.
def branch(t,dip=0.):
    s=np.linspace(0,7,57);C_=np.stack([np.interp(s,range(8),BRP[:,i]) for i in range(3)],1)
    for _ in range(6):C_[1:-1]=(C_[:-2]+C_[1:-1]*2+C_[2:])/4
    k=np.exp(-((C_[:,0]-.6)/3.0)**2);C_[:,2]+=k*(.085*math.sin(t*2.0)+dip);r_=np.linspace(.115,.045,57);r2=r_.copy();Y['bam'].add(*rig.tube(C_,r2,(0,1,0),12,True))
    for i in range(2,56,4):d=nz(C_[i+1]-C_[i-1]);Y['bamn'].add(*rig.tube([C_[i]-d*.022,C_[i],C_[i]+d*.022],np.array([1.02,1.14,1.02])*r_[i],(0,1,0),12,False))
    for i in(20,28,45,50,54,56):
        q=random.Random(i);o=C_[i]+A([0,0,-.02]);v_,f_=bunch(q,o,A([q.uniform(-.4,.9),q.uniform(-.9,.3) if i>40 else .9,-.15]),8,.50,.040);v_=np.array(v_);v_[:,2]+=.03*np.sin(t*8+v_[:,0]*9);Y['leaf'].add(v_,f_)
    return C_
def branchz(t,dip=0.):   # height of the top of the culm under his feet at x=0
    return 6.5+.085*math.sin(t*2.0)*math.exp(-(.6/3.)**2)+dip*math.exp(-(.6/3.)**2)+.070
