"""The physical set. Each sandstone group has a hinge, a trigger and a destination.
No duplicate renders, caches or geometry files. Distances are in metres.
"""
from horizon_stone import *

class Ruins:
 def __init__(self):
  self.r=random.Random(518119)
  self.group=defaultdict(list)
  self.bud()
  self.causeway()
  self.district()
  self.lift()
  self.flight()
  self.east()
  self.adorn()
  self.wake()
  self.geometry=library()
  self.instances={}
  for key,items in self.group.items():
   data=np.asarray(items,'f4')
   verts,_=self.geometry[key]
   lo=verts[:,:3].min(axis=0)
   hi=verts[:,:3].max(axis=0)
   centre=.5*(lo+hi)
   radius=np.linalg.norm(.5*(hi-lo))
   M=data[:,:16].reshape((-1,4,4)).transpose(0,2,1)[:,:3,:]
   mid=M[:,:,:3]@centre+M[:,:,3]
   cap=radius*np.linalg.norm(M[:,:,:3],axis=1).max(axis=1)
   self.instances[key]=(data,mid,cap)
 def add(self,name,p,s=1.,r=0.,id=None,motion=None):
  A=trs(p,s,r)
  if id is None:id=self.r.random()
  if motion is None:motion=(1111.,90.,0.,0.,0.,0.,0.,0.,*p)
  self.group[name].append((*A.T.ravel(),*motion,id))
 def fly(self,p,h,d,xyz,angles):
  return (h,d,angles[0],angles[1],*xyz,angles[2],*p)
 def block(self,p,s,c=0,r=0.,m=None):
  self.add('stone'+str(c),p,s,r,motion=m)
 def flowering(self,p,s,angle=0.,fine=True,tint=.518):
  rand=self.r
  R=ry(angle)@rx(-.873+rand.uniform(-.18,.19))@rz(rand.random()*TAU)
  self.add('bloom' if fine else 'farflower',p,s,R,tint)
  self.add('leaves',arr(p)-[0.,s*.412,0.],s*1.284,ry(angle)@rz(rand.uniform(-.136,.145)),rand.random())
 def col(self,p,k=1.,q=0.,broke=0,finial=False,motion=None):
  R=ry(q)
  self.add(['pillar','stub','base'][broke],p,k,R,motion=motion)
  if finial and broke==0:
   self.add('finial',arr(p)+arr([0.,8.013*k,0.]),.976*k,R,motion=motion)
 def bud(self):
  r=self.r;B=self.block
  # The coping at the edge of a ruined gallery. Quince flowers grow out of its seams.
  for i in range(6):
   z=2.861*i+.023
   B((-10.21,8.774,z),(1.746,.552,2.861),0)
   B((-10.21,8.572,z),(1.837,.126,2.859),2)
   B((-10.21,8.432,z),(1.861,.041,2.859),3)
   B((-10.21,8.115,z),(1.691,.596,2.859),1)
   for sn in [-1.,1.]:
    B((-10.21+.729*sn,9.019,z),(.238,.182,2.861),2)
    B((-10.21+.651*sn,9.109,z),(.027,.019,2.861),3)
  # The first two flowers sit along the lens centreline at the cut.
  self.flowering((-10.206,9.203,1.399),.219,-.421,True,.746)
  self.group['leaves'][-1]=(*trs((-10.21,9.086,1.501),(.233,.119,.173),ry(-.612)).T.ravel(),*self.group['leaves'][-1][16:])
  self.group['bloom'][-1]=(*trs((-10.206,9.203,1.399),.219,ry(-.371)@rx(-1.217)@ry(.407)).T.ravel(),*self.group['bloom'][-1][16:])
  self.flowering((-9.986,9.142,1.873),.208,.131,True,.166)
  self.flowering((-10.529,9.166,1.147),.152,.121,True,.43)
  self.flowering((-9.721,9.1,1.049),.129,.476,True,.316)
  for j in range(85):
   z=r.uniform(.771,14.68);x=r.uniform(-10.773,-9.813)
   if z<2.06 and -10.43<x<-9.912:continue
   if 3.846<z<5.351 or 7.253<z<9.117 or 11.37<z<12.101:continue
   s=r.uniform(.078,.219)
   self.flowering((x,9.049+s*.49,z),s,r.uniform(-.711,.899),z<4.5,r.uniform(.083,.991))
  for j in range(89):
   p=(-10.26+r.uniform(-.611,.673),9.106,r.uniform(1.441,13.671))
   self.add('leaves',p,r.uniform(.104,.333),ry(r.uniform(0,TAU)),r.random())
  for j in range(2):
   x=-11.813 if j==0 else -8.17
   for k in range(5):
    z=k*4.-.159
    B((x,7.633,z),(3.584,.688,3.997),1)
    self.add('relief',(x+1.57,7.397,z),1.,ry(-pi*.5))
    if k<4:self.add('rail',(x+(-1.331 if j==0 else 1.331),8.026,z),1.,ry(-pi*.5))
  for k in range(3):
   for side in [-1.,1.]:
    x=-9.613+side*3.857
    z=8.03*k-.114
    self.col((x,6.819,z),1.01,.102,0 if side<0 or k==0 else k,True)
    if k<2 and side<0:self.add('ogive' if k==0 else 'broken',(x,14.921,z+4.02),1.,ry(pi*.5))
   if k==1:
    self.add('broken',(-9.613,14.896,7.918),.973)
    self.add('cloth',(-12.312,15.113,7.968),(1.277,5.933,1.431),ry(.416))
  # Force the eye to cross the surviving gold-edged carvings as it clears this ledge.
  for x,y,z,s in [(-10.785,8.763,6.307,.556),(-10.766,9.113,11.262,.557),(-8.172,7.615,13.414,.672)]:
   self.add('finial',(x,y,z),s)
  self.add('cloth',(-10.826,10.669,6.413),(.749,2.336,1.121),ry(.514))
  self.add('cloth',(-8.364,11.574,13.149),(1.087,3.928,1.372),ry(-.617))
 def causeway(self):
  R=ry(-pi*.5);r=self.r;B=self.block
  # A high causeway. The broken upper slabs begin to float on successive kicks.
  for k in range(12):
   z=13.+8.*k
   for sn in [-1.,1.]:
    x=sn*3.278
    if k<8:
     for tier in range(2):
      self.col((x,-15.172-tier*14.135,z),1.134,.0)
      self.add('ogive',(x,-6.13-tier*14.135,z+4.),(1.,.893,.883),R)
     self.add('relief',(x,-.612,z+1.993),1.,R)
     self.add('relief',(x,-.612,z+5.989),1.,R)
    if k<6:
     if (k,sn) not in [(2,-1.),(4,1.),(5,-1.),(0,1.)]:
      self.add('rail',(x,.017,z+1.984),1.,R)
     if (k,sn) not in [(3,1.),(5,-1.),(2,1.)]:
      self.add('rail',(x,.017,z+5.984),1.,R)
    if k in [2,3,5,6] and sn==1.:
     for j in range(13):
      p=(x-.312+r.uniform(-.27,.15),r.uniform(.08,.337),z+r.uniform(.77,4.03))
      self.flowering(p,r.uniform(.131,.218),r.random(),False,r.random())
   for i in range(4):
    for j in range(4):
     x=(j-1.5)*1.84;zz=z+2.*i+1.
     if zz<29. and (j==0 and i%3==0 or j==3 and i==3):continue
     if zz>63. and ((i+j+2*k)%6==0 or (zz>87 and j in [1,2])):continue
     p=(x,-.197,zz)
     a=.0;b=.0
     if zz>62.:
      a=r.uniform(-.033,.033)
      b=r.uniform(-.052,.052)
     fly=None
     if zz>=57. and (abs(x)>2.1 or zz>=68.):
      sn=1. if x>.0 else -1.
      delay=144.+(zz-57.)*.774+6.*(r.random()-.5)
      dx=sn*(3.5+6.8*r.random())
      dy=(11.45+r.uniform(.3,12.27))*(1. if abs(x)>1.999 else -.6)
      fly=self.fly(p,delay,r.uniform(53,74),(dx,dy,r.uniform(-2.41,4.181)),(r.uniform(-.771,.733),sn*r.uniform(.13,.481),-sn*r.uniform(1.35,3.12)))
     # The broken western end is still falling away when the camera looks down.
     if (zz,j) in [(16.,1),(18.,1),(18.,2),(20.,2),(22.,3),(22.,0),(24.,0),(56.,3)]:
      sign=1. if x>0. else -1.
      a=.381*sin(.33*zz)
      b=.414*sin(zz*2.131)
      fly=self.fly(p,24.+(zz-16.)*.871,47.,(sign*1.927,-5.61+1.718*sin(zz),2.116),(.812,-.441*sign,sign*1.27))
     B(p,(1.837,.394,1.997),5,rz(a)@rx(b),fly)
  # The two parallel arcades are already broken at the beginning of the shot.
  for sn in [-1.,1.]:
   x=sn*4.529
   for i in range(9):
    z=29.013+i*8.
    if i<2 and sn<0:continue
    broken=2 if i==0 or (i==2 and sn==-1.) else 1 if (i==3 and sn==1.) or i==5 else 0
    motion=None
    if i>2:
     delay=90.+(i-3)*18.+(1.-sn)*3.
     motion=self.fly((x,2.712,z),delay,71.,(sn*(5.173+1.021*i+(4.61 if sn<0 and i==6 else 0.)),13.+.891*i,-1.681),(sn*.524,.209*i,sn*(2.214+.168*i)))
    self.col((x,-.107,z),1.066,.0,broken,True,motion)
    if not broken and i<8:
     self.add('ogive' if i in [1,4,6,7] else 'broken',(x,8.409,z+4.),(1.,1.114,1.),R,motion=motion)
     if (i+int(sn))%3==0:
      self.add('cloth',(x-sn*.709,9.537,z+3.123),(1.571,6.922,1.971),R@ry(sn*.376),motion=motion)
  self.add('ogive',(.0,8.414,37.03),(1.132,1.173,1.223))
  self.add('broken',(.0,8.414,53.018),(1.103,.96,.74))
 def gallery(self,center,yaw,bank,s,n,turn=0.,motion=None,thin=False):
  # A clump of columns, partly intact bays, fretted parapets and hanging banners.
  r=self.r;B=self.block
  W=rz(bank)@ry(yaw)@rx(turn)
  a=lambda p:W@(arr(p)*s)+arr(center)
  for j in range(n+1):
   x=(j-.5*n)*8.
   broken=r.random()<.247 and j in (0,n)
   if not thin:
    self.add('stub' if broken else 'pillar',a((x,0.,0.)),s,W,motion=motion)
    if not broken and (j+n)%2==0:self.add('finial',a((x,7.964,0.)),s*1.181,W,motion=motion)
   else:
    B(a((x,3.91,0.)),(s*1.572,s*8.02,s*1.378),1,W,motion)
    B(a((x,8.027,0.)),(s*1.986,s*.664,s*1.829),2,W,motion)
   if j==n:continue
   if thin:
    B(a((x+4.,7.84,0.)),(s*8.03,s*.919,s*1.427),1,W,motion)
    for b in (0.,1.,2.):
     B(a((x+3.+b*2.,6.651,0.)),(s*1.711,s*2.931,s*.957),0,W@rz(.32*(b-1.)),motion)
   else:
    self.add('broken' if broken or (j+2*n)%4==0 else 'ogive',a((x+4.,7.973,0.)),s,W,motion=motion)
    if j%2==0:
     self.add('cloth',a((x+2.47,10.211,-.511)),s*arr((2.166,7.277,1.961)),W,motion=motion)
    if r.random()<.433:
     B(a((x+4.,5.356,.848)),s*arr((7.986,10.677,.736)),1,W,motion)
     self.add('finial',a((x+4.,10.573,.846)),s*.714,W,motion=motion)
   # Heavy irregular entablature with coursing and blocks left in mid air.
   for y,dy,w,c in [(-.434,.946,2.874,0),(-1.075,.37,3.161,2),(-1.797,1.082,2.631,1)]:
    B(a((x+4.,y,0.)),s*arr((7.974,dy,w)),c,W,motion)
   if not thin:
    for l in range(3):
     w=r.uniform(.821,2.753)
     B(a((x+r.uniform(.4,7.6),r.uniform(-4.673,-2.641),r.uniform(-1.013,1.47))),s*arr((w,w*r.uniform(.726,1.529),w*.904)),0,W@rx(.15*r.random())@rz(r.uniform(-.218,.219)),motion)
 def district(self):
  r=self.r
  for q in [
   ((-22.,-9.118,11.),-.991,-.159,1.484,4),
   ((16.73,-3.5,23.),.991,.116,1.47,4),
   ((-20.46,-12.3,34.5),-1.18,-.137,1.61,3),
   ((19.81,1.278,57.7),1.511,.038,1.79,4),
   ((-19.4,3.6,61.3),-1.357,-.083,1.319,4),
   ((-28.1,-9.36,85.3),-.31,.147,1.931,3),
   ((26.7,-7.31,98.4),.496,-.266,1.721,3),
   ((-31.87,-11.37,119.31),.124,-.081,1.764,2)
  ]:self.gallery(*q)
  for j in range(22):
   sn=(-1.)**j;x=sn*r.uniform(27.,71.)
   self.gallery((x,r.uniform(-32.7,6.9),r.uniform(-15.,138.)),r.uniform(-1.324,1.341),r.uniform(-.439,.423),r.uniform(1.432,2.691),r.randint(1,3),turn=r.uniform(-.38,.31),thin=True)
 def lift(self):
  r=self.r
  # The roof was never there. Broken walls detach in four groups to expose
  # the patch of open sky that was always hidden beyond them.
  for j in range(4):
   centre=69.+j*12.977
   for sn in (-1.,1.):
    p=(sn*(9.61+2.681*(j%2)),-2.46,centre)
    t0=126.+j*18.+(1.-sn)*3.96
    flight=self.fly(p,t0,71.5,(sn*3.642,17.517+5.112*(j%2),1.374),(.741*sn,.529*sn,-sn*2.31))
    self.gallery(p,-sn*1.511,sn*.031,1.132,2,turn=.03,motion=flight)
    for k in range(10):
     w=r.uniform(.643,2.36)
     p=(sn*r.uniform(4.791,13.41),r.uniform(-3.12,1.813),centre+r.uniform(-6.68,6.71))
     m=self.fly(p,t0+r.uniform(-4.192,16.817),r.uniform(42.,62.),(sn*r.uniform(2.41,5.322),r.uniform(13.56,29.58),r.uniform(-2.331,2.661)),(r.uniform(-1.91,2.41),sn*.9,r.uniform(-3.142,3.142)))
     self.block(p,(w,w*r.uniform(.361,1.231),w*r.uniform(1.271,2.11)),r.randrange(3),rz(r.uniform(-.592,.287)),m)
  # The final cathedral gate. Two huge tympana separate on the last answer.
  for sn in (-1.,1.):
   m=self.fly((sn*7.56,.0,133.18),220.+(1.-sn)*3.5,39.,(sn*5.31,1.924,1.243),(-.14,sn*1.339,-sn*.431))
   for k in range(12):
    y=.096+1.513*k
    x=sn*(4.094+.511*sin(k))
    self.block((x,y,133.114),(8.04,1.509,1.944),k%3,rz(.033*sin(2.688*k)),m)
   for j in range(2):
    self.col((sn*(6.712-4.82*j),-2.438,131.734),1.814,.0,0,True,m)
    self.add('cloth',(sn*(5.125-1.693*j),13.23,129.613),(1.421,11.714,1.391),ry(.121*sn),motion=m)
   self.gallery((sn*18.832,-2.268,133.146),.19*sn,.021*sn,1.381,2)
  self.add('ogive',(0.,14.49,134.924),(2.261,2.086,2.161))
  for i in (-1.,1.):
   self.col((9.17*i,-3.962,134.94),2.308,.0,0,True)
 def flight(self):
  r=self.r
  for i in range(416):
   z=r.uniform(.0,137.061)
   if z<17.375:
    x=-10.417+r.uniform(-2.117,2.731)
    y=r.uniform(8.627,12.937)
   else:
    x=r.uniform(-7.21,7.21)
    y=r.uniform(-1.941,14.626)
   s=r.uniform(.029,.229)
   if z<5.23:s*=.178
   self.add('petal',(x,y,z),s,ry(r.random()*TAU)@rx(r.random()*TAU),r.random())

 def adorn(self):
  # Fixed joints, raised arcades, broken turnstones and the deep-set backing
  # of each surviving window. The motion is inherited from its parent stone.
  r=self.r
  for row in self.group['cloth']:
   M=arr(row[:16]).reshape(4,4).T
   B=M[:3,:3];p=M[:3,3]
   R=B/np.linalg.norm(B,axis=0)
   s=np.linalg.norm(B[:,0])
   self.add('armature',p,s,R,row[27],row[16:27])
  for row in self.group['stone1']:
   M=arr(row[:16]).reshape(4,4).T
   B=M[:3,:3];p=M[:3,3]
   s=np.linalg.norm(B,axis=0);R=B/s
   if s[1]/s[0]<1.29 or s[1]/s[0]>1.42:continue
   if s[1]/s[2]<12.:continue
   # Mirror the wall carvings so the inner and outer faces carry a real reveal.
   for sn in (-1.,1.):
    face=R@ry(.0 if sn<0 else pi)
    for j in (-1.,1.):
     a=p+B@arr((.211*j,-.454,.569*sn))
     self.add('lancet',a,s[1]*.152,face,motion=row[16:27])
    a=p+B@arr((.0,-.483,.526*sn))
    self.add('relief',a,s[0]*.238,face,motion=row[16:27])
  for sn in [-1.,1.]:
   x=sn*3.864
   for i in range(7):
    z=27.+8.*i
    self.add('corbel',(x,-2.842,z),.921,ry(-sn*pi*.5))
    self.add('corbel',(x,-2.842,z+4.),.921,ry(-sn*pi*.5))
   for i in range(6):
    x=sn*(3.03-.179*r.random());z=23.+8.*i
    for j in range(9):
     w=r.uniform(.129,.611)
     a=(x+r.uniform(-.507,.318),r.uniform(.01,.059),z+r.uniform(-1.664,.744))
     self.add('shard',a,(w,w*.441,w*.71),ry(r.uniform(.0,TAU)))
  # Gaps in the causeway have chipped edges and a few partially upturned slabs.
  for i in range(196):
   z=r.uniform(14.673,77.82)
   sn=(-1.)**i
   x=sn*(1.41+1.92*r.random()**.446)
   w=r.uniform(.018,.234)
   a=(x,.024*w/.079,z)
   m=None
   if z>47.911:
    m=self.fly(a,128.+(z-47.91)*.914+r.uniform(-5.71,5.71),r.uniform(31.,62.),(sn*r.uniform(.61,3.714),r.uniform(6.12,15.69),r.uniform(-6.,2.71)),(r.uniform(-.916,.923),r.uniform(-2.613,3.874),r.uniform(-2.287,2.512)))
   self.add('shard',a,(w,w*.952,w*.721),ry(r.uniform(0.,TAU))@rx(r.uniform(-.411,.226)),motion=m)
  # Smaller rubble is carried into the wake of the big floating galleries.
  for j in range(8):
   sn=(-1.)**j
   x=sn*(6.811+2.137*r.random())
   z=69.+(j//2)*12.977
   h=126.+(j//2)*18.+(1.-sn)*4.16
   for i in range(48):
    a=(x+r.uniform(-2.681,2.861),r.uniform(-3.61,3.712),z+r.uniform(-7.71,6.37))
    w=r.uniform(.103,1.14)**1.83
    m=self.fly(a,h+r.uniform(-6.19,11.771),r.uniform(31.,71.),(sn*r.uniform(-1.91,5.111),r.uniform(7.51,26.14),r.uniform(-5.123,1.012)),(r.uniform(-3.124,3.641),r.uniform(-2.17,2.954),r.uniform(-5.16,6.7)))
    self.add('shard',a,(w,w*r.uniform(.374,1.37),w*r.uniform(.714,1.721)),ry(r.random()*TAU),motion=m)
 def east(self):
  r=self.r
  for sn in (-1.,1.):
   root=(sn*7.56,.0,133.18)
   m=self.fly(root,220.+(1.-sn)*3.5,39.,(sn*5.31,1.924,1.243),(-.14,sn*1.339,-sn*.431))
   for k in range(2):
    z=130.92;x=sn*(2.168+4.026*k)
    self.add('relief',(x,14.403,z),1.103,0.,motion=m)
    self.add('relief',(x,.231,z),1.146,0.,motion=m)
    self.add('corbel',(x,-4.937,z),1.024,0.,motion=m)
    self.add('corbel',(x,13.916,z),.911,0.,motion=m)
    self.add('finial',(x,16.341,z),.91,0.,motion=m)
    self.add('lancet',(x,2.514,z+2.841),1.737,ry(pi),motion=m)
   self.add('lancet',(sn*4.184,2.374,131.783),2.196,0.,motion=m)
   for x in (.612,7.463):
    self.block((sn*x,7.,131.424),(.331,14.076,.779),2,.0,m)
    self.block((sn*(x+.071),7.,131.029),(.066,14.12,.181),3,.0,m)
   # The old lower level drops out of sight before clearing the opening.
   for i in range(6):
    p=(sn*(.763+i*1.621),-2.917+r.uniform(-2.114,1.8),132.782+r.uniform(-1.171,1.981))
    m=self.fly(p,218.+r.uniform(-8.12,8.12),45.,(sn*r.uniform(.831,5.774),-r.uniform(4.82,11.7),r.uniform(-1.24,3.466)),(-sn*.441,r.uniform(-1.14,1.737),r.uniform(-.873,.917)))
    self.block(p,(1.741,r.uniform(4.831,9.7),2.12),i%3,rz(.147*sn),m)
   for i in range(4):
    z=140.+i*6.793+.931*sn
    x=sn*(5.917+1.48*i+.701*sin(4.151*i))
    y=-4.773+2.261*sin(i+.871*sn)
    p=(x,y,z)
    m=self.fly(p,228.+i*6.+(1.-sn)*3.211,40.,(sn*(1.181+r.uniform(.889,3.36)),5.824+4.251*r.random(),r.uniform(-1.54,2.33)),(-.446*sn,.417*sn,-sn*r.uniform(.043,.716)))
    self.col(p,1.481-.076*i,-sn*pi*.5,0 if i!=1 else 1,True,m)
    if i<3:
     self.add('broken',(x,y+10.711,z+3.194),(.846,1.049,.784),ry(-pi*.5),motion=m)
     self.add('relief',(x,y-.941,z+2.861),1.662,ry(-pi*.5),motion=m)
    if i in (0,2):
     self.add('cloth',(x,y+12.061,z+.961),(1.411,7.141,.881),ry(-sn*.788),motion=m)
    for j in range(24):
     p=(x+r.uniform(-1.234,1.234),r.uniform(-1.191,6.713),z+r.uniform(-3.112,2.671))
     w=r.uniform(.067,1.113)**1.724
     m0=self.fly(p,221.+i*6.+r.uniform(-2.811,9.231),r.uniform(36.,57.),(sn*r.uniform(-1.838,1.394),r.uniform(-3.178,9.533),r.uniform(-2.137,1.472)),(r.uniform(-1.736,1.574),2.216,r.uniform(-1.427,1.226)))
     self.add('shard',p,(w,w*1.171,w*1.724),ry(r.random()*TAU),motion=m0)
  for i in range(184):
   z=r.uniform(119.84,164.93)
   x=r.uniform(-8.713,8.691)
   y=r.uniform(-.617,12.871)
   s=r.uniform(.056,.318)
   tint=r.uniform(.117,.941)
   self.add('petal',(x,y,z),s,ry(r.uniform(0.,TAU))@rx(r.random()*TAU),tint)

 def wake(self):
  seed=self.r.getstate()
  # The two near standards still keep their little bronze struts.
  for x,y,z,h in [(-8.364,10.133,13.149,3.16),(-10.826,9.911,6.413,1.712)]:
   self.block((x,y,z+.118),(.067,h,.061),3)
   self.block((x,y+.449*h,z+.017),(.216,.061,.241),3)
  self.r.setstate(seed)
  # A few broken fragments caught at the first skyline.
  r=self.r
  for i in range(39):
   s=r.uniform(.1,.694)
   p=(r.uniform(-12.91,-8.277),8.112+r.uniform(-.522,.64),17.123+r.uniform(-1.02,1.47))
   self.add('shard',p,(s,.617*s,.817*s),ry(r.uniform(0.,TAU))@rx(r.uniform(-.31,.29)))
  for k in range(41):
   s=r.uniform(.097,.414)
   p=(r.uniform(-11.882,-9.319),8.031,r.uniform(14.993,18.216))
   m=self.fly(p,39.+r.uniform(-1.12,13.716),r.uniform(24.,43.),(r.uniform(-2.711,3.412),r.uniform(2.712,6.177),r.uniform(-.472,3.966)),(r.uniform(-1.4,2.232),r.uniform(-2.49,3.817),r.uniform(-.924,.691)))
   self.add('shard',p,(s,s*.472,s*1.7),ry(r.uniform(-pi,pi)),motion=m)
  for k in range(32):
   p=(r.uniform(-11.996,-8.681),r.uniform(10.123,15.326),r.uniform(11.423,19.985))
   self.add('petal',p,r.uniform(.092,.343),ry(r.uniform(.0,TAU))@rx(r.random()*TAU),r.uniform(.029,.658))
  for k in range(62):
   p=(r.uniform(-3.811,3.451),r.uniform(-1.468,3.478),r.uniform(48.426,66.95))
   self.add('petal',p,r.uniform(.059,.329),ry(r.uniform(0.,TAU))@rx(r.random()*TAU),r.uniform(.029,.834))
  for k in range(1490):
   z=r.uniform(.773,162.126)
   if z<17.891:
    y=r.uniform(9.13,13.31);x=r.uniform(-12.881,-7.412)
    s=r.uniform(.003,.017)
    if z<3.965:s*=.359
   else:
    y=r.uniform(-1.61,14.771);x=r.uniform(-8.73,8.618)
    s=r.uniform(.013,.039)
   self.add('spore',(x,y,z),s,ry(r.uniform(0.,TAU))@rz(r.random()*TAU))
  # Additional piles at both sides of the entry.
  for i in range(92):
   sn=(-1.)**i
   p=(sn*r.uniform(6.433,15.092),r.uniform(-8.213,16.956),r.uniform(122.127,139.797))
   s=r.uniform(.19,1.712)**1.019
   m=self.fly(p,211.+r.uniform(-6.83,16.863),r.uniform(29.,64.),(sn*r.uniform(2.17,6.62),r.uniform(-6.251,6.17),r.uniform(-4.128,6.492)),(r.uniform(-2.111,2.655),r.uniform(-2.611,3.129),r.uniform(-2.751,1.533)))
   self.add('shard',p,(s,s*1.541,s*.934),ry(r.random()*TAU),motion=m)
