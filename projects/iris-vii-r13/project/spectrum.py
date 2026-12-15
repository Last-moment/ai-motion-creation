"""Make two small numerical sources for native printing. Rebuild only if
the audio clip or the typographic matrices are changed. Never a video frame.
"""
from pathlib import Path
import hashlib,numpy as np, soundfile as sf
from PIL import Image
from scipy.ndimage import gaussian_filter1d
import json
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data';DATA.mkdir(exist_ok=True)
def letters(name,N=70000):
    weight=np.asarray(Image.open(ROOT/'ink'/(name+'.png')),np.float64)/255
    h,w=weight.shape;cum=weight.ravel().cumsum()
    rng=np.random.default_rng(1436)
    # stratified ink coverage at sub-pixel precision
    positions=np.searchsorted(cum,(np.arange(N)+rng.random(N))/N*cum[-1])
    uv=np.column_stack(((positions%w+rng.random(N))/w,(positions//w+rng.random(N))/h))
    return uv[rng.permutation(N)].astype('f4')
def auditory():
    clip,sr=sf.read(ROOT/'audio/162-201.flac')
    assert sr==44100 and len(clip)==39*sr
    samples=np.pad(clip.mean(axis=1),2048,mode='reflect')
    f=np.fft.rfftfreq(4096,1/sr)
    bins=np.geomspace(35,16650,97)
    out=[];taper=np.hanning(4096)
    for i in range(1170):
        t=i*1470+735
        p=np.abs(np.fft.rfft(taper*samples[t:t+4096]))/taper.sum()
        cs=np.histogram(f,bins,weights=p*p)[0]
        out.append(10*np.log10(1e-11+cs))
    raw=np.array(out)
    low=np.percentile(raw,8,axis=0);high=np.percentile(raw,99.5,axis=0)
    z=np.clip((raw-np.maximum(-72,low))/(high-np.maximum(-72,low)).clip(3),0,1)
    # Moderately slow release, with the attack left intact. This drives
    # the shape of a burning paper edge and never triggers cuts.
    for i in range(1,len(z)):z[i]=np.maximum(z[i],.85*z[i-1])
    return gaussian_filter1d(z,1.1,axis=1).astype('f4'),raw,bins
def write():
    a=letters('thanks');b=letters('swift');c=letters('jTitle')
    data=np.concatenate([a,b,c],axis=-1)
    np.save(DATA/'type.npy',data)
    z,db,edges=auditory()
    np.save(DATA/'sound.npy',z)
    np.savetxt(DATA/'bands.csv',np.column_stack((162+(np.arange(len(db))+.5)/30,db)),delimiter=',',fmt='%.4f',header='frame_center_s,'+','.join('%g-%g'%(x,y) for x,y in zip(edges,edges[1:])),comments='')
    record={'items':int(len(data)),'curve':'96 equal-log-frequency bands, 4096 sample Hann, 1470 hop, per-band 8–99.5 percentile range, 0.85 release, Gaussian 1.1 bins.','hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in DATA.glob('*.npy')}}
    (DATA/'generation.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),'utf8')
    print(record)
if __name__=='__main__':write()
