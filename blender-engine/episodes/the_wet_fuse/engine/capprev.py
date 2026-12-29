import json,subprocess,sys,cv2,numpy as np
from multiprocessing import Pool
def job(j):
    import show
    f=(j['fa']+j['fb'])//2;w=360;im=show.frame(f/60+1e-6,w,640,2)[:,:,::-1];im=cv2.resize(im,(w,640));cv2.imwrite(f'/tmp/cp{f}.png',im)
    subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-framerate','60','-t','0.05','-i',f'/tmp/cp{f}.png','-vf',f"setpts=PTS+{f}/60/TB,ass=cap.ass:fontsdir=.",'-frames:v','1','-update','1',f'/tmp/cq{f}.png'],check=True);o=cv2.imread(f'/tmp/cq{f}.png');cv2.putText(o,str(f),(4,16),0,.5,(0,0,255),2);return o
if __name__=='__main__':
    J=[j for j in json.load(open('caps.json')) if j['name'] in ('minefield','underwater','ocean')]
    with Pool(2) as p:R=p.map(job,J)
    c=7
    while len(R)%c:R.append(R[0]*0)
    cv2.imwrite('/tmp/caps.jpg',np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]),[1,88])
