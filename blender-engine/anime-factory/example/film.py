# The finished clip, 1080x1920, 60 fps:   python3 film.py <new folder> out.mp4
import os,sys,subprocess;D,OUT=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]);os.chdir(D);sys.path.insert(0,D);os.environ['WIDTH']='1080';os.environ['SS']='3'
from multiprocessing import Pool
def one(f):import post;return post.finish(f,False).tobytes()
if __name__=='__main__':
    from fps import NF;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-i','audio/mix.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-af','aresample=192000,alimiter=limit=0.66:level=0:attack=1:release=40,aresample=48000','-c:a','aac','-aac_ms','0','-cutoff','18000','-b:a','320k','-movflags','+faststart','-t',str(NF/60),OUT],stdin=subprocess.PIPE)
    with Pool(2) as q:
        for i,b in enumerate(q.imap(one,range(NF),4)):
            p.stdin.write(b)
            if i%60==59:print(i+1,'/',NF,flush=True)
    p.stdin.close();assert p.wait()==0;print('saved',OUT)
