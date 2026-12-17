"""Paper-thin petals, 3D calyx and stamens; photographic plates keep the source alpha and cadence."""
from acrylic import *
def blossom(g,t,centre,r,angle,tilt,open,lens=.018,focus=-.113,gain=1.,veil=.0,seed=3):
 shader=mount(g,'botany4','botanic4_f','botanic4_v')
 g.c.enable_only(gl.DEPTH_TEST)
 p=arr(g.pupil)*lens
 uniforms(shader,place=(*centre,r,angle),lean=(*tilt,open,(t-3541)*.036),sensor=(*p,*g.jitter),
       focal=focus,polish=(gain,veil,0.,0.))
 for part,x,y,cnt in [(0,56,38,5),(1,18,8,5),(2,25,18,1),(3,11,5,36),(4,10,7,36),(5,7,6,89)]:
  uniforms(shader,loD=(float(x),float(y),float(part),float(seed)))
  g.rect['botany4'].render(vertices=6*x*y,instances=cnt)
def motes(g,t,t0=3541,alpha=1.,near=.0):
 p=mount(g,'pollen','pollen4_f','pollen4_v')
 uniforms(p,res=g.res,F=g.f,wind=(t-t0,alpha,near,1.),jitter=g.jitter)
 g.c.enable_only(gl.BLEND)
 g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 g.rect['pollen'].render(mode=gl.TRIANGLE_STRIP,vertices=4,instances=156 if near<.5 else 37)
def sunlit(g,key,x,y,w,angle,ref,exposure,focus,phase,alpha=1.,tint=(1.,1.,1.)):
 surface(g,'sunlit',x,y,w,w,angle,ref=ref,tex=(('portrait',key),),
  lamp=(exposure,focus,phase,alpha),tones=tint)
def air(g,key,blur,view,grade,ref=(.5,.5),alt=None,amt=0.):
 screen(g,'daylight',tex=(('skyA',key),('skyB',alt or key)),window=(*ref,blur,amt),glider=view,light=grade)
