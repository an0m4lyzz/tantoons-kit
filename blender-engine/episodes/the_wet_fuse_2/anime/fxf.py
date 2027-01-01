# ---------------------------------------------------------------- every effect, tied to the moment that causes it
_CH={}
def once(k,f):
    if k not in _CH:_CH[k]=f()
    return _CH[k]
def wline(t,d,c,n,a,**k):lines(t,d,c,n,a=a,**k)
def grooves(t):   # his boots score the planks
    for y,f in((-.20,lambda q:cA1.F(q)),(.18,lambda q:cA1.F(q))):pass
    for j,L in enumerate('LR'):
        for a,b in((0.,.62),(TB1,1.68)):
            if t<a+.02:continue
            te=max(a+.01,min(wc(t),b));q=np.linspace(a,te,max(3,int((te-a)*40)));P_=A([cA1.F(x)[j] for x in q]);
            if np.linalg.norm(P_[0]-P_[-1])<.06:continue
            n=len(q);w=.036*np.minimum(1,np.minimum(np.arange(n)*.4+.2,(n-1-np.arange(n))*.6+.35))
            for k,c_,z in((1.,'#8d6442',.008),(.50,'#f6e2bd',.010)):V=np.concatenate([np.c_[P_[:,0],P_[:,1]-w*k,np.full(n,z)],np.c_[P_[:,0],P_[:,1]+w*k,np.full(n,z)]]);C.F.put(V,np.r_[lin(c_),1.],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
def whipath(cuff,tip,t,t0,t1):   # the chain over the top: the free end trails the hand, then snaps straight
    u=ei(t,t0,t1,2.);a0,a1=2.75,0.;ang=a0+(a1-a0)*u;lag=ang+1.05*(1-u)*(.35+.65*math.sin(min(1.,u*1.6)*pi));L1=np.linalg.norm(tip-cuff);r=(.62+(L1-.62)*sm(t,t0+.02,t1));f=nz((tip-cuff)*A([1,1,0]));up=A([0,0,1.]);D=lambda a:f*math.cos(a)+up*math.sin(a);e=cuff+D(ang)*r;m=cuff+D((ang*.55+lag*.45))*r*.52;e=e*(1-u**6)+tip*u**6;m=m*(1-u**6)+(cuff+tip)/2*u**6;return [cuff,m,e]
def loose(t,cu,L=.85,v=None,tail=None):   # free chain from his cuff: hangs, and lags behind the hand
    o=lambda q:wb('C',CP_(max(0,q)))['L']['h'];lo_=max([c for c in CUTS if c<=t+1e-6]+[0.]+[39.88]*(t>39.2));X=[cu]
    for k in range(1,6):q=max(lo_,t-k*.022);d=o(q)-o(t);X.append(cu+d*1.0+A([.02*math.sin(t*9+k),0,-L*k/5*(1-min(.75,np.linalg.norm(d)*1.3))]))
    X=A(X);X[:,2]=np.maximum(X[:,2],.03) if not WET[0]<=t<WET[1] else X[:,2];links(X)
def jets(G,Ls,t,k):
    for L in Ls:
        g=G[L];d=nz(g['h']-g['el'])
        for j_ in g['jets']:jet(j_,A([0,0,-1.])*.6+d*.5,t,.62*k,.075*(.6+.4*k),ord(L)%5)
def sparkle(tp,t,k=.05):star(tp,k*1.5,EM,6,t*9,.3,1,0,.03,int(t*30),.4);star(tp,k*.9,WH,6,t*9,.35,1,0,.04,int(t*30),.3)
def pairchain(M,T,cuff):
    n=44;Q=[M@A(q)+A(T,float) for q in LOOP(n,pi*.5,1.72,.415,.235)];X=[A(cuff,float),(A(cuff,float)+Q[0])/2+M@A([0,.05,.0])]+Q;links(np.vstack([smooth(X[:3],16),A(Q[1:])]),True,1.,M@A([0,0,1.]),sm_=False)
def waistM(GC,GZ):   # the pair as it really stands now
    c,z=GC['hip'],GZ['hip'];x=nz(z-c);u=nz(GC['HMx'][:,2]+GZ['HMx'][:,2]);u=nz(u-x*(u@x));return np.stack([x,np.cross(u,x),u],1),(c+z)/2+u*.10
RB_=lambda n,seed,c,d,v,**k:woodburst(n,seed,c,d,v,**k)
POST=once('post',lambda:[Chunks(9,81,lambda q,n:A([-9.1,.6,.7])+q.normal(0,1,(n,3))*A([.15,.9,.3]),lambda q,n,p:q.normal(0,.7,(n,3))+A([-3.0,.4,1.2]),(.35,.95),'post',9.8,None,.9,(.22,1.9,.20),(1.5,5.)),Chunks(26,82,lambda q,n:A([-9.1,.4,.6])+q.normal(0,1,(n,3))*A([.15,.6,.3]),lambda q,n,p:q.normal(0,1.2,(n,3))+A([-2.6,-.3,1.8]),(.06,.30),'wood1',9.8,None,.8,(.3,1.8,.2),(2.,8.))])
POST2=Chunks(16,83,lambda q,n:A([-9.1,.1,.6])+q.normal(0,1,(n,3))*A([.15,1.0,.3]),lambda q,n,p:q.normal(0,1.2,(n,3))+A([-2.2,-.6,4.2]),(.35,1.1),'post',9.8,None,.9,(.22,1.9,.20),(1.5,6.))
SHD=Plates(34,101,lambda q,n:A([1.72,-.10,2.70])+q.normal(0,1,(n,3))*A([.26,.12,.22]),lambda q,n:q.normal(0,1.5,(n,3))*A([1,.35,1])+A([.2,.0,1.2]),(.018,.056),'shellc',.35,.8,(1.,5.));SHD2=Plates(26,102,lambda q,n:A([1.72,-.10,2.70])+q.normal(0,1,(n,3))*A([.26,.12,.22]),lambda q,n:q.normal(0,1.8,(n,3))*A([1,.35,1])+A([.2,.0,1.4]),(.012,.036),'shellg',.35,.7,(1.,6.))
SHD3=Plates(18,103,lambda q,n:A([GX,GY-.6,WZ+1.])+q.normal(0,1,(n,3))*A([.5,.2,.5]),lambda q,n:q.normal(0,1.6,(n,3))+A([0,-.4,12.]),(.03,.09),'shellc',6.,.8)
CHP=Chunks(26,95,lambda q,n:A([1.28,-.10,BT+.02])+q.normal(0,1,(n,3))*A([.22,.12,.01]),lambda q,n,p:q.normal(0,.6,(n,3))+A([-.2,-.7,1.5]),(.02,.075),'rub',.6,None,.8,(1,.8,.6),(1.,5.))
def fx1(t,GC,GZ):   # 0 - 5.1
    grooves(t)
    for k,(h,L,x0) in enumerate(((-.03,'R',-.10),(TB1,'L',-.55),(TB2,'R',-.35))):   # the snap, the fire ring, the wind of it
        if h-.1<t<h+.7 and GZ is not None:
            sp=GZ[L]['spark'];v=(-2.6,0,0) if k<2 else (-3.2,0,.05);c=wb('Z',ZP_(max(0,h)))[L]['h']+A([-.28,-.04,.05]);blast(c,t,h-.05*(k==0),(-.80,-.58,.10),(1.18,1.35,.95)[k],(.50,.46,.36)[k],v,1+k*4,1.2)
            if t>=h:flashstar(sp+A([-.16-.14*(k==0),0,-.05*(k==0)]),t,h,.42-.14*(k==0),EM,.05,k);embers_(c,t,h,44,(-1,-.1,.2),1.1,3+k)
            if 0<=t-h<.32:lines(t,(-1,0,0),(0,0,1),40,a=.8*(1-(t-h)/.32),seed=2+k,deep=.15)
    if t<2.:
        x=CXT(t);chunk(once('b0',lambda:woodburst(40,1,(-1.0,.0,.06),(-.9,-.1,.9),3.4)),t+.06);chunk(once('b1',lambda:woodburst(44,3,(-2.0,.0,.06),(-.9,-.2,1.),3.8)),t-TB1-.02);chunk(once('b2',lambda:woodburst(26,4,(-2.2,-.1,.06),(-.8,.2,1.),3.6,m='wood2')),t-TB1-.03)
        puffd((-1.2,.0,.04),t,-.05,14,.17,.9,1.7,.35,(-1.4,0,0),2,'wd');puffd((-2.0,.0,.04),t,TB1+.03,16,.18,.9,1.9,.35,(-1.6,0,0),7,'wd')
        for i,h in enumerate((.14,.28,.42,TB1+.16,TB1+.28,TB1+.42)):
            if 0<=t-h<.6:x_=CXT(h);puffd((x_-.15,-.05,.03),t,h,5,.10,.5,.9,.22,(.5,0,0),20+i,'wd');sparks(A([x_-.3,-.1,.03]),t,h,8,(.6,-.1,.5),.7,(1,3),.3,30+i,8.,.008,(L_('#F0D3A4'),WH,EH))
        if TB1+.1<t<1.7:steamy(GC['R']['sh']+A([0,0,.05]),t,1.25)
    if 1.8<=t<2.84:   # the clue: a small flame on her left thumb, and the sea puts it out
        L=GZ['L'];tp=L['spark']
        if t<2.12:k=.055*min(1,max(0,(t-1.86)/.06));sparkle(tp,t,k);embers_(tp,t,1.9,8,(0,-.2,1),.25,2,.18)
        a=(t-1.80)/.30
        if 0<a<1.35:
            p0=A([1.9,1.5,1.05]);p1=tp;n=130;q=np.random.RandomState(5);u=a-q.uniform(0,.34,n);m=(u>0)&(u<1);u=u[m];X=p0+(p1-p0)*u[:,None]+q.normal(0,.055,(n,3))[m]*(1-.55*u)[:,None];X[:,2]+=1.05*4*u*(1-u)*.42;W=(p1-p0)[None]+A([0,0,1.])*(1.05*4*.42*(1-2*u))[:,None];W/=np.linalg.norm(W,axis=1)[:,None];r=q.uniform(.012,.034,n)[m];ok=clear_(X,.15);darts((X-W*(r*2.6)[:,None])[ok],W[ok],(r*5.2)[ok],(r*1.25)[ok],SPR[0],1.,0,.7);darts((X-W*(r*2.2)[:,None]+view(X)*.01)[ok],W[ok],(r*4.4)[ok],(r*.8)[ok],WH,1.,0,.7)
        if 2.08<=t<2.22:star(tp,.16*(1-(t-2.08)/.15),SPR[0],7,.4,.4,1,0,.05,1,.5);star(tp,.10*(1-(t-2.08)/.15),WH,7,.4,.45,1,0,.06,1,.5)
        drops(tp,t,2.09,26,(0,-.3,1),.9,(.5,1.8),(.007,.019),.45,5.,3,(.03,.03,.02),.12)
        for k in range(6):
            b=t-2.11-k*.055
            if 0<b<.72:lobes((tp+A([.03*math.sin(b*9+k),0,.05+.40*b]))[None],.036*(1-b/.72)**.6*(.6+.6*min(1,b*6)),None,'gr',.95,k)
        drops(L['palm'],t,2.68,26,(.3,-.4,-.6),.6,(1.5,3.5),(.006,.020),.4,9.,8,(.05,.05,.05),.12)
    if 3.5<=t<4.28:   # the ring rolls over him
        cx=-.35-(t-3.50)*2.6
        if t<4.2:blast(A([cx,-.10,1.52]),t,3.46,(-.72,-.68,.08),1.0,.78,(0,0,0),7,1.2,0.);embers_(A([cx,-.05,1.5]),t,3.6,30,(-.6,0,.3),.6,12,.6)
        for i,h in enumerate((3.95,4.02,4.09)):puffd((CX2(h)+.1,-.05,.03),t,h,6,.11,.5,1.1,.2,(.7,0,0),40+i,'wd')
        if t>4.0:steamy(GC['R']['sh']+A([0,0,.05]),t,4.02,6,1.2)
    if 3.93<t<4.28:lines(t,(1,0,0),GC['ch'],24,a=.5,seed=5,deep=.1)
    if GC is None or GZ is None:return
    cu=GC['L']['cuff'];zb_=wb('Z',ZP_(max(THK,min(t,5.06))));tip=zb_['pt'][3]+zb_['CM']@A([.05,-.13,.02])
    if t<4.20:loose(t,cu,.72)
    elif t<THK:
        X=whipath(cu,tip,t,4.26,THK);links(X);q=[whipath(wb('C',CP_(s))['L']['h'],tip,s,4.26,THK)[2] for s in np.linspace(max(4.21,t-.07),t,12)];fx_ribbon(A(q),.07*np.linspace(0,1,12)**1.5,WH,.9)
    elif t<4.95:links(taut(cu,tip,.05+.35*sm(t,4.55,4.9)))
    elif t<5.10:loose(t,cu,.8)
    impact(tip,t,THK,.95,(1,0,.2),11);ring(tip+A([-.04,0,0]),t,THK,1.0,(1,-.45,.1),.20,.05);sparks(tip,t,THK,44,(.6,-.5,.6),.9,(2,8),.45,5,7.,.012,(GO,WH,EH))
    if THK<=t<4.80:lines(t,(1,0,0),tip,44,a=.9*(1-(t-THK)/.4),seed=9,deep=.35)
    for i,h in enumerate((4.62,4.70,4.78)):puffd((ZXT(h)-.1,0,.03),t,h,7,.12,.6,1.1,.25,(-.5,0,0),60+i,'wd')
    if t>4.95:lines(t,(1,0,0),GC['ch'],30,a=.7*sm(t,4.95,5.02),seed=12,deep=.1)
def fx2(t,GC,GZ):   # 5.06 - 8.8
    cu=GC['L']['cuff']
    if 5.06<=t<7.45:k=1. if t<5.3 else .5;jets(GZ,'LR' if t<5.55 else ('L' if (t<6.0 or t>6.45) else 'R'),t,k*(1+.4*pulse(t,5.08,4)))
    if t<5.95:
        for k in range(9):
            a=t-5.10-k*.035
            if 0<a<.7:q=ZCT(5.10+k*.035);lobes((q+A([.14*math.sin(k*2),.05,-.45-.35*a]))[None],.17*(1-a/.7)**.7*min(1,a*9+.2),None,'st',.95,k)
        puffd((1.15,.05,.03),t,5.09,20,.20,1.0,2.9,.25,(0,0,0),6,'wd');chunk(once('tj',lambda:woodburst(22,9,(1.1,0,.05),(0,0,1.),3.2)),t-5.09)
        if 5.06<t<5.44:lines(t,(0,0,1),GZ['ch'],34,a=.8*pulse(t,5.09,3.),seed=3,deep=.1);shockwave((1.15,.05,.04),t,5.09,1.7,.34,.24,lin('#F0DDB6'),1.,34,4)
    for k,b_ in enumerate(BT_):   # she snaps in the sky, a bolt goes down, the deck goes up
        h0=b_-.10;x,y,_,_=HOLES[k];c=A([x,y,.05]);L='R' if k!=1 else 'L'
        if h0<=t<b_+.02:
            s_=GZ[L]['spark'];u=(t-h0)/.10;p=s_+(c-s_)*min(1,u);flashstar(s_,t,h0,.38,EM,.05,k);X=s_+(c-s_)*np.linspace(max(0,u-.6),min(1,u),10)[:,None];fx_ribbon(X,.11*np.linspace(0,1,10),EM);fx_ribbon(X+view(X)*.02,.055*np.linspace(0,1,10),VC);star(p,.24,WH,6,t*9,.3,1,0,.05,k)
        if b_<=t<b_+2.6:
            a=t-b_;blast(c+A([0,-.1,.45]),t,b_,(-.15,-.75,.62),1.25,.44,(0,0,.4),k+3,1.2);flashstar(c+A([0,0,.3]),t,b_,.85,EM,.05,k)
            chunk(once(('h',k,0),lambda k=k,x=x,y=y:woodburst(64,20+k,(x,y,.05),(-.10,-.25,1.),6.4,(.06,.50),(.35,.40,.1))),a+.02);chunk(once(('h',k,1),lambda k=k,x=x,y=y:woodburst(44,40+k,(x,y,.05),(-.1,-.3,1.),5.4,(.05,.40),(.35,.40,.1),'wood2')),a+.02)
            puffd(c,t,b_,18,.22,1.1,1.9,.85,(0,-.2,.2),k+9,'wd');embers_(c+A([0,0,.2]),t,b_,40,(0,0,1),1.,k+4,.6)
            if a<.4:lines(t,(0,0,1),c+A([0,0,1]),30,a=.75*(1-a/.4),seed=20+k,deep=.15)
    for i,h in enumerate((5.52,5.72,6.30,6.38,6.46)):x=rootB(h)[0] if h<5.9 else CGX(h);puffd((x,-.05,.03),t,h,6,.11,.5,1.,.2,(.5 if h<6 else -.6,0,0),70+i,'wd')
    if 6.66<=t<7.1:lines(t,(0,0,1),GC['ch'],36,a=.85*(1-(t-6.66)/.44),seed=31,deep=.1);puffd((XL_-.48,0,.03),t,6.66,16,.18,.8,2.2,.3,(0,0,0),33,'wd')
    if 7.04<t<7.28:sparkle(GZ['R']['spark'],t,.085)
    c=(GC['R']['h']+GZ['R']['h'])/2;impact(c+A([.05,0,.05]),t,7.28,.26,(.3,-.3,.8),15)
    SP1=once('spn',lambda:[Chunks(40,71,lambda q,n:q.uniform(-1,1,(n,3))*A([1.9,1.5,1.9])+A([-1.7,.5,3.3]),lambda q,n,p:(p-A([-1.7,.5,2.6]))*.20+q.normal(0,.10,(n,3))+A([0,0,.25]),(.05,.40),m,.35,None,.8,(.28,1.7,.18),(.4,2.0)) for m in('wood1','wood2')])
    if t>6.98:[chunk(o,(t-6.7)*.8,1.1) for o in SP1]
    if t<7.62:loose(t,cu,.80)
    elif t<8.5:   # the free end races round both of them, then he pulls
        M,T=waistM(GC,GZ);gx=np.linalg.norm(GZ['hip']-GC['hip'])/2;u=sm(t,8.14,8.5);n=60;L_=[M@A(q)+T-M[:,2]*.06 for q in LOOP(n,pi*.5,1.72,gx+.205,.245+.06*(1-u))];v=sm(t,7.72,8.08);m=max(2,int(n*v))
        if t<7.72:loose(t,cu,.95)
        elif m<=3:links([cu,(cu+L_[m-1])/2+A([0,.05,.2]),L_[m-1]])
        else:links(np.vstack([smooth([cu,(cu+L_[0])/2+A([0,.08,.12*(1-u)]),L_[0]],16),A(L_[1:m])]),True,1.,M[:,2],sm_=False)
        w_=L_[max(0,m-18):m]
        if 7.74<t<8.16 and len(w_)>4:fx_ribbon(A(w_),.065*np.linspace(0,1,len(w_))**1.4*(1-sm(t,8.06,8.16)),WH,.9);lines(t,(1,0,0),T,30,a=.45,seed=8,deep=.05)
    if t>=8.5:
        M,T=waistM(GC,GZ);pairchain(M,T-M[:,2]*.03,cu)
    if 8.5-.01<t<8.95:T=(GC['hip']+GZ['hip'])/2;c=T+view(T)*.30;impact(c,t,8.5,.85,(0,0,1),5);ring(c,t,8.5,1.25,(.25,-1.,.1),.24,.028);sparks(c,t,8.5,36,(0,-.4,.6),1.,(1.5,5.5),.4,6,6.,.011,(WH,GO,WH));lines(t,(1,0,0),c,40,a=.9*(1-(t-8.5)/.45),seed=6,deep=.3)
def fx3(t,GC,GZ):   # 8.8 - 14
    if t<TPO:
        M,T=waistM(GC,GZ);pairchain(M,T-M[:,2]*.03,GC['L']['cuff']);h=GZ['R']['spark']
        if 9.40<t<TBL:sparkle(h,t,.06+.10*sm(t,9.4,9.58))
        for i,a in enumerate((8.98,9.26,10.15,10.40)):impact(GZ['L']['h']+view(GC['ch'])*.06,t,a,.17 if i<2 else .30,(-1,0,.1),50+i)
        h_=wb('Z',ZP_(TBL))['R']['h'];blast(h_,t,TBL,(-.62,-.76,.15),1.45,.44,(.6,0,0),4,1.35);flashstar(h_,t,TBL,1.0,EM,.05,2);embers_(h_,t,TBL,70,(.6,-.5,.3),1.2,9,.6);puffd(h_,t,TBL,16,.20,.7,2.4,.3,(1.4,0,.1),8,'st',-9.)
        if t>=TBL:
            a=t-TBL
            steamy(GC['hip']+GC['HMx']@A([.17,-.05,.05]),t,TBL+.05,7,1.3);v=nz(TP(wz(t))-TP(wz(t)-.03));lines(t,-v,T,44,a=.85*(1-.45*a),seed=14,deep=.2)
            for k in range(10):   # a comet of smoke behind them
                b=a-k*.06
                if 0<b<.55:q=TP(wz(TBL+k*.06+.16));lobes((q+A([.25,.06*math.sin(k*2),-.05+.1*math.cos(k*3)]))[None],.15*(1-b/.55)**.7*min(1,b*9+.2),None,'st',.9,k)
        return
    if t<TKO:
        cu=GC['L']['cuff'];ph=A([PF+.02,.05,.86]);W=beltl(GC);V=beltl(GZ,rx=.150,ry=.125,z=.09);links(taut(cu,ph,.18*(1-sm(t,TPO,TPO+.05))*(t<TPO+.05)),False);links(A([(PX+.172*math.cos(q),.172*math.sin(q),.86+.03*math.sin(q*.5)) for q in np.linspace(0,2.9*pi,40)]),True,1.,sm_=False);k0=W[int(np.argmin(W[:,2]-1.5*W[:,1]))];k1=V[int(np.argmax(V[:,2]+2.*V[:,1]))];links(taut(k0,k1,.0),False)
        q=random.Random(4)
        for i in range(10):
            an_=q.uniform(2.3,4.0);g=sm(t,TBT+.02+.15*i,TBT+.22+.15*i);z0=q.uniform(-.05,.52);P_=[];z=z0
            if g<=0:continue
            for j in range(6):P_.append((an_,z));an_+=q.uniform(-.13,.13);z+=q.uniform(.05,.11)*g*(1 if i%2 else -1)
            X=A([(PX+.1545*math.cos(u),.1545*math.sin(u),z) for u,z in P_]);w=A([.004,.013,.015,.012,.007,.001])*g;N=A([(math.cos(u),math.sin(u),0) for u,_ in P_]);Sd=np.cross(N,A([0,0,1.]));C.F.put(np.concatenate([X-Sd*w[:,None],X+Sd*w[:,None]]),np.r_[lin('#3c2513'),1.],[(j,j+1,7+j) for j in range(5)]+[(j,7+j,6+j) for j in range(5)],0)
        for i,tk in enumerate((TBT,11.5,11.9,12.3,12.5)):sparks(A([PF,0,.1]),t,tk,12,(-1,-.2,.2),1.,(.6,2.4),.5,i+3,7.,.011,(L_('#F0D3A4'),L_('#C99C68')))
        impact(A([PF,-.1,.86]),t,TPO,.45,(-1,0,0),3);sparks(A([PF,-.1,.86]),t,TPO,24,(-1,-.3,.4),.9,(1.5,5),.4,23,8.,.010,(EM,EH,WH));impact(A([PF,-.12,.20]),t,TBT,.75,(-1,0,0),4);puffd((PF,-.05,.2),t,TBT,10,.12,.6,1.3,.3,(-.8,0,0),5,'wd',-9.);chunk(once('tbt',lambda:woodburst(18,61,(PF,0,.2),(-1.,-.3,.4),2.6,ext=(.05,.15,.2),floor=-9.)),t-TBT)
        if t<11.5:[chunk(o,t-10.45,3.0) for o in POST]
        if t<11.1:lines(t,(1,0,0),(0,0,1),34,a=.6*(1-(t-TPO)/.35),seed=3,deep=.15) if t<TPO+.35 else None
        if t>12.45:lines(t,(1,0,0),A([PF,0,.2]),30,a=.7*sm(t,12.45,12.6),seed=4,deep=.1)
        return
    M,T=waistM(GC,GZ);pairchain(M,T-M[:,2]*.03,GC['L']['cuff']);a=t-TKO;p0=A([PF,0,.35]);chunk(POST2,a+.02,.5);chunk(once('tko',lambda:woodburst(50,62,(PF,0,.3),(-.6,-.3,1.),5.,(.06,.35),(.1,.6,.3),floor=-9.)),a);puffd(p0,t,TKO,18,.34,.9,3.0,.8,(.4,0,.3),5,'wd',-9.)
    q=np.linspace(max(0,a-.38),a,14);X=A([P8(TKO+.04+k) for k in q])+A([.1,.1,0]);len(X)>3 and [fx_ribbon(X+A([0,0,e]),.045*np.linspace(0,1,14)**1.2,WH,.95) for e in(-.55,.0,.6)]
    if a<.3:star(p0+view(p0)*.4,1.0*(1-a/.32),WH,9,.3,.25,1,0,.05,2)
    for k,(x,y,h) in enumerate(((-11.0,-.4,13.45),(-10.6,.9,13.55),(-11.6,.2,13.65))):drops(A([x,y,WZ]),t,h,30,(0,0,1),.45,(2.,5.),(.03,.09),.7,9.8,k,(.15,.15,0),.1,WZ);splashring(A([x,y,WZ+.05]),t,h,1.1)
def beltl(G,**k):W=waist(G,**k);links(W,False,1.,G['HMx']@A([0,0,1.]),sm_=False);return W
CRT=[(lambda c:A([c[0]+DZ[0]*((c[2]-WZ)/-DZ[2]),c[1]+DZ[1]*((c[2]-WZ)/-DZ[2]),WZ+.06]))(T9(b)+A([.30,0,-.62])+DZ*.8) for b in BZ9]
def fx4(t,GC,GZ):   # 14 - 16.2
    V=beltl(GZ,rx=.150,ry=.125,z=.09);k1=V[int(np.argmin(V@DZ))];hl,hr=GC['L']['palm'],GC['R']['palm'];lo_,hi_=(hl,hr) if hl@DZ>hr@DZ else (hr,hl);links(taut(k1,lo_,.0),False);links(taut(lo_,hi_),False);cu=GC['L']['cuff'];links([hi_,hi_+A([-.06,-.10,.22]),cu+A([-.12+.05*math.sin(t*12),0,.42]),cu+A([-.22+.1*math.sin(t*12-1),.05,.75])])
    for k,b in enumerate(BZ9):
        c=(GZ['L']['tip']+GZ['R']['tip'])/2+DZ*.10;blast(c,t,b,nz(-DZ+A([-.1,-.35,.2])),1.1,.40,DZ*2.2,k+2,1.25);flashstar(c,t,b,.55,EM,.05,k);embers_(c,t,b,44,DZ,1.2,k+5);craterfx(CRT[k],t,b+.08,1.6+.4*k,k)
        if 0<=t-b<.25:[jet(j_,DZ,t,.55,.07,2) for L in'LR' for j_ in GZ[L]['jets']]
        for j in range(5):
            a=t-b-.05-j*.04
            if 0<a<.5:lobes((c-DZ*(.3+1.6*a)+A([.2*math.sin(j*2),.1,0]))[None],.13*(1-a/.5)**.7,None,'st',.9,j)
    lines(t,(0,0,1),MDP(t),48,a=.50+.35*sm(t,14.8,16.2),seed=7,deep=.05)
    if t>15.70:w=A([T9(t)[0]+.9,-1.3,WZ+.06]);splashring(w,t,15.72,2.4,.7);drops(w,t,15.85,50,(0,0,1),.6,(2.,5.),(.02,.06),.9,9.8,4,(.7,.5,.0),.1,WZ)
def loops_open(t,GC,GZ,t0=18.56):   # the loops spring open, sink and trail back to the cuff
    cu=GC['L']['cuff'];sl=sm(t,t0,t0+.75);n=44;M,T=waistM(GC,GZ);T0=once('lp',lambda:None);c0=A([-.88,0,3.02]);c=c0*(1-sl)+(cu+A([.10,0,-.55]))*sl+A([0,0,-.55*sl*(1-sl)*4*.5]);Q=A([RY(-.30*(1-sl)-.5*sl)@A(q)*A([1+.10*sl,1+.2*sl,1+7*sl])+c for q in LOOP(n,pi*.5,1.72,.42+.16*min(1,sl*3)*(1-sl)-.20*sl,.25-.08*sl)]);links(np.vstack([smooth([cu,(cu+Q[0])/2+A([0,.06,0]),Q[0]],16),Q[1:]]),True,1.,sm_=False)
def breathb(G,t,t0,n,seed):rise(G['hc']+G['HM']@A([0,-.14,-.07]),t,t0,n,(.008,.028),(.02,.02,.02),(.5,1.),(0,-.2,.2),2.,1.8,seed,.04,.05)
def wake(f,t,t0,t1,seed,n=70,r=(.008,.045),e=.22):   # the bubbles a moving body leaves where it has been
    q=np.random.RandomState(seed);b=t0+(t1-t0)*q.random(n);a=t-b;m=(a>0)&(a<1.3)
    if not m.any():return
    X=A([f(float(x)) for x in b[m]])+q.normal(0,1,(n,3))[m]*A([.06,.12,e]);X[:,2]+=.38*a[m]+.25*a[m]**2;X[:,0]+=.03*np.sin(a[m]*8+b[m]*50);s=(q.uniform(0,1,n)**1.8*(r[1]-r[0])+r[0])[m]*np.clip(a[m]*12,0,1)*(1-a[m]/1.3)**.5;ok=X[:,2]<SURF-.1;bubs(X[ok],s[ok],.10)
def fx5(t,GC,GZ):   # 16.2 - 23.2
    if t<18.56:
        M,T=waistM(GC,GZ);pairchain(M,T-M[:,2]*.03,GC['L']['cuff']);a=t-16.38
        if a>=0:
            bubcol(t,16.38,SURF-.05,max(2.9,T[2]+.1),.80,170,3,1.3,(.03,.18),-1.1);bubcol(t,16.38,SURF-.05,max(2.7,T[2]-.6),.55,130,4,1.5,(.02,.10),-1.05);rise(T+A([0,0,-.5]),t,16.42,70,(.012,.08),(.5,.3,.5),(.5,1.5),(0,0,-3.2),2.6,2.4,5,.06,.2);c=A([-1.35,0,SURF-.10])
            for k,(R_,l) in enumerate(((3.0,.9),(2.0,1.2))):
                b=(a-k*.12)/l
                if 0<=b<1:e=1-(1-b)**2.;[arcband(c+A([0,0,-.02]),A([1.,0,0]),A([0,1.,0]),R_*e,g,g+1.7,.42*(1-b),WH,24) for g in(0,2.1,4.2)]
            if a<.5:lines(t,(0,0,-1),T,50,a=.9*(1-a/.5),seed=6,deep=.2)
        breathb(GZ,t,17.34,14,8);breathb(GZ,t,17.9,12,9)
        return
    cu=GC['L']['cuff']
    if t<19.31:loops_open(t,GC,GZ)
    elif not 21.5<t<22.5:slack(cu,t,1.15,-.25)
    else:links([cu,cu+A([-.35,.02,.03*math.sin(t*20)]),cu+A([-.75,.05,-.05+.06*math.sin(t*20-1)]),cu+A([-1.15,.05,.02])])
    if 18.72<t<19.9:
        c=A([-1.02,-.06,3.08]);impact(c,t,TKK,.62,(-1,0,.1),4,True);ring(c,t,TKK,.95,(-1,-.5,.1),.26,.045,WH);rise(c,t,TKK,60,(.008,.05),(.15,.12,.15),(.5,1.5),(-1.4,0,.3),2.6,1.6,3,.05,.12)
        if t<19.1:lines(t,(-1,0,0),c,40,a=.8*(1-(t-TKK)/.35) if t>=TKK else 0.,seed=5,deep=.2)
    wake(lambda q:CXS(wc(q)),t,18.78,19.3,11,60);wake(lambda q:ZXS(wz(q)),t,18.78,19.3,12,60)
    for k,L in enumerate('LR'):fizz(GZ[L]['spark'],t,TSN+.03*k,k*5+1,2.6);fizz(GZ[L]['spark'],t,20.44+.03*k,k*5+2,1.2);puffd(GZ[L]['spark'],t,TSN+.01,7,.09,.5,.8,.2,(-.5,-.2,.2),k+3,'st',-9.)
    for k,L in enumerate('LR'):
        if 19.78<t<21.2:h=GZ[L];d=nz(h['h']-h['el']);[lobes((h['h']+d*.05+A([.03*k_,0,.06+.34*b_]))[None],.044*(1-b_/.6)**.7*min(1,b_*6+.1),None,'st',.92,k_) for k_ in range(7) for b_ in [t-19.85-k_*.15-.04*k] if 0<b_<.6]
    breathb(GC,t,19.45,10,4);breathb(GC,t,20.80,8,5);breathb(GZ,t,20.02,14,6);breathb(GZ,t,21.70,18,7)
    if 20.96<t<22.1:
        for k in range(6):
            b_=t-20.9-k*.17;v=GZ['L' if k%2 else 'R']['palm']
            if 0<b_<.9:bubs((v+A([.02*math.sin(b_*9),-.03,.42*b_]))[None],.014+.005*(k%3),.04)
    if 21.6<t<23.0:
        c0_=A([PL+.46,0,2.55]);puffd(c0_,t,21.62,14,.14,.8,1.6,.4,(.8,0,0),5,'sd',-9.);rise(c0_,t,21.60,50,(.010,.05),(.1,.2,.3),(.4,1.2),(1.2,0,.2),2.4,1.5,17,.05,.1);wake(lambda q:CXS(wc(q)),t,21.64,22.18,13,150,(.010,.06),.16)
        if t<TKN:lines(t,(1,0,0),GC['ch'],46,a=.85*sm(t,21.62,21.75),seed=3,deep=.15)
    c=A([.0,-.12,2.62]);impact(c,t,TKN,.62,(1,0,.1),4,True)
    for k,(R_,l) in enumerate(((.95,.50),(1.35,.62),(.65,.36))):   # a pressure ring: crisp cyan and white arcs
        a=(t-TKN-k*.045)/l
        if 0<=a<1:N=nz(A([.80,-.60,.08]));X=nz(np.cross(N,A([.05,.1,1.])));Y=np.cross(N,X);e=.15+.85*(1-(1-a)**2.4);w=.13*R_*(1-a)**.8;q=c+A([.9*a,0,0]);[(arcband(q,X,Y,R_*e,g,g+1.75,w*1.4,CYA,z=-R_*e-.35),arcband(q,X,Y,R_*e,g+.04,g+1.71,w,WH,z=-R_*e-.344)) for g in(.2+k,2.3+k,4.4+k)]
    rise(c+A([.1,0,.1]),t,TKN+.01,90,(.008,.06),(.15,.15,.2),(.4,1.4),(2.6,0,.4),3.,1.8,5,.05,.13)
    if t>TKN+.03:rise(GZ['hc']+GZ['HM']@A([0,-.14,-.08]),t,TKN+.05,40,(.010,.05),(.02,.02,.02),(.6,1.4),(-1.0,-.5,.2),3.4,1.6,6,.05,.04);wake(lambda q:ZXS(wz(q)),t,22.3,23.2,14,120,(.01,.055),.25)
    if TKN<=t<22.7:lines(t,(1,0,0),c,54,a=.95*(1-(t-TKN)/.5),seed=9,deep=.3)
CONC=[Chunks(44,91,lambda q,n:A([PR-.47,0,2.25])+q.normal(0,1,(n,3))*A([.03,.16,.30]),lambda q,n,p:q.normal(0,.9,(n,3))+A([-2.2,-.3,.5]),(.03,.18),'rub',.55,None,.8,(1,.8,.7),(1.,4.)),Chunks(28,92,lambda q,n:A([PR-.47,0,2.25])+q.normal(0,1,(n,3))*A([.03,.16,.30]),lambda q,n,p:q.normal(0,1.2,(n,3))+A([-1.6,-.3,.7]),(.02,.11),'rub2',.5,None,.7,(1,.8,.7),(1.,5.))]
def fx6(t,GC,GZ):   # 23.2 - 31.2
    c=A([PR-.46,-.14,2.25]);a=t-TPI
    if t<TPI:wake(lambda q:ZXP(wz(q)),t,23.1,TPI,15,110,(.01,.06),.25);lines(t,(1,0,0),GZ['ch'],50,a=.9,seed=2,deep=.1)
    if 0<=a<3.5:
        impact(c,t,TPI,1.15,(-1,0,0),8,True);e_=(1-math.exp(-2.4*a))/2.4*1.2+.10*a
        for q in CONC:C.fr.add(move(q.mesh(e_),T=(0,0,-.16*a*a-.10*a)))
        puffd(c+A([0,.1,-.1]),t,TPI,14,.16,.9,1.8,.5,(-.8,0,.1),5,'sd',-9.);puffd(A([2.0,.5,.10]),t,TPI+.07,22,.20,1.5,1.7,.8,(-.1,0,.12),6,'sd',0.);rise(c,t,TPI+.01,90,(.010,.07),(.2,.25,.5),(.5,1.4),(-1.6,0,.3),2.4,2.,7,.05,.15);ring(c,t,TPI,1.4,(1,-.5,.1),.28,.06)
        if a<.45:lines(t,(-1,0,0),c,54,a=.9*(1-a/.45),seed=9,deep=.25)
        breathb(GZ,t,TPI+.05,34,18);breathb(GZ,t,24.5,10,19)
    if 24.14<=t<25.5:   # the hook flies in from the left and bites the steel ring; then he comes along the chain
        u=ei(t,24.14,THO,1.4);st=A([-1.9,-.14,2.85]);tip=st+(HKP+A([0,-.05,-.06])-st)*u+A([0,0,.28*math.sin(pi*u)*(1-u*.3)])
        if t<24.66 or GC is None:g=st;v=np.linspace(0,1,12);links(g+(tip-g)*v[:,None]+A([0,0,1.])*(.10*np.sin(v*9-t*30)*np.sin(pi*v)*(1-sm(t,24.46,24.58)))[:,None])
        else:
            hl,hr=GC['L']['palm'],GC['R']['palm'];a_,b_=(hl,hr) if hl[0]>hr[0] else (hr,hl)
            if t<TTO-.16:links(taut(a_,tip));links(taut(b_,a_),False);links([b_,b_+A([-.35,.0,-.05+.04*math.sin(t*30)]),b_+A([-.85,.02,.04*math.sin(t*30-1)]),b_+A([-1.4,.02,-.04])])
            else:links([hl,(hl+tip)/2+A([0,-.05,-.10-.3*sm(t,25.3,25.45)]),tip])
        if t<THO:rise(tip,t,24.16,24,(.006,.024),(.06,.05,.05),(.3,.6),(-1.,0,0),2.,.8,3,.02,.1);fx_ribbon(np.linspace(tip+A([-.9,0,-.05]),tip,10),.05*np.linspace(0,1,10),WH,.8)
        impact(tip,t,THO,.48,(1,0,0),2,True);sparks(tip,t,THO,18,(-1,0,.4),1.,(.8,2.4),.3,3,.5,.010,(WH,CYL))
    if GC is not None and 24.6<t<26.4:
        wake(lambda q:CXP(wc(q)),t,24.62,25.42,16,190,(.010,.06),.16)
        if t<TTO:
            lines(t,(1,0,0),GC['ch'],50,a=.85*sm(t,24.62,24.76),seed=5,deep=.12)
            for e in(-.16,.05,.22):X=np.stack([np.linspace(GC['hc'][0]-.5,GC['hc'][0]-2.4,14),np.full(14,-.1+e*.3),GC['hc'][2]-.1+e+.03*np.sin(np.linspace(0,9,14)-t*30)],1);fx_ribbon(X,.022*np.sin(np.linspace(.1,pi,14)),WH,.95)
        k=A(wb('C',cw(TTO))['R']['h'])+A([.10,-.10,0]);impact(k,t,TTO,.42,(1,0,0),6,True);ring(k,t,TTO,1.1,(1,-.5,.1),.24,.05);rise(k,t,TTO+.01,60,(.008,.05),(.15,.12,.2),(.4,1.3),(1.,0,.6),2.8,1.6,21,.05,.12)
        if 0<=t-TTO<.35:lines(t,(1,0,0),k,44,a=.9*(1-(t-TTO)/.35),seed=12,deep=.25)
    if t>=25.6 and GC is not None and t<28.50:slack(GC['L']['cuff'],t,1.0,-.25)
    if 26.0<t<27.2:
        c=A(wb('C',cw(THZ))['hc'])+A([.12,-.17,-.03]);impact(c,t,THZ,.50,(-1,0,.1),4,True)
        if 26.27<t<26.75:
            u=(t-26.27)/.20;X=np.stack([np.linspace(.62,-.62,24),-.16-.10*np.sin(np.linspace(0,pi,24)),.07*np.sin(np.linspace(0,pi,24))],1)+A([c[0]-.05,.75,c[2]]);n=int(24*min(1,u));k=max(0.,1-(t-26.40)/.30) if t>26.40 else 1.
            if n>3 and k>0:fx_ribbon(X[:n],.065*np.sin(np.linspace(.05,pi*.9,n))*k,CYA);fx_ribbon(X[:n]+A([0,-.01,0]),.040*np.sin(np.linspace(.05,pi*.9,n))*k,WH)
        rise(c+A([-.1,0,.0]),t,THZ-.02,40,(.008,.04),(.12,.05,.05),(.4,1.),(-2.6,0,.2),3.4,1.4,6,.04,.05)
        if THZ<=t<26.65:lines(t,(-1,0,0),c,40,a=.8*(1-(t-THZ)/.3),seed=5,deep=.15)
    if 27.0<t<31.2:   # brass straining: small ticks round the pressed fingers
        h=GZ['R']['spark'];n_=view(h);q=np.random.RandomState(int(t*20))
        for k in range(3):g=q.uniform(0,6.28);D=C.cam['R'][:,0]*math.cos(g)+C.cam['R'][:,1]*math.sin(g);darts((h+n_*.05+D*.075)[None],D,.05,.007,INKC,.9,0,.4)
        for k in range(14):
            a=t-27.2-k*.27
            if 0<a<1.1:bubs((GZ['R']['h']+A([.05*math.sin(k*2.),-.05,.05+.40*a]))[None],.008+.004*(k%3),.05)
        breathb(GZ,t,27.6,10,31);breathb(GC,t,28.1,8,32);breathb(GC,t,TLK+.05,18,33);breathb(GZ,t,29.6,14,34)
    if t>28.50:
        k=sm(t,28.66,29.48);cu=GC['L']['cuff'];w=fistwrap_(GC,k)
        if w is None:slack(cu,t,1.0,-.1)
        else:
            e=w[0];ln=1.-.55*k;links([cu,(cu+e)/2+A([-.02,-.06,-.30*ln]),e],False)
            if k<.98:s_=.42*(1-k);links([w[1],w[1]+A([.05*math.sin(t*20),-.06,-.10-s_*.6]),w[1]+A([.10*math.sin(t*20-1),-.04,-.16-s_*1.5])])
        if 28.66<t<29.5:a=t*22;h=GC['R']['h'];q=np.linspace(a-2.2,a,14);R_=.17;X=h+np.stack([np.cos(q)*.05,np.cos(q)*R_,np.sin(q)*R_],1);fx_ribbon(X,.018*np.linspace(0,1,14),WH,.95)
        cinch=GC['R']['h']+nz(GC['R']['f'])*.05;impact(cinch,t,29.50,.24,(1,0,0),3,True)
        if t>=TLK:
            for k_,L in enumerate('LR'):
                p=GC[L]['sole'];sparks(p,t,TLK,18,(-.4,-.6,1.),.9,(.6,2.2),.6,k_+3,2.,.013,(L_('#b9d2d6'),L_('#7e9aa4')));puffd(p+A([0,-.05,.02]),t,TLK,9,.12,.9,1.3,.25,(0,-.1,0),k_+5,'sd',BT);a=eo(t,TLK,TLK+.12)
                for j in range(6):
                    g_=2*pi*j/6+k_;P_=p+A([0,0,.006]);D=A([math.cos(g_),math.sin(g_)*.7,0]);r=(.18+.10*(j%3))*a;poly([P_,P_+D*r*.5+A([D[1],-D[0],0])*.016,P_+D*r,P_+D*r*.5-A([D[1],-D[0],0])*.012],lin('#2f6072'),1.)
            C.fr.add(move(CHP.mesh((1-math.exp(-2.2*(t-TLK)))/2.2*1.1),T=(0,0,-.10*(t-TLK)**2-.05*(t-TLK))));shockwave((1.30,-.05,BT+.02),t,TLK,1.1,.4,.16,WH,1.,30,8)
        if t>29.9:
            for k_ in range(3):
                a=((t-29.9)*1.5+k_/3)%1.;R_=.34*(1-a)+.09
                for g_ in(0,2.1,4.2):arcband(cinch,C.cam['R'][:,0],C.cam['R'][:,1],R_,g_+a*2.5+k_,g_+a*2.5+k_+1.1,.026*a*(1-a)*4,WH,16)
            lines(t,(1,0,0),cinch,30,a=.25+.35*sm(t,30.2,31.2),seed=6,deep=.05)
def fistwrap_(G,k,L='R'):   # the chain wound tight round fist and forearm
    if k<=.02:return None
    g=G[L];H=g['h'];d=nz(g['h']-g['el']);f=nz(g['f']);u=nz(-g['n']-f*(-g['n']@f));v=np.cross(f,u);n=110;s=np.linspace(0,1,n);a=2*pi*4.6*s;c0=H-d*.13;c1=H+f*.105;m=H+f*.0;Cn=np.where((s<.55)[:,None],c0+(m-c0)*(s/.55)[:,None],m+(c1-m)*((s-.55)/.45)[:,None]);r=np.interp(s,[0,.35,.55,.75,1],[.052,.045,.050,.068,.060]);X=Cn+(np.cos(a)*r)[:,None]*u+(np.sin(a)*r*.92)[:,None]*v;e=max(4,int(n*k));links(X[:e],False,.80,f,sm_=False);return X[0],X[e-1]
def fx7(t,GC,GZ):   # 31.2 - 34.2: two dead snaps, three bubbles
    if t>=33.72:return
    s_=GZ['R']['spark'];th=GZ['R']['thumb']
    for i,t0 in enumerate(SN16):
        if 0<=t-t0<.12:star(s_,.055*(1-(t-t0)/.13),WH,5,.4,.3,1,0,.06,i);[darts((s_+view(s_)*.05+D*.05)[None],D,.055,.006,INKC,1.,0,.4) for g in(.5,1.6,2.7,4.,5.2) for D in[C.cam['R'][:,0]*math.cos(g)+C.cam['R'][:,1]*math.sin(g)]]
    for i,(t0,r,dx) in enumerate(((33.20,.0165,-.014),(33.36,.0225,.016),(33.54,.0145,-.004))):   # bloop, bloop, bloop
        b=t-t0
        if b>0:g=min(1,b/.10);z=.22*b+.02*(1-math.exp(-6*b));bubs((th+view(th)*.05+A([dx+.014*math.sin(b*7+i),0,.012+z]))[None],r*g*(1+.10*math.sin(b*16)*math.exp(-b*3)),.0)
def s17(t):   # total silence. Her eyes, and the fist that comes into them
    u=(t-34.2)/.36;q=V_(ZGB_,hpit=.0,bend=.06,hp=.10,hy=.0,twist=0.,hyaw=0.,HL=(.3,-.1,-.45),HR=(-.3,-.1,-.45),kL=RLX,kR=RLX,FL=(.17,.2,.2),FR=(-.17,.3,.1));Z_=fig(q,34.2,(1.90,0,1.0),RZ(-pi/2+.72),(0,0,0),None,(.05,.10,-.45),.6);b=wb('Z',Z_);ey=b['hc']+b['HM']@A([0,-.09,-.012]);F_=-b['HM'][:,1];cam=(ey+nz(F_+A([-.10,-.05,-.10]))*(1.62-.12*u),ey+A([0,0,-.030]),14.5);cm=camera(*cam,-2.);tg=ey+F_*.42-cm['R'][:,0]*(.088-.010*u)-cm['R'][:,1]*(.235-.085*sm(u,0,1));p=fig(V_(CSQ_,HR=(-.16,-.42,.10),twist=.1,bend=.1),34.2,(0,0,0),RZ(pi/2-.2),(0,0,0),None,(0,0,-1.),.5);p=aim(p,'R',(.40,.0,.92),(.0,-1.,.0)) if 0 else p;R_,_=p['xf'];bb=wb('C',p);p['xf']=(R_,tg-bb['R']['h']);return dict(C=p,Z=Z_,cam=cam,roll=-2.)
def fx8(t,GC,GZ):   # 34.56 - 36.8
    if GC is not None:fistwrap_(GC,1.)
    a=t-TUC;c=A(wb('C',cw(TUC))['R']['h'])+A([.06,-.10,.06])
    if a<-.001:
        lines(t,(.15,0,1),c,40,a=.8,seed=4,deep=.1);return
    impact(c+A([0,.10,.02]),t,TUC,.62,(.1,-.1,1),8,True)
    for k,(R_,l) in enumerate(((1.2,.50),(1.9,.62))):
        b=(t-TUC-.04-k*.05)/l
        if 0<=b<1:N=nz(A([.10,-.45,.90]));X=nz(np.cross(N,A([1.,.1,0])));Y=np.cross(N,X);e=.12+.88*(1-(1-b)**2.4);w=.14*R_*(1-b)**.8;[(arcband(c+A([.1,.45,.9*b]),X,Y,R_*e,g,g+1.75,w*1.4,CYA,z=-R_*e-.35),arcband(c+A([.1,.45,.9*b]),X,Y,R_*e,g+.04,g+1.71,w,WH,z=-R_*e-.344)) for g in(.2+k,2.3+k,4.4+k)]
    e_=(1-math.exp(-2.6*a))/2.6*1.5+.10*a
    for q in(SHD,SHD2):
        try:q.draw(e_)
        except Exception:C.fr.add(q.mesh(e_))
    rise(c+A([.25,.1,.1]),t,TUC,70,(.008,.05),(.25,.15,.2),(.5,1.6),(.5,0,2.2),2.6,2.2,9,.06,.16);f=lambda q:ZCU(wz(q));wake(f,t,34.84,36.3,17,420,(.014,.10),.35)
    z=ZCU(wz(t))
    if t>34.80:
        n=90;q=np.random.RandomState(8);u=q.random(n);th=q.uniform(0,6.28,n)+t*3.;zz=z[2]-.7-u*min(4.5,(z[2]-2.1)*1.0);rr=(.34+.30*u)*q.uniform(.7,1.1,n);X=np.stack([z[0]-.06*u+rr*np.cos(th),rr*np.sin(th)*.8,zz],1);ok=(X[:,2]<SURF-.1)&(X[:,2]>1.6);bubs(X[ok],(.02+.07*q.random(n)**2)[ok],.10)
    if t<35.0:lines(t,(.05,0,1),c,60,a=.95*(1-a/.45) if a<.45 else 0.,seed=9,deep=.25)
    elif t<36.28:lines(t,(0,0,1),z,46,a=.75,seed=19,deep=.1)
    if GZ is not None and t<35.6:rise(GZ['hc']+GZ['HM']@A([0,-.14,-.08]),t,TUC+.06,44,(.010,.05),(.02,.02,.02),(.6,1.4),(-.3,-.4,1.2),3.,1.8,6,.05,.05)
    if t>36.2:
        cs=A([1.6,0,SURF-.1]);b=(t-36.42)/.7
        if 0<=b<1:e=1-(1-b)**2.;[arcband(cs,A([1.,0,0]),A([0,1.,0]),3.*e,g,g+1.7,.42*(1-b),WH,24) for g in(0,2.1,4.2)]
    breathb(GC,t,35.5,16,40)
def fx9(t,GC,GZ):   # 36.8 - 39.2
    a=t-36.8;geyser_(t,36.70,A([GX,GY,WZ]));SHD3_(a);p=GZ['ch']
    for L in'LR':steamy(GZ[L]['cuff'],t,36.9,5,1.6,1.1);steamy(GZ[L]['cuff'],t,37.7,6,1.6,1.2);steamy(GZ[L]['cuff'],t,38.3,6,1.6,1.2)
    for k in range(1,9):
        if t-.05*k>36.82:
            x=wb('Z',zd(t-.05*k))['hip']
            for j in(-1,1):lobes((x+A([.16*j,-.02,.1]))[None],.080*(1-k/9)**.7,None,'gr' if t<37.8 else 'st',.92,k*2+j+1)
    drops(Zp(36.9),t,36.9,70,(0,0,1),.8,(4,12.),(.012,.05),2.2,6.,5,(.4,.3,.6),.12);q=np.random.RandomState(6)
    for k in range(40):   # drops shaken off her, hanging in the air with her
        b=(t*.7+q.random())%1.;d=q.normal(0,1,3);x=p+d*A([.9,.5,.9])*(.3+b);darts(x[None],nz(d),.05*(1-b)+.01,.012*(1-b)+.003,WH,1.,0,.7) if np.linalg.norm(x-GZ['hc'])>.25 else None
    if a<.5:lines(t,(0,0,1),p,50,a=.85*(1-a/.5),seed=4,deep=.2)
def SHD3_(a):
    try:SHD3.draw(a)
    except Exception:C.fr.add(SHD3.mesh(a))
def geyser_(t,t0,c):geyser(t,t0,c)
def fx10(t,GC,GZ):   # 39.2 - 42: down on the boards, the chain falls, the sea comes over the rail
    grooves_=None;zx=float(Zp(t)[0]);hx0=float(Zp(THT)[0])
    for k,(t0,x0,x1,H,s_,y) in enumerate(((THT,hx0+.4,hx0-3.0,1.15,1,-.30),(THT+.07,hx0+.2,hx0-2.6,.9,2,.75),(41.40,2.2,-3.4,2.3,4,.42),(41.44,2.2,-3.2,1.7,5,-.55),(41.52,2.1,-2.8,1.1,6,-.95))):spraysheet(t,t0,x0,x1,H,s_,y,.62 if k<2 else .80)
    drops(A([hx0,0,.1]),t,THT,130,(-.8,0,1.),.55,(2.,6.5),(.012,.05),.9,9.8,3,(.3,.4,.05),.1,.01);drops(A([1.8,-.2,.1]),t,41.52,120,(-1.,0,.8),.5,(2.,6.5),(.012,.05),.8,9.8,8,(.4,.4,.05),.1,.01)
    c=A([hx0,-.05,.12]);impact(c,t,THT,.95,(-1,0,.5),5);puffd(c,t,THT+.01,16,.17,.8,2.2,.45,(-1.2,0,0),4,'wa');chunk(once('ht',lambda:woodburst(34,71,(hx0,0,.05),(-.8,-.1,1.),4.)),t-THT)
    for i in range(5):h=THT+.10+i*.10;puffd((float(Zp(h)[0]),-.05,.03),t,h,6,.12,.5,1.1,.22,(.5,0,0),80+i,'wa')
    u=eo(t,THT,40.4,2.)
    if u>0:
        for k,(yy,w_,cc,al) in enumerate(((.05,.34,lin('#9c7a55'),.55),(.02,.10,WH,.55),(.24,.05,WH,.5))):
            xa,xb=hx0+.25,hx0+.25-(hx0+.25-float(Zp(41.)[0])+.2)*u;n=16;X=np.linspace(xb,xa,n);w=w_*np.sin(np.linspace(.25,pi*.9,n))**.5*(1+.18*np.sin(X*17+k));V=np.concatenate([np.c_[X,yy-w,np.full(n,.006+.002*k)],np.c_[X,yy+w,np.full(n,.006+.002*k)]]);C.F.put(V,np.r_[cc,al],[(i,i+1,n+i+1) for i in range(n-1)]+[(i,n+i+1,n+i) for i in range(n-1)],0)
    for L in'LR':steamy(GZ[L]['cuff']+A([0,0,.06]),t,40.4+.3*(L=='L'),6,1.,1.2)
    if THT<=t<THT+.4:lines(t,(-1,0,0),(0,0,1),44,a=.8*(1-(t-THT)/.4),seed=2,deep=.15)
    if t>=41.5:lines(t,(-1,0,0),(0,0,1),44,a=.8*sm(t,41.52,41.8),seed=2,deep=.15)
    if GC is None:return
    cu=GC['L']['cuff']
    if t<40.60:loose(t,cu,.6)
    else:
        g=ei(t,40.62,TCL,2.);z=lambda h:h*(1-g)+.02;hx_=cu[0]+.06;links([cu,A([cu[0]+.03,cu[1]-.02,cu[2]*.5+.05]),A([hx_,cu[1]-.05,z(cu[2]*.42)]),A([hx_+.16,cu[1]-.16,z(cu[2]*.25)]),A([hx_+.02,cu[1]-.30,z(cu[2]*.2)]),A([hx_-.22,cu[1]-.26,z(cu[2]*.3)]),A([hx_-.36,cu[1]-.34,z(cu[2]*.3)])]);sparks(A([hx_,cu[1]-.2,.03]),t,TCL,14,(0,-.2,1),1.,(.6,2.2),.3,3,8.,.010,(WH,EH));puffd(A([hx_,cu[1]-.2,.03]),t,TCL,6,.07,.4,.7,.12,(0,0,0),3,'wd')
    x=float(CDX(TLD)[0]);puffd(A([x,0,.03]),t,TLD,14,.14,.7,1.6,.25,(0,0,0),6,'wa');drops(GC['hc']+A([0,0,-.1]),t,TLD+.01,50,(0,-.1,1),.9,(.8,3.4),(.008,.028),.6,9.8,6,(.15,.12,.2),.16,.01)
    for k in range(7):   # he is dripping wet
        a=((t*1.15+k*.37)%1.);p=(GC['L']['el'],GC['R']['el'],GC['hc']+A([0,-.1,-.12]),GC['L']['h'],GC['R']['h'],GC['hip']+A([0,-.15,-.05]),GC['L']['kn'])[k]
        if p[2]-4.9*(a*.6)**2>.02:x_=p+A([0,-.03,-.03-4.9*(a*.6)**2]);darts(x_[None],A([0,0,-1.]),.06,.0075,WH,1.,0,.7)
    for k_,t0_ in enumerate((41.15,41.25,41.35)):drops(GC['hc']+A([0,0,.10]),t,t0_,30,((-1)**k_*.8,-.5,.5),.7,(1.4,3.8),(.006,.020),.5,9.8,k_+20,(.10,.08,.06),.14,.01)
def FX_(GC,GZ,S):
    t=S['t']
    if 34.2<=t<34.56:fistwrap_(GC,1.);return
    f=fx1 if t<5.06 else fx2 if t<8.80 else fx3 if t<14. else fx4 if t<16.2 else fx5 if t<23.2 else fx6 if t<31.2 else fx7 if t<34.2 else fx8 if t<36.8 else fx9 if t<39.2 else fx10;f(t,GC,GZ)
