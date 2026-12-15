"""Cue-sheet and rhythm tools. Time keys use 60 ticks per second. Native output uses 30 frames per second."""
import math
from math import sin,cos,pi,exp,sqrt,atan2,hypot,floor
from pathlib import Path
HOME=Path(__file__).resolve().parent
HZ=60
FPS=30
STEP=HZ/FPS
def ticks(frame):return STEP*frame
RATE=44100
DURATION=39
NFRAMES=DURATION*FPS
BPM=195
GRID=60*60/BPM
PICKUP=.0771*60
BAR=(0,42,115,189,263,337,411,485,558,632,706,780,854,928,1002,1075,1140)
KICKS=(5,42,60,78,97,115,134,152,171,189,208,226,245,263,282,300,
       337,346,355,374,392,411,429,448,466,485,503,522,540,558,568,586,605,
       623,628,632,651,669,688,706,725,743,762,780,798,817,835,854,872,891,
       900,909,914,918,923,928,946,965,978,992,1011,1020,1038,1043,1048,1052,1057,1062,1075)
def sat(t):return min(1.,max(0.,t))
def at(f,a,b):return sat((f-a)/(b-a))
def fr(f):return int(f+.5)
def lerp(x,y,k):return x+(y-x)*k
def step(f,a,b):
    x=at(f,a,b);return (3-2*x)*x*x
def glide(f,a,b):
    x=at(f,a,b);return x*x*x*(10+x*(-15+6*x))
def fall(f,a,b,p=3.):return 1.-(1.-at(f,a,b))**p
def wind(f,a,b,p=3.):return at(f,a,b)**p
def snap(f,hit,d=10,p=3.):return 0. if fr(f)<hit else (1.-at(f,hit,hit+d))**p
def pop(f,hit,d=14,overshoot=1.35):
    k=at(f,hit,hit+d)-1.
    return 1.+k*k*((overshoot+1.)*k+overshoot)
def near(f,cues=KICKS):
    return next((a for a in reversed(cues) if fr(f)>=a),-60)
def pulse(f,d=10,p=3.,cues=KICKS):return snap(f,near(f,cues),d,p)
def join(f,keys):
    """(frame,value,easing to the following point). 'm' is a carried linear glide."""
    if f<=keys[0][0]:return keys[0][1]
    for a,b in zip(keys,keys[1:]):
        if f<=b[0]:
            k=a[2] if len(a)>2 else 's'
            if k=='H':q=0 if fr(f)<b[0] else 1
            elif k=='m':q=at(f,a[0],b[0])
            elif k=='s':q=step(f,a[0],b[0])
            elif k=='g':q=glide(f,a[0],b[0])
            elif k=='o':q=fall(f,a[0],b[0])
            elif k=='i':q=wind(f,a[0],b[0])
            elif k=='p':q=pop(f,a[0],b[0]-a[0])
            elif k>0:q=wind(f,a[0],b[0],k)
            else:q=fall(f,a[0],b[0],-k)
            return lerp(a[1],b[1],q)
    return keys[-1][1]
def carry(f,keys):
    """Cubic Hermite values with velocities in units per output frame."""
    if f<=keys[0][0]:return keys[0][1]
    for (a,pa,va),(b,pb,vb) in zip(keys,keys[1:]):
        if f<=b:
            h=b-a;t=(f-a)/h
            return (1+2*t)*(1-t)**2*pa+t*(1-t)**2*h*va+t*t*(3-2*t)*pb+t*t*(t-1)*h*vb
    return keys[-1][1]
def extract(path):
    # Do not resample, retime, fade or dither the supplied stereo FLAC.
    import soundfile as sf
    with sf.SoundFile(path) as stream:
        assert stream.samplerate==RATE and stream.channels==2
        assert stream.subtype=='PCM_16'
        stream.seek(162*RATE)
        x=stream.read(39*RATE,dtype='int16')
    assert len(x)==39*RATE
    (HOME/'audio').mkdir(exist_ok=True)
    sf.write(HOME/'audio'/'162-201.flac',x,RATE,subtype='PCM_16')
def analyze():
    import soundfile as sf,numpy as np, csv
    x,s=sf.read(HOME/'audio'/'162-201.flac')
    assert x.shape==(DURATION*RATE,2) and s==RATE and RATE%FPS==0
    def rms(a):return float(np.sqrt(np.mean(a*a)))
    def db(x):return round(20*math.log10(max(1e-8,x)),3)
    def range_at(a,i):
        h=int(0.5*s/FPS)
        return a[max(0,i-h):min(i+h,len(a))]
    # Centre each analysis window in its frame; low, middle and high are RMS
    # of ideal zero-phase frequency partitions. No such filter is in the cut.
    mid=x.mean(1)
    hz=np.fft.rfftfreq(len(x),1./s);freq=np.fft.rfft(mid)
    low=np.fft.irfft(freq*(hz<180));upper=np.fft.irfft(freq*(hz>5800))
    body=mid-low-upper
    vals=[]
    st=s//FPS
    for i in range(NFRAMES):
        z=slice(i*st,(i+1)*st)
        vals.append([i,round(i/FPS,8),round(162+i/FPS,8),int(any(round(z/STEP)==i for z in BAR)),int(any(round(z/STEP)==i for z in KICKS)),
           *[db(rms(m[z])) for m in [x,low,body,upper]],round(float(np.max(np.abs(x[z]))),6)])
    p=HOME/'audio'/'score.csv'
    with p.open('w',encoding='utf8',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['frame','time_s','song_s','old_bar_near','audio_landmark_near','stereo_dbfs','lt180_dbfs','180_5800_dbfs','gt5800_dbfs','peak'])
        w.writerows(vals)
    return vals
if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--extract',type=Path)
    args=ap.parse_args()
    if args.extract:extract(args.extract)
    a=analyze()
    print(len(a),'frames. Minimum full-frame stereo RMS:',min(row[5] for row in a),'dBFS')
