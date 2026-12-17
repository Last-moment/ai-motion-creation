"""Cyaegha / Lattice. The master timebase is the 60 fps song frame.
The new interlude starts at 40.000 and releases the old coda at 60.000."""
import scene
from scene import *
import acrylic as ac
from acrylic import *
from functools import lru_cache
from math import tau
import json
import scriptorium
H=6709
def pulse(j):
 return (j-H+.4999)%18.-.4999
def strike(t):
 x=max(0.,pulse(t));v=exp(-x/3.37)
 if t<H-36:return max(scriptorium.strike(t) if hasattr(scriptorium,'strike') else 0.,v)
 return v
def shutter(j):
 u=j-H
 return .29 if u<0 else .224 if u<144 else .131 if u<432 else .191 if u<720 else .239
class Artist(scene.Director):
 def __init__(self,g,j):
  super().__init__(g,j)
  if 6661<=j<7861:
   self.artist=sys.modules[__name__]
   self.shutter=shutter(j)
score.Director=Artist
D=tmp/'art'/'loom'
cs=np.load(D/'lenses.npy')
chunks=json.loads((D/'chunks.json').read_text())
@lru_cache(None)
def pal(cols):return tuple(vcol(x) for x in cols.split())
# background, darkest, vermilion, peach, cream, turquoise, maroon and deep green.
K=pal('ad1436 190c21 e02342 fa8e70 fff5da 60ecce 5b1732 333547')
FIRE=pal('fa6b59 1b0e29 fe284a ff9772 fff4cb 7cfee3 671237 123757')
PORCELAIN=pal('eadfca 0d1631 c22e41 ff9767 fffbec 82fae3 590d31 134f56')
NIGHT=pal('0f101f 160b26 ab123a fa8354 fff5d7 53efdc 4a1633 15475c')
LASER=pal('09061b 0c0921 f81648 f9876e fff0c1 e663b4 7d1239 822774')
FOREST=pal('020e1e 0d1129 079286 51ffd1 fff4d2 38dce8 133861 196589')
GLOW=pal('10071a 1c0b23 d32c30 ffcf41 fffbde f9904e 74181e 8c4557')
ARGENT=pal('071223 101833 188996 fedaaa fcf9ee 62fae8 281939 163c4d')
RUBY=pal('190920 110b25 eb1b48 f98165 fff2d6 72dfd9 620e37 373151')
PEARL=pal('eed9c8 16112a be1746 f38370 fff8df 66edda 6a2341 172d47')
def wardrobe(u):
 stages=[(-60,NIGHT),(-26,K),(-1,K),(0,FIRE),(19,FIRE),(35,PORCELAIN),(53,PORCELAIN),(58,K),(82,K),(92,NIGHT),(111,NIGHT),(124,K),(143,K),(144,LASER),
 (196,LASER),(217,GLOW),(247,GLOW),(254,FOREST),(287,FOREST),(288,RUBY),(324,RUBY),(338,FOREST),(368,FOREST),(385,ARGENT),(412,ARGENT),(430,LASER),
 (432,ARGENT),(507,ARGENT),(523,RUBY),(573,RUBY),(586,NIGHT),(619,NIGHT),(641,ARGENT),(677,ARGENT),(696,PEARL),(733,PEARL)]
 for (a,x),(b,y) in zip(stages,stages[1:]):
  if a<=u<b:
   if x is y:return x
   return tuple(mx(p,q,sm(a,b,u)) for p,q in zip(x,y))
 return NIGHT
def view(u,i):
 a,b=((-48,144),(144,432),(432,720))[i]
 ix=max(a,min(b-2,int(math.floor(u))))+48
 p=cs[ix]+(cs[ix+1]-cs[ix])*(u+48-ix)
 M=p[3:12].reshape(3,3)
 M[2]/=np.linalg.norm(M[2]);M[0]=np.cross(M[2],M[1]);M[0]/=np.linalg.norm(M[0])
 M[1]=np.cross(M[0],M[2])
 return p[:3],M,float(p[12])
def center(M,f):
 return np.clip(-M[:2,2]*f/max(.11,-M[2,2]),(-.625,-.324),(.625,.324))
def link(g):
 if not hasattr(g,'cathedral'):
  cm=ac.load('common')+'\n';c=g.c
  p=c.program(vertex_shader=cm+ac.load('a_v'),fragment_shader=cm+ac.load('a_f'))
  vb=c.buffer(np.load(D/'model.npy').tobytes());ibo=c.buffer(np.load(D/'indices.npy').tobytes())
  g.aisle=c.vertex_array(p,[(vb,'3f 3f 2f 4f','pos','normal','coord','data')],index_buffer=ibo,index_element_size=4)
  g.cathedral=p
  uniforms(p,res=g.res)
 return g.cathedral
def world(g,u,i,colors=None):
 E,M,f=view(u,i)
 music=(strike(u+H),float(i),.0,.0)
 inks=wardrobe(u) if colors is None else colors
 screen(g,'a_sky',field=(*center(M,f),np.arctan2(-M[0,1],M[0,0]),u),inks=inks,music=music)
 c=g.c;p=link(g);c.enable_only(gl.DEPTH_TEST);c.depth_func='<'
 uniforms(p,eye=tuple(E),orient=matrix(M),optic=(u,f,*g.jitter),music=music,inks=inks)
 for name,index,first,count,a,b in chunks:
  if index!=i or a>E[2]+25. or b<E[2]-(255. if i!=2 else 98.):continue
  g.aisle.render(vertices=count,first=first)
def effect(j,p):
 u=j-H
 v=strike(j)
 w=(.163 if u<144 else .321 if u<432 else .16 if u<684 else .046)
 snap=hit(u,0,3.1)+hit(u,144,3.2)+hit(u,432,4.)+hit(u,576,3.7)
 blur=(.047 if u<144 else .069 if u<432 else .045 if u<684 else .012)
 if 144<=u<199 or 288<=u<328 or 540<=u<576 or 684<=u<720:blur*=.341
 p.update(chem=(.143,w+.048*v,.769+.38*v+.36*snap,.023),color=(1.036,1.079,1.033,0.),
     smear=(.0,.0,blur*v+.098*snap,.0),burn=(1.,.877,.777,v*.029+snap*.083))
 if u<-34:
  old=p.copy();scriptorium.effect(j,old)
  for a in ('chem','color','smear','burn'):
   p[a]=mx(old[a],p[a],sm(-46.,-35.,u))
 if 720<=u:
  from printed import gloss
  gloss(j,p)

def mark(g,clip,x,y,w,a,pin,col1,col2,mask=(0.,-2.,2.,.001),slip=.0,blend=1.,alpha=1.):
 for sign,col in [(1,'eb1946'),(-1,'38e5d6'),(0,col2)]:
  if sign and slip<.0002:continue
  g.card(clip,x+sign*slip,y-.38*slip*sign,w,angle=a,ref=pin,blade=mask,fx=2 if sign else 3,hi=col,lo=col1,
      aux=(blend,0.,0.,0.),pat=(.493,.36,146.,.48),alpha=alpha)
def splice(g,u,k):
 if 288<=k<326:
  h=(u-288.)/38.
  e=sm(0.,.217,h)*sm(1.,.816,h)
  x=-.076+.158*h
  y=.056-.031*h
  theta=1.381+.111*h
  s=.199*e
  strip=(theta,-s,s,.001)
  if e>.002:
   g.solid('161025',w=2.,h=1.42,blade=strip,alpha=.859)
   for left in (-1,1):
    c='57efdb' if left<0 else 'ff4367'
    g.solid(c,w=2.,h=1.5,blade=(theta,left*s-.003,left*s+.003,.00075))
    g.solid('ffd9b4',w=2.,h=1.5,blade=(theta,left*(s+.008)-.001,left*(s+.008)+.001,.00075))
    g.card('Press/glass',x+.619*left,.0,.657+.452*h,angle=left*.542*h,blade=strip,fx=2,hi=c,alpha=.756)
   clip=('Motion/Saya4',k-288+192)
   mark(g,clip,x,y,4.34-.612*h,-.193+.077*h,(.365,.165),'180f2a','fff3d4',strip,.017-.013*e,.663)
   g.card('Refrain/spur',x-.48,y-.097,.488,.128,angle=-.101,fx=2,hi='ffefda',blade=strip)
 if 540<=k<576:
  h=(u-540.)/36.
  a=sm(0.,.17,h)*sm(1.,.826,h)
  x=-.091-.231*h;y=.15+.072*h
  w=1.847+.483*h+.146*(1.-a)
  theta=.239+.138*h
  for i in range(2):
   xx=x+.999*i
   half=(.311-.072*i)*a
   d=xx*.945-y*.23
   shutter=(theta,d-half,d+half,.0011)
   if a<.003:continue
   bg='0e1934' if not i else 'e2354c'
   mint='f9e3c7' if not i else '0e182b'
   g.solid(bg,w=2.,h=1.2,blade=shutter,alpha=.83)
   g.card('Press/intaglio',xx-.021,.18,1.393,angle=h*.227,blade=shutter,fx=2,hi=mint,alpha=.56)
   for sign in (-1,1):
    edge=d+sign*half
    g.solid(mint,w=2.,h=1.5,blade=(theta,edge-.0015,edge+.0015,.00075))
   mark(g,('Motion/Saya2',119+k-540),xx,y-.044*i,w*(1.+.443*i),-.051+.086*h,(.414,.163),
        '20152a' if not i else 'fd604c',mint,shutter,.008*a,.581 if not i else 1.)
def chorus(g,u,k):
 # The two inks change places on alternate beats, as in the opening.
 h=u-684.
 z=sat(h/36.)
 n=2 if k<693 else 3 if k<702 else 5
 height=1./n;w=height*16./9.
 r=sm(1.,.745,z)
 s=max(.0005,r)
 off=.201*(1.-out(sat(h/16.),4.))
 fly=('Motion/Saya2',136+k-684)
 back=('Motion/Saya4',301+k-684)
 for a in range(n):
  for b in range(n):
   x=(a-(n-1)*.5)*w;y=((n-1)*.5-b)*height
   dark=(a+b)%2==0
   pin=((-1)**b)*off
   fig=back if dark else fly
   v=2.61+.807*sat(h/12.) if dark else 2.43+.57*z
   bg='f9dec8' if dark else '101d32'
   hi='14162e' if dark else ('f75563' if b%2 else '69e0d4')
   cut=(x-w*.5+.0021,(y-height*.5)*s+.0011,x+w*.5-.0021,(y+height*.5)*s-.0011)
   if cut[3]<cut[1]:continue
   g.solid(bg,x=x,y=y*s,w=w,h=height*s,cut=cut)
   g.card(fig,x+w*pin,(y+.061*height)*s,v*height,h=v*height*s,angle=.105*(1.-.69*z)*s,ref=(.365,.165) if dark else (.414,.163),
      cut=cut,fx=3,aux=(.961 if n>=3 else .46,0,0,0),lo=hi,hi=bg,pat=(.45,.383,210.,.51))
 if z>.70:g.solid('e6fff0',w=2.,h=.0053,op='add',alpha=.698*sm(.71,.92,z))

def paint(g,t):
 u=t-H;k=g.current-H
 if k>=720:
  from printed import paper
  return paper(g,t)
 if not hasattr(g,'dome'):
  g.dome=g.buffer(depth=True);g.woodcut=g.buffer(depth=True)
 i=0 if k<144 else 1 if k<432 else 2
 g.dome.use();g.dome.clear()
 world(g,u,i)
 if k<0:
  temp=g.main;g.main=g.woodcut;g.main.use();g.main.clear()
  try:scriptorium.writing(g,t)
  finally:g.main=temp
 g.main.use();g.main.clear()
 E,M,mm=view(u,i)
 clock=max((-48.,0.,144.,432.)[i+1] if k>=0 else -48.,u)
 screen(g,'panes',tex=(('vista',g.dome.color_attachments[0]),('printLayer',g.woodcut.color_attachments[0]),('etched','Refrain/garland')),
        lyric=(clock,pulse(t),strike(t),float(i)),focus=(*center(M,mm),0.,0.),inks=wardrobe(u))
 splice(g,u,k)
 if k>=684:chorus(g,u,k)
if __name__=='__main__':
 if sys.argv[1]=='shot':scene.output(*map(int,sys.argv[2:5]),sys.argv[5])
