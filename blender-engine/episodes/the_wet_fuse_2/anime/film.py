# THE WET FUSE, made new. python3 film.py strip out.jpg a b step cols W | film out.mp4 a b fps W
exec(open('hero.py',encoding='utf-8').read())
for _f in('a_cast.py','b_cast.py','c_cast.py','d_cast.py'):exec(open(_f,encoding='utf-8').read())
def avg(f,t,w=.12,lo=None,hi=None):return np.mean([A(f(cl(q,lo if lo is not None else -9,hi-.004 if hi is not None else 99)),float) for q in np.linspace(t-w,t+w,7)],0)
U=lambda t,a,b:cl((t-a)/(b-a))
J_=lambda nm,k:(lambda t:(lambda p:wb(nm,p)[k])(CP_(t) if nm=='C' else ZP_(t)))
Ch,Chd,Cp,Zh,Zhd,Zp=J_('C','ch'),J_('C','hc'),J_('C','hip'),J_('Z','ch'),J_('Z','hc'),J_('Z','hip')
MDP=lambda t:(Ch(t)+Zh(t)+Cp(t)+Zp(t))/4
orb=lambda m,d,az,el:A(m)+d*A([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])
CAMS=[]
def shot(a,b,**k):
    def d(f):CAMS.append((a,b,f,k));return f
    return d
exec(open('cams.py',encoding='utf-8').read())
CAMS.sort(key=lambda c:c[0])
def camat(t):
    for a,b,f,k in CAMS[::-1]:
        if t>=a-1e-6:return a,f(t),k
def shake(t):
    o=A([math.sin(t*2.1),0,math.sin(t*1.7+1)])*.007
    if 34.2<=t<34.6:return o*0
    for h,k in SHK:
        d=t-h
        if -1e-6<=d<.5:o=o+A([.5,.1,-.8])*k*math.exp(-d*9)*math.cos(d*44)
    return o
exec(open('fxf.py',encoding='utf-8').read())
for w in'CZ':FK[w]=[]
exec(open('faces_.py',encoding='utf-8').read())
def scene(t):
    a,(pos,look,fov,ro),k=camat(t);sh=shake(t)*k.get('shk',1.);S=dict(t=t,C=CP_(t),Z=ZP_(t),cam=(A(pos)+sh,A(look)+sh*.8,fov),roll=ro,side=k.get('side',-1),wet=WET[0]<=t<WET[1],nh=sum(t>=b for b in BT_),broke=t>=TKO,crk=t>=TPI,em=emberk(t),dC=0 if t<4.05 else 1 if t<9.6 else 2,dZ=(1,1) if t>=34.62 else (0,int(t>=22.2)),fC=facep('C',t),fZ=facep('Z',t),amb=k.get('amb',1.))
    if 34.2-1e-6<=t<34.56:S.update(s17(t));S['fC'],S['fZ']=facep('C',t),facep('Z',t)
    if k.get('only'):S['Z' if k['only']=='C' else 'C']=None
    S.update({q:v for q,v in k.items() if q in('light','top','deck')});S['fx']=FX_;return S
INKH=[(THK,(.55,.46),'#FACC15'),(TBL,(.48,.46),'#FB923C'),(TKN,(.52,.50),'#22D3EE'),(TUC,(.52,.44),'#FACC15')]
hx=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
def rays2(ctr,ac,seed,W,H,n=78):
    s=W/1080;su=CA.ImageSurface(CA.FORMAT_ARGB32,W,H);g=CA.Context(su);g.set_source_rgb(*hx('#F8F5EC'));g.paint();q=random.Random(seed);cx,cy=ctr[0]*W,ctr[1]*H;cols=(ac,'#0D0D12',ac,ac)
    for i in range(n):
        an_=2*math.pi*(i+q.random())/n;r=q.uniform(330,660)*s;w=q.uniform(.004,.022);Q=lambda R,a:(cx+math.cos(a)*R,cy+math.sin(a)*R*1.15);g.move_to(*Q(r,an_));g.line_to(*Q(2700*s,an_-w));g.line_to(*Q(2700*s,an_+w));g.close_path();g.set_source_rgb(*hx(cols[i%4]));g.fill()
    return np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4)[:,:,2::-1].astype(np.float32)
def frame_(t,W,H,ss=2):
    for h,ct,ac in INKH:
        if -.004<t-h<5/60-.004:   # one ink drawing, held for five frames
            S=scene(h+1/60);S['cam']=scene(h)['cam'];f,a=cutout(S,W,H,ss);L=(f@A([.299,.587,.114]))[...,None];r_,g_,b_=f[...,0],f[...,1],f[...,2];hot=(((r_>185)&(b_<110)&(g_>70)))[...,None];I_,P__=A([13.,13.,18.]),A([250.,248.,240.]);F_=np.where(L>118,P__,I_);F_=np.where(hot,A(hx(ac))*255,F_);return rays2(ct,ac,int(1000*h),W,H)*(1-a)+F_*a
    return render(scene(t),W,H,ss)
def warm():[(CP_(q),ZP_(q)) for q in(1.,20.,35.,37.,41.)]
def _sh(a):t,W,H,ss=a;im=np.clip(frame_(t,W,H,ss),0,255).astype(np.uint8)[...,::-1].copy();cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(0,0,0),4);cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(255,255,255),1);return im
if __name__=='__main__':
    import multiprocessing as mp
    a=sys.argv[1:];warm()
    if a[0]=='strip':
        o,x,y,st,n,W=a[1],*map(float,a[2:5]),int(a[5]),int(a[6]);ts=[float(q) for q in np.arange(x,y-1e-6,st)]
        with mp.get_context('fork').Pool(2) as p:T=p.map(_sh,[(t,W,W*16//9,2) for t in ts],chunksize=2)
        T+=[T[0]*0]*(-len(T)%n);cv2.imwrite(o,np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,90])
    elif a[0]=='film':
        o,x,y,fps,W=a[1],*map(float,a[2:5]),int(a[5]);H=W*16//9;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf',os.environ.get('CRF','9'),'-preset','fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE);ss=int(os.environ.get('SSB','2'))
        for i in range(int(round(x*fps)),int(round(y*fps))):p.stdin.write(np.clip(frame_(i/fps+1e-6,W,H,ss),0,255).astype(np.uint8).tobytes())
        p.stdin.close();p.wait()
