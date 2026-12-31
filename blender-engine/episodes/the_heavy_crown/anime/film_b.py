mat('cabv','#8B5CF6',em=1);VI=fx.VI=L_('#7C3AED');VC=fx.VC=L_('#DDD6FE')
# ================================================================ 11.4 s to the end: cameras
def SH_(a,b,f,**k):CAMS.append((a,b,f,k))
CAMS[:]=[c if c[0]<9.7 else (9.74,11.38,c[2],c[3]) for c in CAMS]
def fx_cam(p0,l0,p1=None,l1=None,fov=(56,56),ro=(0,0),ease='s'):
    def mk(a,b):
        def f(t):
            u=sm(t,a,b) if ease=='s' else eo(t,a,b) if ease=='o' else U(t,a,b);return lp(p0,p1 if p1 is not None else p0,u),lp(l0,l1 if l1 is not None else l0,u),lpf(*fov,u),lpf(*ro,u)
        return f
    return mk
def cut_(a,b,c,**k):SH_(a,b,c(a,b),**k)
cut_(11.38,11.70,fx_cam((2.25,1.35,1.30),(-.6,2.3,1.35),(2.05,1.50,1.12),(.0,2.3,1.35),(56,60),(-3,-6)))
cut_(11.70,12.30,fx_cam((.72,-.75,1.05),(.80,2.3,1.28),(.90,-.55,1.05),(.95,2.3,1.25),(56,54),(2,4)))
cut_(12.30,12.72,fx_cam((2.75,.55,.95),(.95,2.3,1.22),(2.65,.35,.95),(1.0,2.3,1.22),(56,56),(-4,-2)))
cut_(12.72,13.08,fx_cam((.95,-.35,.45),(1.10,2.3,1.12),(1.02,-.20,.45),(1.15,2.3,1.10),(60,57),(5,3)))
cut_(13.08,13.80,fx_cam((1.15,-1.25,1.15),(1.20,2.3,1.22),(1.70,-.85,.80),(1.70,2.3,.95),(58,58),(-3,-6)))
cut_(13.80,14.34,fx_cam((.45,.70,.45),(2.0,2.3,.95),(.30,.75,.60),(1.55,2.3,1.05),(58,58),(4,1)))
cut_(14.34,14.98,fx_cam((1.20,-.10,1.22),(1.24,2.3,1.20),(1.26,.25,1.26),(1.24,2.3,1.22),(54,50),(-2,0),'o'))
cut_(14.98,15.40,fx_cam((.72,1.05,1.20),(1.52,2.3,1.30),(.82,1.12,1.20),(1.52,2.3,1.28),(48,44),(5,6)))
def _sh2(t):c=wb('V',VP_(15.45))['L']['h']+A([.16,-.0,-.04]);return c+A([.10,-1.15,.16]),c+A([.04,0,.0]),46-4*sm(t,15.4,15.8),-3
SH_(15.40,15.80,_sh2)
cut_(15.80,16.02,fx_cam((1.30,-.95,.95),(1.32,2.3,1.22),None,None,(56,56),(-4,-4)))
def _fl(t):c=avg(Rh,t,.06,16.02,16.9);return (c[0]-1.05,c[1]-2.15,.50),(c[0]+.05,c[1],c[2]-.05),60,7
SH_(16.02,16.95,_fl)
cut_(16.95,18.52,fx_cam((KX-1.22,KY-1.10,.62),(KX,KY,.86),(KX-.98,KY-.92,.66),(KX+.02,KY,.94),(50,44),(-4,-1)))
def _dr(t):h=wb('R',RP_(18.62))['R']['h'];u=sm(t,18.64,18.95);return A([h[0]-1.02,h[1]+.52,.50-.16*u]),A([h[0]-.02,h[1]-.04,.60-.40*u]),46,3
SH_(18.52,19.12,_dr)
cut_(19.12,19.98,fx_cam((KX-1.05,KY-.62,.92),(KX+.05,KY,1.04),(KX-.92,KY-.55,.94),(KX+.04,KY,1.06),(42,38),(3,1)))
def _sp(t):c=avg(Rh,t,.06,19.98,20.66);return (c[0]-1.75,c[1]-1.15,.42),(c[0]+.05,c[1]+.1,c[2]+.05),62,-7
SH_(19.98,20.65,_sp)
cut_(20.65,21.14,fx_cam((.55,-.75,.42),(.55,1.9,.98),(-.35,-.60,.42),(-.05,1.9,.92),(66,64),(5,2)))
def _bk(t):w=wb('V',VP_(t));c=w['ch']+w['CM']@A([0,.30,.02]);n=w['CM']@A([0,1.,0]);return c+nz(n+A([.0,-.75,.10]))*.95,c+A([0,0,.02]),50,-6
SH_(21.14,21.56,_bk)
cut_(21.56,22.44,fx_cam((-2.75,.15,.72),(-.35,1.95,1.18),(-2.95,.05,.72),(-.65,1.85,1.18),(58,58),(-2,-4)))
cut_(22.44,23.10,fx_cam((-1.35,-1.25,1.05),(-1.30,2.0,1.02),(-1.45,-.95,1.10),(-1.45,2.2,1.0),(60,58),(4,2)))
cut_(23.10,24.02,fx_cam((-2.05,-1.35,1.10),(-1.85,2.6,1.12),(-2.15,-1.65,1.05),(-2.05,2.4,1.02),(60,62),(-3,-1)))
cut_(24.02,24.74,fx_cam((-2.30,-1.45,.42),(-2.02,1.8,.98),(-1.35,-1.55,.40),(-1.10,1.8,1.0),(63,62),(6,3)))
def _gr(t):M,o=sword(t);g=o+M[:,2]*.28;return g+A([.35,-.92,.42]),g+A([.05,0,.0]),44,5-4*sm(t,24.74,25.6)
SH_(24.74,25.52,_gr)
cut_(25.52,26.62,fx_cam((.10,1.95,1.10),(-1.05,4.1,1.12),(.00,2.10,1.12),(-1.10,4.2,1.14),(52,48),(-3,-1)))
cut_(26.62,27.92,fx_cam((2.55,3.15,1.0),(-1.55,3.32,1.02),(2.30,3.35,.98),(-1.60,3.55,1.02),(60,58),(2,0)))
cut_(27.92,28.70,fx_cam((-1.75,.75,.95),(-2.75,2.35,.68),(-1.85,.85,.92),(-2.75,2.35,.70),(56,52),(-6,-3)))
cut_(28.70,29.34,fx_cam((-.35,1.25,.42),(-1.62,3.75,1.25),(-.45,1.35,.42),(-1.62,3.8,1.25),(58,56),(5,4)))
cut_(29.34,30.24,fx_cam((-.05,4.15,.42),(-1.40,5.22,.42),(-.10,4.25,.40),(-1.40,5.24,.40),(50,46),(-3,-3)))
cut_(30.24,31.32,fx_cam((-.12,6.35,.62),(-1.50,4.4,1.36),(-.20,6.25,.62),(-1.52,4.4,1.52),(58,58),(4,6)))
cut_(31.32,32.70,fx_cam((-.55,3.92,1.32),(-1.34,5.12,1.36),(-.68,4.02,1.36),(-1.33,5.12,1.42),(42,37),(3,0)))
cut_(32.70,32.95,fx_cam((.95,3.55,1.10),(-1.45,4.65,1.20),None,None,(58,58),(-5,-5)))
WST=A([-3.32,2.52,.78])   # the stone that still holds the blade
_h0=[None]
def dpos(t):   # the last dagger
    if _h0[0] is None:w=wb('R',RP_(TTH));_h0[0]=w['L']['h']+A([.02,-.10,.02])
    u=cl((t-TTH)/(TST-TTH));return lp(_h0[0],WST,u)+A([0,0,.26*u*(1-u)*4*.5])
def _dg(t):d=dpos(min(t,TST));f=nz(WST-dpos(TTH));s=nz(np.cross(f,A([0,0,1.])));u=U(t,32.95,33.28);return d+s*.72-f*(.62-.1*u)+A([0,0,.14]),d+f*.30-s*.08-A([0,0,.03]),56,-8
SH_(32.95,33.28,_dg)
cut_(33.28,33.66,fx_cam((-.72,2.05,1.10),(-1.44,3.90,1.60),(-.78,2.15,1.10),(-1.44,3.90,1.58),(48,46),(-2,-2)))
cut_(33.66,33.86,fx_cam((-1.10,.75,.55),(-2.75,2.45,.85),None,None,(62,62),(6,6)))
cut_(33.86,34.08,fx_cam((1.35,2.75,1.0),(-1.55,3.85,1.18),None,None,(58,58),(-6,-6)))
def _ff(t):c=avg(Vh,t,.08,34.08,34.9);u=U(t,34.08,34.62);return (c[0]+2.45-.9*u,c[1]-1.75+3.3*u,c[2]-.75+.3*u),(c[0]-.05,c[1]+.10,c[2]-.12),60,8-10*u
SH_(34.08,34.62,_ff)
cut_(34.62,35.56,fx_cam((-1.35,4.75,.95),(.02,8.9,1.72),(-1.05,4.95,1.05),(.02,8.9,1.62),(52,48),(5,1),'o'))
cut_(35.56,37.02,fx_cam((.42,2.15,.62),(-.42,5.6,1.12),(.62,2.35,.72),(-.36,5.6,1.16),(54,50),(-4,-2)))
cut_(37.02,38.30,fx_cam((.95,6.75,1.30),(.0,8.85,1.66),(.72,6.80,1.42),(.0,8.85,1.70),(46,42),(4,1)))
cut_(38.30,40.20,fx_cam((-1.95,1.75,.62),(-1.30,4.9,1.05),(-1.10,1.75,.95),(-.95,4.9,1.15),(54,52),(3,0)))
cut_(40.20,43.20,fx_cam((-.98,1.95,1.18),(-.82,4.5,1.26),(-1.02,2.62,1.34),(-.90,4.5,1.42),(48,42),(-1,1)))
CAMS.sort(key=lambda c:c[0])
SHK+=[(H1,.06),(H2,.10),(H3,.05),(H4,.12),(H5,.14),(13.60,.05),(TGR,.07),(TSH,.12),(TPU,.18),(16.42,.08),(20.72,.05),(THK,.05),(D1,.18),(D2,.14),(D3,.18),(TKN,.05),*[(h,.09) for h in STP],(33.68,.16),(TSW,.24),(35.0,.30),(35.70,.14)]
INKH+=[(TPU,(.56,.42),0),(TSW,(.46,.45),0)]
# ---------------------------------------------------------------- effects
def crater(t,h,x,y,sd,s=1.):
    if t<h-.001:return
    k=eo(t,h,h+.10);cracks((x,y),1.0*s,k,11,sd,.030,z=.014)
    if t<h+2.2:
        c=A([x,y,.05]);impact(c+A([0,-.05,.05]),t,h,(.2,-.3,1),2.2*s,sd);shockwave((x,y,.04),t,h,2.8*s,.42,.42,WH,1.,42,sd);puffd((x,y,.05),t,h,18,.20,1.1,2.1,.5,(0,0,0),sd);spikes((x,y,0),t,h,1.2*s,14,.38,.45,DUST,sd)
        chunks(once(('cr',sd),lambda:Chunks(sd+60,18,lambda q,n:A([x,y,.04])+q.normal(0,.16,(n,3))*A([1,1,.1]),lambda q,n,p:(p-A([x,y,0]))*A([5,5,0])+q.normal(0,.7,(n,3))+A([0,0,2.8]),(.035,.11),'st2',9.8,0.,.7,(.7,1.3,.6))),t-h)
def backp(t):w=wb('V',VP_(t));return w['ch']+w['CM']@A([.0,.315,.03]),w['CM']@A([0,1.,0])
def reel(t):w=wb('R',RP_(t))['R'];return w['h']*.62+w['el']*.38
def gripwrap(t,k,s=1.):   # loops of cable round the grip
    M,o=sword(t);n=int(26*k);
    if n<3:return o+M[:,2]*.2
    P_=[o+M[:,2]*(.14+.26*i/26)+(M[:,0]*math.cos(i*2*pi*3/26)+M[:,1]*math.sin(i*2*pi*3/26))*(.060+.10*s) for i in range(n)];return P_
def cabfx(t):
    if t<THK-.10 or t>TBU+.05:return
    bp_,bn=backp(t)
    if t<THK:   # the head of the cable flies
        u=cl((t-THK+.10)/.10);a=reel(t);cable([a,a*(1-u)+bp_*u],t,.2,.012,.02,1.,3);return
    lock(bp_,bn,t,eo(t,THK,THK+.08),.10)
    if t<THK+.3:impact(bp_+bn*.05,t,THK,bn+A([0,0,.3]),.9,83)
    if t<TKN:   # it runs out behind him: over the grip after the first round
        g=gripwrap(t,sm(t,D1+.1,D3+.4),.25);a=reel(t);Q=[bp_+bn*.05]
        if t>D1+.12:Q+=[g[0],*g[1:]] if isinstance(g,list) else [g]
        cable(Q+[a],t,.0,.012,.012,1.,5,.0 if t<D1 else .10*(1-sm(t,24.6,TKN)));return
    g=gripwrap(t,1.,.25*(1-sm(t,TKN,TKN+.12)));ten=sm(t,26.3,29.2);[None];cable(g,t,.15+.6*ten,.013,.0,0.,6);sag=.16*(1-sm(t,TKN+.3,26.55));vib=.010*ten*(1 if t<33.3 else .4)+sum(.05*math.exp(-(t-h)*9) for h in STP if 0<=t-h<.4)
    cable([bp_+bn*.05,g[-1]],t,.15+.75*ten,.013+.004*ten,vib,1.+1.5*ten,7,sag)
    M,o=sword(t);gc=o+M[:,2]*.40
    if TKN-.001<=t<TKN+.5:impact(gc,t,TKN,(.5,-.4,.5),.8,87);
    lock(gc+A([.0,-.075,.0]),A([.15,-1.,.15]),t,eo(t,TKN,TKN+.08),.075)
def stones(t):   # the blade works itself loose, a little with every step
    for i,h in enumerate(STP):
        if 0<=t-h<.9:
            c=WST+A([.25,-.12,-.05]);sparks(c,t,h,26,(.5,-.5,.7),.8,(1.5,5),.5,90+i,8.,.009,(EM,EH,WH));dust(c,t,h,7,.12,.7,1.,.3,(.2,-.3,0),90+i);chunks(once(('st',i),lambda:Chunks(90+i,9,lambda q,n:c+q.normal(0,.10,(n,3)),lambda q,n,p:q.normal(0,.6,(n,3))+A([.5,-.6,1.4]),(.03,.09),'pil',9.8,0.,.6,(.7,1.3,.7))),t-h)
    if 26.5<t<33.3:M,o=sword(t);sparks(o-M[:,2]*.62,t,math.floor(t/.1)*.1,5,(.4,-.6,.5),.8,(.8,2.4),.3,int(t*10),7.,.006,(EM,EH,WH))
def fxB(t,GR,GV,S):
    if 11.3<t<11.95:c=Vh(t);lines(t,(1,0,0),c,26,(1.5,1.4),(.6,2.),.008,WH,.75*sm(t,11.4,11.5)*(1-sm(t,11.85,11.95)),19,12.,5.,0,.5);dust((float(vxb()(11.46)),Y0,0),t,11.46,12,.18,.8,1.8,.4,(-1.2,0,0),61)
    for h,k,sd,d in((H2,1.25,63,(1,-.3,.3)),(H4,1.7,65,(.9,-.2,.6)),(H5,1.8,67,(1,-.3,.3)),(TPU,2.4,69,(1,-.4,.25))):
        if -.001<=t-h<.6:
            r=wb('R',RP_(h));c=(r['L']['h']+r['R']['h'])/2 if h==H2 else r['ch']+r['CM']@A([0,-.16,-.22 if h==H4 else 0.]) if h!=H5 else r['hc']+A([-.12,-.06,-.06]);impact(c+A([-.02,-.08,0]),t,h,d,k,sd);lines(t,d,A(c),22,a=.8*pulse(t,h,6),col=WH,seed=sd)
    if H1-.05<t<H1+.12:   # the miss: the fist tears the air by his ear
        w=[wb('V',VP_(t-i/120))['R']['h'] for i in range(8)];ribbon(A(w),np.linspace(.10,.01,8),WH,.55,0)
    if -.001<=t-H3<.5:c=bmid(RP_(H3),'R');impact(c,t,H3,(-.7,-.5,.4),.9,64);sparks(c,t,H3,30,(-.4,-.6,.6),.6,(2.5,7),.5,64,8.,.010,(EM,EH,WH))
    if H3-.1<t<H3+.12 or TGR-.18<t<TGR+.02:trail(t,'R')
    if H5<t<14.4:dust((float(RXB(t)),Y0-.05,0),t,H5+.06,12,.15,.8,1.5,.35,(.9,0,0),70)
    if 14.02<t<14.8:dust((2.1,Y0,0),t,14.04,8,.14,.6,1.5,.3,(1.,0,0),71)
    if TGR-.001<=t<TGR+.6:c=wb('V',VP_(TGR+.04))['L']['h']+A([.10,-.02,-.02]);impact(c+A([0,-.12,.02]),t,TGR,(.6,-.5,.5),1.1,72);sparks(c,t,TGR,28,(.6,-.5,.4),.8,(2,6),.45,72,8.,.009,(EM,EH,WH))
    if TGR+.1<t<TSH:o,z=bframe(RP_(t),'R');c=o+z*.2;sparks(c,t,math.floor(t/.07)*.07,6,(.3,-.7,.4),.9,(.8,2.6),.28,int(t*14),8.,.006,(EM,EH,WH))
    if t>=TSH-.001 and t<TSH+2.:
        c=wb('V',VP_(TSH))['L']['h']+A([.10,-.02,-.02])
        if t<TSH+.7:impact(c+A([0,-.12,.02]),t,TSH,(.4,-.7,.5),1.0,74);sparks(c,t,TSH,40,(.3,-.7,.6),1.,(2,7),.6,74,8.,.010,(VC,WH,EH))
        chunks(once('sh',lambda:Chunks(74,22,lambda q,n:c+q.normal(0,.05,(n,3)),lambda q,n,p:q.normal(0,1.5,(n,3))+A([.6,-1.4,1.6]),(.02,.075),'dblade',9.8,0.,.6,(.35,1.8,.25))),t-TSH)
    if 16.0<t<17.2:c=ragB(16.42)['xf'][1];dust((c[0],c[1],0),t,16.42,18,.18,1.,1.8,.45,(1.0,-.4,0),75);[dust((float(Rh(q)[0]),float(Rh(q)[1]),0),t,q,4,.12,.6,.9,.3,(.7,-.3,0),76+i) for i,q in enumerate((16.52,16.62,16.72))]
    if TPU+.05<t<16.4:c=Rh(t);lines(t,(1,-.3,.0),c,28,(1.4,1.4),(.6,2.),.008,WH,.8,77,12.,5.,0,.45)
    # the dead half falls out of his open hand
    if 18.62<=t<23.:
        w=wb('R',RP_(18.62))['R'];a=t-18.62;z0=float(w['h'][2]);T_=math.sqrt(max(.01,2*(z0-.04)/9.81));b=max(0,a-T_);z=z0-4.905*a*a if a<T_ else .03+max(0,.9*b-4.905*b*b);sp=a*9 if a<T_ else T_*9+min(b,.4)*5;C.fr.add(place(DAG['half'],rot(A([.3,1.,.2]),1.2+sp)@RX(.4) if b<.4 else rot(A([.0,1.,.0]),pi/2)@RX(.0),A([w['h'][0]-.10*min(a,.8),w['h'][1]-.10*min(a,.8),z+.0])))
        if 0<=t-18.62-T_<.3:sparks(A([w['h'][0]-.08,w['h'][1]-.08,.04]),t,18.62+T_,9,(0,-.2,1),.8,(.8,2.2),.3,78,8.,.006,(WH,EH,WH))
    if 20.2<t<21.4:dust((KX,KY,0),t,20.28,12,.16,.7,1.8,.35,(1.2,0,0),79)
    if 20.7<t<21.9:[dust((float(RPC(q)[0])+.2,float(RPC(q)[1]),0),t,q,5,.13,.7,1.2,.35,(.7,-.2,0),80+i) for i,q in enumerate((20.78,20.90,21.02,21.14,21.26))];
    if 20.60<t<20.92:w=[wb('V',VP_(t-i/120))['R']['h'] for i in range(9)];ribbon(A(w),np.linspace(.12,.01,9),WH,.55,0)
    cabfx(t)
    for h,sd in((D1,101),(D3,103)):
        if t>=h-.001:w=wb('V',VP_(h))['R']['h'];crater(t,h,float(w[0]),float(w[1]),sd,.9)
    if D2-.001<=t<D2+2.:   # the hook takes the head off a stone spike
        c=A([-2.05,2.86,1.25]);chunks(once('d2',lambda:Chunks(102,24,lambda q,n:A([-3.45,2.75,1.1])+q.normal(0,.14,(n,3)),lambda q,n,p:q.normal(0,.9,(n,3))+A([-2.2,.2,1.8]),(.05,.17),'pil',9.8,0.,.6,(.7,1.3,.8))),t-D2);lines(t,(-1,0,0),c,20,a=.7*pulse(t,D2,7),col=WH,seed=102)
    if D2-.07<t<D2+.12:w=[wb('V',VP_(t-i/120))['L']['h'] for i in range(9)];ribbon(A(w),np.linspace(.12,.01,9),WH,.55,0)
    if 23.92<t<24.8:dust((-2.92,1.28,0),t,23.92,10,.15,.7,1.4,.35,(0,-.4,0),104)
    if 24.3<t<25.2:[dust((float(RPC(q)[0])-.1,float(RPC(q)[1]),0),t,q,5,.12,.7,1.2,.3,(-.7,-.2,0),105+i) for i,q in enumerate((24.36,24.46,24.56))]
    if 26.4<t<34:
        stones(t)
        for i,h in enumerate(STP):
            if 0<=t-h<.8:w=wb('V',VP_(h));f=min((w['L']['sole'],w['R']['sole']),key=lambda q:-q[1]);puffd((f[0],f[1],.02),t,h,8,.12,.8,1.3,.25,(0,0,0),110+i)
    if t>=26.55:   # each step leaves a broken slab
        for i,h in enumerate(STP):
            if t>=h:w=once(('sp',i),lambda:max((wb('V',VP_(h+.1))[L]['sole'] for L in'LR'),key=lambda q:q[1]));cracks((w[0],w[1]),.42,eo(t,h,h+.1),7,120+i,.018,z=.014)
    if 29.30<t<30.6:   # his heel pushes a stone into the fire
        a=t-29.42;p0=A([-1.18,5.42,.03])
        if a>0:z=.03-4.9*max(0,a-.22)**2;chunks(once('pb',lambda:Chunks(130,5,lambda q,n:p0+q.normal(0,.05,(n,3))*A([1,1,.2]),lambda q,n,p:A([.05,.75,.35])+q.normal(0,.10,(n,3)),(.03,.07),'st2',9.8,-.4,.3,(.7,1.2,.8))),a)
        if 29.86<t:sparks(A([-1.15,5.85,.0]),t,29.88,26,(0,0,1),.5,(1.5,4.),.6,131,8.,.011,(EM,EH,WH))
    if 31.9<t<32.5:o,z=bframe(RP_(t),'L');glow(o+z*cast.DL*.9,.16*pulse(t,32.0,5),VC)
    if TTH-.1<t<TTH+.02:trail(t,'L')
    if TTH<=t<TST+.02 or TST<=t<TBU:
        d=dpos(t);f=nz(dpos(t+.02)-dpos(t)) if t<TST-.02 else nz(WST-dpos(TST-.04));s=nz(np.cross(f,A([0,0,1.])));M=np.stack([nz(np.cross(s,f)),-s,f],1);M=np.stack([M[:,0],np.cross(f,M[:,0]),f],1);j=.10*math.sin(t*160)*math.exp(-(t-TST)*14) if t>TST else 0.
        C.fr.add(place(DAG['full'],rot(s,j)@M,d-f*.16))
        if t<TST:ribbon(A([d-f*(.2+.13*i) for i in range(9)]),np.linspace(.022,.002,9),VI,.9,0);ribbon(A([d-f*(.2+.10*i) for i in range(9)]),np.linspace(.010,.001,9),WH,1.,0);lines(t,f,d,20,(1.,1.),(.4,1.6),.006,WH,.7,140,10.,4.,0,.3)
        elif t<TST+.05:impact(WST,t,TST,-f+A([0,0,.3]),.7,141)
        if t>TST:   # total stillness: only the crack runs
            k=sm(t,TST+.05,TBU);X=nz(np.cross(f,A([0,0,1.])));Y=np.cross(X,f)
            for i in range(7):an=2*pi*i/7+.3;P_=[WST-f*.03+(X*math.cos(an+.2*(j%2))+Y*math.sin(an+.2*(j%2)))*.34*k*j/3 for j in range(4)];ribbon(A(P_),np.array([.012,.010,.006,.001]),VC,1.,0);
    if TBU-.001<=t<TBU+2.:
        c=WST;impact(c,t,TBU,(.4,-.5,.8),3.0,143);sparks(c,t,TBU,70,(.6,-.2,.7),.9,(3,10),.7,143,8.,.012,(EM,EH,WH));puffd(c-A([.2,0,.3]),t,TBU,9,.15,.9,2.2,.3,(-.5,.2,0),143);chunks(once('bu',lambda:Chunks(143,44,lambda q,n:A([-3.55,2.4,.7])+q.normal(0,.24,(n,3)),lambda q,n,p:q.normal(0,1.7,(n,3))+A([1.4,-.3,2.8]),(.06,.24),'pil',9.8,0.,.7,(.7,1.3,.8))),t-TBU)
    if TBU+.03<t<TSW+.02:   # the blade in flight
        Q=[];
        for i in range(8):M,o=sword(max(TBU+.03,t-i*.012));Q.append(o+M[:,2]*.2)
        ribbon(A(Q),np.linspace(.16,.02,8),L_('#ffb070'),.7,0);ribbon(A(Q),np.linspace(.07,.01,8),WH,.9,0);lines(t,Q[0]-Q[-1]+A([1e-3,0,0]),Q[0],34,(1.3,1.3),(.6,2.2),.009,WH,.9,144,14.,5.,0,.3)
    if TSW-.001<=t<TSW+.9:c=BK0(TSW)+A([.10,-.02,0]);impact(c,t,TSW,(.3,1,.35),3.2,151);sparks(c,t,TSW,60,(.4,-.4,.7),1.,(3,9),.6,151,8.,.012,(EM,EH,WH));shockwave((-1.46,3.9,.04),t,TSW,3.0,.42,.45,WH,1.,46,151);lines(t,(.2,1,.2),c,34,a=.9*pulse(t,TSW,5),col=WH,seed=151)
    a=ttr()
    if TSW+.1<t<a:c=Vh(t);lines(t,(.25,1,.05),c,26,(1.7,1.7),(.6,2.),.009,WH,.75,152,9.,5.,0,.7)
    if a-.001<=t<a+3.5:
        c=A([0,9.25,1.85]);impact(c+A([0,-.7,.1]),t,a,(0,-1,.5),4.0,161);shockwave((0,8.2,.76),t,a,3.8,.5,.5,WH,1.,50,161);puffd((0,8.7,.8),t,a,30,.30,1.5,2.6,.6,(0,-.6,0),161);sparks(c,t,a,70,(0,-.8,.7),1.,(3,10),.8,161,7.,.013,(EM,EH,WH));lines(t,(0,-1,.2),c,34,a=.9*pulse(t,a,4),col=WH,seed=161)
    if t>=a:
        ch=once('thc',lambda:Chunks(162,70,lambda q,n:A([0,9.55,.75])+np.c_[q.uniform(-.75,.75,n),q.normal(0,.10,n),q.uniform(.3,2.9,n)],lambda q,n,p:(p-A([0,9.4,1.7]))*A([2.4,0,1.])+np.c_[q.normal(0,.8,n),q.uniform(-3.4,-.6,n),q.uniform(.2,2.6,n)],(.08,.30),'obs2',9.8,.74,.7,(.6,1.5,.5)));C.fr.add(ch.mesh(min(t-a,6)));puffd((0,8.7,.8),t,a+.5,14,.22,2.,1.0,.5,(0,-.3,0),163)
    q=TSW+.10+1.62
    if q-.001<=t<q+1.6:c=SREST+A([0,0,.05]);impact(c+A([0,-.1,.05]),t,q,(0,-.3,1),1.5,171);shockwave((c[0],c[1],.04),t,q,2.2,.4,.35,WH,1.,40,171);puffd((c[0],c[1],.05),t,q,14,.16,1.1,1.7,.45,(0,0,0),171);sparks(c,t,q,34,(0,-.2,1),.9,(2,6),.55,171,8.,.010,(EM,EH,WH))
    if t>=q:cracks((SREST[0],SREST[1]),.75,eo(t,q,q+.10),10,172,.026,z=.014,hot=.6)
    if t>42.45:   # sparks climb past the lens and open into the first blow of 0:00
        cp0=C.cam['pos'];R_=C.cam['R'];k=cl((t-42.45)/.65);q_=np.random.RandomState(5);n=60;x=q_.uniform(-1,1,n);y0=q_.random(n);sp=q_.uniform(.8,1.7,n);ds=q_.uniform(.7,1.6,n);h=math.tan(C.cam['fov']/2);yy=((y0+(t-42.45)*sp*1.1)%1.25)*2.4-1.35;xx=x*.5625*1.05;ok=np.arange(n)<n*min(1.,k*1.6+.1);P_=cp0-R_[:,2]*ds[:,None]+R_[:,0]*(xx*h*ds)[:,None]+R_[:,1]*(yy*h*ds)[:,None];ok&=clear_(P_,.16);darts(P_[ok],(R_[:,1]+R_[:,0]*.12)[None].repeat(ok.sum(),0),(.05+.09*k)*ds[ok]*sp[ok],.0045*ds[ok],np.where((np.arange(n)%3==0)[:,None],WH,EH)[ok],1.,0,.3)
FXL.append(fxB)
FACES[:]=[f for f in FACES if f[0]<11.5]+[(11.50,'focus'),(11.70,'shock'),(11.95,'strain'),(H2,'pain'),(12.32,'angry'),(12.62,'shock'),(H4,'pain'),(13.5,'pant'),(13.88,'angry'),(TGR+.05,'shock'),(14.80,'strain'),(TSH+.02,'shock'),(TPU,'pain'),(16.9,'pain'),(17.2,'pant'),(17.55,'focus'),(18.6,'smirk'),(19.6,'cocky'),(20.2,'focus'),(20.7,'strain'),(21.3,'smirk'),(22.5,'focus'),(D1-.05,'strain'),(23.0,'smirk'),(23.45,'strain'),(24.1,'focus'),(24.9,'smirk'),(26.1,'cocky'),(27.0,'focus'),(29.4,'shock'),(30.0,'strain'),(31.1,'smirk'),(31.5,'cocky'),(32.72,'angry'),(33.4,'smirk'),(33.95,'strain'),(34.4,'shock'),(35.0,'focus'),(35.9,'exhale'),(37.2,'smirk'),(38.6,'focus'),(40.2,'smirk'),(41.4,'cocky')]
def stB(t,S):
    S['dgR']='full' if t<TSH else 'half' if t<18.62 else None;S['dgL']='full' if t<TTH else None
    S['soot']=0 if t<TPI else 1 if t<H5 else 2 if t<TPU else 3;S['dR']=0;S['torn']=0 if t<TPI else 1
    if t>=ttr():S['th']='broken'
    if t>=TSW:S['dV']=1
cast_dv=list(VAR) if isinstance(VAR,dict) else list(range(len(VAR)))
STATE.append(stB)
