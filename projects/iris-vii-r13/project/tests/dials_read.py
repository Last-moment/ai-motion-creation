"""Optional telemetry from the live primary painter. Attach from control_read.py.
Only the titular sheet at integer frame centres is probed. Quantities in
local millimetres/pitches are marked as such, not screen-space measurements.
"""
import sys,os,csv,math
from pathlib import Path
from collections import Counter
import instruments,threadtrace,express,glass,lenses,separation,film
def attach(e,folder):
 global rows,coords
 rows=[];coords=[];folder=Path(folder);folder.mkdir(exist_ok=True,parents=True)
 def observer(n,name,f,points,q,camera):
  if n not in threadtrace.PRINTED or not threadtrace.wire_strength(n,f):return
  for i,(p,r)in enumerate(zip(points,q)):
   x,y,*rest=p
   coords.append([n,f,name,i,x,y,rest[0],*camera,*r])
 e.trace_read=observer
 def probe(fn,source):
  def go(*args,**kwargs):
   import inspect
   s=args[0];f=s.f
   if int(f)!=f or not instruments.enabled(s):return source(*args,**kwargs)
   q=instruments.cue(s)
   cap={}
   def intercept(frame,event,arg):
    if event=='return' and frame.f_code is source.__code__:cap.update(frame.f_locals)
   prev=sys.getprofile()
   try:
    sys.setprofile(intercept)
    res=source(*args,**kwargs)
   finally:sys.setprofile(prev)
   if not cap:return res
   x,y=(62.,980.)if fn=='perforator'else (cap['x'],cap['y'])
   X,Y=s.link.at(x,y)
   data=dict(f=int(f),shot=film.shot(f),start=q,component=fn,x=X,y=Y)
   def save(unit,**fields):data.update(unit=unit,**fields)
   if fn=='folio':
    kw={key:cap[key] for key in ['i','start','n','white']}
    N=kw['n'];dy=[instruments.panel(f,q,j,N,kw['start'],kw['white']) for j in range(N)]
    save('pitch',cursor=cap['idx'],echo=instruments.cursor(f-.92*instruments.rail.TRAIL,q,N,kw['i']),
           head_y_on_paper=dy[0][1]/103,tail_y_on_paper=dy[-1][1]/103,slots=N,slot_px=cap['w']*s.link.s/N)
   if fn=='mill':save('local_px',cursor=cap['x0'],stock=cap['dir']*268*(.5-cap['b']),magnification=cap['w']*s.link.s/464.)
   if fn=='azimuth':save('local_px',cursor=cap['v'],stock=cap['pos'],echo=(2*cap['j']-1)*cap['L'],magnification=cap['s']*s.link.s)
   if fn=='perforator':save('local_px',cursor=cap['p'],stock=cap['xoff']*.25,echo=cap['k'])
   if fn=='pin':save('fraction',cursor=cap['v'],echo=cap['k'])
   if fn=='signal':save('deg',cursor=cap['heading'],echo=cap['dir']*(-122.+164*cap['b'])+cap['j']*120)
   if fn=='column':save('fraction',cursor=cap['exposed'])
   if fn=='chart':save('local_px',cursor=cap.get('at'),stock=cap['k'])
   if fn=='runner':
    end=s.link.at(cap['X'],cap['Y'])
    save('fraction',cursor=cap['lead'],echo=cap['W'],head=cap['Q'],marker_x=end[0],marker_y=end[1])
   rows.append(data)
   return res
  return go
 for fn in ('folio','runner','azimuth','mill','pin','signal','column','chart','perforator'):
  setattr(instruments,fn,probe(fn,getattr(instruments,fn)))
 def save():
  cnt=Counter();keys=list(dict.fromkeys(k for row in rows for k in row))
  with open(folder/'interface.csv','w',encoding='utf-8-sig',newline='')as h:
   w=csv.DictWriter(h,['copy']+keys);w.writeheader()
   for v in rows:
    k=(v['f'],v['component']);cnt[k]+=1
    w.writerow(dict(copy=cnt[k],**{n:round(z,5)if isinstance(z,float)else z for n,z in v.items()}))
  with open(folder/'projection.csv','w',encoding='utf-8-sig',newline='')as h:
   w=csv.writer(h);w.writerow('sheet f tag corner lx ly lz ox oy scale bank yaw turn focal x y'.split());w.writerows(coords)
  print('active',len(set(r['shot']for r in rows)),Counter(r['component'] for r in rows),'corners',len(coords))
 return save
