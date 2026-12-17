"""A change of gaze inside the travelling red corridor. The rail and its speed are untouched."""
import math,sys
import numpy as np
from pathlib import Path
from math import cos,sin,pi,atan,tanh,exp,radians,atan2,asin,degrees
from functools import lru_cache
# First sweep, then the stronger downbeat on the return, on the original 60 Hz edit grid.
# centre, broad arc length, time constant of fast arc, fast proportion, focal length at peak, direction
CUES=((250.61,167.4,1.991,.671,6.5,1),(340.50,168.0,1.94,.684,6.64,-1))
def at(h):
 if 222.<h<279.:return 0
 if 308.<h<373.:return 1
 return -1
def fade(x):
 t=max(0.,min(1.,x))
 return t*t*t*(10.+t*(-15.+6.*t))
def profile(h,id):
 return fade((h-222.)/7.5)*fade((279.-h)/11.) if not id else fade((h-308.)/8.5)*fade((373.-h)/12.)
def gauss(t,w):return exp(-.5*(t/w)**2)
def layer(t,width,frac):
 return frac*(.5+.5*tanh(t/width))+(1.-frac)*(.5+atan(t/5.35)/pi)
def hermite(x,pts):
 if x<=pts[0][0]:return pts[0][1]
 for a,b in zip(pts,pts[1:]):
  if x<=b[0]:
   w=b[0]-a[0];q=(x-a[0])/w
   return a[1]+(b[1]-a[1])*q*q*(3.-2.*q)+w*q*(1.-q)*(a[2]*(1.-q)-b[2]*q)
 return pts[-1][1]
def mix(a,b,v):return a+v*(b-a)
def build(h,kind,ori,lens):
 centre,total,width,portion,low,sign=CUES[kind]
 x=h-centre
 sweep=sign*total*layer(x,width,portion)
 # Large-scale leading movement and a delayed easing of the up vector let the
 # details go past the lens without interrupting the constant dolly.
 if kind==0:
  ygoal=hermite(h,((222.,-6.35,.49),(233.,3.13,.20),(244.,-4.37,-1.14),(256.,-12.75,-.21),(268.,-10.75,.157),(280.,-15.33,-.73)))-sweep
  pgoal=hermite(h,((222.,0.,.88),(236.,9.0,.12),(246.,8.1,-.28),(252.,4.3,-1.12),(258.,-2.76,-.87),(270.,-8.684,.0),(279.,-6.79,.38)))
  rgoal=hermite(h,((222.,3.0,-.35),(237.,-4.2,-.56),(246.,-9.3,0.),(252.,-.52,2.20),(261.,11.1,.39),(270.,12.04,-.06),(279.,8.04,-.65)))
  base_lens=10.61-.58*gauss(x+1.9,12.01)
 else:
  ygoal=hermite(h,((308.,171.18,.51),(316.,174.55,.15),(325.,175.15,.12),(332.,176.23,.245),(346.,180.91,.64),(356.,187.72,.37),(364.,189.31,.13),(373.,193.1,.49)))+sweep*(-1.)
  pgoal=hermite(h,((308.,4.40,-.15),(323.,-.8,-.22),(335.,-5.66,.0),(341.,-2.28,1.02),(348.,3.73,.46),(358.,5.33,.0),(373.,3.2,-.22)))
  rgoal=hermite(h,((308.,-.36,.08),(327.,4.6,.34),(337.,9.45,.0),(343.,1.64,-2.16),(351.,-8.2,-.18),(358.,-8.51,.093),(373.,-2.32,.4)))
  base_lens=10.61-.66*gauss(x+1.2,14.11)
 aim=degrees(atan2(ori[2,0],-ori[2,2]))
 if kind==0 and h>248.:aim-=360. if aim>0. else 0.
 if kind==1 and (aim< -55. or h>340.):aim+=360.
 oldpitch=degrees(asin(max(-1.,min(1.,float(ori[2,1])))))
 oldbank=degrees(atan2(ori[0,1],ori[1,1]))
 value=profile(h,kind)
 ya,pi0,ba=map(radians,(mix(aim,ygoal,value),mix(oldpitch,pgoal,value),mix(oldbank,rgoal,value)))
 forward=np.array((sin(ya)*cos(pi0),sin(pi0),-cos(ya)*cos(pi0)),np.float64)
 hor=np.array((cos(ya),0.,sin(ya)))
 up=np.cross(hor,forward)
 ori=np.vstack((hor*cos(ba)+up*sin(ba),up*cos(ba)-hor*sin(ba),forward))
 # The peripheral field opens as the wall passes, then returns to the central rail.
 target=mix(base_lens,low,gauss(x+.4,4.05 if x<-.4 else 3.30))
 return ori,mix(lens,target*16./324.,value)
def enable():
 d=sys.modules.get('dive')
 if d is None or Path(d.__file__).resolve().parents[1].name!='Glide':return False
 if hasattr(d,'native120'):return True
 d.native120=d.frame_at
 def exact(t):
  zone,v,view,lens=d.native120(t)
  h=t-5845.;kind=at(h)
  if kind>=0:view,lens=build(h,kind,view,lens)
  return zone,v,view,lens
 d.frame_at=exact
 return True
def optics(clock,duration,s):
 h=clock-5845.;kind=at(h)
 if kind<0:return duration
 centre,_,_,_,_,sign=CUES[kind]
 x=h-centre
 weight=profile(h,kind)
 across=gauss(x,2.71)
 lead=gauss(x+1.72,1.79)
 arrive=gauss(x-1.73,1.18)
 kick=lead*.73+arrive*.64
 # Swept highlights and concentrated focal streaks confined to the turn.
 z=weight*min(1.,across+.332*kick)
 chem,smear,burn=s['chem'],s['smear'],s['burn']
 cx=-.28*sign*tanh((x+.24)/.92)
 cy=-.061*sign
 s['smear']=(mix(smear[0],cx,z),mix(smear[1],cy,z),smear[2]+weight*(.163*kick+.031*across),smear[3])
 s['chem']=(chem[0],chem[1]+.047*z,chem[2]+1.13*z,chem[3])
 s['burn']=(*burn[:3],burn[3]+weight*(.055*arrive+.009*lead))
 return mix(duration,.394 if kind else .412,z)
