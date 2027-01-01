# THE WET FUSE, made new. Base: bright pier, clear water, both fighters, one way to draw a picture. C = Cole, Z = Zara. Cole starts on the -x side.
import sys,os,json,math,random,hashlib,pickle,subprocess
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,HERE)
import numpy as np,cv2,cairocffi as CA
from world import *;import world as W_
import scenery;W_.SCN=scenery
from fx import *;import fx
links=fx.chain
from cast import COLE,ZARA,brass;import cast
from visage import atlas,E as EX,mixf
from fps import EP
rig=cast.rig;P=rig.pose;FPS=60;pi=PI=math.pi;RX,RY,RZ=rig.RX,rig.RY,rig.RZ;DUR=42.0;NF=2520
CUTS=EP['cuts'];WET=(16.2,36.8)
def eo(t,a,b,p=3):return 1-(1-cl((t-a)/(b-a)))**p
lp=lambda a,b,u:A(a,float)*(1-u)+A(b,float)*u
def V_(b,**k):o=dict(b);o.update({a:(A(v,float) if isinstance(v,(tuple,list)) and a not in('kL','kR') else v) for a,v in k.items()});return o
def fx_ribbon(X,w,col,a=1.):fx.ribbon(X,w,col,a,0)
exec(open('talk.py',encoding='utf-8').read())
clock=lambda t:t
def mixp(a,b,u):   # curled fingers blend too
    if u<=0:return dict(a)
    if u>=1:return dict(b)
    o={}
    for k in a:
        x,y=a[k],b.get(k,a[k])
        if k in('kL','kR'):x,y=KN(x),KN(y);o[k]=tuple(p*(1-u)+q*u for p,q in zip(x,y))
        else:o[k]=(x if u<.5 else y) if isinstance(x,(str,type(None),int,bool)) or isinstance(y,(str,type(None),bool)) or isinstance(x,tuple) or isinstance(y,tuple) else x+(y-x)*u
    return o
_HD={'fist':(4.2,4.3,4.3,4.2,-1.),'open':(.35,.25,.25,.45,0.),'relax':(1.1,1.4,1.6,1.8,.35),'claw':(1.5,1.2,1.3,1.6,.1)}
def KN(k):return _HD.get(k,_HD['relax']) if isinstance(k,str) or k is None else tuple(k)
SNR,SNP,HOP,FS,RLX,CLW=(.30,1.75,3.4,3.6,1.),(.35,4.2,4.2,4.2,.45),(.35,.25,.25,.45,0.),(4.2,4.3,4.3,4.2,-1.),(1.1,1.4,1.6,1.8,.35),(1.5,1.2,1.3,1.6,.1)
def fig(p,t,pos,R=None,wind=(.0,.0,.0),c=None,grav=(0,0,-1.),flo=0.):   # R: angle or matrix. angle 0 looks to -y, pi/2 to +x
    M=RZ(0.) if R is None else R if isinstance(R,np.ndarray) else RZ(R);p=dict(p);T=A(pos,float)
    if c is not None:T=T-M@A(c,float)
    p['xf']=(M,T);p['wt']=t*13.;p['wind']=M.T@A(wind,float);p['grav']=M.T@A(grav,float);p['flo']=flo;return p
def reach(p,L,w):R,T=p['xf'];p=dict(p);p['w'+L]=R.T@(A(w,float)-T);return p
def aim(p,L,f,n):R,_=p['xf'];p=dict(p);p['f'+L]=R.T@nz(A(f,float));p['n'+L]=R.T@nz(A(n,float));return p
CFG=dict(C=cast.CO,Z=cast.ZA)
def wb(w,p):
    G=rig.body(CFG[w],dict(p));R,T=p['xf'];o={k:R@A(G[k],float)+T for k in('ch','nk','hc','hip')}
    for L in'LR':o[L]={k:R@A(G[L][k],float)+T for k in('sh','el','h','hj','kn','an','sole')};o[L]['f']=R@A(G[L]['f'],float);o[L]['n']=R@A(G[L]['n'],float)
    o['HM']=R@G['HM'];o['CM']=R@G['CM'];o['HMx']=R@G['HMx'];o['pt']=[R@a+T for a,_ in G['SP']];return o
def heave(q,t,k=1.,sp=2.4):q=dict(q);b=math.sin(t*sp)*.016*k;q['bend']+=b;q['hp']-=b*.7;q['hip']=A(q['hip'],float)+A([.006*k*math.sin(t*sp*.5),0,-.006*k*math.sin(t*sp)]);return q
exec(open('flowlib.py',encoding='utf-8').read())
import anatomy as an,rag
def cached(name,fn,*src):
    f=name+'_'+hashlib.md5((''.join(open(x,encoding='utf-8').read() for x in src)).encode()).hexdigest()[:12]+'.pkl'
    if not os.path.exists(f):
        import glob
        v=fn();[os.remove(x) for x in sorted(glob.glob(name+'_*.pkl'),key=os.path.getmtime)[:-3]];pickle.dump(v,open(f,'wb'))
    return pickle.load(open(f,'rb'))
exec(open('core.py',encoding='utf-8').read())
AIR_=lambda:0
exec(open('fxw.py',encoding='utf-8').read())
# ---------------------------------------------------------------- one picture
def shadow_(q,r):
    if -.1<q[2]<.6 and q[0]>X0:r=r*(1-max(0,q[2])/.8);C.F.put(A([(q[0]+r*1.3*math.cos(a),q[1]+r*math.sin(a),.012) for a in np.linspace(0,2*pi,17)[:-1]]),np.r_[lin('#5b3f28'),.50],[(0,i,i+1) for i in range(1,15)],0)
def setf(S,bare=None):
    t=S['t'];C.t=t;C.real=t;W_.NOW[0]=t;fr=Frame();C.fr=fr;C.F=fr.fx;HEADS[:]=[];pos,look,fov=S['cam'];wet=S.get('wet',False);cam=camera(A(pos,float),A(look,float),fov,S.get('roll',0.));C.cam=cam;G={'C':None,'Z':None};brass(S.get('em',1.))
    if not bare:
        if wet:W_.wet(fr,cam,t,S.get('crk',False),S.get('top',True))
        else:W_.pier(fr,cam,t,S.get('nh',0),S.get('broke',False),S.get('deck',True))
    for nm,F in(('Z',ZARA[S.get('dZ',(0,0))]),('C',COLE[S.get('dC',0)])):
        p=S.get(nm)
        if p is None:continue
        p=dict(p);g_=rig.body(CFG[nm],dict(p));R_,T_=p['xf'];vd=nz(cam['pos']-(R_@g_['hc']+T_));p['front']=float(np.clip((-(R_@g_['HM'])[:,1]@vd-.42)/.3,0.,1.));G[nm],L=F.pose(p);[fr.add(m) for m in L]
    HEADS[:]=[g['hc'] for g in G.values() if g is not None]
    if not bare:
        if not wet:
            for g in G.values():
                if g is not None:[shadow_(g[L]['sole'],.15) for L in'LR'];shadow_(g['hip']*A([1,1,.55]),.24)
        else:shafts(t)
        am=S.get('amb',1.)
        if am>0:d=float(np.linalg.norm(A(look)-A(pos)));e=min(4.,max(1.2,d*.9));specks(t,A(look,float)*.6+A(pos,float)*.4,(e,e,e*.9),int(40*am),wet)
    S.get('fx',lambda *a:None)(G['C'],G['Z'],S);o=light(cam,S.get('side',-1),wet=wet,**S.get('light',{}))
    if bare:o.update(foglo=bare,foghi=bare,shadow=0)
    return fr,cam,o,atlas(S.get('fC') or EX['K']['focus'],S.get('fZ') or EX['V']['focus'],0,0),G
def render(S,W=1080,H=1920,ss=2,bare=None):fr,cam,o,tex,G=setf(S,bare);return draw(fr,cam,o,tex,W,H,ss).astype(np.float32)
def cutout(S,W,H,ss=2):a=render(S,W,H,ss,'#ffffff');b=render(S,W,H,ss,'#000000');al=np.clip(1-(a-b).mean(2)/255,0,1);return b/np.maximum(al,1e-3)[...,None],al[...,None]
def mir(p):
    o=dict(p);m=A([-1.,1,1])
    for a,b in(('HL','HR'),('FL','FR'),('eL','eR'),('knL','knR'),('fL','fR'),('nL','nR'),('wL','wR')):
        if a in p:o[a],o[b]=(None if p[b] is None else A(p[b],float)*m),(None if p[a] is None else A(p[a],float)*m)
    o['fyL'],o['fyR']=-p['fyR'],-p['fyL']
    for a,b in(('fpL','fpR'),('kL','kR')):o[a],o[b]=p[b],p[a]
    for k in('twist','hyaw','side','hy','hr','hroll'):o[k]=-p[k]
    o['hip']=A(p['hip'],float)*m;return o
exec(open('poses.py',encoding='utf-8').read());exec(open('oldposes.py',encoding='utf-8').read())
def mover(nm,K,root,yaw,t0,t1,thr=.20,dur=.14,lift=.06,air=(),skid=(),fast=(),a=.030,b=.015,hk=1.,hs=3.,wind=(-.03,.03,.02),z=lambda t:0.,start=None,tilt=None):   # one fighter on the boards: body keys on one curve, soles that stay where they stand
    off=lambda t:(lambda q,R:(R@(A(q['FL'],float)*A([1,1,0])),R@(A(q['FR'],float)*A([1,1,0]))))(flow0(t,K),RZ(yaw(t)))
    o0=off(t0);x0=A(root(t0));S0=dict(L=A([x0[0],x0[1],0])+o0[0],R=A([x0[0],x0[1],0])+o0[1]) if start is None else start
    F=Feet(root,off,t0,t1,S0,thr,dur,lift,air,skid,fast)
    def f(t):
        q=heave(chain(t,K,a,b),t,hk,hs);x=A(root(t));wd=wind(t) if callable(wind) else wind;M=RZ(yaw(t))
        if tilt:M=M@tilt(t)
        p=fig(q,t,(x[0],x[1],z(t)),M,wd);g=F(t) if t0<=t<=t1 else F(t1)
        for u,v in air:   # soles leave the boards and find them again over three frames, never in one
            if u-1e-6<=t<v-1e-6:
                for e,w in((u-1/60,1-sm(t,u-1/60,u+.05)),(v+1/60,sm(t,v-.05,v+1/60))):
                    h=F(e) if w>0 else None
                    if h is not None:p=blendp(nm,p,feetat(nm,p,h[0],h[1],float(q['fpL']),float(q['fpR'])),w)
                return p
        if g is None:return p
        return feetat(nm,p,g[0],g[1],float(q['fpL'])*(1-g[2])+.35*g[2],float(q['fpR'])*(1-g[3])+.35*g[3])
    f.F=F;f.K=K;return f
def sprint(nm,p,t,ph,root,yaw,Ls,lean=.44,wd=.075,arm=1.,kick=.40,wind=(0,0,0),z=-.10):   # a real run: one boot stands on one plank while the body goes over it, then both are in the air for a moment
    B=A([*root(t)[:2],0.]);yw_=yaw(t);f=A([math.sin(yw_),-math.cos(yw_),0]);l=A([math.cos(yw_),math.sin(yw_),0]);R_={}
    for L,s in(('L',0),('R',1)):
        n=int(round((ph-.5-s)/2))*2+s;d=ph-(n+.5)   # steps since this boot was right under him
        sd=l*(wd if L=='L' else -wd)
        if abs(d)<=.36:R_[L]=(f*(-d*Ls)+sd,0.,.0 if d<.1 else .9*(d-.1)/.26,0)
        else:
            u=(d-.36)/1.28 if d>0 else (d+2-.36)/1.28;e=u*u*(3-2*u);R_[L]=(f*(Ls*(-.36+.72*e+.10*math.sin(pi*u)))+sd,kick*math.sin(pi*min(1,u*1.02))**.9*(1.1-.55*u),(1.0+.35*math.sin(pi*u))*(1-u)**.6-.28*u,1)
    c_=math.cos(pi*(ph-.0));q=dict(p);q['hip']=A(p['hip'],float)+A([0,0,z+.035*math.cos(2*pi*(ph-.0))]);q['hyaw']=p['hyaw']-.16*c_;q['twist']=p['twist']+.40*c_*arm;q['bend']=p['bend']+lean;q['hp']=p['hp']-lean*.55
    for L,s in(('L',1),('R',-1)):
        if arm>0:q['H'+L]=A([s*.27,-.06+s*.30*c_*arm,-.22-.05*s*c_]);q['e'+L]=A([s*.6,1.,-.3]);q['k'+L]='fist';q['f'+L]=None;q['n'+L]=A([-s*.9,.1,-.2])
    p=fig(q,t,(B[0],B[1],0),yw_,wind);g={L:B*A([1,1,0])+R_[L][0]+A([0,0,R_[L][1]]) for L in'LR'};return feetat(nm,p,g['L'],g['R'],R_['L'][2],R_['R'][2])
