"""Cyaegha :: Belvedere / F2389–2676, 60 fps.
A sprung keyboard and its counter-rotating echo. Sun, sky, drifting floating
balconies and foreground use a single world space. No global pipeline edits.
"""
from pathlib import Path
from functools import lru_cache
from math import pi, sin, cos, sqrt, exp
import random
import numpy as np
from frame import arr, unit, ry, rx, rz, trs, camera, matrix, uniforms, gl, load, sm, out, curve, TAU
HERE=Path(__file__).resolve().parents[1]/'Art'/'Belvedere'
START=2389
STEP=TAU/68.
R=7.5
D=.221
SUN=unit(arr((.157,.515,1.)))
SUNVIEW=camera((0.,0.,0.),SUN,.0)
Y=arr((0.,1.,0.))
def xyz(a,r,y):return arr([r*cos(a),y,r*sin(a)])
def local(a,r,y):return arr([cos(a)*r,y,sin(a)*r])
def dspin(t,lane):
 return (-pi*.5-STEP*54) + (pi-.00218*t if lane else .00286*t)
def ray(a,pitch):
 return arr([cos(pitch)*sin(a),sin(pitch),cos(pitch)*cos(a)])
def pose(t,side=None):
 """Position, target, bank, focal ratio, focus plane, entrance pupil radius."""
 u=t-START
 if side is None:side=u>=143.5
 if not side:
  k=curve(u,(0,71.,-.74),(15,63.,-.22),(34,58.7,-.229),(53,50.,-.633),(73,35.2,-.44),(89,30.,-.251),(107,25.,-.397),(125,16.,-.711),(144,-3.,-1.59))
  a=k*STEP+dspin(u,0)
  r=curve(u,(0,14.61,-.32),(17,10.77,-.113),(34,8.84,-.113),(60,6.45,-.029),(81,6.346,.024),(104,7.02,.046),(123,7.73,-.053),(144,3.14,-.369))
  h=curve(u,(0,14.53,-.63),(18,7.193,-.211),(36,4.615,-.124),(57,2.12,-.091),(73,.966,-.019),(92,.945,.008),(113,1.332,.038),(127,2.193,.088),(144,1.67,-.273))
  # Camera points down the line of the keys, then veers inward.
  yaw=curve(u,(0,1.435,-.015),(18,1.089,-.012),(37,.908,-.012),(56,.521,-.019),(75,.291,-.007),(92,.256,-.003),(107,.198,-.008),(125,.217,.009),(144,.904,.06))
  pitch=curve(u,(0,-1.055,-.014),(17,-1.113,.001),(33,-1.015,.011),(52,-.669,.019),(69,-.405,.008),(94,-.28,.007),(112,-.163,.006),(124,-.16,-.009),(144,-.78,-.063))
  bank=curve(u,(0,-1.071,.041),(21,-.346,.014),(40,-.138,.017),(68,.635,.013),(89,.656,-.011),(109,.179,-.031),(127,-.323,-.023),(144,-1.63,-.127))
  focal=curve(u,(0,.582,.006),(25,.781,.002),(40,.743,-.007),(66,.484,-.001),(86,.549,.006),(110,.682,.004),(124,.64,-.012),(144,.364,-.021))
  E=xyz(a,r,k*D+h)
  # horizontal direction is -tangent * cos(yaw) - radial * sin(yaw)
  target=E+ray(pi-a+yaw,pitch)*5.4
  focus=10.6-6.8*sm(35.,74.,u)+2.*sm(112.,137.,u)
 else:
  w=u-144.
  k=curve(w,(0,-2.,1.11),(18,10.31,.483),(38,20.27,.52),(55,33.,.758),(72,42.,.36),(91,48.1,.386),(110,59.3,.603),(127,69.,.68),(144,86.,1.49))
  a=k*STEP+dspin(u,1)
  r=curve(w,(0,4.62,.092),(15,5.941,.036),(34,6.434,-.01),(51,6.035,-.02),(71,6.12,.036),(89,6.792,.022),(109,5.57,-.144),(127,3.99,-.015),(144,8.16,.49))
  h=curve(w,(0,1.52,-.041),(17,.842,-.009),(37,1.015,.011),(56,1.455,.035),(72,2.23,.032),(89,2.78,.027),(110,2.517,-.031),(135,3.318,-.026),(144,1.7,-.31))
  yaw=curve(w,(0,.083,.02),(14,.258,-.002),(30,.172,.007),(48,.36,.011),(65,.177,-.022),(86,-.193,-.009),(104,-.217,.018),(127,.213,.047),(144,1.026,.024))
  pitch=curve(w,(0,.187,-.018),(19,.057,.001),(40,.132,.004),(58,.217,.006),(76,.289,.002),(90,.221,-.01),(110,-.073,-.004),(124,-.187,-.009),(144,-.497,-.033))
  bank=curve(w,(0,.936,-.066),(17,.101,-.024),(37,-.266,-.016),(55,-.446,.006),(76,-.082,.016),(92,.187,.012),(112,.496,.011),(128,.22,-.043),(144,-.88,-.096))
  focal=curve(w,(0,.407,.015),(14,.548,.007),(33,.639,.004),(52,.562,-.008),(65,.516,.002),(87,.698,.006),(103,.718,-.004),(124,.534,-.009),(144,.362,-.014))
  push=out((w-89.52)/9.,4.2)
  crash=out((w-107.45)/8.4,3.62)
  pitch+=.045*push*sm(106.,93.,w)-.119*crash*sm(132.,114.,w)
  focal+=.048*push*sm(107.,96.,w)-.103*crash*sm(128.,115.,w)
  bank-=.169*crash*sm(131.,116.,w)
  E=xyz(a,r,k*D+1.1+h)
  target=E+ray(-a-yaw,pitch)*5.5
  focus=4.53+4.67*sm(42.,73.,w)+4.6*sm(88.,122.,w)
 return E,target,bank,focal,focus,.0087
def line(A,B,r):
 axis=unit(arr(B)-arr(A));x=unit(np.cross(axis,[.75,0.,-.44]));z=np.cross(x,axis)
 return trs(A,(r,float(np.linalg.norm(arr(B)-arr(A))),r),np.array([x,axis,z]).T)
def palace(add):
 """Asymmetrical, broken facades with overhanging lantern towers."""
 rand=random.Random(65478)
 for ix,(X,Y0,Z,yaw,bank,scale,count) in enumerate([
   (-16.,-3.5,4.,1.203,.101,1.29,5),
   (1.,-10.8,-18.,2.889,-.195,1.53,4),
   (19.,-4.44,1.,-1.348,.067,1.279,5),
   (-5.,.6,19.5,.17,-.08,1.1,5),
   (-28.,6.,-19.,2.366,-.103,1.53,4),
   (30.,-.6,28.,-.918,-.22,1.77,3),
   (-14.,-9.,37.,.121,.091,2.6,6),
   (9.,-17.6,-4.,-.29,-.154,.91,4)
  ]):
  W=ry(yaw)@rz(bank)
  def anchor(p):return W@(arr(p)*scale)+arr([X,Y0,Z])
  for j in range(count):
   x=(j-.5*count+.5)*5.179
   if not (j==2 and ix==0):add('galleria',trs(anchor((x,0.,0.)),scale,W))
   if j%2==ix%2:
    add('flag',trs(anchor((x,-.94,-.92)),scale*.986,W))
    add('seal',trs(anchor((x,4.77,-.16)),scale*.791,W@ry(.142)))
  for sn in (-1,1):
   xx=sn*(count*2.59+.854)
   add('belfry',trs(anchor((xx,-2.44,1.08)),scale*(.72+.43*rand.random()),W@ry(rand.uniform(0.,.966))))
   if (ix+int(sn))%3==0:
    add('Lustre',trs(anchor((xx-sn*6.11,1.594,-1.03)),.889*scale,W))
 for n in range(27):
  a=n*2.399963+.463
  rad=rand.uniform(33.,61.)
  xyz0=xyz(a,rad,rand.uniform(-24.,7.))
  s=rand.uniform(.92,2.41)
  add('belfry',trs(xyz0,(s,s*rand.uniform(.94,1.64),s),ry(a)@rz(rand.uniform(-.176,.236))))
 # A lower district visible during the dive.
 for n in range(9):
  a=n*2.399963
  add('belfry',trs(xyz(a,rand.uniform(8.,17.),rand.uniform(-28.,-20.)),rand.uniform(.429,1.19),ry(-a)))
 for j in range(7):
  a=j*TAU/7-.762
  r=12.82+.86*cos(3.*j)
  x,z=r*cos(a),r*sin(a)
  H=19.1+7.73*sin(a*4.)
  h=2.26+8.17*cos(a*2.)
  if j!=3:add('line',line((x,h,z),(x,H,z),.013))
  add('seal',trs((x,h,z),1.17+.543*sin(j*2.),ry(-a+pi*.61)@rz(.19*sin(a))))
  for t in ([.17,.554,.923] if j!=3 else []):
   add('diamond',trs((x,h+(H-h)*t,z),.71+t*.397))
def keyboard(add,t,lane):
 s=.911 if lane else 1.
 height=1.1 if lane else 0.
 base=dspin(t,lane)
 for n in range(-38,79):
  if (lane and n in (-31,-30,61,71)) or (not lane and n in (-35,-28,-25,58,63,64,69,73,75)):continue
  a=STEP*n+base
  tear=sm(50.,75.,n)+sm(-21.,-39.,n)
  if lane and n>45:tear*=.232+.768*out((t-251.4)*.11,3.6)
  bias=1. if lane else -1.
  R0=R*s+tear*(.931*sin(n*1.35+.034*t)+1.64*bias)
  open_air=0. if lane else sm(50.,64.,n)*sm(121.,183.,t)
  R0+=open_air*9.41
  y0=D*n+height+open_air*(8.76+16.4*sm(56.,73.,n))
  # Upbeat at F2623 brings light to the edge of the eclipse. On 2641 the
  # broken upper keys spin past each other, hinged at their inner end.
  split=(out((t-251.35)*.089,3.45)*sm(47.,64.,n)) if lane else 0.
  R0+=split*(2.323+.937*cos(n*8.01))
  y0+=split*(.595+1.31*sin(n*4.31))
  a+=split*.052*cos(n*5.33)
  flight=(n*(1. if lane else -1.)-.771*t+lane*.681)%14.
  trail=exp(-min(flight,14.-flight)**2*.48)*(.492+.508*exp(-((t+.34)%9.)*.345))
  d=abs(((t+.01-n*.814+lane*5.)%18.)-9)
  note=.097*exp(-d*d*.19)
  y=y0+tear*(.951*sin(n*1.65+.032*t))-.5*note
  p=xyz(a,R0,y)
  M=ry(-a)
  if tear>0.:M=M@rz(tear*.43*sin(n*.614+.033*t))@rx(tear*.74*cos(n*1.316))
  if split>0:M=M@rx(.918*split*cos(n*4.31))@rz(.538*split*sin(n*.83))
  tilt=rz(.026*trail)
  step=trs(p-arr((0.,.046*trail,0.)),(s,1.,s),M@tilt)
  step[3,0]=trail;step[3,1]=lane
  add('ivory',step)
  if n%7 in (0,1,3,4,5):
   m=ry(-(a+STEP*.5)) if tear==0. else M@ry(-STEP*.50)
   if tear==0.:p2=xyz(a+.5*STEP,R0,y+.128)
   else:p2=p+M@arr((0.,.128,.315*s))
   add('ebony',trs(p2-arr((0.,trail*.043,0.)),(s,1.,s),m@tilt))
  if n%4==0 and -20<=n<=48:
   if ((n//4+lane)%6 not in (2,)):
    add('run',trs(xyz(a,R*s,y0),(s,1.,s),ry(-a)))
    add('pier',trs(xyz(a,9.22*s,y0),s,ry(-a)))
    add('pier',trs(xyz(a+STEP*4,9.22*s,y0+D*4),s,ry(-a-STEP*4)))
   if n%12==0:
    add('flag',trs(xyz(a,9.365*s,y0-.485),(.64,.609,.67),ry(-a+1.53)))
   if n%12==4:
    add('Quince_'+str((n//4)%5),trs(xyz(a,9.24*s,y0+.262),.885,ry(-a+pi*.5)@rz(n*.123)))
  if n%9==0 and -23<n<51 and not (n==45 and not lane):
   x,z=R0*cos(a),R0*sin(a)
   q=xyz(a,5.814*s,y0-.433)
   add('line',trs(q-arr([0.,1.121,0.]),(.018,1.121,.018),0))
   add('seal',trs(q-arr([0.,1.527,0.]),.646,ry(-a+pi*.5+.514*sin(n+.013*t))@rz(.12*sin(.031*t+n))))
  if d<2.7:
   add('note',trs(p+M@arr([s*-1.864,-.131,.0]),(.231,.181,.316),M))
@lru_cache(maxsize=1)
def motes():
 r=random.Random(1109)
 return [(r.uniform(-pi,pi),r.uniform(2.4,12.3),r.uniform(-6.,23.),r.uniform(.039,.207),r.choice(('White_petal','Quince_tepal','Quince_tepal','Sapphire_petal','diamond'))) for j in range(183)]
def ornament(add,t):
 for i,(a,r,h,s,kind) in enumerate(motes()):
  ang=a+t*(.0053+.0019*sin(i))
  dd=r+.563*sin(t*.017+i)
  y=h+.8*cos(i*3.619+.032*t)-t*.0081
  add(kind,trs(xyz(ang,dd,y),s,ry(ang+.03*t)@rz(.037*t+i*2.741)@rx(i+sin(.036*t+i))))
 for j in range(8):
  a=2.39*j+.09+.00291*t
  r=3.12+.88*sin(j+1.)
  h= -6.81+j*3.92+.341*sin(t*.021+j)
  add('seal',trs(xyz(a,r,h),.783+.283*sin(j*2.),ry(-a+.817*sin(t*.039+j))@rz(.28*cos(t*.03+j))))
  add('line',trs(xyz(a,r,h+.711),(.011,4.03,.011)))
  add('diamond',trs(xyz(a,r,h+2.211),.972,ry(a)))
def flourish(add,u):
 # The top octave exhales petals into its own slipstream on the last accent.
 if not 251.15<u<280.:return
 k=u-251.15
 for i in range(47):
  f=k-1.57*(i%7)/7.
  if f<=0.:continue
  arc=i*2.399963
  r=.164+.065*sin(i*8.61)
  n=62.+(i%11)
  source=xyz(n*STEP+dspin(251.15,1),R*.914+.53*cos(i),D*n+1.27)
  vel=arr([r*cos(arc),r*(sin(arc)+.496),r*cos(i+3.)])
  point=source+vel*(32.*out(f/31.,2.08))+arr([.012*f,-.0037*f*f,-.009*f])
  size=(.051+.099*(.5+.5*cos(i*3.65)))*sm(0.,1.87,f)*sm(27.,15.,f)
  if size<.003:continue
  tag=('Quince_tepal','Quince_tepal','White_petal','note')[i%4]
  add(tag,trs(point,size,ry(arc+.072*f)@rx(1.27*i-.176*f)@rz(1.71*i+.131*f)))
def state(g):
 if not hasattr(g,'_belvedere'):g._belvedere=Belvedere(g)
 return g._belvedere
class Belvedere:
 def __init__(self,g):
  self.c=c=g.c
  self.bags={}
  self.lib=np.load(HERE/'Keys.npz')
  self.old=g.files
  self.fixed={}
  def add(key,m):self.fixed.setdefault(key,[]).append(m)
  palace(add)
  common=load('common')+'\n'+(HERE/'solar.glsl').read_text('utf8')+'\n'
  vs=(HERE/'belfry_v.glsl').read_text('utf8')
  self.floor=c.program(vertex_shader=common+vs,fragment_shader=common+(HERE/'belfry_f.glsl').read_text('utf8'))
  self.sky=c.program(vertex_shader=common+load('full'),fragment_shader=common+(HERE/'eclipse.glsl').read_text('utf8'))
  self.square=c.vertex_array(self.sky,[])
  self.shade=c.program(vertex_shader=common+'#define LIGHT_PASS\n'+vs,fragment_shader=common+'void main(){}')
  sz=3072
  self.depth=c.depth_texture((sz,sz));self.depth.compare_func='<='
  self.depth.filter=gl.LINEAR,gl.LINEAR;self.depth.repeat_x=self.depth.repeat_y=False
  self.mask=c.framebuffer(depth_attachment=self.depth)
  for k,l in self.fixed.items():self.prepare(k,l)
 def prepare(self,key,mats):
  if key not in self.bags:
   c=self.c
   ids='Bel_'+key
   if ids+'_v' in self.lib:lib=self.lib
   else:
    ids=key;lib=next(lib for lib in self.old if key+'_v' in lib)
   vb=c.buffer(lib[ids+'_v'].astype('f4').tobytes())
   ib=c.buffer(lib[ids+'_i'].astype('i4').tobytes())
   mb=c.buffer(reserve=64*1024,dynamic=True)
   desc=[(vb,'3f 3f 4f','vert','norm','meta'),(mb,'16f/i','pose')]
   va=c.vertex_array(self.floor,desc,ib)
   shade=c.vertex_array(self.shade,[(vb,'3f 12x 4f','vert','meta'),(mb,'16f/i','pose')],ib)
   self.bags[key]=[va,shade,mb,0]
  q=self.bags[key]
  q[2].write(np.asarray(mats,dtype='f4').transpose(0,2,1).tobytes())
  q[3]=len(mats)
 def draw(self,g,t):
  u=t-START;c=self.c
  lst={}
  def add(key,trans):lst.setdefault(key,[]).append(trans)
  E,T,bank,lens,focus,stop=pose(t,g.current>=2533)
  view=camera(E,T,bank)
  pup=arr(g.pupil)*stop
  shift=arr(g.jitter)+pup*lens/focus
  eye=E+view[:2].T@pup
  beat=(u+.4)%18.
  strength=.89*exp(-beat*.236)+.39*exp(-((beat-9)%18.)*.329)+.52*exp(-abs(u-234.)*.426)+.92*exp(-abs(u-252.)*.277)
  veil=sm(279.,286.5,u)
  keyboard(add,u,0)
  keyboard(add,u,1)
  ornament(add,u)
  flourish(add,u)
  if u>173.:
   end,goal,roll,_,_,_=pose(2676.)
   axes=camera(end,goal,roll)
   pos=end+axes[2]*1.46+axes[0]*(2.17+(287.-u)*.492)+axes[1]*2.73
   add('flag',trs(pos,(3.84,1.33,.806),axes.T@rz(-.091)))
  for k,v in lst.items():self.prepare(k,self.fixed.get(k,[])+v)
  kwargs=dict(F=t,sbase=matrix(SUNVIEW),view=matrix(view),lens=(lens,*shift,0.),sunD=tuple(SUN),pulse=strength,veil=veil,eye=tuple(eye),pivot=(0.,3.,0.),extent=25.5,shadow=0)
  self.mask.use();self.mask.clear(depth=1.)
  c.enable_only(gl.DEPTH_TEST)
  uniforms(self.shade,**kwargs)
  for k,(vao,dep,b,n) in self.bags.items():
   if k not in ('seal','diamond','line','note','White_petal','Sapphire_petal','Quince_tepal'):dep.render(instances=n)
  g.main.use();c.enable_only(0)
  uniforms(self.sky,**kwargs);self.square.render(vertices=3)
  self.depth.use(0);c.enable_only(gl.DEPTH_TEST)
  uniforms(self.floor,**kwargs)
  for vao,dep,b,n in self.bags.values():vao.render(instances=n)
def paint(g,t):
 state(g).draw(g,t)
def effect(j,params):
 u=j-START;p=exp(-((u+.35)%18.)*.219)
 hot=exp(-abs(u-144.)*.31)+exp(-abs(u)*.457)
 red=sm(279,287,u)
 solar=exp(-abs(u-234)*.213)
 crack=exp(-abs(u-252)*.36)
 params.update(chem=(.223,.167+.044*p+.105*solar+.083*crack,1.12+1.8*hot+2.13*crack,.043),color=(1.065,1.02,1.+.064*solar+.041*crack,0.),smear=(-.053,.041,.063*hot+.118*red+.064*crack,0.),burn=(.061,.001,.012,.256*red),slice=(0.,40.,0.,.3),fade=(0.,0.,0.,0.),slit=(0.,0.,0.,0.))
 return params
