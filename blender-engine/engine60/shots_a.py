# 0:00 - 0:28
VP1=A([.3,-.9,0]);N1=A([-.79,.615,0]);SW1=A([-.615,-.79,0])   # knight at the clash, direction to the first pillar, side the camera is on
PAC=Chunks(95,21,lambda q,n:np.c_[PA[0]+q.uniform(-.40,.40,n),PA[1]+q.uniform(-.40,.40,n),q.uniform(.95,4.8,n)],lambda q,n,p:np.c_[-1.3*q.uniform(-.2,1.5,n)+1.5+q.normal(0,.6,n),1.3*q.uniform(.1,1.6,n)+1.7+q.normal(0,.6,n),q.uniform(-.5,2.9,n)],(.08,.44),'rub')
PAD_=Chunks(70,22,lambda q,n:np.c_[PA[0]+q.uniform(-.3,.4,n),PA[1]+q.uniform(-.4,.3,n),q.uniform(1.,2.4,n)],lambda q,n,p:np.c_[q.normal(1.6,1.8,n),q.normal(-1.3,1.8,n),q.uniform(.5,4.6,n)],(.04,.20),'rub2')
PBC=Chunks(46,23,lambda q,n:np.c_[np.full(n,PB[0]-.48),PB[1]+q.uniform(-.35,.35,n),q.uniform(.8,1.9,n)],lambda q,n,p:np.c_[-q.uniform(.6,3.6,n),q.normal(0,1.3,n),q.uniform(-.2,2.6,n)],(.04,.24),'rub2')
def ruins(t):   # rubble that has already fallen stays for the rest of the film
    if t>=3.66:C.fr.add(PAC.mesh(t-3.66 if t<6 else 9));C.fr.add(PAD_.mesh(t-3.66 if t<6 else 9))
    if t>=24.62:C.fr.add(PBC.mesh(t-24.62 if t<27 else 9))
    if t>=7.30:cracks(S0,2.1,eo(t,7.30,7.62,2),14,4,.044,hot=max(.95*pulse(t,7.4,.35),.55+.25*math.sin(t*3.1)) if t<58 else .55)
def swordin(G,L,b,x=None):   # greatsword held in fist L, blade along b
    b=nz(b);z=-b;h=G[L];c=h['h']+nz(h['f'])*.050;x=A([1.,0,0]) if x is None else A(x,float);x=nz(x-z*(x@z));return np.stack([x,np.cross(z,x),z],1),c-z*.28
def lean(yaw,a,r=0.):return RZ(yaw)@RX(a)@RY(r)@RZ(-yaw)   # a>0: head goes forward
W1=A([-2.0,-1.70,0]);FW1=nz(A([-.42,.90,0]))
def wrist_mid(G,a='R'):return G[a]['h']
R1=A([PA[0]+N1[0]*1.40,PA[1]+N1[1]*1.40,0])   # where he skids to a knee, just past the pillar he broke
G1=W1+FW1*.62;K0=A([S0[0]+.02,S0[1]+.66,0])
TUM=P(FL=(.22,-.40,.44),FR=(-.18,.10,.26),fpL=.2,fpR=.9,hip=(0,.05,-.06),bend=.55,twist=.30,side=.16,hp=-.35,hr=.18,HL=(.50,-.10,.24),HR=(-.40,-.30,-.02),kL='fist',kR='fist',eL=(1.,.4,-.2),eR=(-1.,.3,-.2),knL=(.4,-1,.3),knR=(-.4,-1,.3),dgL=1,dgR=1)
def bh(t):   # the backhand: loaded across the body, thrown with the whole torso, carried through
    br=V_(W_STAND,FL=(.30,-.30,0),FR=(-.30,.40,0),fyL=.12,fyR=-.62,fpR=.15,hip=(0,.03,-.20),hroll=.04,bend=.12,twist=-.14,hp=.18,hy=.10,HR=(-.56,.08,-.42),HL=(.48,-.24,-.34));ck=V_(br,HL=(-.24,-.46,.02),twist=-.86,side=.10,hy=.80,hp=.06,bend=.20,hip=(-.07,.08,-.27),fL=(-1,-.2,.2),nL=(.1,1.,.1),eL=(1.,-.5,.1));ct=V_(br,HL=(.16,-.68,.12),HR=(-.54,.12,-.44),twist=.02,hy=.06,bend=.24,hip=(.0,-.12,-.24),FL=(.28,-.40,0),FR=(-.28,.42,.02),fpR=.5,fL=(.5,-.75,.2),nL=(.75,.6,.0),eL=(.9,.5,-.6));sw=V_(br,HL=(.76,-.14,.10),HR=(-.50,.14,-.44),twist=.50,side=-.10,hy=-.44,hp=.04,bend=.10,hip=(.06,-.10,-.20),FL=(.26,-.34,0),FR=(-.28,.40,.02),fpR=.6,fL=(.8,-.4,.2),nL=(.3,1.,.0),eL=(.8,.8,-.6));ft=V_(sw,HL=(.74,.06,-.02),twist=.62,hy=-.44,bend=.12)
    return pk(t,[(0,V_(br,bend=-.10,hip=(0,.10,-.12))),(.10,V_(br,bend=.02,hip=(0,.08,-.16))),(1.70,br),(1.95,V_(br,twist=-.30,hy=.30)),(2.34,ck),(2.47,V_(ck,twist=-.96,hip=(-.08,.10,-.30))),(2.5833,ct,'i'),(2.6333,ct),(2.76,sw,'o'),(2.90,ft),(3.10,ft)])
def part1(t,S):
    if t<2.47:   # ---- diving in head first, both blades grind down the crimson plate and bounce off
        fv=A([-.93,.36,0]);yv=yw(*fv[:2]);u=eo(t,0,1.75,1.5);b=bk(t,1.80,2.12,1.0);hang=ei(t,2.0,2.47,1.6)
        S['V']=breathe(fig(bh(t),t,VP1,yv,wind=(-.10,.10,.02)),t,.6);S['V']['eyeo']=1.-.25*sm(t,.1,.6);S['sword']=lambda G:swordin(G['V'],'R',A([.45,.34,-.95]),SW1)
        chest=VP1+fv*.33+A([0,0,1.58]);dn=A([0,0,.20-.34*u]);yr=yw(-fv[0]*.9-.10,-fv[1]*.9-.36);ang=lp([1.50-.16*u],[.30],cl(b))[0]-.25*hang-.35*pulse(t,2.02,9)*(t>2.02)
        ctr=lp(chest+fv*(1.00-.04*u)+A([0,0,.50-.24*u]),VP1+fv*1.30+A([0,0,2.10]),b)+A([0,0,-.36*hang])-fv*.06*hang
        dv=P(FL=(.18,.34,.42),FR=(-.13,-.06,.52),fpL=1.0,fpR=.6,hip=(0,0,0),bend=-.10,twist=.16,side=.05,hp=.62,hy=-.10,HL=(.16,-.42,.12),HR=(-.14,-.44,.16),kL='fist',kR='fist',eL=(1.,.1,.3),eR=(-1.,.1,.5),knL=(.35,-1,.2),knR=(-.35,-1,.1),dgL=1,dgR=1)
        rb=V_(dv,HL=(.50,-.06,.34),HR=(-.46,-.02,.42),bend=-.22,twist=-.18,hp=.14,FL=(.20,-.40,.40),FR=(-.16,.10,.34),fpL=.3,fpR=.8,eL=(1.,.6,-.2),eR=(-1.,.6,-.2));gd=V_(dv,FL=(.16,.10,.22),FR=(-.14,.42,.42),fpL=.4,fpR=.8,bend=.24,twist=-.12,hp=.02,HL=(.16,-.36,.12),HR=(-.14,-.38,.06),eL=(1.,.2,-.5),eR=(-1.,.2,-.5))
        q=fig(mixp(mixp(dv,rb,b),gd,hang),t,ctr,yr,lean(yr,ang,.10*(1-cl(b))),(.12,-.16,.10),(0,0,.98))
        if b<.98:
            for L,o,dz in(('L',-.12,-.03),('R',.12,.08)):w=chest+fv*.22+SW1*(o*-1*.9)+dn+A([0,0,dz+.06]);h0=q['xf'][0]@rig.body(cast.RV,dict(q,wL=None,wR=None))[L]['h']+q['xf'][1];reach(q,L,lp(w,h0,cl(b)))
        S['R']=q;S['dgf']=1.5;k=sm(t,0,1.7);z=sm(t,1.75,2.3);S['cam']=(chest+SW1*(3.70-.55*k+.55*z)+N1*(.62+.05*k)+A([0,0,-.80+.16*k]),chest+N1*(.56-.04*k+.06*z)+A([0,0,.20-.06*k+.10*z]),lp(51,47,k));S['roll']=18-6*sm(t,1.7,2.47)
        S['light']=dict(r2='#8B5CF6',r2k=.75,sh=0);S['skip']=[(-1,-1.2)]
        def fx_(GR,GV,S):
            w=clock(t);n=nz(fv+SW1*.35)
            if t<1.82:
                for L in'LR':
                    p=GR[L]['tip'];p=chest+SW1*((p-chest)@SW1)+A([0,0,(p-chest)[2]])+fv*.02;stream(p,n*.8+A([0,0,.55]),w*1.6,64,(1.5,6.5),.55,.55,3 if L=='L' else 4,.011,(EH,WH,EM,VC));star(p+SW1*.05,.12+.03*math.sin(t*90),VI,7,t*9,.24,1,0,.05,int(t*30));star(p+SW1*.05,.07+.02*math.sin(t*70),WH,6,-t*7,.28,1,0,.09,int(t*30)+5)
                sparks(chest+n*.05,w+.10,0,70,n+A([0,0,.35]),.95,(2,9),.9,7,4.,.014)
            if t>=1.80:sparks(chest+n*.05,t,1.80,46,n+A([0,0,.3]),.8,(2,8),.55,9);flash(chest+SW1*.10,.42,1-cl((t-1.80)/.12),(WH,VI,INKC),3)
            lines(w*3,n,chest,26,a=.55,seed=3)
        S['fx']=fx_;return
    if t<3.62:   # ---- the armoured backhand lands; he tumbles the length of the hall
        fv=A([-.90,.44,0]);yv=yw(*A([-.93,.36,0])[:2]);S['V']=fig(bh(t),t,VP1,yv,wind=(-.16,.12,.02));S['sword']=lambda G:swordin(G['V'],'R',A([.45,.34,-.95]),SW1)
        g=cl((t-2.63)/(3.66-2.63)) if t>2.63 else 0;p0=VP1+fv*1.24+A([0,0,1.68]);p1=A([PA[0],PA[1],0])-N1*.60+A([0,0,1.56]);ctr=lp(p0+A([0,0,.06*(1-sm(t,2.47,2.60))]),p1,g)+A([0,0,.46*math.sin(pi*g)]);yr=yw(-fv[0],-fv[1]-.30)
        gd=P(FL=(.16,.10,.22),FR=(-.14,.42,.42),fpL=.4,fpR=.8,bend=.24,twist=-.12,hp=.02,HL=(.16,-.36,.12),HR=(-.14,-.38,.06),kL='fist',kR='fist',eL=(1.,.2,-.5),eR=(-1.,.2,-.5),dgL=1,dgR=1);hit=V_(R_THROWN,dgL=1,dgR=1,kL='fist',kR='fist',bend=.95,hp=.45)
        q=pk(t,[(2.47,gd),(2.60,gd),(2.70,hit,'o'),(3.0,TUM),(3.62,V_(TUM,bend=.75,HL=(.44,.10,.10)))]);S['R']=fig(flail(q,t,.8*sm(t,2.62,2.72)),t,ctr,yr,lean(yr,.05-(2*pi+1.15)*g**.92,.62*sm(t,2.75,3.6)),(.9*sm(t,2.62,2.72)+.05,-.65*sm(t,2.62,2.72),.05),(0,0,.98))
        if t<2.95:mid=VP1+fv*.72+A([0,0,1.55]);S['cam']=(mid+SW1*3.75+N1*.75+A([0,0,-.62]),mid+N1*(-.10+1.9*ei(t,2.64,2.95,2))+A([0,0,.02]),49);S['roll']=11-4*pulse(t,2.6,6)*(t>2.6);S['skip']=[(-1,-1.2)]
        else:S['cam']=(ctr+SW1*3.1+N1*.75+A([0,0,-.30]),ctr+N1*.16,46);S['roll']=-9;S['skip']=[(-1,-1.2)]
        S['light']=dict(sh=0)
        def fx_(GR,GV,S):
            hp_=lp(GV['L']['h'],GR['ch'],.5)
            if 2.48<t<2.72:slash(VP1+A([0,0,1.60]),fv,SW1,1.0,1.4-2.4*sm(t,2.48,2.61),-.40,.26*(1-sm(t,2.62,2.72)),1.,CR,L_('#ffd0c0'))
            if t>=2.58:flash(hp_,.62,1-cl((t-2.63)/.13),(WH,CR,INKC),5);sparks(hp_,t,2.58,50,N1+A([0,0,.2]),.7,(3,11),.5,12,5.,.012,(EH,WH,CR));shockwave(hp_,t,2.60,1.3,.34,.30,ASH,1.,26,8,N1)
            if t>2.66:lines(t,N1,ctr,64,a=.8,seed=5)
        S['fx']=fx_;return
    if t<4.899:   # ---- shoulder first through the basalt pillar, one more roll, then a long skid on one knee
        a=t-3.66;im=A([PA[0],PA[1],1.50]);tr=-.60+1.55*(1-math.exp(-max(0,a)*3.4)) if a>0 else -.60-4.1*(-a);yr=yw(-N1[0],-N1[1]);z=max(.46,1.56+.5*max(0,a)-5.2*max(0,a-.04)**2);ctr=A([PA[0]+N1[0]*tr,PA[1]+N1[1]*tr,z]);land=4.13
        hitp=P(FL=(.26,-.20,.30),FR=(-.22,.16,.30),hip=(0,.05,-.08),bend=-.20,twist=.65,side=.40,hp=.25,hr=.25,HL=(.46,.10,.02),HR=(-.42,-.10,.20),kL='fist',kR='fist',fpL=.4,fpR=.7,dgL=1,dgR=1);kn_=V_(R_KNEEL,bend=.96,hp=-.50,HL=(.34,-.34,-.46),side=.12);kn2=V_(R_KNEEL,bend=.72,hp=-.18,HL=(.36,-.30,-.42))
        pp=pk(t,[(3.62,TUM),(3.68,hitp,'o'),(3.80,hitp),(4.0,V_(TUM,bend=.95,HL=(.34,-.36,.02))),(4.20,kn_),(4.50,V_(kn_,bend=.90)),(4.90,kn2)])
        q=fig(flail(pp,t,.6*(1-sm(t,3.9,4.1))),t,ctr,yr,lean(yr,-(2*pi+1.15)-(2*pi-1.15)*sm(t,3.64,4.22),.62*(1-sm(t,3.7,4.1))),(.5,-.4,.05),(0,0,.98));sk=.98+.42*eo(t,land,4.78,2.4);g_=fig(pp,t,(PA[0]+N1[0]*sk,PA[1]+N1[1]*sk,0),yr,wind=(.3*(1-sm(t,4.2,4.7)),-.2,.03));q['xf']=blendx(q['xf'],g_['xf'],sm(t,4.02,4.22));S['R']=q
        f_=sm(t,3.75,4.4);S['cam']=(im+SW1*(4.1-.5*sm(t,3.7,4.9))+N1*(-.35+.55*f_)+A([0,0,-1.02]),im+N1*(-.05+1.05*f_)+A([0,0,.06-.66*sm(t,3.8,4.6)]),50-5*eo(t,3.66,4.4));S['skip']=[(-1,-1.2)];S['roll']=-7+6*sm(t,3.7,4.8);S['light']=dict(sh=0)
        def fx_(GR,GV,S):
            if a>=0:
                flash(im,.9,1-cl(a/.13),(WH,EH,INKC),8);sparks(im,t,3.66,70,N1+A([0,0,.4]),.9,(3,11),.7,14);dust(A([PA[0],PA[1],1.0]),t,3.66,20,.17,1.0,2.0,1.2,N1*.6,4,'du3');dust(A([PA[0],PA[1],.1]),t,3.95,14,.15,1.0,2.0,.3,(0,0,0),9,'du3');spikes(A([PA[0],PA[1],1.5]),t,3.66,1.25,18,.30,.5,DUST,2)
                if t>land:p=GR['R']['kn'] if 'kn' in GR['R'] else ctr;p=A([ctr[0],ctr[1],0]);dust(p,t,land,12,.13,.7,1.2,.25,N1*.5,6,'du2');stream(A([PA[0]+N1[0]*(sk+.20),PA[1]+N1[1]*(sk+.20),.03]),-N1+A([0,0,.45]),t,int(34*(1-sm(t,4.5,4.8))),(1,4),.45,.35,5,.008) if t<4.78 else None
                lines(t,N1,im,26,a=.7*(1-cl(a/.4)),seed=8)
            ruins(t);lensdebris((t-4.62)/.52)
        S['fx']=fx_;return
    if t<9.50:   # ---- the knight walks out of the ash, turns his back on him, and gives up his sword
        slam=7.30;y0=yw(*FW1[:2])
        if t<6.05:
            d0=1.7*(1-sm(t,4.80,5.70));pos=W1+A([.10,-1.0,0])*d0*.80;ph=(1.7-d0)*pi/.72+.4;p=walk(ph,.38,.15,HR=(-.52,-.02,-.50),hp=.18);p=mixp(p,V_(W_STAND,HR=(-.52,-.02,-.50),hp=.26,hy=-.10,hip=(.05,0,-.10)),sm(t,5.45,5.75));p=mixp(p,V_(W_STAND,HR=(-.50,-.10,-.46),twist=.55,hy=-.70,hp=.05,hip=(-.05,0,-.10)),sm(t,5.74,6.05));S['V']=fig(p,t,pos,y0+.9*ei(t,5.72,6.10,2),wind=(.26,.10,.03));S['sword']=lambda G:swordin(G['V'],'R',nz(A([.55,-.55,-.80])),(0,1,0))
        else:
            # one heavy, readable move: both hands on the grip, up over the head, tip straight down, drive it in
            gk=[(6.05,A([S0[0]-.30,S0[1]+.18,.98])),(6.42,A([S0[0]-.10,S0[1]+.10,1.34])),(6.82,A([S0[0]+.02,S0[1]+.10,2.02])),(7.04,A([S0[0]+.02,S0[1]+.12,2.10])),(slam,A([S0[0],S0[1],SWZ]),'i')];gp=kf(t,gk) if t<slam else A([S0[0],S0[1],SWZ]);bk_=[(6.05,A([.42,-.62,-.66])),(6.42,A([.90,-.40,-.16])),(6.82,A([.02,.0,-1.])),(slam,A([0,0,-1.]))];bd=nz(kf(t,bk_));xx=nz(lp((0,1.,0),(math.cos(SWA),math.sin(SWA),0),sm(t,6.35,6.80)))
            z_=-bd;x_=nz(xx-z_*(xx@z_));Rs=np.stack([x_,np.cross(z_,x_),z_],1);S['sword']=(Rs,gp) if t<slam else 'plant'
            lo_=V_(W_STAND,FL=(.32,-.26,0),FR=(-.32,.26,0),fyL=.30,fyR=-.45,hip=(0,.02,-.18),bend=.30,twist=.10,hp=-.02,hy=0,HL=(.16,-.50,-.30),HR=(-.16,-.50,-.30));up=V_(lo_,hip=(0,-.02,-.02),bend=-.20,twist=.0,hp=.18,fpL=.12,fpR=.30,FR=(-.32,.24,.02),HL=(.12,-.40,.40),HR=(-.12,-.40,.40));dn=V_(lo_,FL=(.38,-.34,0),FR=(-.38,.30,0),hip=(0,-.06,-.52),bend=.66,hp=-.24,knL=(.6,-1,0),knR=(-.7,-1,0))
            r=sm(t,8.02,9.12);w8=1-sm(t,7.66,7.98);p=pk(t,[(6.05,lo_),(6.42,V_(lo_,bend=.14,hip=(0,.03,-.14))),(6.82,up),(7.04,V_(up,bend=-.30,hip=(0,.03,-.01))),(slam,dn,'i'),(7.62,V_(dn,bend=.60,hip=(0,-.05,-.46))),(8.02,V_(W_STAND,hp=.05,bend=.12,HL=(.46,-.24,-.40),HR=(-.46,-.24,-.40))),(9.5,V_(W_BRAWL,hp=.04))])
            if t>8.10:wk=walk((t-8.10)*pi/.56+.3,.34,.13,bend=.14,HL=(.48,-.14,-.44),HR=(-.48,-.14,-.44));p=mixp(p,wk,sm(t,8.06,8.24)*(1-sm(t,8.96,9.30)))
            pos=lp(K0,G1,r);yv=(y0+2*pi if y0<-0 else y0)*0+kf(t,[(6.05,[0.]),(7.98,[0.]),(8.86,[y0])])[0];S['V']=q=fig(p,t,pos,yv,wind=(.18+.35*pulse(t,slam,2.),.16+.35*pulse(t,slam,2.),.03))
            if w8>0:
                fd=nz(A([gp[0]-pos[0],gp[1]-pos[1],0]))
                for L,h_ in(('R',.36),('L',.17)):h0=q['xf'][0]@rig.body(cast.VK,dict(q,wL=None,wR=None))[L]['h']+q['xf'][1];reach(q,L,lp(h0,gp+z_*h_-fd*.055,w8));grip(q,L,bd,fd) if w8>.4 else None
        kn=pk(t,[(4.90,V_(R_KNEEL,bend=.72,hp=-.18,HL=(.36,-.30,-.42))),(5.25,V_(R_KNEEL,bend=.92,hp=-.48,HL=(.20,-.34,-.16))),(6.05,V_(R_KNEEL,HL=(.16,-.30,-.14),bend=.60,hp=.02)),(8.2,V_(R_KNEEL,bend=.50,hp=.05)),(8.75,V_(R_GUARD,bend=.50,hip=(.02,0,-.30))),(9.5,R_GUARD)]);cg=(pulse(t,5.22,7)-pulse(t,5.32,7)+pulse(t,5.56,7)-pulse(t,5.66,7))*.9;kn['bend']+=cg*.3;kn['hp']-=cg*.3
        rp=kf(t,[(4.9,R1),(8.3,R1),(8.9,A([-4.70,1.75,0])),(9.5,A([-3.60,1.05,0]))]);yr=yw(*(W1-rp)[:2]);S['R']=breathe(fig(kn,t,rp,yr,wind=(.10,.14,.02)),t,1.5,5.)
        if t<6.05:u=sm(t,4.90,6.05);S['cam']=(lp((-5.50,6.05,1.95),(-5.40,5.70,1.82),u),lp((-2.95,-1.2,1.05),(-3.00,-1.2,1.12),u),lp(47,43,u));S['roll']=lp(-6,-1,u);S['skip']=[(-1,5.8),(-1,9.3)]
        elif t<8.10:u=sm(t,6.05,6.9);v=ei(t,7.02,slam,2.);S['cam']=(lp((-3.95,-5.55,.72),(-3.70,-5.30,.42),u)+A([.12,.18,0])*v,lp((-1.98,-2.62,1.30),(-1.98,-2.60,1.62),u)-A([0,0,.62])*v,lp(50,54,u)-5*v);S['roll']=lp(-5,4,u)-7*v;S['skip']=[(-1,-4.7),(-1,-8.2)];S['side']=1
        else:u=sm(t,8.10,9.5);S['cam']=(lp((-1.20,-5.05,.42),(-1.00,-4.80,.66),u),lp((-2.15,-2.4,1.15),(-2.30,-1.5,1.34),u),lp(52,47,u));S['roll']=lp(5,1,u);S['side']=1
        S['light']=dict(sh=4.,pts=[(A([S0[0],S0[1],.25]),'#FF6B00',2.3,.55*pulse(t,slam,1.1)+.18)] if t>=slam else [])
        def fx_(GR,GV,S):
            ruins(t);w=clock(t)
            if t<5.15:lensdebris((t-4.62)/.52)   # the wall clears onto the new scene
            if t<6.05:
                ash(w*2.2,GV['hc']*A([1,1,0])+A([0,0,1.3]),(2.4,2.4,1.7),90,.026,15);embers(w*1.4,GV['hc']*A([1,1,0])+A([0,0,1.1]),(1.3,1.3,1.4),90,.014,1.4,16)
                for k,ts in enumerate((5.02,5.28,5.66)):q_=W1+A([.10,-1.,0])*1.36*(1-sm(ts,4.80,5.70));dust(A([q_[0]+(.2 if k%2 else -.2),q_[1],0]),t,ts,7,.10,.6,.9,.16,(0,0,0),k+3,'du2')
            if t>=slam:
                q=A([S0[0],S0[1],.03]);flash(q+A([0,0,.10]),.60,1-cl((t-slam)/.12),(WH,EH,INKC),3);sparks(q,t,slam,90,(0,0,1),.75,(3,10),.8,31);spikes(q,t,slam,1.9,20,.42,1.1,DUST,3);dust(q,t,slam,18,.14,1.0,2.6,.4,(0,0,0),12,'du1');shockwave(q,t,slam,4.2,.55,.34,DUST,1.,46,5);PLC(t,slam)
                if t<7.9:lines(t,A([0,0,1.]),q,34,a=.7*(1-sm(t,7.4,7.7)),seed=12)
            for k,ts in enumerate((8.62,9.10)):
                if t>ts:dust(A([lp(K0,G1,sm(ts,8.02,9.12))[0]+(.2 if k else -.2),lp(K0,G1,sm(ts,8.02,9.12))[1],0]),t,ts,7,.11,.6,.9,.16,(0,0,0),k+8,'du2')
        S['fx']=fx_;return
    if t<15.0:
        pV=W1+FW1*.62;y0=yw(*FW1[:2]);rp=A([-3.02,1.22,0]);S['sword']='plant';S['light']=dict(sh=3.)
        w=t;bk_=max(0.,math.sin((t-11.62)*2*pi*1.55-pi/2))**1. if t>11.62 else 0.
        # weight drops into the back leg, lead shoulder 25 degrees off the lens, lead fist low, chin tucked behind it
        br=V_(W_BRAWL,FL=(.24,-.50,0),FR=(-.32,.42,0),fyL=.10,fyR=-.85,fpR=.10,hip=(-.05,.07,-.31),hroll=.07,tilt=.10,bend=.30,side=.07,twist=-.50,hy=.44,hp=-.12,hr=.05,HL=(.16,-.54,-.36),HR=(-.24,-.30,.02),eL=(1.,.5,-.5),eR=(-1.,.4,-.5));be=V_(br,HL=(.12,-.64,-.20),fL=(-.05,-.75,.66),nL=(0.,.66,.75),eL=(.9,.3,-.8),hp=-.06)
        p=pk(t,[(9.5,V_(W_BRAWL,hp=.04)),(10.65,V_(W_STAND,bend=.02,twist=.15,HL=(.44,-.20,-.34),HR=(-.46,-.10,-.40))),(11.02,br,'i'),(11.36,V_(br,hip=(-.05,.07,-.27))),(11.62,be,'o'),(12.62,V_(be,bend=.34,hy=.40)),(14.3,br),(15.,V_(br,HL=(.20,-.56,-.14)))])
        if t>11.45:k_=sm(t,11.45,11.62);p['kL']=((.30+2.0*bk_)*k_+1.6*(1-k_),(.36+2.1*bk_)*k_+1.6*(1-k_),4.3,4.4)
        S['V']=breathe(fig(p,t,pV,y0,wind=(.16,.16,.02)),t,1.);S['V']['eyeo']=1.+1.0*pk_(t,9.85,10.05,10.65)-(.25 if t<9.8 else 0)
        rg=pk(t,[(9.5,R_GUARD),(10.65,V_(R_GUARD,bend=.36,hip=(.02,0,-.24))),(12.62,R_GUARD),(14.45,V_(R_GUARD,hp=-.22,HL=(.20,-.36,-.02),HR=(-.24,-.34,-.06))),(14.66,V_(R_GUARD,HL=(.30,-.30,.02),HR=(-.32,-.26,-.02),bend=.34,hp=-.30,hip=(.02,0,-.24)),'o'),(14.86,V_(R_GUARD,bend=.50,hp=-.46,hip=(0,.05,-.32),HL=(.36,-.10,-.10),HR=(-.38,-.06,-.14))),(15.02,V_(R_GUARD,bend=.62,hp=-.50,hip=(0,-.24,-.26)),'i')]);yr=yw(1.02,-2.3);S['R']=breathe(fig(rg,t,rp,yr,wind=(.10,.16,.02)),t,1.2,3.4)
        if t<10.65:
            G_=rig.body(cast.VK,dict(S['V']));R_,T_=S['V']['xf'];hc=R_@G_['hc']+T_;HMw=R_@G_['HM'];u=sm(t,9.5,10.65);S['cam']=(hc+HMw@A([.16-.26*u,-1.18+.30*u,-.20+.10*u]),hc+HMw@A([.0,-.05,.045]),24);S['roll']=lp(-8,3,u);S['light']=dict(sh=1.2,r2k=.8,rk=1.);S['shk']=.35
        elif t<12.62:
            u=sm(t,10.65,12.62);bk0=nz(rp-pV);sd=A([-bk0[1],bk0[0],0]);S['cam']=(rp+bk0*(1.02-.16*u)-sd*(.60)+A([0,0,1.62-.02*u]),pV+A([0,0,1.50])+sd*.05,lp(42,35,u));S['roll']=lp(4,-3,u);S['skip']=[(-1,2.3)]
        else:
            G_=rig.body(cast.RV,dict(S['R']));R_,T_=S['R']['xf'];hc=R_@G_['hc']+T_;f=nz(A([math.sin(yr),-math.cos(yr),0]));sd=A([-f[1],f[0],0]);u=sm(t,12.62,14.7);S['cam']=(hc+f*(1.72-.42*u)+sd*(.62-.40*u)+A([0,0,-.22-.06*u]),lp(hc,rp+A([0,0,1.36]),.35)+A([0,0,-.09])+f*.06,lp(37,33,u));S['roll']=lp(-5,5,u);S['light']=dict(sh=1.6,r2='#8B5CF6',r2k=.8*sm(t,14.3,14.6)+.3)
        def fx_(GR,GV,S):
            ruins(t);w=clock(t)
            if t<10.65:
                for e in(-1,1):p=GV['hc']+GV['HM']@A([e*.060,-.170,.018]);k=pk_(t,9.85,10.05,10.65);glow(p,.045*k,AM,.5) if k>.02 else None
                embers(w*1.3,GV['hc'],(.6,.6,.7),36,.007,.5,44)
            elif t<12.62:
                for L,k in(('L',3),('R',4)):q_=GV[L]['sole'];dust(A([q_[0],q_[1],0]),t,10.98,8,.11,.6,1.,.16,(0,0,0),k,'du2');sparks(A([q_[0],q_[1],.03]),t,10.98,12,(0,0,.6),.9,(1.,3.),.3,k,6.,.007)
                embers(w,pV+A([0,0,1.2]),(1.1,1.1,1.5),50,.012,1.1,45)
            else:
                for L in'LR':
                    k=pk_(t,14.38,14.52,15.0)
                    if k>.02 and 'tip' in GR[L]:p=GR[L]['tip'];star(p,.20*k,VI,4,t*2,.10,1,0,.03,1,0);star(p,.12*k,WH,4,t*2,.12,1,0,.05,1,0)
                if t>14.6:lines(t,nz(A([1.,-2.3,0])),GR['hc'],40,(1.5,1.5),(.5,1.6),.007,WH,.8*sm(t,14.6,14.8),4,14.,6.,0,.42)
        S['fx']=fx_;return
    part1b(t,S)
def pk_(t,a,b,c):return sm(t,a,b)*(1-sm(t,b,c)*.55)
SLC=Chunks(34,41,lambda q,n:np.c_[S0[0]+q.normal(0,.16,n),S0[1]+q.normal(0,.16,n),q.uniform(.02,.1,n)],lambda q,n,p:np.c_[(p[:,0]-S0[0])*9,(p[:,1]-S0[1])*9,q.uniform(1.2,4.6,n)],(.03,.17),'rub')
def PLC(t,t0):C.fr.add(SLC.mesh(t-t0 if t<11 else 9))
FC=A([-2.18,-.05,0])
def part1b(t,S):
    S['sword']='plant'
    if t<20.0:   # ---- triple slash, slipped twice, caught once
        VQ=A([-2.05,-.80,0]);g1=W1+FW1*.62;vp=kf(t,[(15.,g1),(15.50,g1),(15.74,g1+A([.26,-.10,0])),(16.35,g1+A([.18,-.16,0])),(16.62,g1+A([-.16,-.34,0])),(17.25,g1+A([-.06,-.14,0])),(18.1,VQ),(18.5,VQ+A([0,.10,0]))])
        s1=V_(W_BRAWL,side=.40,tilt=-.10,twist=.10,bend=-.26,hy=-.05,hp=.20,hip=(.18,.20,-.30),FL=(.26,-.34,0),FR=(-.30,.50,0),HL=(.42,-.30,-.30),HR=(-.36,-.36,-.06));s2=V_(W_BRAWL,side=-.36,tilt=.20,twist=-.60,bend=.62,hip=(-.20,.02,-.56),HL=(.30,-.44,.02),HR=(-.34,-.34,-.02),hy=.45,hp=-.30,FL=(.30,-.44,0),FR=(-.36,.42,.02),fpR=.5,knL=(.5,-1,0),knR=(-.7,-1,0));jb=V_(W_BRAWL,HR=(-.02,-.66,.06),HL=(.34,-.26,.02),twist=.72,tilt=.20,bend=.30,side=-.08,hip=(0,-.30,-.30),FL=(.26,-.62,0),FR=(-.28,.50,.02),fpR=.85,hy=-.62,eR=(-1.,.2,.2));ct=V_(W_BRAWL,HL=(.20,-.56,.14),HR=(-.34,-.40,-.16),twist=-.18,hy=.10,tilt=.08,bend=.12,hip=(0,-.06,-.16),FL=(.26,-.46,0),hp=.12)
        yr0=yw(.35,-1.);WB=V_(W_BRAWL,hip=(0,.04,-.28),bend=.30,tilt=.08);p=pk(t,[(15.,WB),(15.50,WB),(15.69,s1,'o'),(15.86,s1),(16.14,WB),(16.40,WB),(16.60,s2,'o'),(16.74,s2),(16.98,V_(WB,twist=-1.0,hy=.85,HR=(-.46,.10,-.02),hip=(-.04,.14,-.32))),(17.18,jb,'i'),(17.36,jb),(17.85,WB),(18.22,WB),(18.48,ct,'o'),(20.,V_(ct,bend=.16,hp=.20))]);yv=yw(-.35-.10*math.sin((t-15)*1.7),.94);S['V']=fig(p,t,vp,yv,wind=(.20,.18,.02))
        r0=A([-3.02,1.22,0]);rp=kf(t,[(15.,r0),(15.46,A([-2.58,.10,0]),'l'),(15.76,A([-2.44,-.06,0]),'o'),(16.32,A([-2.90,.12,0])),(16.66,A([-2.52,-.14,0]),'o'),(17.10,A([-2.40,.06,0])),(17.28,A([-2.86,.26,0]),'o'),(17.85,A([-2.62,.62,0])),(18.42,A([-2.38,.20,0]),'i'),(18.52,A([-2.38,.18,0])),(20.,A([-2.36,.16,0]),'l')])
        d_=vp-rp;yr=yw(d_[0],d_[1]);w1=V_(R_GUARD,HR=(-.46,.16,.12),HL=(.24,-.36,-.06),twist=-1.05,side=-.10,tilt=-.06,hy=.95,bend=.06,hip=(-.05,.14,-.26),FL=(.16,-.40,0),FR=(-.18,.36,0));h1=V_(R_GUARD,HR=(.10,-.46,.02),HL=(.42,.18,-.18),twist=1.0,side=.12,tilt=.30,hy=-.90,bend=.26,hip=(.02,-.30,-.34),FL=(.18,-.66,0),FR=(-.18,.44,.03),fpR=.95,fpL=0);w2=V_(R_GUARD,HL=(.06,-.16,-.42),HR=(-.34,.06,-.16),twist=-1.0,side=-.14,hy=.85,bend=.52,tilt=.10,hip=(-.04,.08,-.46),FL=(.20,-.36,0),FR=(-.20,.36,0));h2=V_(R_GUARD,HL=(.34,-.40,.26),HR=(-.42,.20,-.16),twist=.85,side=.10,hy=-.70,bend=-.04,tilt=.22,hip=(.0,-.26,-.18),FL=(.16,-.60,0),FR=(-.18,.40,.03),fpR=.9);dk=V_(R_GUARD,bend=.70,side=.40,tilt=.12,hip=(.16,.06,-.46),hp=-.40,HL=(.20,-.30,.04),HR=(-.26,-.26,-.02),twist=.25,FL=(.26,-.38,0),FR=(-.22,.40,0))
        w3=V_(R_GUARD,HR=(-.30,.18,.38),HL=(.28,-.36,-.08),twist=-.92,hy=.80,bend=-.18,tilt=-.08,hip=(0,.12,-.14),FL=(.15,-.44,.05),FR=(-.17,.38,0),eR=(-1.,.6,.4));h3=V_(R_GUARD,HR=(-.02,-.44,.18),HL=(.40,.06,-.14),twist=.44,hy=-.34,bend=.20,tilt=.22,hip=(0,-.20,-.18),FL=(.17,-.54,0),FR=(-.17,.42,.02),fpR=.95);cght=V_(h3,bend=.04,tilt=.06,hp=.12,hip=(0,-.08,-.10),HL=(.42,-.04,-.10))
        p=pk(t,[(15.46,w1),(15.54,V_(w1,twist=-1.12)),(15.74,h1,'i'),(15.92,h1),(16.36,w2),(16.46,V_(w2,hip=(-.04,.10,-.50))),(16.64,h2,'i'),(16.84,h2),(17.06,V_(R_GUARD,bend=.3)),(17.24,dk,'o'),(17.42,dk),(17.86,w3),(18.18,V_(w3,twist=-1.02)),(18.44,h3,'i'),(18.54,h3),(18.95,cght,'o'),(20.,V_(cght,bend=.0,hp=.16))])
        if t<15.46:p=mixp(run(8.5*(t-15.)+1.2,.62,dgL=1,dgR=1,HL=(.30,.30,-.26),HR=(-.32,.28,-.20)),w1,sm(t,15.30,15.46))
        S['R']=q=fig(p,t,rp,yr,wind=(-.18,.24,.03));cp_=vp+nz(rp-vp)*.62+A([0,0,1.66])
        if t>18.30:
            u=ei(t,18.30,18.50,1.6) if t<18.5 else 1;Rq,Tq=q['xf'];h0=Rq@rig.body(cast.RV,dict(q,wL=None,wR=None))['R']['h']+Tq;w_=lp(h0,cp_,u);reach(q,'R',w_);v=S['V'];Rv,Tv=v['xf'];h1_=Rv@rig.body(cast.VK,dict(v,wL=None,wR=None))['L']['h']+Tv;n_=nz(vp-rp);tw=cp_+n_*.02+A([0,0,-.11]);reach(v,'L',lp(h1_,tw,sm(t,18.36,18.5)))
            if t>18.42:grip(v,'L',(0,0,1.),-n_);v['kL']=(3.0,3.1,3.2,3.3)
        S['dgf']=.8;a=math.radians(-62+150*sm(t,15.0,18.45)) if t<18.5 else 0
        if t<18.5:c_=lp(vp,rp,.48)+A([0,0,1.16+.14*sm(t,17.4,18.4)]);rr=3.95-.55*sm(t,17.6,18.5);S['cam']=(c_+A([math.cos(a)*rr,math.sin(a)*rr,.02-.35*math.sin((t-15)*.9)]),c_,50);S['roll']=-10*math.cos((t-15)*1.1);S['skip']=[(-1,-1.2)];S['side']=1
        else:
            u=sm(t,18.5,20.);n_=nz(vp-rp);sd=A([n_[1],-n_[0],0]);sd=-sd;hd=rp+A([0,0,1.50]);S['cam']=(lp(cp_+sd*3.25+n_*.12+A([0,0,-.42]),hd+sd*1.15+n_*.62+A([0,0,-.14]),u),lp(cp_+A([0,0,-.08])+n_*.06,hd+n_*.17+A([0,0,.02]),u),lp(44,40,u));S['roll']=lp(-12,-4,u);S['skip']=[(-1,-1.2)];S['side']=1
        S['light']=dict(sh=3.,r2='#8B5CF6',r2k=.6)
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.30);fw=nz(vp-rp);sd=A([-fw[1],fw[0],0]);Z_=A([0,0,1.]);ch=rp+A([0,0,1.22])
            for ts,x,y,z0,rad,a0,a1,w_ in((15.60,-sd,fw,.10,.80,-.4,2.2,.10),(16.50,nz(-Z_*.8+sd*.5),fw,-.10,.80,-.4,2.2,.10),(18.24,nz(Z_*.9-sd*.3),fw,.18,.78,-.7,1.15,.09)):
                e=sm(t,ts,ts+.14);f=1-sm(t,ts+.10,ts+.26)
                if t>ts and f>.02:slash(ch+Z_*z0+fw*.10,x,y,rad,a0+(a1-a0)*max(0,e-.75*(1-f)-.55),a0+(a1-a0)*e,w_*f,1.)
            for ts in(15.72,16.62):sparks(ch+fw*.8,t,ts,22,fw,.8,(2,6),.35,int(ts*10),5.,.009,(VC,VI,WH))
            for ts,p in((15.40,rp),(15.76,rp),(16.62,rp),(17.18,vp),(17.28,rp),(18.44,rp)):dust(A([p[0],p[1],0]),t,ts,8,.11,.5,.9,.18,(0,0,0),int(ts*7),'du2')
            if 17.08<t<17.40:lines(t,-fw,GV['R']['h'],18,(.3,.3),(.4,1.),.008,WH,.8,5,12.,2.4)
            if t<15.5:lines(t,fw,rp+A([0,0,1.1]),44,(1.3,1.1),(.6,2.),.008,WH,.7,9,20.,6.,0,.4)
            if t>=18.5:
                c_=cp_;flash(c_,.42,1-cl((t-18.5)/.16),(WH,VI,INKC),4);sparks(c_,18.5+(clock(t)-clock(18.5))*2.2,18.5,44,(0,0,.4),1.,(1.5,6),.5,51,3.,.010,(WH,VC,EH));sparks(c_,18.5+(clock(t)-clock(18.5))*2.,18.5,14,-fw,.6,(1,3),.8,52,1.,.012,(VI,VC));lines(clock(t)*4,C.cam['R'][:,2]*0+fw,c_,20,(1.4,1.4),(.4,1.2),.006,WH,.6,11,4.,4.,0,.6)
        S['fx']=fx_;return
    # ---- shared staging for the snap and the throw
    vp=A([-2.05,-.70,0]);rp=A([-2.36,.16,0]);n_=nz(vp-rp);sd=A([n_[1],-n_[0],0]);cp_=vp-n_*.62+A([0,0,1.62]);yv=yw(-n_[0],-n_[1]);yr=yw(n_[0],n_[1])
    if t<21.55:   # ---- one grip on the blade
        sq=sm(t,20.15,21.4);trem=.004*math.sin(t*150)*sq;grb=cp_+A([0,0,.300])+n_*.03;V0=V_(W_BRAWL,HL=(.24,-.50,.10),HR=(-.10,-.56,.26),twist=.02,hy=.0,bend=.12,hip=(0,0,-.10),hp=.16);S['V']=v=fig(V0,t,vp,yv,wind=(.16,.16,.02));reach(v,'L',cp_+n_*.02+A([0,0,-.13]));grip(v,'L',(0,0,1.),-n_);v['kL']=(3.0,3.1,3.2,3.3);reach(v,'R',grb+n_*.085+A([trem,trem,-.02])-sd*.0);grip(v,'R',(0,0,1.),-n_);v['kR']=(3.7-.4*(1-sq),)*4
        q=V_(R_GUARD,HR=(-.02,-.44,.18),HL=(.40,-.08,-.10),twist=.30,bend=.02,hp=.10,hip=(0,0,-.08),FL=(.16,-.30,0),FR=(-.16,.36,0),fpR=.7);S['R']=q=fig(q,t,rp,yr,wind=(.10,.16,.02));reach(q,'R',cp_);q['fR']=RZ(yr).T@nz(n_+A([0,0,.05]));q['nR']=RZ(yr).T@nz(sd);S['dgf']=.04
        u=sm(t,20.,21.4);foc=cp_+n_*.02+A([0,0,.145]);S['cam']=(foc+sd*(1.24-.34*u)-n_*(.34-.16*u)+A([0,0,.04-.02*u]),foc,lp(35,30,u));S['roll']=lp(-6,7,u);S['side']=1;S['shk']=.5+sq*.8;S['light']=dict(sh=1.4,r2='#8B5CF6',r2k=.7);S['wk']=.6;S['skip']=[(-1,-1.2)]
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.30);b=GR['R']['bdir'];o=GR['R']['h']+nz(GR['R']['f'])*.03;k=sq;g_=GR['R'];M_=fistframe(g_);x_=nz(M_[:,0]-b*(M_[:,0]@b));fc=nz(np.cross(b,x_));fc=fc if fc@sd>0 else -fc
            # one hairline fracture creeps straight across the steel, with a few fine branches: it does not bend, it fails
            ck=[(-.0195,.150),(-.012,.156),(-.004,.151),(.003,.158),(.011,.153),(.0195,.159)];m_=max(2,int(round(1+5*sm(t,20.35,21.35))));P0=[o+b*z+x_*x+fc*.0100 for x,z in ck[:m_]];wd=.0008+.0016*k
            ribbon(P0,np.r_[np.full(m_-1,wd),.0002],EH*(1-k)+WH*k,1.,0);ribbon(P0,np.r_[np.full(m_-1,wd*3.2),.0004],EM,.55*k,1)
            for i,(j,dx,dz) in enumerate(((1,-.004,.022),(2,.006,-.020),(3,-.005,.026),(4,.004,-.018))):
                if m_>j+1:p0=o+b*ck[j][1]+x_*ck[j][0]+fc*.0100;ribbon([p0,p0+b*dz*.6*k+x_*dx*k,p0+b*dz*k+x_*dx*1.8*k],A([.0009,.0007,.0001])*(.6+k),EH*(1-k)+WH*k,1.,0)
            if k>.35:stream(o+b*.155+fc*.02,fc+A([0,0,.3]),t,int(22*k),(.6,2.2),.8,.28,8,.0035,(EH,WH),1.,4.)
            if t>=21.5:flash(o+b*.155+fc*.05,.075,1.,(WH,VI,INKC),6)
        S['fx']=fx_;return
    # ---- the throw, planned once: hand circles the knight's axis, Riven swings on the end of it, low
    KTH=[(22.25,[1.94]),(22.42,[2.05]),(22.98,[2.95]),(23.42,[1.02],'i'),(23.80,[.42],'o'),(25.0,[.40])];th=float(kf(t,KTH)[0]);rad=A([math.cos(th),math.sin(th),0]);hz=float(kf(t,[(22.25,[1.55]),(22.55,[1.40]),(22.98,[1.02]),(23.42,[1.12],'i'),(24.,[1.2])])[0]);HT=vp+rad*.70+A([0,0,hz])
    hold_=V_(W_BRAWL,HL=(.14,-.60,.06),HR=(-.44,-.10,-.10),twist=.10,bend=.14,hip=(0,.02,-.22),FL=(.34,-.30,0),FR=(-.34,.34,0),hy=.0);coil=V_(hold_,twist=.62,hy=-.40,bend=.42,side=.14,hip=(.10,.08,-.40),HR=(-.40,-.44,-.04),knL=(.6,-1,0),knR=(-.6,-1,0));rele=V_(hold_,twist=-.74,hy=.50,bend=.44,side=-.10,tilt=.12,hip=(-.06,-.18,-.36),HR=(-.56,.22,.02),FL=(.34,-.46,0),FR=(-.36,.46,.02),fpR=.7)
    def thrower(t):
        v=fig(pk(t,[(21.55,hold_),(22.25,hold_),(22.55,V_(hold_,bend=.20)),(22.98,coil),(23.40,rele,'i'),(23.9,V_(rele,bend=.38)),(25.02,W_STAND)]),t,vp,yw(math.cos(th),math.sin(th)),wind=(.18,.18,.02))
        if t<23.9:h0=v['xf'][0]@rig.body(cast.VK,dict(v,wL=None,wR=None))['L']['h']+v['xf'][1];reach(v,'L',lp(HT,h0,sm(t,23.5,23.9)));grip(v,'L',(0,0,1.),-rad) if t<23.44 else None;v['kL']=(3.0,3.1,3.2,3.3) if t<23.40 else 'open'
        return v
    if t<22.25:   # ---- floor level: the broken point spins away over the cracked stone
        p0_,R_=tippath(t);p=p0_+R_@A([0,0,.232]);sd2=A([-TIPV[1],TIPV[0],0]);u=sm(t,21.55,22.25);S['V']=thrower(t);rec=V_(R_GUARD,HR=(-.10,-.44,.14),HL=(.34,-.28,.02),twist=-.35,bend=-.10,hp=.05,hip=(0,.05,-.10),FL=(.16,-.34,0),FR=(-.17,.36,0));S['R']=q=fig(rec,t,rp,yr,wind=(.14,.18,.02));reach(q,'R',cp_)
        S['cam']=(p*A([1,1,0])+TIPV*(.50-.06*u)+sd2*(.26-.20*u)+A([0,0,.24+.02*u]),p*A([1,1,0])-TIPV*.12+A([0,0,.055]),lp(38,32,u));S['roll']=lp(-12,4,u);S['light']=dict(sh=0,r2='#8B5CF6',r2k=.5,pts=[(p+A([0,0,.16])+TIPV*.1,'#ff9a50',.75,1.1)]);S['shk']=.4;S['side']=1;S['wk']=.6
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.30);w=t-21.5;C.fr.add(SHD.mesh(w));C.fr.add(place(TIPM,R_,p0_));stream(p+A([0,0,.006]),-TIPV+A([0,0,.40]),t,30,(1,3.2),.35,.20,4,.0024,(EH,WH,VC));cracks(A([-.9,-.35,0]),1.6,1.,9,77,.005);sparks(cp_+A([0,0,.15]),t,21.5,40,sd+A([0,0,.6]),.9,(2,8),.6,61,6.,.010,(WH,VC,VI,EH))
        S['fx']=fx_;return
    BN=[(23.44,A([-1.30,.42,.98])),(23.78,A([-.10,.02,.36])),(24.20,A([1.55,-.62,.36])),(24.62,A([PB[0]-.62,PB[1]-.02,1.24]))]
    def fly_(t):   # low and hard: two bounces off the stone, then the pillar
        for (a_,p_),(b_,q_) in zip(BN,BN[1:]):
            if t<b_:u=(t-a_)/(b_-a_);g=9.8;T_=b_-a_;v0=(q_[2]-p_[2])/T_+.5*g*T_;p=lp(p_,q_,u);p[2]=p_[2]+v0*(u*T_)-.5*g*(u*T_)**2;return p
        return BN[-1][1]
    tb=P(FL=(.22,-.36,.40),FR=(-.18,.06,.30),fpL=.3,fpR=.9,hip=(0,.04,-.08),bend=.80,twist=.20,side=.18,hp=-.30,hr=.16,HL=(.44,-.22,.20),HR=(-.42,-.20,.06),kL='claw',kR='fist',eL=(1.,.4,-.2),eR=(-1.,.3,-.2),knL=(.4,-1,.3),knR=(-.4,-1,.3),dgR=1,dgL=0)
    def spin_(t):   # turns with the ground, never sits in the air
        return lp([1.25],[-(.70+2*pi)],cl((t-23.40)/(24.62-23.40))**.95)[0]
    if t<23.50:   # ---- still clamped on his wrist: coil, whole-body twist, release
        S['V']=thrower(t);sw=sm(t,22.60,23.30);bod=rad*(.66+.16*sw)+A([0,0,-.50+.02*sw]);kn_=V_(R_GUARD,HL=(.30,-.44,.02),HR=(-.10,-.52,.30),bend=.20,twist=.25,hip=(0,0,-.10),FL=(.18,-.30,0),FR=(-.18,.36,0),fpR=.7);drag=V_(tb,FL=(.18,.30,.16),FR=(-.15,.48,.02),fpL=.9,fpR=1.1,bend=.10,HL=(.36,-.24,.16),HR=(-.06,-.50,.34),hp=.15,side=.0)
        q=fig(pk(t,[(22.25,kn_),(22.42,V_(kn_,bend=.42,hip=(0,.10,-.20),FL=(.18,-.42,0),hp=-.2)),(22.98,drag),(23.50,V_(drag,FL=(.20,.40,.24),FR=(-.16,.62,.12)))]),t,HT*A([1,1,0])+rad*.52,yw(-rad[0],-rad[1]),wind=tuple((-rad*.5*sw)[:2])+(.05,));f2=fig(dict(q),t,HT+bod,yw(-rad[0],-rad[1]),lean(yw(-rad[0],-rad[1]),.25+1.05*sw,.15*sw),(0,0,0),(0,0,.98));q['xf']=blendx(q['xf'],f2['xf'],sm(t,22.62,22.95))
        if t>23.42:f3=fly_(max(23.44,t));q['xf']=blendx(q['xf'],fig(dict(q),t,f3,yw(-1.,.02),lean(yw(-1.,.02),spin_(t)),(0,0,0),(0,0,.98))['xf'],sm(t,23.42,23.50))
        if t<23.42:reach(q,'R',HT-A([0,0,.02]))
        S['R']=q;u=sm(t,22.25,23.45);S['cam']=(lp((-5.7,-2.7,.85),(-5.5,-3.1,.70),u),lp((-2.35,-.10,1.12),(-2.25,-.25,.95),u),lp(43,47,u));S['roll']=lp(6,-10,sm(t,22.6,23.45));S['side']=1;S['light']=dict(sh=3.4);S['skip']=[(-1,-4.7),(-1,-1.2)];S['dgf']=.3
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.30);p,R_=tippath(t);C.fr.add(place(DAG['tip'],R_,p));C.fr.add(SHD.mesh(9))
            for ts,k in((22.40,3),(22.98,5),(23.38,6)):q_=GV['L' if k%2 else 'R']['sole'];dust(A([q_[0],q_[1],0]),t,ts,8,.11,.6,1.0,.18,(0,0,0),k,'du2')
            if 22.6<t<23.3:f_=GR['R']['sole'];stream(A([f_[0],f_[1],.03]),A([-rad[1],rad[0],.5]),t,22,(1,3.),.5,.3,9,.006)
            lines(t,A([1.,0,0]),GR['ch'],40,a=.8*sm(t,23.05,23.3),seed=4)
        S['fx']=fx_;return
    im=A([PB[0]-.62,PB[1]-.02,1.42]);a=t-24.62;fin=A([2.72,-1.24,0])
    if t<25.02:   # ---- across the vault into the second pillar
        f_=max(0,a-.05);y_=yw(-1.,.02);ctr=fly_(t) if a<0 else A([im[0]-.60*sm(t,24.68,24.98),im[1],max(.98,1.24-2.6*f_*f_)])
        hitp=P(FL=(.22,-.34,.28),FR=(-.20,-.12,.34),bend=-.40,twist=.12,side=-.10,hp=.40,HL=(.46,.08,.14),HR=(-.44,.10,.08),kL='claw',kR='fist',fpL=.3,fpR=.4,dgR=1,dgL=0)
        op_=V_(tb,bend=.30,HL=(.54,-.10,.30),HR=(-.50,.02,.24),FL=(.24,-.20,.22),FR=(-.20,.24,.14));S['R']=fig(flail(pk(t,[(23.44,op_),(23.74,tb),(23.98,op_),(24.18,tb),(24.42,op_),(24.60,V_(tb,bend=.5)),(24.67,hitp,'o'),(24.76,hitp),(24.96,V_(R_KNEEL,dgR=1,dgL=0,bend=.95)),(25.02,V_(R_KNEEL,dgR=1,dgL=0,bend=1.0))]),t,.7*(a<0)),t,ctr,y_,lean(y_,spin_(t) if a<0 else -.70*(1-sm(t,24.70,24.94)),.45*math.sin((t-23.4)*5)*(a<0)),(.6*(a<0)+.1,.1,.05),(0,0,.98))
        S['V']=thrower(t);u=sm(t,23.5,24.5);S['cam']=(lp((-1.5,-5.0,3.3),(1.5,-5.0,1.75),u),lp(A(ctr,float)*A([1,1,.6])+A([.35,0,.12]),A([2.95,-1.2,1.05]),sm(t,24.42,24.92)),lp(46,45,u));S['roll']=lp(-13,5,u);S['light']=dict(sh=5.);S['skip']=[(-1,-4.7),(1,-4.7)]
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.30);p,R_=tippath(t);C.fr.add(place(DAG['tip'],R_,p));C.fr.add(SHD.mesh(9))
            for ts,p_ in BN[1:3]:
                q_=p_*A([1,1,0]);dust(q_,t,ts,12,.14,.8,1.6,.35,(.8,-.2,0),int(ts*9),'du2');spikes(q_,t,ts,.7,12,.26,.5,DUST,3);sparks(q_+A([0,0,.03]),t,ts,18,(.8,-.2,.8),.7,(2,6),.4,int(ts*7),7.,.008);cracks(q_,.42,eo(t,ts,ts+.12),7,int(ts*11),.018)
            if a<0:lines(t,A([1.,-.05,0]),ctr,56,a=.8,seed=5)
            else:flash(im+A([.1,0,-.1]),.90,1-cl(a/.12),(WH,EH,INKC),8);sparks(im,t,24.62,54,(-1,0,.4),.9,(3,10),.6,71);dust(im+A([.1,0,-.2]),t,24.62,16,.15,1.1,1.7,.9,(-.5,0,0),4,'du3');spikes(im+A([.15,0,0]),t,24.62,1.1,16,.28,.5,DUST,2);dust(A([2.95,-1.2,0]),t,24.95,10,.12,.7,1.,.25,(0,0,0),6,'du2')
        S['fx']=fx_;return
    vq=A([-.10,-1.12,0]);S['V']=breathe(fig(V_(W_STAND,hp=.12) if t<26.4 else V_(W_STAND,HL=(.48,-.12,-.44),HR=(-.48,-.12,-.44),hp=.08),t,vq if t>=26.9 else A([-.4,-1.15,0]),yw(1.,-.03),wind=(-.05,.20,.02)),t,1.);sl=eo(t,24.95,25.5,2.)
    lk=sm(t,26.0,26.6);q=pk(t,[(25.02,V_(R_FOURS,dgR=1,bend=.95,hp=-.45)),(25.5,V_(R_FOURS,dgR=1,hp=-.66),'o'),(26.3,V_(R_FOURS,dgR=1,hp=-.84,bend=.72)),(26.9,V_(R_FOURS,dgR=1,hp=-.90,bend=.68)),(28.,V_(R_FOURS,dgR=1,hp=-.92,bend=.62))]);S['R']=breathe(fig(q,t,lp((3.05,-1.22,0),fin,sl),yw(-1.,-.10),wind=(.14,.05,.02)),t,2.2 if t<25.2 or t>27.5 else 1.,6.)
    for L,y in(('L',-.26),('R',.24)):R_,T_=S['R']['xf'];reach(S['R'],L,T_+R_@A([(-1 if L=='R' else 1)*.20,-.34+(.05 if L=='R' else 0),.10]))
    if t<26.9:u=sm(t,25.02,26.9);S['cam']=(lp((.75,-2.15,.74),(1.02,-1.78,.80),u),lp((2.36,-1.27,.62),(2.26,-1.26,.70),u),lp(42,34,u));S['roll']=lp(-9,-2,u);S['side']=1;S['light']=dict(sh=2.)
    else:u=sm(t,26.9,28.);S['cam']=(lp((3.55,-.55,1.02),(3.35,-.70,1.02),u),lp((-1.6,-2.62,1.05),(-1.9,-2.92,1.06),u),lp(34,24,u));S['roll']=lp(4,0,u);S['light']=dict(sh=3.)
    def fx_(GR,GV,S):
        ruins(t);PLC(t,7.30)
        if t<26.2:dust(A([2.9,-1.2,0]),t,24.95,14,.16,1.1,1.,.3,(-.3,0,0),6,'du2')
        for i in range(3):   # crumbs still falling from the cracked pillar
            ph=((t*1.3+i*.37)%1);C.fr.add(Mesh((rocks_(1,60+i)[0]*.018+A([PB[0]-.55-.08*i,PB[1]+.2*(i-1),1.3-1.2*ph*ph])),RT.astype(np.int32),'rub',.5,True))
        if t>27.25:
            k=pk_(t,27.35,27.55,28.0);g=A([S0[0],S0[1],SWZ+.02]);star(g+A([.1,0,0]),.40*k,VI,4,.0,.07,1,0,.05,1,0);star(g+A([.1,0,0]),.24*k,WH,4,.0,.09,1,0,.08,1,0)
        if t<26.9 and 27.<t:pass
    S['fx']=fx_
SHD=Chunks(26,31,lambda q,n:np.tile(A([-2.27,-.10,1.80]),(n,1))+q.normal(0,.03,(n,3)),lambda q,n,p:np.c_[q.normal(0,2.2,n),q.normal(0,2.2,n),q.uniform(.5,4.,n)],(.015,.055),'dblade',sh=(.35,1.,1.6))
TIPV=nz(A([.83,-.56,0]));TIP0=A([-2.27,-.10,1.80])
def tippath(t):
    a=max(0,t-21.5);F0=A([-1.95,.08,.012])
    if a<.09:u=a/.09;p=lp(TIP0-A([0,0,.05]),F0,u*u);R=RZ(u*3)@RX(u*pi/2)
    else:b=a-.09;s_=2.35*(1-math.exp(-1.7*b));p=F0+TIPV*s_;p[2]=.012+.05*abs(math.sin(b*21))*math.exp(-b*9);R=RZ(3+34*(1-math.exp(-1.7*b))/1.7)@RX(pi/2+.20*math.sin(b*31)*math.exp(-b*5))
    return p-R@A([0,0,.232]),R
