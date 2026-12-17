"""The Ginkgo House. Original mechanical lamps, roof gardens and folding sun sails.
All distances in model units. Fan-local Y is its radial axis; Z is the hinge depth.
"""
from frame import Mesh,arr,cosn,sinn,unit,rz,ry,rx,trs,stack,bez,pi,cos,sin,TAU,sm
from functools import lru_cache
import numpy as np
import math
IRON,BRASS,GILT,JADE,IVORY,ROOF,WINDOW,ICE,OPAL,SLATE,RUBY,SILK,PEARL,RIB,VANE,FLAME,CRYSTAL,FUSE,BRICK,PETAL,DUST,LOUVER,BLOOM,GLASS,VELUM,MIST=range(26)
X=arr((1.,0.,0.));Y=arr((0.,1.,0.));Z=arr((0.,0.,1.));O=X*0.
ALONG=rx(pi*.5)
HORIZONTAL=rz(-pi*.5)
CENTER=arr([.18,3.474,9.24])
RAY=unit(arr([-.348,.097,1.]))
def beam(m,a,b,r,mat,n=7):
 m.path(arr([a,b]),r,mat,k=n)
def branch(m,a,b,c,d,r,mat,n=13,k=6):
 m.path(bez(a,b,c,d,n=n),r,mat,k=k)
def rim(m,p,r,d,mat=GILT,n=17,k=5):
 m.wheel(p,r,d,mat,n=n,k=k,R=ALONG)
def crown(m,p,r,h,b=JADE,k=12):
 x=arr(p)
 m.lathe(x,[(.0,.091*r),(.117*h,.645*r),(.22*h,r),(.253*h,r),(.396*h,.673*r),(.693*h,.419*r),(h,.017*r)],b,k,flute=.072)
 rim(m,x+Y*.242*h,r,.067*r)
 rim(m,x+Y*.533*h,.591*r,.061*r)
 m.gem(x+Y*(h*.92),(.162*r,.196*h,.162*r),RUBY,7)
def sprig(m,p,r,s=1.,metal=GILT):
 # A clockwise acanthus spiral. Tileable on either side of an axis.
 a=np.linspace(0.,8.3,21)
 d=r*(.791-.085*a)
 q=stack(s*cosn(a)*d,sinn(a)*d,.021*d)
 m.path(q+arr(p),np.linspace(.083,.039,len(a))*r,metal,k=5)
 m.pearl(q[-1]+arr(p),r*.083,RUBY,7)
def cornice(m):
 m.box((0.,-.193,.0),(6.36,.375,.41),IVORY)
 m.box((0.,-.324,-.143),(6.39,.187,.276),BRICK)
 m.box((0.,-.03,-.04),(6.46,.096,.551),BRASS)
 m.box((0.,.371,.0),(6.3,.084,.121),IRON)
 for i in range(18):
  x=-2.968+i*.348
  m.lathe((x,0.,.0),[(.0,.079),(.078,.078),(.098,.041),(.171,.059),(.281,.028),(.326,.069),(.376,.071)],IVORY,6)
 for i in (-1.,1.):
  m.box((3.14*i,.176,.0),(.202,.474,.251),IVORY)
  crown(m,[3.14*i,.398,.0],.128,.368,BRASS,7)
def column(m):
 m.lathe(O,[(-3.04,.624),(-1.23,.71),(-.81,.64),(-.45,.511),(-.082,.512),(.0,.601),(.286,.581),(.47,.437),(.546,.478),(.731,.386),(5.992,.346),(6.164,.478),(6.223,.386),(6.411,.543),(6.667,.697),(6.757,.732)],IVORY,20,flute=.053)
 for h,r in [(.226,.592),(.41,.536),(.691,.414),(5.917,.372),(6.117,.412),(6.526,.643),(6.739,.77)]:
  rim(m,Y*h,r,.039,BRASS,20)
 for i in range(8):
  a=i*TAU/8.
  p=ry(a)@X
  m.gem(p*.401+Y*5.673,(.076,.377,.081),JADE,6,R=ry(a))
  beam(m,p*.378+Y*.811,p*.361+Y*3.612,.017,BRASS,5)
  m.gem(p*.475+Y*6.56,(.209,.522,.201),GILT,6,R=ry(a)@rz(-.438))
 m.box(Y*6.814,[1.434,.144,1.434],IVORY)
 crown(m,Y*6.91,.402,1.146,JADE)
def vault(m):
 # Long cast-iron inverted gothic arches high above the dining terrace.
 for s in (-1.,1.):
  def p(x,y,z=0.):return arr([x*s,y,z])
  for d,depth,rad,metal in [(0.,.0,.12,IRON),(.14,.205,.028,GILT),(.14,-.205,.024,BRASS),(.42,.0,.073,JADE)]:
   branch(m,p(4.22,.0,depth),p(4.22,4.396+d,depth),p(3.826,5.386+d,depth),p(.0,6.916+d,depth),rad,metal,24)
  branch(m,p(4.314,4.269),p(4.13,6.462),p(2.83,6.814),p(.0,6.967),.034,GILT)
  sprig(m,p(3.414,5.791,-.009),.621,s,BRASS)
  for i in range(9):
   h=.468+i*.464
   t=h/4.68
   a=6.894-1.418*t-.131*t*t-.634*t**4-1.291*t**8
   m.gem(p(h,a,-.004),(.049,.226,.069),ICE,5,R=rz(s*.227))
 m.box((0.,7.406,.0),(8.23,.132,.246),IRON)
 crown(m,Y*7.351,.257,.821,BRASS,8)
def spire(m):
 # A slender tower with a ribbed metal roof and a lantern gallery.
 m.lathe(O,[(-9.,1.331),(-1.041,1.129),(-.731,1.446),(-.591,1.51),(-.142,1.321),(.153,1.317),(.226,1.675),(.298,1.602),(.393,1.224),(3.34,1.184),(3.517,1.536),(3.709,1.459)],BRICK,12,facet=True)
 for i in range(12):
  a=(i+.5)*TAU/12
  r=ry(a)
  p=r@arr((1.229,1.913,.0))
  m.box(p,(.072,2.239,.37),WINDOW,r=r)
  m.gem(p+Y*1.067,(.12,.438,.236),WINDOW,k=4,R=r)
  beam(m,r@X*1.31+Y*.44,r@X*1.238+Y*3.477,.046,IVORY,5)
  m.gem(r@X*1.349+Y*3.729,(.109,.688,.102),GILT,6,R=r)
 crown(m,Y*3.568,1.916,5.571,ROOF,14)
 for i in range(8):
  p=ry(i*TAU/8.)@X
  beam(m,Y*4.967+p*1.842,Y*8.756+p*.131,.018,BRASS,4)
 m.lathe(Y*8.881,[(.0,.066),(.23,.065),(.37,.125),(1.356,.016)],BRASS,7)
def vista(m):
 m.lathe(O,[(-24.,1.259),(-.74,1.48),(-.3,1.664),(.0,1.388),(.734,1.281),(.834,1.136),(3.47,1.21),(3.51,1.341)],SLATE,9,facet=True)
 m.lathe(O,[(3.5,1.421),(4.01,1.47),(5.719,.971),(9.121,.003)],ROOF,9,facet=True)
 for i in range(6):
  a=TAU*i/6.
  p=ry(a)@X
  m.box(p*1.236+Y*1.94,(.06,1.517,.207),WINDOW,r=ry(a))

def palace(m):
 # Low ridges and dormers interrupt the distant tower silhouettes.
 m.box([.0,-8.35,.0],[7.623,20.,3.934],SLATE)
 m.box([.0,1.524,.0],[7.964,.183,4.16],BRICK)
 m.lathe(Y*1.584,[(.0,1.),(.17,1.093),(1.74,.677),(1.771,.716)],ROOF,7,facet=True)
 for i in (-1.,1.):
  m.face(arr([[-4.068,1.674,2.156*i],[-3.739,3.731,.0],[3.739,3.731,.0],[4.068,1.674,2.156*i]]),ROOF)
  m.face(arr([[4.068*i,1.674,-2.156],[3.739*i,3.731,.0],[4.068*i,1.674,2.156]]),BRICK)
  beam(m,arr([-3.839,3.721,.0]),arr([3.839,3.721,.0]),.049,GILT,5)
  for j in range(-3,4):
   x=j*1.037
   m.box([x,.077,1.98*i],[.426,1.816,.123],WINDOW)
   if j%2==0:
    m.box([x,2.21,1.633*i],[.439,.598,.136],WINDOW)
    m.gem([x,2.514,1.636*i],[.34,.407,.223],SLATE,5)
  m.lathe([3.711*i,.0,.0],[(-13.,.74),(.0,.78),(.246,.981),(.69,.761),(2.5,.897),(2.634,1.012),(2.813,.883),(5.,.03)],ROOF,8)
def observatory(m):
 # A vented lantern, turned dome and gilded meridians.
 m.lathe(O,[(-11.,1.236),(-.5,1.164),(-.266,1.573),(-.123,1.574),(.219,1.329),(3.64,1.179),(3.713,1.524),(3.841,1.514)],BRICK,12,facet=True)
 for k in range(12):
  a=TAU*k/12.
  P=ry(a)@X
  m.box(P*1.228+Y*2.061,(.11,2.52,.51),WINDOW,r=ry(a))
  m.gem(P*1.227+Y*3.185,(.149,.492,.317),WINDOW,5,R=ry(a))
  beam(m,P*1.345+Y*.091,P*1.297+Y*3.792,.049,IVORY)
  m.gem(P*1.406+Y*.243,(.119,.473,.119),GILT,6)
 m.lathe(O,[(3.836,1.49),(4.131,1.938),(4.213,1.944),(4.427,1.663),(4.733,1.85),(5.282,1.899),(5.711,1.697),(6.063,1.374),(6.379,.874),(6.691,.338),(6.897,.517),(7.173,.313)],ROOF,24,flute=.019)
 rim(m,4.191*Y,1.966,.044,GILT,34)
 rim(m,4.388*Y,1.759,.029,BRASS,34)
 rim(m,6.932*Y,.542,.048,GILT,16)
 m.gem(Y*7.701,(.232,.651,.235),CRYSTAL,7)
 beam(m,Y*7.919,Y*8.751,.048,BRASS)
 for k in range(12):
  a=TAU*k/12
  v=ry(a)@X
  branch(m,v*1.679+Y*4.368,v*2.369+Y*5.91,v*1.054+Y*6.15,v*.313+Y*6.809,.026,GILT,11,5)
  m.gem(v*1.881+Y*4.914,[.079,.312,.081],BRASS,5)


def orchard(m):
 # A parterre below the moving bridge, with steps and pools of candlelight.
 m.box((.0,-.398,.0),(34.,.512,38.97),SLATE)
 for n in range(7):
  z=n*5.151-15.84
  for k in range(7):
   x=(k-3)*4.631
   m.box((x,-.108,z),(4.484,.106,5.036),BRICK)
   m.box((x,-.041,z-2.437),(4.513,.117,.038),BRASS)
   m.box((x-2.16,-.041,z),(.053,.154,4.997),BRASS)
   if n==3 or k==3:continue
   m.box((x,.076,z),(3.751,.242,3.636),IVORY)
   m.box((x,.283,z),(3.298,.51,3.392),JADE)
   for side in (-1.,1.):
    Q=arr([x+1.672*side,.48,z-1.528])
    m.lathe(Q,[(-.387,.149),(.313,.071),(.58,.214),(.804,.153)],BRASS,6)
    m.gem(Q+Y*.91,(.133,.292,.133),FLAME,6)
   for j in (-1.,1.):
    p=arr([x+j*.835,.533,z-.482*j])
    m.lathe(p,[(.0,.566),(.181,.718),(.911,.462),(1.547,.113),(1.732,.019)],JADE,8,facet=True)

def gallery(m):
 m.box((.0,-2.507,.0),(6.326,11.21,2.153),BRICK)
 m.box((.0,2.871,.0),(6.38,.142,2.314),IVORY)
 m.box((.0,3.172,.0),(6.221,.615,1.956),ROOF)
 for j in [-2,-1,0,1,2]:
  q=arr((j*1.249,1.05,-1.133))
  m.box(q,(.681,2.197,.083),WINDOW)
  m.gem(q+Y*1.031,(.447,.559,.071),WINDOW,4)
  m.box(q-Z*.063,(.029,2.775,.021),BRASS)
  m.box(q+X*.559,(.146,3.19,.178),IVORY)
  crown(m,q+X*.559+Y*1.491,.113,.848,IVORY,6)
def lamp(m):
 # A cut-glass baluster with two tiers of free-hanging crystals.
 m.lathe(O,[(-.999,.023),(-.808,.089),(-.716,.051),(-.592,.161),(-.49,.181),(-.367,.091),(-.182,.127),(-.097,.326),(.009,.398),(.112,.28),(.172,.121),(.488,.123),(.504,.197),(.616,.103),(.931,.071),(1.11,.188),(1.239,.026),(1.31,.096),(1.428,.032),(2.517,.026)],BRASS,17,flute=.074)
 m.gem(Y*(-.982),(.103,.267,.103),CRYSTAL,8)
 m.gem(Y*.382,(.176,.356,.176),OPAL,10)
 m.lathe(Y*.715,[(-.114,.061),(-.009,.176),(.109,.388),(.141,.112),(.382,.033)],JADE,17)
 for y,r in [(-.662,.121),(-.358,.094),(.0,.425),(.147,.218),(.3,.171),(.883,.319),(1.072,.151)]:
  rim(m,Y*y,r,.021,GILT,24)
 for i in range(6):
  q=ry(i*TAU/6)
  pt=lambda x,y,z=0.:q@arr([x,y,z])
  branch(m,pt(.172,-.021),pt(.618,-.113),pt(.552,-.31),pt(1.019,.251),.038,BRASS,15)
  branch(m,pt(.226,.066),pt(.583,-.028),pt(.683,.315),pt(1.03,.293),.018,GILT,10)
  branch(m,pt(.134,.771),pt(.488,.723),pt(.633,.178),pt(1.023,.333),.017,GILT,11)
  m.lathe(pt(1.014,.219),[(.0,.041),(.073,.179),(.127,.138),(.241,.114),(.252,.073)],JADE,9)
  m.lathe(pt(1.014,.469),[(.0,.052),(.149,.051),(.233,.008)],OPAL,7)
  rim(m,pt(1.014,.313),.181,.013,GILT,12)
  rim(m,pt(1.014,.477),.088,.012,BRASS,12)
  m.gem(pt(1.014,.788),(.057,.141,.057),FLAME,8)
  m.gem(pt(1.022,.183),(.038,.071,.038),RUBY,6)
  for sn in (-1.,1.):
   branch(m,pt(.392,.468),pt(.693,.236,sn*.267),pt(.742,.141,sn*.248),pt(1.042,.322,sn*.18),.008,GILT,8,4)
  a=np.linspace(.0,1.,15)
  curve=stack(.981*cosn(a*TAU/6.),.256-.414*4.*a*(1.-a),-.981*sinn(a*TAU/6.))
  m.path(curve@q.T,.008,BRASS,k=5)
  for j in (3,5,7,9,11):
   p=q@curve[j]
   m.gem(p-Y*(.047+.013*(j==7)),(.023,.053,.023),RUBY if j==7 else PEARL,5)

  for j in range(4):
   k=j/4.
   z=.146+.431*sin(k*pi)
   h=-.304-.414*(1.-k)
   pos=pt(.282+.747*k,h)
   beam(m,pos,pt(.282+.747*k,.004),.0053,BRASS,4)
   m.gem(pos,(.038,.129,.038),RUBY if j==2 else ICE,5,R=q)
  q2=ry((i+.5)*TAU/6)
  for offset in (0.,.38):
   theta=(i+offset)*TAU/6
   pos=ry(theta)@X*.313
   m.gem(pos-Y*.317,(.066,.164,.066),CRYSTAL,6)
def bell(m):
 # Distance light, a lighter geometric variant of the dining-table chandelier.
 m.lathe(O,[(-.581,.012),(-.331,.157),(-.107,.077),(.074,.113),(.094,.323),(.181,.086),(.541,.071),(2.149,.021)],BRASS,8)
 for i in range(5):
  r=ry(TAU*i/5)
  branch(m,r@X*.132,r@X*.413-Y*.141,r@X*.97-Y*.183,r@X*.843+Y*.196,.031,JADE,7,5)
  m.gem(r@X*.855+Y*.211,[.089,.211,.089],FLAME,5)
 m.gem(-Y*.431,(.104,.278,.101),ICE,6)
def gable(m):
 m.box((0.,-.16,.0),(4.183,.283,.258),BRICK)
 for i in [-2,-1,0,1,2]:
  m.gem((.804*i,.123,.0),(.083,.437,.093),GILT,6)
def mast(m):
 # A plinth and split balustres; two counterweights balance the wings.
 m.lathe(O,[(-9.,.419),(-4.968,.469),(-4.657,.573),(-4.51,.338),(-4.37,.403),(-4.14,.214),(-2.278,.121),(-2.117,.233),(-1.761,.296),(-1.391,.133),(-.379,.134),(-.241,.345),(.051,.138)],JADE,13,flute=.066)
 for i in (-1.,1.):
  def p(x,y,z=0.):return arr([x*i,y,z])
  branch(m,p(.0,-3.71),p(1.171,-2.684),p(.451,-1.941),p(1.581,-1.642),.069,BRASS)
  branch(m,p(.0,-2.643),p(.437,-2.086),p(1.575,-1.734),p(1.561,-1.647),.032,JADE)
  branch(m,p(.391,-2.892),p(1.017,-2.46),p(1.429,-2.38),p(1.434,-1.651),.041,GILT)
  branch(m,p(.0,-1.799),p(1.144,-.61),p(1.471,.174),p(.624,.957),.063,BRASS)
  branch(m,p(.0,-.296),p(.429,-.923),p(1.774,-.585),p(2.31,.443),.053,BRASS)
  branch(m,p(.069,-.787),p(.996,-1.051),p(2.17,-.426),p(2.43,.413),.025,GILT)
  branch(m,p(.021,-.97),p(1.119,-1.364),p(1.481,-.77),p(1.812,-.157),.021,GILT)
  sprig(m,p(.557,-1.296,-.011),.442,i)
  beam(m,p(1.561,-1.624),p(1.561,-2.823),.013,GILT,5)
  m.gem(p(1.562,-2.777),(.107,.28,.107),RUBY,8)
  for k in (0,1,2):
   q=p(1.614+.332*k,-.716+.069*k)
   m.gem(q,(.061,.193,.071),CRYSTAL,6)
   beam(m,q,q+Y*(k*.127+.461),.011,BRASS)
   m.gem(q+Y*(k*.127+.461),(.027,.089,.027),GILT,5)
  m.lathe(p(2.341,.277),[(.0,.061),(.073,.196),(.127,.18),(.283,.145),(.411,.126)],BRASS,9)
  m.gem(p(2.34,.831),(.146,.413,.146),FLAME,7)
 for y,r in [(-4.1,.252),(-3.94,.224),(-3.71,.213),(-2.65,.16),(-2.514,.19),(-2.029,.257),(-1.465,.203),(-1.389,.193),(-.669,.177)]:
  rim(m,Y*y,r,.041,BRASS)
def lens(m):
 # Hand-cut amber optic. This is a convex stone with chased copper eyelids.
 m.lathe(O,[(-.488,.001),(-.427,.207),(-.342,.457),(-.293,.537),(-.216,.654),(.046,.653),(.203,.516),(.251,.001)],CRYSTAL,18,R=ALONG,facet=True)
 m.lathe(O,[(-.363,.494),(-.346,.582),(-.341,.674),(-.324,.721),(-.292,.711),(-.277,.685),(-.169,.683),(-.121,.791),(-.081,.837),(.012,.794)],BRASS,33,R=ALONG)
 m.wheel(-Z*.342,.654,.034,JADE,n=36,k=7)
 m.wheel(-Z*.365,.551,.023,GILT,n=36,k=7)
 for i in range(19):
  a=i*TAU/19
  m.pearl(rz(a)@X*.618-Z*.363,.024,PEARL,7)
 for i in (-1.,1.):
  pt=lambda x,y,z:arr((x*i,y,z))
  branch(m,pt(.0,-.741,-.189),pt(.716,-.765,-.137),pt(1.217,-.183,-.202),pt(1.277,.629,-.096),.064,JADE)
  branch(m,pt(.521,-.681,-.248),pt(1.46,-.429,-.141),pt(1.626,.167,-.187),pt(1.818,.289,-.003),.039,GILT)
  for x,y,z,d,a in [(1.277,.629,-.096,.129,.12),(1.818,.289,-.003,.157,.466)]:
   p=pt(x,y,z)
   r=rz(-i*a)
   m.gem(p,(d*.46,d*.983,d*.546),BRASS,8,R=r)
   m.gem(p+d*r@Y*1.22,(d*.416,d*.929,d*.43),RUBY,7,R=r)
   for side in [-1.,1.]:
    m.gem(p+r@(d*arr([side*.339,.693,.0])),(.213*d,.913*d,.249*d),GILT,6,R=r@rz(-.47*side))
  a=np.linspace(.0,1.,18)[:,None]
  b=np.linspace(-1.,1.,7)[None,:]
  w=.187*sinn(a*pi)**.61
  q=stack(i*(.398+1.17*a+w*b*.446),-.651+1.036*a+w*b,-.318-.11*(1.-b*b)*a)
  m.surface(q,VANE,.871,a,b)
  for curve in (q[:,0],q[:,-1],q[:,3]):m.path(curve,.019,GILT,k=5)
  m.gem(pt(.861,-.511,-.338),(.093,.197,.065),RUBY,7,R=rz(-i*.936))
 m.gem([.0,-.932,-.319],(.16,.411,.149),CRYSTAL,8)
def spar(m):
 # Local Y rotates in the fan plane. The copper rib ends in a narwhal pin
 # carrying a tapered stained-glass tip; tiny shadows cast directly on the silk.
 y=np.linspace(.0,1.,32)
 x=.084*sinn(4.66*y)*y
 z=-.116-.39*y*y
 line=stack(x,y*6.25,z)
 m.path(line,.052*(1.25-y*.86),BRASS,6)
 m.path(line+stack(-.062*sinn(pi*y),.0,.014),.013,GILT,4)
 scalar=np.linspace(.0,1.,17)[:,None]
 edges=np.linspace(-1.,1.,8)[None,:]
 half=.254*sinn(scalar*pi)**.68
 q=stack(half*edges-.075*scalar,4.746+1.672*scalar,-.358-.176*scalar-.096*half*(1.-edges*edges)-.118*sinn(scalar*pi)*(1.-edges*edges))
 m.surface(q,VANE,.867,scalar,edges)
 for side in (0,4,-1):m.path(q[:,side],.012,GILT,5)
 for f in (1.24,2.672,2.773,3.881,4.591,4.841):
  p=arr([.084*sin(4.66*f/6.25)*f/6.25,f,-.116-.39*(f/6.25)**2])
  m.lathe(p,[(-.038,.046),(-.017,.07),(.019,.071),(.047,.036)],GILT,7)
 m.gem((-.079,6.426,-.552),(.063,.201,.071),CRYSTAL,6)
 m.gem((-.032,5.436,-.641),(.071,.208,.059),RUBY,6)
def leaf(m):
 # Fan sector geometry carries angular coordinates rather than XYZ. The
 # vertex stage bends the pleated fabric between its two live spar positions.
 v=np.linspace(.0,1.,19)[:,None]
 u=np.linspace(.0,1.,21)[None,:]
 p=stack(u,v,-.029)
 m.surface(p,SILK,.723+.277*v,u,v)
def marker(m):
 # Simpler, distant sails carry the silhouette through to the skyline.
 for i in range(-4,5):
  theta=1.37*i/4.
  d=np.linspace(.0,1.,11)[:,None]
  u=np.linspace(-1.,1.,5)[None,:]
  a=theta+.151*u
  r=(1.09+d*(4.86-.389*u*u))*(1.-.229*(i/4.)**2)
  q=stack(sinn(a)*r,cosn(a)*r,-.107-.33*d*d-.083*u*u)
  m.surface(q,VANE,.943,d,u)
  beam(m,O,q[-1,0],.039,BRASS,4)
  beam(m,O,q[-1,-1],.039,GILT,4)
  m.gem(q[-1,2],(.071,.28,.072),GILT,5,R=rz(-theta))
 m.gem(O,[.57,.57,.31],FLAME,7)
 beam(m,-Y*14,Y*.161,.126,BRASS,7)
def ribbon(m):
 v=np.linspace(.0,1.,31)[:,None]
 u=np.linspace(-1.,1.,6)[None,:]
 p=stack(u,v,.0)
 m.surface(p,VELUM,.92+.066*v,u,v)
def tepal(m):
 v=np.linspace(.0,1.,8)[:,None]
 u=np.linspace(-1.,1.,6)[None,:]
 q=stack(u*(.074+.339*sinn(v*2.48)),v*(1.-.098*u*u)-.049*np.exp(-(5.*u)**2)*v,.211*v*v+.144*u*u+.141*u*v)
 m.surface(q,PETAL,.914+.086*v,u,v)
def blossom(m):
 small=Mesh();tepal(small)
 v,i=small.done()
 for k in range(5):
  a=k*TAU/5.
  m.merge((v,i),trs(O,(.938,.734,.917),rz(a)@rx(.423)@ry(.147)),m=BLOOM)
 m.pearl((.0,.0,.046),.139,FLAME,8)
def grain(m):
 m.face(arr([[-.27,.0,.0],[.0,.571,.0],[.27,.0,.0],[.0,-.571,.0]]),DUST)
def shade(m):
 m.box((0.,.972,.0),(6.14,1.947,.143),LOUVER)
 for h in [.0,.041,.136,.156,.237]:
  m.box((.0,h,-.08),(6.134,.011 if h>.0 else .027,.018),JADE if h>.074 else BRASS)
 for i in range(-12,13):
  x=i*.168
  m.gem([x,.09,-.097],(.013,.03,.014),GILT,5)
  beam(m,(x,.156,-.094),(x,.65,-.094),.0032,JADE,4)
def chain(m):
 m.path(arr([(0.,.0,.0),(.0,1.,.0)]),.008,BRASS,5)
def wire(m):
 # Real catenary over the garden; phase travels along the copper edge.
 u=np.linspace(0.,1.,61)
 x=.0*u
 y=-.211*4.*u*(1.-u)
 z=.017*sinn(pi*u)
 m.path(stack(z,y,u),.00271,FUSE,5)
 for j in range(2,12):
  a=j/14.;p=arr([.017*sin(pi*a),-.211*4.*a*(1.-a),a])
  h=.051+.032*sin(8.*j)
  beam(m,p,p-Y*h,.00137,BRASS,4)
  m.gem(p-Y*h,[.0081,.019,.0081],PEARL,4)
@lru_cache(maxsize=1)
def sculpt():
 result={}
 for f in (column,vault,cornice,spire,vista,palace,observatory,orchard,gallery,lamp,bell,mast,lens,spar,leaf,marker,ribbon,tepal,blossom,grain,shade,chain,wire):
  m=Mesh();f(m)
  result[f.__name__]=m.done()
 return result
if __name__=='__main__':
 for key,(v,i) in sculpt().items():print(key,v.shape,i.shape)
