# expression sheets drawn to match Gemini's face sheet. 3 x 4 cells; units: head half-height = 1, y down, x to the viewer's right
import cairocffi as C,math
CW,CH,U=720,1050,500.;pi=math.pi;INK=(.05,.05,.07)
def hx(h):return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
SK=hx('#F6DFC8');SH=hx('#D9B699')
def path(g,P,close=False):
    g.move_to(*P[0])
    for p in P[1:]:g.line_to(*p) if len(p)==2 else g.curve_to(*p)
    if close:g.close_path()
def fill(g,P,c,ink=0):
    path(g,P,True);g.set_source_rgb(*c)
    if ink:g.fill_preserve();g.set_source_rgb(*INK);g.set_line_width(ink);g.stroke()
    else:g.fill()
def line(g,P,w,c=INK):path(g,P);g.set_source_rgb(*c);g.set_line_width(w);g.stroke()
def sx(P,s):return [tuple(v*s if i%2==0 else v for i,v in enumerate(p)) for p in P]
def eye(g,s,h,ir,slant=0.,look=0.,blank=0,r=.078):   # h: openness .05 .. .17
    i_=(.180,.075+slant*.55);o_=(.520,.010-slant*.35);t1=(.235,.040-h*.95+slant*.6);t2=(.420,-.005-h*1.10-slant*.2);b1=(.450,.055+h*.45);b2=(.265,.085+h*.42)
    Pm=sx([i_,(*t1,*t2,*o_),(*b1,*b2,*i_)],s);path(g,Pm,True);g.set_source_rgb(1,1,1);g.fill();g.save();path(g,Pm,True);g.clip()
    cx=s*.345+look;cy=.030-min(h,.1)*.10
    if not blank:
        g.save();g.translate(cx,cy);g.scale(r,r*1.18);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*ir[0]);g.fill();g.save();g.translate(cx,cy);g.scale(r,r*1.18);g.arc(0,0,1,0,7);g.restore();g.clip()
        g.save();g.translate(cx,cy+r*.75);g.scale(r*.95,r*.95);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*ir[1]);g.fill();g.rectangle(cx-.2,cy-.2,.4,.2-r*.45);g.set_source_rgb(*ir[2]);g.fill()
        g.save();g.translate(cx,cy);g.scale(r,r*1.18);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*ir[2]);g.set_line_width(.026);g.stroke();g.arc(cx,cy,r*.40,0,7);g.set_source_rgb(*ir[3]);g.fill();g.arc(cx+r*.36,cy-r*.36,r*.26,0,7);g.set_source_rgb(1,1,1);g.fill()
    else:
        g.arc(cx,cy,r*1.0,0,7);g.set_source_rgb(*ir[1]);g.set_line_width(.022);g.stroke()
        for k,(dx,dy,q) in enumerate(((-.02,.0,.045),(.05,-.04,.026),(.03,.05,.02))):
            for a in range(4):
                an=a*pi/2;g.move_to(cx+dx+q*math.cos(an),cy+dy+q*math.sin(an));g.line_to(cx+dx+q*.25*math.cos(an+pi/4),cy+dy+q*.25*math.sin(an+pi/4));g.line_to(cx+dx+q*math.cos(an+pi/2),cy+dy+q*math.sin(an+pi/2))
            g.set_source_rgb(*ir[0]);g.fill()
    g.restore()
    if h<.13:g.save();path(g,Pm,True);g.clip();path(g,sx([i_,(*t1,*t2,*o_)],s));g.set_source_rgba(.45,.44,.62,.55);g.set_line_width(.055);g.stroke();g.restore()
    # heavy upper lash with a wing, fine lower line
    w=.034;P=sx([(i_[0]-.012,i_[1]+.004),(t1[0],t1[1]-.004,t2[0],t2[1]-.010,o_[0]+.045,o_[1]-.030),(o_[0]+.020,o_[1]+.004),(o_[0],o_[1]+.012),(t2[0]-.01,t2[1]+w*1.55,t1[0]+.01,t1[1]+w*1.05,i_[0]-.012,i_[1]+.004)],s);fill(g,P,INK);line(g,P[:2],.012)
    line(g,sx([(o_[0]+.005,o_[1]+.012),(o_[0]-.015,o_[1]+.045+h*.12,b1[0],b1[1]+.004,b1[0]-.06,b1[1]+.016)],s),.013);line(g,sx([(b1[0]-.10,b1[1]+.018),(b2[0]+.02,b2[1]+.004)],s),.009,(.35,.32,.40));line(g,sx([(t1[0]+.01,t1[1]-.034),(t2[0]-.04,t2[1]-.040,t2[0]+.03,t2[1]-.030,o_[0]+.0,o_[1]-.062)],s),.008,(.50,.46,.55))
def shut(g,s,up=1):   # laughing arc (up) or a calm blink
    P=[(.185,.060),(.25,-.055,.44,-.065,.530,.045)] if up else [(.185,.035),(.27,.095,.44,.095,.530,.015)];line(g,sx(P,s),.032)
    if up:line(g,sx([(.50,.03),(.555,.02)],s),.016)
def brow(g,s,c,y=0.,a=0.,arch=0.,k=1.):   # a>0: angry
    P=[(.115,-.095+y+a*.30),(.24,-.175+y+a*.10-arch,.36,-.225+y-a*.20-arch,.455,-.225+y-a*.24-arch*.5),(.52,-.205+y-a*.22,.57,-.150+y-a*.16,.590,-.105+y-a*.10),(.50,-.170+y-a*.19,.38,-.168+y-a*.17-arch*.6,.130,-.050+y+a*.32)];fill(g,sx(P,s),c,.016)
def nose(g,v=0):
    fill(g,[(-.012,.03),(.010,.36),(-.006,.425),(-.10,.420),(-.045,.33),(-.040,.15)],SH);line(g,[(-.052,.440),(-.02,.470),(.030,.478),(.062,.446)],.015);line(g,[(-.110,.408),(-.095,.436)],.009,(.45,.40,.48))
def lip(g,x=.0,y=.69,w=.085):line(g,[(x-w,y),(x-w*.4,y+.026,x+w*.4,y+.026,x+w,y-.002)],.020,hx('#cfa48a'))
def mouth(g,k,W=1.):
    if k=='smirk':line(g,[(-.165,.612),(-.04,.640,.16,.622,.285,.540)],.021);line(g,[(.268,.518),(.300,.532),(.300,.552)],.015);lip(g,.03,.700)
    elif k=='flat':line(g,[(-.115,.612),(-.04,.596,.05,.596,.120,.612)],.019);lip(g,.0,.690,.06)
    elif k=='frown':line(g,[(-.125,.628),(-.04,.588,.05,.588,.130,.628)],.021);lip(g,.0,.70,.06)
    elif k in('laugh','roar'):
        w=.300*W;t=.500;b=.80 if k=='roar' else .775;Q=[(-w,t),(-w*.4,t+.045,w*.4,t+.045,w,t),(w*.98,t+.16,w*.60,b,0,b),(-w*.60,b,-w*.98,t+.16,-w,t)];fill(g,Q,hx('#4a1a22'));g.save();path(g,Q,True);g.clip();g.save();g.translate(0,b+.01);g.scale(w*.62,.125);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*hx('#c26a68'));g.fill();fill(g,[(-w,t-.05),(w,t-.05),(w,t+.052),(w*.4,t+.105,-w*.4,t+.105,-w,t+.052)],(1,1,1),.010)
        if k=='roar':
            for s in(-1,1):fill(g,sx([(w*.50,t+.05),(w*.60,t+.17),(w*.72,t+.05)],s),(1,1,1),.009)
            fill(g,[(-w*.55,b+.03),(-w*.5,b-.045),(-w*.2,b-.028,w*.2,b-.028,w*.5,b-.045),(w*.55,b+.03)],(1,1,1),.009)
        g.restore();path(g,Q,True);g.set_source_rgb(*INK);g.set_line_width(.022);g.stroke()
        for s in(-1,1):line(g,sx([(w+.012,t-.035),(w+.045,t+.0,w+.035,t+.04,w+.012,t+.07)],s),.011)
        lip(g,0,b+.055,.06)
    elif k in('grit','grin'):
        w=.215 if k=='grit' else .260;Q=[(-w,.565),(-w*.5,.530,w*.5,.530,w,.565),(w*1.10,.60,w*1.06,.68,w*.86,.700),(w*.4,.690,-w*.4,.690,-w*.86,.700),(-w*1.06,.68,-w*1.10,.60,-w,.565)] if k=='grit' else [(-w*.86,.578),(-w*.3,.600,w*.45,.580,w*1.05,.500),(w*1.02,.62,w*.55,.708,0,.712),(-w*.50,.708,-w*.80,.66,-w*.86,.578)];fill(g,Q,(1,1,1));g.save();path(g,Q,True);g.clip();line(g,[(-w*1.1,.622 if k=='grit' else .640),(w*.2,.618 if k=='grit' else .655),(w*1.2,.622 if k=='grit' else .570)],.012)
        for x in(-.6,-.25,.1,.45,.8):line(g,[(x*w,.52),(x*w*.97,.72)],.007,(.45,.42,.50))
        g.restore();path(g,Q,True);g.set_source_rgb(*INK);g.set_line_width(.021);g.stroke();lip(g,0,.755,.06)
    elif k=='shock':
        Q=[(-.120,.535),(-.05,.505,.05,.505,.120,.535),(.175,.66,.165,.705,.150,.715),(.08,.722,-.08,.722,-.150,.715),(-.165,.705,-.175,.66,-.120,.535)];fill(g,Q,hx('#4a1a22'));g.save();path(g,Q,True);g.clip();fill(g,[(-.2,.48),(.2,.48),(.2,.560),(-.2,.560)],(1,1,1),.008);g.save();g.translate(0,.735);g.scale(.12,.065);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*hx('#c26a68'));g.fill();g.restore();path(g,Q,True);g.set_source_rgb(*INK);g.set_line_width(.021);g.stroke();lip(g,0,.775,.05)
    elif k in('talk','talko'):
        w=.150 if k=='talk' else .092;b=.695 if k=='talk' else .690;Q=[(-w,.560),(-w*.4,.548,w*.5,.545,w*1.25,.520),(w*1.2,.62,w*.7,b,w*.1,b),(-w*.55,b,-w*.85,.63,-w,.560)];fill(g,Q,hx('#4a1a22'));g.save();path(g,Q,True);g.clip();fill(g,[(-.3,.5),(.3,.45),(.3,.565),(-.3,.590)],(1,1,1),.008);g.save();g.translate(.01,b+.015);g.scale(w*.7,.06);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*hx('#c26a68'));g.fill();g.restore();path(g,Q,True);g.set_source_rgb(*INK);g.set_line_width(.021);g.stroke();lip(g,.01,.750,.05)
GI=(hx('#12a86c'),hx('#5ff0a8'),hx('#0a5238'),hx('#062a1e'));TI=(hx('#2cc0cc'),hx('#a4f6ee'),hx('#17606e'),hx('#0b3440'))
RB=hx('#1a1e25');KB=hx('#9a7440')
# name: (eye L, eye R, brow (y,a,arch) L,R, mouth). viewer's left first
def face(g,ir,bc,e,b,m,extra=None,W=1.,who='renji',blank=0):
    g.set_source_rgb(*SK);g.paint()
    fill(g,[(-.75,-1.2),(.75,-1.2),(.75,-.40),(.45,-.36,.25,-.52,.08,-.46),(-.06,-.40,-.22,-.34,-.40,-.16),(-.54,.00,-.60,.22,-.62,.46),(-.75,.5)],SH)
    fill(g,[(.75,.10),(.60,.10),(.575,.38,.50,.62,.28,.90),(.75,.90)],SH);fill(g,[(-.32,.86),(-.12,.955,.12,.955,.32,.86),(.4,1.1),(-.4,1.1)],SH)
    if who=='kazen':fill(g,[(.500,.500),(.400,.330),(.345,.215),(.365,.345),(.440,.450)],hx('#b8765a'),.008)
    nose(g)
    for s,q in((-1,e[0]),(1,e[1])):
        if q[0]=='arc':shut(g,s,1)
        elif q[0]=='shut':shut(g,s,0)
        else:eye(g,s,q[0],ir,q[1],q[2] if len(q)>2 else 0,blank,q[3] if len(q)>3 else .078)
    for s,q in((-1,b[0]),(1,b[1])):brow(g,s,bc,*q)
    mouth(g,m,W)
    if who=='renji':
        g.save();g.translate(.405,.325);g.rotate(.52);g.rectangle(-.115,-.058,.23,.116);g.set_source_rgb(1,1,1);g.fill_preserve();g.set_source_rgb(*INK);g.set_line_width(.014);g.stroke()
        for x in(-.055,.055):line(g,[(x,-.055),(x,.055)],.006,(.72,.72,.78))
        g.restore()
    if extra:extra(g)
def furrow(g):
    for s in(-1,1):line(g,sx([(.045,-.02),(.075,-.09),(.06,-.17)],s),.012,(.40,.35,.42));line(g,sx([(.20,.135),(.33,.165),(.42,.140)],s),.010,(.55,.50,.60))
    line(g,[(-.05,.06),(.05,.06)],.010,(.5,.45,.55))
def sweat(g):
    P=[(.50,-.33),(.565,-.20,.555,-.14,.50,-.14),(.445,-.14,.44,-.20,.50,-.33)];fill(g,P,hx('#aee6f5'),.013)
def yawn(g):
    Q=[(-.105,.52),(-.05,.47,.05,.47,.105,.52),(.150,.62,.140,.74,.09,.765),(.04,.780,-.04,.780,-.09,.765),(-.140,.74,-.150,.62,-.105,.52)];fill(g,Q,hx('#4a1a22'),.020);g.save();path(g,Q,True);g.clip();g.save();g.translate(0,.78);g.scale(.10,.10);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*hx('#c26a68'));g.fill();g.restore()
# 0 smirk 1 laugh 2 angry 3 shocked 4 talk 5 talk small 6 focused 7 eyes shut smile 8 grin 9 grit laugh 10 eyes shut (yawn for kazen) 11 worried + sweat
def S_(ey,br,ka):
    return [(((.075,.04),(.072,.04)),((.02,.16,0),(-.02,.08,.03)),'smirk',None),(((.125,.0),(.125,.0)) if not ka else ((.105,.05),(.105,.05)),((-.07,-.06,.02),(-.07,-.06,.02)) if not ka else ((.0,.16,0),(-.03,.10,.02)),'laugh',None),(((.078,.09),(.078,.09)),((.055,.34,0),(.055,.34,0)),'grit',furrow),(((.170,-.03,0,.060),(.170,-.03,0,.060)),((-.10,-.14,.03),(-.10,-.14,.03)),'shock',None),
 (((.090,.05),(.086,.05)),((.0,.16,0),(-.03,.06,.03)),'talk',None),(((.090,.05),(.086,.05)),((.0,.16,0),(-.03,.06,.03)),'talko',None),(((.076,.07),(.076,.07)),((.04,.26,0),(.04,.26,0)),'flat',None),((('shut',),('shut',)),((.0,.05,0),(-.02,.0,.02)),'smirk',None),
 (((.095,.06),(.092,.06)),((.02,.20,0),(-.02,.12,.03)),'grin',None),(((.088,.08),(.088,.08)),((.04,.30,0),(.04,.30,0)),'laugh',furrow),((('shut',),('shut',)),((-.05,-.06,.01),(-.05,-.06,.01)),'flat' if not ka else None,None if not ka else yawn),(((.150,-.02,0,.056),(.150,-.02,0,.056)),((-.07,-.06,.02),(-.07,-.06,.02)),'flat',sweat)]
def dirt(g):
    import random as R_
    q=R_.Random(4)
    for x,y,w,h,a in((-.42,.30,.13,.045,.5),(-.36,.36,.10,.03,.4),(.30,.66,.11,.035,-.3),(.12,-.22,.12,.035,.2),(-.10,.80,.09,.03,.1)):
        g.save();g.translate(x,y);g.rotate(a);g.scale(w,h);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*hx('#c79f74'));g.fill()
    for x,y in((-.30,.46),(.44,-.16)):
        line(g,[(x-.05,y-.03),(x+.05,y+.03)],.010,hx('#a87a55'));line(g,[(x-.04,y+.01),(x+.03,y+.05)],.008,hx('#a87a55'))
    for s_ in(-1,1):line(g,sx([(.22,.155),(.34,.185,.44,.165,.50,.130)],s_),.010,hx('#b08a78'))
LID=((.036,-.10,-.025),(.040,-.08,-.025))
LB=((.055,.10,0),(-.105,-.02,.035))

SC_=hx('#b8745c')
def scar(g):   # thin pale scar across the bridge of the nose
    line(g,[(-.235,.255),(-.12,.205,.02,.215,.105,.215),(.17,.215,.215,.235,.245,.262)],.017,SC_);line(g,[(-.12,.300),(-.04,.262,.05,.245,.14,.205)],.010,SC_)
    for x,y in((-.10,.190),(.12,.185)):line(g,[(x,y),(x+.012,y+.052)],.009,SC_)
def wet(g):   # rain on the cheeks
    for x,y,l in((-.47,.40,.10),(.43,.52,.08),(.50,.20,.06)):line(g,[(x,y),(x+.01,y+l)],.012,(.86,.95,1.));line(g,[(x+.008,y),(x+.018,y+l)],.005,(.55,.70,.85))
def fur2(g):furrow(g)
CI=(hx('#38A5F0'),hx('#a5e4ff'),hx('#125a9c'),hx('#0a2444'));CO=(hx('#ff9a2e'),hx('#ffe9a0'),hx('#b8500c'),hx('#401a08'));RI=(hx('#F43F5E'),hx('#ffb0a8'),hx('#9F1239'),hx('#3a0614'))
NB=hx('#1b2746');WB=hx('#b4bccb')
def KA(sm_=0):   # 0 smirk 1 laugh 2 angry 3 shocked 4 talk 5 talk small 6 focused 7 roar 8 fierce grin 9 blink 10 smirk talk 11 glare
    return [(((.082,.06),(.078,.06)),((.03,.22,0),(-.005,.14,.03)),'smirk',None),((('arc',),('arc',)),((-.03,.04,.02),(-.03,.04,.02)),'laugh',None),(((.080,.10),(.080,.10)),((.055,.36,0),(.055,.36,0)),'grit',furrow),(((.172,-.03,0,.056),(.172,-.03,0,.056)),((-.10,-.12,.03),(-.10,-.12,.03)),'shock',None),
     (((.092,.07),(.090,.07)),((.02,.24,0),(.0,.18,.02)),'talk',None),(((.092,.07),(.090,.07)),((.02,.24,0),(.0,.18,.02)),'talko',None),(((.082,.08),(.082,.08)),((.045,.30,0),(.045,.30,0)),'flat',None),(((.100,.10),(.100,.10)),((.050,.36,0),(.050,.36,0)),'laugh',furrow),
     (((.088,.09),(.086,.09)),((.040,.32,0),(.020,.26,.02)),'grin',None),((('shut',),('shut',)),((.0,.14,0),(.0,.14,0)),'flat',None),(((.076,.05),(.072,.05)),((.02,.18,0),(-.03,.10,.03)),'talko',None),(((.066,.10),(.066,.10)),((.060,.34,0),(.060,.34,0)),'flat',furrow)]
L1=((.050,-.02,-.012),(.054,-.01,-.012));L2=((.050,.16,0),(-.045,.05,.035))
def SA():   # 0 half-lidded smirk 1 cruel laugh 2 angry 3 shocked 4 talk (half-lidded) 5 talk small 6 focused 7 wide shocked 8 smirk wider 9 gritted 10 dazed 11 stunned + dust
    return [(L1,L2,'smirk',None),(((.070,.02),(.074,.02)),((-.03,.02,.03),(-.06,.0,.04)),'laugh',None),(((.080,.10),(.080,.10)),((.055,.36,0),(.055,.36,0)),'grit',furrow),(((.172,-.03,0,.052),(.172,-.03,0,.052)),((-.09,-.10,.03),(-.09,-.10,.03)),'grit',None),
     (L1,L2,'talk',None),(L1,L2,'talko',None),(((.070,.07),(.070,.07)),((.04,.26,0),(.04,.26,0)),'flat',None),(((.182,-.04,0,.044),(.182,-.04,0,.044)),((-.12,-.16,.03),(-.12,-.16,.03)),'shock',sweat),
     (((.066,.03),(.070,.03)),((.02,.18,0),(-.05,.06,.04)),'grin',None),(((.100,.04,0,.060),(.100,.04,0,.060)),((-.0,.20,0),(-.0,.20,0)),'grit',furrow),(((.052,-.05,.04,.050),(.095,-.05,-.03,.050)),((-.04,-.16,0),(-.08,-.16,.01)),'shock',dirt),(((.165,-.03,0,.046),(.165,-.03,0,.046)),((-.10,-.16,.02),(-.10,-.16,.02)),'shock',dirt)]

SJ,SJ2=hx('#F4CBA2'),hx('#CE9468');SU,SU2=hx('#FCEEE3'),hx('#D9B8AE')
AI=(hx('#F59E0B'),hx('#ffe08a'),hx('#a04f06'),hx('#2a1204'));CRI=(hx('#E11D48'),hx('#ff9aa8'),hx('#8a0f30'),hx('#2a0410'))
def bandage(g):   # strip across the bridge of the nose
    P=[(-.165,.165),(-.05,.115,.06,.115,.165,.165),(.205,.180,.205,.250,.165,.262),(.06,.215,-.05,.215,-.165,.262),(-.205,.250,-.205,.180,-.165,.165)];fill(g,P,hx('#F3F4F6'),.015)
    for x in(-.105,.105):line(g,[(x,.150),(x*1.03,.232)],.008,hx('#b9bdc6'))
    for x,y in((-.145,.195),(-.145,.225),(.145,.195),(.145,.225)):g.arc(x,y,.006,0,7);g.set_source_rgb(*hx('#a3a8b3'));g.fill()
def JA():   # 0 smirk 1 laugh 2 angry 3 shocked 4 talk 5 talk small 6 focused 7 roar 8 fierce grin 9 worn out 10 cocky talk 11 cocky talk small
    return [(((.080,.06),(.074,.06)),((.030,.22,0),(-.010,.14,.03)),'smirk',None),(((.092,.06),(.092,.06)),((.015,.22,0),(-.02,.14,.03)),'laugh',None),(((.080,.10),(.080,.10)),((.055,.36,0),(.055,.36,0)),'grit',furrow),(((.172,-.03,0,.056),(.172,-.03,0,.056)),((-.10,-.12,.03),(-.10,-.12,.03)),'shock',None),
     (((.094,.08),(.092,.08)),((.02,.26,0),(.0,.20,.02)),'talk',None),(((.094,.08),(.092,.08)),((.02,.26,0),(.0,.20,.02)),'talko',None),(((.080,.09),(.080,.09)),((.045,.32,0),(.045,.32,0)),'flat',None),(((.100,.10),(.100,.10)),((.050,.36,0),(.050,.36,0)),'laugh',furrow),
     (((.088,.09),(.086,.09)),((.040,.32,0),(.020,.26,.02)),'grin',None),(((.062,.02),(.062,.02)),((-.0,.0,0),(-.0,.0,0)),'talko',None),(((.074,.05),(.070,.05)),((.02,.18,0),(-.03,.10,.03)),'talk',None),(((.074,.05),(.070,.05)),((.02,.18,0),(-.03,.10,.03)),'talko',None)]
def AR():   # 0 half-lidded smirk 1 cruel laugh 2 angry 3 shocked 4 talk 5 talk small 6 focused 7 wide shocked 8 furious talk 9 furious talk small 10 dazed 11 roar
    return [(((.056,.03,-.0),(.056,.03,-.0)),((.035,.16,0),(-.01,.10,.03)),'smirk',None),(((.040,.05,-.0),(.040,.05,-.0)),((.062,.30,0),(.030,.22,.01)),'smirk',None),(((.080,.11),(.080,.11)),((.055,.38,0),(.055,.38,0)),'grit',furrow),(((.172,-.03,0,.052),(.172,-.03,0,.052)),((-.09,-.10,.03),(-.09,-.10,.03)),'shock',None),
     (((.046,.05),(.046,.05)),((.050,.26,0),(.020,.18,.02)),'talk',None),(((.046,.05),(.046,.05)),((.050,.26,0),(.020,.18,.02)),'talko',None),(((.072,.08),(.072,.08)),((.04,.30,0),(.04,.30,0)),'flat',None),(((.186,-.04,0,.042),(.186,-.04,0,.042)),((-.12,-.16,.03),(-.12,-.16,.03)),'shock',None),
     (((.120,.05,0,.060),(.120,.05,0,.060)),((.02,.30,0),(.02,.30,0)),'shock',furrow),(((.120,.05,0,.060),(.120,.05,0,.060)),((.02,.30,0),(.02,.30,0)),'talko',furrow),(((.060,-.05,.04,.046),(.100,-.05,-.03,.046)),((-.04,-.16,0),(-.08,-.16,.01)),'shock',None),(((.105,.11),(.105,.11)),((.055,.40,0),(.055,.40,0)),'shock',furrow)]
def soot(g,seed,c1,c2):
    import random as R_
    q=R_.Random(seed)
    for x,y,w,h,a in((-.43,.34,.12,.045,.5),(-.37,.41,.09,.03,.4),(.36,.50,.13,.040,-.3),(.42,-.30,.10,.032,.2),(-.16,.86,.09,.03,.1),(.05,-.52,.12,.03,-.2)):
        g.save();g.translate(x,y);g.rotate(a);g.scale(w,h);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*c1);g.fill()
    for x,y in((-.32,.52),(.46,.36)):line(g,[(x-.05,y-.03),(x+.05,y+.03)],.010,c2);line(g,[(x-.04,y+.01),(x+.03,y+.05)],.008,c2)
for nm,ir,bc,SS,dt in(('jax',AI,hx('#16181d'),JA(),0),('jax_s',AI,hx('#16181d'),JA(),1),('aurelius',CRI,hx('#111318'),AR(),0),('aurelius_s',CRI,hx('#111318'),AR(),1)):
    SK,SH=(SJ,SJ2) if nm[0]=='j' else (SU,SU2)
    s=C.ImageSurface(C.FORMAT_RGB24,CW*3,CH*4);g=C.Context(s);g.set_line_cap(1);g.set_line_join(1)
    for i,(e,b,m,x) in enumerate(SS):
        g.save();g.rectangle(i%3*CW,i//3*CH,CW,CH);g.clip();g.translate(i%3*CW+CW/2,i//3*CH+CH/2);g.scale(U,U)
        def ex(g,x=x):
            if dt:soot(g,4,hx('#b98a62') if nm[0]=='j' else hx('#c9a898'),hx('#7e5638') if nm[0]=='j' else hx('#927068'))
            x and x(g)
            if nm[0]=='j':bandage(g)
        face(g,ir,bc,e,b,m,ex,.95,nm);g.restore()
    s.write_to_png(f'tex/{nm}.png')
