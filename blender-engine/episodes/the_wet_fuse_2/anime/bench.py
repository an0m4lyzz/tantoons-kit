# plain look at the acting: python3 bench.py out.jpg C Z a b step cols mode W
exec(open('hero.py').read())
for f in('a_cast.py','b_cast.py','c_cast.py','d_cast.py'):
    if os.path.exists(f):exec(open(f,encoding='utf-8').read())
def _s1(a):
    t,W,H,mode=a;p=CP(t) if CP else None;z=ZP(t) if ZP else None;w=[wb(n,q) for n,q in(('C',p),('Z',z)) if q is not None];m=np.mean([q['hip'] for q in w],0);d=np.linalg.norm(w[0]['hip']-w[-1]['hip']);D=2.5+.75*d
    az,el={'side':(0,0),'q':(-.7,.1),'e':(1.1,.1),'back':(pi,.1),'top':(0,.9),'w':(-1.3,.1),'low':(-.3,-.1)}[mode];m=m+A([0,0,.1]);pos=m+D*A([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])
    S=dict(t=t,C=p,Z=z,cam=(pos,m,54),wet=WT and 16.4<=t<36.8,deck=mode!='under',amb=0);im=np.clip(render(S,W,H,2),0,255).astype(np.uint8)[...,::-1].copy();cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(0,0,0),4);cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(255,255,255),1);return im
WT=1;c01=lambda t:CP_(t);z01=lambda t:ZP_(t)
def cAB(t):return cA(t) if t<5.17 else cB0(t)
def zAB(t):
    if t<5.08:return zA(t)
    return blendp('Z',zA(5.08),zB0(t),sm(t,5.08,5.15)) if t<5.15 else zB0(t)
if __name__=='__main__':
    import multiprocessing as mp
    a=sys.argv;CP=globals()[a[2]] if a[2]!='-' else None;ZP=globals()[a[3]] if a[3]!='-' else None;x,y,st=map(float,a[4:7]);n=int(a[7]);W=int(a[9]);ts=list(np.arange(x,y-1e-6,st));[f(x) for f in(CP,ZP) if f]
    with mp.get_context('fork').Pool(2) as p:T=p.map(_s1,[(t,W,W*4//5,a[8]) for t in ts],chunksize=2)
    T+=[T[0]*0]*(-len(T)%n);cv2.imwrite(a[1],np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,90])
