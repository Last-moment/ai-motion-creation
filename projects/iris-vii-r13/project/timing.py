"""Time primitives, written for IRIS II. The sampling unit is one 60 Hz frame.
Do not warp output time. The geometry is evaluated at shutter sub-times,
but a change of artwork belongs to a single exposure."""
from score import *
from functools import lru_cache

def carry_through(f, a, b, entry=4.8, exit=5.1, power=5.0, base=.62):
    """Integral of a positive velocity field: a fast entry, a coast, a fast exit.
    Entry and exit are ADDITIONS to base speed, before normalisation.
    No negative velocity and no stationary extremum when base is positive.
    """
    u=at(f,a,b)
    p=power+1.
    return (base*u+(entry*(1.-(1.-u)**p)+exit*u**p)/p)/(base+(entry+exit)/p)
def gate(f,a,b,ex=.42,ey=.63):
    """Fast travel that never rests, with incoming & outgoing tails."""
    return carry_through(f,a,b,4.8*ex,5.1*ey,4,.44)
def crisp(f,keys):
    """(frame,value,curve to next). Every segment needs a shape.
    x = both ends fast, > accelerate, < brake, = constant, | cut, _ hold.
    tuple = carry_through parameters or a length-one power.
    integer holds switch ON the new plate, never during shutter integration."""
    if f<=keys[0][0]:return keys[0][1]
    for m,v in zip(keys,keys[1:]):
        a,g,k=m;b,h=v[:2]
        if f>b:continue
        if k in ('|','_'):return h if fr(f)>=b else g
        if k=='=':q=at(f,a,b)
        elif k=='x':q=carry_through(f,a,b)
        elif k=='<':q=fall(f,a,b,3.6)
        elif k=='>':q=wind(f,a,b,3.2)
        elif k=='v':q=step(f,a,b)
        elif isinstance(k,tuple):q=carry_through(f,a,b,*k)
        elif isinstance(k,(float,int)) and k!=0:
            q=wind(f,a,b,k) if k>0 else fall(f,a,b,-k)
        else:raise ValueError(k)
        return lerp(g,h,q)
    return keys[-1][1]

def ratchet(f,cues,steps=(.725,1.055,1.,1.)):
    """One click in a mechanical iris. Overshoot the mark and seat on it.
    Index by the output frame to avoid mixing two different positions."""
    n=fr(f)
    k=sum(n>=t for t in cues)
    if not k:return 0.
    dt=n-cues[k-1]
    return k-1+(steps[dt] if dt<len(steps) else 1.)

def index_time(f,start,stop,step_size=2):
    return min(stop,max(start,start+((fr(f)-start)//step_size)*step_size))

def land(f,a,b,launch=1.0,returning=.0):
    """Single-outward crossing with a hold. Endpoint is a physical stop."""
    u=at(f,a,b)
    return 1.-(1.-u)**(3.4*launch)+returning*6.75*u*u*(1.-u)

def dolly(f,frames):
    """Interpolate positive magnification in log scale."""
    return exp(drive(f,[(k[0],math.log(k[1]),*k[2:]) for k in frames]))

def offset_pulse(f,cues,steps):
    n=fr(f)
    dt=n-near(f,cues)
    return steps[dt] if 0<=dt<len(steps) else 0.

from nulls import FOLLOW,clamp,cubic,slope
def drive(f,keys):
    """Ease a join's velocity through a very short Hermite shoulder.
    Preserve the actual key value. Outside +/-1.55f the source speed
    survives. A cut, a pin or the first exposure has no such shoulder.
    """
    original=crisp(f,keys)
    if not FOLLOW or len(keys)<3:return original
    for j in range(1,len(keys)-1):
        t,x,k=keys[j]
        if abs(f-t)>=1.55 or f==t:continue
        a,u,p=keys[j-1];b,y=keys[j+1][:2]
        if min(t-a,b-t)<.1 or k=='|' or p=='|':continue
        h=min(1.55,(t-a)*.468,(b-t)*.468)
        if not t-h<f<t+h:continue
        l=r=0.
        eps=.0015
        if p!='_':l=(x-crisp(t-eps,keys))/eps
        if k!='_':r=(crisp(t+eps,keys)-x)/eps
        tangent=slope(l,r,t-a,b-t)
        if f<t:
            left=t-h;v=crisp(left,keys)
            lv=(crisp(left+eps,keys)-crisp(left-eps,keys))/(2*eps)
            sec=(x-v)/h
            value=cubic((f-left)/h,v,x,lv*h,math.copysign(min(abs(tangent),abs(sec)*2.6),tangent)*h)
        else:
            right=t+h;v=crisp(right,keys)
            rv=(crisp(right+eps,keys)-crisp(right-eps,keys))/(2*eps)
            sec=(v-x)/h
            value=cubic((f-t)/h,x,v,math.copysign(min(abs(tangent),abs(sec)*2.6),tangent)*h,rv*h)
        return original+FOLLOW*(value-original)
    return original

def impulse(f,cues,values):
    # Continuous attack/decay for moving matter. The ink gate continues
    # to use integer exposures, with no interpolation on hidden layers.
    if not FOLLOW:return offset_pulse(f,cues,values)
    from nulls import motion
    t=max((j for j in cues if j-.94<=f),default=-99)
    v=motion(f-t,((-1.,0.),)+tuple((float(i),float(v)) for i,v in enumerate(values))+((float(len(values)),0.),))[0]
    return v
