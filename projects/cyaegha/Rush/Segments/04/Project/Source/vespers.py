"""The last sunset: the remembered garden lifts out of its foundations."""
from vellum import *
from collections import defaultdict
import harvest as ha
import harvest_form as hm
from functools import lru_cache
from math import exp
EYE=arr((0.,1.68,.0))
BODY=2.29
ANCHOR=(.352,.171)
def shutter(j):
 return .39 if j<7321 else .431 if j<7490 else .34
def strike(t):
 h=t-7285.+.46
 a=h%18.
 sn=abs((h%72.)-54.)<.57
 return exp(-a/4.267)*(.718+.272*((h%36.)>17.97))+.16*exp(-((h+8.99)%18.)/3.76)
def effect(j,p):
 s=strike(j);h=j-7285
 burst=hit(j,7519.,7.262)
 bright=hit(j,7501.,4.378)
 kick=hit(j,7339.,5.72)+hit(j,7375.,4.968)+hit(j,7429.,5.744)+hit(j,7483.,5.719)
 p.update(chem=(.17,.131+.043*s+.084*burst,1.17+.318*s+.739*kick,.042),
    color=(1.037,1.054,1.014,0.),smear=(.136,.091,.016*s+.046*kick+.117*burst+.077*bright,0.),
    burn=(1.,.811,.697,.033*kick+.108*burst+.041*bright))
def target(h):
 x=curve(h,(0.,1.68,-.019),(18.,1.122,-.044),(37.,.391,-.029),(55.,.049,-.012),(81.,-.111,.003),
            (108.,.216,.014),(129.,.364,-.004),(144.,.252,-.009),(175.,-.052,-.004),
            (198.,.048,.008),(216.,.211,.005),(229.,.253,.0),(247.,.089,-.013),(268.,-.279,-.011),(288.,-.956,-.031))
 y=curve(h,(0.,.26,.001),(29.,.226,-.001),(53.,.243,.002),(83.,.31,.001),(114.,.247,-.004),(154.,.11,-.003),
          (179.,.031,.0),(209.,.079,.002),(230.,.083,-.003),(248.,.151,.009),(270.,.17,.0),(288.,-.077,-.014))
 z=curve(h,(0.,.417,.001),(35.,.548,.004),(56.,.694,.004),(81.,.824,.007),(102.,1.212,.029),(119.,1.899,.031),
   (144.,3.106,.076),(155.,3.896,.047),(179.,4.484,.033),(198.,5.819,.103),(214.,7.893,.141),
   (225.,8.546,.004),(232.,7.981,-.262),(244.,1.784,-.173),(255.,.869,-.056),(276.,.427,-.009),(288.,.258,-.008))
 r=curve(h,(0.,.017,.001),(38.,-.098,-.003),(59.,-.026,.004),(88.,.121,.003),(115.,.074,-.006),(148.,-.196,-.007),
       (173.,-.191,.006),(198.,.054,.008),(219.,.154,.001),(235.,.016,-.017),(254.,-.362,-.01),(286.,-.563,-.003))
 yaw=curve(h,(0.,-.214,.0),(61.,-.099,.003),(127.,.264,.003),(174.,.279,-.002),(222.,-.077,-.006),(288.,-.749,-.012))
 th=curve(h,(0.,.11,-.001),(51.,.076,-.003),(86.,-.061,-.003),(119.,-.127,.0),(152.,-.016,.002),(192.,.053,.0),(235.,.123,.0),(288.,.327,.0))
 V=rz(r)@rx(th)@ry(-yaw)
 f=curve(h,(0.,.611,.0),(46.,.693,.002),(92.,.736,.002),(131.,.757,.002),(188.,.83,.0),(223.,.961,.005),(245.,.614,-.008),(288.,.571,-.001))
 depth=BODY*f/z
 E=EYE -V.T@arr((x*depth/f,y*depth/f,depth))
 return x,y,z,r,f,V,E,depth
@lru_cache(None)
def stage():
 m=Mesh()
 m.lathe((0.,0.,.0),[(-5.,.163),(-3.79,.29),(-2.34,.479),(-1.791,.889),(-1.219,1.66),(-.678,2.42),(-.264,2.721),(-.123,2.79),(-.043,2.807),(-.031,2.72),(-.014,.0)],hm.IVORY,72)
 for y,r,d,c in [(-2.311,.511,.116,hm.GILT),(-1.716,.973,.076,hm.SLATE),(-1.323,1.573,.081,hm.BRASS),(-.718,2.413,.107,hm.ROOF),(-.37,2.692,.102,hm.BRASS),(-.235,2.779,.074,hm.JADE),(-.089,2.811,.051,hm.BRASS),(-.071,2.816,.021,hm.IVORY),(-.022,2.16,.017,hm.BRASS),(-.014,1.55,.029,hm.JADE),(-.014,.74,.019,hm.BRASS)]:
  m.wheel((0,y,0),r,d,c,n=114,k=8,R=rx(pi/2))
 for j in range(36):
  A=ry(j*pi/18.)
  r=2.689;D=A@arr([.0,.0,1.])
  m.gem(2.676*D+hm.Y*(-.574),(.136,.341,.119),hm.ICE if j%2 else hm.BRASS,7,R=A@rx(-.67))
  m.box(A@arr([0.,-.013,1.439]),(.009,.009,2.183),hm.ROOF,r=A)
  if j in [i for i in range(10,28)]:continue
  m.lathe(r*D,[(.0,.098),(.046,.109),(.122,.037),(.219,.063),(.288,.044),(.518,.021),(.57,.057),(.706,.088)],hm.IVORY,8)
  m.gem(r*D+.768*hm.Y,(.033,.137,.079),hm.GILT,5,R=A)
 for y,c,r in [(.742,hm.BRASS,.038),(.692,hm.SLATE,.047),(.569,hm.BRASS,.012),(.14,hm.BRASS,.013)]:
  phi=np.linspace(-pi*.46,.511*pi,84)
  m.path(stack(2.69*sinn(phi),.0*phi+y,2.69*cosn(phi)),r,c,k=7)
 return m.done()
def setting(h):
 fixed=defaultdict(list)
 root=arr((.0,.012-2.217*sm(118.,158.,h),.0))
 fixed['gazebo'].append(trs(root))
 for i in range(7):
  k=i-3
  angle=.487*k+.041
  t=ry(angle)
  s=.43+.235*abs(k)/3.
  if k==0:continue
  x,z=sin(angle)*2.595,cos(angle)*2.595
  pos=root+arr((x,.0,z))
  fixed['column'].append(trs(pos,s,t))
  fixed['chain'].append(trs(pos+hm.Y*2.632,.27,t))
  if k%2:
   fixed['ribbon'].append(ha.tag(trs(pos+hm.Y*(s*6.191),.661,rz(1.347)),i*.733,i+.17))
 for i in range(6):
  k=i-3
  fixed['spire'].append(trs((k*3.344+.419,-5.62+(i%4)*.261,5.24+2.46*cos(i*3.165)),.64,ry(.371*i)))
 return fixed
@lru_cache(None)
def flecks():
 x=np.random.default_rng(29011)
 return x.uniform(size=(12,458))
def spiral(g,h,E,V,f,depth):
 a,b,c,d,e,k,n,z,l,p,r,y=flecks()
 age=h*.012
 phase=a*TAU-age*1.041-.51*b
 whorl=sm(73.,191.,h)
 dive=sm(185.,233.,h)
 wind=sm(218.,255.,h)
 tumble=sm(235.,277.,h)
 angle=phase+whorl*1.54+wind*(1.42+1.63*k)+tumble*1.78
 rad=1.189+2.311*c+.147*sinn(h*.054+11.*e)
 X=cosn(angle)*rad
 Z=sinn(angle)*rad
 Y=-.079+np.mod(b*4.803+.00391*h*k+whorl*(.913*n+.73*e),4.803)+.413*sinn(a*TAU+h*.057)
 W0=stack(X,Y,Z)
 # A helix of inverted bouquets lifts out of the now weightless garden.
 alpha=2.*a*pi+8.12*wind+3.31*tumble+k*.479+z*2.134
 length=(.916+5.126*c*c)*(.477+.387*wind+.63*tumble)
 pos=EYE[None,:]+stack(cosn(alpha)*length,sinn(alpha)*length*.689+.018*(h-244.)-2.641*(z-.5),4.937*(n-.671)+.841*cosn(alpha))
 W=mix(W0,pos,wind)
 out=(W-E)@V.T
 uv=out[:,:2]*f/np.maximum(out[:,2:3],.01)
 visible=(out[:,2]>.276)&(abs(uv[:,0])<1.39)&(abs(uv[:,1])<.921)
 near=defaultdict(list)
 far=defaultdict(list)
 for i in np.flatnonzero(visible):
  j=out[i,2];dx,dy=uv[i]
  size=(.026+.142*l[i]**2)*(.719+wind*1.688)
  bloom=(i%11==1)
  active=sm(.036,.183,j)
  if j<depth:
   x,y=target_pos(g)
   avoid=sm(.074,.231,math.hypot(dx-x,dy-y))
   size*=avoid*sm(.286,.761,j)
   if size<.002:continue
  if i>287:
   typ='grain'
   M=trs(W[i],.019+.054*l[i]**2,V.T)
  else:
   typ='blossom' if bloom else 'tepal'
   M=trs(W[i],size*active,rz(5.48*r[i]+.049*h+wind*1.654)@ry(i+.037*h+wind*2.74)@rx(i*.491+.0174*h))
  (near if j<depth else far)[typ].append(ha.tag(M,k[i],.173+.803*p[i],0.))
 return far,near
def target_pos(g):return g.vAt
class Court:
 def __init__(self,g):
  self.group=sc=ha.SunCourt(g)
  sc.data=dict(sc.data)
  sc.data['gazebo']=stage()
  self.far=g.buffer(depth=True)
  self.set=g.buffer(depth=True)
  self.frameTag=-1
 def prepare(self,g,t,E,V,f,depth):
  h=t-7285.
  sc=self.group
  stop=(.013+.005*sm(58.,162.,h))*(1.-.886*sm(99.,211.,h))+.028*sm(232.,263.,h)
  end=sm(213.,245.,h)
  active=sm(154.,111.,h)
  self.fixed=setting(h) if active>.001 else {}
  self.farP,self.near=spiral(g,h,E,V,f,depth)
  pupil=arr(g.pupil)*stop
  cam=E+V[:2].T@pupil
  jit=arr(g.jitter)+pupil*f/depth
  self.kw=dict(res=g.res,F=h+301.,view=matrix(V),lightFrame=matrix(camera(hm.O,hm.RAY)),lens=(f,*jit,0.),
         sun=hm.RAY,heart=hm.CENTER,pivot=(.0,1.143,.0),extent=7.5,pulse=g.a,spill=.341,dusk=.961,eye=tuple(cam),caster=0,sky=1)
  for tag,mats in self.fixed.items():sc.bind(tag,mats)
  if self.frameTag!=g.current:
   self.frameTag=g.current
   sc.lamp.use();sc.lamp.clear(depth=1.);g.c.enable_only(gl.DEPTH_TEST)
   uniforms(sc.pass0,**self.kw)
   for tag,mats in self.fixed.items():sc.bin[tag][1].render(instances=len(mats))
  g.main.use()
 def render(self,g,t,front=False,architecture=False):
  sc=self.group
  p=self.near if front else self.farP
  mats=self.fixed if architecture else dict(p)
  g.main.use()
  g.c.enable_only(gl.DEPTH_TEST)
  if not architecture:
   for tag,items in p.items():sc.bind(tag,items)
  sc.shadow.use(0)
  sc.sky.use(1)
  uniforms(sc.main,**self.kw)
  for tag,items in mats.items():sc.bin[tag][0].render(instances=len(items))
def vista(g,t,r):
 h=t-7285.
 idx=max(0.,min(241.984,18.+.986*h-59.97*sm(106.,289.,h)))
 a=r*.873+.021*sin(h*.05)
 up=sm(0.,117.,h)
 x=.543-.067*up+.04*sin(h*.037+.561)
 y=.466+.054*cos(.016*h+.562)
 close=sm(112.,218.,h)
 rise=sm(218.,263.,h)
 z=1.109+.716*close+.519*rise+.123*up-.198*rise
 z=max(z,1.021*(abs(cos(a))+ratio*abs(sin(a)))/(.999-2.*abs(y-.5)),1.021*(abs(cos(a))+.5625*abs(sin(a)))/(.999-2.*abs(x-.5)))
 b=math.floor(idx)
 screen(g,'cloud4',tex=(('garden',('Local/DuskVista',b)),('gardenB',('Local/DuskVista',b+1))),pan=(x,y,z,a),
      ink5=(idx-b,.131+1.171*up+2.297*close-1.691*rise,sm(.0,103.,h),sm(218.,278.,h)))
def reveal(g,t,x,y,z,r):
 j=g.current;h=t-7285.
 # Screen space of the eye uses the same anchor as the projected figure on the terrace.
 actor=('Motion/Saya4',164+j-7285)
 breathe=sm(31.,86.,h)
 fade=sm(221.,245.,h)
 flare=.12+.824*sm(38.,123.,h)-.476*sm(144.,184.,h)+.183*g.a
 if h<108.:
  dx,dy=shift(r,(-.021*z,-.733*z))
  a=sm(108.,89.,h)
  focus(g,x+dx+.016*z,y+dy,.418*z,'170d2f',.621*a,.14)
  for i in [-.024,.029]:
   ox,oy=shift(r,(i*z,.0))
   focus(g,x+dx+ox,y+dy+oy,.146*z,'100d24',.871*a,.229)
  for i in range(7):
   p=(i+.29)/7.
   ox,oy=shift(r,(.017*z+.159*p*z,-.176*p*z))
   focus(g,x+dx+ox,y+dy+oy,(.1+.173*p)*z,'211031',(.44-.338*p)*a,.417)
 surface(g,'velvet4',x,y,z,z,r,ref=ANCHOR,tex=(('subj',actor),),
   zone=(-.331+.14*cos(h*.024),.053+.228*sin(h*.017),breathe,.664*sin(h*.041-.836)),
   power=(1.047+.036*sin(h*.064),.219+.779*breathe+.04*g.a,flare,fade))
def paint(g,t):
 j=g.current
 if j<7290:
  ha.paint(g,t);return
 h=t-7285.
 x,y,z,r,f,V,E,depth=target(h)
 if not hasattr(g,'vCourt'):g.vCourt=Court(g)
 park=g.vCourt
 if h<23.:
  swap=g.main;g.main=park.far;g.main.use();g.main.clear()
  try:ha.paint(g,t)
  finally:g.main=swap;g.main.use()
 if h<113.:
  base=V@(-E)
  d=base[:2]*f/base[2]
  dx,dy=shift(r,(-.021*z,-.733*z))
  x,y=mx((x,y),(d[0]-dx,d[1]-dy),sm(113.,77.,h))
 g.vAt=(x,y)
 park.prepare(g,t,E,V,f,depth)
 if h<154.:
  old=g.main;g.main=park.set;g.main.use();g.main.clear()
  try:park.render(g,t,architecture=True)
  finally:g.main=old;g.main.use()
  rail=park.set.color_attachments[0]
  rail.build_mipmaps();rail.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
 vista(g,t,r)
 if h<154.:
  t0=sm(83.,154.,h)
  stop=max(0.,.041+4.617*t0+math.log2(g.w/1920.))
  screen(g,'terrace4',tex=(('railing',rail),),over=True,stop=(stop,sm(118.,153.,h),0.,t0))
 park.render(g,t)
 reveal(g,t,x,y,z,r)
 park.render(g,t,True)
 motes(g,t,7285,.611,.51)
 if 94.<h<245.:
  # Two currents keep the flowers near the lens, clear of the exposed eye.
  for i in range(17):
   k=h-97.-i*6.33
   if not .0<k<39.:continue
   u=k/39.
   e=1 if i%4>1 else -1
   rad=.594+.113*cos(i*.805)+.27*(1.-u)
   theta=1.13+.983*i+u*(1.226+.372*sin(i*.33))
   xx=.077+rad*cos(theta)
   yy=.054+rad*.729*sin(theta)
   zz=.079+(.143+.162*cos(i*.39))*u
   op=sm(.0,.197,u)*sm(1.,.72,u)*sm(.173,.318,math.hypot(xx-x,yy-y))*sm(245.,209.,h)
   tepal(g,(xx,yy),zz,(1.12*cos(i+u*6.16),.617*sin(u*5.84-i),theta-.78+3.133*u),.13*i+.78*u,5.*i,.871 if i%3 else .137,1.068,.071,op,.28,.191,2.217,2)
 if h>=268.:
  screen(g,'flutter4',over=True,h=h-288.)
 if h<23.:
  a=1.233-2.737*(h-6.)/16.634
  screen(g,'pilaster4',tex=(('before',park.far.color_attachments[0]),),over=True,shift=(h,a,.176+.046*sin(.073*h),.0))
