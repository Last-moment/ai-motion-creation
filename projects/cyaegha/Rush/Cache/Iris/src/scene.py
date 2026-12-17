"""Cyaegha / requested inserts only. All frames refer to the original 60p clock."""
from pathlib import Path
import os,sys,time,math,subprocess as sp,importlib
import numpy as np
import cv2 as cv
cv.setNumThreads(1)
here=Path(__file__).resolve().parent
tmp=here.parent
root=tmp.parents[1]
os.chdir(root)
sys.path.insert(0,str(root/'Segments/Shared'))
import act
from act import Camera,score
from preview import Pipe,assert_video,video_meta,run
sys.path.insert(0,str(here))
library=[root/f'R2/Segments/{k:02d}/Project/Source' for k in (2,3,4)]
sys.path+=list(map(str,library))+[str(root/'R2/Lib')]
legacy=act.artistPath
def look(n):
 if (here/n).is_file():return here/n
 try:return legacy(n)
 except FileNotFoundError:
  for d in library:
   if (d/n).is_file():return d/n
  raise
act.artistPath=look
import lens
lens.install()
class Director(act.ActDirector):
 def __init__(self,g,j):
  super().__init__(g,j)
  if 4153<=j<4405:
   self.artist=importlib.import_module('breeze')
   self.shutter=self.artist.shutter(j)
  elif 5845<=j<5989:
   self.artist=importlib.import_module('floruit')
   self.shutter=.331
  elif 6421<=j<6644 and (here/'vault.py').exists():
   self.artist=importlib.import_module('vault')
  if 6133<=j<6421:self.shutter=.327
  elif 6709<=j<6853:self.shutter=.334
  elif 6997<=j<7429:self.shutter=.332
  elif 7573<=j<7861:self.shutter=.34
 def effect(self):
  if self.j<4261:
   from dawn import effect
   x=super().effect()
   return x
  return super().effect()
score.Director=Director
from PIL import Image,ImageDraw,ImageFont
def photo(out,fs,cols=5,user=284,w=720,s=7):
 g=Camera(w,s)
 h=round(user*9/16)
 panel=Image.new('RGB',(cols*(user+1),(h+1)*math.ceil(len(fs)/cols)),(9,11,20));d=ImageDraw.Draw(panel)
 font=ImageFont.truetype('consolab.ttf',12)
 for i,j in enumerate(fs):
  p=g.pic(j)
  x=i%cols*(user+1);y=i//cols*(h+1)
  panel.paste(p.resize((user,h),Image.Resampling.LANCZOS),(x,y))
  d.text((x+6,y+h-15),str(j),font=font,fill=(255,227,203),stroke_width=1,stroke_fill='black')
 panel.save(tmp/'qc'/f'{out}.jpg',quality=95,subsampling=0)
def proof(a,b,name,w=384,s=4):
 g=Camera(w,s)
 base=tmp/'qc'
 zs=[]
 panel=Image.new('RGB',(5*256,144*math.ceil((b-a)/50)),(9,11,23))
 d=ImageDraw.Draw(panel);font=ImageFont.truetype('consolab.ttf',13)
 for j in range(a,b):
  f=g.pic(j);n=j-a
  if n%10==0:
   i=n//10;x=256*(i%5);y=144*(i//5)
   panel.paste(f.resize((256,144),Image.Resampling.LANCZOS),(x,y));d.text((x+5,y+127),str(j),font=font,fill=(248,224,198),stroke_width=1,stroke_fill='black')
  zs.append(cv.cvtColor(cv.resize(np.array(f),(320,180),interpolation=cv.INTER_AREA),cv.COLOR_RGB2GRAY))
 panel.save(base/f'{name}.jpg',quality=95,subsampling=0)
 import pace
 speed=pace.sweep(np.stack(zs));p=speed[:,2];l=np.array(zs).mean((1,2))
 d=np.array([np.median(p[i:i+12]) for i in range(0,len(p)-3,12)])
 np.savetxt(base/(name+'.csv'),np.c_[np.arange(a,b-1),speed,l[:-1]],fmt='%.5f',delimiter=',')
 print(name,'%.3f %.3f'%(d.mean(),d.std()/d.mean()),np.round(d,1),flush=True)
def output(a,b,s,tag):
 name=tmp/'shots'/(tag+'.mp4')
 if name.exists():
  assert_video(name,b-a);print('KEPT',name);return
 stage=tmp/'tmp'/(tag+'_%d.mp4'%os.getpid())
 g=Camera(1920,s)
 enc=Pipe(stage,1920);clock=time.time()
 try:
  for j in range(a,b):
   enc.send(g.render(j,s,True))
   if (j-a)%36==0 or j+1==b:print(tag,'F%d / %d'%(j,b-1),round(time.time()-clock,2),flush=True)
 finally:enc.close()
 assert_video(stage,b-a);stage.rename(name)
 print('READY',name,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='fps':
  a,b,w,s=map(int,sys.argv[2:6])
  proof(a,b,sys.argv[6],w,s)
 if sys.argv[1]=='shots':
  for chunk in sys.argv[2:]:
   a,b,s,tag=chunk.split(',')
   sp.run([sys.executable,'-B','-u',str(Path(__file__).resolve()),'shot',a,b,s,tag],check=True)
 if sys.argv[1]=='shot':
  output(*map(int,sys.argv[2:5]),sys.argv[5])
 if sys.argv[1]=='photo':
  k,w,s,n,user,frames=sys.argv[2:]
  photo(k,list(map(int,frames.split(','))),int(n),int(user),int(w),int(s))
