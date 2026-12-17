"""Fly through a blossom-covered ruin. The living flower closes onto its mechanical counterpart."""
from vellum import *
def shutter(j):return .365 if j<4418 else .243 if j<4621 else .393
def effect(j,p):
 h=j-4405
 kick=hit(j,4405,4.713)+hit(j,4477,4.26)+hit(j,4549,5.13)+hit(j,4621,5.33)
 sn=hit(j,4441,4.14)+hit(j,4513,5.116)+hit(j,4585,5.41)+hit(j,4657,4.14)+hit(j,4675,3.3)
 last=sm(4661.,4693.,j)
 p.update(chem=(.134+.067*last,.092+.037*kick+.029*sn,1.011+1.04*kick+1.12*sn+.487*last,.039),
    color=(1.032+.047*last,1.032,.97-.17*last,0.),smear=(.069,.034,.061*kick+.052*sn,0.),
    burn=(.965,.847,.751,.043*sn+.036*kick))
def plate(g,t):
 j=g.current;h=t-4405.
 n=j-4405
 extra=round(3.*sm(23.,42.,n)+3.*sm(64.,84.,n)+2.*sm(101.,119.,n)+3.*sm(140.,153.,n)+3.*sm(171.,191.,n))
 idx=min(242,n+extra)
 a=curve(h,(0,.111,.003),(34,-.013,.0),(87,.093,-.001),(115,.018,-.002),(143,-.047,-.004),(176,-.179,.001),(210,-.012,.005),(240,.139,.009),(288,.71,.013))
 w=sm(4580.,4637.,t)
 d=sm(4612.,4661.,t)
 x=.494+.041*sin(.029*h)+.119*d
 y=.489+.029*sin(.073*h-.6)-.123*d
 final=sm(4611.,4678.,t)
 y+=.071*final
 z=1.167+.061*sin(h*.031-.372)+.881*(1.-out(h/25.,4.))+.057*exp(-((h+18.)%36.-18.)**2/39.)*sm(10.,18.,h)
 z+=2.03*sm(4610.,4692.,t)**1.616
 z=max(z,1.015*(abs(cos(a))+ratio*abs(sin(a)))/(.999-2.*abs(y-.5)),1.012*(abs(cos(a))+.5625*abs(sin(a)))/(.999-2.*abs(x-.5)))
 screen(g,'arboretum',tex=(('leaf',('Local/Sylvan',idx)),),pan=(x,y,z,a),
        luma=(.176+4.78*final,.987-.124*final,.121+.039*g.a,.064*(1.-w)),tone=(.861*sin(.052*h-.313),.61,.581*final,.16+.47*final))
 if j<4425:
  q=sat(h/20.)
  tepal(g,(.021+2.058*out(q,2.)+.264*sm(10.,20.,h),.069+.742*q),4.93+.46*q,(.106+.703*q,-.18+.603*q,.758+.426*q),
      2.59+.61*q,7.31,.129,1.231,.097,1.,.409,.275)
 if j<4610:
  u=h/212.
  g.scatter(h,.014,-.053,.252+1.54*u,.117*sin(h*.062),.678,.693*sm(4408.,4433.,t)*sm(4610.,4554.,t),0,97,1204)
 motes(g,t,4405,.716)
def gilded(g,t):
 u=slip(4616.,4693.,t);h=t-4621
 p=mount(g,'garnet','garnet5_f','botanic4_v')
 g.c.enable_only(gl.DEPTH_TEST)
 warm=sm(4630.,4671.,t)
 wind=sm(4612.,4659.,t)
 z=curve(h,(-12,.018,.001),(4,.137,.013),(18,.367,.016),(37,.761,.018),(54,1.207,.042),(72,1.931,.034))
 x=curve(h,(-12,.351,-.003),(2,.206,-.009),(17,.074,-.008),(36,-.094,-.0013),(57,-.016,.0016),(72,.004,.001))
 y=curve(h,(-12,.27,-.004),(1,.149,-.002),(21,.038,-.005),(46,-.031,.0),(72,.003,.0))
 angle=-.758+.966*u-.153*sin(u*6.8)
 blur=.572*sm(4642.,4613.,t)+.024
 pupil=arr(g.pupil)*blur
 uniforms(p,place=(x,y,z,angle),lean=(.96-.803*wind,-.649+.671*wind,.3+.673*wind,.019*h),
       sensor=(*pupil,*g.jitter),focal=-.069,polish=(.742+.303*wind,.142*(1.-wind),warm,0.))
 for part,n,m,k in [(0,58,33,5),(1,16,9,5),(2,28,14,1),(3,13,6,30),(4,7,6,30),(5,6,5,88)]:
  uniforms(p,loD=(n,m,part,13.6))
  g.rect['garnet'].render(vertices=6*n*m,instances=k)
 if t>=4652.:
  import carillon
  if not hasattr(g,'press5'):g.press5=g.buffer(depth=True)
  swap=g.main
  g.main=g.press5
  g.main.use();g.main.clear()
  try:carillon.paint(g,t)
  finally:g.main=swap;g.main.use()
  rise=sm(4652.,4692.,t)
  seam=sm(4663.,4692.,t)
  screen(g,'inlay5',tex=(('brass',g.press5.color_attachments[0]),),over=True,
     frame=(x*(1.-seam),y*(1.-seam),mix(.043+z*.508,1.+.218*(1.-seam),sm(4667.,4682.,t)),.076*(1.-rise)),
     metal=(rise,1.023-.019*rise,.0,.0))
 motes(g,t,4405,.643*sm(4691.,4660.,t),1.)
def paint(g,t):
 plate(g,t)
 if g.current>=4613:gilded(g,t)
