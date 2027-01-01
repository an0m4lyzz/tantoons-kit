exec(open('hero.py').read())
for f in('a_cast.py','b_cast.py','c_cast.py','d_cast.py'):exec(open(f,encoding='utf-8').read())
import multiprocessing as mp,time
fs=dict(b=lambda:cb(1.),z=lambda:zb(1.),c=lambda:cw(20.),y=lambda:zw(20.),d=lambda:(cd(41.),z2(40.),z2(38.)))
t=time.time();P_=[mp.get_context('fork').Process(target=f) for f in(lambda:(fs['b'](),fs['c']()),lambda:(fs['z'](),fs['y'](),fs['d']()))];[p.start() for p in P_];[p.join() for p in P_];print('baked',round(time.time()-t))
def chk(key,nm,P_,t0,cuts,hits,strikes=(),skid=(),air=()):an.check(P_,nm,CFG[nm],cuts=[x-t0 for x in cuts],hits=[h-t0 for h in hits],skid=tuple((x-t0,y-t0) for x,y in skid),air=tuple((x-t0,y-t0) for x,y in air),strikes=tuple((h-t0,L) for h,L in strikes),t0=t0)
if len(sys.argv)>1:
    cb(1.);zb(1.);cw(20.);zw(20.)
    chk('c','C',_PB['c'],0.,CUTB,HCA,((THK,'L'),(5.10,'R')),((0,.7),(1.05,1.7),(3.9,4.2),(6.28,6.5)),((3.4,3.95),(5.16,6.3),(6.6,16.4)));chk('z','Z',_PB['z'],0.,CUTB,HZA,(),((0,.2),(4.4,4.9)),((4.45,4.65),(5.05,16.4)));chk('cw','C',_PB['cw'],S1,CUTWC,HCW,((TUC,'R'),),(),((16.,29.4),(34.5,37.)));chk('zw','Z',_PB['zw'],S1,CUTWZ,HZW,((THZ,'R'),),(),((16.,37.),))
