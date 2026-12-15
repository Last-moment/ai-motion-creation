"""Offline renderer. Examples: python render.py --output Iris.mp4
python render.py --frames 27,78,183,219 --stills compare
python render.py --draft --start 209 --end 239 --output proof.mp4
"""
import argparse,hashlib,json,subprocess,sys,time,os
from pathlib import Path
import imageio_ffmpeg
from easel import Easel,ROOT
from film import picture,shutter_angle,shot,FPS,NFRAMES,RATE
from PIL import Image
import nulls
import edition,exposures,transport,tape,inkflight,separation
RATES={'master':(1920,2,5,13,'slow'),'work':(1280,1.5,3,16,'fast'),
       'draft':(960,1.5,2,17,'veryfast'),'previz':(640,1.,1,19,'veryfast')}
from soundtrack13 import clip_path, audio_input
CUT=clip_path()
FF=os.environ.get('IRIS_FFMPEG') or imageio_ffmpeg.get_ffmpeg_exe()
def sampling(i,quality='master',override=0):
    output=i
    sh=shutter_angle(i)
    times=(override or RATES[quality][2]) if sh else 1
    if sh and not override and quality=='master':
        # The film is authored in exposures; oversample its shutter,
        # not the frame rate. Preserve single frame designs intact.
        times=9
        if 0<=output<22 or 125<=output<154 or 458<=output<505 or output>=1145:times=7
        if 46<=output<111 or 217<=output<244 or 283<=output<364 or 735<=output<839 or 960<=output<1108:times=15
        if 315<=output<321 or 411<=output<444 or 593<=output<606 or 942<=output<961:times=19
        if any(abs(output-q)<7 for q in (97,240,414,715,1056,1093)):times=23
        if output in exposures.NOTES:times=7
        import emulsion
        times=emulsion.samples(i,times,output in exposures.NOTES)
    return times,sh
# R10 and later used a new render process for the flame-to-lion join.
# A warm continuous context on the production GPU differed very slightly
# from that pass. Recreate the short original run *from the live scene*.
# The worker exits before the main run starts. No saved reference pixels
# or footage are an input. A single-frame proof gets the same lead-in.
JOIN_START, JOIN_END = 795, 810

def join_frames(args, quality):
    if args.join_output is not None or quality != 'master':
        return {}
    if args.frames:
        frames = set(map(int, args.frames.split(',')))
    else:
        frames = set(range(args.start, args.end))
    frames.intersection_update(range(JOIN_START, JOIN_END))
    if not frames:
        return {}
    import sys, tempfile
    cmd = [sys.executable, '-B', '-X', 'utf8', str(Path(__file__).resolve()),
           '--quality', quality, '--start', str(JOIN_START), '--end', str(max(frames)+1)]
    for key in ('width','scale','samples'):
        value = getattr(args,key)
        if value is not None:
            cmd.extend(['--'+key,str(value)])
    with tempfile.TemporaryDirectory(prefix='iris-exposure-') as folder:
        subprocess.run(cmd+['--join-output',folder],check=True,cwd=ROOT)
        return {i: (Path(folder)/f'{i}.rgb').read_bytes() for i in frames}

def run(args):
    quality='draft' if args.draft else args.quality
    w,d,n,crf,speed=RATES[quality]
    width=args.width or w;ss=args.scale or d;samples=args.samples or n
    if width%32:raise ValueError('Use a width divisible by 32.')
    if not 0<=args.start<args.end<=NFRAMES:raise ValueError('Select a half-open interval in [0,1170).')
    t=time.perf_counter()
    joined=join_frames(args,quality)
    e=Easel(width,ss);dims=e.syms
    data=dict(quality=quality,scale=ss,width=dims[0],height=dims[1],temporal_samples=samples,
              framerate=FPS,gpu=e.gl.info['GL_RENDERER'],GL=e.gl.info['GL_VERSION'],sha256_rgb={})
    import express,registration2
    data.update(micro=registration2.DETAIL,faults=registration2.FAULTS,route=express.K,ride=express.SLEW)
    import emulsion,glass,layers,threadtrace,instruments,reink
    data.update(interface=dict(ui=instruments.ENABLE,impulse=instruments.INTENSITY,places=glass.CLEAN,
                trace=threadtrace.TRACE,select=sorted(threadtrace.PRINTED),blends=threadtrace.MIX,
                lattice=threadtrace.SCOPE,reink=reink.ON,
                optical_windows=sum(bool(a) for a in glass.DATES.values()),prisms=len(glass.PRISMS),
                specular_windows=sum(bool(a) for a in glass.LENS_PASS.values()),sort_windows=sum(bool(a) for a in glass.CUTS.values())))
    data.update(temporal_samples='adaptive' if not args.samples and quality=='master' else samples,composite=dict(glass=glass.OVERTONE,shift=emulsion.SPEED,exposure=emulsion.LIGHT,tail=emulsion.TAIL,stock=tape.SURFACE,dye=tape.DYE,pigment=tape.GRAIN,mica=tape.MICA,figures=layers.DRESS))
    data.update(edition='IRIS VII-R13',exposures=exposures.ENABLED,layout=edition.PLATE,
                marks=edition.MARKS,ending=os.getenv("IRIS_END","cream"),words=os.getenv("IRIS_WORDS","1"),seal=os.getenv("IRIS_TRANSFER","1"),follow=nulls.FOLLOW,pacing=nulls.PACING)
    import passage
    data.update(r3={q:getattr(passage,q)for q in ('PATH','FX','UI','SEAM','DESIGN','JOIN','RAY')})
    print('IRIS VII·R13',dims,quality,ss,samples,data['gpu'],flush=True)
    def optical(i):
        inkflight.prime(e,i,bank.plain)
        times,sh=sampling(i,quality,args.samples)
        raw=e.paint(picture,i,times,sh)
        if e.gl.error!='GL_NO_ERROR':raise RuntimeError('OpenGL error, frame %d'%i)
        return separation.after(raw,dims,i)
    bank=transport.Bank(dims,optical)
    data.update(transport=bank.results,grade=tape.PRINT,vhs=tape.VHS,fx=tape.FX,mosh=transport.LEVEL,gates=tape.GATES)
    data.update(process=separation.PROCESS,dials=separation.DIAL,emission=inkflight.EMIT,wrap=inkflight.WRAP)
    import lenses,opticsbench,cadence,accents,swatches,dolly,paperwork,transmit,rail,relay,splice
    data.update(lenses=lenses.DIAL,bench=opticsbench.DIAL,ramps=cadence.RATE,ports=cadence.PAN,
         ballistics=accents.ACT,dyes=swatches.DYES,length=dolly.LEN,spring=dolly.SPRING,
         silk=paperwork.DIAL,glass=transmit.DIAL,local_trail=rail.TRAIL,
         miniature=rail.DETAIL,reel=relay.REEL,handoff=splice.MIX,
         per_frame_samples=[sampling(i,quality,args.samples)[0] for i in range(args.start,args.end)])
    if args.join_output is not None:
        if args.start!=JOIN_START or args.end>JOIN_END:
            raise ValueError('Invalid press window')
        for i in range(args.start,args.end):
            (args.join_output/f'{i}.rgb').write_bytes(bank.take(i))
        return
    def take(i):
        raw=joined[i] if i in joined else bank.take(i)
        if len(raw)!=dims[0]*dims[1]*3:raise RuntimeError(f'Incomplete RGB image at {i}')
        data['sha256_rgb'][i]=hashlib.sha256(raw).hexdigest()
        return raw
    if args.frames:
        folder=Path(args.stills);folder.mkdir(parents=True,exist_ok=True)
        for i in map(int,args.frames.split(',')):
            if i not in range(NFRAMES):raise IndexError(i)
            im=Image.frombytes('RGB',dims,take(i))
            im.save(folder/f'IRIS_F{i:04d}.png',compress_level=3)
        data['elapsed_seconds']=round(time.perf_counter()-t,3)
        (folder/'plates.json').write_text(json.dumps(data,indent=2),encoding='utf8')
        print('Saved',len(data['sha256_rgb']),'plates.',flush=True)
        return
    target=Path(args.output).resolve()
    target.parent.mkdir(exist_ok=True,parents=True)
    partial=target.with_name(target.stem+'.partial'+target.suffix)
    start=args.start;end=args.end
    samples_per_frame=RATE//FPS
    lossless=args.lossless
    if lossless and target.suffix.lower()!='.mkv':raise ValueError('--lossless requires an .mkv output.')
    if not lossless and target.suffix.lower()!='.mp4':raise ValueError('Use an .mp4 output.')
    vol=-3.0 if not lossless else 0.
    data.update(first=start,end_exclusive=end,audio_gain_db=vol if CUT else None)
    cmd=[FF,'-loglevel','error','-nostats','-nostdin','-y','-f','rawvideo',
         '-vcodec','rawvideo','-pixel_format','rgb24','-video_size',f'{dims[0]}x{dims[1]}',
         '-framerate',str(FPS),'-i','pipe:0',*audio_input(),'-map','0:v']
    if CUT:
        cmd+=['-map','1:a',
              '-af',f'atrim=start_sample={start*samples_per_frame}:end_sample={end*samples_per_frame},asetpts=PTS-STARTPTS,volume={vol}dB',
              '-metadata','title=Night Courier / Express / 星を配る日','-metadata','artist=かめりあ',
              '-metadata','comment=magical, very magical world / 02:42 - 03:21 / original film IRIS VII-R13']
    else:
        cmd+=['-an']
    if not lossless:
        cmd+=['-vf','scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p',
              '-c:v','libx264','-threads','8','-preset',speed,'-crf',str(args.crf or crf),'-g','30',
              '-x264-params','aq-mode=3:aq-strength=0.84:deblock=-1,-1','-profile:v','high',
              '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
              '-movflags','+faststart','-video_track_timescale','60000']
    else:
        cmd+=['-c:v','libx264rgb','-crf','0','-preset','veryfast','-g','30','-threads','8']
    if CUT:cmd+=['-c:a','flac'] if lossless else ['-c:a','aac','-b:a','320k','-ar','44100']
    cmd+=[str(partial)]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE,creationflags=0x08000000 if os.name=='nt' else 0)
    try:
        for i in range(start,end):
            raw=take(i)
            p.stdin.write(raw)
            if (i-start+1)%30==0 or i==end-1:
                print(f'F{i:04d}   {shot(i):12}   {(i-start+1)/(end-start)*100:5.1f}%   {time.perf_counter()-t:.1f}s',flush=True)
        p.stdin.close()
        if p.wait():raise RuntimeError('Encoder exited before completing the film.')
    finally:
        if p.poll() is None:
            p.terminate();p.wait()
    data.update(elapsed_seconds=round(time.perf_counter()-t,3),size=partial.stat().st_size)
    with partial.open('rb') as fh:data['sha256']=hashlib.file_digest(fh,'sha256').hexdigest()
    os.replace(partial,target)
    target.with_suffix('.render.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print('Completed:',target.name,data['size'],data['sha256'])
if __name__=='__main__':
    parser=argparse.ArgumentParser(description='IRIS / optical printer')
    parser.add_argument('--join-output',type=Path,help=argparse.SUPPRESS)
    parser.add_argument('--quality',choices=list(RATES),default='master')
    parser.add_argument('--draft',action='store_true')
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--end',type=int,default=NFRAMES)
    parser.add_argument('--frames',help='comma-separated absolute frame numbers')
    parser.add_argument('--stills',default='stills')
    parser.add_argument('--width',type=int);parser.add_argument('--scale',type=float)
    parser.add_argument('--samples',type=int);parser.add_argument('--crf',type=int)
    parser.add_argument('--lossless',action='store_true')
    parser.add_argument('--output',default='IRIS.mp4')
    run(parser.parse_args())
