# finishing. post.py frames <a> <b>  -> chunk files | post.py final <out.mp4> | post.py still <t> <out.png> [nocap]
import sys,os,subprocess,cv2,numpy as np,random,math
import cairocffi as CA
from show import *
import show,grade
from fps import EP,HERO_F
GR=float(EP.get('grade',0))   # brighter shadows for phones, never touches ink frames
SS=int(os.environ.get('SS',str(EP.get('supersample',3))));W=int(os.environ.get('WIDTH',EP.get('width',2160)));H=W*16//9;K=W/1080;HERO=HERO_F/FPS   # K: everything measured in pixels is multiplied by this   # Blender up to the middle of the debris wipe, the fast engine from there
# hit-stops: (first moment, frames, accent, where the lines point)
INKS=((2.70,2,'#FFFFFF',(.34,.40)),(4.90,2,'#FACC15',(.62,.36)),(8.30,2,'#FFFFFF',(.36,.40)),(26.60,2,'#FF6B00',(.24,.54)),(36.60,3,'#FACC15',(.52,.42)))
INKF={round(a*FPS)+k:(k if n==3 else (0,1)[k],ac,c) for a,n,ac,c in INKS for k in range(n)}
INKF.update({2398:(0,'#FACC15',(.70,.40)),2399:(0,'#FACC15',(.70,.40))})   # the sunlit white snap that feeds back into frame one
STOPS=tuple(h for h,_,_,_ in show.HITS if h>5 and min(abs(h-a) for a,_,_,_ in INKS)>.05)   # every other punch: the whole picture bites for two frames
show.HOLD=tuple(sorted([(round(a*FPS)/FPS,(round(a*FPS)+n)/FPS-.0005) for a,n,_,_ in INKS]+[(round(h*FPS)/FPS,(round(h*FPS)+2)/FPS-.0005) for h in STOPS]))
STOPF={round(h*FPS)+k for h in STOPS for k in(0,1)}
WHIP={}   # no smeared frames at all: speed is drawn with lines
ACCM=[MN[k] for k in('kvis','kvisw','kvo','kvow','kcr','kcrw','kteal') if k in MN]
def inkrender(t,k,ac):   # the same moment drawn as a manga panel: pure ink, pure paper, one accent
    n0=[0];w0=show.world
    def nw(fr,*a,**q):n0[0]=len(fr.L)
    show.world=nw
    try:fr,cam,lt,tex,S,G=setf(t)
    finally:show.world=w0
    paper={0:'#FFFFFF',1:'#0D0D12',2:ac}[k];fr.L=[m for m in fr.L if len(m.P)<60000];keep=MT[:];ink=lin('#0D0D12');wh=lin('#FFFFFF')
    for i in range(len(MT)):
        r=list(MT[i]);lum=sum(r[:3])
        if i in ACCM:r[:3]=lin(ac) if k!=2 else wh;r[6]=1
        elif i==MN['ink']:r[:3]=ink if k!=1 else wh
        else:
            if r[6]>.5:r[:3]=ink if lum<.4 else wh
            if k==1:r[0:3]=wh*.0+ink;r[3:6]=ink
            else:r[0:3]=wh;r[3:6]=ink
        r[7]=0;r[10]=1. if k==1 else 0;r[11]=0 if k==1 else r[11];r[12]=0;MT[i]=r
    lt=dict(lt,foglo=paper,foghi=paper,shadow=0,rimc='#FFFFFF' if k==1 else ac,rimk=1.,rim2c=ac,rim2k=1.,keyc='#ffffff',pts=[],inkw=.0062)
    tex=np.ascontiguousarray(np.repeat(np.where((tex.astype(int).sum(2)>330)[...,None],255,14),tex.shape[2],2).astype(np.uint8));F=fr.fx;keepf=[]
    for i,c in enumerate(F.C):
        c=np.array(c);l=c[:,:3].sum(1)/3;b=l>.55;dkk=l<.03;c[:,:3]=np.where(b[:,None],wh if k!=0 else lin(ac),lin(ac) if k!=2 else ink);c[dkk,:3]=ink if k!=1 else lin(ac)*.0+ink;c[:,3]=np.minimum(1,c[:,3]*1.3);F.C[i]=c if F.B[i].max(initial=0)==0 else c*A([1,1,1,0])
    try:im=draw(fr,cam,lt,tex,W,H,2)
    finally:MT[:]=keep
    return im
def rays(u,seed,k,ac,ct,n=110):
    s=CA.ImageSurface(CA.FORMAT_ARGB32,W,H);g=CA.Context(s);q=random.Random(seed);cx,cy=ct[0]*W,ct[1]*H;h=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5));dk=h('#0D0D12');cols={0:(dk,dk,h(ac)),1:((1,1,1),h(ac),(1,1,1)),2:(dk,(1,1,1),dk)}[k]
    for i in range(n):
        an=2*math.pi*(i+q.random())/n;r0=q.uniform(520,900)*K;w=q.uniform(.004,.020);p=lambda r,a:(cx+math.cos(a)*r,cy+math.sin(a)*r*1.15);g.move_to(*p(r0,an));g.line_to(*p(2600*K,an-w));g.line_to(*p(2600*K,an+w));g.close_path();g.set_source_rgb(*cols[i%3]);g.fill()
    o=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);al=o[:,:,3:4].astype(np.uint16);return ((u.astype(np.uint16)*(255-al)+o[:,:,2::-1].astype(np.uint16)*255)//255).clip(0,255).astype(np.uint8)
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);VG=cv2.resize((1-.22*np.clip((((xx-W/2)/(W*.80))**2+((yy-H*.47)/(H*.72))**2)-.35,0,1)),(W,H));VG8=cv2.merge([(VG*255).astype(np.uint8)]*3)
def finish(f,hero=True):
    t=f/FPS+1e-6
    if f in INKF:k,ac,ct=INKF[f];return rays(inkrender(t,k,ac),f,k,ac,ct)
    fn=f'hero/f{f:04d}.png'
    if hero and t<HERO and os.path.exists(fn):u=cv2.imread(fn)[:,:,::-1].copy()
    elif hero and t<HERO and os.environ.get('STRICT'):raise SystemExit(f'Blender frame {f} is missing')
    else:u=frame(t,W,H,SS)
    if GR>0:u=grade.apply(u,GR)
    u=cv2.multiply(u,VG8,scale=1/255)
    if f in WHIP:w=int(WHIP[f]*K)*2+1;u=cv2.blur(u,(w,1))
    return u
def enc(out,extra=()):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',*extra,out],stdin=subprocess.PIPE)
CH=60
if __name__=='__main__':
    m=sys.argv[1]
    if m=='frames':
        os.makedirs('chunks',exist_ok=True);a,b=int(sys.argv[2]),int(sys.argv[3]);rev=len(sys.argv)>4;R=list(range(a//CH,(b+CH-1)//CH));import time
        for c in (R[::-1] if rev else R):
            fn=f'chunks/c{c:03d}.mkv'
            if os.path.exists(fn) or os.path.exists(fn+'.lock'):continue
            open(fn+'.lock','w').close();z=time.time();p=enc(fn+'.tmp.mkv',('-c:v','libx264','-preset','ultrafast','-qp','3','-pix_fmt','yuv444p','-colorspace','bt709','-color_range','tv','-vf','scale=out_color_matrix=bt709:out_range=tv','-threads','1'))
            for f in range(c*CH,min(NF,(c+1)*CH)):p.stdin.write(finish(f).tobytes())
            p.stdin.close();assert p.wait()==0;os.rename(fn+'.tmp.mkv',fn);os.remove(fn+'.lock');print(c,round(time.time()-z,1),flush=True)
    elif m=='final':
        n=(NF+CH-1)//CH;open('chunks/list.txt','w').write(''.join(f"file 'c{c:03d}.mkv'\n" for c in range(n)));subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','chunks/list.txt','-i','audio/mix.wav','-vf','ass=cap.ass:fontsdir=.,format=yuv420p','-c:v','libx264','-preset','slow','-crf','14','-maxrate',f'{round(20*K*K)}M','-bufsize',f'{round(25*K*K)}M','-profile:v','high','-r',str(FPS),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-af','volume=-0.25dB','-c:a','aac','-aac_ms','0','-cutoff','18000','-b:a','320k','-movflags','+faststart','-t',str(DUR),sys.argv[2]],check=True)
    elif m=='still':cv2.imwrite(sys.argv[3],finish(round(float(sys.argv[2])*FPS))[:,:,::-1])
