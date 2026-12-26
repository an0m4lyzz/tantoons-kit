# finishing: glow, crisp upscale, impact flashes, speed lines, captions, sound.  post.py <out.mp4> | post.py --still f1,f2,...
import cv2,numpy as np,subprocess,sys,os,math,random
import cairocffi as C
NF=1470;W,H=1080,1920
FL={0:.30,1:.12,49:.55,50:.25,131:.45,132:.22,243:.75,244:.45,245:.15,283:.35,286:.9,287:.55,288:.22,331:.30,348:.30,366:.35,653:.80,654:.45,655:.18,718:.55,719:.25,764:.30,776:.30,1036:.50,1037:.22,1070:.85,1071:.5,1072:.2,1171:.98,1172:.85,1173:.55,1174:.28,1175:.12,1236:.92,1237:.55,1238:.25,1429:.85,1430:.55,1431:.3,1432:.12}
TINT={243:(190,190,255),244:(150,150,255),286:(215,215,255),287:(180,180,255),331:(200,200,255),348:(200,200,255),366:(200,200,255),653:(255,250,225),1070:(255,250,225),1429:(190,235,255),1430:(140,215,255),1431:(120,205,255)}
yy,xx=np.mgrid[0:H:8,0:W:8].astype(np.float32);v=1-.30*np.clip((((xx-W/2)/(W*.78))**2+((yy-H/2)/(H*.72))**2)-.35,0,1);VG=cv2.resize(v,(W,H));VG8=cv2.merge([(VG*255).astype(np.uint8)]*3)
INKF={1172:150,1173:150,1174:140}
LINES=((0,.40,(.5,.45)),(8.03,8.40,(.5,.45)),(21.73,22.0,(.5,.55)),(33.25,34.48,(.5,.42)),(34.52,34.80,(.55,.5)),(39.0,39.5,(.42,.5)),(47.62,47.95,(.5,.28)))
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
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','audio/mix.wav','-vf','ass=cap.ass:fontsdir=.,format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-movflags','+faststart','-t','49',sys.argv[1]],stdin=subprocess.PIPE)
        for f in range(NF):p.stdin.write(cv2.cvtColor(grade(f),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close();print('exit',p.wait())
