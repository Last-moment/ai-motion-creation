"""Picture lock R03. Run from Rush. All times are 60p frame numbers."""
import frame,score,tracks,finale,publish,sys
from pathlib import Path
from PIL import PngImagePlugin

"""R03 | The A emblem. Edit SIZE to change all three illustrated numerals."""
from plates import *
SIZE=.88
def sculpt(g,t,i,h):
 if getattr(g,"isolate",None)=="num":return
 j=g.current
 total=36 if i!=2 else 19
 U=sat(h/total);turn=1.-out((h+.25)/(6.35 if i==2 else 7.19),3.5)
 tail=sm(total-6,total+.5,h)**2
 if i==2:tail=sm(total-4.,total+.5,h)**2
 s=[1,-1,1][i]
 W0=[.644,.659,.65][i]
 w=SIZE*W0*(1.+.48*turn-.096*U+.11*tail)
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
 g.card(sq,x-.052*turn*SIZE,y,w*(1.084+.14*turn+.282*tail),angle=a+.213*turn-.12*tail,fx=15,hi=tone,alpha=(.61-.18*U)*(1.-tail),aux=(1.,.0,.0,.0))
 g.card(arc,x,y,w*(1.054+.37*turn+.51*tail),angle=a-1.12*turn+.58*tail,fx=2,hi=base,alpha=.818*(1.-tail))
 if i==1:g.card('pixel',x+.027*SIZE,y,.825*SIZE,.993*SIZE,fx=11,hi='401832',alpha=.353)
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
  plate(other,X+.017*SIZE,Y-.021*SIZE,w*1.036,2,'010619',.81)
  plate(other,X+.011*SIZE,Y-.012*SIZE,w*1.015,2,base,1.)
  plate(other,X+.0053*SIZE,Y-.007*SIZE,w*1.01,2,'06112c',.961)
  plate(sq,X,Y,w,14,W,1.,(sp,shade,0.,0.))
 # An independently animated cutting edge lands on the hand-drawn star opening.
 g.card(arc,x,y,w*(1.018+.31*turn+.16*tail),angle=a-.236*turn+.103+tail*.63,fx=2,hi=tone,alpha=.966*(1.-tail))
 px,py=[(843,804),(1167,590),(1054,1319)][i]
 dx,dy=shift(a,((px-768)/1536*w,(1024-py)/1536*w))
 zz=math.exp(-((U-[.44,.52,.57][i])/.125)**2)
 flashStar(g,x+dx,y+dy,(.012+.063*zz)*SIZE,W,.41+.58*zz,a-.176)
 if i<2 and h>30:
  blade=(.26,-.492+1.041*tail,-.411+1.232*tail,.016)
  g.card('Digits/'+str(i+2),x,y,w*1.32,angle=-.14,blade=blade,fx=2,hi='74e7ed' if i==0 else 'fc3756',alpha=.94*sm(30.,33.,h))

def mapArt(key,j):
 # Keep the animated early shots and the approved backgrounds behind the digits.
 # Revert the complete title shot on the first kick. No in-shot source swap.
 if j>=1237:return key,1.,0.,0.
 return tracks.choose(key,j)
def passage(g,t):
 if getattr(g,"isolate",None)=="panel":
  return spine(g,t,1) if g.current<1453 else vault(g,t,1)
 return finale.passage(g,t)
def belongs(key,mode):
 if mode=='panel':return key!=('Ivory',157)
 if mode=='sub':return key in ('stand','fly')
 if mode=='num':return isinstance(key,str) and key.startswith(('Digits/','Metal/'))
 if mode=='cov':return key=='Jacket'
 return False
def arm():
 frame.choose=mapArt
 score.passage=passage
 finale.sculpt=sculpt
 publish.belongs=belongs
 publish.shots=[["Light", 949, 1021, "sub"], ["Night", 1021, 1057, "sub"], ["Digits", 1093, 1184, "num"], ["Portrait", 1237, 1381, "sub"], ["Cover", 1669, 1813, "cov"], ["Strip", 1417, 1453, "panel"], ["Botany", 1489, 1525, "panel"], ["Fingers", 1597, 1633, "sub"]]
def selected():
 out=Path('Masters/A88');out.mkdir(parents=True,exist_ok=True)
 g=frame.Frame(2560,26)
 for i,j in enumerate((1109,1146,1175),1):
  im=g.pic(j)
  meta=PngImagePlugin.PngInfo()
  meta.add_text("Title",f"Cyaegha / USAO | R03 | A {i} | 88%")
  meta.add_text('Frame',str(j))
  im.save(out/('A88_'+str(i)+'.png'),pnginfo=meta,compress_level=5)
  print('R03 A',i,j,im.size,flush=True)
arm()
if __name__=='__main__':
 if '--stills' in sys.argv:selected()
 elif '--clip' in sys.argv:
  import run
  sys.argv.remove('--clip');run.batch()
 else:
  if '--version' not in sys.argv:sys.argv.extend(['--version','R03'])
  publish.main()
