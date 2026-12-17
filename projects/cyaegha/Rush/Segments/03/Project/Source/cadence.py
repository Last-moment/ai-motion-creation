"""Return of the original engraved A numerals, now set in the fall of the folding fan."""
from vellum import *
from cut03 import sculpt
def shutter(j):return .324 if j<5792 else .324 if j<5827 else .223
def strike(t):
 k=max((n for n in [5701,5737,5773,5792,5803,5809,5827,5836] if n-.49<t),default=5701)
 return exp(-max(0.,t-k)/4.21)
def effect(j,p):
 e=strike(j)
 l=.081*e if j<5792 else .09*e if j<5812 else .046*e
 p.update(chem=(.19,.04+.023*e,.672+1.78*e,.064),color=(1.016,1.056,.989,0.),
           smear=(.006,.073,l,0.),burn=(.967,.845,.729,.026*e))
def pos(g,key,x,y,w,a,ref,dark,light,shadow,offset=.016,alpha=1.,cut=(0.,-2.,2.,.002),tilt=(0.,0.)):
 k=1.-g.a
 g.card(key,x+offset*(1.+.54*g.a),y-.012,w,angle=a,ref=ref,fx=2,hi=shadow,alpha=.964*alpha,blade=cut,tilt=tilt)
 g.card(key,x,y,w,angle=a,ref=ref,fx=1,lo=dark,hi=light,pat=(.462,.393,154.,.63),alpha=alpha,blade=cut,tilt=tilt)
def blossomInk(g,x,y,w,a,main='c32235',sub='0b1a27',mix0=.98):
 g.card('Local/folioBloom',x+.013,y-.013,w,angle=a,fx=2,hi=sub,alpha=mix0)
 g.card('Local/folioBloom',x,y,w,angle=a,fx=1,lo=sub,hi=main,pat=(.219,.178,161.,.29),alpha=mix0)
def print1(g,h,u,k,v):
 j=g.current
 tilt=-.113-.13*k+.43*u
 x=.62+.561*k-.389*u
 g.solid('092930',w=ratio,h=1.)
 g.card('field',.076,.04,2.33,angle=-.12+.194*u,fx=1,lo='070d19',hi='10515f',pat=(.536,.31,201.,.574),alpha=.74)
 g.card('Local/folioPlate',x+.206,.0,1.291+.263*k,angle=tilt,fx=2,hi='dd3044')
 g.card('Local/folioVein',x-.191,.08,1.661,angle=-.651+u,fx=2,hi='dba986',alpha=.883)
 g.card('Rosin/Lace',x-.038,.0,1.36+.511*k+.241*u,angle=-.662+u*.786,fx=2,hi='071623',alpha=.638)
 pos(g,('Motion/Saya4',426+j-5701),-.622+.241*u-.313*k,.105-.122*u,5.022-.617*u+.926*k,.126-.315*u-.118*k,(.361,.177),'070c19','70eadb','ce173f',.019)
 for i,(xx,yy,r) in enumerate(((.68,.16,.424),(.758,-.217,.342),(.436,-.165,.378),(.613,.448,.21),(.854,.553,.377))):
  X,Y=shift(tilt,((xx-.605)*(1+.32*k),yy))
  blossomInk(g,X+x-.019,Y,r*(1.+.23*k+.29*v),-.423+.741*i-u*(.617-.243*i),'ee5266' if i%2 else 'f8ccb0','340c22')
 glyph(g,'hairline',-.4+.19*u,.04,.621+.082*u,-.681*tilt,'a3eee2',.647,h=.47)
 focus(g,.0,.0,.953,'060f19',.882,1.6)
def print2(g,h,u,k,v):
 j=g.current
 g.solid('fce1c7',w=ratio,h=1.)
 g.card('Local/folioStem',-.046,-.087,2.329,angle=-.23-.523*u,fx=2,hi='c95449',alpha=.454)
 g.card('Local/folioVein',.016,-.107,2.12,angle=-.17+u,fx=2,hi='8b2941',alpha=.714)
 for sn in (-1.,1.):
  dx=.586+.251*k-.183*u+.431*v
  x=sn*dx;y=sn*(.076-.19*u)
  bg,fg=('842943','ffcda7') if sn>0 else ('0d2636','7fdbca')
  angle=.132+u*.24-.331*k+(pi if sn<0 else 0.)
  g.card('pixel',x,y,1.103+.231*u,1.103+.231*u,fx=4,tint=bg,aux=(1.,0.,0.,0.))
  glyph(g,'intaglio',x,y,1.367+.23*k,angle*.76+sn*.49*u,fg,.48)
  pos(g,('Motion/Saya1',36+j-5737 if sn<0 else 166+j-5737),x,y,2.156+.269*k+.467*u,angle,(.58,.341),bg,fg,'991631' if sn<0 else '077975',.019*sn,cut=(.041,.153 if sn>0 else -1.,1.24 if sn>0 else -.151,.002))
  blossomInk(g,x+sn*.214,y+sn*.309,.295+.144*k,.16+sn*u,'c72048','46102c')
 focus(g,0.,.0,.747,'f2c8a1',.878,1.713)
def print3(g,h,u,k,v):
 j=g.current
 g.solid('0d0d21',w=ratio,h=1.)
 w=2.037+.72*k+.619*u
 g.card('Local/folioBloom',-.019,.06,w,angle=-.17+.303*u,fx=2,hi='821632',alpha=.92)
 for i in [-1,0,1]:
  a=.011+.154*i-.18*k+.226*u-.15
  dx=i*(.62+.146*k+.41*v)
  d=abs(i)*.062
  fg='fcdfc5' if i<0 else 'da3946' if i==0 else '5dc2c3'
  z=.542 if i else .738
  g.card('pixel',dx,.0,z,1.749,angle=a,fx=2,hi='540e2c' if i else 'd0223d')
  X,Y=shift(a,(dx*.923,.053-.088*i-.115*u))
  # Draw the animated eye over three independent copper plates.
  g.card(('Motion/Saya3',68+j-5773+(i+1)*38),X,Y,2.826+.371*i+.711*k+.464*u,angle=a+.281*i,ref=(.706,.262),fx=1,lo='110e22',hi=fg,pat=(.42,.372,194.,.54),blade=(a,dx-z*.47,dx+z*.47,.001))
  glyph(g,'star',X+.163,Y+.261,.062+.043*k,-a,fg,.96,h=.127)
 g.card('Rosin/Lace',.0,.0,1.369+.291*u,angle=.227-u,fx=2,hi='ffc3ab',alpha=.531)
 focus(g,0.,0.,.934,'140c1e',.842,1.487)
def printA(g,t):
 j=g.current;i=(j-5701)//36
 h=t-5701-36*i
 z=36. if i!=2 else 19.
 u=sat(h/z);k=1.-out(h/10.,3.71);v=sm(z-7,z,h)**3
 (print1,print2,print3)[i](g,h,u,k,v)
 sculpt(g,t,i,h)
 for s in (-1.,1.):
  x=s*(.231+.137*k+.063*u)
  y=s*(.226+.042*sin(5.76*u+i))
  flashStar(g,x,y,.036+.071*k,'d3ffee' if s>0. else 'ff9b72',.786,.061+.21*i+u*.56)
def voice(g,t):
 j=g.current
 if j<5827:
  ix=(0 if j<5803 else 1 if j<5809 else 2)
  stem,w,cl,accent,s0,s1=[('here',1.261,'fee0cc','eb2244',5792,5803),('we',.752,'fff0e1','2fdedb',5803,5809),('go',.694,'78f3dd','d53751',5809,5827)][ix]
  u=slip(s0,s1,t);k=1-out(u*2.13,3.4);v=u**6
  sign=-1 if ix==1 else 1
  g.solid('150f1b' if ix<2 else '081420',w=ratio,h=1.)
  a=sign*(.117-.099*u-.213*k)
  x=sign*(-.291*k+.042*u+.58*v)
  z=w*(.986+.46*k-.103*u+.621*v)
  g.card(('Motion/Saya3',129+j-5792),-.18*(-1 if ix==1 else 1),.011,2.451+.32*ix+.272*u,angle=-a,ref=(.673,.28),fx=1,lo='060d15',hi='812135' if ix!=1 else '0b535d',pat=(.45,.439,172.,.76))
  for i in range(4):
   b=.314+i*1.571+.27*sign*u
   dx,dy=shift(b,(.547+.253*k+.547*v,.033))
   g.card('Local/folioVein',dx,dy,1.714,angle=b+.489,fx=2,hi=accent,alpha=.438)
  g.card('pixel',x,-.012,2.49,.352+.11*k,angle=a,fx=2,hi='080615',alpha=.733)
  for sg in [-1.,1.]:
   tx,ty=shift(a,(sg*(.277-.331*u),sg*(.195+.056*k)))
   g.card('pixel',tx,ty,2.37,.0026,angle=a,fx=2,hi=accent,alpha=.688)
   ex,ey=shift(a,(sg*(z*.66+.16*k),sg*(.195+.056*k)))
   glyph(g,'star',ex+x,ey,.037+.071*k,a,cl,.896,h=.018+.011*k)
  for dy,s in [(-.017,.986),(.017,1.046)]:txt(g,stem,x,dy,z*s,a,accent,.813)
  txt(g,stem,x,-.012,z,a,'0b0e18',1.)
  txt(g,stem,x,.0,z,a,cl,1.)
  for sn in (-1,1):
   dx,dy=shift(a,(z*.573*sn,0.))
   flashStar(g,x+dx,dy,.062+.117*k,accent if sn<0 else W,1.,a)
 else:
  # The last two ticks reverse the printing plates just before impact.
  h=t-5827;u=slip(5827.,5845.,t)
  warm=j<5836
  z=.716+.269*(1.-u)+.331*g.a
  low='0b0b1a' if warm else 'f6c9b3'
  high='5ce3df' if warm else '520c24'
  g.solid(low,w=ratio,h=1.)
  key=('Motion/Saya4',j-5827+322)
  ref=(.347,.247)
  x=.074-.094*u
  w=2.056-.674*out(u,5.)+.784*u**4
  ang=-.38+.31*u
  pos(g,key,x,-.139,w,ang,ref,low,high,'dd284f',.013)
  for sn in (-1,1):
   a=.37+u*.61+sn*1.571
   p=.668+.232*z-.467*sm(.576,.962,u)**1.35
   X,Y=shift(a,(p,0.))
   g.card('pixel',X+.382*cos(a),Y+.382*sin(a),2.002,2.813,angle=a,fx=2,hi=low)
   g.card('pixel',X-.619*cos(a),Y-.619*sin(a),.005,2.813,angle=a,fx=2,hi=high)
  if u>.68:flashStar(g,.006,.006,.027+.226*u**7,high,.99,ang)
def paint(g,t):
 if g.current<5792:printA(g,t)
 else:voice(g,t)
