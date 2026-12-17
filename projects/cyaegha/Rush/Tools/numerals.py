"""Moving argent type. The signed distance field is recomputed from the editable emblems."""
from plates import *
def sculpt(g,t,i,h):
 j=g.current
 total=36 if i!=2 else 19
 U=sat(h/total);turn=1.-out((h+.25)/(6.35 if i==2 else 7.19),3.5)
 tail=sm(total-6,total+.5,h)**2
 if i==2:tail=sm(total-4.,total+.5,h)**2
 s=[1,-1,1][i]
 W0=[.644,.659,.65][i]
 w=W0*(1.+.48*turn-.096*U+.11*tail)
 a=.037*math.sin(3.*U-i)-.035-.183*s*turn+.267*s*tail
 x=.017-.016*U+.017*math.sin(i*2.6)
 y=.012+.026*s*turn-.019*U
 sq='Metal/'+str(i+1)
 other='Digits/'+str(i+1)
 arc='Digits/Arc'+str(i+1)
 tone=['78f9e8','941839','ffb18c'][i]
 base=['dc385a','471636','38e9dd'][i]
 sp=slip(1.5,total-1.5,h)
 shade=[.09,.953,.423][i]
 # two fine foil contours separate during travel
 g.card(sq,x-.052*turn,y,w*(1.084+.14*turn+.282*tail),angle=a+.213*turn-.12*tail,fx=15,hi=tone,alpha=(.61-.18*U)*(1.-tail),aux=(1.,.0,.0,.0))
 g.card(arc,x,y,w*(1.054+.37*turn+.51*tail),angle=a-1.12*turn+.58*tail,fx=2,hi=base,alpha=.818*(1.-tail))
 if i==1:g.card('pixel',x+.027,y,.825,.993,fx=11,hi='401832',alpha=.353)
 # The middle strip closes first. Its two neighbours continue for a few frames.
 if turn+tail<.0003:slices=[(0.,-1.,1.)]
 else:slices=[(-1.,-1.,-.115),(0.,-.115,.127),(1.,.127,1.)]
 phi=-1.272+.078*i
 for idx,l,r in slices:
  h0=turn*(idx*.381+.072)-tail*(idx*.913-.114)
  dx=-sin(phi)*h0*s;dy=cos(phi)*h0*s
  blade=(phi,l,r,.00067)
  X=x+dx;Y=y+dy
  rot=a+.149*idx*turn
  tilt=(.322*turn*s+.052-.088*U,-.161*turn)
  def plate(path,X0,Y0,w0,fx,col,alp,aux=(0.,0.,0.,0.)):
   g.card(path,X0,Y0,w0,angle=rot,tilt=tilt,blade=blade,fx=fx,hi=col,aux=aux,alpha=alp)
  plate(other,X+.017,Y-.021,w*1.036,2,'010619',.81)
  plate(other,X+.011,Y-.012,w*1.015,2,base,1.)
  plate(other,X+.0053,Y-.007,w*1.01,2,'06112c',.961)
  plate(sq,X,Y,w,14,W,1.,(sp,shade,0.,0.))
 # An independently animated cutting edge lands on the hand-drawn star opening.
 g.card(arc,x,y,w*(1.018+.31*turn+.16*tail),angle=a-.236*turn+.103+tail*.63,fx=2,hi=tone,alpha=.966*(1.-tail))
 px,py=[(843,804),(1167,590),(1054,1319)][i]
 dx,dy=shift(a,((px-768)/1536*w,(1024-py)/1536*w))
 zz=math.exp(-((U-[.44,.52,.57][i])/.125)**2)
 flashStar(g,x+dx,y+dy,.012+.063*zz,W,.41+.58*zz,a-.176)
 if i<2 and h>30:
  blade=(.26,-.492+1.041*tail,-.411+1.232*tail,.016)
  g.card('Digits/'+str(i+2),x,y,w*1.32,angle=-.14,blade=blade,fx=2,hi='74e7ed' if i==0 else 'fc3756',alpha=.94*sm(30.,33.,h))
def entry(g,t):
 j=g.current
 # These are individual consonants, not a full-screen white flash.
 if j<1195:
  s='here';u=slip(1184,1195,t);sg=1;d0=1.13;Col='ffebcd'
 elif j<1201:
  s='we';u=slip(1195,1201,t);sg=-1;d0=.789;Col='78eee6'
 else:
  s='go';u=slip(1201,1212,t);sg=1;d0=.638;Col='fff8ec'
 x=-sg*.187*(1-out(u*1.6,4.))+.081*sg*u+.56*sg*u**9
 a=.121-.092*u-.023*sg
 z=d0*(1.188-.202*out(u,3.)+.77*u**8)
 if j<1201:
  g.sky(5)
  g.card(('Motion/Saya3',(j-1184)*2+28),-.07-.26*u,0,2.351-.453*u,angle=-.061+.141*u,ref=(.578,.292),fx=1,lo='05091d',hi=('a12642' if sg>0 else '1d757e'),pat=(.517,.424,174,.73))
  glyph(g,'intaglio',-.12,.035,1.107+.65*u,.5-sg*u,'b99aaf',.76)
  glyph(g,'glass',.13,0,1.641+.83*u,.2+sg*u,'ffbeae',.38)
  g.card('pixel',0,0,1.648,.788,fx=11,hi='090c1b',alpha=.778)
  g.scatter(t-1184,0,0,.35+1.57*u,sg*.51*u,.84,.85,1 if sg<0 else 0,113,77)
 else:
  y=sm(1205,1211,t)
  if y>=.997:return
  g.card('pixel',x,0,1.18,.61,fx=11,hi='0d0925',alpha=.926*(1.-y))
 alpha=1.-sm(.661,1.,u)
 txt(g,s,x+.009,-.01,z,a,'dc2b50' if sg>0 else '25152c',alpha)
 txt(g,s,x,.004,z,a,Col,alpha)
 for sn in [-1.,1.]:
  dx,dy=shift(a,(sn*z*.571,0.))
  flashStar(g,x+dx,dy,.058-.029*u,'762745' if sg<0 else C,alpha,a)
