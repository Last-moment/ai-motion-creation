"""Cyaegha / USAO. F5269:5701. An edition of pressed specimens.
Vector dies are drawn by folio.cjs. Local deformations affect the entire physical
sheet, printed outlines and edge cuts together. Every photograph runs at 60 Hz.
"""
from acrylic import *
START,END=5269,5701
ASPECT=5./7.
D='070a17'; INK='0d1726'; JADE='113b44'; BLUE='0a5660'; LAG='13938d'
CREAM='fff1d7'; PEARL='fffbec'; MIST='b8f6e7'; SILK='6adde0'
VERM='f82e4a'; CAD='e3233d'; WINE='69132e'; VEL='300e27'; PINK='ffa688'; GOLD='ffa971'
# stock / key / highlight / second colour
CR=(CAD,INK,MIST,'ffda9b')
BL=(BLUE,D,PEARL,VERM)
PE=(CREAM,INK,'6ad3cd',CAD)
WT=('f2e7ca',INK,PEARL,VERM)
BK=(INK,'101122','f7e7d0','ec364f')
GY=(JADE,D,MIST,PINK)
RD=(VEL,INK,'ff9a81','69ece7')
IV=(CREAM,INK,'ffb8ae','117878')
HUNT=(INK,BLUE,PEARL,CAD)
BLOOD=(WINE,VEL,PINK,VERM)
GOLDEN=(GOLD,VEL,PEARL,'ea4848')
AU=(D,JADE,PEARL,'d9903f')
EYE4=(.366,.162)
EYE3=(.721,.269)
HAND3=(.389,.173)
FLOWER2=(.372,.145)
EYE2=(.417,.163)
EYE1=(.6,.328)
def feed(g,i):
 j=g.current-START
 frame={1:j-137,2:j-58,3:j-44,4:j+117}[i]
 return ('Motion/Saya'+str(i),min({1:239,2:479,3:239,4:599}[i],max(0,frame)))
def timecurve(h,start,length,pow=3.):
 return out((h-start)/length,pow)
def trail(t,w=6.):return math.exp(-max(.0,t)/w)
def rise(v,a=3.):return sat(v)**a
def glide(h,*keys):return curve(h,*keys)
def rot2(x,y,a):
 return x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)
def sheet(g,media,at,ori=(0.,0.,0.,0.),sight=(.5,.5,1.,.0),xy=(0.,.0),
          colors=CR,shift=(.0,.0),rel=.0,living=.0,sweep=0.,shading=.35,
          phase=.0,axis=0.,art='Plate',dof=1.,strength=.028,
          kind=0.,opacity=1.,shadow=.0):
 x,y,s=at
 if s<.0005 or opacity<.001:return
 if art!='Plate' and art!='Stem' and (abs(x)>.99+s*.8 or abs(y)>.61+s*.8):return
 k='folio_print'
 pr=mount(g,k,'folio_f','folio_v')
 a=ASPECT if art=='Plate' else 1060/955 if art=='Stem' else 1.
 tex=(('photo',media),('atlas','Local/folio'+art),('etch','Local/folioVein'))
 for j,(key,src) in enumerate(tex):
  g.get(src).use(j);uniforms(pr,**{key:j})
 uniforms(pr,F=g.f,amp=g.a,jitter=g.jitter,press=(axis,dof,g.pupil[0]*strength,g.pupil[1]*strength),position=(x,y,s*a,s),attitude=ori,
          sight=sight,reg=(*xy,rel,living),process=(*shift,sweep,0.),
          form=(kind,opacity,phase,shading),
          paper=vcol(colors[0]),deep=vcol(colors[1]),light=vcol(colors[2]),spot=vcol(colors[3]))
 g.c.enable_only(gl.BLEND)
 g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 if shadow>.0:
  uniforms(pr,form=(2.,opacity*shadow,phase,.0),
     position=(x+.039*s,y-.083*s,s*a,s),press=(axis,.41,g.pupil[0]*.12,g.pupil[1]*.12))
  g.rect[k].render(vertices=32*36*6)
  uniforms(pr,form=(kind,opacity,phase,shading),position=(x,y,s*a,s),
      press=(axis,dof,g.pupil[0]*strength,g.pupil[1]*strength))
 g.rect[k].render(vertices=32*36*6)
def emblem(g,x,y,s,a,cols=CR,phase=0.,art='Bloom',dof=.881,alpha=1.,depth=.0,slant=.0,pitch=.0,bend=.24,shadow=0.):
 sheet(g,'pixel',(x,y,s),(a,slant,pitch,bend),colors=cols,phase=phase,
       art=art,dof=dof,strength=.028+depth,kind=1.,opacity=alpha,shadow=shadow)
def verso(g,x,y,s,roll,yaw,pitch,curl,c=BK,phase=0.,dof=1.,axis=.1,opacity=1.,shadow=.23,blank=False):
 sheet(g,'Local/folioBloom',(x,y,s),(roll,yaw,pitch,curl),colors=c,phase=phase,
      dof=dof,strength=.057,kind=4. if blank else 3.,axis=axis,opacity=opacity,shadow=shadow)
def table(g,c1=VEL,c2=WINE,thread=PINK,x=.0,y=.0,z=1.,a=0.,shimmer=.0,dark=.28,alpha=.5):
 screen(g,'folio_field',tex=(('swatch','Local/folioBloom'),('flourish','Local/folioVein')),
   table=(x,y,shimmer,shimmer),turn=(a,z,alpha,dark),
   shade1=vcol(c1),shade2=vcol(c2),shadow=vcol(thread))
def tint(A,B,f):return tuple(mx(vcol(a),vcol(b),f) for a,b in zip(A,B))
def lensPulse(t,start):
 h=t-start
 return max(decay(h,3.3),decay(h-27.,4.2),decay(h-54.,4.1),decay(h-63.,3.5)*.71)
def strike(t):
 h=t-START+.458
 if h<288:return lensPulse(h%72.,0.)
 return max(decay(h%18.,4.9),decay(h%9.,2.21)*(.473 if h<360. else .88))
def shutter(j):return .362 if j<5557 else .293
def effect(j,p):
 phase=(j-START)%72;step=(j-START)//72;pop=strike(j-.32)
 strong=hit(j,5269,3.76)*.12+hit(j,5341,5.71)*.77+hit(j,5413,3.65)+hit(j,5485,5.4)+hit(j,5557,4.2)+hit(j,5629,4.83)
 transition=.183*sm(58.,72.,phase)**4 if step in (0,1,2) else .0
 p.update(chem=(.103,.053+.06*pop,.66+.79*pop,.051),
    color=(1.049,1.084,1.045,.0),smear=(.0,.0,(.047*pop+.076*strong+transition)*(.20+.80*sm(5269.,5273.,j)),.0),
    burn=(1.,.96,.85,.072*strong))

def history(g,h):
 # The enamel miniature catches on a copper plate. It leaves the relief as three inks.
 u=sat(h/72.);start=sm(0.,8.,h);outer=sm(3.,26.,h)
 snap=timecurve(h,27.,17.,3.8)
 depart=timecurve(h,54.,18.,1.72)
 dip=sm(48.,55.,h)
 push=rise((h-59)/13.,2.74)
 pivot=sm(51.,72.,h)
 reg=.087*sin(start*pi)+.009*outer+.093*(1.-snap)*sm(21.,28.,h)-.176*dip*depart
 a=glide(h,(0,.0,.0),(23,-.203,-.005),(36,.196,.014),(51,.23,-.002),(72,-.634,-.061))
 z=glide(h,(0,3.17,.0),(10,2.21,-.122),(26,1.35,-.015),(40,.93,-.003),(53,1.022,.023),(64,1.67,.093),(72,2.97,.25))
 x=.16-.43*outer+.141*snap+.257*dip-1.28*push
 y=.03-.106*start+.167*snap-.089*u+.17*pivot
 v=.49*sin(outer*pi-.0)+.368*snap-.424*dip-1.36*pivot
 tilt=.138*sin(u*5.)-.2*snap+.397*pivot
 curl=.271*outer-.516*snap+.79*dip-1.24*pivot
 cold=sm(25.,43.,h)
 table(g,INK,JADE,GOLD,.133-.59*u,-.212+.14*u,z*1.14,.21-.381*u,-1.+u*1.83,.39,.47)
 # The paper fan lies under the image. Its ornate reverses catch light laterally.
 for i in (-2,2,-1,1):
  k=abs(i);sn=1 if i>0 else -1
  tt=snap*.8+.2*outer
  dx=sn*(.311+.115*k+.271*tt+.04*u)
  uy=-.129*k**1.58+.17*u+.212*pivot
  xx,yy=rot2(dx*z,uy,a*.836)
  angle=a-.342*sn*k*(.69+.631*tt)+.321*depart
  xx+=.821*sn*depart-.326*pivot
  extra=.1*sn*cos(5.2*u+1.4*k)
  verso(g,x+xx,y+yy,z*(.912-.051*k),angle,v*.71+extra,tilt+.055*k*sn,-.476*sn,
        [BK,BL,IV,WT][i+2 if i<0 else i+1],phase=-.761+2.2*u,dof=.831+.022*k,axis=a+.43)
 # First helical stencil, seen almost edge on at the attack.
 key=feed(g,4)
 ctr=.001+.008*sm(11.,18.,h)
 optic=.0-.101*outer-.092*snap+.071*dip
 strength=1.514+.414*start+.716*outer+.317*snap-.723*dip+.49*depart
 colors=tint(CR,PE,sm(24.,31.,h))
 sheet(g,key,(x,y,z),(a,v,tilt,curl),(*EYE4,strength,.0),xy=(ctr,optic),
       colors=colors,shift=(reg,-reg*.276),rel=.641,living=.139+.181*outer,
       sweep=-.41+1.112*u,phase=-1.25+2.82*u,axis=.321+u,shadow=.453)
 # Large foreground plate moves with the tray. Its impression remains on the backing.
 X=.53-.017*outer+.413*pivot+.89*push+.216*(1.-start)
 Y=-.336+.145*outer-.081*snap-.381*pivot
 if h>1.:
  emblem(g,X+.566*(1.-outer),Y-.23*(1.-outer),.667+.088*u+.716*depart,
       -.812+.668*u, tint(BK,PE,cold),.561-1.931*u,'Stem',.863,alpha=sm(1.,16.,h),depth=.034,slant=-.37+.415*snap,bend=-.428,shadow=.25)
  emblem(g,-.896-.579*(1.-outer)-.324*pivot,.499-.21*u,.417+.37*outer,
       2.519+.72*u,BLOOD,-.91+1.54*u,'Stem',.739,alpha=sm(1.,17.,h),depth=.031,slant=.44,bend=.616)
 if h>=50.:
  # Back of the next sheet catches the same sweep direction.
  rot=1.56*(1.-depart)-.112
  X1=1.484-1.437*depart;Y1=-.31+.32*depart
  verso(g,X1,Y1,.879+1.03*depart+.637*push,-.629+.384*depart,rot,.1,.348,BK,phase=.17+.411*pivot,shadow=.203)

def fingertip(g,h):
 # A gilt print pin held just above the paper. The fingertip catches it.
 u=sat(h/72.)
 open=timecurve(h,0.,17.,3.15)
 arrive=timecurve(h,27.,16.,4.43);recede=sm(46.,56.,h)
 cut=timecurve(h,54.,17.,3.11)
 lens=rise((h-60)/12.,3.16)
 bloom=sm(13.,36.,h)
 spark=trail(h-27.,5.)*sm(20.,27.,h)
 roll=-.245-.301*open+.293*arrive+.16*u+.112*cut
 scale=glide(h,(0,3.151,-.136),(17,1.797,-.019),(26,1.669,.011),(37,1.944,.015),(51,2.201,.021),(63,2.718,.048),(72,3.92,.24))
 morph=sm(2.,15.,h);trip=sm(51.,64.,h)
 dy=.379-.441*open+.063*arrive-.089*trip
 y=-.22+.153*open+.147*arrive-.08*cut
 yaw=.17+.364*open-.284*arrive-.231*cut
 pitch=-.322*open+.116*arrive+.206*trip
 bend=.651*open-.527*arrive-.17*cut
 x=.261-.433*open+.368*arrive-.243*trip-.084*lens
 table(g,WINE,CAD,CREAM,-.36+.371*u,.152*u,1.308+.17*u,-.61+.43*u,-.31+.61*u,.283,.47)
 for sn in (-1.,1.):
  for i in (1,0):
   t=sn*(.827+.317*i+.28*cut-.072*arrive)
   ax,ay=rot2(t,.32*sn-.343*i,roll-.093)
   verso(g,x*.43+ax,y*.53+ay,1.414+i*.689+.141*u,
         roll+.311*sn-.211*i,.31*sn-.08*u,.129*sn,.712*sn,BL if sn<0 else BK,
         phase=-.413+1.868*u,dof=.816-.118*i)
 # The hand reaches across the seam. The second ink resolves at the syncopation.
 key=feed(g,3)
 tx=.437+.141*arrive+.133*trip+.011*lens
 ty=.203+.019*arrive+.032*trip+.015*lens
 w=1.59-.407*open+.061*arrive+.169*cut+.316*lens
 reg=.023*trail(h,11.)+.087*spark+.021*cut
 grade=tint(IV,BL,bloom)
 sheet(g,key,(x,y,scale),(roll,yaw,pitch,bend),(tx,ty,w,.948-.413*arrive-.291*cut),
        xy=(.0,-.04*open+.062*arrive-.017*cut),colors=grade,
        shift=(-.891*reg,reg*.514),rel=.908,living=.184+.157*arrive,
        sweep=-.643+1.218*u,phase=-1.11+1.87*u,axis=-.813+.37*u,shadow=.451)
 # Engraved flower pins move across the reach. Their shadows remain under the metal.
 bx=.046-.179*open-.047*arrive-.492*cut-.971*lens
 by=.012+.141*open+.034*arrive+.157*cut+.527*lens
 width=1.084-.874*open+.045*arrive+.196*cut+.811*lens
 ang=.219-1.24*open-.624*u-.944*cut
 if h<16.:
  verso(g,.046-.686*open,.01-.23*open,2.544-.968*open,-.245-.914*open,
        -.112-1.352*open,.1+.751*open,.348+.332*open,
        BK,phase=.571+.871*open,opacity=1.-sm(6.,14.,h),shadow=.137,blank=True)
 emblem(g,bx,by,width,ang,BK,-.44+u*1.36,'Bloom',.957,.962,.012,
        slant=.518*open-.488*arrive+.762*cut,pitch=-.378*open+.562*arrive,shadow=.529)
 if h<69.:
  emblem(g,.989+.63*(1.-open)-.072*arrive+.741*cut,-.591+.139*open-.159*u,
         .931+.231*u,-1.427+.241*open+.349*u,BK,.214+1.34*u,
         'Stem',.692,1.,.047,slant=.64*open-.41*arrive,bend=.734)
 if h>25.:
  h1=h-27.
  stp=sm(25.,44.,h)
  px=-1.22+.318*stp-.491*cut
  emblem(g,px,.37-.391*stp,.621+.213*stp,-.842+.931*stp,PE,-.614+1.427*u,
       'Stem',.816,.981,.052,slant=.34*arrive,bend=-.521)
 
def eyeprint(g,h):
 # Synchronized iris match. Separate acetate impressions snap closed and lift in a single sweep.
 u=sat(h/72.)
 cue=timecurve(h,.0,22.,4.)
 hinge=timecurve(h,27.,18.,4.24)
 drop=sm(19.,32.,h)
 echo=sm(37.,59.,h)
 sprint=sm(54.,73.,h)
 finish=timecurve(h,55.,18.,3.)
 ang=glide(h,(0.,-.072,-.021),(24.,-.41,.0),(40.,.289,.011),(54.,.302,.0),(72.,.763,.06))
 z=glide(h,(0.,3.633,-.127),(14.,2.298,-.029),(27.,2.021,-.026),(37.,1.317,-.031),(53.,1.113,-.014),(67.,.801,-.061),(72.,.151,-.176))
 x=-.06+.235*cue-.553*hinge+.251*sprint
 y=-.024-.024*cue+.072*hinge+.033*echo-.177*sprint
 yaw=-.313*cue+.378*hinge+.48*echo-.717*finish
 bend=.282*cue+.117*hinge-.511*echo+.874*finish
 pitch=.214*cue-.451*hinge+.562*echo-.821*finish
 table(g,INK,BLUE,MIST,.121-.22*u,-.073*u,1.41-.236*u,ang*.776,-.64+u*1.482,.371,.3)
 # The print's registration shadows become two gilt backs and slip past the viewer.
 fan=timecurve(h,20.,28.,3.)
 for sign in (1.,-1.):
  slide=.29*cue+.296*fan+.191*hinge+.281*echo
  sx,sy=rot2(slide*sign,.06-.13*fan-.17*echo,ang)
  px=x+sx+.317*finish
  py=y+sy-.681*finish*sign
  a=ang+sign*(.602*fan+.326*echo)-.202*sprint
  verso(g,px,py,z*(.916-.137*echo)+.237*sprint,a,yaw+.16*sign,pitch-.12*sign,bend,
        BK if sign>0 else BL,phase=-.114+.48*cue+.713*hinge,dof=.874,axis=a+.217)
 # Single inked contact rotates into the uncovered eye; portrait never changes proportion.
 key=feed(g,2)
 w=2.67-.574*cue-.533*hinge-.17*echo
 shx=-.041*cue+.024*hinge-.042*echo
 shy=.037*cue-.174*hinge-.143*echo
 focus=.109*sm(5.,23.,h)-.107*hinge+.044*echo
 spots=tint(PE,RD,drop)
 reg=.122*drop*(1.-hinge)+.023*echo
 for i in (1,-1):
  if h<5 or h>65:continue
  sx,sy=rot2(i*focus*z*1.12,-i*focus*z*.363,ang)
  sheet(g,key,(x+sx,y+sy,z),(ang+i*.065*focus,yaw,pitch,bend),
     (*EYE2,w,-.273*cue+.127*hinge),xy=(shx,shy),
     colors=BL if i<0 else CR,shift=(reg,.03),rel=.74,living=.036,
     sweep=.411-u*1.17,phase=-.84+1.72*u,axis=ang+.184,
     opacity=.911*sm(5.,13.,h)*(1.-sm(52.,65.,h)))
 sheet(g,key,(x,y,z),(ang,yaw,pitch,bend),(*EYE2,w,-.273*cue+.127*hinge),
       xy=(shx,shy),colors=spots,
       shift=(-.814*reg-.034*cue+.028*hinge,.23*reg),
       rel=.91,living=.139+.337*hinge+.421*echo,
       sweep=.411-u*1.17,phase=-.84+1.72*u,axis=ang+.184,shadow=.416)
 # A clutch of impressions crosses the threshold. One stem occludes the turn only at the far edge.
 if h>7:
  y0=1.-sm(7.,23.,h)
  emblem(g,.686+.662*y0-.409*hinge+.612*finish,-.487-.193*cue+.433*hinge+.136*echo-.891*finish,
        .871+.112*hinge+.137*echo+.7*finish,-.711+.948*u,PE,-.874+1.77*u,
        'Stem',.888,sm(7.,13.,h),.022,slant=.614-.677*hinge,bend=-.472,shadow=.19)
  emblem(g,-.868-.424*y0+.131*hinge-.661*finish,.402+.176*cue-.072*hinge+.483*finish,
        .618+.12*hinge+.41*finish,-1.838-.834*u,BK,.77-1.464*u,
        'Stem',.799,sm(7.,13.,h),.041,slant=.713-.517*hinge,bend=-.662)

def deck(g,h):
 # The pages fly free of the spindle. A cut-out from the physical print lifts into an animated pose.
 u=sat(h/72.)
 fan=timecurve(h,.0,27.,3.2)
 lift=timecurve(h,27.,23.,3.14)
 climb=sm(46.,59.,h)
 leave=timecurve(h,54.,18.,2.94)
 finish=rise((h-59)/13.,3.12)
 cam=glide(h,(0.,.192,.053),(18.,.986,.016),(27.,1.067,.022),(41.,1.255,.008),(54.,1.36,.005),(65.,2.52,.182),(72.,5.151,.641))
 spiral=glide(h,(0.,1.16,-.114),(16.,.147,-.024),(28.,-.064,-.036),(41.,-.592,-.011),(54.,-.653,.01),(66.,.215,.085),(72.,1.343,.241))
 x=-.056+.224*fan-.413*lift+.347*leave
 y=-.15+.174*fan-.052*lift+.062*leave
 table(g,JADE,INK,PINK,.124-.17*fan,.229-.244*fan,.977+.516*lift+.764*leave,spiral*.66,-.77+u*1.651,.414,.388)
 hearts=[]
 for i in range(13):
  seed=(.5+.5*sin(i*10.7608))
  f=sm(i*.52,13.+i*.72,h)
  v=i/12.
  k=1.16+3.37*v
  theta=spiral*.87+(-.4+4.921*v)
  spin=1.9*leave*(v-.5)+.087*sin(8.4*u+2.9*i)
  r=.079+k*.18*f+.192*(1.-fan)+.491*lift+.161*climb+.791*leave
  R=.338+.54*f+.119*lift+.232*leave
  px=R*r*cos(theta)
  py=R*r*sin(theta)*(.734-.17*sin(2.1*u))
  if i%2==1:py+=.174*lift;px-=.28*lift
  dist=1.+.281*sin(theta)+.076*cos(3.0*i+.097*h)
  px/=dist;py/=dist
  z=.639*(.646+.147*seed+.307*fan+.194*climb)/dist
  yaw=-.631+.536*f+.264*lift+.711*leave+seed*.47
  pitch=.221*sin(theta*1.37)+.411*(1.-fan)+.63*lift*(v-.5)
  roll=theta-1.452+spin
  bend=.496+.076*seed-.21*fan
  hearts.append((r,i,x+.923*px*cam,y+py*cam,z*cam,roll,yaw,pitch,bend,1.44-1./dist))
 for r,i,cx,cy,z,a,b,c,m,k in sorted(hearts,key=lambda a:a[1],reverse=True):
  if abs(cx)>1.39+z*.56 or abs(cy)>.92+z*.51:continue
  col=[BL,BK,CR,PE,GOLDEN,IV,BL,PE,CR,BK,WT,BL,RD][i]
  if i%4==0:
   sheet(g,feed(g,4),(cx,cy,z),(a,b,c,m),(*EYE4,2.884,.048),
         xy=(.031,-.212),colors=col,shift=(-.014,.0),rel=.72,living=.184,
         sweep=.31-.87*u,phase=-.944+1.771*u+.073*i,axis=.07*i,
         shadow=.457,dof=1.-.237*k,strength=.038)
  else:
   verso(g,cx,cy,z,a,b,c,m,col,phase=.17*i+1.552*u,dof=1.-.237*k,axis=.071*i,shadow=.413)
 # Fold the frontmost print backward; the registration image escapes the paper.
 key=feed(g,2)
 px=x-.136*fan+.092*leave
 py=y+.023*fan-.043*lift
 z=cam*(.964-.132*lift-.357*leave)
 angle=spiral*.741+.154*lift
 if h<57:
  spin=-.236*fan-.794*lift-.958*climb
  flex=-.47+.318*fan+1.648*lift
  sheet(g,key,(px-.252*lift-.368*climb,py-.212*lift-.619*climb,z),
        (angle-.427*lift,spin,.544*(1.-fan)-.086*fan+.497*lift,flex),
        (.442,.319,1.27,.0),colors=WT,shift=(-.014,.003),living=.469-.266*lift,
        sweep=.432-.921*u,phase=-.861+1.568*u,axis=-.317,shadow=.48,opacity=1.-sm(42.,57.,h))
 if h>=22.5:
  reveal=sm(22.,31.,h)
  sx=px+.114*lift-.161*leave
  sy=py-.028*lift-.073*climb-.11*leave-.14*finish
  view=cam*(1.186+.036*lift+.541*leave)
  ang=angle+.213*lift-.269*leave
  ref=(.442-.028*lift,.319+.021*lift-.092*leave-.073*finish)
  for d,c in ((.843,CAD),(-.657,'64f7dd')):
   off=.009+.067*(1.-lift)+.089*leave
   g.card(key,sx+d*off,sy-.036*lift-.48*d*off,view,angle=ang,ref=ref,fx=2,hi=c,alpha=.877*reveal)
  g.card(key,sx,sy,view,angle=ang,ref=ref,contrast=1.087,sat=1.176,alpha=reveal)
  for i in range(3):
   a=1.414*i-.341+ang
   rx=sx+(.413+.04*i+.176*lift+.34*leave)*cos(a)
   ry=sy+(.512-.18*lift+.34*leave)*sin(a)
   emblem(g,rx,ry,.141+.047*i+.22*leave,a+u*2.,BK,.943-1.919*u,
         'Bloom',.861,reveal,.012,slant=.563*sin(i*2.75+u*11.),bend=.38)
  g.scatter(h-23.,sx,sy,.007+1.536*lift+.771*leave,-.82+.73*lift+.49*leave,.741,.847*reveal,0,109,773)
 # A near pair of leaves slips behind the lens as the camera clears the cards.
 for sign in (-1.,1.):
  v=1.119-.146*sin(pi*u)+.587*lift+.726*leave
  fx=sign*(v+.267*(1.-fan))
  fy=sign*(.641-.261*fan+.274*lift)
  verso(g,fx,fy,.826+.441*fan+.332*lift,spiral*.744+.922*sign,
        sign*(.863-.333*fan),.23*sign,.633*sign,BL if sign<0. else BK,
        phase=.211-1.613*u,dof=.427,axis=-.637,shadow=.18)

def fanpiece(g,h):
 # Ink separates along thirty-six independently lit pleats. They slip the hinge on the roll.
 u=sat(h/144.)
 inner=timecurve(h,0.,22.,4.22)
 halves=timecurve(h,18.,19.,3.3)
 second=timecurve(h,36.,23.,3.7)
 firstclose=timecurve(h,55.,18.,3.2)
 middle=timecurve(h,72.,23.,3.76)
 turn=timecurve(h,90.,21.,3.618)
 release=sm(119.,147.,h)
 shift=sm(123.,141.,h)
 rewind=sm(136.,144.,h)
 pulse=strike(h+5557.)
 b=sin(.886+h*.027)
 # Place the hinge far below the wafer on the first shot.
 scale=glide(h,(0,3.137,-.138),(15,2.183,-.015),(32,2.214,-.014),(50,1.674,-.023),
            (54,1.539,-.029),(72,.945,-.018),(86,.891,-.003),
            (103,.981,.013),(116,1.093,.014),(130,.996,-.018),(144,.486,-.061))
 yaw=.281*inner-.622*second+.491*middle+.35*release
 pitch=.083*inner-.095*halves-.122*firstclose+.187*turn+.324*release
 turn0=glide(h,(0,.518,-.052),(18,-.027,-.005),(36,-.195,-.004),(54,.136,.013),(72,.226,-.005),(90,-.206,-.012),
              (108,-.284,.006),(126,.019,.022),(144,.894,.132))
 X=sat((h-46.)/28.)
 ang=2.702-.079*inner-.083*halves+.088*second-.18*firstclose+.227*middle-.069*turn-.182*release
 dx,dy=rot2(.079-.102*inner-.044*second+.166*middle,.669-.158*X+.032*turn,turn0)
 x=-scale*dx-.093+.131*(1.-sm(0.,10.,h))+.301*inner-.24*halves-.113*second+.219*middle+.527*release
 y=-scale*dy-.024+.198*(1.-sm(0.,10.,h))+.119*inner-.10*halves+.031*second-.111*firstclose+.045*middle+.022*turn+.202*release
 shade=sm(43.,67.,h)
 table(g,mx(vcol(VEL),vcol(D),shade),
    mx(vcol(CAD),vcol(JADE),shade),GOLD,.34-.571*u,-.202+.639*u,
    1.743+.342*second+.531*release,-.131+.718*u+.61*release,-.91+1.93*u,.479,.329-.24*rewind)
 # Extra tails of the same cut paper pass behind the screen.
 for sign in (-1.,1.):
  d=.497+.448*(1.-shade)+.153*b+.623*shift
  k=.706+shade*.281+.283*turn
  verso(g,x*.283+sign*d,y*.077+sign*(.413-.256*shade+.527*release),k,
        .917*sign+.861*u-.351*middle,.264*sign-.324+.63*release,.177*sign,.613,
        BL if sign>0 else BK,phase=.217+2.619*u,dof=.687,axis=-.713*sign,opacity=sm(11.,39.,h)*(1.-shift))
  if h>42.:
   emblem(g,.044+x*.127+sign*(.93+.594*shift),-.564+.085*turn-.227*release,
         .923+.144*turn,-1.226*sign-.61*u,BK,-1.119+2.031*u,'Stem',.71,
        sm(42.,68.,h)*(1.-shift),.057,slant=.311*sign,bend=-.418*sign)
 # A hand catches the last coloured impression of the face.
 p=mount(g,'folio_fan','folio_fan_f','folio_fan_v')
 n=int(g.current-5557)
 key=('Motion/Saya1',75+n)
 for i,(keyName,source) in enumerate([('photo',key),('stem','Local/folioStem'),('veins','Local/folioVein')]):
  g.get(source).use(i);uniforms(p,**{keyName:i})
 c=tint(BL,PE,sm(14.,25.,h))
 c=tint(c,BK,sm(45.,68.,h))
 c=tint(c,CR,sm(85.,104.,h))
 reg=.076*pulse+.042*sm(35.,60.,h)*(1.-middle)+.001
 width=1.913-.913*inner+.033*second+.088*firstclose-.269*middle+.062*turn
 photoAngle=.481-.321*inner-.518*second+.447*middle
 ax=.017+.047*halves+.064*second-.051*turn
 ay=-.663-.044*inner+.013*halves-.011*firstclose-.021*turn
 uniforms(p,F=g.f,amp=g.a,jitter=g.jitter,place=(x,y,scale,turn0),
          folds=(ang,pitch,yaw,release),fly=(3.8*u,pulse,g.pupil[0]*.028,g.pupil[1]*.028),
          print=(reg,-.874+2.22*u,-.341+1.743*u,1.-rewind),
          portrait=(*EYE1,width,photoAngle),plate=(ax,ay,.273+.214*middle+.116*turn,0.),
          paper=vcol(c[0]),night=vcol(c[1]),spot=vcol(c[3]),shadow=vcol(c[2]))
 g.c.enable_only(gl.DEPTH_TEST|gl.BLEND)
 g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 g.rect['folio_fan'].render(vertices=36*6)
 if h>63.:
  emblem(g,x,y,.137*scale,turn0+u*.713,BK,.73-u*1.3,
      'Bloom',.943,sm(64.,74.,h)*(1.-sm(119.,133.,h)),shadow=.088)
 if h>72.:
  g.scatter(h-72.,x,y,.06+1.66*middle+.831*turn,.661+u*1.213,.592,.592*(1.-rewind),0,113,457)
def paint(g,t):
 k=min(4,int((g.current-START)//72))
 (history,fingertip,eyeprint,deck,fanpiece)[k](g,t-START-k*72.)
