"""Cyaegha • last refrain, F7861–8076.
One thread carried by the hair, gloved hand, folded cape and raised eye.
The filament lands back on a blossom. No pose warping or artificial camera shake.
"""
from acrylic import *
from vernal import motes
N='090d21';IN='060918'; BLUE='213a5b'; WINE='520c34'; BLOOD='ad163b'
RED='f12f52'; MANGO='ffae7b'; ROSE='ff8390'; PINK='ffd4cf'
AQUA='55f5de';JADE='185267'; MINT='c4fafa'; W='fff6eb';SKY='9ceded'
def shuttle(g,pts,hue,taper=.013,spread=.088,n=7,phase=.0,seed=0.,
            fade=1.,shine=.7,glint=.51,relief=.81,depth=.005,twist=.78,head=1.,tail=.0):
 if head-tail<.003 or fade<.001 or taper<.00001:return
 pr=mount(g,'afterprint_filament','afterprint_fan_f','afterprint_fan_v')
 uniforms(pr,A=tuple(pts[:4]),B=tuple(pts[4:]),
     shape=(taper,spread,twist,phase),timing=(seed,tail,head,float(n)),
     sensor=(*g.jitter,g.pupil[0]*depth,g.pupil[1]*depth),space=(-.45,.47,.0,.0),
     ink1=vcol(hue[0]),ink2=vcol(hue[1]),edge=vcol(hue[2]),
     silk=(shine,fade,glint,relief))
 g.c.enable_only(gl.BLEND);g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 g.rect['afterprint_filament'].render(mode=gl.TRIANGLE_STRIP,vertices=178,instances=n)
def wash(g,colors,phase,drift,cx=.0,cy=.0,range=.77,intensity=.43,sky=.0,skew=.0):
 screen(g,'afterprint_air',key=(phase,drift,sky,skew),base=vcol(colors[0]),shade=vcol(colors[1]),lit=vcol(colors[2]),tint=(cx,cy,range,intensity))
def flower(g,t,x=.0,y=.0,size=.35,angle=.0,pitch=.14,yaw=.197,lens=.017,focus=-.168,glow=1.,veil=.0):
 pr=mount(g,'afterprint_calyx','afterprint_rose','botanic4_v')
 g.c.enable_only(gl.DEPTH_TEST)
 eye=arr(g.pupil)*lens
 uniforms(pr,place=(x,y,size,angle),lean=(pitch,yaw,.91,(t-8059.)*.036),
        sensor=(*eye,*g.jitter),focal=focus,polish=(glow,veil,.0,.0))
 for kind,X,Y,n in [(0,52,36,5),(1,19,9,5),(2,21,13,1),(3,13,6,32),(4,8,7,32),(5,7,5,89)]:
  uniforms(pr,loD=(float(X),float(Y),float(kind),3.))
  g.rect['afterprint_calyx'].render(vertices=6*X*Y,instances=n)
def silentPose(t):
 # Continue through the following cut at the same angular velocity.
 h=t-8076.
 r=math.exp(-max(0.,h+17.)/3.72)
 return (.0,.0,.337+.054*r+.027*cos(.051*h),-.276-.00912*h+.452*r,
      .179+.073*sin(.047*h)+.22*r,.191-.086*sin(.053*h)-.492*r)
def quiet(g,t,petal=True,stock=True):
 """At 8076 the blossom is centred; silentPose returns x,y,diameter,angle,tiltX,tiltY."""
 h=t-8076.
 strike=max(.0,1.-out((h+17.)/14.,3.))
 if stock:
  wash(g,(IN,N,'311a35'),.027*h,.0,.017+.044*sin(h*.072),.0,.543,.361)
  motes(g,t,7858,.327)
  for i,sn in enumerate((-1.,1.)):
   mo=.28*sin(h*.041)
   X=.3*sn+.11*sin(.7+h*.016)
   pts=(-1.37*sn,.163*sn+mo, -.62*sn,-.39*sn+mo, X,.41*sn+.11*mo,.0,.0)
   shuttle(g,pts,(WINE,RED,'ffb581') if i==0 else (JADE,'28717a',MINT),.0023+.003*strike,
      .049+.187*strike,11,h*.049+i*1.87,i+16.,.421+.37*strike,.672,.53,.582,.003)
 if petal:
  flower(g,t,*silentPose(t),glow=1.033)

F0=7861
E4=(.366,.162);H4=(.511,.443);S4=(.495,.272)
E3=(.721,.269);H3=(.401,.168)
E2=(.416,.163);B2=(.372,.144)
E1=(.60,.328);H1=(.413,.259)
CY=('182644','ffdab9','63f8e6')
CRO=('180f2a','ff4761','ffd5a6')
AIR=('24435a','ffb6a1','e5ffff')
SEA=('113849','1dddc8','d0fdea')
TIDE=('32162f','ff4165','70efed')
TONE=('0c1226','ff7c6c','e8f1da')
JADEBRUSH=(BLUE,'24d6c2',MINT)
INKBRUSH=(IN,'223358','4acfcb')
REDRAW=(WINE,RED,MANGO)
SNOW=(MINT,W,'fffdf5')
def portrait(g,key,pose,inks=CY,alpha=1.,ex=1.,life=.8,white=.5,
             highlights=(.4,.0,.8,.0),edge=(.015,.009,.002,.41),
             trim=(.0,-2.,2.,.001),poster=(0.,.0,.62,.0)):
 if alpha<.0001:return
 x,y,w,a,reference=pose
 surface(g,'afterprint_ink',x,y,w,w,a,ref=reference,
     tex=(('photo',key),),surfaceE=(ex,life,white,alpha),ribbon=highlights,
     shadow=vcol(inks[0]),warm=vcol(inks[1]),cool=vcol(inks[2]),crop=trim,spatial=edge,poster=poster)
def shot(g,n,offset):
 q={1:239,2:479,3:239,4:599}[n]
 f=max(0,min(int(offset),q))
 return ('Motion/Saya'+str(n),f)
def shutter(j):
 if j<7879:return .48
 if j<8005:return .334
 if j<8059:return .305
 return .42
def strike(t):
 h=t-7861+.462
 if t>8058.5:return exp(-max(0.,t-8059.)/5.16)
 half=h%18.
 if h<143.:
  return max(decay(half,4.8),decay(half-9.,3.6)*.376)
 return decay(h%9.,3.66)
def effect(j,p):
 d=strike(j-.359)
 first=sm(7861.,7871.,j)
 twostep=hit(j,7879,4.3)+hit(j,7915,3.6)+hit(j,7951,3.23)+hit(j,7987,3.72)
 burst=hit(j,8005,3.44)+hit(j,8014,3.07)+hit(j,8023,3.61)+hit(j,8041,3.22)+hit(j,8050,3.28)
 landing=hit(j,8059,3.37)*sm(8074.,8068.,j)
 if j>=8074:return
 if j>=8059:
  p.update(chem=(.164,.106+.111*landing,1.06+1.117*landing,.04),
      smear=(.0,.0,.218*landing,.0),burn=(1.,.953,.923,.126*landing))
  return
 k=sm(7864.,7884.,j)
 x,y=([(.0,.0),(-.195,.192),(.255,.079),(-.141,.174),(.118,.058),(.0,.0)]
      [0 if j<7879 else 1 if j<7915 else 2 if j<7951 else 3 if j<7987 else 4 if j<8005 else 5])
 p.update(chem=(.017+.111*k,.086+.068*d+.024*twostep,1.051+1.142*twostep+1.032*burst,.022+.024*k),
    color=(1.045+twostep*.028,1.054+.026*k,1.016,.0),
    smear=(x,y,.062*first*d+.101*twostep+.063*burst,.0),
    burn=(.994,.981,.973,.097*twostep+.077*burst+.171*sm(7872.,7861.,j)))
def brush(g,pts,wide,thin,hues,phase,id,reach=1.,tail=.0,depth=.0,twist=.73,opacity=1.,glint=.38):
 # One silk bolt in the air, trailed by its loose warp.
 shuttle(g,pts,hues,wide,.0,1,phase,id,opacity,.968,glint,.625,
     depth,twist,head=reach,tail=tail)
 shuttle(g,pts,hues,thin,wide*1.96+.034,19,phase+.021,id+.21,opacity*.881,.941,.61,.742,
     depth,twist,head=reach,tail=tail)
def breeze(g,h):
 # A high key skyline reduced to a fine line. One hair-width of red leads the cut.
 u=sat(h/18.)
 s=sm(.0,15.6,h);throw=sm(5.,18.,h)
 sweep=out(h/16.,2.24)
 wash(g,(MINT,'6fcdd7',W),.17*h,h*.2,.08,-.017,.671,.664,-1.+s,.0)
 for sn in (1.,-1.):
  pts=(-1.47,.019+.072*s*sn, -.49, .024+.396*throw*sn,
       .17, .027+sn*(-.534*s+.527*throw),1.68,.053-.347*throw*sn)
  brush(g,pts,.001+.089*throw,.0013+.0032*s,JADEBRUSH if sn>0 else INKBRUSH,.317+.131*h,63.+sn,
        reach=sweep,depth=.002,opacity=1.)
 g.scatter(h,-.27+.429*u,.023,.211+1.43*u,.124*u,.493,.486*throw,1,77,181)
 if h>2.:
  # The silhouette of her hair follows the upper edge through the approaching wave.
  key=shot(g,4,369+g.current-7861)
  width=6.21-.611*s+1.216*throw
  x=.688-.587*throw
  y=-.061+.082*throw
  portrait(g,key,(x,y,width,.347-.47*s,E4),SEA,alpha=sm(3.,15.,h),
         ex=.983,life=.319,white=.327,
         highlights=(.762,.939-1.19*u,.81,-1.26+u*.54),
         edge=(-.033,.0,.006,.419),trim=(.11-.227*throw,-.017-.277*throw**3,.027+.139*throw**2,.081))
 ink=(-1.472,.012-.117*s,-.291,.0+.433*throw,.381,.012-.629*throw,1.372,.025+.335*s)
 shuttle(g,ink,REDRAW,.0015+.008*s,.097*throw,13,.382+.23*h,1.65,
     .823,.946,.348,.71,.002,.376,head=sm(.0,15.,h))
def glance(g,h):
 # The wrist and hair whip in opposite directions. The camera follows the gloved hand down.
 u=sat(h/36.)
 q=out(h/22.,4.31);c=sm(11.,27.,h);b=sm(19.,36.,h)
 m=out((h-18.)/14.,3.3);end=sm(28.,36.,h)**2
 roll=.368-.551*q-.149*u+.465*c+.382*b
 z=curve(h,(0.,6.18,-.7),(12.,3.247,-.022),(18.,3.001,-.097),(24.,2.131,-.031),(30.,2.147,.078),(36.,4.661,.616))
 x=-.046-.253*q+.166*u-.043*m+.085*b
 y=.082+.078*q-.061*u+.113*c-.182*b
 ref=mx(E4,H4,b)
 key=shot(g,4,387+g.current-7879)
 wash(g,('0d4460','6adfd8','ffedce'),h*.047,u*1.3,-.21+.12*q,.223,.748,.756)
 # Soft negative in the distance is a procession of hair, not a second face.
 g.card(key,.833-.254*u,.211-.193*b,5.71+.91*q,angle=roll*.693,ref=(.323,.296),fx=2,hi=BLUE,alpha=.211)
 points=(-1.426,.82-.631*q,-.541-.154*u,-.77+.374*m,.42+.156*q,.97-.81*m,1.412,.274-.631*u)
 brush(g,points,.292-.075*q,.008,INKBRUSH,-.917+u*4.531,4,depth=.006)
 points=(-1.27,-.137-.564*c,-.57,.77-.738*b,.493,-.968+.876*end,1.39,.37+.622*c)
 brush(g,points,.102+.146*c,.0062,JADEBRUSH,.671+.092*h,6,depth=.007)
 motes(g,7879.+h,7839,.576)
 portrait(g,key,(x,y,z,roll,ref),CY,ex=.964+.07*q,life=.582+.374*q-.292*b,white=.84,
          highlights=(-.492,-.682+1.434*sm(.0,27.,h),.864,h*.12),
          edge=(-.055+.043*q+.073*m-.068*b,.009-.024*c,.0043,.551))
 # A thread attached to the wrist. Its path is in screen space, kept just below the face.
 lead=(-1.53,-.416-.283*b,-.274,-.552+.106*m,.471,.411-.741*q+.174*b,1.29,-.361+.187*c)
 brush(g,lead,.066+.097*b,.0056,('182745','125862',AQUA),.983+u*3.456,
        29.,depth=.011,twist=.681)
 trace=(-1.348,-.145+.169*b,-.876,-.684+.267*m,.762,-.412+.175*b,1.124,.63-.244*u)
 shuttle(g,trace,(WINE,RED,'ffca93'),.0078+.033*end,.037+.183*b,14,
      1.053+u*2.387,12.71,.943,.951,.31,.694,.004,.655)
 if h>9.:
  top=(-1.481,.171-.296*b,-.481,.743+.327*u,.57,.616-.134*c,1.637,.793-.317*m)
  brush(g,top,.227+.283*end,.022,JADEBRUSH,2.531+u*3.15,41.,depth=.037,
        reach=sm(9.,19.,h),opacity=.824)
 g.scatter(17.+h,x-.161,y-.236,.49+1.261*q,.04+2.417*u,.692,.607,1,157,178)

def track(pose,anchor):
 x,y,w,a,ref=pose
 px,py=shift(a,((anchor[0]-ref[0])*w,(ref[1]-anchor[1])*w))
 return (x+px,y+py)
def reach(g,h):
 # The line touches the tip of the index finger, unwinds to the eye and pulls us in.
 q=out(h/14.,3.8);s=sm(6.,20.,h);b=sm(17.,36.,h)
 u=sat(h/36.)
 arc=sm(7.5,18.5,h);last=sm(26.,36.,h)
 key=shot(g,3,35+g.current-7915)
 z=curve(h,(.0,8.84,-1.06),(8.5,5.26,-.146),(18.,3.46,-.093),
          (21.,3.294,.011),(27.,4.301,.33),(31.,6.272,.461),(36.,12.97,2.171))
 x=curve(h,(.0,-.026,-.119),(7.,-.32,-.018),(10.,-.332,.022),(18.,.271,.031),
           (21.,.342,-.007),(27.,.149,-.023),(36.,-.012,-.007))
 y=.042+.132*q-.124*s-.043*b
 a=-.314+.479*q+.023*s-.461*b+.19*last
 ref=mx(H3,E3,arc)
 pose=(x,y,z,a,ref)
 wash(g,(IN,N,WINE),h*.044,u,.11,.11,.531,.361)
 inks=(IN,'fa204c','ffc8a8')
 portrait(g,key,pose,inks,ex=1.089-.015*arc+.122*last,life=.061+.079*q+.281*b,white=1.,
      highlights=(.47,-.718+1.514*arc,.0,1.+.126*h),
      edge=(.0,.0,.0,.0),poster=(1.,1.,.538+.141*arc,.047-.037*b))
 ft=track(pose,(.426,.15))
 tx,ty=ft
 # Like the hairs of a brush, the jade strands separate as the fingertips part.
 top=(-1.601,-.616+.396*q,-.791,-.178+.743*q,-.267,.129+.734*u,.342,.897-.11*s)
 brush(g,top,.156-.067*u,.0061,INKBRUSH,-.713+2.122*u,51.,.986,
       opacity=1.-b,depth=.009)
 if h<21.:
  c=sm(-3.,8.5,h)
  tail=(-1.446,-.422+.711*q,-.67-.217*arc,-.473+.242*q,
     tx-.218,ty+.441-.361*q,tx,ty)
  shuttle(g,tail,(JADE,'17dac7',MINT),.0162,.116,16,-1.22+h*.083,34.,
          .974,.97,.662,.839,.01,.682)
  other=(tx,ty,tx+.23,ty+.418-.247*q,1.113-.537*u,-.811+.538*q,1.73,-.718-.137*s)
  shuttle(g,other,('cc2248','ffb085','fffbc5'),.011,.071,16,.297+h*.172,36.,
          .895*(1.-arc),.966,.687,.839,.007,.682)
 if h>7.:
  # Loose foreground cords sweep along the lower edge.
  mid=(1.46,-.562-.37*b,.543,-.076-.335*b,-.63,-.566+.172*b,-1.576,-.292+.981*arc-.247*last)
  brush(g,mid,.107+.136*last,.0114,('0d0f25','470c38','f94074'),-1.11+3.78*u,9.,
        reach=sm(7.,19.,h),depth=.019)
 bot=(-1.45,.218-.721*q+.36*b,-.657,-.781+.346*q-.213*last,.143,-.263-.417*arc,
      1.262,-.172+.272*q-.561*arc)
 brush(g,bot,.135,.0067,('270b2d',RED,MANGO),-1.86+u*5.123,24.,depth=.029)
 # Distant motes are overtaken on the way out.
 motes(g,h+7915.,7862,.326+.527*s)
 g.scatter(29.+h,.184-.198*last,.077,.516+.657*s,.215-1.37*u,.536+.447*last,
           (.311+.471*b),2,94,818)
 if h>20.:
  veil=(1.425,-.25+.547*b,.635,.81-.178*last,-.615,.652-.111*last,-1.463,-.138+.652*last)
  brush(g,veil,.086+.125*last,.0041,('151437','213c58','2cd6c7'),.873+h*.118,88.,
        reach=sm(20.,32.,h),opacity=.827,depth=.026)

def printBloom(g,x,y,z,a,colors,no=1.,fold=1.,turn=.2,foil=.0,alpha=1.,depth=.0):
 if (z<.002 or alpha<.004 or abs(x)>z*.6+1.09 or abs(y)>z*.6+.64):return
 surface(g,'afterprint_lobe',x+depth*g.pupil[0],y+depth*g.pupil[1],z,z*fold,a,
    tilt=(.036,.168),ink1=vcol(colors[0]),ink2=vcol(colors[1]),edge=vcol(colors[2]),
    mask=(no,turn,foil,alpha))
def lift(g,h):
 # Match the same eye, rotate the cape open. Cropped outer blooms stay behind her.
 q=out(h/16.,3.29)
 u=sat(h/36.)
 s=out((h-9.)/16.,3.71)
 r=sm(14.,29.,h)
 t=sm(23.,37.,h)**2
 key=shot(g,2,209+g.current-7951)
 z=curve(h,(.0,11.24,-1.46),(7.,4.781,-.349),(13.,3.172,-.176),(18.,2.556,-.139),
         (26.,1.241,-.073),(30.,1.079,.029),(36.,2.316,.424))
 a=-.227+.491*q+.278*s+.348*r+.188*t
 x=-.069-.116*q-.124*s-.068*r+.213*t
 y=.011+.127*q+.081*s+.009*r-.118*t
 pose=(x,y,z,a,E2)
 wash(g,('f3837d','ffaa87','ffe1b6'),.067*h,u,-.1-.36*u,.172,.731,.69)
 # The graphic plane winds in the same direction as the character, at a slower rate.
 arc=.18+.191*q+.597*u+.386*r
 mag=1.491-.391*q-.169*s-.108*r+.192*t
 centre=(.023-.092*r,.036-.092*q+.027*r)
 def space(p):
  x0,y0=shift(arc,(p[0]*mag,p[1]*mag))
  return (x0+centre[0],y0+centre[1])
 def turn(*pts):
  return tuple(b for i in range(0,8,2) for b in space(pts[i:i+2]))
 dark=turn(-1.51,-.378,-.59,.476,.39,-.802,1.631,.437)
 brush(g,dark,.461,.016,('150e27','183759','387b87'),-.14+2.67*u,28.,depth=.004)
 light=turn(-1.87,.547,-.44,-.298,.471,.691,1.67,-.726)
 brush(g,light,.236,.011,('9f1641','ed3951','ff915c'),1.92+u*2.89,21.,depth=.003)
 for i,(lx,ly,diam,angle,tone) in enumerate((
    (-.878,.309,1.03,.04,0),(-.584,-.341,.744,.34,1),(.646,-.331,.773,-.56,0),
    (.636,.461,1.093,.42,1),(-.146,.518,.46,.33,2),(-.327,-.644,.414,-.56,2),
    (.381,-.614,.291,.29,2),(.906,.048,.263,-.126,2),(-.881,-.201,.222,.351,2))):
  xx,yy=space((lx,ly))
  palettes=[('461234','ee2046','ffd48c'),('12152f','2a566a','6afbd7'),
            ('a83559','ffbba3','fff7dc')]
  printBloom(g,xx,yy,diam*mag,angle+arc+.081*h*((i%2)-.48),palettes[tone],
        .5*i+.37, .83-.162*sin(h*.121+2.43*i),-.215,.0 if tone<2 else .688,.94,.007)
 # Strong navy countershape under the pale forearm.
 printBloom(g,-.528-.153*q+.417*r,.642-.276*q+.027*s,.954+.463*q,.76-.062*h,
            ('13132f','164964','4ac9b6'),.51,.863,.252,.0,.92,.006)
 # A stitched thread crosses the distant petal field.
 long=turn(-1.562,-.739,-.145,.831,.712,.527,1.633,-.672)
 shuttle(g,long,('162f4d','de3a65','f9edde'),.005,.057,11,.51+h*.132,39.,.9,1.,.651,.721,.005,.42)
 g.scatter(18.+h,-.157,.227,.491+1.01*q,.121+u*1.55,.83,.657,2,154,427)
 # An offset velvet keyline keeps the pale dress visible over the peach paper.
 portrait(g,key,pose,('0c1229','ff967f','87eadf'),ex=.868+.094*q,life=.247+.697*q,
     white=.777,highlights=(.666,.271-1.212*q+1.886*r,.491,.128*h),
     edge=(-.031+.068*s-.062*r,.021-.031*q-.011*r,.005,.796),
     poster=(1.-q,.771,.477,.059))
 # The final thread loops around the skirt to chase the next camera.
 swoop=(-1.499,-.266+.571*r,-.471,-.611-.226*q+.377*r,.473,-.389+.236*r,
          1.517,.142+.181*q-.863*r)
 shuttle(g,swoop,('3d2035','fc1a45','ffde8a'),.013,.055,11,.251+u*5.7,43.,
         .994,1.019,.137,.841,.007,.816)
 motes(g,7951.+h,7918,.778)
 # Foreground petals skim the lens on the last beat, leaving the eye unobscured.
 if h>14.:
  e=sm(14.,36.,h)
  xx=1.416-.696*e
  yy=-.62+.981*e-.072*s
  printBloom(g,xx,yy,.794+.831*e,.417+1.32*e,('690b31','f13455','fbb778'),2.37,.682,-.119,.0,.93,.067)
  printBloom(g,-1.27+.647*e,-.649+.296*e,.556+.614*e,-1.32*e,('1c1732','16556c','80f7d4'),4.13,.753,.183,.0,.96,.058)
  g.scatter(h-8.,.251,-.083,.741+.728*e,1.51+u*1.839,1.032,.801,3,73,76)

def rise(g,h):
 # Her upturned profile breaks free of the warm field. The crimson thread is the skyline.
 u=sat(h/18.)
 q=out(h/12.,3.58)
 s=sm(6.,18.,h)
 e=sm(12.,18.,h)**2
 key=shot(g,1,116+g.current-7987)
 a=.956-.736*q-.454*s
 z=curve(h,(0.,3.753,-.416),(6.,2.517,-.026),(9.,2.491,.052),(15.,3.553,.374),(18.,5.623,.991))
 x=.387-.154*q-.091*s-.047*e
 y=.098+.056*q-.041*s-.061*e
 pose=(x,y,z,a,E1)
 screen(g,'afterprint_dusk',run=(h*.062,-.5+.261*q+.098*s,-.412+.127*u,.207),
                  palette=(.0,.0,.0,.0))
 red=(WINE,'cb1b50','ffc46f')
 deep=('030b29','11354e','38e7dc')
 # Perspective from behind her arm. Silks fly off in the direction of the shoulder.
 run=(-1.364,.772-.78*q,-.603,.489-.781*q,.671,.278-.433*s,1.347,-.72+.741*u)
 brush(g,run,.066+.274*q,.014,deep,1.843+u*3.121,31.,depth=.004)
 run=(-1.223,.45-.631*q,-.826,-.213-.682*q,.619,-.071-.681*s,1.52,.214+.451*s)
 brush(g,run,.194-.115*u,.006,red,1.121+u*2.732,17.,depth=.002)
 # Backlit spray, rendered as individual petals without a branch.
 g.scatter(h+14.,-.257+.455*u,.32-.059*q,.631+.862*q,.517-.974*u,.911,.806,3,139,324)
 motes(g,7987.+h,7972,.907)
 portrait(g,key,pose,('0b1939','ff9a6e','ffedd2'),ex=.937+.065*q,life=.372+.434*q-.074*s,
      white=.926,highlights=(.842,-.67+1.364*q-.963*s,.89,.09*h),
      edge=(-.036+.028*q-.034*s,.011+.007*q,.0062,.837),
      poster=(.652-.485*q,.484,.644,.013))
 low=(-1.324,-.786+.483*q-.279*s,-.883,-.811+.052*q,.41,-.134-.493*s,1.68,.41-.081*q+.187*s)
 brush(g,low,.132-.061*q+.206*s,.006,('100e28','15344d','dd536e'),.967+u*2.31,15.,depth=.027)
 p=(-1.301,-.393+.381*q-.236*s,-.537,-.253+.017*q-.312*s,.52,-.463+.083*q,
     1.286,.361-.715*u)
 shuttle(g,p,('480726','fa1b4a','ffc381'),.0092+.031*e,.089,18,1.731+u*2.47,17.,.961,.944,.244,.767,.005,.77)
 g.scatter(h+7.,-.248+.28*u,.152,.624+1.17*q,.611-.913*u,1.027,.612,2,69,77)
 if h>9.:
  p=(-1.37,.162-.257*s,-.472,.87-.134*s,.467,.899-.339*s,1.481,-.526+.662*s)
  brush(g,p,.121+.172*e,.0065,('230e27','bb1541','ff8551'),2.783+u*3.811,114.,
        reach=sm(9.,18.,h),depth=.028)

def steal(g,h):
 # A single negative, same eye and direction of motion, on the first double hit.
 u=sat(h/9.)
 d=out(h/9.,3.51)
 key=shot(g,1,134+g.current-8005)
 a=-.236-.354*d+.081*u
 z=5.614+2.861*d+1.637*u
 pose=(.091-.136*d,.063-.078*d,z,a,E1)
 wash(g,('05091f','00314a',JADE),h*.12,u,-.3,.03,.583,.539)
 portrait(g,key,pose,('070c26','01a7ad','d8ffde'),
     ex=1.087,life=.021,white=.131,highlights=(.714,-1.015+1.99*u,.0,.099*h),
     edge=(.003,.003,.001,.296),poster=(.984,.0,-.551,.033))
 high=(-1.45,.32-.77*d,-.537,.62-.266*d,.531,.451+.326*d,1.29,.093-.62*d)
 brush(g,high,.142-.097*d,.01,('0a152e','0c4561','08c5bc'),.43+2.1*u,41.,depth=.007)
 low=(-1.412,-.314+.597*d,-.27,-.511+.133*u,.466,-.397+.413*d,1.63,-.272-.331*u)
 shuttle(g,low,('6b0f32','ef2850','ffa195'),.009,.076,18,2.11+u*2.17,16.,.952,.966,.593,
         .74,.005,.663)
 g.scatter(h+9.,.031,.01,.381+.944*d,.746-1.432*u,1.216,.713,2,96,111)
def grasp(g,h):
 # A clenched hand, with the chain in the supplied illustration standing in for the line.
 u=sat(h/9.)
 q=out(h/9.,3.241)
 key=shot(g,3,134+g.current-8014)
 a=.277-.48*q
 z=7.363-1.947*q-.553*u
 pose=(.327-.131*u,-.137+.224*q,z,a,(.807,.637))
 wash(g,(IN,WINE,RED),.089*h,u,-.23,.016,.874,.704)
 portrait(g,key,pose,('100a23','f53342','ffc783'),ex=1.052,life=.223,white=.833,
     highlights=(-.73,.681-1.073*u,.0,.12*h),edge=(.0,.0,.0,.0),poster=(.954,.0,.52,-.042))
 motes(g,8014.+h,8004,.881)
 trace=(-1.416,-.754+.481*u,-.418,.011+.282*q,.0,.352-.933*q,1.582,.063-.82*u)
 shuttle(g,trace,('381831','f84553','ffd6b1'),.013,.17,19,1.783+u*2.93,11.,
         .933,1.,.496,.846,.004,.689)
 g.scatter(11.+h,-.039,.01,.73+.92*q,.633-.88*u,.919,.702,3,99,942)
def drift(g,h):
 # Long descent between the two short replies. Her complete figure is visible before the dive.
 q=out(h/9.,3.18)
 s=sm(7.,18.,h)
 u=sat(h/18.)
 a=.643-.474*q-.281*u-.378*s
 key=shot(g,4,517+g.current-8023)
 z=curve(h,(0.,1.738,-.311),(6.,.872,-.033),(9.,.858,.028),(14.,1.442,.289),(18.,4.481,1.382))
 x=-.218+.186*q-.096*s
 y=.231+.047*q-.014*u-.243*s
 pose=(x,y,z,a,E4)
 wash(g,('2e0a32','e72245','ffa67c'),u*1.457,u,-.03,.053,.724,.956)
 # A diagonal current of connected petals gives way to white paper.
 for i,(xx,yy,spin,diam) in enumerate(((-.964,.318,-.19,.97),(.647,-.491,-.893,1.537),
      (.761,.469,-.73,.831),(-.779,-.391,.29,1.11),(.211,.603,-.166,.52),(-.49,.361,.476,.864))):
  px,py=shift(.496-.511*u-.156*s,(xx,yy))
  zz=1.68-.754*q+.652*s
  printBloom(g,px*zz,py*zz,diam*zz,spin-.511*u+.381*s,
         ('49103e','e2304c','fff6b2') if i%2 else ('740f32','f86957','fff7b2'),
         i*1.416,.927-.157*cos(h*.131+i),.151,.3 if i%2 else .0,.92,.005)
 for j,sn in enumerate((-1.,1.)):
  k=1.74*j
  lines=(1.423*sn,.381*sn-.521*s,.696*sn,-.581*sn+.294*q,
      -.73*sn,.526*sn-.227*u,-1.423*sn,-.67*sn+.441*u)
  shuttle(g,lines,('741634','ffd2ac','fffceb'),.004,.216,23,
         k+u*3.561,42.+j,.788,.996,.55,.474,.004,.711)
 g.scatter(h+32.,-.048,.032,.498+.841*q,.821-u,.683,.767,3,146,911)
 portrait(g,key,pose,('090922','151434','266076'),ex=1.046,life=.011+.226*s,
         white=.771,highlights=(.461,.409-1.127*s,.689,.111*h),
         edge=(-.011+.023*s,.013,.003,.5),poster=(.943,.0,.774,.076))
 top=(-1.432,-.416+.631*q-.611*s,-.621,-.759+.364*s,.357,-.46-.44*q+.314*s,
        1.4,.481-.324*q-.47*s)
 brush(g,top,.162-.143*q+.137*s,.0057,INKBRUSH,1.471+u*3.631,71.,depth=.017)
 g.scatter(h+11.,.11,-.027,.816+.33*q,.152+.778*u,1.263,.78,3,76,718)
def lookBack(g,h):
 # Return to the first eye, the dark silhouette resolving into the original drawing.
 u=sat(h/9.)
 q=out(h/9.,3.44)
 key=shot(g,4,535+g.current-8041)
 z=4.651+3.794*q+2.456*u
 pose=(-.131+.109*u,.012+.017*q,z,-.493+.377*q+.141*u,E4)
 wash(g,('030e21','081632',JADE),.067*h,u,-.4,.137,.8,.711)
 portrait(g,key,pose,('12102e','35bcb9','e9fdd3'),ex=.941+.029*q,life=.536+.232*q,white=.757,
    highlights=(-.33,.69-1.112*q,.72,.211*h),edge=(.02,.007,.004,.533),
    poster=(.724,.776,.604,.033))
 g.scatter(h+14.,-.041,.038,.392+1.447*q,.71+.723*u,.769,.51,1,101,264)
 curl=(-1.374,.321-.288*q,-.734,-.637+.027*u,.749,-.782+.326*q,1.231,.341-.141*u)
 brush(g,curl,.067+.045*u,.005,REDRAW,-.861+2.348*u,83.,depth=.023)
 thin=(-1.47,.12-.111*q,-.617,.784-.413*q,.743,.739-.277*q,1.416,-.392+.44*q)
 shuttle(g,thin,JADEBRUSH,.007,.076,17,2.73-.971*u,47.,.842,.997,.52,.491,.017,.57)
def flare(g,h):
 # A macro of the stamen becomes the afterimage, entirely within the same blossom mesh.
 u=sat(h/9.)
 q=out(h/10.,2.54)
 x=-.023-.144*(1.-q)+.003*u
 y=-.041+.158*(1.-q)+.018*u
 a=1.168-.528*q-.226*u
 z=3.816-.787*q-2.221*u*u*u
 pitch=.527-.192*q
 yaw=-.477+.187*q
 quiet(g,8050.+h,petal=False)
 g.scatter(13.+h,.0,.0,.712+.6*u,.911-.631*u,.964,.868,2,147,596)
 flower(g,8050.+h,x,y,z,a,pitch,yaw,lens=.081,focus=-.197,glow=1.126,veil=.087*(1.-q))

def paint(g,t):
 j=g.current
 if j<7879:breeze(g,t-7861.)
 elif j<7915:glance(g,t-7879.)
 elif j<7951:reach(g,t-7915.)
 elif j<7987:lift(g,t-7951.)
 elif j<8005:rise(g,t-7987.)
 elif j<8014:steal(g,t-8005.)
 elif j<8023:grasp(g,t-8014.)
 elif j<8041:drift(g,t-8023.)
 elif j<8050:lookBack(g,t-8041.)
 elif j<8059:flare(g,t-8050.)
 else:quiet(g,t)
