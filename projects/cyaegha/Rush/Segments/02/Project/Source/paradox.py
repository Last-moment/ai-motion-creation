"""Memory at dinner. Goblet, repeated observations, pupil, eclipse."""
from acrylic import *
def shutter(j):return .233 if j<2101 else .388 if j<2245 else .456
def effect(j,p):
 if j<2101:
  a=hit(j,1957,3.46);b=hit(j,1993,2.84);c=hit(j,2029,3.25);z=hit(j,2047,2.45)+hit(j,2065,2.61)
  p.update(chem=(.21,.082,1.11+3.*(a+b)+1.83*(c+z),.047),color=(1.055,1.038,1.01,0.),
    smear=(-.351*a,.028,.182*a+.131*b+.083*c+.113*z+.114*sm(2091.,2101.,j)**3,0.),
    burn=(.984,.982,1.,a*.185))
 elif j<2245:
  a=hit(j,2101,2.8)+hit(j,2137,3.)+hit(j,2173,3.7)+hit(j,2209,2.61)
  z=sm(2231.,2245.,j)**2
  p.update(chem=(.147,.084,1.12+1.96*a+1.89*z,.062),color=(1.065,1.023,1.,0.),
    smear=(.027,.0,.128*a+.346*z,0.),
    burn=(.951,.963,.907,.132*a))
 else:
  a=hit(j,2245,2.49);c=hit(j,2281,3.52)
  s=sm(2375.,2389.,j)**3
  y=hit(j,2317,3.)+hit(j,2335,3.)+hit(j,2353,2.9)
  p.update(chem=(.216,.091+.067*a,1.08+2.32*(a+y+c),.053),
           color=(1.126,1.137,1.,0.),smear=(0.,.067,.177*a+.119*c+.053*y+.24*s,.0),
           burn=(.916,1.,1.,.133*a+.219*s),
           slit=(.062*c+.019*y,-.227,.0623,.121))
def reel(g,t,name,start,extra,scale,angle,x=0.,y=0.,m=.0):
 j=g.current;k=j-start
 z=max(1.,scale)
 w=ratio*(cos(angle)+ratio*abs(sin(angle)))*z
 tex=(name,min(157,max(0,int(k+extra))))
 surface(g,'velvet',x,y,w,w/ratio,angle,tex=(('scene',tex),),plate=(1. if name=='Opera' else .0,m,.017,0.))
def glass(g,t):
 j=g.current;h=t-1957;u=h/144.
 shift0=1.-out(h/18.,3.8)
 p=sm(1989.,1996.,t);z=sm(2022.,2032.,t);w=sm(2062.,2069.,t)
 s=1.048+.123*shift0+.057*p-.102*z+.053*w+.074*u**8
 r=.075*shift0+.046*sin(u*6.8)-.049*p+.063*z-.083*w
 # A fast one-to-one pass. Only the accents skip past extra source frames.
 more=round(2.*sm(1990,1997,j)+4.*sm(2026,2033,j)+2.*sm(2044,2052,j)+3.*sm(2061,2068,j)+3.*sm(2092,2100,j))
 g.sky(3)
 reel(g,t,'Goblet',1957,more,s,r,x=-.027*shift0+.014*u,y=.014*sin(u*6.),m=.37+.42*p)
 if j>=2029:
  g.scatter(h-72.,.415,.025,.266+1.751*out((h-72)/77.),-.734*u,.749,.629,0,34,830)
 if 1991<=j<2003:
  k=slip(1991,2003,t)
  flashStar(g,-.194+.136*k,-.039+.112*k,.052+.132*k,'f5fff8',sin(pi*k)*.83,.361)
 if 2045<=j<2056:
  k=slip(2045,2056,t)
  flashStar(g,.091-.182*k,.211+.171*k,.073+.137*k,W,sin(pi*k)*.77,-.322)
def loupe(g,key,x,y,z,ang,tx,ty,ref,lx,ly,spin,pal,ink=.75,teal=.0,back=True):
 if back:
  focus(g,x-.018,y-.031,z*1.37,'090924',.81)
  glyph(g,'hairline',x,y,z*1.21,ang+.14,C if teal>.5 else 'ec7661',.869,h=z*.941)
  glyph(g,'hairline',x,y,z*1.19,ang-.279,'ffe5bb',.815,h=z*.86)
 surface(g,'optic',x,y,z,z,ang,(tx,ty),tex=(('scene',key),('ornament','Rosin/Lace')),
  aspect=(*ref,lx,ly),detail=(spin,ink,teal,1.),low=vcol(pal[0]),high=vcol(pal[1]))
def proofs(g,t):
 # Test the glass again, pushing the reflected instant further with each observation.
 j=g.current;h=t-2101;u=h/144.
 if j<2173:
  inverse=j>=2137
  q=-1. if inverse else 1.
  u0,w,k=age(t,2137 if inverse else 2101,36.)
  a=q*(-.615+.559*out(u0*1.764,4.)+.261*u0+.873*k)
  dx=-.318+.29*u0
  if inverse:
   bg,hi,bud='080e20','17676e','4ad9d1'
   key=('Goblet',21)
  else:
   bg,hi,bud='260d24','dc3656','ffaf99'
   key=('Goblet',147)
  g.sky(8 if inverse else 6)
  g.card(key,x=.163*q,y=.021,w=3.12+.47*w+.56*k,angle=a*.64,fx=1,lo=bg,hi=hi,pat=(.401,.39,241.,.811))
  glyph(g,'glass',dx*q,.02,2.4,a-u0,W,.559)
  glyph(g,'dust',-.02,0,1.831,a,'ffe9e0',.829)
  for i in [-1,1]:
   X,Y=shift(a,(i*(.765-.137*u0+.271*w),.014*i))
   glyph(g,'botanic',X,Y,.684+.639*u0,.7*a+q*u0,bud,.689)
   g.card('Rosin/Lace',X,Y,1.54-.31*u0,angle=-a*.82,fx=2,hi='f1ecd2',alpha=.46)
  for i in [-1,1,0]:
   x0=(i*(.781-.197*u0+.164*w)+dx+.559*w-.43*k)*q
   X,Y=shift(a,(x0,-.049-.024*i))
   z=(.756+.114*i+.51*w+.096*u0+.496*k) if i!=0 else (.993+.603*w-.157*u0+.82*k)
   roll=a+q*.341-.59*u0*q
   if i==0 and not inverse:
    r=(.599-.088*u0,.536);key0=('Goblet',154);pal=('190d25','ffd4be');sx=.381+.061*u0;sy=sx*ratio
   elif not i and inverse:
    r=(.340,.087);key0='stand';pal=('0f1725','a3fff1');sx=.197-.083*u0;sy=sx
   elif (i>0)==inverse:
    r=(.51,.475);key0=('Goblet',80);pal=('0e182d','eaa270' if inverse else '89dbd7');sx=.516;sy=sx*ratio
   else:
    r=(.395,.152);key0='fly';pal=('0e1722','ffd9ac' if inverse else 'fcb29c');sx=.286;sy=.286
   loupe(g,key0,X,Y,z,roll*(1. if i==0 else -.7)+pi*(i!=0 and inverse),-.516*i,.09*q,r,sx,sy,roll-1.41*u0,pal,.712 if i else .363,float(inverse))
  g.scatter(h,.0,.019,.37+2.146*out(u0,4.),u0*.75,.664,.794,0 if inverse else 1,82,813)
  for sn in [-1,1]:
   x,y=shift(a,(.46*sn,-.314*q))
   flashStar(g,x,y,.035+.064*w,W,.88,a)
  return
 # Her eye becomes the vanishing point. The printed copy and the full-colour original part.
 v=slip(2173,2245,t);k=sm(2199,2210,t)
 q=1.-out(v*2.79,4.);throw=sm(2227,2246,t)**3
 a=.52*q-.174+.261*v-.46*k-.852*throw
 x=.272-.213*q-.146*v-.132*k
 y=.09+.113*q-.12*v
 s=3.61+1.49*q+.744*v+1.578*k+8.78*throw
 g.sky(9)
 g.card('field',-.014,.026,2.976,angle=-a,fx=1,lo='89102f',hi='f6b0ac',pat=(.423,.521,243.,.883))
 glyph(g,'intaglio',-.324,.072,1.564+1.13*v,.439-v,'711233',.85)
 key=('Motion/Saya4',206+j-2173)
 ref=(.3661,.161)
 g.card(key,x+.034,y-.021,s*1.03,ref=ref,angle=a,fx=2,hi='6effde')
 g.card(key,x,y,s,ref=ref,angle=a,fx=3,aux=(.873-.572*k,0.,0.,0.),lo='130e22',hi='ffd4bc',pat=(.463,.379,211.,.812))
 # Circular insert alternate: real glass -> plated flower -> pupil
 off=.711*q-.219*(1.-k)
 r=.36-.076*v+.363*q+.206*k+1.221*throw
 X,Y=shift(a,(off,-.051*(1.-k)))
 pos=(x+X,y+Y)
 if j<2209:
  loupe(g,('Goblet',17),*pos,r,a,.263,-.13,(.431,.486),.395,.702,-a+1.71*v,('0a1f2e','9affe6'),.591,1.)
 else:
  size=.092-.064*k+.071*(1.-v)
  loupe(g,key,*pos,r,a,-.125,.119,ref,size,size,a-.828*v,('082031','79e7cf'),.81,1.)
 for sn in [-1.,1.]:
  xx,yy=shift(a,(sn*.68,-.178*sn))
  glyph(g,'hairline',x+xx,y+yy,.793+.743*v,a+sn*.481,C if sn<0 else W,.854,h=.746)
  X,Y=shift(a,(sn*(.176+.213*v),.0))
  flashStar(g,x+X,y+Y,.046+.068*g.a,W,.863,a+.69)
 g.scatter(h-72.,x,y,.273+1.79*out(v*2.8,4),a-.67*v,.571,.86,1,78,543)
def corrosion(g,t):
 j=g.current;h=t-2245;u=sat(h/144.)
 hit0=1.-out(h/31.,5.);b=sm(2276,2286,t);c=sm(2310,2321,t)
 tail=sm(2357.,2389.,t)**3;q=slip(2317,2389,t)
 key=('Motion/Saya3',38+j-2245)
 # An open diagonal hand cuts across a close portrait. Open the whole picture before the eclipse.
 angle=.609*hit0-.128+.164*u+.174*b-.323*c+.53*tail
 x=-.103+.131*hit0+.411*u-.235*c-.112*tail
 y=.036+.083*u-.094*tail
 width=3.264+1.39*hit0-.448*u-.806*b+.361*c+2.16*tail
 g.sky(5)
 ref=(.746-.077*b,.252+.046*b)
 g.card('field',0.,.01,2.887,angle=angle*.9,fx=1,lo='11142d',hi='54325d',pat=(.358,.41,190.,.917))
 for sn in [-1,1]:
  h1=sn*(.711+.247*hit0)-.2*u
  lean=.211-angle*.38
  X,Y=shift(lean,(h1,.113*sn))
  glyph(g,'botanic',X,Y,1.141,.149-u*.781,sn<0 and '853864' or '176673',.79)
  vpanel(g,key,X,Y,1.986+.654*b+.473*u,(.506,.358),h1,.466,lean,'1d1230','ec7098' if sn==1 else '53bbbd',.732,angle=angle-.471*sn)
 # Full-colour photographic field opens in a travelling gate.
 z0=-.052+.179*sin(pi*u)
 thick=.323+.345*out(h/27.,5.)+.296*b+.268*c+.417*tail
 aa=-1.296-angle*.499
 blade=(aa,z0-thick*.5,z0+thick*.5,.00081)
 g.card(key,x,y,width,angle=angle,ref=ref,blade=blade,fx=3,aux=(.76*hit0,0,0,0),lo='1a142b',hi='ffcdca',pat=(.514,.46,172.,.822),expo=.943,contrast=1.032,sat=1.02)
 for sn in (-1.,1.):
  d=z0+sn*thick*.5
  X,Y=shift(-aa,(d,0.))
  stroke(g,X,Y,3.12,-aa+pi*.5,'69ecd8' if sn<0 else 'ff857e',.0024,.993)
 glyph(g,'dust',.073,.071,1.913+.59*u,.612-.157*u,'d3daff',.795)
 glyph(g,'hairline',x,y,1.727+.541*u,-.41+.813*u,'865bcb',.789,h=.624)
 g.scatter(h,.003,.051,.213+2.418*out(3.1*u,4),-.31*u,.738,.89,1,114,281)
 if j>=2317:
  # A dark disk overtakes the pupil in measured stages and becomes the sun of the next image.
  v=slip(2317,2353,t);w=slip(2353,2389,t)
  position=shift(angle,((.758-ref[0])*width,-(.242-ref[1])*width))
  x=x+position[0];y=y+position[1]
  r=(.029+.097*out(v*1.56)+.18*sm(2331,2340,t)+.166*sm(2348,2358,t)+2.243*w**5)*sm(2317.,2323.,t)
  if r>.003:
   xx=x*(1.-w);yy=y*(1.-w)
   for sn in [-1.,1.]:
    theta=.673+sn*(2.69*q-1.55*q*q)
    glyph(g,'hairline',xx,yy,r*(1.31+.48*q),theta,'fff7d4' if sn<0 else C,.931,h=r*.71)
   g.card('Rosin/Lace',xx,yy,r*1.379,angle=-1.43*q,fx=2,hi='ec927d',alpha=.8)
   g.card('pixel',xx,yy,r*1.18,r*1.18,fx=4,aux=(.863,0.,0.,0.),tint='edb587')
   g.card('pixel',xx,yy,r*1.18,r*1.18,fx=4,aux=(.851,0.,0.,0.),tint='091222')
   th=.5+q*4.586
   xx+=.507*r*cos(th);yy+=.507*r*sin(th)
   flashStar(g,xx,yy,.025+.086*sm(.01,.193,q),'fdf8e7',.964,th)
   focus(g,xx,yy,.431*r,'ea9168',.372)
def paint(g,t):
 j=g.current
 if j<2101:glass(g,t)
 elif j<2245:proofs(g,t)
 else:corrosion(g,t)
