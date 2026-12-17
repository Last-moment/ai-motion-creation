"""04. A portrait escapes the page, entering a brass and enamel optical drum."""
from vellum import *
import lamp_sculpt as model
from collections import defaultdict
def shutter(j):
 return .373 if j<6769 else .331 if j<6823 else .348 if j<6853 else .292
def strike(t):
 if t<6852.6:
  h=t-6709.+.463
  return exp(-(h%36.)*.161)*.93+.32*exp(-(h%18.)*.273)
 if t<6924.6:return exp(-((t-6853.+.46)%9.)*.275)
 return exp(-((t-6925.+.46)%18.)*.199)
def effect(j,p):
 pulse=strike(j)
 iris=hit(j,6709,4.94)
 if j<6853:
  p.update(chem=(.164,.119+.064*pulse,1.473+1.308*pulse,.049),
   color=(1.024,1.069,1.029,0.),smear=(.27*iris,.08*iris,.064*pulse+.043*iris,0.),
   burn=(.813,.913,1.,.063*pulse))
 else:signal_grade(j,p)
def projection(g,t,framebuffer):
 h=t-6709.
 j=g.current
 x=.025-.044*sm(0.,46.,h)
 y=.009-.071*sm(0.,57.,h)
 z=1.204+.004*sin(h*.049)+.061*sm(1.,42.,h)
 a=.071+.034*sm(8.,38.,h)
 art='../Segments/03/Project/Art/'
 face=('Motion/Saya1',min(239,119+max(0,j-6709)))
 framebuffer.use();framebuffer.clear()
 screen(g,'intaglio6',tex=(('figure',face),('floret','Refrain/etch'),('orbit5','Refrain/garland'),
    ('lattice',art+'folioStem'),('branch',art+'folioVein'),('kanji','Press/sayaJP')),
    place=(x,y,z,a),drive=(min(127.,54.+h),1.,1.,1.))
 g.main.use()
def item(t,parts):
 h=t-6709.
 pulse=strike(t)
 def submit(name,pos,idx=0,extra=0.,z=0.):
  pos[3,:3]=(idx,extra,z)
  parts[name].append(pos)
 spin=curve(h,(0.,.0,.00056),(10.,.012,.0011),(23.,.092,.012),(34.,.413,.056),(48.,1.441,.054),
    (66.,2.172,.042),(72.,2.661,.111),(88.,4.081,.051),(108.,5.103,.048),(133.,6.061,.056),(161.,8.,.083))
 breath=sm(61.,88.,h)*sm(151.,129.,h)
 for i in range(12):
  t0=spin+i*pi/6.
  A=ry(-t0)
  strength=.347+.647*cos(t0)**6
  # A pair of pivot pins permit the panels to open at different beats.
  heel=-.619
  open0=sm(68.+3.*(i%4),106.+3.*(i%4),h)*sm(147.,122.,h)
  B=A@rx(-.021+.02*cos(h*.014)+.891*open0)
  P=A@arr((0.,heel,-4.))+B@arr((0.,-heel,0.))
  submit('plate',trs(P,1.,B),i,strength*pulse)
  lift=.101+.781*breath+.148*cos(h*.093+i*1.57)*breath
  Q=A@arr([.0,.776+lift,-4.113])
  submit('needle',trs(Q,.771+.261*cos(i*3.1333),A@rx(.34*breath)),i,.74*pulse)
  # Interior spiral turns in the opposite direction, like an escapement.
  ring=t0-spin*1.39-.553
  play=sm(77.,114.,h)-sm(115.,154.,h)*.764
  hinge=ry(-ring)
  origin=hinge@arr((0.,.066+.088*play*sin(i*1.571+h*.097),-.264*play))
  U=hinge@rx(.376*play)
  submit('vane',trs(origin,.941-.139*play,U),i,.74*pulse)
 submit('rim',trs((.0,.0,.0),(1.,1.+.531*breath,1.),ry(-spin)),.0,.3*pulse)
 submit('central',trs((0.,.0,.0),1.,ry(-spin*.618)),0.,.82*pulse)
 for i in range(105):
  u=i*2.399963
  d=6.7+(i%15)*.492
  y=math.sin(u*3.761+.771)*4.72+.56
  x,z=d*sin(u),-d*cos(u)
  if z<-.3 and abs(x)<3.91:continue
  submit('post',trs((x,y,z),.45+.971*(.5+.5*sin(i*1.616)),ry(u)),i,.41*pulse)
def panorama(h):
 # Forward travel settles briefly on a portrait and accelerates toward the open roof.
 xx=curve(h,(0.,.0,.0),(22.,-.219,-.022),(38.,-.964,-.061),(61.,-1.519,.051),(75.,-.162,.163),(91.,1.833,.017),(103.,1.213,-.089),(126.,-.244,-.016),(144.,.008,.0))
 yy=curve(h,(0.,.0,.0),(19.,-.133,-.015),(32.,-.384,-.016),(48.,-.779,-.01),(61.,-.342,.088),(76.,2.333,.201),(91.,4.62,.128),(105.,5.424,-.029),(126.,3.514,-.176),(144.,.397,-.067))
 zz=curve(h,(0.,-4.743,.011),(9.,-4.927,-.034),(22.,-5.778,-.079),(35.,-6.539,-.021),(46.,-6.272,.053),(62.,-5.636,-.013),(72.,-6.487,-.059),(83.,-6.781,.03),(103.,-4.176,.184),(120.,-1.664,.109),(143.,-.029,.007),(145.,-.02,.006))
 eye=arr((xx,yy,zz))
 ax=curve(h,(0.,.0,.0),(24.,.212,.012),(46.,.556,.01),(71.,-.219,-.02),(86.,-.378,.007),(118.,-.173,.011),(144.,.0,.0))
 ay=curve(h,(0.,.0,.0),(23.,.016,.002),(57.,.137,.006),(74.,.37,.002),(95.,.217,-.012),(116.,-.119,.006),(144.,.264,.013))
 az=curve(h,(0.,-4.002,.0),(41.,-3.993,.004),(68.,-3.69,.035),(85.,-2.661,.047),(106.,-.854,.078),(124.,.131,.004),(143.,.003,-.001),(145.,.021,-.001))
 target=arr((ax,ay,az))
 r=curve(h,(0.,.0,.005),(21.,.264,.017),(36.,.39,-.011),(53.,-.141,-.026),(66.,-.227,.011),(87.,.227,.014),(106.,.163,-.009),(119.,-.031,-.022),(144.,-1.237,-.093))
 track=unit(target-eye)
 basis=unit(np.cross((.0,1.,.0),track))
 flat=unit(np.cross(track,basis))
 # Keeping the same basis near vertical avoids an unwanted camera flip.
 alt=unit(np.cross(arr([.0,0.,1.]),track)) if h>88. else basis
 x=unit(mix(basis,alt,sm(93.,119.,h)))
 y=unit(np.cross(track,x))
 view=rz(r)@np.stack((x,y,track))
 focal=curve(h,(0.,.641,.0),(10.,.618,-.003),(39.,.584,.002),(58.,.716,.012),(82.,.817,.009),(104.,.656,-.01),(117.,.561,.004),(139.,.702,.022),(144.,.881,.031))
 return eye,view,focal,np.linalg.norm(target-eye)
class Lantern:
 def __init__(self,g):
  self.c=c=g.c
  self.art=g.buffer()
  src=load('common')+'\n'+load('lamp_world')+'\n'
  self.w=c.program(vertex_shader=src+load('lamp_v'),fragment_shader=src+load('lamp_f'))
  self.d=c.program(vertex_shader=src+load('full'),fragment_shader=src+load('lamp_sky'))
  self.tri=c.vertex_array(self.d,[])
  self.parts={}
  for tag,(v,f) in model.assets().items():
   vb=c.buffer(v.tobytes());ib=c.buffer(f.tobytes());poses=c.buffer(reserve=8192,dynamic=True)
   self.parts[tag]=c.vertex_array(self.w,[(vb,'3f 3f 4f','vert','norm','meta'),(poses,'16f/i','pose')],ib),poses
 def draw(self,g,t):
  h=t-6709.
  projection(g,t,self.art)
  far=g.get('house')
  far.use(0);self.art.color_attachments[0].use(1)
  art='../Segments/03/Project/Art/'
  g.get(art+'folioStem').use(2)
  g.get('Saya').use(3)
  g.get('Refrain/garland').use(4)
  eye,view,f0,focus=panorama(h)
  pupil=.0037+.049*sm(9.,66.,h)*sm(141.,113.,h)
  dp=arr(g.pupil)*pupil
  eye=eye+view[:2].T@dp
  jit=arr(g.jitter)+dp*f0/focus
  values=dict(view=matrix(view),eye=tuple(eye),lens=(f0,*jit,.0),moment=h,palace=0,lino=1,burgundy=2,alice=3,rosa=4)
  g.c.enable_only(0)
  uniforms(self.d,**values);self.tri.render(vertices=3)
  g.c.enable_only(gl.DEPTH_TEST)
  uniforms(self.w,**values)
  parts=defaultdict(list);item(t,parts)
  for tag,poses in parts.items():
   v,b=self.parts[tag];b.write(np.asarray(poses,dtype='f4').transpose(0,2,1).tobytes())
   v.render(instances=len(poses))
def paint(g,t):
 if g.current<6853:
  if not hasattr(g,'_drum4'):g._drum4=Lantern(g)
  g._drum4.draw(g,t)
  if g.current<6836:
   k=sm(0.,19.,t-6709.)*sm(6836.,6807.,t)
   g.scatter(t-6709.,.0,.0,.94+.22*sin((t-6709.)*.031),(t-6709.)*.024,.577,.873*k,0,153,407)
  motes(g,t,6709,.812*sm(2.,36.,t-6709.),.81)
 else:signal(g,t)