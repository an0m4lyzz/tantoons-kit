# alive.py: what a body does while it "holds" a pose. A held pose is never a statue.
#   guard   weight rolls from foot to foot, small bounce, fists circle, breath      (feet stay planted)
#   strain  slow surges with a fine tremble                                          (feet stay planted)
#   air     thrown or falling: legs pedal for ground that is not there, arms balance
#   sink    under water: slow, wide, everything drifts and answers late
#   limp    knocked out: loose limbs trail behind the turn
#   breath  lying down, chest and head only
# Every stretch fades in and out, so strikes and contacts are untouched. LIFE: who, from, to, kind, amount, parts left alone
import math,numpy as np
A=lambda v:np.array(v,float)
LIFE=[('C',.12,1.02,'guard',1.55),('Z',.08,.62,'guard',1.4),('Z',1.2,1.8,'guard',1.4),('Z',1.8,2.75,'guard',1.24),('Z',3.6,4.36,'guard',1.4),('C',4.52,5.,'strain',1.22),('Z',4.56,5.,'strain',1.35),
 ('C',7.0,7.68,'air',.9),('Z',7.0,8.06,'air',.75,'HR'),('C',8.82,9.55,'strain',1.35),('C',9.70,10.8,'air',.7,'HL HR'),('Z',9.72,10.8,'air',1.,'HL'),('C',12.95,14.,'air',.65,'HL HR'),
 ('C',16.45,18.45,'sink',1.08),('Z',16.6,18.42,'sink',1.08),('C',19.62,20.2,'guard',1.24),('Z',20.3,21.0,'sink',0.6),('Z',21.0,22.1,'sink',0.54),('C',21.5,22.12,'sink',0.72),('C',22.34,23.2,'sink',1.32),('Z',22.42,23.2,'sink',0.96),
 ('Z',23.75,25.0,'strain',1.35),('C',24.6,25.45,'sink',0.72,'HL HR'),('C',25.8,26.24,'guard',1.4),('C',26.48,26.9,'sink',0.84),('C',28.86,29.42,'strain',1.22),('C',29.86,31.2,'strain',0.94),('Z',28.45,31.2,'sink',1.44,'HR HL'),
 ('C',31.2,34.18,'sink',0.34,'FL FR'),('Z',31.2,34.18,'sink',0.41,'HR'),('C',35.3,35.95,'sink',0.96),('Z',34.75,36.8,'limp',.8),('Z',36.8,39.2,'limp',1.),('C',40.75,41.96,'guard',1.4),('Z',39.95,41.96,'breath',1.)]
def fade(t,a,b,q=.16):
    q=min(q,(b-a)/2.5);u=min(1.,max(0.,(t-a)/q))*min(1.,max(0.,(b-t)/q));return u*u*(3-2*u)
def alive(nm,t,p):
    for q in LIFE:
        w,a,b,k,m=q[:5]
        if w!=nm or not a<t<b:continue
        no=q[5].split() if len(q)>5 else ();g=m*fade(t,a,b);x=t+(0 if nm=='C' else 1.7);s=lambda f,ph=0.:math.sin(x*f+ph);p=dict(p)
        def add(c,v):
            if c not in no:p[c]=(A(p[c])+A(v)*g) if isinstance(v,tuple) else p[c]+v*g
        if k=='guard':
            r=s(5.2);bn=abs(s(5.2,.6))   # the weight rolls, and dips at each change of foot
            add('hip',(.022*r,.014*s(5.2,1.1),-.026*(1-bn)));add('side',-.035*r);add('twist',.045*s(5.2,-.5));add('bend',.030*s(3.1,.4));add('hp',-.030*s(3.1,-.1));add('hy',.045*s(2.3));add('hr',.020*s(5.2,-1.))
            add('HL',(.016*s(5.2,-.8),.030*s(5.2,-1.2),.026*s(7.1,-.4)));add('HR',(.016*s(5.2,-.9),.030*s(5.2,-1.4),.026*s(7.1,-.7)))
        elif k=='strain':
            u=.5+.5*s(7.5);tr=s(74.)*.004
            add('hip',(.010*s(4.1),.030*(u-.5),-.022*u));add('bend',.075*(u-.5)+tr);add('twist',.080*s(4.1,-.4));add('side',.030*s(5.5));add('hp',.070*(.5-u));add('hr',.050*s(4.1,-1.));add('hy',.060*s(3.3));add('HL',(tr,.034*(u-.5)+tr,.018*s(8.3)));add('HR',(-tr,-.034*(u-.5),.018*s(8.3,1.)-tr))
        elif k=='air':
            f=8.6
            add('FL',(.0,.150*s(f),.060*s(f,1.6)));add('FR',(.0,-.150*s(f,.2),-.060*s(f,1.8)));add('fpL',.28*s(f,-.9));add('fpR',-.28*s(f,-.7));add('bend',.085*s(f*.5));add('twist',-.120*s(f,-.3));add('side',.070*s(f*.5,1.));add('hy',.110*s(f,-1.));add('hp',.080*s(f*.5,-.8));add('hr',.060*s(f*.7))
            add('HL',(.040*s(f*.9,.5),-.110*s(f*.9,-.5),.085*s(f*.9,1.1)));add('HR',(-.040*s(f*.9,1.4),.110*s(f*.9,-.2),.085*s(f*.9,2.6)))
        elif k=='sink':
            f=3.3
            add('FL',(.02*s(f*.7),.100*s(f),.050*s(f,1.5)));add('FR',(-.02*s(f*.7,1.),-.100*s(f,.3),-.050*s(f,1.9)));add('fpL',.24*s(f,-1.));add('fpR',-.24*s(f,-.7));add('bend',.070*s(f*.8,.6));add('twist',-.085*s(f,-.4));add('side',.055*s(f*.6,1.));add('hy',.070*s(f*.7,-1.));add('hp',.060*s(f*.8,-.5));add('hr',.055*s(f*.6,-.6))
            add('HL',(.045*s(f*1.1,.4),-.070*s(f*1.1,-.8),.075*s(f*1.1,.9)));add('HR',(-.045*s(f,1.5),.070*s(f,-.5),.075*s(f,2.4)))
        elif k=='limp':
            f=5.4
            add('FL',(.03*s(f*.8),.120*s(f),.070*s(f,1.3)));add('FR',(-.03*s(f*.8,1.),-.120*s(f,.8),.070*s(f,2.4)));add('fpL',.25*s(f,-1.));add('fpR',.25*s(f,.2));add('bend',.090*s(f*.7));add('side',.100*s(f*.7,1.2));add('twist',.120*s(f*.6));add('hy',.200*s(f,-1.2));add('hp',.120*s(f,-.6));add('hr',.150*s(f*.9,-1.));add('HL',(.060*s(f,.4),.130*s(f,-.6),.110*s(f,-1.2)));add('HR',(-.060*s(f,1.2),.130*s(f,.5),.110*s(f,-.3)))
        else:
            u=s(4.4);add('bend',.022*u);add('hp',-.018*s(4.4,-.6));add('hy',.050*s(1.6));add('hr',.030*s(1.9))
    return p
