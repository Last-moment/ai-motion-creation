"""A sleeve slides over a black-lacquer disc; the spinning reflection becomes the rim of the glass."""
from acrylic import *
from finale import border
def shutter(j):return .42 if j<1885 else .377
def effect(j,p):
 h=j-1813;s=hit(j,1849)+hit(j,1885)+hit(j,1921)
 pulse=sm(1940.,1957.,j)**3
 p.update(chem=(.14+.068*sm(1813,1830,j),.092+.052*s,1.41+1.87*s,.047),
  color=(1.055+.015*sm(1813,1843,j),1.024,1.,0.),
  smear=(.297-.909*pulse,.017,.082*s+.23*pulse,0.),
  burn=(.965,.945,.84,.133*s+.229*pulse))
def cabinet(g,t,h):
 u=sat(h/72.)
 x=-.166*u
 g.sky(5)
 g.card('field',-.025-u*.38,.034,2.366+.32*u,angle=-.185-.527*u,tint='827790',expo=.773)
 glyph(g,'glass',x,0,1.916+.33*u,.414+.243*u,'dfad9a',.76)
 glyph(g,'intaglio',0.,0.,1.776+.33*u,-.93-.62*u,C,.85)
 for sn in (-1.,1.):
  xx=sn*(.584+.441*u)
  leaf(g,xx,-.067*sn,1.564+.221*u,-.096+.164*u+(pi if sn<0 else 0),ex=.822)
 e=arr([.261*sin(3.3+3*u),.23*cos(4.7+u),-5.3])
 g.obj('sepals',trs((0,0,.2),1.684,rz(1.295+u*1.17)@rx(.195-.44*u)))
 g.obj('axis',trs((0,0,.031),1.762,rz(-1.57-1.27*u)@ry(.191*sin(4+4*u))))
 g.draw(0,e,(0,0,0),.11+.112*u,.746+.336*u,shift=(x,.047*u),sun=(.2,.21,.1),focus=5.4,stop=.012)
 glyph(g,'hairline',0.,0.,2.12+.111*u,-.179+.314*u,C,.82,h=.597)
def paint(g,t):
 j=g.current;h=t-1813.;u=sat(h/72.)
 pull=1.-exp(-max(0.,h)*.131)
 up=out(h/35.,3.1);l=sm(31.,57.,h)
 d=slip(1849,1885,t)
 e=slip(1885,1921,t)
 kick=sm(1813.,1818.,t)
 if h<72: cabinet(g,t,h)
 else:
  g.sky(8,(.417,-.23))
  g.card('house',-.013+.231*e,.018,2.576+.58*e,angle=-.31+.515*e,expo=.832,tint='865283')
  for sn in (-1,1):
   leaf(g,.807*sn,.21*sn,1.55,-.541+.371*e+(pi if sn<0 else 0),.78)
 if j<1885:
  x=.002+.428*pull-.143*u-.461*l-.07*d
  y=-.001+.061*sin(u*pi)-.021*d+.063*d**6
  z=.91+.181*pull+.274*u+.218*l+.97*d**7
  angle=-.019-.151*pull+.446*u-.168*d
  tx=-.278*up+.491*l-.04*d
  ty=.132*up-.294*l+.19*d**7
  spin=.116-.44*up-.012*h-.613*l-1.551*d**5
  shine=.482+u*.676-.251*l-.82*d**5
  ref=sm(44.,74.,h)*.35
 else:
  h1=t-1885
  v=slip(1921,1957,t)
  w=1.-out(e*1.113,4.)
  x=-.476+.794*(1.-w)+.083*e-.571*out(v*1.08,3.)-.582*v**5
  y=.138+.244*(1.-w)-.533*e+.202*out(v,4.)+.021*v**4
  z=2.932+.766*(1-w)-1.484*e-.852*out(v*1.3,4.)+.276*v**8
  angle=.222-.937*(1.-w)-.231*e+.825*v
  tx=.048-.23*(1.-w)+.302*v;ty=.061-.244*e+.337*v
  spin=-3.533-.015*h1-.47*e-.951*out(v,4)-.981*v**4
  shine=.223+.813*(1.-w)+.562*e-.928*v
  ref=.163+.841*sm(3.,29.,h1)-.651*sm(35.,64.,h1)
 focus(g,x-.017,y-.043,z*1.35,'020517',.874)
 surface(g,'lacquer',x,y,z,z,angle,(tx,ty),tex=(('stamp','Rosin/Label'),('lace','Rosin/Lace'),('region',('Vesper',int(sat((j-1813)/143.)*122)))),
        vinyl=(spin,shine,.966,.627-.289*sin(.043*h)),printP=(ref,g.a,.0,.0))
 if j<1872:
  cx=.0-.428*pull-.164*u-1.116*l
  cy=-.005+.046*pull+.046*u-.19*l
  width=.928-.147*pull+.343*u+1.27*l
  a=-.027+.174*pull+.037*u+.754*l
  focus(g,cx,cy-.031,width*1.862,'00061a',.73)
  border(g,cx,cy,width,a)
  g.card('Jacket',cx,cy,width,angle=a,fx=13,contrast=1.026,sat=1.041,expo=.984)
 if j<1885:
  for sn in (-1,1):
   X=sn*(.924+.467*pull+.341*l)
   Y=sn*(-.081+.101*u)
   leaf(g,X,Y, .962+.557*u,.567-.291*u+(pi if sn>0 else 0),ex=.914)
  glyph(g,'dust',0,.037,1.79+.49*u,.297+.462*u,'ffe3cb',.712)
  g.scatter(h+72.,-.096,-.08,1.442+.87*u,-.297+.477*u,.766,.964,0,149,733)
 else:
  glyph(g,'hairline',x,y,z*1.115,angle-.332+.652*v,'fccebb',.834,h=z*.828)
  g.scatter(h1,.137,.056,.523+1.616*out(v+.68*e),.761*e+v,.581,.861,0,97,45)
 # Small specular jewel on a moving tangent. Always map it through the same tilted plane.
 if j>=1830:
  i=.869*z*.5
  dx=i*cos(shine);dy=i*sin(shine)
  v0=1.+dx*tx+dy*ty
  sx,sy=shift(angle,(dx/v0,dy/v0))
  k=sm(1831.,1846.,t)
  flashStar(g,x+sx,y+sy,.033+.063*g.a,'fff5ec',k,angle+.679)
  focus(g,x+sx,y+sy,.232,'ffa982',.216*k)
