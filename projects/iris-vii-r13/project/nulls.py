"""World space controllers in design units, sampled at the shutter time.
The parent is an invisible 2D/3D attachment, never a flattened screen plate.
Local motion, parent lag, and one-exposure ink switching are independent.
"""
import os,math
from functools import lru_cache
from dataclasses import dataclass
from bisect import bisect_right
from contextlib import contextmanager
FOLLOW=float(os.getenv('IRIS_FOLLOW','1'))
PACING=os.getenv('IRIS_PACING','phrased')!='grid'
def clamp(x,lo=0.,hi=1.):return min(hi,max(lo,x))
def cubic(u,a,b,v,w):
    # Hermite interpolation. v,w are displacements per entire span.
    return a+u*(v+u*((3*(b-a)-2*v-w)+u*(2*(a-b)+v+w)))
def slope(x,y,dx,dy):
    if x*y<=0:return 0.
    return 3*(dx+dy)/((2*dy+dx)/x+(dy+2*dx)/y)
@lru_cache(maxsize=384)
def strips(keys):
    ext=[r[0] for r in keys]
    spans=[b-a for a,b in zip(ext,ext[1:])]
    assert min(spans)>0
    vv=[]
    for z in zip(*[r[1:] for r in keys]):
        ss=[(b-a)/d for a,b,d in zip(z,z[1:],spans)]
        vv.append([ss[0]]+[slope(x,y,dx,dy) for x,y,dx,dy in zip(ss,ss[1:],spans,spans[1:])]+[ss[-1]])
    return ext,spans,list(zip(*vv))
def motion(t,keys):
    ext,spans,v=strips(keys)
    if t<=ext[0]:return keys[0][1:]
    if t>=ext[-1]:return keys[-1][1:]
    j=bisect_right(ext,t)-1;d=spans[j]
    u=(t-ext[j])/d
    return tuple(cubic(u,a,b,x*d,y*d) for a,b,x,y in zip(keys[j][1:],keys[j+1][1:],v[j],v[j+1]))
@dataclass(frozen=True,slots=True)
class Link:
    x:float=0.
    y:float=0.
    r:float=0.
    s:float=1.
    def at(self,x,y):
        a=math.radians(self.r);u=math.cos(a)*self.s;v=math.sin(a)*self.s
        return (self.x+x*u-y*v,self.y+x*v+y*u)
    def over(self,o):
        if o is ORIGIN:return self
        if self is ORIGIN:return o
        return Link(*self.at(o.x,o.y),self.r+o.r,self.s*o.s)
    def box(self,x,y,w,h,roll):
        x,y=self.at(x,y)
        return x,y,w*self.s,h*self.s,roll+self.r
ORIGIN=Link()
def attach(cx,cy,dx=0.,dy=0.,angle=0.,zoom=1.):
    if not FOLLOW:return ORIGIN
    a=angle*FOLLOW;s=math.exp(math.log(max(.2,zoom))*FOLLOW)
    x,y=Link(0.,0.,a,s).at(cx,cy)
    return Link(cx+dx*FOLLOW-x,cy+dy*FOLLOW-y,a,s)
@contextmanager
def mount(e,p):
    prev=e.link
    e.link=prev.over(p)
    try:yield
    finally:e.link=prev
def carry(t,keys,pivot,age=0.,gain=1.,weight=0.):
    if not FOLLOW:return ORIGIN
    x,y,a,z=motion(t-age,keys)
    if weight:
        q=motion(t-age-.82,keys)
        x,y,a,z=[v+(v-l)*weight for v,l in zip((x,y,a,z),q)]
    return attach(*pivot,x*gain,y*gain,a*gain,1.+z*.01*gain)
def recoil(f,events,period=12.,decay=4.,phase=0.):
    # Impulse response. A short launch is followed by a long, light settle.
    s=0.
    for hit,g in events:
        dt=f-hit-phase
        if 0<dt<decay*9.:
            s+=g*math.exp(-dt/decay)*math.sin(2*math.pi*dt/period)
    return s
def soft(t,p,extension=0.):
    return math.copysign(p*(1.-math.exp(-abs(t)/p))+extension*abs(t),t)
def follow(get,f,lag,floor,lead=.18):
    # Read the entire parent at previous sub-frame dates. Independent of
    # render order, so scrubbing and one-frame exports have identical poses.
    a=get(max(floor,f-lag));b=get(max(floor,f-lag-1))
    return tuple(x+lead*(x-y) for x,y in zip(a,b))
# Stage keys describe choreography, publication frames are independently cut.
# Inside the carried portions the render still samples the real moving geometry.
# Guards keep imagery from the other side of a cut out of the shutter.
CUES=(
 (0,0),(20,20),(38,42),(78,78),(120,115),(152,152),
 (190,189),(238,238),(268,263),(302,302),(336,337),
 (355,355),(368,374),(389,390),(418,411),(437,437),(462,462),
 (478,485),(511,512),(525,525),(558,558),(632,632),(684,684),
 (716,706),(747,747),(774,780),(817,817),(848,854),(886,886),
 (928,928),(966,965),(998,1002),(1010,1011),(1020,1020),(1038,1038),(1062,1062),
 (1072,1075),(1097,1097),(1140,1140))
CUTS=(0,38,120,190,268,336,368,418,478,558,632,716,774,848,928,998,1072,1140)
OUTPUT=tuple(v//2 for v in CUTS)
SOURCE_CUTS=(0,42,115,189,263,337,374,411,485,558,632,706,780,854,928,1002,1075,1140)
def stage(f):
    if not PACING:return f
    i=min(bisect_right(CUTS,int(f+.5))-1,len(CUTS)-2)
    return clamp(motion(f,CUES)[0],SOURCE_CUTS[i]-.47,SOURCE_CUTS[i+1]-.54)
def scene(n):return min(16,max(0,bisect_right(CUTS if PACING else SOURCE_CUTS,n)-1))

# The signs are attached to a common rod. Its two ends flex at different times.
HERO=((410,57,83,9.,5.),(416,-21,-19,-2.4,-1.1),(422,12,3,.66,.3),
      (432,-3,0,-.21,0.),(438,0,0,0.,0.),(455,7,-9,.41,-.53),
      (463,-10,3,-.73,.21),(470,-8,16,-1.49,.97),(485,125,-142,5.,5.))
def rosette(f,side):
    return carry(f,HERO,(857,528),age=1.35 if side<0 else 3.36,gain=.86,weight=.13)
def cantilever(f):
    # Pivot at the upper sprocket. A short swing crosses the first
    # registration and returns from the far side. No periodic beat loop.
    a=carry(f,HERO,(1467,184),age=3.05,gain=.49)
    theta=recoil(f,((416,7.4),(445.2,-3.7),(460.5,2.4)),17.9,6.8,1.2)
    z=motion(f,((416,154.),(420,34.),(424,-21.),(430,3.),(438,0.),(449,-16.),(456,4.),(464,-3.),(472,0.),(485,168.)))[0]
    return a.over(attach(1467,185,1.6*theta,z,theta))
def paperrod(f,j):
    keys=((188,63.,-41.,-8.,-4.),(194,-19.,23.,3.,.47),(202,0.,0.,.14,0.),(209,10.,-21.,.88,-1.9),
          (217,-13.,12.,-2.52,2.3),(226,17.,54.,6.,4.1))
    return carry(f,keys,(1513,544),.72*j,1.,.17)
def paperseal(f,j):
    return attach(1490,559,0,recoil(f,((194,21.),(211,23.)),14.,4.5,j*.655+1.36),0.)
def strip_tail(f,shift=0.):
    keys=((189,-17.,11.,-9.8,0.),(196,8.,3.,1.81,0.),(203,0.,0.,.45,0.),
          (217,27.,-37.,-2.78,1.26),(229,0.,22.,4.32,0.),(239,-11.,-8.,-2.01,0.),
          (246,8.,9.,1.4,0.),(254,0.,0.,0.,0.))
    return carry(f,keys,(960,540),shift)
# A deforming parent for open tapes. root is the hub end. Values are
# sampled in shaft space, so the clamp and perforations have one trajectory.
def waveguide(f,phase,stamp,lo,delay,scale=1.,rise=0.,drive_angle=0.):
    if not FOLLOW:return None
    def read(t):return stamp(max(lo,t))
    origin=read(f)
    data=[]
    for age in (0.,.333333333333,.666666666667,1.):
        x,y,a,z=read(f-(rise+age*delay)*FOLLOW)
        data.append(((x-origin[0])/scale,(y-origin[1])/scale,math.radians(a-origin[2]+age*drive_angle),z-origin[3]))
    return data
