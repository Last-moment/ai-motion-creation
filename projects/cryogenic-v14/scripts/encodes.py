"""From a single graded reference, one two-pass AVC print for streaming and local playback."""
from pathlib import Path
import json,subprocess as sp,os,sys,tempfile,math
from preview import probe,rate_check
from score import P
def totals(path):
    v,a,m=probe(path)
    ps=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','packet=pts_time,size','-of','json',str(path)]))['packets']
    ps=sorted((round(float(p['pts_time'])*48000),8*int(p['size'])) for p in ps)
    j=run=peak=0
    for i,(t,sz) in enumerate(ps):
        while j<len(ps) and ps[j][0]<t+48000:run+=ps[j][1];j+=1
        peak=max(peak,run);run-=sz
    avg,vmax=rate_check(path)
    return dict(video_bps=avg, mux_avg=int(m['bit_rate']), max_video_1s=vmax, max_av_1s=peak, frames=int(v['nb_frames']),bytes=int(m['size']))
def encode(kind):
    from flash import EVENTS
    src=P/'output/Cryogenic_sync.mp4'
    dest,target,limit,buf=plans[kind]
    out=P/'output'/dest
    assert not out.exists()
    c=19_000_000
    zones='/'.join('%d,%d,b=%.2f'%(i-26,i-26,1.8 if i!=188 else 2.6) for i in EVENTS)
    with tempfile.TemporaryDirectory(prefix='v14_')as f:
        candidate=Path(f)/dest
        common=['ffmpeg','-v','error','-nostdin','-y','-threads','2','-i',str(src),'-map','0:v:0','-c:v','libx264','-preset','medium','-threads','4','-pix_fmt','yuv420p','-profile:v','high','-g','30','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0','-passlogfile',str(Path(f)/'track'),'-map_metadata','-1']
        for attempt in range(3):
            v=common+['-b:v',str(round(target)),'-maxrate',str(limit),'-bufsize',str(buf),'-x264-params','aq-mode=3:aq-strength=.80:rc-lookahead=45:qcomp=.63:deblock=-1,-1:psy-rd=.79,.05:zones='+zones]
            if attempt==0: sp.run(v+['-pass','1','-an','-f','null','-'],check=True)
            sp.run(v+['-pass','2','-map','0:a:0','-c:a','copy','-movie_timescale','48000','-movflags','+faststart+write_colr',str(candidate)],check=True)
            res=totals(candidate);print(kind,attempt,res,flush=True)
            if res['max_av_1s']>c:
                limit=max(12000000,limit-(res['max_av_1s']-c)-700000)
                buf=min(buf,2100000)
                continue
            if abs(res['video_bps']-9e6)>35000:
                target=target*9000000/res['video_bps'];continue
            assert res['frames']==874 and res['max_av_1s']<=c
            with out.open('xb') as fo:fo.write(candidate.read_bytes())
            return
    raise ValueError(kind)
plans={'delivery':('film.mp4',9000000,19000000,5000000)}
if __name__=='__main__':encode('delivery')
