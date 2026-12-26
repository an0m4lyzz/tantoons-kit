# finishing: glow, crisp upscale, impact flashes, speed lines, captions, sound.  post.py <out.mp4> | post.py --still f1,f2,...
import cv2,numpy as np,subprocess,sys,os,math,random
import cairocffi as C
NF=1290;W,H=1080,1920
F_=lambda t:int(math.floor(t*30+1e-6))+1
FL={};TINT={}
for t_,a,c in((.16,.16,(215,255,235)),(.64,.35,(235,255,245)),(1.62,.22,(215,255,235)),(1.90,.22,(215,255,235)),(3.47,.30,(215,255,235)),(5.02,.18,(255,244,220)),(8.62,.55,(255,246,226)),(12.48,.40,(255,246,226)),(13.75,.45,(255,246,226)),(15.74,.22,(200,255,228)),(16.02,.22,(200,255,228)),(17.08,.30,(200,255,228)),(17.48,.30,(200,255,228)),(18.72,.28,(230,255,240)),(19.02,.28,(230,255,240)),(23.22,.70,(190,255,226)),(24.59,.75,(205,255,232)),(24.95,.75,(205,255,232)),(29.05,.50,(225,255,240)),(36.42,.85,(235,255,248)),(36.95,.70,(255,255,255)),(38.72,.75,(255,250,238)),(41.92,.35,(200,255,228))):
    f0=F_(t_)
    for k,m in enumerate((1.,.5,.2)):FL[f0+k]=max(a*m,FL.get(f0+k,0));TINT[f0+k]=c
for k,a in enumerate((1.,1.,.96,.80,.42,.16)):FL[F_(3.95)-1+k]=a;TINT[F_(3.95)-1+k]=(255,255,255)   # time jump: four white frames, then clear
for t_ in(25.60,25.96,26.28,26.60,26.94):FL[F_(t_)]=.26;FL[F_(t_)+1]=.10;TINT[F_(t_)]=TINT[F_(t_)+1]=(215,255,236)
FL[F_(25.90)]=.3;TINT[F_(25.90)]=(215,255,236)
for f in range(F_(27.90),F_(28.40)):FL[f]=((f-F_(27.90)+1)/(F_(28.40)-F_(27.90)))**1.5;TINT[f]=(247,255,251)   # the arena turns white
for k in range(9):FL[F_(28.40)+k]=(1.,1.,.96,.84,.66,.48,.30,.16,.07)[k];TINT[F_(28.40)+k]=(247,255,251)
for f in range(F_(29.52),F_(29.95)):FL[f]=((f-F_(29.52)+1)/(F_(29.95)-F_(29.52)))**1.4*.97;TINT[f]=(240,255,248)
for k in range(8):FL[F_(29.95)+k]=.92*(1-k/8)**1.3;TINT[F_(29.95)+k]=(248,255,250)
WHIP={F_(38.30)+k:w for k,w in enumerate((0,8,20,34,42,44,40,30,18,8))}
for t_ in(25.96,26.28,26.60,26.94,27.20):
    for k,w in enumerate((26,14)):WHIP[F_(t_)-2+k]=(14,26)[k]
ZOOM={F_(3.95)-7+k:.02+.028*k for k in range(6)}
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);v=1-.30*np.clip((((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.72))**2)-.35,0,1);VG=cv2.resize(v,(W,H));VG8=cv2.merge([(VG*255).astype(np.uint8)]*3)
# hit-stop: the frame holds while ink and light swap places
HOLD={};INKF={}
for t_,n in((8.62,2),(36.42,2),(36.95,3),(38.72,3)):
    b=F_(t_)+(1 if t_ in(8.62,36.42) else 0)
    for k in range(n):HOLD[b+k]=b;INKF[b+k]=k if n==3 else 0
    for k in range(n):FL.pop(b+k,None)
LINES=((.0,.60,(.5,.40)),(6.66,7.04,(.6,.42)),(8.64,8.95,(.5,.42)),(12.50,12.80,(.5,.42)),(17.10,17.36,(.5,.4)),(17.50,17.76,(.5,.4)),(25.62,25.94,(.5,.45)),(25.97,26.27,(.42,.42)),(26.30,26.59,(.5,.45)),(26.61,26.93,(.55,.5)),(.66,1.33,(.5,.48)),(36.0,36.40,(.6,.42)),(36.97,37.45,(.5,.48)),(37.52,38.25,(.5,.38)),(41.93,42.3,(.5,.40)))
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
    u=cv2.resize(i,(W,H),interpolation=cv2.INTER_LANCZOS4);u=cv2.addWeighted(u,1.45,cv2.GaussianBlur(u,(0,0),1.6),-.45,0);u=cv2.addWeighted(u,1,cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),.34 if 696<=f<=898 else .17,0)
    u=cv2.multiply(u,VG8,scale=1/255);u=speed(u,f)
    if WHIP.get(f,0)>0:w=WHIP[f]*2+1;u=cv2.blur(u,(w*3,1))
    if f in ZOOM:   # pulled back in time: radial smear
        o=u;acc=u.astype(np.uint16);n=16
        for k in range(1,n):z=1+ZOOM[f]*k/ (n-1)*1.6;M=np.float32([[z,0,W/2*(1-z)],[0,z,H*.42*(1-z)]]);acc+=cv2.warpAffine(o,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        u=(acc//n).astype(np.uint8);g_=cv2.cvtColor(u,cv2.COLOR_BGR2GRAY);u=cv2.addWeighted(u,.45,cv2.merge([g_]*3),.55,0)
    if f in INKF:
        y=cv2.cvtColor(u,cv2.COLOR_BGR2GRAY);y=cv2.GaussianBlur(y,(0,0),1.4);th=int(np.percentile(y[::8,::8],46));y=np.clip((y.astype(np.int16)-th)*8+128,0,255).astype(np.uint8);k=INKF[f]
        if k==1:u=cv2.merge([255-cv2.multiply(y,1,scale=.47)*0-(y//1)]*3) if 0 else cv2.merge([cv2.LUT(255-y,np.arange(256,dtype=np.uint8)),cv2.LUT(255-y,np.arange(256,dtype=np.uint8)),cv2.LUT(255-y,np.arange(256,dtype=np.uint8))])
        elif k==2:u=cv2.merge([cv2.add(cv2.multiply(y,1,scale=.52),20),y,cv2.multiply(y,1,scale=.10)])
        else:u=cv2.merge([y]*3)
    if f in FL:a=FL[f];u=cv2.addWeighted(u,1-a,np.full_like(u,TINT.get(f,(255,255,255))),a,0)
    return u
if __name__=='__main__':
    if sys.argv[1]=='--still':
        os.makedirs('st',exist_ok=True)
        for f in map(int,sys.argv[2].split(',')):
            cv2.imwrite(f'st/a.png',grade(f,sys.argv[3] if len(sys.argv)>3 else 'out'));subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','0.04','-i','st/a.png','-vf',f'setpts=PTS+{f/30}/TB,ass=cap.ass:fontsdir=.','-frames:v','1',f'st/f{f:04d}.png'],check=True)
        os.remove('st/a.png')
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','audio/mix.wav','-vf','ass=cap.ass:fontsdir=.,format=yuv420p','-c:v','libx264','-preset','medium','-b:v','15M','-maxrate','22M','-bufsize','30M','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-movflags','+faststart','-t','43.0',sys.argv[1]],stdin=subprocess.PIPE)
        for f in range(NF):p.stdin.write(cv2.cvtColor(grade(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();print('exit',p.wait())
