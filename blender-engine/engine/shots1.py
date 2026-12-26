def part1(t,S_,side=0):
    w=clock(t);rt=rate(t);R_=K_=None;roll=0.
    if t<3.20:   # ================================================ 1 through the rose window
        o=jaxway(w);b=P(FL=(.30,-.42,.50),FR=(-.24,-.20,.10),hip=(0,.06,-.10),bend=.30,twist=.42,side=-.10,hy=-.42,hp=-.02,hr=.10,HL=(.10,-.42,-.12),HR=(-.30,-.40,-.06),kL='claw',kR='fist',fL=(-.75,-.45,.10),nL=(0,-.35,-.95),eL=(.9,.5,-.5),eR=(-1.,.4,-.2),fpL=.3,fpR=.6,knL=(.4,-1,.4),knR=(-.4,-1,.2),face=0)
        pull=sm(t,.95,1.45);b=P_(b,HL=A(b['HL'])+A([.02,-.03,.06])*(1-pull)+A([.16,-.02,.04])*pull);b['HR']=A(b['HR'])+A([-.03,.02,-.02])*pull;b=flail(b,w*1.0,.6)
        Mj=rig.RX(.62+.25*math.sin(w*1.3))@rig.RY(-.18+.35*w*.5);R_=about(b,o,1.42,Mj,wind=(.12*math.sin(w*21),.42+.10*math.sin(w*26),.18),t=t);S_['js']=.55
        an=kf(t,[(0,.62),(1.8,.98),(2.5,1.25),(3.2,1.7)]);r_=kf(t,[(0,2.75),(1.8,2.05),(2.4,2.5),(3.2,4.4)]);cam_=(o+A([r_*math.sin(an),-r_*math.cos(an),kf(t,[(0,-.55),(1.8,-.05),(3.2,-.9)])]),o+A([.05,.10,kf(t,[(0,.10),(1.8,.30),(3.2,0.)])]),kf(t,[(0,56),(1.8,48),(2.2,62),(3.2,58)]));roll=kf(t,[(0,-26),(1.8,12),(2.75,372,'s'),(3.2,360)]);S_.update(md=('high',None,0),sets=('nave','bells','shaft','trussup','sky'),ks=1)
        def fx(G,K):
            HEADS[:]=[G['hc'],G['hc']-A([0,0,.22]),G['ch']];wb=w+.10;glassy(GLS,wb);glassy(GLS2,wb);stones((0,RY_-.6,7.6),wb,0,46,(2.5,7.5),(0,-1,.05),3,(.05,.26),.55,1.6,4.,None,1.,'boul',.7,2.);M=CB[0]
            for i in range(9):   # panes tumbling right past the lens
                q=random.Random(i*17+3);T_=.62;a=(w*1.0+q.random()*T_)/T_;j=math.floor(a);u=a-j;q=random.Random(i*17+j*7);sd=q.choice((-1,1));p=CB[1]-M[:,2]*lp(2.4,.55,u)+M[:,0]*sd*q.uniform(.26,.62)+M[:,1]*q.uniform(-.75,.75);r_=q.uniform(.05,.13);an_=w*q.uniform(1.5,4)+i;Mm=rig.RX(an_)@rig.RY(an_*.7+i);m=q.choice((3,4,5));V=p+A([(math.cos(b_)*r_*q.uniform(.6,1.1),math.sin(b_)*r_*q.uniform(.6,1.1),0) for b_ in(2*pi*k/m for k in range(m))])@Mm.T
                if clearface(p,r_*1.3):Y[('gr','ga','gb')[i%3]].add(np.concatenate([V+Mm[:,2]*.004,V-Mm[:,2]*.004]),[tuple(range(m)),tuple(range(2*m-1,m-1,-1))]+[(k,k+m,(k+1)%m+m,(k+1)%m) for k in range(m)])
            embers(t,G['ch'],(1.3,1.6,1.2),34,.020,.5,3,clock_=w*1.4)
            for L_ in'LR':
                for i in range(5):e=G['hip']+(G['ch']-G['hip'])*(.3+.15*i);
            for i in range(4):   # his jacket is smoking
                ph=(w*1.6+i*.25)%1;q=random.Random(i+int(w*1.6+i*.25)*9);p=G['ch']+G['CM']@A([(-.18,.18,-.1,.15)[i],.13,-.12])+A([0,.9,.25])*ph;(ball(p,.05+.09*math.sin(pi*ph)*1.,'dust',id=i) if clearface(p,.14) else None)
            sp=G['spoolR'];glow(sp,.20,ORG,.9);filament(np.stack([sp,(sp+G['L']['h'])/2+A([0,0,-.015]),G['L']['h']]),.004);(spark(sp,.12,HOT,1.6*pulse(t,1.18,3),t*5) if t>1.18 else None)
            cloudwisps(w,o,(0,1,0),7,4.,6.,(.3,.9),2,1.6);sunflare(A([-60,-54,80.]),40,.8)
            if t>1.85:lines(o,(0,1,-.1),t,30,(2,2),(.8,3.),.010)
    elif t<4.05:   # ================================================ 2a the grapple and the swing
        T_=A([1.6,RY_-3.0,12.85]);L_=7.0;fire=3.36;th=kf(t,[(3.20,1.42),(3.38,1.36),(3.80,.05,'i'),(4.05,-.95,'l')]);o=T_+A([0,-math.sin(th),-math.cos(th)])*L_;o[0]=lp(.2,1.0,cl((t-3.2)/.85));d=nz(T_-o);up=d;f_=nz(A([0,1.,0])-up*up[1]);x_=np.cross(f_*-1,up)*-1
        b=P(FL=(.16,-.30,.20),FR=(-.18,.30,.34),hip=(0,0,0),bend=-.12,twist=-.40,HR=(-.10,-.16,.52),HL=(.42,-.10,.05),kL='open',kR='fist',fR=(0,0,1),nR=(1,0,0),hp=-.20,face=6 if t<3.6 else 8,fpL=.7,fpR=.9,knL=(.2,-1,.2),knR=(-.3,-1,.2));spin=2*pi*sm(t,3.62,4.05)*0
        Mb=np.stack([-np.cross(f_,up)*-1,-f_,up],1);Mb[:,0]=np.cross(Mb[:,1],Mb[:,2]);R_=about(flail(b,t,.4),o,0.,Mb,wind=-nz(A([0,math.cos(th),-math.sin(th)]))*.45,t=t)
        cam_=(kf(t,[(3.20,(2.4,-18.6,8.6)),(3.55,(2.6,-15.6,3.4)),(4.05,(2.4,-12.4,3.6))]),lp(o+A([0,0,.3]),(T_+o)/2,.10+.25*pulse(t,3.36,4)),kf(t,[(3.2,50),(3.6,50),(4.05,66)]));roll=kf(t,[(3.2,-14),(3.6,16),(4.05,-10)]);S_.update(md=('high',None,0),sets=('nave','bells','shaft','trussup','sky'),js=.55)
        def fx(G,K):
            h=G['spoolR'];g_=eo(t,3.24,fire,2);tip=lp(h,T_,g_);filament(np.linspace(h,tip,14)+A([0,0,1.])*(.05*np.sin(np.linspace(0,pi*3,14))*(1-g_))[:,None],.013,1.2);glow(h,.3,ORG,1.);spark(tip,.35,HOT,1.6,t*9);flecks(T_,t,fire,30,(1,5),(0,-1,.2),.9,.6,3);shock3(T_,CB[0][:,2],.2+1.4*eo(t,fire,fire+.3,2),.05,FIRE,1-cl((t-fire)/.3));glassy(GLS[:90],clock(t)*1.+.1);lines(o,(0,math.cos(th),-math.sin(th)),t,40,(2,2),(1.,3.),.012);embers(t,o,(1,1,1),16,.02);cloudwisps(t,CB[1]-CB[0][:,2]*5,(0,-1,.1),6,4.,14.,(.3,.8),4,1.8)
            for i in range(5):   # afterimages of the arc
                tt=t-.035*(i+1);h2=kf(tt,[(3.20,1.42),(3.38,1.36),(3.80,.05,'i'),(4.05,-.95,'l')]);
            if t>3.5:Q=[T_+A([0,-math.sin(a),-math.cos(a)])*(L_+.2) for a in np.linspace(min(1.4,float(th)+.75),float(th),20)];stroke(Q,.10,FIRE,.5,1.,t)
    elif t<4.90:   # ================================================ 2b both boots on the great gear
        hit=4.33;s=max(0,t-hit);z0=14.89;gx=A([.35,-3.5,z0]);G0=P_(KNEEL,FL=(.34,-.30,0),FR=(-.34,.16,0),fpR=.35,hip=(0,.02,-.42),bend=.62,twist=-.20,hp=-.62,hy=.05,HL=(.30,-.46,-.40),HR=(-.52,.10,.06),kL='claw',fL=(.2,-.3,-1),face=6);AIR=P_(TUCK,HR=(-.4,.2,.3),HL=(.4,-.2,.3),bend=.35,face=6);b=pk(t,[(4.05,AIR),(4.24,P_(G0,hip=(0,0,-.10),FL=(.22,-.20,.10),FR=(-.22,.10,.16),HL=(.45,-.2,.2),HR=(-.5,.1,.3))),(hit,P_(G0,hip=(0,.02,-.52),bend=.75),'i'),(4.52,G0)]);u=cl((t-4.05)/(hit-4.05));pos=lp(gx+A([-.6,-2.2,3.2]),gx,u*u*.6+u*.4);rot=.55*s;R_=figure(b,pos+A([math.sin(rot)*.6,.35*rot,0]),.35-rot*.5+(1-u)*2.2,wind=(.05,.15,.45*(1-u)+.12*pulse(t,hit,3)),t=t);S_['js']=.55
        cam_=(kf(t,[(4.05,(1.9,-6.4,z0+.25)),(hit,(1.35,-5.6,z0+.32)),(4.9,(.95,-5.2,z0+.40))]),lp(pos+A([0,0,.75]),gx+A([0,0,.62]),sm(t,4.2,4.4)),kf(t,[(4.05,68),(4.4,54),(4.9,48)]));roll=kf(t,[(4.05,-34),(4.4,-17),(4.9,-13)]);S_.update(md=('shaft',None,0),tl=LT['warm'],sets=('shaft','trussup','bells','nave','sky'),gz=z0,sun=0)
        def fx(G,K):
            for L_ in'LR':flecks(G[L_]['sole']+A([0,0,.03]),t,hit,34,(2.,7.),(0,-.2,.7),.9,.7,4+ord(L_),7.)
            dustcloud(gx,t,hit,8,.20,.8,1.3);shock3(gx+A([0,0,.05]),(0,0,1),.3+2.6*eo(s,0,.4,2) if t>=hit else .1,.07,FIRE,(1-cl(s/.4)) if t>=hit else 0);sunbeams(1.2,(-2,-4,24));dustm(t,gx+A([0,0,1]),(2,2,1.4),30);embers(t,gx+A([0,0,.6]),(1.4,1.4,.8),18,.018)
            if t<hit:lines(gx,(0,.4,-1),t,30,(2,2),(.8,2.),.012)
            for L_ in'LR':glow(G['spool'+L_],.16,ORG,.8)
            wipe(t)
    elif t<8.95:   # ================================================ 4 the king on his invisible throne
        z=NU[2]+.10*math.sin(t*1.5);b=throne(t);laugh=t<6.0;up=sm(t,7.55,8.15)
        fr=0;b['face']=talk(t,'A',fr);b=P_(b,HR=lp(b['HR'],(-.20,-.44,.02),up),fR=lp(b['fR'],(.10,-.25,1.),up),nR=lp(b['nR'],(.15,-1.,-.1),up),eR=lp(b['eR'],(-.8,.5,-.9),up),hp=.10+.08*sm(t,7.6,8.4),hr=.07+.03*math.sin(t*2));b['kR']=TWO if up>.4 else 'relax';b=shoulders(b,t)
        K_=figure(b,(0,NU[1],z),pi+.22,wind=wnd(t,.16,.05,-.02),t=t);hc=headof(rig.AU_,K_)
        if t<7.95:an=kf(t,[(4.9,pi-.52),(7.95,pi+.30)]);u=sm(t,6.6,7.95);cam_=(lp(A([0,NU[1],0])+A([3.5*math.sin(an),-3.5*math.cos(an),kf(t,[(4.9,.30),(7.0,1.2),(7.95,2.5)])]),hc+A([.30,1.75,-.10]),u),lp(A([0,NU[1],z+.95]),hc+A([0,0,-.16]),u),kf(t,[(4.9,58),(6.6,50),(7.95,38)]));roll=kf(t,[(4.9,13),(7.95,-4)])
        else:cam_=(hc+kf(t,[(7.95,(-.36,1.18,-.12)),(8.95,(-.20,.92,-.09))]),hc+A([-.02,0,-.05]),kf(t,[(7.95,37),(8.95,33)]));roll=kf(t,[(7.95,7),(8.95,2)])
        S_.update(b0=0)
        def fx(G,K):
            HEADS[:]=[K['hc']];rings(K,t,blaze=.8);(glassy(GLS,.55+(t-4.9)*.55),glassy(GLS2,.45+(t-4.9)*.50)) if t<7.3 else None;sunbeams(1.4);dustm(t,(0,2.5,2.4),(3,2.4,2.4),46);dustm(t,CB[1]-CB[0][:,2]*1.4,(1,1,1.4),14,3);glow(K['hip'],1.6,CRM,.10+.04*math.sin(t*9))
            for i in range(14):   # pebbles floating up under him
                q=random.Random(i);a=q.uniform(0,6.28)+t*.4;r_=q.uniform(.5,1.7);p=A([math.cos(a)*r_,NU[1]+math.sin(a)*r_,.3+q.uniform(0,2.2)+.12*math.sin(t*1.7+i)]);(chips([p],[.03+.06*q.random()],A([[t*q.uniform(.5,1.5)+i,i,t]]),'boul') if np.linalg.norm(p-CB[1])>.7 and clearface(p,.08) else None)
            wipe(t)
    elif t<9.80:   # ================================================ 4c two fingers, one flick
        fl=9.34;k=eo(t,fl-.03,fl+.07,2);an=sm(t,9.05,fl-.03);b=throne(t,HR=(-.20,-.46,.06+.05*an-.10*k),fR=lp(lp((.10,-.25,1.),(.10,.18,1.),an),(.05,-1.,-.25),k),nR=lp((.15,-1.,-.1),(.1,-.35,-1.),k),eR=(-.8,.5,-.9),hp=.18,face=6 if t<fl else 0);b['kR']=TWO;K_=figure(b,(0,NU[1],NU[2]+.10*math.sin(t*1.5)),pi+.38,wind=wnd(t,.16,.05,-.02),t=t);G0=rig.body(rig.AU_,b);h=K_['xf'][0]@G0['R']['h']+K_['xf'][1];hc=headof(rig.AU_,K_)
        cam_=(h+kf(t,[(8.95,(-.34,.92,-.12)),(fl,(-.30,.74,-.03)),(9.8,(-.10,.86,.04))]),lp(h+A([0,0,.05]),hc,.42),kf(t,[(8.95,40),(fl,35),(9.8,46)]));roll=kf(t,[(8.95,-10),(9.8,5)]);S_.update(md=('day','grav',sm(t,fl,fl+.2)*.8),tl=mixlt('day','grav',sm(t,fl,fl+.2)*.8))
        def fx(G,K):
            HEADS[:]=[K['hc']];rings(K,t,blaze=.8+1.2*k);tp=TIPA(K);sunbeams(1.2);dustm(t,h,(1,1,1),20);glow(tp,.30,CRM,.4*an+1.0*pulse(t,fl,4));spark(tp,.10+.42*pulse(t,fl,5),CR2,1.8*(.3*an+pulse(t,fl,4)),t*3)
            if t>=fl:shock3(tp,nz(CB[1]-tp+A([0,0,.6])),.03+1.5*eo(t,fl,fl+.35,2),.05,CRIM,1-cl((t-fl)/.35));shock3(tp,nz(CB[1]-tp+A([0,0,.6])),.02+.8*eo(t,fl+.05,fl+.45,2),.03,CRIM,1-cl((t-fl-.05)/.4));lines(tp,(0,.1,-1),t,16,(1,1),(.3,1.),.010,'cr2')
    elif t<11.40:   # ================================================ 5a the whole floor gives way
        hit=10.18;s=t-hit;u=sm(t,hit-.04,hit+.10);G1=P_(GUARD,face=6,hp=-.45,hy=.0);KN=P_(KNEEL,HL=(.40,-.30,-.40),HR=(-.42,-.16,-.46),bend=.72,hp=-.55,face=2);b=mix(P_(G1,face=3 if t>9.98 else 6),KN,u);b['face']=2 if u>.5 else b['face'];R_=figure(b,NJ-A([0,0,.10*u]),.18,wind=(.02,.02,-.40*u+.05),t=t);K_=figure(throne(t,HR=(-.24,-.46,-.10),fR=(.05,-.9,-.5),nR=(.1,-.35,-1.),face=0,hp=.3),(0,NU[1]-.6,NU[2]),pi,wind=wnd(t,.1,.05,-.05),t=t);K_['kR']=TWO
        cam_=(kf(t,[(9.80,(.9,4.6,9.4)),(hit,(.6,4.5,6.4),'i'),(11.40,(-.55,4.7,3.35),'o')]),NJ+A([0,-.10,.55]),kf(t,[(9.80,66),(hit,60),(11.4,46)]));roll=kf(t,[(9.8,-30),(hit,-6),(11.4,9)]);S_.update(md=('day','high',.35),tl=mixlt('day','warm',.5),stage=(A([0,3.3,1.5]),5.),sw={'*':.12*pulse(t,hit,1.5)},js=.55,sun=0)
        def fx(G,K):
            HEADS[:]=[G['hc']];rings(K,t,blaze=1.8)
            if t<hit+.02:d_=cl((t-9.84)/(hit-9.84));redwave(NJ,3.0,lp(7.5,.9,d_**1.6),1,t);shock3(NJ+A([0,0,lp(7.,.3,d_**1.6)]),(0,0,1),2.6,.10,CRIM,1.)
            else:
                w1=clock(t)-clock(hit);redwave(NJ,3.0+2.2*eo(s,0,.5,2),.9,1 if s<.16 else 0,t);cracks(NJ,5.2,.20+.80*eo(s,0,.55,3),3,19,.060);slabs(NJ,eo(s,0,.25,2),1.7,20,3);shock3(NJ+A([0,0,.12]),(0,0,1),.6+4.6*eo(w1,0,.45,2),.18,CRIM,1-cl(w1/.45));shock3(NJ+A([0,0,.06]),(0,0,1),.3+2.6*eo(w1,.05,.5,2),.10,CRIM,1-cl((w1-.05)/.45));stones(NJ+A([0,0,.1]),w1,0,70,(2.,6.5),(0,0,1),5,(.03,.15),.75,9.8,3.,0.,1.);[ball_puff(NJ+A([1.6*math.cos(i*.7),1.6*math.sin(i*.7),.1]),w1*2.2,0,i,.24,1.7,1.) for i in range(9)]
            downstreaks(t,NJ,2.8,26,1.,6.);sunbeams(1.3)
    elif t<13.55:   # ================================================ 5b pinned to one knee
        s=t-11.4;tr=.010*math.sin(t*83)+.006*math.sin(t*131);ld=sm(t,12.95,13.28);dn=ei(t,13.36,13.50,2);b=P_(KNEEL,HL=(.38,-.34,-.40),HR=(-.38,-.22,-.46),bend=.60,hp=-.42,hy=.05,side=.08+tr*2,face=2);b=P_(b,hip=A(b['hip'])+A([tr,0,tr]));UPP=P_(b,HL=(.34,-.30,.22),HR=(-.36,-.18,.20),bend=.36,hp=-.40,face=2);DN=P_(b,HL=(.34,-.32,-.52),HR=(-.36,-.24,-.52),fL=(.1,-.1,-1),fR=(-.1,-.1,-1),bend=.74,hp=-.55,face=2);b=mix(mix(b,UPP,ld),DN,dn);b['face']=2 if t<12.95 or t>13.3 else 6
        R_=figure(b,NJ-A([0,0,.12]),.10,wind=(.03,.03,-.34),t=t);hc=headof(rig.JX,R_);cam_=(kf(t,[(11.40,(1.45,1.35,.42)),(13.0,(.72,1.62,.48)),(13.55,(.95,1.0,.36))]),lp(hc+A([0,0,-.22]),NJ+A([0,0,.6]),kf(t,[(11.4,.35),(13.,.0),(13.55,.4)])),kf(t,[(11.4,50),(13.0,40),(13.55,56)]));roll=kf(t,[(11.4,9),(13.55,-7)]);S_.update(md=('day','high',.35),tl=mixlt('day','warm',.6),stage=(A([0,3.3,1.5]),5.),js=.55,sun=0,ks=1)
        def fx(G,K):
            HEADS[:]=[G['hc']];cracks(NJ,5.2,1.,3,19,.060);slabs(NJ,1.,1.7,20,3);downstreaks(t,NJ,2.4,40,1.,4.5);sunbeams(1.5);dustm(t,G['ch'],(1.6,1.6,1.4),26)
            for i in range(26):   # grit shivering off the floor
                q=random.Random(i);a=q.uniform(0,6.28);r_=q.uniform(.4,2.);p=NJ+A([math.cos(a)*r_,math.sin(a)*r_,.03+.10*abs(math.sin(t*(9+q.random()*9)+i))]);(chips([p],[.02+.04*q.random()],A([[t*3+i,i,t*2]]),'boul') if np.linalg.norm(p-CB[1])>.5 else None)
            for i,L_ in enumerate('LR'):h=G['spool'+L_];glow(h,.24+.3*ld,ORG,.7+1.*ld);(flecks(h,t,13.0+.08*i,16,(1,3),(0,0,1),.9,.5,i,5.) if ld>0 else None)
            embers(t,G['ch'],(.9,.6,.8),12,.016)
            if t>13.48:[(flare(G[L_]['h'],.5,HOT,1.6),glow(G[L_]['h'],1.2,ORG,1.4)) for L_ in'LR']
    elif t<15.00:   # ================================================ 5c twin recoil: out of the pressure
        u=(t-13.55)/1.45;Pth=[NJ,NJ+A([1.4,-.3,1.1]),NJ+A([3.0,-.9,3.0]),NJ+A([3.6,-1.8,6.2]),NJ+A([2.6,-3.0,11.])];uu=eo(u,0,1,1.25);o=cr(Pth,uu)+A([0,0,.75]);d=nz(cr(Pth,min(1,uu+.03))-cr(Pth,uu-.0));sp=2*pi*sm(t,13.75,14.35);BL=P(FL=(.12,-.34,.44),FR=(-.14,-.06,.34),hip=(0,0,0),bend=.10,hp=-.50,HL=(.50,-.10,-.22),HR=(-.50,-.10,-.22),kL='fist',kR='fist',fL=(.25,.10,-1),fR=(-.25,.10,-1),fpL=.5,fpR=.8,knL=(.2,-1,.4),knR=(-.3,-1,.2),eL=(1.,.5,.3),eR=(-1.,.5,.3),face=2)
        b=pk(t,[(13.55,BL),(13.75,BL),(13.95,TUCK),(14.2,TUCK),(14.45,BL)]);b['face']=2 if t<14.4 else 8;R_=about(b,o,.9,rig.RY(.75*(1-u)+.15)@rig.RX(0) if 0 else rig.RY(.70*(1-u))@rig.RZ(0),wind=-d*.5,t=t);
        if 13.75<t<14.35:R_=about(b,o,.9,rig.RY(.70*(1-u))@rig.RX(-sp),wind=-d*.4,t=t)
        K_=figure(throne(t,hy=-.35*sm(t,13.7,14.4),hp=.0-.2*u,face=0),(0,NU[1],NU[2]),pi+.2,wind=wnd(t,.14,.05,-.02),t=t);cam_=(kf(t,[(13.55,(-1.6,7.6,.55)),(14.2,(-1.2,7.9,.9)),(15.0,(-.6,7.4,2.6))]),lp(o,A([0,1.6,1.6]),kf(t,[(13.55,.55),(13.95,.18),(14.3,.0)])),kf(t,[(13.55,60),(14.0,46),(15.0,40)]));roll=kf(t,[(13.55,-12),(14.2,10),(15.,-8)]);S_.update(md=('day','high',.35),tl=mixlt('day','warm',.4),js=.55,stage=(NJ+A([0,0,1.]),4.))
        def fx(G,K):
            HEADS[:]=[K['hc']];rings(K,t,blaze=1.);cracks(NJ,5.2,1.,3,19,.060);slabs(NJ,1.,1.7,20,3);s=t-13.55;redwave(NJ,3.6+4*s,1.7*(1-cl(s/.35)),1 if s<.35 else 0,t);dustcloud(NJ+A([0,0,.2]),t,13.55,16,.42,1.5,2.3);stones(NJ+A([0,0,.1]),t,13.55,46,(2,7),(-.4,0,.9),7,(.03,.14),.7,9.8,1.4,0.);flecks(NJ+A([0,0,.2]),t,13.55,60,(3,9),(-.5,.1,.6),.9,.8,9);shock3(NJ+A([0,0,.15]),(0,0,1),.4+3.4*eo(s,0,.4,2),.16,FIRE,1-cl(s/.4))
            for sd,L_ in((-1,'L'),(1,'R')):   # the blast leaves the gauntlets on his forearms
                h=G[L_]['h'];el=G[L_]['el'];f=nz(h-el);dv=nz(f*.55-d*.75);root=el+(h-el)*.62;Ln=lp(1.9,1.15,u)*(1+.12*math.sin(t*61+sd));x=np.linspace(0,1,16);sw=nz(np.cross(dv,CB[0][:,2]));Q=root+dv*(x*Ln)[:,None]+sw*(.05*np.sin(x*8-t*38+sd)*x)[:,None]
                stroke(Q[::-1],.20*(1-.35*u),FIRE,.75,1.,t+sd);stroke(Q[:9][::-1],.11,('fl3','wh','wh'),.6,1.,t*1.3+sd);flare(root+dv*.06,.16,HOT,1.3);glow(root,.55,ORG,1.2);flecks(root+dv*.3,t,t-.05,10,(3,8),dv,.35,.3,int(t*30)+sd,5.,(.010,.034));shock3(root+dv*(.25+.9*((t*4+sd*.3)%1)),dv,.10+.22*((t*4+sd*.3)%1),.022,FIRE,1-((t*4+sd*.3)%1))
                for i in range(7):   # smoke trail hangs where he has been
                    tt=t-.05*(i+1)
                    if tt>13.6:uq=eo((tt-13.55)/1.45,0,1,1.25);p=cr(Pth,uq)+A([.34*sd,0,.35]);ball_puff(p,t,tt,i*3+(sd>0)+int(tt*30),.15,.7,.25,(0,0,-.4),near=1.)
            sunbeams(1.,);lines(o,d,t,22,(2,2),(.8,2.4),.011)
    elif t<16.50:   # ================================================ 6a the wild right hook
        s=t-15.;tp=15.86;U0=A([.35,1.2,18.4]);J0=lp((2.6,-4.2,17.9),(1.25,-.55,18.5),eo(t,15.,tp,1.4))+A([0,0,.35*math.sin(pi*cl(s/.86))]);J0=J0+(A([.5,1.4,-.2])*max(0,t-tp));dg=back(t,15.62,15.92,1.2);b=pk(t,[(15.,TUCK),(15.34,R_WIND),(15.62,R_WIND),(tp,R_HOOK,'i'),(16.12,P_(R_HOOK,twist=1.15,HR=(.22,-.44,.02)),'o'),(16.5,P_(TUCK,face=2))]);R_=figure(b,J0,pi+.35+.25*sm(t,tp,16.3),wind=(-.1,-.42,.1),t=t);K_=figure(floaty(t,side=-.06-.34*dg,hr=.05-.18*dg,hy=.18+.15*dg,hp=.06,face=0),U0+A([-.42*dg,.30*dg,0]),.0+.30,wind=wnd(t,-.10,.18,.0),t=t)
        cam_=(kf(t,[(15.,(3.6,-6.3,18.6)),(15.6,(2.55,-3.3,19.7)),(tp,(2.15,-2.4,19.75)),(16.5,(1.7,-2.0,19.6))]),lp(U0+A([-.05,0,1.45]),J0+A([0,0,1.2]),kf(t,[(15.,.35),(15.8,.18),(16.5,.10)])),kf(t,[(15.,66),(15.7,54),(16.5,50)]));roll=kf(t,[(15.,17),(15.8,-9),(16.5,-14)]);S_.update(md=('shaft',None,0),tl=LT['warm'],sets=('shaft','trussup','bells','nave','sky'),shR=0,shK=0,js=.55,sun=0)
        def fx(G,K):
            HEADS[:]=[K['hc']];rings(K,t,blaze=.7);h=G['R']['h'];M=CB[0];glow(G['spoolR'],.4,ORG,1.)
            if 15.66<t<16.2:k=min(1,(t-15.66)*7)*(1-cl((t-15.95)/.25));c=G['ch'];x=nz(h-c);cres(c+A([0,0,.02]),x,np.cross(A([0,0,1.]),x)*-1,np.linalg.norm(h-c)+.02,2.3*k,0.,.17*k,FIRE,t)
            if t>tp:   # the miss flies on and hits the truss behind him
                fp=lp((-.1,1.4,20.0),(-1.6,3.2,19.7),cl((t-tp)/.20));(stroke([lp(fp,A([.7,.6,20.1]),a) for a in np.linspace(1,0,16)],.16,FIRE,.6,1.,t) if t<tp+.24 else None);hp_=A([-1.6,3.1,19.7]);flecks(hp_,t,tp+.2,50,(2,8),(.2,-1,.2),.9,.8,5);dustcloud(hp_,t,tp+.2,6,.18,.8,.8);shock3(hp_,(0,1,0),.1+1.2*eo(t,tp+.2,tp+.5,2),.07,FIRE,(1-cl((t-tp-.2)/.3)) if t>tp+.2 else 0)
            embers(t,J0+A([0,0,1]),(1.4,1.4,1),20,.02);lines(J0,(.2,1,-.05),t,18 if t<tp else 8,(2,2),(.8,2.),.010);sunbeams(1.,(-2,-3,28));dustm(t,U0+A([0,0,1.]),(2,2,2),24)
    elif t<18.40:   # ================================================ 6b three swings, three misses
        x=lp(-1.2,3.3,(t-16.5)/1.9);U0=A([x+.42,-1.5,19.9+.12*math.sin(t*3)]);T3=(16.90,17.42,17.96);dv=sum(back(t,a-.16,a+.02,1.1)*(1-sm(t,a+.16,a+.36))*(1 if i%2==0 else -1) for i,a in enumerate(T3));K_=figure(floaty(t,side=.34*dv,hr=.22*dv,hip=(-.10*dv,0,0),hy=.10,hp=.05-.10*abs(dv),tilt=-.16,face=0 if t<17.6 else 6 if t<17.75 else 0),U0,PIN+.80,wind=(-.34,.03,.02),t=t)
        lun=sum(pulse(t,a-.05,6)*(t>=a-.05) for a in T3);J0=A([x-.92+.12*lun,-1.5,19.95+.10*math.sin(t*5)]);b=pk(t,[(16.5,R_WIND),(T3[0]-.14,R_WIND),(T3[0],R_HOOK,'i'),(T3[0]+.10,R_HOOK),(T3[1]-.14,L_WIND),(T3[1],L_HOOK,'i'),(T3[1]+.10,L_HOOK),(T3[2]-.14,R_WIND),(T3[2],P_(R_HOOK,HR=(.04,-.50,.24),twist=.7),'i'),(18.4,P_(R_HOOK,twist=1.1,HR=(.24,-.44,.10)),'o')]);b['face']=2 if t<17.5 else 7;R_=figure(b,J0,YX-.32,wind=(-.42,.03,.08),t=t)
        cam_=(kf(t,[(16.5,(x+.25,-5.1,20.35)),(17.6,(x+.75,-4.7,20.9)),(18.4,(x+.95,-4.25,20.6))]),A([x+kf(t,[(16.5,.02),(18.4,.18)]),-1.5,21.0]),kf(t,[(16.5,52),(18.4,47)]));roll=kf(t,[(16.5,-9),(17.4,8),(18.4,-7)]);S_.update(md=('shaft',None,0),tl=LT['warm'],sets=('shaft','trussup','bells','nave','sky'),shR=0,shK=0,js=.55,sun=0,gk=1.)
        def fx(G,K):
            HEADS[:]=[K['hc'],G['hc']];rings(K,t,blaze=.7)
            for i,a in enumerate(T3):
                L_='R' if i!=1 else 'L';s=t-a+.10
                if 0<s<.36:h=G[L_]['h'];c=G['ch'];k=min(1,s*12)*(1-cl((s-.16)/.2));xx=nz(h-c);cres(c,xx,A([0,0,1.]) if i==2 else np.cross(A([0,0,1.]),xx)*(1 if i==1 else -1),np.linalg.norm(h-c)+.03,2.1*k*(-1 if i==2 else 1),0.,.15*k,FIRE,t);flecks(h,t,a-.02,16,(2,6),(1,0,.1),.5,.5,i+3)
                if t>a:   # sparks fly on past his ear
                    u=(t-a)/.3;p0=A([U0[0]-.3,-1.5,21.35+(.12 if i%2 else -.05)]);(stroke([p0+A([1.9*max(0,u-b_*.35),(-.42 if i%2 else .42)+.5*u*(1 if i%2 else 1),.1*u]) for b_ in np.linspace(1,0,14)],.10*(1-u),FIRE,.5,1.,t) if u<1 else None)
            lines(U0,(1,0,0),t,24,(2,2),(.8,2.6),.010);embers(t,A([x,-1.5,20.8]),(1.6,.8,1.),18,.018);dustm(t,A([x,-1.,20.8]),(2,1.5,1.6),20)
            for L_ in'LR':glow(G['spool'+L_],.22,ORG,.8)
    elif t<20.30:   # ================================================ 6c "you're punching at ghosts, boy"
        U0=A([1.15-.10*(t-18.4),-1.25,19.55+.08*math.sin(t*2)]);hb=19.22;fl_=cl((t-(hb-.34))/.34);b=shoulders(floaty(t,hy=-.10+.10*math.sin(t*1.3),hp=.24,side=-.10-.10*sm(t,18.8,19.1),twist=-.30,HL=(.30,-.02,-.44),HR=(-.28,.10,-.44),hr=.10),t);b['face']=talk(t,'A',0);K_=figure(b,U0,-.10,wind=wnd(t,-.16,.10,.02),t=t);hc=headof(rig.AU_,K_)
        J1=cr([A([-3.4,-1.2,19.2]),A([-1.4,.8,21.5]),A([.6,1.9,21.9]),A([3.6,3.2,20.9])],cl((t-18.4)/1.5));b2=pk(t,[(18.4,TUCK),(18.9,R_WIND),(19.12,R_HOOK,'i'),(19.5,P_(R_HOOK,twist=1.1),'o'),(19.9,TUCK)]);b2['face']=2;R_=figure(b2,J1,2.0,wind=(-.4,-.1,.05),t=t)
        cam_=(kf(t,[(18.4,(.55,-4.0,19.15)),(20.3,(.92,-3.15,19.62))]),lp(hc+A([.12,.0,.10]),hc+A([.02,0,-.02]),sm(t,19.2,20.2)),kf(t,[(18.4,56),(19.3,48),(20.3,38)]));roll=kf(t,[(18.4,10),(20.3,-3)]);S_.update(md=('shaft',None,0),tl=LT['warm'],sets=('shaft','trussup','bells','nave','sky'),shR=0,shK=0,js=.55,sun=0,sw={'B3':-.42*math.sin((t-hb)*4.2)*math.exp(-(t-hb)*.55) if t>hb else 0.})
        BH=A([1.6,1.0,22.3])
        def fx(G,K):
            HEADS[:]=[K['hc']];rings(K,t,blaze=.8);fr=A([-1.2,-.4,20.9])
            if fl_>0 and t<hb+.05:h=lp(fr,BH,fl_);stroke([lp(fr,BH,max(0,fl_-.5*(1-a))) for a in np.linspace(0,1,18)],.17,FIRE,.7,1.,t);glow(h,.8,ORG,1.)
            flecks(BH,t,hb,70,(2,8),(-.2,-1,.0),.9,.9,8,7.);shock3(BH,(-.2,-1,-.2),.2+2.2*eo(t,hb,hb+.45,2),.09,FIRE,(1-cl((t-hb)/.45)) if t>=hb else 0);[shock3(BH,(-.2,-1,-.2),.4+3.4*eo(t,hb+.1*i,hb+.1*i+.7,2),.030,('fl2','fl3','fl3'),(1-cl((t-hb-.1*i)/.7)) if t>hb+.1*i else 0) for i in(1,2,3)]
            embers(t,hc+A([0,.8,0]),(1.4,.8,1.2),22,.018);dustm(t,hc,(1.6,1.,1.4),24);sunbeams(1.,(-2,-3,28))
    elif t<21.78:   # ================================================ 6d the spark that stayed (planted clue)
        hit=20.52;TP=A([-1.05,-2.95,17.40]);s=max(0,t-hit);u=cl((t-20.30)/(hit-20.30));src=TP+A([-1.8,-1.5,1.3]);p=lp(src,TP+A([0,-.10,0]),u**.8);cam_=(TP+kf(t,[(20.3,(-.75,-1.35,.40)),(hit,(-.42,-1.02,.20)),(21.78,(-.20,-.74,.10))]),TP+kf(t,[(20.3,(-.12,0,.10)),(hit,(-.02,0,.02)),(21.5,(.0,-.03,.02))]),kf(t,[(20.3,50),(hit,44),(21.5,38)]));roll=kf(t,[(20.3,-16),(21.5,6)]);S_.update(md=('shaft',None,0),tl=LT['warm'],sets=('shaft','trussup','bells','nave','sky'),sun=0)
        def fx(G,K):
            HEADS[:]=[];pin(p+A([0,-.03,0]),nz(TP-src+A([0,.6,0])) if t<hit else A([0,1.,0]),1.);e=p+A([0,-.08,0]);Q=np.linspace(e,src+A([-1.2,-1.,1.4]),24);sg=.25*eo(s,0,.5,2);Q=Q-A([0,0,1.])*(sg*np.sin(np.linspace(0,pi,24)))[:,None]+A([1.,0,0])*(.02*np.sin(np.linspace(0,14,24)+t*50)*math.exp(-s*3))[:,None];filament(Q,.0045,.8);pu=.55+.45*math.sin(t*11);glow(e,.20,ORG,.9*pu+.8*pulse(t,hit,5));spark(e,.10+.35*pulse(t,hit,6),HOT,1.5,t*2);flecks(e,t,hit,44,(.6,3.2),(0,-1,.3),.9,.8,3,5.,(.005,.018),near=.15);shock3(e,(0,1,0),.03+.55*eo(s,0,.3,2),.028,FIRE,(1-cl(s/.3)) if t>=hit else 0)
            for i in range(3):   # its glow creeps along the iron
                a=np.linspace(0,min(1.,s*.9),12);Q=TP+A([1.,0,0])*(a*(1.6 if i==0 else -1.4))[:,None]+A([0,-.05,(.0,.0,-.42)[i]]);(X.ribbon(Q,.016,ORG,.8*(1-.4*s),CB[0][:,2],(0,.5)) if t>hit+.05 else None)
            embers(t,TP+A([0,-.3,0]),(.6,.3,.6),12,.010);dustm(t,TP+A([0,-.4,0]),(.7,.3,.8),16,1,.005)
    elif t<23.25:   # ================================================ 7a out of nowhere: the backhand
        ap=21.90;con=22.40;O_=A([0,0,3.1]);s=max(0,t-con);w1=clock(t)-clock(con);kb=w1*1.9 if t>con+.12 else 0;Jp=O_+A([.58+kb,-.05,.02+.10*kb]);AL=P_(GUARD,FL=(.18,-.20,.22),FR=(-.18,.30,.32),fpL=.6,fpR=.8,hip=(0,0,0),hp=0,face=6);TL=P_(AL,hy=-.75,twist=-.55,face=3);HT=P_(THROWN,bend=-.42,side=-.30,twist=-.30,hp=-.55,hy=-.2,HL=(.46,-.42,.16),HR=(-.40,-.30,-.10),FL=(.22,-.42,.26),FR=(-.20,-.30,.10),face=3);HT2=P_(HT,HL=(.36,-.62,.05),HR=(-.36,-.56,.10),FL=(.22,-.62,.40),FR=(-.20,-.54,.30),bend=.20,face=3)
        b=pk(t,[(21.5,P_(R_HOOK,twist=1.0)),(21.8,AL),(22.12,AL),(22.26,TL,'o'),(con-.02,TL),(con+.01,HT,'h'),(22.56,HT),(23.25,HT2)]);b['face']=6 if t<22.16 else 3;R_=figure(b,Jp,YX+.12,rig.RY(-.12*sm(t,con,22.6)) if t>con else None,wind=(-.05-.5*(t>con),0,.05),t=t)
        W1=floaty(t,twist=.75,HR=(.24,-.34,.06),HL=(.36,.06,-.28),eR=(-.4,.1,.8),fR=(1.,-.1,.2),nR=(0,1.,.2),hy=-.70,side=.10,hp=.05,face=0,FL=(.14,-.18,.10),FR=(-.10,.02,.18));W0=P_(W1,twist=1.15,HR=(.34,-.16,.12),HL=(.30,.24,-.20),hip=(.05,.05,-.08),side=.16,bend=.14,hy=-1.0,face=6)
        WH=P_(W1,twist=-.55,HR=(-.12,-.60,.02),fR=(-.45,-1.,.05),nR=(.9,-.35,.1),eR=(-.8,.1,-.5),HL=(.50,.20,-.02),fL=(.6,.3,-.4),hip=(.02,-.14,-.10),tilt=.10,bend=.20,side=-.20,hy=.35,hp=.02,hr=.10,FL=(.18,-.44,.06),FR=(-.16,.46,.26),fpL=.4,fpR=1.,knL=(.2,-1,.1),knR=(-.3,-1,0),face=2);W2=P_(WH,twist=-1.15,HR=(-.52,-.22,.10),hy=.65,side=-.12);W3=P_(W2,twist=-1.35,HR=(-.56,.02,.08),bend=.10,face=0)
        q=pk(t,[(21.5,W1),(22.02,W1),(22.24,W0),(con,WH,'i'),(22.56,WH),(22.86,W2,'o'),(23.25,W3)]);q['face']=0 if t<22.1 else (2 if t<22.9 else 0);sc=eo(t,ap,ap+.10,2);K_=figure(q,O_+A([-.68+.24*ei(t,22.26,con,2)-.08*sm(t,22.6,23.2),.03,.02])+A([0,0,60.])*(0 if t>=ap else 1),YX-.30+.10*sm(t,22.1,con)-.20*sm(t,22.62,22.95),wind=(-.10,.05,.02) if t<22.26 else (-.30,-.12,.10),t=t);K_['kR']='open'
        cam_=(kf(t,[(21.5,(.9,-4.6,3.9)),(22.1,(.35,-3.6,4.0)),(22.34,(.24,-2.95,4.20),'i'),(22.56,(.24,-2.88,4.20)),(23.25,(.75,-2.75,4.05))]),O_+kf(t,[(21.5,(.15,0,1.0)),(22.3,(.10,0,1.10)),(22.56,(.10,0,1.10)),(23.25,(.45,0,1.10))]),kf(t,[(21.5,54),(22.1,52),(22.4,54),(23.25,56)]));roll=kf(t,[(21.5,-8),(22.3,7),(23.25,-6)]);S_.update(js=.55 if t<con else 1.,shR=0,shK=0,md=('day','grav',sm(t,22.1,22.4)*.7),tl=mixlt('day','grav',sm(t,22.1,22.4)*.6),stage=(O_+A([0,0,1]),2.5))
        def fx(G,K):
            HEADS[:]=[G['hc']]+([K['hc']] if t>ap else []);CO_=G['ch']+G['CM']@A([-.10,.10,-.22])
            if t>=ap-.06:shock3(O_+A([-.52,0,1.1]),CB[0][:,2],.1+1.2*eo(t,ap-.06,ap+.25,2),.05,CRIM,1-cl((t-ap+.06)/.31));glow(O_+A([-.52,0,1.1]),1.4,CRM,.9*pulse(t,ap,5))
            if t>=ap:rings(K,t,blaze=1.+1.*sm(t,22.,22.4),k=min(1,(t-ap)*8))
            if 22.28<t<22.62:h=K['R']['h'];c=K['ch']-A([0,0,.10]);xx=nz(h-c);k=min(1,(t-22.24)*12)*(1-cl((t-22.37)/.03));cres(c,xx,np.cross(A([0,0,1.]),xx),np.linalg.norm(h-c)+.04,1.5*k,0.,.11*k,CRIM,t)
            if t>=con+.12:   # the shock peels off his jacket
                for i in range(3):r0=.16+.95*eo(w1,.012*i,.13+.02*i,1.6);shock3(CO_+A([.18+.45*w1*6*(.4+.3*i),0,0]),(1,.05,.05),r0*(1-.18*i),.10-.02*i,CRIM,1-cl((w1-.05)/.09))
                flecks(CO_,w1*3.,0,60,(1.,6.),(1,-.1,.1),.7,.9,5,2.,(.012,.04),CRIM);stones(CO_,w1,0,16,(1,3.5),(1,0,.2),4,(.01,.03),.8,3.);lines(CO_,(1,0,.02),t,16,(2,2),(.6,1.6),.012)
            else:lines(O_,(1,0,0),t,14,(2,2),(.6,1.6),.009)
            embers(t,O_+A([0,0,1]),(1.4,.8,1.),14,.018);dustm(t,O_+A([0,0,1]),(2,1.4,1.6),20);sunbeams(1.)
    elif t<24.15:   # ================================================ 7b sixty feet, straight through the pillar
        cr_=23.80;u=(t-23.25)/(cr_-23.25);x=lp(1.2,8.45,u) if t<cr_ else 8.45+(t-cr_)*7.5;z=3.15+.25*math.sin(pi*cl(u))-(0 if t<cr_ else (t-cr_)*2.2);b=flail(P_(THROWN,HL=(.36,-.62,.05),HR=(-.36,-.60,.10),FL=(.22,-.66,.30),FR=(-.20,-.60,.46),bend=.62,hp=.10,face=3),t,.8);R_=about(b,(x,-.05,z+.9),PIN,rig.RY(.62),wind=(-.50,.04*math.sin(t*30),.08),t=t)
        cam_=(A([kf(t,[(23.25,3.2),(cr_,8.3,'l'),(24.15,9.0,'o')]),kf(t,[(23.25,-5.2),(23.65,-3.5),(24.15,-3.4)]),kf(t,[(23.25,3.3),(24.15,3.0)])]),A([kf(t,[(23.25,2.2),(cr_,7.9,'l'),(24.15,9.2,'o')]),0,3.6]),kf(t,[(23.25,56),(cr_,76),(24.15,74)]));roll=kf(t,[(23.25,-8),(24.15,7)]);S_.update(js=1.,shR=0,b0=1 if t>=cr_ else 0,md=('grav','day',.6+.4*sm(t,23.3,23.9)),tl=LT['day'])
        def fx(G,K):
            HEADS[:]=[G['hc']];Q=[A([lp(max(.4,x-3.6),x-.2,a),-.05,z+.95+.10*math.sin(a*8+t*9)*(1-a)]) for a in np.linspace(0,1,26)];stroke(Q,.20,CRIM,.6,.3,t)
            for i in range(5):shock3((x-.5-i*.75,-.05,z+.95),(1,0,0),.25+.16*i,.05,CRIM,max(0,.9-.18*i))
            lines((x,0,z),(1,0,0),t,44,(3,3),(1.4,4.),.013);PI_=A([RN_,0,3.4])
            if t>=cr_:pburst(PI_,t,cr_)
            sunbeams(.8);dustm(t,(x,0,3.5),(3,2,2),20)
    elif t<27.50:   # ================================================ 7c the ledge
        cr_=23.80;ld=24.72;st=25.70
        if t<25.35:
            x=kf(t,[(24.15,10.3),(ld,12.25,'l'),(25.35,13.85,'o')]);z=kf(t,[(24.15,1.9),(ld,.62,'i'),(24.92,.80,'o'),(25.10,.60,'i'),(25.35,.60)]);rl=kf(t,[(24.15,.6),(ld,2.2,'l'),(25.10,5.3),(25.35,6.283)]);b=pk(t,[(24.15,flail(THROWN,t,.8)),(ld,P_(TUCK,HL=(.46,-.3,.2),HR=(-.46,-.2,.1),face=3)),(25.10,P_(THROWN,bend=.7)),(25.35,P_(KNEEL,HL=(.40,-.10,-.44),HR=(-.42,.14,-.40),kL='claw',bend=.70,hp=.0,face=2))]);b['face']=2 if t>25. else 3;R_=about(b,(x,0,z+.18*(t>25.1)),PIN,rig.RY(-rl) if 0 else rig.RY(rl),wind=(-.4,.05,.1),t=t);
            if t>25.2:u=sm(t,25.2,25.35);R_=figure(P_(KNEEL,HL=(.40,-.10,-.44),HR=(-.42,.14,-.40),kL='claw',bend=.70,hp=.0,face=2),(x,0,.0),PIN,rig.RY((1-u)*-.35),wind=(-.4,.05,.1),t=t)
            cam_=(kf(t,[(24.15,(13.2,-6.6,1.5)),(25.35,(15.4,-5.2,.75))]),kf(t,[(24.15,(10.6,0,1.7)),(ld,(12.0,0,1.0)),(25.35,(13.7,0,.75))]),kf(t,[(24.15,58),(25.35,50)]));roll=kf(t,[(24.15,12),(25.35,-9)])
        else:
            s=t-25.35;x=kf(t,[(25.35,13.90),(st,14.72,'o'),(27.5,14.72)]);ris=sm(t,26.3,27.2);SL=P_(KNEEL,HL=(.36,-.24,-.52),HR=(-.40,.06,-.42),kL='claw',fL=(.1,-.5,-.8),bend=.72,hp=.42,hr=.16,side=.14,face=3);UPh=P_(SL,bend=.52,hp=-.26,hr=.05,hy=.06,face=0);b=mix(SL,UPh,ris);b=shoulders(b,t*1.5,2.2);b['face']=3 if t<26.55 else 9 if t<26.80 else 0
            R_=figure(b,(x,0,0),PIN,wind=wnd(t,.10,.14,.02),t=t);hc=headof(rig.JX,R_);cam_=(kf(t,[(25.35,(16.5,-1.75,.62)),(26.05,(16.45,-1.35,.42)),(26.12,(13.75,-1.45,.50)),(26.5,(13.55,-1.30,.62)),(27.5,(13.45,-.88,.80))]),kf(t,[(25.35,(x+.10,0,.50)),(26.05,(x+.02,0,.62)),(26.12,hc+A([0,0,-.20])),(26.4,hc+A([0,0,-.14])),(27.5,hc+A([0,0,-.03]))]),kf(t,[(25.35,64),(26.05,58),(26.12,50),(26.5,46),(27.5,38)]));roll=kf(t,[(25.35,19),(26.05,14),(26.12,10),(26.4,8),(27.5,3)])
        S_.update(js=1.,b0=1,md=('day','high',.5),sets=('nave','bells','ledge','sky','shaft'),ks=1 if t<25.35 else -1)
        def fx(G,K):
            HEADS[:]=[G['hc']];(pburst(A([RN_,0,3.4]),t,cr_,1) if t<25.35 else None)
            for i in range(16):   # the skid
                t0=24.75+i*.058;p=kf(t0,[(24.15,10.3),(ld,12.25,'l'),(25.35,13.85,'o'),(st,14.72,'o')]);ball_puff((p-.15,.3*math.sin(i*2.),.12),t,t0,i,.17,.95,.45,(-.3,0,.3))
            if t<st:flecks((float(np.clip(kf(t,[(ld,12.25),(25.35,13.85,'o'),(st,14.72,'o')]),12,15)),0,.05),t,t-.12,18,(1,4),(-1,-.3,.5),.6,.5,int(t*15),8.);stones((14.6,0,.05),t,25.3,20,(1,3.),(1,-.1,.3),5,(.02,.09),.5,9.8,2.4,None,1.,'boul',.4)
            stones((14.9,-.3,.0),t,26.0,9,(.2,1.),(1,-.2,.0),8,(.02,.06),.5,6.,1.5,None,1.,'boul',.3);cloudwisps(t,(15.5,0,-3),(0,1,.1),10,5.,2.,(.7,1.7),6,2.2);embers(t,G['ch'],(.8,.8,.7),12,.014);dustm(t,G['ch'],(1.6,1.6,1.2),18)
            for i in range(6):   # dust sliding off his back
                ph=(t*.9+i*.17)%1;p=G['ch']+A([.05+.25*ph,(i-2.5)*.07,.04-.35*ph]);(ball(p,.035*math.sin(pi*ph)+.004,'dust',id=i) if t>25.5 and clearface(p,.05) else None)
    elif t<30.65:   # ================================================ 8a "still breathing? let's end this."
        u=eo(t,27.5,28.3,2);U0=A([lp(8.2,AX,u),0,1.05+.10*math.sin(t*1.7)]);op=sm(t,27.7,28.4);b=command(t,op);b['face']=talk(t,'A',1);b=shoulders(b,t);K_=figure(b,U0,YX-.30,wind=wnd(t,-.10,.16,.10),t=t);hc=headof(rig.AU_,K_)
        cam_=(kf(t,[(27.5,(14.9,-1.5,.35)),(28.6,(13.9,-1.15,.55)),(30.65,(13.05,-.80,1.35))]),kf(t,[(27.5,(9.8,0,2.0)),(28.6,U0+A([0,0,1.1])),(30.65,hc+A([0,0,-.12]))]),kf(t,[(27.5,60),(28.6,56),(30.65,46)]));roll=kf(t,[(27.5,-9),(30.65,5)]);S_.update(b0=1,js=1.,md=('day','grav',.40*sm(t,27.6,28.6)),tl=mixlt('day','grav',.35),stage=(U0+A([.6,0,1.]),4.))
        def fx(G,K):
            HEADS[:]=[K['hc']];rings(K,t,blaze=1.15);boulders(t,(AX-.1,0,.6),eo(t,27.5,28.7,1.5),20,None,(1.15,1.95),0.,9,.8,(.11,.205));dustcloud((AX-.5,0,.0),t,27.55,10,.17,1.4,2.2,(0,0,0),0,2.4);glow(K['hip'],1.9,CRM,.35)
            for i in range(30):q=random.Random(i);ph=(t*q.uniform(.25,.6)+q.random())%1;a=q.uniform(0,6.28);p=A([AX+math.cos(a)*q.uniform(.5,3.),math.sin(a)*q.uniform(.5,2.6),ph*4.5]);(chips([p],[.02+.05*q.random()],A([[t*2+i,i,t]]),'boul') if np.linalg.norm(p-CB[1])>.8 and clearface(p,.08) else None)
            embers(t,(AX,0,1.6),(2.2,2.2,1.4),18,.018,1.2,0,('cr2','cr1'));dustm(t,(12,0,1.8),(2,2,1.6),26)
    else:   # ================================================ 8b "thanks for standing inside my trap."
        up=sm(t,30.75,31.9);SL=P_(KNEEL,HL=(.34,-.26,-.42),HR=(-.40,.02,-.36),bend=.55,hp=-.12,face=0);ST=P(FL=(.20,-.16,0),FR=(-.18,.18,0),fyL=.10,fyR=-.55,hip=(.07,0,-.06),hroll=-.10,side=.14,bend=.10,twist=-.46,hy=.38,hp=.06,hr=-.10,HL=(.30,-.10,-.40),HR=(-.32,-.04,-.42),kL='relax',kR='relax',knR=(-.5,-1,0),face=0)
        wip=sm(t,31.6,32.0)*(1-sm(t,32.55,32.95));b=mix(SL,ST,up);b['HR']=lp(b['HR'],(-.10,-.24,.17),wip);b['kR']='fist' if wip>.3 else b['kR'];b['fR']=A(lp((-.1,-.2,-1.),(.5,.05,.9),wip)) if wip>.02 else None;b['eR']=A(lp((-.7,.75,-.5),(-1.,.1,-.5),wip));g_=sm(t,33.0,33.75);b=P_(b,HL=lp(b['HL'],(.22,-.42,-.06),g_),HR=lp(b['HR'],(-.24,-.40,-.08),g_),eL=lp((.7,.75,-.5),(1.,.3,-.2),g_));b['kL']='fist' if g_>.2 else b['kL'];b['kR']='fist' if g_>.2 else b['kR'];b['face']=talk(t,'J',0,10,11);b=shoulders(b,t,1.4);R_=figure(b,(JXX,0,0),PIN+.16,wind=wnd(t,.20,.12,.0),t=t);hc=headof(rig.JX,R_)
        cam_=(kf(t,[(30.65,(12.35,-.85,.95)),(31.6,(12.55,-.70,1.45)),(33.2,(12.95,-.50,1.52)),(34.0,(12.80,-.45,1.42))]),kf(t,[(30.65,hc+A([0,0,-.15])),(33.2,hc+A([0,0,-.10])),(34.,hc+A([0,0,-.18]))]),kf(t,[(30.65,50),(33.2,37),(34.0,41)]));roll=kf(t,[(30.65,-8),(33.,-2),(34.,4)]);S_.update(b0=1,js=1.,md=('high','grav',.18),tl=LT['day'],stage=(A([12.5,0,2.]),3.),ks=1)
        def fx(G,K):
            HEADS[:]=[G['hc']]
            for i in range(16):   # boulder shadows of the storm drift past in front of him
                q=random.Random(i*3);a=2*pi*i/16+t*.5;p=A([AX+1.2+math.cos(a)*3.4,math.sin(a)*2.9,.6+q.uniform(-.2,2.6)+.1*math.sin(t*2+i)]);(chips([p],[q.uniform(.10,.28)],A([[t*.8+i,i,t*.5]]),'boul') if np.linalg.norm(p-CB[1])>.9 and clearface(p,.38) else None)
            cloudwisps(t,(17,0,-3.6),(0,1,.02),7,5.,1.6,(.8,1.8),8,3.);embers(t,G['ch'],(.9,.9,.8),14,.014);dustm(t,G['ch'],(1.6,1.6,1.2),24);[glow(G['spool'+L_],.16+.1*g_,ORG,.5+.8*g_) for L_ in'LR'];sunflare(A([-60,-54,80.]),40,.5)
            if 32.0<t<32.6:spark(G['hc']+G['HM']@A([.05,-.145,.0]),.05,HOT,1.4*math.sin(pi*(t-32.)/.6),.4)
    S_.update(R=R_,K=K_,cam=cam_,roll=roll,fx=fx)
def TIPA(K):o=rig.TIPS['AR'];M,T=S_CUR['K']['xf'];return M@((A(o[0])+A(o[1]))/2)+T
def pin(p,d,s=1.):   # copper tension-pin
    d=nz(d);p=A(p,float);Y['pin'].add(*rig.tube([p-d*.085*s,p-d*.06*s,p+d*.03*s,p+d*.05*s,p+d*.12*s],A([.020,.022,.022,.016,.002])*s,(.1,.3,.9),10,False));Y['fl2'].add(*rig.tube([p-d*.05*s,p-d*.03*s],[.0245*s]*2,(.1,.3,.9),10,False));v,f=rig.ring(p-d*.10*s,.020*s,.006*s,np.stack([nz(np.cross(d,A([.1,.3,.9]))),d,np.cross(nz(np.cross(d,A([.1,.3,.9]))),d)],1),12,5);Y['pin'].add(v,f)
def pburst(c,t,t0,late=0):   # the pillar explodes
    s=t-t0;stones(c,t,t0,90 if not late else 60,(2.,10.),(1,0,.06),12,(.06,.42),.55,9.8,2.2,.0,1.,'boul',.8,7.);stones(c,t,t0,40,(1.,5.),(-.4,0,.3),13,(.05,.25),.9,9.8,2.2,.0,1.,'boul',.8,7.);[ball_puff(c+A([0,.3*math.cos(i),.5*math.sin(i*1.7)]),t,t0,i,.55,2.0,1.6,(1.4,0,-.4),near=1.) for i in range(16)];flare(c,1.1*pulse(t,t0,7),HOT,1.3*pulse(t,t0,7));shock3(c,(1,0,0),.3+2.4*eo(s,0,.35,2),.035,('fl2','fl3','wh'),1-cl(s/.35))
