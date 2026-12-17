"""120 Hz online. Every original compositing unit owns two shutter centres.
Use the original integer edit index for events, cuts, sprite sheets and colour hits.
"""
from core import *
from concurrent.futures import ThreadPoolExecutor
W,H,RATE=2560,1440,120
EXT='.mp4'
def outname(tag):return clips/(tag+EXT)
def renderer(base):
 import moderngl as gl
 from math import cos,sin
 from score import Director
 import snap
 redirect=snap.enable()
 class Master(base):
  def __init__(self,width,samples,blend):
   super().__init__(width,samples)
   self.sampler=None
   if blend:
    from plate120 import Sampler
    self.sampler=Sampler(self,super().get)
  def get(self,key):
   if getattr(self,'sampler',None) is not None and isinstance(key,tuple):
    return self.sampler.fetch(key,self.current,self.sub)
   return super().get(key)
  def expose(self,j,sub,n,words=True):
   # Midpoints of the two equal exposures on either side of the 60 Hz tick.
   # Both samples stay inside their parent cut, also on beat-triggered wipes.
   self.current=j
   self.sub=sub
   clock=j+sub
   c=self.c;self.stage=st=Director(self,j)
   self.all.use();self.all.clear()
   self.framesettings=st.effect()
   duration=min(.474,st.shutter*(.624 if 5761<=j<7429 else .566))
   if redirect:duration=snap.optics(clock,duration,self.framesettings)
   for k in range(n):
    h=(k+.5)/n-.5
    t=clock+h*duration
    u=(k//2+.5)/max(1,(n+1)//2)
    theta=(k//2)*2.399963+math.pi*(k%2)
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
   if words and self.high is None:self.high=self.buffer(bits='f2')
   dest=self.high if words else self.final
   dest.use()
   self.quad('grade',{'img':self.all,'halo':self.light},F=float(clock),**self.framesettings)
   self.jitter=(0.,0.);self.f=float(clock);self.a=st.strike(clock)
   st.letters(clock if j<1813 else j)
   if words:return self.words(dest)
   return dest.read(components=3,alignment=1)
 return Master
def ff_args(p):
 filt='vflip,format=gbrp16le,zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=ordered,format=yuv420p'
 flags='aq-mode=3:aq-strength=0.84:psy-rd=0.94,0.08:qcomp=0.7:keyint=240:min-keyint=18:open-gop=0:vbv-maxrate=228000:vbv-bufsize=264000'
 return ['ffmpeg','-hide_banner','-v','error','-xerror','-nostdin','-n','-threads','1','-filter_threads','4','-f','rawvideo','-pix_fmt','rgba64le','-s',f'{W}x{H}','-r','120','-i','pipe:0','-map','0:v:0','-an','-vf',filt,'-c:v','libx264','-preset','slow','-crf','14.5','-threads','13','-profile:v','high','-level:v','5.2','-x264-params',flags,'-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movie_timescale','15360','-video_track_timescale','15360','-metadata','artist=USAO',str(p)]
def valid(p,n):
 v=read_meta(p)['streams'][0]
 assert (v['width'],v['height'],v['codec_name'],v['pix_fmt'])==(W,H,'h264','yuv420p'),v
 assert v['avg_frame_rate']==v['r_frame_rate']=='120/1',v
 assert int(v['nb_frames'])==n and int(v['duration_ts'])==128*n and v['time_base']=='1/15360' and v['start_pts']==0,v
 assert v['color_space']=='bt709' and v['color_transfer']=='bt709' and v['color_primaries']=='bt709' and v['color_range']=='tv',v
 return v
def seal(path,dst,n):
 # Keep all coded slices unchanged. Declare Rec.709 + limited range
 # both on the AVC VUI and in the nclx atom (zscale can clear two fields).
 assert not dst.exists()
 fixed=tmp/('sealed_'+path.name)
 sp.run(['ffmpeg','-nostdin','-n','-hide_banner','-loglevel','error','-xerror','-i',str(path),'-map','0:v:0','-c:v','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-movflags','+write_colr','-movie_timescale','15360','-video_track_timescale','15360',str(fixed)],check=True)
 valid(fixed,n)
 fixed.rename(dst)
def render(tag,blend=True,testing=False):
 _,a,b,mode,n=next(row for row in plan if row[0]==tag)
 dst=outname(tag)
 if dst.exists() and not testing:
  valid(dst,2*(b-a));print('CHECKED',tag,flush=True);return
 if testing:
  b=min(b,a+18)
  dst=tmp/('test_'+tag+'_'+str(os.getpid())+'.mp4')
 cam=renderer(source(mode))(W,n,blend)
 path=tmp/(tag+'_'+str(os.getpid())+'.mp4')
 t=time.time();writer=sp.Popen(ff_args(path),stdin=sp.PIPE,bufsize=0)
 from threading import Lock
 # A single queued frame keeps the encoder fed without a large raw frame cache.
 def write(buf):
  v=memoryview(buf)
  while v:
   count=writer.stdin.write(v)
   if not count:raise IOError("encoder stopped")
   v=v[count:]
 future=None
 print('BEGIN',tag,mode,a,b,n,'time',time.strftime('%H:%M:%S'),flush=True)
 try:
  with ThreadPoolExecutor(max_workers=1) as pool:
   for i in range(2*a,2*b):
    buf=cam.expose(i//2,.25 if i%2 else -.25,n)
    assert len(buf)==W*H*8
    if future:future.result()
    future=pool.submit(write,buf)
    if (i-2*a)%96==0 or i==2*b-1:
     print('FRAME',tag,i+1,2*b,round(time.time()-t,2),time.strftime('%H:%M:%S'),flush=True)
   if future:future.result()
 finally:
  writer.stdin.close()
  rc=writer.wait()
 if rc:raise RuntimeError(('encoder',rc,tag))
 seal(path,dst,2*(b-a))
 print('READY',tag,dst.stat().st_size,round(time.time()-t,2),flush=True)
def batch(names):
 fails=[]
 for label in names:
  n,_,_,_,_=next(row for row in plan if row[0]==label)
  a=sp.run([sys.executable,'-B','-u',str(Path(__file__).resolve()),'render',label])
  if a.returncode:fails.append(label)
 print('BATCH FINISHED',len(names),'errors',fails,flush=True)
 if fails:raise RuntimeError(fails)
if __name__=='__main__':
 if sys.argv[1]=='batch':batch(sys.argv[2:])
 if sys.argv[1] in ('render','test'):render(sys.argv[2],sys.argv[2] not in ['first','vault'],sys.argv[1]=='test')
