# plain look at the acting: python3 view.py out.jpg a b step cols [mode] [W]
def _s1(a):
    t,W,H,mode=a;R=RP(t) if RP else None;V=VP(t) if VP else None
    m=np.mean([p['xf'][1][:2] for p in(R,V) if p is not None],0) if mode!='r' else R['xf'][1][:2]
    d=abs(R['xf'][1][0]-V['xf'][1][0]) if R is not None and V is not None and mode!='r' else 0.
    c={'side':((m[0],m[1]-3.6-.55*d,1.35),(m[0],m[1],1.05),52),'r':((m[0]-.3,m[1]-3.4,1.2),(m[0],m[1],.95),46),'q':((m[0]-2.0,m[1]-2.9-.4*d,1.5),(m[0],m[1],1.1),54),'e':((m[0]+3.6+.5*d,m[1]-.6,1.4),(m[0],m[1],1.05),56),'th':((5.2,5.0,2.0),(-.7,6.6,1.5),62),'w':((m[0]-3.2,m[1]-1.2,1.4),(m[0],m[1],1.05),56),'back':((m[0],m[1]+3.6+.5*d,1.4),(m[0],m[1],1.05),52)}[mode]
    S=dict(t=t,R=R,V=V,cam=c,dgL='full',dgR='full',skip=SKIP);S.update(XS(t) if XS else {});im=np.clip(render(S,W,H,1),0,255).astype(np.uint8)[...,::-1].copy();im=im[int(H*.18):int(H*.82)];cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(0,0,0),4);cv2.putText(im,f'{t:.2f}',(4,20),0,.6,(255,255,255),1);return im
SKIP=();XS=None
def bench(o,x,y,st,n,mode='side',W=270):
    import multiprocessing as mp
    [f(x) for f in(RP,VP) if f];ts=list(np.arange(x,y-1e-6,st))
    with mp.get_context('fork').Pool(2) as p:T=p.map(_s1,[(t,W,W*16//9,mode) for t in ts],chunksize=2)
    T+=[T[0]*0]*(-len(T)%n);cv2.imwrite(o,np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,90])
