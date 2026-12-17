"""Counterpoint, main downbeat and the first eight bars."""
from plates import *
from numerals import sculpt,entry
SEAT=(.395,.150)
OPEN=(.337,.0876)
JACKET=(.147,.248)
MAR='e03048';SEA='0e363e';BLUSH='f6d3c2';EMBER='fe6359'
def count(g,t):
 j=g.current
 if 1184<=j<1201:return entry(g,t)
 if j<1184:
  i=(j-1093)//36
  h=t-(1093+36*i)
  u=sat(h/36);hit=exp(-max(h,0.)/4.3);k=u**9
  a=(1 if i!=1 else -1)*(-.22*hit+.154*u-.092-.28*k)
  # In every layout the number, and only the number, keeps the optical centre.
  w=.435+.212*hit-.021*u+.14*k
  if i==0:
   g.sky(8,(.43,0))
   g.card('field',-.23+u*.46,0,2.45,angle=a,fx=1,lo='040a18',hi='1b5963',pat=(.43,.33,208.,.83))
   glyph(g,'fan',.011,.0,1.31+hit-.116*u,-a-u*.33,'497979',.45)
   emblem(g,-.55+.23*u,.07,1.325+.21*hit,a-.36*u,False,'9efce3','e44362')
   leaf(g,-.897+.145*u,.04,1.179,a-.38,1.,1,'071525','f15768')
   txt(g,'one',-.739+.105*u,-.024,.48+a*.1,.0,'ecab9f',.13)
   sx=.472-.091*u+.34*hit+.47*k
   g.card('stand',sx-.025,.089,4.73-1.19*u,angle=-.069-a,ref=OPEN,fx=2,hi='66efe6',alpha=.59)
   g.card('stand',sx,.061,4.73-1.19*u,angle=-.069-a,ref=OPEN,fx=1,lo=D,hi='7addd6',pat=(.481,.446,177.,.72))
   glyph(g,'hairline',sx,.043,.411+hit+u*.43,a*.74,'ffe8cc',.73,h=.24+u*.33)
   g.card('pixel',0,.0,.93,1.42,fx=11,hi='070916',alpha=.95)
   col=W;shade='d82c4b';accent=C
  elif i==1:
   g.sky(9)
   g.card('field',.1,.04,2.61,angle=a,fx=1,lo='d09487',hi='fff1df',pat=(.32,.28,193.,.84))
   for sn in (-1,1):
    b=0. if sn<0 else pi
    X=sn*(.464-.096*u+.29*hit+.29*k)
    y=sn*(.075-.156*u)
    back='0c232f' if sn<0 else '771836'
    top='f0887c' if sn<0 else '1a293b'
    glyph(g,'intaglio',X,y,.91+hit-.44*u,-a+sn*u*1.27,back,.86)
    g.card('fly',X+.021*sn,y-.012,3.72-1.08*u,angle=b-.26+a,ref=SEAT,fx=2,hi=top)
    g.card('fly',X,y,3.72-1.08*u,angle=b-.26+a,ref=SEAT,fx=1,lo=back,hi='fbb8a2',pat=(.52,.427,172.,.72))
    glyph(g,'hairline',X,y,.593+hit-.21*u,a+sn*.64,'ffefe0',.94,h=.265)
    flashStar(g,X+.09*sn,y-.16*sn,.043,W,1.,a)
   g.card('pixel',0,0,1.,1.38,fx=11,hi='f6d8c7',alpha=.92)
   col='162238';shade='fe736d';accent='951333'
  else:
   g.sky(6)
   # Three screen-printed negatives pass each other on the same diagonal axis.
   b=.134+a*.61
   for idx in (-1,0,1):
    s=idx*(.336+.041*hit)
    px=(1 if idx==0 else -1)*(.18-.317*u+hit*.58-.41*k)
    px+=.135 if idx==-1 else -.213
    py=px*math.tan(b)-s
    back='171028' if idx==0 else '5a0d33'
    top='d3435e' if idx==0 else 'fa524b'
    vpanel(g,'stand',px,py,6.7-u*1.72+idx*.85,OPEN,s,.333,-pi*.5+b,back,top,.82,angle=b+.285*idx)
   glyph(g,'glass',0,.0,1.168+.29*hit-.19*u,a-.89*u,'ffb79b',.69)
   glyph(g,'dust',.046,.02,1.67,a,'f7d1bd',.74)
   g.card('pixel',0,0,.91,1.24,fx=11,hi='310928',alpha=.83)
   col=W;shade='1aa999';accent='ffb993'
  x=.005+(.03 if i==0 else 0.)
  z=.79+.361*hit+.09*u+.35*k
  glyph(g,'hairline',.003,.0,z,pi+a+.359*u,accent,.89)
  glyph(g,'hairline',.003,.0,z*1.48,a-1.16*u,accent,.78,h=z*.43)
  for sn in [-1,1]:
   ang=a+.647*u*sn
   xx,yy=shift(ang,(sn*z*.56,0.))
   flashStar(g,xx,yy,.048+.026*hit,col,.99,ang)
  sculpt(g,t,i,h)
  for sn in (-1,1):
   stroke(g,sn*.655,.0,.479,.0,col,.0011,.7)
   flashStar(g,sn*.554,0,.021,col,.9,0)
  g.scatter(h,.0,.0,.46+1.42*out(u,4),u*.56,.67,.79,0 if i==0 else 2,68,79+i)
  return
 # Here we go: open the slit as the eye approaches. Through her gaze into the drop.
 h=t-1201;u=sat(h/36.);v=out(u*1.52,6.);run=sm(.36,.89,u)
 g.sky(5)
 a=-.39+.443*v-.155*u+.438*u**8
 x=-.342+.456*v-.114*run
 y=.15*(1.-v)+.042*(1.-run)
 z=2.18+1.74*v+1.22*u+4.13*run+31.45*u**11
 g.card('field',-.402*u,.07,3.33+.533*u,angle=a,tint='582c53',expo=.81)
 glyph(g,'glass',x,y,1.39+.27*u,a+.14*u,'ace7ee',.84)
 g.card('fly',x,y,z,angle=a,ref=SEAT,fx=3,aux=(.924*sm(1227,1204,t)+.71*sm(1227,1236,t),0,0,0),lo='122238',hi='ffd8c3',pat=(.505,.412,202.,.62),contrast=1.127)
 b=.054+.242*v+.116*u+.474*u**7
 for sn in [-1.,1.]:
  yy=sn*(b+.399)
  A=-.82*a
  x0,y0=shift(A,(0,yy))
  stroke(g,x0,y0,3.2,A,D,.8)
  x0,y0=shift(A,(0,sn*b))
  stroke(g,x0,y0,3.2,A,('eb5167' if sn==1 else C),.0015)
 if j<1212:entry(g,t)
 glyph(g,'hairline',x,y,z*.061,-.73+a+u**2,C,.91*sm(.47,.75,u))
 if u>.68:
  glyph(g,'intaglio',x,y,z*.073,-.5+1.62*run,'12323e',sm(.7,.99,u))
  glyph(g,'fan',x,y,z*.037,-.11+.95*run,'86f8e8',sm(.69,1.,u))
  flashStar(g,x,y,.55*u**12,C,1.,.07)

# Individual script glyphs retain a shared baseline even during the peel.
LAYS=json.load(open(ROOT/'Art/Type/Letters/Bounds.json'))
def letter(g,r,point,size,spin,alpha,tint='ffffff',off=(0.,0.),tilt=(0.,0.),hinge=0.,ink=False):
 x,y=point;xx,yy=r['pivot'];x0,y0,x1,y1=r['bounds']
 x0=max(0,x0-8);x1=min(4096,x1+8);y0=max(0,y0-8);y1=min(1024,y1+8)
 w=x1-x0;h=y1-y0
 px,py=shift(spin,((xx-2048)*size/4096.,(512-yy)*size/4096.))
 g.card('Type/Letters/'+r['id'],x+px+off[0],y+py+off[1],size*w/4096.,size*h/4096.,angle=spin+hinge,ref=((xx-x0)/w,(yy-y0)/h),alpha=alpha,tint=tint,tilt=tilt,crop=(x0/4096.,y0/1024.,w/4096.,h/1024.),fx=2 if ink else 0,hi='080915')
def logotype(g,t):
 d=t-1237
 if d<3 or d>=136:return
 u=sat(d/144.);hit=exp(-max(d,0.)/8.)
 end=sm(110.,136.,d)
 x=.0+.015*sin(4.1*u)-.11*end
 y=-.223+.013*sin(u*4.7)+.047*end
 a=.018-.021*u-.062*hit-.137*end
 w=1.117+.27*hit-.072*u+.198*end
 rise=sm(1,20,d);alpha=rise*(1.-end)
 g.card('pixel',x,y-.026,1.76,.622,angle=a,fx=11,hi='010216',alpha=.91*alpha)
 g.card('pixel',x,y-.013,1.41,.376,angle=a,fx=11,hi='09021a',alpha=.803*alpha)
 if d>22:
  ink=sm(22,42,d)*(1.-sm(111,125,d))
  g.card('orbit',x,y,w,angle=a,alpha=ink,blade=(-a,-.77,.77,.001))
  g.card('cya',x+.0027,y-.005,w,angle=a,alpha=ink,fx=2,hi='010216')
 for k,r in enumerate(LAYS):
  if k>=7:continue
  j=k-3
  n=sat((d-3-abs(j)*2.8-1.4*(j>0))/20.)
  p=1.-out(n,3.2)
  q=sm(111+2*k,123+2*k,d)**2
  H=sm(0,.42,n)*(1.-q)
  if H<.0001:continue
  # The first letter uncurls out of the arc. Different depths for every stem.
  tx=.24*j*p-.47*q
  ty=(.064+.131*cos(k*2.42))*p+.44*q
  letter(g,r,(x,y),w,a,H,'ffffff',(tx,ty),tilt=(p*.7-.4*q,0),hinge=p*(-.25*j-.24)+.68*q)
 if d>=27 and d<122:
  p=sm(27.,41.,d)*(1.-sm(108.,122.,d))
  yy=y-w*.151-.025*(1.-p)
  txt(g,'usao',x,yy,.144*(w+.023),a,'fff5e7',p)
  for sn in [-1.,1.]:
   dx,dy=shift(a,(sn*.136*w,0.))
   stroke(g,x+dx,yy+dy,.085*w,a,'7de7e3',.001,p)
   flashStar(g,x+dx*1.345,yy+dy*1.345,.0114+.006*g.a,W,p,a)
 if d>=26:
  f=slip(26,96,d)
  xx,yy=shift(a,((f-.5)*w*.896,.063*w*sin(pi*(f-.28))))
  opacity=sin(pi*f)**.64
  flashStar(g,x+xx,y+yy,.05+.034*g.a,W,opacity,a-.11)

def drop(g,t):
 # The lens is on the open eye at the instant of the bass impact.
 # Three differently geared platinum wheels fan out from behind her shoulders.
 j=g.current;h=t-1237;u=slip(1237,1381,t)
 hit=exp(-max(h,0.)/6.7);push=sm(1299,1312,t);release=sm(1312,1349,t)
 wind=sm(1347,1380,t)**3;last=sm(1362,1381,t)**4
 pulse=1.-sm(1236.78,1251.,t)
 x=-.074-.061*hit+.077*sin(u*4.3-.8)+.088*push+.013*release
 y=.284-.191*hit-.014*u+.025*push-.019*release
 x*=1.-wind;y*=1.-wind
 z=1.062+.146*exp(-max(h,0.)/26.)+.063*u+.235*push-.172*release+2.245*hit+3.5*wind+7.39*last
 a=-.126+.21*u+.382*hit-.132*push+.223*wind
 ex=.027-.088*sin(.3+3.78*u);ey=.065-.042*u
 bg=.994+.74*hit+.136*push-.094*release+.33*u+2.11*wind
 g.sky(0,(ex,ey+.136))
 g.card('field',ex-.071,ey-.09,2.573+.12*u,angle=.07-.18*u,tint='4a8289',expo=.637,alpha=.88)
 glyph(g,'glass',ex,ey,1.426*bg,.44-.671*u,'56cfea',.89)
 glyph(g,'fan',ex,ey,1.032*bg,.76+u*.625,'84c9d7',.59)
 for sn in [-1.,1.]:
  leaf(g,sn*(.707-.171*u+.147*hit),sn*(.11+.07*sin(4.*u)),1.231+.139*u,.23-.27*u+(pi if sn<0 else 0),.91)
 e=arr([.38*sin(3.2*u),.23*cos(3.7*u),-5.3])
 twist=.643+.753*out(h/38,4.)+u*1.21+.373*push+wind*.729
 g.obj('axis',trs((0,0,.031),1.291,rz(-twist*.55)@ry(.088*sin(4*u))))
 g.obj('sepals',trs((0,0,.61),1.744,rz(twist+.294)@rx(-.172+.467*u)))
 g.obj('blades',trs((0,0,.26),1.394,rz(twist*-.51-.291)@rx(.11)))
 g.obj('quills',trs((0.,.0,.0),1.521,rz(.178+.412*twist)))
 g.draw(0,e,(0,0,.061),.051+.16*u,.72*bg,shift=(ex,ey),sun=(.16,.52,.8),focus=5.1,stop=.009)
 glyph(g,'hairline',ex,ey,2.326*bg,.396-.557*u,C,.91,h=.723*bg)
 glyph(g,'hairline',ex,ey,1.96*bg,.312-.551*u,W,.84,h=.536*bg)
 glyph(g,'dust',ex,ey,1.773*bg,.747*u,C,.99)
 g.scatter(h-.08,ex,ey,.023+2.91*out(u*2.72,4),.447*u,1.24,.95,1,303,21)
 # indigo key, then a very thin cyan rim
 g.card('pixel',x-.046,y-.021,z*.873,.77*z,fx=11,hi='0b0c21',alpha=.77)
 glyph(g,'hairline',x-.045,y-.018,z*.457,.512+u*.63,'e49da5',.84,h=z*.482)
 tilt=(-.052+.078*u,.01)
 g.card('fly',x+.023-.051*hit,y-.021,z*1.02,angle=a-.017,ref=SEAT,tilt=tilt,fx=2,hi='040717',alpha=.83)
 g.card('fly',x-.003-.086*hit,y+.001,z*1.007,angle=a,ref=SEAT,tilt=tilt,fx=2,hi='72fff4',alpha=.96)
 g.card('fly',x,y,z,angle=a,ref=SEAT,tilt=tilt,fx=3,aux=(.61*pulse,0,0,0),lo='0a132d',hi='ebf8f9',pat=(.5,.5,255.,.32),contrast=1.052,expo=.912,sat=1.331)
 for sn in [-1.,1.]:
  X=sn*(.833+.31*hit-.072*u+.99*wind)
  leaf(g,X,-.529+.092*u+.067*sn-.494*wind,1.053+.366*u+.479*wind,.07-.263*u+(.0 if sn<0 else .813),.728)
 g.scatter(h*.81+.3,ex,ey,.116+1.72*out(u*3.,3.),-u*.83,1.119,.94,0,164,54)
 if h>68.5:g.scatter(h-69,ex,ey,.28+2.04*out((h-69)/36.),-.52*u,1.323,.99,0,139,85)
 if j<1254:
  glyph(g,'fan',-.072,.114,.141+2.636*out(h/17,2),a-.071,'b2fdef',.57*pulse)
  glyph(g,'hairline',-.072,.114,.241+3.03*out(h/17,2),a-.12,'f3fff9',.95*pulse)
  flashStar(g,-.072,.114,.33*pulse,'d7fffa',.58*pulse,.071)

def passage(g,t):
 j=g.current
 if j<1453:
  # A brief return to the spindle followed by a diagonal exposure of the lifted profile.
  if j<1426:spine(g,t,1)
  else:g.sky(5)
  if j<1405:return
  v=slip(1405,1453,t)
  h=t-1405.;w=sm(0.,.41,v)
  if j<1426:g.matte=('Motion/Cross',min(62,(j-1405)*3),1)
  g.card('field',-.03+.169*v,.031,2.467+.11*v,angle=.059-.273*v,tint='85304c',expo=.706)
  glyph(g,'glass',.09,.091,1.47+.45*v,-v*1.045,'d34754',.967)
  glyph(g,'intaglio',.186,.086,1.41+.439*v,.16-v*.167,'f7c7ac',.471)
  # wind and head motion run at the original 60 Hz
  k=('Motion/Saya1',j-1405+36)
  a=-.047+.28*(1-w)-.062*v+.091*v**9
  x=.081+.263*(1.-w)-.158*v
  y=.104-.046*v-.045*v**5
  z=1.928+.473*(1-w)+.178*v+.47*v**4+1.676*v**9
  ref=(.598,.327)
  g.card(k,x-.023,y-.021,z*1.017,angle=a-.016,ref=ref,fx=2,hi='f05657')
  g.card(k,x,y,z,angle=a,ref=ref,fx=3,aux=(.12+.66*(1.-w),0,0,0),lo='190e21',hi='f1a394',contrast=1.089,expo=1.044,sat=1.16)
  glyph(g,'hairline',.024,.051,1.843+.686*v,-.37+.567*v,'f7dbbb',.81,h=.728)
  glyph(g,'dust',.085,0,1.741,-.371*v,W,.864)
  g.matte=None
  g.scatter(h,.012,.117,.48+1.853*out(v*1.2,3),-.253*v,.958,.77,0,112,64)
  return
 # The same lifted gaze in the sky-world, now in the supplied 3648x2112 animation.
 v=slip(1453,1525,t)
 h=t-1453.;lead=1.-out(v*1.798,5.)
 a=.157*lead-.122*v+.273*v**5
 z=2.091+1.419*lead-.163*v+.132*sm(1488,1497,t)+.11*v**3+1.593*v**8
 x=.085*lead-.058*v+.021*v**3;y=-.035*lead+.017*v
 g.sky(2)
 # Pan and zoom in camera space. Use one frame of the animation per film frame.
 key=('Motion/Echo',122+j-1453)
 g.card(key,x,y,z,angle=a,ref=(.496,.363+.126*(1.-lead)),sat=1.193,contrast=1.144,expo=.975)
 g.scatter(h,.019,.0,.14+1.867*out(v*.923),-.623*v,.845,.831,1,85,137)
 if j>=1489:
  # A real line-drawn transition supplied with the plates.
  b=slip(1489,1525,t)
  k=('Motion/Edge',int(min(69,(j-1489)*1.83+4)))
  g.card(k,x,y,1.82+.629*b,angle=a,op='add',tint='8aefd5',expo=1.48,alpha=.69)
  glyph(g,'dust',x,y,1.876+.42*b,.347+.172*b,'e2fffa',.72)
  if j>1510:
   s=slip(1510,1525,t)
   glyph(g,'stamp',x,y,.006+1.395*s**5,-.88*s,'0c162a',.976)
   glyph(g,'botanic',x,y,.006+1.395*s**5,-.88*s,'fae2c6',.995)
   flashStar(g,x,y,.008+.221*s**6,W,1.,-.81*s)
def printbox(g,key,loc,size,angle,tilt,pivot,cropW,colors,seed,mix=.86):
 # Perspective cuts are made before projection. Border, paper and emulsion
 # have one common projective transform, so the borders do not slip on a turn.
 x,y=loc;w,h=size;A,B,E=colors
 def bg(dw,dh,col):
  g.solid(col,x=x,y=y,w=w+dw,h=h+dh,angle=angle,tilt=tilt)
 bg(.058*w,.058*w,A)
 bg(.046*w,.046*w,E)
 bg(.041*w,.041*w,B)
 bg(.017*w,.017*w,A)
 tex=g.get(key)
 rw=cropW;rh=rw*h/w*tex.width/tex.height
 if rh>1:rh=1.;rw=rh*w/h*tex.height/tex.width
 sx=max(0.,min(1.-rw,pivot[0]-rw*.5))
 sy=max(0.,min(1.-rh,pivot[1]-rh*.5))
 g.card(key,x,y,w,h,angle=angle,tilt=tilt,fx=3,aux=(mix,0,0,0),lo=A,hi=B,crop=(sx,sy,rw,rh),pat=(.437,.335,218.,.74))
def atlas(g,t):
 j=g.current;h=t-1525.;u=sat(h/72.)
 g.sky(5)
 roll=.846-.731*out(u*1.31,6.)-.173*u-.55*u**6
 z=curve(h,(0,-.12,.07),(15,.376,.0133),(35,.633,.022),(44,.871,.013),(59,1.013,.008),(72,1.54,.091))
 scroll=1.06-z
 e=(.23*cos(u*pi),.105*sin(u*pi))
 g.card('field',e[0],e[1],3.61,angle=roll-.14*u,fx=1,lo='041021',hi='344966')
 glyph(g,'fan',0,0,2.191+u,-.94*u,'b5a9b9',.37)
 glyph(g,'glass',0,0,1.73-.28*u,roll+.25*u,'f3dad9',.49)
 # A ring of lacquered paper plates. The camera dives from a wide pinwheel
 # to the large central print. Petals are one plane further forward.
 backgrounds=[('stand',OPEN,.27),('branch',(.505,.52),.68),('fly',SEAT,.319),('house',(.44,.37),.46),('Jacket',(.25,.248),.50),('fly',(.264,.124),.126)]
 for row in [1,0]:
  for i in range(6):
   d=1.98+.33*row+.24*sin(2.1*i+.97*row)-z
   d=max(.181,d);m=.96/d
   a=i*TAU/6+roll*(1.17+.12*row)+row*.52+u*.849+.312
   r=(.869+.459*row)*m
   x=r*cos(a)-e[0]*m;y=r*sin(a)-e[1]*m
   if abs(x)>.98+.74*m or abs(y)>.61+.74*m:continue
   key,p,c=backgrounds[(i+row*3)%6]
   a1=a-1.369-1.24*row
   col=[(D,'e67877','ec9e91'),('123240','93e0da',W),('301331','ffdbb8','b74a5a')][(i+row)%3]
   printbox(g,key,(x,y),(.565*m,.843*m),a1,(.31/m*sin(i+1),-.146/m),p,c,col,i)
  if row==1:
   leaf(g,-.73,.23,1.15,.61+roll*.5,ex=.812)
   leaf(g,.793,.13,1.23,-.94+roll,ex=.942)
 # vertical full size print; the seam opens at the kick to show the living figure
 X=-.137+.124*u+.34*exp(-h*.129)
 Y=-.044+.083*sm(0,.54,u)
 Wc=.417+.133*out(u*1.66)+.124*u+.092*sm(.35,.51,u)+1.77*u**9
 a=roll+.09-.38*sm(.31,.6,u)+.11*u
 tilt=(-.29+.373*u,.21-.341*u)
 hand=sm(1564.,1596.,t)**1.6
 X-=.042*hand
 Y+=.024*hand
 printbox(g,'stand',(X,Y),(Wc,Wc*1.36),a,tilt,(.37+.121*hand,.25+.159*hand),.481,('103040','ffe6d4','ff6e66'),0,.997-.69*sm(.43,.54,u))
 glyph(g,'hairline',X,Y,1.29*Wc,a-.24*u,C,.813,h=.58*Wc)
 glyph(g,'dust',X,Y,1.86,a,W,.52)
 g.scatter(h*.83,X,Y,.21+1.43*u,-.067+u*.796,.751,.972,0,133,156)
 for sn in [-1,1]:
  v=sm(.0,.43,u)
  leaf(g,sn*(.735+.74*v-.73*u**5),sn*(.166+.431*v),1.3+.89*u,pi*(sn<0)-.58+roll,ex=.715)

def release(g,t):
 h=t-1597.;j=g.current;u=sat(h/72)
 # On the release, the falling flower is the only coloured point.
 if j<1633:
  v=sat(h/36.)
  a=-.74+.463*out(v*1.49,5)+.28*v
  x=-.04-.092*v
  y=-.052+.328*out(v*1.2,3.)+.571*v**5
  z=5.64-.82*out(v*1.54,5.)+.731*v**3
  g.sky(6)
  g.card('field',.361*v,0,2.763,angle=a,fx=1,lo='8a1129',hi='e93245',pat=(.41,.28,231,.82))
  txt(g,'sayaJP',-.103+.248*v,-.054,1.734+.103*v,.017-.149*v,'540f31',.68)
  glyph(g,'glass',-.132,.071,1.431-.28*v,-.755+.926*v,'ffa786',.74)
  g.card('stand',x+.048,y-.013,z,angle=a,ref=(.497,.419),fx=2,hi='961238')
  g.card('stand',x,y,z,angle=a,ref=(.497,.419),fx=1,lo='130e26',hi='ffc2aa',pat=(.428,.329,163.,.72))
  # a line of force connecting the fingers and corolla
  cx=.066-.071*v;cy=-.09-.099*sin(pi*v)
  k=.091+.168*out(v*1.2)+.563*v**6
  glyph(g,'intaglio',cx,cy,k*1.4,.54+1.414*v,'ff977d',.97)
  glyph(g,'stamp',cx,cy,k,.451-.77*v,'0a2032',1.)
  glyph(g,'botanic',cx,cy,k,.451-.77*v,'83ffe1',1.)
  glyph(g,'hairline',cx,cy,k*1.89,.291-.7*v,W,.99,h=k*1.04)
  flashStar(g,cx,cy,k*.36,C,.93,-.36*v)
  g.scatter(h,cx,cy,.49+1.63*out(v,4.),.63*v,.896,.97,1,93,81)
  return
 # Reversal, through the white flower into its negative, then into the album artwork.
 v=sat((t-1633)/36.);hit=exp(-max(0,t-1633)*.172)
 k=.307+.254*v+.18*hit+1.81*v**8
 roll=-.35+.401*v-.513*v**3
 g.sky(5)
 g.card('field',.14*v,.02,2.373,angle=.27*v,fx=1,lo='130d20',hi='8b3a55',pat=(.426,.377,178.,.843))
 glyph(g,'glass',0,0,1.337+.72*v,roll+.93*v,'fac29f',.73)
 for sn in [-1,1]:
  x=sn*(.884-.419*out(v*1.47,4.)+.199*v**3)
  leaf(g,x,-.02*sn,1.29+.57*v,.174+(pi if sn<0 else 0)-.82*v,ex=.891)
 rosette(g,t,k*2.313,(0,0),roll+hit*.43,phase=2.1+1.28*v)
 glyph(g,'hairline',0,0,k*2.734,.22-.432*v,'f3dad3',.89,h=k*1.862)
 g.scatter(t-1633,.03,.037,.013+1.63*out(v,4.),.421*v,1.13,.91,0,169,75)
 if j>=1651:
  s=slip(1651,1669,t)
  r=.0001+.207*out(s,2)+.262*s**6
  # The eye-flower on the square original is the only subject of the iris.
  g.card('Jacket',0,0,2.14+.656*s,angle=.073*s,ref=JACKET,fx=8,aux=(0.,0.,-.3*v,r),contrast=1.041,sat=1.062)
  glyph(g,'hairline',0.,0.,2.33*r,.126-.675*s,'ffd4c8',.85,h=2.118*r)
def border(g,x,y,w,a):
 # A true-size unextended print on the same framing paper as in the album wheel.
 h=w*633./631.
 for d,c in [(.073,'081526'),(.061,'ecac98'),(.058,'050b1b'),(.041,'52c4bd'),(.039,'102235'),(.022,'eec0a9'),(.018,'111222')]:
  g.solid(c,x=x,y=y,w=w+d,h=h+d,angle=a)
 for sn in (-1,1):
  for k in (-1,1):
   dx,dy=shift(a,((w*.5+.027)*sn,(h*.5+.026)*k))
   flashStar(g,x+dx,y+dy,.044,'fff5da',.92,a)
def box_clip(g,t,x,y,z,a):
 j=g.current
 if 1719<=j<1753:
  if j<1741:
   v=slip(1719,1742,t)
   p=1.176-1.472*sm(0,.982,v)
   b=.229+.367*v
  else:
   v0=sat((t-1741)/12.)
   p=-.293-1.025*out(v0,2.)
   b=.596-.278*v0
  for sn in (-1,1):
   k=sn*p
   # No edge can be completed by extrapolating the illustration. Only crops of the original.
   cx=sn*(.927-.34*(1.-sm(.3,1.2,abs(k))))
   pvt=(.331 if sn<0 else .715,.304 if sn<0 else .466)
   vpanel(g,'Jacket',k*.73,.022,max(1.697,z*1.344),pvt,k,b,-.193,'15152c','dd858f' if sn<0 else '77d8cf',.79,angle=-.141)
def jacket(g,t):
 j=g.current;u=slip(1669,1813,t)
 h=t-1669.;de=exp(-max(h,0.)/8.15)
 v=slip(1669,1741,t)
 if j<1741:
  # The supplied 631 x 633 source is always sampled 1:1 in x/y.
  # The camera can pan and zoom, never paint outwards from the waist.
  x=-.014+1.049*de-.043*sm(.41,.922,v)
  y=-.115-.519*de+.018*v
  z=1.312+1.481*de-.078*v+.149*sm(1697,1709,t)-.107*sm(1714,1738,t)
  a=.07*de-.08*sin(3.*v)-.048*v
  g.sky(5)
  g.card('field',.013-.059*v,.0,2.277+.34*de,angle=.066-.193*v,tint='b7b0cf',expo=.79)
  glyph(g,'glass',x,y,1.87+de,-.093-.38*v,'c2c3ce',.41)
  for sn in [-1.,1.]:
   xx=x+sn*z*.472
   yy=y+sn*.043
   leaf(g,xx,yy,.943+.44*v,-.339+.32*v+(pi if sn>0 else 0),ex=.74)
  g.card('Jacket',x,y,z,angle=a,fx=12,aux=(1.,0.,0.,0.),contrast=1.046,sat=1.035,expo=.997)
  # The branches enter from the margins, never through the face.
  for sn in (-1.,1.):
   px,py=shift(a,(sn*z*.471,-.24*z if sn<0 else -.079*z))
   leaf(g,x+px,y+py,.72*z,-.69+a+(.06 if sn<0 else pi+.29),ex=.827)
  glyph(g,'dust',0,0,1.79+u,.35*u,'f9d9c0',.8)
  g.scatter(h,-.086,-.11,.27+1.916*out(v,4),-.32*v,.69,.88,0,139,104)
 else:
  # Pull through two running negatives. The complete print stays in view.
  v=sat((t-1741)/72.)
  fast=1.-out(v*1.71,4.)
  x=.0+.027*sin(pi*v)-.051*fast
  y=.009-.014*v-.041*fast
  z=.834+.478*fast+.037*v+.057*v**7
  a=-.132*fast+.034*sin(pi*v)-.027*v**5
  g.sky(5)
  g.card('field',-.025*v,.034,2.146+.22*v,angle=a-.158*v,tint='827790',expo=.773)
  glyph(g,'glass',0,0,1.916+.33*fast,.414*v,'dfad9a',.76)
  glyph(g,'intaglio',0,0,1.446+.33*v,-.93*v,C,.85)
  for sn in [-1.,1.]:
   xx=sn*(.683-.099*v)
   leaf(g,xx,-.067*sn,1.365+.199*v,-.26+.164*v+(pi if sn<0 else 0),ex=.822)
  e=arr([.261*sin(3.3*v),.23*cos(4.7*v),-5.3])
  g.obj('sepals',trs((0,0,.2),1.684,rz(.773+.522*v)@rx(-.226+.421*v)))
  g.obj('axis',trs((0,0,.031),1.762,rz(-.63-.94*v)@ry(.191*sin(4*v))))
  g.draw(0,e,(0,0,0),.11,.746+.336*fast,sun=(.2,.21,.1),focus=5.4,stop=.012)
  glyph(g,'hairline',0.,0.,2.01+.11*v,.125-.304*v,C,.82,h=.597)
  g.card('pixel',x,y-.031,z*1.862,z*1.801,fx=11,hi='00061a',alpha=.73)
  border(g,x,y,z,a)
  g.card('Jacket',x,y,z,angle=a,fx=13,contrast=1.026,sat=1.041,expo=.984)
  for sn in (-1,1):
   A=sn*(.789+.135*fast+.017*v)
   Y=sn*(-.182+.101*v)
   leaf(g,A,Y,.853+.109*v,.276-.291*v+(pi if sn>0 else 0),ex=.914)
  glyph(g,'dust',0,.037,1.63,.052+.245*v,'ffe3cb',.712)
  g.scatter(t-1741,-.096,-.08,.311+2.131*out(v,3.),-.297*v,.766,.964,0,149,733)
 box_clip(g,t,x,y,z,a)
def finish(g,t):
 if g.current<1597:atlas(g,t)
 elif g.current<1669:release(g,t)
 else:jacket(g,t)
