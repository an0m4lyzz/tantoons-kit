# the cover: the palm at 34.6 s from its own camera, 4K, no text.   python cover.py out.png [small]
import sys,math,numpy as np,cv2
import show
A=np.array;T0=34.606;_s=show.shot
def cam(az=-.12,el=-.10,d=2.72,look=(-.42,.42,1.36),fov=40,roll=-9.,khy=.5,kyaw=.4,vhy=-.3,vx=0.):
    def s(t):
        S=_s(t);l=A(look,float);S['cam']=(tuple(l+d*A([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(l),fov);S['roll']=roll;S['shk']=0.
        K,V=S['K'],S['V'];h0=show.wb('K',K)['L']['h'];R,T=K['xf'];R2=show.RZ(kyaw)@R;K['xf']=(R2,T);K['hy']=K['hy']+khy;V['hy']=V['hy']+vhy;K['front']=1.
        h=show.wb('K',K)['L']['h'];K['xf']=(R2,T+(h0-h)*A([1,1,0]));V['wind']=V['wind']+A([-.10,0,.12]);f0=S['fx']
        def fx(GK,GV,S_):
            im=show.impact;show.impact=lambda *a,**k:None
            try:f0(GK,GV,S_)
            finally:show.impact=im
            c=show.PM();n=show.nz(show.C.cam['pos']-c)
            show.star(c-n*.75,1.55,show.GLD,15,.2,.42,1.,0,0,7);show.star(c-n*.70,1.12,show.WH,13,.5,.40,1.,0,0,9)   # one big gold and white burst behind them, clear of both faces
        S['fx']=fx;return S
    show.shot=s;fp=show.facep
    show.facep=lambda w,t:dict(show.EX['K']['yell']) if w=='K' else dict(show.EX['V']['shock'])
if __name__=='__main__':
    if sys.argv[2:]==['small']:
        L=[]
        for q in(dict(kyaw=.6,khy=.25,vhy=-.1),dict(kyaw=.75,khy=.25,vhy=-.3,az=.12,el=-.14),dict(kyaw=.6,khy=.4,vhy=-.45,d=2.4,el=-.18,look=(-.33,.42,1.40)),dict(kyaw=.4,khy=.5,vhy=-.3,d=2.5,az=-.12,look=(-.36,.42,1.36))):
            show.facep=show.__dict__.setdefault('_fp',show.facep);show.shot=_s;cam(**q);L.append(show.frame(T0,540,960,2))
        cv2.imwrite(sys.argv[1],np.hstack(L)[:,:,::-1])
    else:cam(**eval(sys.argv[2]) if len(sys.argv)>2 else {});W=2160;i=show.frame(T0,W,W*16//9,2)[:,:,::-1];cv2.imwrite(sys.argv[1],i);cv2.imwrite(sys.argv[1].rsplit('.',1)[0]+'.jpg',cv2.resize(i,(1080,1920),interpolation=cv2.INTER_AREA),[1,93])
