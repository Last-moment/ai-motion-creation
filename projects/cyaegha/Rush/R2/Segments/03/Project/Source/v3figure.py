"""Velo • 01:37:25 to 01:42:13. Constant-velocity tracking through the rose lattice."""
from v3petal import *
def roll(h):
 return .253*sin(.073*h-1.483)-.047*h/144.
def smoothRamp(l,r,f):
 if f<l:return .0
 if f>r:return f-.5*(l+r)
 return .5*(f-l)**2/(r-l)
def crest(g,t):
 j=g.current;h=t-5845.;u=(h+.4)/144.
 # The face describes an arc. The gaze is carried in front of the camera, with no beat zoom.
 enter=.055*hit(t,5845,5.72)
 x=.053+.242*sin(.0581*h-.441)+.124*sin(.107*h+.623)-.181*sm(110.,144.,h)
 y=.14+.132*sin(.081*h-.163)-.09*cos(.0491*h)-.089*sm(109.,144.,h)
 # Let her cross the camera from the front to the opposite side of the rosette.
 ang=.491*sin(.081*h-.961)-.0931*smoothRamp(101.,118.,h)+.05*sin(.032*h)
 z=2.093+.643*cos(.06433*h+.211)+.168*sin(.108*h-.93)
 trans=sm(42.,69.,h)*sm(112.,95.,h)
 z*=1.-.489*trans
 x+=.179*trans*sin(.113*h-.142)
 y+=trans*(.086*cos(.113*h-.142)-.061)
 if h>100.:
  w=sm(100.,119.,h)
  x=mix(x,curve(h,(100.,-.19,.017),(120.,.263,.017),(136.,.279,-.006),(144.,.195,-.012)),w)
  y=mix(y,curve(h,(100.,.174,-.008),(120.,.138,.004),(136.,.219,.009),(144.,.275,.01)),w)
  ang=mix(ang,.0961*(105.26-h),w)
 if h>107.:z+=1.117*(exp(.05*(h-107.))-1.)
 # Offset the vanishing point from the portrait. A new folded wing arrives every 5.9 frames.
 at=(-.079+.256*sin(.078*h+.969),.169*cos(.093*h+.189))
 g.sky(5,at)
 g.card('field',-.085+.12*sin(.028*h),-.122,3.243,angle=.519+.0143*h,
        fx=1,lo='08081b',hi='235371',pat=(.431,.317,221.,.333),expo=.573)
 glyph(g,'intaglio',*at,1.943,h*.0295,'507daa',.409)
 glyph(g,'fan',*at,1.595,-.093*h-.481,'99e5e4',.254)
 focus(g,*at,1.552,'114167',.69)
 hallway(g,t,at)
 motes(g,t,5845,.752)
 # The actual cloth is airborne. Its folds move in opposition to the spiral of the trellis.
 pr.threads(g,t,at,.851+u*.29,roll(h)-.0912*h,0,.137+.447*u,.0,.827,.62,.317-.1061*h,.876)
 key=('Motion/Saya4',340+j-5845)
 loc=(.347,.2)
 g.card(key,x-.037,y-.052,z*1.011,angle=ang,ref=loc,fx=2,hi='050819',alpha=.814)
 g.card(key,x+.007,y-.006,z*1.004,angle=ang,ref=loc,fx=2,hi='ee4955',alpha=.704)
 g.card(key,x-.006,y-.003,z,angle=ang,ref=loc,fx=2,hi='57cacc')
 pr.carmine(g,key,x,y,z,ang,loc,.982+enter,.099,.913*sin(.047*h-1.183))
 g.scatter(h,at[0],at[1],.44+1.741*u,.053+.019*u,.763,.597,0,149,543)
 pr.threads(g,t,(.013*sin(.029*h),.043),.923,-.074*h-.891,2,.187,.44+.207*cos(.0771*h),.874,.618,.437-.1041*h,.741,.031)
 air(g,h,0)
 motes(g,t,5845,.69,1.)
def air(g,h,k=0):
 # Swept petals are confined to two moving margins.
 for i in range(-1,34):
  u=(h-5.714*i+8.3)/34.
  if not (.0<u<1.):continue
  s=-1. if i%2 else 1.
  p=i*2.618+k
  xi=s*(.383+u*.439+.131*sin(6.271*u+p))
  yi=s*(.716-1.516*u+.124*cos(u*6.174+p))
  z=(.029+.018*(i%5))*(.391+1.681*u**2)
  a=(1.981*u+i,.653*sin(4.144*u+p),.619*i+3.943*u)
  tepal(g,(xi,yi),z,a,5.13*u,i+3.146,.918 if i%3 else .214,.997,.06,sm(.0,.19,u)*sm(1.,.839,u)*sm(144.,123.,h),.23,.187,2.416,2)
def mantle(g,t):
 j=g.current;h=t-5989.;u=(h+.4)/144.
 if j>=6080:
  import v3bloom as flight
  flight.paint(g,t)
 a=.091*(34.1-h+smoothRamp(27.,41.,h))+.22*sin(h*.081-.331)
 # The offset and angle both keep changing when the portrait swings past her full silhouette.
 x=.019-.227*sin(h*.039+.41)-.161*sin(h*.083-.271)
 y=.116+.137*sin(h*.089-.231)+.047*u
 z=6.072*exp(-.0268*h)+.083+.00131*h
 if h>91.:
  z+=((h-91.)/53.)*3.179
 if h>98.:x-=3.836*((h-98.)/46.)**1.312
 if h>123.:y-=(h-123.)*.0411
 at=(.176*cos(h*.092+.92),-.136*sin(.113*h+.116))
 fade=sm(6096.,6129.,t)
 fade2=sm(6076.,6109.,t)
 warm=sm(6097.,6080.,t)
 if j<6097:
  g.solid('dfcbc3',w=ratio,h=1.,alpha=warm)
  g.card('field',.026,-.073,3.412,angle=.212+.0171*h,fx=1,lo='ac8292',hi='fff6e4',pat=(.27,.29,197.,.38),alpha=.952*warm)
  g.card('Local/folioPlate',*at,.963,angle=.022*h,fx=2,hi='931633',alpha=.92*warm)
  glyph(g,'intaglio',*at,1.763,.042*h,'653444',.417*warm)
  glyph(g,'fan',*at,1.244,-.057*h,'fffce9',.67*warm)
  focus(g,x,y,1.176,'ffeedc',.372*warm)
  hallway(g,t,at,1.-fade2,sm(6067.,6097.,t)*4.56)
 if j>=6080:
  glyph(g,'fan',*at,1.834,-.069*h,'6ffdea',.382*(1.-fade)*(1.-warm))
  glyph(g,'intaglio',*at,1.962,.047*h,'cb9f73',.557*(1.-fade)*(1.-warm))
 move=arr(at)+arr([-1.161*fade-2.917*sm(6105.,6129.,t),-.157*fade])
 if j<6130:
  depth=.743+.29*abs(sin(h*.021+.93))+1.167*fade
  pr.threads(g,t,move,depth,a-.1087*h,0,.928,.0,.928,1.,.218-.1512*h,.926)
  for i in range(11):
   angle=i*2.39996-.1066*h
   rad=(.59+.247*sin(i*5.317))*depth
   X,Y=shift(angle,(rad,0.))
   w=(.066+.116*(.5+.5*cos(i*4.68)))*depth
   blossomInk(g,X+move[0],Y+move[1],w,angle-.563*u,'c71e39' if i%2 else 'ffd1c1','170e26',.982*(1.-fade))
  motes(g,t,5989,.779*(1.-fade))
 key=('Motion/Saya2',25+j-5989)
 loc=(.42,.157)
 g.card(key,x-.039,y-.043,z*1.011,angle=a,ref=loc,fx=2,hi='110b21',alpha=.701)
 g.card(key,x+.009,y-.005,z*1.004,angle=a,ref=loc,fx=2,hi='db254d',alpha=.887)
 g.card(key,x-.005,y-.003,z,angle=a,ref=loc,fx=2,hi='8ceade')
 if 6079<=j<6089:
  g.card(key,x,y,z,angle=a,ref=loc,fx=1,lo='0c192a',hi='8af7e0',pat=(.461,.334,168.,.611))
 else:
  pr.carmine(g,key,x,y,z,a,loc,.969+.084*sin(u*pi),.518-.411*fade2,.79*cos(.058*h+.357))
 g.scatter(h,.018,.036,.74+u*.75,.153-u,.852,.876*(1.-fade),0,131,239)
 if j>=6079:g.scatter(h-90.,x,y,.041+2.691*out((h-90.)/70.,3.175),.117+1.452*fade2,.939,.926*(1.-fade),1,166,111)
 if j<6122:
  pr.threads(g,t,(-.119-.53*fade,.013),.994+.196*fade+2.13*sm(6105.,6122.,t),-.1296*h+.893,2,.617,.21+.153*cos(.0821*h),.849,.878,.017+.1151*h,.89,.183)
 air(g,h,1)
 motes(g,t,5989,.653*(1.-fade),1.)
def paint(g,t):
 if g.current<5989:crest(g,t)
 else:mantle(g,t)
