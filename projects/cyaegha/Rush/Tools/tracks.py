"""Premultiplied QuickTime plates, native 60 Hz. No keying or image stretching."""
from pathlib import Path
import math,atexit,subprocess as sp
from collections import OrderedDict
import cv2 as cv, numpy as np
import moderngl as gl
from PIL import Image
class AlphaPlate:
 def __init__(self,c,src):
  self.name=src;self.c=c
  self.proc=None;self.i=-1;self.frames=OrderedDict()
  self.w,self.n={'Saya1':(1300,240),'Saya2':(1700,480),'Saya4':(2200,600)}[src.stem]
  atexit.register(self.close)
 def close(self):
  if self.proc is None:return
  p=self.proc
  if p.poll() is None:p.terminate()
  p.stdout.close();p.wait()
  self.proc=None;self.i=-1
 def start(self,f):
  self.close()
  cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-threads','2','-filter_threads','2','-ss','%.9f'%(f/60.),'-i',str(self.name),'-map','0:v:0','-an','-sn','-dn','-pix_fmt','rgba','-fps_mode','passthrough','-threads','1','-f','rawvideo','pipe:1']
  self.proc=sp.Popen(cmd,stdout=sp.PIPE,stderr=sp.DEVNULL,bufsize=2**20)
  self.i=f-1
 def get(self,n):
  i=max(0,min(self.n-1,int(n)))
  if i in self.frames:return self.frames[i]
  if self.proc is None or i<=self.i or i-self.i>=4:self.start(i)
  while self.i<i:
   x=self.proc.stdout.read(4*self.w*self.w)
   if len(x)!=4*self.w*self.w:raise IOError((self.name,i,len(x)))
   self.i+=1
  if len(self.frames)>2:
   _,tex=self.frames.popitem(last=False)
  else:
   tex=self.c.texture((self.w,self.w),4,dtype='f1')
   tex.repeat_x=tex.repeat_y=False
  tex.write(x);tex.build_mipmaps()
  tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
  self.frames[i]=tex
  return tex
def choose(key,j):
 # Each interval has its own lead-in so blinks are clear of the eye match cuts.
 if key=='stand':
  f=j-877+14 if j<949 else j-949+48 if j<1093 else j-1093+219 if j<1220 else j-1525+308
  return ('Motion/Saya4',max(0,min(f,599))),.817,.0907,.091
 if key=='fly':
  f=j-913+122 if j<1201 else j-1201+33 if j<1381 else j-1417+244
  return ('Motion/Saya2',max(0,min(f,479))),1.056,.0000,.00054
 return None
def independent(c,key,n):
 base=Path('Art/Digits')/(str(n)+'.png')
 raw=np.asarray(Image.open(base).convert('RGBA'))[:,:,3].copy()
 cov=(raw.astype('f4')/255.)
 m=(raw>128).astype(np.uint8)
 d=cv.distanceTransform(m,cv.DIST_L2,cv.DIST_MASK_PRECISE)-cv.distanceTransform(1-m,cv.DIST_L2,cv.DIST_MASK_PRECISE)
 d-=np.sign(d)*.5
 h,w=d.shape;d+=(cov-m)
 soft=cv.resize(d,(w//4,h//4),interpolation=cv.INTER_AREA)
 coarse=cv.resize(cv.GaussianBlur(soft,(0,0),13.7),(w,h),interpolation=cv.INTER_CUBIC)
 mid=cv.resize(cv.GaussianBlur(soft,(0,0),3.5),(w,h),interpolation=cv.INTER_CUBIC)
 b=mid*.47+coarse*.53
 gy,gx=np.gradient(b)
 a=np.dstack((d,gx,gy,cov)).astype('f2')
 texture=c.texture((w,h),4,a.tobytes(),dtype='f2')
 texture.repeat_x=texture.repeat_y=False
 texture.build_mipmaps();texture.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
 return texture
