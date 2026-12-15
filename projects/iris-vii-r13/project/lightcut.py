"""Make the two RGB inserts as closed GOPs and copy every other H.264 + AAC packet.

Requires the untouched 8 Mbps VII-R3 master (not its 720p proxy). For an arbitrary
edit, render the whole RGB master, then use finish.py. Never apply this cut list
to edits outside the two passages or to a different cut of the music.
"""
from pathlib import Path
import sys,subprocess,hashlib,json,os,tempfile,argparse
from fractions import Fraction
from contextlib import ExitStack
import av,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe()
R3='119a60f283a87489478081a02424b8d5f5219b2fc2b8a4bd99ed30cddbf03130'
RANGES=[(160,199),(1041,1070)]
ROOT=Path(__file__).resolve().parent
def sha(f):
    with Path(f).open('rb') as fi:return hashlib.file_digest(fi,'sha256').hexdigest()
def ensure(check,msg):
    if not check:raise ValueError(msg)
def encode(source,output,keys,kbps,folder):
    from finish import R3_ZONES
    q=['-force_key_frames',','.join(f'{f/30:.9f}' for f in keys)]
    # Keep the GOP boundaries, H.264 stream description and time units of R3.
    vf='setpts=N/(30*TB),scale=1920:-2:flags=lanczos+accurate_rnd:out_color_matrix=bt709:out_range=tv,format=yuv420p'
    params='aq-mode=3:aq-strength=0.74:qcomp=0.73:deblock=-1,-1:rc-lookahead=45:scenecut=0:zones='+R3_ZONES
    cmd=[FF,'-loglevel','error','-hide_banner','-nostdin','-y','-threads','5','-i',str(source),'-map','0:v:0','-an',
         '-vf',vf,'-r','30','-c:v','libx264','-threads','7','-preset','slow','-profile:v','high','-level:v','5.0',
         '-pix_fmt','yuv420p','-colorspace','bt709','-color_range','tv','-color_primaries','bt709','-color_trc','bt709',
         '-b:v',f'{kbps}k','-maxrate',f'{round(kbps*1.52)}k','-bufsize',f'{round(kbps*2.1)}k',
         '-x264-params',params,'-g','30',*q,'-video_track_timescale','60000','-map_metadata','-1','-passlogfile',str(folder/'stats')]
    for num,tail in [(1,['-f','null','-']),(2,['-movflags','+faststart',str(output)])]:
        print('Projection pass',num,'of 2',kbps,'kbps',flush=True)
        subprocess.run(cmd+['-pass',str(num),*tail],cwd=folder,check=True)
def probe(movie):
    with av.open(str(movie))as src:
        ret={k:[] for k in ('audio','video')}
        desc={s.type:[str(s.time_base),s.codec_context.extradata.hex()]for s in src.streams}
        for p in src.demux():
            if p.size:
                ret[p.stream.type].append((p.dts,p.pts,p.duration,p.is_keyframe,hashlib.sha256(bytes(p)).hexdigest(),p.size))
        return desc,ret['video'],ret['audio']
def make(source,movie,master,kbps):
    ensure(sha(source)==R3,'Use the original VII-R3 file at 8 Mbps.')
    ensure(source.resolve()!=movie.resolve(),'Choose a separate destination.')
    movie.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=movie.parent,prefix='press-')as tmp:
        folder=Path(tmp);near=folder/'L.mp4'
        with ExitStack()as e:
            orig=e.enter_context(av.open(str(source)))
            base=orig.streams.video[0]
            ensure(base.time_base==Fraction(1,60000),'R3 time base')
            swap={}
            rb=json.loads(master.with_suffix('.render.json').read_bytes())
            ensure(rb['first']==0 and rb['end_exclusive']==1170 and rb['sha256']==sha(master),'Check the RGB master.')
            buf=folder/'projection.mp4'
            with av.open(str(source))as gate:keys=[u.pts//2000 for u in gate.demux(video=0) if u.size and u.is_keyframe]
            encode(master,buf,keys,kbps,folder)
            frag=e.enter_context(av.open(str(buf)))
            v=frag.streams.video[0]
            ensure(v.codec_context.extradata==base.codec_context.extradata and v.time_base==base.time_base,
                   'Different AVC encoding parameters '+v.codec_context.extradata.hex())
            rows=[p for p in frag.demux(video=0)if p.size]
            ensure(len(rows)==1170 and [p.pts//2000 for p in rows if p.is_keyframe]==keys,'GOP list changed')
            for a,b in RANGES:
                chosen=rows[a:b]
                ensure(sorted(p.pts//2000 for p in chosen)==list(range(a,b)),'Not a closed GOP')
                for i,r in enumerate(chosen,a):
                    ensure(r.dts==(i-2)*2000 and r.duration==2000,'Patch DTS')
                    swap[i]=r
            out=e.enter_context(av.open(str(near),'w',options={'movflags':'+faststart','video_track_timescale':'60000'}))
            streams={s.index:out.add_stream_from_template(s) for s in orig.streams}
            for p in orig.demux():
                if not p.size:continue
                idx=p.stream.index
                if p.stream.type=='video':
                    order=p.dts//2000+2
                    p=swap.get(order,p)
                p.stream=streams[idx]
                out.mux(p)
        desc,c,original=probe(source)
        info,d,sound=probe(near)
        ensure(desc==info,'Stream description changed '+str(info))
        ensure(len(c)==len(d)==1170 and len(sound)==len(original) and sound==original,'Audio packet or count mismatch')
        kept=sum(c[i]==d[i]for i in range(1170)if i not in swap)
        ensure(kept==1170-len(swap),'Unexpected packet change')
        ensure([x[1] for x in d if x[3]]==[x[1]for x in c if x[3]],'GOP boundaries changed')
        ensure(sorted(x[1]for x in d)==list(range(0,2340000,2000)),'Dropped frame')
        ensure(all(a[::2][:2]==b[::2][:2]for a,b in zip(c,d)),'DTS or duration mismatch')
        report=dict(sha256=sha(near),source=sha(source),size=near.stat().st_size,identical_avc_outside_patches=kept,
                    identical_aac=len(sound),all_idr_f=[x[1]//2000 for x in d if x[3]],
                    video_bps=sum(x[-1]for x in d)*8/39,audio_bps=sum(x[-1]for x in sound)*8/39,
                    inserts=[dict(first=a,stop=b,kbps=round(sum(x[-1]for x in d[a:b])*8*30/1000/(b-a),1))for a,b in RANGES])
        os.replace(near,movie)
        movie.with_suffix('.packets.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
        print(movie.name,report['sha256'],round(report['video_bps']),report['inserts'])
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('source',type=Path)
    ap.add_argument('target',type=Path)
    ap.add_argument('--master',type=Path,required=True,help='Full RGB edition rendered with --lossless')
    ap.add_argument('--rate',type=int,default=8000)
    args=ap.parse_args()
    make(args.source.resolve(),args.target.resolve(),args.master.resolve(),args.rate)
