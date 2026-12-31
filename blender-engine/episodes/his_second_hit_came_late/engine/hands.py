# hands.py: the hand is the end of the forearm. Run after human.py (python3 hands.py).
# Every pose used to say on its own where fingers and palm point, so the hand fought the arm: wrists at their limit, flips of more than 100 degrees in one frame.
# Now: 1. a fist stands in line with its forearm (a few degrees of give, no more)  2. the forearm twists only as far as a comfortable arm does, and the twist is followed as one unbroken angle, never the short way round
#      3. the wrist trails a little when the arm swings, and is rigid when it hits  4. fingers open and close over several frames
import os,sys,json,math,numpy as np
D=math.pi/180
CU={'fist':(4.3,)*4,'open':(.25,.15,.15,.3),'point':(.05,4.3,4.3,4.3),'three':(.1,.05,.1,4.3),'relax':(1.0,1.2,1.4,1.6),'claw':(1.3,1.0,1.1,1.5),'pluck':(.55,1.5,.35,.85),'pluck2':(1.45,.40,1.25,.30)}
FREE=dict(KL=((33.40,33.79),))          # a close-up that was posed by hand: only smoothed
SUP=dict(KL=((33.79,36.2),))            # the uppercut: palm to himself is right here
STRIKE=dict(KL=(4.35,19.40,20.45),KR=(19.90,),VR=(.12,5.35,6.84,15.0,22.72,27.95,28.80,29.75),VL=(4.00,))   # these hands hit something at these moments: their path belongs to force.py
REST=dict(KL=((33.40,36.3),(39.6,40.62)),KR=((1.60,1.92),(39.6,40.62)),VR=((6.80,7.65),),VL=())   # and here a hand holds on to something, or the climax steers it
def path(R,NF,CUTS,HIT):   # how far every wrist has to move to lie on one smooth curve
    from human import swing
    cut=np.array([sum(f/60+1e-6>=c-1e-6 for c in CUTS) for f in range(NF)]);T={}
    for k in('KL','KR','VL','VR'):
        M=np.zeros((NF,3));seg=[]
        for f in range(NF):
            if k not in R.get(f,{}):continue
            if seg and f==seg[-1][-1]+1 and cut[f]==cut[f-1]:seg[-1].append(f)
            else:seg.append([f])
        for g in seg:
            X=np.array([R[f][k][6] for f in g]);tm=np.array(g)/60;n=len(g);w=np.ones(n)
            for h in STRIKE[k]:w=np.minimum(w,np.clip(np.maximum((h-.20-tm)/.06,(tm-h-.14)/.08),0,1))
            for h in HIT:w=np.minimum(w,np.clip(np.maximum((h[0]-.02-tm)/.05,(tm-h[0]-.03)/.06),0,1))
            for a,b in REST[k]:w=np.minimum(w,np.clip(np.maximum((a-tm)/.08,(tm-b)/.08),0,1))
            pad=12;Y=np.concatenate([2*X[0]-X[1:pad+1][::-1],X,2*X[-1]-X[-pad-1:-1][::-1]]) if n>pad+1 else None   # the first and the last picture of a shot stay where they are
            if Y is None:continue
            S=gs(Y,np.ones(len(Y)),3.2)[pad:-pad];l=np.linalg.norm(X,axis=1)
            M[g]=(S-X)*(w*w*(3-2*w))[:,None]
        T[k[0]+'hp'+k[1]]=M
    return T
GRIP=dict(KL=((39.60,40.44),),KR=((39.60,40.44),))   # he hangs on the rim: the shot itself says where fingers and palm go
def one(f):
    import show,human;human.REC={};show.BARE=1;t=show.film(f/60+1e-5)
    show.setf(t);return f,dict(human.REC)
def gs(x,w,s):   # smooth along time with weights, x: (n,) or (n,k)
    n=len(x);r=int(3*s)+1;o=np.zeros_like(x,float)
    for i in range(n):
        a,b=max(0,i-r),min(n,i+r+1);k=np.exp(-.5*((np.arange(a,b)-i)/s)**2)*w[a:b]+1e-9;o[i]=(k@x[a:b])/k.sum()
    return o
def solve(R,NF,CUTS,HIT,OPENH):
    from human import nz,swing,rot,sgn,wristparts,soft
    cut=np.array([sum(f/60+1e-6>=c-1e-6 for c in CUTS) for f in range(NF)]);T={}
    for k in('KL','KR','VL','VR'):
        M=np.zeros((NF,13));nm,L=k;F=[f for f in range(NF) if k in R.get(f,{})];seg=[]
        for f in F:
            if seg and f==seg[-1][-1]+1 and cut[f]==cut[f-1]:seg[-1].append(f)
            else:seg.append([f])
        for g in seg:
            n=len(g);v=np.array([nz(R[f][k][0]) for f in g]);m=np.array([R[f][k][1] for f in g]);bq=np.array([R[f][k][2] for f in g]);tm=np.array(g)/60
            P=[m[0]-v[0]*(m[0]@v[0])]
            for i in range(1,n):P.append(swing(v[i-1],v[i])@P[-1])
            P=np.array([nz(p-w*(p@w)) for p,w in zip(P,v)])
            am=np.unwrap([sgn(P[i],m[i],v[i]) for i in range(n)]);wm=np.clip((bq-.12)/.3,.03,1)
            W=np.array([wristparts(v[i],R[g[i]][k][3],R[g[i]][k][4],m[i]) for i in range(n)]);ro=W[:,0]/D
            op=np.array([any(a-.02<=t<b+.02 for a,b in OPENH[nm]) for t in tm]);fr=np.array([any(a<=t<b for a,b in FREE.get(k,())) for t in tm]);su=np.array([any(a<=t<b for a,b in SUP.get(k,())) for t in tm])
            rr=np.array([soft(x,60,85) if o or q or s_ else soft(x,24,48) for x,o,q,s_ in zip(ro,op,fr,su)]);wr=np.clip((165-abs(ro))/45,.03,1)
            fl=np.array([soft(x/D,34,55) if o or q else soft(x/D,4,9) for x,o,q in zip(W[:,1],op,fr)]);sd=np.array([soft(x/D,14,24) if o or q else soft(x/D,3,7) for x,o,q in zip(W[:,2],op,fr)])
            # a flip of the reference while the arm is straight is not a turn of the hand
            a=gs(am,wm,3.5)+gs(rr,wr,3.5)*D;fl=gs(fl,np.ones(n),2.5);sd=gs(sd,np.ones(n),2.5);a=gs(a,np.ones(n),1.2)
            for _ in range(60):   # no palm turns faster than 14 degrees in a frame against its own forearm
                if n<3 or abs(np.diff(a)).max()<14*D:break
                hot=np.convolve(np.abs(np.diff(a,prepend=a[0]))>13*D,np.ones(7),'same')>0;b=gs(a,np.ones(n),1.6);a=np.where(hot,b,a)
            lag=np.array([v[max(0,i-2)] for i in range(n)]);dr=lag-v;dr=dr-v*np.einsum('ij,ij->i',dr,v)[:,None];q=np.linalg.norm(dr,axis=1);dr=dr*(np.minimum(q*.45,math.sin(8*D))/(q+1e-9))[:,None]
            near=np.array([min([1.]+[max(0.,-.12-(t-h[0]),(t-h[0])-.08) for h in HIT]) for t in tm]);dr=gs(dr*np.clip(near/.08,0,1)[:,None],np.ones(n),1.5)
            K=np.array([CU[R[f][k][5]] if isinstance(R[f][k][5],str) else np.ravel(R[f][k][5]) for f in g],float);Ks=gs(K,np.ones(n),2.2)
            for i,f in enumerate(g):
                if any(a-.01<=tm[i]<b for a,b in GRIP.get(k,())):continue
                n1=rot(v[i],a[i])@P[i];x=np.cross(v[i],n1);th=math.hypot(fl[i],sd[i])*D;d=v[i] if th<1e-6 else nz(v[i]*math.cos(th)+(n1*fl[i]+x*sd[i])*D/th*math.sin(th));d=nz(d+dr[i]);S=swing(v[i],d);M[f,:3]=v[i];M[f,3:6]=d;M[f,6:9]=S@n1;M[f,9:]=Ks[i]
        T[nm+'hd'+L]=M
    return T
if __name__=='__main__':   # python3 hands.py : first the path (a), then, with the new path, wrist and fingers (b). About ten minutes
    import subprocess
    if len(sys.argv)<2:[subprocess.run([sys.executable,'hands.py',m],check=True) for m in'ab'];sys.exit()
    m=sys.argv[1];os.environ['NOHAND']='1' if m=='a' else '2'
    from multiprocessing import Pool
    import pickle,show,pace
    from fps import SNF
    pk=f'/tmp/handraw_{m}.pkl'
    if 'again' not in sys.argv:
        with Pool() as p:R=dict(p.map(one,range(SNF),20))
        pickle.dump(R,open(pk,'wb'))
    R=pickle.load(open(pk,'rb'));fn='joints.npz';O=dict(np.load(fn))
    if m=='a':
        O={k:v for k,v in O.items() if 'hd' not in k and 'hp' not in k};Q=path(R,SNF,show.CUTS,pace.HIT);O.update(Q)
        for k,v in Q.items():q=np.linalg.norm(v,axis=1);print(k,'largest move',round(q.max()*100,1),'cm at',round(q.argmax()/60,2))
    else:
        T=solve(R,SNF,show.CUTS,pace.HIT,show.OPENH);O.update(T);c=[round(x*60) for x in show.CUTS]
        for k,M in T.items():a=M[1:,6:9];b=M[:-1,6:9];s=np.degrees(np.arccos(np.clip((a*b).sum(1),-1,1)))*(abs(a).sum(1)>0)*(abs(b).sum(1)>0);s[[x+d for x in c for d in(-2,-1,0) if 0<=x+d<len(s)]]=0;print(k,'fastest palm turn',round(s.max()),'deg at story',round((s.argmax()+1)/60,2),'over 25:',[round(float((i+1)/60),2) for i in np.flatnonzero(s>25)][:20])
    np.savez_compressed(fn,**O)
