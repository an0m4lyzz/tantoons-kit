# usage: main.py <outdir> <frames>   env PCT SPP
from story import *
import time
SK=Show(rig.K,rig.KM,rig.kade);ST=Show(rig.T,rig.TM,rig.torren);A_=A
HUGE=A([0,0,-60.])
def visible(o,v):o.hide_render=not v
def tips(G):   # ends of the anchor: flukes and ring
    c_,ax,sd=G['anc'];up=np.cross(ax,sd);return dict(crown=c_+ax*.86,f1=c_+ax*.36+sd*.62,f2=c_+ax*.36-sd*.62,ring=c_-ax*.98,ax=ax,sd=sd,c=c_)
def clear(a,b):   # does this bolt cross a face on its way to the lens?
    for h in HEADS:
        d=b-a;k_=cl((h-a)@d/(d@d+1e-9));p=a+d*k_;v=h-CB[1];n_=np.linalg.norm(v);e=p-CB[1];z=e@v/n_
        if np.linalg.norm(e*(n_/max(z,.1))-v)<.36 and z<n_+.1:return False
    return True
HEADS=[]
def crackle(G,f,n=4,r=.012,amp=.09,reach=.5):
    T_=tips(G);q=random.Random(f//2*13+5);K=['crown','f1','f2','ring']
    for i in range(n):
        a,b=q.sample(K,2);a=T_[a];b=T_['c']+T_['ax']*q.uniform(-.7,.7) if q.random()<.6 else T_[b]
        if not clear(a,b):continue
        bolt(a+A([0,-.05,0]),b+A([q.uniform(-.1,.1),-.08,q.uniform(-.1,.1)]),f//2*17+i,amp,r,7,1)
    return T_
def crater(c,t,t0,seed=3,R0=1.35):
    if t<t0:return
    k=eo(t,t0,t0+.14);q=random.Random(seed)
    for i in range(13):
        a=2*pi*i/13+q.uniform(-.15,.15);L=R0*k*q.uniform(.7,1.25);w=.07*q.uniform(.7,1.2);P0=c+A([0,0,.013]);pts=[];p=A([.25*math.cos(a),.25*math.sin(a),0]);d=A([math.cos(a),math.sin(a),0]);s=A([-d[1],d[0],0]);m1=p+d*L*.5+s*q.uniform(-.13,.13);e=p+d*L+s*q.uniform(-.2,.2)
        Y['black'].add([P0+p+s*w,P0+p-s*w,P0+m1-s*w*.6,P0+m1+s*w*.6],[(0,1,2,3)]);Y['black'].add([P0+m1+s*w*.6,P0+m1-s*w*.6,P0+e],[(0,1,2)])
    for i in range(11):
        a=2*pi*(i+.5)/11+q.uniform(-.1,.1);r_=.62*q.uniform(.85,1.25);sz=q.uniform(.13,.22);p=c+A([r_*math.cos(a),r_*math.sin(a)*.8,.02+.05*k]);M=rig.RZ(a)@rig.RY(-.55*k-.15*q.random());v=[p+M@(A([x*sz*1.25,y*sz,zz*sz*.42])) for x,y,zz in((-1,-1,-1),(1,-.8,-1),(1,.8,-1),(-1,1,-1),(-.9,-.9,1),(.9,-.7,1),(.85,.75,1),(-.9,.85,1))]
        Y['shard'].add(v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],fix=True)
def splashwater(c,t,t0,n=26,v=5.5,seed=1,spread=.42,dirn=(0,0,1),r=.05,life=1.1):
    s=t-t0
    if 0<=s<life:
        for i,p,ve,a,z in spray(seed,n,c,s,dirn,spread,v*.4,v):
            if p[2]>.02:ball(p,r*(.5+z)*(1-.4*a),'wat',ve,1+min(1.3,.16*np.linalg.norm(ve)),(5,8))
def smokering(c,t,t0,n=12,R0=1.4,r=.22,k='smokel',life=.8,seed=2,rise=.35,flat_=.5):
    s=(t-t0)/life
    if 0<=s<1:
        q=random.Random(seed)
        for i in range(n):a=2*pi*i/n+q.uniform(-.2,.2);e=1-(1-s)**3;ball(c+A([math.cos(a)*R0*e,math.sin(a)*R0*e*flat_*1.6,.08+rise*e*q.random()]),r*q.uniform(.7,1.2)*math.sin(pi*min(1,s*.85+.15)),k)
def beatfx(t,c,R0=1.5,k=('green','gold')):   # floor rings and star sparks on the beat
    b=beat(t);n=int(math.floor(b));u=b-n
    ringd(c+A([0,0,.02]),(0,0,1),.25+R0*eo(u,0,1,2),.075*(1-u)+.004,k[n%2]);
    if u<.55:
        q=random.Random(n)
        for i in range(5):a=q.uniform(0,2*pi);d=A([math.cos(a),.4*math.sin(a),0]);p=c+d*(.55+.5*u)+A([0,-.2,q.uniform(.3,1.9)+.4*u]);star4(p,.10*(1-u/.55)*q.uniform(.6,1.3),['gold','green'][i%2],u*2)
def heal(G,t,a,b,n=30,seed=5):   # emerald sparkles lifting off him
    if a<t<b:
        q=random.Random(seed);w=math.sin(pi*(t-a)/(b-a))**.5
        for i in range(n):
            ph=(t*1.7+q.random())%1;ang=q.uniform(0,2*pi);p=G['hip']+A([.42*math.cos(ang),.36*math.sin(ang)-.12,-.5+1.7*q.random()+.35*ph]);s=.085*w*math.sin(pi*ph)*q.uniform(.6,1.4);star4(p,s,'green' if i%4 else 'white',ph*1.5)
def notes(t,c,sp=1.):
    for i in range(7):
        q=random.Random(i*7+int((t+i*.37)/1.9)*101);ph=((t+i*.37)%1.9)/1.9;s=-1 if i%2 else 1;p=c+CB[0][:,0]*s*(.72+.45*q.random()+.25*ph)+A([0,0,.6+1.9*ph+.1*q.random()]);z=.13*math.sin(pi*ph)**.6*q.uniform(.8,1.25)*sp
        if (CB[1]-p)@CB[0][:,2]<2.3:continue
        note(p,z,['green','gold','magenta'][i%3],.25*math.sin(t*5+i))
def aura(G,t,k=1.):   # swirling bands round shoulders and fists
    b=beat(t);pu=1+.10*math.exp(-3*(b%1))
    for h,s in((G['L']['h'],1),(G['R']['h'],-1)):
        a0=t*9*s;P0=[h+A([.105*pu*math.cos(a0+u),.105*pu*math.sin(a0+u),.05*math.sin(2*u)]) for u in np.linspace(0,4.2,12)];Y['green' if s>0 else 'gold'].add(*rig.tube(P0,.014*np.sin(np.linspace(.12,pi-.12,12))*k,(0,0,1),6))
    for j in range(2):
        a0=t*(5+j)*(1-2*j)+j*2;zz=G['ch'][2]-.05-.42*j;R_=.46-.02*j;P0=[A([G['ch'][0]+R_*math.cos(a0+u),G['ch'][1]+R_*.85*math.sin(a0+u),zz+.10*math.sin(u*1.5+t*4)]) for u in np.linspace(0,3.4,16)];Y[['green','gold'][j]].add(*rig.tube(P0,.017*np.sin(np.linspace(.1,pi-.1,16))*k,(0,0,1),6))
def confetti(t,c,n=60,H=9,R0=5.5,k=1.):
    for i in range(int(n*k)):
        q=random.Random(i+900);ph=(t*q.uniform(.10,.17)+q.random())%1;p=c+A([q.uniform(-R0,R0)+.4*math.sin(t*2+i),q.uniform(.45,7),H*(1-ph)]);a=t*q.uniform(3,7)+i;s=q.uniform(.035,.065)
        if np.linalg.norm(p-CB[1])<2.4:continue
        if i%4==0:ball(p,s*1.6,'coin',A([math.sin(a),math.cos(a),.4]),.2,(5,10))
        else:M=rig.RZ(a)@rig.RX(a*1.3);Y[['gold','green','magenta'][i%3]].add([p+M@A([x*s,y*s*1.7,0]) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)])
LAY=(('gold',0),('white',.045),('magenta',.08),('amber',.12),('magenta',.17),('gold',.215),('white',.28),('magenta',.31),('gold',.35),('amber',.41),('magenta',.45),('gold',.49))
def splash(t):   # full-screen neon shockwave, made of rings right in front of the lens
    if not 4.33<t<5.16:return
    M,cp=CB;d=.30;fv=math.tan(cd.angle/2);cy=-.06*(1-sm(t,4.5,4.8))
    for i,(k,dl) in enumerate(LAY):
        o=.215*ei(t,4.36+dl*.62,4.60+dl*.62,2.2)*fv/.42;n_=.235*ei(t,4.83+dl*.10,5.10+dl*.08,2.0)*fv/.42
        if o<=.001 or n_>=o:continue
        c_=cp-M[:,2]*(d-i*.004)+M[:,1]*cy*.13;v=[];N=72
        for j in range(N):a=2*pi*j/N+i*.2;dd=M[:,0]*math.cos(a)+M[:,1]*math.sin(a);jo=1+.10*math.sin(a*9+i);ji=1+.13*math.sin(a*9+i*1.3);v+=[c_+dd*n_*ji,c_+dd*o*jo]
        Y[k].add(v,[(2*j,2*j+1,(2*j+3)%(2*N),(2*j+2)%(2*N)) for j in range(N)])
    q=random.Random(4)
    for i in range(34):
        x,y=q.uniform(-.075,.075),q.uniform(-.135,.135);t0=4.52+.12*math.hypot(x,y)/.14+q.uniform(0,.1);s=.0085*q.uniform(.6,1.6)*math.sin(pi*cl((t-t0)/.42))
        if s>0:p=cp-M[:,2]*(d-.030)+M[:,0]*x*(1+.8*(t-t0))+M[:,1]*y*(1+.8*(t-t0));star4(p,s,['white','gold','magenta','cyan'][i%4],i+t*3)
CLKS=['04:00']
def setf(f):
    t=f/30+1e-6;s=scene(t);pos,look,fov=s['cam'];sh,rs=shake(t);pos=A(pos,float);look=A(look,float);dist=np.linalg.norm(look-pos);k=min(1.4,dist/4)
    cam(pos+sh*k,look+sh*k*.8,fov,s['roll']+rs,s['foc'],s['fs']);cambasis();mood(*s['mood']);
    if s['tl']:tl(**s['tl'])
    ex=s['ex'];dk=np.linalg.norm(CB[1]-(s['K']['root']+A([0,0,1]))) if s['K'] is not None else 9;ink=lambda d:.0021*d*math.tan(math.radians(fov)/2)/.42+.0012
    GK=GT=None
    if s['K'] is not None and dk<40:SK.hide(False);GK=SK.set(s['K'],ink(dk))
    else:SK.hide(True)
    if s['T'] is not None:
        T_=worldan(s['T']);dt_=np.linalg.norm(CB[1]-(T_['root']+A([0,0,1])));ST.hide(False);GT=ST.set(T_,ink(min(dt_,14)))
    else:ST.hide(True)
    for q in('smoke','smokel','wat','shard','metal','coin'):Y[q].q.thickness=ink(min(8,dist))*.8
    for G in(GK,GT):
        if G is not None:
            for L in'LR':
                z=G[L]['sole'][2]
                if z<.6 and G['hip'][2]<1.6:blob(G[L]['sole'][0],G[L]['sole'][1]-.04,.19*(1-min(1,z)/.7))
            z=G['hip'][2]
            if z<2.2:blob(G['hip'][0],G['hip'][1],.40*(1-max(0,z-.4)/2.2),.010)
    HEADS[:]=[G['hc'] for G in(GK,GT) if G is not None]
    setl('flash',(0,0,0),(0,0,-50),6);fl=lambda p,c_,r_=6:setl('flash',c_,p,r_)
    # ---- set pieces
    up=-30 if t<4.86 else 0;rise=back(t,4.95,6.05,1.1) if t<6.2 else 1.;oz=-26*(1-rise)+(-40 if t<4.86 else 0)
    for i,(d,r_) in enumerate(zip(REEL,fx_reelstate(t))):
        tg=2*pi*(1-.5/8);d.rotation_euler=(tg-r_,0,0);d.location.z=RZ_+oz;r2=fx_reelstate(t+1/60)[i];sp=abs(r2-r_)*60;n_=RM[i].node_tree.nodes;n_['b1'].inputs[0].default_value=cl((sp-1.2)/2.2);n_['b2'].inputs[0].default_value=cl((sp-5)/6);T0=(22.16,22.95,23.87)[i];g_=1+.5*pulse(t,T0,4)*(t>=T0);w=(1.12,1.12,1.12) if t>=T0 else(1,1,1)
        if 17.2<=t<17.66 and i==0:w=(1.5,.45,.5);g_=1.1
        if t>=23.87:g_*=1+.12*math.exp(-3*(beat(t)%1))
        n_['tint'].inputs[7].default_value=tuple(min(1.9,x*g_) for x in w)+(1,)
        lit='gold' if t>=T0 else('red' if 17.2<=t<17.66 and i==0 else'magenta');FRM[i*3].data.materials[0]=GL[lit]
    for o,z in zip(FRM,FRMX):o.location.z=z+oz
    for i,o in enumerate(ARCH):u=back(t,5.15+i*.14,5.75+i*.14,1.3) if t<6.5 else 1;o.location.z=-14*(1-u)-(40 if t<4.86 else 0);bb=1+.05*math.exp(-4*(beat(t)%1))*(t>23.8);o.scale=(bb,1,bb);o.location.y=0
    cv=t>=16.10;CLK.location.z=RZ_+8.7 if cv else -60
    if cv:
        n_=int(max(0,math.floor(t-24.6)));x='04:00' if t<24.6 or n_==0 else '%02d:%02d'%divmod(240-n_,60);
        if CLK.data.body!=x:CLK.data.body=x
        k_=back(t,16.1,16.4,2.2);CLK.scale=(k_,k_,k_);fk=16.1<t<16.55 and f%4<2;CLK.data.materials[0]=GL['white' if fk else 'green']
    j=23.90<t;JP.location.z=RZ_+13.4 if j and t<25.42 else -60;k_=(back(t,23.9,24.2,2.5) if t<24.3 else 1)*(1+.05*math.exp(-3*(beat(t)%1)));JP.scale=(k_,k_,k_);JP.data.materials[0]=GL['gold' if (f//4)%2 or t>25.4 else 'white']
    fv_=t>=25.42;b=beat(t)
    for o,sd,i,y_ in EQ:
        o.location.z=2*CH+.05 if fv_ else -50
        if fv_:h=(.25+1.9*abs(math.sin(b*pi+i*.9+sd))*(.45+.55*math.exp(-2.2*(b%1)))+.5*abs(math.sin(i*1.7+t*3)))*eo(t,25.5+i*.05,26.4+i*.05);o.scale=(1,1,max(.05,h));o.location.x=sd*6.75
    for e,sd,i,cs in SPK:
        u=back(t,25.7+i*.2,26.5+i*.2,1.4) if t<27.2 else 1;e.location.z=(8.4+1.4*i-14*(1-u)+.15*math.sin(t*2+i)) if fv_ else -50;pu=1+.10*math.exp(-5*(b%1));e.rotation_euler=(.18,0,-sd*.35);
        for q in cs:q.scale=(pu,1+.6*(pu-1),pu)
        if 27.5<t<29.5:e.location.y=6.5+i*7
        else:e.location.y=9 if i==0 else 19
    for i,(o,m) in enumerate(BEAM):
        on=t>=25.42;o.location=((i-2.5)*2.6,4+(i%3)*5,24) if on else(0,0,-90);o.rotation_euler=(.12+.16*math.sin(t*1.5+i*1.3),.30*math.sin(t*1.36+i*2.1),0);m.node_tree.nodes['E'].inputs[1].default_value=(.055+.05*math.exp(-3*(b%1)))*sm(t,25.42,26.2)
    hc.location.z=0 if t<4.9 else -60
    for i,o in enumerate(chains):o.rotation_euler=(.10*math.sin(t*1.7+i),.07*math.sin(t*1.3+i*2),0)
    for i,o in enumerate(clouds):o.location.x=t*.25*(1 if i%2 else -1)
    for o in H777+[BANG,BANGB]:o.location.z=-60
    for o in door:o.location.z=-60
    # ---- shots
    if t<4.9:
        y=s['K']['root'][1]
        for i,o in enumerate(door):
            sd=-1 if i==0 else 1;p0=A([sd*.62,2.05,1.35]);v=A([sd*2.5,-6.6,2.2+.6*i]);p=p0+v*(t+.03)-A([0,0,4.9*t*t]);
            if p[2]>-.2 and t<1.4:o.location=p;o.rotation_euler=(-1.1-3.4*t*(1+.3*i),sd*(.5+2.4*t),sd*(.5+3*t))
        for i,p,v,a,z in spray(21,34,(0,2.0,1.2),t+.03,(0,-1.,.28),.5,2,11):
            if p[2]>0.02 and np.linalg.norm(p-CB[1])>.55:
                if i%3==0:chunk(p,.055+.07*z,t*(6+7*z)+i,'metal')
                else:octa(p,v,.16+.16*z,.013,'amber' if i%3==1 else 'gold')
        if t<.40:   # the bolt that throws him
            bk=GK['ch']+A([0,.25,-.05]);k_=1-t/.40
            for i in range(3):bolt(A([(-1.+i)*.5,13,2.2-.4*i]),bk+A([.12*(i-1),.1,.1*(i-1)]),f//2*5+i,.38,.055*k_+.012,15,3)
            for i in range(4):q=random.Random(f//2*3+i);bolt(bk,bk+A([q.uniform(-1.2,1.2),q.uniform(-.3,.6),q.uniform(-.9,1.1)]),f*3+i,.12,.018*k_+.004,6,1)
            fl((0,3.5,1.4),tuple(x*3.2*k_ for x in(.3,1.1,1.5)),4)
        if t<.24:burst(A([0,s['K']['root'][1]+.75,1.25]),1.25+1.2*t,3,('black','white','cyan'))
        if .60<t<2.5:   # rooster tails off both shoes
            q=random.Random(5)
            for i in range(60):
                t0=.62+1.65*i/60;sg=1 if i%2 else -1;a=t-t0
                if 0<a<.6:
                    y0=2.0-7.0*(1-math.exp(-1.55*t0));vy=7*1.55*math.exp(-1.55*t0);p=A([sg*.28,y0-.15,.05])+A([sg*q.uniform(.4,1.9),-vy*.35*q.random()+q.uniform(.0,1.5),q.uniform(1.4,3.6)*(.35+.65*vy/8)])*a-A([0,0,4.9*a*a])
                    if p[2]>.02:ball(p,.045*q.uniform(.6,1.5),'wat',A([sg,.6,2-9*a]),1.7,(5,8))
                else:[q.random() for _ in range(5)]
        splashwater(A([0,-1.9,.05]),t,.63,22,4.2,8,.55)
        ringd(A([0,y,.02]),(0,0,1),.4+1.5*eo(t,2.3,3.0),.10*(1-eo(t,2.3,3.0)),'white')
        for i in range(7):   # smoke curling off his shirt and hair
            ph=((t*.8+i/7)%1);p=GK['ch']+A([(-1)**i*(.10+.12*ph),-.02+.35*ph*(t<2.3),.05+.85*ph]);ball(p,.075*math.sin(pi*ph)*(1-sm(t,3.3,4.2)),'smoke') if t<4.2 else None
        if 3.22<t<3.6:star4(GK['hc']+GK['HM']@A([-.05,-.30,-.10]),.12*math.sin(pi*(t-3.22)/.38),'white',t*4)
        hm=(GK['L']['h']+GK['R']['h'])/2
        if 3.78<t<4.36:
            for i in range(3):u=cl((t-3.78-i*.13)/.36);(ringd(hm+A([0,-.12,0]),CB[0][:,2],.95*(1-u)**1.4+.05,.03,['gold','magenta','gold'][i]) if 0<u<1 else None)
        if 4.33<t<4.75:
            burst(hm+A([0,-.18,-.13]),.18*back(t,4.33,4.43),6,('black','white','gold'));fl(hm,(2.2,1.5,.5),3)
            for i,p,v,a,z in spray(9,26,hm,t-4.33,(0,-.4,.1),.9,1.5,4.5,3):star4(p,.05*(1-a*1.8)+.012,'gold' if i%2 else 'white',a*6)
        for i in range(6):   # sparks drizzling off the torn door frame
            ph=(t*1.4+i*.37)%1;octa(A([(-1)**i*1.05,2.1,2.4-1.9*ph*ph-.2*i*.2]),A([.2,-.3,-1]),.10,.008,'amber')
    if 'charge' in ex:
        k_=sm(t,8.7,10.3);TT=crackle(GT,f,int(2+4*k_),.010+.009*k_,.10)
        if t<12.35:
            for i in range(int(1+3*k_)):
                q=random.Random(f//3*7+i);src=TT[['crown','ring','f1'][i%3]];dst=A([[-6.4,-6.4,-3.2,-4.4][i%4],q.uniform(4.6,7.5),q.uniform(2.7,5.8)]) if i<2 else GT['hip']+A([q.uniform(-1.1,1.1),-.6,-.95]);(clear(src,dst) and k_<2) and bolt(src,dst,f//2*11+i,.22,.014+.012*k_,10,2)
            if k_>.5:ball(TT['crown'],.06+.02*math.sin(t*50),'white');ball(TT['crown'],.13+.03*math.sin(t*41),'glow');star4(TT['crown']+CB[0][:,2]*.1,.22+.06*math.sin(t*47),'white',t*3,4,.12)
        fl(GT['ch']+A([0,-.8,.2]),tuple(x*(.9+1.1*k_+.5*nse(t,3)) for x in(.25,.9,1.25)),3.2)
        splashwater(A([-1.9,2.2,.05]),t,12.83,30,4.6,4,.6);smokering(A([-1.9,2.2,0]),t,12.83,10,1.1,.15)
    if 'rule' in ex:
        a=.40*back(t,13.72,14.1)*(1-sm(t,16.05,16.25))/.40
        for i,o in enumerate(H777):
            u=back(t,13.72+i*.13,14.0+i*.13,2.6)*(1-sm(t,16.0,16.2));pu=1+.10*max(0,math.sin((t-13.9)*9-i))*(t>14.3);M=CB[0];o.location=V((0,.35,2.62))+V(M[:,0])*((i-1)*.74);o.rotation_euler=CO.rotation_euler;o.scale=(u*pu,)*3;o.data.materials[0]=GL['gold' if int(t*8)%5 else 'white'] if u>.02 else GL['gold']
            if u<.02:o.location.z=-60
        if .02<a:
            cy=A([0,.42,2.62]);
            for R_,w_,k_ in((1.34,.035,'green'),(1.44,.015,'gold')):pass
        hx=sm(t,14.95,15.5)*(1-sm(t,17.0,17.2))
        if hx>.02:   # hexagonal shield turning around him
            for j in range(3):
                zz=.30+.75*j;r_=(.80+.05*math.sin(t*6+j))*hx;Q=[A([r_*math.cos(t*1.1*(1-2*(j%2))+pi*i/3),r_*math.sin(t*1.1*(1-2*(j%2))+pi*i/3),zz]) for i in range(7)];
                for p,q in zip(Q,Q[1:]):Y['green'].add(*rig.tube([p,q],[.013,.013],(0,0,1),6))
                for p in Q[:-1]:star4(p,.05,'white',t*2)
            fl((0,-.5,1.2),(.1*hx,.8*hx,.45*hx),2.2)
        if 13.0<t<17.2:
            hb=(t-12.95)/BT%1
            if hb>.9 or hb<.12:ringd(A([0,0,.015]),(0,0,1),.45,.05,'white')
    if 'miss' in ex:
        fl((-RS,24,RZ_),(1.6,.1,.2),14)
    if 'lunge' in ex:
        TT=crackle(GT,f,5,.018,.12);r_=GT['hip']
        for i in range(12):q=random.Random(f*5+i);octa(r_+A([-q.uniform(.6,3.4),q.uniform(-.5,.7),q.uniform(-.8,.9)]),(1,0,0),q.uniform(.8,1.9),.010,'cyan' if i%2 else 'white')
        for i in range(2):bolt(r_+A([-.4,0,.3*i]),r_+A([-3.2,.4*(-1)**i,-.4+.7*i]),f//2*9+i,.25,.02,10,2)
        fl(TT['crown'],(.4,1.5,2.0),3.5)
        for i in range(16):
            q=random.Random(i+77);t0=17.7+.75*i/16;a=t-t0
            if 0<a<.5:x0=-8.2+6.9*ei(t0,17.66,18.42,1.6);p=A([x0,q.uniform(-.3,.3),.03])+A([-q.uniform(.3,1.5),q.uniform(-1.2,.6),q.uniform(1.4,2.8)])*a-A([0,0,4.9*a*a]);(ball(p,.05*q.uniform(.6,1.3),'wat',A([-.4,0,1]),1.5,(5,8)) if p[2]>.02 else None)
    if 18.5<=t<25.6 and t<22.02 or 22.52<=t<22.92 or 23.9<t<27.62:
        c_=A([.92,0,0]);crater(c_,t,20.10)
        if t<25.45 and GT is not None and('slam' in ex or 22.5<t<22.93 or 'jackpot' in ex):
            TT=crackle(GT,f,4 if t<21 else 2,.014,.10)
            if 19.2<t<20.1:fl(TT['crown'],(.35,1.2,1.7),3)
        if 20.08<=t<20.36:burst(GK['ch']+A([-.05,-.45,.10]),.70*back(t,20.08,20.16),5);
        if 20.1<=t<21.2:
            for i in range(5):q=random.Random(f//2*3+i);bolt(GK['ch'],GK['ch']+A([q.uniform(-1.1,1.1),q.uniform(-.7,.2),q.uniform(-.05,.8)]),f//2*7+i,.12,.018*(1-ei(t,20.1,21.2)),6,1)
            fl(A([.7,-.6,.8]),tuple(x*3*pulse(t,20.1,5) for x in(.6,1.2,1.5)),3)
        for i,p,v,a,z in spray(31,20,c_,t-20.1,(0,-.1,1),.6,2,6.5) if 20.1<t<21.2 else []:(chunk(p,.05+.06*z,t*9*z+i,'shard') if p[2]>.02 else None)
        for sg in(-1,1):splashwater(c_+A([sg*.55,.1,.05]),t,20.10,22,6.2,40+sg,.22,(sg*.35,0,1),.075,1.3)
        smokering(c_,t,20.12,12,1.7,.2)
        if 21.6<t<22.02:
            for x in(-RS,0):
                for i,p,v,a,z in spray(int(x)+60,14,(x,28.8,RZ_-4.8),(t-21.6)%.4,(0,-.5,-.2),.7,4,9):octa(p,v,1.0,.07,'amber' if i%2 else 'gold')
    if 'lock' in ex:
        for i,T0 in enumerate((22.16,22.95,23.87)):
            u=(t-T0)/.55
            if 0<=u<1:
                c_=A([(i-1)*RS,28.2,RZ_])
                for w_ in(0,.18):
                    v=cl(u-w_)/(1-w_)
                    if 0<v<1:ringd(c_,(0,-1,0),2.6+4.6*eo(v,0,1),.55*(1-v),'gold' if w_ else 'white')
                for j,p,v,a,z in spray(71+i,22,c_+A([0,-1,0]),t-T0,(0,-.3,.2),.9,6,15,10):star4(p,.55*(1-u)*(.5+z),'gold' if j%2 else 'white',a*7)
    if 'jackpot' in ex:
        s_=t-23.9
        for j in range(70):
            q=random.Random(j+300);x=q.uniform(-8,8);p=A([x,q.uniform(18,27),q.uniform(6,18)])+A([q.uniform(-4,4),-q.uniform(4,13),q.uniform(3,12)])*max(0,s_)-A([0,0,5*s_*s_])
            if p[2]>.2 and np.linalg.norm(p-CB[1])>1.5:(ball(p,.22,'coin',A([math.sin(s_*9+j),math.cos(s_*9+j),.3]),.16,(5,12)) if j%2 else star4(p,.36,['gold','magenta','green'][j%3],s_*3+j))
        for j in range(5):
            q=random.Random(j+20);t0=24.0+j*.26;u=(t-t0)/.7;c_=A([q.uniform(-7.5,7.5),24,q.uniform(17,27)])
            if 0<u<1:
                for i in range(16):a=2*pi*i/16;d=A([math.cos(a),0,math.sin(a)]);octa(c_+d*(.6+3.4*eo(u,0,1)),d,1.1*(1-u)+.1,.10*(1-u),['gold','green','magenta','cyan','white'][j])
        fl((.7,-1,1.5),tuple(x*1.6 for x in(1.2,.95,.3)),7)
        if t>25.1:u=ei(t,25.1,25.42,2);cyl_(A([.75,0,0]),A([.75,0,34]),.25*u,'pil2');ringd(A([.75,0,.02]),(0,0,1),1.6*(1-u)+.2,.05,'green')
    if 'pillar' in ex:
        c_=A([.6,0,0]);g_=eo(t,25.42,25.7)*(1-sm(t,28.6,29.4)*.6);pu=1+.06*math.exp(-3*(b%1))+.03*math.sin(t*30)
        cyl_(c_,c_+A([0,0,40]),1.12*g_*pu,'pil',1.3*g_);bh=c_-CB[1];bh[2]=0;bh=nz(bh)*.75;cyl_(c_+bh,c_+bh+A([0,0,40]),.62*g_*pu,'pil2',.8*g_)
        for i in range(5):u=((t*1.1+i/5)%1);ringd(c_+A([0,0,.1+7*u]),(0,0,1),(1.25+.15*math.sin(i*2))*g_,.07*(1-u),['gold','green'][i%2])
        for i in range(3):u=((beat(t)+i)%3)/3;ringd(c_+A([0,0,.025]),(0,0,1),.8+6.5*u,.16*(1-u),['gold','green','white'][i])
        for i in range(26):q=random.Random(i+50);ph=(t*q.uniform(.6,1.2)+q.random())%1;a=q.uniform(0,2*pi)+t;r_=q.uniform(.4,1.5);octa(c_+A([r_*math.cos(a),r_*math.sin(a),5.5*ph]),(0,0,1),.30*(1-ph)+.05,.016,'gold' if i%2 else 'green')
        fl(c_+A([0,0,2]),tuple(x*g_ for x in(.55,2.0,.95)),6)
        if t<26.7:   # water peeling off Torren's boots
            for i in range(26):
                q=random.Random(i+7);t0=25.5+.95*i/26;a=t-t0
                if 0<a<.5:pp=A([-1.05,0,0])+A([-2.05,.75,0])*eo(t0,25.5,26.6,3);p=pp+A([q.uniform(-.2,.5),q.uniform(-.3,.3),.03])+A([q.uniform(.2,1.8),q.uniform(-1.4,.2),q.uniform(1.2,2.8)])*a-A([0,0,4.9*a*a]);(ball(p,.05*q.uniform(.6,1.4),'wat',A([.5,0,1]),1.5,(5,8)) if p[2]>.02 else None)
        if t>27.62:
            notes(t,GT['hip']+A([0,-.2,0]),.9)
            u=back(t,28.02,28.2,2.2)*(1-sm(t,28.9,29.1))
            if u>.02:q=GT['hc']+CB[0][:,0]*.40+A([0,0,.32]);bang(q,u*.9)
        confetti(t,A([0,0,0]),40)
    if 'fever' in ex:
        c_=GK['hip'].copy();c_[2]=0;beatfx(t,c_);aura(GK,t);confetti(t,A([c_[0],c_[1],0]),46);notes(t,c_+A([0,.35,0])) if not 49.5<t<51.22 else None
    heal(GK,t,32.35,33.35) if t<33.97 and GK is not None else None
    if 'blank' in ex:
        TT=crackle(GT,f,5 if t<36 else 2,.016,.11);cr=TT['crown'];ch_=GK['ch']+GK['CM']@A([0,-.16,-.12])
        if 34.72<t<35.24:k_=ei(t,34.72,35.24);ball(cr,.04+.09*k_,'white');ball(cr,.09+.15*k_,'glow');star4(cr+CB[0][:,2]*.18,.12+.42*k_*(1+.25*math.sin(t*60)),'white',t*4,4,.10);[octa(cr+A([math.cos(a_),0,math.sin(a_)])*(.75-.6*((t*3+a_)%1)),A([math.cos(a_),0,math.sin(a_)]),.16,.012,'cyan') for a_ in np.linspace(0,2*pi,13)[:-1]];fl(cr,tuple(x*(.6+1.8*k_) for x in(.3,1.1,1.5)),3)
        if 35.24<=t<35.98:
            u=t-35.24;k_=(1-ei(t,35.66,35.98));md_=(cr+ch_)/2;w_=.075*k_*(1+.25*nse(t,2));Y['white'].add(*rig.tube([cr,md_,ch_],[w_*.7,w_*1.25,w_],(0,0,1),12));Y['glow'].add(*rig.tube([cr,md_,ch_],[.10*k_,.19*k_,.15*k_],(0,0,1),14))
            for i in range(4):bolt(cr,ch_+A([0,.04*(i-1.5),.05*(i-1.5)]),f//2*5+i,.20,.036*k_,11,2)
            for i in range(6):q=random.Random(f//2*9+i);bolt(ch_,ch_+A([q.uniform(.1,1.5),q.uniform(-.8,.5),q.uniform(-1.,1.1)]),f//2*13+i,.16,.022*k_,7,1)
            if u<.36:burst(ch_+A([-.08,-.25,0]),.62*back(t,35.24,35.33),7,('black','white','cyan'))
            fl(ch_+A([-.2,-.7,.1]),tuple(x*3.4*k_*(1+.3*nse(t,5)) for x in(.35,1.2,1.7)),4.5)
            if u<.5:ringd(ch_+A([.25,.1,0]),(1,.1,0),.3+1.7*eo(u,0,.5),.22*(1-u/.5),'cyan')
        s_=t-35.27
        if 0<s_<1.7:
            for i in range(14):
                q=random.Random(i+5);a=q.uniform(0,2*pi);e=1-math.exp(-3.2*s_);p=GK['ch']+A([.45+1.1*e*q.uniform(.5,1),.15+.55*math.cos(a)*e,-.1+.65*math.sin(a)*e+.35*s_]);ball(p,.20*q.uniform(.6,1.2)*math.sin(pi*cl(s_/1.7*.9+.1)),'smoke')
        for i,p,v,a,z in spray(91,24,ch_,s_,(.8,0,.4),.7,1.5,6) if 0<s_<.8 else []:(octa(p,v,.16,.011,'cyan' if i%2 else 'gold') if p[2]>.02 else None)
    if 'unbothered' in ex:
        TT=tips(GT);ch_=GK['ch']+GK['CM']@A([0,-.17,-.12])
        for i in range(6):   # smoking weapon, smoking shirt
            ph=(t*.75+i/6)%1;ball(TT['crown']+A([.09*math.sin(i*2.4+ph*5),-.03,.06+.75*ph]),(.045+.035*(i%3))*math.sin(pi*ph)**.7,'smokel')
            if t<40.0:ball(ch_+A([.05*math.sin(i*2+t*3),-.04+.02*i*0,.10+.55*ph]),.045*math.sin(pi*ph)*(1-sm(t,39.5,40)),'smoke')
        if t<37.75:
            for i in range(9):q=random.Random(i+3);k_=(t-37.36)/.42;ball(A([.85+q.uniform(-.8,.7)*(1+k_),-.75-.3*q.random(),1.1+q.uniform(-.6,.6)+.3*k_]),.24*(1-k_)*q.uniform(.7,1.2),'smoke')
        for bs in(30,31):   # finger snaps on the beat
            T0=B0+bs*BT
            if 0<=t-T0<.22:h=GK['R']['h']+A([-.10,-.14,.12]);burst(h,.13*back(t,T0,T0+.07),bs,('black','white','gold'));[octa(h+A([math.cos(q_),0,math.sin(q_)])*(.17+.5*(t-T0)),A([math.cos(q_),0,math.sin(q_)]),.09,.010,'gold') for q_ in np.linspace(0,6.28,8)[:-1]]
        if 38.62<t<38.98:star4(GK['hc']+GK['HM']@A([.10,-.30,.02])+A([.05,-.05,.03]),.13*math.sin(pi*(t-38.62)/.36),'gold',t*3)
        if 39.80<t<40.75:   # the green wipe
            u=cl((t-39.92)/.49)
            if 0<u<1:zz=.20-.42*u;[star4(ch_+GK['CM']@A([x,-.02,zz+.02*math.sin(x*30+t*20)]),.055,'green' if i%2 else 'white',t*4+i) for i,x in enumerate(np.linspace(-.13,.13,7))];ringd(ch_+GK['CM']@A([0,.12,zz]),GK['CM']@A([0,0,1]),.27,.05,'green')
            v=(t-40.41)/.4
            if 0<=v<1:ringd(ch_,CB[0][:,2],.12+.75*eo(v,0,1),.10*(1-v),'green');[star4(ch_+A([math.cos(a_),-.1,math.sin(a_)])*(.25+.55*eo(v,0,1)),.09*(1-v),'green' if i%2 else 'gold',v*3) for i,a_ in enumerate(np.linspace(0,2*pi,11)[:-1])]
            fl(ch_+A([0,-.8,0]),(.1,1.0*math.sin(pi*cl((t-39.8)/.95)),.5),2.5)
        u=back(t,40.44,40.60,2.4)
        if u>.02:bang(GT['hc']+A([.10,-.25,.62]),u)
    if 'louder' in ex:
        k_=sm(t,42.6,45.6)
        if t>42.25:
            TT=crackle(GT,f,int(1+5*k_),.007+.008*k_,.08)
            if 42.55<t<42.95:star4(GT['hc']+GT['HM']@A([.085,-.262,.045])+CB[0][:,2]*.03,.075*math.sin(pi*(t-42.55)/.40),'white',.4+t*2,4,.12)
            fl(GT['ch']+A([.2,-.8,.4]),tuple(x*(.3+1.1*k_+.35*k_*nse(t,3)) for x in(.25,.9,1.3)),3.2)
        if t>=46.04:
            c_=TT['crown'].copy();c_[2]=0;s_=t-46.04;dm=5.2*eo(t,46.04,46.6);smokering(c_,t,46.05,14,2.4,.22);splashwater(c_+A([0,0,.05]),t,46.05,34,6,6,.6);crater(c_,t,46.05,8,1.1)
            if s_<.22:burst(c_+A([0,-.3,.15]),.7,9,('black','white','cyan'))
            for i in range(10):   # dome of arcs, left open in front of his face
                a=2*pi*i/10+f//3*.35;
                if abs((a+pi/2+pi)%(2*pi)-pi)<.75:continue
                q=random.Random(f//2*31+i);hh=dm*q.uniform(.55,.95);pts=[c_+A([math.cos(a)*dm*math.sin(u),math.sin(a)*dm*.7*math.sin(u),hh*math.cos(u)]) for u in(.12,.55,1.0,1.5)]
                for j in range(3):bolt(pts[j],pts[j+1],f//2*17+i*5+j,.22,.022,7,1,False)
            ringd(c_+A([0,0,.03]),(0,0,1),dm*1.15,.10,'cyan');fl(c_+A([0,-.5,2.2]),tuple(x*(1.3+1.6*pulse(t,46.05,3)+.4*nse(t,2)) for x in(.35,1.15,1.7)),6)
        if t>42.8 and int(t*30)>0:notes(t,GT['hip']+A([0,.5,0]),.7)
    if 'storm' in ex:
        K0=s['K']['root'];TT=crackle(GT,f,4,.016,.11) if t<51 else tips(GT)
        for i,T0 in enumerate((47.22,47.92,48.62)):
            u=t-T0
            if -.18<u<0:ball(TT['crown'],.12*(u+.18)/.18,'white');ball(TT['crown'],.36*(u+.18)/.18,'glow')
            if 0<=u<.34:
                k_=1-ei(u,.12,.34,1.5);a=TT['crown'];ky=kf(T0+.08,[(46.92,-3.0),(47.9,-1.5,'l'),(48.95,.3,'l')])[()] if False else GK['ch'][1];sh_=GK[['R','L','R'][i]]['sh'];e_=A([[-.55,.10,.55][i],-9.,[1.75,1.35,1.55][i]]);mid=A([sh_[0]*1.0+[-.05,0,.05][i],sh_[1],sh_[2]+.0])
                for j in range(3):bolt(a,mid,f//2*9+j+i*50,.20,.040*k_,11,2);bolt(mid,e_,f//2*11+j+i*70,.32,.040*k_,14,2,False)
                cyl_(a,mid,.05*k_,'white');cyl_(mid,e_,.05*k_,'white');fl(mid+A([.6,0,.2]),tuple(x*2.4*k_ for x in(.4,1.2,1.7)),4)
                if u<.2:burst(mid+A([.25,0,0]),.30*back(u,0,.08),i+3,('black','white','cyan'))
            if .06<u<.62:
                w_=math.sin(pi*(u-.06)/.56);q=random.Random(i)
                for j in range(14):p=GK[['R','L','R'][i]]['sh']+A([q.uniform(-.1,.35),q.uniform(-.35,.3),q.uniform(-.4,.35)+.4*u]);star4(p,.075*w_*q.uniform(.6,1.4),'green' if j%4 else 'white',u*5)
        if 48.95<t<50.0:   # dash trail
            for j in range(16):
                q=random.Random(j+f//2*3);yy=K0[1]-q.uniform(.4,2.8);(octa(A([q.uniform(-.35,.45),yy,q.uniform(.25,1.8)]),(0,1,0),q.uniform(.6,1.6),.016,['green','gold','white'][j%3]) if t<49.6 else None)
        for i in range(30):
            q=random.Random(i+31);t0=47.0+2.6*i/30;a=t-t0
            if 0<a<.45:y0=kf(t0,[(46.92,-3.0),(47.9,-1.5,'l'),(48.95,.3,'l'),(49.40,3.05,'i'),(51,3.2)])[()];p=A([q.uniform(-.2,.3),y0,.03])+A([q.uniform(-.8,1.4),q.uniform(-1.4,.2),q.uniform(1.1,2.3)])*a-A([0,0,4.9*a*a]);(ball(p,.04*q.uniform(.6,1.4),'wat',A([.3,-.3,1]),1.5,(5,8)) if p[2]>.02 else None)
        h=GK['R']['h']
        if 49.20<t<49.75:ball(h,.17+.05*math.sin(t*50),'glow');ringd(h,(0,1,0),.22+.03*math.sin(t*40),.03,'gold')
        if 49.50<=t<49.92:
            burst(h+A([.15,.22,.05]),(.85 if t<49.62 else 1.25)*back(t,49.50,49.56),11,('black','white','gold'));fl(h+A([.8,-.2,.3]),tuple(x*2.6*pulse(t,49.5,4) for x in(.6,1.9,.8)),5)
        for w_,k_ in((0,'gold'),(.07,'green'),(.14,'white')):
            u=(t-49.60-w_)/.55
            if 0<u<1:ringd(h+A([0,.4+3.5*u*(w_>0),0]),(0,1,.05),.4+3.0*eo(u,0,1),.17*(1-u),k_,48,.0)
        for i,p,v,a,z in spray(61,30,h,t-49.55,(0,.5,.3),.8,2,8,5) if 49.55<t<50.3 else []:star4(p,.09*(1-a),['gold','green','white'][i%3],a*6)
        for T0 in(50.08,50.46):
            yy=4.35+eo(T0,49.62,50.86,1.5)*23.5;splashwater(A([-.9*eo(T0,49.62,50.86),yy,.05]),t,T0,18,4.5,int(T0*10),.6,(0,.3,1),.06,1.0);u=(t-T0)/.5;(ringd(A([-.5,yy,.03]),(0,0,1),.4+1.8*u,.10*(1-u),'white') if 0<u<1 else None)
        if t>50.84:
            c_=A([-.9,27.5,1.3]);smokering(c_+A([0,-.2,-1.2]),t,50.85,16,2.6,.26,'smokel',1.1,4,1.5);splashwater(c_-A([0,.6,1.2]),t,50.85,16,6,77,.7,(0,-.2,1),.07,1.0)
            if t<51.12:burst(c_+A([0,.42,.35]),1.6*back(t,50.85,50.94),13,('black','white','gold'))
    if 'finale' in ex:
        heal(GK,t,51.0,56.8,12,9)
        if 54.24<t<54.8:star4(GK['L']['h']+A([.04,-.06,.17]),.20*math.sin(pi*(t-54.24)/.56),'gold',t*2)
        if 54.72<t<55.25:star4(GK['hc']+GK['HM']@A([.085,-.29,-.085])+CB[0][:,2]*.05,.17*math.sin(pi*(t-54.72)/.53),'white',t*2.5)
        u=(t-54.26)/.9
        if 0<u<1:ringd(GK['hip']+A([0,.6,.2]),CB[0][:,2],.5+2.6*eo(u,0,1),.16*(1-u),'green');ringd(GK['hip']+A([0,.65,.2]),CB[0][:,2],.3+2.2*eo(u,0,1),.10*(1-u),'gold')
    splash(t)
    for y_ in Y.values():y_.flush()
    return s
def bang(p,u):
    M=CB[0];
    for o,z,sc in((BANGB,-.012,1.0),(BANG,0,1.)):o.location=V(p+M[:,2]*z);o.rotation_euler=CO.rotation_euler;o.scale=(u*sc,)*3
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);fr=[]
    for p in sys.argv[2].split(','):
        q=p.split(':');st_=int(q[1]) if len(q)>1 else 1
        if '-' in q[0]:a,b_=map(int,q[0].split('-'));fr+=range(a,b_+1,st_)
        else:fr.append(int(q[0]))
    if os.environ.get('REV'):fr=fr[::-1]
    ext='jpg' if os.environ.get('JPG') else 'png'
    for f in fr:
        fn=f'{out}/f{f:04d}.{ext}'
        if os.path.exists(fn):continue
        lk=fn+'.lock'
        try:os.close(os.open(lk,os.O_CREAT|os.O_EXCL))
        except FileExistsError:continue
        z=time.time();setf(f);a=time.time()-z;tmp=fn[:-4]+'_tmp';r.filepath=tmp;bpy.ops.render.render(write_still=True);os.replace(tmp+'.'+ext,fn);os.remove(lk);print('FR',f,round(a,2),round(time.time()-z,2),flush=True)
