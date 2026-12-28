# Brant's face, traced from the user's expression sheet. x: -.72..72, y: -1.05 (top) .. 1.05, chin at 1.0, +x = own left.
# Every expression has the same parts, so any two can be mixed. bl: blink, lk/ly: gaze.
import cairocffi as C,numpy as np
CW,CH,U=720,1050,500
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
INK=hx('#0D0D12');A_=lambda q:np.array(q,float)
WHO=dict(K=dict(SK='#F6C79C',SH='#D2935F',IR=('#F2B84B','#C97F1E','#6b3c0c'),PU='#1d1208',BR='#3a271b',HA='#F3C64F',FA='#4b3a30',lash=.032,wing=(.026,-.008)),
         V=dict(SK='#EAB89B',SH='#BE8667',IR=('#BEF264','#8fce2b','#2f5207'),PU='#0D0D12',BR='#6fa01c',HA='#A3E635',FA='#1F242D',lash=.040,wing=(.080,-.050)))
# eye: outer corner, 2 upper-lid handles, inner corner, 2 lower-lid handles.  brow: 7 points round.  mouth: Lx,Ly,Rx,Ry,top,bottom,boxiness,clenched
def ex(eye,iris,brow,mouth,**k):
    d=dict(eye=A_(eye),iris=A_(iris),brow=A_(brow),mouth=A_(mouth),fu=0.,bd=0.,bl=0.,lk=0.,ly=0.,fg=0.,cr=0.,lz=0.);d.update(k);return d
bK=lambda i,m,p,t,h=.050:[(i[0],i[1]),(m[0],m[1]),(p[0],p[1]),(t[0],t[1]),(p[0]+.005,p[1]+h*.86),(m[0]+.02,m[1]+h),(i[0]+.035,i[1]+h*.62)]
E=dict(K=dict(
 focus=ex([(.53,.010),(.44,-.012),(.30,.000),(.19,.080),(.24,.142),(.45,.136)],(.345,.045,.062,.066),bK((.085,.020),(.28,-.058),(.47,-.150),(.590,-.105),.066),(-.17,.665,.17,.665,.642,.642,0,0),fu=.45),
 smirk=ex([(.52,.022),(.43,.000),(.29,.010),(.19,.075),(.24,.124),(.43,.124)],(.345,.045,.060,.064),bK((.095,-.005),(.29,-.072),(.47,-.155),(.590,-.105),.064),(-.185,.680,.215,.600,.668,.668,0,0),fu=.15,bd=-.050,cr=1.),
 grin=ex([(.51,.018),(.41,.010),(.28,.026),(.165,.096),(.22,.142),(.43,.138)],(.315,.062,.056,.062),bK((.060,.052),(.25,-.032),(.43,-.140),(.560,-.100),.068),(-.255,.610,.265,.590,.618,.760,.55,1),fu=.85,cr=.4),
 laugh=ex([(.50,.034),(.43,-.036),(.27,-.036),(.18,.065),(.24,.122),(.42,.126)],(.335,.040,.058,.064),bK((.095,-.120),(.24,-.165),(.39,-.175),(.550,-.080),.054),(-.245,.565,.255,.545,.588,.790,.25,0),cr=.6),
 angry=ex([(.51,.008),(.40,.014),(.27,.036),(.155,.108),(.21,.160),(.44,.154)],(.300,.066,.054,.060),bK((.045,.068),(.24,-.022),(.42,-.135),(.540,-.095),.070),(-.250,.655,.250,.655,.595,.735,1,1),fu=1.),
 shock=ex([(.485,.040),(.42,-.076),(.21,-.086),(.160,.055),(.195,.166),(.405,.176)],(.290,.058,.046,.052),bK((.090,-.160),(.22,-.212),(.36,-.216),(.515,-.122),.048),(-.150,.660,.155,.660,.582,.700,.6,0)),
 talk=ex([(.52,.016),(.43,-.012),(.29,.000),(.19,.082),(.24,.134),(.44,.134)],(.345,.045,.061,.065),bK((.095,.005),(.29,-.066),(.47,-.150),(.590,-.105),.064),(-.150,.640,.165,.625,.615,.715,.4,0),fu=.3),
 yell=ex([(.51,.010),(.40,.008),(.27,.032),(.155,.106),(.21,.160),(.44,.156)],(.305,.064,.055,.061),bK((.045,.066),(.24,-.026),(.42,-.138),(.540,-.095),.070),(-.215,.610,.220,.605,.578,.800,.45,0),fu=1.),
 strain=ex([(.52,.030),(.42,.028),(.29,.042),(.17,.100),(.23,.138),(.44,.134)],(.320,.066,.054,.060),bK((.055,.060),(.26,-.030),(.44,-.132),(.555,-.092),.068),(-.225,.665,.235,.650,.605,.735,1,1),fu=.95)),
 V=dict(
 focus=ex([(.575,-.010),(.48,-.050),(.33,-.018),(.195,.095),(.26,.172),(.50,.182)],(.365,.052,.082,.090),bK((.100,.030),(.28,-.035),(.45,-.150),(.620,-.205),.040),(-.17,.710,.17,.710,.690,.690,0,0),fu=.35),
 smug=ex([(.560,.000),(.47,-.030),(.32,-.004),(.195,.085),(.26,.150),(.49,.155)],(.360,.050,.078,.084),bK((.110,-.010),(.28,-.070),(.45,-.175),(.610,-.200),.036),(-.170,.712,.215,.620,.690,.745,.2,1),fu=.15,bd=-.045,cr=1.),
 laugh=ex([(.545,.005),(.45,-.060),(.29,-.050),(.185,.070),(.25,.140),(.47,.150)],(.345,.045,.074,.082),bK((.115,-.060),(.27,-.115),(.43,-.195),(.590,-.190),.034),(-.250,.580,.260,.540,.605,.830,.30,0),cr=.6,fg=1.),
 angry=ex([(.555,-.005),(.45,-.022),(.29,.015),(.160,.105),(.22,.172),(.48,.182)],(.318,.066,.074,.082),bK((.060,.070),(.25,-.010),(.42,-.135),(.575,-.190),.042),(-.240,.665,.245,.665,.600,.735,1,1),fu=1.),
 shock=ex([(.505,.020),(.43,-.110),(.21,-.112),(.160,.055),(.195,.182),(.425,.190)],(.292,.056,.062,.070),bK((.145,-.205),(.25,-.268),(.37,-.275),(.510,-.195),.028),(-.145,.668,.150,.668,.575,.695,.6,0)),
 yell=ex([(.555,-.005),(.45,-.030),(.29,.005),(.165,.100),(.225,.170),(.48,.180)],(.325,.062,.074,.082),bK((.065,.055),(.25,-.022),(.42,-.145),(.580,-.195),.040),(-.215,.620,.225,.605,.590,.825,.45,0),fu=1.,fg=.7),
 talk=ex([(.565,-.004),(.47,-.042),(.32,-.012),(.195,.090),(.26,.160),(.49,.168)],(.362,.050,.080,.087),bK((.105,.005),(.28,-.055),(.45,-.165),(.615,-.200),.038),(-.150,.655,.170,.635,.625,.740,.4,0),fu=.25),
 strain=ex([(.555,.012),(.45,.004),(.29,.026),(.170,.100),(.23,.150),(.48,.155)],(.335,.064,.072,.080),bK((.070,.055),(.26,-.020),(.43,-.138),(.580,-.185),.040),(-.205,.672,.220,.660,.615,.735,1,1),fu=.9)))
def mixf(a,b,u):return {k:a[k]*(1-u)+b[k]*u for k in a}
def P_(g,L,close=0):
    g.move_to(*L[0])
    for q in L[1:]:g.curve_to(*q) if len(q)>2 else g.line_to(*q)
    if close:g.close_path()
def fill(g,L,c,ink=0):
    P_(g,L,1);g.set_source_rgb(*c)
    if ink:g.fill_preserve();g.set_source_rgb(*INK);g.set_line_width(ink);g.stroke()
    else:g.fill()
def line(g,L,w,c=INK):P_(g,L);g.set_source_rgb(*c);g.set_line_width(w);g.stroke()
def bez(a,b,c,d,n=18):t=np.linspace(0,1,n)[:,None];return (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d
def taper(g,X,w,c=INK):   # brush stroke through X, width w per point
    T=np.gradient(X,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;N=np.stack([-T[:,1],T[:,0]],1)*np.asarray(w,float)[:,None]*.5;fill(g,[tuple(q) for q in np.vstack([X+N,(X-N)[::-1]])],c)
def eye(g,s,f,d):
    O,T1,T2,I,B1,B2=f['eye'];k=np.clip(f['bl'],0,1)*.96;up=bez(I,T2+(B1-T2)*k,T1+(B2-T1)*k,O);lo=bez(I,B1,B2,O);m=lambda X:X*A_([s,1]);al=[tuple(q) for q in np.vstack([m(up),m(lo)[::-1]])]
    if k<.85:
        P_(g,al,1);g.set_source_rgb(1,1,1);g.fill();g.save();P_(g,al,1);g.clip();cx,cy,rx,ry=f['iris'];cx=s*cx+f['lk']*.10;cy=cy+f['ly']*.06
        def disc(x,y,a,b):g.save();g.translate(x,y);g.scale(a,b);g.arc(0,0,1,0,7);g.restore()
        P_(g,[tuple(q) for q in m(up)]);g.set_source_rgb(*hx('#c5bfdb'));g.set_line_width(.062);g.stroke()   # hard lid shadow on the white
        a,b,ring=[hx(c) for c in d['IR']];disc(cx,cy,rx,ry);g.set_source_rgb(*a);g.fill();g.save();disc(cx,cy,rx,ry);g.clip();g.rectangle(cx-.3,cy-.3,.6,.3-ry*.10);g.set_source_rgb(*b);g.fill();g.restore()
        disc(cx,cy,rx,ry);g.set_source_rgb(*ring);g.set_line_width(.014);g.stroke();disc(cx,cy,rx*.34,ry*.36);g.set_source_rgb(*hx(d['PU']));g.fill();disc(cx+rx*.40,cy-ry*.42,rx*.24,ry*.24);g.set_source_rgb(1,1,1);g.fill()
        if f['lz']>.02:   # two straight lances mirrored in the iris
            disc(cx,cy,rx,ry);g.clip();z=(1-f['lz'])*rx*1.6
            for a_,b_ in((.55,-.30),(-.35,.42)):
                for w_,c_ in((.034,'#A3E635'),(.024,'#FF1E42'),(.009,'#FFFFFF')):line(g,[(cx+rx*1.3+z,cy+ry*(b_-a_)),(cx-rx*1.3+z,cy+ry*(b_+a_))],w_,hx(c_))
        g.restore()
    # upper lash: thin at the nose, heavy at the outer corner, one clean point
    n=len(up);u=np.linspace(0,1,n);w=d['lash'];tip=O+A_(d['wing']);X=np.vstack([up,(O+tip)/2,tip]);W=np.concatenate([w*(.30+.95*u),[w*.80,.002]]);taper(g,m(X-A_([0,w*.30])),W)
    v=lo[4:-3];taper(g,m(v),.011*np.sin(np.linspace(.25,np.pi-.15,len(v)))+.002)
    if d['wing'][0]>.05:   # Vexia: two upper lashes, three fine lower ones
        for a_,L in((.90,(.050,-.050)),(.78,(.030,-.052))):q=up[int(a_*(n-1))]-A_([0,w*.5]);taper(g,m(np.stack([q-A_(L)*.2,q+A_(L)*.5,q+A_(L)])),[.022,.014,.001])
        for a_ in(.50,.64,.78):q=lo[int(a_*(n-1))];taper(g,m(np.stack([q,q+A_([.012,.016]),q+A_([.022,.030])])),[.009,.007,.001])
    if k<.5:c=up[5:-3]-A_([0,.052+.020*(up[:,1].min()<-.04)]);taper(g,m(c),.008*np.sin(np.linspace(.2,np.pi-.2,len(c)))+.001,tuple(.55*x for x in hx(d['SH'])))   # lid fold
def brow(g,s,f,d):
    b=f['brow'].copy()
    if s>0:b[:,1]+=f['bd']*np.linspace(.6,1,7)
    i,m1,p,t,p2,m2,j=b*A_([s,1]);k=lambda a,b,u:tuple(a+(b-a)*u)
    fill(g,[tuple(i),(*k(i,m1,.5),*k(i,m1,.9),*tuple(m1)),(*k(m1,p,.5),*k(m1,p,.85),*tuple(p)),(*k(p,t,.35),*k(p,t,.8),*tuple(t)),(*k(t,p2,.4),*k(t,p2,.8),*tuple(p2)),(*k(p2,m2,.4),*k(p2,m2,.8),*tuple(m2)),(*k(m2,j,.5),*k(m2,j,.9),*tuple(j))],hx(d['BR']),.013 if d['lash']>.035 else .006)
def mouth(g,f,d):
    Lx,Ly,Rx,Ry,T,B,sq,te=f['mouth'];SH=hx(d['SH']);c=(Lx+Rx)/2;w=(Rx-Lx)/2;o=B-T;L,R=(Lx,Ly),(Rx,Ry);by=max(B,Ly,Ry)
    if o<.022:
        a=bez(A_(L),A_((Lx+w*.7,T)),A_((Rx-w*.7,T+(.012 if f['cr']>.5 else 0))),A_(R),30);h=13 if f['cr']<.5 else 30;taper(g,a[:h],.013*np.sin(np.linspace(.5,np.pi-.1,h))+.003)
        if h<30:taper(g,a[16:],.013*np.sin(np.linspace(.1,np.pi-.5,14))+.003)
        if f['cr']>.5:taper(g,A_([(Rx-.012,Ry-.022),(Rx+.012,Ry-.004),(Rx+.010,Ry+.022)]),[.002,.013,.002])
    else:
        e=.30-.26*sq;M=[L,(Lx+w*e*.6,T,Lx+w*(.34+e),T,c,T),(Rx-w*(.34+e),T,Rx-w*e*.6,T,*R),(Rx+w*.04*sq-w*e*.4,Ry+(B-Ry)*.80,Rx-w*(.18+e),B,c,B),(Lx+w*(.18+e),B,Lx-w*.04*sq+w*e*.4,Ly+(B-Ly)*.80,*L)]
        fill(g,M,hx('#5a1c28'));g.save();P_(g,M,1);g.clip()
        if te>.5:
            g.rectangle(-1,-1,2,3);g.set_source_rgb(1,1,1);g.fill();ym=(T+B)/2+.012
            for s in(-1,1):e_=Lx if s<0 else Rx;q=Ly if s<0 else Ry;yy=(ym+q)/2;taper(g,A_([(e_,yy),(e_-s*w*.25,yy+.004),(e_-s*w*.52,ym)]),[.012,.009,.001]);line(g,[(e_-s*w*.22,yy-.022),(e_-s*w*.20,yy+.024)],.006,(.45,.42,.50))
        else:
            g.save();g.translate(c,B+o*.10);g.scale(w*.66,o*.46);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*hx('#c96a72'));g.fill()
            tt=min(.052,o*.30);yl=lambda x:Ly+(Ry-Ly)*(x-Lx)/(2*w)
            P_(g,[(Lx,-1),(Rx,-1),(Rx,Ry+tt*.2),(Rx-w*.4,T+tt+.004,Lx+w*.4,T+tt+.004,Lx,Ly+tt*.2)],1);g.set_source_rgb(1,1,1);g.fill()
            if f['fg']>.3:
                for s in(-1,1):x=c+s*w*.60;y=T+tt*.55+abs(T-yl(x))*.2;P_(g,[(x-.024,y),(x+s*.004,y+.052*f['fg']+.012),(x+.024,y)],1);g.set_source_rgb(1,1,1);g.fill()
        g.restore();P_(g,M,1);g.set_source_rgb(*INK);g.set_line_width(.015);g.stroke()
    y=by+.052;fill(g,[(c-.070,y),(c-.04,y-.006,c+.04,y-.006,c+.070,y),(c+.045,y+.030,c-.045,y+.030,c-.070,y)],SH)
def base(g,w,d):   # hairline, fringe shadow, nose
    SH=hx(d['SH']);HA=hx(d['HA']);FA=hx(d['FA'])
    if w=='K':
        for q in([(-.16,-.62),(-.30,-.50,-.32,-.34,-.215,-.13),(-.205,-.30,-.12,-.40,-.06,-.62)],[(-.05,-.62),(-.17,-.46,-.19,-.32,-.125,-.20),(-.06,-.34,-.02,-.46,.03,-.62)],[(.16,-.62),(.33,-.52,.36,-.32,.262,-.155),(.24,-.33,.14,-.44,.06,-.62)]):fill(g,q,SH)
        for s in(-1,1):fill(g,[(s*.60,-.62),(s*.605,-.42),(s*.590,-.26),(s*.655,-.14),(s*.665,.06),(s*.80,.06),(s*.80,-.62)],FA,.012)
        fill(g,[(-.80,-1.1),(-.80,-.52),(-.60,-.50),(-.565,-.545),(-.50,-.572),(-.36,-.585),(-.22,-.570),(-.10,-.545),(.0,-.530),(.10,-.545),(.24,-.575),(.40,-.590),(.52,-.570),(.575,-.55),(.60,-.50),(.80,-.52),(.80,-1.1)],HA)
        fill(g,[(-.070,.150),(-.045,.25,-.045,.38,-.038,.500),(-.075,.480,-.150,.440,-.140,.375),(-.125,.30,-.085,.24,-.070,.150)],SH);taper(g,A_([(-.074,.120),(-.060,.22),(-.052,.32),(-.058,.40)]),[.001,.010,.010,.001],tuple(.62*x for x in SH))
        taper(g,A_([(-.105,.448),(-.070,.470),(-.036,.505)]),[.002,.013,.004]);taper(g,A_([(.022,.492),(.042,.480),(.064,.480)]),[.002,.010,.002])
    else:
        fill(g,[(-.64,-.72),(-.20,-.72),(-.33,-.46,-.46,-.20,-.52,.10),(-.56,.32,-.585,.48,-.600,.62),(-.64,.62)],SH)
        fill(g,[(.42,-.80),(.44,-.655),(.555,-.665),(.590,-.665),(.600,-.560),(.700,-.610),(.640,-.420),(.700,-.300),(.700,-.02),(.80,.05),(.80,-.80)],FA,.012)
        fill(g,[(-.80,-1.1),(-.80,-.60),(-.42,-.64),(-.20,-.66),(-.08,-.62),(.0,-.595),(.10,-.655),(.185,-.715),(.180,-.650),(.30,-.715),(.46,-.735),(.80,-.74),(.80,-1.1)],HA,.012)
        fill(g,[(-.055,.330),(-.042,.39,-.044,.45,-.040,.515),(-.07,.50,-.115,.48,-.105,.445),(-.090,.42,-.065,.385,-.055,.330)],SH);taper(g,A_([(-.085,.470),(-.062,.490),(-.038,.518)]),[.002,.010,.003]);taper(g,A_([(.020,.506),(.040,.494),(.060,.496)]),[.002,.009,.002])
def facetex(w='K',f=None,dmg=0):
    d=WHO[w];f=f or E[w]['focus'];s=C.ImageSurface(C.FORMAT_RGB24,CW,CH);g=C.Context(s);g.set_source_rgb(*hx(d['SK']));g.paint();g.translate(CW/2,CH/2);g.scale(U,U);g.set_line_cap(1);g.set_line_join(1);SH=hx(d['SH'])
    base(g,w,d);k=f['fu']
    if k>.05:   # frown: shadow between eye and nose, wrinkles only when really angry
        for q in(-1,1):
            if k>.3:fill(g,[(q*.075,.045),(q*.10,.10),(q*.205,.135),(q*.180,.075)],SH)
            taper(g,A_([(q*.050,-.035-.10*k),(q*.062,-.01-.03*k),(q*.052,.055)]),[.001,.010*k+.001,.002],tuple(.55*x for x in SH))
        if k>.75:
            fill(g,[(-.060,.095),(0,.080,0,.080,.060,.095),(.03,.135,-.03,.135,-.060,.095)],SH)
            for q in(-1,1):taper(g,A_([(q*.12,.165),(q*.20,.185),(q*.29,.180)]),[.001,.012,.001],SH)
    for q in(-1,1):eye(g,q,f,d)
    for q in(-1,1):brow(g,q,f,d)
    mouth(g,f,d)
    if dmg:   # soot: broken tapering smears on the cheekbone and jaw. No cuts
        def streak(x,y,a,L,w_,seed):
            R=np.random.RandomState(seed);g.save();g.translate(x,y);g.rotate(a);g.set_source_rgb(.17,.155,.17);n=9;u=np.linspace(-.5,.5,n);e=A_([.25,.8,1.,.75,.95,.6,.5,.28,.0]);mid=w_*.8*np.sin(u*5+seed);up=[(L*p,m-w_*q*R.uniform(.55,1.1)) for p,q,m in zip(u,e,mid)];dn=[(L*p,m+w_*q*R.uniform(.45,1.05)) for p,q,m in zip(u,e,mid)][::-1]
            g.move_to(*up[0]);[g.line_to(*p) for p in up[1:]+dn];g.close_path();g.fill();g.restore()
        streak(.40,.335,-.42,.25,.021,3);streak(-.36,.42,.40,.20,.017,23);streak(.26,.86,2.7,.15,.014,19)
    o=np.frombuffer(s.get_data(),np.uint8).reshape(CH,s.get_stride()//4,4)[:,:CW,2::-1];return np.ascontiguousarray(o)
_BL=np.zeros((CH,CW,3),np.uint8)
def atlas(fk=None,fv=None,dk=0,dv=0):return np.ascontiguousarray(np.hstack([facetex('K',fk,dk),_BL]))
def AT(k='focus',v=None,dk=0,dv=0):return atlas(E['K'].get(k,E['K']['focus']),None,dk,dv)
if __name__=='__main__':
    import cv2
    cv2.imwrite('still/faces.jpg',np.vstack([np.hstack([cv2.resize(facetex(w,E[w][k]),(360,525),interpolation=cv2.INTER_AREA) for k in ks]) for w,ks in(('K',('focus','smirk','laugh','angry','shock','talk','strain')),('V',('focus','smug','laugh','angry','shock','yell','strain')))])[:,:,::-1],[1,94]);print('faces ok')
