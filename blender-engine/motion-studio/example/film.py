# python3 film.py <new folder> out.mp4            the finished clip, 1080x1920, 60 fps
# python3 film.py <new folder> out.mp4 --views    sketch, colour, light and final playing together
import os,sys,subprocess;H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H+'/..')
D,OUT=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]);VIEWS='--views' in sys.argv;W=540 if VIEWS else 1080
import numpy as np;from multiprocessing import Pool
E=None
def init():
    global E
    from _engine import open_engine
    sys.stdout=open(os.devnull,'w');os.environ['SS']='2' if VIEWS else '3';E=open_engine(D,W)
def one(f):
    fin=E.post.finish(f,False)
    if not VIEWS:return fin.tobytes()
    import cv2
    sc=E.scene(f/60);L=[]
    for n in('sketch','colour','light'):L.append(E.draw(sc,n,W,2))
    L.append(fin)
    for n,i in zip(('1 SKETCH','2 COLOUR','3 LIGHT','4 FINAL'),range(4)):
        im=np.ascontiguousarray(L[i]).copy();cv2.rectangle(im,(20,24),(20+len(n)*17+16,64),(13,13,18),-1);cv2.putText(im,n,(30,53),cv2.FONT_HERSHEY_DUPLEX,.8,(255,255,255),1,cv2.LINE_AA);im[:3]=im[-3:]=im[:,:3]=im[:,-3:]=(13,13,18);L[i]=im
    return np.vstack([np.hstack(L[:2]),np.hstack(L[2:])]).tobytes()
if __name__=='__main__':
    import json;n=round(json.load(open(D+'/episode.json'))['seconds']*60);t=OUT[:-4]+'.part.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-i',D+'/audio/mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','15','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-aac_ms','0','-cutoff','18000','-b:a','320k','-movflags','+faststart','-t',str(n/60),t],stdin=subprocess.PIPE)
    with Pool(os.cpu_count() or 2,init) as q:
        for i,b in enumerate(q.imap(one,range(n),6)):
            p.stdin.write(b)
            if i%60==59:print(i+1,'/',n,flush=True)
    p.stdin.close();assert p.wait()==0;os.replace(t,OUT);print('saved',OUT)
