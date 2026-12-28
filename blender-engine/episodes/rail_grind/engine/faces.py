# Kael's and Vexia's faces, painted fresh for every frame, so eyes, brows and mouth move continuously. Units: head half-height = 1, y down, x to the viewer's right.
import cairocffi as C,numpy as np,math
CW,CH,U=720,1050,500.;INK=(.051,.051,.071)
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
# VI: iris, light lower part, upper shade, pupil, ring
WHO=dict(K=dict(SK='#F2CBB0',SH='#C99878',VI=('#BFE3FA','#E2F1FF','#7DD3FC','#12202e','#2f7fb0'),BR='#161822',bw=.55,lash=0.,eye=(.98,.98,.050)),
         V=dict(SK='#EAB89B',SH='#BE8667',VI=('#A3E635','#BEF264','#6fae1c','#0D0D12','#4D7C0F'),BR='#4D7C0F',bw=.30,lash=1.,eye=(1.02,1.18,.056)))
def style(w):
    global SK,SH,VI,BR,BW,LA,EY
    d=WHO[w];SK,SH,BR=hx(d['SK']),hx(d['SH']),hx(d['BR']);VI=tuple(hx(c) for c in d['VI']);BW=d['bw'];LA=d['lash'];EY=d['eye']
style('K')
# eye: open, slant (angry), iris size, pupil look x/y, squeeze from below | brow: height, angle | mouth: width, open, corner lift left/right (viewer), centre lift, teeth 0..1 (clenched), skew
E={
'focus':dict(eo=.62,sl=.55,ir=1.,lk=0,ly=0,sq=.12,by=.35,ba=.75,mw=.62,mo=0,cl=-.15,cr=-.15,mc=0,te=0,sk=0,fu=.4,sw=0),
'smirk':dict(eo=.40,sl=.62,ir=.96,lk=0,ly=0,sq=.38,by=.42,ba=.80,mw=.74,mo=0,cl=-.42,cr=.72,mc=.1,te=0,sk=.42,fu=.55,sw=0),
'snarl':dict(eo=.42,sl=.80,ir=.94,lk=0,ly=0,sq=.40,by=.55,ba=1.05,mw=.84,mo=.34,cl=-.38,cr=.46,mc=.1,te=1,sk=.30,fu=.95,sw=0),
'cocky':dict(eo=.27,sl=.66,ir=.96,lk=0,ly=.03,sq=.50,by=.44,ba=.84,mw=.80,mo=.0,cl=-.60,cr=.98,mc=.1,te=0,sk=.60,fu=.62,sw=1),
'angry':dict(eo=.70,sl=.85,ir=.92,lk=0,ly=0,sq=.25,by=.45,ba=1.1,mw=1.05,mo=.50,cl=-.30,cr=-.30,mc=.1,te=1,sk=0,fu=1,sw=0),
'shock':dict(eo=1.45,sl=-.30,ir=.66,lk=0,ly=0,sq=-.1,by=-.95,ba=-.55,mw=.66,mo=.62,cl=-.2,cr=-.2,mc=.2,te=0,sk=0,fu=0,sw=0),
'talk':dict(eo=.70,sl=.42,ir=1.,lk=0,ly=0,sq=.10,by=.15,ba=.55,mw=.70,mo=.45,cl=.05,cr=.35,mc=0,te=0,sk=.1,fu=0,sw=0),
'strain':dict(eo=.40,sl=.70,ir=.95,lk=0,ly=0,sq=.45,by=.55,ba=.85,mw=.95,mo=.40,cl=-.35,cr=-.20,mc=.1,te=1,sk=0,fu=1,sw=1),
'pain':dict(eo=.02,sl=.30,ir=1.,lk=0,ly=0,sq=.6,by=.65,ba=.45,mw=.95,mo=.45,cl=-.35,cr=-.35,mc=.1,te=1,sk=0,fu=1,sw=0),
'pant':dict(eo=.55,sl=.25,ir=1.,lk=0,ly=0,sq=.15,by=.05,ba=.25,mw=.60,mo=.42,cl=-.15,cr=-.15,mc=.1,te=0,sk=0,fu=.4,sw=1),
'exhale':dict(eo=.46,sl=.10,ir=1.,lk=0,ly=.05,sq=.12,by=-.1,ba=.12,mw=.55,mo=.16,cl=.05,cr=.45,mc=0,te=0,sk=.15,fu=0,sw=0)}
E['shock']=dict(eo=1.12,sl=-.12,ir=.80,lk=0,ly=0,sq=-.05,by=-.80,ba=-.40,mw=.62,mo=.42,cl=-.35,cr=-.35,mc=.2,te=0,sk=0,fu=0,sw=0)
E['laugh']=dict(eo=.62,sl=.30,ir=1.,lk=0,ly=0,sq=.40,by=-.10,ba=.35,mw=1.10,mo=.95,cl=.95,cr=1.05,mc=.1,te=0,sk=.15,fu=0,sw=0)
E['smug']=dict(eo=.62,sl=.62,ir=1.,lk=0,ly=0,sq=.28,by=.25,ba=.75,mw=.98,mo=.16,cl=.55,cr=1.0,mc=.1,te=1,sk=.30,fu=.2,sw=0)
E['yell']=dict(eo=.72,sl=.85,ir=.92,lk=0,ly=0,sq=.25,by=.45,ba=1.1,mw=1.08,mo=.95,cl=-.10,cr=-.10,mc=.1,te=0,sk=0,fu=1,sw=0)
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
m_=lambda L,s:[tuple(v*s if i%2==0 else v for i,v in enumerate(q)) for q in L]
def eye(g,s,f):   # larger and lower than the engine's default eye
    g.save();g.translate(0,EY[2]);g.scale(EY[0],EY[1]);eye_(g,s,f);g.restore()
def eye_(g,s,f):
    o=max(0,f['eo']);h=.155*o;sl=f['sl']*.10;i_=(.165,.085+sl*.55);o_=(.520,.025-sl*.40);t1=(.225,.035-h*.95+sl*.75);t2=(.400,.000-h*1.12-sl*.10);b1=(.455,.060+h*.45-.05*f['sq']);b2=(.265,.098+h*.40-.05*f['sq'])
    up=[i_,(*t1,*t2,*o_)]
    if o<.10:   # shut tight
        L=m_([(.160,.070+sl),(.27,.105,.43,.085,.535,.020)],s);line(g,L,.034);line(g,m_([(.44,.105),(.52,.080)],s),.012);line(g,m_([(.20,.035),(.17,-.01)],s),.012);return
    al=m_([*up,(*b1,*b2,*i_)],s);P_(g,al,1);g.set_source_rgb(1,1,1);g.fill();g.save();P_(g,al,1);g.clip();r=.094*f['ir'];cx=s*.342+f['lk']*.075;cy=.030-min(h,.12)*.18+f['ly']*.05
    disc=lambda x,y,a,b:(g.save(),g.translate(x,y),g.scale(a,b),g.arc(0,0,1,0,7),g.restore())
    disc(cx,cy,r,r*1.20);g.set_source_rgb(*VI[0]);g.fill();g.save();disc(cx,cy,r,r*1.2);g.clip();disc(cx,cy+r*.85,r*.95,r*.80);g.set_source_rgb(*VI[1]);g.fill();g.rectangle(cx-.3,cy-.4,.6,.4-r*.42);g.set_source_rgb(*VI[2]);g.fill();g.restore();disc(cx,cy,r,r*1.2);g.set_source_rgb(*VI[4]);g.set_line_width(.020);g.stroke();disc(cx,cy,r*.40,r*.50);g.set_source_rgb(*VI[3]);g.fill();disc(cx+r*.36,cy-r*.45,r*.28,r*.30);g.set_source_rgb(1,1,1);g.fill();disc(cx-r*.42,cy+r*.45,r*.13,r*.13);g.fill();g.restore()
    # crisp lid shadow on the white, heavy upper lash with a wing, fine lower line
    g.save();P_(g,al,1);g.clip();P_(g,m_(up,s));g.set_source_rgba(.42,.36,.60,.60);g.set_line_width(.050);g.stroke();g.restore();w=.036
    fill(g,m_([(i_[0]-.014,i_[1]+.006),(t1[0],t1[1]-.006,t2[0],t2[1]-.014,o_[0]+.050,o_[1]-.040),(o_[0]+.022,o_[1]+.004),(o_[0],o_[1]+.014),(t2[0]-.01,t2[1]+w*1.5,t1[0]+.01,t1[1]+w*1.05,i_[0]-.014,i_[1]+.006)],s),INK)
    if LA:
        for dx,dy,k in((.085,-.075,1.),(.070,-.030,.8),(.030,-.095,.7)):fill(g,m_([(o_[0]-.050,o_[1]-.030),(o_[0]+dx*k+.010,o_[1]+dy*k-.012),(o_[0]-.012,o_[1]+.004)],s),INK)
    line(g,m_([(o_[0]+.004,o_[1]+.012),(o_[0]-.012,o_[1]+.05+h*.12,b1[0],b1[1]+.004,b1[0]-.07,b1[1]+.018)],s),.014);line(g,m_([(b1[0]-.11,b1[1]+.018),(b2[0]+.02,b2[1]+.004)],s),.009,(.42,.30,.34));line(g,m_([(t1[0]+.02,t1[1]-.040),(t2[0]-.04,t2[1]-.048,t2[0]+.03,t2[1]-.036,o_[0],o_[1]-.070)],s),.009,(.55,.38,.36))
def brow(g,s,f):
    y=f['by']*.060-.012;a=f['ba']*.066;th=.058*(1-BW)
    fill(g,m_([(.110,-.120+y+a),(.23,-.200+y+a*.35,.37,-.250+y-a*.55,.47,-.240+y-a*.85),(.54,-.215+y-a*.75,.590,-.120+y-a*.40,.590,-.120+y-a*.40),(.50,-.185-th*.6+y-a*.60,.38,-.185-th+y-a*.45,.125,-.062-th*.6+y+a*1.05)],s),BR,.014)
def mouth(g,f):
    w=.205*f['mw'];o=f['mo'];sk=f['sk']*.10;y0=.605-.03*f['mc'];L=(-w+sk*.4,y0-.060*f['cl']);R=(w+sk,y0-.075*f['cr'])
    if o<.05:
        line(g,[L,(L[0]+w*.7,y0+.028,R[0]-w*.6,y0+.022,*R)],.022)
        if f['cr']>.5:line(g,[(R[0]-.012,R[1]-.030),(R[0]+.026,R[1]-.012,R[0]+.026,R[1]+.016,R[0]+.016,R[1]+.028)],.014)
        line(g,[(-.055+sk*.4,.705),(0+sk*.4,.722,.03+sk*.4,.722,.075+sk*.4,.703)],.014,SH);return
    d=.235*o;T=[L,(L[0]+w*.55,y0-.018-.05*o*(1-f['te']),R[0]-w*.55,y0-.018-.05*o*(1-f['te']),*R)];q=f['te'];B=[(R[0]+w*(.10*q),R[1]+d*.65,R[0]-w*(.45-.25*q),y0+d,sk*.6,y0+d),(L[0]+w*(.45-.25*q),y0+d,L[0]-w*(.10*q),L[1]+d*.65,*L)];M=T+B;fill(g,M,hx('#4a1626'));g.save();P_(g,M,1);g.clip()
    if q>.5:
        g.rectangle(-1,0,2,2);g.set_source_rgb(1,1,1);g.fill();ym=y0+d*.46;line(g,[(-w*1.2,ym+.005),(-w*.4,ym-.008,w*.4,ym-.008,w*1.3,ym+.005)],.013)
    else:
        g.rectangle(-1,y0-.3,2,.3+.030+.012*o);g.set_source_rgb(1,1,1);g.fill();g.save();g.translate(sk*.6,y0+d*1.02);g.scale(w*.62,d*.42+.01);g.arc(0,0,1,0,7);g.restore();g.set_source_rgb(*hx('#c2606a'));g.fill()
    g.restore();P_(g,M,1);g.set_source_rgb(*INK);g.set_line_width(.022);g.stroke();line(g,[(-.05+sk*.4,y0+d+.050),(0+sk*.4,y0+d+.066,.03+sk*.4,y0+d+.066,.06+sk*.4,y0+d+.050)],.013,SH)
def facetex(w='K',f=None,dmg=0,wipe=0.):
    style(w);f=f or E['focus'];s=C.ImageSurface(C.FORMAT_RGB24,CW,CH);g=C.Context(s);g.set_source_rgb(*SK);g.paint();g.translate(CW/2,CH/2);g.scale(U,U);g.set_line_cap(1);g.set_line_join(1)
    # crisp shadow under the fringe and the nose
    fill(g,[(-.75,-.95),(.75,-.95),(.75,-.30),(.52,-.34),(.44,-.22),(.30,-.36),(.16,-.24),(.02,-.38),(-.12,-.25),(-.26,-.33),(-.40,-.16),(-.52,-.30),(-.75,-.22)] if w=='K' else [(-.75,-.95),(.75,-.95),(.75,-.62),(.50,-.56),(.30,-.52),(.10,-.50),(-.10,-.42),(-.30,-.28),(-.46,-.10),(-.58,.10),(-.75,.20)],SH)
    fill(g,[(.004,.27),(.016,.37),(.010,.410),(-.046,.404),(-.016,.34)],SH);line(g,[(-.012,.424),(.006,.432,.018,.432,.030,.424)],.011);line(g,[(.030,.10),(.036,.20,.050,.30,.052,.372)],.010,SH)
    for q in(-1,1):eye(g,q,f);brow(g,q,f)
    if f['fu']>.05:
        k=f['fu']
        for q in(-1,1):line(g,m_([(.045,-.135),(.040,-.08,.052,-.05,.060,-.02+.02*k)],q),.007*k+.002,SH)
    mouth(g,f)
    if f['sw']>.5 and not dmg:fill(g,[(.545,.06),(.585,.15,.580,.20,.548,.20),(.512,.20,.512,.15,.545,.06)],(.86,.93,1.),.010)
    if dmg:   # matte charcoal soot: broken, tapering streaks along the cheekbone and jaw, more after every beating. no cuts
        so=(.17,.155,.17)
        def streak(x,y,a,L,w,seed,al=1.):   # one dragged smear: ragged edges, thins out, breaks into specks at the end
            R=np.random.RandomState(seed);g.save();g.translate(x,y);g.rotate(a);g.set_source_rgba(*so,al);n=9;u=np.linspace(-.5,.5,n);e=np.array([.25,.8,1.,.75,.95,.6,.5,.28,.0]);mid=w*.8*np.sin(u*5+seed);up=[(L*p,m-w*k*R.uniform(.55,1.1)) for p,k,m in zip(u,e,mid)];dn=[(L*p,m+w*k*R.uniform(.45,1.05)) for p,k,m in zip(u,e,mid)][::-1]
            g.move_to(*up[0]);[g.line_to(*p) for p in up[1:]+dn];g.close_path();g.fill()
            for k in range(4):q=L*(.50+.07*k*R.uniform(.7,1.3));z=w*(.42-.08*k);y0=R.uniform(-1.2,1.2)*w;g.move_to(q-z*1.6,y0);g.line_to(q,y0-z*.6);g.line_to(q+z*1.9,y0);g.line_to(q,y0+z*.6);g.close_path();g.fill()
            g.restore()
        streak(.38,.335,-.42,.25,.021,3)
        if dmg>1:streak(.42,.415,-.36,.15,.013,8);streak(-.16,-.38,-.14,.20,.019,17);streak(.26,.80,2.7,.15,.014,19)
        if dmg>2:streak(-.44,.45,2.55,.17,.017,23);streak(.045,.20,.35,.12,.013,29);streak(-.50,.30,2.8,.12,.012,37)
    o=np.frombuffer(s.get_data(),np.uint8).reshape(CH,s.get_stride()//4,4)[:,:CW,2::-1];return np.ascontiguousarray(o)
def atlas(fk=None,fv=None,dk=0,dv=0):return np.ascontiguousarray(np.hstack([facetex('K',fk,dk),facetex('V',fv,dv)]))
if __name__=='__main__':
    import cv2
    cv2.imwrite('still/faces.jpg',np.vstack([np.hstack([cv2.resize(facetex(w,E[k]),(288,420),interpolation=cv2.INTER_AREA) for k in ks]) for w,ks in(('K',('smirk','laugh','angry','shock','talk','focus')),('V',('smug','laugh','angry','shock','yell','focus')))])[:,:,::-1])
