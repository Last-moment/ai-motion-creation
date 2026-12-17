"""Velo • Great hovering rose. The camera covers a fixed arc distance
per frame in the local coordinate system of the rose. The distance table
is also used to transport a camera basis without Euler reorientation.
"""
from vellum import *
import aviary as av
from functools import lru_cache
from math import sin,cos,pi
def pose(s):
 # angle around the scaffold, radius, and height above the filigree.
 a=curve(s,(-69.,-9.471,.092),(-36.,-5.937,.083),(0.,-2.986,.082),
      (38.,-.209,.071),(78.,2.073,.051),(114.,3.897,.052),(144.,5.919,.071),
      (169.,7.251,.047),(204.,8.619,.032),(229.,9.543,.048),(266.,11.46,.036),(292.,12.1,.0))
 r=curve(s,(-69.,6.81,.028),(-36.,6.417,-.004),(0.,5.739,.101),(19.,7.572,.051),(46.,9.378,.062),
      (84.,11.74,.021),(119.,10.61,-.088),(150.,8.175,.047),(184.,12.96,.159),
      (209.,15.467,-.025),(233.,12.991,-.157),(266.,3.996,-.289),(280.,.113,-.061),(292.,.357,.067))
 z=curve(s,(-69.,14.92,-.272),(-36.,9.762,-.108),(0.,5.961,-.151),(17.,4.351,-.062),(52.,.569,-.114),
      (91.,-2.147,-.076),(119.,-4.594,-.132),(144.,-9.27,-.22),(176.,-16.159,-.182),
      (200.,-20.072,-.141),(222.,-21.616,.071),(244.,-18.24,.244),(264.,-8.67,.549),
      (279.,-.169,.616),(291.,7.612,.699))
 return av.location(r,a,z),a
def aim(s,a,eye):
 lead=curve(s,(-69.,.837,-.001),(-18.,.621,.003),(0.,.763,-.009),(19.,.541,-.003),
         (56.,.729,.001),(84.,.583,-.006),(132.,.451,-.003),(181.,.756,.004),
         (218.,.923,-.001),(245.,.811,-.003),(268.,.627,-.021),(292.,0.,0.))
 r=curve(s,(-69.,9.741,-.09),(-30.,7.682,.014),(0.,7.894,-.017),(19.,6.511,-.006),
         (40.,8.312,.019),(64.,8.097,-.026),(96.,6.143,-.073),(129.,3.472,-.068),
         (148.,1.352,-.019),(172.,1.219,.024),(207.,2.196,-.017),(234.,.959,-.043),
         (264.,-.018,-.011),(278.,.0,.0),(292.,.261,.023))
 z=curve(s,(-69.,6.653,-.116),(-29.,4.178,-.037),(0.,3.327,-.04),(40.,1.85,-.087),
         (76.,-.421,-.063),(114.,-1.466,.031),(154.,-.384,.026),(198.,.379,.003),
         (247.,.123,.026),(266.,.658,.12),(278.,4.427,.691),(292.,14.41,.74))
 axis=unit(av.location(r,a+lead,z)-eye)
 axis=unit(mix(axis,arr((.0,.0,1.)),sm(267.,281.,s)))
 return axis
@lru_cache(1)
def distance_table():
 sample=np.linspace(-69.,292.,4758)
 points=arr([pose(s)[0] for s in sample])
 arc=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=-1))]
 anchor=np.interp(.0,sample,arc)
 vel=(np.interp(288.,sample,arc)-anchor)/288.
 return sample,(arc-anchor)/vel,vel
def route(h):
 t,d,_=distance_table()
 s=np.interp(h,d,t)
 eye,a=pose(s)
 axis=aim(s,a,eye)
 return eye,axis,s
@lru_cache(1)
def transport():
 frames=[]
 for h in range(-55,292):
  eye,z,_=route(h)
  b=av.march(frames[-1],z) if h>-55 else camera(eye,eye+z)
  frames.append(b)
 # Fit the delivered F6133 composition to the reference rose, then transport both ways.
 e,p,roll0,_,_,_=av.track(0.)
 ref=av.pathView(e,p,.0,roll0)@av.head(.0)
 m=frames[55]
 roll=np.arctan2(np.dot(m[0],ref[1]),np.dot(m[0],ref[0]))
 return np.asarray(frames),roll
def trajectory(h):
 if h>288.:
  eye,view,fl,fp,ap=trajectory(288.)
  return eye+view[2]*.601*(h-288.),rz(.107*(h-288.))@view,fl,fp,ap
 frame,origin=transport()
 e,z,s=route(h)
 v=h+55.
 i=int(math.floor(v));b=mix(frame[i],frame[i+1],v-i)
 # Continuous bank, including the instant the side profile becomes a flower.
 pre=max(.0,h-31.)
 excess=pre**2/137. if pre<68.5 else pre-34.25
 tilt=origin+.0281*h+.0789*excess
 lens=.611+.068*sin(.031*h-.49)+.129*sm(107.,211.,h)-.147*sm(224.,272.,h)
 view=rz(tilt)@av.march(b,z)
 fp=4.711+14.056*sm(99.,188.,h)-14.14*sm(236.,275.,h)+4.15*sm(277.,290.,h)
 pupil=.022+.028*sm(112.,172.,h)-.04*sm(249.,276.,h)
 A=av.head(h)
 return A@e,view@A.T,lens,fp,pupil
def arcades(h,parts,beat):
 # A second gallery of suspended silk and finials. Completely attached to the flower frame,
 # so the camera actually passes behind the foreground detail as the corolla opens.
 if h>283.:return
 A=av.head(h)
 def put(k,x,light,a=.0,dye=.0):
  x[3,:3]=(light,a,dye)
  parts.setdefault(k,[]).append(x)
 for layer,N,r,z in [(0,15,13.87,-12.34),(1,19,13.92,-5.923)]:
  span=TAU/N
  for i in range(N):
   a=span*i+.371*layer
   G=A@rz(a-pi*.5)
   R=G@rx(.391+.376*cos(i*1.317))
   b=beat*.287+.299+.281*cos(i*.798+h*.064)
   edge=1.+.127*cos(i*4.387)
   pos=A@av.location(r,a,z+.471*cos(3.*a))
   if layer==0:
    put('truss',trs(pos,.871*edge,R),b,.291,i/N)
    M=G@rz(.379*sin(i*1.118))@rx(.571-.321*cos(i*2.36))
    put('leaf',trs(pos,.871,M),.441*b,.371)
    if i%3!=1:put('leaf',trs(pos,.783,G@rz(2.172)@rx(-1.04)),b,.241)
    Q=A@rz(a+span*.5-pi*.5)
    mid=A@av.location(r*1.041,a+span*.5,z+.471*cos(3.*a+.5*span))
    put('archlet',trs(mid,(r*math.sin(span*.5)/2.668,.991,.837),Q@rx(.382)),b*.323,.394)
   else:
    put('arch',trs(pos,(.698,.927,.573),G@ry(1.384)@rx(.714)),b,.265)
    if i%3:
     v=G@rz(1.216)@rx(1.324)
     put('leaf',trs(pos,1.06,v),b,.371)
def group(h,pose,beat):
 av.group(h,pose,beat)
 arcades(h,pose,beat)
def scene(g,t,h):
 if not hasattr(g,'_v3bloom'):g._v3bloom=av.Arbor(g)
 rig=g._v3bloom
 c=g.c
 e,view,lens,fp,pupil=trajectory(h)
 iris=arr(g.pupil)*pupil
 eye=e+view[:2].T@iris
 delta=arr(g.jitter)+iris*lens/fp
 beat=g.a
 daylight=sm(9.,87.,h)*.267+.417*sm(102.,202.,h)+.316*sm(233.,279.,h)
 stage=(daylight,sm(169.,222.,h),sm(270.,285.,h),sm(175.,243.,h))
 pose={}
 group(h,pose,beat)
 for tag,lst in pose.items():
  rig.parts[tag][2].write(np.asarray(lst,dtype='f4').transpose(0,2,1).tobytes())
 if rig.last!=g.current:
  uniforms(rig.light,lightBase=matrix(av.LIGHT))
  rig.map.use();rig.map.clear(depth=1.);c.enable_only(gl.DEPTH_TEST)
  for tag,lst in pose.items():
   if tag!='seed':rig.parts[tag][1].render(instances=len(lst))
  rig.last=g.current
 settings=dict(view=matrix(view),eye=tuple(eye),sun=tuple(av.SUN),stage=stage,beat=beat,now=h,
               lens=(lens,*delta,0.),lightBase=matrix(av.LIGHT),shadow=0)
 g.main.use();c.enable_only(0)
 uniforms(rig.sky,**settings)
 rig.frame.render(vertices=3)
 c.enable_only(gl.DEPTH_TEST);rig.depth.use(0)
 uniforms(rig.irons,**settings)
 for tag,lst in pose.items():rig.parts[tag][0].render(instances=len(lst))
def paint(g,t):
 h=t-6133.
 scene(g,t,h)
 if g.current>=6413:
  import v3vault
  v3vault.portal(g,t)
