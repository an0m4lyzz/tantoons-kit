import subprocess,numpy as np,cv2,sys
O="/home/claude/out/The Heavy Crown.mp4";W,H=108,192
b=subprocess.run(['ffmpeg','-v','error','-i',O,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout;V=np.frombuffer(b,np.uint8).reshape(-1,H,W).astype(np.float32);m=V.mean((1,2));print('frames',len(V),'mean brightness',m.mean().round(1),'darkest',m.min().round(1),round(m.argmin()/60,2))
d=np.abs(np.diff(V,axis=0)).mean((1,2));fr=[i for i in range(len(d)) if d[i]<.02];run=[];s=None
for i in range(len(d)):
    if d[i]<.03:s=i if s is None else s
    else:
        if s is not None and i-s>=8:run.append((round(s/60,2),round(i/60,2)))
        s=None
print('frozen',run)
j=np.abs(np.diff(m));print('brightness jumps',[(round((i+1)/60,2),round(float(m[i]),0),round(float(m[i+1]),0)) for i in np.flatnonzero(j>45)])
a=subprocess.run(['ffmpeg','-v','error','-i',O,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout;x=np.frombuffer(a,np.float32);print('silence peak dB',20*np.log10(abs(x[int(33.30*48000):int(33.64*48000)]).max()+1e-9),'audio',len(x)/48000)
