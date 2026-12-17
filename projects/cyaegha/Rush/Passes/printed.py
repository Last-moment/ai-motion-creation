"""Memory plates. Pin positions refer to the user's unmodified Live2D canvases."""
from scene import *
from acrylic import *
import album as printer
def chord(j):return exp(-max(0.,(j-7429+.49999)%18.-.49999)/3.08)
def gloss(j,p):
 k=j-7429
 q=chord(j)
 e=sum(hit(k,v,3.72) for v in (0,36,72,108,144,180,216,288,324,360,396))
 if k<144:
  u=sm(117.,143.,k)
  tint=(.982,.936,.837)
  blur=.021*q+.041*e+.115*u*u
  p.update(chem=(.124,.091+.028*q+.065*u,.718+.56*q+.35*u,.029),color=(1.031,1.058,1.007,0.),
   smear=(.0,.025,blur,.0),burn=(*tint,.012*q+.039*e+.022*u))
  return
 p.update(chem=(.126,.232+.024*q,.703+.322*q,.027),
   color=(1.012,1.036,1.018,0.),smear=(.0,.0,.013*q+.026*e,.0),burn=(.92,.98,.999,.022*e+.008*q))
 if 144<=k<155:
  dt=sm(155.,143.,k)
  p['burn']=(.941,.974,.907,.701*dt**2)
 if k>=339:
  p['chem']=(.123,.113+.026*q,.717+.341*q,.031)
 if k>=414:
  new=p.copy();printer.ap.effect(7861,new)
  z=sm(413.,431.,k)
  for x in ('chem','color','smear','burn'):
   p[x]=mx(p[x],new[x],z)
def paper(g,t):
 v=t-7429
 j=g.current-7429
 if j<144:return opening(g,v,j)
 return planetarium(g,v,j)
def opening(g,v,j):
 if j<72:
  x=curve(v,(-3.,.271,-.023),(10.,.016,-.011),(31.,-.122,-.005),(54.,-.237,-.007),(72.,-.442,-.017))
  y=.038+.045*cos(.071*v)
  w=curve(v,(.0,6.423,-.117),(18.,4.732,-.061),(36.,4.073,-.004),(71.,4.873,.016))
  a=.167-.00383*v
  pin=(.412,.167)
 else:
  d=v-72
  x=curve(d,(0.,.026,-.003),(22.,-.059,-.0021),(44.,-.084,.0017),(72.,.005,.003))
  y=.033+.041*sin(.038*d)-.034*sm(39.,67.,d)
  w=curve(d,(.0,4.676,-.062),(21.,3.557,-.045),(35.,3.287,.021),(52.,4.089,.081),(61.,5.615,.341),(68.,9.491,.917),(72.,18.86,4.51))
  a=-.169+.312*sm(.0,65.,d)
  pin=(.719,.268)
 clip=('Motion/Saya3',j+39)
 screen(g,'selenite',tex=(('hero',clip),('gravure','Press/glass'),('roseWindow','Refrain/garland'),('knots','Refrain/bloom')),
   score0=(v,chord(v+7429),v%18.,float(j)),place=(x,y,w,a),reg=(*pin,0.,0.))
 if j>105:
  p=sm(106.,123.,v)
  printer.motes(g,v+7429,7530,.623*p,.476)
  printer.spark(g,(x,y),(.032+.042*chord(v+7429))*p,'fcfaed',a,p)

def rail(z):
 return np.array([3.917*sin(z*.048+.268),2.674*cos(z*.069-.917),-z])
def heading(h):
 tail=sm(113.,153.,h)
 length=min(h,115.)
 dt=max(0.,min(h-115.,36.))
 z=length*1.364+dt*(1.364-.598*dt/36.)+max(0.,h-151.)*.168
 w=sm(.0,22.,h)*(1.-tail)
 base=rail(z)
 E=base+np.array([.772*sin(.092*h),.58*sin(.085*h+.213),0.])*w
 aim=np.array([.288*sin(.081*h-.551),.184*cos(.092*h+.717),0.])*w
 aim+=np.array([-.153+.244*sm(147.,242.,h),.136-.221*sm(162.,284.,h),0.])*tail
 fw=rail(z+7.)-E
 fw=fw/np.linalg.norm(fw)
 fw=fw*(1.-tail)+np.array((0.,0.,-1.))*tail+aim+np.array([-.283,.031,0.])*(1.-sm(-2.,13.,h))
 fw/=np.linalg.norm(fw)
 bank=(.321*sin(h*.083-.93)+.156*sin(.056*h-.4))*w+.094*tail
 right=np.cross(fw,(.0,1.,.0));right/=np.linalg.norm(right)
 up=np.cross(right,fw)
 M=np.array((right*cos(bank)+up*sin(bank),up*cos(bank)-right*sin(bank),fw))
 f=.621+(.139*cos(.113*h)+.069*sin(.047*h))*(1.-tail)+.166*tail
 return E,M,f,z,bank
def stars_init(g):
 if hasattr(g,'starsVao'):return
 ctx=g.c
 code=load('common')+'\n'
 pr=ctx.program(vertex_shader=code+load('stars_v'),fragment_shader=code+load('stars_f'))
 g.starsVao=ctx.vertex_array(pr,[])
 g.starsPr=pr
 tex=ctx.texture((4608,2304),4,dtype='f2')
 tex.repeat_x=tex.repeat_y=False
 g.skies=ctx.framebuffer([tex])
 g.skies.use();g.skies.clear()
 screen(g,'frost')
 tex.build_mipmaps()
 g.skyStar=tex
 g.depth_stage.use()
def universe(g,h):
 stars_init(g)
 E,M,f,z,roll=heading(h)
 tilt=np.clip(-M[:2,2]*f/max(.11,-M[2,2]),(-.625,-.324),(.625,.324))
 terms=dict(season=(h,chord(h+7573.),z,roll),moon=(f,*tilt,sm(111.,149.,h)),axes=matrix(M))
 screen(g,'vaultsky',tex=(('cloud',g.skyStar),),**terms)
 gl0=g.c
 uniforms(g.starsPr,eye=tuple(E),res=g.res,jitter=g.jitter,**terms)
 gl0.enable_only(gl.DEPTH_TEST)
 gl0.depth_func='<'
 for name,degree,layers in ((0,328,60),(1,461,48),(2,251,48),(3,1,4681)):
  if h>164. and name in (0,1):continue
  if name==2:
   gl0.enable_only(gl.BLEND|gl.DEPTH_TEST)
   gl0.blend_func=gl.ONE,gl.ONE;g.depth_stage.depth_mask=False
  uniforms(g.starsPr,kinds=(float(name),float(degree)))
  g.starsVao.render(mode=gl.TRIANGLE_STRIP,vertices=2*(degree+1),instances=layers)
 g.depth_stage.depth_mask=True
 gl0.enable_only(0)
def planetarium(g,v,j):
 h=v-144.
 if j<285:
  g.depth_stage=g.main
  universe(g,h)
  return
 if not hasattr(g,'ebony'):g.ebony=g.buffer(depth=True)
 g.depth_stage=g.ebony
 if j<425:
  g.ebony.use();g.ebony.clear()
  universe(g,h)
 g.main.use()
 portrait(g,h,j-144)

def portrait(g,h,k):
 # Register the original live plate to the iris. The motion is in the artwork and the moving sky.
 u=sm(142.,224.,h)
 drift=sm(191.,255.,h)
 lead=sm(142.,186.,h)
 sweep=sm(226.,264.,h)
 x=curve(h,(140,.621,-.024),(156,.336,-.012),(183,.146,-.0021),(215,.097,-.0006),(239,.103,.0016),(272,.251,.009))
 y=curve(h,(140,-.963,.033),(155,-.422,.024),(173,-.094,.013),(193,.034,.0025),(220,.069,.0002),(239,.082,.001),(273,.191,.004))
 w=2.488-.641*u+.107*drift+.143*sweep
 a=.036-.197*u+.111*drift
 # Position of the lead star on the sky, matched to the gaze.
 sx=-.63+.344*sm(143.,221.,h)+.97*sm(229.,267.,h)
 sy=.428-.213*sm(135.,213.,h)+.038*sin(.062*h)
 cl=('Motion/Saya1',k-141+28)
 printer.ap.wash(g,(printer.ap.MINT,'6fcdd7',printer.ap.W),.17*(h-288),.2*(h-288),.08,-.017,.671,.664,-1.,.0)
 if k<286:
  screen(g,'starchart',tex=(('nocturne',g.ebony.color_attachments[0]),('saya',cl),('engraving','Refrain/garland'),('botanical','Press/botanic')),over=True,
    gaffer=(h,chord(h+7573.),sm(141.,166.,h),0.),at=(x,y,w,a),tail=(sx,sy,-.052-.146*drift,.0))
 if h>154.:
  p=sm(151.,191.,h)*sm(278.,251.,h)
  printer.motes(g,h+7573.,7720,.653*p,.421)
  g.scatter(h-147.,.081,-.124,.952+.0098*(h-150.),-.0131*h,.649,.751*p,3,127,129)
