# ---------------------------------------------------------------- the four beats, from the owner's fight standard (1 Jan 2027)
# Film time and body time are two clocks. The film clock never stops, so words and music stay where they are.
# The body clock: creeps while a blow is wound up, runs out in 4 to 7 frames, stands still at the contact, then catches up quickly.
F_=1/60
# wind-ups: who, film from, film to (release), body from, body to, contact
WIND=[('Z',.74,.95,.835,.885,TB1),('Z',3.07,3.25,3.17,3.21,TB2),('C',4.17,4.30,4.215,4.258,THK),('Z',5.57,5.67,5.605,5.638,5.75),('Z',5.97,6.08,6.00,6.035,6.15),('Z',6.35,6.47,6.40,6.435,6.55),
      ('CZ',8.29,8.42,8.32,8.36,8.5),('CZ',9.45,9.54,9.485,9.512,TBL),('CZ',12.40,12.56,12.45,12.53,TKO),('CZ',18.50,18.67,18.58,18.615,TKK),('Z',19.54,19.66,19.60,19.635,TSN)]
# hit-stops: contact, frames, who stands still, who shakes, which way the blow goes, camera kick, punch-in
STOP=[(TB1+2*F_,8,'CZ','C',(-1,0,.1),.13,.05),(THK,12,'CZ','Z',(1,0,.15),.15,.07),(7.28,4,'CZ','Z',(.3,0,1),.05,0),(8.5,8,'CZ','CZ',(0,0,1),.10,.05),(8.98,3,'CZ','C',(-1,0,0),.03,0),(9.26,4,'CZ','C',(-1,0,0),.045,0),(TBL,11,'CZ','CZ',(-1,0,.3),.16,.07),(10.15,3,'CZ','C',(0,0,-1),.03,0),(10.40,3,'CZ','C',(0,0,-1),.03,0),
      (TBT,5,'CZ','C',(1,0,0),.09,0),(TKK,8,'CZ','C',(-1,0,0),.11,.04),(TKN,11,'CZ','Z',(1,0,.15),.15,.07),(TPI,10,'Z','Z',(1,0,0),.17,.06),(TTO,9,'CZ','Z',(1,0,0),.13,.05),(THZ,4,'CZ','C',(-1,0,0),.06,0),(TLK,5,'C','',(0,0,-1),.08,0),(TUC,12,'CZ','Z',(.1,0,1),.20,.09),(THT,5,'Z','',(-.4,0,-1),.13,0),(TLD,3,'C','',(0,0,-1),.07,0)]
# jolts of things that are not a body hit: the camera follows the push of each
KICK=[(0.,(-1,0,.1),.09),(TB2,(-1,0,0),.05),(TUPJ,(0,0,1),.07),(5.85,(.2,0,1),.08),(6.25,(.2,0,1),.11),(6.65,(.2,0,1),.13),(TPO,(-1,0,-.2),.09),(TKO,(-1,0,.8),.13),(14.55,(-.4,0,.9),.06),(15.25,(-.4,0,.9),.06),(16.4,(0,0,-1),.15),(TBO+.1,(1,0,0),.03),(THO,(1,0,0),.05),(36.84,(0,0,1),.13),(TCL,(0,0,-1),.03)]
def knots(w):
    K=[(-5.,-5.),(60.,60.)];P_=[]
    for who,a,b,x,y,h in WIND:
        if w in who:P_.append((a,b,x,y,h))
    S_=sorted((h,n,who) for h,n,who,*_ in STOP if w in who);out=[]
    for i,(h,n,_) in enumerate(S_):
        nx=min([q[0] for q in P_ if q[0]>h]+[q[0] for q in S_[i+1:]]+[c for c in _HARD if c>h+1e-6]+[99.])
        e=min(h+n*F_*2.75,nx-.01);g=.080 if h==THK else .048 if n>=8 else .022 if n>3 else .012;out+=[(h,h),(h+2*F_,h+g),(h+n*F_,h+g+.005),(e,e)]   # he stands still when the body has already begun to give, not one frame before
    for a,b,x,y,h in P_:
        last=max([q[0] for q in out if q[0]<=a]+[max([c for c in _HARD if c<=a]+[-4.])]);s=max(last,a-.28);out+=[(s,s),(a,x),(b,y),(h,h)]
    D={}
    for u,v in out:D.setdefault(round(u,5),v)
    K=sorted(list(D.items())+K);assert all(q[1]>=p[1]-1e-9 for p,q in zip(K,K[1:])),[(p,q) for p,q in zip(K,K[1:]) if q[1]<p[1]];return np.array(K)
_HARD=(TPO,TKO,14.,16.2,23.2,24.6,31.2,34.2,34.56,36.8,39.2,39.86)
_KN={w:knots(w) for w in'CZ'}
tw=lambda w,t:float(np.interp(t,_KN[w][:,0],_KN[w][:,1]))
wc=lambda t:tw('C',t);wz=lambda t:tw('Z',t)
def between(f,nm,t):   # the stored movement has one body per frame. When the body clock runs slower or faster, the true body between two frames
    x=t*60;i=math.floor(x+1e-4);u=x-i
    if u<.02:return f(i/60+1e-5)
    p,q=f(i/60+1e-5),f((i+1)/60+1e-5)
    if p is None or q is None:return p if u<.5 else q
    if any(i/60+1e-4<c<=(i+1)/60+1e-4 for c in _HARD):return p
    (R0,T0),(R1,T1)=p['xf'],q['xf']
    if np.linalg.norm(wb(nm,p)['hip']-wb(nm,q)['hip'])>.6:return p if u<.5 else q
    o=dict(p)
    for k in p:
        if k=='xf' or k not in q:continue
        x,y=p[k],q[k]
        if k in('kL','kR'):x,y=KN(x),KN(y);o[k]=tuple(a*(1-u)+b*u for a,b in zip(x,y))
        elif isinstance(x,(float,int,np.floating)) and not isinstance(x,bool) and isinstance(y,(float,int,np.floating)):o[k]=x*(1-u)+y*u
        elif isinstance(x,np.ndarray) and isinstance(y,np.ndarray) and x.shape==y.shape:o[k]=x*(1-u)+y*u
    o['xf']=(slerpR(R0,R1,u),A(T0)*(1-u)+A(T1)*u);return o
CP0,ZP0=CP_,ZP_
CP_=lambda t:between(CP0,'C',wc(t));ZP_=lambda t:between(ZP0,'Z',wz(t))
def recoil(t):   # one kick along the blow, one small swing back, still. Nothing shakes without a reason
    o=np.zeros(3);f=1.
    for h,v,k in KICK+[(h,v,k) for h,_,_,_,v,k,_ in STOP]:
        d=t-h
        if -1e-6<=d<.55:o=o+nz(A(v,float))*k*math.exp(-d*9.5)*math.cos(d*19.)
    for h,n,_,_,_,_,p in STOP:
        d=t-h
        if p and -1e-6<=d<n*F_+.35:f*=1-p*(1. if d<n*F_ else (1-sm(t,h+n*F_,h+n*F_+.35)))
    return o,f
def buzz(t,cam,fov):   # 1 to 3 pixels, every frame the other way, only on the one who is hit, only while time stands still
    o={}
    for h,n,_,who,_,_,_ in STOP:
        d=t-h
        if who and -1e-6<=d<n*F_-1e-6:
            i=int(round(d*60));D=np.linalg.norm(A(cam[0])-A(cam[1]));px=D*2*math.tan(math.radians(fov)/2)/1920;r=np.cross(nz(A(cam[1])-A(cam[0])),A([0,0,1.]))
            for w in who:o[w]=(nz(r)*(1 if i%2 else -1)+A([0,0,.35*(1 if i%4<2 else -1)]))*px*(3.-1.8*i/n)
    return o
