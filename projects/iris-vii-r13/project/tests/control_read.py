"""Observe actual locus and component controls just before a sheet leaves its painter.
Run from development or clean-room copy, using a second project path as argv[1].
These are design anchors. Cropped, covered and transitioning anchors may not be visible.
"""
from pathlib import Path
import sys,os,csv,math,inspect
from collections import Counter
import time
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
import film,splice,cadence,rail
from easel import Easel
import wings7,house7,tide7,drift7,post7,zenith7,exposures,relay7
e=Easel(128,1.)
target=Path(sys.argv[2]);target.parent.mkdir(exist_ok=True,parents=True)
dt=float(sys.argv[3])if len(sys.argv)>3 else 1.
keys={'launch':('bx','by'),'spark':('a','b'),'departure':('u','y'),'lamps':('x','y'),'news':('rx','ry'),'numbers':('X','Y'),'folding':('cx','cy'),'shutter':('cx','cy'),'receipt':('x','y1'),'blank':('X','Y'),'crest':('ox','oy'),'roar':('cx','cy'),'returning':('X','Y'),'starpost':('x','y')}
dump=[];vars0={}
def read(self,*args,**kw):
 L=sys._getframe(1).f_locals
 vals={k:v for k,v in L.items() if isinstance(v,(float,int))}
 a,b=keys.get(name,('x','y'))
 if a not in vals or b not in vals:print('lost',name,sorted(vals));raise SystemExit(2)
 vars0[name]=[k for k in vals]
 frame.update(t=vals['t'],body=self.f,x=vals[a],y=vals[b],coordinates=a+' '+b)
 for tag in ['x2','y2','x1','y1','z','k','s','L','d','r','w','q','v','u','ax','x0','size','h','ang','cy','bx','by','px','py','u0','R','pivot','X','Y','dx','dy','s0','q0','yaw','tr','a','b','b1','c1','r1','r2','u1','core','diam','sx','j']:
  if tag in vals:frame['ctrl_'+tag]=float(vals[tag])
for m in (wings7,house7,tide7,drift7,post7,zenith7):m.ink=read
if len(sys.argv)>4:
 import dials_read
 record=dials_read.attach(e,sys.argv[4])
stamp=time.perf_counter()
for j in range(round(1170/dt)):
 t=j*dt
 n=int(t);name=film.shot(n)
 e.begin(t);e.output=t;exposures.SAMPLE=n
 frame={'F':t,'shot':name,'cut':int(n in film.DATES),'insert':int(n in exposures.NOTES),'gate':int(n in splice.SCHEDULE)}
 film.BOOK[name](e,t)
 if 'x' not in frame:
  fk=next(x for x,k in film.SHOTS if k==name)
  frame.update(x=e.pins[fk][0],y=e.pins[fk][1],t=t,body=t,coordinates='visible pin')
  if fk==819:
   import kings4
   a=kings4.point(t);b=kings4.eye(t);c=kings4.carriage(t);l=kings4.pupil(t,False)
   frame.update(ctrl_letter_x=a[0],ctrl_letter_y=a[1],ctrl_eye_x=b[0],ctrl_eye_y=b[1],ctrl_depth=c[2],ctrl_front_x=l[0],ctrl_front_y=l[1])
 k=film.DATES[film.SHOTS.index(next(it for it in film.SHOTS if it[1]==name))]
 if k in e.pins:
  frame['pin_x'],frame['pin_y']=e.pins[k]
  if k in (668,687):frame.update(x=e.pins[k][0],y=e.pins[k][1],coordinates='camera pin')
 frame.update(visible_geom=int(0<=frame['x']<1920 and 0<=frame['y']<1080))
 dump.append({k:round(v,7)if type(v)is float else v for k,v in frame.items()})
with target.open('w',encoding='utf-8-sig',newline='')as h:
 w=csv.DictWriter(h,list(dict.fromkeys(k for r in dump for k in r)));w.writeheader();w.writerows(dump)
if len(sys.argv)>4:record()
print('Anchors',len(dump),len(vars0),target.name,round(time.perf_counter()-stamp,2))
