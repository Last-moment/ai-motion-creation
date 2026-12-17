"""Cyaegha / USAO. Shared camera, shader mounting and low-res inspection.
Run from the Rush directory. Short previews and final master take distinct paths.
"""
from pathlib import Path
import os,sys,argparse,importlib,math,json,time
base=Path(__file__).resolve().parents[1]
root=base.parent
os.chdir(root)
sys.path[:0]=[str(root/'Tools'),str(base/'03/Project/Source'),str(base/'04/Project/Source')]
os.environ['PYTHONDONTWRITEBYTECODE']='1'
import frame
def project(k):return base/f'{int(k):02d}'/'Project'
def source(k):return project(k)/'Source'
def artistPath(n):
 for folder in [source(3),source(4),base/'Shared',root/'Tools']:
  p=folder/n
  if p.is_file():return p
 raise FileNotFoundError(n)
def read(n):return artistPath(n+'.glsl').read_text(encoding='utf-8-sig')
frame.load=read
import half,score
from frame import Frame,decay
from PIL import Image,ImageDraw,ImageFont
class Camera(Frame):
 def get(self,key):
  k=key[0] if isinstance(key,tuple) else key
  if k.startswith('Local/'):
   sub=3 if self.current<6709 else 4
   a='../Segments/%02d/Project/Art/'%sub+k[6:]
   if isinstance(key,tuple):key=(a,key[1])
   else:self.art[key]=a+'.png'
  return super().get(key)
def stage(j):return 3 if j<6709 else 4
def timeline(k):
 return json.loads((source(k)/'cut.json').read_text(encoding='utf8'))
def which(j):
 return next(r['artist'] for r in timeline(stage(j)) if r['a']<=j<r['b'])
class ActDirector(half.Reel):
 override=None
 def __init__(self,g,j):
  if j<4261:return super().__init__(g,j)
  self.g=g;self.j=j
  self.artist=importlib.import_module(self.override or which(j))
  self.shutter=self.artist.shutter(j) if hasattr(self.artist,'shutter') else .401
 def strike(self,t):
  if self.j<4261:return super().strike(t)
  if hasattr(self.artist,'strike'):return self.artist.strike(t)
  phase=(t-4261+.44)%36.
  return max(decay(phase,4.96),decay(phase-18.,4.73)*(.92 if t>5844 else .674)) if t<8162. else 0.
 def effect(self):
  j=self.j
  if j<4261:return super().effect()
  p=dict(chem=(.164,.106,1.06,.04),color=(1.047,1.048,1.,0.),smear=(0.,0.,0.,0.),
        burn=(.937,.976,1.,0.),slice=(0.,58.,0.,0.),fade=(0.,0.,0.,0.),slit=(0.,0.,0.,0.))
  if hasattr(self.artist,'effect'):self.artist.effect(j,p)
  return p
score.Director=ActDirector
def test():
 p=argparse.ArgumentParser()
 p.add_argument('--artist');p.add_argument('-f','--frames',type=int,nargs='+',required=True)
 p.add_argument('-s',type=int,default=7);p.add_argument('-w',type=int,default=960)
 p.add_argument('--cols',type=int,default=4);p.add_argument('--cell',type=int,default=310)
 p.add_argument('-o',default='test')
 p.add_argument('--at',type=int)
 a=p.parse_args()
 assert a.w<=1920 and a.w%16==0
 ActDirector.override=a.artist
 folder=project(a.at or stage(max(a.frames)))/'Check'
 g=Camera(a.w,a.s)
 cols=min(len(a.frames),a.cols);h=round(a.cell*9/16);w=a.cell
 start=time.time()
 board=Image.new('RGB',(w*cols,(h+21)*math.ceil(len(a.frames)/cols)),(13,16,28))
 draw=ImageDraw.Draw(board)
 ft=ImageFont.truetype('consola.ttf',14)
 for i,j in enumerate(a.frames):
  im=g.pic(j)
  im.save(folder/f'{a.o}_{j}.jpg',quality=96,subsampling=0)
  x=(i%cols)*w;y=(i//cols)*(h+21)
  board.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y))
  draw.text((x+7,y+h+2),f'F {j}  /  {j//3600:02d}:{j//60%60:02d}:{j%60:02d}',fill=(249,191,160),font=ft)
 board.save(folder/(a.o+'.jpg'),quality=94,subsampling=0)
 print('STILLS',len(a.frames),round(time.time()-start,3),folder/(a.o+'.jpg'),flush=True)
if __name__=='__main__':test()
