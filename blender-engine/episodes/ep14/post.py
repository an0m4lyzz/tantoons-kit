# finishing: glow, crisp upscale, impact flashes, speed lines, captions, sound.  post.py <out.mp4> | post.py --still f1,f2,...
import cv2,numpy as np,subprocess,sys,os,math,random
import cairocffi as C
NF=1491;W,H=1080,1920
F_=lambda t:int(math.floor(t*30+1e-6))+1
FL={};TINT={}
for t_,a,c in((1.80,.16,(215,240,255)),(4.82,.26,(222,236,255)),(5.74,.22,(222,236,255)),(22.54,.34,(255,232,190)),(25.00,.24,(255,220,170)),(27.79,.12,(255,150,160)),(28.62,.20,(255,205,140)),(29.67,.42,(255,246,220)),(34.62,.16,(255,240,200)),(35.62,.32,(255,244,214)),(38.40,.36,(255,244,214)),(39.62,.34,(255,244,214)),(42.45,.30,(255,240,214))):
    f0=F_(t_)
    for k,m in enumerate((1.,.5,.2)):FL[f0+k]=max(a*m,FL.get(f0+k,0));TINT[f0+k]=c
for t_,c in((9.78,(214,246,255)),(33.58,(255,248,224)),(40.95,(255,240,208)),(41.95,(255,236,200))):   # the flash that follows each ink hit
    f0=F_(t_)+(3 if t_==40.95 else 2)
    for k,m in enumerate((.72,.46,.26,.12)):FL[f0+k]=m;TINT[f0+k]=c
WHIP={}
for t_,L_ in((12.36,(8,18)),(26.04,(10,22)),(39.88,(8,18)),(41.20,(6,12,14,12,12,14,12,8))):
    for k,w_ in enumerate(L_):WHIP[F_(t_)+k]=w_
ZOOM={F_(3.36)+k:.020+.016*k for k in range(10)};ZOOM.update({F_(3.70)+k:.13-.016*k for k in range(8)})
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);v=1-.30*np.clip((((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.72))**2)-.35,0,1);VG=cv2.resize(v,(W,H));VG8=cv2.merge([(VG*255).astype(np.uint8)]*3)
# hit-stop: the frame holds while ink and light swap places
HOLD={};INKF={};ACC={}
for t_,n,ac in((9.78,2,(56,189,248)),(33.58,2,(255,196,48)),(40.95,3,(255,122,0)),(41.95,2,(255,122,0))):
    b_=F_(t_)
    for k in range(n):HOLD[b_+k]=b_+(1 if t_!=33.58 else 1);INKF[b_+k]=(0,1,2)[k] if n==3 else (0,2)[k];ACC[b_+k]=ac;FL.pop(b_+k,None)
LINES=((8.36,8.72,(.5,.42)),(9.84,10.0,(.5,.45)),(22.55,22.80,(.5,.55)),(25.0,25.35,(.5,.5)),(35.64,36.15,(.5,.5)),(38.42,38.62,(.5,.45)),(39.24,39.92,(.5,.4)),(39.97,40.92,(.5,.42)),(41.18,41.90,(.5,.45)),(42.0,42.44,(.5,.45)))
DROPS=((4.55,6.60,5,1),(6.95,8.02,6,2),(16.55,19.5,5,3),(44.60,49.70,6,4))   # beads of rain on the lens
def lens(u,f):
    t=f/30
    for a_,b_,n,sd in DROPS:
        if a_<=t<b_:
            q=random.Random(sd);o=u.copy()
            for i in range(n):
                t0=a_+q.uniform(-.8,(b_-a_)*.75);x=q.uniform(.92,.97) if sd==4 else q.choice((q.uniform(.03,.12),q.uniform(.88,.97)));y=q.uniform(.05,.55) if .2<x<.8 else q.uniform(.05,.9);r=q.uniform(16,40);sp=q.uniform(20,130);s=t-t0
                if .2<x<.8:y*=.16;r*=.7
                if s<0:continue
                k=min(1,s/.10);wob=1+.10*math.sin(s*30)*math.exp(-s*6);cy=int(y*H+sp*max(0,s-.25)**1.4);cx=int(x*W+6*math.sin(s*4+i));rx,ry=int(r*k*wob)+1,int(r*1.22*k/wob)+1
                if cy+ry>=H or cy-ry<0 or cx-rx<0 or cx+rx>=W:continue
                sx,sy=max(rx*5,40),max(ry*5,50);X0,Y0=min(max(0,cx-sx),W-2*sx-1),min(max(0,cy-sy),H-2*sy-1);src=o[Y0:Y0+2*sy,X0:X0+2*sx];pat=cv2.flip(cv2.resize(src,(2*rx,2*ry),interpolation=cv2.INTER_AREA),-1);yy_,xx_=np.mgrid[-ry:ry,-rx:rx];d=np.sqrt((xx_/rx)**2+(yy_/ry)**2);m=np.clip((1-d)*rx/2.2,0,1)[...,None];sh=(1.10-.55*np.clip((d-.55)/.45,0,1)*(yy_<0)+.28*np.clip((d-.6)/.4,0,1)*(yy_>0))[...,None];hl=np.exp(-(((xx_/rx+.36)**2+(yy_/ry+.42)**2)/.022))[...,None]*200;p_=np.clip(pat*sh+hl+8,0,255);roi=u[cy-ry:cy+ry,cx-rx:cx+rx];roi[:]=(roi*(1-m)+p_*m).astype(np.uint8)
    return u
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
    i=cv2.imread(f'{src}/f{HOLD.get(f,f):04d}.png');sm=cv2.resize(i,(360,640),interpolation=cv2.INTER_AREA);hs=sm.max(2);sat=hs.astype(np.int16)-sm.min(2);m=np.clip((hs.astype(np.int16)-205)*5,0,255);wh=np.clip((sat-70)*4,0,255);mk=(m*np.maximum(wh,60)//255).astype(np.uint8)
    g=cv2.multiply(sm,cv2.merge([mk]*3),scale=1/255);b=cv2.addWeighted(cv2.GaussianBlur(g,(0,0),4),.55,cv2.GaussianBlur(g,(0,0),15),.60,0)
    u=cv2.resize(i,(W,H),interpolation=cv2.INTER_LANCZOS4);u=cv2.addWeighted(u,1.45,cv2.GaussianBlur(u,(0,0),1.6),-.45,0);u=cv2.addWeighted(u,1,cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),.26 if f<865 else .07 if f<1260 else .15,0)
    u=cv2.multiply(u,VG8,scale=1/255);u=speed(u,f)
    u=lens(u,f)
    if WHIP.get(f,0)>0:w=WHIP[f]*2+1;u=cv2.blur(u,(w*3,1))
    if f in ZOOM:   # pulled back in time: radial smear
        o=u;acc=u.astype(np.uint16);n=16
        for k in range(1,n):z=1+ZOOM[f]*k/ (n-1)*1.6;M=np.float32([[z,0,W/2*(1-z)],[0,z,H*.42*(1-z)]]);acc+=cv2.warpAffine(o,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        u=(acc//n).astype(np.uint8);
    if f in INKF:
        y=cv2.cvtColor(u,cv2.COLOR_BGR2GRAY);y=cv2.GaussianBlur(y,(0,0),1.4);th=int(np.percentile(y[::8,::8],46));y=np.clip((y.astype(np.int16)-th)*8+128,0,255).astype(np.uint8);k=INKF[f]
        if k==1:u=cv2.merge([255-cv2.multiply(y,1,scale=.47)*0-(y//1)]*3) if 0 else cv2.merge([cv2.LUT(255-y,np.arange(256,dtype=np.uint8)),cv2.LUT(255-y,np.arange(256,dtype=np.uint8)),cv2.LUT(255-y,np.arange(256,dtype=np.uint8))])
        elif k==2:r_,g_,b_=ACC[f];u=cv2.merge([cv2.multiply(y,1,scale=b_/255),cv2.multiply(y,1,scale=g_/255),cv2.multiply(y,1,scale=r_/255)])
        else:u=cv2.merge([y]*3)
    if f in FL:a=FL[f];u=cv2.addWeighted(u,1-a,np.full_like(u,TINT.get(f,(255,255,255))[::-1]),a,0)
    return u
if __name__=='__main__':
    if sys.argv[1]=='--still':
        os.makedirs('st',exist_ok=True)
        for f in map(int,sys.argv[2].split(',')):
            cv2.imwrite(f'st/a.png',grade(f,sys.argv[3] if len(sys.argv)>3 else 'out'));subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','0.04','-i','st/a.png','-vf',f'setpts=PTS+{f/30}/TB,ass=cap.ass:fontsdir=.','-frames:v','1',f'st/f{f:04d}.png'],check=True)
        os.remove('st/a.png')
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','audio/mix.wav','-vf','ass=cap.ass:fontsdir=.,format=yuv420p','-c:v','libx264','-preset','medium','-b:v','15M','-maxrate','22M','-bufsize','30M','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-movflags','+faststart','-t','49.7',sys.argv[1]],stdin=subprocess.PIPE)
        for f in range(NF):p.stdin.write(cv2.cvtColor(grade(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();print('exit',p.wait())
