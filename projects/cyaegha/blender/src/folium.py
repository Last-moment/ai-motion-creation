# Blender 5.2. Deep cut, Cyaegha. The long shot runs down -Z.
# Geometry is made here and rebaked from Blender's triangulated / normal-evaluated objects.
import math,sys,random,os,json
import bpy,bmesh,numpy as np
from pathlib import Path
from mathutils import Matrix,Vector,Quaternion
from math import sin,cos,pi,tau,radians,sqrt,exp
from random import Random
D=Path(__file__).resolve().parents[1]/'art'
D.mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
# The factory Shading workspace can include the local Documents path.
# Clear that file-browser field and start Layout on the active shot.
for screen in bpy.data.screens:
 for area in screen.areas:
  for space in area.spaces:
   if space.type == 'FILE_BROWSER' and space.params:
    space.params.directory = b' ' * len(space.params.directory)
    space.params.directory = b'//'
   if screen.name == 'Layout' and space.type == 'VIEW_3D':
    space.region_3d.view_perspective = 'CAMERA'
    space.shading.color_type = 'MATERIAL'
    space.overlay.show_overlays = False
bpy.context.preferences.filepaths.save_version=0
try:bpy.context.preferences.filepaths.file_preview_type='NONE'
except:pass
s=bpy.context.scene
s.name='Cyaegha 03B   •   FOLIUM'
s.frame_start=1;s.frame_end=900
s.render.fps=60;s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.resolution_percentage=100
s.render.film_transparent=False
s.render.engine='BLENDER_WORKBENCH'
s.display.shading.light='STUDIO';s.display.shading.color_type='MATERIAL'
s.display.shading.show_cavity=True
s.world=bpy.data.worlds.new('Mulberry')
s.world.color=(.072,.015,.089)
V=Vector
Z=V((0,0,1))
Y=V((0,1,0))
X=V((1,0,0))
def col(name):
 c=bpy.data.collections.new(name);s.collection.children.link(c);return c
rig=col('00 / Primes & ultrawides')
tower=col('01 / Aisles of thorns')
string=col('02 / Heartstrings')
pollen=col('03 / Drifting petals & spore clusters')
relief=col('04 / The camellia   •   petals')
vein=col('05 / The camellia   •   stamen')
skin=col('06 / The camellia   •   lacquer')
wind=col('07 / Molting')
pal=['2f112c','180d29','ff3452','ff9587','ffeacf','42e6bf','9a1436','20948b','441436']
mats=[]
def tolin(c):return tuple((int(c[i:i+2],16)/255.)**2.2 for i in (0,2,4))+(1.,)
for i,c in enumerate(pal):
 m=bpy.data.materials.new('%02d  /  #'%i+c)
 m.diffuse_color=tolin(c);mats.append(m)
batches=[]
class Batch:
 def __init__(self,group,setid,st=0):
  self.group=group;self.setid=setid;self.v=[];self.p=[];self.uv=[];self.code=[];self.mat=[];self.st=st
 def patch(self,fn,nu,nv,kind,color,seed,val=0.):
  idx=len(self.v);desc=(float(kind),float(color),float(seed),float(val))
  for j in range(nv+1):
   v=j/nv
   for i in range(nu+1):
    u=i/nu
    self.v.append(tuple(fn(u,v)));self.uv.append((u,v));self.code.append(desc)
    if j>0 and i>0:
     a=idx+(j-1)*(nu+1)+i-1
     self.p.append((a,a+1,a+nu+2,a+nu+1))
     self.mat.append(color)
 def post(self,name):
  if not self.v:return
  me=bpy.data.meshes.new(name)
  me.from_pydata(self.v,[],self.p)
  for m in mats:me.materials.append(m)
  me.polygons.foreach_set('material_index',np.array(self.mat,dtype='i4'))
  uv=me.attributes.new('ink_uv','FLOAT2','POINT')
  uv.data.foreach_set('vector',np.array(self.uv,dtype='f4').ravel())
  co=me.attributes.new('design','FLOAT_COLOR','POINT')
  co.data.foreach_set('color',np.array(self.code,dtype='f4').ravel())
  me.update();obj=bpy.data.objects.new(name,me);self.group.objects.link(obj)
  obj['collection_id']=self.setid;obj['phase']=self.st
  batches.append(obj)
def Dxy(a):
 return V((cos(a),sin(a),0))
def A(a,r,z):return Dxy(a)*r-Z*z
def soften(x):return min(1.,max(.0,x))
def ease(x):x=soften(x);return x*x*(3.-2.*x)
def base(p):return V((1.571*sin(.023*p)+.973*sin(.039*p+.163),1.294*cos(.018*p+.39)+.89*sin(.032*p),-p))
# Split-point arches. Each blade has a raised keel and a cut-out silhouette.
def spines(ids,S,E):
 R=Random(116703+ids)
 rnd=R.random;U=R.uniform
 a=U(0,tau)
 sh=Batch(tower,0);trim=Batch(string,0);fly=Batch(pollen,0)
 wave=ids>=15
 for j in range(3):
  f=S+U(-18,15)+(E-S)*j/3
  a+=U(.98,2.68)
  kind=R.choice([0,1,2,2,3,4,5,6,7]) if not wave else R.choice([4,4,3,0,6,7,7])
  # A chancel is made from two to four unevenly spaced, facing sets of vanes.
  count=R.choice([2,3,3,4])
  for wing in range(count):
   angle=a+tau*wing/count+U(-.343,.343)
   distance=U(20.,57.) if wing!=1 else U(12.9,28.)
   height=U(42.,95.)
   if wave:height*=1.13
   start=f+U(-16,14)
   width=distance*U(.579,1.174)
   swept=U(-.96,.841)
   if wave:swept+=.41
   turn=U(-1.1,1.196)
   curve=U(-.36,.66)*distance
   bevel=R.choice([-.17,.14,.31,.19])
   color=R.choice([1,1,1,1,2,2,2,3,4,6,6,7]) if wing!=1 else R.choice([1,1,2,4,6])
   z1=U(-20,20);z2=U(7.,18.);tw=U(-.39,.38)
   seed=rnd()
   def fold(u,v):
    # Half-split blade tip, with an asymmetric, swept silhouette.
    b=2.*u-1.
    r=distance+curve*(v-.33)*1.17
    ww=(.26+.74*max(0.,sin(pi*v))**.652) if kind==0 else (.031+.969*(1.-abs(2.*v-1.)**(1.55 if kind%2 else 3.)))**.88
    if kind in (2,5):ww=1.-.807*abs(2.*v-1.)**3.87
    if kind in (3,6):ww=.02+.98*max(.0,sin(pi*v))**.77
    if wave:ww=.017+.973*max(.0,sin(pi*v))**.615
    z=start+v*height+b*z1+(1.-abs(b))*z2
    rr=angle+swept*(v-.51)+tw*sin(v*pi)
    cen=base(z)+Dxy(rr)*r
    across=Dxy(rr+turn+.5*pi+tw*v)
    perpendicular=Dxy(rr+turn+tw*v)
    return cen+(.5*width*ww*b)*across+perpendicular*(bevel*width*ww*(.74-abs(b)))
   sh.patch(fold,2 if kind%3 else 4,10 if not wave else 15,0,color,seed,kind)
   # Lacquer darts and gold strings detached from their host, in real perspective.
   if rnd()<.77:
    which=R.choice([0.,1.,.5])
    side=R.choice([-1,1]);w=U(.052,.151)
    off=U(.162,1.964)
    def hair(u,v):
     return fold(which,.061+.87*v)+Dxy(angle+1.57)*((u-.5)*w+off*side)-Dxy(angle)*.463
    trim.patch(hair,1,11,1,R.choice([3,4,4,4,5,5,7]),rnd(),1.)
   if (wing==1 or wing==0) and rnd()<.74:
    # Small fan of knife-edged relief ridges along one rim.
    n=R.choice([3,4,5,6,8])
    wingdir=R.choice([-1,1]);r0=U(14,35);cl=R.choice([1,4,6,7,2])
    theta=U(.02,.065)
    for k in range(n):
     aa=angle+.947*wingdir+theta*k
     l=U(.81,1.0)*height
     def blade(u,v):
      z=start+.053*k*height+v*l
      w=(.013+.95*max(.0,sin(v*pi))**.73)
      return base(z)+Dxy(aa+swept*.4*v+(.6-u)*theta*.659*w)*(r0*(1.-.12*v)+.5*k)
     sh.patch(blade,1,6,1,cl,rnd(),.5)
  # Counter-rotating vines coil between panels, with tiny leaf pairs and fine lines.
  for l in range(3 if not wave else 4):
   b=a+U(-pi,pi)
   r=U(4.7,23)
   tension=U(.26,.88)*R.choice([1,-1])
   length=U(46.,109.)
   diameter=U(.42,2.61) if l==0 else U(.083,.32)
   z0=f+U(-23.,11.)
   def center(v,off=.0):
    z=z0+length*v
    angle=b+tension*(1.73*v+.43*sin(v*4.93))
    rad=r*(1.+.343*cos(v*6.0))
    return base(z)+Dxy(angle)*rad+Dxy(angle+pi*.5)*off
   def vine(u,v):
    return center(v,(u-.5)*diameter*(.2+.8*sin(v*pi)))
   trim.patch(vine,1,24,2,R.choice([5,2,1,4,3]),rnd(),diameter)
   if l==0:
    for off in (-1.,1.):
     trim.patch(lambda u,v:center(v,off*(.778+.24*cos(v*11.+off))*diameter+(u-.5)*.074),1,21,1,4,rnd(),.45)
    for idx in range(6 if not wave else 10):
     va=.196+.068*idx;side=(-1)**idx
     span=U(.04,.142);height1=U(2.1,6.7)*side
     def stem(u,v):
      m=va+span*v
      return center(m,(.067+.933*v+.76*(u-.5)*sin(v*pi))*height1)+Dxy(b)*sin(v*pi)*.77
     trim.patch(stem,2,5,3,R.choice([1,1,4,3,5,6]),rnd(),side)
  # A few petal clusters cross between screen depths. No frontal, repeated rings.
  for l in range(16 if not wave else 19):
   a1=U(.0,tau);z=f+U(-21,29)
   rad=U(3.68,16.)
   if l==1 or l==4:rad=U(2.8,6.21)
   w=U(.401,1.49)
   if rad>11.:w*=1.93
   root=base(z)+Dxy(a1)*rad
   p0=Dxy(U(.0,tau))+Z*U(-.87,.81)
   p1=Dxy(a1+1.3)-Z*U(-1.4,1.36)
   p1=p0.cross(p1).normalized()
   normal=p0.cross(p1).normalized()
   def leaflet(u,v):
    y=v*2.-1.;x=u*2.-1.
    return root+w*(p0*y+p1*(.56*x*(.019+max(0.,sin(pi*v))**.662))+normal*(.317*x*x+.33*v*v))
   fly.patch(leaflet,2,4,4,R.choice([4,4,4,5,3,3,2,7,1]),rnd(),rad)
 sh.post('Sepals  / %02d'%ids);trim.post('Thorn  / %02d'%ids);fly.post('Pollen  / %02d'%ids)


# Macro. A five-lobed botanical iris opening around a seed with a polished shell.
def flower():
 R=Random(4529)
 U=R.uniform;rnd=R.random
 petals=Batch(relief,1);piping=Batch(skin,1);fil=Batch(vein,1)
 for row in range(4):
  n=[5,5,10,15][row]
  offset=[.541,.118,.241,.117][row];rr=[1.91,1.42,2.0,3.12][row]
  for k in range(n):
   a=k*tau/n+offset
   L=[4.681,6.417,9.98,15.3][row]*U(.96,1.033)
   W=[2.184,2.43,1.69,1.87][row]*U(.901,1.193)
   seed=rnd()
   # Each lobe curls around its own fold. The sheets have very different silhouettes at grazing incidence.
   def bloom(u,v):
    x=u*2.-1.
    y=sin(v*pi)
    soft=max(.0,y)**(.513 if row<2 else .89)
    width=(.029+soft)*W*(.743+.549*v)
    rad=rr+L*v-(.03+.17*v)*x*x*width
    angle=a+v*[.53,.36,.856,.37][row]+x*width/rad
    fluted=.048*sin(pi*(6.5*x+.614*v))+.108*sin(pi*x*2.499)
    depth=[1.434,1.,.06,-.481][row]+(sin(pi*v)*[1.578,.81,-.39,1.77][row])
    depth+=v*(.343+.86*row)*sin(4.63*v+.116*seed)
    height=depth+width*(.38*x+.251*(x*x)+.093*abs(x)+fluted*.53)+.057*sin(a*3.)
    return Dxy(angle)*rad+Z*height
   petals.patch(bloom,28,25,10,[4,2,6,1][row],seed,row)
   for side in (-1.,1.):
    def raised(u,v):
     return bloom(.5+.5*side*(.987-u*.029),v)+Z*.026
    piping.patch(raised,1,27,11,4 if row<2 else 5,seed,row)
   if row<=2:
    for q in range(5):
     x=(q+1)/6.
     def midvein(u,v):
      return bloom(x+(u-.5)*.0078+.018*sin(v*5.),.028+.897*v)+Z*.047
     piping.patch(midvein,1,19,11,4 if row!=0 else 2,seed,row)
 # A dark lacquer pupil: twenty conic facets and swirls etched on the surface.
 def pupil(u,v):
  x=pi*(v-.5)
  return V((1.387*cos(tau*u)*cos(x),1.387*sin(tau*u)*cos(x),1.381+1.261*sin(x)))
 fil.patch(pupil,63,39,12,1,.3,0.)
 for k in range(31):
  a=tau*k/31.;z0=U(.09,1.51);r0=U(.972,1.492)
  r1=U(1.68,2.92);length=U(1.6,3.6)
  bend=U(.26,.682)
  seed=rnd()
  def f(v):
   r=r0+(r1-r0)*v+.212*sin(pi*2.*v)
   return Dxy(a+v*bend)*r+Z*(z0+length*v-.63*v*v)
  def tip(u,v):
   q=tau*u
   return f(v)+Dxy(a)*(.038*cos(q))+Dxy(a+1.57)*(.038*sin(q))
  fil.patch(tip,4,13,13,R.choice([4,4,1,5]),seed,0.)
  def anther(u,v):
   o=pi*(v-.5)
   return f(1.)+.098*(Dxy(tau*u)*cos(o)+Z*(sin(o)*1.667))
  fil.patch(anther,7,5,14,4 if k%6 else 5,seed,0.)
 # Streaks of long elliptic thread crowned with droplets and miniature cutouts.
 for k in range(55):
  r=U(4.,13.8);a=U(.0,tau);b=U(-3.,3.)
  twist=U(.74,2.73);H=U(1.35,5.521)
  w=U(.013,.057) if k%4 else U(.061,.421)
  seed=rnd()
  def spray(u,v):
   angle=a+twist*v
   z=b+H*sin(v*(pi+.46*k%3.27))
   return Dxy(angle)*(r*(.521+.718*v)+w*(u-.5))+Z*(z+w*.43*(u-.5))
  piping.patch(spray,1,41,15,R.choice([4,6,1,2,5]),seed,1.)
 # The surrounding calyx opens to a second, low axis. Long segmented blades
 # give the low, non-rolling camera real near-plane velocity.
 for k in range(41):
  a=k*tau/41.
  r=U(7.33,14.15);heat=U(.42,1.541);seed=rnd()
  def bract(u,v):
   x=2.*u-1.
   r2=r-3.21*sin(v*pi)
   return Dxy(a+v*heat+.066*x*(sin(v*pi)**.817+.03))*r2+Z*(-13.1+23.4*v+abs(x)*.58)
  petals.patch(bract,4,24,16,R.choice([1,2,3,4,7,7]),seed,k%3)
 petals.post('Camellia / four layers')
 piping.post('Veining / raised gold & aerial strands')
 fil.post('Eye / filaments, anthers, seed')
def stamps():
 # Manifold embossed flowers, carried just outside the visual axis.
 R=Random(332)
 rnd=R.random;U=R.uniform
 for i in range(16):
  loose=Batch(wind,0)
  for k in range(5):
   v0=(i-3.5)*179.+k*36.
   r0=U(4.,18.6)
   angle=U(0,tau);offset=U(.0,tau)
   pt=base(v0)+Dxy(angle)*r0
   scale=U(1.89,4.73) if r0>8 else U(.76,1.847)
   q=Quaternion(Dxy(U(0,tau)),U(-1.144,1.144))
   col=R.choice([4,4,3,2,6,5])
   seed=rnd()
   for j in range(5):
    def leaf(u,v):
     y=v
     x=(u-.5)*2.
     r=.098+.918*y
     return pt+q@(Dxy(offset+tau*j/5+.29*y+x*.586*(.01+max(.0,sin(pi*y))**.51))*r+Z*(.135*x*x+.151*y*y))*scale
    loose.patch(leaf,4,5,5,col,seed,r0)
   loose.patch(lambda u,v:pt+q@(Dxy(u*tau)*(.18*v+.009)+Z*.261)*scale,12,1,6,1,seed,r0)
  loose.post('Plum print / %02d'%i)

# A high-relief sweep of pierced plum motifs. Planes are physically anchored in the aisle.
def lace():
 R=Random(47519);U=R.uniform;rnd=R.random
 for i in range(26):
  lo=(i-4)*100.
  m=Batch(string,0)
  for j in range(3):
   t=(lo+33.*j)
   angle=.085*t+.45*sin(.064*t)+U(-.544,.544)
   tilt=U(-.648,.683)
   rt=U(5.68,12.6)
   half=U(.16,.685)*R.choice([-1,1])
   seed=rnd()
   r0=R.choice([1,1,1,1,2,2,4,4,5,6,7])
   r1=R.choice([4,4,4,5,3])
   orient=Quaternion(Dxy(angle+half),tilt)
   center=base(t)
   def axis(x,y,z):
    return center+orient@(Dxy(angle)*x+Dxy(angle+pi*.5)*y+Z*z)
   # Openwork lobes and very fine contour sprays
   if (3*i+j)%4!=1:
    count=R.choice([3,4,5,5])
    sep=U(3.13,5.83)/count
    def frill(u,v):
     a=(v-.5)*sep*count
     k=.11+.89*abs(sin(v*pi*count))**.79
     rr=rt*(.73+.41*k+(.04 if u>.6 else -.04)*k)
     return axis(rr*cos(a),rr*sin(a),3.*cos(a*.87+.04)+.794*k)
    m.patch(frill,1,13*count,7,r1,seed,.2)
    if seed<.51:
     def frill2(u,v):
      a=(v-.5)*sep*count
      k=.11+.89*abs(sin(v*pi*count))**.79
      rr=rt*(.75+.41*k+(.021 if u>.6 else .006)*k)
      return axis(rr*cos(a),rr*sin(a),3.*cos(a*.87+.04)+.794*k+.069)
     m.patch(frill2,1,13*count,7,4,seed,.2)
   # A suspended sliver of ornamental paper. Its negative space is cut in the print pass.
   if (j+2*i)%3!=1:
    for side in [-1,1] if seed<.28 else [1]:
     phi=U(-.5,.5)
     radius=U(4.3,9.43)
     span=radius+U(3.12,6.99)
     off=U(-3.,3.)
     basephase=rnd()
     def sliver(u,v):
      x=2.*u-1.;y=2.*v-1.
      return axis(side*(span+radius*(x*cos(phi)-y*sin(phi))),off+radius*(x*sin(phi)+y*cos(phi)),.65+radius*(.141*y*x-.11*x))
     m.patch(sliver,4,4,8,r0 if side>0 else r1,basephase,side)
   # Detached chains with inlaid lozenges, pinned to the same carving.
   if seed<.836:
    around=U(-12.,9.)
    extent=U(19.,31.)
    a=-1 if seed>.59 else 1
    id=R.choice([4,4,3,5,6,1]);y0=U(-8.,-3.)
    def chain(u,v):
     x=-a*rt*(.338+.43*v+.13*sin(pi*v))
     return axis(x+(u-.5)*.067,y0+v*extent,around+.31*extent*v)
    m.patch(chain,1,15,7,id,rnd(),1.)
    for k in range(8):
     v0=(k+.327)/9.
     root=chain(.5,v0)
     unitx=U(.09,.278)
     unity=unitx*U(1.8,4.73)
     def stone(u,v):
      y=2.*v-1.;x=u*2.-1.
      return root+orient@(Dxy(angle)*x*unitx*(1.013-abs(y))+Dxy(angle+1.571)*y*unity+Z*(.141+.17*abs(x)))
     m.patch(stone,2,2,9,id,rnd(),1.)
  m.post('Pierced lacquer / %02d'%i)

# The flanks carry printed flying buttresses and an embroidery drawn in space.
def trellis():
 R=Random(571);U=R.uniform;rnd=R.random
 for k in range(27):
  first=(k-5)*100.
  moving=k>15
  roots=Batch(wind,0);jewels=Batch(pollen,0)
  for slot in range(5):
   level=k*5+slot
   z0=first+20.*slot+U(-4.,4.)
   chord=(z0/38.+.526*sin(z0*.139))+1.96*(level%3)
   r=U(8.4,19.)
   ang=U(-.827,.86)
   bend=U(-1.17,.705)
   tilt=U(-.637,.63)
   q=Quaternion(Dxy(chord+1.571),ang)@Quaternion(Dxy(chord),tilt)
   T=q@Dxy(chord+pi*.5)
   P=q@Dxy(chord)
   H=q@Z
   point=base(z0)+Dxy(chord)*r
   full=R.choice([True,True,False])
   seed=rnd()
   ink=R.choice([4,4,4,1,1,1,2,3,5,5])
   # Four-row pointed tracery; an incomplete, unbalanced cluster. The crowns lead the eye inward.
   scale=U(.75,1.28)
   wings=R.choice([1,2,3,4])
   for j in range(wings):
    offset=(j-(wings-1)*.5)
    w=U(2.41,3.54)*scale
    H1=U(11.,18.4)*scale
    origin=point+T*(offset*5.83*scale)+P*(U(-.87,.93)+abs(offset)*U(1.,3.))
    sg=(1. if j%2==1 else -1.)
    def paper(u,v):
     x=u*2.-1.
     return origin+P*(v*H1)+T*((x+.28*sin(v*pi*1.75)*sg)*w)+H*(v*3.41+2.*bend*x)
    roots.patch(paper,2,5,17,R.choice([ink,4,1,1]),seed+j*.083,1.0 if full else 0.)
   # Thin spanning filaments run diagonally through screen edges.
   for j in range(4):
    wid=U(.025,.083)
    mid=point+P*U(-4.,5.)+T*U(-13.,13.)
    l=U(13.,31.)
    m=U(7.23,28.)
    z3=U(-12.,12.)
    def cable(u,v):
     return mid+P*((u-.5)*wid+v*m-2.91*sin(v*pi))+T*(l*(v-.5))+H*(z3*v)
    roots.patch(cable,1,8,18,4 if j%2 else R.choice([5,1,2,4]),seed,r)
   # Hanging gold leaf, elongated hollow diamond with a jade scale on its tip.
   if level%3!=0:
    span=U(1.86,4.7);len1=U(4.31,8.64);centre=point*.47+base(z0)*.53
    for j in range(2):
     def wing(u,v):
      return centre+T*(u*2.-1.)*(span-.54*j)+P*((v*2.-1.)*(len1-.55*j))+H*(j*.141)
     jewels.patch(wing,1,1,19,4 if j==0 else R.choice([1,6,2,5]),seed,float(j))
   # A wind of little fan scales in families lifted from the screen print.
   for group in range(5):
    offset=U(-3.1,3.1)
    a=chord+offset
    B=Dxy(a);Y1=Dxy(a+pi*.5)
    k0=U(2.3,12.3)
    centre=base(z0)+B*k0+Z*U(-7.,7.)
    spread=U(.53,2.5)
    rootc=R.choice([4,4,4,5,2,1,1,3])
    for ii in range(5 if group<3 else 3):
     around=U(-pi,pi);si=U(.10,.469)
     a2=Dxy(around);b2=Dxy(around+1.57)+Z*U(-.93,.935)
     sc=R.choice([1.01,1.57,2.89])
     cen=centre+spread*(Y1*U(-1.23,1.41)+B*U(-1.14,1.04)+Z*U(-2.6,2.71))
     def piece(u,v):
      return cen+((u-.5)*a2+(v-.5)*sc*b2)*si*2.
     jewels.patch(piece,1,1,20,rootc if ii else R.choice([2,4,5]),rnd(),sc)
  roots.post('Chapel / %02d'%k);jewels.post('Foil / %02d'%k)

# Ember lacquer. Crests from Saya's cape pass in front of the aisles.
# Place the inner edge to pass the eye of the camera a few frames before each impact.
def feathers():
 R=Random(451)
 rnd=R.random;U=R.uniform
 for shift_ in range(14):
  foil=Batch(wind,0)
  for n in range(9):
   frame=(shift_-2)*72.+n*8.
   if 336.<frame<491.:continue
   z=2.19*frame if frame<540 else 1182.6+2.482*(frame-540.)
   mid=base(z)
   phase=n*.383+shift_*1.819+.592*sin(frame*.13)+U(-.781,.781)
   for key in range(2):
    if key==1 and rnd()<.3:continue
    ang=phase+key*U(2.32,3.43)
    D=Dxy(ang);T=Dxy(ang+pi*.5)
    scale=U(1.,1.45)
    distance=U(4.9,13.76)*scale
    width=U(2.812,6.77)*scale
    length=U(11.,32.)*scale
    rise=U(-4.764,2.929)*scale
    lean=U(-.853,.747)
    k=U(-.171,.26)
    tAngle=U(.451,.936)*R.choice([-1,1]) if key==0 else U(-.31,.571)
    normal=(D*.97+T*.21).normalized()
    q=T*math.cos(tAngle)+Z*math.sin(tAngle)
    s=T*math.sin(-tAngle)+Z*math.cos(tAngle)
    b0=R.choice([1,1,1,4,4,3,5])
    g0=rnd()
    # Point two-tone and a cinched notch at the root.
    def crest(u,v):
     x=u*2.-1.
     w=width*(.035+max(.0,sin(pi*v))**.619)
     flow=distance+rise*v+v*v*1.57
     return mid+D*(flow+w*.229*abs(x))+s*(length*(v-.5)+x*width*.561)+q*(w*x+lean*length*(v-.5))
    foil.patch(crest,2,8,21,b0,g0,key)
    if rnd()<.7:
     def trim(u,v):
      return crest(1.,v)+q*(.634+(u-.5)*.095)
     foil.patch(trim,1,8,18,4 if b0!=4 else 1,g0,key)
    if rnd()<.6:
     for num in range(5):
      root=crest(.0,num*.071+.231)-q*1.165+D*.171
      l=1.697+.47*cos(num*.941)
      def accent(u,v):
       return root+q*(v-.5)*l+s*(.335*(u-.5)+v*.553)
      foil.patch(accent,1,1,18,4 if b0!=4 else 1,g0,key)
  foil.post('Cape guards / %02d'%shift_)


def smoothpath(h,*v):
 # Value is in degrees. Hermite tangents carry through each wide sweep.
 for i in range(len(v)-1):
  a=v[i];b=v[i+1]
  if h<=b[0]:
   n=b[0]-a[0];u=soften((h-a[0])/n)
   return a[1]+(b[1]-a[1])*ease(u)+(u-u*u)*n*((1.-u)*(a[2] if len(a)>2 else 0)-u*(b[2] if len(b)>2 else 0))
 return v[-1][1]
def hall(h):
 # Overall travel is linear. The changes in direction come from the gaze and side-track,
 # not from turning the scenery or pausing the forward carriage.
 z=h*2.19
 if h>=540:z=1182.6+2.482*(h-540.)
 p=base(z)+V((1.04*sin(h*.079+.44),.715*cos(h*.089-.52),0.))
 yaw=smoothpath(h,(-84,-16,.984),(-73,-4,.321),(-57,14,.58),(-42,22,.17),(-29,-26,-2.64),(-11,-4,1.31),
       (0,5,-.378),(31,-17), (58,22,1.6),(66,29,.38),(74,186,1.6),(91,199,-.132),(108,169,-1.716),
       (121,158,-.44),(128,95,-1.22),(141,71,-1.178),(147,-13,-2.66),(172,-33,.42),(199,12,1.21),
       (212,19,1.43),(221,63,.28),(239,74,.671),(251,64,-1.1),(258,-3,-1.52),(282,-16,-.47),(290,6,3.7),
       (540,-24,1.318),(559,-1,1.427),(578,31,1.13),(598,57,-.206),(617,42,-1.7),(646,-12,-.67),
       (652,-142,-7.1),(663,-179,-1.24),(680,-201,-.43),(690,-19,2.31),(705,16,1.387),
       (718,26,.185),(731,2,-2.12),(751,-23,-.21),(775,21,1.98),(792,4,-.83),(816,-3,-.18))
 pitch=smoothpath(h,(-84,2),(-58,-11),(-37,17),(-13,-4),(0,9),(25,-15),(52,18),(76,5),
         (94,-21),(117,16),(133,8),(148,-24),(174,3,.91),(194,21),(214,-13),
         (228,21),(251,-23),(270,18),(288,0),(540,-13),(573,22),(602,1,-1.43),(627,-21),(648,7),(669,23),
         (682,4,-2.7),(698,-18),(729,7,.9),(747,11),(763,-21),(790,-1,1.32),(815,3))
 roll=smoothpath(h,(-84,-4,.626),(-54,13),(-23,-25),(0,-5,1.8),(29,47), (52,-6,-1.468),
      (68,-19,-.43),(75,32,1.11),(98,68,-1.4),(116,31,-2.268),(128,6,-2.111),(146,-47,-.84),
      (155,-44,2.05),(195,42,1.883),(216,66),(230,20,-2.618),(259,-27,-.75),(276,-16,1.87),(288,7),
      (540,17,1.262),(558,39,.417),(582,-22,-2.8),(617,-47,.798),(644,9,1.344),(659,-39,-1.928),(684,-14,2.628),
      (699,37,.992),(713,22,-1.35),(738,-17,-.816),(766,19,1.32),(801,1,-.15),(816,0))
 # Split the bank into the wide look and a shorter drift as the large foils pass.
 roll+=smoothpath(h,(144.,0.),(153.,-2.4,-.372),(173.,-12.,-.564),(189.,-23.1,-.682),(209.,-31.85),(232.,-10.8,.846),(253.,0.))
 mm=smoothpath(h,(-84,10.),(-29,8.2),(0,6.34),(44,7.36),(72,6.1),(99,8.3),(139,7.03),(171,6.2),
        (204,9.5),(233,7.7),(272,6.44),(288,7.64),(540,6.23),(577,8.),(603,6.8),(639,9.7),(679,6.61),
        (710,6.02),(733,9.37),(781,6.81),(816,8.3))
 d=V((sin(radians(yaw))*cos(radians(pitch)),sin(radians(pitch)),-cos(radians(yaw))*cos(radians(pitch))))
 return p,d,roll,mm
# The iris is filmed from several independently moving cameras.
# Each lens has a different visual task. The two central lateral trucks deliberately hold level.
MACRO=[
 (288,306,  (.6,3.1,24.),(-1.3,.13,10.), (0,-.3,1.),(.6,.1,1.), -11,14, 20,12),
 (306,342,  (15.4,-7.8,5.),(-4.,-10.4,4.6), (1.4,2.1,1.85),(-1.2,.1,2.6), 19,-38, 14,23),
 (342,378,  (-6.,2.1,4.5),(4.8,3.,5.3),(-2.,1.6,2.3),(.28,.14,1.78), -37,16, 29,44),
 (378,396,  (-3.,4.,19.32),(2.,-3.,8.12),(-.3,.41,1.15),(.18,-.45,1.8), 13,0, 25,14),
 (396,432,  (-9.7,-4.02,5.11),(7.7,-5.9,4.52),(-1.87,-.7,2.14),(.08,.931,1.54), 4,9, 15,18),
 (432,468,  (-1.1,-1.1,17.),(.94,.0,4.5),(.0,.0,2.1),(.03,-.17,2.48), -3,1, 13,9.3),
 (468,504,  (6.8,6.2,6.32),(-7.6,6.48,6.76),(2.64,.947,1.68),(-.641,1.4,1.5), -6,-7, 34,36),
 (504,540,  (2.,2.,11.4),(-2.1,1.,-8.),(4.7,3.,1.4),(-4.,2.,-17.8), -7,18, 15,7)]
def hand(h,rec):
 a,b,p,r,m,n,A,B,L,Q=rec
 k=(h-a)/(b-a)
 p=V(p).lerp(V(r),k);m=V(m).lerp(V(n),k)
 if a==306:p+=V((.0,-3.1,1.4))*sin(k*pi)
 if a==342:p+=V((.0,1.52,.0))*sin(k*pi)
 if a==396:p+=V((.0,-.76,.22))*sin(k*pi)
 if a==504:p+=V((4.97,1.19,0.))*sin(k*pi)
 return p,(m-p).normalized(),A+(B-A)*k,L+(Q-L)*k
def animate():
 signals=['Filaments','Keel','Bloom','Stigma','Lobe','Pupil','Petal edge','Molting']
 cameras=[]
 poses=np.zeros((900,13),dtype='f4')
 for i,(start,stop,rec) in enumerate([(-84,288,None)]+[(m[0],m[1],m) for m in MACRO]+[(540,816,None)]):
  title='01  /  Flight' if not i else ('10  /  Return' if i==9 else '%02d  /  %s'%(i+1,signals[i-1]))
  data=bpy.data.cameras.new(title);ob=bpy.data.objects.new(title,data);rig.objects.link(ob)
  data.clip_start=.037;data.clip_end=351.;data.sensor_fit='HORIZONTAL';data.sensor_width=36.
  ob.rotation_mode='QUATERNION'
  mark=s.timeline_markers.new(title,frame=start+85);mark.camera=ob
  if i==0:s.camera=ob
  prev=None
  for h in range(start,stop):
   loc,dir,roll,lens=hand(h,rec) if rec else hall(h)
   right=dir.cross(Y).normalized();up=right.cross(dir).normalized()
   ang=radians(roll)
   ex=right*cos(ang)+up*sin(ang)
   ey=up*cos(ang)-right*sin(ang)
   rot=Matrix([ex,ey,-dir]).transposed().to_quaternion()
   if prev is not None and prev.dot(rot)<0:rot.negate()
   prev=rot.copy()
   ob.location=loc;ob.rotation_quaternion=rot;data.lens=lens
   for prop in ['location','rotation_quaternion']:ob.keyframe_insert(data_path=prop,frame=h+85)
   data.keyframe_insert(data_path='lens',frame=h+85)
  cameras.append((start,stop,ob))
 print("Keyed",len(cameras),"cameras",flush=True)
 dg=bpy.context.evaluated_depsgraph_get()
 for a,b,ob in cameras:
  for h in range(a,b):
   s.frame_set(h+85)
   cam=ob.evaluated_get(dg)
   mw=cam.matrix_world
   mat=mw.to_3x3().transposed()
   poses[h+84]=[*mw.translation,*mat[0],*mat[1],*(-mat[2]),cam.data.lens*(16./9.)/cam.data.sensor_width]
 for f,name in [(25,'ONE'),(44,'HERE'),(55,'WE'),(61,'GO'),(157,'Backlook'),(210,'Transverse'),(301,'Profile'),(733,'Garden'),(841,'Plate')]:
  s.timeline_markers.new(name,frame=f)
 np.save(D/'camera.npy',poses)
 print("Lenses",poses[:,12].min(),poses[:,12].max(),'length',len(poses),flush=True)
 s.frame_set(87)
def buffers():
 # Geometry buffers are only needed by the external rasterizer.
 if '--mesh-buffers' not in sys.argv: return
 # Bake mesh vertex normals from the actual Blender meshes. Save culling bounds with their index ranges.
 batches.sort(key=lambda b:(b['collection_id'], b.name))
 va=[];ia=[];chunks=[];id0=0;v0=0
 for ob in batches:
  me=ob.data
  nv=len(me.vertices)
  me.calc_loop_triangles()
  ni=len(me.loop_triangles)*3
  p=np.empty(nv*3,'f4');n=np.empty_like(p);meta=np.empty(nv*4,'f4');uv=np.empty(nv*2,'f4')
  me.vertices.foreach_get('co',p);me.vertices.foreach_get('normal',n)
  me.attributes['design'].data.foreach_get('color',meta);me.attributes['ink_uv'].data.foreach_get('vector',uv)
  ind=np.empty(ni,'i4')
  me.loop_triangles.foreach_get('vertices',ind)
  a=np.column_stack([p.reshape(-1,3),n.reshape(-1,3),uv.reshape(-1,2),meta.reshape(-1,4)])
  va.append(a);ia.append(ind+v0)
  chunks.append((ob.name,ob['collection_id'],id0,ni,float(a[:,2].min()),float(a[:,2].max())))
  id0+=ni;v0+=nv
  if ob['collection_id']==1:ob.hide_set(False)
 v=np.concatenate(va)
 np.save(D/'model.npy',v)
 np.save(D/'indices.npy',np.concatenate(ia))
 (D/'chunks.json').write_text(json.dumps(chunks),'utf8')
 print('VERTICES',v.shape,'TRIANGLES',id0//3, np.min(v,axis=0).round(3),np.max(v,axis=0).round(3),flush=True)
if __name__=='__main__':
 if sys.argv[-1]!='cameras':
  for i in range(28):
   spines(i,(i-5)*100.,(i-4)*100.)
  stamps()
  lace()
  trellis()
  feathers()
  flower()
  buffers()
 animate()
 if sys.argv[-1]!='cameras':
  # Hide the macro set in the aisle in the editable file, swapping at the cut.
  for coll in [relief,vein,skin,tower,string,pollen,wind]:
   for ob in coll.objects:
    for t,shown in [(1,False),(373,True),(625,False)]:
     if coll in (tower,string,pollen,wind):shown=not shown
     ob.hide_render=not shown;ob.hide_viewport=not shown
     ob.keyframe_insert(data_path='hide_render',frame=t);ob.keyframe_insert(data_path='hide_viewport',frame=t)
  s.frame_set(91)
  bpy.ops.wm.save_as_mainfile(filepath=str(D/'Folium.blend'),compress=True)
print('FOLIUM BUILT',flush=True)
