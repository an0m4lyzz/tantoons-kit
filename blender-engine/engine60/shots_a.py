# 0:00 - 0:28
VP1=A([.3,-.9,0]);N1=A([-.79,.615,0]);SW1=A([-.615,-.79,0])   # knight at the clash, direction to the first pillar, side the camera is on
PAC=Chunks(95,21,lambda q,n:np.c_[PA[0]+q.uniform(-.40,.40,n),PA[1]+q.uniform(-.40,.40,n),q.uniform(.95,4.8,n)],lambda q,n,p:np.c_[-1.5*q.uniform(.3,2.6,n)+q.normal(0,.9,n),1.5*q.uniform(.2,2.2,n)+q.normal(0,.9,n),q.uniform(-.5,2.6,n)],(.10,.62),'rub')
PAD_=Chunks(70,22,lambda q,n:np.c_[PA[0]+q.uniform(-.3,.4,n),PA[1]+q.uniform(-.4,.3,n),q.uniform(1.,2.4,n)],lambda q,n,p:np.c_[q.normal(1.6,1.8,n),q.normal(-1.3,1.8,n),q.uniform(.5,4.6,n)],(.04,.20),'rub2')
PBC=Chunks(46,23,lambda q,n:np.c_[np.full(n,PB[0]-.48),PB[1]+q.uniform(-.35,.35,n),q.uniform(.8,1.9,n)],lambda q,n,p:np.c_[-q.uniform(.6,3.6,n),q.normal(0,1.3,n),q.uniform(-.2,2.6,n)],(.04,.24),'rub2')
def ruins(t):   # rubble that has already fallen stays for the rest of the film
    if t>=3.66:C.fr.add(PAC.mesh(t-3.66 if t<6 else 9));C.fr.add(PAD_.mesh(t-3.66 if t<6 else 9))
    if t>=24.62:C.fr.add(PBC.mesh(t-24.62 if t<27 else 9))
    if t>=7.95:cracks(S0,1.9,eo(t,7.95,8.35,2),13,4,.040,hot=max(.9*pulse(t,8.1,.35),.55+.25*math.sin(t*3.1)) if t<58 else .55)
def swordin(G,L,b,x=None):   # greatsword held in fist L, blade along b
    b=nz(b);z=-b;h=G[L];c=h['h']+nz(h['f'])*.050;x=A([1.,0,0]) if x is None else A(x,float);x=nz(x-z*(x@z));return np.stack([x,np.cross(z,x),z],1),c-z*.28
def lean(yaw,a,r=0.):return RZ(yaw)@RX(a)@RY(r)@RZ(-yaw)   # a>0: head goes forward
W1=A([-2.0,-1.70,0]);FW1=nz(A([-.42,.90,0]))
def wrist_mid(G,a='R'):return G[a]['h']
def part1(t,S):
    if t<2.47:   # ---- mid-clash: both blades grind down the crimson plate and bounce off
        fv=A([-.93,.36,0]);yv=yw(*fv[:2]);u=eo(t,0,1.75,1.5);b=bk(t,1.82,2.08,1.1);hang=ei(t,1.86,2.55,1.5)
        S['V']=breathe(fig(pk(t,[(0,V_(W_STAND,HR=(-.56,-.02,-.46),HL=(.50,-.02,-.50),hp=.16,hy=.10,twist=-.10,bend=-.02)),(1.85,V_(W_STAND,HR=(-.56,-.02,-.46),HL=(.50,-.02,-.50),hp=.24,hy=.14,twist=-.10,bend=-.03)),(2.47,V_(W_STAND,HR=(-.56,-.02,-.46),HL=(.10,-.42,-.16),hp=.24,hy=.02,twist=-.42,bend=.04))]),t,VP1,yv,wind=(-.10,.10,.02)),t,.6);S['V']['eyeo']=1.-.25*sm(t,.1,.6)
        S['sword']=lambda G:swordin(G['V'],'R',A([.45,.34,-.95]),SW1);chest=VP1+fv*.33+A([0,0,1.60]);dn=A([0,0,.17-.30*u]);ctr=VP1+fv*(.90+.26*b+.30*hang)+A([0,0,1.86-.24*u+.24*b-.10*hang]);yr=yw(-fv[0]*.9-.12,-fv[1]*.9-.42)
        a=P(FL=(.16,-.10,.50),FR=(-.14,.46,.34),fpL=.5,fpR=1.0,hip=(0,0,0),bend=.50,twist=.12,side=.04,hp=-.30,hy=-.10,HL=(.20,-.42,.02),HR=(-.16,-.44,.10),kL='fist',kR='fist',eL=(1.,.1,.3),eR=(-1.,.1,.5),knL=(.35,-1,.2),knR=(-.3,-1,-.1),dgL=1,dgR=1);r=V_(a,HL=(.46,-.20,.34),HR=(-.44,-.14,.40),bend=-.12,twist=-.10,hp=.10,FL=(.18,-.34,.42),FR=(-.16,.18,.30),eL=(1.,.6,-.2),eR=(-1.,.6,-.2))
        ab=mixp(a,r,b);ab['FL']=ab['FL']+A([0,.30,.16])*hang;ab['FR']=ab['FR']+A([0,-.22,.10])*hang;ab['HL']=ab['HL']+A([.04,.22,-.16])*hang;ab['HR']=ab['HR']+A([-.04,.10,-.34])*hang;ab['twist']=ab['twist']+.35*hang;q=fig(ab,t,ctr,yr,lean(yr,.34-.42*b-.30*hang),(.12,-.16,.10),(0,0,.98))
        if b<.98:
            for L,o,dz in(('L',-.13,-.03),('R',.13,.09)):w=chest+fv*.24+SW1*(o*-1*.9)+dn+A([0,0,dz+.05]);h0=q['xf'][0]@rig.body(cast.RV,dict(q,wL=None,wR=None))[L]['h']+q['xf'][1];reach(q,L,lp(w,h0,cl(b)))
        S['R']=q;S['dgf']=1.5;k=sm(t,0,1.6);S['cam']=(chest+SW1*(3.75-1.05*k+.55*b)+N1*(.62-.10*k)+A([0,0,-.70+.16*k]),chest+N1*(.33+.10*b+.20*hang)+A([0,0,.16-.02*k+.14*b]),46-2*k);S['roll']=18-7*sm(t,1.7,2.47)
        S['light']=dict(r2='#8B5CF6',r2k=.75,sh=0)
        def fx_(GR,GV,S):
            w=clock(t);n=nz(fv+SW1*.35)
            if t<1.84:
                for L in'LR':
                    p=GR[L]['tip'];p=chest+SW1*((p-chest)@SW1)+A([0,0,(p-chest)[2]])+fv*.02;stream(p,n*.8+A([0,0,.55]),w*1.6,64,(1.5,6.5),.55,.55,3 if L=='L' else 4,.013,(EH,WH,EM,VC));star(p+SW1*.05,.20+.05*math.sin(t*90),VI,7,t*9,.24,1,0,.05,int(t*30));star(p+SW1*.05,.115+.03*math.sin(t*70),WH,6,-t*7,.28,1,0,.09,int(t*30)+5)
                sparks(chest+n*.05,w+.10,0,70,n+A([0,0,.35]),.95,(2,9),.9,7,4.,.016)
            slash(chest+A([0,0,.50])+fv*.50,nz(A([0,0,1.])*.9+fv*.5),-SW1,.62,1.5-.9*(1-u),2.75+.1*u,.20,max(0,1-t/.9))
            if t>=1.82:sparks(chest+n*.05,t,1.82,46,n+A([0,0,.3]),.8,(2,8),.55,9);flash(chest+SW1*.10,.46,1-cl((t-1.82)/.12),(WH,VI,INKC),3)
            lines(w*3,-N1+A([0,0,-.5]),chest+N1*.3,26,(1.7,1.7),(.5,1.5),.006,WH,.55,3,6.,5.,0,.75)
        S['fx']=fx_;return
    if t<3.62:   # ---- casual backhand, then the long flight
        fv=A([-.90,.44,0]);yv=yw(*fv[:2]);cock=V_(W_STAND,HL=(-.20,-.50,.06),HR=(-.56,.02,-.46),twist=-.62,side=.05,hy=.50,hp=.10,bend=.10,fL=(-1,-.2,.2),nL=(.1,1.,.1),eL=(1.,-.5,.1));sw=V_(W_STAND,HL=(.78,-.10,.08),HR=(-.52,.10,-.46),twist=.60,side=-.05,hy=-.34,hp=.06,bend=.02,FL=(.26,-.22,0),FR=(-.26,.20,0),fL=(.8,-.4,.2),nL=(.3,1.,.0),eL=(.8,.8,-.6))
        S['V']=fig(pk(t,[(2.47,V_(cock,twist=-.45)),(2.66,cock),(2.81,sw,'i'),(3.1,V_(sw,HL=(.72,.06,-.02),twist=.72),'o')]),t,VP1,yv,wind=(-.16,.12,.02));S['sword']=lambda G:swordin(G['V'],'R',A([.45,.34,-.95]),SW1)
        g=ei(t,2.78,3.66,1.15) if t>2.78 else 0;p0=VP1+fv*1.22+A([0,0,1.66]);p1=A([PA[0]+.55,PA[1]-.42,1.62]);ctr=lp(p0+fv*-.0+A([0,0,.10*(1-sm(t,2.47,2.78))]),p1,g)+A([0,0,.42*math.sin(pi*g)]);yr=yw(-fv[0],-fv[1]-.35)
        gd=P(FL=(.16,.10,.20),FR=(-.14,.44,.44),fpL=.4,fpR=.8,bend=.20,twist=-.10,hp=.05,HL=(.16,-.36,.12),HR=(-.14,-.38,.06),kL='fist',kR='fist',eL=(1.,.2,-.5),eR=(-1.,.2,-.5),dgL=1,dgR=1);hit=V_(R_THROWN,dgL=1,dgR=1,kL='fist',kR='fist')
        q=pk(t,[(2.47,gd),(2.79,gd),(2.90,hit,'o'),(3.62,V_(hit,bend=.80),'l')]);S['R']=fig(flail(q,t,.7*sm(t,2.8,2.9)),t,ctr,yr,lean(yr,.10-1.02*sm(t,2.79,3.15),.10*sm(t,2.8,3.3)),(1.0*sm(t,2.8,2.9)+.05,-.75*sm(t,2.8,2.9),.05),(0,0,.98))
        if t<3.02:mid=VP1+fv*.72+A([0,0,1.60]);S['cam']=(mid+SW1*3.75+N1*.75+A([0,0,-.62]),mid+N1*(-.08+1.6*ei(t,2.80,3.02,2))+A([0,0,.02]),48);S['roll']=10;S['skip']=[(-1,-1.2)]
        else:S['cam']=(ctr+SW1*2.9+N1*.75+A([0,0,-.30]),ctr+N1*.20,46);S['roll']=-9;S['skip']=[(-1,-1.2)]
        S['light']=dict(sh=0)
        def fx_(GR,GV,S):
            hp_=lp(GV['L']['h'],GR['ch'],.55)
            if 2.68<t<2.86:slash(VP1+A([0,0,1.62]),fv,-SW1 if 0 else SW1,.98,1.2-2.2*sm(t,2.66,2.81),-.35,.30,1.,CR,L_('#ffd0c0'))
            if t>=2.80:flash(hp_,.75,1-cl((t-2.85)/.14),(WH,CR,INKC),5);sparks(hp_,t,2.80,50,N1+A([0,0,.2]),.7,(3,11),.5,12,5.,.014,(EH,WH,CR));None
            if t>2.86:lines(t,N1,ctr,64,(1.9,1.9),(.8,3.),.011,WH,.75,5,26.,9.,0,.55);lines(t,N1,ctr,20,(1.6,1.6),(.6,2.),.012,VC,.8,6,22.,9.,0,.6)
        S['fx']=fx_;return
    if t<4.899:   # ---- through the first pillar; rock and dust sweep the lens
        a=t-3.66;im=A([PA[0]+.50,PA[1]-.40,1.66]);f_=max(0,a-.06);yr=yw(.74,-.67);m_=min(1,f_*1.25);z=max(.98,1.66-4.2*f_*f_);ctr=A([im[0]+.62*m_,im[1]-.62*m_,z]) if a>0 else lp(A([-2.9,1.65,1.75]),im,cl((t-3.6)/.06))
        hitp=P(FL=(.24,-.30,.20),FR=(-.22,-.10,.34),hip=(0,.05,-.08),bend=-.42,twist=-.10,side=.10,hp=.42,HL=(.44,.10,.10),HR=(-.44,.14,.06),kL='fist',kR='fist',fpL=.3,fpR=.4,dgL=1,dgR=1);fal=V_(R_THROWN,FL=(.18,-.34,.18),FR=(-.16,.06,.30),bend=.55,hp=-.30,dgL=1,dgR=1,kL='fist',kR='fist');thr_=V_(R_THROWN,dgL=1,dgR=1,kL='fist',kR='fist',bend=.80);kn_=V_(R_KNEEL,bend=.92,hp=-.50);pp=pk(t,[(3.62,thr_),(3.70,hitp,'o'),(3.84,hitp),(4.06,fal),(4.26,kn_,'i'),(4.42,V_(kn_,bend=1.0)),(5.1,V_(R_KNEEL,bend=.80,hp=-.45))])
        q=fig(flail(pp,t,.6*(1-sm(t,3.9,4.1))),t,ctr,yr,lean(yr,-.92+.37*sm(t,3.62,3.70)+.55*sm(t,3.74,4.16)),(.5,-.4,.05),(0,0,.98));g_=fig(pp,t,(im[0]+.62,im[1]-.62,0),yr);q['xf']=blendx(q['xf'],g_['xf'],sm(t,4.02,4.24));S['R']=q
        S['cam']=(im+SW1*(3.9-.5*sm(t,3.7,4.9))-N1*(.5+.3*sm(t,3.7,4.9))+A([0,0,-1.0]),im-N1*(.10+.72*sm(t,3.75,4.35))+A([0,0,.10-.62*sm(t,3.8,4.6)]),50-6*eo(t,3.66,4.4));S['skip']=[(-1,-1.2)];S['roll']=-7+6*sm(t,3.7,4.8);S['light']=dict(sh=0)
        def fx_(GR,GV,S):
            if a>=0:
                flash(im,1.0,1-cl(a/.13),(WH,EH,INKC),8);sparks(im,t,3.66,70,(.7,-.7,.5),.9,(3,11),.7,14);dust(A([PA[0],PA[1],1.0]),t,3.66,26,.20,1.2,2.0,1.3,(-.3,.3,0),4,'du3');dust(A([PA[0]+.1,PA[1],.1]),t,3.95,18,.19,1.1,2.2,.35,(0,0,0),9,'du3');spikes(A([PA[0],PA[1],1.5]),t,3.66,1.25,18,.30,.5,DUST,2);dust(A([ctr[0],ctr[1],0]),t,4.24,12,.16,.7,1.1,.3,(0,0,0),6,'du2');lines(t,N1,im,26,(2.2,2.2),(.8,2.4),.012,WH,.7*(1-cl(a/.4)),8,18.,7.,0,.5)
                PAcr=Chunks
            ruins(t);lensdebris((t-4.62)/.52)
        S['fx']=fx_;return
    if t<9.50:   # ---- the knight walks out of the dust and gives up his sword
        slam=7.95;step=6.62;y0=yw(*FW1[:2])
        if t<6.95:
            d0=2.1*(1-sm(t,4.95,6.75)*.999);pos=W1+A([.16,-1.0,0])*d0*.95;ph=(2.1-d0)*pi/.72+.4;p=walk(ph,.36,.14,HR=(-.52,-.02,-.50),hp=.18);p=mixp(p,V_(W_STAND,HR=(-.52,-.02,-.50),hp=.26,hy=.05),sm(t,6.45,6.9));yv=y0-.35*(1-sm(t,5.9,6.8));S['V']=fig(p,t,pos,yv,wind=(.22,.10,.03));S['sword']=lambda G:swordin(G['V'],'R',nz(A([.55,-.55,-.80])),(0,1,0))
        else:
            u=sm(t,7.28,7.72);v=ei(t,7.74,slam,2.2);r=sm(t,8.35,9.1);piv=(1-r)*sm(t,7.30,7.80);yv=y0-1.45*piv;hold_=V_(W_STAND,HR=(-.52,-.02,-.50),HL=(.48,-.10,-.46),hp=.42,hy=.02,bend=.10);up=V_(W_STAND,HL=(.46,-.30,-.20),bend=-.16,twist=-.30,side=-.10,hp=.05,hy=.30,FL=(.30,-.10,0),FR=(-.30,.22,0),fpR=.4,hip=(0,0,-.03));dn=V_(W_STAND,HL=(.48,-.24,-.10),bend=.42,twist=-.10,hp=-.10,hy=.10,FL=(.32,-.14,0),FR=(-.32,.20,0),hip=(0,-.04,-.26))
            p=pk(t,[(6.95,hold_),(7.28,hold_),(7.72,up),(7.95,dn,'i'),(8.30,V_(dn,bend=.36)),(8.95,V_(W_STAND,hp=.05,HR=(-.52,-.14,-.40),HL=(.50,-.20,-.36),bend=.10)),(9.5,V_(W_BRAWL,hp=.04))]);pos=W1+FW1*.62*r+(A([S0[0],S0[1],0])-W1)*.44*sm(t,7.35,7.85)*(1-r);S['V']=q=fig(p,t,pos,yv,wind=(.18+.35*pulse(t,slam,2.),.16+.35*pulse(t,slam,2.),.03));g0=A([S0[0],S0[1],1.40])
            if t<8.62:
                h0=q['xf'][0]@rig.body(cast.VK,dict(q,wL=None,wR=None))['R']['h']+q['xf'][1];up_=A([S0[0]+.10,S0[1]+.42,2.02]);w=lp(h0,up_,u);w=lp(w,g0+A([.0,.06,.0]),v);w=lp(w,h0,sm(t,8.32,8.62));reach(q,'R',w)
                if t<8.4:grip(q,'R',lp((.55,-.55,-.8),(0,0,-1.),sm(t,7.1,7.55)),nz(A([S0[0],S0[1],0])-pos+A([.01,0,0])))
            if t<slam:bd=nz(lp((.55,-.55,-.8),(0,0,-1.),sm(t,7.1,7.55)));S['sword']=lambda G:swordin(G['V'],'R',bd,lp((0,1,0),(math.cos(.35),math.sin(.35),0),u))
            else:S['sword']='plant'
        kn=pk(t,[(5.1,V_(R_KNEEL,bend=.80,hp=-.40,HL=(.30,-.36,-.42))),(5.75,V_(R_KNEEL,bend=.86,hp=-.42,HL=(.30,-.36,-.42)),'o'),(6.5,V_(R_KNEEL,HL=(.10,-.30,-.12),bend=.62,hp=-.10)),(9.5,R_KNEEL)]);cg=(pulse(t,5.85,7)-pulse(t,5.95,7)+pulse(t,6.2,7)-pulse(t,6.3,7))*.9;kn['bend']+=cg*.3;kn['hp']-=cg*.3;sl=eo(t,5.02,5.75,2.2);rp=lp(A([-3.62,2.05,0]),A([-3.02,1.22,0]),sl);yr=yw(1.0,-2.4) if t>=6.95 else yw(1.0-.1,-1.7)
        S['R']=breathe(fig(kn,t,rp,yr,wind=(.10,.14,.02)),t,1.5,5.)
        if t<6.95:u=sm(t,5.1,6.95);S['cam']=(lp((-2.62,3.55,.55),(-2.72,3.25,.72),u),lp((-2.44,-.55,1.30),(-2.50,-.75,1.22),u),lp(50,46,u));S['roll']=lp(-7,-2,u)
        elif t<8.25:u=sm(t,6.95,7.9);S['cam']=(lp((-3.05,.55,.55),(-3.25,.85,.80),u)+A([0,0,0]),lp((-2.0,-1.75,1.78),(-2.0,-2.35,1.28-.18*sm(t,7.7,8.0)),u),lp(45,54,u));S['roll']=lp(6,-3,u);S['skip']=[(-1,-1.2),(-1,-4.7)]
        else:u=sm(t,8.25,9.5);S['cam']=(lp((-1.35,-4.75,.42),(-1.10,-4.55,.62),u),lp((-2.1,-2.6,.95),(-2.25,-1.6,1.30),u),lp(52,48,u));S['roll']=lp(5,1,u);S['side']=1
        S['light']=dict(sh=4.,pts=[(A([S0[0],S0[1],.25]),'#FF6B00',2.3,.55*pulse(t,slam,1.1)+.18)] if t>=slam else [])
        def fx_(GR,GV,S):
            ruins(t)
            if t<5.15:lensdebris((t-4.62)/.52)   # the wall clears onto the new scene
            if t<6.4:
                dust(A([rp[0]-.2,rp[1]+.2,0]),t,5.02,14,.17,.9,.8,.35,(.4,-.6,0),2,'du2');stream(GR['R']['sole']+A([0,0,.03]),(-.6,.7,.35),clock(t),26,(1,3.5),.4,.35,5,.008,rate=1.) if t<5.75 else None
                for i in range(3):dust(A([-1.9+.5*(i-1),-2.4,.1]),t,4.55+.28*i,16,.34,1.9,1.5,1.7,(0,.1,.15),20+i,'du1' if i==1 else 'du3')
            if t<7:
                for k,(ts,x) in enumerate(((5.62,-.55),(6.25,-1.35))):dust(A([x,-1.55,0]),t,ts,9,.13,.6,.9,.2,(0,0,0),k+3,'du2')
            if t>=slam:
                q=A([S0[0],S0[1],.03]);flash(q+A([0,0,.25]),.9,1-cl((t-slam)/.12),(WH,EH,INKC),3);sparks(q,t,slam,80,(0,0,1),.75,(3,10),.8,31);spikes(q,t,slam,1.9,20,.42,1.1,DUST,3);dust(q,t,slam,24,.17,1.1,2.5,.45,(0,0,0),12,'du1');shockwave(q,t,slam,4.2,.55,.34,DUST,1.,46,5);PLC(t,slam)
        S['fx']=fx_;return
    if t<15.0:
        pV=W1+FW1*.62;y0=yw(*FW1[:2]);rp=A([-3.02,1.22,0]);S['sword']='plant';S['light']=dict(sh=3.)
        w=t;crk=pulse(t,10.95,9)+pulse(t,11.25,9);bk_=.5+.5*math.sin((t-11.75)*13) if t>11.75 else 0.
        kn=V_(W_BRAWL,HL=(.06,-.46,-.16),HR=(-.10,-.46,-.12),twist=-.12,hy=.10,bend=.16,hip=(0,0,-.12),eL=(1.,.1,-.3),eR=(-1.,.1,-.3),fL=(-1.,-.4,.1),fR=(1.,-.4,.1),nL=(-.2,1.,0.),nR=(.2,1.,0.));be=V_(W_BRAWL,HL=(.34,-.58,-.16),HR=(-.40,-.26,-.18),fL=(0.,-.35,1.),nL=(0.,1.,.35),eL=(1.,.2,-.7),twist=-.44,hy=.36,hp=.10,bend=.16)
        p=pk(t,[(9.5,V_(W_BRAWL,hp=.04)),(10.65,V_(W_STAND,bend=.08,twist=-.1)),(10.90,kn),(11.45,V_(kn,bend=.22)),(11.80,be,'o'),(12.62,V_(be,hp=.16)),(15.,W_BRAWL)]);p['HL']=p['HL']+A([0,0,.02*crk])
        if t>11.6:p['kL']=(.35+1.5*bk_,.40+1.6*bk_,4.2,4.2)
        S['V']=breathe(fig(p,t,pV,y0,wind=(.16,.16,.02)),t,.8);S['V']['eyeo']=1.+1.0*pk_(t,9.85,10.05,10.65)-(.25 if t<9.8 else 0)
        rg=pk(t,[(9.5,R_KNEEL),(10.65,V_(R_GUARD,bend=.36,hip=(.02,0,-.24))),(12.62,R_GUARD),(14.45,V_(R_GUARD,hp=-.22,HL=(.20,-.36,-.02),HR=(-.24,-.34,-.06))),(14.66,V_(R_GUARD,HL=(.30,-.30,.02),HR=(-.32,-.26,-.02),bend=.34,hp=-.30,hip=(.02,0,-.24)),'o'),(14.86,V_(R_GUARD,bend=.50,hp=-.46,hip=(0,.05,-.32),HL=(.36,-.10,-.10),HR=(-.38,-.06,-.14))),(15.02,V_(R_GUARD,bend=.62,hp=-.50,hip=(0,-.24,-.26)),'i')]);yr=yw(1.02,-2.3);S['R']=breathe(fig(rg,t,rp,yr,wind=(.10,.16,.02)),t,1.2,3.4)
        if t<10.65:
            G_=rig.body(cast.VK,dict(S['V']));R_,T_=S['V']['xf'];hc=R_@G_['hc']+T_;HMw=R_@G_['HM'];u=sm(t,9.5,10.65);S['cam']=(hc+HMw@A([.16-.26*u,-1.18+.30*u,-.20+.10*u]),hc+HMw@A([.0,-.05,.045]),24);S['roll']=lp(-8,3,u);S['light']=dict(sh=1.2,r2k=.8,rk=1.);S['shk']=.35
        elif t<12.62:
            u=sm(t,10.65,12.62);bk0=nz(rp-pV);sd=A([-bk0[1],bk0[0],0]);S['cam']=(rp+bk0*(1.02-.16*u)-sd*(.60)+A([0,0,1.62-.02*u]),pV+A([0,0,1.50])+sd*.05,lp(40,33,u));S['roll']=lp(4,-2,u);S['skip']=[(-1,2.3)]
        else:
            G_=rig.body(cast.RV,dict(S['R']));R_,T_=S['R']['xf'];hc=R_@G_['hc']+T_;f=nz(A([math.sin(yr),-math.cos(yr),0]));sd=A([-f[1],f[0],0]);u=sm(t,12.62,14.7);S['cam']=(hc+f*(1.72-.42*u)+sd*(.62-.40*u)+A([0,0,-.22-.06*u]),lp(hc,rp+A([0,0,1.36]),.35)+A([0,0,-.09])+f*.06,lp(37,33,u));S['roll']=lp(-5,5,u);S['light']=dict(sh=1.6,r2='#8B5CF6',r2k=.8*sm(t,14.3,14.6)+.3)
        def fx_(GR,GV,S):
            ruins(t);w=clock(t)
            if t<10.65:
                for e in(-1,1):p=GV['hc']+GV['HM']@A([e*.060,-.170,.018]);k=pk_(t,9.85,10.05,10.65);glow(p,.045*k,AM,.5) if k>.02 else None
                embers(w*1.3,GV['hc'],(.6,.6,.7),36,.007,.5,44)
            elif t<12.62:
                for ts in(10.95,11.25):p=lp(GV['L']['h'],GV['R']['h'],.5)+A([0,0,.02]);sparks(p,t,ts,16,(0,0,.6),1.,(1.,3.5),.35,int(ts*9),5.,.007)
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
        s1=V_(W_BRAWL,side=.42,twist=-.10,bend=.10,hy=-.05,hip=(.12,0,-.26),HL=(.40,-.34,-.24),HR=(-.40,-.40,-.10));s2=V_(W_BRAWL,side=-.34,twist=-.70,bend=-.16,hip=(-.08,.10,-.22),HL=(.36,-.36,-.10),HR=(-.40,-.20,-.24),hy=.60);jb=V_(W_BRAWL,HR=(-.06,-.64,.02),HL=(.34,-.30,-.02),twist=.52,bend=.26,hip=(0,-.16,-.24),hy=-.46,eR=(-1.,.2,.2));ct=V_(W_BRAWL,HL=(.20,-.56,.14),HR=(-.34,-.40,-.16),twist=-.18,hy=.10,bend=.08,hip=(0,0,-.10),hp=.12)
        yr0=yw(.35,-1.);p=pk(t,[(15.,W_BRAWL),(15.52,W_BRAWL),(15.72,s1,'o'),(16.10,W_BRAWL),(16.42,W_BRAWL),(16.60,s2,'o'),(16.95,V_(W_BRAWL,twist=-.70,HR=(-.42,-.02,-.10))),(17.18,jb,'i'),(17.32,jb),(17.85,W_BRAWL),(18.22,W_BRAWL),(18.48,ct,'o'),(20.,V_(ct,bend=.12,hp=.20),'l')]);yv=yw(-.35-.10*math.sin((t-15)*1.7),.94);S['V']=fig(p,t,vp,yv,wind=(.20,.18,.02))
        r0=A([-3.02,1.22,0]);rp=kf(t,[(15.,r0),(15.46,A([-2.58,.10,0]),'l'),(15.80,A([-2.42,-.02,0]),'o'),(16.30,A([-2.86,.10,0])),(16.68,A([-2.50,-.10,0]),'o'),(17.12,A([-2.36,.06,0])),(17.30,A([-2.82,.18,0]),'o'),(17.85,A([-2.62,.62,0])),(18.42,A([-2.38,.20,0]),'i'),(18.52,A([-2.38,.18,0])),(20.,A([-2.36,.16,0]),'l')])
        d_=vp-rp;yr=yw(d_[0],d_[1]);w1=V_(R_GUARD,HR=(-.46,.10,.16),HL=(.22,-.34,-.06),twist=-.95,hy=.85,bend=.10,FL=(.16,-.36,0),FR=(-.18,.34,0));h1=V_(R_GUARD,HR=(.15,-.36,.0),HL=(.40,.10,-.22),twist=.85,hy=-.75,bend=.30,hip=(0,-.10,-.20),FL=(.16,-.16,0),FR=(-.16,-.36,.0),fpR=0,dgR=1);w2=V_(R_GUARD,HL=(.10,-.20,-.34),HR=(-.34,.06,-.16),twist=-.80,hy=.70,bend=.48,hip=(0,0,-.32));h2=V_(R_GUARD,HL=(.40,-.28,.20),HR=(-.40,.12,-.20),twist=.70,hy=-.60,bend=.06,hip=(0,-.10,-.14),FL=(.16,-.42,0),FR=(-.16,.30,0));dk=V_(R_GUARD,bend=.66,side=.34,hip=(.10,.02,-.40),hp=-.40,HL=(.20,-.30,.04),HR=(-.26,-.26,-.02),twist=.1)
        w3=V_(R_GUARD,HR=(-.32,.14,.36),HL=(.26,-.34,-.08),twist=-.80,hy=.70,bend=-.10,hip=(0,.02,-.10),FL=(.15,-.40,.06),FR=(-.16,.34,0),eR=(-1.,.6,.4));h3=V_(R_GUARD,HR=(-.02,-.44,.18),HL=(.38,.02,-.16),twist=.36,hy=-.30,bend=.22,hip=(0,-.06,-.12),FL=(.16,-.30,0),FR=(-.16,.36,0),fpR=.7);cght=V_(h3,bend=.06,hp=.12,hip=(0,.0,-.08),HL=(.40,-.08,-.10))
        p=pk(t,[(15.46,w1),(15.56,w1),(15.78,h1,'i'),(15.95,h1),(16.38,w2),(16.48,w2),(16.68,h2,'i'),(16.84,h2),(17.06,V_(R_GUARD,bend=.3)),(17.24,dk,'o'),(17.40,dk),(17.86,w3),(18.12,V_(w3,twist=-.92)),(18.44,h3,'i'),(18.54,h3),(18.95,cght,'o'),(20.,V_(cght,bend=.0,hp=.16),'l')])
        if t<15.46:p=mixp(run(8.5*(t-15.)+1.2,.62,dgL=1,dgR=1,HL=(.30,.30,-.26),HR=(-.32,.28,-.20)),w1,sm(t,15.30,15.46))
        S['R']=q=fig(p,t,rp,yr,wind=(-.18,.24,.03));cp_=vp+nz(rp-vp)*.62+A([0,0,1.66])
        if t>18.30:
            u=ei(t,18.30,18.50,1.6) if t<18.5 else 1;Rq,Tq=q['xf'];h0=Rq@rig.body(cast.RV,dict(q,wL=None,wR=None))['R']['h']+Tq;w_=lp(h0,cp_,u);reach(q,'R',w_);v=S['V'];Rv,Tv=v['xf'];h1_=Rv@rig.body(cast.VK,dict(v,wL=None,wR=None))['L']['h']+Tv;n_=nz(vp-rp);tw=cp_+n_*.02+A([0,0,-.11]);reach(v,'L',lp(h1_,tw,sm(t,18.36,18.5)))
            if t>18.42:grip(v,'L',(0,0,1.),-n_);v['kL']=(3.0,3.1,3.2,3.3)
        S['dgf']=1.0;a=math.radians(-62+150*sm(t,15.0,18.45)) if t<18.5 else 0
        if t<18.5:c_=lp(vp,rp,.48)+A([0,0,1.16+.14*sm(t,17.4,18.4)]);rr=3.95-.55*sm(t,17.6,18.5);S['cam']=(c_+A([math.cos(a)*rr,math.sin(a)*rr,.02-.35*math.sin((t-15)*.9)]),c_,50);S['roll']=-10*math.cos((t-15)*1.1);S['skip']=[(-1,-1.2)];S['side']=1
        else:
            u=sm(t,18.5,20.);n_=nz(vp-rp);sd=A([n_[1],-n_[0],0]);sd=-sd;hd=rp+A([0,0,1.50]);S['cam']=(lp(cp_+sd*3.25+n_*.12+A([0,0,-.42]),hd+sd*1.15+n_*.62+A([0,0,-.14]),u),lp(cp_+A([0,0,-.08])+n_*.06,hd+n_*.17+A([0,0,.02]),u),lp(44,40,u));S['roll']=lp(-12,-4,u);S['skip']=[(-1,-1.2)];S['side']=1
        S['light']=dict(sh=3.,r2='#8B5CF6',r2k=.6)
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.95);fw=nz(vp-rp);sd=A([-fw[1],fw[0],0]);Z_=A([0,0,1.]);ch=rp+A([0,0,1.22])
            for ts,x,y,z0,rad,a0,a1,w_ in((15.60,-sd,fw,.10,.95,-.7,2.7,.15),(16.52,nz(-Z_*.8+sd*.5),fw,-.10,.95,-.6,2.6,.15),(18.20,nz(Z_*.9-sd*.3),fw,.18,.92,-.9,1.25,.14)):
                e=sm(t,ts,ts+.18);f=1-sm(t,ts+.16,ts+.40 if ts<18 else 19.4)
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
        sq=sm(t,20.15,21.4);trem=.004*math.sin(t*150)*sq;grb=cp_+A([0,0,.345])+n_*.03;V0=V_(W_BRAWL,HL=(.24,-.50,.10),HR=(-.10,-.56,.26),twist=.02,hy=.0,bend=.12,hip=(0,0,-.10),hp=.16);S['V']=v=fig(V0,t,vp,yv,wind=(.16,.16,.02));reach(v,'L',cp_+n_*.02+A([0,0,-.13]));grip(v,'L',(0,0,1.),-n_);v['kL']=(3.0,3.1,3.2,3.3);reach(v,'R',grb+n_*.085+A([trem,trem,-.02])-sd*.0);grip(v,'R',(0,0,1.),-n_);v['kR']=(3.7-.4*(1-sq),)*4
        q=V_(R_GUARD,HR=(-.02,-.44,.18),HL=(.40,-.08,-.10),twist=.30,bend=.02,hp=.10,hip=(0,0,-.08),FL=(.16,-.30,0),FR=(-.16,.36,0),fpR=.7);S['R']=q=fig(q,t,rp,yr,wind=(.10,.16,.02));reach(q,'R',cp_);q['fR']=RZ(yr).T@nz(n_+A([0,0,.05]));q['nR']=RZ(yr).T@nz(sd);S['dgf']=.04
        u=sm(t,20.,21.4);foc=cp_+n_*.02+A([0,0,.17]);S['cam']=(foc+sd*(1.38-.34*u)-n_*(.34-.16*u)+A([0,0,.04-.02*u]),foc,lp(36,32,u));S['roll']=lp(-6,7,u);S['side']=1;S['shk']=.5+sq*.8;S['light']=dict(sh=1.4,r2='#8B5CF6',r2k=.7);S['wk']=.6;S['skip']=[(-1,-1.2)]
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.95);b=GR['R']['bdir'];o=GR['R']['h']+nz(GR['R']['f'])*.03;k=sq;q=random.Random(4)
            for i in range(9):   # white-hot stress lines crawling along the blade
                z=.060+.026*i;y0=q.uniform(-.012,.012)
                if k*9.5<i*.8:continue
                P0=[o+b*(z+.012*j)+n_*(y0+(.010 if j%2 else -.010)*q.uniform(.6,1.4))+sd*.0092 for j in range(5)];ribbon(P0,A([.0007,.0024,.0028,.0022,.0004])*(.5+k),EH*(1-k)+WH*k,1.,0);ribbon(P0,A([.001,.006,.007,.005,.001])*(.5+k),EM,.5*k,1)
            if k>.25:stream(o+b*.20+sd*.02,sd+A([0,0,.3]),t,int(34*k),(.6,2.4),.8,.30,8,.0045,(EH,WH),1.,4.)
            glow(o+b*.20+sd*.03,.12*k,EH,.35*k)
            if t>=21.5:flash(o+b*.20+sd*.05,.20,1.,(WH,VI,INKC),6)
        S['fx']=fx_;return
    if t<24.0:   # ---- shards, torn sleeve, and the wind-up
        lift=sm(t,22.75,23.35);sp=sm(t,23.30,23.72);go=ei(t,23.72,24.02,1.8);a=lift
        rec=V_(R_GUARD,HR=(-.40,-.10,.10),HL=(.34,-.28,.02),twist=-.50,bend=-.16,hp=.16,hy=.30,hip=(0,.05,-.10),FL=(.16,-.34,0),FR=(-.17,.36,0));grab=V_(R_GUARD,HL=(.30,-.44,.02),HR=(-.34,-.22,-.06),bend=.26,twist=.30,hp=-.05,hip=(0,0,-.08));hang=P(FL=(.13,.06,-.02),FR=(-.13,.20,.10),fpL=.9,fpR=1.,bend=.20,twist=.10,hp=.14,HL=(.20,-.38,.06),HR=(-.36,-.16,-.18),kL='claw',kR='fist',eL=(1.,.3,-.3),eR=(-1.,.6,-.3),dgR=1,dgL=0)
        b_=V_(W_BRAWL,HL=(.20,-.52,.16),HR=(-.24,-.52,.20),twist=.0,hy=.0,bend=.05,hip=(0,0,-.10));tear=V_(W_BRAWL,HL=(.24,-.50,.0),HR=(-.60,-.18,.16),twist=-.62,hy=.55,bend=.0,hip=(-.04,0,-.12));hol=V_(W_BRAWL,HL=(.14,-.62,.16),HR=(-.40,-.30,-.20),twist=-.10,bend=-.04,hp=.10,hip=(0,0,-.06),hy=.1);wu=V_(hol,HL=(.44,-.34,.20),twist=.90,hy=-.7,bend=-.08);rel=V_(hol,HL=(-.10,-.66,.06),twist=-.75,hy=.60,bend=.34,hip=(0,-.10,-.20))
        yv2=yv-.0-1.0*sp*0;S['V']=v=fig(pk(t,[(21.55,b_),(21.95,b_),(22.22,tear,'o'),(22.62,V_(tear,twist=-.5)),(22.95,V_(hol,HL=(.10,-.60,.0))),(23.35,hol),(23.72,wu),(24.02,rel,'i')]),t,vp,yv,wind=(.18,.18,.02))
        q=fig(pk(t,[(21.55,V_(rec,HR=(-.10,-.40,.18))),(21.72,rec,'o'),(22.12,grab),(22.28,V_(rec,twist=.55,HL=(.42,.06,-.10),side=-.2),'o'),(22.70,V_(rec,bend=.15)),(23.05,hang),(24.02,V_(hang,FL=(.14,.30,.10),FR=(-.13,.42,.24)))]),t,rp-n_*.10*sm(t,21.55,21.72)+n_*.10*lift,yr,wind=(.14,.18,.02))
        if t>22.80:   # held up by the chest strap
            Gv=rig.body(cast.VK,dict(v,wR=None,wL=None));Rv,Tv=v['xf'];hh=Rv@Gv['L']['h']+Tv;ce=hh-Rv@Gv['CM']@A([0,.20,0])*1.+A([0,0,-.08]);R_,T_=q['xf'];Gq=rig.body(cast.RV,dict(q));cq=R_@Gq['ch']+T_;q['xf']=(R_@np.eye(3),T_+(ce-cq)*sm(t,22.80,23.10));grip(v,'L',(0,0,1.),nz(ce-hh))
        S['R']=q;u=sm(t,21.55,23.9);mid=(vp+rp)/2;S['cam']=(mid+sd*(3.25+.35*u)-n_*(.75-.6*u)+A([0,0,lp(.95,.62,u)]),mid-n_*.12+A([0,0,lp(1.30,1.48,u)]),lp(47,51,u));S['roll']=lp(9,-6,u)-8*go;S['side']=1;S['light']=dict(sh=2.8);S['dgf']=.3;S['skip']=[(-1,-1.2)]
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.95);o=cp_+A([0,0,.18]);w=t-21.5;sparks(o,t,21.5,60,sd+A([0,0,.6]),.9,(2,8),.6,61,6.,.011,(WH,VC,VI,EH));C.fr.add(SHD.mesh(w));p,R_=tippath(t);C.fr.add(place(DAG['tip'],R_,p))
            if w>.8 and t<22.75:stream(p,-TIPV+A([0,0,.5]),t,18,(1,3),.35,.25,4,.006)
            for ts in(22.20,):sparks(rp+A([0,0,1.35])-sd*0+n_*.1,t,ts,16,sd+A([0,0,.4]),.8,(1,3),.5,int(ts*9),4.,.010,(L_('#252834'),L_('#343849')));flash(rp+A([0,0,1.35])+sd*.3,.22,(1-cl((t-22.2)/.1))*(t>=22.2),(WH,VC,INKC),5)
            if t>23.72:lines(t,A([.95,-.3,0]),GR['ch'],36,(1.1,1.1),(.5,1.6),.008,WH,.8*go,4,18.,5.,0,.45)
        S['fx']=fx_;return
    # ---- 24.0 - 28.0: across the vault into the second pillar
    im=A([PB[0]-.62,PB[1]-.02,1.42]);a=t-24.62;fin=A([2.72,-1.24,0])
    if t<25.02:
        g=ei(t,24.0,24.62,1.1);st=vp+A([.62,.10,1.75]);f_=max(0,a-.05);ctr=lp(st,im,g)+A([0,0,.55*math.sin(pi*g)]) if a<0 else A([im[0]-.60*sm(t,24.68,24.98),im[1],max(.98,im[2]-3.4*f_*f_)]);y_=yw(-1.,.02)
        hitp=P(FL=(.22,-.34,.28),FR=(-.20,-.12,.34),bend=-.40,twist=.12,side=-.10,hp=.40,HL=(.46,.08,.14),HR=(-.44,.10,.08),kL='claw',kR='fist',fpL=.3,fpR=.4,dgR=1,dgL=0);fr_=V_(R_THROWN,dgR=1,kR='fist');fr_['dgL']=0
        S['R']=fig(flail(pk(t,[(24.,fr_),(24.60,V_(fr_,bend=.8)),(24.67,hitp,'o'),(24.76,hitp),(24.96,V_(R_KNEEL,dgR=1,dgL=0,bend=.95)),(25.02,V_(R_KNEEL,dgR=1,dgL=0,bend=1.0))]),t,.7*(a<0)),t,ctr,y_,lean(y_,-.95+.25*sm(t,24.5,24.62) if t<24.62 else -.70*(1-sm(t,24.70,24.94)),.25*math.sin(g*3)),(.7*(a<0)+.1,.1,.05),(0,0,.98))
        V1=V_(W_BRAWL,HL=(-.16,-.62,-.05),twist=-.80,hy=.65,bend=.40,hip=(0,-.12,-.24));S['V']=fig(pk(t,[(24.,V1),(24.5,V_(V1,bend=.30)),(25.02,W_STAND)]),t,vp+A([.10,0,0]),yv+1.05,wind=(.25,.05,.02));u=sm(t,24.0,24.9);S['cam']=(lp((-1.1,-5.2,4.6),(1.7,-4.9,1.9),u),lp(A(ctr,float)+A([.25,0,-.25]),A([2.95,-1.2,1.05]),sm(t,24.5,24.95)),lp(47,45,u));S['roll']=lp(-12,5,u);S['light']=dict(sh=5.)
        def fx_(GR,GV,S):
            ruins(t);PLC(t,7.95);p,R_=tippath(t);C.fr.add(place(DAG['tip'],R_,p))
            if a<0:lines(t,A([1.,-.05,0]),ctr,56,(1.5,1.5),(.7,2.4),.012,WH,.8,5,24.,8.,0,.5)
            else:flash(im+A([.1,0,0]),.95,1-cl(a/.12),(WH,EH,INKC),8);sparks(im,t,24.62,54,(-1,0,.4),.9,(3,10),.6,71);dust(im+A([.1,0,-.2]),t,24.62,20,.18,1.2,1.7,.9,(-.5,0,0),4,'du3');spikes(im+A([.15,0,0]),t,24.62,1.1,16,.28,.5,DUST,2);dust(A([2.95,-1.2,0]),t,24.95,12,.15,.7,1.,.25,(0,0,0),6,'du2')
        S['fx']=fx_;return
    vq=A([-.10,-1.12,0]);S['V']=breathe(fig(V_(W_STAND,hp=.12) if t<26.4 else V_(W_STAND,HL=(.48,-.12,-.44),HR=(-.48,-.12,-.44),hp=.08),t,vq if t>=26.9 else A([-.4,-1.15,0]),yw(1.,-.03),wind=(-.05,.20,.02)),t,1.);sl=eo(t,24.95,25.5,2.)
    lk=sm(t,26.0,26.6);q=pk(t,[(25.02,V_(R_FOURS,dgR=1,bend=.95,hp=-.45)),(25.5,V_(R_FOURS,dgR=1,hp=-.66),'o'),(26.3,V_(R_FOURS,dgR=1,hp=-.84,bend=.72)),(26.9,V_(R_FOURS,dgR=1,hp=-.90,bend=.68)),(28.,V_(R_FOURS,dgR=1,hp=-.92,bend=.62))]);S['R']=breathe(fig(q,t,lp((3.05,-1.22,0),fin,sl),yw(-1.,-.10),wind=(.14,.05,.02)),t,2.2 if t<25.2 or t>27.5 else 1.,6.)
    for L,y in(('L',-.26),('R',.24)):R_,T_=S['R']['xf'];reach(S['R'],L,T_+R_@A([(-1 if L=='R' else 1)*.20,-.34+(.05 if L=='R' else 0),.10]))
    if t<26.9:u=sm(t,25.02,26.9);S['cam']=(lp((.75,-2.15,.74),(1.02,-1.78,.80),u),lp((2.36,-1.27,.62),(2.26,-1.26,.70),u),lp(42,34,u));S['roll']=lp(-9,-2,u);S['side']=1;S['light']=dict(sh=2.)
    else:u=sm(t,26.9,28.);S['cam']=(lp((3.55,-.55,1.02),(3.35,-.70,1.02),u),lp((-1.6,-2.62,1.05),(-1.9,-2.92,1.06),u),lp(34,24,u));S['roll']=lp(4,0,u);S['light']=dict(sh=3.)
    def fx_(GR,GV,S):
        ruins(t);PLC(t,7.95)
        if t<26.2:dust(A([2.9,-1.2,0]),t,24.95,14,.16,1.1,1.,.3,(-.3,0,0),6,'du2')
        for i in range(3):   # crumbs still falling from the cracked pillar
            ph=((t*1.3+i*.37)%1);C.fr.add(Mesh((rocks_(1,60+i)[0]*.018+A([PB[0]-.55-.08*i,PB[1]+.2*(i-1),1.3-1.2*ph*ph])),RT.astype(np.int32),'rub',.5,True))
        if t>27.25:
            k=pk_(t,27.35,27.55,28.0);g=A([S0[0],S0[1],1.14]);star(g+A([.1,0,0]),.62*k,VI,4,.0,.07,1,0,.05,1,0);star(g+A([.1,0,0]),.36*k,WH,4,.0,.09,1,0,.08,1,0)
        if t<26.9 and 27.<t:pass
    S['fx']=fx_
SHD=Chunks(26,31,lambda q,n:np.tile(A([-2.27,-.10,1.80]),(n,1))+q.normal(0,.03,(n,3)),lambda q,n,p:np.c_[q.normal(0,2.2,n),q.normal(0,2.2,n),q.uniform(.5,4.,n)],(.015,.055),'dblade',sh=(.35,1.,1.6))
TIPV=nz(A([.86,.50,0]));TIP0=A([-2.27,-.10,1.80])
def tippath(t):   # the broken point: spins through the air, hits the floor, skids across the cracks and stays there
    a=max(0,t-21.5);v=TIPV*2.0+A([0,0,1.7]);tl=.80
    if a<tl:p=TIP0+v*a+A([0,0,-4.9*a*a]);R=RZ(a*9)@RX(a*17)
    else:b=min(a-tl,1.15);p=TIP0+v*tl;p[2]=.035;p=p+TIPV*(2.0*b-.87*b*b);R=RZ(.80*9+7*b-3.*b*b)@RX(pi/2)
    p=p.copy();p[2]=max(p[2],.035);return p,R
