"""Local archive check. No uploads or network operations."""
import sys, json,hashlib,subprocess as sp
from pathlib import Path
from score import P
from assemble import fingerprint
from encodes import totals,probe
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def read(n):return json.loads((P/n).read_text())
def verify():
 src=P/'output/Control/film.mp4'
 rows=read('output/Cels/Parts/positions.json')
 assert len(rows)==4 and sum(len(o['cuts']) for o in rows)==38
 for o in rows:
    head=P/'output/Cels/Parts'
    assert sha(head/o['filename'])==o['sha256']
    assert all(sha(head/r['asset'])==r['sha256'] for r in o['cuts'])
 shots=read('edit/cues_v14.json')
 cuts=read('Diagnostics/cuts.json')
 assert len(shots)==13 and len(cuts)==12
 assert all(b['in']==a['out']==c['cut'] and c['cut']-c['f'] in (0,1) for a,b,c in zip(shots,shots[1:],cuts))
 assert len(read('Diagnostics/Frost.json')['samples'])==73
 assert all(o['new_accel']<.24*o['old_accel']for o in read('Diagnostics/handoff.json').values())
 for name in ['output/Control/film.mp4','output/film.mp4']:
    p=P/name
    if p==src or p.exists():
        v,a,fmt=probe(p);t=totals(p)
        assert t['frames']==874 and max(abs(float(x['duration'])-874/30)for x in [a,v])<.00005
        assert t['max_av_1s']<=19000000 and abs(t['video_bps']-9000000)<35000
        assert (v['width'],v['height'],a['codec_name'])==(1920,1080,'aac')
        assert fingerprint(src)==fingerprint(p)
        print(name,t)
 print('4 PSD, 38 parts, 12 cuts, type motion, frost ramp and local media verified')
if __name__=='__main__':verify()
