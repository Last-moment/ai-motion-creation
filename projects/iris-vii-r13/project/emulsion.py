from math import exp,sqrt,pi,sin
from functools import lru_cache
import os,bisect
from pathlib import Path
import csv
import express
from score import step
SPEED=float(os.environ.get('IRIS_GATE_SHIFT','1'))
LIGHT=float(os.environ.get('IRIS_EXPOSURE','1'))
TAIL=float(os.environ.get('IRIS_FX_TIME','1'))
CROSS={
  43:(.31,2.61),168:(.42,2.22),221:(.39,2.41),290:(.42,2.33),
  316:(.27,2.23),351:(.49,2.29),443:(.41,2.16),464:(.29,2.43),
  503:(.36,2.3),557:(.39,2.31),592:(.33,2.26),613:(.43,2.45),
  668:(.34,2.57),744:(.47,2.32),761:(.34,2.38),819:(.47,2.61),
  864:(.39,2.24),908:(.31,2.29),945:(.38,2.12),982:(.26,2.36),
  1012:(.33,2.45),1126:(.173,2.09),22:(.26,2.51),63:(.47,2.36),
  153:(.36,2.1),193:(.23,2.47),687:(.4,2.29),835:(.41,2.37)}
def shoulder(q,span,mass,base,peak):
    """Integral of velocity base+(peak-base)*(2*t^p-t^2p).
    Its derivative hits zero at the join. Area fixed by the contact point.
    'base' is nonzero off the film where a mask can start in flight.
    """
    if q<=0:return 0.
    if q>=1:return mass
    a=(mass/span-base)/(peak-base)
    assert .005<a<.91,(span,mass,base,peak)
    r=1-a
    p=(3*r+sqrt(9*r*r+8*a*r))/(4*a)
    v=q**p
    return span*q*(base+(peak-base)*v*(2./(p+1.)-v/(2.*p+1.)))
def through(t,centre,u,v,m):
    b,k=CROSS[centre];d=u+v
    if t<=centre:return shoulder(1+(t-centre)/u,u/d,m,b,k)
    return 1.-shoulder(1-(t-centre)/v,v/d,1.-m,b,k)
def gate(t,a,u,v,mode,m,prev):
    if not SPEED:return prev
    if mode in (6,7):
        # A travelling film cannot start with a naked velocity jump. The
        # second curve pulls weight off the peak into the first and last
        # full two exposures. It is silent exactly outside the gate.
        from dolly import glide
        q=(t-a+u)/(u+v)
        e,b,weight={97:(2,2,.424),240:(2,1,.386),414:(1,2,.392),
                    715:(1,1,.407),1056:(1,2,.47),1093:(2,1,.5)}[a]
        return prev+(glide(q,e,b)-prev)*weight*SPEED
    if a not in CROSS:return prev
    k=through(t,a,u,v,m)
    return prev+SPEED*(k-prev)
def sat(q):return min(1.,max(0.,q))
# Delayed rays are reflections. The line of ink stays in motion even when
# its amount obeys a different law. Returns a value, never a new film time.
def progress(u,k):
    return express.tide(sat(u),k)
def expose(t,a,b,c,d,inlaw='pickup',outlaw='cast',p=2.,r=4.,decay=.04):
    if t<=a-p or t>=d+r:return .0
    if t<b:
        q=(t-a+p)/(b-a+p)
        cap=min(.377,1.53/(b-a+p))
        if q>1-cap:
            end=(1.-q)/cap;q=1.-cap*end*end*(2.-end)
        u=progress(q,inlaw)
        # Pull the initial fade out of the visible range. Only the rising
        # body can travel fast into contact, the contact must be quiet.
        lead=min(.43,1.8/(b-a+p))
        w=min(1.,q/lead)
        return u*(w*(2.-w))*(1-(1.-q)*.11)*(.866+.134*step(q,.41,1.))
    if t<c:return 1.-decay*step(t,b,c)
    u=(t-c)/(d+r-c)
    head=min(.33,1.43/(d+r-c))
    if u<head:
        t0=u/head;u=head*t0*t0*(2.-t0)
    w=progress(u,outlaw)
    return (1.-decay)*(1.-w)*(1.-.74*step(u,.69,1.))
def add_event(t,items):
    v=0.
    for n,left,right,r in items:
        q=(t-n)/(left if t<n else right)
        if abs(q)<4.:v+=r*exp(-.5*q*q)
    return v
# Order independent path. These measurements come from the drawing point
# of the real plate. They drive shutter length and the extra optical track.
import passage
TRACK_FILE=Path(__file__).resolve().parent/('meter_R2.csv' if os.getenv('IRIS_V3','1')=='0' else 'meter.csv')
@lru_cache(1)
def rail_data():
    with TRACK_FILE.open(encoding='utf8')as fp:
        return tuple(tuple(map(float,row))for row in list(csv.reader(fp))[1:])
def vector(n):
    return rail_data()[max(0,min(1169,int(n)))]
def body(t):
    i=max(0,min(1169,int(t)))
    u=sat(t-i)
    return tuple(p+u*(q-p)for p,q in zip(vector(i),vector(i+1)))
def size(n,prev,marked):
    if not LIGHT:return prev
    *_,d=vector(n)
    near=min(1.,d/118.)
    z=.214+.303*near+.064*min(1.,max(0.,d-114)/147.)
    if 415<=n<441:z*=.86
    # The flower centre and its anthers travel different distances.
    # One moving rim must remain readable through the luminous transfer.
    if 176<=n<208:z*=1.-.28*min(1.,(n-176)/5.,(208-n)/6.)
    if 1024<=n<=1036:z*=1.-.21*min(1.,(n-1024)/4.,(1036-n)/3.)
    if 813<=n<=827:z*=1.-.19*min(1.,(n-813)/4.,(827-n)/4.)  # still need to count the four points
    if 1122<=n<1145:z=max(.325,z)
    if n>=1145:z=min(.236,z)
    import passage
    if marked and passage.FX and n in (508,754,890):
        z*={508:.965,754:.922,890:.926}[n]
    elif marked:
        z=min(.238,.121+near*.123)
        if n in (16,184,262,367,508,828,1118,1138):z=.128+.021*near
        if n in (54,90,302,401,436,454,641,976,1034):z=min(.263,z+.026)
    return prev+LIGHT*(z-prev)
def samples(n,old,marked):
    if not LIGHT:return old
    d=vector(n)[-1]
    k=(9 if d<16 else 11 if d<30 else 15 if d<51 else 19 if d<86 else 23 if d<133 else 27 if d<206 else 33)
    import passage
    if marked and not (passage.FX and n in (508,754,890)):k=9 if d<65 else 13 if d<160 else 17
    return max(k,old)
@lru_cache(64)
def shutter(n):
    weight=[.48+(.79*sin(pi*(i+.5)/n)**2+.57*sin(pi*(i+.5)/n)) * LIGHT for i in range(n)]
    total=sum(weight)
    return [q/total for q in weight]
