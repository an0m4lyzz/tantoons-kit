# the four beats of every blow, measured in frames at 60 a second: python3 beats.py
import sys;sys.argv=['x'];exec(open('film.py',encoding='utf-8').read().split("if __name__")[0]);warm()
try:BEATS
except NameError:
    BEATS=[(0.,'Z','R','h','snap 1','C',9),(TB1,'Z','L','h','snap 2','C',9),(TB2,'Z','R','h','snap 3',None,0),(THK,'C','L','h','chain hook to the ribs','Z',12),(5.10,'C','R','h','punch that misses',None,0),(5.75,'Z','R','h','bomb 1',None,0),(6.15,'Z','L','h','bomb 2',None,0),(6.55,'Z','R','h','bomb 3',None,0),(7.28,'C','R','h','slaps her hand away','Z',4),(8.50,'C','R','h','chain pulls tight','Z',8),(8.98,'Z','L','h','shove 1','C',4),(9.26,'Z','R','h','shove 2','C',4),(TBL,'Z','R','h','point-blank snap','C',11),(10.15,'Z','L','h','hammer 1','C',4),(10.40,'Z','L','h','hammer 2','C',4),(TKO,'C','R','an','kicks off the post',None,0),(TKK,'Z','R','an','double kick','C',8),(TKN,'C','R','kn','knee to the belly','Z',11),(TTO,'C','R','h','ram into her guard','Z',9),(THZ,'Z','R','h','haymaker, grazes','C',4),(TUC,'C','R','h','uppercut','Z',12)]
def sp(f,nm,L,k,t,d=1/120):   # speed of the striking limb measured against his own hips
    a,b=wb(nm,f(t-d)),wb(nm,f(t+d));return float(np.linalg.norm((b[L][k]-b['hip'])-(a[L][k]-a['hip']))/(2*d))
if __name__=='__main__':
    print(f"{'blow':26s}{'t':>7s} wind-up strike  stop  peak m/s")
    for h,nm,L,k,lb,v,_ in BEATS:
        f=CP_ if nm=='C' else ZP_;cu=max([c for c in CUTWC+CUTWZ+CUTB+(0.,) if c<=h+1e-6])
        T=[h+i/60 for i in range(-34,7) if h+i/60>cu+.02];V=[sp(f,nm,L,k,t) for t in T]
        if not V:continue
        j=int(np.argmax([x if t<=h+.05 else 0 for t,x in zip(T,V)]));pk=V[j];a=j
        while a>0 and V[a]>.38*pk:a-=1
        b=a
        while b>0 and V[b]<.55*pk and j-b<40:b-=1
        hold=sum(1 for t in np.arange(h,h+.3,1/60) if np.linalg.norm(wb('C' if v is None else v,(CP_ if (v or 'C')=='C' else ZP_)(t+1/60))['ch']-wb('C' if v is None else v,(CP_ if (v or 'C')=='C' else ZP_)(t))['ch'])<.006) if v else 0
        print(f"{lb:26s}{h:7.2f}{a-b:7d}{j-a+1:7d}{hold:7d}{pk:8.1f}")
