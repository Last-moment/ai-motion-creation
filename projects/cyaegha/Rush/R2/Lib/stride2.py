"""Metric camera travel for planar tracking shots.
The RMS velocity of a projected plane can be integrated independently of
the speed of the performer. Reparameterise the illustrated path by that
length; the character clip keeps its own uninterrupted 60 fps timeline.
"""
from functools import lru_cache
import numpy as np
from math import cos,sin
from frame import ratio
@lru_cache(64)
def distance(pose,length):
 v=np.linspace(0.,1.,int(length*10)+1)
 a=np.asarray([pose(u)[:4] for u in v])
 x,y,w,theta=a.T
 s=np.log(w)
 dx,dy,ds,dt=np.diff(x),np.diff(y),np.diff(s),np.diff(theta)
 px=.5*(x[1:]+x[:-1]);py=.5*(y[1:]+y[:-1])
 U=dx-px*ds+py*dt
 V=dy-py*ds-px*dt
 d=np.sqrt(U**2+V**2+(ds**2+dt**2)*.244)
 q=np.r_[0.,np.cumsum(d)]
 return v,q/q[-1],q[-1]/length
def travel(pose,f,length):
 v,q,speed=distance(pose,length)
 u=float(np.interp(f/length,q,v))
 if f<0.:u=f/length*v[1]/q[1]
 if f>length:u=1.+(f/length-1.)*(1.-v[-2])/(1.-q[-2])
 return pose(u)
def gate(a,x,y,margin=.014):
 # All four corners must remain inside the film, even while banking.
 c,s=cos(a),sin(a)
 ax=abs(c);ay=abs(s)
 p=abs(c*x+s*y)
 q=abs(c*y-s*x)
 return max(ratio*ax+ay+2.*p,ratio*(ax+ratio*ay+2.*q))+margin
