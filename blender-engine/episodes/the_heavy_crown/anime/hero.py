# THE HEAVY CROWN, made new. Base: bright vault, both fighters, one way to draw a picture. World: throne = +y, camera free.
import sys,os,json,math,random,hashlib,pickle,subprocess
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,HERE)
import numpy as np,cv2,cairocffi as CA
from fx import *;import fx
from world import *;import world as WD
from cast import *;import cast
from faces import facetex,E as EX,mixf
rig=cast.rig;P=rig.pose;FPS=60;pi=math.pi
mat=lambda *a,**k:__import__('geo').mat(*a,**k)
# ---------------------------------------------------------------- the vault in light: slate and violet stone, warm air. Fighters stay the darkest and the reddest things in the picture
for n,a,b,k in(('st1','#8d86a6','#5d5679',{}),('st2','#9a93b2','#675f84',{}),('st3','#827b9b','#554e70',{}),('st4','#a59dba','#6f678b',{}),('side','#5a5276','#433c5c',{}),('pil','#a097b8','#645b82',{}),('pil2','#b3a9c8','#736992',{}),('pil3','#8f86a9','#594f76',{}),('wall','#8a80a6','#5b5178',{}),('obs','#5b5085','#392f5c',{}),('obs2','#6f639c','#473b6e',{}),('rub','#877da3','#554b70',{}),('rub2','#746a90','#483f62',{})):mat(n,a,b,rim=.25)
mat('gap','#3d3553',em=1);mat('lipA','#ff8a3a',em=1);mat('lipB','#c06a5a',em=1);mat('crust','#8a3a1c',em=1)
mat('rface','#F6D8C4','#DDA98F',soft=.55,tex=1,recv=0,rim=.35);mat('rskin','#F6D8C4','#DDA98F',soft=.12,recv=.05,rim=.5);mat('rneck','#F6D8C4','#DDA98F',soft=.1,recv=0,rim=.3);mat('rnshade','#C08E78','#B08069',soft=1,recv=0,rim=0)
mat('rhair','#2b2b40','#191927',rim=.0);mat('rshine','#5a5f86','#34385a',rim=.0);mat('rfade','#3a3a4c','#282838',rim=.4)
mat('rhood','#4b5380','#2b3050',rim=.5);mat('rcol','#4b5380','#2b3050',rim=.0);mat('rhood2','#6a73a2','#3f4670',rim=.3);mat('rshirt','#262a40','#191c2c',rim=.1);mat('rstrap','#1d1f30','#141522',rim=.15);mat('rmetal','#9aa3b8','#5f667c',gloss=.4,rim=.2);mat('rpant','#363b5a','#20243a',rim=.45);mat('rpant2','#3c4160','#262a42',rim=.3);mat('rboot','#262a40','#181a2a',gloss=.12,rim=.45);mat('rboot2','#474c68','#2c3048',rim=.25);mat('rglove','#222538','#161826',rim=.3);mat('rhouse','#6a708c','#434861',gloss=.4,rim=.35)
mat('vcrim','#D62B2B','#8a1420',rim=.15);mat('vcrim2','#C02026','#7a101c',rim=.1);mat('vgun','#5f6880','#383e54',rim=.45);mat('vgun2','#7a849e','#4b526c',rim=.45);mat('vgun3','#a3adc4','#646d88',rim=.4);mat('vmail','#3b4056','#262a3c',rim=.25);mat('vleath','#6a4436','#432a24',rim=.2);mat('vplume','#EF3030','#A81420',rim=.2);mat('vplume2','#C02026','#7c101c',rim=.0);mat('vhorn','#e0d2b4','#a08c70',rim=.5);mat('vhorn2','#b8a684','#7c6c56');mat('vcloth','#A51E28','#64101c',rim=.3);mat('dblade','#3a3c52','#232536',gloss=.8,rim=.6);mat('dsteel','#c4cbdc','#7a829a',gloss=.5,rim=.4);mat('dspine','#4a4d66','#2e3046')
mat('sblade','#4a4760','#2c2a40');mat('sedge','#dfe5f0','#8d95ac');mat('sguard','#6a7290','#424862')
mat('st','#f3ecff','#cfc4ea',rim=0,recv=0);mat('du1','#d8cbe6','#a99bc4',rim=0,recv=0)
fx.PUF.update(st=(L_('#cfc6e6'),L_('#f6f1ff')),du1=(L_('#a498c0'),L_('#d8cdea')),du2=(L_('#9488b2'),L_('#c6badb')),du3=(L_('#8276a0'),L_('#b2a6cc')))
for _m in [WD.SHELL,WD.DAISM,WD.HEAPS,WD.PABR,WD.PBCR,WD.THR,WD.THRB,*WD.PIL.values()]:_m.FL=_m.FL|4   # the hall throws no shade on the fighters
INKW=.0062
def light(cam,side=-1,key=1.,rk=.55,r2k=.5,rim='#FFE3C0',r2='#C9A6FF',lo='#FFB36B',hi='#8d78c4',fog=(9,46,.62),sh=4.5,pts=(),focus=None,shade='#a79fd8',up=.75):
    M=cam['R'];r,u,b=M[:,0],M[:,1],M[:,2];return dict(key=r*.46*side+A([0,0,1.])*up+u*.12+b*.70,keyc=lin('#fff6ea')*key,shade=shade,rim=-r*.75*side+A([0,0,1.])*.40-b*.50,rimc=rim,rimk=rk,rim2=r*.55*side-A([0,0,1.])*.40-b*.45,rim2c=r2,rim2k=r2k,foglo=lo,foghi=hi,fog=fog,focus=cam['look'] if focus is None else focus,shadow=sh,pts=list(pts),inkw=INKW,inkb=.0004)
# ---------------------------------------------------------------- small tools (same names as in The Overload)
clock=lambda t:t
lp=lambda a,b,u:A(a,float)*(1-u)+A(b,float)*u
lpf=lambda a,b,u:float(a)*(1-u)+float(b)*u
def eo(t,a,b,p=3):return 1-(1-cl((t-a)/(b-a)))**p
def V_(b,**k):o=dict(b);o.update({a:(A(v,float) if isinstance(v,(tuple,list)) and a not in('kL','kR') else v) for a,v in k.items()});return o
def mixp(a,b,u):
    if u<=0:return dict(a)
    if u>=1:return dict(b)
    o={}
    for k in a:
        x,y=a[k],b.get(k,a[k]);o[k]=(x if u<.5 else y) if isinstance(x,(str,type(None),int,bool)) or isinstance(y,(str,type(None),bool)) or isinstance(x,tuple) or isinstance(y,tuple) else x+(y-x)*u
    return o
def fig(p,t,pos,R=None,wind=(.0,.0,.0),c=None):   # R: angle or matrix. angle 0 looks to -y
    M=RZ(0.) if R is None else R if isinstance(R,np.ndarray) else RZ(R);p=dict(p);T=A(pos,float)
    if c is not None:T=T-M@A(c,float)
    p['xf']=(M,T);p['wt']=t*13.;p['wind']=M.T@A(wind,float);return p
def reach(p,L,w):R,T=p['xf'];p=dict(p);p['w'+L]=R.T@(A(w,float)-T);return p
def mir(p):
    o=dict(p);m=A([-1.,1,1])
    for a,b in(('HL','HR'),('FL','FR'),('eL','eR'),('knL','knR'),('fL','fR'),('nL','nR'),('wL','wR')):
        if a in p:o[a],o[b]=(None if p[b] is None else A(p[b],float)*m),(None if p[a] is None else A(p[a],float)*m)
    for a,b in(('fyL','fyR'),):o[a],o[b]=-p[b],-p[a]
    for a,b in(('fpL','fpR'),('kL','kR')):o[a],o[b]=p[b],p[a]
    for k in('twist','hyaw','side','hy','hr','hroll'):o[k]=-p[k]
    o['hip']=A(p['hip'],float)*m;return o
CFG=dict(R=cast.RV,V=cast.VK)
def wb(w,p):
    G=rig.body(CFG[w],dict(p));R,T=p['xf'];o={k:R@A(G[k],float)+T for k in('ch','nk','hc','hip')}
    for L in'LR':o[L]={k:R@A(G[L][k],float)+T for k in('sh','el','h','hj','kn','an','sole')};o[L]['f']=R@A(G[L]['f'],float);o[L]['n']=R@A(G[L]['n'],float)
    o['HM']=R@G['HM'];o['CM']=R@G['CM'];return o
def heave(q,t,k=1.,sp=2.4):q=dict(q);b=math.sin(t*sp)*.016*k;q['bend']+=b;q['hp']-=b*.7;q['hip']=A(q['hip'],float)+A([.006*k*math.sin(t*sp*.5),0,-.006*k*math.sin(t*sp)]);return q
exec(open('flowlib.py',encoding='utf-8').read())
import anatomy as an,rag
# ---------------------------------------------------------------- one picture
def grip2(g):return fistframe(g)
def dagin(GR,s,kind='full',tilt=.62):
    g=GR[s];M=fistframe(g);z=nz(M[:,2]*.80+nz(g['f'])*tilt);x=nz(M[:,0]-z*(M[:,0]@z));M=np.stack([x,np.cross(z,x),z],1);o=g['h']+nz(g['f'])*.030;C.fr.add(place(DAG[kind],M,o));g['tip']=o+z*(cast.DL if kind=='full' else .165);g['bdir']=z;g['bo']=o
def shadow_(q,r):
    if -.1<q[2]<.6:
        r=r*(1-max(0,q[2])/.8);C.F.put(A([(q[0]+r*1.3*math.cos(a),q[1]+r*math.sin(a),.026) for a in np.linspace(0,2*pi,17)[:-1]]),np.r_[lin('#3a3058'),.50],[(0,i,i+1) for i in range(1,15)],0)
def setf(S,bare=None):
    t=S['t'];C.t=t;fr=Frame();C.fr=fr;C.F=fr.fx;HEADS[:]=[];pos,look,fov=S['cam'];cam=camera(A(pos,float),A(look,float),fov,S.get('roll',0.));C.cam=cam;G={'R':None,'V':None}
    if not bare:WD.world(fr,S.get('pa','whole'),S.get('pb','whole'),S.get('th','whole'),S.get('skip',()))
    if S.get('R') is not None:
        GR,L=RIV[S.get('torn',0),S.get('dR',0)].pose(S['R']);G['R']=GR;[fr.add(m) for m in L]
        for s in'LR':
            k=S.get('dg'+s)
            if k:dagin(GR,s,k,S.get('tilt'+s,.62))
    if S.get('V') is not None:GV,L=VAR[S.get('dV',0)].pose(S['V']);G['V']=GV;[fr.add(m) for m in L]
    sw=S.get('sword');sw=sw(G) if callable(sw) else sw
    if sw is not None:fr.add(place(SWORD,*sw));S['swx']=sw
    HEADS[:]=[g['hc'] for g in G.values() if g is not None]
    if not bare:
        for nm,g in G.items():
            if g is not None:[shadow_(g[L]['sole'],.15 if nm=='R' else .26) for L in'LR']
        S.get('perm',lambda t:None)(t)
        if S.get('amb',1.)>0:look_=A(look,float);embers(t,look_*.6+A(pos,float)*.4+A([0,0,.3]),(2.6,2.6,2.2),int(46*S.get('amb',1.)),.013,.9,3)
    S.get('fx',lambda *a:None)(G['R'],G['V'],S);o=light(cam,S.get('side',-1),**S.get('light',{}))
    if bare:o.update(foglo=bare,foghi=bare,shadow=0)
    return fr,cam,o,facetex(S.get('face'),S.get('soot',0)),G
def render(S,W=1080,H=1920,ss=2,bare=None):fr,cam,o,tex,G=setf(S,bare);return draw(fr,cam,o,tex,W,H,ss).astype(np.float32)
def cutout(S,W,H,ss=2):a=render(S,W,H,ss,'#ffffff');b=render(S,W,H,ss,'#000000');al=np.clip(1-(a-b).mean(2)/255,0,1);return b/np.maximum(al,1e-3)[...,None],al[...,None]
