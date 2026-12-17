"""High precision render plus the clean shots and independent RGBA inserts for AE.
Run from Rush via Tools/Make.ps1. PAL/NTSC conversions are not used: 800 samples/frame.
"""
from frame import *
from score import Director,NF
import argparse
from concurrent.futures import ThreadPoolExecutor
class Out:
 def __init__(self,name,w,h,threads=6,audio=None,alpha=False,quality=5):
  self.path=Path(name);self.path.parent.mkdir(parents=True,exist_ok=True)
  pix='gbrap16le' if alpha else 'gbrp16le'
  dst='yuva444p10le' if alpha else 'yuv444p10le'
  cmd=['ffmpeg','-n','-nostdin','-hide_banner','-v','error','-filter_threads','2','-threads','1',
       '-f','rawvideo','-s','%dx%d'%(w,h),'-pix_fmt','rgba64le','-r','60','-i','-']
  if audio:
   a,b=audio
   cmd+=['-ss','%.12f'%(a/60.),'-t','%.12f'%((b-a)/60.),'-i','Music/Whole.wav','-map','0:v','-map','1:a','-c:a','pcm_s24le']
  cmd+=['-vf',('vflip,format='+pix+',zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=ordered,format='+dst),
        '-c:v','prores_ks','-vendor','apl0','-profile:v','4','-threads',str(threads),'-qscale:v',str(quality),
        '-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-color_range','tv',
        '-movflags','+write_colr','-metadata','artist=USAO','-metadata','title=Cyaegha / '+self.path.stem,str(self.path)]
  self.p=sp.Popen(cmd,stdin=sp.PIPE)
  self.io=ThreadPoolExecutor(max_workers=1);self.job=None;self.last=0
 def send(self,data):
  if self.job:self.job.result()
  self.job=self.io.submit(self.p.stdin.write,data)
  self.last+=1
 def close(self):
  self.io.shutdown()
  self.p.stdin.close()
  rc=self.p.wait()
  if rc or not self.last:raise RuntimeError((self.path,rc))
# The last stage preserves graded optical effects when the foreground is isolated.
def mixer(g):
 c=g.c
 common=load('common')+'\n'
 p=c.program(vertex_shader=common+load('full'),fragment_shader=common+load('difference'))
 g.pr['diff']=p
 g.rect['diff']=c.vertex_array(p,[])
def separate(g,front,base):
 g.c.enable_only(0)
 g.packed.use();g.quad('diff',{'front':front,'basePlane':base,'shape':g.silhouette})
 return g.packed.read(components=4,dtype='u2',alignment=1)
types=[('Artist',109,217),('Story',234,353),('Type',1237,1381)]
shots=[('Light',949,1021,'sub'),('Night',1021,1057,'sub'),('Digits',1093,1184,'num'),('Portrait',1237,1381,'sub'),('Upturn',1405,1453,'sub'),('Cover',1669,1813,'cov')]

def belongs(key,mode):
 if mode=='sub':return key in ('stand','fly') or (isinstance(key,tuple) and key[0]=='Motion/Saya1')
 if mode=='num':return isinstance(key,str) and key.startswith(('Digits/','Metal/'))
 if mode=='cov':return key=='Jacket'
 return False
def suppress(g):
 card=g.card
 def wrapped(key,*args,**kw):
  if g.isolate and belongs(key,g.isolate):return
  card(key,*args,**kw)
 g.card=wrapped;g.isolate=None
 g.silhouette=g.buffer()
 g.fore=g.buffer()
def getShape(g,mode,j):
 # Foreground is opaque in the actual silhouette, and includes the surrounding soft radiance.
 g.silhouette.use();g.silhouette.clear()
 card,sky,draw,obj,scatter=g.card,g.sky,g.draw,g.obj,g.scatter
 def isolate(key,*args,**kw):
  if belongs(key,mode):card(key,*args,**kw)
 def no(*args,**kw):pass
 g.isolate=None;g.card=isolate;g.sky=g.obj=g.draw=g.scatter=no
 try:
  g.jitter=(0.,0.);g.f=float(j);g.a=g.stage.strike(j)
  g.stage.paint(float(j))
 finally:
  g.card,g.sky,g.draw,g.obj,g.scatter=card,sky,draw,obj,scatter
def schedule(j,s):
 if j<373 or 589<=j<715 or 1381<=j<1426:s=round(s*1.33)
 elif 373<=j<525 or 715<=j<839:s=round(s*.54)
 if 1230<=j<=1251 or 1368<=j<=1380 or 1520<=j<=1538 or 1660<=j<=1676:s=round(s*1.35)
 return max(2,round(s/2)*2)
def main():
 p=argparse.ArgumentParser()
 p.add_argument('-w',type=int,default=2560);p.add_argument('-s',type=int,default=28)
 p.add_argument('--test',action='store_true')
 p.add_argument('--film-only',action='store_true');p.add_argument('--layers-only',action='store_true')
 p.add_argument('--section',default='');p.add_argument('--version',default='R02')
 opt=p.parse_args()
 if not opt.version.isalnum():raise ValueError(opt.version)
 a,b=0,NF;w=opt.w;s=opt.s
 path=Path('Review/ProRes' if opt.test else 'Render')/opt.version
 path.mkdir(exist_ok=True,parents=True)
 film=path/('Cyaegha_Rush_'+opt.version+'_4444.mov')
 clean=[(k,a,b) for k,a,b,m in shots]+[r for r in types if r[0]!='Type']
 opens={};filelist=[(k,a,b,True) for k,a,b in types]+[(k,a,b,True) for k,a,b,_ in shots]+[(k+'_Base',a,b,False) for k,a,b in clean]
 if opt.section:
  ranges=[(a,b) for k,a,b,_ in filelist if k==opt.section]
  a,b=ranges[0]
  opt.layers_only=True
 if opt.film_only:filelist=[]
 if opt.test:
  w=1152;s=6
 if not opt.test:
  if not opt.layers_only and film.exists():raise FileExistsError(film)
  for name,m,n,alpha in filelist:
   f=path/(name+'.mov')
   if n>a and m<b and f.exists():raise FileExistsError(f)
 g=Frame(w,s)
 mixer(g);suppress(g)
 main=None
 if not opt.layers_only:main=Out(film,w,g.h,8,(a,b),False,5)
 steps=range(a,b) if not opt.test else [40,125,260,370,631,790,962,991,1045,1109,1154,1174,1195,1212,1237,1247,1263,1288,1376,1419,1433,1487,1548,1697,1751,1784]
 log=open(path/'render.txt','w',encoding='utf8')
 start=time.perf_counter()
 try:
  for j in steps:
   for name,m,n,alpha in filelist:
    if not m<=j<n:continue
    if name not in opens:opens[name]=Out(path/(name+'.mov'),w,g.h,4,None,alpha,5 if alpha else 5)
   for name,m,n,alpha in filelist:
    if n<=j and name in opens:opens.pop(name).close()
   tpe=next((k for k,c,d in types if c<=j<d),None) if not opt.film_only else None
   part=next(((k,s0) for k,c,d,s0 in shots if c<=j<d),None) if not opt.film_only else None
   if opt.layers_only and not (part or tpe):continue
   q=schedule(j,s)
   g.isolate=None
   if not (part or tpe):
    final=g.render(j,q,True,False)
   else:
    # First the fully graded, naturally exposed image without the vector press.
    base=g.render(j,q,True,True)
    if part:
     g.c.copy_framebuffer(g.fore,g.high)
     if tpe:
      g.high.use();g.stage.letters(j);final=g.words(g.high)
     else:final=base
     name,kind=part
     g.isolate=kind
     cleanplate=g.render(j,q,True,True)
     opens[name+'_Base'].send(cleanplate)
     g.isolate=None
     getShape(g,kind,j)
     opens[name].send(separate(g,g.fore,g.high))
    else:
     opens[tpe+'_Base'].send(base)
     g.high.use();g.stage.letters(j);final=g.words(g.high)
    if tpe:
     g.main.use();g.main.clear()
     g.stage.letters(j)
     opens[tpe].send(g.words(g.main,1))
   if main:main.send(final)
   if opt.test or j%30==0:
    line='%04d  of  %04d  |  %d samples  |  %.2fs'%(j,b,q,time.perf_counter()-start)
    print(line,file=log,flush=True);print(line,flush=True)
 finally:
  if main:main.close()
  for o in opens.values():o.close()
  log.close()
 print('COMPLETE',path,round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':main()
