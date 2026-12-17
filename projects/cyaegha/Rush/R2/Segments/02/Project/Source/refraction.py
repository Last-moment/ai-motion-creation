"""F1957..2388. A spinning stem, travelling loupe and orbit of an eye."""
from acrylic import *
from paradox import effect as original_grade,loupe
def effect(j,p):
 original_grade(j,p)
 p['slit']=(0.,0.,0.,0.)
 if j>=2353:
  import keys2
  q=dict(p)
  keys2.effect(j,q)
  w=sm(2354.,2384.,j)
  for name in p:p[name]=mx(p[name],q[name],w)
from stride2 import travel
def chamber(u):
 # A single continuous roll, moving across the table as the lens banks around the bowl.
 a=.11-1.31*TAU*u
 x=-.088*cos(2.*a-.577)+.065*sin(2.31*a)
 y=.068*sin(2.*a-.563)
 w=1.226+.243*(.5+.5*cos(2.143*a+.84))+.041*sin(a*3.17)
 return x,y,w,a
def glass(g,t):
 h=t-1957.
 x,y,w,a=travel(chamber,h,144)
 j=g.current
 key=('Goblet',6+j-1957)
 screen(g,'bowl2',eye2=(x,y,w,a),tex=(('scene',key),),plate=(.0,.629,.017,0.))
 # Tangencies echo the engraved rim of the record and prepare the loupe.
 for i in (0.,1.):
  b=.884+i*pi-.056*h
  r=.873+.193*sin(.036*h+.33)
  X=x+cos(b)*r
  Y=y+sin(b)*r
  glyph(g,'hairline',X,Y,.829+.271*sin(.032*h),b-.616,'f4c898',.524,h=.814)
  if i<.5:flashStar(g,X,Y,.061+.049*g.a,W,.774,b+.318)
 if j>=2019:
  g.scatter(h-62.,.027,.013,.223+1.909*slip(2019.,2101.,t),.037*h,.712,.49,0,61,830)
def lens_train(g,t):
 h=t-2101.
 z=h/72.
 cool=g.current>=2137
 page=('Goblet',21 if cool else 148)
 bg,hi,bud=('080e20','17676e','4ad9d1') if cool else ('260d24','dc3656','ffaf99')
 g.sky(8 if cool else 6)
 x=.312*cos(z*pi);y=.079*sin(z*TAU)
 a=.49-1.443*z
 g.card(page,x=x,y=y,w=4.799,angle=a,fx=1,lo=bg,hi=hi,pat=(.401,.39,241.,.811))
 glyph(g,'glass',x,y,2.53,a-z,W,.639)
 glyph(g,'dust',-.02,0,2.364,a,'ffe9e0',.824)
 # The strip is laid on a convex rail. Individual glass elements retain a
 # distinct projected depth and never stop as their colour changes.
 heading=-.326+.842*z
 for i in range(-2,7):
  d=(18.*i-h+6.)*.048
  if abs(d)>2.14:continue
  X,Y=shift(heading,(d,.322*sin(d*1.329+z*3.917)+.108))
  shade=1./(1.+d*d*.124)
  glyph(g,'botanic',X,Y,1.346*shade,.057*h+i*1.67,bud,.782)
  g.card('Rosin/Lace',X,Y,2.296*shade,angle=-.0395*h-i*.462,fx=2,hi='f1ecd2',alpha=.464)
 def pos(i):return (18.*i-h+6.)*.048
 for i in sorted(range(-2,7),key=lambda x:-abs(pos(x))):
  d=pos(i)
  if abs(d)>1.94:continue
  z0=1./(1.+.249*d*d)
  X,Y=shift(heading,(d,.174*sin(d*1.77+z*3.917)))
  diag=.864*z0+.165
  pitch=-.242*d
  rol=.377*d+.216*cos(h*.043)+.063
  ph=.05*h-i*1.881
  if i%4==0:
   key=('Goblet',150);ref=(.548,.48);sx=.414;sy=sx*ratio;pal=('190d25','ffd4be')
  elif i%4==1:
   key='fly';ref=(.386,.151);sx=.314;sy=sx;pal=('0e1722','ffd9ac' if cool else 'fcb29c')
  elif i%4==2:
   key=('Goblet',80);ref=(.51,.475);sx=.541;sy=sx*ratio;pal=('0e182d','eaa270' if cool else '89dbd7')
  else:
   key='stand';ref=(.338,.089);sx=.213;sy=sx;pal=('0f1725','a3fff1')
  loupe(g,key,X,Y,diag,rol,pitch,.097*sin(.046*h),ref,sx,sy,ph,pal,.642 if i%2 else .395,float(cool))
  sx,sy=shift(ph,(.471*diag,.0))
  flashStar(g,X+sx,Y+sy,.038+.033*g.a,W,.741,ph)
 g.scatter(h,.0,.019,.72+.938*z,.021*h,.549,.697,0 if cool else 1,56,813)
def offset(u):
 return (.349*cos(8.11*u+.113)-.039*u,
        -.207*sin(8.02*u+.537)+.08*u,
        2.876+5.959*(u-.35)**2+4.312*exp(-u*7.)+3.62*u**5,
        .391-1.403*u+.242*cos(8.39*u))
def through(g,t):
 h=t-2173.;u=h/72.
 x,y,size,a=travel(offset,h,72)
 key=('Motion/Saya4',206+g.current-2173)
 g.sky(9)
 g.card('field',-.185+.322*u,.04,4.217,angle=-.077*h,fx=1,lo='6c0b22',hi='fcb3a5',pat=(.423,.521,243.,.883))
 glyph(g,'intaglio',-.646+1.126*u,.072,1.73+1.539*u,.66-u*2.831,'711233',.837)
 ref=(.3661,.161)
 k=sm(2196,2209,t)
 g.card(key,x+.028,y-.019,size*1.021,ref=ref,angle=a,fx=2,hi='6effde')
 g.card(key,x,y,size,ref=ref,angle=a,fx=3,aux=(.734-.401*k,0.,0.,0.),lo='130e22',hi='ffd4bc',pat=(.463,.379,211.,.812))
 r=.119+.514*(1.-k)+1.463*u**3
 X,Y=shift(a,(-.752*(1.-k),.299*sin(.052*h)*(1.-k)))
 pos=(x+X,y+Y)
 if g.current<2202:
  loupe(g,('Goblet',17),*pos,r,a,.263,-.13,(.431,.486),.395,.702,-a+1.71*u,('0a1f2e','9affe6'),.591,1.)
 else:
  diameter=r/size*.902
  loupe(g,key,*pos,r,a,-.125,.119,(ref[0]-.503*(1.-k)/size,ref[1]-.169*(1.-k)/size),diameter,diameter,a-3.274*u,('082031','79e7cf'),.81,1.)
 for sn in [-1.,1.]:
  xx,yy=shift(a,(sn*.68,-.178*sn))
  glyph(g,'hairline',x+xx,y+yy,.793+.743*u,a+sn*.481,C if sn<0 else W,.854,h=.746)
  X,Y=shift(.057*h,(sn*.189,.0))
  flashStar(g,x+X,y+Y,.037+.041*g.a,W,.732,a+.69)
 g.scatter(h,x,y,.344+1.85*u,a-.67*u,.58,.751,1,78,543)
def litho_path(v):
 # Enter on the eye, loop past her hand, leave on the same eye.
 x=curve(v,(0.,-.167,-1.22),(.22,-.29,1.041),(.58,.461,.369),(.77,.28,-1.412),(1.,-.064,-.296))
 y=curve(v,(.0,-.133,1.71),(.26,.209,.177),(.53,.121,.501),(.74,.211,-.158),(1.,.023,-.711))
 z=curve(v,(.0,6.71,-9.87),(.21,4.58,-8.68),(.58,2.153,-1.617),(.721,1.997,.131),(1.,3.213,10.87))
 a=curve(v,(.0,-.966,2.73),(.335,-.114,2.27),(.663,.503,.559),(1.,-.38,-3.427))
 return x,y,z,a
def eye_path(v):
 r=.217*(1.-v)**.87 if v<1. else 0.
 return (-.064*(1.-v)+r*sin(8.63*v),.023*(1.-v)-.751*r*sin(8.63*v+.437)+.069*sm(.43,.0,v),
         3.213*exp(3.223*v),-.38-2.53*v)
def pupil(g,t,x,y,z,a):
 h=t-2317.
 # Render the key world on a separate depth plane so the portrait stays untouched.
 import keys2
 if not hasattr(g,'_eyeCurtain2'):g._eyeCurtain2=g.buffer(depth=True)
 old=g.main
 g.main=g._eyeCurtain2
 g.main.use();g.main.clear()
 try:keys2.paint(g,t)
 finally:g.main=old;old.use()
 dia=.0194*z
 normal=sm(.128,1.14,dia)
 hot=max(hit(t,2335,4.5),hit(t,2353,6.7))
 screen(g,'pupil2',tex=(('world2',g._eyeCurtain2.color_attachments[0]),),over=True,
        iris=(x,y,dia,normal),metal=(-a,sm(2323.,2353.,t),.237*(1.-normal),hot))
 if normal<.98:
  k=sm(2320.,2349.,t)*(1.-normal)
  glyph(g,'hairline',x,y,dia*2.42,.738-h*.041,C,k*.419,h=dia*2.172)
  flashStar(g,x+.39*dia,y-.088*dia,.021+.055*hot,'f8fff9',k*.667,a+.683)
def corrosion(g,t):
 j=g.current
 h=t-2245.
 u=h/144.
 key=('Motion/Saya3',38+j-2245)
 if j<2317:x,y,width,angle=travel(litho_path,h,72)
 else:x,y,width,angle=travel(eye_path,h-72.,72)
 g.sky(5)
 g.card('field',0.,.0,3.67,angle=.042*h,fx=1,lo='11142d',hi='54325d',pat=(.358,.41,190.,.917))
 # Broad ink slashes at the margins. Their artwork moves in its own depth plane.
 for sn in [-1,1]:
  a=.21-.33*angle
  hh=sn*.728+.13*sin(h*.091+.381*sn)
  X,Y=shift(a,(hh,.291*sin(h*.079-.43*sn)))
  glyph(g,'botanic',X,Y,1.183,.143-.031*h,sn<0 and '853864' or '176673',.79)
  vpanel(g,key,X,Y,2.047+.677*cos(h*.067+sn),(.506,.358),hh,.589,a,'1d1230','ec7098' if sn==1 else '53bbbd',.728,angle=angle-.471*sn-.012*h)
 # Travel on a diagonal through the exposed art. The live eye remains fully lit.
 aa=-1.23-angle*.576
 w0=.557+.641*sm(1.,55.,h)+1.991*sm(68.,114.,h)
 d=cos(aa)*x-sin(aa)*y
 c0=d*.609+.071*sin(.086*h)
 blade=(aa,c0-w0*.5,c0+w0*.5,.001)
 ref=(.718+.018*u,.267+.011*u)
 g.card(key,x,y,width,angle=angle,ref=ref,blade=blade,fx=3,aux=(.667*sm(2261.,2244.,t),0,0,0),
   lo='1a142b',hi='ffcdca',pat=(.514,.46,172.,.822),expo=.938,contrast=1.057,sat=1.047)
 if w0<2.59:
  for sn in (-1.,1.):
   dist=c0+sn*w0*.5
   X,Y=shift(-aa,(dist,0.))
   stroke(g,X,Y,3.14,-aa+pi*.5,'69ecd8' if sn<0 else 'ff857e',.0024,.991)
   x1,y1=shift(-aa,(dist+.017*sn,0.))
   stroke(g,x1,y1,3.14,-aa+pi*.5,'dacdca',.00126,.703)
 glyph(g,'dust',.073,.071,1.913+.59*u,.612+.034*h,'d3daff',.783)
 glyph(g,'hairline',x,y,1.627+.871*u,-.41+.049*h,'865bcb',.764,h=.671)
 g.scatter(h,.003,.051,.494+1.731*u,-.037*h,.699,.841,1,124,281)
 if j>=2323:pupil(g,t,x,y,width,angle)
def paint(g,t):
 if g.current<2101:glass(g,t)
 elif g.current<2173:lens_train(g,t)
 elif g.current<2245:through(g,t)
 else:corrosion(g,t)
