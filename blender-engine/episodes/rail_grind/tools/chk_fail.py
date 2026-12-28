import subprocess,numpy as np,cv2,os
os.chdir('C:/tantoons/studio/rail_grind');F='out/Tantoons_The_Rail_Grind.mp4';SR=48000
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',F,'-ac','2','-ar','48000','-f','f32le','-']),np.float32).reshape(-1,2)
db=lambda v:20*np.log10(abs(v).max()+1e-9)
print('samples',len(x),len(x)/SR)
for a in [33.590,33.600,33.606,33.612,33.620,33.640,33.700,33.900,33.950,33.970,33.976,33.980,33.984,33.988,33.992,33.996,34.000]:
    s=x[int(a*SR):int((a+.004)*SR)];print('%.3f peak %.0f'%(a,db(s)))
T=[]
for c,n in((34,range(43,52)),):
    v=cv2.VideoCapture(f'chunks/c{c:03d}.mkv')
    for i in range(52):
        ok,f=v.read()
        if i in n:
            s=cv2.resize(f,(108,192),interpolation=cv2.INTER_AREA);q=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA);cv2.putText(q,f'F{c*60+i} sd{s.reshape(-1,3).std(0).max():.0f}',(6,22),0,.6,(0,0,0),4);cv2.putText(q,f'F{c*60+i} sd{s.reshape(-1,3).std(0).max():.0f}',(6,22),0,.6,(255,255,255),1);T.append(q)
cv2.imwrite('still/f2087.jpg',np.hstack(T),[1,92])
