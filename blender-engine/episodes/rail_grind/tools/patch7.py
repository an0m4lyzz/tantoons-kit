# model rebuild: skull, ears, hair and body proportions measured from the user's sheets
import re
f=r'C:\tantoons\studio\rail_grind\cast.py';s=open(f,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
cut("_Z=rig.ZW[0];","class Fig:",'''_Z=rig.ZW[0];JAWK=(_Z,[.07,.150,.235,.365,.480,.555,.610,.645,.662,.665,.600,.460,.300,.03]);JAWV=(_Z,[.05,.110,.185,.310,.425,.515,.580,.620,.640,.645,.585,.450,.290,.03])   # outlines traced from the sheet
''')
rep("uv[u[:,1]>.02]=(.03,.30);","bk=u[:,1]>.02;uv[bk,0]=np.where(u[bk,0]>0,.985,.015);")
# ---- shared hair and head helpers
rep("def armhole(",'''def flame(P,G,r,q,w,part='hair',fl=.40,wv=0,frost=None,shine=None,sh=0.):   # flame-shaped lock along a cubic curve; frost: a silver blade that shows round the dark one
    h=lambda v:G['hc']+G['HM']@(A(v,float)*r);a,b,c,t=[h(v) for v in q];c=c+wv*.45;t=t+wv;B=lambda u:(1-u)[:,None]**3*a+(3*u*(1-u)**2)[:,None]*b+(3*u*u*(1-u))[:,None]*c+u[:,None]**3*t;W=lambda u:w*r*np.interp(u,[0,.25,.5,.72,.88,1],[.75,1.,.92,.60,.28,.0])+.0005;u=np.linspace(0,1,16);C=B(u);out=nz(C[7]-G['hc'])
    if frost:P[frost].add(*tube(C[5:],np.stack([W(u),W(u)*fl*.50],1)[5:],out,10));v=np.linspace(0,.80,13);rr=W(v/.80)*.93;P[part].add(*tube(B(v),np.stack([rr,rr*fl],1),out,10))
    else:rr=W(u);P[part].add(*tube(C,np.stack([rr,rr*fl],1),out,12))
    if shine:n=C[4:11]+out*W(u[4:11])[:,None]*fl*.96+np.cross(nz(C[10]-C[4]),out)*w*r*sh;P[shine].add(*tube(n,np.stack([w*r*A([.01,.12,.17,.10,.16,.09,.01]),[.0012]*7],1),out,6))
def ears(P,G,r,part):
    for s in(1,-1):
        E_=lambda v:G['hc']+G['HM']@(A([s*v[0],v[1],v[2]])*r);P['skin'].add(*tube([E_(v) for v in((.565,.02,-.44),(.655,.05,-.32),(.745,.10,-.10),(.755,.12,.05),(.660,.09,.11))],[(r*.05,r*.04),(r*.10,r*.045),(r*.135,r*.05),(r*.115,r*.05),(r*.05,r*.04)],G['HM']@A([1.,0,0]),12))
        P[part].add(*tube([E_(v) for v in((.700,.035,-.24),(.765,.060,-.08),(.755,.075,.05))],[(r*.012,r*.01),(r*.045,r*.02),(r*.010,r*.01)],G['HM']@A([1.,0,0]),8))
def chinink(P,G,r,J):   # solid ink crescent under the jaw, as on the sheet
    z=A([-.60,-.68,-.78,-.88,-.95,-1.0]);x=np.interp(z,*J);d=A([.004,.022,.048,.072,.088,.094]);y=A([-.10,-.16,-.22,-.28,-.32,-.34]);L=[]
    for i in range(6):n=nz(A([x[i],z[i]+.40]));L.append((A([x[i],y[i],z[i]])+A([n[0],0,n[1]])*(d[i]/2-.012),d[i]/2))
    R=[(q*A([-1,1,1]),w) for q,w in L];L=L+[(A([0,-.35,-1.0-.094/2+.012]),.047)]+R[::-1];P['nink'].add(*tube([G['hc']+G['HM']@(q*r) for q,_ in L],[(w*r,r*.02) for _,w in L],G['HM']@A([0,1.,0]),8))
def armhole(''')
rep("nshade='kshade',","nshade='kshade',nink='nink',");rep("nshade='vshade',","nshade='vshade',nink='nink',");s=s.replace("nshade=0,","nshade=0,nink=0,")
rep("mat('kshine','#3a4052','#262a38',rim=0)","mat('kshine','#4b526a','#30364a',rim=0)")
rep("headparts(P,G,c);chinshade(P,'nshade',G,c,1.10,.40);wv=p['wind'];wt=p['wt'];g_=p['grav']\n","headparts(P,G,c);ears(P,G,r,'line');chinink(P,G,r,JAWK);chinshade(P,'nshade',G,c,1.10,.40);wv=p['wind'];wt=p['wt'];g_=p['grav']\n")
rep("chinshade(P,'nshade',G,c,1.10,.40);wv=p['wind'];wt=p['wt'];g_=p['grav'];HM","ears(P,G,r,'line');chinink(P,G,r,JAWV);chinshade(P,'nshade',G,c,1.10,.40);wv=p['wind'];wt=p['wt'];g_=p['grav'];HM")
# ---- Kael's hair
cut("KH=[];_q=","def kshell(",'''KF=[]   # (4 curve points, width, silver rim, shine)
for x,z,w,l in((-.92,1.10,.19,-.10),(-.66,1.40,.21,-.06),(-.28,1.50,.22,-.02),(.16,1.72,.24,.02),(.56,1.52,.22,.04),(.88,1.28,.20,.06),(1.05,.92,.18,.06)):   # silhouette row
    KF.append((((x*.55,-.18,.78),(x*.86-.10,-.42,z*.74),(x*.92-.06,-.34,z*.92),(x+l*.4,-.08,z)),w,1,0))
for x,z,w in((-.80,1.18,.21),(-.44,1.40,.23),(.0,1.52,.24),(.40,1.52,.24),(.76,1.28,.21)):KF.append((((x*.55,.10,.80),(x*.90-.08,.02,z*.76),(x*.96-.04,.16,z*.94),(x+.05,.46,z)),w,1,0))
for x,z,w in((-.62,1.10,.23),(-.20,1.24,.24),(.24,1.24,.24),(.64,1.08,.23)):KF.append((((x*.6,.34,.76),(x*1.0,.50,1.04),(x*1.08,.76,z),(x*1.12,1.02,z-.02)),w,0,0))
for x,q,w in((-.50,-.28,.19),(-.30,-.14,.20),(-.10,-.02,.20),(.10,.12,.21),(.30,.20,.20),(.50,.26,.19)):KF.append((((x*.95,-.56,.55),(x*1.10,-.86,.84),(x*1.25+q*.4,-.86,1.16),(x*1.35+q,-.42,1.40-.5*x*x)),w,0,1))   # swept up from the widow's peak
for s_ in(-1,1):
    for q,w in((((.52,-.34,.64),(.80,-.46,.78),(.96,-.36,.66),(1.02,-.26,.46)),.15),(((.54,-.14,.62),(.84,-.22,.74),(.98,-.14,.56),(.96,-.06,.30)),.16),(((.54,.10,.60),(.86,.12,.74),(1.00,.22,.60),(1.02,.36,.40)),.17),(((.52,.32,.60),(.82,.46,.72),(.94,.60,.54),(.90,.74,.30)),.17),(((.55,-.24,.52),(.72,-.32,.56),(.80,-.26,.40),(.80,-.20,.22)),.11)):KF.append((tuple((s_*v[0],v[1],v[2]) for v in q),w,0,0))
for x in(-.60,-.30,.0,.30,.60):KF.append((((x*.9,.52,.66),(x*1.05,.84,.74),(x*1.05,.92,.48),(x*.92,.86,.16-.10*(x==0))),.20,0,0))
KB=[(((-.14,-.60,.55),(-.30,-.94,.88),(-.50,-.90,.52),(-.43,-.76,.13)),.052,'hair'),(((.14,-.60,.55),(.28,-.94,.92),(.48,-.90,.52),(.40,-.76,.11)),.056,'hair'),(((.34,-.62,.58),(.58,-.82,.76),(.80,-.70,.84),(1.00,-.36,.76)),.050,'frost'),(((-.36,-.62,.57),(-.58,-.82,.74),(-.78,-.70,.80),(-.96,-.36,.72)),.050,'frost')]
''')
rep("lo=np.interp(sin(b),[-1,-.5,0,1],[.78,.66,.46,.30]);v=hsec(min(.55,lo),b);k=1.05*cos(f)**.72","lo=np.interp(sin(b),[-1,-.5,0,1],[.565,.57,.42,.12]);v=hsec(min(.55,lo),b);k=(1.03+.17*sin(min(f*2.2,PI/2)))*cos(f)**.62")
rep("lo+(1.34-lo)*sin(f)+.03*sin(b*5+1.)*sin(2*f)","lo+(1.32-lo)*sin(f)")
cut("    up_=G['HM'].T@(-g_)","    S=G['SP']",'''    sag=lambda i:wv*(.075+.045*sin(i*2.1+wt))
    for i,(q,w,fr,shn) in enumerate(KF):flame(P,G,r,q,w,'hair',.42,sag(i),'frost' if fr else None,'shine' if shn else None,.25*(-1)**i)
    for i,(q,w,part) in enumerate(KB):flame(P,G,r,q,w,part,.45,sag(i+40)*.8)
''')
# ---- Kael's body: longer legs, smaller head, hands and feet, shoulder straps at the shoulder
rep("hipz=.900,th=.410,sh=.395,torso=.525,neck=.074,nw=1.0,ua=.272,fa=.252,shx=.204,hx=.092,head=.133,hs=.92,fs=1.04","hipz=1.030,th=.478,sh=.460,torso=.505,neck=.072,nw=.97,ua=.280,fa=.258,shx=.204,hx=.090,head=.127,hs=.84,fs=.90")
rep("on(4.9,.62,-.006);on(5.6,.64,.002);on(6.4,.68,.004);ov(.108,-.076,.024);ov(.106,-.030,.054);ov(.106,.034,.062);ov(.108,.090,.040);on(6.4,PI-.68,.020);on(5.6,PI-.64,.007);on(4.9,PI-.62,-.006)","on(4.9,.76,-.006);on(5.6,.80,.002);on(6.4,.86,.005);ov(.124,-.074,.016);ov(.124,-.030,.044);ov(.124,.034,.050);ov(.124,.088,.030);on(6.4,PI-.86,.018);on(5.6,PI-.80,.007);on(4.9,PI-.76,-.006)")
rep("tallboot(P,G,g,c,.215);pp=curve3(g['hj'],g['kn'],an_+u_*.196","tallboot(P,G,g,c,.255);pp=curve3(g['hj'],g['kn'],an_+u_*.236");rep("[.078,.100,.089,.092,.106,.108,.090,.062]","[.078,.098,.086,.086,.097,.099,.084,.060]")
# ---- Vexia
rep("hipz=.905,th=.415,sh=.395,torso=.480,neck=.076,nw=.84,ua=.255,fa=.236,shx=.160,hx=.088,head=.128,hs=.78,fs=.96","hipz=1.005,th=.466,sh=.448,torso=.455,neck=.074,nw=.80,ua=.262,fa=.240,shx=.154,hx=.086,head=.121,hs=.72,fs=.82")
cut("VB=[((","def vexia(",'''VB=[(((-.04,-.56,.63),(-.28,-.90,1.06),(-.84,-.98,.78),(-1.00,-.62,-.95)),.230),(((-.24,-.42,.86),(-.70,-.74,1.18),(-1.22,-.74,.58),(-1.40,-.50,-.36)),.230),(((-.38,-.22,.90),(-.86,-.46,1.16),(-1.36,-.46,.74),(-1.64,-.34,.04)),.190),(((-.12,-.58,.64),(-.30,-.92,.92),(-.62,-.94,.46),(-.70,-.68,-.70)),.140),(((-.40,.02,.80),(-1.00,.00,1.02),(-1.16,.10,.20),(-1.00,.20,-1.15)),.230),(((.02,-.58,.60),(-.10,-.84,.92),(-.26,-.90,1.00),(-.46,-.82,.82)),.090)]
VT=[((.46,-.54,.72),.16),((.24,-.60,.68),.17),((.02,-.60,.64),.17),((-.22,-.56,.72),.17),((.52,-.20,.80),.17),((-.44,-.10,.84),.18)]   # combed back to the tie
VP=[((-.60,.20,2.02),.17,(-.12,.0,.42)),((-.14,.26,2.26),.19,(-.10,.0,.50)),((.44,.36,2.42),.20,(.02,.05,.55)),((.96,.52,2.12),.19,(.22,.08,.50)),((1.44,.62,1.74),.20,(.40,.12,.46)),((1.60,.74,1.12),.20,(.55,.16,.36)),((1.58,.84,.34),.20,(.62,.20,.26))]
''')
cut("    hcap(P,G,r,'hair',1.11,lo","    for v,q in(((.700",'''    hcap(P,G,r,'hair',1.09,lo,.985,10,44);sag=lambda i:wv*(.10+.05*sin(i*2.1+wt));rt=A([.05,.40,1.32])
    for i,(q,w) in enumerate(VB):
        q=[A(v,float) for v in q];q[3]=q[3]+(A([.05*(-1)**i,-.03,-.10-.05*(i%3)]) if dmg else 0);flame(P,G,r,q,w,'hair',.34,sag(i))
        if w>.2:k_=A([-.05,-.10,.0]);flame(P,G,r,[q[0]+k_*.4,q[1]+k_,q[2]+k_,q[3]*.86+q[2]*.14+k_*.5],w*.17,'hair2',.5,sag(i)*.8)
    for (x,y,z),w in VT:flame(P,G,r,((x,y,z),(x*1.02,y*.98,z+.46),(x*.72+.02,y*.30+.10,1.40),tuple(rt+A([x*.10,-.02,.02]))),w,'hair',.36)
    tz=nz(HM@A([.10,.55,.82]));tc=H_(rt);P['tie'].add(*tube([tc-tz*.012,tc-tz*.008,tc+tz*.012,tc+tz*.016],[.028,.033,.032,.027],HM@A([1.,0,0]),14,False));tc=tc+tz*.012;r0=rt+A([.01,.06,.08])
    for i,(t,w,c1) in enumerate(VP):t=A(t);b1=r0+A(c1);flame(P,G,r,(r0,b1,b1*.45+t*.55+A([.06*np.sign(t[0]),0,.16]),t),w,'hair',.42,wv*(.14+.05*i))
    for i,(x,Ln,w,ph) in enumerate(((.10,.40,.034,.0),(.38,.50,.040,.7),(.66,.56,.043,1.3),(.94,.50,.038,2.0),(1.16,.38,.032,2.8))):
        C=strand(tc,HM@A([x*.80,.62,.52-.08*(i%2)]),nz(g_+HM@A([x*.10,.12,0])),wv*(1.05+.1*(i%3)),wt,Ln*(1.06 if dmg else 1.),15,1.8,ph,.24);C=C+(HM@A([1.,0,0]))*(x*.026*np.sin(np.linspace(0,PI,15)))[:,None];lockc(P,'hair',C,w,HM@A([0,1.,.2]),.50)
        if i in(1,2,3):lockc(P,'hair2',C[3:-2]+HM@A([.010,.0,0])+nz(HM@A([0,1.,.25]))*w*.46,w*.16,HM@A([0,1.,0]),.6,6)
''')
rep("((.700,.075,-.24),.040),((.730,.10,-.02),.036),((.715,.11,.09),.034),((.640,.02,-.44),.052)","((.800,.075,-.22),.036),((.850,.10,-.04),.034),((.840,.11,.08),.032),((.665,.02,-.44),.046)")
rep("tallboot(P,G,g,c,.200,1);pp=curve3(g['hj'],g['kn'],an_+u_*.180","tallboot(P,G,g,c,.235,1);pp=curve3(g['hj'],g['kn'],an_+u_*.215")
rep("R_=(.055,.056,.064,.069,.063)","kb=.88 if lace else .97;R_=tuple(kb*v for v in(.055,.056,.064,.069,.063))");rep("ft*(.0565+.0013*k)","ft*(.0500+.0013*k)");rep("so,f,uu,fs,1.08)","so,f,uu,fs,1.06)")
open(f,'w',encoding='utf-8').write(s)
# ---- check scripts use the new faces
import io
for n in('look.py','act.py','cmp.py'):
    f=rf'C:\tantoons\studio\rail_grind\{n}';s=open(f,encoding='utf-8').read();s=s.replace("from faces import atlas,E","from visage import atlas,E,AT").replace("atlas(E['focus'],E['smug'])","AT('focus','smug')").replace("atlas(E['focus'],E['focus'])","AT('focus')").replace("atlas(E['yell'],E['yell'])","AT('strain','yell')").replace("atlas(E[k],E[k])","AT(k)")
    if n=='look.py':
        for a in('(.300,-.045,-.545)','(-.300,-.045,-.545)'):s=s.replace(a,a.replace('-.545','-.548').replace('.300','.285'))
        s=s.replace("(.260,-.045,-.505)","(.235,-.045,-.500)").replace("(-.260,-.045,-.505)","(-.235,-.045,-.500)").replace("nL=(-.8,.5,0),nR=(.8,.5,0)","nL=(-1.,.25,0),nR=(1.,.25,0),kL=(.40,.50,.60,.75),kR=(.40,.50,.60,.75)")
    if n=='act.py':s=s.replace("hip=(0,.20,-.36)","hip=(0,.20,-.46)").replace("hip=(0,.05,-.20)","hip=(0,.05,-.27)")
    open(f,'w',encoding='utf-8').write(s)
print('patch7 ok')
