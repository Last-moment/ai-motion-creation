"""Offline renderer, with contact sheet, timed review or full master modes."""
from frame import *
from score import NF,Director
from PIL import ImageDraw,ImageFont
import argparse
def batch():
 p=argparse.ArgumentParser()
 p.add_argument('-w',type=int,default=1280);p.add_argument('-s',type=int,default=6)
 p.add_argument('-f','--frames',type=int,nargs='+')
 p.add_argument('--range',type=int,nargs=2)
 p.add_argument('--cols',type=int,default=4);p.add_argument('--cell',type=int,default=370)
 p.add_argument('-o',default='Study')
 p.add_argument('--master',action='store_true');p.add_argument('--no-type',action='store_true')
 p.add_argument('--new',action='store_true')
 p.add_argument('--adjust',action='store_true')
 a=p.parse_args()
 if not a.frames and not a.range:raise RuntimeError('Supply frames or range')
 g=Frame(a.w,a.s)
 out=Path('Review');start=time.time()
 if a.frames:
  cols=min(len(a.frames),a.cols);z=math.ceil(len(a.frames)/cols)
  h=round(a.cell*9/16);w=a.cell
  card=Image.new('RGB',(cols*w,z*(h+22)),(14,15,26));pen=ImageDraw.Draw(card)
  font=ImageFont.truetype('consola.ttf',13)
  for i,j in enumerate(a.frames):
   im=g.pic(j);im.save(out/(a.o+'_%04d.jpg'%j),quality=96,subsampling=0)
   loc=(w*(i%cols),(h+22)*(i//cols))
   card.paste(im.resize((w,h),Image.Resampling.LANCZOS),loc)
   pen.text((loc[0]+8,loc[1]+h+3),'f %04d   %.3fs'%(j,j/60.),fill=(243,193,186),font=font)
  card.save(out/(a.o+'.jpg'),quality=94,subsampling=0)
  print('Stills',len(a.frames),'elapsed',round(time.time()-start,3),flush=True)
 if a.range:
  x,y=a.range
  path=Path('Render' if a.master else 'Review')/(a.o+('.mov' if a.master else '.mp4'))
  if a.new and path.exists():raise FileExistsError(path)
  start=time.time()
  log=open('Review/'+a.o+'.log','w',encoding='utf8')
  cmd=['ffmpeg','-hide_banner','-n','-v','error','-filter_threads','3','-f','rawvideo','-r','60','-pix_fmt','rgba64le' if a.master else 'rgb24','-s','%dx%d'%g.res,'-i','-']
  cmd+=['-ss','%.9f'%(x/60.),'-t','%.9f'%((y-x)/60.),'-i','Music/Whole.wav','-map','0:v','-map','1:a']
  if a.master:cmd+=['-vf','vflip,format=gbrp16le,zscale=matrixin=gbr:matrix=709:rangein=full:range=limited:dither=ordered,format=yuv444p10le','-c:v','prores_ks','-profile:v','4','-vendor','apl0','-qscale:v','6','-threads','10','-c:a','pcm_s24le']
  else:cmd+=['-vf','vflip,scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-crf','15','-preset','veryfast','-threads','9','-c:a','aac','-b:a','288k','-movflags','+faststart']
  cmd+=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',str(path)]
  enc=sp.Popen(cmd,stdin=sp.PIPE)
  try:
   for j in range(x,y):
    s=a.s
    if a.adjust and (j<373 or 517<=j<733 or 1381<=j<1525):s=round(s*1.125)
    data=g.render(j,s,a.master,a.no_type)
    enc.stdin.write(data)
    if (j-x)%60==0:
      msg='%d / %d    %d samples    %.3f s'%(j,y,s,time.time()-start)
      print(msg,flush=True);print(msg,file=log,flush=True)
  finally:
   enc.stdin.close();ret=enc.wait();log.close()
   if ret:raise RuntimeError('encoder failure')
  print('Done',path,round(time.time()-start,2),flush=True)
if __name__=='__main__':batch()
