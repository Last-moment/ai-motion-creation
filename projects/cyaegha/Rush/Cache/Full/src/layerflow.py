"""Source-layer motion vectors in UV coordinates. No composited shot is retimed."""
from core import *
from functools import lru_cache
def folder(k):
 return cwd/'plates'/k.replace('/','_')
def file(k,i):
 return folder(k)/('%04d.npy'%i)
@lru_cache(maxsize=1)
def estimator():
 flow=cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_MEDIUM)
 flow.setFinestScale(1)
 flow.setPatchStride(3)
 flow.setVariationalRefinementIterations(4)
 return flow
def estimate(a,b):
 h,w=a.shape
 flow=estimator()
 u=flow.calc(a,b,None)
 v=flow.calc(b,a,None)
 # Use both prediction directions to handle changing contours at the edge of a layer.
 f=np.concatenate([u,v],axis=-1)
 f*=np.array([1./w,1./h,1./w,1./h],np.float32)
 f=np.nan_to_num(f,nan=0.,posinf=0.,neginf=0.)
 return np.clip(f,-.255,.255).astype('f2')
def write(k,i,f):
 dest=file(k,i)
 if dest.is_file():return
 dest.parent.mkdir(exist_ok=True)
 x=dest.with_suffix('.%d.npy'%os.getpid())
 np.save(x,f)
 if not dest.exists():x.rename(dest)
def prep(k):
 src=root/'Art'/(k+'.mp4')
 if k=='Local/Sylvan':src=root/'Segments/03/Project/Art/Sylvan.mp4'
 a=read_meta(src)['streams'][0]
 w=960
 h=round(w*a['height']/a['width'])
 n=int(a['nb_frames'])
 folder(k).mkdir(exist_ok=True)
 print('Preparing',k,n,w,h,flush=True)
 cmd=['ffmpeg','-nostdin','-v','error','-threads','3','-filter_threads','2','-i',str(src),'-map','0:v','-vf','scale=%d:%d:flags=area,format=gray'%(w,h),'-f','rawvideo','-']
 p=sp.Popen(cmd,stdout=sp.PIPE)
 prev=None;st=time.time()
 for i in range(n):
  nxt=np.frombuffer(p.stdout.read(w*h),np.uint8).reshape(h,w)
  if prev is not None and not file(k,i-1).is_file():write(k,i-1,estimate(prev,nxt))
  prev=nxt
  if (i+1)%64==0:print(k,i+1,round(time.time()-st,1),flush=True)
 assert not p.stdout.read() and p.wait()==0
 print('LAYER',k,round(time.time()-st,1),flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:prep(k)