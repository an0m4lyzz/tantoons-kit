# second staging pass
R='C:/tantoons/studio/rail_grind/'
def rd(f):return open(R+f,encoding='utf-8').read()
def wr(f,s):open(R+f,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:90]);return s.replace(a,b)
a,b,p,x=rd('shots_a.py'),rd('shots_b.py'),rd('plasma.py'),rd('fx.py')
# beam: grows out of a point with a burst at the palms; head size adjustable
p=sub(p,"g=np.clip(muzzle+s/(R*2.2+1e-6),0,1)**.7","g=np.clip(muzzle+s/(R*2.6+1e-6),0,1)**.62")
p=sub(p,"arcs=10,near=None,muzzle=.45","arcs=10,near=None,muzzle=.10")
p=sub(p,"    if head:\n        e=O+d*L;","    if muzzle<.9:\n        q_=int(w*24)\n        for sc,c_,n_ in((.80,cr,11),(.56,bo,10),(.32,wh,9)):star(O+d*R*.10,R*sc*(1+.10*math.sin(w*70)),c_,n_,w*4+sc,.55,1.,0,.03+.01*sc,seed+q_%4+int(sc*10),.40)\n    if head:\n        e=O+d*L;")
p=sub(p,"star(e,R*sc*(1-taper_*.6)","star(e,R*sc*head*(1-taper_*.6)")
# no spark crosses a face
x=sub(x,"ok=dist>.25;c_=","ok=(dist>.25)&clear_(P,.17);c_=")
x=sub(x,"dist=np.linalg.norm(P-C.cam['pos'],axis=1);darts(P,-W/s_[:,None],(.02+s_*.026)*(.3+.7*k)","dist=np.linalg.norm(P-C.cam['pos'],axis=1);k=k*clear_(P,.17);darts(P,-W/s_[:,None],(.02+s_*.026)*(.3+.7*k)*(k>0)")
# framing
a=sub(a,"lp(k+A([.10,.55,-.35])","lp(k+A([.26,.55,-.35])")
a=sub(a,"(0,-.92-.10*u,1.72+.10*u),60+2*u)","(0,-.66-.10*u,1.72+.10*u),61+2*u)")
b=sub(b,"darts(np.stack([o+BU*.2+A([-.1*i,0,0]) for i in(-1,0,1)]),BU+BD*.5,1.4,.05","darts(np.stack([o+BD*(.95+.16*i)+BU*(.30-.1*i) for i in(-1,0,1)]),BU+BD*.55,1.5,.035")
# the hang: closer, elbows up and forward so his arms frame his face; both heads inside the frame
b=sub(b,"eL=(1.,.2,-.5),eR=(-1.,.2,-.5),knL=(.35,-1,.2)","eL=(.55,-1.,-.9),eR=(-.35,-1.,-1.),knL=(.35,-1,.2)")
b=sub(b,"HK=A([-.03,CLY-.50,1.37])","HK=A([-.03,CLY-.455,1.385])")
b=sub(b,"v['hy']=v['hy']-.34","v['hy']=v['hy']-.46+.92*0;v['hr']=v['hr']")
b=sub(b,"c=A([0,CLY-.10,1.44])","c=A([0,CLY-.17,1.42])")
b=sub(b,"(c+A([-2.95+.45*u,.10+.16*u,.02]),c+A([0,.0,.10-.06*u]),45-3*u)","(c+A([-3.45+.45*u,.0,.02]),c+A([0,.0,.16-.10*u]),45-3*u)")
b=sub(b,"(c+A([-2.08,.30,-.02])*(1-.02*z),c+A([0,.0,.0]),42)","(c+A([-2.72,.0,-.02])*A([1-.02*z,1,1]) if False else c+A([-2.72*(1-.02*z),.0,-.02]),c+A([0,.0,.0]),42)")
# the hit
b=sub(b,"def cannon(o,d,L,R,w,seed=2,arcs=8):beam(o,d,L,R,w,BLU,1,","def cannon(o,d,L,R,w,seed=2,arcs=8):beam(o,d,L,R,w,BLU,.62,")
b=sub(b,"core(o,.10,w,1.4,1.4);cuffs(GK,w,1.4)","core(o,.10,w,1.4,1.4) if t>=34.05 else None;cuffs(GK,w,1.4) if t>=34.05 else None")
b=sub(b,"yc=.42+.62*(y-.65)","yc=.42+.86*(y-.65)")
b=sub(b,"beam(o,d,L,.40*(1+.5*pulse(t,34.7833,8)),w,BLU,1,","beam(o,d,L,.33*(1+.5*pulse(t,34.7833,8)),w,BLU,.42,")
wr('shots_a.py',a);wr('shots_b.py',b);wr('plasma.py',p);wr('fx.py',x)
for f in('shots_a.py','shots_b.py','plasma.py','fx.py'):compile(rd(f),f,'exec')
print('stage2 ok')
