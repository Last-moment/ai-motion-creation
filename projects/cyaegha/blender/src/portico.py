# 04B / a gate suspended on the last red seam of the sky
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import folium as F
from folium import *
F.D=F.D/'court'
D=F.D;D.mkdir(exist_ok=True)
s.name='Cyaegha 04B  •  Porte de nacre'
s.frame_end=247
SPEED=3.28
OFFSET=864.
SCALE=10.61
ZEN=SPEED*144.+SCALE*3.148
framec=col('08 / Folding arcade')
frameg=col('09 / Kites and silk')
def atelier():
 for k in range(1,23):
  if 6<=k<12:continue
  spines(200+k,100.*(k-2),100.*(k-1))
 lace();trellis();stamps();feathers()
 flower()
 # Each successive point is registered to the old bridge. Foils retain their 3D z.
 R=Random(254);U=R.uniform
 for era,count in enumerate([14,16]):
  for k in range(count):
   distance=(k*24.-4. if not era else SPEED*105.+OFFSET+k*26.)
   radius=U(9.74,12.91)
   phase=(.0174*(distance-41.)+.09*sin(.017*distance))*(.24 if k<5 and not era else .82)
   skew=(.06 if not era else -.06)*cos(k*1.371)
   center=base(distance)
   key=Batch(framec,0);fan=Batch(frameg,0)
   def polar(r,h,z):
    a=phase+z*skew*.099
    return center+Dxy(a)*r+Dxy(a+.5*pi)*h+Z*z
   # The pinched curves follow the cut of the navette.
   for side in [-1.,1.]:
    d=U(-1.,1.)*.53
    cl=R.choice([4,5,4,3,3,5])
    def arcade(u,v):
     x=(u-.5)*2.;t=(v-.5)*2.
     span=radius*(.018+max(0.,1.-t*t)**.751)
     return polar(side*(span+x*(.273+.52*abs(t))+.081),t*radius*1.362+1.85,abs(x)*-.66+t*1.14+d)
    key.patch(arcade,2,36,2,1 if k%3 else 6,R.random(),1.)
    for i in range(2):
     def bar(u,v):
      return arcade(i,v)+Dxy(phase)*(u-.5)*(.243 if i==0 else .134)+Z*.097
     key.patch(bar,1,36,1,cl if i else 4,R.random(),1.)
    for j in range(7):
     b=.049+j*.133
     start=arcade(.5,b)
     def leaf(u,v):
      x=2.*u-1.
      return start+polar(side*(v*5.32+x*(.013+sin(pi*v)*1.264)),2.1*v+x*(.281+.87*sin(pi*v)),v*6.+abs(x)*.251)-center
     fan.patch(leaf,2,9,3,R.choice([1,2,3,6,7]),R.random(),0.)
    for j in range(4):
     w=[.096,.32,.69,.106][j]; shift=[-1.1,-.69,.1,1.24][j]
     r=U(3.,6.)
     def strip(u,v):
      z=distance+47.*v
      a=phase+.73*v+.28*j
      return base(z)+Dxy(a)*(side*(7.92+shift+sin(6.1*v)*1.415+(u-.5)*w))+Dxy(a+pi*.5)*(r*cos(4.*v)+shift)
     key.patch(strip,1,24,2,[4,1,2,5][j],R.random(),1.)
   key.post('Arch  /  %d.%02d'%(era,k))
   fan.post('Leaf  /  %d.%02d'%(era,k))
 buffers()

def stance(k,door):
 z=SPEED*k+OFFSET*door
 loc=base(z)+V((.59*sin(.112*k+.91),.678*sin(.073*k-.67),0))
 aim=V((0.,0.,-1.))
 if not door:
  # Frame the marquise at an oblique angle, then align with its table.
  a=ease((k-73.)/29.)
  corner=V((smoothpath(k,(68,1.),(102,-2.93,-.142),(116,-3.24,.164),(130,-.513,.121),(143,.0)),smoothpath(k,(68,1.),(108,1.51,.127),(117,2.05),(131,.46,-.061),(143,.0)),.0))
  loc=loc.lerp(corner*SCALE-Z*z,a)
  yaw=smoothpath(k,(0,7.),(22,-10.,-.28),(34,-4.,1.14),(60,24.,.417),(75,12.,-1.762),(91,-18.,-.36),(98,-16.))
  pitch=smoothpath(k,(0,4.),(26,7.),(42,-12.,-.243),(62,12.,.774),(71,13.),(88,-13.),(101,-7.))
  roll=smoothpath(k,(0,6.),(26,23.),(40,14.,-2.),(56,-22.,-1.),(66,-26.),(90,11.,.923),(108,23.),(125,5.,-1.269),(144,-12.,-.362))
  mm=smoothpath(k,(0,13.),(25,11.23),(54,9.),(84,11.35),(103,14.36),(122,16.63),(144,19.8))
  target=V((smoothpath(k,(70,.0),(104,-.67,-.02),(121,-.459,.063),(139,.0)),smoothpath(k,(70,.0),(105,.339),(122,-.142),(140,.0)),2.966))*SCALE-Z*ZEN
 else:
  yaw=smoothpath(k,(119,0.),(144,1.,1.017),(160,27.,1.031),(166,29.),(187,-12.,-1.836),(204,-26.),(225,9.,1.12),(241,14.13,-.621),(250,2.,-.97))
  pitch=smoothpath(k,(119,3.),(144,-2.,.372),(168,17.),(195,-14.),(210,-2.,1.341),(221,11.),(236,3.),(246,-4.))
  roll=smoothpath(k,(119,1.),(144,-11.,-.31),(165,-24.),(190,26.,.92),(206,29.),(220,4.,-1.838),(235,-34.,-.117),(247,-29.,2.18))
  mm=smoothpath(k,(120,15.),(144,12.12),(166,10.21),(184,12.77),(206,9.32),(219,10.21),(247,11.57))
 v=V((sin(radians(yaw))*cos(radians(pitch)),sin(radians(pitch)),-cos(radians(yaw))*cos(radians(pitch))))
 if not door:
  v=v.lerp((target-loc).normalized(),ease((k-76.)/32.)).normalized()
  if k>=143:v=aim
 return loc,v,roll,mm
def lens(door):
 title=['01 / Chancel','02 / Cusp'][door]
 data=bpy.data.cameras.new(title);ob=bpy.data.objects.new(title,data);rig.objects.link(ob)
 data.clip_start=.039;data.clip_end=681.;data.sensor_fit='HORIZONTAL';data.sensor_width=36.
 ob.rotation_mode='QUATERNION'
 mark=s.timeline_markers.new(title,frame=1+144*door);mark.camera=ob
 if door==0:s.camera=ob
 prev=None
 for k in range(247):
  loc,d,roll,mm=stance(k,door)
  right=d.cross(Y).normalized();up=right.cross(d).normalized()
  a=radians(roll)
  ex=right*cos(a)+up*sin(a)
  ey=up*cos(a)-right*sin(a)
  rot=Matrix([ex,ey,-d]).transposed().to_quaternion()
  if prev is not None and prev.dot(rot)<0:rot.negate()
  prev=rot.copy()
  ob.location=loc;ob.rotation_quaternion=rot;data.lens=mm
  for prop in ['location','rotation_quaternion']:ob.keyframe_insert(data_path=prop,frame=k+1)
  data.keyframe_insert(data_path='lens',frame=k+1)
 poses=np.zeros((247,13),dtype='f4')
 dg=bpy.context.evaluated_depsgraph_get()
 for k in range(247):
  s.frame_set(k+1)
  cam=ob.evaluated_get(dg)
  mw=cam.matrix_world
  mat=mw.to_3x3().transposed()
  poses[k]=[*mw.translation,*mat[0],*mat[1],*(-mat[2]),cam.data.lens*(16./9.)/cam.data.sensor_width]
 return poses
if sys.argv[-1]!='cameras':
 atelier()
 for ob in batches:
  if ob['collection_id']==1:
   ob.scale=(SCALE,)*3
   ob.location=V((0.,0.,-ZEN))
np.save(D/'camera.npy',np.stack([lens(0),lens(1)]))
for x,y in [(18,'FOLD'),(90,'CROWN'),(126,'MARQUISE'),(144,'TABLE'),(216,'DAWN')]:s.timeline_markers.new(y,frame=x+1)
s.frame_set(116)
if sys.argv[-1]!='cameras':
 bpy.ops.wm.save_as_mainfile(filepath=str(D/'Gate.blend'),compress=True)
print('GATE BUILT',ZEN,flush=True)