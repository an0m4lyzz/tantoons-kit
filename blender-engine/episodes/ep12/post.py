# finishing: glow, crisp upscale, impact flashes, speed lines, captions, sound.  post.py <out.mp4> | post.py --still f1,f2,...
import cv2,numpy as np,subprocess,sys,os,math,random
import cairocffi as C
NF=1575;W,H=1080,1920
FL={0:.22,1:.08,29:.70,30:.40,31:.15,43:.45,44:.2,128:.40,129:.15,166:.80,167:.45,168:.18,214:.55,215:.25,243:.60,244:.28,360:.25,377:.25,393:.25,418:.60,419:.28,589:.80,590:.45,591:.18,673:.40,674:.18,857:.85,858:.5,859:.22,890:.95,891:.62,892:.35,893:.15,965:.75,966:.4,967:.15,994:.92,995:.55,996:.25,1262:.6,1263:.25,1320:.98,1321:.85,1322:.55,1323:.28,1324:.12,1419:.25,1541:.80,1542:.5,1543:.25,1544:.1}
TINT={29:(190,235,255),30:(140,215,255),43:(150,225,255),166:(170,230,255),167:(120,205,255),214:(190,190,255),243:(200,200,255),360:(200,200,255),377:(200,200,255),393:(200,200,255),418:(170,230,255),965:(170,230,255),994:(190,238,255),995:(140,215,255),1262:(200,200,255),1541:(225,245,255)}
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);v=1-.30*np.clip((((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.72))**2)-.35,0,1);VG=cv2.resize(v,(W,H));VG8=cv2.merge([(VG*255).astype(np.uint8)]*3)
INKF={1321:150,1322:150,1323:140}
LINES=((.62,1.40,(.5,.40)),(4.28,4.55,(.5,.45)),(7.13,7.45,(.5,.42)),(10.30,11.80,(.45,.45)),(11.95,13.45,(.5,.42)),(28.55,28.85,(.42,.42)),(29.63,29.95,(.5,.45)),(40.20,41.62,(.60,.48)),(44.0,44.5,(.5,.5)))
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
    i=cv2.imread(f'{src}/f{f:04d}.png');sm=cv2.resize(i,(360,640),interpolation=cv2.INTER_AREA);hs=sm.max(2);sat=hs.astype(np.int16)-sm.min(2);m=np.clip((hs.astype(np.int16)-205)*5,0,255);wh=np.clip((sat-70)*4,0,255);mk=(m*np.maximum(wh,60)//255).astype(np.uint8)
    g=cv2.multiply(sm,cv2.merge([mk]*3),scale=1/255);b=cv2.addWeighted(cv2.GaussianBlur(g,(0,0),4),.55,cv2.GaussianBlur(g,(0,0),15),.60,0)
    u=cv2.resize(i,(W,H),interpolation=cv2.INTER_LANCZOS4);u=cv2.addWeighted(u,1.45,cv2.GaussianBlur(u,(0,0),1.6),-.45,0);u=cv2.addWeighted(u,1,cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),.34,0)
    u=cv2.multiply(u,VG8,scale=1/255);u=speed(u,f)
    if f in INKF:y=cv2.cvtColor(u,cv2.COLOR_BGR2GRAY);y=cv2.GaussianBlur(y,(0,0),1.2);y=np.clip((y.astype(np.int16)-(INKF[f]))*9+128,0,255).astype(np.uint8);u=cv2.merge([255-y]*3) if f%2 else cv2.merge([y]*3)
    if f in FL:a=FL[f];u=cv2.addWeighted(u,1-a,np.full_like(u,TINT.get(f,(255,255,255))),a,0)
    return u
if __name__=='__main__':
    if sys.argv[1]=='--still':
        os.makedirs('st',exist_ok=True)
        for f in map(int,sys.argv[2].split(',')):
            cv2.imwrite(f'st/a.png',grade(f,sys.argv[3] if len(sys.argv)>3 else 'out'));subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t','0.04','-i','st/a.png','-vf',f'setpts=PTS+{f/30}/TB,ass=cap.ass:fontsdir=.','-frames:v','1',f'st/f{f:04d}.png'],check=True)
        os.remove('st/a.png')
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','audio/mix.wav','-vf','ass=cap.ass:fontsdir=.,format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','52.5',sys.argv[1]],stdin=subprocess.PIPE)
        for f in range(NF):p.stdin.write(cv2.cvtColor(grade(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();print('exit',p.wait())
