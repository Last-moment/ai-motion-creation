"""Limestone and carved rose work. Mesh filenames are private to this reel."""
from frame import *
from functools import lru_cache
LIME=1;STONE=2;GILT=3;GLAZE=4;BRASS=5;VEIN=6;TILE=7;OBSIDIAN=8;GARLAND=9
PETAL=10;RED=11;POLLEN=12;STALK=13;LEAF=14;SILK=15;ROSE=16;PRISM=17;PINK=18;CHALK=19
def chip(m,p,size,col=LIME,b=.03,r=None,seed=0,ao=1.):
 # Stone with a random clipped octagonal profile and narrow bevels cut into each face.
 sx,sy,sz=arr(size)*.5
 b=min(.414*min(sx,sy,sz),b)
 q=random.Random(53171+seed)
 bd=np.array([q.uniform(.6,2.19) if seed else 1.25 for i in range(8)])*b
 x=arr([-sx+bd[0],sx-bd[1],sx,sx,sx-bd[2],-sx+bd[3],-sx,-sx])
 z=arr([-sz,-sz,-sz+bd[4],sz-bd[5],sz,sz,sz-bd[6],-sz+bd[7]])
 y=arr([-sy,-sy+b,sy-b,sy])[:,None]
 phi=arr([1.,0.,0.,1.])[:,None]
 pts=stack(x-phi*b*.791*np.sign(x),y,z-phi*b*.791*np.sign(z))
 if r is not None:pts=pts@r.T
 pts+=arr(p)
 m.face(pts[0],col,ao*.853)
 m.face(pts[3,::-1],col,ao)
 for k in range(3):
  a,c=pts[k],pts[k+1]
  m.face(np.stack([a,c,np.roll(c,-1,axis=0),np.roll(a,-1,axis=0)],axis=1),col,ao*(.873 if k==0 else .976 if k==1 else 1.029),arr([.0,.0,1.,1.]),arr([.0,1.,1.,.0]))
def plain():
 m=Mesh()
 m.box([0,0,0],[1,1,1],STONE)
 return m.done()
def brick(seed=1,kind=LIME,b=.051):
 m=Mesh();chip(m,[0,0,0],[1,1,1],kind,b,seed=seed)
 return m.done()
def rosette(m,p,w,r=None,depth=.127,col=LIME):
 p=arr(p);r=np.eye(3) if r is None else r
 for i in range(5):
  phi=TAU*i/5+.214
  a=np.linspace(.0,1.,8)[:,None];v=np.linspace(-1,1,6)[None,:]
  q=(np.sin(pi*a).clip(.0,1.)**.521+.004)
  x=.09+.88*a-.141*q*v*v
  y=q*v*.424+.083*a*a
  z=-(.067+q*(1.-.497*v*v))*depth-.011*a
  pts=stack(x,y,z)*w
  m.surface(pts@(r@rz(phi)).T+p,col,1.-.203*(1.-q))
 m.pearl(p+r@arr((0.,0.,-depth*.717*w)),.173*w,BRASS,8)
def pillar(broken=0):
 m=Mesh()
 for y,w,h,c in [(.111,1.982,.222,STONE),(.311,1.872,.178,LIME),(.829,1.639,.87,LIME),(1.29,1.792,.126,STONE),(1.427,1.711,.151,LIME)]:
  chip(m,(0.,y,0.),(w,h,w),c,.03,seed=broken)
 for i in range(4):
  R=ry(i*pi/2)
  v=R@arr((.0,.849,-.841))
  chip(m,v,(1.123,.374,.159),GLAZE,.024,R)
  rosette(m,v+R@arr((.0,.0,-.039)),.311,R,.39,LIME)
 # Fluted drums, interrupted by the old break line.
 ledges=[(1.493,.736),(1.533,.814),(1.611,.784),(1.691,.612),(1.762,.67),(1.803,.598),(1.911,.538)]
 m.lathe((0.,0.,0.),ledges,LIME,24)
 m.lathe((.0,1.69,.0),[(-.029,.668),(.04,.661)],BRASS,28)
 height={0:6.91,1:4.24,2:2.98}[broken]
 angles=np.linspace(.0,TAU,61)[None,:]
 u=np.linspace(.0,1.,8)[:,None]
 rad=(.549-.112*u)*(.906+.094*np.abs(np.cos(angles*5.))**5)
 off=.0 if not broken else (np.cos(angles+.218)+.384*np.sin(5.*angles)+.307*np.sin(2.*angles)+.116*np.cos(11.*angles))*(.426 if broken==1 else .238)
 y=1.911+(height-1.911)*u+off*u**4
 pts=stack(rad*np.cos(angles),y,rad*np.sin(angles))
 m.surface(pts,LIME,.741+.259*smn(.0,.171,u),angles/TAU,u)
 if broken:
  U=np.array([1.,.8,.01])[:,None]
  top=stack(pts[-1,:,0]*U,height+off*U+.082*(1.-U),pts[-1,:,2]*U)
  m.surface(top,STONE,facet=True)
  return m.done()
 m.lathe((0.,0.,0.),[(6.872,.411),(6.93,.529),(7.01,.528),(7.086,.402),(7.14,.64),(7.48,.846),(7.534,.691),(7.58,.858)],LIME,24,flute=.067)
 m.lathe((0.,0.,0.),[(7.051,.549),(7.101,.561),(7.16,.571)],GILT,24)
 chip(m,(0.,7.692,0.),(1.882,.289,1.882),LIME,.034,seed=113)
 chip(m,(0.,7.91,0.),(2.051,.18,2.051),STONE,.021,seed=77)
 for i in range(8):
  a=TAU*i/8;R=ry(a)
  Z=R@arr((.0,7.132,-.634))
  arc=bez([0.,-.229,.211],[0.,.352,-.364],[0.,.319,-.379],[0.,.341,-.189],n=12)@R.T+Z
  m.path(arc,np.linspace(.046,.104,len(arc)),LIME,6)
  m.pearl(arc[-1],.116,CHALK,7)
 return m.done()
def smn(a,b,x):
 y=np.clip((x-a)/(b-a),0,1)
 return y*y*(3-2*y)

def ogive(rad=4.,half=0):
 m=Mesh()
 # Pointed arch from two limestone halves, each built from separate voussoirs.
 def cornice(u,side,dr=0.,z=0.):
  u=arr(u)
  phi=u*1.2451
  x=(rad+1.84+dr)*np.cos(phi)-1.84
  y=(rad+1.84+dr)*np.sin(phi)
  return stack(side*x,y,z)
 for sn in [-1.,1.]:
  N=9
  lim=N if half==0 else 6 if sn==1. else 3
  for j in range(lim):
   f0=j/N+.00153;f1=(j+1)/N-.00153
   u=np.linspace(f0,f1,4)
   x=[(-.27,-.286),(-.23,-.321),(.391,-.321),(.439,-.391),(.552,-.391),(.571,-.31),(.591,.31),(.541,.347),(-.234,.347),(-.27,.286),(-.27,-.286)]
   p=np.array([cornice(u,sn,l,z) for l,z in x])
   m.surface(p,LIME,.936,facet=True);m.face(p[:-1,0],STONE,.857);m.face(p[:-1,-1],STONE,.914)
  k=np.linspace(.001,lim/N-.002,32)
  for a,r,z,c in [(-.091,.089,-.319,LIME),(.021,.023,-.351,BRASS),(.246,.042,-.332,GILT),(.363,.063,-.355,CHALK),(.46,.071,.361,LIME)]:
   m.path(cornice(k,sn,a,z),r,c,7)
  for j in range(lim):
   u=(j+.5)/N
   m.gem(cornice(u,sn,.124,-.318),(.074,.136,.089),GLAZE,5,rz(sn*1.245*u))
  if not half:
   # A smaller cusped line decorates the intrados.
   k=np.linspace(.048,.958,52)
   q=smn(.045,.317,k)*smn(.931,.731,k)
   r=-.221-.616*q
   m.path(cornice(k,sn,r,-.211),.081,LIME,6)
   m.path(cornice(k,sn,r-.081,-.222),.025,BRASS,5)
  else:
   e=lim/N;u=np.linspace(e,e+.042,5)
   m.path(cornice(u,sn,.151,-.298),.073,STONE,6)
 if not half:
  chip(m,(0.,5.594,0.),(.791,1.12,.924),LIME,.096,seed=7)
  rosette(m,(.0,5.521,-.457),.344,depth=.313,col=GLAZE)
  m.gem((0.,6.55,-.077),(.349,.679,.222),BRASS,5)
 return m.done()

def finial():
 m=Mesh()
 for y,s,h,c in [(.094,1.153,.187,LIME),(.512,.911,.667,STONE),(.879,.979,.136,LIME),(1.069,1.171,.227,CHALK)]:
  chip(m,(0.,y,0.),(s,h,s),c,.029)
 m.lathe((0,0,0),[(1.16,.471),(1.281,.334),(1.404,.412),(1.546,.352),(3.297,.282),(3.407,.337),(3.469,.347),(3.544,.189),(4.869,.012)],LIME,14,flute=.09)
 for i in range(4):
  r=ry(pi*.5*i)
  z=r@arr((.0,1.58,-.451))
  p=bez((.0,-.513,-.171),(.0,.69,.147),(.0,1.879,.034),(.0,2.826,.291),n=16)
  m.path(p@r.T+z,.064,LIME,5)
  m.gem(z+r@arr((.0,.212,.061)),(.134,.621,.129),GLAZE,6,R=r)
 m.pearl((0.,3.662,0.),.296,GILT,9)
 return m.done()

def relief():
 m=Mesh()
 chip(m,(0,0,0),(3.987,.966,.641),LIME,.048,seed=13)
 for s in [-1.,1.]:
  chip(m,(.0,.424*s,-.013),(3.986,.157,.93),CHALK,.032)
  m.box((.0,.298*s,-.337),(3.928,.031,.041),GILT)
  for half in [-1.,1.]:
   p=bez([half*.183,s*.021,-.356],[half*.866,s*.479,-.343],[half*1.033,-.473*s,-.341],[half*1.833,.072*s,-.336],n=22)
   m.path(p,.042,CHALK,5)
   m.path(p-[.0,.039*s,-.011],.014,BRASS,5)
  for i in [-1,1]:m.gem((1.839*i,.0,-.337),(.136,.226,.089),GLAZE,6)
 rosette(m,(0.,0.,-.343),.343,depth=.544,col=CHALK)
 return m.done()

def rail():
 m=Mesh()
 chip(m,(0.,.071,0.),(3.992,.142,.548),LIME,.03)
 chip(m,(0.,1.297,0.),(3.978,.181,.532),LIME,.021)
 chip(m,(0.,1.162,0.),(3.981,.099,.379),STONE,.014)
 m.box((0.,1.23,-.261),(3.958,.022,.026),GILT)
 for i in range(8):
  x=(i-3.5)*.501
  if i==0:
   chip(m,(x,.69,0.),(.443,1.371,.446),LIME,.029)
   m.gem((x,.667,-.215),(.111,.338,.076),GLAZE,5)
  else:
   m.lathe((x,0,0),[(.128,.179),(.232,.178),(.279,.113),(.44,.123),(.535,.18),(.68,.11),(.858,.067),(.974,.124),(1.041,.138),(1.119,.153)],LIME,8)
 return m.done()

def bloom(lod=False):
 m=Mesh()
 u=np.linspace(.012,1.,6 if lod else 22)[:,None]
 v=np.linspace(-1.,1.,6 if lod else 18)[None,:]
 rg=np.sin(np.pi*u)**.621+.008
 for n in range(5):
  a=TAU*n/5-.071+.047*sin(n*2.26)
  x=.054+.93*u-.087*rg*v*v-.076*np.exp(-(4.7*v)**2)*u**2+.014*np.sin(v*12.31+n)*u**4
  z=rg*v*(.451+.221*u)
  y=.013+.224*u+.081*np.cos(4.61*u+n)*u+.123*rg*v*v+.167*rg*v+.011*np.cos(v*19.472+u*3.57+n)*u*u
  pts=stack(x,y,z)@ry(a).T
  m.surface(pts,PETAL,.81+.19*u,u,v)
 m.pearl((0.,.103,0.),(.207,.127,.207),STALK,7)
 if not lod:
  # A tiny jade spiral, like the point of light at the centre of Saya's quince flower.
  a=np.linspace(.031,TAU*2.37,69)
  rr=np.linspace(.003,.129,69)
  m.pearl((.0,.239,.0),(.128,.031,.128),STALK,14)
  m.wheel((.0,.269,.0),.129,.0081,GILT,39,5,R=rx(pi*.5))
  m.path(stack(rr*np.cos(a),.273,rr*np.sin(a)),.0067,GLAZE,5)
  m.pearl((.0,.276,.0),(.034,.011,.034),GLAZE,8)
 for i in range(6 if lod else 26):
  a=i*2.399963
  r=.141+.091*(i/26.)**.641
  p=np.array([r*cos(a),.262+.048*sin(i*1.376),r*sin(a)])
  m.path([(.0,.061,.0),p],.012,BRASS,4)
  m.pearl(p,.019,POLLEN,6)
 return m.done()

def petal():
 m=Mesh()
 u=np.linspace(.001,.999,8)[:,None]
 v=np.linspace(-1.,1.,7)[None,:]
 m.surface(stack(np.sin(u*pi)**.571*v*.369,u-.5,.143*u*u-.142*v*v+.061*v),RED,1,u,v)
 return m.done()
def leaves():
 m=Mesh()
 u=np.linspace(.001,.999,11)[:,None];v=np.linspace(-1.,1.,7)[None,:]
 for i in range(4):
  a=i*1.571+.086*i
  p=stack(.991*u,-.162*u+.194*np.sin(pi*u)+v*v*.079+.087*v,np.sin(pi*u)**.714*v*.294)
  p=p@(ry(a)@rz(-.183+.356*sin(i*2.6))).T
  m.surface(p,LEAF,.81+.19*u,u,v)
  m.path(p[:,3,:],.013,STALK,4)
 return m.done()
def cloth():
 m=Mesh()
 u=np.linspace(0,1,46)[:,None];v=np.linspace(-1,1,44)[None,:]
 tail=(.037*np.cos(v*5.76)+.059*np.abs(v))+.017*np.sin(v*26.37)+.023*np.sin(v*41.22)+.069*np.exp(-204.*(v+.22)**2)
 p=stack(.499*v,-u+u**7*tail,.0)
 m.surface(p,SILK,1,u,v)
 return m.done()


def armature():
 # A pair of rods and hinged scallops at the head of each standard.
 m=Mesh()
 m.path([(-.607,.0,.0),(.607,.0,.0)],.029,BRASS,7)
 for k in (-1.,1.):
  m.gem((.632*k,.0,.0),(.053,.057,.053),GILT,7)
  m.path([(.561*k,.0,.0),(.561*k,.149,.311),(.561*k,.161,.529)],.024,BRASS,5)
  m.path([(.003,.202,.0),(.574*k,.0,.0)],.014,GILT,5)
  m.pearl((.571*k,.0,.0),.046,BRASS,5)
 m.gem((.0,.163,.0),(.083,.125,.063),GILT,7)
 return m.done()

def lancet():
 # An inset pair of tall lancet windows with narrow tracery.
 m=Mesh()
 p=(-1.,1.)
 def point(x,y,z,h,w,s):
  return bez([x+s*w,y,z],[x+s*w,y+h*.355,z],[x+s*w*.684,y+h*.74,z],[x,y+h,z],n=16)
 for side in p:
  x=side*.628
  # top, lower molding, relief tracks and the deep reveal
  chip(m,(x,.097,.0),(1.193,.207,.473),CHALK)
  chip(m,(x,.272,.0),(1.137,.151,.406),STONE)
  chip(m,(x,1.937,.0),(1.064,3.232,.198),OBSIDIAN)
  chip(m,(x,2.123,-.05),(.839,3.687,.185),GLAZE)
  m.gem((x,3.81,.0),(.552,.814,.119),GLAZE,8)
  for sn in p:
   arc=point(x,3.683,-.133,.864,.534,sn)
   shaft=arr([[x+.534*sn,.234,-.133]])
   line=np.concatenate([shaft,arc],axis=0)
   m.path(line,.084,LIME,8)
   m.path(line+[sn*.09,.0,.0],.025,GILT,5)
   m.path(line-[sn*.104,.0,.039],.023,CHALK,5)
   m.path([(x,.249,-.184),(x,3.481,-.189)],.029,GILT,4)
   a=point(x+sn*.196,3.142,-.179,.349,.196,sn)
   b=point(x+sn*.196,3.142,-.179,.349,.196,-sn)
   m.path(np.concatenate([a,b[::-1]],axis=0),.024,LIME,5)
   m.path([(x,.951,-.247),(x+sn*.378,1.853,-.204),(x,2.872,-.222)],.019,BRASS,5)
  rosette(m,(x,3.789,-.143),.211,depth=.358,col=CHALK)
  m.gem((x,1.855,-.186),(.108,.412,.082),BRASS,6)
 # The crocket and the flower are nested in a single stone cap.
 for sn in p:
  arc=point(.0,3.621,-.041,2.071,1.286,sn)
  m.path(arc,.129,LIME,7)
  m.path(arc+[sn*.047,.029,-.117],.027,GILT,6)
  m.path([(sn*1.302,.251,.0),(sn*1.302,3.627,-.02)],.119,CHALK,8)
  chip(m,(sn*1.29,3.552,-.022),(.417,.149,.442),STONE,.021)
  m.gem((sn*1.29,3.748,-.022),(.176,.436,.171),LIME,5)
  m.path(bez([sn*1.196,3.738,-.091],[sn*.795,4.636,-.113],[sn*.527,4.279,-.109],[sn*.371,4.567,-.134],n=13),.046,LIME,5)
 m.wheel((.0,4.635,.0),.521,.089,LIME,44,6)
 m.wheel((.0,4.635,-.076),.479,.029,BRASS,36,5)
 rosette(m,(.0,4.635,-.058),.469,depth=.37,col=CHALK)
 m.gem((.0,5.734,.0),(.154,.378,.187),BRASS,5)
 return m.done()

def corbel():
 # Stone fan vault with a perforated spandrel.
 m=Mesh()
 chip(m,(.0,.0,.0),(.829,.554,.873),LIME,.091,seed=114)
 chip(m,(.0,.314,.0),(.931,.148,.968),STONE,.079,seed=45)
 for i in (-1.,1.):
  a=bez([i*.109,.139,.0],[i*.491,1.161,.0],[i*1.331,1.948,.0],[i*2.113,2.304,.0],n=23)
  b=bez([i*.086,.196,.0],[i*.127,1.631,.0],[i*.321,1.974,.0],[i*.941,2.308,.0],n=23)
  for line in [a,b]:
   m.path(line,np.linspace(.177,.084,23),LIME,7)
   m.path(line-[.0,.016,.103],.027,GILT,5)
  m.wheel((i*.923,1.821,-.007),.281,.073,STONE,24,6)
  chip(m,(i*1.081,2.397,.0),(2.157,.228,.724),CHALK,.021)
  chip(m,(i*1.081,2.509,.0),(2.162,.087,.791),GILT,.013)
 m.path([(.0,.123,.0),(.0,2.295,.0)],.137,LIME,7)
 m.gem((.0,1.448,-.119),(.174,.591,.211),GLAZE,7)
 rosette(m,(0.,.0,-.524),.286,depth=.376,col=LIME)
 return m.done()

def spore():
 m=Mesh()
 m.gem((0.,0.,0.),(.501,.56,.419),PRISM,4)
 return m.done()

def shard():
 # Chips at the broken end of each course. Uneven, blunt limestone.
 m=Mesh()
 u=np.arange(7)*TAU/7
 r=.487+.083*np.sin(u*2.71)
 x=np.cos(u)*r;y=np.sin(u*.89+.027)*.161;z=np.sin(u)*r
 a=stack(x*.881+.016,-.282+y*.187,z*.643)
 b=stack(x,.023+y*.371,z)
 c=stack(x*.889-.014,.193+y,z*.691)
 m.face(a[::-1],STONE,.817);m.face(c,LIME,1.)
 for v,w in [(a,b),(b,c)]:
  m.face(np.stack((v,w,np.roll(w,-1,axis=0),np.roll(v,-1,axis=0)),axis=1),STONE,.971)
 return m.done()

@lru_cache(maxsize=1)
def library():
 items={f.__name__:f() for f in (plain,pillar,ogive,finial,relief,rail,bloom,leaves,petal,cloth,armature,lancet,corbel,shard,spore)}
 items.update(stub=pillar(1),base=pillar(2),broken=ogive(half=1),farflower=bloom(True))
 for j,c in enumerate([LIME,STONE,CHALK,GILT,GLAZE,TILE,OBSIDIAN,VEIN]):
  items['stone'+str(j)]=brick(57+j,c,.051 if j!=5 else .018)
 return items
