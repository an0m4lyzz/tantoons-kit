# staging fixes after the first look at all 66 stills
import re,os
R='C:/tantoons/studio/rail_grind/'
def rd(f):return open(R+f,encoding='utf-8').read()
def wr(f,s):open(R+f,'w',encoding='utf-8',newline='\n').write(s)
def sub(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:90]);return s.replace(a,b)
# ---- the beam was called with one number too many
a=rd('shots_a.py');b=rd('shots_b.py')
fix=lambda s:re.sub(r'(beam\([^;]*?,(?:BD|d)),0,(?=[^;]*?,w,)',r'\1,',s)
n0=len(re.findall(r'beam\([^;]*?,(?:BD|d),0,',a+b));a,b=fix(a),fix(b);n1=len(re.findall(r'beam\([^;]*?,(?:BD|d),0,',a+b));print('beam calls fixed',n0-n1,'left',n1);assert n1==0
# ---- plasma: smoke never crosses a face
p=rd('plasma.py')
p=sub(p,"ribbon(P,r*(.5+.9*u)*np.sin(np.clip(1.05-u,0,1)*pi*.55)*(1+.3*np.sin(u*9-w*5+ph)),col,al,0)","ribbon(P,r*(.5+.9*u)*np.sin(np.clip(1.0-u,0,1)*pi*.55)*(1+.3*np.sin(u*9-w*5+ph))*np.minimum.accumulate(off_face(P)),col,al,0)")
p=sub(p,"def wisp(","def off_face(P,r=.17):   # 1 in the open, fading to 0 before anything touches a head\n    k=np.ones(len(P))\n    for h in HEADS:\n        v=h-C.cam['pos'];d=np.linalg.norm(v);E=P-C.cam['pos'];z=np.maximum(E@v/d,1e-3);q=np.linalg.norm(E*(d/z)[:,None]-v,axis=1);k=np.minimum(k,np.clip((q-r)/.07,0,1))\n    return k\ndef wisp(")
wr('plasma.py',p)
# ---- show: chunks too close to the lens are dropped
s=rd('show.py')
s=sub(s,"HOLD=()","def chunk(c,t,near=1.7):   # flying stone, minus the pieces that would block the lens\n    m=c.mesh(t);X=np.asarray(m.P).reshape(-1,8,3);k=X.mean(1);d=k-C.cam['pos'];z=-(d@C.cam['R'][:,2]);r=np.linalg.norm(X-k[:,None],axis=2).max(1);bad=(np.linalg.norm(d,axis=1)<near+r*3)&(z>-r*2);X=X.copy();X[bad]=k[bad][:,None];m.P=X.reshape(-1,3).astype(np.asarray(m.P).dtype);C.fr.add(m)\nHOLD=()")
wr('show.py',s)
a=sub(a,"STM.mesh(t-6.60) if t<8.3 else STM.mesh(9))","STM.mesh(t-6.60))")
for nm in('M1X','M1Y','KCH','STM','FUN'):a=re.sub(r'C\.fr\.add\(%s\.mesh\((.*?)\)\)(?=[;\n ])'%nm,r'chunk(%s,\1)'%nm,a)
for nm in('SKD','NCH'):b=re.sub(r'C\.fr\.add\(%s\.mesh\((.*?)\)\)(?=[;\n ])'%nm,r'chunk(%s,\1)'%nm,b)
print([l.strip()[:150] for l in (a+b).split('\n') if '.mesh(' in l])
# ---- collar smoke: thin, short, drifting away from the head
a=sub(a,"wisp(GK['collar'],clock(t),.46,.016,2,L_('#d8dbea'),wind=(.05,-.04,0),al=.85)","q=GK['collar'];o=nz((q-GK['nk'])*A([1,1,0]));wisp(q,clock(t),.30,.0075,2,L_('#d8dbea'),wind=tuple(o*.16),al=.85)")
# ---- 1d: both hands clear of her face
a=sub(a,"V_CAST=V_(V_CROSS,HL=(.30,-.46,.24),HR=(-.28,-.52,.10)","V_CAST=V_(V_CROSS,HL=(.34,-.44,.22),HR=(-.46,-.40,-.10)")
a=sub(a,"HR=(-.24,-.56,.22),HL=(.34,-.40,.16)","HR=(-.50,-.42,.02),HL=(.38,-.38,.12)");a=sub(a,"HL=(.26,-.52,.30)),'i')","HL=(.32,-.48,.28)),'i')");a=sub(a,"HR=(-.24,-.55,.26)","HR=(-.52,-.40,.06)")
# ---- 2a, 3a, 4a, 4b framing
a=sub(a,"S['cam']=((-3.05-.25*u,-.35-.30*u,.40+.20*u),(0,-1.50-.25*u,2.02+.32*u),60+2*u);S['roll']=-12","S['cam']=((-3.35-.20*u,-.25-.10*u,.38+.14*u),(0,-.92-.10*u,1.72+.10*u),60+2*u);S['roll']=-8")
a=sub(a,"t,.4),t,KH,f,(.16,-.10,.42)","t,.4),t,KH,f,(.16,-.10,.10)");a=sub(a,"h+A([-.005,0,-.055]),33-3*u)","h+A([-.005,0,-.030]),35-2*u)")
a=sub(a,"p=fig(q,t,KH,PI-.10,(.16,-.10,.42)","p=fig(q,t,KH,PI-.10,(.16,-.10,.10)");a=sub(a,"lp(b+A([0,0,.10]),o*.55+b*.45+A([0,0,.02]),u)","lp(b*.70+o*.30+A([0,0,.10]),o*.50+b*.50+A([0,0,.06]),u)")
a=sub(a,"g['cuff'],g['palm']]);n=16;u=np.linspace(0,4,n);X=np.stack([np.interp(u,range(5)","g['cuff']]);n=16;u=np.linspace(0,3,n);X=np.stack([np.interp(u,range(4)");a=sub(a,"ph=(u/4*2.2","ph=(u/3*2.2")
# ---- surf: lower, elbows soft, palms really on the ball (pose lives in shots_a)
a=a if 'def SURF' not in a else a
s=rd('show.py')
s=sub(s,"b=dict(hip=(0,.17,-.150),hyaw=.10,hpit=.16,bend=.50","b=dict(hip=(0,.07,-.270),hyaw=.10,hpit=.20,bend=.56");s=sub(s,"FL=(.24,-.02,.60),FR=(-.24,.30,.63),fpL=.12,fpR=.42","FL=(.27,-.06,.50),FR=(-.26,.30,.54),fpL=.10,fpR=.42")
wr('show.py',s)
b=sub(b,"q=SURF(hip=(0,.17,-.15-.10*b),bend=.50+.14*b,FL=(.24,-.02,.60+.20*dn),FR=(-.24,.30,.63+.16*dn))","q=SURF(hip=(0,.07,-.27-.07*b),bend=.56+.10*b,FL=(.27,-.06,.50+.18*dn),FR=(-.26,.30,.54+.14*dn))")
b=sub(b,"c=OB(t)+BD*s+BU*(.75+.35*dn);S['cam']=(c+A([-3.35,-.15,-.35]),c+BU*.02,52-6*sm(t,18.05,18.28)+5*b)","c=o+BU*(.22-.30*dn)+BD*(.06-.35*dn);S['cam']=(c+A([-3.55,-.10,-.38]),c,52-4*sm(t,18.05,18.28)+4*b)")
b=sub(b,"c=o+BU*.16+BD*.10\n","c=o+BU*.30+BD*.04\n");b=sub(b,"d=lp([2.95],[2.55],u)[0]","d=lp([3.15],[2.80],u)[0]")
b=sub(b,"bend=.62,hip=(0,.17,-.21))","bend=.64,hip=(0,.07,-.33))")
b=sub(b,"v+A([0,-.42,1.12+.04*u]),49-3*u)","v+A([0,-.26,1.14+.04*u]),50-3*u)")
b=sub(b,"c=o+M@BU*.20;","c=o+M@BU*.32;")
# ---- 7a: the camera keeps both of them in frame through the whole flip
b=sub(b,"S['cam']=(A([-4.35+.75*u,-1.05+.62*u,1.55+.15*u]),A([0,lp([-1.35],[-.02],u)[0],lp([2.0],[1.52],sm(t,30.1,31.6))[0]+.35*math.sin(pi*cl((t-29.1)/1.8))]),lp([50],[43],u)[0])","hi=c[2];top=max(hi+.85,2.45);mz=(top+.35)/2;my=lp([.45*c[1]+.12],[.24],u)[0];ds=max((top-.10)*.5/math.tan(math.radians(23))*1.06,(abs(c[1]-.6)+1.15)*.5/(math.tan(math.radians(23))*.5625));S['cam']=(A([-ds,my-.25+.30*u,mz-.30]),A([0,my,mz]),46)")
# ---- 7b: seen from Kael's front quarter, both faces open to the lens
b=sub(b,"S['V']=v;GV0=rig.body","v['hy']=v['hy']-.34;S['V']=v;GV0=rig.body");b=sub(b,"p=k_hang(t);q=dict(p);G_=GV0","p=k_hang(t);p['hy']=p['hy']-.52*sm(t,31.7,32.2);G_=GV0")
b=sub(b,"c=A([0,CLY-.23,1.415])","c=A([0,CLY-.10,1.44])")
b=sub(b,"S['cam']=(c+A([-2.55+.45*u,-.42+.20*u,.03]),c+A([0,-.02,.13-.06*u]),45-3*u)","S['cam']=(c+A([-2.95+.45*u,.10+.16*u,.02]),c+A([0,.0,.10-.06*u]),45-3*u)")
b=sub(b,"S['cam']=(c+A([-1.52,-.50,-.02])*(1-.02*z),c+A([0,.015,.03]),42)","S['cam']=(c+A([-2.08,.30,-.02])*(1-.02*z),c+A([0,.0,.0]),42)")
# ---- 8: stay with her
b=sub(b,"y=.55+.10+a*5.2;","y=.55+.10+a*3.0;");b=sub(b,"yc=.36+1.05*u;S['cam']=((-3.35-.55*u,yc-.30,1.22),(0,yc,1.32),50+3*u)","yc=.42+.62*(y-.65);S['cam']=((-3.5-1.35*u,yc-.30,1.20),(0,yc,1.36),50+3*u)")
b=sub(b,"ringburst(c,CD_,t,34.05,2.6,.42);ringburst(c+A([0,.4,0]),CD_,t,34.12,2.0,.40,(WH,VC))","ringburst(c,(-.85,.55,.1),t,34.05,2.3,.34)")
b=sub(b,"star(c+A([0,-.12,0]),1.25,CY,13,.2,.34,1.,0,.25,5);star(c+A([0,-.12,0]),.75,WH,11,.5,.4,1.,0,.3,6)","star(c+A([0,-.12,0]),1.15,CY,13,.2,.34,1.,0,.80,5);star(c+A([0,-.12,0]),.70,WH,11,.5,.4,1.,0,.84,6)")
b=sub(b,"S['cam']=((-2.55,yc-1.05,.20),(0,yc-.28,.92),52)","S['cam']=((-3.05,yc-.80,.22),(0,yc+.02,.98),52)")
b=sub(b,"y=8.2+a*27;z=1.2+a*5.2-1.0*a*a","y=8.2+a*19;z=1.2+a*7.5-1.2*a*a");b=sub(b,"Q=[A([0,8.2+x*27,1.2+x*5.2-x*x])","Q=[A([0,8.2+x*19,1.2+x*7.5-1.2*x*x])")
b=sub(b,"lp((0,5.0,.8),(0,7.6,1.8),u)","lp((0,6.6,1.2),(0,12.5,3.4),u)")
wr('shots_a.py',a);wr('shots_b.py',b)
for f in('shots_a.py','shots_b.py'):compile(rd(f),f,'exec')
print('stage1 ok')
