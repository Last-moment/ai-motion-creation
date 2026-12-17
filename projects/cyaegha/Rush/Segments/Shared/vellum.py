"""Tensioned curved petals seen in macro, modelled in surface coordinates."""
from vernal import *
def tepal(g,pos,w,abc,wind,seed=6.23,garnet=.0,power=1.,haze=.0,alpha=1.,lens=.041,focus=0.,z=1.,level=0):
 if alpha<.002 or w<.00001:return
 p=mount(g,'vellum','vellum_f','vellum_v')
 g.c.enable_only(gl.DEPTH_TEST|gl.BLEND)
 g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 u,v=((47,37),(21,17),(12,10))[level]
 pupil=arr(g.pupil)*lens
 uniforms(p,hub=(*pos,w,abc[2]),wing=(abc[0],abc[1],wind,seed),
          glass=(*pupil,focus,z),detail=(u,v),silk=(garnet,power,haze,alpha),jitter=g.jitter)
 g.rect['vellum'].render(vertices=6*u*v)
