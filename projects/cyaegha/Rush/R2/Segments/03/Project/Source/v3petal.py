"""Cyaegha • the flying mantle and the thorn passage.
The camera makes one forward move. The lamellae are real folded parts attached
to a common trellis, with the same rose and leaf details as the flying garden.
"""
from vellum import *
import briar as pr
import aviary as av
from functools import lru_cache
from collections import defaultdict
from cadence import blossomInk
from math import sin,cos,exp
# Enamel, lacquer, dark gold, cinnabar, white porcelain, silk
ENAMEL,LACQUER,GILT,RUBY,IVORY,SAFFRON,RAIL,VEST,LEAF,CURL=range(10)
STEP=1.9395
V=STEP/5.9
D=.493
RATE=.119
def trace(u,w):
 a=(u-.5)*2.72+.114*sin(pi*-.5)
 b=(.99-.381*sinn(pi*u))*(.974+.331*cosn((u-.186)*TAU))
 shell=np.clip(sinn(pi*u),.0,1.)**.684
 d=1.821+b+.061*w-.342*shell*(1.-w*w)-.047*shell*cosn(13.3*u+7.93*w)
 m=1.181+.216*sinn(w*4.317+u*5.31)
 z=(u-.5)*STEP*1.66+shell*w*m*.63+.26*shell*(1.-w*w)+.329*w
 return stack(d*cosn(a),d*sinn(a),z)
def wing(u,v):
 shell=np.clip(sinn(pi*u),.0,1.)**.64
 a=(u-.5)*1.166+.171*v*shell
 d=1.21+1.411*u+.263*sinn(u*7.71)*u+.073*v*shell+.171*(1.-v**2)*shell
 w=.603*u+.232*v*shell-.309*cosn(3.12*u+.216*v)
 return stack(d*cosn(a),d*sinn(a),w)
def forge():
 m=Mesh()
 u=np.linspace(0.,1.,42);v=np.linspace(-1,1,7)
 m.surface(trace(u[:,None],v[None,:]),VEST,1.,u[:,None],v[None,:])
 for s in [-1.,1.]:
  line=trace(u,s)
  m.path(line,.053,LACQUER,6)
  m.path(line-[.034,.0,.009],.014,GILT,4)
  m.path(trace(u,s*.88)-[.016,0,.0],.017,GILT,5)
  m.path(trace(u,1.63*s),.041,ENAMEL if s<0 else RUBY,7)
  m.path(trace(u,1.41*s),.014,GILT,5)
  for i,h in enumerate([.12,.268,.467,.617,.826]):
   a=trace(h,s*1.413)
   m.gem(a,(.074,.121,.19),RUBY if i%2 else ENAMEL,7,rz(h*pi))
   m.path([a,trace(h,s*.927)],.016,GILT,4)
   m.path([a,trace(h-.047,s*1.623)],.012,LACQUER,4)
   m.gem(trace(h,s),(.077,.061,.061),IVORY,5)
 return m.done()
def clover():
 m=Mesh()
 u=np.linspace(0.,1.,24);v=np.linspace(-1.,1.,7)
 m.surface(wing(u[:,None],v[None,:]),LEAF,1.,u[:,None],v[None,:])
 for a in [-1.,1.]:
  m.path(wing(u,a),.023,LACQUER,6)
  m.path(wing(u,a)-[.012,.006,.011],.009,GILT,5)
  m.path(wing(u,a*.826)+[.0,.0,-.011],.009,GILT,5)
  for j in range(4):
   t=np.linspace(.0,1.,6)
   s=.098+j*.173+.183*t
   m.path(wing(s,t*.94*a),.006,CURL,5)
 m.path(wing(u,0.),.022,RAIL,6)
 sg=np.linspace(.0,1.,22)
 a=.143+1.29*sg
 r=1.616+.271*sinn(sg*5.873)
 m.path(stack(r*cosn(a),r*sinn(a),-1.8*sg-.121),.023,ENAMEL,6)
 m.path(stack((r+.061)*cosn(a),(r+.061)*sinn(a),-1.8*sg-.121),.012,GILT,5)
 return m.done()
def rosette():
 m=Mesh()
 u,v=np.linspace(.0,1.,16)[:,None],np.linspace(-1.,1.,8)[None,:]
 shape=np.maximum(.0,sinn(pi*u**1.117))**.634
 for j in range(5):
  a=j*TAU/5.
  x=.023+.721*u+.118*shape-.106*u*u*v*v
  y=.376*v*shape+.117*u
  z=-.302*shape+.142*u-.218*shape*(v*v-.31*v)-.041*v*u
  m.surface(stack(x,y,z)@rz(a).T,SAFFRON,1.,u,v)
  m.path((stack(x,y,z)@rz(a).T)[:,0],.018,GILT,4)
  m.path((stack(x,y,z)@rz(a).T)[:,-1],.018,GILT,4)
 m.gem((0,0,-.176),(.194,.247,.194),GILT,10,rx(pi*.5))
 m.gem((0,0,-.234),(.149,.244,.149),RUBY,10,rx(pi*.5))
 for k in range(11):
  a=k*2.39996
  m.gem((.209*cos(a),.209*sin(a),-.248-.074*cos(k*.817)),(.028,.029,.028),IVORY,6)
 return m.done()
def stem():
 m=Mesh()
 t=np.linspace(0.,1.,22)
 r=2.42-.143*cosn(5.117*t)
 for j,(v,w,mat) in enumerate([(0.,.049,RAIL),(.038,.017,IVORY),(-.038,.019,GILT),(.217,.028,CURL)]):
  a=t*1.16-.73+v
  m.path(stack(r*cosn(a),r*sinn(a),t*STEP),w,mat,6)
 return m.done()
@lru_cache(None)
def painted():
 return {'foil':forge(),'clover':clover(),'rose':rosette(),'cord':stem()}
def cast(h):
 parts=defaultdict(list)
 def put(tag,mat,n,tint,light):
  mat[3,:3]=(n,tint,light)
  parts[tag].append(mat)
 gate=math.floor(h/5.9)
 for i in range(gate-2,gate+7):
  z=i*STEP
  back=.142+.713*(.5+.5*sin(4.136*i))
  fly=.292*exp(-((h-5.9*i+19.)/8.)**2)
  for k in range(3):
   a=i*.898+k*TAU/3.+.461*sin(i*1.491+k)+.318
   A=rz(a)
   sign=1 if (k+i)%2 else -1
   B=A@ry(.121*cos(i+k*4.619))
   p=arr((.0,.0,z))
   ink=.5+.5*sin(k*3.118+i*2.653)
   if k<2:put('foil',trs(p,(.923+.178*back,.86+.11*back,sign),B),i,ink,fly)
   if i<gate+5:
    R=rz(a+.981)@rx(.489*cos(i*2.039+k)-.19)
    put('clover',trs(p,1.+.08*sin(1.547*i+k),R),i,1.-ink,fly)
   A=rz(a+i*.262)
   put('cord',trs(p,(1.,1.,1.),A),i,ink,fly)
   if k==0 or i%2:
    aa=a+.811
    r=1.577+.29*sin(i*1.54)
    pos=arr((r*cos(aa),r*sin(aa),z+.311*k))
    R=rz(-a*2.34)@rx(.64*cos(k+i*1.7))@ry(.83*sin(i+k*1.7))
    put('rose',trs(pos,.36+.418*abs(cos(i+k*3.51)),R),i,ink,fly)
  # An open rose branch carries the eye across the space beside the character.
  if i%2==1:
   t=i*5.9-7.2
   ea,view=cameraPose(t)
   anchor=ea+view.T@arr([(-2.24 if i%6!=5 else 2.49),.9*cos(i*2.43),3.119])
   for k in range(4):
    offset=arr(((k*.246-.151),.741*k-.883,.319*cos(1.3*i+k)))
    R=view.T@rz(-2.413*k+i)@rx(.418*cos(3.11*k+i))@ry(.556*sin(i*1.622+k*3.72))
    angle=.937+.218*cos(i*.846)
    X=rz(angle-.98)
    pos=anchor+view.T@X@offset
    size=.984 if k==1 else .731 if k==0 else .42 if k>2 else .323
    put('rose',trs(pos,size,R),i,abs(sin(i*.812+k)),fly)
   put('cord',trs(anchor+view.T@arr([.94,-.33,.0]),(.51,.792,.341),view.T@rz(3.29)),i,ink,fly)
 return parts
def cameraPose(h):
 mid=.688+RATE*h
 # Both the pitch of the helix and the speed along z remain constant, including the cut at 5989.
 eye=arr((D*cos(mid),D*sin(mid),V*h))
 z=unit(arr((-.151*sin(mid+.49),.151*cos(mid+.49),1.)))
 x=unit(np.cross(arr([.0,1.,.0]),z))
 y=unit(np.cross(z,x))
 return eye,rz(-.0947*h-.194)@np.stack((x,y,z))
class Passage:
 def __init__(self,g):
  self.c=c=g.c
  txt=load('common')+'\n'
  self.w=c.program(vertex_shader=txt+load('velo3_pass_v'),fragment_shader=txt+load('velo3_pass_f'))
  self.parts={}
  for k,(v,f) in painted().items():
   b=c.buffer(reserve=8192,dynamic=True)
   tri=c.vertex_array(self.w,[(c.buffer(v.tobytes()),'3f 3f 4f','vert','norm','meta'),(b,'16f/i','pose')],c.buffer(f.tobytes()))
   self.parts[k]=b,tri
 def draw(self,g,h,at,warm,exit):
  eye,view=cameraPose(h)
  aperture=.019
  dp=arr(g.pupil)*aperture
  eye+=view[:2].T@dp
  lens=.715
  u=arr(g.jitter)+dp*(lens/4.17)
  shift=arr(at)+u
  self.c.enable_only(gl.DEPTH_TEST)
  rel=h/5.9
  values=dict(view=matrix(view),eye=tuple(eye),lens=(lens,*shift,.0),tune=(rel,warm,exit,g.a))
  uniforms(self.w,**values)
  for tag,items in cast(h).items():
   b,tri=self.parts[tag]
   b.write(np.asarray(items,dtype='f4').transpose(0,2,1).tobytes())
   tri.render(instances=len(items))
def hallway(g,t,at,ivory=.0,exit=.0):
 if not hasattr(g,'_v3hall'):g._v3hall=Passage(g)
 g._v3hall.draw(g,t-5845.,at,ivory,exit)
