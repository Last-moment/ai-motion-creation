"""The suspended garden • 1:42.217–1:47.017 / F6133–6420.
The same camera moves along the back of a filigree brace, banks under the
rosette, then follows a single enamel seed through the opening in its core.
"""
from aviary_sculpt import *
START=6133
SUN=unit(arr([.386,.678,.81]))
LIGHT=camera((0,0,0),SUN)
def shutter(j):return .327 if j<6265 else .459 if j<6379 else .368
def strike(t):
 h=t-START
 return (.898+.102*cos(pi*(int((h+.4)/18.)+1)))*exp(-((h+.41)%18.)*.195)
def location(r,a,z):return arr((r*cos(a),r*sin(a),z))
def head(h):
 return ry(.116+.083*sin(h*.015))@rx(.187-.137*cos(h*.013))@rz(-.00311*h-.243)
def track(h):
 # Easing through the braces follows the drum figure with changes of travel,
 # not screen-space oscillation. Angles are unwrapped.
 a=curve(h,(0,-2.986,.073),(18,-1.927,.042),(36,-1.25,.052),(54,.086,.06),(88,1.267,.039),(119,2.691,.047),(143,4.119,.079),(160,5.295,.042),(198,6.198,.017),(233,6.781,.014),(264,7.311,.024),(288,8.838,.056))
 r=curve(h,(0,5.739,.111),(19,7.348,.016),(40,7.775,.052),(54,9.421,.098),(78,10.849,.03),(105,11.31,-.049),(132,8.441,-.126),(154,6.646,.018),(185,6.29,-.048),(218,2.907,-.058),(245,1.836,-.021),(272,.171,-.012),(288,.0,.0))
 z=curve(h,(0,5.961,-.144),(16,4.44,-.053),(41,2.686,-.073),(55,1.114,-.141),(81,-1.487,-.056),(107,-2.629,-.068),(130,-5.71,-.229),(155,-10.77,-.129),(177,-13.27,-.157),(195,-17.096,-.317),(216,-21.238,-.043),(236,-21.094,.082),(251,-18.163,.254),(266,-9.547,.986),(278,4.782,1.241),(288,17.641,1.616))
 E=location(r,a,z)
 lead=curve(h,(0,.76,-.011),(19,.548,-.003),(42,.697,.002),(66,.688,-.005),(95,.649,-.007),(127,.53,-.012),(151,.486,.016),(180,.928,.008),(216,.476,-.016),(251,-.131,-.022),(288,.0,.0))
 r2=curve(h,(0,7.894,-.091),(19,6.08,-.028),(51,8.889,.023),(78,7.91,-.061),(105,6.734,-.058),(124,4.256,-.137),(140,2.731,-.085),(171,1.086,-.026),(196,.31,-.012),(216,-.891,-.013),(235,-1.091,.021),(254,-.172,.028),(276,0.,0.),(288,1.19,.188))
 z2=curve(h,(0,3.328,-.043),(24,2.941,-.029),(52,.71,-.067),(75,-.737,-.041),(102,-1.464,-.007),(124,-1.188,.023),(144,-.368,.0),(207,-.093,.003),(257,.016,.047),(272,4.411,1.19),(288,25.26,1.29))
 T=location(r2,a+lead,z2)
 roll=curve(h,(0,.157,.047),(19,1.175,.021),(37,1.052,-.031),(52,.786,-.003),(72,1.662,.043),(94,2.124,-.01),(110,1.876,-.021),(129,1.934,.048),(144,3.77,.148),(163,5.496,.042),(181,5.943,.016),(202,6.411,.014),(216,6.467,.008),(230,6.477,-.011),(251,6.179,-.018),(268,5.735,-.047),(279,5.334,-.016),(288,5.239,-.005))
 lens=curve(h,(0,.486,.013),(16,.669,-.003),(38,.584,-.007),(54,.413,-.003),(76,.63,.008),(106,.759,-.004),(130,.487,-.009),(150,.437,.006),(179,.623,.002),(207,.748,.002),(227,.779,.002),(250,.847,.006),(270,.549,-.013),(288,.665,.006))
 focus=curve(h,(0,3.76,.021),(44,4.31,.018),(88,5.61,.021),(124,5.124,.091),(155,11.3,.116),(216,20.451,.031),(251,16.73,-.364),(270,4.214,-.169),(288,11.,.11))
 pupil=.023+.028*sm(119.,177.,h)-.043*sm(246.,276.,h)
 A=head(h)
 eye=A@E
 goal=A@T
 if h>269.:
  direction=unit(goal-eye)
  aim=unit(mix(direction,arr((.06564729,-.17550631,.98228711)),sm(269.,287.,h)))
  goal=eye+aim*np.linalg.norm(goal-eye)
 return eye,goal,roll,lens,focus,pupil

def march(b,z):
 x=unit(np.cross(b[1],z))
 y=unit(np.cross(z,x))
 return np.stack((x,y,z))
@lru_cache(maxsize=1)
def transport():
 e,t,_,_,_,_=track(173.)
 base=camera(e,t,0.)
 frames=[base]*176
 for i in range(172,-2,-1):
  e,t,_,_,_,_=track(i)
  base=march(base,unit(t-e))
  frames[i+1]=base
 return frames
def pathView(e,t,h,r):
 if h>=173.:return camera(e,t,r)
 # Reproject the neighbouring tangents onto the moving camera plane and
 # interpolate there. This avoids gimbal snaps as the eye crosses the poles.
 frames=transport()
 k=int(math.floor(h))
 p=mix(frames[k+1],frames[k+2],h-k)
 return rz(r)@march(p,unit(t-e))

def arcade(setpart,h,A,b):
 # Disjoint floating bays. The bays separate in five successive beats and
 # leave the central flower isolated while the distant city remains visible.
 def anchor(k):
  a=-1.95+k*.615
  r=13.104+1.172*sin(.962*k)+1.132*exp(-sq((k-5.)*1.02))+1.819*sm(5.,7.,k)
  z=2.859-.982*k+1.521*cos(k*.571)
  return location(r,a,z)
 for k in range(8):
  a=-1.95+k*.615
  wide=sm(117.,201.,h)
  fly=sm(223.,268.,h)
  q=out((h-18.*k+17.997)/23.,3.4)
  light=exp(-sq((h-18.*k+15.401)/6.916))
  m=1.221+.249*sin(k*3.187+.571)
  def offset(n):
   g=-1.95+.615*n
   return location(6.78*wide+3.914*sm(101.+n*7.,195.+n*5.,h)+12.1*fly,g,-2.871*wide-7.638*fly)
  pos=anchor(k)+offset(k)
  T=rz(a)@ry(.052*cos(.971*k))
  rotation=A@T@rx(-pi*.5)@ry(-pi*.5)
  setpart('arch',trs(A@pos,m,rotation),light,.14)
  if k not in (2,5,7):
   start=pos
   stop=anchor(k+1)+offset(k+1)
   mid=.5*(stop+start)
   x=unit(stop-start); normal=unit(np.cross(x,arr((0,0,-1))))
   y=unit(np.cross(normal,x))
   basis=np.array([x,y,normal]).T
   setpart('archlet',trs(A@mid,(np.linalg.norm(stop-start)/5.336,1.32,.97),A@basis),light,.18)
  pos=pos+[0.,0.,-.15]
  R=A@rz(a+pi+.154*sin(a))@ry(.231-1.55*q)@rx(1.189-1.268*q)
  setpart('leaf',trs(A@pos,1.126-.169*k/8.,R),light,.23)
  if k<7:
   G=rz(a+pi-.375)@ry(.871+1.09*q)@rx(-.463+1.346*q)
   orig=A@(pos+T@arr([.0,.0,2.401]))
   setpart('leaf',trs(orig,.736,A@G),light*.873,.539,.89)
 # Distant lantern towers hang from traces of the next conservatory.
 for k in range(8):
  a=2.3999*k+.354
  p=location(33.+11.7*cos(k*1.182),a,4.116+10.722*sin(.717*k))
  R=rz(.189*sin(a))@rx(-.317+.651*cos(k*1.631))@ry(k*1.3)
  scale=.893+.476*cos(k*1.731+.418)
  for i in [-1,0,1]:
   pos=p+R@arr((i*8.92,.0,.0))
   setpart('arch',trs(pos,2.138*scale,R),.0,.488)
   if i<1:setpart('archlet',trs(pos+R@arr((4.46,0,0)),(8.92/5.336,1.221*scale,1.17),R),.0,.448)

def effect(j,p):
 h=j-START
 beat=strike(j)
 lift=sm(91.,213.,h)
 dash=sm(258.,279.,h)
 fast=exp(-sq((h-144.)/6.5))
 bright=exp(-sq((h-216.)/7.2))
 cut=exp(-h/4.)
 p.update(chem=(.241-.096*lift,.144+.059*beat+.096*bright,1.001+1.226*beat+.78*fast+.875*dash,.041),
          color=(1.059,1.093,1.011+.033*bright,0.),
          smear=(.009,-.036,.029*beat+.038*fast+.072*cut+.089*dash*(1.-sm(277,285,h)),0.),
          burn=(.929,.969,1.,.036*bright+.098*dash))
 return p
def sq(v):return v*v

@lru_cache(maxsize=1)
def spices():
 r=random.Random(6914)
 return [(r.uniform(0,TAU),r.uniform(2.5,13.2),r.uniform(-18.,8.),r.uniform(.032,.19),r.uniform(.003,.011),r.random()) for i in range(199)]
def group(h,pose,beat):
 A=head(h)
 def setpart(k,o,a=0.,b=0.,c=0.):
  o[3,:3]=(a,b,c)
  pose.setdefault(k,[]).append(o)
 def spin(n):return rz(TAU*n/5.)
 arcade(setpart,h,A,beat)
 lift=sm(88.,207.,h)
 depart=sm(243.,275.,h)
 opening=sm(252.,272.,h)
 for j in range(5):
  release=out((h-18*j-16.)/34.,3.2)
  stage=out((h-18*j-126.)/33.,3.381)
  punch=h-18*j-126.
  tap=exp(-max(.0,punch)*.075) if punch>-.48 else 0.
  step=1.61*sat(punch/29.)-.178
  plate=spin(j)
  R=plate@rz(.118-.214*lift)@ry(.753-.541*stage-.242*lift+.068*tap+1.041*depart)
  v=plate@arr([5.92*depart,0.,-.412*depart])
  setpart('tepal',trs(A@v,1.,A@R),.506*tap+.133*beat+.437*exp(-sq((h-220.-j)/5.71)),step,j/5.)
  R=plate@rz(.529+.119*lift)@ry(.211-.422*release-.06*stage+.46*depart)
  v=R@arr([2.646*depart,0.,.043])
  setpart('spear',trs(A@v,1.,A@R),.164*beat,release,j/5.)
  R=plate@rz(.359+.163*lift+.091*release)@ry(.161-.154*release)
  v=R@arr([2.811*depart,.0,.032])
  ripple=(h+18.-j*18.+144.)%144.
  setpart('brace',trs(A@v,1.,A@R),.21*beat+.716*exp(-sq((ripple-23.)/13.)),sat(ripple/33.),j/5.)
  R=plate@rz(.13+.179*stage+.141*opening)@ry(.461-.809*lift-.468*opening)
  v=R@arr([4.294*opening,.0,.046])
  setpart('lance',trs(A@v,1.,A@R),.315*beat+.917*tap,stage,j/5.)
 # Crown rises away from the five braces, leaving the open blue sky visible through the stem.
 scale=1.-sm(257.,277.,h)
 if scale>.002:
  setpart('crown',trs(A@arr([0.,0.,.073+8.42*(1.-scale)]),scale,A@rz(-.007*h)),beat)
 for j in range(5):
  pivot=spin(j+.286)
  anchor=pivot@wing(.495,0.)
  Q=A@pivot@rx(1.913)
  setpart('truss',trs(A@anchor,.892,Q),.241*beat,.36)
 # Released filaments and corolla dust are thrown ahead of the opening.
 if h>215.4:
  for i in range(86):
   f=h-215.5-(i%5)*1.81
   if f<=.022:continue
   a=i*2.399963+.874
   r=.165+.313*(.5+.5*cos(i*1.624))
   d=out(f/94.,2.091)*55.
   point=location(1.327+r*d,a+.321*sin(f*.039+i),-1.334-(.13+.177*cos(i*.54))*d)
   s=(.031+.148*(.5+.5*sin(i*5.42))**2)*sm(0.,3.,f)
   setpart('seed',trs(A@point,s,A@rz(a+f*.143)@ry(a+.052*f)@rx(i+.083*f)),.0,.0,.53+.361*cos(i*6.344))
 for i,(a,r,z,s,w,shade) in enumerate(spices()):
  turn=a+h*w
  point=location(r+.26*sin(i+.046*h),turn,z+.461*sin(h*.029+.373*i))
  setpart('seed',trs(A@point,s,A@rz(turn*1.97)@ry(a+.047*h)@rx(i+.028*h)),.0,.0,shade)

class Arbor:
 def __init__(self,g):
  c=self.c=g.c
  self.fbo=g.main
  src=load('common')+'\n'+load('aviary_common')+'\n'
  vs=load('aviary_v')
  self.irons=c.program(vertex_shader=src+vs,fragment_shader=src+load('aviary_f'))
  self.light=c.program(vertex_shader=src+'#define OCC\n'+vs,fragment_shader=src+'void main(){}')
  self.sky=c.program(vertex_shader=src+load('full'),fragment_shader=src+load('aviary_sky'))
  self.frame=c.vertex_array(self.sky,[])
  sz=2560
  self.depth=c.depth_texture((sz,sz))
  self.depth.compare_func='<=';self.depth.filter=gl.LINEAR,gl.LINEAR;self.depth.repeat_x=self.depth.repeat_y=False
  self.map=c.framebuffer(depth_attachment=self.depth)
  self.parts={}
  for tag,(positions,faces) in assets().items():
   v=c.buffer(positions.tobytes());i=c.buffer(faces.tobytes())
   b=c.buffer(reserve=65536,dynamic=True)
   m=(b,'16f/i','pose')
   full=c.vertex_array(self.irons,[(v,'3f 3f 4f','vert','norm','meta'),m],i)
   z=c.vertex_array(self.light,[(v,'3f 28x','vert'),m],i)
   self.parts[tag]=(full,z,b)
  self.last=-1
 def draw(self,g,t):
  h=t-START
  c=self.c
  e,target,roll,lens,focus,pupil=track(h)
  view=pathView(e,target,h,roll)
  p=arr(g.pupil)*pupil
  eye=e+view[:2].T@p
  delta=arr(g.jitter)+p*lens/focus
  beat=strike(t)
  daylight=sm(9.,87.,h)*.267+.417*sm(102.,202.,h)+.316*sm(233.,279.,h)
  stage=(daylight,sm(169.,222.,h),sm(270.,285.,h),sm(175.,243.,h))
  pose={}
  group(h,pose,beat)
  for tag,lst in pose.items():self.parts[tag][2].write(np.asarray(lst,dtype='f4').transpose(0,2,1).tobytes())
  uniforms(self.light,lightBase=matrix(LIGHT))
  self.map.use()
  self.map.clear(depth=1.);c.enable_only(gl.DEPTH_TEST)
  for tag,lst in pose.items():
   if tag!='seed':self.parts[tag][1].render(instances=len(lst))
  settings=dict(view=matrix(view),eye=tuple(eye),sun=tuple(SUN),stage=stage,beat=beat,now=h,lens=(lens,*delta,0.),lightBase=matrix(LIGHT),shadow=0)
  self.fbo.use();c.enable_only(0)
  uniforms(self.sky,**settings)
  self.frame.render(vertices=3)
  c.enable_only(gl.DEPTH_TEST)
  self.depth.use(0)
  uniforms(self.irons,**settings)
  for tag,lst in pose.items():self.parts[tag][0].render(instances=len(lst))
def paint(g,t):
 if not hasattr(g,'_aviary'):g._aviary=Arbor(g)
 g._aviary.draw(g,t)
