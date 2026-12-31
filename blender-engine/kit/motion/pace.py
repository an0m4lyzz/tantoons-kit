# pace.py: the timing sheet. The choreography keeps its own clock ("story" seconds, the numbers in shots.py). This file says how long each story moment lasts on screen ("film" seconds).
#   HIT   (story moment of contact, load from, load to, load x, hold s [, recoil x])   the loaded pose is stretched, the strike itself is quick, the contact stays on screen, the recoil gets room
#   SLOW  (from, to, x)      a stretch that lasts x times as long. x = 0 cuts it out (only between two cuts)
import numpy as np
STRIKE=.07   # story seconds before a contact that run faster
HIT=[
 (1.25, 1.10,1.19,1.9,.17,1.25),    # the shadow lifts him
 (2.98, 2.80,2.88,1.3,.09,1.1),     # one punch at the air, and the shadow lands it
 (4.35, 4.17,4.27,2.1,.17,1.25),    # Kova, left hook to the ribs
 (5.35, 5.12,5.25,2.1,.17,1.30),    # Vane, the hammer on the guard
 (5.95, 5.83,5.89,1.7,.13,1.30),    # the shadow from behind
 (6.84, 6.58,6.70,2.0,.10,1.15),    # Vane, straight down
 (7.25, 7.10,7.18,1.5,.24,1.25),    # the third one
 (7.76, 7.66,7.72,1.4,.07,1.05),    # the door
 (15.00,14.80,14.92,1.9,.15,1.25),  # the parry
 (19.40,19.22,19.32,1.8,.10,1.15),(19.90,19.70,19.82,1.8,.13,1.15),(20.45,20.22,20.36,2.4,.28,1.30),   # jab, cross, liver
 (21.40,21.30,21.36,1.2,.12,1.20),  # the pillar
 (22.72,22.45,22.60,1.4,.13,1.25),  # the spinning elbow
 (27.95,27.70,27.86,1.9,.0,1.35),(28.80,28.50,28.70,1.9,.0,1.35),(29.75,29.46,29.66,2.0,.0,1.30),       # three misses: nothing stops the arm, so nothing holds
 (36.18,36.10,36.16,1.0,.07,1.0),(36.57,36.45,36.52,1.0,.12,1.1),(39.02,38.90,38.98,1.0,.14,1.2)]
SLOW=[(.30,1.0,1.06),(2.75,3.25,1.08),(1.9,2.75,1.10),(3.25,3.65,1.15),
 (12.6,13.4,1.10),(16.6,19.05,1.02),(20.62,21.2,1.12),(25.3,26.2,.94),
 (10.8,11.0,0.),(26.2,26.54,0.),(30.4,30.54,0.),(28.10,28.45,.70),(36.42,37.12,.88),(37.12,38.1,.90),   # nothing is told here twice
 (33.0,33.42,1.35),(33.42,33.78,1.55),(33.78,34.02,1.75),(34.02,34.2,1.25),   # the last punch: he takes all the time in the world
 (34.60,34.78,1.45),              # knuckles on the jaw, and nothing happens
 (34.78,35.06,3.1),               # it goes off: one picture, long enough to understand it
 (35.06,35.24,3.4),               # his eyes
 (35.24,35.46,0.),                # (the view from above is cut: one picture less to read)
 (35.46,35.80,2.35),              # wide: it runs through both of them
 (35.80,36.10,1.10)]
G=1920;_n=int(43*G);_t=np.arange(_n+1)/G;_m=np.ones(_n)
def _win(a,b,x,soft=.02):
    global _m
    u=_t[:-1];k=np.clip((u-a+soft)/(2*soft),0,1)*np.clip((b+soft-u)/(2*soft),0,1);_m*=x**k
for a,b,x in SLOW:
    if x>0:_win(a,b,x,.0005)
    else:_m[int(round(a*G)):int(round(b*G))]=0.
for h in HIT:
    t0,a,b,x,H,rc=h;_win(a,b,x);_win(t0-STRIKE,t0,.80,.004);_win(t0+.02,t0+.24,rc,.03)
for t0,*_,H,rc in HIT:i=int(round(t0*G));j=i+G//240;_m[i:j]=1+H*240 if H else _m[i:j]   # almost a freeze: only hair and cloth live on
_c=np.r_[0.,np.cumsum(_m)/G]
def F(t):return float(np.interp(t,_t,_c))                 # story -> film
def story(T):                                             # film -> story
    i=int(np.searchsorted(_c,T,side='right'))-1;i=max(0,min(_n-1,i));d=_c[i+1]-_c[i];return float(_t[i]+(0 if d<=0 else (T-_c[i])/d)/G)
def fr(t):return round(F(t)*60)/60                        # the film frame on which a story moment falls
CONTACT=[(h[0],h[4]) for h in HIT if h[4]>0]+[(34.6,.0)]
if __name__=='__main__':
    import json;print('film length',F(42.))
    for h in HIT:print(f'{h[0]:6.2f} -> {F(h[0]):6.2f}   load {F(h[2])-F(h[1]):.2f}  go {F(h[0])-F(h[2]):.2f}  hold {F(h[0]+1/240)-F(h[0]):.2f}')
