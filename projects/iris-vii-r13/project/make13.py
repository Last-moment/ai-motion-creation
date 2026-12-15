"""IRIS VII R13. Run serially with Python 3.13. No editing software required."""
from pathlib import Path
import argparse,os,subprocess,sys,json,hashlib
from soundtrack13 import local_music, dub
root=Path(__file__).resolve().parent
argv=argparse.ArgumentParser(description='IRIS R13 | compile or verify the print')
argv.add_argument('job',choices=['all','stills','master','encode','review','verify','retrack','reprint','measure','preview','dub','covers'],nargs='?',default='stills')
argv.add_argument('--dest',type=Path,default=root.parent.parent/'IRIS_R13_OUT')
argv.add_argument('--frames',default='853,858,866,870,874,878,882,886,890,895,899,906,1053,1054,1055,1056,1057,1058,1059,1061,1064,1083,1086,1089,1091,1092,1093,1094,1095')
argv.add_argument('--video',type=Path,help='Existing distribution MP4 for review or dub')
argv.add_argument('--music',type=Path,help='Local lossless song for this run only')
argv.add_argument('--offset',type=float,default=162.,help='Seconds into --music, use 0 for a 39 s trim')
argv.add_argument('--start',type=int,default=1039,help='First F of a draft preview')
argv.add_argument('--end',type=int,default=1170,help='Exclusive F of a draft preview')
opts=argv.parse_args()
if opts.job=='dub' and (not opts.music or not opts.video):
    argv.error('dub requires --video and --music')
if opts.music and opts.job not in ('all','preview','master','encode','review','reprint','dub'):
    argv.error('This job does not use music')
if opts.video and opts.job not in ('review','dub'):argv.error('--video is for review and dub only')
if not opts.music and opts.offset!=162:argv.error('--offset requires --music')
out=opts.dest.resolve()
if out.is_relative_to(root): raise SystemExit('Choose a separate output directory.')
def execute(*args):
    print(' >',*args,flush=True)
    subprocess.run([sys.executable,'-B',*map(str,args)],check=True,cwd=root,env={**os.environ,'PYTHONUTF8':'1','PYTHONDONTWRITEBYTECODE':'1'})
def digest(path):
    with path.open('rb')as h:return hashlib.file_digest(h,'sha256').hexdigest()
def audit():
    files=(root/'MANIFEST.sha256').read_text('utf-8').splitlines()
    bad=[]
    for line in files:
        expected,name=line.split('  ',1)
        f=(root/name).resolve()
        if not f.is_relative_to(root) or not f.is_file() or digest(f)!=expected:bad.append(name)
    print('Files checked:',len(files),'changed:',len(bad),flush=True)
    if bad: raise SystemExit('\n'.join(bad))
def checkrgb(fname):
    out1=json.loads(fname.read_bytes())
    ref=json.loads((root/'checks/R13/IRIS_VIIR13_RGB.render.json').read_bytes())
    a,b=ref['sha256_rgb'],out1['sha256_rgb']
    changed=sorted(int(i)for i,d in a.items()if b.get(i)!=d)
    if set(a)!=set(b) or len(a)!=1170:raise RuntimeError('Partial master')
    result={'same_rgb':len(a)-len(changed),'different_F':changed,'target':len(a),'gpu_release':ref['gpu'],'gpu_test':out1['gpu'],'sample_counts_match':out1['per_frame_samples']==ref['per_frame_samples']}
    (out/'RGB.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Matched RGB:',result['same_rgb'],'/',len(a),'see RGB.json',flush=True)
def build():
    if opts.job=='verify':
        audit();sys.exit()
    out.mkdir(exist_ok=True,parents=True)
    mkv=out/'IRIS_VIIR13_RGB.mkv'
    film=out/'IRIS_VIIR13.mp4'
    if opts.job=='dub':
        dub(opts.video,out/'IRIS_VIIR13_local.mp4')
    if opts.job=='preview':
        execute('render.py','--draft','--start',opts.start,'--end',opts.end,'--output',out/'preview.mp4')
    if opts.job=='covers':execute('covers13.py','--out',out/'covers')
    if opts.job=='retrack':
        execute('tests/control_read.py',root,root/'checks/controls.csv')
        execute('tests/bake.py',root/'checks/controls.csv')
    if opts.job=='stills':execute('render.py','--frames',opts.frames,'--stills',out/'proof')
    if opts.job in ('all','master'):
        execute('render.py','--lossless','--output',mkv)
        checkrgb(mkv.with_suffix('.render.json'))
    if opts.job in ('all','encode'):
        if not mkv.exists():raise SystemExit('Run master first.')
        execute('print13.py',mkv,film)
    if opts.job=='reprint':
        if not mkv.exists():raise SystemExit('Run master first.')
        execute('finish.py',mkv,film,'--rate','9000','--gain','-4.75')
    if opts.job in ('all','review','measure'):
        execute('tests/hand_review.py','rig',out/'pose')
        execute('tests/reach10.py',out/'pose',root)
        execute('tests/moves11.py',root,out/'moves.csv')
        execute('tests/track7.py',root,out/'projected.csv')
        execute('tests/look7.py',out/'pose')

    if opts.job in ('all','review'):
        if opts.video:film=opts.video.resolve()
        if not film.is_file():raise SystemExit('Run encode first or pass --video.')
        execute('tests/check7.py',film,out/'review')
        execute('tests/pulse12.py',root,out/'review',out/'pose')
        execute('tests/release13.py',root,out/'review',film)
        execute('tests/hand_review.py','print',out/'pose',film)
        execute('tests/look7.py',out/'pose',film)
        execute('tests/inspect11.py',out/'review'/'实帧',out/'moves.csv',out/'geometry'/'pixels.csv')
        execute('tests/visible7.py',out/'review'/'实帧',out/'projected.csv',out/'geometry')
        execute('tests/lift10.py',root,out/'pose',out/'review'/'实帧')
        execute('tests/pride8.py',out/'review'/'实帧',out/'pose')
        print('Reviewed video SHA-256:',digest(film))

if __name__=='__main__':
    with local_music(opts.music,opts.offset):
        build()
