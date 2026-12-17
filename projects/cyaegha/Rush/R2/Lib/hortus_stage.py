"""Herbarium in the wind. Y is up. Units are metres. All leaves have a central fold."""
from geometry import *
from functools import lru_cache
from frame import curve,sm,mix,rx,ry,rz,shift,camera
from random import Random
# geometry tag doubles as the material index
BARK=0;LEAF=1;PETAL=2;POLLEN=3;FILM=4;AN=5;TENDRIL=6;ROSE=7;PAGE=8;COVER=9;CLOTH=10;TORN=11;PAPER=12;CORD=13;BEAD=14;VEIL=15;STEM=16;NOTE=17;FAR=18
def route(h):
 x=curve(h,(-55.,-.24,.0),(12.,.018,.014),(72.,2.943,.034),(131.,1.665,-.068),(193.,-3.236,-.041),
   (252.,-2.712,.045),(305.,1.646,.081),(362.,3.271,-.024),(414.,-.66,-.083),(461.,-2.195,.019),
   (534.,.05,.023),(576.,.0,.0),(666.,.0,.0))
 y=curve(h,(-55.,1.72,.0),(0.,1.641,.023),(49.,3.648,.041),(95.,3.717,-.031),(147.,.326,-.027),
   (178.,.142,.016),(241.,2.93,.046),(275.,3.427,-.017),(345.,.35,-.036),(383.,.026,.028),
   (447.,4.13,.035),(498.,3.85,-.024),(576.,1.55,.0),(666.,1.55,.0))
 return arr((x,y,.133*h))
def optics(h):
 e=route(h)
 aim=route(h+41.)-e
 yaw=curve(h,(-52.,-.095,.0),(0.,-.081,.0011),(45.,.081,.004),(88.,-.01,-.007),(147.,-.091,.002),
   (180.,.133,.007),(215.,.156,-.003),(251.,-.216,-.007),(275.,-.552,.003),(305.,.074,.014),(365.,.127,-.008),
   (403.,-.121,.001),(454.,.241,-.007),(490.,-.069,-.003),(541.,.043,.0),(576.,0.,0.))
 pitch=curve(h,(-44.,.041,.0),(0.,-.02,-.002),(42.,-.096,-.001),(90.,.063,.003),(139.,.114,-.001),
   (177.,.014,-.003),(209.,.018,.002),(254.,.196,.003),(280.,.284,-.003),(316.,-.152,-.008),
   (370.,-.086,.0),(401.,.012,.003),(438.,.106,-.001),(492.,.069,-.005),(545.,-.071,.003),(576.,.0,.0))
 r=curve(h,(-55.,-.319,.005),(0.,.067,.009),(61.,.433,-.002),(97.,.107,-.015),(146.,-.761,-.009),
   (178.,-.661,.011),(226.,.144,.012),(262.,.21,-.004),(299.,-.239,-.021),(360.,-1.023,.009),
   (400.,.147,.053),(451.,1.046,-.017),(509.,-.342,-.021),(539.,-.284,.012),(576.,0.,.0))
 f=curve(h,(-55.,.81,.0),(0.,.621,-.001),(69.,.548,-.001),(144.,.496,.0),(199.,.61,.002),
   (250.,.717,.002),(278.,.682,-.004),(319.,.504,-.002),(393.,.537,.002),(471.,.658,.001),(576.,.692,.0))
 v=rz(r)@rx(pitch)@ry(-yaw)@camera(e,e+aim)
 focus=curve(h,(-55.,2.78,.0),(0.,4.246,.051),(51.,7.115,.021),(94.,6.17,-.012),(151.,4.682,-.033),
  (219.,8.869,.047),(272.,4.261,-.081),(285.,3.616,.004),(331.,7.437,.0),(388.,5.024,.0),(426.,6.019,.03),
  (472.,8.621,.0),(530.,6.864,-.082),(576.,1.38,-.133))
 return e,v,f,max(1.28,focus)
def net(u,v):
 return np.linspace(0.,1.,u)[:,None],np.linspace(-1.,1.,v)[None,:]
def blossom(rich):
 m=Mesh()
 x,v=net(18,14) if rich else net(10,7)
 for j in range(5):
  a=TAU*.2*j+.0487*sin(1.724*j)
  A=np.sin(pi*x**1.362)**.542
  w=A*(.494+.022*sin(j*8.31))
  s=x*(.854+.035*cos(j*4.132))+.091
  s=s*(1.-.089*v*v)-.052*np.exp(-((v+.051)*6.21)**2)*x**9
  t=v*w-(.161-.042*sin(a))*x*x+.049*x
  p=-.057-.309*x*x-.083*A+.147*x**6-.094*v*v*A+.157*v*A-.091*v*x
  p+=.021*np.sin(15.133*v+2.17*j+3.*x)*A*x-.071*sin(11.742*j)*x+.019*np.sin(4.*pi*x+j*.541)
  m.surface(stack(s,t,p)@rz(a).T,PETAL,.493+.369*x+.131*j*.25,x,v)
  if rich:
   m.path([(cos(a)*.067,sin(a)*.067,-.108),(cos(a)*.341,sin(a)*.341,-.217)],.0066,AN,4)
 n=33 if rich else 14
 for j in range(n):
  a=j*2.399963
  r=.139+.164*((j+.043)/n)**.69
  h=.297+.108*sin(7.613*j)
  ang=rz(a)
  q=arr([[.071,.0,-.084],[r*.58,.0,-h*.72],[r,.0,-h]])@ang.T
  m.path(q,.0063,AN,4)
  m.gem(q[-1],(.017,.034,.019) if rich else (.026,.029,.029),POLLEN,4,ang)
 m.pearl((.0,.0,-.121),(.147,.147,.083),FILM,11)
 return m.done()
def leaf():
 m=Mesh()
 u,v=net(16,7)
 arc=np.maximum(0.,np.sin(pi*u))**.758
 x=u+.011*np.cos(u*11.)
 y=.287*arc*v*(1.-.196*u)+.117*u*u
 z=.101*np.abs(v)*arc+.261*arc-.114*u-.196*u*v
 m.surface(stack(x,y,z),LEAF,.52+.45*u,u,v)
 m.path(stack(x[:,0],y[:,3],z[:,3]-.002),np.linspace(.014,.002,len(x)),STEM,4)
 return m.done()
def petal():
 m=Mesh()
 u,v=net(10,8)
 arc=np.maximum(0.,np.sin(pi*u**1.28))**.564
 p=stack(u-.49-.075*np.exp(-(v*4.39)**2)*u**9,.391*arc*v-.059*u*u,arc*.172+v*v*.077-.114*v*u)
 m.surface(p,ROSE,.82+.18*u,u,v)
 return m.done()
def curlicue():
 m=Mesh()
 a=np.linspace(.0,pi*1.75,43)
 c=stack(.386*(1.-cosn(a))*np.exp(-a*.164),.417*sinn(a)*np.exp(-a*.167)+.128*a,.049*sinn(a*1.7))
 m.path(c,np.linspace(.012,.002,len(c)),TENDRIL,6)
 for j in [15,22,29]:
  m.pearl(c[j],(.023,.023,.023),POLLEN,5)
 return m.done()
def paper(tag,n):
 m=Mesh()
 u,v=net(n,n+4)
 m.surface(stack(u,v*.5+.5,.0),tag,1.,u,v*.5+.5)
 return m.done()
def branching(seed,dense=True):
 # One real branch, smaller shoots, forked leaf clusters and five-petal blossoms.
 m=Mesh();rng=Random(seed)
 leaves=leaf();span=blossom(False);bud=curlicue()
 def sprig(p,q,l,r,level,roll):
  s=rng.uniform
  start,end=arr(p),arr(q)
  u=unit(end-start)
  v=unit(np.cross(u,arr([.176,0.,1.])))
  w=unit(np.cross(u,v))
  mid=(p+q)*.5+l*(v*s(-.143,.165)+w*s(-.159,.145))
  path=bez(p,mid+(q-p)*.193,mid-(q-p)*.133,q,n=17 if level==0 else 11)
  path+=sinn(np.linspace(.0,pi,len(path)))[:,None]*rng.uniform(.0,.07)*l*v
  m.path(path,np.linspace(r,r*.271,len(path)),BARK,8 if level==0 else 5)
  if level==0:
   for j in range(2):
    d=r*np.linspace(.94,.227,len(path))
    a=np.linspace(-.12+2.6*j,1.61+2.6*j,len(path))
    m.path(path+(v*cosn(a)[:,None]+w*sinn(a)[:,None])*d[:,None],.009,TENDRIL,5)
  if level<1:
   for i in range(3,len(path)-1,3):
    a=roll+i*2.647
    d=unit(.424*u+v*cos(a)+w*sin(a))
    length=l*s(.219,.442)
    sprig(path[i],path[i]+d*length,length,r*.354,level+1,a)
  for j in range(3,len(path),2 if level else 4):
   ph=j*2.397+roll
   for i in [0,1]:
    a=ph+i*2.19
    d=unit(v*cos(a)+w*sin(a)+.38*u)
    n=unit(np.cross(d,u));T=np.stack([d,unit(np.cross(n,d)),n],axis=-1)
    m.merge(leaves,trs(path[j],s(.28,.77),T@rx(s(-1.64,1.61))))
   if level==1 and s(0.,1.)<(.47 if dense else .242):
    a=ph+1.768
    center=path[j]+(v*cos(a)+w*sin(a))*s(.146,.246)
    m.path([path[j],center],.013,STEM,5)
    m.merge(span,trs(center,s(.164,.436),ry(s(-1.07,.991))@rx(s(-.938,.717))@rz(s(-pi,pi))),ao=s(.74,.986))
  if s(.0,1.)<.424:m.merge(bud,trs(q,s(.27,.47),rz(s(.0,6.))*1.))
 sprig(arr([.0,.0,.0]),arr([3.171,1.183,.27]),3.32,.076,0,rng.uniform(0.,6.28))
 return m.done()
def drape(tag):
 m=Mesh()
 u,v=net(81,13)
 m.surface(stack(u,v,.0),tag,1.,u,v)
 return m.done()
def plume():
 m=Mesh()
 for k in range(4):
  x,y=net(9,5)
  p=stack(.03*x+.186*x*x,.24*x,.12*x**.41*y)
  m.surface(p@ry(k*1.57).T,PETAL,.72+.261*x,x,y)
 return m.done()
def beads():
 m=Mesh();m.gem((0.,0.,0.),(.127,.17,.152),BEAD,6)
 return m.done()
@lru_cache(None)
def bundle():
 return {'small':bouquet(),'petal':petal(),'blossom':blossom(True),'sprig':branching(315), 'twig':branching(519,False),
   'fan':branching(346),'leaf':leaf(),'pearl':beads(),'flower':blossom(False),'page':paper(PAGE,14),
   'portrait':paper(COVER,43),'flag':paper(CLOTH,42),'carve':drape(TORN),'veil':drape(VEIL),
   'floss':drape(CORD),'tip':plume(),'flutter':paper(NOTE,7),'back':paper(FAR,5)}

def note(m,x=0.,y=0.,z=0.):m[3,:3]=[x,y,z];return m
def stencils():
 rng=Random(371927)
 r=rng.uniform
 table=defaultdict(list)
 def bind(k,x):table[k].append(x)
 # The trellis climbs either side of the first flight, parting over sunlit clearings.
 for j in range(-7,44):
  u=j*16.471
  e=route(u)
  for a in [-1.,1.]:
   angle=r(-.48,.31)+a*.17
   closed=sm(98.,5.,u)+.244*sm(116.,188.,u)
   cabin=sm(464.,647.,u)
   width=r(3.56,5.72)+4.28*sm(107.,247.,u)*sm(570.,492.,u)
   floor=-1.714+1.063*sin(u*.021+a*.3)
   y=e[1]-r(1.12,4.14)
   if a<0. and j in [0,2,3,9,10,15]:y=e[1]+r(1.71,2.812)
   if a>0. and j in [1,4,7,11,23]:y=e[1]+r(1.21,2.82)
   if y>e[1]:angle=-angle
   P=arr([e[0]+a*width,y,e[2]+r(-.42,.47)])
   crown=abs(y-e[1])<2.46
   # Direction of twigs relative to the empty core around the rail.
   az=(pi-angle if a>0. else angle)
   zturn=r(-.67,.86)
   rot0=rz(az)@ry(zturn)@rx(r(-1.11,1.11))
   length=min(.82+r(-.134,.222)+(width-4.)*.109,max(.42,(width-1.671)/2.993))*(.88 if crown else 1.05)
   s=j*4.811+a*2.47
   hue=sin(u*.077+2.77*a)*.24+r(-.23,.268)
   bind(('sprig','fan','twig')[(2*j+int(a))%3],note(trs(P,length,rot0),s,hue,.0))
   for i in range(6):
    p=P+rot0@arr((r(.13,2.484),r(-.364,1.024),r(-.42,.714)))*length
    k=r(.241,.637)*length
    if i==0 and j%3==0:k*=1.817
    if np.linalg.norm((p-e)[:2])<1.27:k*=.44
    R=ry(r(-.57,.81))@rx(r(-.664,1.022))@rz(r(-pi,pi))
    bind('blossom' if k>.52 else 'flower',note(trs(p,k,R),s+i,hue+r(-.133,.322)))
    for j1 in range(2):
     K=rz((1.+a)*1.571+r(-2.,.217)+j1*1.527)@ry(r(-.1,1.11))@rx(r(-.922,.624))
     bind('leaf',note(trs(p+[.0,.0,.176],k*r(1.671,2.638),K),s,hue))
   if j<12 or j%6==0:
    for k in range(3):
     p=arr((e[0]+a*r(1.746,7.432),floor-r(.177,1.637),e[2]+r(-.113,.262)))
     A=rz(r(-.78,1.261)+(.0 if a>0 else pi))@ry(r(-1.1,.71))@rx(r(-.633,.45))
     bind('twig',note(trs(p,r(.511,.934),A),s+k,r(-.202,.541)))
 # Scale breaks across the trellis. These flowers form the horizon and frame each view.
 for t,x,y,z,size,angle,tilt,dye in [
   (-17.,-.474,.31,4.231,2.187,1.13,.117,.419),
   (4.,.42,-.216,5.013,2.762,-.738,.33,.297),
   (33.,-.311,-.287,4.923,1.9,.419,-.164,-.138),
   (66.,-.544,.117,5.369,2.38,-.421,-.328,.266),
   (76.,.46,-.276,6.1,2.427,.744,.381,-.319),
   (113.,.44,.311,5.426,2.379,-1.926,.38,.152),
   (139.,-.32,.29,5.23,1.831,.324,-.417,.473),
   (185.,-.401,-.137,5.691,1.983,.764,.613,.321),
   (201.,.366,-.41,3.867,1.967,-.116,-.432,.207),
   (263.,.674,-.361,5.618,1.988,1.682,.823,-.277),
   (298.,-.452,.31,5.69,2.793,-.276,-.17,.281),
   (327.,.581,.13,4.63,1.628,-.978,.49,-.221),
   (378.,-.073,-.421,6.173,2.512,2.435,.46,.334),
   (436.,.361,.187,6.31,1.873,1.376,-.161,.131),
   (495.,-.532,-.119,5.17,2.25,1.022,-.511,-.432)]:
  E,V,f,_=optics(t)
  P=E+V.T@arr([x*z/f,y*z/f,z])
  A=V.T@rz(angle)@ry(tilt)@rx(.321*cos(t*.15))
  bind('blossom',note(trs(P,size,A),t,dye))
  for i in range(4):
   a=1.574*i+.328*t
   rot1=A@rz(a)@rx(.924*sin(.325*t+1.72*i))
   bind('leaf',note(trs(P+A@arr([.0,.0,.36]),size*r(1.1,1.718),rot1),t,dye))
   p=P+A@arr((cos(a)*size*.971,sin(a)*size*.877,size*.29))
   bind('blossom',note(trs(p,size*r(.246,.497),rot1),t+i,dye+.17*sin(i)))
 # Arcs of lace, not architecture. Long lines travel through the flower heads.
 for j in range(-1,10):
  u=j*72.+31.
  e=route(u)
  for i in range(3):
   a=2.399963*i+j*.967
   P=e+arr((cos(a)*3.41,sin(a)*2.86,.0))
   A=rz(a-1.73)@ry(.131*cos(a))@rx(.105*sin(a))
   spread=.373+(.18*i)
   bind('carve' if i==0 else 'veil' if i==1 else 'floss',note(trs(P,(1.,1.,15.36),A),i*13.131+j*.61,spread,[.217,.326,.031][i]))
   if i>0:bind('floss',note(trs(P+arr([.0,.18,.0]),(1.,1.,13.71),A),i*13.131+j*.611,spread*.917,.013))
 # Airborne sheets displaced around the visual centre.
 for j in range(176):
  h=r(-45.,653.)
  if h<183. or h<315. and j%5:continue
  e=route(h)
  a=r(-pi,pi)
  d=r(3.94,16.32)
  P=e+arr((d*cos(a),d*sin(a),r(-.461,.373)))
  R=rz(r(-pi,pi))@rx(r(-.816,.813))@ry(r(-1.32,1.31))
  z=r(.311,1.373)*(.59+.331*sm(165.,347.,h))
  bind('flutter',note(trs(P,(.718*z,z,.94*z),R),r(.0,41.),r(-1.,1.),r(.348,1.16)))
 # Printed book leaves suspended in a helix. The stems follow it, the pages turn in the gust.
 for i in range(38):
  h=287.+i*7.118
  e=route(h)
  a=h*.0417+.077*sin(i*1.074)
  d=3.877+.842*sin(.214*i)
  C=e+arr((d*cos(a),d*sin(a),.0))
  U=rz(a-.43*pi)@ry(.458*sin(i*.37))@rx(-.237+.257*sin(i*.133))
  span=1.92+.82*cos(i*.391)
  bind('page',note(trs(C,(.717*span,span,span),U),i*.0327,.796*sin(i*.226),.327))
  if i%3==0:
   for side in (-1.,1.):
    b=-a+.417*side
    r1=5.19+.69*cos(i*.875)
    E=e+arr((cos(b)*r1,sin(b)*r1,.07))
    Q=rz(b+.487*pi)@ry(.87*cos(b))@rx(.917)
    bind('page',note(trs(E,(1.77,2.462,2.462),Q),i*.314,.217*sin(i*.44),.69))
 return {k:np.stack(v) for k,v in table.items()}
def cloudsheets():
 rng=Random(10171);r=rng.uniform
 waves=[]
 for j in [3]:
  h0=417.
  for sn in [-1.,1.]:
   for i in range(18):
    a=-.137+sn*(.217+i*.137)+j*1.637
    h=h0+1.38*i
    span=r(4.,7.)
    R=rz(a-.641)@ry(.12+.021*i)@rx(-.71-.021*i)
    e=route(h)
    d=12.861+1.918*cos(a*.917)
    u=e+arr((cos(a)*d,sin(a)*d,0.))
    waves.append(note(trs(u,(.72*span,span,span),R),i*.897,.338,.47))
 return np.stack(waves)
def bouquet():
 m=Mesh()
 for j in range(5):
  u,v=net(6,4)
  arc=np.sin(u*pi)**.61
  p=stack(.681*u+.073,v*arc*.437,-.269*u*u+.058*v*u)
  m.surface(p@rz(1.256637*j).T,PETAL,.681+.311*u,u,v)
 m.pearl((.0,.0,-.044),(.124,.124,.063),POLLEN,5)
 return m.done()
def quilt():
 rng=Random(6299);r=rng.uniform
 items=[]
 for j in range(1833):
  z=r(-6.,97.)
  x=r(-22.,22.)+.86*cos(z*.413)
  y=-4.347+.54*sin(x*.6+z*.21)+1.216*cos(x*.139+z*.412)+.068*abs(x)
  b=ry(.871*sin(x+.217*z))@rx(.636+sin(z*.47))@rz(r(-pi,pi))
  sz=r(.434,1.436)
  items.append(note(trs((x,y,z),sz,b),x+z,r(-.46,.411)))
 return np.stack(items)
