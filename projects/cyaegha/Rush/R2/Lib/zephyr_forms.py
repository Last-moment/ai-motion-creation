"""F4117–4404. A flock made of folded letter paper in the ruins above the clouds."""
from geometry import *
from frame import sm,rx,ry,rz,curve,camera
from functools import lru_cache
from random import Random

def road(t):
 # The flight crosses a ruined peristyle, lifts above the capitals, then dives back through it.
 x=curve(t,(-72.,-3.,.0),(-5.,-1.12,.045),(54.,2.221,.036),(77.,2.616,-.009),
  (114.,.88,-.069),(163.,-1.684,-.023),(195.,-.46,.081),(231.,2.291,.033),(277.,.912,-.087),(356.,-3.24,-.022))
 y=curve(t,(-72.,1.4,.0),(-7.,.214,-.012),(36.,-.717,-.019),(76.,-.66,.049),(125.,3.338,.051),
  (153.,3.827,-.023),(198.,.561,-.077),(234.,-.844,.026),(293.,1.986,.038),(355.,2.49,.0))
 return arr([x,y,.151*t])
def optics(t):
 e=road(t);z=road(t+33.)-e
 yaw=curve(t,(-18.,-.132,-.008),(26.,-.306,.001),(72.,.271,.004),(111.,.144,-.011),
  (158.,-.237,-.003),(202.,-.074,.009),(227.,.038,.0),(277.,.216,-.01),(302.,-.021,-.007))
 pitch=curve(t,(-15.,-.27,.011),(46.,.22,.002),(90.,-.174,-.005),(129.,-.104,.003),
  (166.,.042,-.004),(197.,-.102,-.002),(227.,.211,.009),(276.,.023,-.007),(309.,-.214,.0))
 roll=curve(t,(-22.,.74,-.021),(21.,-.061,-.017),(53.,-.463,-.002),(90.,.158,.024),
  (129.,.612,-.01),(169.,-.016,-.023),(206.,-.933,-.002),(249.,-.017,.032),(289.,.711,-.009))
 view=rz(roll)@rx(pitch)@ry(-yaw)@camera(e,e+z)
 lens=curve(t,(-31.,.962,.0),(12.,.792,-.005),(75.,.553,.0),(121.,.691,.003),
  (150.,.72,-.002),(219.,.521,.0),(257.,.624,.002),(306.,.719,.001))
 return e,view,lens
def bird(t):
 # The principal swift banks out of the hand, misses the arch, returns beneath it, then parts from the camera.
 x=curve(t,(-36.,-.154,.0),(-3.,-.059,.003),(12.,-.023,-.001),(36.,-.169,-.011),
  (65.,-.276,.009),(93.,.17,.013),(122.,.319,-.008),(151.,-.065,-.015),(184.,-.336,.003),
  (217.,.011,.016),(241.,.26,.009),(268.,.512,.016),(301.,1.761,.065))
 y=curve(t,(-34.,.419,.0),(-4.,-.051,-.001),(17.,.024,.003),(45.,.179,-.003),(78.,-.137,-.006),
  (116.,-.116,.003),(153.,.161,.0),(184.,.067,-.006),(209.,-.196,-.003),
  (248.,.15,.009),(268.,.216,.006),(311.,.673,.019))
 z=curve(t,(-41.,2.481,.0),(-7.,2.314,-.011),(11.,1.824,.011),(51.,5.148,.073),
  (84.,5.626,-.042),(135.,2.071,.0),(172.,4.133,.058),(214.,4.234,-.058),(246.,2.443,.014),(300.,6.341,.046))
 bank=curve(t,(-51.,-.74,.02),(-6.,.34,.017),(15.,.74,.014),(52.,-.371,-.031),(76.,-.987,.017),
  (115.,.377,.024),(142.,.318,-.029),(178.,-.94,-.013),(204.,-.78,.028),(237.,.91,.017),(280.,.227,-.031),(316.,-.577,.0))
 off=-.453*cos(.049*t-.112)+.107*sin(.068*t)
 return x,y,z,bank,off
def note(M,x=.0,y=.0,z=.0):
 M[3,:3]=(x,y,z);return M
# F and B are wing, flank, seam, breast and scroll respectively
def swallow():
 m=Mesh()
 # A dart-shaped body on three folded planes, triangular shoulder, ridged neck, long split tail.
 for s in (-1,1):
  A=[.0,.112,.076];B=[s*.121,.011,.178];C=[.0,.041,.369]
  D=[s*.092,-.016,-.228];E=[.0,.061,-.344];K=[.0,-.073,.203];L=[.0,-.043,-.27]
  T=[s*.389,.083,-.941]
  m.face([A,B,C],10,.94);m.face([A,B,D],11,.872);m.face([A,D,E],12,.872)
  m.face([B,C,K],13);m.face([B,D,K],10,.7);m.face([E,D,T],12)
  m.face([D,T,[s*.148,.028,-.32]],10);m.face([K,D,L],13,.84)
  m.face([E,L,T],13,.77)
  m.face([[0.,.041,.367],[s*.062,-.026,.261],[.0,.036,.477]],3)
  m.path(bez([.001*s,.113,.076],[s*.068,.078,.161],[s*.122,.011,.178],n=7),.0036,3,4)
  m.path([[0.,.062,-.34],T],.0031,3,4)
  # Origami facets. Long elbow, short scalloped trailing feathers. UV coordinates are continuous across the folds.
  def v(x,y,z):return arr([x*s,y,z])
  a=v(.07,.031,.179);b=v(.58,.154,.267);c=v(1.,.042,-.491)
  d=v(.514,-.031,-.184);e=v(.091,.021,-.179)
  f=v(.58,.074,-.393);g=v(.364,.029,-.408);i=v(.783,.011,-.489)
  j=v(.672,.035,-.371);k=v(.18,.023,-.336)
  for n,o,alpha in [([a,b,d],20,1.),([b,c,d],21,.97),([a,d,e],22,.975),([d,e,g],21,.91),([g,e,k],23,.93),
                 ([d,g,f],22,.913),([d,f,j],21,.99),([d,j,i],20,.97),([d,c,i],22,.917)]:
   n=arr(n)
   m.face(n,o,alpha,abs(n[:,0]),n[:,2])
  for a0,b0 in [(a,b),(b,c),(b,d),(e,d),(a,d),(e,g),(c,i),(i,j),(j,f),(f,g)]:
   m.path([a0,b0],.00287,24,4)
 m.gem((.0,.106,.071),(.047,.076,.023),6,R=rx(pi*.5))
 out,idx=m.done()
 out[:,2]*=1.101
 out[out[:,6]>=20,2]+=.061
 out[out[:,6]<20,0]*=1.24
 return out,idx
def pillar():
 m=Mesh()
 for s in [1.,-1.]:
  m.lathe((.0,.0,.0),[(-5.,.551),(-4.96,.546),(-4.927,.417),(-4.852,.438),(-4.71,.357),(-4.62,.314)],2,28,ao=.911,R=rx(pi if s>0 else .0))
  m.lathe((.0,.0,.0),[(4.61*s,.327),(4.7*s,.356),(4.73*s,.413),(4.771*s,.409)],3,28)
  m.lathe((.0,.0,.0),[(4.16*s,.322),(4.181*s,.336),(4.24*s,.347),(4.251*s,.312)],3,28)
  m.box((0.,s*5.018,.0),(1.116,.152,1.116),0)
 m.lathe([0.,0.,0.],[(-4.697,.319),(-4.32,.354),(.0,.324),(4.621,.301)],0,44,flute=.065)
 for j in range(6):
  a=TAU*j/6
  q=np.linspace(0.,1.,17);v=4.273+q*.49
  r=.298+.168*q*q
  for sn in [-1.,1.]:
   m.path(stack(cosn(a+sn*.39*q)*r,v,sinn(a+sn*.39*q)*r),.014,3,4)
 return m.done()
def voussoir():
 m=Mesh()
 # Pair of rounded carved edges, inlaid lobes and blue glazed keystone, long inner face illuminated by the sky.
 ang=np.linspace(.0,pi,59)[:,None]
 for r0,r1,h,tag in [(3.15,3.23,.214,3),(3.216,3.432,.237,0),(3.417,3.721,.179,1),(3.721,3.949,.257,0),(3.922,3.982,.274,3)]:
  r=arr([r0,r0,r1,r1])[None,:];z=arr([h,-h,-h,h])[None,:]
  m.surface(stack(cosn(ang)*r,sinn(ang)*r,z),tag,1.-.164*(r-r0)/(r1-r0),ang/pi,z,facet=True)
  m.surface(stack(cosn(ang)*r[:,:2]*arr([1,r1/r0]),sinn(ang)*r[:,:2]*arr([1,r1/r0]),h),tag,1.,ang/pi,.0)
 for j in range(21):
  a=(j+.5)*pi/21
  P=arr((cos(a),sin(a),.0))*3.576
  for s in (1.,-1.):
   m.gem(P+arr([.0,.0,s*.166]),(.124,.199,.066),6,4,R=rz(a))
   m.wheel(P+arr([.0,.0,s*.188]),.173,.015,3,10,4)
  if j%4==2:
   m.box(P,(1.021,.10,.592),2,r=rz(a))
   m.box(P,(.953,.044,.614),3,r=rz(a))
 m.gem((.0,3.412,-.331),(.288,.794,.194),5,8)
 return m.done()
def stair():
 m=Mesh()
 m.box((.0,.0,.0),(4.722,.222,.554),0)
 m.box((.0,.082,-.259),(4.752,.027,.039),3)
 m.box((.0,.0,.005),(1.719,.238,.553),4)
 for s in (-1,1):
  m.box((s*.883,.089,.0),(.018,.112,.566),3)
  m.gem((s*2.33,-.061,.01),(.141,.195,.214),2,5)
 return m.done()
def needle():
 m=Mesh()
 m.lathe((0.,0.,0.),[(-4.,2.141),(-3.52,2.181),(-3.41,1.761),(3.861,1.434),(4.,1.91),(4.21,1.91),(4.311,1.236)],0,10,facet=True)
 for a in np.arange(10)*TAU/10:
  m.box((1.548*cos(a),1.642,1.548*sin(a)),(.242,5.,.252),2,r=ry(-a))
 m.lathe((.0,.0,.0),[(4.21,1.522),(4.823,1.091),(5.05,1.228),(9.31,.018)],1,10,facet=True)
 m.lathe((.0,.0,.0),[(4.93,1.227),(5.114,1.235),(5.34,1.163)],3,10)
 m.gem((0.,9.369,0.),(.111,.521,.111),3)
 return m.done()
def veil():
 m=Mesh()
 x=np.linspace(.0,1.,288)[:,None]
 y=np.linspace(-1.,1.,15)[None,:]
 m.surface(stack(x,y,.0),8,1.,x,y)
 return m.done()
def fleck():
 m=Mesh()
 x=np.linspace(0.,1.,8)[:,None];y=np.linspace(-1.,1.,5)[None,:]
 m.surface(stack(x,np.sin(pi*x)**.68*y*.26,.136*x*x-.082*y*y+.049*sin(1.)*x*y)-arr([.54,.0,.0]),7,.76+.21*x,x,y)
 return m.done()
@lru_cache(None)
def geometry():
 return {k:f()for k,f in dict(arch=voussoir,stone=pillar,tower=needle,step=stair,silk=veil,bird=swallow,petal=fleck).items()}

@lru_cache(None)
def scene():
 rng=Random(53362);r=rng.uniform;out=defaultdict(list)
 for t,dy,sz,a,roll in [(29.,-2.344,1.423,.34,-.067),(63.,-1.344,1.11,.02,.041),
               (90.,-.313,.963,-.286,.091),(165.,-1.447,1.041,-.16,-.167),
               (213.,-.441,1.146,.18,-.377),
               (263.,-.27,1.027,-.176,.124),(321.,-.923,1.328,-.313,.087)]:
  M=rz(roll)@ry(a);C=road(t)+M@arr([.0,dy,.0])
  out['arch'].append(note(trs(C,sz,M),a))
  for s in [-1.,1.]:
   out['stone'].append(note(trs(C+M@arr([3.575*s,-5.044,0.])*sz,sz,M),r(-2.,2.)))
 for j in range(144):
  a=r(.0,TAU);d=r(22.,65.)
  x=sqrt(r(.0,1.))*d
  z=r(-7.,87.)
  x=(7.61+x)*(-1 if j%2 else 1)
  y=1.17+sin(z*.252)*4.161-r(4.1,13.4);sz=r(.4,1.872)
  if abs(x)<15.:sz*=.67;y-=3.
  out['tower'].append(note(trs((x,y,z),sz,ry(a)),r(.0,41.)))
  if j%4==0:
   for p in range(4):
    ang=p*pi*.5+a
    out['tower'].append(note(trs((x+sz*2.*cos(ang),y-sz*1.3,z+2.*sz*sin(ang)),sz*.6,ry(-ang)),a+p))
 # A pair of unconnected marble stairs traverses the path from sky to sky.
 for root in [82.,234.]:
  for j in range(-22,23):
   t=root+3.43*j
   C=road(root)
   s=1. if root!=156. else -1.
   a=s*.038*j+.62*s
   p=C+arr([(cos(.62)-cos(a))*.57*s/.038,-2.47+.136*j+.0006*j*j,(sin(a)*s-sin(.62))*.57/.038])
   if (np.linalg.norm(road(p[2]/.151)[:2]-p[:2])<1.58) or j%19==7:continue
   out['step'].append(note(trs(p,(.819,1.,1.),ry(a)@rz(.023*j)),r(-1.,1.)))
   if (j+8)%11==1:
    for sn in (-1.,1.):
     loc=p+ry(a)@arr([sn*2.22,-4.762,.0])
     out['stone'].append(note(trs(loc,.922,ry(-a)),a))
 for t in [11.,102.,165.,235.,282.]:
  origin=road(t)
  for j in ([0,1] if t==11 else [0,1,2]):
   side=-1 if j%2==0 else 1
   dr=(3.9 if t>11 else 2.89)+.627*r(-1.,1.)+1.322*(j==2)
   p=origin+arr((dr*side,-1.074+1.461*sin(.068*t+j*1.33),r(-2.,2.)))
   for k in [0,1] if j==0 else [0]:
    sz=(.219 if j>1 else .595) if k==0 else .013
    R=ry(.111*cos(.087*t+j))@rx(.112*sin(.061*t))
    pos=p+arr((.341*side,.321,-.534))*k
    out['silk'].append(note(trs(pos,(1.,1.,18.461+2.193*k),R),t*.106+j*2.11+.346,sz,k+j*.13+( .131 if j==1 else .0)))
 return {k:np.stack(v)for k,v in out.items()}
