"""Per-shot decoded cadence and edit alignment checks. Uses the approved movies as timing guides."""
from screen120 import *
import itertools
refmem=frames()
HW=(180,320,3)
scale=['-filter_threads','2','-vf','scale=320:180:flags=area,format=rgb24','-fps_mode','passthrough','-f','rawvideo','pipe:1']
def stream(path,N,strict=False):
 cmd=['ffmpeg','-nostdin','-v','error','-xerror','-err_detect','explode','-threads','5' if not strict else '10','-i',str(path),'-map','0:v:0',*scale]
 if strict:cmd+=['-map','0:a:0','-f','null','-']
 proc=sp.Popen(cmd,stdout=sp.PIPE)
 try:
  for i in range(N):
   x=proc.stdout.read(172800)
   assert len(x)==172800,(path,i,len(x))
   yield np.frombuffer(x,np.uint8).reshape(HW)
  assert not proc.stdout.read(1)
 finally:
  proc.stdout.close()
  assert not proc.wait(),('decoder',path)
def tiny(rgb):
 return cv.resize(rgb,(144,81),interpolation=cv.INTER_AREA)
def dist(u,v):return float(np.mean(cv.mean(cv.absdiff(u,v))[:3]))
def chain(x):
 span=0;best=0
 for flag in x:
  span=span+1 if flag else 0
  best=max(span,best)
 return best
def audit(tag):
 _,a,b,_,_=next(row for row in plan if row[0]==tag)
 p=outname(tag)
 meta=valid(p,2*(b-a))
 decoder=stream(p,2*(b-a)); refmr=refmem
 records=[];last=None;highest=[];ldr=[];marks=[];rows={}
 t=time.time();digest=hashlib.sha256()
 for j in range(a,b):
  u,v=next(decoder),next(decoder)
  digest.update(u);digest.update(v)
  now=cv.addWeighted(u,.5,v,.5,0)
  previous=refmr[j]
  x=tiny(u);y=tiny(v);z=tiny(now)
  diff=dist(z,tiny(previous))
  delta1=dist(x,last) if last is not None else -1;delta2=dist(x,y)
  if delta1>=0:ldr.append(delta1)
  ldr.append(delta2)
  last=y
  older=dist(z,tiny(refmr[j-1])) if j>a else 999
  newer=dist(z,tiny(refmr[j+1])) if j+1<b else 999
  if min(older,newer)<.8*diff and diff>7:marks.append(j)
  records.append([j,diff,delta1,delta2,older,newer,np.mean(cv.mean(z)[:3])])
  if len(highest)<3 or diff>highest[0][0]:
   highest=sorted(highest+[(diff,j,np.hstack([previous,u,v]))])[-3:]
  if j-a in (0,1) or b-j in (1,2):rows[j]=np.hstack([previous,u,v])
 assert next(decoder,None) is None
 timecode=qc/(tag+'_cadence.csv')
 np.savetxt(timecode,np.asarray(records),fmt=['%d']+['%.4f']*6,delimiter=',',header='frame,meanAbsRGB,pair_in,pair_out,earlier,later,level')
 gaps=np.asarray(ldr)
 worst=sorted(highest,reverse=True)
 for suffix,strip in [('worst',[x[2] for x in worst]),('ends',list(rows.values()))]:
  cv.imwrite(str(qc/(tag+'_'+suffix+'.jpg')),np.vstack(strip)[:,:,::-1],[cv.IMWRITE_JPEG_QUALITY,95])
 m=np.array(records)
 def quant(v):return np.round(np.percentile(v,[50,95,100]),3).tolist()
 stats={'shot':tag,'frames':int(meta['nb_frames']),'size':p.stat().st_size,'sha256_area':digest.hexdigest(),'ref':quant(m[:,1]),'p1':quant(m[1:,2]),'p2':quant(m[:,3]),'repeats':int(np.sum(gaps==0)),'still_span':int(chain(gaps==0)),'near_hold':int(chain(gaps<.15)),'worst':[int(x[1]) for x in worst],'closer_to_next_or_prev':marks}
 (qc/(tag+'_check.json')).write_text(json.dumps(stats,indent=1),encoding='utf8')
 print(tag,stats['frames'],stats['ref'],'pair',stats['p1'][0],stats['p2'][0],'same',stats['repeats'],'low',stats['near_hold'],'off',marks[:8],'t',round(time.time()-t,1),flush=True)
 return stats
if __name__=='__main__':
 if 'available' in sys.argv:
  todo=[name for name,*_ in plan if outname(name).exists() and (not (qc/(name+'_check.json')).exists() or (qc/(name+'_check.json')).stat().st_mtime<outname(name).stat().st_mtime)]
 else:todo=sys.argv[1:]
 for name in todo:audit(name)
