"""Independent surfaces in image-height coordinates. The same jitter and shutter are used in the rest of the film."""
from plates import *
def mount(g,name,frag=None,vert='plane_v'):
 if name not in g.pr:
  cm=load('common')+'\n'
  p=g.c.program(vertex_shader=cm+load(vert),fragment_shader=cm+load(frag or name))
  g.pr[name]=p;g.rect[name]=g.c.vertex_array(p,[])
  uniforms(p,res=g.res)
 return g.pr[name]
def surface(g,name,x=0.,y=0.,w=1.,h=None,angle=0.,tilt=(0.,0.),ref=(.5,.5),tex=(),add=False,**values):
 p=mount(g,name)
 if h is None:h=w
 uniforms(p,F=g.f,amp=g.a,geo=(x,y,w,h),ori=(angle,*ref,0.),tilt=tilt,jitter=g.jitter,**values)
 for i,(key,path) in enumerate(tex):
  tx=g.get(path) if isinstance(path,(str,tuple)) else path
  tx.use(i);uniforms(p,**{key:i})
 g.c.enable_only(gl.BLEND)
 g.c.blend_func=(gl.ONE,gl.ONE if add else gl.ONE_MINUS_SRC_ALPHA)
 g.rect[name].render(mode=gl.TRIANGLE_STRIP,vertices=4)
def screen(g,name,tex=(),over=False,**values):
 p=mount(g,name,vert='full')
 uniforms(p,F=g.f,amp=g.a,jitter=g.jitter,**values)
 for i,(key,path) in enumerate(tex):
  tx=g.get(path) if isinstance(path,(str,tuple)) else path
  tx.use(i);uniforms(p,**{key:i})
 g.c.enable_only(gl.BLEND if over else 0)
 if over:g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 g.rect[name].render(vertices=3)
def change(p,key,i,x):
 a=list(p[key]);a[i]=x;p[key]=tuple(a)
def hit(t,a,d=3.3):return exp(-max(0.,t-a)/d) if t>=a-.5 else 0.
def focus(g,x,y,size,color,alpha=1.,stretch=1.):
 g.card('pixel',x,y,size,size*stretch,fx=11,hi=color,alpha=alpha)
def age(t,start,dt):
 u=sat((t-start)/dt);return u,1.-out(u*1.76,4.),u**7
def punch(u):
 return .118*(1.-out(u*2.78,3.6))+.071*u**7
