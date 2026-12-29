# sound checks shared by qa.py: sirens, dead air, room bed. Works on the finished film's audio only.
import numpy as np
from scipy.signal import stft
SR=48000
def sirens(m,a=0,b=None,lo=260,hi=5000):   # a siren = one narrow line that stays on top of the spectrum and slides the same way for a third of a second
    b=b or len(m)/SR;f,t,Z=stft(m[int(a*SR):int(b*SR)],SR,nperseg=4096,noverlap=4096-480);A=20*np.log10(abs(Z)+1e-7);k=(f>lo)&(f<hi);A=A[k];f=f[k];out=[];run=[]
    def close():
        if len(run)>=30:
            y=np.log2([r[1] for r in run]);d=y[-1]-y[0];st=np.diff(np.convolve(y,np.ones(5)/5,'valid'));mono=max((st>=-1e-3).mean(),(st<=1e-3).mean())
            if abs(d)>.16 and mono>.8:out.append((round(a+run[0][0],2),round(a+run[-1][0],2),int(run[0][1]),int(run[-1][1])))
    for i in range(A.shape[1]):
        c=A[:,i];j=int(c.argmax());med=np.median(c[max(0,j-60):j+60]);ok=c[j]-med>20 and c[j]>-62
        if ok and run and abs(np.log2(f[j]/run[-1][1]))<.06:run.append((t[i],f[j]))
        else:
            close();run=[(t[i],f[j])] if ok else []
    close();return out
def floor(m,win=.25,silence=(0,0)):   # quietest quarter second of the film, silence excluded
    n=int(win*SR);h=n//5;o=[]
    for i in range(0,len(m)-n,h):
        a=i/SR;b=a+win
        if silence[1]>silence[0] and b>silence[0]-.02 and a<silence[1]+.02:continue
        o.append((20*np.log10(np.sqrt((m[i:i+n]**2).mean())+1e-9),round(a,2)))
    return sorted(o)
