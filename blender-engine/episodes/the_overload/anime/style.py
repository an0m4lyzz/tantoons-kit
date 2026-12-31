import sys,os;sys.path.insert(0,os.getcwd());os.environ['WIDTH']='1080'
import cv2,random,cairocffi as CA
import show;from show import *
import cast
W0,H0=1080,1920;world0=show.world;NO=lambda *a,**k:None;KEEP={k:getattr(show,k) for k in('permanent','trails','sunbeams','panes','motes')};light0=show.light;fp0=show.facep
hx=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
def render(fn,t=0.5,bare=None,face=None,ss=2,**lt):
    show.shot=lambda _:{**dict(B=None,K=None,cam=None,fx=lambda *a:C.F.put(A([(0,0,-9.),(.01,0,-9.),(0,.01,-9.)]),np.r_[1.,1.,1.,.01],[(0,1,2)],0),post=None,roll=0.,light={},side=-1,shk=0.,amb=0.,ground=1,kair=0,beams=1.),**fn(t)}
    show.world=NO if bare else world0
    for k in KEEP:setattr(show,k,NO if bare else KEEP[k])
    def L(*a,**k):o=light0(*a,**k);o.update(lt);o.update(dict(foglo=bare,foghi=bare,shadow=0) if bare else {});return o
    show.light=L;show.facep=(lambda _:dict(EX['K'][face])) if face else fp0
    return show.frame(t,W0,H0,ss).astype(np.float32)
def cut(fn,**k):   # the fighters alone, with a clean edge: drawn once on white, once on black
    a=render(fn,bare='#ffffff',**k);b=render(fn,bare='#000000',**k);al=np.clip(1-(a-b).mean(2)/255,0,1);return b/np.maximum(al,1e-3)[...,None],al[...,None]
def cairo(f):
    s=CA.ImageSurface(CA.FORMAT_ARGB32,W0,H0);g=CA.Context(s);f(g);o=np.frombuffer(s.get_data(),np.uint8).reshape(H0,W0,4).astype(np.float32);return o[:,:,2::-1],o[:,:,3:4]/255
def over(bg,lay):c,a=lay;return bg*(1-a)+c*a if c.max()>0 else bg
def speed(c,bg,cols,seed=1,n=150,r0=(250,620),w=(.004,.022),sx=1.,sy=1.):   # drawn focus lines: long wedges, thin at the inner end
    def f(g):
        g.set_source_rgb(*hx(bg));g.paint();q=random.Random(seed)
        for i in range(n):
            an=2*math.pi*(i+q.random())/n;r=q.uniform(*r0);wd=q.uniform(*w);p=lambda R,a:(c[0]+math.cos(a)*R*sx,c[1]+math.sin(a)*R*sy);g.move_to(*p(r,an));g.line_to(*p(2600,an-wd));g.line_to(*p(2600,an+wd));g.close_path();g.set_source_rgb(*hx(cols[i%len(cols)]));g.fill()
    return cairo(f)[0]
def save(n,im):cv2.imwrite(n,np.clip(im,0,255).astype(np.uint8)[...,::-1])
INK=dict(inkw=.0066,shade='#8f97cf',rimk=1.1)
which=sys.argv[1] if len(sys.argv)>1 else 'abcd'
KP=lambda q,x,**k:K_(q,.5,x,**k)
if 'a' in which:   # the giant from the hip of the small man
    def fa(t):
        q=V_(LUNGE,bend=.26,hy=-.40,hp=-.34);return dict(K=KP(V_(K0,hp=.26,bend=.30),KX1),B=B_(q,0.02,-.80),post=touch([('R',(.13,-.04),1.,0.)],1.),cam=((-1.62,-1.72,.42),(-.02,.02,1.36),66),roll=-9)
    save(os.environ.get('OUT','.')+'/sa.png',render(fa,.02,face='yell',**INK))
if 'b' in which:   # the place disappears: only the blow is left
    def fb(t):
        q=V_(RXH,hip=(.03,-.24,-.22),bend=.26,hy=-.52,hp=-.02,HR=(-.02,-.62,.02),fR=None);p=fig(q,.5,(0,0,0),-.35,(0,.4,.1));reach(p,'R',(-.04,-.68,1.27));aim(p,'R',(.0,-1.,-.05),(.2,.1,-1.));return dict(B=p,cam=((-.10,-1.22,1.13),(.03,.0,1.37),70),roll=8)
    c,a=cut(fb,face='yell',**INK);bg=speed((500,930),'#DC2626',('#ffffff','#7f1016','#ffffff','#FACC15','#0D0D12'),4);save(os.environ.get('OUT','.')+'/sb.png',bg*(1-a)+c*a)
if 'c' in which:   # black shape against the sun
    def fc(t):
        p0=KP(KSLW,.2);p0['vz']=(1.,0.,1.,0.);p0['crk']=.55;p0['heat']=1.;return dict(K=p0,cam=((-1.9,-1.9,.35),(.15,0,1.62),66),roll=8)
    c,a=cut(fc,**INK)
    def sun(g):
        g.set_source_rgb(*hx('#332A45'));g.paint()
        for i in range(34):
            an=2*math.pi*i/34;g.move_to(560,900);g.line_to(560+2600*math.cos(an-.045),900+2600*math.sin(an-.045));g.line_to(560+2600*math.cos(an+.045),900+2600*math.sin(an+.045));g.close_path();g.set_source_rgb(*hx('#D8C7FF'));g.fill()
        g.arc(560,900,560,0,7);g.set_source_rgb(1,1,1);g.fill()
    bg=cairo(sun)[0];lum=c.max(2);h0=((c[...,0]>190)&(c[...,0]-c[...,2]>55)).astype(np.uint8);near=cv2.dilate(h0,np.ones((9,9),np.uint8))>0;hot=((h0>0)|(near&(c[...,0]>215)&(c[...,0]>=c[...,2]-4)))[...,None];dark=np.full_like(c,16.);dark=np.where((lum>150)[...,None]&~near[...,None],np.array([84,72,120.]),dark);c=np.where((c[...,2]>150)[...,None],np.array([255,244,214.]),np.array([255,107,0.]));save(os.environ.get('OUT','.')+'/sc.png',bg*(1-a)+np.where(hot,c,dark)*a)
if 'd' in which:   # both looks in one picture, cut by a slanted line
    def f1(t):q=V_(GD,hp=-.12,hy=.0,twist=0.,hyaw=0.,bend=.1);return dict(B=fig(q,.5,(0,0,0),.22,(0,.3,.1)),cam=((.0,-1.5,1.50),(.0,.0,1.54),19),roll=-7)
    def f2(t):p=K_(V_(K0,hp=.10),.2,.0,R=.0,op=0.);p['vz']=(1.,0.,1.,0.);p['crk']=.55;p['heat']=1.;return dict(K=p,cam=((.0,-2.0,1.98),(.0,-.1,2.00),21),roll=-7)
    a=render(f1,face='angry',**INK);b=render(f2,**INK);g=np.gradient;y,x=np.mgrid[0:H0,0:W0];ln=y-(H0*.50-(x-W0/2)*.16);im=np.where((ln<0)[...,None],np.roll(a,-int(H0*.26),0),np.roll(b,int(H0*.24),0));im[abs(ln)<13]=255;im[(abs(ln)>=13)&(abs(ln)<21)]=13;save(os.environ.get('OUT','.')+'/sd.png',im)
