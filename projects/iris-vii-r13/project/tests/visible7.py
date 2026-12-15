"""Local optical checks at native size. A search is centred on a prior drawn
by the live renderer. Measurements may fail or miss the mark under an occluder.
The inferred prior is never filled in for an unresolved optical measurement.
"""
import sys,csv,json,math
from pathlib import Path
import numpy as np, cv2
cv2.setNumThreads(2)
src,track,out=map(Path,sys.argv[1:4]);out.mkdir(exist_ok=True,parents=True)
rows=list(csv.DictReader(track.read_text('utf-8-sig').splitlines()))
def readdata(f):
 im=cv2.imdecode(np.frombuffer((src/f'F{f:04d}.jpg').read_bytes(),'uint8'),1)
 assert im.shape==(1080,1920,3)
 return im
def signal(a,token):
 b,g,r=np.moveaxis(a.astype('f4'),-1,0)
 if token=='star':return np.minimum(r-b-46.,np.minimum(r-142.,g-104.))
 if token=='speck':return np.minimum(152.-r,158.-g)
 if token=='eye':return np.minimum(g-r-29.,np.minimum(b-r-6.,g-87.))
 if token in ['spool_L','spool_R']:return np.minimum(231.-b,np.minimum(r-152.,g-96.))
 if token=='spacebar':return np.minimum(r-175.,g-120.)
 raise KeyError(token)
spec=dict(star=(30,43,48,33),speck=(135,147,43,46),eye=(147,161,38,39),
          spool_L=(269,285,23,21),spool_R=(269,285,23,21),spacebar=(269,285,29,25))
observed=[];img=None;last=-1
for row in rows:
 k=row['anchor']
 if k not in spec:continue
 f=int(row['F']);lo,hi,w,h=spec[k]
 if not lo<=f<=hi:continue
 if f!=last:img=readdata(f);last=f
 x=float(row['x']);y=float(row['y'])
 item=dict(F=f,P=f-9,anchor=k,prior_x=x,prior_y=y,found_x='',found_y='',distance='',positive_px=0,status='outside')
 px,py=round(x),round(y)
 if w<=px<1920-w and h<=py<1080-h:
  cropped=img[py-h:py+h+1,px-w:px+w+1]
  mask=np.maximum(signal(cropped,k),0.)
  cnt=int(np.count_nonzero(mask))
  m=cv2.moments(mask)
  item['positive_px']=cnt
  item['status']='unresolved'
  if m['m00']>=116 and cnt>=9:
   u=px-w+m['m10']/m['m00'];v=py-h+m['m01']/m['m00']
   d=math.hypot(u-x,v-y)
   item.update(found_x=round(u,4),found_y=round(v,4),distance=round(d,4),
               status='inspect' if d>.53*min(w,h) or cnt>mask.size*.76 else 'measured')
 observed.append(item)
with (out/'位置复查.csv').open('w',newline='',encoding='utf-8-sig')as fp:
 t=csv.DictWriter(fp,list(observed[0]));t.writeheader();t.writerows(observed)
result=[]
for k,a,b in [('star',34,42),('speck',139,145),('eye',148,158),('eye',151,154),('spool_L',270,282),('spool_R',270,282),('spool_R',275,282),('spacebar',269,282)]:
 test=[r for r in observed if r['anchor']==k and a<=r['F']<=b]
 missing=[r['F']for r in test if r['status']!='measured']
 rec=dict(anchor=k,start=a,end=b,unresolved=missing,count=len(test))
 if not missing and len(test)==b-a+1:
  for token in ('found','prior'):
   xy=[(r[token+'_x'],r[token+'_y'])for r in test]
   vel=[math.dist(a1,b1) for a1,b1 in zip(xy,xy[1:])]
   rec[token+'_length']=round(sum(vel),2)
   rec[token+'_last']=round(vel[-1],2)
  rec.update(max_distance=max(v['distance']for v in test))
 result.append(rec)
 print(k,a,b,rec.get('prior_length'),rec.get('found_length'),missing)
(out/'读数.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf8')
