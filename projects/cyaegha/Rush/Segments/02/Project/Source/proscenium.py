"""The empty theatre and a single actor trapped under its lights."""
from acrylic import *
from paradox import reel
def curtain(g,gap,lift,ang,phase,quality=1.,slide=.36):
 screen(g,'velour4',tex=(('pattern','Rosin/Lace'),),over=True,
        fly=(gap,quality,lift,ang),cab=(slide,phase,0.,.29))
def shutter(j):return .276 if j<2821 else .453
def effect(j,p):
 s=hit(j,2677,3.04)+hit(j,2713,3.)+hit(j,2749,3.5)+hit(j,2785,3.17)
 if j<2821:
  h=sm(2801,2821,j)**2
  p.update(chem=(.27,.123+.073*s,1.13+s*2.749,.041),color=(1.073,1.003,1.,0.),
    smear=(.067,.088,.138*s+.114*h,0.),
    burn=(.073,.0,.013,.411*hit(j,2677,2.36)))
 else:
  a=hit(j,2824,5.2);b=hit(j,2857,4.12);v=hit(j,2893,3.111)
  c=hit(j,2911,3.)+hit(j,2929,3.17)+hit(j,2947,3.08)
  p.update(chem=(.243,.146+.088*a+.083*b,1.26+a*1.57+b*2.+1.93*c,.046),
    color=(1.081,1.052,.992,0.),
    smear=(-.081,.149,.182*a+.115*b+.091*v+.072*c+.19*sm(2957,2965,j)**2,0.),
    burn=(1.,.92,.78,.163*b+.141*c))
def theatre(g,t):
 j=g.current;h=t-2677.;u=sat(h/144)
 k=1.-out(h/22.,4.);p=sm(2707,2717,t);w=sm(2743.,2753.,t);v=sm(2779.,2789.,t)
 tilt=-.12*k+.046*sin(u*5.7)+.067*p-.166*w+.128*v
 shift=sm(2794,2821,t)
 scale=1.038+.366*k+.037*p+.057*w-.086*v+.641*shift**3
 step=round(2*sm(2677,2686,j)+3*sm(2710,2717,j)+4*sm(2746,2753,j)+3*sm(2783,2788,j)+2*sm(2807,2816,j))
 g.sky(5)
 reel(g,t,'Opera',2677,step,scale,tilt,.011+.07*k,.013+.252*shift**4,.291)
 if j<=2696:
  curtain(g,-.043+1.453*out(h/19,2.12),.412,-.115+.241*k,.28+k)
 if j>=2798:
  close=sm(2798,2820.8,t)**1.29
  curtain(g,1.329*(1.-close)-.056,.317*shift,-.018-.105*(1.-close),u+.49*close)
def actor(g,t):
 j=g.current;h=t-2821.;u=sat(h/144.)
 open=out(h/39.,3.84)
 key=('Motion/Saya2',210+j-2821)
 # Fit the low source of light to the original floor, with an independent shoulder catch light.
 v=sm(2851.,2861.,t);w=sm(2879.,2895.,t);b=sm(2894.,2923.,t)
 g.sky(5,(0,.02))
 ang=.053-.11*v+.044*w
 bg=2.458+.754*(1.-open)+.271*v+1.391*w
 g.card(('Opera',157),-.017,-.069-.097*v-.142*w,bg,angle=ang,ref=(.501,.677),tint='e8cbdc',expo=.968,contrast=1.03)
 # Sunken escutcheon with the performer levitating at its centre.
 x=-.003-.146*open+.062*u+.061*v+.156*w
 y=.147-.086*open+.064*v-.067*w
 halo=.491+.631*open+.197*u+.279*v+1.31*w
 focus(g,-.027,y,halo*1.307,'120722',.783)
 g.card('Rosin/Lace',-.036,y+.085,halo,angle=.19-.841*u,fx=2,hi='e99f74',alpha=.619)
 glyph(g,'intaglio',x,y,.839+.311*u+1.69*w,-.53+u*.679,'6ef9f2',.746)
 glyph(g,'dust',x,y,1.91,.722-u*.35,'fff5ca',.83)
 glyph(g,'hairline',x,y-.021,1.344+.263*u+.598*w,.143-.552*u,'f67483',.897,h=.513+.1*u)
 g.scatter(h,.113,.027,.252+2.417*out(u*2.2),-.491*u,.716,.884,0,97,442)
 # The camera rolls through a three-quarter shot and rides her gaze.
 rot=.397*(1.-open)-.094+.243*u-.223*v+.133*w
 z=.843+.289*(1.-open)+.088*u+.471*v+1.453*w
 anchor=(.414,.155)
 py=.304-.013*sin(u*5.21)-.103*(1.-open)-.047*v-.157*w
 px=-.014-.074*open-.008*v+.164*w
 tilt=(-.047+.118*u,-.033)
 g.card(key,px+.012,py-.018,z*1.024,angle=rot-.014,tilt=tilt,ref=anchor,fx=2,hi='170f2a',alpha=.805)
 g.card(key,px-.004,py+.002,z*1.009,angle=rot+.004,tilt=tilt,ref=anchor,fx=2,hi='85f5f2',alpha=.863)
 g.card(key,px,py,z,angle=rot,tilt=tilt,ref=anchor,tint='fff5fe',contrast=1.084,sat=1.249,expo=.974)
 for sn in [-1,1]:
  x0=sn*(.831+.128*(1.-open)+.27*w+.139*v);y0=-.451+.09*sn-.165*v
  leaf(g,x0,y0,1.16+.21*w,.165-.413*sn+.278*u+(pi if sn>0 else 0.),ex=.664)
 g.scatter(h*1.31,-.04,.347,.079+1.568*out(u*3.74),-.841*u,1.329,.93,0,54,894)
 edge=-.052+open*.838+.136*v+.414*w
 curtain(g,edge,.267+.037*v,.107-.149*open+.227*v-.352*w,.38+u*1.244,.392,.624)
def encore(g,t):
 j=g.current;h=t-2893
 part=int((j-2893)//18);t0=2893+18*part
 q,w1,k=age(t,t0,18.)
 key=('Motion/Saya2',282+j-2893)
 u=h/72.;sn=-1 if part in (1,3) else 1
 # Printed snippets of the mouth and wrist come forward as the shouted phrase ascends.
 if part==0:actor(g,t)
 else:
  gold='f8e7c5';lemon='ffd393';rose='df3c54';petrol='032233'
  bg,inkP,soft=[(D,P,C),('2f1230','ec4963','ffc698'),('061527','74ded2','d8e9da'),('0b1427','ef4666','ffdfc1')][part]
  g.sky(5)
  x=.082*sn-.16*sn*q+.582*sn*w1
  size=[2.654,3.782,5.62,2.374][part]+1.367*w1+.251*q+.87*k
  pt=[(.418,.156),(.314,.141),(.412,.152),(.416,.174)][part]
  a=(.13-.161*sn+.513*sn*w1-.211*sn*q+.241*k)
  g.card('field',.137*sn,-.038,2.95,angle=a*.87,fx=1,lo=bg,hi=inkP,pat=(.376,.415,215.,.794))
  glyph(g,'glass',x-.17,.114,1.587+.23*q,.26+a,soft,.857)
  g.card('Rosin/Lace',.13,.156,1.2+1.188*w1,angle=a,fx=2,hi='d2dfd3',alpha=.83)
  g.card(key,x+.014,-.052,size,ref=pt,angle=a,fx=2,hi=inkP)
  g.card(key,x,.0,size,ref=pt,angle=a,fx=1,lo=bg,hi=soft,pat=(.49,.437,220.,.94))
  # Split the tonal layers on two moving diagonal baselines.
  for sy in [-1.,1.]:
   theta=.231*sn-.149*q-.51*sn*k
   c=sy*(.413+.32*w1-.05*q)
   dx,dy=shift(theta,(0.,c))
   stroke(g,dx,dy,3.41,theta,'080e1a',.344,.967)
   stroke(g,dx,dy,3.41,theta,inkP,.313,.756)
   blade=(-theta-pi*.5,c-.153,c+.153,.00042)
   g.card(key,x-sy*(.413-.444*q),-.026,size*.84,ref=pt,angle=a,fx=1,lo=bg,hi=inkP,blade=blade,pat=(.471,.384,247.,.698))
  if part==3:
   # Accelerating to the first red leaf.
   v=sm(2951.,2967.,t)
   for i in range(3):
    slash(g,v,.367+.07*i,('08091b','fbc7a1','e52b49')[i],-1.24-.127*i,1.11-.127*i,(.67,.436,.634)[i])
 if j<2911:
  v=sm(2896.,2912.,t)
  for s in (-1.,1.):
   phi=-.337+.243*q
   d=s*(1.217-.927*v)
   x,y=shift(phi,(d,.0))
   stroke(g,x,y,3.,phi+.5*pi,'d42d4b',.22)
   stroke(g,x,y,2.6,phi+.5*pi,'271337',.184)
   glyph(g,'dust',x,y,1.64,phi,'e9ae72',.731)
def paint(g,t):
 if g.current<2821:theatre(g,t)
 elif g.current<2893:actor(g,t)
 else:encore(g,t)
