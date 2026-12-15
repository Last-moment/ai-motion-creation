"""Make a 38.700-second distribution copy from the optional RGB mezzanine.
Only a single ffmpeg job runs at a time. Offline, no external services.
"""
import hashlib,json,math,os,subprocess,tempfile,sys
from pathlib import Path
from render import ROOT,FF,CUT
from soundtrack13 import audio_input
from score import NFRAMES
TRIM_V='trim=start_frame=9:end_frame=1170,'
# Begin on the blooming envelope, original F1132. Smooth in amplitude to zero
# 20 ms before the packet boundary. Keep the final AAC samples inside silence.
FADE_START=(1132-9)*1470
FADE_LENGTH=(1170-1132)*1470-882
TRIM_A=('atrim=start_sample=13230:end_sample=1719900,asetpts=PTS-STARTPTS,'
        f'afade=t=out:ss={FADE_START}:ns={FADE_LENGTH}:curve=hsin,')
FILTER=TRIM_V+'settb=1/60000,setpts=N*2000,scale=out_color_matrix=bt709:out_range=tv:flags=bicubic+accurate_rnd+full_chroma_int,format=yuv420p'
COLOR=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
META=['-metadata','title=Night Courier / Express / 星を配る日','-metadata','artist=かめりあ',
      '-metadata','comment=magical, very magical world / 02:42.300 - 03:21 / original film IRIS VII-R13 / Held in Flight']
# Extra bits for the engraved tickets, contour lines, half-tone plate and tiny seals.
# Frame numbers belong to the 39-second uncropped edit. Use --no-zones after a recut.
SOURCE_ZONES = (
    '163,183,b=1.08/283,305,b=1.12/376,390,b=1.07/413,431,b=1.08/'
    '449,459,b=1.11/505,526,b=1.14/569,587,b=1.1/617,640,b=1.11/'
    '750,759,b=1.08/819,848,b=1.12/863,904,b=1.11/920,941,b=1.11/'
    '965,983,b=1.13/1067,1081,b=1.09/1142,1169,b=1.15'
)

def print_zones():
    out=[]
    for row in SOURCE_ZONES.split('/'):
        a,b,w=row.split(',')
        out.append(f'{max(0,int(a)-9)},{int(b)-9},{w}')
    return '/'.join(out)

def screening_copy(source, target, rate, gain, zones,reprint=None):
    """Print the screening copy with optional explicitly selected music."""
    tag = 'i7r6_1920' if zones else 'i7r_1920'
    params = 'aq-mode=3:aq-strength=0.74:qcomp=0.73:deblock=-1,-1:rc-lookahead=45'
    if zones:
        params +=  ':zones=' + print_zones()
    # R13. Keep the review marks independently seekable, including both
    # short films. Encode every frame from the lossless source in two passes.
    starts=[0, 30, 36, 42, 54, 84, 114, 119, 147, 161, 190, 214, 235, 254, 280, 309, 338, 367, 397, 426, 437, 459, 488, 516, 542, 572, 601, 630, 635, 664, 672, 684, 713, 742, 749, 778, 786, 814, 844, 874, 903, 915, 937, 966, 995, 1004, 1033, 1061, 1090, 1119, 1149]
    params+=':scenecut=0:open-gop=0'
    schedule='expr:'+'+'.join('eq(n,'+str(n)+')' for n in starts)
    chain = (TRIM_V+'setpts=N/(30*TB),scale=1920:-2:flags=lanczos+accurate_rnd:'
             'out_color_matrix=bt709:out_range=tv,format=yuv420p')
    cmd = [
        FF,'-hide_banner','-nostdin','-v','warning','-y','-threads','5',
        '-i',str(source),*audio_input(),'-map','0:v:0','-vf',chain,'-r','30',
        '-c:v','libx264','-threads','7','-preset','slow','-profile:v','high',
        '-pix_fmt','yuv420p','-colorspace','bt709','-color_range','tv','-color_primaries','bt709','-color_trc','bt709',
        '-b:v',f'{rate}k','-maxrate',f'{round(rate*1.52)}k','-bufsize',f'{round(rate*2.1)}k',
        '-x264-params',params,'-g','30','-force_key_frames',schedule,'-video_track_timescale','60000',
        '-map_metadata','-1','-passlogfile',tag,
    ]
    audio_index='1:a:0'
    if reprint:
        inputs,graph,_,_=reprint(source)
        audio_index=str(inputs.count('-i'))+':a:0'
        cmd=cmd[:cmd.index('-threads')]+['-filter_complex_threads','4',*inputs,*audio_input(),
                  '-filter_complex',graph+'[assembled];[assembled]'+chain+'[final]','-map','[final]']+cmd[cmd.index('-r'):]
    with tempfile.TemporaryDirectory(dir=target.parent, prefix='iris-encode-') as folder:
        tmp = Path(folder) / (tag+'.part.mp4')
        print(f'1080p30  {rate} kb/s  pass 1/2',flush=True)
        subprocess.run(cmd+['-pass','1','-an','-f','null','-'],cwd=folder,check=True)
        print('pass 2/2',flush=True)
        sound=(['-map',audio_index,'-af',TRIM_A+f'volume={gain:g}dB',
                '-c:a','aac','-ar','44100','-b:a','256k',*META] if CUT else ['-an'])
        subprocess.run(cmd+['-pass','2',*sound,'-movflags','+faststart',str(tmp)],
                       cwd=folder,check=True)
        if not tmp.is_file() or tmp.stat().st_size < 500000:
            raise RuntimeError('Incomplete screening file')
        with tmp.open('rb') as fp:
            digest = hashlib.file_digest(fp,'sha256').hexdigest()
        os.replace(tmp,target)
    print('mp4',target.name,target.stat().st_size,digest,flush=True)

def transcode(source,target,kind='mp4',rate=None,gain=-4.75,zones=True):
    source=source.resolve();target=target.resolve()
    if not source.is_file():raise FileNotFoundError(source)
    if source==target:raise ValueError('Source equals output')
    target.parent.mkdir(exist_ok=True,parents=True)
    suffix='.webm' if kind=='webm' else '.mp4'
    if target.suffix.lower()!=suffix:raise ValueError('Output must use '+suffix)
    if rate is None:
        rate = 2075 if kind == 'mobile' else 9000
    if rate <= 0:
        raise ValueError('Choose a positive video bitrate in kb/s')
    if kind == 'mp4':
        return screening_copy(source,target,rate,gain,zones and source.stem!='IRIS_VIIR_RGB')
    tmp=target.with_name(target.stem+'.partial'+target.suffix)
    mobile=kind=='mobile'
    scaling=FILTER.replace('scale=out_', 'scale=1280:720:out_').replace('bicubic','lanczos') if mobile else FILTER
    tags=[k.replace('VII-R3D','VII-R')for k in META] if source.stem=='IRIS_VIIR_RGB' else META
    src=[FF,'-nostdin','-hide_banner','-y','-loglevel','error','-stats','-stats_period','13',
         '-threads','6','-i',str(source),*audio_input(),'-map','0:v:0',
         '-vf',scaling,'-filter_threads','4','-r','30','-fps_mode','cfr']
    audio=['-map','1:a:0','-af',TRIM_A+f'volume={gain}dB']
    if kind=='webm':
        video=['-c:v','libvpx-vp9','-threads','12','-row-mt','1','-tile-columns','2',
               '-g','60','-deadline','good','-lag-in-frames','25','-auto-alt-ref','1',
               '-b:v',str(rate)+'k','-maxrate','16300k','-bufsize','22500k']
        audio+=['-c:a','libopus','-b:a','224k','-vbr','on','-ar','48000']
    else:
        video=['-c:v','libx264','-threads','10','-g','30','-profile:v','high','-level:v','3.1' if mobile else '4.2',
               '-preset','slow','-refs','4','-x264-params','aq-mode=3:aq-strength=0.84:deblock=-1,-1']
        if kind=='master':
            video+=['-crf','12','-maxrate','58000k','-bufsize','56000k']
        else:
            video+=['-b:v',str(rate)+'k','-maxrate','3375k' if mobile else '16100k','-bufsize','4740k' if mobile else '24000k']
        audio+=['-c:a','aac','-b:a','192k' if mobile else '320k','-ar','44100','-movflags','+faststart','-video_track_timescale','60000']
    if not CUT:
        audio=['-an']+([] if kind=='webm' else ['-movflags','+faststart','-video_track_timescale','60000'])
        tags=['-map_metadata','-1']
    with tempfile.TemporaryDirectory(prefix='iris-pass-') as scratch:
        if kind!='master':
            log=['-passlogfile',str(Path(scratch)/'encode')]
            first=src+video+COLOR+(['-cpu-used','4'] if kind=='webm' else [])
            first+=['-pass','1']+log+['-an','-f','null',os.devnull]
            subprocess.run(first,check=True)
            video+=['-pass','2']+log
            if kind=='webm':video+=['-cpu-used','2']
        subprocess.run(src+video+COLOR+audio+tags+[str(tmp)],check=True)
    if not tmp.is_file() or tmp.stat().st_size<500000:raise RuntimeError('Incomplete encode')
    os.replace(tmp,target)
    with target.open('rb') as fp:digest=hashlib.file_digest(fp,'sha256').hexdigest()
    print(kind,target.name,target.stat().st_size,digest,flush=True)
if __name__=='__main__':
    import argparse
    arg=argparse.ArgumentParser()
    arg.add_argument('source',type=Path)
    arg.add_argument('target',type=Path)
    arg.add_argument('--kind',choices=['master','webm','mp4','mobile'],default='mp4',help='Default: 1080p MP4 screening copy. Use master for archival output.')
    arg.add_argument('--rate',type=int,help='Video kb/s, default 9000 for MP4 and 2075 for mobile')
    arg.add_argument('--no-zones',action='store_true',help='Turn off print frame weights after a recut')
    arg.add_argument('--gain',type=float,default=-4.75)
    opt=arg.parse_args()
    transcode(opt.source,opt.target,opt.kind,opt.rate,opt.gain,zones=not opt.no_zones)
