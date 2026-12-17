"""F6421–6708. The wire rosette opens over the head of a book tower.
The sheets catch on a single moving sheet of tinted paper. An ink and
enamel print then becomes the first face of the magic lantern.
"""
from vellum import *
import v3tower
import v3bloom
def leaves(g,t,h,point,a,alpha,border=.0):
 if alpha<.002:return
 p=mount(g,'v3paper','slips_f','velo3_folio_v')
 g.c.enable_only(gl.DEPTH_TEST|gl.BLEND)
 g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 uniforms(p,scene=(.0,h+19.,a,.982),opacity=alpha,jitter=g.jitter,
   iris=arr(g.pupil)*.023,warp=(*point,border,.0))
 g.rect['v3paper'].render(vertices=6*16*13,instances=225)
def flight(h):
 tilt=.462+.0948*h
 # Residual yaw already present in the journal plate was estimated by point tracks.
 # Only the lens moves; the film is played at exactly one source frame per time step.
 native=curve(h,(-9.,.0,.018),(20.,.504,.02),(64.,1.462,.0214),
     (110.,2.21,.0112),(149.,2.494,.0042),(192.,2.605,.0011),(238.,2.643,.0))
 q=sm(-8.,22.,h)
 z=curve(h,(-10.,.19,.047),(-3.,.604,.063),(8.,1.177,.042),(23.,1.524,.007),
       (53.,1.496,-.001),(109.,1.534,.003),(156.,1.44,-.003),(188.,1.543,.003),(238.,1.421,-.001))
 x=.074*cos(.063*h+.946)*q
 y=.087*sin(.063*h+.946)*q
 return (x,y),tilt,native,z
def portal(g,t):
 j=g.current;h=t-6421.
 n=max(0,min(242,j-6413))
 point,a,spun,z=flight(h)
 shade=sm(13.,36.,h)*sm(224.,176.,h)
 screen(g,'velo3_cour',over=j<6443,tex=(('tower',('Local/Scriptorium',n)),),h=h,lens=(.5,.5,z,a+spun),point=point,
        emulsion=(.056+.44*sm(13.,-7.,h),shade,g.a,1.+.127*shade+.029*g.a))
def vault(g,t):
 h=t-6421.
 point,a,spun,z=flight(h)
 if g.current<6443:v3bloom.scene(g,t,h+288.)
 portal(g,t)
 # Foreground bays reveal the shelves at the interior edge of the skylight.
 v3tower.translate(g,h,a,point,.953*sm(12.,32.,h)*sm(220.,191.,h))
 leaves(g,t,h,point,a,sm(-10.,15.,h)*sm(229.,206.,h)*.982)
 motes(g,t,6421,.763*sm(.0,27.,h)*sm(216.,191.,h),.711)
def placement(h):
 u=h-54.
 # The page travels continuously, with the nearest edge banking into the drum.
 a=.071+.10747*u
 z=1.204*exp(-.01461*u)
 eye=arr(shift(a,(.293*z,.083*z)))
 base=arr(shift(.071,(.293*1.204,.083*1.204)))
 x=.025+base[0]*cos(.118*u)+.106*sin(.118*u)-eye[0]
 y=.009+base[1]*cos(.118*u)+.114*sin(.118*u)-eye[1]
 return x,y,z,a
def print_plate(g,h,j,bloom=1.,black=1.,etch=1.,place=None):
 actor=('Motion/Saya1',max(0,min(239,j-6642+52)))
 art='../Segments/03/Project/Art/'
 if place is None:place=placement(h)
 screen(g,'velo3_press',tex=(('figure',actor),('floret','Refrain/etch'),('orbit5','Refrain/garland'),
   ('lattice',art+'folioStem'),('branch',art+'folioVein')),over=True,place=place,drive=(h,bloom,black,etch))
def writing(g,t):
 h=t-6655.
 j=g.current
 transfer=sm(-10.,-3.,h)
 k=sm(35.3,38.43,h)
 printed=sm(-10.,-.5,h)
 print_plate(g,h,j,transfer,k,printed)
 x,y,z,a=placement(h)
 cx,cy=shift(a,(.293*z,.083*z))
 peel=sm(-9.,10.,h)
 leaves(g,t,t-6421.,((x+cx)*peel,(y+cy)*peel),.0948*(t-6421.)+.47,
   .947*sm(-11.,-2.,h)*sm(48.,25.,h),.321*peel)
 motes(g,t,6655,sm(-8.,7.,h)*.731,.61)
def paint(g,t):
 if g.current<=6652:vault(g,t)
 if g.current>=6644:writing(g,t)
