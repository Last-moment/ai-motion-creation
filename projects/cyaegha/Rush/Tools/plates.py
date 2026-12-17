"""2D and spatial collage for the 200 bpm opening."""
from world import *
W='fff2e1';D='0d0c20';C='5deddf';P='f49b9b';S='d92d46'
def paper(k):return 'Press/'+k
def glyph(g,k,x,y,w,angle=0,col=W,alpha=1.,**kw):
 g.card(paper(k),x,y,w,angle=angle,alpha=alpha,fx=2,hi=col,**kw)
def txt(g,k,x,y,w,angle=0,col=W,alpha=1.,**kw):glyph(g,k,x,y,w,angle,col,alpha,**kw)
def slip(a,b,f):return sat((f-a)/(b-a))
def ring(g,x,y,w,a,col=W,s=.58):
 glyph(g,'glass',x,y,w,a,col,s)
def castle(g,t):
 j=g.current;u=slip(524,589,t);p=out(u,3)
 g.sky(9)
 # coast forward with the spire as pivot, then leave through the tower
 z=1.029+.271*out(u,5)+.674*u+2.11*u**6.6
 a=-.016-.241*out(u,3)+.289*u-.697*u**5.46
 cx=.031*sin(u*5.)
 g.card(('Ivory',157),cx,.014,w=ratio*z,ref=(.492,.493),angle=a,contrast=1.217,expo=.971)
 ring(g,cx,.015,1.17*z,a+.147*u,'29354c',.23*sm(524,534,t))
 glyph(g,'hairline',cx,.015,.69*z,a-.83*u,'4c5467',.55*sm(524,531,t))
def caption(g,j):
 t=float(j)
 if 109<=j<217:
  v=(j-109)/108;a=sm(109,119,j)*sm(217,207,j)
  x=.595+.024*v+.114*(1-out(v*5))
  y=-.313+.01*v
  glyph(g,'dust',.63,-.27,.51,.0,W,.24*a)
  g.card('pixel',x,y+.017,.52,.255,fx=11,hi='030415',alpha=.8*a)
  txt(g,'usao',x,y,.279,0,W,a,blade=(0,-1.,.4+.395*sm(109,125,t),.008))
  txt(g,'music',x-.094,y+.067,.078,0,C,a)
  g.solid(C,x=x+.038,y=y+.067,w=.185,h=.0011,alpha=a)
  glyph(g,'star',x+.126,y+.067,.013,.04,W,a,h=.031)
 if 234<=j<353:
  u=(j-234)/119
  x=-.516-.033*u
  a=sm(234,247,j)*sm(353,337,j)
  g.card('pixel',x,-.342,.78,.276,fx=11,hi='030316',alpha=.86*a)
  txt(g,'theory',x,-.323,.45,.0,W,a,blade=(0,-1.,-.795+.629*sm(234,256,t),.008))
  txt(g,'arc',x-.151,-.379,.135,0,C,a)
  g.solid('da837d',x=x+.071,y=-.379,w=.287,h=.001,alpha=a)
# Transparent slides with print screens. The same index point is conserved
# when pushing through a detail or changing the colour plates.
def stroke(g,x,y,w,a,col=W,weight=.001,alpha=1.):
 g.solid(col,x=x,y=y,w=w,h=weight,angle=a,alpha=alpha)
def vpanel(g,key,x,y,s,ref,cx,dx,lean,col,hi,halftone=.54,m=0.,edge=.003,tilt=(0.,0.),angle=0.,full=False):
 # diagonal window with two independently moving photographs and a printed overhang
 blade=(-lean,cx-dx*.5,cx+dx*.5,edge)
 stroke(g,cos(lean)*cx,sin(lean)*cx,2.8,lean+pi/2,col,dx)
 g.card(key,x,y,s,ref=ref,angle=angle,tilt=tilt,blade=blade,fx=(3 if full else 1),aux=(m,0,0,0),lo=col,hi=hi,pat=(.438,.324,173.,halftone))
 for d in [cx-dx*.5,cx+dx*.5]:
  stroke(g,d*cos(lean),d*sin(lean),2.2,lean+pi*.5,hi,.001)
def flashStar(g,x,y,size=.07,c=W,a=1.,ang=0):
 glyph(g,'star',x,y,size,ang,c,a,h=size*1.7)
def slash(g,t,ang,col,start=-1.4,end=1.4,width=.31):
 l=mix(start,end,t)
 stroke(g,l*cos(ang),l*sin(ang),3,ang+pi*.5,col,width)
def leaf(g,x,y,w,a=0,ex=.9,fx=0,c=D,h=P,alp=1.,**kw):
 g.card('branch',x,y,w,angle=a,expo=ex,alpha=alp,fx=fx,lo=c,hi=h,pat=(.48,.38,205.,.52),**kw)
def emblem(g,x,y,w,a,back=True,ink=W,sub=C):
 glyph(g,'botanic',x,y,w,a,ink,.86)
 glyph(g,'hairline',x,y,w*1.19,a*.71,sub,.88,h=w*.86)
 if back:glyph(g,'stamp',x,y,w*.069,a,ink,.91)
def relic(g,t):
 j=g.current
 if j<877:
  h=t-839;u=sat(h/38.)
  p=.084*exp(-max(h,0.)*.16)
  x=-.099+p*.18+.14*out(u,4.);y=.035-.049*u
  # The crystal stem becomes the flower's centre without leaving this register.
  g.sky(5,(x,y));g.card('field',.0,.0,2.22,angle=.103,tint='85364f',expo=.51)
  z=.56+1.414*exp(-max(0,h)*.226)+.085*u+3.47*u**7
  rosette(g,t,z,(x,y),-.47*(1.-u)+u**5,phase=.73+u*1.16)
  glyph(g,'hairline',x,y,z*.96,.76-.33*u,'eeb391',.79,h=z*.943)
  g.scatter(h,x,y,.31+1.3*out(u,2.),-.46*u,.75,1.,0,121,6)
  return
 if j<913:
  u=slip(877,913,t)
  # Deceleration in one strip, the eye in the other. No camera reset.
  a=.183-.33*exp(-11*u)-.102*u
  g.sky(9);g.card('field',0,0,2.45,fx=1,lo='e3d8c9',hi='f7eee3',pat=(.3,.26,204.,.78))
  txt(g,'ap',-.26-1.42*u,.243,2.64,.065,'cc253e',.91)
  txt(g,'rs',.29+.93*u,-.269,2.5,.065,'12152c',.94)
  glyph(g,'fan',.27,0,1.29,.1-.43*u,'94243c',.62)
  s=4.66+3.41*(1.-out(u*2.1,5.))+1.61*u
  # the horizontal strip across her gaze
  off=-.057+(1.-out(3.1*u))*.47-.81*u**10
  cut=.31+.041*sm(.37,.53,u)
  if j<895:
   vpanel(g,'stand',off,.002,s,(.337,.088),.008,cut,-pi*.5+a,'191a30','f4d3bc',.74,angle=a,tilt=(.057,-.15))
  else:
   vpanel(g,'stand',off,.002,s*.82,(.337,.088),.008,cut*1.2,-pi*.5+a,'211833','f8dadf',.8,.23,angle=a,tilt=(.057,-.15),full=True)
  for sign in [-1,1]:
   x=sign*.624+off*.1
   flashStar(g,x,x*math.tan(a)-.014,.046,C,1.,a)
  return
 h=t-913;idx=(j-913)//9
 # Three macro photographs swipe out to reveal the whole plate.
 g.sky(5)
 a=[-.14,.19,.11,-.08][idx]
 dt=sat((h-idx*9)/9.)
 st=slip(913,949,t)
 x0=-.32+.64*out(st,3.)
 g.card('field',x0*.31,0,2.76-h*.007,angle=a*.3,tint='b7a5bc')
 subjects=[('fly',(.257,.112),4.73),('stand',(.295,.102),6.6),('fly',(.38,.137),5.7),('stand',(.337,.083),7.8)]
 src,p,mag=subjects[idx]
 for k in [0,1,2]:
  if k==1:continue
  sx=(k-1)*.732
  vpanel(g,src,sx-.22,.0,mag*.62,p,sx,.694,-.221,D,'f47885',.71,angle=.18)
 if idx==3:
  dx=max(.002,.773*(1.-st**22))
 else:dx=.773
 vpanel(g,src,.28*(1.-out(dt))-.09,.0,mag*(1.09-dt*.12),p,-.02,dx,-.221,'38162e',W,.527,.111,angle=a,full=idx%2==0)
 glyph(g,'hairline',-.02,0,.88,.13*idx+t*.024,'fff0de',.74)
 g.scatter(h,spread=.13,spin=-.38*st,size=.49,alpha=.88,seed=123)
def hero_field(g,t,mode=0):
 # The frame is built up as a four-plane parallax shot, not a baked poster.
 u=slip(949,1021,t)
 d=exp(-max(0.,t-949)/5.03);tail=u**8
 x=-.107+.12*u+.151*d-.14*tail
 y=.212+.026*u+.231*tail
 k=1.23+.24*d+.039*u+.57*tail
 a=.061-.095*u+.147*d-.16*tail
 g.sky(9)
 g.card('house',d*.173-.09*u,-.049,2.62+.19*d,angle=-.09+.15*u,fx=1,lo='8b9ca4',hi='fbf2e5',pat=(.325,.31,214.,.78))
 g.card('field',-.26-.12*u,.3,2.42,angle=-.067,alpha=.31,fx=1,lo='e7ccbd',hi='fff3dc')
 # a black-green drop shadow, and a backlit oval like a camera iris
 glyph(g,'glass',x+.065,-.021,1.75+.113*d,-.21+.39*u,'072f42',.41)
 glyph(g,'intaglio',x+.065,.071,.99-.23*u,-.22*u,'c64f5a',.96)
 txt(g,'saya',.196+.38*u-.71*d,-.043,1.37-.08*u,-.057,'173746',.78)
 leaf(g,-.635+.14*u,-.226,1.32,.00,.81,1,'071d2d','bd7a80')
 leaf(g,.68-.184*u,.298,1.14,.29+pi,1.,1,'0b2638','e27d84')
 # separate dark paper silhouette, held behind the figure into the impact
 g.card('stand',x+.03+.103*d,y-.031,k+.037,angle=a+.033,ref=(.337,.088),fx=2,hi='0e444e',alpha=.86)
 g.card('stand',x,y,k,angle=a,ref=(.337,.088),tilt=(-.033,-.033),contrast=1.075,expo=.984)
 g.card('branch',-.832+.18*u-.72*d,-.525-.16*tail,1.38+.72*tail,angle=-.104-.21*u,tint='dcb3b0')
 g.card('branch',.867-.062*u+.46*d,-.492+u*.02,1.14+.58*tail,angle=-.35,tint='e4b3ac')
 glyph(g,'dust',.16,.015,1.65,-.06+.27*u,'fff5d9',.69)
 g.scatter(t-959,x,y,.32+1.7*out(u*1.23,5.),u*.4-1.2,.93,1.,2,148,81)
 if j_to(t)<964:slash(g,slip(948,962,t),-.297,'e74b58',-.32,1.38,.56*(1.-slip(950,963,t)))
def j_to(t):return int(t+.499)
def portrait(g,t):
 j=g.current
 if j<1021:return hero_field(g,t)
 if j<1057:
  u=slip(1021,1057,t)
  z=2.91+.632*(1-out(u*1.36))+.15*u+.93*u**6
  x=.086-.171*u; y=.112-.037*u
  a=.19-.28*u+.19*(1-out(u*1.66))
  g.sky(8)
  g.card('field',0.,.017,2.391,angle=a*.46,tint='625a89')
  glyph(g,'glass',x-.141,y,1.72,-.898+.157*u,'9ce0e6',.73)
  txt(g,'sayaJP',.336+.17*u,-.062,1.685,-.14,'f58a85',.78)
  leaf(g,-.78-.14*u,.24,1.36,.66+pi,ex=1.04)
  g.card('stand',x,y,z,angle=a,ref=(.337,.087),tilt=(-.048,.012),contrast=1.081)
  leaf(g,.77+.20*u,-.216,1.275,.037,ex=.768)
  leaf(g,-.69-.58*u,-.41,1.18,-.53,ex=.734)
  g.scatter(t-1021,x,y,.53+1.75*out(u,3.),u*.31,.76,.91,0,94,453)
  return
 # A travelling contact sheet collapses onto a luminous horizon.
 g.sky(5)
 d=t-1057;u=sat(d/36.)
 n=2 if j<1066 else 3 if j<1075 else 5
 s=.002+sm(1.,.713,u)
 xshift=(1-out(slip(0,22,d),4.))*.154
 h=1./n;w=h*ratio
 for a in range(n):
  for b in range(n):
   x=(a-(n-1)*.5)*w;y=((n-1)*.5-b)*h
   dark=(a+b)%2==0
   pin=((-1)**b)*xshift
   key='stand' if dark else 'fly'
   v=2.79+1.01*sat(d/9.) if dark else 2.52+.59*u
   col='f7dac7' if dark else '0e2436'
   hi='24263a' if dark else ('f57679' if b%2 else '78d7cd')
   cut=(x-w*.5+.0021,(y-h*.5)*s+.0011,x+w*.5-.0021,(y+h*.5)*s-.0011)
   if cut[3]<cut[1]:continue
   g.solid(col,x=x,y=y*s,w=w,h=h*s,cut=cut)
   g.card(key,x+w*pin,(y+.08*h)*s,v*h,h=v*h*s,angle=.091*(1.-.72*u)*s,ref=(.337,.088) if dark else (.384,.146),cut=cut,fx=3,aux=(.97 if n>=3 else .44,0,0,0),lo=hi,hi=col,pat=(.45,.383,247.,.51))
 if u>.63:stroke(g,0,0,2.,0,C,.0027,.83*sm(.63,.89,u))
