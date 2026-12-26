# finishing: glow, crisp upscale, impact flashes, speed lines, captions, sound.  post.py <out.mp4> | post.py --still f1,f2,...
import cv2,numpy as np,subprocess,sys,os,math,random
try:import cairocffi as C
except (ImportError,OSError):import cairo as C   # Windows: pycairo brings its own cairo
FF=os.environ.get('FFMPEG','ffmpeg')
NF=int(os.environ.get('NF','2340'));W,H=1080,1920
F_=lambda t:int(math.floor(t*30+1e-6))+1
G0=lambda t:int(round(t*30))
FL={};TINT={}
def flash(f0,L,c):
    for k,m in enumerate(L):
        if m>FL.get(f0+k,0):FL[f0+k]=m;TINT[f0+k]=c
for t_,a,c in((4.33,.22,(255,236,190)),(9.34,.18,(255,190,200)),(10.18,.50,(255,214,220)),(13.50,.42,(255,236,190)),(16.06,.10,(255,236,190)),(19.22,.18,(255,240,200)),(20.52,.14,(255,240,200)),(23.80,.42,(255,248,232)),(34.31,.42,(255,246,214)),(39.62,.30,(255,240,200)),(41.22,.14,(255,240,200)),(43.70,.16,(255,240,200)),(52.40,.24,(255,244,214)),(53.35,.10,(255,240,200)),(53.80,.10,(255,240,200)),(54.28,.10,(255,240,200)),(54.95,.28,(255,244,214)),(55.40,.28,(255,226,226)),(50.88,.12,(255,200,210)),(56.42,.14,(255,240,200)),(57.02,.16,(255,240,200)),(57.64,.16,(255,240,200)),(58.04,.12,(255,210,214)),(64.0,.14,(255,200,210)),(68.47,.34,(255,236,214)),(69.95,.30,(255,246,214)),(70.62,.16,(255,246,214)),(73.52,.46,(255,250,236)),(76.92,.12,(255,246,214))):flash(F_(t_),(a,a*.5,a*.2),c)
flash(1140,(1.,.80,.55,.34,.18,.08),(255,248,224))           # the detonation after the silence
flash(675,(.62,.38,.20,.08),(255,226,232));flash(1838,(.46,.24,.10),(255,250,236));flash(2143,(.18,.08),(255,250,224))   # after each ink hit
for f0 in(1291,1421):flash(f0,(1.,1.,1.,1.),(255,255,255))   # white flashes in and out of the rewind
MEMO=(1293,1423);SPL=(1755,1836)
WHIP={};WV={}
for t_,L_ in((14.90,(8,18,26)),(15.0,(18,10,5)),(16.44,(10,22)),(16.5,(14,6)),(18.34,(10,22)),(18.4,(14,6)),(64.84,(10,22)),(64.9,(16,8)),(23.27,(10,8,6,5,5,5,5,5,5,5,6,7,8,8,7)),(39.07,(8,14,18,20,20,18,14,10,7,4)),(43.04,(8,18)),(44.33,(10,22)),(45.84,(10,22)),(47.36,(10,22))):
    for k,w_ in enumerate(L_):WHIP[G0(t_)+k]=w_
for t_,L_ in((52.70,(4,7,11,16,22,28,32,34)),(52.97,(20,10,4)),(71.5,(3,6,8,9,9,8,7,6,5,4)),(73.2,(8,10,12,14,14,12,10,8,6))):
    for k,w_ in enumerate(L_):WV[G0(t_)+k]=w_
ZOOM={}
for t_,L_ in((22.27,(.02,.04,.06)),(38.0,(.10,.08,.06,.045,.03,.018,.01)),(51.33,(.03,.05,.05,.03)),(68.5,(.05,.035,.02,.01)),(4.05,(.05,.03,.015)),(35.2,(.03,.02,.015)),(36.55,(.02,.03,.04,.05,.05)),(73.53,(.07,.045,.025,.01))):
    for k,z_ in enumerate(L_):ZOOM[G0(t_)+k]=z_
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);v=1-.20*np.clip((((xx-W/2)/(W*.80))**2+((yy-H/2)/(H*.74))**2)-.35,0,1);VG=cv2.resize(v,(W,H));VG8=cv2.merge([(VG*255).astype(np.uint8)]*3)
v=1-.62*np.clip((((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.66))**2)-.30,0,1);v=cv2.resize(v,(W,H));sl=np.where((np.arange(H)//3)%2==0,1.,.88)[:,None];MV8=(np.clip(v*sl,0,1)[...,None]*np.array([.62,.86,1.])*255).astype(np.uint8)   # amber scanlines, bgr
# hit-stop: the frame holds while ink and light swap places
HOLD={};INKF={};ACC={}
for b_,n,src_,ac in((672,3,673,(244,63,94)),(1836,2,1837,(250,204,21)),(2139,4,2140,(250,204,21))):
    for k in range(n):HOLD[b_+k]=src_;INKF[b_+k]=(0,1,2,0)[k] if n>=3 else (0,1)[k];ACC[b_+k]=ac;FL.pop(b_+k,None)
CENT={672:(.60,.52),1836:(.5,.42),2139:(.40,.42)}
LINES=((3.45,4.0,(.5,.5)),(13.58,13.85,(.5,.5)),(22.50,22.80,(.55,.45)),(23.83,24.12,(.6,.45)),(38.03,38.45,(.5,.45)),(52.43,52.62,(.5,.5)),(61.30,61.60,(.5,.42)),(68.52,68.80,(.4,.45)),(71.45,71.95,(.5,.4)),(73.55,73.85,(.5,.5)))
INK_=np.array([18,13,13]);GOLDB=np.array([21,204,250])
def rays(u,f,b_):   # manga speed lines closing in on the point of impact
    cx,cy=CENT[b_];s=C.ImageSurface(C.FORMAT_ARGB32,W,H);g=C.Context(s);q=random.Random(f);dark=(f-b_)%2==0;ko=b_==2139
    for i in range(96 if ko else 70):
        an=q.uniform(0,2*math.pi);r0=q.uniform(430,760);dx,dy=math.cos(an),math.sin(an);w=q.uniform(8,30);g.move_to(cx*W+dx*r0,cy*H+dy*r0*1.25);g.line_to(cx*W+dx*1700-dy*w,cy*H+dy*2100+dx*w);g.line_to(cx*W+dx*1700+dy*w,cy*H+dy*2100-dx*w);g.close_path();g.set_source_rgba(*((.980,.800,.082) if ko and i%3==0 and INKF[f]!=2 else (.051,.051,.071) if dark or INKF[f]==2 else (1,1,1)),1.);g.fill()
    o=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);al=cv2.merge([255-o[:,:,3]]*3);return cv2.add(cv2.multiply(u,al,scale=1/255),o[:,:,:3].copy())
def up(i):
    u=cv2.resize(i,(W,H),interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(u,1.45,cv2.GaussianBlur(u,(0,0),1.6),-.45,0)
def bloom(i,k):
    sm=cv2.resize(i,(360,640),interpolation=cv2.INTER_AREA);hs=sm.max(2);sat=hs.astype(np.int16)-sm.min(2);m=np.clip((hs.astype(np.int16)-210)*5,0,255);wh=np.clip((sat-70)*4,0,255);mk=(m*np.maximum(wh,40)//255).astype(np.uint8);g=cv2.multiply(sm,cv2.merge([mk]*3),scale=1/255);return cv2.multiply(cv2.resize(cv2.addWeighted(cv2.GaussianBlur(g,(0,0),4),.55,cv2.GaussianBlur(g,(0,0),15),.60,0),(W,H),interpolation=cv2.INTER_LINEAR),1,scale=k)
def split(f):   # Jax on the left, Aurelius on the right, a slanted ink line between them
    a=cv2.imread(f'out/f{f:04d}.png');b=cv2.imread(f'outB/f{f:04d}.png');a=cv2.add(up(a),bloom(a,.14));b=cv2.add(up(b),bloom(b,.14));k=f-SPL[0];s=max(0,1-(k+1)/5)**2;ln=8*math.sin(k*2.1)*(.4+.6*k/80);sl_=.10
    sh=lambda im,dx,dy:cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REFLECT);A_=sh(a,-W*.25+20-s*W*.6+ln*.4,ln*.5);B_=sh(b,W*.25-20+s*W*.6-ln*.4,-ln*.5)
    su=C.ImageSurface(C.FORMAT_A8,W,H);g=C.Context(su);x0,x1=W/2+H*sl_/2,W/2-H*sl_/2;g.move_to(0,0);g.line_to(x0,0);g.line_to(x1,H);g.line_to(0,H);g.close_path();g.set_source_rgba(0,0,0,1);g.fill();m=np.frombuffer(su.get_data(),np.uint8).reshape(H,su.get_stride())[:,:W];m3=cv2.merge([m]*3);u=cv2.add(cv2.multiply(A_,m3,scale=1/255),cv2.multiply(B_,255-m3,scale=1/255))
    su=C.ImageSurface(C.FORMAT_ARGB32,W,H);g=C.Context(su);w=15+5*math.sin(k*.9);g.set_line_width(w+12);g.set_source_rgba(1,1,1,1);g.move_to(x0,-20);g.line_to(x1,H+20);g.stroke();g.set_line_width(w);g.set_source_rgba(.05,.05,.07,1);g.move_to(x0,-20);g.line_to(x1,H+20);g.stroke()
    if k>72:   # the pane starts to give
        q=random.Random(2);c_=(k-72)/9
        for i in range(16):
            an=q.uniform(0,6.28);x,y=W*.5,H*.42;g.move_to(x,y)
            for j in range(5):x+=math.cos(an+q.uniform(-.4,.4))*170*c_;y+=math.sin(an+q.uniform(-.4,.4))*230*c_;g.line_to(x,y)
            g.set_line_width(5);g.set_source_rgba(1,1,1,.95);g.stroke()
    o=np.frombuffer(su.get_data(),np.uint8).reshape(H,W,4);return cv2.add(cv2.multiply(u,cv2.merge([255-o[:,:,3]]*3),scale=1/255),o[:,:,:3].copy())
_pane=[None]
def fly(u,f):   # the split screen breaks like glass and the pieces fly past the lens
    k=f-1838
    if not 0<=k<9:return u
    if _pane[0] is None:_pane[0]=split(1835)
    q=random.Random(6);cx,cy=W*.5,H*.42;n=15;P=[]
    for i in range(n):a=2*math.pi*i/n+q.uniform(-.12,.12);P.append((a,q.uniform(260,420)))
    o=u.copy();e=(k+1)/9
    for ring in(1,0):
        for i in range(n):
            a0,r0=P[i];a1,r1=P[(i+1)%n];a1=a1 if a1>a0 else a1+2*math.pi;R2=2300;T_=[(cx+math.cos(a0)*r0,cy+math.sin(a0)*r0),(cx+math.cos(a1)*r1,cy+math.sin(a1)*r1)];poly=[(cx,cy)]+T_ if ring==0 else [T_[0],(cx+math.cos(a0)*R2,cy+math.sin(a0)*R2),(cx+math.cos(a1)*R2,cy+math.sin(a1)*R2),T_[1]];am=(a0+a1)/2;d=(1500+500*q.random())*e**1.15;z=1+1.1*e*(1 if ring==0 else .6);rot=q.uniform(-50,50)*e;px,py=np.mean(poly,0) if ring==0 else (cx+math.cos(am)*700,cy+math.sin(am)*700);M=cv2.getRotationMatrix2D((px,py),rot,z);M[0,2]+=math.cos(am)*d;M[1,2]+=math.sin(am)*d;pts=(np.array(poly)@M[:,:2].T+M[:,2]);mk=np.zeros((H,W),np.uint8);pi_=np.round(np.clip(pts,-9000,9000)*16).astype(np.int32);cv2.fillConvexPoly(mk,pi_,255,cv2.LINE_AA,4)
            if not mk.any():continue
            im=cv2.warpAffine(_pane[0],M,(W,H),borderMode=cv2.BORDER_REFLECT);m3=cv2.merge([mk]*3);o=cv2.add(cv2.multiply(im,m3,scale=1/255),cv2.multiply(o,255-m3,scale=1/255));cv2.polylines(o,[pi_],True,(255,255,255),5,cv2.LINE_AA,4)
    return o
def speed(img,f):
    t=f/30
    for a,b,(cx,cy) in LINES:
        if a<=t<b:
            s=C.ImageSurface(C.FORMAT_ARGB32,W,H);g=C.Context(s);q=random.Random(f//2);k=math.sin(math.pi*min(1,(t-a)/(b-a)*.9+.1))
            for i in range(46):
                an=q.uniform(0,2*math.pi);r0=q.uniform(620,900);dx,dy=math.cos(an),math.sin(an);x0,y0=cx*W+dx*r0*.75,cy*H+dy*r0*1.25;w=q.uniform(5,17);g.move_to(x0,y0);g.line_to(cx*W+dx*1600-dy*w,cy*H+dy*1900+dx*w);g.line_to(cx*W+dx*1600+dy*w,cy*H+dy*1900-dx*w);g.close_path();g.set_source_rgba(1,1,1,.75*k);g.fill()
            o=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);al=cv2.merge([255-o[:,:,3]]*3);return cv2.add(cv2.multiply(img,al,scale=1/255),o[:,:,:3].copy())
    return img
def grade(f,src='out'):
    if SPL[0]<=f<SPL[1] and src=='out':u=split(f)
    else:i=cv2.imread(f'{src}/f{HOLD.get(f,f):04d}.png');u=up(i) if f in INKF else cv2.add(up(i),bloom(i,.16 if f<1140 or f>2250 else .07 if 2143<=f<2165 else .13))
    if MEMO[0]<=f<MEMO[1]:u=cv2.multiply(u,MV8,scale=1/235)
    elif f not in INKF:u=cv2.multiply(u,VG8,scale=1/255)
    u=speed(u,f)
    if WHIP.get(f,0)>0:w=WHIP[f]*2+1;u=cv2.blur(u,(w*3,1))
    if WV.get(f,0)>0:w=WV[f]*2+1;u=cv2.blur(u,(1,w*3))
    if f in ZOOM:   # radial smear
        o=u;acc=u.astype(np.uint16);n=14
        for k in range(1,n):z=1+ZOOM[f]*k/(n-1)*1.6;M=np.float32([[z,0,W/2*(1-z)],[0,z,H*.44*(1-z)]]);acc+=cv2.warpAffine(o,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        u=(acc//n).astype(np.uint8)
    if f in INKF:
        y=cv2.cvtColor(u,cv2.COLOR_BGR2GRAY);y=cv2.GaussianBlur(y,(0,0),1.3);th=int(np.percentile(y[::8,::8],44));y=np.clip((y.astype(np.int16)-th)*16+128,0,255).astype(np.uint8);k=INKF[f];b_=max(x for x in CENT if x<=f)   # razor sharp: ink, paper, one accent
        if k==1:y=255-y
        li=np.array(ACC[f][::-1]) if k==2 else np.array([255,255,255]);u=cv2.merge([cv2.LUT(y,(INK_[c]+(li[c]-INK_[c])*np.arange(256)/255).astype(np.uint8)) for c in range(3)])
        u=rays(u,f,b_)
    u=fly(u,f)
    if f in FL:a=FL[f];u=cv2.addWeighted(u,1-a,np.full_like(u,TINT.get(f,(255,255,255))[::-1]),a,0)
    return u
if __name__=='__main__':
    if sys.argv[1]=='--still':
        os.makedirs('st',exist_ok=True)
        for f in map(int,sys.argv[2].split(',')):
            cv2.imwrite(f'st/a.png',grade(f,sys.argv[3] if len(sys.argv)>3 else 'out'));subprocess.run([FF,'-v','error','-y','-loop','1','-t','0.04','-i','st/a.png','-vf',f'setpts=PTS+{f/30}/TB,ass=cap.ass:fontsdir=.','-frames:v','1',f'st/f{f:04d}.png'],check=True)
        os.remove('st/a.png')
    else:
        p=subprocess.Popen([FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','audio/mix.wav','-vf','ass=cap.ass:fontsdir=.,format=yuv420p','-c:v','libx264','-preset','medium','-b:v','13M','-maxrate','20M','-bufsize','28M','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-movflags','+faststart','-t',f'{NF/30:.4f}',sys.argv[1]],stdin=subprocess.PIPE)
        for f in range(NF):p.stdin.write(cv2.cvtColor(grade(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();rc=p.wait();print('exit',rc);sys.exit(rc)
