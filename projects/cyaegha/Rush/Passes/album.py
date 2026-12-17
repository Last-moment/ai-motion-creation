"""Cyaegha / 04 B, paper animation starting at the cut to F7429.
Screen axes and reference points follow the original Rush paint camera.
"""
import afterprint as ap
from afterprint import *
GILT=('a33141','ff935a','ffefb1')
CURRANT=('270b2c','aa1140','ff6a63')
PETROL=('090c24','173758','3cb7bf')
JET=('080e25','183953','124569')
PALE=('cef7e3','fff1dc','fffff3')
LYCHEE=('321431','f84f61','ffdfaf')
PATINA=('180e35','227a87','80ffe5')
ENV=('1e0f34','ff6f87','b4e8ef')
HEAT=('3d0e2f','fa3248','ffce9c')
PEN=('090d21','114964','aeffe9')
PROOF=('100e24','273151','ddf9db')
FLAX=('2c1631','da3248','fff3c9')
def shutter(j):
 if 7861<=j<8050:return ap.shutter(j)
 return .313 if j<8149 else .426
def strike(t):
 if 7860.5<=t<8049.5:return ap.strike(t)
 if t>=8148.5:return exp(-max(.0,t-8149.)/5.44)
 h=(t-7428.55)%18.
 return max(decay(h,4.68),decay(h-9.,2.95)*.308)
def effect(j,p):
 if 7861<=j<8050:return ap.effect(j,p)
 if j>=8050:return end_effect(j,p)
 h=j-7429
 kick=strike(j-.32)
 d=hit(h,72,3.43)+hit(h,108,2.63)+hit(h,144,3.28)+hit(h,216,3.41)+hit(h,288,3.37)+hit(h,360,3.67)
 drive=.617*hit(h,54,2.62)+.68*hit(h,126,3.47)+.68*hit(h,180,3.11)+.6*hit(h,252,3.18)+.71*hit(h,324,3.51)+.875*hit(h,396,3.28)
 focus=(.24,.126) if h<36 else (-.22,.012) if h<108 else (.076,.094) if h<144 else (-.23,.171) if h<216 else (.16,.02) if h<288 else (0.,0.)
 k=1.-sm(409.,432.,h)
 p.update(chem=(.032+.097*k,.066+.052*k+.044*k*kick,1.041+1.19*d+.559*drive,.026+.016*k),
   color=(1.037,1.062,1.012,0.),
   smear=(*focus,k*(.027*kick+.103*d+.058*drive),0.),
   burn=(1.,.974,.912,k*(.081*d+.039*drive)+.119*(1.-k)))
def streak(g,path,hues,phase,id,w=.008,s=.072,k=1.,span=(0.,1.),count=14,bl=.011):
 shuttle(g,path,hues,w,s,count,phase,id,k,.99,.58,.729,bl,.682,head=span[1],tail=span[0])
def stamp(g,key,x,y,w,a,clr,alpha=.85,cut=(-1,-1,1,1),h=None):
 g.card(key,x,y,w,h,angle=a,alpha=alpha,hi=clr,fx=2,cut=cut)
def spark(g,pt,w,col=W,a=.0,alpha=1.):
 x,y=pt
 stamp(g,'Press/star',x,y,w,a,col,alpha)
def around(g,x,y,f,h,fade=1.):
 stamp(g,'Press/hairline',x,y,f+.041,h*.024,'ffdd9e',fade*.79)
 stamp(g,'Press/botanic',x,y,f*1.167,-h*.013,'ffe5c4',fade*.597)
def paint(g,t):
 j=g.current
 if j<7501:terrace(g,t-7429.)
 elif j<7573:knot(g,t-7501.)
 elif j<7717:diptych(g,t-7573.)
 elif j<7861:flight(g,t-7717.)
 elif j<8050:ap.paint(g,t)
 elif j<8149:bud(g,t-8050.)
 else:proof(g,t-8149.)


def terrace(g,h):
 # Hold the exact eyelid from terrace. The sunset now prints as two moving layers.
 u=sat(h/72.);oil=sm(.0,14.,h);reveal=sm(12.,37.,h)
 wind=sm(27.,51.,h);c=sm(45.,62.,h);p=sm(55.,73.,h)
 key=shot(g,4,308+g.current-7429)
 z=curve(h,(0.,3.106,.076),(12.,3.893,.03),(18.,3.884,-.047),
           (28.,3.164,-.077),(39.,2.376,-.049),(46.,2.209,.014),(56.,2.988,.174),
           (63.,4.216,.234),(72.,7.143,.61))
 ref=mx((.352,.171),(.49,.429),wind*.65+c*.35)
 x=curve(h,(0.,.252,-.009),(14.,.133,-.017),(34.,-.233,-.009),
           (42.,-.231,.011),(51.,-.08,.003),(65.,-.208,-.016),(72.,-.198,.035))
 y=curve(h,(0.,.139,-.003),(11.,.089,-.002),(23.,.109,.007),
           (36.,.201,.003),(47.,.147,-.011),(59.,-.036,-.012),(72.,-.073,.012))
 r=-.173-.091*oil+.122*reveal+.283*wind+.13*c-.237*p
 pose=(x,y,z,r,ref)
 a=-.292+.167*oil+.285*reveal+.143*wind+.024*p
 b=-.049+.098*oil+.041*reveal+.16*wind+.272*c
 diam=.259+.059*oil-.101*reveal+.042*wind+.182*p
 screen(g,'woodsun',arc=(a,b,diam,h*.052),slide=(.11*reveal+.16*wind-.061*c,-.34+.115*reveal+.21*wind+.22*c,u*.9,.483*p))
 around(g,a,b,2.*diam,h,sm(1.,12.,h)*.862)
 # Trailing blue volume belongs to the cape, its loose fibres to the evening wind.
 path=(1.674,-.663+.721*wind, .5+.131*wind,-.26+.564*reveal+.193*oil,
       -.45+.166*wind,-1.03+.839*wind, -1.38,.37-.478*reveal+.76*p)
 brush(g,path,.223+.097*oil,.011,INKBRUSH,-1.265+u*5.01,19.,reach=out(h/27.,2.31),depth=.003)
 top=(1.423,.84-.546*oil-.365*wind,.71,.077+.43*reveal-.61*c,-.631,.839-.831*oil,-1.561,-.051+.967*reveal-.82*p)
 brush(g,top,.093+.18*reveal,.0046,CURRANT,.116+u*6.017,57.,reach=out((h-11.)/22.,2.91),depth=.002)
 g.scatter(h+23.,.22-.69*reveal,-.03+.17*wind,1.317+.351*wind,u*1.637,.817,.773,3,188,338)
 motes(g,h+7429.,7271.,.72)
 portrait(g,key,pose,('150d27','ff8d68','cdf7ea'),life=.868-.127*oil+.176*reveal-.466*c+.228*p,ex=.976,
    white=.767,highlights=(-.331-.651*wind,-.521+1.224*oil-1.468*wind+1.328*p,.89,.036*h),
    edge=(-.012-.018*oil+.047*wind-.074*p,.006-.017*wind,.0026+.0017*reveal,.535),
    poster=(.23*oil+.44*c,.68,.637,.018))
 # Her pink cord lifts off the glove at the instant it passes the horizon.
 tx,ty=track(pose,(.503,.443))
 hh=sm(37.,61.,h)
 if h>28.:
  thin=(tx,ty,tx+.13,ty+.305+.166*hh, .617-.174*hh,-.818+.51*hh,1.451,.883-.583*p)
  streak(g,thin,REDRAW,.19+u*8.1,33.,.003+.013*hh,.062*hh,sm(28.,40.,h),bl=.003)
  streak(g,(tx,ty,tx-.134,ty+.383*hh,-.766,-.55+.37*p,-1.34,.061+.417*hh),GILT,
    -.84+u*5.716,35.,.003+.01*hh,.042+.052*hh,sm(34.,48.,h),bl=.003)
  spark(g,(tx,ty),.017+.105*hit(h,59.,7.6),'fff6d2',.14*h,.86)
 low=(-1.327,.345-.919*oil+.112*wind+.523*p,-.651,-.37-.331*reveal+.513*p,
      .456,-.555+.28*reveal-.468*wind,1.512,.339-.779*wind+.842*p)
 brush(g,low,.153-.087*reveal+.143*wind,.006,('180e2e','c01044','ff9054'),-.745+u*7.011,132.,reach=sm(1.,15.,h),depth=.024)
 gold=(-1.491,.398-.54*oil+.571*wind,-.524,-.713+.758*wind,.315,-.25-.228*reveal-.546*p,1.26,.701-.973*wind)
 streak(g,gold,GILT,.573+u*5.431,6.,.005+.004*wind,.043+.052*p,.841,(.0,sm(1.,18.,h)),12,.005)
 g.scatter(h+22.,-.091,.0,1.123+.314*wind,1.234-u*.937,1.867,.568,3,37,283)
 if h>58.:
  path=(1.486,.221-.743*p,.761,.901-.592*p,-.511,.659-.416*p,-1.517,.347+.617*p)
  brush(g,path,.18+.119*p,.006,INKBRUSH,.361+4.041*p,59.,reach=sm(58.,70.,h),depth=.019)

def knot(g,h):
 # Graphic cut on the hand. Carry the chain line through her fingers and into the iris.
 u=sat(h/72.);q=out(h/23.,3.41);m=sm(8.,29.,h);n=sm(21.,36.,h)
 b=sm(33.,49.,h);e=sm(49.,68.,h);f=sm(59.,72.,h)
 key=shot(g,3,89+g.current-7501)
 z=curve(h,(.0,6.812,-.236),(12.,4.988,-.146),(27.,3.726,-.099),
         (37.,2.934,-.011),(43.,3.174,.075),(53.,4.619,.231),(61.,6.243,.211),(68.,8.783,.719),(72.,13.583,1.945))
 x=-.184+.216*q+.127*m+.09*n-.184*b-.239*e
 y=-.068+.079*q-.062*m+.174*n-.018*b-.088*e
 a=.065+.297*q-.421*m-.17*n+.11*b+.233*e
 ref=mx((.823,.602),(.721,.271),m*.428+.572*n)
 pose=(x,y,z,a,ref)
 wash(g,('0d1024','a3103c','ee5d61'),u,u*2,.32,.021,.674,.84)
 # Blue film runs to warm stock; the glint in the drawing is selectively printed turquoise.
 inks=mx(vcol('0b6d81'),vcol('ed1b49'),sm(5.,33.,h))
 portrait(g,key,pose,(IN,inks,'ffdaa4'),ex=1.083,life=.065+.208*m+.02*e,white=.904,
    highlights=(-.478,.643-1.643*q+1.511*b-.814*e,.0,u*4.2),edge=(0.,0.,0.,0.),
    poster=(1.,1.,.569+.041*e,.021))
 if h<34.:
  tx,ty=track(pose,(.827,.574))
  leading=(tx,ty,tx+.261,ty+.55-.23*q,.561,.16-.509*q,1.416,.519-.314*m)
  streak(g,leading,REDRAW,1.85+u*6.1,33.,.011+.016*m,.084+.091*m,.977*(1.-n))
  follow=(tx,ty,tx-.251,ty+.368,-.546,.21-.671*q,-1.245,.42-.15*q)
  streak(g,follow,GILT,.57+u*3.287,35.,.0065,.074+.087*m,.983*(1.-n))
  spark(g,(tx,ty),.136-.092*q,'fff5d8',h*.039)
 if h>12.:
  ix,iy=track(pose,(.721,.27))
  ribbon=(-1.283,.51-.651*m,-.464,.532-.621*n,ix-.381,iy+.319-.192*b,ix,iy)
  streak(g,ribbon,JADEBRUSH,-.911+u*4.,8.,.003+.012*e,.104-.071*b,1.-f,(0.,sm(12.,34.,h)),15,.002)
  spark(g,(ix,iy),.062+.143*hit(h,49.,6.)+.101*e,MINT,-.192-.384*u,sm(27.,43.,h)*.844)
 path=(-1.383,.358+.61*q-.482*m+.228*b,-.553,-.091+.632*q+.086*m+.201*n,.354,.82+.063*q-.303*n+.139*e,1.531,-.32+.21*b+.78*e)
 brush(g,path,.147+.087*n+.033*e,.009,PETROL,-.177+6.481*u,154.,depth=.019)
 path=(1.361,-.34+.21*n+.47*e,.621,-.611+.417*q-.20*m-.248*e,-.621,.393-1.176*q+.202*e,-1.35,-.68+.733*m-.284*e)
 brush(g,path,.172-.089*q+.04*b+.171*f,.009,CURRANT,-1.733+7.164*u,151.,depth=.022)
 line=(1.462,-.317+.62*n-.748*e,.611,-.891+.52*q,-.834,.159-.76*m+.154*e,-1.43,-.897+.611*n+.296*e)
 streak(g,line,GILT,1.23+u*5.424,33.,.009,.197-.15*n+.11*e,.933,count=16)
 motes(g,h+7501.,7419,.81-.274*q)
 g.scatter(h+9.,-.366+.621*m,.141-.247*m,.787+1.139*q,.147+u*2.239,.689+.373*f,.67,2,133,713)

def splice(g,key,pose,arc,sign,hues,life,high,expo=1.,trim=(.0,-2.,2.,.001),poster=(.783,.0,.57,.02),bleed=(.013,-.002,.003,.49)):
 x,y,z,a,ref=pose
 surface(g,'printcut',x,y,z,z,a,ref=ref,tex=(('photo',key),),surfaceE=(expo,life,.842,1.),
    ribbon=high,shadow=vcol(hues[0]),warm=vcol(hues[1]),cool=vcol(hues[2]),crop=trim,spatial=bleed,poster=poster,seam=arc,side=sign)
def cloth(g,seam,centre,t,paper,inkA,active=1.):
 screen(g,'tissue',seam=seam,base=centre,time=(t,paper,active,0.),dark=vcol(inkA[0]),red=vcol(inkA[1]),light=vcol(inkA[2]))
def folio(g,x,y,size,a,colour,fill=.512,foil='ffc378',depth=.78):
 stamp(g,'Press/stamp',x,y,size,a,colour,fill)
 stamp(g,'Press/botanic',x,y,size*1.011,a,foil,depth)
def embroidery(g,h,light='ffccc1',fill='210f2e',power=1.):
 # Positional arc, each outline and its colour plate slip in opposite directions.
 for i,(x,y,z,angle) in enumerate(((-.976,.427,.691,.39),(-.466,-.714,1.133,.728),(.73,.552,.731,-.121),(.861,-.176,1.029,-.2),(-.829,-.232,.34,.113),(.192,.638,.637,.216),(.596,-.614,.438,.233))):
  px,py=shift(.124*sin(h*.037)+.14,(x,y))
  mag=1.+.17*cos(h*.056+i*.079)
  folio(g,px*mag-.18*sin(h*.043),py*mag+.065*cos(.11*h+i),z*mag,angle+.007*h,fill,power*(.491+.31*sin(i+2.)),light,power*.689)

def diptych(g,h):
 if g.current>=7645:return reverse(g,h-72.)
 # The same sheet is exposed twice. A printed diagonal gradually gives her back her colour.
 u=sat(h/72.)
 q=out(h/21.,3.12);l=sm(7.,18.,h);m=sm(14.,36.,h);r=sm(30.,54.,h);b=sm(44.,65.,h);p=sm(59.,72.,h)
 key=shot(g,1,25+g.current-7573)
 z=curve(h,(.0,12.353,-1.216),(8.,6.741,-.388),(18.,4.139,-.139),(33.,2.461,-.082),
           (41.,1.942,-.028),(46.,1.877,.007),(54.,2.276,.123),(65.,4.25,.317),(72.,8.057,.947))
 x=curve(h,(.0,-.017,-.011),(12.,-.244,-.019),(24.,-.296,.011),(38.,.061,.023),(53.,.233,-.007),
           (63.,-.041,-.026),(72.,-.159,-.001))
 y=.019+.057*q+.098*m+.053*r-.07*b-.117*p
 a=-.271+.131*q+.368*m+.132*r-.286*b-.469*p
 ref=mx(E1,(.475,.285),.481*b+.519*p)
 pose=(x,y,z,a,ref)
 arc=(.73-.791*q+.198*l-.857*m+.257*r+.569*b-.488*p, .149-.54*q+.722*r-.851*p,
       -.214+.448*m-.351*b,h*.071)
 cloth(g,arc,(a+.861,x+.18-.433*b,y-.23,.431+.682*q-.347*m+.687*r),u*4.46,.0,('12152b','e82046','ffdda3'))
 embroidery(g,h-9.,'ffdfa5','48133a',.884*sm(6.,31.,h))
 behind=(1.417,-.27+.914*q-.735*m,.415,.291+.326*m-.398*b,-.681,-.361+.714*m+.079*r,-1.384,.263-.572*q+.839*r)
 brush(g,behind,.241+.181*q-.214*b,.01,INKBRUSH,-1.14+u*5.48,269.,depth=.003)
 trace=(-1.414,-.423+.72*q,-.621,.821-.384*q+.129*b,.211,.24+.48*l-.21*r,1.493,-.788+.836*m+.447*p)
 brush(g,trace,.113+.074*b,.0064,('2e0f31','f5384e','ffa962'),-.86+u*5.367,12.,depth=.005)
 g.scatter(h+21.,.051,.064,1.061+.551*m,.44+1.221*u,.833,.89,2,128,527)
 # Warm side and the reverse intaglio meet on a curved gilt line.
 splice(g,key,pose,arc,1.,('120d24','ec3356','fff2c9'),.087+.161*q+.529*m-.412*p,
    (-.53,-.655+1.193*q-1.132*r+1.327*p,.863,u*6.44),.953+.082*m,poster=(.929,.121,.611,.027),
    bleed=(-.031+.046*r-.062*p,.008-.016*r,.0036,.673))
 rear=(x+.026+.071*m-.093*b,y-.006+.076*r-.046*b,z*(.993-.116*m+.071*b),a-.007+.048*b,ref)
 splice(g,key,rear,arc,-1.,('081028','079aab','ccffe8'),.053+.123*r, 
    (.13,.581-1.341*q+.51*r,.629,u*4.731),1.045,poster=(.933,.0,-.518,.012),bleed=(-.023,.017,.0042,.696))
 x1,y1=track(pose,(.408,.259))
 if h>18.:
  path=(x1,y1,x1-.249,y1+.661-.622*r,-.654,-.477+.238*b,-1.457,.721-.34*r-.717*p)
  streak(g,path,GILT,-.671+4.23*u,70.,.006+.008*r,.063,sm(19.,31.,h),bl=.004)
  path=(x1,y1,x1+.467,y1+.38-.528*b,.891,.613-.78*b,1.462,-.379+.586*r)
  streak(g,path,JADEBRUSH,-1.386+6.391*u,65.,.011,.14-.098*p,sm(35.,54.,h),bl=.005)
  spark(g,(x1,y1),.051+.179*hit(h,55.,6.14),'ffefb9',.122+.048*h,sm(21.,35.,h))
 low=(-1.471,.516-.62*q+.278*b,-.482,-.577-.207*m+.493*p,.55,-.162-.22*q-.487*m+.629*b,1.362,.421-.398*m-.42*b)
 brush(g,low,.171-.066*q+.106*r-.08*b,.005,CURRANT,.135+6.23*u,2.,depth=.017)
 low2=(-1.269,.413-.631*q,-.643,-.778+.213*l+.377*b,.637,-.08-.41*m-.046*r,1.446,.319-.651*q+.671*m+.272*b)
 streak(g,low2,('301035','fa384d','ffefbb'),1.36+u*5.425,65.,.009,.11,.946,count=13)
 mid=(-1.47,.67-.46*q-.73*m,-.893,.144-.447*q+.193*m,.211,.152-.314*l-.483*m,1.441,.121+.628*q-.357*m-.549*r)
 streak(g,mid,PATINA,.61+5.73*u,82.,.016+.026*p,.067+.128*r,.891,count=15)
 if h>35.:
  path=(1.284,-.17+.739*b,.631,.621+.151*r-.342*p,-.413,.84-.326*r,-1.431,-.376+1.148*r)
  brush(g,path,.134+.197*p,.011,PETROL,.314+u*7.26,32.,reach=sm(36.,57.,h),depth=.026)
 motes(g,h+7573.,7507.,.623)

def reverse(g,h):
 # Pull the line through the flower on her other wrist. The printed field opens with the gesture.
 q=out(h/23.,3.73);m=sm(6.,28.,h);l=sm(20.,39.,h)
 b=sm(31.,56.,h);r=sm(48.,66.,h);p=sm(61.,72.,h);u=sat(h/72.)
 key=shot(g,2,68+g.current-7645)
 x=-.154+.288*q+.189*m-.047*l-.359*b-.121*r+.214*p
 y=.051+.113*q+.017*m+.121*l-.311*b+.071*p
 z=curve(h,(.0,7.58,-.511),(12.,4.318,-.113),(22.,3.561,-.083),
           (35.,2.821,-.058),(47.,2.613,.04),(60.,3.726,.188),(72.,11.96,1.459))
 a=-.412+.127*q+.392*m+.044*l-.438*b+.309*r
 ref=mx((.265,.089),E2,m)
 route=sm(37.,59.,h);spring=sm(53.,70.,h)
 ref=mx(ref,(.452,.347),route)
 ref=mx(ref,(.518,.367),spring)
 pose=(x,y,z,a,ref)
 arc=(.366-.544*q-.227*l+.518*b+.783*p,-.637+.281*m+.651*b,.159-.343*b+.671*p,1.131+.046*h)
 cloth(g,arc,(.227-.619*b,x-.236*m+.388*b,.046-.21*b,.471+.836*m-.665*l+.691*r),u*3.71,1.,
      ('0e1433','df2344','ffe3b4'))
 embroidery(g,h+63.,'fff8dc','8d0a31',.971)
 # An arc of flowers sweeps from the far shoulder to the foreground.
 for i,(x0,y0,w,col) in enumerate(((-.946,.284,1.173,0),(-.321,.761,.617,1),(.64,.469,.881,0),(.794,-.321,.648,1),
       (-.538,-.479,.852,1),(-.236,-.59,.469,2),(.041,.591,.419,2),(-.771,-.114,.228,2))):
  xx,yy=shift(-.38+.557*q-.833*b+.233*p,(x0,y0))
  mag=1.339-.32*m-.137*l+.281*b+.4*r
  printBloom(g,xx*mag-.185+.237*m,yy*mag,w*mag,i*.511+.014*h,(PETROL,HEAT,GILT)[col],i*1.79+.32,
    .88+.093*cos(.072*h+i),.213,.0 if col!=2 else .621,.953,.003)
 path=(-1.592,.927-.371*l-.537*b,-.632,-.451+.93*q-.214*l,.647,.651-.843*q+.68*r,1.496,-.515-.24*q+.721*r)
 brush(g,path,.396-.093*m,.013,('0a1529','124c6e','3feaca'),.331+7.163*u,98.,depth=.003)
 path=(1.28,.442-.633*q+.622*p,.746,-.832+.39*l,-.436,-.168+.479*m-.677*r,-1.378,.496-.886*l+.611*b)
 brush(g,path,.114,.005,CURRANT,1.537+u*3.731,78.,depth=.001)
 g.scatter(h+31.,.311-.651*l,.0,1.273,-.671+1.413*u,.948,.773,2,159,737)
 # The hand is in blue at first, then resolves into her sleeve in the upper section.
 splice(g,key,pose,arc,1.,('110c27','ff5058','ffdda4'),.263+.638*q-.561*b+.41*p,
    (.762,-.643+1.147*m-1.34*b+.628*p,.817,.087*h),.993,poster=(.863,.437,.617,.013),
    bleed=(-.036+.064*l-.084*b,.027-.053*q+.023*r,.0046,.617))
 splice(g,key,pose,arc,-1.,('10112f','1c737f','bafce3'),.162+.356*l-.413*p,
    (.395,.531-.741*q-.716*r,.862,.063*h),.936,poster=(.873,.831,.561,.042),bleed=(.036-.061*l,.013,.0047,.746))
 px,py=track(pose,(.27,.099))
 path=(px,py,px+.32,py-.14+.736*m,.801,-.719+.514*q,1.425,.411-.828*l)
 streak(g,path,GILT,-.143+6.45*u,70.,.009,.082,1.-l,count=13,bl=.006)
 spark(g,(px,py),.26-.23*q,MINT,.009*h,1.-m)
 px,py=track(pose,mx((.455,.346),(.5185,.367),spring))
 if h>23.:
  path=(px,py,px-.356,py+.341-.298*r,-.835,-.656+.293*b,-1.451,.062+.481*p)
  streak(g,path,REDRAW,1.261+u*5.257,41.,.016,.11-.072*b,sm(23.,45.,h),count=13,bl=.004)
  path=(px,py,px+.217,py-.16-.231*p,.592,-.526+.951*r,1.514,.417-.446*l)
  streak(g,path,GILT,.573+u*6.521,163.,.009,.11,sm(34.,57.,h),bl=.004)
  spark(g,(px,py),.036+.13*hit(h,59.,6.),'fff6c1',-.31+u,.932)
 low=(-1.373,.157+.13*q-.876*l,-.654,-.741+.239*m+.136*r,.68,-.723+.237*m-.077*b-.104*p,1.412,.572-.861*q+.29*l+.61*r)
 brush(g,low,.092+.063*q-.047*l+.078*p,.009,('150e2f','c31c48','ff805a'),-.734+u*6.317,55.,depth=.025)
 path=(1.597,.516-.679*m+.319*r,.38,.412+.299*q+.175*m-.326*b+.293*p,-.438,.146+.527*m+.166*p,-1.353,.617-.433*q+.198*b)
 brush(g,path,.114-.063*l+.173*r,.006,INKBRUSH,.782+5.012*u,45.,depth=.017)
 motes(g,7645.+h,7619.,.694)
 if h>38.:
  printBloom(g,1.479-.695*r,-.948+.511*b+.921*p,.97+.486*r,.291+.019*h,HEAT,2.32,.917,.16,.0,.981,.039)
  printBloom(g,-1.328+.438*b,.857-.66*r-.652*p,.712+.458*r,-1.522+.016*h,PATINA,3.412,.836,-.13,.0,.96,.031)
  g.scatter(h-21.,-.223,.04,.427+1.142*b,.631+.416*r,1.21,.679*b,2,63,448)


def pressed(g,x,y,z,r,inkA,phase,loose=0.,shine=3.,strength=1.):
 if z<.002 or strength<.0001:return
 screen(g,'petalprint',over=True,loc=(x,y,z,r),shape=(loose,phase,shine,strength),
               c1=vcol(inkA[0]),c2=vcol(inkA[1]),c3=vcol(inkA[2]))
def flight(g,h):
 if g.current>=7789:return uplight(g,h-72.)
 # Continue from the real flower at the tip of the collar. The thread leads, the flowers answer.
 q=out(h/16.,3.11);w=sm(9.,26.,h);b=sm(21.,36.,h);l=sm(28.,53.,h);e=sm(47.,66.,h);r=sm(63.,72.,h)
 u=sat(h/72.)
 sx=curve(h,(0.,.003,.028),(9.,.219,.013),(19.,.177,-.023),(32.,-.315,-.032),
      (41.,-.392,.018),(56.,.211,.024),(63.,.319,-.013),(72.,-.031,-.061))
 sy=.011+.152*q-.28*w+.217*b+.069*l-.173*e+.074*r
 z=curve(h,(0.,.609,.059),(7.,.722,-.021),(18.,.369,-.014),(26.,.319,.004),
      (37.,.486,-.003),(48.,.271,-.015),(57.,.157,-.003),(63.,.181,.022),(72.,.621,.133))
 a=-.073+.32*q+.144*w-.877*b-.47*l+.27*e+.477*r
 # Three layers of the same night sky screen-print open out into the earlier sunset.
 arc=(.997-.727*q-.596*w-.412*b-.617*e,.271-.57*q+.614*b,-.18+.246*w,1.31+u*3.219)
 x2=curve(h,(0.,-.421,.046),(23.,.314,.017),(44.,-.081,-.027),(60.,-.37,-.019),(72.,-.115,.056))
 y2=.071+.119*q-.142*b-.021*l+.116*e
 z2=.428+.122*q-.376*w+.036*b+.14*e+.059*r
 screen(g,'woodsun',arc=(x2,y2,z2,h*.081),slide=(.255-.467*q+.297*b+.061*l,-.275-.246*q+.231*b+.147*l-.36*e,-.139+u*1.38,1.-sm(23.,48.,h)))
 if h<34.:
  path=(1.413,.02-.84*w,.416,-.186+.688*w,-.617,.941-.426*b,-1.32,.353+.583*w)
  brush(g,path,.419-.251*w,.013,INKBRUSH,1.163+4.231*u,68.,tail=sm(15.,34.,h),depth=.002)
  path=(1.569,.434-.619*q,.231,-.581+.437*q,-.641,-.548+.159*w,-1.519,-.31+.727*w)
  brush(g,path,.319-.296*w,.008,CURRANT,2.357+6.712*u,39.,tail=sm(15.,34.,h),depth=.003)
 if h>23.:
  around(g,x2,y2,z2*2.163,h*.756,sm(23.,42.,h)*.718)
 # Two sweeps of printed blossom on the wind.
 for k,(dx,dy,bw,ang,col) in enumerate(((-1.17,.51,1.118,.02,0),(-.43,.718,.613,.362,2),
      (-.756,-.59,.989,-.48,1),(.662,.514,.593,.379,0),(.971,-.018,.751,-.621,1),
      (.361,-.691,.626,-.812,2),(-.917,-.123,.323,-.239,2),(.172,.513,.435,.153,1))):
  off=.44*sin(2.63*k)
  mag=1.182-.314*q+.317*b+.677*l+.667*e+off*.26
  dx,dy=shift(-.023+.181*q-.676*w+.226*b+.139*l,(dx,dy))
  x=mag*dx+.175*q-.256*w-.436*l
  y=mag*dy-.162*q+.276*b
  printBloom(g,x,y,bw*mag,ang+.013*h,(PEN,REDRAW,GILT)[col],
            .35+1.347*k,.83+.09*sin(.081*h+k),.127,.03 if col!=2 else .561,.94,.007)
  if col!=2:stamp(g,'Press/botanic',x+.016,y-.04,bw*mag*1.17,ang+.013*h-.116,'ffdcad',.551)
 if h>18.:
  key=shot(g,4,88+g.current-7735)
  # The cape glides before the amber halo. Restrict the figure to a single dark impression.
  rig=curve(h,(18.,1.079,-.026),(34.,.141,-.029),(42.,-.012,-.026),
        (52.,-.251,-.016),(60.,-.207,.031),(72.,.126,.019))
  hei=-.203+.243*b+.263*l+.066*e-.169*r
  mag=curve(h,(18.,1.377,-.043),(41.,.617,-.01),(49.,.584,.004),(61.,.833,.057),(72.,2.317,.277))
  pose=(rig,hei,mag,.416-.616*l-.32*e+.17*r,E4)
  portrait(g,key,pose,('100e29','0f233c','438a8d'),ex=.912,life=.009+.142*e,
       white=.563,highlights=(-.411,.429-1.086*l,.527,h*.071),
       edge=(.009+.008*e,.003,.005,.891),poster=(.971,.207,.777,.076))
 # Cloth in the near plane wraps the destination of the blossom.
 low=(-1.345,-.131+.623*w-.677*b,-.376,-.721+.281*q-.214*w+.384*e,
      .451,-.283-.539*w+.162*b,1.521,.217+.171*q-.646*l)
 brush(g,low,.214-.101*q+.127*e,.006,REDRAW,.141+6.24*u,49.,depth=.016)
 g.scatter(5.+h,-.171+.614*w-.257*l,.007,.737+1.259*q+.284*e,.713+u*1.85,.931,.869,3,167,682)
 motes(g,h+7717.,7697.,.843)
 lead=(-1.51,.351-.912*q+.838*w-.713*l,-.521,-.21+.727*q-1.041*w+.344*e,
          sx-.363,sy-.126+.344*q-.621*w+.372*b,sx,sy)
 follow=(sx,sy,sx+.415,sy+.117-.624*q+.638*w+.216*l,.784,-.218+.711*w-.966*e,1.495,-.341+.795*q-1.017*w+.893*l)
 streak(g,lead,('271738','ff3253','ffc276'),.17+7.41*u,27.,.021+.009*w,.083+.051*l,.967,count=16,bl=.007)
 streak(g,follow,GILT,.471+4.63*u,63.,.009+.003*l,.087+.055*w,.993,count=14,bl=.007)
 if h>13.:
  path=(1.423,.331-.497*b+.439*l,.52,.371+.317*w-.451*b,-.417,.641+.294*l,-1.348,-.284+.843*e)
  brush(g,path,.128+.062*b-.049*l,.005,PETROL,.641+u*3.936,76.,reach=sm(13.,29.,h),depth=.025)
 pressed(g,sx,sy,z,a,('531134','ffbeab','fff5c3'),h*.087,shine=-.54+1.414*q-1.6*b)
 spark(g,(sx,sy),.018+.161*hit(h,16.,4.62)+.071*hit(h,52.,4.13),W,.014*h,.887)
 for i in (0,1):
  direction=i*2.-1.
  px=direction*(.791+.932*q-.343*w-.613*b+1.043*l-.532*r)
  py=direction*(.053+.458*q-.993*w+.146*b-.258*l+.916*r)
  printBloom(g,px,py,1.287+.27*w,1.049*direction+h*.034,HEAT if i else PATINA,
     i+.93,.927,.212,.0,.97,.041)
 g.scatter(h+19.,.116-.524*u,.013,.814+1.963*q,1.16-.717*u,1.276,.594,2,71,212)

def uplight(g,h):
 # Match the wind-borne bloom to the one in the supplied jacket, cropped above the shoulder.
 u=sat(h/72.);q=out(h/17.,3.18);s=sm(6.,22.,h);m=sm(17.,35.,h)
 b=sm(29.,47.,h);r=sm(42.,58.,h);e=sm(53.,68.,h)
 high=sm(34.,65.,h)
 wash(g,(MINT,'6fcdd7',W),.17*(h-72.),(h-72.)*.2,.08,-.017,.671,.664,-.487-.513*e,.0)
 dz=curve(h,(0.,6.642,.214),(7.,7.257,-.052),(17.,6.138,-.138),
          (27.,5.091,-.056),(36.,5.131,.087),(51.,7.853,.226),(68.,13.276,.624))
 ax=curve(h,(0.,-.046,-.066),(9.,-.397,-.014),(19.,-.386,.009),(31.,-.203,.016),
          (41.,.077,.039),(52.,.561,.055),(68.,1.284,.093))
 ay=.067-.13*q+.035*s-.095*m+.169*b+.014*r
 a=-.167+.321*q-.138*s-.069*m+.216*b
 ref=(.305,.246)
 py=dz*941./1672.
 # The image is split like the moving gap between two swathes of pigment.
 turn=.063-.142*q+.124*b
 keep=1.51-.996*b-.617*r
 if keep>-.067:
  life=.371+.456*q-.181*m-.631*b
  surface(g,"afterprint_ink",ax,ay,dz,py,a,ref=ref,tex=(('photo','05_TypeFree'),),
      surfaceE=(1.001,life,.912,1.-r),ribbon=(-.567,-.342+.91*q-1.46*m+1.938*b,.0,h*.097),
      shadow=vcol('0e1634'),warm=vcol('fd534e'),cool=vcol('ffe0aa'),
      crop=(turn,-keep,keep,.081+.034*r),spatial=(.0,.0,.0,.0),
      poster=(.897,.527,.577-.064*r,.042))
 # Individual echoes of the veins in the flower under her hair.
 anchor=(ax,ay)
 if h<22.:
  pressed(g,ax,ay,.104*dz,a+.481,('541138','ffccad','fffce5'),1.1+.078*h,loose=.126*s,
         shine=-.629+1.222*q,strength=sm(14.,3.,h))
  around(g,ax,ay,dz*.127,h,.771*sm(22.,5.,h))
 ix,iy=shift(a,(.043*dz,.084*py))
 spark(g,(ax+ix,ay+iy),.018+.172*hit(h,23.,4.21),MINT,.13*h,.937*(1.-b))
 # As the print lifts, the two edges become the strokes that are left on white paper.
 for sn,id in [(-1.,51.),(1.,67.)]:
  path=(-1.587,sn*(.343+.437*q-.663*b-.38*r+.16*e),-.514,sn*(.468-.217*q+.347*s-.347*b-.317*r+.03*e),
    .376,sn*(.061+.713*q-.342*s+.284*m-.539*b-.11*r),1.391,sn*(.167-.466*q+.724*s-.371*m-.481*b+.626*r))
  brush(g,path,(.237-.179*q+.131*m+.166*b-.323*r)*(1.-e),.007*(1.-e),
        PETROL if sn>0 else CURRANT,1.353+6.137*u,id,tail=sm(49.,69.,h),depth=.018)
  path2=(-1.55,.048+sn*(.399-.688*q+.714*m-.517*b+.073*r),-.635,.027+sn*(.276+.358*q-.171*m-.548*b+.109*r),
    .543,.019+sn*(.018+.819*q-.273*s-.46*b-.214*r+.119*e),1.51,.039+sn*(.319-.674*s+.713*b-.4*r))
  streak(g,path2,GILT if sn<0 else JADEBRUSH,1.14+5.71*u,id+1.,.007*(1.-e),(.098+.044*b)*(1.-e),
     1.-e,(sm(53.,72.,h),1.),17,.008)
 g.scatter(h+13.,.01+.342*m,.019,.851+1.623*q,.564+u*1.533,.856,.719*(1.-r),2,143,791)
 # Five broad ornaments wipe along a diagonal. Thin line work follows the same motion.
 if h>15.:
  for i,(xx,yy,size,rot,col) in enumerate(((-1.48,-.21,.919,-.43,0),(-1.411,.596,1.011,.24,1),(-2.114,-.564,1.295,.43,2),
     (-2.047,.128,.973,-.47,0),(-2.412,.739,.722,.29,2),(-2.713,-.416,.513,.71,1),(-3.328,.537,1.623,.423,2))):
   t=sm(16.+i*1.74,55.+i*1.47,h)
   x=xx+t*(3.08+.343*i)
   y=yy+(.214*t-.135)*cos(.193*h+3.1*i)-.346+.67*t
   z=size*(.871+.273*sin(t*3.1416))
   col1=(HEAT,('130f31','174158','59ecd8'),('ef756f','ffccaa','fffae5'))[col]
   printBloom(g,x,y,z,rot+t*1.053,col1,i*.81,.818,.283,.0,.91*(1.-e),.021)
   stamp(g,'Press/botanic',x-.054,y+.031,z*1.177,rot+1.053*t-.117,'ffebb8',.782*(1.-e))
 if h>29.:
  stroke=(-1.631,.071-.729*b+.756*r,-.673,-.516+.57*r,.39,.583-.58*r,1.41,.276-.911*b+.661*r)
  streak(g,stroke,REDRAW,.83+3.141*u,131.,(.018+.035*b)*(1.-e),.194*(1.-e),
        1.-e,(sm(54.,69.,h),sm(27.,56.,h)),16,.011)
  motes(g,7789.+h,7767.,.616*(1.-e))
  g.scatter(h-18.,.037,.033,.357+2.013*b,.013+1.56*b,1.319,.686*(1.-e),3,113,692)

 if h>48.:
  remaining=1.-sm(58.,72.,h)
  path=(-1.46,.06+.181*remaining,-.331,-.011-.24*remaining,.671,.02+.211*remaining,1.38,.007+.064*remaining)
  streak(g,path,('144366','1fbaa9','d4fff6'),4.31+u*3.87,34.,.0034*remaining,.042*remaining,remaining*.796,
         (sm(49.,73.,h),1.),8,.001)
  g.scatter(h-46.,.141,.01,.417+1.223*e,.121-.819*e,.677,.593*remaining,1,63,671)


def end_effect(j,p):
 d=hit(j,8050,3.36)+hit(j,8059,3.44)+hit(j,8077,3.7)+hit(j,8113,3.11)+hit(j,8131,2.67)
 k=strike(j)*sm(8149.,8140.,j)
 press=hit(j,8149,4.817)
 calm=sm(8149.,8187.,j)
 p.update(chem=(.171,.081+.043*k+.088*d+.058*press,.966+.771*d+.234*k+.797*press-.353*calm,.036-.013*calm),
   color=(1.031-.023*calm,1.057-.048*calm,1.008,0.),
   smear=(.0,.0,.071*d+.035*k+.105*press,0.),
   burn=(1.,.909,.835,.073*d+.141*press+.027*k),
   fade=(sm(8385.,8519.,j),0.,0.,0.))
def bud(g,h):
 # In the last double time sixteenths, an engraved flower replaces the mesh.
 if g.current>=8077:return release(g,h-27.)
 q=out(h/11.,2.832);m=sm(4.,10.,h);b=sm(10.,24.,h)
 z=curve(h,(.0,3.739,-.463),(6.,1.536,-.247),(10.,.562,-.088),(17.,.431,-.014),(23.,.374,-.004),(27.,.373,.008))
 a=.981-.721*q-.187*b
 x=-.14*(1.-q)
 y=.021+.056*(1.-q)-.021*m
 ap.quiet(g,h+8050.,petal=False)
 g.scatter(h+19.,.036,.01,.632+1.45*q,.448-.781*q,1.142,.613*(1.-b),2,135,169)
 around(g,x,y,z*1.021,h,.833-.641*q-.113*b)
 pressed(g,x,y,z,a,('530a27','f3244d','ffcb89'),h*.097,shine=-.942+1.654*m)
 spark(g,(.022,.013),.18*hit(h,8.,4.711),'fff2b3',-.11*h,.674)
def release(g,h):
 u=sat(h/72.);q=out(h/17.,3.147);m=sm(6.,21.,h);a=sm(14.,31.,h);b=sm(30.,45.,h)
 l=sm(43.,59.,h);e=sm(52.,71.,h)
 if h<19.:
  ap.quiet(g,h+8077.,petal=False)
 else:
  wash(g,('110d29','661637','ff955e'),u,u,.0,.0,.611,.684)
 # Folio opens through the parted flower, before the last drumbeat strikes the complete jacket.
 scale=curve(h,(.0,8.813,-.159),(18.,6.494,-.153),(33.,4.697,-.063),(42.,4.927,.109),
    (51.,6.532,.147),(60.,6.853,-.071),(72.,3.736,-.339))
 x=.076+.253*q-.39*a-.279*b+.416*e
 y=.063+.112*m-.132*b+.031*e
 ang=.071-.286*q+.19*a+.113*b-.087*e
 pose=(x,y,scale,scale*941./1672.,ang)
 if h>.0:
  # Open the horizontal bank of colour with the separated pistil.
  band=.001+.979*sm(1.,21.,h)
  redact=.943-.634*a+.351*b+.293*l-.631*e
  cool=mx(vcol('ffdc96'),vcol('83ffed'),b)
  warm=mx(vcol('eb2645'),vcol('086582'),b)
  surface(g,'afterprint_ink',*pose,ref=mx((.305,.246),(.369,.216),e),
   tex=(('photo','05_TypeFree'),),surfaceE=(1.002,1.-redact,.819,sm(0.,6.,h)),
   ribbon=(.637,-.731+1.478*m-1.52*b+1.741*e,.0,h*.071),shadow=vcol('100c26'),warm=warm,cool=cool,
   crop=(.16-.281*b,-band,band,.018+.018*a),spatial=(0.,0.,.0,.0),
   poster=(.982,.897,.638-.078*a-.992*sm(35.5,36.5,h)+1.063*sm(52.5,53.5,h),.032-.016*b))
 if h<24.:
  # The drawing breaks into its five printed leaves on a common pulse.
  s=sm(2.,24.,h)
  z=.373+.661*q+.416*s
  around(g,.0,.0,z*1.106,h,.079+.474*q-.51*s)
  pressed(g,.0,.0,z,.073+.491*q+.416*s,('530a27','f3244d','ffcb89'),(27.+h)*.097,
       loose=sm(.0,21.,h),shine=.714-1.472*q,strength=1.-sm(17.,24.,h))
  g.scatter(h,.0,.0,.143+2.551*q,.114+1.714*u,1.126,.988*(1.-s),3,217,966)
 # The line thrown forward skims the far margin of the cover, following the last bass notes.
 if h>5.:
  curl=(1.445,.672-.813*m+.776*b,.413,.461+.287*a-.286*l,-.679,.729-.179*a+.187*b,-1.53,.168-.561*b+.74*l)
  brush(g,curl,.184+.112*m-.173*b+.163*l,.009,INKBRUSH,1.612+7.77*u,16.,reach=sm(4.,18.,h),depth=.011)
  path=(-1.33,-.617+.897*a-.93*l,-.616,-.818+.369*a+.276*b-.286*e,.544,-.112-.421*m+.149*a-.127*l,1.446,-.721+.773*a+.331*b-.766*e)
  brush(g,path,.176+.129*m-.157*a+.051*b+.193*e,.008,CURRANT,-1.412+u*6.138,35.,reach=sm(5.,17.,h),depth=.027)
  path=(1.377,-.527+.463*b-.661*e,.521,-.681+.322*m-.276*b+.374*l,-.776,-.011-.422*a-.177*b+.687*e,-1.479,.739-.647*m-.346*l)
  streak(g,path,GILT,.41+5.336*u,553.,.009+.017*e,.081+.116*e,sm(7.,18.,h))
  g.scatter(h+21.,.116,.0,1.123+.361*m,.21+1.193*u,.964,.897*sm(8.,17.,h),2,126,278)
 if h>24.:
  # Opposing colours pass one another at the last reversal of ink.
  for i in (0,1):
   d=1.-2.*i
   tx=d*(1.355-.881*b+.951*l-.719*e)
   ty=d*(.785-.62*b-.731*l+.811*e)
   size=.771+.624*b+.761*e
   printBloom(g,tx,ty,size,i+.027*h,(PATINA,HEAT)[i],.55+2.631*i,
       .971,.212,.01,.926,.046)
   stamp(g,'Press/botanic',tx,ty,size*1.117,i+.027*h-.02,'ffe283',.698)
  mid=(1.291,.67-.377*b+.167*l,.617,.316+.517*b-.277*e,-.611,.511+.303*l-.324*e,-1.433,-.714+.556*b+.761*l)
  streak(g,mid,JADEBRUSH,-.66+u*7.831,16.,.007+.012*e,.117+.155*e,sm(26.,41.,h))
  motes(g,h+8077.,8062.,.857)


def proof(g,h):
 # The centre is the actual square jacket from the user. Both overhanging wings are botanical art.
 u=sat(h/346.);q=out(h/31.,3.568);s=sm(9.,24.,h);m=sm(18.,73.,h)
 quiet=sm(17.,119.,h);l=sm(36.,211.,h);spin=h*.005
 z=curve(h,(0.,2.642,-.221),(8.,1.371,-.077),(18.,.977,-.016),(28.,.929,.001),(68.,.95,.00032),(186.,.983,.00026),(351.,1.016,.00013),(389.,1.021,.00011))
 x=.763*(1.-q)-.011*(1.-m)
 y=-.668*(1.-q)-.004*(1.-m)
 a=.084*(1.-q)-.037*(1.-s)+.014*(1.-m)
 g.card('04_BlossomField',-.018+.038*l,.027-.035*l,2.432-.353*q+.088*u,
         angle=-.113+.093*q+.036*l,sat=.96,expo=.731-.107*m)
 # Broad, brushed folds on each side, a thin stroke of gold over the lip.
 for i in (0,1):
  d=i*2.-1.
  X=d*(.744+.181*(1.-q)+.052*cos(spin))
  Y=.026*d-.087*(1.-m)
  stamp(g,'Press/glass',X,Y,1.207-.162*q-.071*l,.103*d-.117*spin,'ffbf86',.527-.164*l)
  stem=(d*1.162,-.619,d*(.42+.23*q),-.276+.173*l,d*(.311+.131*q),.198+.134*m,d*1.219,.743-.124*l)
  brush(g,stem,.137+.063*(1.-s),.0055,('080d21','0c2441','379995'),.11+.668*d+.663*u,17.+i,opacity=.921)
  stem=(d*.471,-.918,d*1.186,-.237-.137*m,d*(.407+.171*m),.207-.102*l,d*.876,.953)
  streak(g,stem,GILT,.911+i+.266*spin,73.+i,.0038,.062,.727,bl=.002)
  # Asymmetric, oversized blooms and edge bleed on the final print.
  for k,(lx,ly,diam,angle,which) in enumerate((
      (.793,.417,.611,.774,0),(.713,.116,.315,-.319,1),(.807,-.213,.628,-.48,2),
      (.639,-.492,.463,.117,0),(.968,.01,.236,.133,0),(.486,.549,.265,.153,1))):
   phase=1.7*i+1.381*k
   px=lx+.169*(1.-q)+.012*sin(spin+phase)+.019*i
   py=ly+.067*(1.-q)*d+.027*cos(.71*spin+phase)
   size=diam*(1.23-.311*q+.096*u)
   turn=angle+.216*i+.266*(1.-s)+.047*d*spin
   palettes=[('250c2a','c2294c','ffae71'),('4c122e','fa876f','ffe8ab'),('090d27','17465a','37c1bb')]
   xx,yy=px*d,py*d
   printBloom(g,xx,yy,size,turn,palettes[which],i+1.693*k,.967,.074,.0,.918,.002)
   stamp(g,'Press/botanic',xx+.016*d,yy-.018*d,size*1.083,turn+.339,'ffd3a5',(.479,.818,.651)[which])
 stamp(g,'Press/hairline',x,y,z*1.331,-.031-spin*.074,'ffddad',.838)
 stamp(g,'Press/hairline',x,y,z*1.192,.151+.13*spin,'e88e7a',.661)
 # A tiny registration shadow separates the printed square without growing or stretching the body.
 g.card('pixel',x+.006,y-.011,z*1.012,z*1.013,angle=a,fx=2,hi='06081b',alpha=.757)
 surface(g,'inktitle',x,y,z,z*(633./631.),a,tex=(('press','Jacket'),),
  inkRun=(1.214-2.453*sm(11.,109.,h),h,1.,1.-quiet),
  paper=(.625*(1.-sm(1.,21.,h)),.486,.033,.0))
 if h<169.:
  g.scatter(h+7.,.013,.035,.397+2.289*q+.573*m,.319+.87*m,1.219,.923*(1.-sm(18.,85.,h)),3,161,723)
  motes(g,h+8149.,8131.,.683*(1.-sm(33.,165.,h)))
 for i in (0,1):
  d=1.-i*2.
  px,py=shift(a,(.497*d*z,(.5*z if i==0 else -.494*z)))
  bright=hit(h,22.+9.*i,9.77)+.426*hit(h,87.+22.*i,21.1)
  spark(g,(px+x,py+y),.142*bright,W,.243+.106*spin,.888)
 if h<49.:
  for i in (0,1):
   d=1.-i*2.
   xx=d*(.665+.621*q)
   yy=d*(.241+.257*q)
   printBloom(g,xx,yy,2.156-1.121*q,i+1.944+.924*q,(PATINA,HEAT)[i],i*2.+.362,
     .968,.198,.05,.936*(1.-sm(6.,23.,h)),.035)
   stamp(g,'Press/botanic',xx,yy,(2.156-1.121*q)*1.117,i+1.924+.924*q,'ffe283',.608*(1.-q))
   p=(1.387*d,-.741*d, .536*d,d*(-.193-.632*q),-.613*d,d*(-.142-.84*q),-1.479*d,.181*d)
   brush(g,p,.224*(1.-s),.007*(1.-s),(REDRAW,INKBRUSH)[i],1.633*(1-i)+2.737*q,33.+i,
         tail=sm(9.,27.,h),depth=.021)
