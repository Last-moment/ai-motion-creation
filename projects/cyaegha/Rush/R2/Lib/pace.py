"""Visual inspection aid. Estimate layer movement over each 1/5 s span, excluding hard cuts.
These are visible feature speeds, not a camera's world coordinates.
"""
import os,sys
from pathlib import Path
import cv2 as cv,numpy as np,subprocess as sp,time,argparse,json,csv
cv.setNumThreads(2)
BASE=Path(__file__).resolve().parents[1];ROOT=BASE.parent
os.chdir(ROOT)
clips=[(1237,1813),(1813,3541),(5845,6709),(6709,8149)]
def stream(p,t0,n,res=(320,180)):
 cmd=['ffmpeg','-nostdin','-v','error','-threads','4','-ss','%.12f'%(t0/60.),'-i',str(p),'-map','0:v:0','-an','-frames:v',str(n),'-vf','scale=%d:%d:flags=area:in_color_matrix=bt709,format=gray'%res,'-f','rawvideo','-']
 return np.frombuffer(sp.check_output(cmd),np.uint8).reshape(-1,res[1],res[0])
def part(k,v2=False):
 s=(BASE if v2 else ROOT)/('Segments/%02d/Preview'%k)
 name='Cyaegha_Rush_%02d_1080p60_Preview.mp4'%k
 return s/('Cyaegha_R2_%02d_1080p60_Preview.mp4'%k if v2 else name)
def sweep(x):
 q=cv.DISOpticalFlow_create(cv.DISOPTICAL_FLOW_PRESET_FAST)
 q.setFinestScale(1);q.setGradientDescentIterations(13)
 rows=[]
 for i,y in enumerate(x[1:]):
  prev=x[i]
  shift=q.calc(prev,y,None)
  a,b=shift[...,0],shift[...,1]
  v=cv.magnitude(a,b)
  dx=cv.Sobel(prev,cv.CV_32F,1,0);dy=cv.Sobel(prev,cv.CV_32F,0,1)
  good=(dx**2+dy**2)>512
  if good.sum()<180:good[:]=True
  # A cut or severe occlusion can break flow. Reject by warping error, not speed.
  y0,x0=np.mgrid[:y.shape[0],:y.shape[1]].astype('f4')
  warp=cv.remap(y,x0+a,y0+b,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
  loss=cv.absdiff(prev,warp)
  raw=cv.absdiff(prev,y)
  mask=(loss<26)&good
  if mask.sum()<100:mask=good
  lo,med,hi,peak=np.percentile(v[mask],[25,50,75,90])
  rows.append([lo,med,hi,peak,float(raw.mean()),float(loss.mean()),float(mask.sum()/good.sum())])
 return np.array(rows)
def report(k,p,vstart,a,b,tag,write=True):
 clock=time.monotonic()
 x=stream(p,a-vstart,b-a)
 if len(x)!=b-a:raise RuntimeError((len(x),b-a))
 vals=sweep(x)
 if write:
  d=BASE/'Analysis'
  with (d/('%s_%02d.csv'%(tag,k))).open('w',newline='') as file:
   w=csv.writer(file)
   w.writerow(['frame','P25','P50','P75','P90','MAD','warped_MAD','coverage'])
   for i,l in enumerate(vals):w.writerow([i+a,*l.round(4)])
 print('PACE',tag,k,a,b,'seconds',round(time.monotonic()-clock,2),flush=True)
 return vals
def read(k,tag='original'):
 f=BASE/'Analysis'/('%s_%02d.csv'%(tag,k))
 v=np.loadtxt(f,skiprows=1,delimiter=',')
 return int(v[0,0]),v[:,1:]
def summarise(a,b,k,tag='original',window=12):
 first,v=read(k,tag)
 values=v[a-first:b-first];p=values[:,2]
 centres=[(a+i,float(np.median(p[i:i+window]))) for i in range(0,len(p)-window+2,window)]
 rates=np.array([x[1] for x in centres])
 return ([round(float(x),2) for x in np.percentile(rates,[5,25,50,75,95])],
    [(f,round(s,2))for f,s in sorted(centres,key=lambda e:e[1])[:5]])
if __name__=='__main__':
 for u in sys.argv[2:]:
  k=int(u)
  a,b=clips[k-1]
  tag=sys.argv[1]
  if tag!='read':report(k,part(k,tag=='new'),[0,1813,4261,6709][k-1],a,b,tag)
  print(summarise(a,b,k,'original' if tag=='read' else tag),flush=True)
