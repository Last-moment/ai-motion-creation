"""Upper library. Cast metal galleries, spines and folio rails, looking up the shaft.
The indicated speed is in folio gallery units per output frame.
"""
from vellum import *
from functools import lru_cache
from collections import defaultdict
from math import cos,sin,pi
EBONY,BRASS,HIDE,JADE,CHAMPAGNE,RUBY,BULB,LEAF,MOULD,PAINT,SHELL,KEY,INDIGO=range(13)
SPACING=2.465
VELOCITY=.211
def rack(k):
 # A single bay viewed looking along Z. Gilt page edges follow the direction of translation.
 rng=np.random.default_rng(2293+k*173)
 rand=rng.uniform
 m=Mesh()
 m.box((2.611,.0,.0),(.226,1.282,1.362),EBONY)
 m.box((2.557,.0,.072),(.171,1.259,1.074),HIDE)
 for d in [-.616,.616]:
  m.box((2.328,.0,d),(.632,1.353,.143),EBONY)
  m.box((2.023,.0,d),(.081,1.327,.126),MOULD)
  for j in [-.044,.044]:
   m.box((1.973,.0,d+j),(.033,1.341,.024),BRASS)
 # Different page depths leave physical shadows on the spines.
 for j in range(10):
  w=rand(.086,.116)
  z=rand(.665,1.091)
  v=-.538+z*.5
  x=2.313+rand(-.031,.061)
  y=.116*(j-4.5)
  tone=rng.choice([INDIGO,LEAF,RUBY,HIDE,JADE,EBONY],p=[.119,.081,.144,.259,.196,.201])
  m.box((x,y,v),(.446,w,z),tone)
  m.box((x-.004,y,v+z*.5-.017),(.381,.827*w,.053),CHAMPAGNE,.697)
  # Gilt binding and raised title window without letterforms.
  m.box((x-.234,y,v+.314*z),(.024,.713*w,.183*z),KEY,.811)
  m.box((x-.244,y,v+.314*z),(.013,.58*w,.146*z),tone,.91)
  m.gem((x-.252,y,v+.314*z),(.013,.022,.049),BRASS,4)
  for off in (-.4,.184,.426):
   m.box((x-.234,y,v+off*z),(.041,.989*w,.014),BRASS)
 return m.done()
def crown():
 m=Mesh()
 # Octagonal returns form the ribs of a downward facing theatre balcony.
 def arc(r,a,b,z,n=17):
  u=np.linspace(a,b,n)
  return stack(r*cosn(u),r*sinn(u),z)
 def edge(s,r,z,col):
  m.path(arc(r,-.396,.396,z),s,col,6)
 for i,r,z in [(0,2.367,-.22),(1,2.398,-.198),(2,2.33,-.108),(3,2.286,-.317),(4,2.271,-.251)]:
  edge([.115,.052,.019,.041,.019][i],r,z,[MOULD,BRASS,KEY,EBONY,BRASS][i])
 # A pair of narrowing arches meet at a carved amber fleur-de-lis.
 for s in [-1.,1.]:
  wall=bez([2.171,s*.911,-.121],[2.106,s*.284,-.168],[1.986,s*.372,-.247],[1.722,.0,-.022],n=21)
  m.path(wall,.057,EBONY,6)
  m.path(wall+[-.016,.0,-.053],.019,BRASS,5)
  m.path(wall+[.124,.0,.058],.023,KEY,5)
  vine=bez([1.791,.0,.0],[2.017,s*.118,-.271],[1.911,s*.429,-.46],[2.141,s*.439,-.241],n=17)
  m.path(vine,np.linspace(.037,.012,17),BRASS,5)
  m.path(vine+[.081,.0,.091],.021,JADE,5)
  m.gem(vine[-1],(.069,.043,.074),RUBY,5)
  # The tips of a zinc leaf sit just beyond the wood band.
  hp=bez([2.155,s*.849,-.431],[1.721,s*.593,-.097],[2.07,s*.55,.098],[2.109,s*.42,-.081],n=14)
  m.path(hp,np.linspace(.041,.013,14),KEY,5)
 m.gem((1.864,.0,-.174),(.341,.197,.153),EBONY,7)
 m.gem((1.863,.0,-.208),(.299,.141,.198),BRASS,7)
 m.gem((1.869,.0,-.234),(.221,.113,.244),BULB,8)
 for pos,r,col in ((1.51,.083,BRASS),(1.361,.056,KEY),(1.198,.062,CHAMPAGNE)):
  m.gem((pos,.0,-.041),(r,r,r),col,5)
 m.path([(1.119,.0,-.046),(1.687,.0,-.157)],.022,BRASS,5)
 return m.done()
def column():
 m=Mesh()
 for y,s,c in [(.0,.082,MOULD),(.079,.026,BRASS),(-.079,.026,BRASS)]:
  m.path([(2.111,y,z) for z in (-1.128,1.176)],s,c,7)
 m.box((2.018,.0,.0),(.062,.073,2.289),RUBY)
 for d in [-1.,1.]:
  m.gem((2.122,.0,d*1.068),(.184,.137,.29),BRASS,6)
  m.gem((2.099,.0,d*1.067),(.248,.149,.23),JADE,6)
  h=bez([2.41,.0,.0],[2.171,.0,.641],[1.823,.0,.768],[1.581,.0,1.153],n=16)
  h[:,2]*=d
  m.path(h,.049,EBONY,6)
  m.path(h-[.053,.0,.0],.018,BRASS,5)
 return m.done()
def gallery(h):
 k=math.floor(VELOCITY*h/SPACING)
 for i in [k+2,k+1,k]:
  p=(.0,.0,SPACING*i)
  angle=i*TAU/24.
  for j in range(8):
   A=rz(angle+j*pi*.25)
   hint=.5+.5*sin(i*.921+j*2.387)
   yield 'crown',p,A,1.,hint
  for j in range(12):
   # Lighter clerestories and dark book walls alternate around the shaft.
   if (j+i)%4==1:continue
   A=rz(angle+j*pi/6.)
   key='spine%d'%((i+j)%3)
   yield key,(.0,.0,SPACING*i+.998),A,(1.,1.,1.369),hint
   yield 'column',(.0,.0,SPACING*i+1.183),A@rz(pi/12.),1.,.17
@lru_cache(None)
def structure():
 return {'spine0':rack(0),'spine1':rack(1),'spine2':rack(2),'column':column(),'crown':crown()}
class Runner:
 def __init__(self,g,things):
  c=self.c=g.c
  src=load('common')+'\n'
  self.prog=c.program(vertex_shader=src+load('velo3_vault_v'),fragment_shader=src+load('velo3_vault_f'))
  self.list={}
  for tag,(v,f) in things.items():
   poses=c.buffer(reserve=16384,dynamic=True)
   tri=c.vertex_array(self.prog,[(c.buffer(v.tobytes()),'3f 3f 4f','vert','norm','meta'),(poses,'16f/i','shape')],c.buffer(f.tobytes()))
   self.list[tag]=poses,tri
 def draw(self,g,eye,view,f,point,data,focus=2.911,iris=.013,alpha=1.,light=1.,section=.0):
  pupil=arr(g.pupil)*iris
  p=arr(eye)+view[:2].T@pupil
  off=arr(point)+arr(g.jitter)+pupil*f/focus
  uniforms(self.prog,eye=tuple(p),view=matrix(view),lens=(f,*off,0.),accent=(g.a,light,alpha,section))
  c=self.c
  c.enable_only(gl.DEPTH_TEST|gl.BLEND)
  c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
  for tag,items in data.items():
   poses,tri=self.list[tag]
   poses.write(np.asarray(items,dtype='f4').transpose(0,2,1).tobytes())
   tri.render(instances=len(items))
def translate(g,h,a,point,alpha):
 if alpha<.002:return
 if not hasattr(g,'_v3tower'):g._v3tower=Runner(g,structure())
 data=defaultdict(list)
 for key,p,r,s,q in gallery(h):
  M=trs(p,s,r);M[3,:3]=(q,.0,.0)
  data[key].append(M)
 eye=(.198*cos(h*.056+.37),.203*sin(.056*h+.37),h*VELOCITY)
 g._v3tower.draw(g,eye,rz(a),.829,point,data,alpha=alpha,light=sm(61.,172.,h))
