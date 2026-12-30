# Kova's (K) and Vane's (V) faces, traced from the user's expression sheet. x: -.72..72, y: -1.05 (top) .. 1.05, chin at 1.0, +x = own left.
# Every expression has the same parts, so any two can be mixed. bl: blink, lk/ly: gaze.
import cairocffi as C,numpy as np
CW,CH,U=720,1050,500
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
INK=hx('#0D0D12');A_=lambda q:np.array(q,float)
WHO=dict(K=dict(SK='#F6C39A',SH='#D08C62',IR=('#b86a1e','#7c4212','#2c180b'),PU='#120a06',BR='#8c1518',HA='#DC2626',FA='#9a1a20',lash=.036,wing=(.030,-.014)),
         V=dict(SK='#F6DDCB',SH='#C99E88',IR=('#b4d3ea','#7ea6c6','#2b3f55'),PU='#141a22',BR='#5d6d86',HA='#9fb0c8',FA='#7585a0',lash=.034,wing=(.046,-.018)))
# eye: outer corner, 2 upper-lid handles, inner corner, 2 lower-lid handles.  brow: 7 points round.  mouth: Lx,Ly,Rx,Ry,top,bottom,boxiness,clenched
def ex(eye,iris,brow,mouth,**k):
    d=dict(eye=A_(eye),iris=A_(iris),brow=A_(brow),mouth=A_(mouth),fu=0.,bd=0.,bl=0.,lk=0.,ly=0.,fg=0.,cr=0.,lz=0.);d.update(k);return d
bK=lambda i,m,p,t,h=.050:[(i[0],i[1]),(m[0],m[1]),(p[0],p[1]),(t[0],t[1]),(p[0]+.005,p[1]+h*.86),(m[0]+.02,m[1]+h),(i[0]+.035,i[1]+h*.62)]
E=dict(K=dict(
 focus=ex([(.545,-.012),(.46,-.036),(.31,-.014),(.19,.068),(.24,.158),(.46,.156)],(.345,.052,.074,.084),bK((.095,.030),(.28,-.050),(.45,-.128),(.590,-.150),.046),(-.17,.655,.17,.655,.634,.634,0,0),fu=.40),
 smirk=ex([(.540,-.002),(.45,-.026),(.30,-.006),(.19,.070),(.24,.144),(.44,.146)],(.345,.050,.072,.082),bK((.100,.012),(.29,-.060),(.46,-.138),(.590,-.150),.044),(-.150,.690,.215,.612,.672,.676,0,0),fu=.12,bd=-.050,cr=1.),
 grin=ex([(.530,-.002),(.42,-.012),(.28,.010),(.175,.086),(.23,.150),(.44,.150)],(.325,.058,.068,.078),bK((.070,.044),(.26,-.034),(.44,-.124),(.575,-.140),.050),(-.225,.610,.250,.578,.612,.762,.45,1),fu=.6,cr=.4),
 laugh=ex([(.520,.016),(.43,-.056),(.28,-.050),(.18,.058),(.24,.134),(.43,.138)],(.340,.042,.070,.080),bK((.110,-.110),(.25,-.160),(.41,-.190),(.560,-.130),.040),(-.235,.570,.260,.545,.590,.800,.25,0),cr=.6),
 angry=ex([(.525,-.006),(.42,-.008),(.28,.022),(.160,.102),(.21,.166),(.45,.162)],(.308,.062,.066,.076),bK((.050,.066),(.24,-.018),(.42,-.118),(.555,-.140),.052),(-.215,.660,.215,.660,.602,.738,1,1),fu=1.),
 shock=ex([(.495,.024),(.43,-.098),(.21,-.104),(.155,.050),(.190,.182),(.420,.190)],(.300,.050,.050,.056),bK((.115,-.165),(.23,-.222),(.38,-.236),(.530,-.160),.036),(-.140,.668,.145,.668,.585,.712,.6,0)),
 talk=ex([(.540,-.004),(.45,-.030),(.30,-.012),(.19,.072),(.24,.152),(.45,.152)],(.345,.050,.073,.083),bK((.100,.008),(.29,-.060),(.46,-.134),(.590,-.148),.044),(-.145,.645,.155,.632,.615,.718,.4,0),fu=.25),
 yell=ex([(.525,-.004),(.42,-.014),(.28,.018),(.160,.100),(.21,.166),(.45,.162)],(.312,.060,.066,.076),bK((.050,.064),(.24,-.022),(.42,-.122),(.555,-.140),.052),(-.205,.612,.210,.606,.580,.802,.45,0),fu=1.),
 calm=ex([(.545,.018),(.46,.036),(.31,.046),(.19,.082),(.24,.154),(.46,.152)],(.345,.066,.072,.082),bK((.105,-.010),(.29,-.050),(.45,-.086),(.590,-.082),.040),(-.125,.662,.130,.656,.650,.654,0,0),fu=.0),
 cold=ex([(.545,.010),(.46,.022),(.31,.036),(.19,.080),(.24,.156),(.46,.154)],(.345,.062,.070,.080),bK((.100,.012),(.29,-.036),(.45,-.088),(.590,-.096),.043),(-.130,.664,.135,.658,.652,.655,0,0),fu=.12),
 sigh=ex([(.545,.050),(.46,.084),(.31,.090),(.19,.104),(.24,.154),(.46,.152)],(.345,.078,.072,.082),bK((.110,-.020),(.29,-.056),(.45,-.084),(.590,-.070),.040),(-.105,.660,.110,.656,.636,.682,.35,0),fu=.0,bl=.55),
 strain=ex([(.530,.014),(.43,.012),(.29,.030),(.170,.096),(.23,.146),(.45,.142)],(.325,.062,.066,.075),bK((.060,.056),(.26,-.026),(.44,-.116),(.570,-.136),.050),(-.200,.668,.215,.655,.608,.738,1,1),fu=.9)),
 V=dict(
 focus=ex([(.585,-.010),(.49,-.052),(.33,-.022),(.200,.080),(.26,.176),(.50,.184)],(.362,.052,.090,.098),bK((.105,.030),(.28,-.040),(.45,-.122),(.605,-.165),.030),(-.145,.690,.145,.690,.674,.674,0,0),fu=.30),
 smirk=ex([(.575,.004),(.48,-.020),(.32,.004),(.200,.082),(.26,.154),(.49,.158)],(.358,.052,.084,.090),bK((.115,-.004),(.28,-.066),(.45,-.146),(.600,-.170),.028),(-.150,.705,.190,.632,.686,.690,0,0),fu=.10,bd=-.045,cr=1.),
 laugh=ex([(.560,.004),(.46,-.066),(.30,-.056),(.190,.064),(.25,.146),(.47,.154)],(.350,.044,.084,.092),bK((.120,-.070),(.27,-.124),(.43,-.182),(.580,-.180),.027),(-.215,.590,.235,.556,.608,.812,.30,0),cr=.6),
 angry=ex([(.565,-.004),(.46,-.024),(.30,.012),(.165,.100),(.22,.176),(.48,.184)],(.322,.064,.082,.090),bK((.062,.066),(.25,-.010),(.42,-.112),(.575,-.160),.034),(-.200,.668,.205,.668,.612,.742,1,1),fu=1.),
 shock=ex([(.520,.018),(.44,-.112),(.21,-.114),(.160,.052),(.195,.190),(.430,.198)],(.302,.054,.056,.062),bK((.145,-.180),(.25,-.236),(.38,-.244),(.525,-.180),.024),(-.130,.676,.135,.676,.590,.718,.6,0)),
 yell=ex([(.565,-.002),(.46,-.030),(.30,.004),(.170,.096),(.225,.176),(.48,.184)],(.328,.062,.082,.090),bK((.068,.052),(.25,-.022),(.42,-.122),(.580,-.165),.032),(-.185,.628,.195,.616,.594,.820,.45,0),fu=.95),
 talk=ex([(.575,-.004),(.48,-.044),(.32,-.014),(.195,.084),(.26,.166),(.49,.172)],(.360,.050,.088,.096),bK((.108,.010),(.28,-.052),(.45,-.134),(.605,-.166),.029),(-.130,.662,.145,.646,.632,.735,.4,0),fu=.2),
 dread=ex([(.525,.016),(.44,-.104),(.21,-.108),(.160,.054),(.195,.188),(.430,.196)],(.300,.054,.050,.055),bK((.140,-.205),(.25,-.226),(.38,-.214),(.525,-.130),.024),(-.110,.700,.115,.700,.658,.722,.9,1)),
 strain=ex([(.565,.014),(.46,.008),(.30,.026),(.175,.096),(.23,.154),(.48,.158)],(.338,.062,.080,.088),bK((.074,.052),(.26,-.018),(.43,-.114),(.580,-.158),.032),(-.180,.676,.190,.666,.622,.740,1,1),fu=.85),
 out=ex([(.565,.014),(.46,.008),(.30,.026),(.175,.096),(.23,.154),(.48,.158)],(.338,.062,.080,.088),bK((.110,-.060),(.27,-.110),(.43,-.120),(.575,-.060),.026),(-.110,.690,.115,.700,.664,.735,.4,0),bl=1.)))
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
        if f['lz']>.005:   # a closed, lime-taped fist mirrored in his iris, coming up from below
            disc(cx,cy,rx,ry);g.clip();q=(rx*.05,ry*(.30+1.0*(1-f['lz'])));fx_,fy_=cx+q[0],cy+q[1];X=lambda x,y:(fx_+x*rx*1.35,fy_+y*ry*1.25)
            def pg(L,c_):g.move_to(*X(*L[0]));[g.line_to(*X(*v)) for v in L[1:]];g.close_path();g.set_source_rgb(*c_);g.fill()
            pg([(-.40,1.),(-.47,-.05),(-.44,-.36),(-.24,-.46),(.02,-.48),(.26,-.44),(.44,-.32),(.46,-.02),(.38,1.)],INK);pg([(-.33,1.),(-.40,-.04),(-.37,-.30),(-.22,-.39),(.02,-.41),(.24,-.37),(.37,-.27),(.39,-.02),(.31,1.)],hx('#F9C595'))
            pg([(-.34,1.),(-.36,.20),(.36,.20),(.32,1.)],hx('#84CC16'));pg([(-.40,-.04),(.10,-.02),(.16,.09),(-.36,.12)],hx('#e0a372'))
            for x_ in(-.19,.01,.20):line(g,[X(x_,-.40),X(x_+.01,-.06)],.009,INK)
            line(g,[X(-.36,.20),X(.36,.20)],.010,INK);line(g,[X(-.36,.13),X(.15,.09),X(.10,-.02)],.007,INK)
        g.restore()
    # upper lash: thin at the nose, heavy at the outer corner, one clean point
    n=len(up);u=np.linspace(0,1,n);w=d['lash'];tip=O+A_(d['wing']);X=np.vstack([up,(O+tip)/2,tip]);W=np.concatenate([w*(.30+.95*u),[w*.80,.002]]);taper(g,m(X-A_([0,w*.30])),W)
    v=lo[4:-3];taper(g,m(v),.011*np.sin(np.linspace(.25,np.pi-.15,len(v)))+.002)
    if 0:   # Zara: two upper lashes, three fine lower ones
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
        for a_,b_,c_ in((-.70,-.54,(-.62,.30)),(-.60,-.36,(-.46,-.10)),(-.26,.04,(-.045,.03)),(-.02,.30,(.185,.18)),(.34,.56,(.50,.05)),(.52,.72,(.625,.28))):fill(g,[(a_,-.62),(a_+.02,-.40,c_[0]-.06,c_[1]-.18,*c_),(c_[0]+.05,c_[1]-.20,b_-.02,-.44,b_,-.62)],SH)
        for s in(-1,1):fill(g,[(s*.60,-.62),(s*.61,-.42),(s*.600,-.20),(s*.625,.10),(s*.665,.34),(s*.80,.34),(s*.80,-.62)],FA,.010)
        fill(g,[(-.80,-1.1),(-.80,-.46),(-.40,-.50),(-.24,-.56),(0,-.52),(.24,-.52),(.34,-.58),(.50,-.50),(.80,-.46),(.80,-1.1)],HA)
        fill(g,[(-.058,.300),(-.036,.36,-.030,.42,-.026,.492),(-.05,.475,-.090,.455,-.082,.425),(-.074,.38,-.064,.34,-.058,.300)],SH);taper(g,A_([(-.088,.436),(-.060,.462),(-.030,.496)]),[.002,.013,.003]);taper(g,A_([(.034,.476),(.050,.468),(.064,.472)]),[.002,.009,.002])
    else:
        fill(g,[(-.70,-.80),(.26,-.86),(.22,-.50,.08,-.10,-.09,.17),(-.10,.02,-.09,-.08,-.06,-.18),(-.16,-.06,-.24,.0,-.33,.02),(-.26,-.10,-.22,-.18,-.18,-.24),(-.34,-.12,-.46,-.02,-.56,.02),(-.60,.30,-.58,.60,-.50,.86),(-.70,.60)],SH)
        fill(g,[(.24,-.86),(.34,-.50,.48,-.20,.58,.08),(.60,.36,.56,.60,.47,.88),(.72,.60),(.72,-.80)],SH)
        fill(g,[(-.80,-1.1),(-.80,-.52),(-.52,-.50),(-.10,-.60),(.18,-.78),(.27,-.90),(.36,-.76),(.52,-.50),(.80,-.46),(.80,-1.1)],HA)
        fill(g,[(-.046,.330),(-.026,.39,-.024,.44,-.020,.508),(-.045,.495,-.080,.472,-.074,.445),(-.066,.41,-.052,.375,-.046,.330)],SH);taper(g,A_([(-.078,.458),(-.052,.482),(-.026,.510)]),[.002,.011,.003]);taper(g,A_([(.030,.494),(.044,.488),(.056,.490)]),[.002,.008,.002])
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
            R=np.random.RandomState(seed);g.save();g.translate(x,y);g.rotate(a);g.set_source_rgb(*(.66*x for x in hx(d['SK'])));n=9;u=np.linspace(-.5,.5,n);e=A_([.25,.8,1.,.75,.95,.6,.5,.28,.0]);mid=w_*.8*np.sin(u*5+seed);up=[(L*p,m-w_*q*R.uniform(.55,1.1)) for p,q,m in zip(u,e,mid)];dn=[(L*p,m+w_*q*R.uniform(.45,1.05)) for p,q,m in zip(u,e,mid)][::-1]
            g.move_to(*up[0]);[g.line_to(*p) for p in up[1:]+dn];g.close_path();g.fill();g.restore()
        streak(.40,.335,-.42,.17,.013,3);streak(-.36,.42,.40,.13,.011,23)
    o=np.frombuffer(s.get_data(),np.uint8).reshape(CH,s.get_stride()//4,4)[:,:CW,2::-1];return np.ascontiguousarray(o)
_BL=np.zeros((CH,CW,3),np.uint8)
def atlas(fk=None,fv=None,dk=0,dv=0):return np.ascontiguousarray(np.hstack([facetex('K',fk,dk),facetex('V',fv,dv)]))
def AT(k='focus',v=None,dk=0,dv=0):return atlas(E['K'].get(k,E['K']['focus']),E['V'].get(v or k,E['V']['focus']),dk,dv)
if __name__=='__main__':
    import cv2
    cv2.imwrite('still/faces.jpg',np.vstack([np.hstack([cv2.resize(facetex(w,E[w][k]),(360,525),interpolation=cv2.INTER_AREA) for k in ks]) for w,ks in(('K',('focus','smirk','laugh','angry','shock','talk','grin')),('V',('focus','smirk','laugh','angry','shock','talk','dread')))])[:,:,::-1],[1,94]);print('faces ok')
