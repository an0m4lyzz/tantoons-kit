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
LIFE=[('V',.30,1.06,'guard',1.0,'HR'),('K',1.22,1.8,'strain',1.),('V',1.8,2.28,'guard',1.2),('V',2.9,3.6,'guard',1.1),('K',1.8,3.6,'guard',.5),('V',4.45,5.0,'strain',1.2),('K',4.40,5.,'strain',.7),
 ('K',8.0,8.62,'air',.8,'HR HL'),('K',8.80,9.5,'air',.7),('V',8.05,8.4,'air',.4),('V',8.8,9.5,'air',.8),('V',10.55,11.,'guard',1.1),('K',12.2,12.6,'guard',1.2),('K',12.6,13.05,'guard',1.4),('K',13.5,14.,'guard',1.4),('V',12.95,14.,'guard',1.3),
 ('V',15.2,16.4,'strain',.55),('K',15.2,16.4,'guard',.9),('V',16.4,18.6,'guard',.55),('K',18.6,19.05,'guard',1.3),('V',18.6,19.2,'guard',1.2),('K',20.55,21.2,'guard',1.),('V',20.55,21.2,'strain',1.1),('V',21.45,21.95,'strain',1.3),('K',21.2,22.2,'guard',1.2),('K',22.85,23.8,'guard',1.),
 ('K',23.8,24.3,'guard',.9),('K',24.7,26.2,'strain',.6),('V',23.8,26.2,'guard',.8),('K',26.2,28.8,'guard',.7),('V',30.0,31.6,'strain',.6,'HR'),('K',30.0,34.1,'strain',.55),('V',31.6,34.1,'strain',.5),('V',34.9,36.8,'limp',.8),('K',35.2,36.8,'strain',.6),('V',36.8,39.2,'limp',1.),('V',39.8,41.96,'breath',1.),('K',40.95,41.96,'guard',1.2)]
def fade(t,a,b,q=.16):
    q=min(q,(b-a)/2.5);u=min(1.,max(0.,(t-a)/q))*min(1.,max(0.,(b-t)/q));return u*u*(3-2*u)
def alive(nm,t,p,own=None):   # own: (kind, amount[, parts left alone]) for this shot
    for q in ([(nm,t-1.,t+1.,*own)] if own else LIFE if own is None else []):
        w,a,b,k,m=q[:5]
        if w!=nm or not a<t<b:continue
        no=q[5].split() if len(q)>5 else ();g=m*fade(t,a,b);x=t+(0 if nm=='K' else 1.7);s=lambda f,ph=0.:math.sin(x*f+ph);p=dict(p)
        def add(c,v):
            if c not in no:p[c]=(A(p[c])+A(v)*g) if isinstance(v,tuple) else p[c]+v*g
        if k=='guard':
            g*=.75;r=s(2.6);bn=.5+.5*s(2.6,.6)   # the weight rolls, and dips at each change of foot
            add('hip',(.022*r,.014*s(2.6,1.1),-.026*(1-bn)));add('side',-.035*r);add('twist',.045*s(2.6,-.5));add('bend',.030*s(2.6,.4));add('hp',-.030*s(2.6,-.1));add('hy',.045*s(1.3));add('hr',.020*s(2.6,-1.))
            add('HL',(.016*s(2.6,-.8),.030*s(2.6,-1.2),.026*s(2.6,-.4)));add('HR',(.016*s(2.6,-.9),.030*s(2.6,-1.4),.026*s(2.6,-.7)))
        elif k=='strain':
            g*=.75;u=.5+.5*s(3.6);tr=0.   # one deep breath after the other, no tremble
            add('hip',(.010*s(1.8),.030*(u-.5),-.022*u));add('bend',.075*(u-.5)+tr);add('twist',.080*s(1.8,-.4));add('side',.030*s(1.8,.6));add('hp',.070*(.5-u));add('hr',.050*s(1.8,-1.));add('hy',.060*s(1.8,.3));add('HL',(tr,.034*(u-.5)+tr,.018*s(3.6)));add('HR',(-tr,-.034*(u-.5),.018*s(3.6,1.)-tr))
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
