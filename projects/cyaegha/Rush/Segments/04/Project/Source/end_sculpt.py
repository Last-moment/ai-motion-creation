"""Carved petals and a gilt trellis scaled to the width of the original sleeve."""
from geometry import *
from functools import lru_cache
from random import Random
BRASS,LEAF,CLOTH,COROLLA,HEART,DUST,RUBY,JADE,TWIG,ICE,RIM=range(11)
def form():
 m=Mesh()
 for j in range(5):
  X,Y=np.meshgrid(np.linspace(.0,1.,22),np.linspace(-1.,1.,13),indexing='ij')
  alpha=j*TAU/5-.31
  c=alpha+.027*sin(j*2.341)
  arc=sinn(X**1.337*pi)**.54
  d=X*(.734-.061*Y**2+.027*sin(alpha*3.21))+.053-.051*np.exp(-Y*Y*68.)*X**7
  v=Y*arc*(.364+.017*cos(j*5.314))
  v+=.114*X**2-.04*X
  z=-.16*X-.086*X*X-.081*arc*Y*Y-.079*Y*X-.087*arc+.109*X**3
  z+=.016*sinn(18.*Y+3.*X)*arc-.047*X*sinn(c*8.+X)
  m.surface(stack(d,v,z)@rot(c).T,COROLLA,.68+.32*X,X,Y)
 m.pearl((0,0,-.147),(.14,.14,.102),HEART,13)
 for i in range(23):
  a=i*2.39996
  r=.132+.073*(.5+.5*cos(i*4.311))
  z=-.304-.061*cos(i*7.193)
  m.path([(r*.41*cos(a),r*.41*sin(a),-.122),(r*cos(a),r*sin(a),z)],.0063,HEART,4)
  m.gem((r*cos(a),r*sin(a),z),(.023,.022,.021),DUST,5)
 return m.done()
def blade():
 m=Mesh()
 t=np.linspace(.0,1.,18)[:,None]
 v=np.linspace(-1.,1.,7)[None,:]
 def xyz(t,v):
  x=t*(.98+.046*sinn(t*pi*3.71))
  y=v*np.maximum(.0001,sinn(t*pi))**.86*(.314-.074*t)+.16*t*t
  z=.093*abs(v)*sinn(t*pi)+.134*sinn(pi*t)-.064*t-.107*v*t
  return stack(x,y,z)
 m.surface(xyz(t,v),LEAF,.69+.31*t,t,v)
 m.path(xyz(t[:,0],.0),.007,ICE,k=5)
 for i in range(6):
  f=np.linspace(0.,1.,6)
  for s in [-1.,1.]:
   m.path(xyz(.141+.105*i+f*.261,f*s*.95),.003,ICE,k=4)
 return m.done()
def brooch():
 m=Mesh()
 for i in range(6):
  a=i/6.*TAU
  q=np.linspace(.0,1.,23)
  x=.037+.863*sinn(q*pi)
  y=.211*sinn(q*TAU)-.033*sinn(q*pi)
  m.path(stack(x,y,-.143*sinn(q*pi))@rot(a).T,.033,BRASS,k=6)
  m.gem((.61*cos(a),.61*sin(a),-.091),(.194,.082,.161),JADE,6,rot(a))
 m.gem((0,0,-.191),(.284,.284,.291),RUBY,7)
 return m.done()
def antique():
 m=Mesh()
 for i,(r,k,mat) in enumerate([(.55,.021,CLOTH),(.573,.005,BRASS),(.601,.014,JADE),(.616,.013,BRASS),
        (.658,.002,CLOTH),(.671,.003,BRASS),(.779,.023,CLOTH),(.791,.003,ICE),(.909,.004,BRASS),(1.018,.019,CLOTH)]):
  m.wheel((0.,0.,.114+.061*sin(i*2.991)),r,k,mat,230,8)
 for j in range(7):
  a=np.linspace(.0,TAU,680)
  b=.692+.061*(j-3)*.33+.077*sinn(a*8.0+.131*j)
  m.path(stack(b*cosn(a),b*sinn(a),.113+.046*sinn(a*7.1+1.51*j)),.0018 if j in [0,6] else .00078,BRASS if j in [0,1,5,6] else ICE,k=6)
 for j in range(48):
  a=j*TAU/48
  x,y=cos(a),sin(a)
  m.gem((x*.584,y*.584,.064),(.029,.011,.014),RUBY if j%4 else JADE,6,rot(a))
  if j%2:
   m.pearl((x*.646,y*.646,.041),(.006,.006,.006),DUST,7)
  if j%3==2:continue
  for w,s in enumerate([1,-1]):
   q=np.linspace(.0,1.,27)
   x=.612+.239*q+.057*sinn(1.31*pi*q)
   y=s*(q*.074+.039*sinn(q*1.72*pi))
   m.path(stack(x,y,.088+.016*cosn(q*pi))@rot(a).T,.00181,CLOTH if w else BRASS,k=5)
 return m.done()
@lru_cache(None)
def garden():
 m=Mesh()
 flower=form();leaf=blade();brace=brooch()
 rng=Random(719317)
 branches=[]
 # Sprigs on opposing diagonals; they stay attached to filigree under the album.
 for s in [-1,1]:
  def point(x,y,k):return (s*x,s*y,k)
  quint=[
   ((1.142,.276),(.778,.416),(.532,.296),(.648,-.281)),
   ((1.079,-.401),(.663,-.253),(.85,.124),(.414,.436)),
   ((.362,-.831),(.458,-.536),(.972,-.344),(.941,.153)),
   ((1.11,-.266),(.888,-.061),(.678,-.379),(.447,-.391)),
   ((1.124,.419),(.913,.31),(.854,.244),(.858,-.419))]
  for j,b in enumerate(quint):
   line=bez(*[point(x,y,.089+j*.008) for x,y in b],n=69)
   radius=.0032 if j<2 else .0025
   m.path(line,np.linspace(radius*1.78,.0009,69),TWIG,8)
   m.path(line+[.0014,-.001,-.00261],.0008,BRASS,5)
   for k in range(6,68,8 if j%2 else 7):
    u=line[k+1]-line[k]
    a=math.atan2(u[1],u[0])+.357*rng.uniform(-1.,1.)
    vert=(-1)**(k//2+j)
    off=a+1.184*vert
    d=rng.uniform(.057,.176)
    M=rot(off)@rot(rng.uniform(-.519,.691),1)@rot(rng.uniform(-.831,.739),0)
    m.merge(leaf,trs(line[k],d,M),ao=.761)
    if j==4 or rng.uniform(0.,1.)<.354:continue
    w=off+pi+.376
    tag=line[k]+arr([.057*cos(w),.057*sin(w),rng.uniform(-.04,-.019)])
    m.path([line[k],tag],.0018,TWIG,6)
    radius=rng.uniform(.029,.088)
    if k in [27,38]:radius+=.064
    orient=rot(rng.uniform(-pi,pi))@rot(rng.uniform(-.78,.94),1)@rot(rng.uniform(-.39,.571),0)
    m.merge(flower,trs(tag,radius,orient),ao=.661+.322*rng.random())
 for i in range(8):
  a=i*pi*.25+.417
  m.merge(brace,trs([.655*cos(a),.655*sin(a),-.013],.067,rot(a)))
 return m.done()
def bud():
 m=Mesh()
 m.gem((0.,0.,.0),(.143,.41,.146),RUBY,7)
 m.wheel((0.,.0,.0),.19,.017,BRASS,23,5, R=rot(.79))
 return m.done()
@lru_cache(None)
def collection():
 return {'flower':form(),'leaf':blade(),'brooch':brooch(),'brace':antique(),'bud':bud(),'garden':garden()}