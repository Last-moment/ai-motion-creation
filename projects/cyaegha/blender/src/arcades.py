# 40-60 s. Three built spaces, two clocks and seven lenses.
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import folium as F
from folium import *
D=F.D=F.D/'loom'
D.mkdir(exist_ok=True)
s.name='Cyaegha / an city of light'
s.frame_end=1200
roof=col('10 | roofs and bays')
arches=col('11 | tracery')
glass=col('12 | leading')
bands=col('13 | paths and inlays')
veil=col('14 | the threads of choice')
coin=col('15 | roundels and pinnacles')
def radius(axis,a):return Dxy(a)
def pt(x,y,z):return V((x,y,-z))
def city(z):return pt(2.71*sin(z*.024)+2.09*sin(z*.0386-.9),1.91*sin(z*.038-.33)+1.59*cos(z*.066),z)
def light(z):return pt(1.31*sin(.0274*z)+1.29*cos(.031*z+.341),1.16*cos(.035*z)+1.41*sin(.011*z),z)
def orbit(z):return pt(1.831*sin(z*.087+.76),1.093*cos(z*.066-.29)+.71*sin(z*.093),z)
def dailies():
 R=Random(882);r=R.uniform;ink=R.random
 for block in range(16):
  p=Batch(roof,0);bead=Batch(arches,0)
  for j in range(5):
   z=-46.+block*36.+j*7.2
   # Long flights of alternating belfries, laid on both sides of the same alley.
   for sign in [-1,1]:
    pitch=r(-.042,.093)+.052*sin(.041*z)
    X=Dxy(pitch)*sign;Y=Dxy(pitch+pi*.5)
    for tier in range(2):
     w=r(2.21,4.03)*(1.32 if tier else 1.)
     reach=9.66+3.73*tier+11.81*tier+w+r(-1.27,3.176)
     seed=ink();tall=(r(-7.05,8.91) if not tier else r(1.,24.))
     root=city(z)+X*reach+Y*tall
     h=r(4.02,12.8)+w
     if j%4==1 and tier==0:h+=3.41
     tone=R.choice([1,1,1,6,7]) if not tier else R.choice([2,6,6,7])
     arb=R.choice([4,6,8])
     b=pi/arb
     def mast(a,s,h):
      return root+X*(s*w*sin(a))+Z*(w*s*cos(a))+Y*h
     for k in range(arb):
      a=tau*k/arb+b
      def body(u,v):
       m=a+u*tau/arb
       return mast(m,1.,-34.+34.*v)
      p.patch(body,1,1,0,tone,seed,k)
      def top(u,v):
       m=a+u*tau/arb
       return mast(m,1.19*(1.-v)**1.42+.015,h*v+.12)
      p.patch(top,1,6,1,R.choice([1,1,2,7]),seed,k)
      def flute(u,v):
       a1=a+u*tau/arb
       return mast(a1,1.023+.116*sin(pi*v),-.514+.712*v)
      p.patch(flute,1,3,2,4,seed,k)
      if k<arb//2+1 and not tier:
       def ledge(u,v):
        a1=a+u*tau/arb
        return mast(a1,1.061,-3.753-.129*v)
       p.patch(ledge,1,1,2,3,seed,k)
     if not tier:
      def spindle(u,v):return root+X*(u-.5)*.105+Y*(h*.842+v*3.641)
      bead.patch(spindle,1,1,2,4,seed,0)
      if seed>.39:
       def flag(u,v):
        return root+Y*(h+1.786+(u-.5)*(1.59-v)+.47*sin(pi*v*2.))+X*(v*4.)+Z*v
       bead.patch(flag,1,13,3,2,seed,0)
    # A run of flanking ribs acts as a plinth for the sky bridge.
    seed=ink()
    for k in range(4):
     level=-4.8+k*2.85
     def wire(u,v):
      return city(z-1.+v*11.7)+X*(8.172+1.*k)+Y*(level+(u-.5)*(.736 if k==0 else .112))
     bead.patch(wire,1,5,4,4 if k%2 else 1,seed,k)
   if j%3==0:
    a=.318*sin(z*.0391)+.22*cos(z*.0132)
    center=city(z)
    G=Dxy(a);H=Dxy(a+pi*.5)
    for side in [-1.,1.]:
     q=ink()
     def arch(u,v):
      # Spandrel. A steep ogive with an inset carved channel, open along the axis.
      R0=8.8+(u-.5)*.85
      return center+G*side*R0*(1.-v**4.173)+H*(-16.+v*(26.74+.83*u))+Z*(u-.5)*.23
     p.patch(arch,2,20,5,1,q,0)
     for u0 in [.045,.883]:
      def lead(u,v):return arch(u0+.092*u,v)+Z*.263
      bead.patch(lead,1,20,2,4,q,0)
     for i in range(6):
      k=.444+i*.089
      a1=arch(.491,k)
      def charm(u,v):
       x=2.*u-1.
       return a1+G*x*.172*(.019+sin(pi*v))+H*(-v*(.364+2.21*k))+Z*.51
      bead.patch(charm,2,6,2,4,q,0)
  p.post('Bell towers %02d'%block);bead.post('Canopy %02d'%block)

def glassway():
 R=Random(11410);r=R.uniform;rnd=R.random
 for block in range(17):
  z0=block*72.-75.
  astride=Batch(glass,1);rails=Batch(bands,1)
  for side in range(2):
   # Paired cities in negative space. The long ribs pass through the inner edges of the arcade.
   for k in range(23):
    extent=7.27+.311*k+r(-1.31,2.174)
    a=(k-11)*.069+side*pi+r(-.022,.022)
    wd=r(.235,.993);l=r(19.,81.)
    f=z0+r(-26.,31.);seed=rnd()
    tone=R.choice([1,1,1,6,6,7,2])
    warp=r(-.366,.463)
    def foil(u,v):
     x=u-.5;z=f+l*v
     p=a+.433*sin(.011*z)+warp*(v-.51)*.54
     return light(z)+Dxy(p)*(extent+.181*abs(x)+.091*cos(v*6.77))+Dxy(p+pi*.5)*(x*wd*1.32)
    astride.patch(foil,2,10,6,tone,seed,k)
    if k%2==0 or seed>.654:
     where=R.choice([0.,1.,.5])
     gleam=R.choice([4,4,5,2,3,3,1])
     def vein(u,v):
      return foil(where+(u-.5)*.114,v)-Dxy(a)*.23
     rails.patch(vein,1,13,7,gleam,seed,float(side))
   for k in range(6):
    f=z0+12.06*k+r(-2.1,2.1)
    orient=side*pi+.285*sin(f*.013)+.497
    seed=rnd();t=r(.94,2.2);dist=r(6.82,10.31)
    def gate(u,v):
     a=orient+(v-.46)*t
     return light(f)+Dxy(a)*(dist+(u-.5)*.137+.35*cos(13.44*v))+Z*(3.674*sin(v*pi))
    astride.patch(gate,1,30,7,R.choice([2,3,4,5]),seed,1.)
    for l in range(9):
     v=(l+.27)/9.
     a=orient+(v-.46)*t;Q=gate(.5,v)
     m=r(.117,.541)
     def point(u,v):
      return Q+(Dxy(a)*((v-.5)*2.93)+Dxy(a+pi*.5)*((u-.5)*1.361)+Z*.357)*m
     rails.patch(point,1,1,8,R.choice([2,4,5]),seed,1.)
  # Outside the avenue, a different density of distant, unbounded stars.
  for k in range(143):
   z=z0+r(0.,72.);a=r(0,tau);p=Dxy(a)
   d=r(2.61,24.);l=r(1.6,22.7);width=r(.009,.064)
   off=light(z)+p*d
   def line(u,v):return off-Z*l*v+Dxy(a+pi*.5)*(u-.5)*width
   rails.patch(line,1,1,7,R.choice([5,6,4,3,2]),rnd(),d)
  astride.post('Fanlight %02d'%block);rails.post('Chased rails %02d'%block)

def ribbonwork():
 R=Random(950219);r=R.uniform;rnd=R.random
 for i in range(14):
  u=i*24.-27.
  ctr=orbit(u);oro=Batch(veil,2);jewels=Batch(coin,2)
  for j in range(7):
   # Each hoop is continuous and has a bevel, a polished underside and an engraved inner rim.
   a=r(0.,tau)
   D=Dxy(a);G=Dxy(a+pi*.5)
   incl=r(.27,1.273)*(-1 if j%2 else 1)
   T=G*cos(incl)+Z*sin(incl)
   N=Z*cos(incl)-G*sin(incl)
   b=r(.0,tau)
   d=r(6.39,12.932) if j<5 else r(12.01,17.2)
   seed=rnd();size=[1.58,2.31,.32,.532,1.176,.642,2.414][j]*r(.73,1.181)
   color=[4,2,3,4,1,7,5][j]
   tilt=.217+r(.0,.987)
   def ribbon(a,u,height):
    ang=a*tau;twist=sin(ang*3.+b)
    eye=D*cos(ang)+T*sin(ang)
    q=d*(1.+.128*sin(ang*3.+b)+.087*cos(ang*5.+b))
    a0=tilt+.674*sin(ang*2.-b)
    spin=eye*cos(a0)+N*sin(a0)
    norm=N*cos(a0)-eye*sin(a0)
    ring=ctr+eye*q+N*(1.081*twist+.76*cos(2.*ang+b))
    return ring+spin*(u*size)+norm*(height+.036*size*cos(pi*u))
   def band(x,v):return ribbon(v,x-.5,.0)
   oro.patch(band,4,84,10,color,seed,u)
   for side in [-1.,1.]:
    def bevel(x,v):return ribbon(v,.5*side+.04*sin(x*pi)*side,-.113*x)
    oro.patch(bevel,2,84,11,4 if j%2 else 3,seed,u)
   if j in [1,3,5]:
    for n in range(2):
     def thread(x,v):
      return ribbon(v,.635+.186*n+.037*(x-.5),.237*n)
     jewels.patch(thread,1,84,12,4 if n else 5,seed,u)
   if j in [0,1,4]:
    for k in range(24):
     x=(k+.276)/24.
     center=ribbon(x,.81,.116)
     P=(ribbon(x+.001,.81,.116)-center).normalized()
     L=(ribbon(x,.93,.116)-center).normalized()
     M=L.cross(P).normalized()
     tall=.284+.189*sin(k*1.17)
     def diamond(c,v):
      angle=c*tau;z=2.*v-1.
      return center+L*tall*z+(P*cos(angle)+M*sin(angle))*.142*(1.-abs(z))
     jewels.patch(diamond,5,2,13,5 if k%3==0 else 4,seed,u)
  for k in range(7):
   x=r(.0,6.28);r0=r(3.1,10.6);r1=r(1.,2.81)
   th=r(-1.86,1.32);seed=rnd()
   def tie(a,v):
    z=u+v*31.
    return orbit(z)+Dxy(x+th*v)*r0+Dxy(x+th*v+pi*.5)*((a-.5)*r1*.136+1.47*sin(4.73*v))
   jewels.patch(tie,1,32,12,R.choice([4,5,2,3]),seed,u)
  oro.post('Inner folds %02d'%i);jewels.post('Turquoise links %02d'%i)

def keys(q,li):
 return smoothpath(q,*li)
def tour(k,u):
 if k==0:
  z=1.759*(u+48.)
  base=city(z)
  E=base+V((.912*sin(u*.077),1.922*sin(.041*u)+3.631*cos(.059*u),0.))
  yaw=keys(u,[(-48,-11.),(-26,11.),(-1,3.),(17,-17.),(43,21.),(68,-23.),(89,-9.),(118,22.),(145,1.)])
  pitch=keys(u,[(-48,-3.),(-18,-6.),(0,5.),(23,-18.),(45,7.),(71,-5.),(96,14.),(115,-21.),(145,-3.)])
  bank=keys(u,[(-48,-6.),(-17,11.),(4,-7.),(29,-15.),(51,16.),(81,-14.),(113,24.),(123,16.),(144,-2.)])
  mm=keys(u,[(-48,17.),(-14,12.),(5,19.),(39,12.35),(61,14.97),(91,11.7),(116,14.21),(144,11.92)])
 elif k==1:
  t=u-144.;z=t*2.866
  E=light(z)+V((.972*sin(.061*t+.49),.813*cos(.041*t),0.))
  yaw=keys(t,[(0.,1.),(19,16.),(41,-11.),(67,3.),(96,14.),(111,1.),(137,-9.),(157,12.),(179,1.),(198,13.),(226,-14.),(237,-13.),(261,23.),(280,6.),(289,-2.)])
  pitch=keys(t,[(0.,.0),(19,4.),(48,-17.),(63,7.),(87,14.),(116,-13.),(141,2.),(168,-16.),(207,8.),(229,-11.),(258,3.),(277,8.),(290,1.)])
  bank=keys(t,[(0,7.),(27,29.),(52,-17.),(67,-7.),(101,19.),(118,9.),(134,-23.),(156,-8.),(176,23.),(190,7.),(216,-17.),(248,9.),(270,31.),(286,1.)])
  mm=11.174+1.51*cos(t*.061-.37)
 else:
  t=u-432.
  z=t*.903
  E=orbit(z)+V((2.366*sin(t*.057+.53),1.371*cos(t*.063),0.))
  yaw=keys(t,[(0,-4.),(27,29.),(43,49.),(65,6.),(91,-37.),(104,-51.),(127,-16.),(151,7.),(177,39.),(201,2.),(222,-31.),(239,-6.),(249,18.),(267,-3.),(292,4.)])
  pitch=keys(t,[(0,8.),(21,-10.),(46,10.),(81,22.),(116,-24.),(131,5.),(168,-12.),(194,19.),(221,-7.),(256,-18.),(267,6.),(291,2.)])
  bank=keys(t,[(0,-7.),(27,-26.),(58,24.),(86,12.),(110,-16.),(138,-5.),(152,13.),(180,-12.),(218,23.),(238,11.),(261,-12.),(287,3.)])
  mm=keys(t,[(0,9.),(37,17.2),(60,12.),(107,19.),(151,11.),(181,17.6),(200,12.),(224,19.),(260,11.),(288,12.)])
 fwd=V((sin(radians(yaw))*cos(radians(pitch)),sin(radians(pitch)),-cos(radians(yaw))*cos(radians(pitch))))
 return E,fwd,bank,mm

def filigree():
 R=Random(4279053);r=R.uniform;rand=R.random
 for i in range(15):
  z=i*32.-40.
  rise=Batch(arches,0);rain=Batch(roof,0)
  for t in range(12):
   v0=z+32*t/12.
   y0=-7.91+.423*sin(v0*.017)
   for j in [-1.,1.]:
    def stair(u,v):return city(v0+v*32./12.)+Y*(y0+v*.135)+X*j*(u*10.07+.013)
    rise.patch(stair,1,1,14,1 if i%3 else 7,rand(),t)
   if t%2==0:
    w=r(.86,2.113);height=r(1.13,3.61)
    for side in [-1.,1.]:
     E=city(v0)+X*7.04*side+Y*y0
     def anchor(u,v):
      a=u*tau+pi*.25
      return E+(X*cos(a)+Z*sin(a))*.482*(1.+.081*sin(20.*v))+Y*v*height
     rise.patch(anchor,4,5,2,6 if t%3 else 3,rand(),3.)
  for d in [-1.,1.]:
   for k in range(4):
    w=[.093,.367,.062,.127][k]
    def rail(u,v):
     a=z+v*33.12
     return city(a)+Y*(-7.63+.412*sin(a*.017))+X*d*(2.934+1.253*k+w*(u-.5))
    rise.patch(rail,1,12,2,3 if k%2 else 4,rand(),0.)
   for l in range(5):
    dx=d*(5.661+1.041*l)
    roofY=8.77+1.178*l
    def flank(u,v):
     a=z+35.4*v
     return city(a)+Y*(roofY+1.852*sin(a*.097)+u*.149)+X*(dx+.94*sin(.077*a)) 
    rise.patch(flank,1,18,4,[4,1,2,1,4][l],rand(),0.)
   for m in range(2):
    at=city(z+16.*m)+X*d*6.338+Y*(7.116+.983*sin(i*.823))
    h=r(3.71,7.25)
    def silk(u,v):
     x=2.*u-1.
     return at+X*(x*.956+.671*v*v*d)-Y*(v*(h-.616*abs(x)))-Z*(.718*sin(v*7.+i)+.236*x)
    rise.patch(silk,4,11,15,2 if i%3 else 1,rand(),1.)
  for k in range(47):
   z0=z+32.*rand();a=tau*rand()
   t=r(1.749,10.413);size=r(.047,.49)
   P=city(z0)+Dxy(a)*t
   U=Dxy(a+1.673);T=Dxy(a-.511)+Z*r(-1.,1.)
   def flake(u,v):
    return P+size*(U*(u-.5)*(sin(v*pi)**.766+.042)+T*(v-.5)*1.516+Z*abs(u-.5)*.28)
   rain.patch(flake,2,5,16,R.choice([2,2,2,2,4,5,3]),rand(),z0)
  rise.post('Causeway %02d'%i);rain.post('Blizzard %02d'%i)
 for i in range(19):
  z0=i*58.-65.
  tap=Batch(glass,1);tic=Batch(bands,1)
  for k in range(14):
   a=r(-.94,.91)+R.choice([0.,pi])
   z=z0+58.*rand();rad=r(5.471,14.71)
   delta=r(-.461,.273);len0=r(11.147,31.4)
   sep=r(.015,.092);colour=R.choice([2,3,4,5]);gx=rand()
   for j in range(7):
    offs=j*.066-.177;duration=R.choice([.876,1.,1.,1.071])
    def bar(u,v):
     q=z+v*len0*duration+(.765 if j%2 else -.17)
     return light(q)+Dxy(a+delta*v+.017*j)*(rad+sep*(u-.5)+offs*.77)
    tap.patch(bar,1,6,7,colour,gx,.5)
  for j in range(56):
   a=r(-.943,.964)+R.choice([0.,pi])
   z=z0+58.*rand();rad=r(4.935,11.6)
   S=r(.03,.121);h=R.choice([1.,1.,1.87,2.38])
   cen=light(z)+Dxy(a)*rad
   G=Dxy(a+pi*.5);H=Z+Dxy(a)*.543
   seed=rand();color=R.choice([2,2,3,4,5])
   for x in range(4):
    for y in range(4):
     if rand()<.41:continue
     def note(u,v):return cen+(G*(u*.765+x)+H*h*(v*.865+y))*S
     tic.patch(note,1,1,8,color,seed,3.)
  tap.post('Silk fibers %02d'%i);tic.post('Floats %02d'%i)

def animate_cities():
 poses=np.zeros((768,13),dtype='f4')
 for k,(start,stop,title) in enumerate([(-48,144,'I. Peristyle'),(144,432,'II. Wire and smoke'),(432,720,'III. Calligraphic rings')]):
  data=bpy.data.cameras.new(title);ob=bpy.data.objects.new(title,data);rig.objects.link(ob)
  data.clip_start=.037;data.clip_end=373.;data.sensor_fit='HORIZONTAL';data.sensor_width=36.
  ob.rotation_mode='QUATERNION';mark=s.timeline_markers.new(title,frame=start+49);mark.camera=ob
  if k==0:s.camera=ob
  prev=None
  for u in range(start,stop):
   E,d,bank,mm=tour(k,u)
   right=d.cross(Y).normalized();up=right.cross(d).normalized();a=radians(bank)
   ex=right*cos(a)+up*sin(a);ey=up*cos(a)-right*sin(a)
   rot=Matrix([ex,ey,-d]).transposed().to_quaternion()
   if prev is not None and prev.dot(rot)<0:rot.negate()
   prev=rot.copy()
   ob.location=E;ob.rotation_quaternion=rot;data.lens=mm
   for prop in ['location','rotation_quaternion']:ob.keyframe_insert(data_path=prop,frame=u+49)
   data.keyframe_insert(data_path='lens',frame=u+49)
  dg=bpy.context.evaluated_depsgraph_get()
  for u in range(start,stop):
   s.frame_set(u+49);cam=ob.evaluated_get(dg);mw=cam.matrix_world
   m=mw.to_3x3().transposed()
   poses[u+48]=[*mw.translation,*m[0],*m[1],*(-m[2]),cam.data.lens*(16./9.)/cam.data.sensor_width]
 np.save(D/'lenses.npy',poses)
if sys.argv[-1]!='cameras':
 dailies();glassway();ribbonwork();filigree();buffers()
 for o in batches:
  for k,frame in enumerate([1,193,481]):
   o.hide_render=o['collection_id']!=k;o.hide_viewport=o.hide_render
   for prop in ['hide_render','hide_viewport']:o.keyframe_insert(data_path=prop,frame=frame)
animate_cities()
s.frame_end=768
s.frame_set(81)
if sys.argv[-1]!='cameras':
 bpy.ops.wm.save_as_mainfile(filepath=str(D/'Arcades.blend'),compress=True)
print('ARCADES READY',flush=True)