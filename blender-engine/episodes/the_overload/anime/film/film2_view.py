def bcam(t,mode='side'):
    k=kxf(min(t,36.7)) if t<37 else 0;b=bx(t);m=(k*.5+b*.5) if t<36.7 else b
    m=float(np.mean([ (kxf(min(q,36.7))+bx(q))/2 if t<36.7 else bx(q) for q in np.linspace(t-.35,t+.35,9)]));z=bz(t)*.9
    return ('set',(m,-5.0,1.35+z),(m,0,1.12+z),52,0) if mode=='side' else ('set',(m-1.6,-4.0,.7+z),(m,0,1.1+z),52,0)
def shotb(t,cam=None):
    m,pos,look,fov,ro=(cam or bcam)(t);S=dict(B=None,K=None,cam=(A(pos),A(look),fov),post=None,roll=ro,light=dict(sh=3.6),side=-1,shk=0.,amb=1.,ground=0,kair=1,beams=1.);S['B']=bb(t) if t>=T2A else body_('B',t);S['K']=(kb(t) if t<TLA else None);S['fx']=lambda *a:None;return S
def shootb(t,W,H,mode='side'):style.W0,style.H0=W,H;show.hold=lambda t:t;return render(lambda _:shotb(t,lambda q:bcam(q,mode)),t,ss=1,**INK)
def _sh1(a):t,W,H,mode=a;im=np.clip(shootb(t,W,H,mode),0,255).astype(np.uint8)[...,::-1].copy();h=im.shape[0];im=im[int(h*.20):int(h*.80)];cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(0,0,0),4);cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(255,255,255),1);return im
def main2(a):
    import multiprocessing as mp
    if a[0]=='check':
        for w in(a[1] if len(a)>1 else 'KB'):chk(w)
    elif a[0]=='bench':
        o,x,y,st,n=a[1],*map(float,a[2:5]),int(a[5]);mode=a[6] if len(a)>6 else 'side';W=int(a[7]) if len(a)>7 else 300;kb(6.);bb(6.);bx(6.)
        ts=list(np.arange(x,y-1e-6,st))
        with mp.get_context('fork').Pool(2) as p:T=p.map(_sh1,[(t,W,W*16//9,mode) for t in ts],chunksize=2)
        T+=[T[0]*0]*(-len(T)%n);cv2.imwrite(o,np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,88])
    elif a[0]=='strip':
        o,x,y,st,n=a[1],*map(float,a[2:5]),int(a[5]);W=int(a[6]) if len(a)>6 else 270;warm();ts=list(np.arange(x,y-1e-6,st))
        with mp.get_context('fork').Pool(2) as p:T=p.map(_sh2,[(t,W,W*16//9,2,(0.,1.)) for t in ts],chunksize=2)
        T+=[T[0]*0]*(-len(T)%n);cv2.imwrite(o,np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,90])
    elif a[0]=='film':
        o,x,y,fps,W=a[1],*map(float,a[2:5]),int(a[5]);H=W*16//9;warm();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE);ss=int(os.environ.get('SSB','2'))
        for i in range(int(round(x*fps)),int(round(y*fps))):p.stdin.write(np.clip(shootF(i/fps,W,H,ss),0,255).astype(np.uint8).tobytes())
        p.stdin.close();p.wait()
