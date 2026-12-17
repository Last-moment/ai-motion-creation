"""A twelve-sided lacquered revolving lantern and an iris of twelve engraved leaves.
All dimensions in decimetres. Each face hinges on a captive brass rail.
"""
from geometry import *
from functools import lru_cache
RING=4.
BRASS,LACQUER,SHINE,TURQUOISE,BERRY,GLASS,PRINT,COILED,STRIPE,ROSE,COPPER,FLASH,FILM,STAR=range(14)
def tube(m,p,r,prof,mat,k=126,flute=0,facet=False,axis=None):
 m.lathe(p,[(z,r+d) for z,d in prof],mat,k,R=axis,flute=flute,facet=facet)
def jewel(m,x,y,z,size=.1,k=8):
 m.lathe((x,y,z),[(-.021,.11),(-.037,.7),(-.011,.96),(.023,1.),(.064,.86)],BRASS,k,R=rot(-pi/2,0)@np.diag([size,1,size]))
 m.gem((x,y,z-.051),arr((.821,.57,.821))*size,GLASS,k,rot(-pi/2,0))
def strut(m,a,b,r,k=8,mat=BRASS):
 m.path([a,b],r,mat,k=k)
def faceplate():
 m=Mesh()
 # The central frame is 2.058 by 1.158. Outside edge mounts 7 overlapping brass rules.
 w=1.029;h=w/ratio
 m.box((0,0,.035),(2.144,1.383,.069),LACQUER)
 m.card([(-w,h,-.002),(-w,-h,-.002),(w,-h,-.002),(w,h,-.002)],PRINT)
 for name,r,z,mat in [(1,.024,.013,LACQUER),(2,.003,.039,BRASS),(3,.009,.026,COPPER),(4,.004,.024,SHINE)]:
  x=w+(.011,.021,-.003,.042)[name-1];y=h+(.019,.016,-.001,.048)[name-1]
  for s in [-1,1]:
   strut(m,(-x,s*y,-z),(x,s*y,-z),r,7,mat)
   strut(m,(x*s,-y,-z),(x*s,y,-z),r,7,mat)
 for s in [-1,1]:
  m.box((0,s*.671,.026),(2.159,.119,.131),LACQUER)
  m.box((0,s*.66,-.042),(2.12,.042,.014),STRIPE)
  m.box((0,s*.697,-.055),(2.153,.015,.019),BRASS)
  m.box((0,s*.711,-.039),(2.137,.005,.015),SHINE)
  m.box((0,s*.685,.087),(2.149,.019,.023),BRASS)
  m.box((0,s*.61,.078),(2.134,.026,.02),FLASH)
  for i in range(22):
   x=(i-10.5)*.096
   m.box((x,s*.667,-.053),(.035,.036,.011),TURQUOISE if i%3 else ROSE,r=rot(pi/4))
  x=1.061*s
  tube(m,(x,0,-.009),.0,[(-.731,.032),(-.656,.052),(-.619,.053),(-.533,.018),(-.472,.026),(-.385,.011),(.385,.011),(.472,.026),(.533,.018),(.619,.053),(.656,.052),(.731,.032)],BRASS,13,flute=.081)
  for d in [-1,1]:
   v=d*.604
   jewel(m,x*.974,v,-.028,.055,7)
   for j in [0,1]:
    a=np.linspace(.0,1.,23)
    re=.28-.071*j
    X=s*(w-.012-re*a**1.61);Y=d*(h-.013-(.136+.019*j)*(1.-a)**2.1)
    m.path(stack(X,Y,np.full(23,-.038)),.0035+.002*sin(np.pi*.5*(j+1)),BRASS if j==0 else COPPER)
   m.gem((x*.916,d*.532,-.036),(.032,.057,.016),ROSE,5,rot(s*d*.846))
 # A second etching is visible from inside the lantern.
 m.card([(w,h,.073),(w,-h,.073),(-w,-h,.073),(-w,h,.073)],FILM)
 for d in [-1,1]:
  m.box((d*1.027,0,.076),(.019,1.299,.019),BRASS)
  m.box((0,d*.58,.076),(2.041,.025,.019),BRASS)
 return m.done()
def ferrule():
 m=Mesh()
 for s in [-1.,1.]:
  v=.746*s
  tube(m,(0,v,0),4.032,[(s*z,r) for z,r in [(-.021,-.167),(-.027,-.109),(.0,.071),(.011,.082),(.041,.069),(.061,.037),(.081,.076),(.121,.074),(.127,-.052),(.11,-.13),(.033,-.13),(-.021,-.167)]],LACQUER,192)
  for y,x,d,mat in [(.016,4.12,.017,BRASS),(.072,4.117,.006,SHINE),(.115,4.116,.021,BRASS),(.128,4.017,.013,COPPER),(.113,3.917,.011,BRASS),(.031,3.912,.022,FLASH)]:
   m.wheel((0,v+s*y,0),x,d,mat,n=174,k=7,R=rot(pi/2,0))
  tube(m,(0,v,0),4.118,[(.013*s,.0),(.068*s,.0)],COILED,302)
  for j in range(144):
   a=j*TAU/144
   r=4.078
   if j%3==0:m.gem((r*sin(a),v+.153*s,-r*cos(a)),(.048,.088 if j%6==0 else .055,.041),ROSE if j%6==0 else TURQUOISE,5,rot(-a,1))
   else:m.pearl((r*sin(a),v+.131*s,-r*cos(a)),(.021,.035,.021),BRASS,6)
 return m.done()
def vane():
 m=Mesh()
 t=np.linspace(0.,1.,63)[:,None]
 v=np.linspace(-1.,1.,14)[None,:]
 def curl(t,v):
  a=1.056*t+.27*v*np.maximum(.0001,sinn(t*pi))**.629
  r=.44+3.453*t
  y=.136*sinn(t*pi)-.211+v*.241*sinn(t*pi)**.719
  return stack(r*sinn(a),y,-r*cosn(a))
 m.surface(curl(t,v),BERRY,.729+.211*sinn(t*pi),t,v)
 for k in [-.995,-.846,.792,.994,.0]:
  m.path(curl(t[:,0],k),.013 if abs(k)>.9 else .006,BRASS if abs(k)>.739 else SHINE,k=6)
 for s in [-1,1]:
  for i in range(12):
   n=np.linspace(.0,1.,9)
   m.path(curl(n*.137+i*.052+.082,s*(n*.763)),.0031,COPPER,k=4)
 m.gem(curl(.794,.0)+arr((.0,.026,.0)),(.073,.039,.149),GLASS,8,rot(-.892,1))
 return m.done()
def mandrel():
 m=Mesh()
 for rr,y,wd,mat in [(3.665,-.367,.098,LACQUER),(3.51,-.38,.071,COPPER),(3.385,-.371,.041,BRASS),(2.419,-.517,.155,LACQUER),(2.184,-.434,.041,SHINE),(1.831,-.47,.071,BRASS),(1.333,-.46,.097,BERRY),(.873,-.32,.139,BRASS),(.713,-.314,.04,TURQUOISE)]:
  m.wheel((.0,y,.0),rr,wd,mat,n=192,k=8,R=rot(pi/2,0))
 m.lathe((0,-.77,0),[(-.25,4.),(.05,4.15),(.15,4.03),(.27,3.991),(.34,3.101),(.19,2.63),(.213,1.96),(.19,1.81),(.143,.746),(.093,.49),(-.174,.327)],COILED,241)
 for i in range(48):
  angle=i*TAU/48
  A=rot(-angle,1)
  scale=(.14 if not i%2 else .052)
  m.box(A@arr([0.,-.267,-3.32]),(scale,.087,.753),BRASS if i%3 else LACQUER,r=A)
  if i%2==0:
   m.gem(A@arr([0.,-.187,-3.191]),(.061,.089,.113),TURQUOISE if i%4 else ROSE,6,A)
  m.box(A@arr([0.,-.262,-1.64]),(.056,.097,1.601),LACQUER if i%2 else BERRY,r=A)
  m.gem(A@arr([0.,-.113,-1.092]),(.061,.129,.324),BRASS,4,A)
 m.lathe((0,0,0),[(-.8,.001),(-.56,.671),(-.192,.716),(-.074,.593),(.051,.468),(.225,.113),(.29,.0)],STAR,144)
 return m.done()
def needle():
 m=Mesh()
 m.lathe((0.,0.,0.),[(-.016,.114),(.0,.11),(.052,.096),(.117,.071),(.15,.069),(.164,.088),(.201,.06),(.262,.03),(.33,.021),(.551,.016),(.581,.029),(.589,.027),(.609,.011),(.693,.003)],BRASS,16,flute=.096)
 m.gem((0.,.473,0.),(.052,.141,.052),GLASS,8)
 m.pearl((0.,.22,0.),(.052,.035,.052),ROSE,10)
 strut(m,(0.,.681,.0),(0.,7.76,.0),.005,4,COPPER)
 return m.done()
def post():
 m=Mesh()
 m.lathe((0.,0.,0.),[(-.63,.026),(-.48,.061),(-.277,.029),(-.12,.035),(-.024,.13),(.031,.14),(.071,.128),(.211,.071),(.228,.134),(.341,.182),(.414,.206),(.81,.206),(.872,.216),(.887,.188),(.981,.139),(1.147,.012)],LACQUER,12,facet=True)
 m.lathe((0.,0.,0.),[(.379,.207),(.808,.209)],FLASH,16)
 for i in range(8):
  a=TAU*i/8
  p=arr((.207*sin(a),.0,-.207*cos(a)))
  strut(m,p+arr((.0,.328,.0)),p+arr((0.,.862,0.)),.014,BRASS)
 for y,w in [(.379,.216),(.815,.214),(.242,.147),(.012,.149),(.953,.163)]:
  m.wheel((0.,y,0.),w,.016,BRASS,n=14,k=5,R=rot(pi/2,0))
 strut(m,(0.,1.063,0.),(0.,12.,0.),.011,5,COPPER)
 for s in [-1,1]:
  m.gem((0.,.583+.895*s,0.),(.091,.217,.091),TURQUOISE,6)
  m.gem((0.,.583+1.389*s,0.),(.027,.063,.027),ROSE,6)
 return m.done()
ratio=16./9.
@lru_cache(None)
def assets():
 return {n:f() for n,f in [('plate',faceplate),('rim',ferrule),('vane',vane),('central',mandrel),('needle',needle),('post',post)]}