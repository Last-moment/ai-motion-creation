"""One section at a time. 1920 x 1080 previews and AE edit clips. No full-song render."""
from act import *
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp,hashlib
FPS=60
A_COMP='Cyaegha_Rush_%02d_1080p60_Preview.mp4'
def video_meta(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,codec_type,width,height,r_frame_rate,avg_frame_rate,time_base,start_pts,duration_ts,nb_frames,sample_rate,channels,profile,bit_rate','-of','json',str(path)]))['streams']
def assert_video(path,n,size=1920,audio=0):
 data=video_meta(path);x=next(r for r in data if r['codec_type']=='video')
 assert x['width']==size and x['height']==size*9//16 and x['avg_frame_rate']==x['r_frame_rate']=='60/1',x
 assert x['time_base']=='1/15360' and int(x['duration_ts'])==256*n and int(x['start_pts'])==0 and int(x['nb_frames'])==n,x
 if audio:
  a=next(r for r in data if r['codec_type']=='audio')
  assert int(a['start_pts'])==0 and int(a['duration_ts'])==audio and int(a['sample_rate'])==48000 and int(a['channels'])==2,a
def picture(p,size=1920):
 chroma='vflip,format=gbrp16le,zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=ordered,format=yuv420p'
 flags='aq-mode=3:aq-strength=0.84:psy-rd=0.94,0.08:qcomp=0.7:keyint=120:min-keyint=12:open-gop=0'
 quick=size==1920
 return ['ffmpeg','-v','error','-hide_banner','-n','-nostdin','-xerror','-threads','1','-filter_threads','3',
    '-f','rawvideo','-pix_fmt','rgba64le','-s','%dx%d'%(size,size*9//16),'-r','60','-i','pipe:0','-map','0:v:0','-an',
    '-vf',chroma,'-c:v','libx264','-preset','fast' if quick else 'slow','-crf','15' if quick else '15','-threads','12' if quick else '14',
    '-profile:v','high','-level:v','4.2' if quick else '5.1','-x264-params',flags,
    '-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360','-metadata','artist=USAO',str(p)]
class Pipe:
 def __init__(self,p,size=1920):
  self.pipe=sp.Popen(picture(p,size),stdin=sp.PIPE)
  self.thr=ThreadPoolExecutor(max_workers=1);self.future=None;self.n=0
 def send(self,b):
  if self.future:self.future.result()
  self.future=self.thr.submit(self.pipe.stdin.write,b)
  self.n+=1
 def close(self):
  if self.future:self.future.result()
  self.thr.shutdown()
  self.pipe.stdin.close()
  code=self.pipe.wait()
  if code:raise IOError(('encoder',code,self.n))
def shot(k,r,suffix=''):
 return project(k)/'Shots'/(r['name']+suffix+'.mp4')
def render(projectNo,options,suffix=''):
 projectDir=project(projectNo);g=None
 for idx,r in enumerate(timeline(projectNo),1):
  a,b,s=r['a'],r['b'],r['s']
  if idx not in options:continue
  target=shot(projectNo,r,suffix)
  if target.exists():
   assert_video(target,b-a)
   print('Verified, kept',target,flush=True);continue
  if not g:g=Camera(1920,s)
  cache=projectDir/'Cache'/('work_%s_%d.mp4'%(r['name'],os.getpid()))
  stream=Pipe(cache)
  with open(projectDir/'Check'/(target.stem+'_preview.txt'),'w',encoding='utf-8') as log:
   started=time.time()
   try:
    for j in range(a,b):
     data=g.render(j,s,True)
     stream.send(data)
     if (j-a)%36==0 or j==b-1:
      message='%s   %d / %d   %d   %.2f s'%(r['name'],j+1,b,s,time.time()-started)
      print(message,file=log,flush=True);print(message,flush=True)
   finally:stream.close()
  assert_video(cache,b-a)
  cache.rename(target)
  print('Verified',target.name,b-a,flush=True)
def run(args):
 sp.run(['ffmpeg','-loglevel','error','-nostdin','-hide_banner','-n','-xerror']+list(map(str,args)),check=True)
def sound(k):
 source=project(k)/'Art'/('USAO_%02d.wav'%k)
 rows=timeline(k);a=rows[0]['a'];b=rows[-1]['b']
 if not source.exists():
  run(['-i','Music/Whole.wav','-map','0:a:0','-af','atrim=start_sample=%d:end_sample=%d,asetpts=PTS-STARTPTS,apad=whole_len=%d'%(800*a,800*b,800*(b-a)),'-c:a','pcm_s24le',source])
 assert int(video_meta(source)[0]['duration_ts'])==(b-a)*800
 return source
def main(k):
 c=project(k);sections=timeline(k);A=sections[0]['a'];B=sections[-1]['b']
 manifest=c/'Source'/'preview.ffconcat';names=['ffconcat version 1.0']
 expected=A;stamp=None
 for r in sections:
  p=shot(k,r);n=r['b']-r['a']
  assert r['a']==expected
  assert_video(p,n)
  extra=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=extradata','-show_data','-of','json',str(p)])
  if not stamp:stamp=extra
  assert extra==stamp,p
  names.extend(["file '../Shots/"+p.name+"'",'duration %.11f'%(n/60.)])
  expected=r['b']
 manifest.write_text('\n'.join(names)+'\n','utf8')
 wav=sound(k)
 target=c.parent/'Preview'/(A_COMP%k)
 if not target.exists():
  temp=c/'Cache'/('mux_%d.mp4'%os.getpid())
  run(['-f','concat','-safe','0','-auto_convert','0','-i',manifest,'-i',wav,'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-metadata','artist=USAO','-metadata','title=Cyaegha / %02d'%k,
       '-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360','-movflags','+faststart+write_colr',temp])
  assert_video(temp,B-A,1920,800*(B-A));temp.rename(target)
 assert_video(target,B-A,1920,800*(B-A))
 print('VALID',target,A,B,'samples',(B-A)*800,flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('k',type=int,choices=[3,4]);parser.add_argument('cuts',nargs='*',type=int)
 parser.add_argument('--suffix',default='');parser.add_argument('--join',action='store_true');parser.add_argument('--all',action='store_true')
 args=parser.parse_args()
 if args.cuts or args.all:render(args.k,args.cuts if args.cuts else list(range(1,29)),args.suffix)
 if args.join:main(args.k)
