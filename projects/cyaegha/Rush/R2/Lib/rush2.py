"""Cyaegha | revision 2. Camera rig for the two drops and the garden.
Run from Rush. All keys are absolute 60p frame numbers.
"""
from pathlib import Path
import os,sys,argparse,importlib,math,json,time
rev=Path(__file__).resolve().parents[1]
root=rev.parent
os.chdir(root)
base=rev/'Segments'
def project(k):return base/f'{int(k):02d}'/'Project'
def source(k):return project(k)/'Source'
def stage(j):
 return 1 if j<1813 else 2 if j<4261 else 3 if j<6709 else 4
sys.path.insert(0,str(root/'Segments/Shared'))
import act
from act import half,score,frame,decay
from PIL import Image,ImageDraw,ImageFont
folders=[source(k) for k in range(1,5)]+[rev/'Lib']
sys.path[:0]=list(map(str,folders))
original_path=act.artistPath
def lookup(n):
 for d in folders:
  if (d/n).is_file():return d/n
 return original_path(n)
act.artistPath=lookup
class Camera(act.Camera):
 def get(self,key):
  name=key[0] if isinstance(key,tuple) else key
  if name.startswith('Rev/'):
   _,k,art=name.split('/',2)
   path='../R2/Segments/%02d/Project/Art/%s'%(int(k),art)
   if isinstance(key,tuple):key=(path,key[1])
   else:self.art[key]=path+'.png'
  return super().get(key)
def route(j):
 for a,b,art in [(1237,1813,'velo1'),(1813,3541,'velo2'),(3541,3829,'windfall'),(3973,4405,'updraft'),(4621,5269,'hortus'),(5845,6997,'velo3'),(6997,8149,'velo4')]:
  if a<=j<b:return art
 return 'old'
class Driver:
 override=None
 def __init__(self,g,j):
  self.g=g;self.j=j;self.original=None
  name=self.override or route(j)
  if name=='old':
   self.original=act.ActDirector(g,j)
   self.shutter=self.original.shutter
   return
  self.artist=m=importlib.import_module(name)
  self.shutter=m.shutter(j) if hasattr(m,'shutter') else .328
 def strike(self,t):
  if self.original:return self.original.strike(t)
  if hasattr(self.artist,'strike'):return self.artist.strike(t)
  return decay((t-85+.47)%18.,4.6)
 def effect(self):
  if self.original:return self.original.effect()
  p=dict(chem=(.164,.106,1.06,.04),color=(1.047,1.048,1.,0.),smear=(0.,0.,0.,0.),
        burn=(.937,.976,1.,0.),slice=(0.,58.,0.,0.),fade=(0.,0.,0.,0.),slit=(0.,0.,0.,0.))
  if hasattr(self.artist,'effect'):self.artist.effect(self.j,p)
  return p
 def paint(self,t):
  if self.original:return self.original.paint(t)
  self.artist.paint(self.g,t)
 def letters(self,j):
  if self.original:return self.original.letters(j)
  if hasattr(self.artist,'crisp'):self.artist.crisp(self.g,j)
score.Director=Driver
def test():
 p=argparse.ArgumentParser()
 p.add_argument('--artist');p.add_argument('-f','--frames',type=int,nargs='+',required=True)
 p.add_argument('-s',type=int,default=7);p.add_argument('-w',type=int,default=960)
 p.add_argument('--cols',type=int,default=4);p.add_argument('--cell',type=int,default=310)
 p.add_argument('-o',default='test')
 p.add_argument('--at',type=int)
 a=p.parse_args()
 assert 320<=a.w<=1920 and a.w%16==0
 Driver.override=a.artist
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
