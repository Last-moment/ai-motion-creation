"""Retimed virtual cameras only. Scene/asset time stays on the 60 Hz master clock."""
from vellum import *
import math, numpy as np
import aviary as av, harvest as garden, horizon as ruin, vespers as park, codex4 as drum
import sundive, zenith, v3bloom
from functools import lru_cache
from pathlib import Path
import json
root=Path(__file__).resolve().parent
def S(x):
 x=min(1.,max(0.,x));return x*x*(3.-2.*x)
@lru_cache(None)
def timing(n):
 p=root/(n+'.json')
 if not p.exists():return None
 track=json.loads(p.read_text('utf-8'))
 return np.array(track[0]),np.array(track[1])
def clock(n,h):
 data=timing(n)
 if data is None:return h
 t,path=data
 if h<=t[0] or h>=t[-1]:return h
 return float(np.interp(h,t,path))
def basis(a,b,f):
 if f<.00001:return a
 if f>.99999:return b
 v=a*(1.-f)+b*f
 z=unit(v[2]);x=unit(np.cross(v[1],z))
 return np.stack((x,unit(np.cross(z,x)),z))
def roseview(h):
 k=clock('rose',h)
 e,V,lens,fp,pupil=v3bloom.trajectory(k)
 lens*=1.+.395*sm(97.,172.,k)*sm(266.,221.,k)
 # Keep the original gaze and lens framing where the silk passes the lens.
 if h<19.:
  q=sm(.0,19.,h)
  e0,b0,r0,f0,d0,p0=av.track(h)
  b=av.pathView(e0,b0,h,r0)
  # Preserve the roll of the first shot at the cut.
  if h<6.:
   tau=sm(.0,6.,h)
   V=basis(b,V,tau)
  lens=mix(f0,lens,q);fp=mix(d0,fp,q);pupil=mix(p0,pupil,q)
 # Let the last row of wirework clear the frame before the cut to the cloud.
 if h>259.:
  A=av.head(h);local=A.T@e
  z=curve(h,(259.,-9.535,.434),(266.,-6.433,.475),(271.,-3.604,.713),
              (276.,.903,1.096),(282.,8.709,1.454),(288.,17.641,1.616))
  d=sm(259.,274.,h)
  off=1.-sm(259.,281.,h)*.682
  e=A@arr([local[0]*off,local[1]*off,mix(local[2],z,d)])
  # Ease the line of sight level through the throat, without a focus reversal.
  tangent=unit(A@arr([-.02,.011,1.]))
  xu=unit(np.cross(V[1],tangent))
  direct=np.stack([xu,np.cross(tangent,xu),tangent])
  V=basis(V,direct,sm(262.,273.,h)*.57)
  pupil*=1.-.431*sm(269.,278.,h)*sm(288.,281.,h)
 # Same vanishing point as the existing cloud plate past the flower.
 if h>270.:
  yaw=unit(arr((.06564729,-.17550631,.98228711)))
  e0,t0,r0,f0,d0,p0=av.track(288.)
  V0=av.pathView(e0,t0,288.,r0)
  # Point the exit ray at the cloud without losing the bank.
  end=v3bloom.trajectory(288.)[1]
  ang=math.atan2(float(np.dot(end[1],V0[0])),float(np.dot(end[0],V0[0])))
  r=math.atan2(float((V0@end.T)[1,0]),float((V0@end.T)[0,0]))
  V=rz(r*sm(270.,288.,h))@V
  V=basis(V,V0,sm(279.5,288.,h)*.998)
  lens=mix(lens,f0,sm(270.,288.,h))
 return e,V,lens,fp,pupil

def projector(h):
 # Hold a steady pace relative to the actual rotating paint on the drum.
 u=clock('etch',h)
 spin=curve(h,(0.,.0,.00056),(10.,.012,.0011),(23.,.092,.012),(34.,.413,.056),(48.,1.441,.054),
    (66.,2.172,.042),(72.,2.661,.111),(88.,4.081,.051),(108.,5.103,.048),(133.,6.061,.056),(161.,8.,.083))
 a=min(51.,u)
 unspool=.0124*(exp(.0368*a)-1.)/.0368+max(0.,u-51.)*.081
 angle=spin-unspool
 # Camera stays outside the upper lip until the fold has cleared it.
 angle+=curve(u,(0.,0.,0.),(45.,0.,0.),(69.,-.29,-.028),(92.,-1.07,-.03),(121.,-1.041,.016),(144.,-1.42,-.025))
 arc=ry(-angle)
 radius=curve(u,(0.,4.743,.051),(16.,5.679,.061),(42.,6.855,.038),(64.,7.37,-.005),(82.,6.356,-.133),
     (103.,3.021,-.168),(123.,.47,-.061),(138.,.028,-.002),(144.,.015,-.002))
 pitch=curve(u,(0.,.0,.0),(21.,-.142,-.009),(43.,-.351,.01),(71.,.206,.012),(105.,.097,-.011),(144.,0.,0.))
 yy=curve(u,(0.,.0,-.022),(24.,-.473,-.009),(42.,-.344,.019),(62.,1.463,.139),(78.,4.159,.16),
    (94.,5.89,.042),(109.,5.249,-.106),(121.,3.686,-.19),(133.,1.334,-.144),(144.,.397,-.067))
 roll=curve(u,(0.,.0,.036),(21.,.775,.024),(44.,1.191,.019),(64.,1.968,.052),(98.,4.031,.072),
   (121.,5.221,.036),(144.,6.481,.076))
 start=arr((0.,yy,-radius))
 look=arr((pitch,.08*math.sin(.074*u)+.2*sm(95.,144.,u),-4.002*(1.-sm(27.,104.,u))))
 z=unit(look-start)
 x=unit(np.cross(np.cross(z,arr((1.,.0,.0))),z))
 y=unit(np.cross(z,x))
 V=rz(roll)@np.stack((x,y,z))@arc.T
 f=curve(u,(0.,.641,.0),(15.,.663,.0),(45.,.621,-.002),(76.,.742,.003),(99.,.679,-.005),(121.,.621,.003),(144.,.881,.016))
 return arc@start,V,f,np.linalg.norm(look-start)
def manor(h):
 return sundive.pose(clock('house',h))
originalPark=park.target
def promenade(h):
 if h>=144.:return originalPark(h)
 s=clock('terrace',h)
 # A continuous shoulder-height orbit. Return exactly to the untouched portrait.
 x=curve(s,(-6.,1.46,-.04),(18.,.62,-.027),(45.,-.247,-.028),(61.,-.49,.001),(95.,.067,.022),
         (114.,.456,.015),(129.,.512,-.01),(144.,.252,-.009))
 y=curve(s,(-6.,.03,.003),(27.,.199,.006),(53.,.241,.001),(89.,.311,.002),(115.,.269,-.005),(144.,.145,-.004))
 z=curve(s,(-6.,.504,.005),(26.,.693,.009),(57.,.872,.005),(78.,1.112,.016),(98.,1.535,.026),
         (117.,2.027,.022),(130.,2.376,.034),(144.,3.106,.076))
 r=curve(s,(-7.,-.982,.01),(18.,-.746,.017),(53.,-.077,.022),(86.,.551,.003),(117.,.207,-.019),(144.,-.196,-.008))
 yaw=curve(s,(0.,-6.19,.036),(44.,-4.79,.036),(89.,-2.547,.072),(113.,-1.03,.059),(129.,-.132,.041),(144.,.279,.002))
 th=curve(s,(.0,.121,.0),(34.,.063,-.005),(66.,-.117,-.002),(91.,-.079,.007),(118.,.044,.0),(144.,-.036,.002))
 f=.643+.061*sin((s+9.)*.039)+.131*sm(72.,149.,s)
 t=S((h-126.)/18.)
 if t>0:
  xo,yo,zo,ro,fo,Vo,Eo,do=originalPark(h)
  x,y,z,r,f=mx((x,y,z,r,f),(xo,yo,zo,ro,fo),t)
  V=basis(rz(r)@rx(th)@ry(-yaw),Vo,t)
 else:V=rz(r)@rx(th)@ry(-yaw)
 depth=park.BODY*f/z;E=park.EYE-V.T@arr((x*depth/f,y*depth/f,depth))
 if E[1]<2.12 and h<52:
  E[1]+=.176*math.log1p(math.exp((.745-E[1])/.176))
  v=V@(park.EYE-E);x,y=v[0]*f/v[2],v[1]*f/v[2];depth=v[2];z=park.BODY*f/depth
 return x,y,z,r,f,V,E,depth
originalRuin=ruin.pose
def fly(h):return originalRuin(clock('white',h))
def install():
 av.camera_rose=roseview
 drum.panorama=projector
 garden.pose=manor
 park.target=promenade
 ruin.pose=fly
