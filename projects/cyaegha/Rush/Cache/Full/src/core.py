"""Full timeline. Integer positions are 60 Hz compositing units, cuts are half open."""
from pathlib import Path
import os,sys,subprocess as sp,math,json,time,hashlib,importlib
import numpy as np
import cv2 as cv
cv.setNumThreads(2)
cwd=Path(__file__).resolve().parents[1]
root=cwd.parents[1]
os.chdir(root)
tmp=cwd/'tmp';qc=cwd/'qc';clips=cwd/'shots'
for d in [tmp,qc,clips,cwd/'plates',cwd/'logs']:d.mkdir(exist_ok=True)
cfg=json.loads((cwd/'src'/'timeline.json').read_text(encoding='utf8'))
plan=cfg['scenes']
assert plan[0][1]==0 and plan[-1][2]==8537 and all(a[2]==b[1] for a,b in zip(plan,plan[1:]))
ref=[root/q for q in cfg['reference']]
def read_meta(p):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
def source(mode):
 part,*override=mode.split('.')
 if part=='main':
  sys.path.insert(0,str(root/'Segments/Shared'))
  engine=importlib.import_module('act')
 elif part=='rev':
  sys.path.insert(0,str(root/'R2/Lib'))
  engine=importlib.import_module('rush2')
 else:
  sys.path.insert(0,str(root/'Cache'/part/'src'))
  engine=importlib.import_module('scene')
  if override:importlib.import_module(override[0])
 return engine.Camera
def manifest():
 dataset=np.lib.format.open_memmap(tmp/'frames.npy','w+',dtype='uint8',shape=(8537,180,320,3))
 for src,a,b in zip(ref,(0,1813,4261),(1813,4261,8537)):
  v=read_meta(src)['streams'][0]
  assert v['nb_frames']==str(b-a) and v['avg_frame_rate']=='60/1'
  print(a,b,src,flush=True)
  p=sp.Popen(['ffmpeg','-nostdin','-v','error','-xerror','-threads','5','-filter_threads','2','-i',str(src),'-an','-vf','scale=320:180:flags=area,format=rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
  for h in range(a,b):
   line=p.stdout.read(320*180*3)
   dataset[h]=np.frombuffer(line,np.uint8).reshape(180,320,3)
  assert not p.stdout.read() and p.wait()==0
  dataset.flush()
 print('Reference complete',flush=True)
def frames():return np.load(tmp/'frames.npy',mmap_mode='r')
def scan(label,increment=1,samples=3,width=416):
 scene=next(row for row in plan if row[0]==label)
 _,a,b,mode,_=scene
 Base=source(mode)
 original=frames()
 class Probe(Base):
  def get(self,key):
   if isinstance(key,tuple) and hasattr(self,'seen'):
    self.seen.add((str(key[0]),float(key[1])))
   return super().get(key)
 g=Probe(width,samples)
 t=time.time();diff=[];sources={};rows=[]
 for j in sorted(set([*range(a,b,increment),b-1])):
  g.seen=set()
  rgb=cv.resize(np.asarray(g.pic(j)),(320,180),interpolation=cv.INTER_AREA)
  sources[j]=sorted(g.seen)
  x=cv.resize(rgb,(144,81),interpolation=cv.INTER_AREA)
  y=cv.resize(original[j],(144,81),interpolation=cv.INTER_AREA)
  z=cv.absdiff(x,y).mean()
  diff.append((j,float(z),float(cv.absdiff(rgb,original[j]).mean())))
  if z>=16 and len(rows)<8:rows.append(np.vstack([original[j],rgb]))
  if (j-a)%100==0:print(label,j,round(z,2),round(time.time()-t,2),flush=True)
 if rows:cv.imwrite(str(qc/(label+'_exception.jpg')),np.hstack(rows)[:,:,::-1])
 (qc/(label+'_keys.json')).write_text(json.dumps(sources))
 np.savetxt(qc/(label+'.csv'),diff,delimiter=',',fmt='%i,%.4f,%.4f')
 m=np.asarray(diff)
 print('CHECK',label,mode,round(time.time()-t,2),'mean/p90/max',np.percentile(m[:,1],[50,90,100]).round(2), 'worst',int(m[np.argmax(m[:,1]),0]),flush=True)
def multi(names,step=1,samples=3):
 failures=[]
 for i in plan:
  if names and i[0] not in names:continue
  p=sp.run([sys.executable,'-B','-u',str(Path(__file__).resolve()),'scan',i[0],str(step),str(samples)])
  if p.returncode!=0:failures.append(i[0])
 print('CHECKLIST DONE',failures,flush=True)
 if failures:raise RuntimeError(failures)
if __name__=='__main__':
 if sys.argv[1]=='ref':manifest()
 if sys.argv[1]=='scan':scan(sys.argv[2],*map(int,sys.argv[3:]))
 if sys.argv[1]=='multi':multi(sys.argv[4:],int(sys.argv[2]),int(sys.argv[3]))
