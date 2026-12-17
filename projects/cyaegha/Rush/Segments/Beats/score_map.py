"""Local cue tables, attack analysis and portable AE marker script builder."""
from pathlib import Path
import os,math,numpy as np,json,csv,hashlib
B=Path(__file__).resolve().parent
os.chdir(B)
A=np.load('analysis_2ms.npz')
T=A['a'];U=A['u'];K=A['k'];R=A['rmsLR'];C=A['c'];samples=int(A['sample_count'])
duration=samples/48000
frames=math.ceil(samples/800)
fps=60
assert len(R)==len(T)
def dd(x):return 20*np.log10(max(1.e-9,x))
def span(start,end):
    return slice(max(0,math.ceil(start*500/fps)),min(len(T),math.ceil(end*500/fps)))
def getpeak(signal,a,b):
    s=span(a,b)
    if s.start>=s.stop:return None,None
    j=int(s.start+np.argmax(signal[s]))
    return round(j*.12,3),round(float(signal[j]),3)
def loud(a,b):
    s=span(a,b)
    z=R[s]
    if not len(z):return None
    return round(float(dd(np.sqrt(np.mean(z*z)))),2)
def stat(f):
    typ,tval=getpeak(U,f-1,f+2.5)
    lb,lv=getpeak(low,f,f+8.5)
    if f>=8162:
        return {'attack_frame':None,'attack_peak':None,'approx_peak_f':None,'bass_crest_f':None,'bass_crest_db':None,'hard':False}
    return {'attack_frame':typ,'attack_peak':tval,'approx_peak_f':int(round(typ)) if tval>=25 else None,'bass_crest_f':lb,'bass_crest_db':round(float(dd(lv)),2),'hard':bool(tval>=48)}
def item(f,label,kind):
    rec=dict(frame=int(f),seconds=round(f/fps,6),label=label,kind=kind)
    if f>=85 and f<=8149:
        rec['bar']=1+(f-85)//72;rec['beat']=1+((f-85)%72)//18
        rec['beat_offset_f']=(f-85)%18
    else:
        rec['bar']=None;rec['beat']=None;rec['beat_offset_f']=None
    rec.update(stat(f))
    return rec
low=np.linalg.norm(K[:,:3],axis=1)
seg_raw=Path('segments.txt').read_text(encoding='utf-8-sig').strip().splitlines()
cue_raw=Path('cues.txt').read_text(encoding='utf-8-sig').strip().splitlines()
sections=[];cues=[];bars=[];beats=[]
for line in seg_raw:
    f,title,description=line.strip().split('|')
    f=int(f)
    row=item(f,title,'section')
    row.update(notes=description,section_id=len(sections)+1)
    sections.append(row)
for n,row in enumerate(sections):
    f=row['frame']
    end=sections[n+1]['frame'] if n+1<len(sections) else frames
    row.update(end_exclusive=end,length_frames=end-f,stereo_rms_dbfs=loud(f,end),brightness_hz=int(np.mean(C[span(f,end)])))
def section(f):return next(s for s in sections if s['frame']<=f<s['end_exclusive'])
for line in cue_raw:
    f,kind,label=line.strip().split('|')
    f=int(f)
    rec=item(f,label,kind)
    rec.update(section_id=section(f)['section_id'])
    cues.append(rec)
def barbeat(f):
    b=(f-85)//72+1;step=(f-85)%72//18+1
    return b,step
for f in range(85,8150,18):
    nb,st=barbeat(f)
    label='B%03d.%d'%(nb,st)
    if f==8149:label='B113.1 · 末击'
    r=item(f,label,'beat')
    r.update(section_id=section(f)['section_id'],stereo_rms_dbfs=loud(f,f+18))
    beats.append(r)
    if st==1:
        title='B%03d · %s'%(nb,section(f)['label'])
        row=item(f,title,'bar')
        end=f+72 if f<8149 else 8162
        row.update(section_id=section(f)['section_id'],end_exclusive=end,stereo_rms_dbfs=loud(f,end),brightness_hz=int(np.mean(C[span(f,end)])))
        bars.append(row)
for rows in (sections,cues,bars,beats):
    assert all(0<=r['frame']<frames for r in rows)
    assert all(x['frame']<y['frame'] for x,y in zip(rows,rows[1:]))
assert len(beats)==449 and len(bars)==113
def stats(a,b):
    ff=np.array([r['frame'] for r in beats if a<=r['frame']<b])
    picks=[]
    for f in ff:
        p,w=getpeak(U,f-4,f+5)
        if w>=28:picks.append(p-f)
    return dict(start=int(a),end_exclusive=int(b),beats=len(ff),strong=len(picks),
                median_offset_f=round(float(np.median(picks)),3) if picks else None,
                aligned=int(np.count_nonzero(abs(np.array(picks)-.70)<.3)))
geo=[85,1813,3541,4117,4693,5269,5845,6709,6997,8150]
checks=[stats(j,k) for j,k in zip(geo[:-1],geo[1:])]
# Find peaks freely in the two-millisecond flux track. Do not quantize here.
frees=[]
candidates=np.flatnonzero((U>=33)&(U>=np.roll(U,1))&(U>np.roll(U,-1)))
free=np.zeros(len(U),bool)
for j in candidates[np.argsort(U[candidates])[::-1]]:
    if np.any(free[max(0,j-40):j+41]):continue
    free[j]=True
for j in np.flatnonzero(free):
    pos=round(j*.12,3)
    if pos>=8162:continue
    frees.append(dict(frame=int(round(pos)),seconds=round(float(T[j]),5),exact_frame=pos,attack_peak=round(float(U[j]),3),strength='hard' if U[j]>=48 else 'medium'))
def gridpoints(a,b,step=9,cutoff=40.0):
    return [r for r in (item(f,'','detail') for f in range(a,b,step)) if r['attack_peak']>=cutoff]
subdivision=gridpoints(85,8150,9,40.)
hard_frames=[v['frame'] for v in subdivision]
marker_map={'sections':sections,'cues':cues,'bars':bars,'beats':beats}
report=dict(song='Cyaegha',artist='USAO',file='Music/Whole.wav',sha256=hashlib.sha256((B.parents[1]/'Music'/'Whole.wav').read_bytes()).hexdigest(),
    fps=60,frame_origin=0,fps_denominator=1,channels=2,sample_rate=48000,total_samples=samples,duration_seconds=round(duration,9),duration_frames=frames,last_frame=frames-1,locked_end_exclusive=1813,
    grid=dict(bpm=200,first_downbeat_f=85,frames_per_beat=18,beats_per_bar=4,frames_per_bar=72,last_downbeat_f=8149),
    method=dict(analysis='2 ms hop. 16 ms Hann mono log spectral flux. Low-band RMS magnitude from a 60 ms Hann transform below 160 Hz.',attack_frame='Strongest local spectral attack in the interval [frame - 1, frame + 2.5), in 60-fps units. The editorial marker uses frame.',attack_peak='Relative log-flux units. >=48 very sharp. Not a dB level.',bass_crest_f='Local low-band maximum over [frame,frame+8.5). For passages with sustained bass this is an energy reference.',hard_frames='Nominal 9-frame grid points with local measured attack >=40. Avoid using them all as cuts.',free_attacks='Flux peaks above 33 with 80 ms exclusion. Their exact_frame is unquantized and independent of the beat grid.',bars='B113 marks the final hit only. No metronome during reverb.'),
    timing_checks=checks,**marker_map,voice_frames=[v for v in cues if v['kind']=='voice'],hard_frames=hard_frames,free_attacks=frees)
def js(x):return json.dumps(x,ensure_ascii=False,indent=2)
Path('Cyaegha_markers.json').write_text(js(report),encoding='utf-8')
def table(name,records):
    with Path(name).open('w',encoding='utf-8-sig',newline='') as h:
        out=csv.DictWriter(h,fieldnames=list(records[0].keys()))
        out.writeheader()
        out.writerows(records)
for name,rows in marker_map.items():table('Cyaegha_'+name+'.csv',rows)
table('Cyaegha_attacks.csv',frees)
print('Duration',duration,'frames',frames,'checks',checks)
print('Counts',{k:len(v) for k,v in marker_map.items()},'hard',len(hard_frames),'free',len(frees))
