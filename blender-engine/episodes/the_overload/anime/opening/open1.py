# THE OVERLOAD, first 5.4 s, movement made new. Film seconds everywhere. python3 open1.py strip out.jpg a b step cols [bare] | film out.mp4 a b fps W
import sys,os;_a=sys.argv[:];sys.argv=['style.py','-'];sys.path.insert(0,os.getcwd())
import style;from style import *;sys.argv=_a
import rag,subprocess,cast
CFG=dict(B=cast.BR,K=cast.KG);rig=cast.rig
def wb(w,p):
    G=rig.body(CFG[w],dict(p));R,T=p['xf'];o={k:R@A(G[k],float)+T for k in('ch','nk','hc','hip')}
    for L in'LR':o[L]={k:R@A(G[L][k],float)+T for k in('sh','el','h','hj','kn','an','sole')}
    o['HM']=R@G['HM'];o['CM']=R@G['CM'];return o
exec(open('flowlib.py').read())
lp=lambda a,b,u:A(a,float)*(1-u)+A(b,float)*u
def world_pose(q,x,y,z,R,wind=(0,.05,.02),t=0.):return fig(q,t,(x,y,z),R,wind)
SO=lambda x,y:A([x,y,0.])
exec(open('open1_cast.py').read())
if __name__=='__main__':
    m=sys.argv[1]
    if m=='strip':
        o,a,b,st,n=sys.argv[2],*map(float,sys.argv[3:6]),int(sys.argv[6]);W,H=(270,480);T=[];t=a
        while t<b-1e-6:
            im=np.clip(shoot1(t,W,H,2),0,255).astype(np.uint8)[...,::-1].copy();cv2.putText(im,f"{t:.2f}",(6,22),0,.6,(0,0,0),4);cv2.putText(im,f"{t:.2f}",(6,22),0,.6,(255,255,255),1);T.append(im);t+=st
        T+=[np.zeros_like(T[0])]*(-len(T)%n);cv2.imwrite(o,np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,90])
    else:
        SK=((3.7,4.32),);AIR=((2.9,4.05),(4.36,5.36));B_K=_bk();an.gate(an.check(B_K['B'],'B',cast.BR,cuts=CUT1,hits=HIT1+(3.70,),skid=SK,air=AIR,limp=((2.9,4.05),),contacts=((TEL,'Lel',ELT()),))+an.check(B_K['K'],'K',cast.KG,cuts=CUT1,hits=HIT1+(3.70,),skid=((2.6,3.4),(4.9,5.4))),allow=[(3.03,3.20,"Krag's right arm is outside the picture")])
        o,a,b,fps,W=sys.argv[2],*map(float,sys.argv[3:6]),int(sys.argv[6]);H=W*16//9;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','12','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for i in range(int(round(a*fps)),int(round(b*fps))):p.stdin.write(np.clip(shoot1(i/fps,W,H,int(os.environ.get('SSB','2'))),0,255).astype(np.uint8).tobytes())
        p.stdin.close();p.wait()
