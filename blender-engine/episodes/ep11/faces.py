# expression sheets drawn to match Gemini's face sheet. 3 x 4 cells; units: head half-height = 1, y down, x to the viewer's right
import cairocffi as C,math
CW,CH,U=720,1050,500.;pi=math.pi;INK=(.05,.05,.07)
def hx(h):return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
SK=hx('#F8F8FA');SH=hx('#cfc8dc')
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
def lip(g,x=.0,y=.69,w=.085):line(g,[(x-w,y),(x-w*.4,y+.026,x+w*.4,y+.026,x+w,y-.002)],.020,hx('#bdb2cc'))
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
VI=(hx('#12bfd0'),hx('#8ff4f4'),hx('#12556a'),hx('#0c2c3c'));MI=(hx('#f0601a'),hx('#ffb13a'),hx('#8a1c10'),hx('#3a0c0a'))
VB=hx('#39415a');MB=hx('#241f2a')
# name: (eye L, eye R, brow (y,a,arch) L,R, mouth). viewer's left first
def face(g,ir,bc,e,b,m,extra=None,W=1.,scar=False,blank=0):
    g.set_source_rgb(*SK);g.paint()
    # hair shadow on the forehead and down one cheek
    fill(g,[(-.75,-1.2),(.75,-1.2),(.75,-.42),(.45,-.44,.20,-.52,.05,-.50),(-.10,-.46,-.30,-.30,-.50,-.10),(-.56,.10,-.60,.30,-.62,.50),(-.75,.5)],SH)
    fill(g,[(.75,.10),(.60,.10),(.575,.38,.50,.62,.28,.90),(.75,.90)],SH);fill(g,[(-.32,.86),(-.12,.955,.12,.955,.32,.86),(.4,1.1),(-.4,1.1)],SH)
    if scar:
        for P in([(-.47,.10),(-.40,.22),(-.44,.31),(-.33,.44)],[(-.42,.27),(-.33,.25)],[(.49,.12),(.40,.25),(.45,.36),(.36,.52)],[(.42,.31),(.33,.34)],[(-.27,.62),(-.21,.74),(-.24,.82)]):line(g,P,.024,hx('#E63946'));line(g,P,.008,hx('#ff9a90'))
    nose(g)
    for s,q in((-1,e[0]),(1,e[1])):
        if q[0]=='arc':shut(g,s,1)
        elif q[0]=='shut':shut(g,s,0)
        else:eye(g,s,q[0],ir,q[1],q[2] if len(q)>2 else 0,blank,q[3] if len(q)>3 else .078)
    for s,q in((-1,b[0]),(1,b[1])):brow(g,s,bc,*q)
    mouth(g,m,W)
    if extra:extra(g)
def furrow(g):
    for s in(-1,1):line(g,sx([(.045,-.02),(.075,-.09),(.06,-.17)],s),.012,(.40,.35,.42));line(g,sx([(.20,.135),(.33,.165),(.42,.140)],s),.010,(.55,.50,.60))
    line(g,[(-.05,.06),(.05,.06)],.010,(.5,.45,.55))
def sweat(g):
    P=[(.50,-.33),(.565,-.20,.555,-.14,.50,-.14),(.445,-.14,.44,-.20,.50,-.33)];fill(g,P,hx('#aee6f5'),.013)
A_=(0,0,0)
SETV=[(((.075,.04),(.072,.04)),((.02,.14,0),(-.03,.05,.035)),'smirk',None),((('arc',),('arc',)),((-.06,-.10,.02),(-.06,-.10,.02)),'laugh',None),(((.078,.09),(.078,.09)),((.055,.32,0),(.055,.32,0)),'grit',furrow),(((.170,-.03,0,.062),(.170,-.03,0,.062)),((-.10,-.14,.03),(-.10,-.14,.03)),'shock',None),
 (((.090,.03),(.086,.03)),((-.01,.08,0),(-.04,-.02,.03)),'talk',None),(((.090,.03),(.086,.03)),((-.01,.08,0),(-.04,-.02,.03)),'talko',None),(((.074,.06),(.074,.06)),((.03,.20,0),(.03,.20,0)),'flat',None),((('shut',),('shut',)),((.0,.05,0),(-.02,.0,.02)),'smirk',None),
 (((.090,.05),(.086,.05)),((.01,.14,0),(-.05,.04,.035)),'grin',None),(((.080,.08),(.080,.08)),((.04,.28,0),(.04,.28,0)),'laugh',furrow),((('shut',),('shut',)),((-.05,-.06,.01),(-.05,-.06,.01)),'flat',None),(((.150,-.02,0,.066),(.150,-.02,0,.066)),((-.07,-.06,.02),(-.07,-.06,.02)),'flat',sweat)]
SETM=[(((.072,.06),(.070,.06)),((.03,.20,0),(-.01,.10,.02)),'smirk',None),(((.092,.07),(.092,.07)),((.03,.24,.01),(.03,.24,.01)),'roar',furrow),(((.080,.10),(.080,.10)),((.06,.34,0),(.06,.34,0)),'grit',furrow),(((.170,-.03,0,.060),(.170,-.03,0,.060)),((-.09,-.12,.03),(-.09,-.12,.03)),'shock',None),
 (((.075,.07),(.072,.07)),((.03,.22,0),(.0,.14,0)),'talk',None),(((.075,.07),(.072,.07)),((.03,.22,0),(.0,.14,0)),'talko',None),(((.070,.08),(.070,.08)),((.045,.26,0),(.045,.26,0)),'flat',None),((('shut',),('shut',)),((.03,.15,0),(.0,.08,0)),'smirk',None),
 (((.085,.08),(.082,.08)),((.03,.26,0),(.0,.18,0)),'grin',None),((('arc',),('arc',)),((.0,.10,.01),(.0,.10,.01)),'roar',None),(((.170,-.03,0,.090),(.170,-.03,0,.090)),((-.09,-.12,.03),(-.09,-.12,.03)),'shock',sweat),(((.150,-.02,0,.055),(.150,-.02,0,.055)),((-.07,.05,.02),(-.07,.05,.02)),'grit',sweat)]
for nm,ST,ir,bc,sc,W in(('vael',SETV,VI,VB,False,.92),('morvath',SETM,MI,MB,True,1.12)):
    s=C.ImageSurface(C.FORMAT_RGB24,CW*3,CH*4);g=C.Context(s);g.set_line_cap(1);g.set_line_join(1)
    for i,(e,b,m,x) in enumerate(ST):
        g.save();g.rectangle(i%3*CW,i//3*CH,CW,CH);g.clip();g.translate(i%3*CW+CW/2,i//3*CH+CH/2);g.scale(U,U);face(g,ir,bc,e,b,m,x,W,sc,1 if nm=='morvath' and i==10 else 0);g.restore()
    s.write_to_png(f'tex/{nm}.png')
