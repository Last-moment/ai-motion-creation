"""Worlds, camera rails and independent foreground motion."""
from frame import *
import functools
def point(z):
 return arr((2.32*sin(.131*z+.43)+.93*sin(.063*z),1.43*cos(.174*z)-.78*sin(.061*z),z))
def center_cam(view,e,tar,f,roll):
 v=camera(e,tar,roll)@(view-e)
 return v[:2]/v[2]*f
R=random.Random(342)
# relative to a track of 20 m, no cuts are driven by random noise.
petals=[(R.random()*TAU,R.uniform(.57,3.02),R.uniform(0,24),R.uniform(.019,.093),R.choice(['Quince_tepal','White_petal','Sapphire_petal']),R.random()*TAU) for k in range(246)]
def storm(g,t,origin,count=133,rate=.064,size=1.,radius=1.,sw=0):
 k=t*.025
 for j,(a,r,z,s,key,b) in enumerate(petals[:count]):
  Z=z+int((origin[2]-z+t*rate+23.76)/24)*24-t*rate
  d=Z-origin[2];R=(r+.28*cos(a+t*.033+b))*radius
  if d<.12:continue
  if d<2.2 and R<.76:R+=.71
  ang=a+t*(.011+.012*sin(b))+.47*cos(.18*Z)+.41*sw
  p=arr([origin[0]+R*cos(ang),origin[1]+R*sin(ang),Z])
  m=rz(ang*1.9+b+t*.042)@rx(.59*k+b*4.)@ry(b+k*1.42)
  g.obj(key,trs(p,s*size*sm(.07,.59,d),m))
def spine(g,t,var=0):
 # a smooth track, with a few bars that move much faster than the others
 if var==0:
  z=curve(t,(0,-12,.076),(51,-6.4,.092),(78,-2.01,.39),(91,4.75,.333),(142,15.59,.206),(160,23.02,.289),(215,35.45,.24),(231,43.55,.452),(277,59.,.269),(301,70.,.514),(338,84.,.42),(359,94.,.63),(374,110.,1.75))
  roll=curve(t,(0,-.78,-.004),(75,-1.34,-.016),(100,-.64,.019),(178,.55,.013),(226,1.21,.02),(262,1.72,.008),(299,1.38,-.028),(335,.31,-.026),(374,-1.41,-.083))
  f=curve(t,(0,1.43,-.002),(62,1.21,-.0031),(85,.587,-.015),(106,.681,.003),(146,.754,.003),(160,.636,.005),(216,.746,.0),(230,.566,.003),(264,.685,.002),(294,.639,-.003),(303,.49,.001),(342,.641,.001),(374,.375,-.01))
  off=.26+.19*sin(t*.052)+.15*sm(281,339,t)
  near=sm(69,4,t);x=off*cos(t*.031)+.45*near;y=off*sin(t*.031)-.63*near
  delta=arr((x,y,0.))
 elif var==1:
  x=(t-1381)/72
  z=41.+x*19.+8.1*out(x,7)+8.4*max(0.,x)**5
  roll=-.88+1.84*x+.58*out(x,5)
  f=.49+.22*out(x,6)-.23*max(0.,x)**5
  delta=arr([.39*sin(t*.06),-.26*cos(t*.033),0.])
 else:
  u=t*.018
  z=17+t*.16;f=.707;roll=-.94+.24*u;delta=arr([.22,.16,0.])
 E=point(z)+delta
 look=point(z+4.23)+delta*.19
 anchor=point(z+15.5)
 typ=0 if var!=1 else 1
 g.sky(typ,tuple(center_cam(anchor,E,look,f,roll)))
 # Motion is shared within the module. Fine threads repeat on a longer period.
 for i in range(math.floor(z/10.8),math.floor(z/10.8)+4):
  g.obj('loom',trs((0,0,i*10.8),1,i*TAU/11-.44+t*.0015))
 for i in range(math.floor((z-4.7)/5.4),math.floor((z-4.7)/5.4)+6):
  a=(i*1.445)+t*.006*(1 if i%3 else -.67)
  k=i%6;Z=5.4*i
  if k in (1,5,3,0):
   g.obj('sepals' if k in (1,3) else 'blades',trs((0.,0.,Z),1.18+.12*cos(i*7),a))
  if k in (4,2,0):
   g.obj('axis',trs((0.,0.,Z+1.15),1.29+.1*cos(i),-.94*a))
  if k in (1,2,4,5):
   g.obj('quills',trs((0.,0.,Z+.52),1.01+.21*sin(i),a*.72))
  if i in (1,5,10,14,17):
   for side in (-1.,1.):
    r=rz(a+side*1.57)
    g.obj('Quince_1' if side==1. else 'Quince_4',trs(arr((0.,0.,Z+1.9))+r@arr((0.,-2.22,.0)),.986,r))
  if k in (1,5):g.obj('quills',trs((0.,0.,Z-.58),1.16,a+3.03))
 for j,(a,r,Z,s,key,b) in enumerate(petals[:164]):
  Z=Z+int((z-Z+23.976)/24)*24
  d=Z-z
  if d<.1:continue
  ang=a+t*.013+.04*Z
  p=arr([r*cos(ang),r*sin(ang),Z])
  g.obj(key,trs(p,s*sm(.13,.46,d),rz(ang*2.+b)@ry(b*2.+.027*t)@rx(.032*t)))
 g.draw(typ,E,look,roll,f,sun=anchor,focus=5.7,stop=.0067,bend=1.)
def vault(g,t,shot=0):
 # Open sky seen through a causeway of everted cloisters.
 u=sat((t-589)/72) if not shot else sat((t-1453)/72.)
 if not shot:
  z=-7.1+17.6*u+10.*out(u,6.7)+10.2*u**5
  E=arr((.91*sin(.128*z+.21),-.026+.75*cos(.177*z+1.33),z))
  look=arr((.54*sin(.19*z+1.69),.46*cos(.138*z-.5),z+6.35))
  roll=-.602+.64*out(u,5.3)+.67*u+1.12*u**5
  f=.467+.274*out(u,5.8)-.23*u**6
 else:
  z=-6.+19.*u+9.1*out(u,6.)+9.4*u**6
  E=arr([.82*sin(z*.15),.94*cos(.15*z)+.44,z])
  look=arr([1.78*sin(z*.094),1.38*cos(.17*z),z+7.])
  roll=1.5-1.88*out(u,3.4)-1.78*u;f=.49+.261*sm(0,.6,u)-.22*u**5
 v=unit(look-E);van=center_cam(E+arr((0.,0.,30.)),E,look,f,roll)
 g.sky(2,tuple(van))
 # Slated ivory sky and distant spire from the same moving plate.
 g.card(('Ivory',157),van[0],van[1],w=2.2,angle=roll,fx=3,aux=(.54,0,0,0),alpha=.58,lo='424757',hi='fdf4e4',pat=(.57,.36,220.,.0))
 for i in range(-3,14):
  Z=4.78*i
  if Z<z-7 or Z>z+41:continue
  ang=.61*sin(.082*Z)+.036*Z
  if shot:ang=-ang+.228
  rz0=rz(ang)
  def drop(key,pos,sz,turn=0):
   W=rz0@(arr(pos))+arr((.36*sin(.15*Z),0.,Z))
   g.obj(key,trs(W,sz,rz0@(turn if np.ndim(turn)==2 else rz(turn))))
  if i%2==0:
   drop('court',(0,-2.26,0),1.984)
   drop('court',(0,2.26,0),1.984,pi)
   for side in (-1,1):
    drop('Balcony',(side*3.81,-1.8,0),1.36)
    drop('Balcony',(side*3.81,1.8,0),1.36,pi)
    drop('Candle',(side*4.14,-.73,.0),1.23)
    drop('Loggia',(side*6.74,-1.9,4.67),1.41,ry(pi*side/2.))
    drop('Fasciculate_pier',(side*9.16,-8.92,0),1.9)
   if i%4==0:drop('Lustre',(0.,4.63,0),1.15)
  if i%2!=0:
   side=1 if i%4==1 else -1
   drop('flight',(side*7.68,-5.,2.),1.12,ry(-1.91 if side==1 else 1.12))
   drop('flight',(-side*8.52,5.,-1.),1.28,rz(pi)@ry(-1.91 if side==1 else 1.12))
   for sn in [-1.,1.]:
    drop('court',(sn*14.8,3.77*sn,0.),1.53,rz(.29+pi*(sn>0.))@ry(1.37*sn))
    drop('Fasciculate_pier',(sn*4.37,-4.61,.0),1.14)
  for sn in [-1.,1.]:
   drop('court',(sn*(11.15+3.7*sin(1.4*i)),13.42+sn*6.28*cos(i*3.24),.54),1.29,rz(.11*i)@ry(1.44*sn))
   drop('court',(sn*(6.8+1.89*cos(i*3.256)), -12.8+.44*i,1.),(1.62,.90,1.62),rz(pi-.62+.09*i)@ry(-1.36*sn))
  if i%3==1:drop('quills',(0.,0.,0.),2.53,-.54+i*2.137+t*.003)
  if i%3==2:drop('Quince_2',(2.85,1.78,.55),.83,.81)
  if i%3==1:drop('Quince_4',(-3.41,-1.78,.31),.86,-.89)
 storm(g,t,E,191,.061,1.78,1.85)
 g.draw(2,E,look,roll,f,sun=(7.04,10.,z+6.5),focus=6.,stop=.009)
def ballroom(g,t,shot=0):
 # A different path through the supper. Start above the place settings.
 u=sat((t-661)/54.)
 z=18.+21.4*(.64*u+.36*out(u,5))+4.*u**7
 E=arr((2.17*cos(u*3.12),1.24+1.02*math.cos(1.43+4.76*u)-1.56*sm(.75,1.,u),z))
 E[1]=max(.34,E[1])
 look=arr((2.35*cos(u*3.12+1.02),.6+1.06*sin(pi*u),z+6.1))
 roll=1.28*exp(-u*8)-.286+.31*sin(u*6.22)+.48*u**6;f=.522+.177*sm(0,.35,u)-.17*u**6
 g.sky(3)
 g.card('house',-.03,.064,w=2.54,angle=roll,tint='e66258',expo=1.09,alpha=.64)
 for name,m,anim,tag in g.tree:
  if m[2][3]<z-8 or m[2][3]>62. or name=='Eight_risers':continue
  if name.lower().startswith('white_'):continue
  g.obj(name,m)
  if m[2][3]>=48. and m[2][3]<=54.95 and name not in ('White_petal','Sapphire_petal','Quince_tepal'):
   a=arr(m);a[2,3]+=14.;g.obj(name,a)
 storm(g,t,E,180,.061,1.31,1.1)
 g.draw(3,E,look,roll,f,sun=(.49,2.1,z+9.),focus=4.9,stop=.0062)
def rosette(g,t,scale=1.,p=(0,0),bank=0.,phase=0.,dark=True):
 e=arr((0,0,-4.51));a=bank+phase*.39
 for i in range(5):
  spin=rz(i*TAU/5+.04*sin(i*5.)+phase*.15)@rx(-.27-.16*sin(phase+i))
  g.obj('Lamina_0'+str(i),trs((0,0,.11),1.93,spin))
 g.obj('Rosa',trs((0,0,0),1.84,-.07*phase))
 g.obj('axis',trs((0,0,.42),1.73,.61*phase))
 g.obj('sepals',trs((0,0,.87),2.33,-.21*phase))
 g.obj('quills',trs((0,0,.37),2.16,phase*.24))
 g.draw(1 if dark else 4,e,(0,0,0),a,.78*scale,shift=p,sun=(.45,.91,1.),focus=4.6,stop=.014)
