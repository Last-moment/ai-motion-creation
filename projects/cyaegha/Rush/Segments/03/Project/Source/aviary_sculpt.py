"""A five-fold suspended conservatory. R03 F6133–6420.
All metallic leading, curlwork, articulation and gems are geometry.
Convention: front is negative z, petal length follows x. The spaces between
the flying braces form a clear path around the underside of the central rose.
"""
from frame import *
from functools import lru_cache
GOLD=1;INK=2;JASPER=3;MICA=4;ROUGE=5;CHINA=6;PEARL=7;GARNET=8;AMBER=9
BLUET=10;FLAME=11;FLAKE=12;SKIRT=13;MILK=14;JET=15;MINT=16

def tube(m,path,r,col=GOLD,ramp=0,k=6):
 if ramp:r=r*(1-ramp*np.linspace(0,1,len(path)))
 m.path(path,r,col,k)

def cable(m,a,b,r,col=GOLD):
 tube(m,np.array([a,b]),r,col,0,5)

def thread(m,path,r,c=INK,tip=.27,trim=GOLD,sign=1):
 path=arr(path);t=np.linspace(0.,1.,len(path))
 a=np.gradient(path,axis=0)
 p=unit(np.cross(a,[.01,.048,1.]))
 w=(1.+(tip-1.)*t)
 s=r*w
 m.path(path,s,c,8)
 m.path(path+p*(s*.86*sign)[:,None]+np.array([0.,0.,-.27*r]),s*.29,trim,5)

def strip(m,f,u,v,c,facet=False):
 U=u[:,None];V=v[None,:]
 m.surface(f(U,V),c,1,U,V,facet=facet)
def droplet(m,p,s,col=JASPER,a=0.):
 r=rz(a)
 m.gem(arr(p)+arr([0.,0.,.021*s]),(.151*s,.277*s,.11*s),GOLD,9,R=r)
 m.gem(arr(p)+arr([0.,0.,-.017*s]),(.117*s,.226*s,.136*s),col,9,R=r)
def pet(u,v):
 a=np.clip(u,0.,1.)
 l=np.maximum(.0,np.sin(pi*a**1.297))**.548
 w=.012+(.983+1.19*a)*l*1.58
 x=.516+6.929*a-.351*l*v*v+.21*a*l*v
 y=(.572*a**1.55-.161*np.sin(a*4.3))+w*v
 z=.171+.875*np.sin(4.337*a)-.421*a-(.67*v*v-.374*v)*l-.19*np.sin(2.5*v+a*5.33)*l
 return stack(x,y,z)
def tepal():
 m=Mesh()
 U=np.linspace(.002,.999,44)
 # Copper-foil spine, bevelled edges and two narrow rims.
 strip(m,pet,U,np.linspace(-1.,1.,26),MICA)
 for s in (-1.,1.):
  a=pet(U,s)
  m.path(a,.079*(.701+.389*np.sin(pi*U)),INK,8)
  m.path(a-[0,0,.056],.023,GOLD,5)
  m.path(a+[0,0,.051],.015,GOLD,5)
  m.path(pet(U,.927*s)-[0,0,.016],.026,GOLD,5)
  m.path(pet(U,.823*s)+[0,0,.007],.037,INK,5)
  m.path(pet(U,.776*s)+[0,0,.007],.017,GOLD,5)
  for i,base in enumerate([.026,.128,.288,.477,.592,.693]):
   k=np.linspace(0.,1.,23)
   u=base+(1.-base)*.671*k**1.22
   v=.82*(k+.162*np.sin(4.*k))*(1.-.21*k*k)
   a=pet(u,v*s)-[0,0,.014]
   thread(m,a,.063 if i==1 else .036,tip=.34,sign=s)
  for j,u0 in enumerate([.206,.331,.47,.608,.738,.844]):
   l=pet(u0,.875*s)-[0,0,.038]
   m.pearl(l,.052 if j%2 else .074,PEARL,7)
  for i in (0,1):
   a=np.linspace(0,pi*2.65,34)
   r=.187-.0189*a
   u=.666+.184*i+r*np.cos(a)*.45
   v=.47+r*np.sin(a)
   path=pet(u,v*s)-[0,0,.041]
   thread(m,path,.037,tip=.167,sign=-s)
   m.pearl(path[-1],.039,GOLD,6)
  # Main curvilinear cloisonne partitions.
  seg=np.linspace(.086,.911,28)
  path=pet(seg,s*.45*np.sin(3.812*(seg-.086)))-[0,0,.022]
  thread(m,path,.045,tip=.877)
  m.path(pet(U,s*.121*np.maximum(0.,np.sin(pi*U)))-[0,0,.018],.021,GOLD,5)
 thread(m,pet(U,0.),.073,tip=.642)
 droplet(m,pet(.827,0.)-[0,0,.067],1.703,ROUGE,-pi*.5)
 droplet(m,pet(.311,.0)-[0,0,.059],1.254,GARNET,-pi*.5)
 m.pearl(pet(.623,.0)-[0,0,.084],.091,PEARL,7)
 return m.done()

def blade(u,v):
 # Open iron wing, projected beyond the confines of the glass.
 a=np.clip(u,0.,1.)
 w=.012+(1.42-.763*a)*np.sin(pi*a)**.63
 x=.728+10.647*a+.418*w*v
 y=1.297*np.sin(3.77*a)-1.116*a+v*w
 z=.682+1.044*np.sin(4.372*a)+.346*w*v
 return stack(x,y,z)
def spear():
 m=Mesh()
 L=np.linspace(0,1,36)
 thread(m,blade(L,.0),.141,tip=.38)
 for s in (-1.,1.):
  U=np.linspace(.002,.966,37)
  seq=blade(U,s)
  thread(m,seq,.09,tip=.192,sign=s)
  m.path(blade(U,s*.883),.021,GOLD,5)
  a=np.linspace(.0,pi*2.52,26)
  for n in range(4):
   v=(.422+.312*np.sin(a)*(1.-a/9.45))
   u=.344+n*.151+.062*np.cos(a)*(1.-a/9.45)
   p=blade(u,s*v)
   thread(m,p,.026,tip=.24,sign=s)
   m.pearl(p[-1],.042,PEARL,7)
  strip(m,blade,U,np.linspace(0.,.268*s,4),BLUET)
 for j,u in enumerate([.416,.594,.735,.891]):
  droplet(m,blade(u,0.)-[0,0,.136],1.04-j*.109,ROUGE,-1.33)
 # Leading tip is a pointed golden nib.
 m.gem(blade(1.,.0),(.121,.554,.129),GOLD,7,rz(-1.74))
 return m.done()

def wing(u,v):
 a=np.clip(u,0.,1.)
 b=np.sin(pi*a)
 # From the flower's flank, sweeping back towards a suspended anchor point.
 x=.744+9.54*b**.892-1.78*a+.416*np.sin(2.91*a)
 z=1.629+10.64*a-2.91*np.sin(TAU*a+.246)
 y=1.223*np.sin(5.61*a)-.669+v*(.031+(2.031-a)*b**.613)
 return stack(x+.358*v*b,y,z-.397*v*b)
def brace():
 m=Mesh()
 U=np.linspace(.002,.998,58)
 b=np.sin(pi*U)
 for s in (-1.,1.):
  p=wing(U,s)
  m.path(p,.059+.076*b,INK,8)
  m.path(p+[0,0,-.097],.026,GOLD,5)
  m.path(p+[.027,0,.078],.029,GOLD,5)
  m.path(wing(U,s*.802),.039,AMBER,5)
  strip(m,wing,U,np.linspace(.793*s,.983*s,4),BLUET)
  for i in range(5):
   a=np.linspace(0.,1.,16)
   o=.176+i*.135
   v=.803*a
   u=o-.122*np.sin(pi*a)+.051*a
   p=wing(u,s*v)
   m.path(p,.053,INK,6)
   m.path(p+[.033,0.,0.],.021,GOLD,5)
   m.pearl(p[-1],.124,AMBER,7)
   droplet(m,wing(o,.0)-[0,0,.063],1.327,GARNET)
 m.path(wing(U,0.),.069+.083*b,JASPER,8)
 m.path(wing(U,0.)-[0,0,.141],.042,GOLD,6)
 m.path(wing(U,.107),.044,INK,5)
 return m.done()

def truss():
 m=Mesh()
 # Hanging finial and hollow, fluted stem.
 m.lathe((0,0,0),[(-.318,.001),(-.218,.23),(.0,.402),(.2,.47),(.417,.256),(.55,.218),(1.283,.189),(1.48,.368),(1.603,.335),(1.884,.828),(1.921,.911),(2.113,.632),(2.43,.805),(2.579,.684),(2.789,.222),(3.567,.208),(3.622,.301),(3.749,.132),(4.388,.0)],INK,18,flute=.122)
 for b,r in ((.46,.337),(1.5,.422),(1.88,.926),(2.077,.789),(2.378,.879),(2.58,.694),(3.579,.338)):
  m.lathe((0,b,0),[(-.07,r*.81),(-.043,r),(.022,r),(.06,r*.84)],GOLD,18)
 for i in range(6):
  a=i*TAU/6.
  p=np.array([cos(a),0,sin(a)])
  q=p*.693+[0,2.208,0]
  m.gem(q,(.267,.786,.267),AMBER,7,ry(-a))
  q=p*.728+[0,1.768,0]
  cable(m,q,q-[0,.634,0],.017)
  m.gem(q-[0,.826,0],(.109,.253,.109),GARNET,7)
 m.gem((0,-.483,0),(.223,.87,.223),GARNET,8)
 return m.done()

def crown():
 m=Mesh()
 m.lathe((0,0,0),[(-.116,.225),(.002,.716),(.141,1.169),(.412,1.172),(.475,1.352),(.579,1.361),(.632,1.045),(.882,.824),(1.22,.552),(1.61,.371),(2.77,.051)],INK,36,R=rx(pi*.5),flute=.063)
 m.wheel([0,0,.018],.911,.072,GOLD,n=56)
 m.wheel([0,0,-.133],.804,.038,AMBER,n=57)
 m.wheel([0,0,.274],1.176,.042,GOLD,n=57)
 for i in range(21):
  a=TAU*i/21.
  pt=[.988*cos(a),.988*sin(a),.061]
  m.pearl(pt,.084,PEARL,7)
  p=bez([.622*cos(a),.622*sin(a),.104],[1.447*cos(a),1.447*sin(a),.42],[.83*cos(a-.159),.83*sin(a-.159),-.73],[1.278*cos(a-.174),1.278*sin(a-.174),-.42],n=12)
  tube(m,p,.022,GOLD,.165,5)
  m.pearl(p[-1],.051,PEARL,7)
 m.pearl([0,0,-.154],(.794,.794,.707),JET,28)
 return m.done()

def lance():
 m=Mesh()
 u=np.linspace(.001,.997,24)
 def frond(u,v):
  q=np.sin(u*pi)**.686
  return stack(.61+2.83*u-.419*q*v*v,.701*q*v+.35*u**1.476,-.258-1.328*u-.83*np.sin(u*3.368)+.31*q*v*v)
 strip(m,frond,u,np.linspace(-1.,1.,13),FLAME)
 for s in (-1.,1.):
  m.path(frond(u,s),.033,GOLD,5)
  m.path(frond(u,s*.822),.018,INK,5)
  m.path(frond(u,s*np.sin(u*pi)*.415),.017,AMBER,5)
 thread(m,frond(u,0.),.056,tip=.128)
 droplet(m,frond(.7,.0)-[0,0,.037],1.15,JASPER,-pi/2)
 return m.done()

def seed():
 m=Mesh()
 U=np.linspace(.001,.999,7)
 strip(m,lambda u,v:stack(np.sin(u*pi)**.649*v*.388,u-.5,.294*u*u-.17*v*v),U,np.linspace(-1.,1.,5),FLAKE)
 return m.done()


def arch():
 m=Mesh()
 # Offset lintels with verre églomisé columns. The shaft is hollow.
 for i in [0,1,2,3]:
  a=pi*.5*i
  R=ry(a)
  path=bez([.317,-1.891,0],[.583,-1.441,.317],[.273,.883,.189],[.286,1.436,0],n=15)@R.T
  m.path(path,.113,JASPER,7)
  m.path(path@ry(.313).T,.046,GOLD,5)
  arc=bez([.243,-2.113,0],[1.729,-1.164,0],[2.712,-.116,0],[.36,1.139,0],n=24)@R.T
  thread(m,arc,.061,INK,.625)
  m.gem(arr([.481,-.539,0])@R.T,(.118,.741,.103),AMBER,7,R=R)
  tube(m,bez([.607,-2.221,0],[.89,-1.028,0],[1.274,.191,0],[.271,2.81,0],n=18)@R.T,.04,GOLD,.15)
  pet=bez([.211,1.687,0],[1.247,2.24,.0],[.599,2.811,.0],[.044,3.271,0],n=18)@R.T
  thread(m,pet,.077,INK,.287)
  m.path(pet@ry(.213).T,.023,AMBER,6)
 m.lathe((0,0,0),[(-2.611,.121),(-2.416,.394),(-2.289,.524),(-2.072,.581),(-1.996,.566),(-1.886,.249),(-1.836,.078),(.945,.129),(1.126,.334),(1.291,.559),(1.478,.564),(1.781,.171),(2.873,.043),(3.26,.151),(3.29,.023)],INK,16,flute=.133)
 for b,r in ((-2.42,.539),(-2.223,.663),(-1.963,.558),(-1.841,.329),(.889,.312),(1.297,.669),(1.591,.514),(3.26,.231)):
  m.lathe((0,b,0),[(-.07,r*.821),(-.019,r),(.041,r),(.071,r*.821)],GOLD,12)
  if r>.491:m.lathe((0,b-.073,0),[(-.046,r*.943),(.03,r*.994)],MILK,12)
 m.gem([0,2.358,0],(.394,.777,.397),MINT,9)
 m.pearl([0,3.38,0],.138,PEARL,8)
 m.pearl([0,-2.746,0],.271,AMBER,9)
 m.gem([0,-3.847,0],(.287,.571,.287),GARNET,9)
 m.gem([0,-4.983,0],(.131,.388,.131),MINT,7)
 cable(m,(0,-2.516,0),(0,-5.117,0),.036)
 return m.done()
def archlet():
 m=Mesh()
 for s in (-1.,1.):
  e=bez([s*2.668,-1.862,0],[s*2.581,1.415,0],[s*1.149,.531,0],[0,2.854,0],n=37)
  thread(m,e,.153,INK,.571)
  m.path(e-[0,.246,0],.069,GOLD,6)
  m.path(e-[0,.359,0],.116,INK,7)
  m.path(e+[0,.353,0],.057,GOLD,5)
  m.path(e+[0,.781,0],.037,JASPER,5)
  P=np.concatenate([(e[5:34]+[0,.369,0])[:,None,:],(e[5:34]+[0,.753,0])[:,None,:]],axis=1)
  m.surface(P,BLUET,u=np.linspace(0,1,len(P))[:,None],v=np.linspace(0,1,2)[None,:])
  k=np.linspace(0,1,38)
  c=.769*(1.-k**.829)
  m.path(stack(s*(1.427+c*np.cos(k*TAU*1.646)),.36+1.199*c*np.sin(k*TAU*1.646),.038),.065,INK,6)
  m.pearl((s*1.427,.36,.051),.131,AMBER,7)
  droplet(m,(s*2.672,-.721,0),2.136,GARNET)
 cable(m,(0,2.636,0),(0,1.127,0),.039)
 droplet(m,(0,.864,0),1.852,GARNET)
 m.gem([0,2.82,0],(.238,.611,.247),INK,6)
 return m.done()
def leaf():
 # Root hinge is at the arch column. A silk-red blade opens on each note.
 m=Mesh()
 def panel(a,w):
  v=np.sin(pi*a)**.62
  return stack(4.171*a-.125*v*w*w,v*w*(1.048-.427*a)-.338*a,.467*v+.137*v*w**2)
 u=np.linspace(.001,.999,27)
 strip(m,panel,u,np.linspace(-1.,1.,11),SKIRT)
 for sn in [-1.,1.]:
  thread(m,panel(u,sn),.056,tip=.467)
  m.path(panel(u,.778*sn),.019,AMBER,5)
  m.path(panel(u,.418*sn*np.sin(u*pi)),.026,GOLD,5)
  p=panel(u,sn*.697*np.sin(2.618*u))
  m.path(p,.032,INK,6)
 m.path(panel(u,0.)+[0.,0.,-.019],.029,GOLD,6)
 droplet(m,panel(.644,0.)-[.0,.0,.053],1.142,BLUET,pi*.5)
 return m.done()

@lru_cache(maxsize=1)
def assets():
 return {k.__name__:k() for k in [tepal,spear,brace,truss,crown,lance,seed,arch,archlet,leaf]}
