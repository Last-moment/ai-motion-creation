"""Continuous and discrete animation stages for Cyaegha / RUSH.
Run python Tools/run.py from the project root. OpenGL 4.3, no GUI required.
Textures are premultiplied. Static artwork uses a top-left reference; 3D axes Y up, Z forward.
"""
from pathlib import Path
import os,sys,subprocess as sp,math,struct,json,time
from collections import defaultdict,OrderedDict
ROOT=Path(__file__).resolve().parents[1];os.chdir(ROOT)
T=ROOT/'Tools'
sys.path.insert(0,str(T/'py'))
from geometry import *
from tracks import choose,AlphaPlate,independent
from PIL import Image
import cv2 as cv
cv.setNumThreads(3)
import moderngl as gl
from math import exp,log
ratio=16/9
sat=lambda x:min(1.,max(0.,x))
def sm(a,b,x):
 r=sat((x-a)/(b-a))
 return r*r*(3.-2.*r)
def mix(a,b,f):return a+(b-a)*f
def mx(a,b,f):return tuple(mix(i,j,f) for i,j in zip(a,b))
def out(x,d=4.):return 1-(1-sat(x))**d
def curve(t,*pts):
 if t<=pts[0][0]:return pts[0][1]
 for (a,x,dx),(b,y,dy) in zip(pts,pts[1:]):
  if t<=b:
   r=(t-a)/(b-a)
   return x+(y-x)*r*r*(3.-2.*r)+(b-a)*r*(1.-r)*((1.-r)*dx-r*dy)
 return pts[-1][1]
def decay(x,h=4.):return 0 if x<0. else exp(-x/h)
def rz(a):return rot(a)
def ry(a):return rot(a,1)
def rx(a):return rot(a,0)
def camera(eye,target,roll=0):
 z=unit(arr(target)-arr(eye));x=unit(np.cross([0.,1.,0.],z));y=unit(np.cross(z,x))
 return rot(roll)@np.array([x,y,z])
def shift(a,p):
 c=cos(a);s=sin(a)
 return (p[0]*c-p[1]*s,p[0]*s+p[1]*c)
def vcol(c):
 if type(c)==str:return tuple(int(c[k:k+2],16)/255 for k in (0,2,4))
 if type(c) in (float,int):return (float(c),)*3
 return tuple(c)
def matrix(m):return np.asarray(m,dtype='f4').T.copy().tobytes()
def load(s):return (T/(s+'.glsl')).read_text('utf8')
def uniforms(prog,**kw):
 for k,v in kw.items():
  if k not in prog:continue
  if type(v)==bytes:prog[k].write(v)
  elif isinstance(v,np.ndarray):prog[k].value=tuple(v.tolist())
  else:prog[k].value=v
class Clip:
 def __init__(self,ctx,src):
  self.src=str(src);self.v=cv.VideoCapture(str(src));self.i=-1
  self.w=int(self.v.get(cv.CAP_PROP_FRAME_WIDTH));self.h=int(self.v.get(cv.CAP_PROP_FRAME_HEIGHT))
  self.n=int(self.v.get(cv.CAP_PROP_FRAME_COUNT));self.ctx=ctx;self.frames=OrderedDict()
  if not self.n:raise IOError(src)
 def get(self,frame):
  k=max(0,min(self.n-1,int(frame+.5)))
  if k in self.frames:return self.frames[k]
  if k!=self.i+1:
   if k>self.i and k-self.i<28:
    for j in range(self.i+1,k):self.v.grab()
   else:self.v.set(cv.CAP_PROP_POS_FRAMES,k)
  ok,x=self.v.read()
  if not ok:raise IOError((self.src,k,self.i))
  self.i=k
  if len(self.frames)>2:
   _,a=self.frames.popitem(last=False)
  else:
   a=self.ctx.texture((self.w,self.h),3,dtype='f1')
   a.repeat_x=a.repeat_y=False
  a.write(cv.cvtColor(x,cv.COLOR_BGR2RGB).tobytes());a.build_mipmaps()
  a.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
  self.frames[k]=a
  return a
class Frame:
 def __init__(self,w,s):
  self.w=w;self.h=w*9//16;self.res=(self.w,self.h);self.s=s
  self.c=c=gl.create_standalone_context(require=430)
  print('GPU',c.info['GL_RENDERER'],self.res,flush=True)
  self.pr={};self.rect={};self.tex={};self.clip={};self.mesh={};self.worlds={};self.drawlist=defaultdict(list)
  self.files=[np.load('Scenes/Garden.npz'),np.load('Scenes/Kit/Gallery_base.npz'),np.load('Scenes/Kit/Corolla.npz')]
  self.tree=json.load(open('Scenes/Kit/Gallery_base.json'))
  self.art={'stand':'Saya.png','fly':'Saya_Flight.png','branch':'03_FloweringQuince.png','field':'04_BlossomField.png','house':'01_Glasshouse.png','cya':'Type/Mark.png','orbit':'Type/Orbit.png'}
  for name,v,f in [('world','world_v','world_f'),('plane','plane_v','plane_f'),('wind','wind_v','wind_f'),('sky','full','sky'),('accum','full','accum'),('light','full','extract'),('grade','full','grade')]:
   src=load('common')+'\n'
   pr=c.program(vertex_shader=src+load(v),fragment_shader=src+load(f))
   self.pr[name]=pr
   if name!='world':self.rect[name]=c.vertex_array(pr,[])
   uniforms(pr,res=self.res)
  self.main=self.buffer(1,True);self.all=self.buffer(1);self.light=self.buffer(2)
  self.final=self.buffer(1,bits='f1');self.high=None
  self.tex['pixel']=self.addtex(np.full((1,1,4),255,np.uint8))
  self.batches={}
  self.scale=1.;self.current=-1;self.matte=None
 def buffer(self,div=1,depth=False,bits='f2'):
  dim=tuple(n//div for n in self.res)
  a=self.c.texture(dim,4,dtype=bits);a.repeat_x=a.repeat_y=False
  return self.c.framebuffer([a],self.c.depth_renderbuffer(dim) if depth else None)
 def addtex(self,a):
  c=self.c
  ny,nx,nc=a.shape
  tex=c.texture((nx,ny),nc,np.ascontiguousarray(a).tobytes(),alignment=1)
  tex.repeat_x=False;tex.repeat_y=False
  if nx>1 and ny>1:
   tex.build_mipmaps();tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
   tex.anisotropy=4.
  return tex
 def get(self,key):
  if type(key)==tuple:
   clip,frame=key
   if clip not in self.clip:
    if clip in ('Motion/Saya1','Motion/Saya2','Motion/Saya4'):self.clip[clip]=AlphaPlate(self.c,Path('Art')/(clip+'.mov'))
    else:self.clip[clip]=Clip(self.c,Path('Art')/(clip+'.mp4'))
   return self.clip[clip].get(frame)
  if key in self.tex:return self.tex[key]
  if key.startswith('Metal/'):
   self.tex[key]=independent(self.c,key,key[-1])
   return self.tex[key]
  file=Path('Art')/self.art.get(key,(key+'.png'))
  a=np.asarray(Image.open(file).convert('RGBa'))
  self.tex[key]=self.addtex(a)
  return self.tex[key]
 def getmesh(self,name):
  if name in self.mesh:return self.mesh[name]
  c=self.c
  for d in self.files:
   if name+'_v' not in d:continue
   vb=c.buffer(d[name+'_v'].astype('f4').tobytes());ib=c.buffer(d[name+'_i'].astype('i4').tobytes())
   m=c.buffer(reserve=64*1024,dynamic=True)
   vao=c.vertex_array(self.pr['world'],[(vb,'3f 3f 4f','vert','norm','meta'),(m,'16f/i','pose')],ib)
   self.mesh[name]=vao,m,vb,ib
   return self.mesh[name]
  raise ValueError(name)
 def obj(self,name,mat):
  self.drawlist[name].append(mat)
 def draw(self,style,eye,target,roll=0,focal=.7,shift=(0,0),sun=None,bend=0,focus=5.,stop=0.):
  if not self.drawlist:return
  c=self.c;pr=self.pr['world']
  vp=camera(eye,target,roll)
  e=arr(eye)
  if sun is None:sun=e+vp[2]*22.+vp[1]*3.
  aperture=arr(self.pupil)*stop
  e=e+vp[:2].T@aperture
  dxy=arr(shift)+aperture*focal/focus+arr(self.jitter)
  uniforms(pr,view=matrix(vp),eye=tuple(e),style=style,bend=bend,lens=(focal,*dxy,0.),sun=tuple(sun),quince=0,F=self.f,amp=self.a)
  self.get('branch').use(0)
  c.enable_only(gl.DEPTH_TEST)
  for name,lst in self.drawlist.items():
   vao,m,_,_=self.getmesh(name)
   vals=np.asarray(lst,dtype='f4').transpose(0,2,1)
   if len(vals)>1024:raise ValueError(name)
   m.write(vals.tobytes());vao.render(instances=len(vals))
  self.drawlist.clear()
 def quad(self,name,texs=None,**kw):
  p=self.pr[name]
  if texs:
   for i,(k,t) in enumerate(texs.items()):
    t.color_attachments[0].use(i);p[k].value=i
  uniforms(p,**kw)
  self.rect[name].render(vertices=3)
 def sky(self,style,pt=(0,0)):
  self.c.enable_only(0)
  self.quad('sky',style=style,focus=pt,F=self.f,amp=self.a)
 def card(self,key,x=0,y=0,w=1,h=None,angle=0,ref=(.5,.5),alpha=1,tilt=(0,0),cut=(-1,-1,1,1),blade=(0.,-2.,2.,.0008),crop=(0.,0.,1.,1.),tint=(1.,1.,1.),expo=1.,sat=1.,contrast=1.,lift=0.,fx=0,lo='06061b',hi='fff4ed',pat=(.45,.37,207.,.56),aux=(0.,0.,0.,0.),op='over',roll=0):
  if alpha<=.00001 or abs(w)<.000001 or (h is not None and abs(h)<.000001):return
  if key=='stand' or key=='fly':
   key,scl,xx,yy=choose(key,self.current)
   if crop==(0.,0.,1.,1.):
    w/=scl
    if h is not None:h/=scl
    ref=(ref[0]*scl+xx,ref[1]*scl+yy)
   else:
    crop=(crop[0]*scl+xx,crop[1]*scl+yy,crop[2]*scl,crop[3]*scl)
  tex=self.get(key)
  if h is None:h=abs(w)*tex.height/tex.width*crop[3]/crop[2]
  c=self.c;pr=self.pr['plane']
  tint=vcol(tint)
  uniforms(pr,F=self.f,geo=(x,y,w,h),ori=(angle,*ref,0.),tilt=tilt,jitter=self.jitter,base=(alpha,expo,sat,contrast),tone=(*tint,lift),trim=cut,slant=blade,box=crop,art=pat,misc=aux,lo=vcol(lo),hi=vcol(hi),effect=fx,roll=roll,img=0)
  if self.matte is not None:
   clip,idx,direction=self.matte
   self.get((clip,idx)).use(1);uniforms(pr,bladeMask=1,wipe=direction)
  else:uniforms(pr,wipe=0)
  tex.use(0);c.enable_only(gl.BLEND)
  c.blend_func=(gl.ONE,gl.ONE) if op=='add' else ((gl.ZERO,gl.SRC_COLOR) if op=='multiply' else (gl.ONE,gl.ONE_MINUS_SRC_ALPHA))
  self.rect['plane'].render(mode=gl.TRIANGLE_STRIP,vertices=4)
 def scatter(self,t,x=0,y=0,spread=.4,spin=0,size=1,alpha=1,ink=0,n=86,seed=0):
  self.c.enable_only(gl.BLEND)
  self.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
  uniforms(self.pr['wind'],project=(t,spread,spin,size),shoot=(x,y,alpha,ink),jitter=self.jitter,seed=float(seed))
  self.rect['wind'].render(mode=gl.TRIANGLE_STRIP,vertices=4,instances=n)
 def solid(self,col,**args):self.card('pixel',fx=2,hi=col,**args)
 def render(self,j,s=None,high=False,layers=False):
  from score import Director
  n=s if s else self.s
  self.current=j
  c=self.c;self.stage=st=Director(self,j)
  self.all.use();self.all.clear()
  self.framesettings=st.effect()
  for k in range(n):
   h=(k+.5)/n-.5
   delta=h*st.shutter
   t=j+delta
   if not n%2:u=(k//2+.5)/max(1,n//2)
   else:u=(k//2+.5)/max(1,n//2+1)
   theta=(k//2)*2.399963+pi*(k%2)
   self.pupil=(math.sqrt(u)*cos(theta),math.sqrt(u)*sin(theta)) if n>1 else (0,0)
   self.jitter=(((k%4+.5)%4-2)*.219/self.h,((k*7+.5)%5-2.5)*.17/self.h) if n>=4 else (0.,0.)
   self.f=t;self.a=st.strike(t)
   self.main.use();self.main.clear()
   st.paint(t)
   self.all.use();c.enable_only(gl.BLEND);c.blend_func=gl.ONE,gl.ONE
   self.quad('accum',{'img':self.main},fac=1./n)
  c.enable_only(0)
  self.light.use();self.quad('light',{'img':self.all})
  self.light.color_attachments[0].build_mipmaps()
  if high and self.high is None:self.high=self.buffer(bits='f2')
  dest=self.high if high else self.final
  dest.use()
  self.quad('grade',{'img':self.all,'halo':self.light},F=float(j),**self.framesettings)
  self.jitter=(0.,0.);self.f=float(j);self.a=st.strike(j)
  if not layers:st.letters(j)
  if high:
   return dest.read(components=3,dtype='f2',alignment=1)
  return dest.read(components=3,alignment=1)
 def pic(self,j,s=None):
  return Image.frombytes('RGB',self.res,self.render(j,s)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
