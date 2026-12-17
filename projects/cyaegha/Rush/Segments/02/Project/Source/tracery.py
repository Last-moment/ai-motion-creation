"""Wrought gallery rail with brass inlay and real rolling parallax."""
from acrylic import *
def lattice(g):
 if hasattr(g,'vault_fin'):return
 m=Mesh()
 line=lambda p,x=.026,c=40:m.path(arr(p),x,c,7)
 for a,r in [(.0,.028),(.044,.007),(-.058,.014)]:
  line([(a,-3.,-.023),(a,.644,.003),(a,3.1,.061)],r)
 for i in range(-2,3):
  y=i*1.646
  for s in (-1.,1.):
   def X(a,b,c=0.):return (s*a,b+y,c)
   line(bez(X(.0,.932),X(.065,.617),X(.426,.432),X(.414,.064),n=28),.011,40)
   line(bez(X(.0,-.86),X(.059,-.527),X(.419,-.385),X(.414,.064),n=25),.009,40)
   line(bez(X(.035,.855),X(.124,.637),X(.447,.374),X(.458,.053),n=19),.0037,45)
   for v in [-1,1]:
    P=bez(X(.028,.069),X(.085,.116+.366*v),X(.326,.003+.307*v,.039),X(.309,.047+.161*v),n=20)
    line(P,.012,40)
    a=np.linspace(0,1.761*TAU,31)
    rad=.071*(1.-a/(2.1*TAU))
    line(stack(s*(.238+rad*cosn(a)),y+.054+v*(.161-rad*sinn(a)),.014),.0063,41)
   line(bez(X(.0,.23),X(.124,.044),X(.128,.054),X(.0,-.145),n=11),.008,45)
   line(bez(X(.087,.021,-.03),X(.153,-.033),X(.274,.16),X(.414,.064),n=16),.007,42)
   m.gem(X(.419,.057,.0),(.021,.121,.031),45)
   m.gem(X(.421,.062,-.03),(.023,.027,.023),43)
  m.gem((0.,y+.052,-.046),(.056,.135,.021),41)
  m.gem((0.,y+.052,-.064),(.034,.108,.021),48)
  for dy in (.263,.224,-.147,-.179,.676,.703,-.582):
   m.lathe((0.,y+dy,-.015),[(-.017,.026),(-.008,.068),(.005,.066),(.023,.027)],45 if dy<0. else 40,10)
 v,i=m.done()
 g.files.append({'Gates_v':v,'Gates_i':i})
 g.vault_fin=True
def baluster(g,t):
 j=g.current;lattice(g)
 h=t-3973;v=slip(3973,4117,t);x=slip(4117,4261,t)
 if j<4109:
  if j>=4041:return
  # A left-to-right dolly across a real foreground rail.
  phi=-.373+.383*v
  for i in range(2):
   k=2.236+1.684*i
   shift=-.124-.107*h+k
   z=1.084+.181*i
   if abs(shift)>.62+1.44*z:continue
   g.obj('Gates',trs((shift,.129+.246*i,z),.855,ry(.41-.044*i)))
  g.draw(2,(.0,0.,0.),(0.,0.,2.),phi,.795,sun=(1.46,3.21,1.642),focus=3.736,stop=.064)
 else:
  punch=hit(t,4117,6.21)
  rise=sm(4154.,4201.,t)
  impulse=hit(t,4153,6.22)+hit(t,4189,5.66)+hit(t,4225,9.)
  for sn in (-1.,1.):
   y=.183-.411*sn+.36*sin(x*7.1+sn)
   z=1.663+.271*sin(x*4.8)+.071*sn+(.0 if j>=4117 else (4117-t)*.437)
   cusp=(.302 if j>=4117 else 1.36-.993*sm(4109,4117,t))+.621*out((t-4117)/22.,4.)+.219*x+.497*x**4
   xx=sn*(cusp*(z/.766)+.022*impulse)
   if z>.379:g.obj('Gates',trs((xx,y,z),1.293,rz(.087+.111*sn-.227*x)@ry(.515*sn)))
  g.draw(2,(0.,0.,0.),(0.,0.,1.),-.26+.391*x-.274*punch,.837,sun=(.963,1.51,4.),focus=3.89,stop=.047)
