# quick preview film without the final pass: python film.py <width> <out.mp4> [a b]   (frames a..b), captions and sound included
import sys,os,subprocess;W_0=int(sys.argv[1]);os.environ['WIDTH']=str(W_0)
from multiprocessing import Pool
def part(q):
    import post
    k,a,b=q;p=post.enc(f'/tmp/fp{k}.mp4',('-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p'))
    for f in range(a,b):p.stdin.write(post.finish(f,False).tobytes())
    p.stdin.close();return p.wait()
if __name__=='__main__':
    a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,2520);n=max(2,(b-a)//90);e=[a+(b-a)*i//n for i in range(n+1)]
    only=set(map(int,os.environ['ONLY'].split(','))) if os.environ.get('ONLY') else set(range(n))   # ONLY=4,5: render just these parts again
    with Pool(2) as p:p.map(part,[(i,e[i],e[i+1]) for i in range(n) if i in only],1)
    open('/tmp/fp.txt','w').write(''.join(f"file '/tmp/fp{i}.mp4'\n" for i in range(n)))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/fp.txt','-ss','0','-i','audio/mix.wav']+(['-ss',str(a/60)] if a else [])+['-vf','ass=cap.ass:fontsdir=.','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',sys.argv[2]],check=True)
