"""Cyaegha / The turning rose / 4693–5268 at 60 Hz.
An accelerating studded cylinder plucks a tuned metal comb. The lock inside the
velvet lid fans open into the next engraved portrait. Consecutive poses are
integrated through the shared shutter and aperture samples in frame.py.
"""
from carillon_build import *
from frame import camera,matrix,uniforms,gl,load,sm,curve,sat,out,mix,exp,decay
import math
from pathlib import Path
from collections import defaultdict
START=4693
def focal(u,*samples):return curve(u,*samples)
def rail(u,keys):
 t=np.array([k[0] for k in keys],float)
 P=np.array([k[1:] for k in keys],float)
 if u<=t[0]:return P[0]
 if u>=t[-1]:return P[-1]
 k=int(np.searchsorted(t,u))
 h=t[k]-t[k-1]
 a=(u-t[k-1])/h
 i,j=max(0,k-2),min(len(t)-1,k+1)
 v=(P[k]-P[i])/(t[k]-t[i])
 w=(P[j]-P[k-1])/(t[j]-t[k-1])
 return P[k-1]+(P[k]-P[k-1])*a*a*(3.-2.*a)+h*a*(1.-a)*((1.-a)*v-a*w)
def pose(u):
 # Absolute time, camera, look-at, roll, focal length, aperture radius.
 # The brass flower on the wind-up gear initially fills the lens.
 if u<215.5:
  K=[
   (0,-3.628,.238,-.159, -2.759,.009,-.004, -.514,.981,.021),
   (12,-3.976,.143,-.244, -2.544,.01,.091, -.217,.931,.026),
   (27,-4.59,-.23,-.786, -2.59,.05,-.06, .12,.819,.032),
   (39,-5.648,.256,-1.89, -2.467,.066,-.171, .388,.796,.057),
   (54,-4.889,1.663,-3.248, -1.784,.073,-.385, .637,.621,.059),
   (63,-3.445,1.766,-3.072, -1.696,.0,-.976, .562,.546,.047),
   (72,-2.59,1.061,-2.513, -1.693,.169,-1.173, .37,.567,.024),
   (84,-2.475,.554,-1.934, -1.453,.098,-1.211, .165,.611,.021),
   (99,-1.981,.419,-1.754, -1.331,.127,-1.188, .037,.721,.022),
   (114,-1.291,.564,-1.622, -1.061,.163,-1.193, -.26,.772,.029),
   (126,-.96,.67,-1.48, -.86,.099,-1.198, -.347,.74,.034),
   (135,-.582,.841,-1.457, -.591,.137,-1.19, -.578,.627,.034),
   (144,-.203,1.233,-1.822, -.44,.104,-1.205, -.541,.625,.032),
   (156,.18,1.562,-2.479, -.174,.091,-1.332, -.262,.737,.047),
   (171,.357,1.178,-2.516, .128,.046,-1.292, .046,.793,.047),
   (186,.839,.714,-1.994, .454,.131,-1.171, .279,.689,.031),
   (198,1.486,.596,-1.677, .886,.173,-1.188, .533,.726,.023),
   (207,1.932,.462,-1.779, 1.194,.136,-1.174, .721,.791,.024),
   (216,2.499,.266,-1.638, 1.411,.182,-1.108, 1.543,.626,.027)]
 elif u<287.5:
  K=[
   (216,3.534,.573,-.817, 2.544,.0,.0, 1.546,.708,.017),
   (230,3.827,1.014,.238, 2.477,.31,-.033, .834,.869,.026),
   (243,4.423,2.574,-.296, 2.338,.148,.077, .297,.788,.041),
   (255,3.71,3.621,-.974, 1.677,.292,.221, .083,.641,.067),
   (270,1.69,5.072,-2.791, .47,.481,-.339, -.177,.566,.071),
   (279,-.48,4.311,-3.096, .269,.317,-.551, -.462,.543,.058),
   (288,-1.136,2.403,-2.179, 1.134,.162,-.599, -1.017,.417,.049)]
 elif u<431.5:
  K=[
   (288,2.996,1.846,-1.973, 1.713,.234,-.916, -1.122,.577,.053),
   (301,2.414,.919,-1.896, 1.397,.149,-1.186, -.656,.594,.028),
   (315,1.917,.487,-1.703, 1.101,.171,-1.162, -.344,.553,.022),
   (333,1.337,.385,-1.513, .604,.173,-1.168, -.183,.547,.02),
   (351,1.016,.387,-1.38, .36,.178,-1.186, .061,.502,.019),
   (369,.401,.398,-1.355, -.155,.167,-1.201, .221,.471,.017),
   (378,.007,.433,-1.366, -.314,.141,-1.184, .321,.499,.019),
   (396,-.728,.638,-1.473, -.649,.178,-1.192, .694,.631,.026),
   (414,-1.799,.977,-1.609, -1.007,.126,-1.19, 1.053,.604,.029),
   (423,-2.414,1.376,-1.921, -1.24,.132,-1.18, 1.229,.629,.038),
   (432,-3.481,1.642,-1.647, -1.527,.246,-1.123, 1.971,.488,.058)]
 else:
  # The centre of the last photographed frame is derived from the eye location
  # in the subsequent engraved portrait, so no jump in pose is necessary.
  x=(.366-.35-.16/4.8)*SIZE;y=HINGE[1]+(.191-.162-.03/4.8)*SIZE
  z=HINGE[2]-.0015-.737*SIZE/4.8
  K=[
   (432,-3.922,2.726,-3.686, -.908,.072,-.463, -1.116,.621,.074),
   (450,-2.337,4.229,-6.107, -.312,.603,-.332, -.38,.669,.081),
   (468,.207,3.194,-7.712, .013,1.286,.142, -.061,.782,.099),
   (477,1.764,2.071,-6.66, .324,1.735,.623, .107,.876,.111),
   (486,2.262,1.423,-4.512, .384,2.147,.918, .341,.89,.097),
   (495,1.296,1.583,-1.601, .067,2.517,1.666, .477,.853,.057),
   (504,.369,2.299,.487, .0,2.667,1.811, .218,.754,.037),
   (513,-.11,2.729,-.09, .0,2.667,1.811, .031,.783,.034),
   (522,-.396,2.889,-1.175, .028,2.624,1.839, -.182,.674,.034),
   (532,-.712,2.916,-1.615, .049,2.546,1.831, -.276,.721,.031),
   (540,-.629,2.849,-.856, .043,2.61,1.836, -.157,.84,.033),
   (548,-.266,2.814,-.682, .013,2.663,1.833, .019,.773,.026),
   (558,.11,2.731,-.568, -.067,2.721,1.832, .143,.791,.019),
   (566,.142,2.847,.387, -.088,2.773,1.811, .103,.774,.014),
   (572,x+.049,y+.026,z-.124, x+.012,y-.021,1.81, .026,.745,.006),
   (575,x,y,z, x,y,1.81, .0,.737,.001)]
 v=rail(u,K)
 E,T=v[:3],v[3:6];roll,f,stop=v[6:]
 focus=np.linalg.norm(E-T)
 return E,T,roll,f,focus,stop
notes=[[] for i in range(27)]
for i,j,gain in REL:notes[j].append((float(i),gain))
timings=sorted({i for i,j,k in REL if k>.7})
def strike(t):
 u=t-START
 f=max([x for x in timings if x-.471<=u] or [0])
 return exp(-max(0.,u-f)/(3.237 if u<288. else 2.748))
def shutter(j):
 return .44 if j<4981 else (.287 if j<5125 else .431)
def reed_motion(k,u):
 # Arc at the gum of each steel tine. A catch lifts the free end, then a
 # decaying torsional wave moves through the material after release.
 intensity=0.;arc=0.
 for event,gain in notes[k]:
  t=u-event
  if t<0:
   theta=.264+phase(u)-phase(event)
   if theta<-.043:continue
   rise=max(0.,1.247*sin(theta)+.003)
   arc=max(arc,rise*.959)
   intensity=max(intensity,.48*gain*sm(-.043,.264,theta))
  elif t<21.:
   d=exp(-t*.2145)
   intensity=max(intensity,gain*exp(-t*.192))
   arc+=.302*d*cos(t*1.427+(.033*k)*t)
 return arc,intensity
def change(j,peak,w):return exp(-abs(j-peak)/w)
def effect(j,p):
 u=j-START
 pulse=strike(j)
 break0=change(u,0,7.)
 hit=change(u,216,7.)+change(u,288,5.)+change(u,432,5.)+change(u,504,6.1)+change(u,540,3.6)
 roll=sm(493,504,u)**3*(u<504)+sm(553,566,u)*sm(575,566,u)
 art=sm(544.,575.,u)
 p.update(chem=(.198-.036*art,.092+.034*pulse+.058*hit-.043*art,1.11+.72*pulse+1.16*hit,.043),
  color=(1.077,1.031,.951-.173*break0+.039*hit+.047*art+.075*sm(202.,216.,u)*sm(275.,244.,u)+.052*sm(425.,445.,u)*sm(494.,478.,u),0.),
  smear=(.136*art-.034,.041,.066*hit+.077*roll+.034*sm(569.,575.,u),0.),
  burn=(.979,.844,.666,.012*pulse+.044*hit+.029*sm(572.,575.,u)))
def moving(u):
 d=defaultdict(list)
 def add(key,x):d[key].append(x)
 alpha=phase(u)
 turn=rx(alpha)
 add('drum',trs(O,1.,turn))
 add('emblem',trs(X*(-2.42),1.,turn@ry(pi*.5)))
 add('key',trs(X*2.413,1.,turn@ry(-pi*.5)))
 for x,angle,event,k,gain in instances():
  a=angle+alpha
  q=rx(a)
  mat=trs((x,1.129*sin(a),-1.129*cos(a)),1.,q)
  mat[3,0]=gain*exp(-abs(u-event)/6.8);mat[3,2]=2.
  add('pin',mat)
 for k in range(27):
  a,gain=reed_motion(k,u)
  mat=trs((xpos(k),.038,-3.061))
  mat[3,0]=gain;mat[3,1]=a;mat[3,2]=1.
  add('reed',mat)
 # Slender hanging chimes and their gearing are coupled to the cylinder.
 for sn in (-1.,1.):
  for it in range(8):
   y=1.42+.41*sin(1.7*it)
   pulse=exp(-((u-9*it+.48)%72.)*.181)
   x=sn*(2.077+.199*it)
   r=rz(.024*pulse*sn+.028*sin(u*.059+it+1.97*sn))
   m=trs((x,-1.31,1.62),(1.,y,1.),r)
   m[3,0]=pulse
   add('bell',m)
  for n,(x,y,z,big) in enumerate(((3.061,-.791,.573,1),(3.624,-.108,.637,0),(2.899,.723,1.533,1),(3.601,1.562,1.362,0),(3.094,2.419,1.272,1),(3.578,3.37,1.467,0))):
   r=alpha*(.675 if big else -1.233)
   add('gear'+str(big),trs((x*sn,y,z),1.,rz(r*sn+n*.17)))
  for n in range(3):
   r=alpha*(.871 if n%2 else -1.58)
   add('gear1' if n%2 else 'gear0',trs((sn*(3.36+n*.099),-.8,-.109-n*1.107),1.,rx(pi*.5)@rz(r)))
 # Five curved shutters pivot on chased brass knuckles. Counterweight
 # rebounds only affect the metal petals, never the frame.
 for k in range(5):
  theta=.314+k*TAU/5.
  lag=2.14*sin(k*2.54)
  a=out((u-504.-lag*.64)/28.,2.319)
  b=sm(521.,548.,u)
  c=sm(505.,530.,u)
  phi=1.875*a+.618*b+.072*sin(.371*u+k)*c*exp(-b*2.8)
  r0=rz(theta+.119*c)
  pocket=arr([1.17,.0,-.033])
  r=ry(-phi)@rz(-.181*c)
  tr=trs(HINGE+r0@(pocket-r@pocket),1.,r0@r)
  tr[3,0]=a
  add('case',tr)
 if u>498.5:
  # Pinning the photograph to the world keeps its border and the moving shell in registration.
  add('portrait',np.eye(4))
 if u>504.:
  for i in range(65):
   n=max(-1.,u-504.-(i%8))
   if n<=0.:continue
   k=i*2.39996
   r=.128+.767*(i%7)/7.+n*(.034+.052*abs(sin(i*.826)))
   y=r*sin(k+n*.011)+.028*n-.00097*n*n
   z=-.244-n*(.021+.027*abs(cos(i*.928)))
   q=HINGE+arr((r*cos(k+n*.011),y,z))
   s=(.063+.159*abs(sin(i*1.7)))*sm(0.,3.,n)*sm(552.,538.,u)
   if s>.001:add('rose',trs(q,s,rz(k+.099*n)@ry(.11*n+i)@rx(.22*n+.324*i)))
 return d
def decor():
 fixed=defaultdict(list)
 fixed['arcade']=[np.eye(4)]
 fixed['housing']=[np.eye(4)]
 fixed['lid']=[np.eye(4)]
 for i in range(55):
  a=i*TAU/55+.276
  r=6.067+.39*sin(7.84*i)
  x=r*cos(a);z=r*sin(a)
  if z<-.67 and abs(x)<4.772:continue
  if x<-3.72 and -.8<z<.778:continue
  base=-2.157+4.811*(.5+.5*sin(i*9.23+.79))
  m=trs([x,base,z],(.933,1.258+.419*sin(i*1.57),.991),rz(.038*sin(i*6.63))@rx(.037*cos(i*3.95)))
  m[3,2]=3.
  fixed['flute'].append(m)
 return fixed
def surroundings(u,d,V):
 # Brass wind braces and a moving cadenza of dust.
 for i in range(10):
  a=i*TAU/10+.42
  x=7.43*cos(a);z=7.43*sin(a)
  if z<-.3:continue
  y=.336+2.24*sin(i*8.832)
  spin=u*.0082*(-1.)**i
  r=ry(pi*.5-a)@rz(spin)
  m=trs((x,y,z),2.01+.41*sin(i*7.83),r)
  m[3,2]=3.
  d['gear1'].append(m)
 # Windup-chain dust illuminated by each freshly released pin.
 count=174
 k=np.arange(count)
 a=np.sin(k*21.499)
 b=np.cos(k*16.083)
 c=np.cos(k*3.939)
 vertices=np.stack((4.977*np.sin(2.389*k+.0021*u),.453+2.233*b+.552*np.sin(k+.011*u),-1.853+2.693*c+.337*np.cos(.024*u+k)),axis=1)
 size=.007+.014*.5*(1.+np.sin(16.41*k))
 power=.34+.366*(.5+.5*np.sin(3.817*k+.126*u))**2
 power*=1.-sm(527.,553.,u)
 for i,(event,lane,gain) in enumerate(REL):
  h=u-event
  if not .0<=h<16. or gain<.391 or u>528.:continue
  num=7
  k0=np.arange(num)
  key=k0*2.399+.33*lane
  direction=np.stack((np.cos(key)*.0091,np.sin(key)*.007+.0193,-.0069+.003*np.sin(k0)),axis=1)
  q=arr([xpos(lane),.329,-1.193])
  born=q+direction*h+arr((.0,-.000477*h*h,0.))
  vertices=np.concatenate((vertices,born))
  size=np.r_[size,(.006+.005*np.cos(key))*sm(16.,.0,h)]
  power=np.r_[power,(1.29+.44*np.cos(key))*sm(16.,.0,h)]
 sz=len(size)
 m=np.broadcast_to(np.eye(4),(sz,4,4)).copy()
 m[:,:3,3]=vertices
 m[:,:3,:3]=V.T[None]*size[:,None,None]
 m[:,3,0]=.617+.318*np.cos(np.arange(sz)*3.518)
 m[:,3,1]=power
 m[:,:3,:3]*=1.-sm(527.,553.,u)
 m[:,3,2]=9.
 d['dust']=m

class Mechanism:
 def __init__(self,g):
  self.c=c=g.c;self.bin={}
  self.data=library()
  base=load('common')+'\n'+load('carillon_light')+'\n'
  v=load('carillon_v')
  self.main=c.program(vertex_shader=base+v,fragment_shader=base+load('carillon_f'))
  self.pass0=c.program(vertex_shader=base+'#define LAMP_PASS\n'+v,fragment_shader=base+'void main(){}')
  self.env=c.program(vertex_shader=base+load('full'),fragment_shader=base+load('carillon_env'))
  self.bg=c.vertex_array(self.env,[])
  dim=2560
  self.shadow=c.depth_texture((dim,dim));self.shadow.compare_func='<='
  self.shadow.filter=(gl.LINEAR,gl.LINEAR);self.shadow.repeat_x=self.shadow.repeat_y=False
  self.lamp=c.framebuffer(depth_attachment=self.shadow)
  self.fixed=decor()
  for k,x in self.fixed.items():self.bind(k,x)
  self.frame=-1
 def bind(self,key,objs):
  if key not in self.bin:
   c=self.c
   v,i=self.data[key]
   vert=c.buffer(v.astype('f4').tobytes())
   idx=c.buffer(i.astype('i4').tobytes())
   bat=c.buffer(reserve=64*256,dynamic=True)
   a=c.vertex_array(self.main,[(vert,'3f 3f 4f','vert','norm','meta'),(bat,'16f/i','pose')],idx)
   b=c.vertex_array(self.pass0,[(vert,'3f 12x 4f','vert','meta'),(bat,'16f/i','pose')],idx)
   self.bin[key]=(a,b,bat)
  self.bin[key][2].write(np.asarray(objs,dtype='f4').transpose(0,2,1).tobytes())
 def render(self,g,t):
  c=self.c
  u=t-START
  mats=moving(u)
  E,T,bank,f,focus,stop=pose(u)
  V=camera(E,T,bank)
  surroundings(u,mats,V)
  for k,obj in mats.items():self.bind(k,obj)
  mats.update(self.fixed)
  pupil=arr(g.pupil)*stop
  shift=arr(g.jitter)+pupil*f/focus
  E1=E+V[:2].T@pupil
  current=max((i for i in timings if i-.5<=u),default=0.)
  active=next((k for i,k,gain in REL if current==i and gain>.97),0)
  front=.767*sm(196.,235.,u)+.233*sm(379.,451.,u)
  lamp=unit(arr([-.631+1.206*front,1.34-.536*sm(432.,496.,u),-.66-.583*sm(385.,496.,u)]))
  axis=camera((0.,0.,0.),lamp,.0)
  kwargs=dict(F=u,view=matrix(V),sbase=matrix(axis),lens=(f,*shift,0.),sourceDir=lamp,pivot=(0.,1.319,-.288),extent=5.57,
     riff=(strike(t),xpos(active),front,sm(534.,569.,u)),eye=E1,caster=0,glass=1,face=2,locket=HINGE,carving=3,edging=4)
  if self.frame!=g.current:
   self.frame=g.current
   self.lamp.use()
   self.lamp.clear(depth=1.)
   c.enable_only(gl.DEPTH_TEST)
   uniforms(self.pass0,**kwargs)
   for k,lst in mats.items():
    if k not in ('rose','portrait','dust','flute','arcade'):self.bin[k][1].render(instances=len(lst))
  g.main.use()
  self.shadow.use(0)
  g.get('house').use(1)
  g.get(('Motion/Saya4',g.current-5152) if u>498. else 'pixel').use(2)
  g.get('Local/folioVein' if u>498. else 'pixel').use(3)
  g.get('Local/folioPlate' if u>498. else 'pixel').use(4)
  c.enable_only(0)
  uniforms(self.env,**kwargs)
  self.bg.render(vertices=3)
  c.enable_only(gl.DEPTH_TEST)
  uniforms(self.main,**kwargs)
  for k,lst in mats.items():self.bin[k][0].render(instances=len(lst))
def paint(g,t):
 if not hasattr(g,'_carillon'):g._carillon=Mechanism(g)
 g._carillon.render(g,t)
