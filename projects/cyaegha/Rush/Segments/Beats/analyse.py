"""Whole.wav to 2-ms analysis. Generates only local tables in this directory."""
import json,sys,math,hashlib,os,subprocess as sp,numpy as np
from pathlib import Path
B=Path(__file__).resolve().parent;os.chdir(B)
source=B.parents[1]/'Music'/'Whole.wav'
raw=sp.check_output(['ffmpeg','-hide_banner','-nostdin','-v','error','-i',str(source),'-ac','2','-ar','48000','-f','f32le','-'])
y=np.frombuffer(raw,'<f4').reshape(-1,2)
print('Samples',len(y),'duration',len(y)/48000,'frames',len(y)/800,flush=True)
pcm=sp.check_output(['ffmpeg','-hide_banner','-nostdin','-v','error','-i',str(source),'-ac','2','-ar','24000','-f','f32le','-'])
q=np.frombuffer(pcm,'<f4').reshape(-1,2)
m=q.mean(axis=1); s=(q[:,0]-q[:,1])*.5
hop=48;SR=24000
def inspect(z,n,edges):
    F=np.fft.rfftfreq(n,1/SR)
    A=np.lib.stride_tricks.sliding_window_view(np.pad(z,(n//2,n//2)),n)[::hop]
    h=np.hanning(n).astype('f')
    bands=[]
    flux=[];flux2=[];hi=[];flat=[];rms=[];hps=[]
    prev=np.zeros(n//2+1,'f')
    for j in range(0,len(A),1536):
        a=A[j:j+1536]
        r=np.abs(np.fft.rfft(a*h,axis=1))*(2/n)
        log=np.log1p(r*350)
        nf=np.maximum(0,np.diff(log,axis=0,prepend=prev[None,:]))
        prev=log[-1]
        flux.append(nf.sum(1))
        flux2.append(nf[:,F>1000].sum(1))
        hi.append((r@F)/(r.sum(axis=1)+1e-9))
        flat.append(np.stack([np.sum(r[:,(F>=l)&(F<u)]**2,axis=1)**.5 for l,u in zip(edges,edges[1:])],1))
        rms.append(np.mean(a*a,axis=1)**.5)
        freq=F[(F>=45)&(F<240)]
        hps.append(freq[np.argmax(r[:,(F>=45)&(F<240)],axis=1)])
    return [np.concatenate(k) for k in (flux,flux2,hi,flat,rms,hps)]
e1=[0,105,160,260,440,660,900,1200,1600,2200,3000,4200,6000,8000,12000]
e2=[0,75,110,160,230,300,410,500,1000,1800,3800,7400,12000]
u,v,c,b,r,n=inspect(m,384,e1)
w,x,t,k,p,f=inspect(m,1440,e2)
_,_,_,d,sr,_=inspect(s,384,e1)
N=len(u);a=np.arange(N)*hop/SR
rmsLR=np.mean(np.pad(y,((0,(-len(y))%96),(0,0))).reshape(-1,96,2)**2,axis=(1,2))**.5
assert abs(len(rmsLR)-N)<=1
np.savez('analysis_2ms.npz',a=a,u=u,v=v,c=c,b=b,r=r,n=n,w=w,x=x,t=t,k=k,p=p,f=f,d=d,sr=sr,q=q,rmsLR=rmsLR,sample_count=len(y))
print('Data checked',N,'total 2-ms frames',flush=True)
