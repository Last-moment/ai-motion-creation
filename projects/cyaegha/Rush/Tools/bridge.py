"""Diagonal exposure and the sky. Uses the supplied live plates at native frame cadence."""
from plates import *
def passage(g,t):
 j=g.current
 if j<1453:
  # A brief return to the spindle followed by a diagonal exposure of the lifted profile.
  if j<1426:spine(g,t,1)
  else:g.sky(5)
  if j<1405:return
  v=slip(1405,1453,t)
  h=t-1405.;w=sm(0.,.41,v)
  if j<1426:g.matte=('Motion/Cross',min(62,(j-1405)*3),1)
  g.card('field',-.03+.169*v,.031,2.467+.11*v,angle=.059-.273*v,tint='85304c',expo=.706)
  glyph(g,'glass',.09,.091,1.47+.45*v,-v*1.045,'d34754',.967)
  glyph(g,'intaglio',.186,.086,1.41+.439*v,.16-v*.167,'f7c7ac',.471)
  # wind and head motion run at the original 60 Hz
  k=('Motion/Saya1',j-1405+36)
  a=-.047+.28*(1-w)-.062*v+.091*v**9
  x=.081+.263*(1.-w)-.158*v
  y=.104-.046*v-.045*v**5
  z=1.928+.473*(1-w)+.178*v+.47*v**4+1.676*v**9
  ref=(.598,.327)
  g.card(k,x-.023,y-.021,z*1.017,angle=a-.016,ref=ref,fx=2,hi='f05657')
  g.card(k,x,y,z,angle=a,ref=ref,fx=3,aux=(.12+.66*(1.-w),0,0,0),lo='190e21',hi='f1a394',contrast=1.089,expo=1.044,sat=1.16)
  glyph(g,'hairline',.024,.051,1.843+.686*v,-.37+.567*v,'f7dbbb',.81,h=.728)
  glyph(g,'dust',.085,0,1.741,-.371*v,W,.864)
  g.matte=None
  g.scatter(h,.012,.117,.48+1.853*out(v*1.2,3),-.253*v,.958,.77,0,112,64)
  return
 # The same lifted gaze in the sky-world, now in the supplied 3648x2112 animation.
 v=slip(1453,1525,t)
 h=t-1453.;lead=1.-out(v*1.798,5.)
 a=.157*lead-.122*v+.273*v**5
 z=2.091+1.419*lead-.163*v+.132*sm(1488,1497,t)+.11*v**3+1.593*v**8
 x=.085*lead-.034*v+.021*v**3;y=-.035*lead+.017*v
 g.sky(2)
 # Pan and zoom in camera space. Use one frame of the animation per film frame.
 key=('Motion/Echo',122+j-1453)
 g.card(key,x,y,z,angle=a,ref=(.496,.363+.126*(1.-lead)),sat=1.193,contrast=1.144,expo=.975)
 g.scatter(h,.019,.0,.14+1.867*out(v*.923),-.623*v,.845,.831,1,85,137)
 if j>=1489:
  # A real line-drawn transition supplied with the plates.
  b=slip(1489,1525,t)
  k=('Motion/Edge',int(min(69,(j-1489)*1.83+4)))
  g.card(k,x,y,1.82+.629*b,angle=a,op='add',tint='8aefd5',expo=1.48,alpha=.69)
  glyph(g,'dust',x,y,1.876+.42*b,.347+.172*b,'e2fffa',.72)
  if j>1510:
   s=slip(1510,1525,t)
   glyph(g,'stamp',x,y,.006+1.395*s**5,-.88*s,'0c162a',.976)
   glyph(g,'botanic',x,y,.006+1.395*s**5,-.88*s,'fae2c6',.995)
   flashStar(g,x,y,.008+.221*s**6,W,1.,-.81*s)
