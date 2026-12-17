"""Assemble the final 120 Hz timeline without recoding any picture or sound."""
from audit120 import *
music=root/'Music/USAO.mp4'
out=root/'Full'/'Cyaegha_USAO_1440p120.mp4'
original_aac='f19a3d664887c36fd8ce9066dac60e36af24caf7ebc43a62d089314690c6c585'
def sha(path):
 with path.open('rb') as f:
  return hashlib.file_digest(f,'sha256').hexdigest()
def head(path):
 c=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=extradata_hash','-show_data_hash','sha256','-of','csv=p=0',str(path)])
 return c.decode().strip()
def packets(path,typ):
 q=['ffprobe','-v','error','-select_streams',typ+':0','-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,dts,duration,flags,data_hash','-of','json',str(path)]
 return json.loads(sp.check_output(q))['packets']
def pcm(path):
 return sp.check_output(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(path),'-map','0:a:0','-c:a','pcm_s24le','-f','s24le','-'])
def audioaudit(path):
 source=read_meta(music)['streams'][0]
 dest=next(s for s in read_meta(path)['streams'] if s['codec_type']=='audio')
 for name in ['start_pts','duration_ts','time_base','sample_rate','channels','codec_name']:
  assert source[name]==dest[name],(name,source[name],dest[name])
 def material(p):
  return [tuple(r[k] for k in ('pts','dts','duration','data_hash')) for r in packets(p,'a')]
 x,y=material(music),material(path)
 assert len(x)==len(y) and x==y,(len(x),len(y),next(((i,a,b) for i,(a,b) in enumerate(zip(x,y)) if a!=b),None))
 digest=sp.check_output(['ffmpeg','-v','error','-nostdin','-i',str(path),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-']).decode().strip().split('=')[-1]
 assert digest==original_aac,digest
 raw=pcm(music);dub=pcm(path);l=min(len(raw),len(dub))
 assert l>=source['duration_ts']*6 and raw[:l]==dub[:l]
 print('Audio OK',len(x),'packets',l//6,'samples matching',digest,flush=True)
 return dict(packets=len(x),aac_hash=digest,rate=source['sample_rate'],duration_ts=source['duration_ts'],decoded_samples=l//6)
def prepare(scenes,prefix):
 lst=tmp/(prefix+'.ffconcat')
 headers=set()
 lines=['ffconcat version 1.0'];start=0
 for tag,a,b,mode,n in scenes:
  assert a==start
  path=outname(tag)
  data=valid(path,2*(b-a))
  assert data['has_b_frames']==2 and data['level']==52 and data['profile']=='High'
  headers.add(head(path))
  lines.extend(["file '"+path.as_posix()+"'",'duration %.12f'%((b-a)/60.)])
  start=b
 assert len(headers)==1,headers
 lst.write_text('\n'.join(lines)+'\n',encoding='utf8')
 return lst,headers.pop()
def assemble(scenes,prefix):
 lst,header=prepare(scenes,prefix)
 dest=tmp/(prefix+'_'+str(os.getpid())+'.mp4')
 cmd=['ffmpeg','-nostdin','-hide_banner','-n','-loglevel','error','-xerror','-f','concat','-safe','0','-auto_convert','0','-i',str(lst),'-i',str(music),'-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1','-c','copy','-movflags','+faststart+write_colr','-movie_timescale','176400','-video_track_timescale','15360','-color_range','tv','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-metadata','artist=USAO','-metadata','title=Cyaegha','-metadata','comment=Rush / 2560x1440 / 120 fps',str(dest)]
 print('Muxing',dest,flush=True)
 sp.run(cmd,check=True)
 assert head(dest)==header
 return dest
def muxaudit(scenes,dest):
 n=2*scenes[-1][2]
 m=valid(dest,n)
 assert len(read_meta(dest)['streams'])==2
 orig=head(dest);ts=time.time()
 p=packets(dest,'v')
 assert len(p)==n
 assert sorted(x['pts'] for x in p)==list(range(0,128*n,128))
 dif=[(i,x['dts'],x['duration']) for i,x in enumerate(p) if x['dts']!=128*(i-2) or x['duration']!=128]
 assert not dif,dif[:8]
 keys=[]
 for tag,a,b,mode,nsub in scenes:
  v=outname(tag)
  chunk=packets(v,'v')
  assert len(chunk)==2*(b-a)
  sel=p[2*a:2*b]
  assert 'K' in sel[0]['flags'] and sel[0]['pts']==256*a,(tag,sel[0])
  keys.append([tag,2*a,2*b])
  bad=[i+2*a for i,(x,y) in enumerate(zip(sel,chunk)) if x['data_hash']!=y['data_hash'] or x['pts']!=y['pts']+256*a or x['dts']!=y['dts']+256*a]
  assert not bad,(tag,bad[:10])
  if len(keys)%8==0:print('Packet verification',len(keys),'/',len(scenes),'last',tag,flush=True)
 print('Video OK',n,'packets',len(keys),'edits',round(time.time()-ts,1),'s',flush=True)
 return dict(keyframes=sum('K' in x['flags'] for x in p),frames=n,frame_size=(m['width'],m['height']),fps=m['avg_frame_rate'],duration=m['duration'],cuts=keys,headers=orig,rate=m['bit_rate'],color=m['color_space'])
def decode(scenes,dest):
 ts=time.time();count=0
 stream_frames=stream(dest,2*scenes[-1][2],True)
 reference={}; hashes={};all_edges=[];previous=None
 for tag,a,b,mode,sub in scenes:
  p=outname(tag)
  report=qc/(tag+'_check.json')
  if not report.exists() or p.stat().st_mtime>report.stat().st_mtime:
   reference[tag]=audit(tag)
  else:reference[tag]=json.loads(report.read_text(encoding='utf8'))
  assert reference[tag]['size']==p.stat().st_size
  digest=hashlib.sha256()
  for j in range(2*a,2*b):
   img=next(stream_frames)
   if j==2*a and previous is not None:
    all_edges.append(np.hstack([previous,img]))
   digest.update(img);previous=img;count+=1
  hashes[tag]=digest.hexdigest()
  assert hashes[tag]==reference[tag]['sha256_area'],(tag,'decoded stream mismatch with source')
  if len(hashes)%4==0 or tag=='coda':print('Decoded',tag,count,'frames',round(time.time()-ts,1),'seconds',flush=True)
 assert next(stream_frames,None) is None
 for i in range(0,len(all_edges),7):
  cv.imwrite(str(qc/('joins_%02d.jpg'%i)),np.vstack(all_edges[i:i+7])[:,:,::-1],[cv.IMWRITE_JPEG_QUALITY,94])
 return dict(verified=count,hashes=hashes,stills={k:v['repeats'] for k,v in reference.items() if v['repeats']})
def run(scenes,path=None,trial=False):
 if not path:path=assemble(scenes,'audio_test' if trial else 'master120')
 report=dict(path=str(path),audio=audioaudit(path),video=muxaudit(scenes,path))
 report['decode']=decode(scenes,path)
 report.update(sha256=sha(path),size=path.stat().st_size)
 if not trial:
  assert scenes==plan and report['video']['frames']==17074
  assert 0.<float(report['video']['duration'])-report['audio']['duration_ts']/int(report['audio']['rate'])<1/60
 log=qc/('trial.json' if trial else 'master.json')
 log.write_text(json.dumps(report,indent=2),encoding='utf8')
 print('Verified',path,report['size'],report['sha256'],flush=True)
def deliver():
 report=json.loads((qc/'master.json').read_text(encoding='utf8'))
 source_file=Path(report['path'])
 assert source_file.resolve().parent==tmp.resolve() and source_file.name.startswith('master120_')
 assert out.parent.resolve()==(root/'Full').resolve() and not out.exists()
 assert report['decode']['verified']==17074
 assert sha(source_file)==report['sha256']
 valid(source_file,17074)
 source_file.rename(out)
 v=valid(out,17074)
 assert out.stat().st_size==report['size']
 report['path']=str(out)
 (qc/'published.json').write_text(json.dumps(report,indent=2),encoding='utf8')
 print('Ready',out,v['duration'],v['nb_frames'],v['avg_frame_rate'],out.stat().st_size,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='test':run(plan[:4],trial=True)
 elif sys.argv[1]=='make':run(plan)
 elif sys.argv[1]=='verify':run(plan,Path(sys.argv[2]))
 elif sys.argv[1]=='finish':deliver()
