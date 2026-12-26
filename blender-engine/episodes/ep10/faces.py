# expression sheets: 4x4 cells, each cell is the head seen from the front (cell half-width = 1.05 head radii)
import cairocffi as C,math,sys
N=512;pi=math.pi
def cell(g,i,fn,scuff=0):
    g.save();g.translate(i%4*N+N/2,i//4*N+N/2);g.scale(N/2/1.05,N/2/1.05);g.set_line_join(1);g.set_line_cap(1);fn(g);g.restore()
K=(.07,.05,.06)
def st(g,w,c=K):g.set_source_rgb(*c);g.set_line_width(w);g.stroke()
def fl(g,c=K):g.set_source_rgb(*c);g.fill_preserve()
def poly(g,P,close=True):
    g.move_to(*P[0])
    for p in P[1:]:
        if len(p)==2:g.line_to(*p)
        else:g.curve_to(*p)
    if close:g.close_path()
def brow(g,x,y,w,ang,th,s):   # tapered brow; ang>0: angry
    g.save();g.translate(x,y);g.scale(s,1);g.rotate(ang);poly(g,[(-w,.02),(-w*.6,-th*1.5,w*.4,-th*1.5,w,-th*.2),(w*.98,th*.6),(w*.3,-th*.1,-w*.5,-.0,-w,.02)]);fl(g);st(g,.02);g.restore()
def mouth(g,k,x=.05,y=.42,w=.36,h=.15,t=0):
    g.save();g.translate(x,y);g.rotate(t)
    if k=='grin':      # wide teeth bar
        poly(g,[(-w,-h*.55),(-w*.4,h*.05,w*.4,-h*.05,w,-h*.95),(w*.98,h*.5,w*.35,h*1.15,-w*.1,h*1.1),(-w*.6,h*1.0,-w*.9,h*.4,-w,-h*.55)]);fl(g,(1,1,.98));st(g,.038);poly(g,[(-w*.93,h*.12),(-w*.4,h*.6,w*.4,h*.5,w*.93,-h*.15)],False);st(g,.016,(.55,.5,.5))
        for s in(-1,1):poly(g,[(s*w*1.0-.03*s,-h*(.55 if s<0 else .95)-.045),(s*w*1.12,-h*(.5 if s<0 else .9)-.02,s*w*1.12,-h*(.5 if s<0 else .9)+.03,s*w*1.05,-h*(.5 if s<0 else .9)+.06)],False);st(g,.026)
    elif k=='laugh':   # big open laugh with tongue
        poly(g,[(-w,-h*.7),(-w*.4,-h*.35,w*.4,-h*.35,w,-h*.9),(w*1.0,h*.7,w*.45,h*1.55,0,h*1.5),(-w*.5,h*1.5,-w*.95,h*.6,-w,-h*.7)]);fl(g,(.36,.07,.09));g.save();g.clip_preserve();g.new_path();g.rectangle(-w,-h*1.2,w*2,h*1.02);fl(g,(1,1,.98));g.new_path();g.save();g.translate(0,h*1.55);g.scale(w*.62,h*.85);g.arc(0,0,1,0,7);g.restore();fl(g,(.93,.36,.38));g.new_path();g.restore()
        poly(g,[(-w,-h*.7),(-w*.4,-h*.35,w*.4,-h*.35,w,-h*.9),(w*1.0,h*.7,w*.45,h*1.55,0,h*1.5),(-w*.5,h*1.5,-w*.95,h*.6,-w,-h*.7)]);st(g,.038)
    elif k=='teeth':   # clenched
        poly(g,[(-w,-h*.6),(-w*.3,-h*.9,w*.3,-h*.9,w,-h*.6),(w*1.08,h*.1,w,h*.7,w*.85,h*.75),(w*.3,h*.55,-w*.3,h*.55,-w*.85,h*.75),(-w,h*.7,-w*1.08,h*.1,-w,-h*.6)]);fl(g,(1,1,.98));st(g,.038);poly(g,[(-w*.98,0),(w*.98,0)],False);st(g,.018)
        for i in range(-3,4):poly(g,[(i*w*.27,-h*.75),(i*w*.27,h*.6)],False);st(g,.016)
    elif k=='smirk':poly(g,[(-w,.02),(-w*.3,h*.55,w*.5,h*.4,w,-h*.55)],False);st(g,.042);poly(g,[(w*.93,-h*.85),(w*1.12,-h*.7,w*1.12,-h*.4,w*1.05,-h*.2)],False);st(g,.028)
    elif k=='o':g.save();g.scale(w*.5,h);g.arc(0,.1,1,0,7);g.restore();fl(g,(.36,.07,.09));st(g,.038)
    elif k=='wob':poly(g,[(-w,0),(-w*.6,-h*.6,-w*.3,h*.5,0,0),(w*.3,-h*.5,w*.6,h*.6,w,0)],False);st(g,.042)
    elif k=='talk':poly(g,[(-w*.8,-h*.4),(-w*.3,-h*.2,w*.4,-h*.3,w*.85,-h*.75),(w*.8,h*.5,w*.3,h*.95,-w*.05,h*.9),(-w*.5,h*.85,-w*.8,h*.3,-w*.8,-h*.4)]);fl(g,(.36,.07,.09));st(g,.036);poly(g,[(-w*.62,-h*.2),(-w*.2,-h*.08,w*.35,-h*.12,w*.7,-h*.42)],False);st(g,.05,(1,1,.98))
    g.restore()
def eyeK(g,x,k,s):    # Kade: tall black ovals
    y=-.06
    if k=='o':
        g.save();g.translate(x,y);g.scale(.066,.135);g.arc(0,0,1,0,7);g.restore();fl(g);g.new_path();g.arc(x+.018,y-.06,.022,0,7);fl(g,(1,1,1));g.new_path()
    elif k=='half':g.save();g.rectangle(x-.12,y-.045,.24,.3);g.clip();g.new_path();eyeK(g,x,'o',s);g.restore();poly(g,[(x-.10,y-.05),(x+.10,y-.05-.02*s)],False);st(g,.036)
    elif k=='wide':
        g.save();g.translate(x,y);g.scale(.15,.19);g.arc(0,0,1,0,7);g.restore();fl(g,(1,1,1));st(g,.036);g.arc(x,y,.055,0,7);fl(g);g.new_path();g.arc(x+.018,y-.02,.016,0,7);fl(g,(1,1,1));g.new_path()
    elif k=='happy':poly(g,[(x-.12,y+.05),(x-.06,y-.11,x+.06,y-.11,x+.12,y+.05)],False);st(g,.05)
    elif k=='shut':poly(g,[(x-.12,y),(x-.05,y+.06,x+.05,y+.06,x+.12,y)],False);st(g,.044)
    elif k=='sq':poly(g,[(x-.11*s,y-.08),(x+.08*s,y),(x-.11*s,y+.08)],False);st(g,.046)
def eyeT(g,x,k,s,ir=(.55,.30,.85)):    # Torren: sharp slanted whites with a small violet iris
    y=-.07
    if k in('nar','std','hot','huge'):
        h={'nar':.065,'std':.09,'hot':.12,'huge':.17}[k];w=.155;tl=.05 if k!='huge' else 0
        poly(g,[(x-s*w,y-h*.35+tl*1.3),(x-s*w*.3,y-h*(.6 if k!='huge' else 1.1),x+s*w*.5,y-h*1.2-tl*.3,x+s*w,y-h*.5-tl),(x+s*w*.9,y+h*.9,x-s*w*.5,y+h*1.05,x-s*w,y-h*.35+tl*1.3)]);fl(g,(1,1,1));g.save();g.clip_preserve();g.new_path();r={'nar':.066,'std':.07,'hot':.06,'huge':.045}[k];g.arc(x-s*.012,y+.005,r,0,7);fl(g,(.95,.75,1) if k=='hot' else ir);st(g,.02);g.arc(x-s*.012,y+.005,r*.42,0,7);fl(g);g.new_path();g.restore()
        poly(g,[(x-s*w,y-h*.35+tl*1.3),(x-s*w*.3,y-h*(.6 if k!='huge' else 1.1),x+s*w*.5,y-h*1.2-tl*.3,x+s*w,y-h*.5-tl)],False);st(g,.05);poly(g,[(x+s*w,y-h*.5-tl),(x+s*w*.9,y+h*.9,x-s*w*.5,y+h*1.05,x-s*w,y-h*.35+tl*1.3)],False);st(g,.024)
        if k!='huge':poly(g,[(x-s*.09,y+h+.055),(x,y+h+.085,x+s*.06,y+h+.075,x+s*.11,y+h+.04)],False);st(g,.016,(.5,.45,.5))
    elif k=='shut':poly(g,[(x-.13,y+.02),(x-.05,y+.07,x+.05,y+.07,x+.13,y+.02)],False);st(g,.048)
    elif k=='sq':poly(g,[(x-.12*s*-1,y-.07),(x-.07*s,y+.01),(x+.12*s,y+.08)],False);st(g,.046)
def fk(eyL,eyR,bL,bR,m,ex=None):   # screen-left first. brow: (height, angle)
    def f(g):
        eyeK(g,-.27,eyL,-1);eyeK(g,.27,eyR,1);brow(g,-.29,-.33+bL[0],.17,bL[1],.05,-1);brow(g,.29,-.33+bR[0],.17,bR[1],.05,1);mouth(g,*m)
        if ex:ex(g)
    return f
def blush(g):
    for s in(-1,1):
        for i in range(3):poly(g,[(s*.44+i*.045-.06,.17),(s*.44+i*.045-.085,.235)],False);st(g,.017,(.92,.55,.5))
def sweat(g):poly(g,[(.66,-.42),(.78,-.22,.74,-.14,.66,-.14),(.58,-.14,.54,-.22,.66,-.42)]);fl(g,(.72,.9,1));st(g,.022)
KF=[fk('half','o',(.05,.28),(-.06,-.18),('grin',.05,.38,.40,.16)),          #0 cocky grin
    fk('happy','happy',(-.05,-.28),(-.07,-.28),('laugh',.02,.33,.40,.19),blush),   #1 laugh
    fk('wide','wide',(-.09,-.2),(-.09,-.2),('laugh',.02,.36,.36,.17)),      #2 thrilled
    fk('sq','sq',(.10,.35),(.10,.35),('teeth',0,.40,.33,.13)),              #3 strain
    fk('wide','wide',(-.08,-.1),(-.08,-.1),('o',0,.42,.20,.12)),            #4 startled
    fk('o','shut',(-.09,-.25),(.02,.0),('grin',.05,.37,.42,.18),blush),     #5 wink
    fk('shut','shut',(.03,.1),(.0,-.1),('grin',.05,.38,.40,.16)),           #6 blink grin
    fk('happy','happy',(-.04,-.25),(-.06,-.25),('grin',.02,.36,.42,.18),blush),    #7 happy grin
    fk('o','o',(-.02,-.05),(-.08,-.2),('talk',.03,.38,.36,.18)),            #8 talk open
    fk('o','o',(-.02,-.05),(-.08,-.2),('o',.02,.40,.26,.12)),               #9 talk o
    fk('sq','o',(.10,.3),(-.12,-.25),('grin',.06,.39,.38,.15)),             #10 one eye open
    fk('o','o',(.0,.12),(-.07,-.18),('smirk',.06,.40,.28,.16)),             #11 smirk
    fk('half','half',(.04,.22),(.02,.15),('talk',.03,.38,.36,.18)),         #12 smug talk
    fk('half','half',(.04,.22),(-.02,.05),('grin',.05,.37,.42,.17)),        #13 smug grin
    fk('wide','wide',(-.09,-.25),(-.09,-.25),('grin',.04,.37,.42,.18)),     #14 hyped grin
    fk('o','o',(.05,.3),(.05,.3),('teeth',0,.39,.34,.12))]                  #15 determined
def ft(ey,b,m,ex=None,b2=None):
    b2=b2 or b
    def f(g):
        eyeT(g,-.29,ey,-1);eyeT(g,.29,ey,1);brow(g,-.30,-.27+b[0],.21,b[1],.075,-1);brow(g,.30,-.27+b2[0],.21,b2[1],.075,1);mouth(g,*m)
        if ex:ex(g)
    return f
TF=[ft('nar',(.03,-.30),('smirk',.05,.40,.30,.18)),ft('nar',(.03,-.30),('talk',.05,.38,.36,.16)),ft('nar',(.03,-.30),('o',.04,.41,.26,.10)),ft('huge',(-.12,.28),('wob',0,.42,.24,.09),sweat),   #0 smirk 1 talk 2 talk o 3 worried
    ft('huge',(-.14,.20),('o',0,.42,.26,.15),sweat),ft('std',(.05,-.42),('teeth',0,.39,.40,.15)),ft('hot',(-.02,-.32),('grin',.03,.36,.48,.21)),ft('hot',(-.02,-.36),('laugh',.02,.32,.46,.23)),   #4 shock 5 fury 6 manic grin 7 manic shout
    ft('shut',(.04,-.25),('smirk',.05,.40,.30,.18)),ft('sq',(.06,-.35),('teeth',0,.40,.34,.13)),ft('huge',(-.12,-.05),('laugh',.02,.36,.40,.18)),ft('huge',(-.10,.05),('smirk',.0,.42,.16,.05)),   #8 blink 9 squint 10 blown back 11 frozen
    ft('std',(.05,-.42),('laugh',.0,.34,.40,.20)),ft('std',(-.05,-.1),('wob',0,.42,.22,.06),None,(-.12,.15)),ft('hot',(-.02,-.34),('talk',.03,.36,.44,.20)),ft('huge',(-.13,.28),('talk',0,.40,.30,.14),sweat)]   #12 battle cry 13 puzzled 14 manic talk 15 what is this
def scuffs(g):
    for x,y,a,n in((.47,.13,-.5,3),(-.52,-.02,.6,3)):
        for i in range(n):poly(g,[(x+i*.05-.05,y-.05+i*.01),(x+i*.05-.05+math.cos(a)*.09,y+.05+i*.01)],False);st(g,.02,(.50,.40,.42))
    g.save();g.translate(-.42,.22);g.scale(.13,.07);g.arc(0,0,1,0,7);g.restore();g.set_source_rgba(.3,.26,.32,.32);g.fill();g.save();g.translate(.36,-.55);g.scale(.12,.06);g.arc(0,0,1,0,7);g.restore();g.set_source_rgba(.3,.26,.32,.3);g.fill()
def nose(g):poly(g,[(.0,.12),(.035,.145),(.0,.165)],False);st(g,.022)
for nm,FS,ex in(('kade',KF,None),('kade_scuff',KF,scuffs),('torren',TF,None)):
    s=C.ImageSurface(C.FORMAT_ARGB32,N*4,N*4);g=C.Context(s);g.set_source_rgb(1,1,1);g.paint()
    for i,f in enumerate(FS):
        def d(g,f=f):
            if ex:ex(g)
            f(g);nose(g)
        cell(g,i,d)
    s.write_to_png(f'tex/{nm}.png')
