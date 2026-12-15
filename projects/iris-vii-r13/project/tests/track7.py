"""Projection and aperture ticks from a live IRIS project. These measurements
are BEFORE the shutter, matte clipping, ink and codec. Negative space on the
page is not counted as visible motion. F is the editor clock, P is playback.
"""
import csv,math,sys
from pathlib import Path
project=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(project))
import film,r4move,passage,cadence,splice,exposures
from easel import Easel
E=Easel(128,1.)
out=[]
def add(group,label,f,xy,gate):
 x,y=map(float,xy)
 out.append(dict(shot=group,anchor=label,F=f,P=f-9,time=round((f-9)/30,9),x=round(x,6),y=round(y,6),
                 inside=int(0<=x<1920 and 0<=y<1080),gate=round(float(gate),6)))
def weight(f,c):
 if c in r4move.GATES:return r4move.gate(f,c)
 return cadence.port(f,c)[1]
for lo,hi,first,next_ in ((27,60,22,43),(128,167,128,153),(251,295,240,265)):
 for f in range(lo,hi+1):
  q=weight(f,next_)
  for n in [first,next_]:
   # Continue motion under the incoming matte.
   name=film.shot(n)
   E.begin(float(f));E.output=f;exposures.SAMPLE=f
   film.BOOK[name](E,splice.pose(float(f),next_,n==first))
   if n in E.pins:
    add(n,{22:'star',43:'fold',128:'speck',153:'eye',240:'balloon',265:'platen'}[n],f,E.pins[n],q)
   if n==265:
    for lab,xy in zip(('spool_L','spool_R','sheet','spacebar'),E.taps['press']):add(n,lab,f,xy,q)
   if hasattr(E,'extra7'):
    for key,val in E.extra7.items():add(n,key,f,val,q)
    E.extra7={}
   E.reset()
fout=Path(sys.argv[2]);fout.parent.mkdir(parents=True,exist_ok=True)
with fout.open('w',encoding='utf-8-sig',newline='')as b:
 h=csv.DictWriter(b,list(out[0]));h.writeheader();h.writerows(out)
print(len(out),fout.name)
