"""Rostrum travel and local contact. Units: 1920 gate, output frame, degree.
Use positive velocities on the rail. A new camera direction starts only on
a different optical axis. No periodic scale, no camera impulse or jitter.
"""
from functools import lru_cache
from math import *
import os
import rail
from nulls import clamp, FOLLOW
# name, entry, exit, distance X/Y, velocity-law, shape, shape, linear component
# beta is a normalized positive acceleration/coast/deceleration profile.
# punch is a positive fast-in, low plateau, fast-out field, normalized *after*
# adding both tails. "arrival" is a continuous-power brake.
TRAVEL=(
 ('ascent',-6,50,-2057,-762,'beta',3,4,.02),
 ('wing',38,106,-2809,945,'beta',2,4,.014),
 ('air',81,143,-3782,581,'beta',3,2,.072),
 ('beam',134,195,611,-2475,'beta',4,3,.013),
 ('bloom',174,233,-1981,-668,'punch',5,4,.105),
 ('news',205,278,672,-3341,'beta',4,4,.021),
 ('drum',261,341,-3712,-570,'beta',4,2,.016),
 ('steel',314,391,-2974,923,'punch',4,7,.12),
 ('paper',365,432,-3645,247,'beta',3,2,.011),
 ('constellate',414,500,-607,-3965,'beta',3,5,.009),
 ('melt',480,552,-748,3610,'beta',3,5,.043),
 ('receive',535,610,-2413,931,'beta',2,4,.01),
 ('bite',571,650,94,-2938,'beta',4,5,.017),
 ('swallow',632,709,3209,-948,'beta',3,4,.025),
 ('wisp',676,758,-3501,369,'beta',4,2,.04),
 ('flare',724,800,-631,-3645,'beta',3,4,.033),
 ('wall',768,854,482,-3940,'beta',5,3,.061),
 ('mane',807,893,-2773,393,'beta',2,4,.007),
 ('roar',848,923,-3161,-313,'punch',5,3,.109),
 ('glass',873,968,3559,1111,'beta',3,4,.03),
 ('edge',920,1001,3816,-789,'beta',5,3,.073),
 ('reprise',951,1035,-3340,-1596,'beta',4,3,.013),
 ('jump',1001,1094,-4637,-521,'beta',4,3,.012),
 ('dark',1068,1144,-1123,-2461,'beta',4,2,.044),
 ('post',1097,1174,-3509,187,'beta',3,5,.009))
RUN={r[0]:r[1:] for r in TRAVEL}
SPRING=float(os.getenv('IRIS_SPRING',1))
LEN=float(os.getenv('IRIS_LENGTH',1))
@lru_cache(None)
def factors(a,b):
    # integral of s^a (1-s)^b
    denom=factorial(a)*factorial(b)/factorial(a+b+1)
    return tuple(((-1.)**j*comb(b,j)/(a+j+1)/denom,a+j+1) for j in range(b+1))
def glide(u,a,b):
    u=clamp(u);return sum(g*u**m for g,m in factors(a,b))
def fraction(t,k):
    s,e,_x,_y,kind,a,b,coast=RUN[k]
    u=(t-s)/(e-s)
    # In track-only overscan allow nonzero travel through each exposure.
    if kind=='punch':
        l=1/(a+1)+1/(b+1)
        q=clamp(u)
        r=((1-(1-q)**(a+1))/(a+1)+q**(b+1)/(b+1))/l
        r+=min(u,.0)/l+max(0.,u-1.)/l
    else:r=glide(u,a,b)
    return (1-coast)*r+coast*u
def travel(t,k,ref,layer=1.,delay=0.):
    a,b,dx,dy,*_=RUN[k]
    q=(fraction(t-FOLLOW*rail.TRAIL*delay,k)-fraction(ref,k))*layer*LEN
    return q*dx,q*dy
def far(t,k,ref,layer=1.,delay=0.):return travel(t,k,ref,layer,delay)[0]
def high(t,k,ref,layer=1.,delay=0.):return travel(t,k,ref,layer,delay)[1]
def decay(t,velocity=1.,period=14.,loss=.248,kind='elastic'):
    """x(0)=0, x'(0)=incoming velocity. The phase depends on elapsed frames,
    not the framerate at which the curve is viewed. Only the moving part rings."""
    if t<=0:return 0.
    if kind=='elastic':
        w=2*pi/period
        return velocity*sin(w*t)/w*exp(-loss*t)
    if kind=='critical':
        return velocity*t*exp(-loss*t)
    fast=loss*3.28
    return velocity*(exp(-loss*t)-exp(-fast*t))/(fast-loss)
def settle(t,arrival,distance,duration=17.,period=14.,loss=.29,ratio=.36,kind='elastic'):
    """An entrance from -distance to zero and a velocity-matched landing.
    At contact the slope is distance/duration * ratio. Tail strength is
    controlled without adding an unrelated camera scale bump."""
    u=(t-arrival)/duration
    if u>=0:return SPRING*decay(t-arrival,distance*ratio/duration,period,loss,kind)
    # Start at rest, accelerate through first third, keep the chosen speed
    # at contact. C1 at both joins. Some moves start off the film gate.
    if u<=-1.:return -distance
    p=1.+u
    return distance*(-1.+p*p*((3.-ratio)+(ratio-2.)*p))
def feather(t):
    return sum(SPRING*decay(t-p,v,13.9,.287) for p,v in ((15,3.27),(71,-2.64),(84,2.91),(119,-3.81),(318,3.14),(378,-2.9),(395,4.25),(687,-2.23),(982,5.04),(1016,-4.9),(1134,4.2)) if t>=p)
def parent(t,k,ref,lag=0.,level=1.):
    from nulls import Link
    return Link(*travel(t,k,ref,level,lag),0.,1.)
