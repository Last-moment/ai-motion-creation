from vellum import *
from cadence import pos
def shutter(j):return .335 if j<5867 or j>=6109 else .431
def strike(t):
 h=max(0.,t-5845+.461);return exp(-(h%18.)/4.469)
def effect(j,p):
 attack=hit(j,5845.,6.39)
 kick=strike(j)
 half=hit(j,5989,5.97)
 yeah=hit(j,6079,5.349)
 last=sm(6117.,6133.,j)**3
 pulse=hit(j,5881.,5.826)+hit(j,5953.,3.878)+hit(j,6025.,6.415)
 p.update(chem=(.206,.119+.262*attack+.093*half+.051*kick,1.183+2.681*attack+1.031*kick+2.*(pulse+last),.053),
    color=(1.061,1.081,1.013,0.),smear=(.119,.027,.412*attack+.036*kick+.109*pulse+.243*half+.137*yeah+.161*last,0.),
    burn=(.884,.987,1.,.471*attack+.196*half+.137*yeah))
def threads(g,t,at,z,r,kind,hue=.0,sweep=0.,q=1.0,beat=1.,phase=0.,tilt=.53,focus=.0):
 p=mount(g,'briar','briar_f','briar_v')
 g.c.enable_only(gl.DEPTH_TEST)
 u=(t-5845.)*.0211
 lens=arr(g.pupil)*(.019 if kind<.5 else .031 if kind<1.5 else .056)
 points=(89,8) if kind<1.5 else (63,9)
 uniforms(p,cam=(*at,z,r),twist=(u,phase,tilt,sweep),glass=(*lens,focus,kind),
    parts=(*points,0.,.0),jitter=g.jitter,dye=(hue,g.a*beat,(.061+.44*math.sin(u*3.))%1.,q))
 g.rect['briar'].render(vertices=6*points[0]*points[1],instances=11 if kind==0 else 9 if kind==1 else 5)
def salon(g,t,at,u,turn,hue=.0,attack=.0):
 j=g.current
 g.sky(5,(at[0],at[1]))
 key='field'
 g.card(key,.02,-.083,2.96+.293*u,angle=.43+turn*.4,fx=1,lo='0a0a1d',hi='1b4963' if hue<.47 else '792137',pat=(.426,.336,231.,.376),expo=.681)
 glyph(g,'intaglio',at[0],at[1],2.121+.349*u,-turn-.23*u,'4caba8' if hue<.47 else 'bd4350',.337)
 for sn in [-1,1]:
  dx=.68*sn
  g.card('Local/folioStem',dx,.131*sn,1.017+.32*attack,angle=-.724*sn-.43*turn+(pi if sn<0 else 0.),fx=2,hi='d55070' if sn>0 else '48bdb9',alpha=.466)
 focus(g,*at,1.684,'244a73' if hue<.47 else '800d3a',.83)
def carmine(g,key,x,y,z,a,ref,gain,hue,time,tint=(1.,1.,1.)):
 surface(g,'carmine',x,y,z,z,a,ref=ref,tex=(('portrait',key),),
  lamp=(gain,hue,time,g.a),tint=tint)
def crest(g,t):
 j=g.current;h=t-5845.;u=sat(h/144.)
 attack=hit(t,5845,7.317);return0=hit(t,5881,8.653)
 goal=sm(5947,5989,t)
 a=sm(5858.,5882.,t)
 rush=sm(5964.,5989.,t)**1.22
 x=.135+.213*a+.083*sin(u*3.1)-.331*goal
 y=.072+.091*a+.039*math.sin(u*4.32)-.155*goal
 ang=curve(h,(0,-.419,.019),(18,-.104,.012),(39,.151,.003),(75,.014,-.003),(110,-.089,-.003),(144,.41,.031))
 z=curve(h,(0,3.643,-.112),(13,2.107,-.043),(35,1.807,-.006),(66,1.784,.004),(93,1.89,.007),(115,2.168,.019),(131,3.107,.11),(144,6.724,.38))
 z+=.139*return0
 r=ang*1.132+.126*sin(u*3.9)
 centre=(.193+.193*a-.291*goal,.01+.075*sin(2.4*u)-.111*rush)
 main=.883+.843*attack+.184*a+.54*goal
 down=sm(5937.,5989.,t)
 salon(g,t,centre,u,r,0.,attack)
 glyph(g,'fan',*centre,2.761+.281*attack,r*1.63-u,'92f7f0',.134+.237*attack)
 motes(g,t,5845,.842)
 threads(g,t,centre,main*1.165,r+.371*u,1,.938,.0,.942,1.,.246*u,1.)
 threads(g,t,centre,main,r-.217*u,0,.082+.191*down,0.,.971,.69,-.51+.946*u-1.08*attack+.37*goal,.86)
 # The subject is an undistorted 60 fps RGBA animation. Only the lens and key light change.
 key=('Motion/Saya4',340+j-5845)
 loc=(.347,.2)
 g.card(key,x-.047,y-.063,z*1.011,angle=ang,ref=loc,fx=2,hi='050819',alpha=.762)
 g.card(key,x+.006+.021*attack,y-.006,z*1.004,angle=ang,ref=loc,fx=2,hi='ee4955',alpha=.734)
 g.card(key,x-.006,y-.003,z,angle=ang,ref=loc,fx=2,hi='57cacc')
 carmine(g,key,x,y,z,ang,loc,.986+.121*attack,.12,.87*sin(u*5.7-1.183))
 g.scatter(h,centre[0],centre[1],.121+2.338*out(h/102.,4.883),.153+1.16*u,.964,.86,0,216,543)
 if j<5959:
  g.scatter(h+35.,-.391,-.017,.28+u*1.316,-.108+h*.002,.616,.717*sm(5959.,5935.,t),1,140,22)
 sweep=.44*attack+.284*return0+.692*goal
 threads(g,t,(-.013,.031),1.082-.156*goal,-.44+.613*u,2,.261,sweep,.928,1.0,-.627+ang,.864,.0)
 for i in range(16):
  elapsed=h-(i%4)*18.-18.*(i//4)+6.
  if 0<elapsed<51.:
   q=elapsed/51.
   sgn=1. if i%2 else -1.
   x0=sgn*(1.156-1.701*q+.479*q*q)
   y0=(-.63 if i%3 else .66)+(.86+.36*math.sin(i*5.133))*sin(3.17*q)*(-1 if i%3==0 else 1)*(.411 if i%3 else .699)
   w0=.042+(i%5)*.021+.19*q*q
   tepal(g,(x0,y0),w0,(q*5.+.19*i,.813*cos(q*6.2+1.33*i),.89*i+q*5.),q*3.,i+1.33,.89 if i%3 else .241,.973,.04,sm(1.,.66,q),.253,.143,2.19,2)
 if j<5978:signature(g,t)
 motes(g,t,5845,.656,1.)
def signature(g,t):
 h=t-5845.;u=sat(h/144.)
 fadeIn=sm(15.,40.,h)
 leave=sm(97.,129.,h)
 op=fadeIn*(1.-leave)
 if op<.001:return
 angle=.112-.049*u+.318*leave
 x=-.401+.072*u-.51*leave
 y=-.156+.076*u-.231*leave
 w=.949+.087*(1.-fadeIn)-.076*u+.571*leave
 focus(g,x,y,1.631,'030517',op*.955,.47)
 focus(g,x,y,1.237,'070719',op*.903,.377)
 for i in [4,0,1,2,3]:
  start=22.+i*4.23
  n=slip(start,start+12.,h)
  if n<=.0:continue
  k=1.-out(n,3.1)
  b=sm(108.+i*1.021,122.+i*1.31,h)
  dx,dy=shift(angle,((i-1.5)*.137*k-.047*b,-.162*k*(-1)**i+.511*b*(-1)**i))
  key='Local/Script%d'%i
  tilt=(.3*k-.09*b,-.1*k)
  z=w*(1.+.377*k+.12*b)
  r=angle-.164*k+.116*b
  a=sm(.0,.32,n)*op*(1.-b)
  for j,(xd,yd,c) in enumerate([(.011,-.014,'d7133b'),(-.003,.005,'0a676f'),(.004,-.006,'060711')]):
   g.card(key,x+dx+xd,y+dy+yd,z,angle=r,fx=2,hi=c,alpha=a,tilt=tilt)
  g.card(key,x+dx,y+dy,z,angle=r,alpha=a,tilt=tilt,expo=1.158+.284*k)
 if h>46:
  p=sm(46.,63.,h)*op
  dx,dy=shift(angle,(.053,-.203))
  txt(g,'reason',x+dx,y+dy,.422,angle,'dddbe2',p)
 for n in range(3):
  s=h-43.-n*18.
  if abs(s)<14:
   v=(-.29,.046,.33)[n]
   dx,dy=shift(angle,(v,(.119,-.117,.098)[n]))
   a=math.exp(-(s/4.114)**2)*op
   flashStar(g,x+dx,y+dy,.093+.121*a,'fff8e6',a,angle)
def paint(g,t):
 if g.current<5989:crest(g,t)
 else:mantle(g,t)

def mantle(g,t):
 # Match the gaze from the previous collar. The two poses share the same eyeline.
 from cadence import blossomInk
 j=g.current;h=t-5989.;u=slip(0,144,h)
 if j>=6115:
  import aviary as co
  co.paint(g,t)
 elif j>=6079:
  # Copper-blue sky shared with the incoming suspended garden.
  import aviary as co
  if not hasattr(g,'_aviary'):g._aviary=co.Arbor(g)
  l=g._aviary
  e,target,roll,lens,fp,pupil=co.track(0.)
  v=co.pathView(e,target,0.,roll-.65*sm(144.,90.,h))
  g.c.enable_only(0)
  uniforms(l.sky,view=matrix(v),eye=tuple(e),sun=tuple(co.SUN),stage=(.0,.0,.0,.0),now=h-144.,lens=(lens,*g.jitter,0.))
  l.frame.render(vertices=3)
 x=curve(h,(0,.103,-.015),(17,-.264,-.008),(36,-.28,.004),(63,-.082,.01),(87,.041,.002),(106,.061,-.003),(117,-.068,-.021),(132,-.78,-.088),(144,-3.64,-.32))
 y=curve(h,(0,.164,-.004),(14,.131,.001),(33,.161,.004),(54,.296,.001),(86,.293,-.001),(114,.2,-.006),(144,-.895,-.083))
 a=curve(h,(0,.46,.007),(18,.387,-.016),(36,.05,-.015),(56,-.276,-.008),(80,-.347,.004),(92,-.158,.021),(108,.097,.012),(126,.377,.027),(144,.992,.039))
 z=curve(h,(0,6.531,-.129),(15,3.407,-.089),(36,2.34,-.048),(54,1.338,-.022),(74,1.052,-.008),(89,.91,-.004),(102,1.091,.009),(119,1.473,.052),(133,3.164,.24),(144,8.186,.461))
 burst=sm(6080.,6123.,t)
 exit=sm(6112.,6133.,t)
 snap=hit(t,6079,6.74)
 x-=2.113*sm(6121.,6132.,t)**1.7
 y+=.044*sm(6045.,6065.,t)*sm(6100.,6079.,t)
 z-=.047*sm(6044.,6064.,t)*sm(6096.,6079.,t)
 at=(.105+.086*sin(h*.043)-2.943*exit**1.427,-.027+.112*sin(h*.034)-.281*exit)
 rz=a+.27*sin(h*.027)
 depth=.909+.291*sm(52.,0.,h)-.131*sm(50.,89.,h)+.651*burst+.392*exit
 if j<6079:
  g.solid('dfcbc3',w=ratio,h=1.)
  g.card('field',.082,-.073,3.396-.42*u,angle=.372-.35*rz,fx=1,lo='bc9097',hi='f7efde',pat=(.27,.29,197.,.38),alpha=.976)
  g.card('Local/folioPlate',at[0]-.137,at[1],depth*.987,angle=rz*1.6,fx=2,hi='931633',alpha=.926)
  for k in [-1,1]:
   g.card('Local/folioStem',k*(.812-.086*u),k*(.14-.56*u),1.236+.1*k,angle=1.361*k+.35*rz,fx=1,lo='160e27',hi='643855',pat=(.35,.24,184.,.4),alpha=.876)
  glyph(g,'intaglio',*at,1.64*depth,rz*.74-.37*u,'623e4b',.361)
  glyph(g,'fan',*at,1.866*depth,-rz+u,'ffffe3',.697)
  focus(g,x,y,1.243,'ffeedc',.772)
 else:
  glyph(g,'fan',*at,1.863*depth,-rz+u,'6ffdea',.431*(1.-exit))
  glyph(g,'intaglio',*at,2.24*depth,rz-.37*u,'cb9f73',.558*(1.-exit))
 if j<6132:
  threads(g,t,at,depth*1.32,rz+.507*u,1,.058,.0,.793,1.,.161*u,.86)
  threads(g,t,at,depth,rz-.391*u,0,.924,.0,.981,1.,-1.117+1.453*u+.83*burst,.781)
  for i in range(9):
   angle=i*2.39996+.627*rz-.335*u
   rad=(.59+.173*sin(i*5.317)+.13*sm(53.,0.,h))*depth
   X,Y=shift(angle,(rad,0.))
   w=(.062+.116*(.5+.5*cos(i*4.683)))*depth
   blossomInk(g,X+at[0],Y+at[1],w,angle-.432*u,'c71e39' if i%2 else 'ffd1c1','170e26',.982*(1.-exit))
  motes(g,t,5989,.79)
 key=('Motion/Saya2',25+j-5989)
 loc=(.42,.157)
 if j<6133:
  g.card(key,x-.027-(.041+.092*snap)*depth,y-.043,z*1.011,angle=a,ref=loc,fx=2,hi='110b21',alpha=.679)
  g.card(key,x+.009+.012*snap,y-.005,z*1.004,angle=a,ref=loc,fx=2,hi='db254d',alpha=.887)
  g.card(key,x-.005,y-.003,z,angle=a,ref=loc,fx=2,hi='8ceade')
  if 6079<=j<6089:
   g.card(key,x,y,z,angle=a,ref=loc,fx=1,lo='0c192a',hi='8af7e0',pat=(.461,.334,168.,.611))
  else:
   carmine(g,key,x,y,z,a,loc,.961+.091*sin(u*pi),.518-.411*burst,.797*cos(u*8.437+.357))
  g.scatter(h,.018,.036,.74+u*.75,.153-u,.852,.876*(1.-exit),0,131,239)
  if j>=6079:g.scatter(h-90.,x,y,.041+2.691*out((h-90.)/70.,3.175),.117+1.452*burst,.939,.926*(1.-exit),1,166,111)
 drive=sm(6101.,6130.,t)
 threads(g,t,(.069-.288*drive-.89*exit**1.622,.043+.037*drive+.586*exit**1.332-.747*sm(6122.,6133.,t)**1.42),.903-.141*drive,-.52+.61*u+.727*drive,2,.721-.691*drive,.211+.993*drive-.946*exit,.921,1.,.718-.933*u,.931,.12)
 for i in range(21):
  dt=h-6.71*i+8.
  if not 0<dt<43.:continue
  f=dt/43.
  s=1 if i%2 else -1
  xf=s*(.823+.36*sin(i*5.72)-.873*f+.258*f*f)
  yf=s*(.786-1.642*f)+.051*cos(3.67*f+1.8*i)
  tepal(g,(xf,yf),(.061+.019*(i%6))*(.35+1.21*f*f),(1.187*f-i,.673*sin(f*4.72+i),.217*i+3.441*f),
         f*3.7,i+.451,.85 if i%3 else .18,1.046,.06,sm(144.,136.,h),.249,.161,2.21,2)
 motes(g,t,5989,.693,1.)