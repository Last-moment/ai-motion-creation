"""Copy the original timed stereo track from the included local print."""
import hashlib,subprocess as sp,json,sys
from pathlib import Path
from preview import probe
from score import P
def fingerprint(p):
 return sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(p),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-'])
def assemble(picture, dest):
 src=P/'output/Control/film.mp4'
 if dest.exists():raise SystemExit('Output exists. Use a fresh export directory or move the last export first.')
 sp.run(['ffmpeg','-nostdin','-v','error','-n','-i',str(picture),'-i',str(src),
         '-map','0:v:0','-map','1:a:0','-map_metadata','-1','-map_chapters','-1','-c','copy',
         '-movie_timescale','48000','-movflags','+faststart+write_colr',str(dest)],check=True)
 v,a,fmt=probe(dest)
 assert (int(v['nb_frames']),v['width'],v['height'])==(874,1920,1080)
 assert max(abs(float(x['duration'])-874/30) for x in [a,v])<.00005 and fingerprint(src)==fingerprint(dest)
 print('874 video frames, same stereo AAC payload')
if __name__=='__main__':assemble(P/'output/picture.mp4',P/'output/Cryogenic_sync.mp4')
