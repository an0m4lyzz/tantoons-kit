# The Overload, anime look: every cut with its own camera. board.py strip <out.jpg> [cuts] | film <out.mp4> <fps>
import sys,os;sys.argv0=sys.argv;_a=sys.argv[:];sys.argv=['style.py','-'];sys.path.insert(0,os.getcwd())
import style;from style import *;sys.argv=_a
import subprocess
OLD=show.__dict__['shot'];SHOT0=[f for f in [OLD]][0]
R_='#DC2626';NV='#1f1a30';LV='#D8C7FF';W_='#ffffff';G_='#FACC15';IN='#0D0D12';OR='#FF6B00';BL='#1D4ED8';CR='#F7F1E3'
RED=(R_,(W_,'#7f1016',W_,G_,IN));VIO=(NV,(LV,'#4b3f69',W_,LV,IN));GOLD=(CR,(G_,IN,W_,R_,G_));BLUE=(BL,(W_,'#0f2f8f',W_,G_,IN));HOT=(IN,(OR,W_,G_,OR,'#5a1f00'))
C_=[]
def cutx(a,b,name,mode,anc,pos,look,fov,roll=0,to=None,**k):C_.append(dict(a=a,b=b,n=name,m=mode,anc=anc,p=pos,l=look,f=fov,r=roll,to=to or {},**k))
exec(open('cuts.py').read())
def where(S):
    X=lambda q:None if q is None else np.asarray(q['xf'][1],float)
    b,k=X(S['B']),X(S['K']);b=k if b is None else b;k=b if k is None else k;hd=lambda q,c:None if q is None else np.asarray(q['xf'][0])@rig.body(c,dict(q))['hc']+np.asarray(q['xf'][1])
    return dict(H=hd(S['B'],cast.BR),J=hd(S['K'],cast.KG),B=b,K=k,M=(b+k)/2,O=np.zeros(3),X=A([b[0],0,0]),Y=A([k[0],0,0]),Z=A([(b[0]+k[0])/2,0,0]))
def staged(c,t,cam2=None):
    def fn(_):
        S=SHOT0(t);o=where(S)[c['anc']];q=dict(c);u=(t-c['a'])/(c['b']-c['a']);u=u*u*(3-2*u) if c.get('ease') else u
        if cam2:q.update(cam2)
        P,L=A(q['p'],float),A(q['l'],float);T=q.get('to') or {}
        P=P+(A(T.get('p',P),float)-P)*u;L=L+(A(T.get('l',L),float)-L)*u;fv=q['f']+(T.get('f',q['f'])-q['f'])*u;ro=q['r']+(T.get('r',q['r'])-q['r'])*u
        if q.get('fix'):q['fix'](S,t)
        o=where(S)[q['anc']]
        S['cam']=(o+P,o+L,fv);S['roll']=ro
        if q.get('hide'):S['post']=None
        if q.get('hide')=='B':S['B']=None
        if q.get('hide')=='K':S['K']=None
        g=S['fx']
        def safe(*a):
            C.F.put(A([(0,0,-9.),(.01,0,-9.),(0,.01,-9.)]),np.r_[1.,1.,1.,.01],[(0,1,2)],0)
            try:g(*a)
            except TypeError:pass
        S['fx']=safe
        if q.get('nofx'):S['fx']=lambda *a:C.F.put(A([(0,0,-9.),(.01,0,-9.),(0,.01,-9.)]),np.r_[1.,1.,1.,.01],[(0,1,2)],0);S['beams']=0
        return S
    return fn
def paint(c,t,W,H,ss=2):
    style.W0,style.H0=W,H;m=c['m'];kw=dict(INK)
    if m=='old':return render(lambda _:SHOT0(t),t,ss=ss,**kw)
    if m=='set':return render(staged(c,t),t,ss=ss,face=c.get('face'),**kw)
    if m=='strip':
        a=render(staged(c,t),t,ss=ss,face=c.get('face'),**kw);b=render(staged(c,t,c['two']),t,ss=ss,face=c.get('face'),**kw);y,x=np.mgrid[0:H,0:W];ln=y-(H*.47-(x-W/2)*.16);im=np.where((ln<0)[...,None],np.roll(a,-int(H*.26),0),np.roll(b,int(H*.24),0));k=W/1080;im[abs(ln)<13*k]=255;im[(abs(ln)>=13*k)&(abs(ln)<21*k)]=13;return im
    s=style.W0/1080;def_=c.get('ctr',(.5,.42))
    if m=='dark' and c.get('split'):
        fK,aK=darken(cut(staged({**c,'hide':'B'},t),t=t,ss=ss,**kw),s,1);fB,aB=darken(cut(staged({**c,'hide':'K','nofx':1},t),t=t,ss=ss,**kw),s,0);bg=disc(def_,c['pal'],W,H,c.get('R',.52));bg=bg*(1-aK)+fK*aK;return bg*(1-aB)+fB*aB
    f,a=cut(staged(c,t),t=t,ss=ss,face=c.get('face'),**kw)
    if m=='speed':bg=rays2(def_,c['pal'],int(t*12),W,H);return bg*(1-a)+f*a
    if m=='dark':   # black shapes, only the heat burns
        f,a=darken((f,a),s,1);bg=disc(def_,c['pal'],W,H,c.get('R',.52));return bg*(1-a)+f*a
def darken(fa,s,heat):
    f,a=fa;lum=f.max(2);n=max(3,int(9*s))|1;h0=((f[...,0]>190)&(f[...,0]-f[...,2]>55)).astype(np.uint8)
    if not heat:h0[:]=0
    near=cv2.dilate(h0,np.ones((n,n),np.uint8))>0;hot=((h0>0)|(near&(f[...,0]>215)&(f[...,0]>=f[...,2]-4)))[...,None];d=np.full_like(f,16.);d=np.where((lum>(150 if heat else 249))[...,None]&~near[...,None],np.array([84,72,120.]),d);h=np.where((f[...,2]>150)[...,None],np.array([255,244,214.]),np.array([255,107,0.]));return np.where(hot,h,d),a
def rays2(ctr,pal,seed,W,H,n=140):
    s=W/1080;su=CA.ImageSurface(CA.FORMAT_ARGB32,W,H);g=CA.Context(su);g.set_source_rgb(*hx(pal[0]));g.paint();q=random.Random(seed);cx,cy=ctr[0]*W,ctr[1]*H
    for i in range(n):
        an=2*math.pi*(i+q.random())/n;r=q.uniform(260,640)*s;w=q.uniform(.004,.022);P=lambda R,a:(cx+math.cos(a)*R,cy+math.sin(a)*R*1.15);g.move_to(*P(r,an));g.line_to(*P(2700*s,an-w));g.line_to(*P(2700*s,an+w));g.close_path();g.set_source_rgb(*hx(pal[1][i%5]));g.fill()
    return np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].astype(np.float32)
def disc(ctr,pal,W,H,R):
    s=W/1080;su=CA.ImageSurface(CA.FORMAT_ARGB32,W,H);g=CA.Context(su);g.set_source_rgb(*hx(pal[0]));g.paint();cx,cy=ctr[0]*W,ctr[1]*H
    for i in range(34):
        an=2*math.pi*i/34;g.move_to(cx,cy);g.line_to(cx+2700*s*math.cos(an-.045),cy+2700*s*math.sin(an-.045));g.line_to(cx+2700*s*math.cos(an+.045),cy+2700*s*math.sin(an+.045));g.close_path();g.set_source_rgb(*hx(pal[1][0]));g.fill()
    g.arc(cx,cy,R*W,0,7);g.set_source_rgb(1,1,1);g.fill();return np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].astype(np.float32)
import post
def ink(c,t,k,ac,ct,W,H):
    post.W,post.H,post.K=W,H,W/1080;show.world=world0;q=dict(B=None,K=None,cam=None,fx=lambda *a:None,post=None,roll=0.,light={},side=-1,shk=0.,amb=0.,ground=1,kair=0,beams=0.);show.shot=lambda _:{**q,**staged({**c,'nofx':1},t)(t)};show.light=light0;show.facep=fp0
    for n in KEEP:setattr(show,n,NO)
    return post.rays(post.inkrender(t,k,ac),int(t*60),k,ac,ct)
def pic(t,W,H,fps):
    for a,n,ac,ct in post.INKS:
        i=int(math.floor((t-a)*fps+1e-3))
        if 0<=i<(2 if a>36 else 1):return ink(at(a+.004),a+.004,i,ac,(.5,.42),W,H)
    return paint(at(t),t,W,H,int(os.environ.get('SSB','2')))
def at(t):return [c for c in C_ if t>=c['a']-1e-6][-1]
if __name__=='__main__':
    if sys.argv[1]=='strip':
        W,H=270,480;cs=C_ if len(sys.argv)<4 else [C_[int(i)] for i in sys.argv[3].split(',')];n=min(8,len(cs)*2);U=(.2,.8) if len(sys.argv)<5 else tuple(float(v) for v in sys.argv[4].split(','));T=[]
        for c in cs:
            for u in U:
                t=c.get('key',c['a'])if False else c['a']+(c['b']-c['a'])*u;im=np.clip(paint(c,t,W,H),0,255).astype(np.uint8)[...,::-1].copy();cv2.putText(im,f"{C_.index(c)} {t:.2f}",(6,22),0,.6,(0,0,0),4);cv2.putText(im,f"{C_.index(c)} {t:.2f}",(6,22),0,.6,(255,255,255),1);T.append(im)
        T+=[np.zeros_like(T[0])]*(-len(T)%n);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,88])
    else:
        fps=float(sys.argv[3]);W,H=720,1280;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE);a,b=(0,40) if len(sys.argv)<6 else map(float,sys.argv[4:6])
        for i in range(int(round(a*fps)),int(round(b*fps))):t=i/fps+1e-6;p.stdin.write(np.clip(pic(t,W,H,fps),0,255).astype(np.uint8).tobytes())
        p.stdin.close();p.wait()
