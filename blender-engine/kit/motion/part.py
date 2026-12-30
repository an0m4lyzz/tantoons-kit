# a finished stretch in full look (not 4K): python part.py <width> <a> <b> <outdir>   30-frame pieces, finished pieces are kept
import sys,os;W_,a,b,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];os.environ['WIDTH']=str(W_);os.environ['SS']='2'
from multiprocessing import Pool
def one(k):
    import post;fn=f'{out}/p{k:04d}.mkv'
    if os.path.exists(fn):return
    p=post.enc(fn+'.tmp.mkv',('-c:v','libx264','-preset','ultrafast','-qp','4','-pix_fmt','yuv444p','-colorspace','bt709','-color_range','tv','-vf','scale=out_color_matrix=bt709:out_range=tv','-threads','1'))
    for f in range(k,min(b,k+30)):p.stdin.write(post.finish(f,True).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(fn+'.tmp.mkv',fn);print(k,flush=True)
if __name__=='__main__':
    os.makedirs(out,exist_ok=True)
    with Pool(2) as p:p.map(one,range(a,b,30),1)
    print('DONE',flush=True)
