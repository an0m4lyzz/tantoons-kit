# the cover: the uppercut at 34.6 s from its own camera, 4K, no text.  python cover.py out.png   |   python cover.py test a b c ... (azimuths)
import sys,math,numpy as np,cv2
import show
A=np.array;T0=34.6834;_s=show.shot
def cam(yaw=-.45,az=0.,d=3.0,z=.1,look=(1.55,0,2.62),fov=40,roll=-8,face='yell',hy=0.):
    def s(t):
        S=_s(t);a=math.radians(az);l=A(look,float);S['cam']=(tuple(l+A([math.sin(a)*d,-math.cos(a)*d,z])),tuple(l),fov);S['roll']=roll;S['shk']=0.
        c0=S['C'];fi=show.wb('C',c0)['R']['h'];p={k:v for k,v in c0.items() if k not in('xf','wt','wind','grav','flo')};p=show.mir(p);p['hy']=p['hy']+hy   # same punch thrown with the far hand, so his face stays open to the lens
        q=show.fig(p,t,(0,0,0),show.RZ(show.RY_+yaw),wind=(-.03,.02,-.35),grav=(0,.1,-.5),flo=1.);show.sockets(q,show.CFG['C']);h=show.wb('C',q)['L']['h'];q['xf']=(q['xf'][0],fi-h);S['C']=q;f0=S['fx']
        def fx(GC,GZ,S_):
            g=dict(GC);g['L'],g['R']=GC['R'],GC['L'];rg=show.ring;show.ring=lambda *a,**k:None;mv=show.move
            def clean(m,**k):   # no brass over a face
                m=mv(m,**k);X=np.asarray(m.P).reshape(-1,8,3);k_=X.mean(1);bad=~show.clear_(k_,.21);X=X.copy();X[bad]=k_[bad][:,None];m.P=X.reshape(-1,3).astype(np.asarray(m.P).dtype);return m
            show.move=clean
            try:f0(g,GZ,S_)
            finally:show.ring=rg;show.move=mv
            c=g['R']['h']+A([.0,.75,-.12]);n=(0,-1,.12);[rg(c+A([0,.02*i,0]),1.,1.-u,R,n,1.,w,q,160) for i,(u,R,w,q) in enumerate(((.55,1.10,.12,show.WH),(.55,1.34,.07,show.GO),(.55,1.62,.03,show.WH)))]   # crisp shock rings behind them, clear of both faces
        S['fx']=fx;return S
    show.shot=s;fp=show.__dict__.setdefault('_fp',show.facep)
    def facep(w,t):return dict(show.EX['K'][face]) if w=='C' else fp(w,t)
    show.facep=facep
if __name__=='__main__':   # python cover.py out.png
    cam(-.45,d=2.55,look=(1.55,0,2.66),hy=-.18);W=2160;i=show.frame(T0,W,W*16//9,2)[:,:,::-1];cv2.imwrite(sys.argv[1],i);cv2.imwrite(sys.argv[1].rsplit('.',1)[0]+'.jpg',cv2.resize(i,(1080,1920),interpolation=cv2.INTER_AREA),[1,93])
