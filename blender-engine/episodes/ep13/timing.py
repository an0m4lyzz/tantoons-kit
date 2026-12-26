import math,json,random
import numpy as np
import rig
A=np.array;pi=math.pi;mix=rig.mix
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def sm(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def eo(t,a,b,p=3):return 1-(1-cl((t-a)/(b-a)))**p
def ei(t,a,b,p=3):return cl((t-a)/(b-a))**p
def back(t,a,b,s=1.7):x=cl((t-a)/(b-a))-1;return 1+(s+1)*x**3+s*x*x
EZ=dict(s=sm,o=eo,i=ei,b=back,l=lambda t,a,b:cl((t-a)/(b-a)),h=lambda t,a,b:float(t>=b))
def kf(t,K):   # [(time,value[,ease into this key])]
    if t<=K[0][0]:return A(K[0][1],float)
    for a,b in zip(K,K[1:]):
        if t<b[0]:u=EZ[b[2] if len(b)>2 else 's'](t,a[0],b[0]);return A(a[1],float)*(1-u)+A(b[1],float)*u
    return A(K[-1][1],float)
def pk(t,K):
    if t<=K[0][0]:return dict(K[0][1])
    for a,b in zip(K,K[1:]):
        if t<b[0]:return dict(mix(a[1],b[1],EZ[b[2] if len(b)>2 else 's'](t,a[0],b[0])))
    return dict(K[-1][1])
def pulse(t,t0,d):return math.exp(-(t-t0)*d) if t>=t0 else 0.
def nse(t,s):return math.sin(t*37.1+s)*.6+math.sin(t*61.7+s*2.3)*.4

def P_(base,**k):o=dict(base);o.update({a:(A(b,float) if isinstance(b,(tuple,list)) else b) for a,b in k.items()});return o
