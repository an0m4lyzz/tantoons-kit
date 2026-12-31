# pace.py: the timing sheet. The choreography keeps its own clock ("story" seconds, the numbers in shots.py). This file says how long each story moment lasts on screen ("film" seconds).
#   HIT   (story moment of contact, load from, load to, load x, hold s [, recoil x])   the loaded pose is stretched, the strike itself is quick, the contact stays on screen, the recoil gets room
#   SLOW  (from, to, x)      a stretch that lasts x times as long. x = 0 cuts it out (only between two cuts)
import numpy as np
HIT=[   # the strike itself always runs in real time: 0.15 to 0.20 s from the first inch to contact, slow first, then as fast as a trained fist
 (1.25, 1.06,1.16,1.9,.15,1.10),    # the shadow lifts him
 (2.98, 2.80,2.88,1.3,.09,1.1),     # one punch at the air, and the shadow lands it
 (4.35, 4.09,4.18,2.2,.15,1.20),    # Kova, left hook to the ribs
 (5.35, 5.03,5.15,2.3,.17,1.20),    # Vane, the overhand on the guard
 (5.95, 5.83,5.89,1.7,.13,1.25),    # the shadow from behind
 (6.84, 6.54,6.64,1.9,.17,1.10),    # Vane, into the deck
 (7.25, 7.10,7.18,1.5,.24,1.20),    # the third one
 (7.76, 7.66,7.72,1.4,.07,1.05),    # the door
 (15.00,14.70,14.82,1.5,.15,1.15),  # the parry
 (19.40,19.14,19.25,1.4,.06,1.0),(19.90,19.63,19.72,1.6,.11,1.05),(20.45,20.16,20.27,2.5,.27,1.25),   # touch, punch, and the one that matters
 (21.40,21.30,21.36,1.2,.12,1.15),  # the pillar
 (22.72,22.45,22.60,1.2,.13,1.20),  # the spinning elbow
 (27.95,27.70,27.76,2.6,.0,1.15),(28.80,28.50,28.60,2.2,.0,1.15),(29.75,29.42,29.56,1.9,.0,1.15),       # three misses: nothing stops the arm, so nothing holds
 (36.18,36.10,36.16,1.0,.07,1.0),(36.57,36.45,36.52,1.0,.12,1.0),(39.02,38.90,38.98,1.0,.13,1.0)]
SLOW=[(.30,1.0,1.06),(2.75,3.25,1.08),(1.9,2.75,1.10),(3.25,3.65,1.15),
 (12.6,13.4,1.10),(16.6,19.05,1.02),(20.62,21.2,1.12),(25.3,26.2,.94),
 (10.8,11.0,0.),(26.2,26.54,0.),(30.4,30.54,0.),(28.10,28.45,.70),(36.42,37.12,.88),(37.12,38.1,.62),(38.1,39.02,.50),(39.04,39.6,1.25),   # nothing is told here twice
 (33.0,33.42,1.35),(33.42,33.78,1.55),(33.78,34.02,1.75),(34.02,34.2,1.25),   # the last punch: he takes all the time in the world
 (34.60,34.78,1.85),              # knuckles on the jaw, and nothing happens
 (34.78,35.06,2.5),               # it goes off: one picture, long enough to understand it
 (35.06,35.24,3.6),               # his eyes
 (35.24,35.46,2.1),                # (the view from above is cut: one picture less to read)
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
    t0,a,b,x,H,rc=h;_win(a,b,x);_win(t0+.02,t0+.24,rc,.03)
CRUSH={1.25:.030,4.35:.026,5.35:.022,6.84:.02,20.45:.030,19.90:.02,7.25:.02}   # how much of the story goes on inside the hold: he folds round the fist while everything stands still
for t0,*_,H,rc in HIT:w=CRUSH.get(t0,1/240);i=int(round(t0*G));j=i+max(1,int(round(w*G)));_m[i:j]=1+H/w if H else _m[i:j]   # almost a freeze: only hair and cloth live on
_c=np.r_[0.,np.cumsum(_m)/G]
def F(t):return float(np.interp(t,_t,_c))                 # story -> film
def story(T):                                             # film -> story
    i=int(np.searchsorted(_c,T,side='right'))-1;i=max(0,min(_n-1,i));d=_c[i+1]-_c[i];return float(_t[i]+(0 if d<=0 else (T-_c[i])/d)/G)
def fr(t):return round(F(t)*60)/60                        # the film frame on which a story moment falls
CONTACT=[(h[0],h[4]) for h in HIT if h[4]>0]+[(34.6,.0)]
if __name__=='__main__':
    import json;print('film length',F(42.))
    for h in HIT:print(f'{h[0]:6.2f} -> {F(h[0]):6.2f}   load {F(h[2])-F(h[1]):.2f}  go {F(h[0])-F(h[2]):.2f}  hold {F(h[0]+1/240)-F(h[0]):.2f}')
