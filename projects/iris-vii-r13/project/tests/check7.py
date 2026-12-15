"""Verify the final 30p edit from decoded H.264 and AAC, independently of
render frames. Label all stills by source F, retain presentation timestamps.
"""
from pathlib import Path
from fractions import Fraction
import sys,csv,os,hashlib,json,math
import av,numpy as np,cv2,soundfile as sf
from scipy.signal import correlate,correlation_lags
cv2.setNumThreads(2); cv2.ocl.setUseOpenCL(False)
ROOT=Path(__file__).resolve().parents[1]
target=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else ROOT/'checks/decoded'
out.mkdir(parents=True,exist_ok=True)
shots=out/'实帧';shots.mkdir(exist_ok=True)
mini=out/'巡片';mini.mkdir(exist_ok=True)
sourcelist=[20,34,41,42,43,47,51,54,77,100,134,140,144,148,153,157,180,230,246,264,269,270,274,279,282,289,382,410,460,502,642,650,680,711,760,808,815,822,830,835,841,844,850,853,857,858,862,864,878,890,927,936,965,1030,1050,1055,1086,1110,1132]
pick=set(sourcelist)
for a,b in [(9,175),(238,318),(429,495),(669,686),(796,906),(1030,1128),(1165,1169)]:
    pick.update(range(a,b+1))
def log(path,a):
    path.write_text(json.dumps(a,indent=2,ensure_ascii=False),'utf8')
def table(name,head,rows):
    with (out/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
        r=csv.writer(f);r.writerow(head.split(','));r.writerows(rows)
def jpeg(path,a,q=95):
    ok,enc=cv2.imencode('.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]);assert ok
    path.write_bytes(enc.tobytes())
with target.open('rb')as h:sha=hashlib.file_digest(h,'sha256').hexdigest()
with av.open(str(target))as c:
    v=c.streams.video[0]
    a=c.streams.audio[0] if c.streams.audio else None
    with target.open('rb') as fh:head=fh.read(1024*1024)
    st=dict(path=target.name,bytes=target.stat().st_size,sha256=sha,
            geometry=[v.width,v.height],count=v.frames,seconds=float(v.duration*v.time_base),
            fps=str(v.average_rate),avc=v.bit_rate,video=v.codec_context.name,audio=None,
            video_timebase=str(v.time_base),container_order='moov first' if b'moov' in head
            and (b'mdat' not in head or head.index(b'moov')<head.index(b'mdat')) else 'mdat first')
    assert v.average_rate==30 and v.frames==1161 and v.duration*v.time_base==Fraction(387,10),st
    assert st['geometry']==[1920,1080] and st['video']=='h264' and 8750000<=st['avc']<=9250000,st
    if a is not None:
        st.update(aac=a.bit_rate,audio=a.codec_context.name,pcm_rate=a.sample_rate,
                  audio_seconds=float(a.duration*a.time_base),audio_count=int(a.duration*a.time_base*a.sample_rate))
        assert st['audio']=='aac' and a.duration*a.time_base==v.duration*v.time_base and a.sample_rate==44100,st
    elif os.environ.get('IRIS_R13_LOCAL_CUT'):
        raise ValueError('Expected an AAC track for a --music reference check.')
    assert st['container_order']=='moov first'
    print('file',st,flush=True)
with av.open(str(target))as c:
    sv=c.streams.video[0];sv.thread_type='AUTO'
    prev=None;hashset=set();rows=[]
    for j,frame in enumerate(c.decode(video=0)):
        n=j+9
        assert frame.pts*frame.time_base==Fraction(j,30),(n,frame.pts)
        lum=np.ndarray((frame.height,frame.planes[0].line_size),buffer=frame.planes[0],dtype='uint8')[:,:frame.width]
        key=hashlib.sha256(lum.tobytes()).hexdigest();hashset.add(key)
        gray=cv2.resize(lum,(480,270),interpolation=cv2.INTER_AREA)
        diff=None if prev is None else cv2.absdiff(gray,prev)
        array=frame.to_ndarray(format='bgr24')
        if n in pick:jpeg(shots/f'F{n:04}.jpg',array,96)
        jpeg(mini/f'F{n:04}.jpg',cv2.resize(array,(576,324),interpolation=cv2.INTER_AREA),91)
        rows.append([n,j,frame.pts,round(float(frame.time),8),round(162+n/30,8),int(frame.key_frame),round(float(gray.mean()),4),round(float(gray.std()),4),''if prev is None else round(float(diff.mean()),5),''if prev is None else round(float((diff>20).mean()),6),key])
        prev=gray
    assert len(rows)==1161==len(hashset)
    st['decoded_unique_y']=len(hashset)
    st['minimum_luma_std']=min(t[7]for t in rows)
    st['largest_changes']=[(t[0],t[8]) for t in sorted(rows[1:],key=lambda x:x[8],reverse=True)[:15]]
    st['idr']=[t[1]for t in rows if t[5]]
    st['native_stills']=len(pick)
    table('视频','source_F,play_F,pts,play_seconds,song_seconds,idr,mean_y,std_y,mean_abs_change,pixel_share_gt20,y_sha256',rows)
reference=os.environ.get('IRIS_R13_LOCAL_CUT')
if st['audio'] is None or not reference:
    st['audio_check']='video only' if st['audio'] is None else 'AAC duration only, reference omitted'
    log(out/'交付核对.json',st)
    print('decoded',len(hashset),st['audio_check'],flush=True)
    sys.exit(0)
# The last coded AAC access unit can include encoder padding. Use stream
# duration, start_pts and edit list. Measure each stereo channel separately.
with av.open(str(target))as c:
    signal=[];i=0
    for f in c.decode(audio=0):
        assert f.pts*f.time_base==Fraction(i,44100)
        signal.append(f.to_ndarray().T)
        i+=f.samples
    actual=np.concatenate(signal,axis=0)[:st['audio_count']]
    assert len(actual)==1706670
    st['padding_after_edit_list']=i-len(actual)
x,r=sf.read(reference,start=13230)
assert x.shape==actual.shape
# Reference by sample, not by the number of full AAC packets. Measure
# attenuation against the unfaded cut before the gain correction, at identical
# source times. Preserve left/right correlation for the half-second tests.
assert r==44100 and len(x)==1706670
assert st['geometry']==[1920,1080] and st['video']=='h264' and st['audio']=='aac'
assert 8750000<=st['avc']<=9250000
assert actual.shape[1]==2 and len(actual)==len(x)
i0=(1132-9)*1470
i1=len(x)-882
env=np.cos(np.clip((np.arange(len(x))-i0)/(i1-i0),0.,1.)*np.pi*.5)**2
def db(p):
    return float(10*np.log10(max(np.mean(p.astype('float64')**2),1e-16)))
def pk(p):
    return float(20*np.log10(max(1e-10,np.max(abs(p)))))
def att(a,b):
    return db(actual[a:b])-db(x[a:b])+4.75
tail=[]
for f in range(1100,1170):
    a=(f-9)*1470
    b=a+1470
    tail.append([f,f-9,a,round(a/r,8),round(db(x[a:b]),5),round(db(actual[a:b]),5),
                 round(att(a,b),5),round(db(x[a:b]*env[a:b,None])-db(x[a:b]),5)])
table('片尾包络','F,P,sample,output_sec,unmodified_dBFS,decoded_dBFS,relative_gain_dB,design_dB',tail)
outshape=actual.astype('float64')
from scipy.signal import resample_poly
maxima=[max(abs(resample_poly(outshape[:,c],4,1,window=('kaiser',9.)))) for c in range(2)]
fade=dict(start_F=1132,start_P=1123,start=i0,end=i1,rate=r,span_s=(i1-i0)/r,
          leading_ratio_db=att(0,i0),last_20ms_dbfs=db(actual[-882:]),
          last_10ms_dbfs=db(actual[-441:]),last_sample=actual[-1].tolist(),
          last_100ms_dbfs=db(actual[-4410:]),peak_dbfs=pk(outshape),
          over_full=int(np.sum(np.abs(actual)>1)),
          tp4x_dbfs=float(20*np.log10(max(maxima))),
          shape='raised cosine, 44100 Hz, AAC aliasing measured after decode',
          max_frame_error_through_F1166=max(abs(m[-1]-m[-2])for m in tail[:-3]),
          before_dB_change_last100ms=att(len(x)-4410,len(x)))
st['fade']=fade
log(out/'尾声复验.json',fade)
print('tail',fade,flush=True)
assert abs(fade['leading_ratio_db'])<.25 and fade['last_10ms_dbfs']<-77.
assert fade['before_dB_change_last100ms']< -34. and fade['over_full']==0 and fade['tp4x_dbfs']<-.38
x=x*env[:,None]
slices=[]
for k in [0,44100,*[max(0,round((n-9)*1470)-11025) for n in sourcelist],len(x)-44100,len(x)-22050]:
    for ch in [0,1]:
        length=22050
        P=actual[k:k+length,ch].astype('f8')
        Q=x[k:k+length,ch]
        corr=correlate(P,Q,mode='full',method='fft')
        idx=int(corr.argmax());lag=idx-len(Q)+1
        R=float(corr[idx]/math.sqrt((P*P).sum()*(Q*Q).sum()))
        slices.append([k,ch,lag,round(R,7),round(10*math.log10((P*P).sum()/(Q*Q).sum()),4)])
st['sample_lags']=sorted(set(q[2]for q in slices))
st['correlation_min']=min(q[3]for q in slices)
st['peak']=float(np.max(np.abs(actual)))
st['rms_delta_db']=round(10*math.log10((actual**2).sum()/(x*x).sum()),4)
table('音频','sample,channel,lag_samples,normalised_cross_correlation,delta_dB',slices)
log(out/'交付核对.json',st)
print('decoded',len(hashset),'offsets',st['sample_lags'],'min corr',st['correlation_min'],'delta',st['rms_delta_db'],'max luma changes',st['largest_changes'][:7])
assert max(abs(v)for v in st['sample_lags'])<=1
assert st['correlation_min']>.951
