"""Inside the blue aperture of the lantern, high above the conservatory.
The curve is parameterized by distance. Sixteen bays of leaded glass connect
to the lamp garden. The reverse side of each leaf is visible from the aisle.
"""
from vellum import *
import harvest as hv
import harvest_form as art
from collections import defaultdict
from functools import lru_cache
from math import sin,cos,pi,exp
from harvest_form import BRASS,GILT,IRON,JADE,ICE,OPAL,RUBY,FUSE,PEARL,CRYSTAL
PANE,VELVET=26,27
SPEED=.3626
def petal(t,w):
 shell=np.clip(sinn(pi*t**1.219),.0,1.)**.733
 x=1.511*t+.209*shell-.116*shell*w*w
 y=.611*w*shell+.213*t
 z=-.371*shell+.194*t-.218*shell*(w*w-.31*w)-.081*w*t
 return stack(x,y,z)
def peony():
 m=Mesh()
 t=np.linspace(.001,.999,18)[:,None]
 w=np.linspace(-1.,1.,11)[None,:]
 for k in range(5):
  R=rz(k*TAU/5.+.213)@ry(-.174)
  p=petal(t,w)@R.T
  m.surface(p,VELVET,1.,t,w)
  m.path(p[:,0],.024,BRASS,6)
  m.path(p[:,-1],.021,GILT,6)
  m.path(p[:,5],.012,FUSE,5)
  for j in [2,7]:
   m.path(p[:,j],.008,GILT,4)
  for j in range(3):
   a=(.336+j*.416)*.789
   s=petal(a,.613*sinn(a*5.))@R.T
   m.gem(s,(.034,.042,.046),OPAL,6)
 m.gem((.0,.0,-.15),(.414,.372,.251),IRON,11)
 m.gem((.0,.0,-.154),(.367,.346,.318),BRASS,11)
 m.gem((.0,.0,-.164),(.234,.232,.413),ICE,8)
 for i in range(10):
  a=i*TAU/10.+.41
  m.gem((.272*cos(a),.272*sin(a),-.389),(.047,.046,.058),PEARL,6)
 return m.done()
def lancet():
 m=Mesh()
 t=np.linspace(.0,1.,27)
 y=5.116*t-2.419
 r=.859*(1.-np.abs(2.*t-1.)**4)**.693+.006
 u=np.linspace(-1.,1.,15)
 x=r[:,None]*u[None,:]
 z=.124*(1.-u**2)*sinn(t[:,None]*pi)
 p=stack(x,y[:,None],z)
 m.surface(p,PANE,.962,u[None,:],t[:,None])
 for side in (1.,-1.):
  arch=stack(r*side,y,.0)
  for dx,dz,s,c in ((.0,.0,.074,JADE),(.048,-.084,.023,GILT),(.099,.0,.051,IRON),
     (.14,-.027,.019,BRASS),(-.169,-.046,.021,FUSE)):
   m.path(arch+[dx*side,.0,dz],s,c,6)
  m.path(stack(r*side*.822*cosn(t*pi*2.),y,-.061),.023,IRON,6)
  m.path(stack(r*side*.647*cosn(t*pi),y,-.123),.018,GILT,5)
  stem=bez([.141*side,2.681,.0],[1.198*side,2.141,.0],[1.514*side,.0,-.531],[.953*side,-1.08,-.049],n=25)
  m.path(stem,.034,JADE,7)
  m.path(stem+[.026*side,.0,-.03],.013,BRASS,5)
  for q in range(3):
   vine=bez([side*.81,1.42-q*1.241,-.18],[side*-1.241,1.377-q*1.24,-.071],
            [side*.343,.383-q*1.24,-.271],[side*.491,.964-q*1.24,-.241],n=19)
   m.path(vine,.019,GILT,6)
   m.gem(vine[-1],(.08,.093,.11),RUBY,7)
  for j in (7,12,19):
   m.gem(arch[j],(.172,.264,.174),BRASS,7)
   m.gem(arch[j]-[.0,.0,.121],(.124,.198,.176),ICE,7)
 for j in [-1.,1.]:
  m.gem((0.,j*2.611,.0),(.123,.313,.142),CRYSTAL,8)
  m.path([[.0,j*2.711,.0],[.0,j*14.,.0]],.018,BRASS,6)
 return m.done()
def girder():
 m=Mesh()
 # Flexible ribbons suspended under the leaded arches.
 def sweep(t,w):
  a=2.616*t-.753
  x=.449*t+.376*sinn(a-.084*w)+.136*sinn(w*2.677+t*1.37)
  y=.314*cosn(a)+.183*w+.297*sinn(t*4.633)
  z=3.238*t-.177*cosn(a+.247*w)
  return stack(x,y,z)
 t=np.linspace(.0,1.,24)[:,None]
 w=np.linspace(-1.,1.,7)[None,:]
 p=sweep(t,w)
 m.surface(p,VELVET,.832,t,w)
 m.path(p[:,0],.029,BRASS,6)
 m.path(p[:,-1],.016,GILT,6)
 m.path(p[:,3],.019,FUSE,6)
 return m.done()
@lru_cache(None)
def collection():
 m=dict(art.sculpt())
 m.update(lancet=lancet(),peony=peony(),girder=girder())
 return m
def chain(z):
 return stack(2.318*sinn(.247*z+.612),2.188+1.42*cosn(.279*z-.531)-.038*z,z)
@lru_cache(1)
def walk():
 z=np.linspace(-48.,81.,7901)
 xyz=chain(z)
 length=np.r_[.0,np.cumsum(np.linalg.norm(np.diff(xyz,axis=0),axis=-1))]
 return (length-np.interp(-22.,z,length))/SPEED,z
def point(h):
 f,z=walk()
 return chain(np.interp(h,f,z))
def aim(h):
 E=point(h)
 bank=curve(h,(-26.,-3.577,.071),(0.,-1.868,.074),(21.,-.431,.052),(43.,.531,.012),
         (71.,-.54,-.053),(84.,-.941,-.002),(111.,.317,.059),(126.,.564,-.02),
         (139.,.064,-.009),(145.,.0,.031))
 T=point(h+9.81)+arr((.347*cos(.089*h),.187*sin(.138*h),.0))
 V=camera(E,T,bank)
 f=.623+.046*sin(h*.056-.329)
 return E,V,f
def pack(lst,name,p,s=1.,R=None,a=.0,b=.0,d=.0):
 mat=trs(p,s,0 if R is None else R)
 mat[3,:3]=(a,b,d)
 lst[name].append(mat)
@lru_cache(None)
def row(i):
 data=defaultdict(list)
 step=i*9.
 E=point(step)
 V=camera(E,point(step+3.)).T
 angle=.483*sin(1.071*i)+.114*cos(i*.327)
 if i<5:angle-=.061*(5-i)
 V=V@rz(angle)
 def put(k,p,s=1.,R=None,a=.0,b=.0,d=.0):
  pack(data,k,E+V@arr(p),s,V if R is None else V@R,a,b,d)
 # Move fluidly from an inverted rose conservatory to open air, then under the lintels.
 wide=.51+.5*cos(.36*i+1.231)
 radius=2.011+.67*wide
 opening=.5+.5*sin(i*2.339)
 if i%3!=1:
  n=radius/4.131
  put('vault',(.0,-1.764,.0),(n,n*.963,n),None,.49,.342*i)
  if i<6 or i%3==0:put('vault',(.0,1.764,.0),(n,n*1.036,n),rz(pi),.23,.583*i)
 if 7<=i<=15:
  # A returning colonnade under the low side of the left bank.
  n=radius/4.131
  put('vault',(.0,1.677,.896),(n*.866,n*.902,n),rz(pi+.13),.741,.431*i)
  if i%2==0:
   put('bell',(-.627,-1.668,.096),.551,rz(pi-.32),.779)
   put('peony',(.691,-1.658,.311),.499,rz(1.274*i)@rx(.66),.387,.881)
  put('girder',(-.947,-1.392,-.159),1.16,rz(-.117),.843,.941)
  put('girder',(.79,-1.193,.128),.971,rz(pi+.41),.617,.617)
 for s in (-1.,1.):
  mode=(i+(2 if s<.0 else 0))%4
  y=.11+.479*s*cos(i*2.119)
  x=s*radius
  phase=i*2.3+s
  place=rz(s*.194*sin(phase))@ry(s*(.216+.513*opening))
  if mode in (0,3):
   put('lancet',(x*1.171,y,.062),.784+.247*wide,place,.611,.441*s+.556)
   put('peony',(x*1.137,y-.614,-.21),.623,place@rz(.747*i),.426,.5+.5*cos(i+.316),.841)
   put('ribbon',(x*1.124,y-.629,-.261),.79,place,.41,.37*i)
  elif mode==1:
   put('mast',(x*1.172,1.482,.0),.686,ry(s*.591),.441)
   put('bell',(x*.899,.569,-.262),.684,rz(.23*s),.791)
   if i%3==1:put('lamp',(x*1.113,-1.261,.417),.814,ry(.719),.68)
  else:
   put('column',(x*1.154,-2.691,.0),.721,ry(.891*s))
   put('peony',(x*.978,.283+.893*y,-.17),.614,place,.617,.063)
  put('girder',(x*.921,1.207*s,-.071),.957,rz(.791*s),.411,.16+.191*wide)
  if i%4!=2:
   put('girder',(x*.868,-1.46*s,.062),1.073,rz(-1.821*s),.41,.821)
   put('ribbon',(x*.942,.717,-.244),.682,rz(.481*s),.62,.741*i)
  if i%2:
   put('bell',(x*.612,1.514,-.091),.451,rz(-.211*s),.71)
 return data
@lru_cache(1)
def town():
 data=defaultdict(list)
 rng=np.random.default_rng(72611)
 for i in range(107):
  s=(1. if i%2 else -1.)
  side=rng.uniform(8.719,23.79)
  depth=rng.uniform(-24.,54.)
  p=arr((s*side,-.7-rng.uniform(.121,11.18),depth))
  k=('spire','vista','palace','observatory','palace')[i%5]
  size=rng.uniform(.683,1.691)
  pack(data,k,p,size,ry(rng.uniform(.0,6.29)),.314)
 for i in range(6):
  p=((i-2.52)*6.2,-.818+2.824*sin(i*1.137),33.11+.731*cos(i*.471))
  pack(data,'palace',p,1.061,ry(.628*cos(i+.7)),.446)
  pack(data,'spire',(p[0]-1.,p[1]+3.24,p[2]+2.228),.933,ry(.241),.63)
 return data
@lru_cache(1)
def drift():
 leaves=[]
 for i in range(291):
  a=i*2.399963
  radius=.982+1.839*(.5+.5*sin(6.14*i))
  p=point(-24.+i*.672)+arr((radius*cos(a),radius*sin(a),.0))
  leaves.append((a,p,.083+.159*(.5+.5*cos(4.521*i))))
 return leaves
def things(h,E):
 data=defaultdict(list)
 k=int(math.floor(h/9.))
 for i in range(k-2,k+12):
  for key,objs in row(i).items():data[key].extend(objs)
 for key,objs in town().items():data[key].extend(objs)
 for i,(a,p,size) in enumerate(drift()):
  if p[2]<E[2]-1. or p[2]>E[2]+20.:continue
  v=h*.0513+i*4.916
  pos=p+arr((.271*cos(v),.253*sin(.761*v),.093*sin(v*.471)))
  rot=rz(.913*a+.078*h)@ry(a+.037*h)@rx(v)
  b=.5+.389*cos(i*2.45)
  if i%13==2:pack(data,'blossom',pos,size,rot,.387,b)
  else:pack(data,'tepal',pos,size,rot,.0,b)
  pack(data,'grain',pos+arr((.41,.291,-.29)),size*.157,rot,.413,.71)
 return data
class Portico:
 bind=hv.SunCourt.bind
 def __init__(self,g):
  c=self.c=g.c
  self.data=collection();self.bin={}
  core=load('common')+'\n'+load('harvest_light')+'\n'
  ve=load('harvest_v')
  fs=load('harvest_f')
  anchor='if(m==0||m==9){'
  assert fs.count(anchor)==1
  fs=fs.replace(anchor,load('velo3_nacre')+'\n else '+anchor)
  self.main=c.program(vertex_shader=core+ve,fragment_shader=core+fs)
  self.pass0=c.program(vertex_shader=core+'#define BEAM_DEPTH\n'+ve,fragment_shader=core+'void main(){}')
  self.env=c.program(vertex_shader=core+load('full'),fragment_shader=core+load('harvest_env'))
  self.bg=c.vertex_array(self.env,[])
  dim=2304
  self.shadow=c.depth_texture((dim,dim))
  self.shadow.compare_func='<=';self.shadow.filter=(gl.LINEAR,gl.LINEAR)
  self.shadow.repeat_x=self.shadow.repeat_y=False
  self.lamp=c.framebuffer(depth_attachment=self.shadow)
  pan=c.program(vertex_shader=core+load('full'),fragment_shader=core+load('harvest_panorama'))
  self.sky=sky=c.texture((2048,1024),4,dtype='f2')
  sky.repeat_x=True;sky.repeat_y=False
  fb=c.framebuffer([sky]);fb.use();c.enable_only(0)
  uniforms(pan,sun=art.RAY)
  c.vertex_array(pan,[]).render(vertices=3)
  sky.build_mipmaps();sky.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
  self.frame=-1
 def render(self,g,h):
  E,V,f=aim(h)
  data=things(h,E)
  for k,objects in data.items():self.bind(k,objects)
  c=self.c
  pupil=arr(g.pupil)*.018
  eye=E+V[:2].T@pupil
  off=arr(g.jitter)+pupil*f/3.748
  kwargs=dict(res=g.res,F=46.+h,view=matrix(V),lightFrame=matrix(camera(art.O,art.RAY)),
    lens=(f,*off,.0),sun=art.RAY,heart=point(h+19.),pivot=E+V[2]*8.36,extent=14.46,pulse=g.a,
    spill=.451,dusk=.137+.663*sm(-9.,127.,h),eye=eye,caster=0,sky=1)
  if self.frame!=g.current:
   self.frame=g.current
   self.lamp.use();self.lamp.clear(depth=1.)
   c.enable_only(gl.DEPTH_TEST)
   uniforms(self.pass0,**kwargs)
   for k,lst in data.items():
    if k not in ('vista','spire','palace','observatory','tepal','blossom','grain'):self.bin[k][1].render(instances=len(lst))
  g.main.use()
  self.shadow.use(0);self.sky.use(1)
  c.enable_only(0)
  uniforms(self.env,**kwargs)
  self.bg.render(vertices=3)
  c.enable_only(gl.DEPTH_TEST)
  uniforms(self.main,**kwargs)
  for k,lst in data.items():self.bin[k][0].render(instances=len(lst))
def render(g,t):
 if not hasattr(g,'_v3portico'):g._v3portico=Portico(g)
 g._v3portico.render(g,t-6853.)
 if t>=6987.:
  # Registered against the starting shutter of the next camera, at segment frame 6997.
  if not hasattr(g,'_v3gate'):
   save=g.main
   gate=g.buffer(depth=True)
   try:
    g.main=gate;gate.use();gate.clear()
    hv.paint(g,6997.)
   finally:g.main=save;save.use()
   g._v3gate=gate
  u=sm(6987.,6996.7,t)
  screen(g,'threshold4',tex=(('shutters',g._v3gate.color_attachments[0]),),over=True,amt=u)
