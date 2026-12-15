"""Revisit the upper arm in camera space. All coordinates here are rig estimates.
F counts from the original recording. P is relative to the release. Measure
the dark/bright seam in the compressed movie separately in tests/lift10.py.
"""
from pathlib import Path
import sys,math,csv,json
import numpy as np
sys.path.insert(0,str(Path(sys.argv[2]).resolve() if len(sys.argv)>2 else Path(__file__).resolve().parents[1]))
sys.path.insert(1,str(Path(__file__).resolve().parents[1]))
import hand6 as H, kings4 as K,regalia6 as R,paper6 as B
from score import carry
def at(f):
 p=H.pose(f);cam=K.carriage(f)
 P=H.project(cam,[H.SHOULDER,p['E'],p['w'],p['bones']['middle'][-1],p['bones']['middle'][0],R.cuff(f),B.geometry(f,K.carriage)[1]['contact']])
 S,E,W,D,M,C,bird=P
 eyes=K.hero(f,764.,264.5)
 E0=K.hero(f,764.,498.)
 plane=H.unit(p['w']-p['E'])
 band=p['w']-plane*getattr(H,'BAND_END',66.)
 b=H.project(cam,band)[0]
 L=lambda x,y:np.linalg.norm(x-y)
 a=E-S;g=W-E
 sk=np.dot(p['N'],H.unit(np.array(cam[:3])-p['w']))
 row={'F':f,'P':f-9,'s':round((f-9)/30,6)}
 for (x,y),name in zip([*P,eyes,E0,b],['shoulder','elbow','wrist','tip','knuckle','pendant','keel','face','star','cuff']):
  row[name+'_x']=x;row[name+'_y']=y
 row.update(upper=L(S,E),lower=L(E,W),arm=L(S,W),hand=L(W,D),fore=L(W,b),reach=L(S,D),ratio=L(S,W)/L(W,D),sleeve=L(E,b),
  joint=(S[1]+(W[1]-S[1])*(E[0]-S[0])/(W[0]-S[0])-E[1]),lift1=-a[1],lift2=-g[1],dx1=a[0],dx2=g[0],up=np.degrees(math.atan2(S[1]-W[1],W[0]-S[0])),
  bend=np.degrees(math.acos(float(np.clip(H.unit(p['E']-H.SHOULDER)@plane,-1,1)))),palm_facing=sk,
  ratio_to_face=L(S,W)/(400.*K.HERO[2]*K.plane(f,0.).s),chest=L(E0,W),lens=cam[2])
 return {k:round(float(x),5) if isinstance(x,(np.floating,float))else x for k,x in row.items()}
def save(dest):
 dest.mkdir(exist_ok=True,parents=True)
 rows=[at(i) for i in range(820,900)]
 with (dest/'reach.csv').open('w',encoding='utf-8-sig',newline='')as o:
  d=csv.DictWriter(o,fieldnames=list(rows[0]));d.writeheader();d.writerows(rows)
 win=[v for v in rows if 828<=v['F']<=879]
 frame=rows[846-820]
 changes=['arm','hand','ratio','upper','lower','fore','lift1','lift2','joint','up','bend','palm_facing','tip_x','tip_y','wrist_x','wrist_y','shoulder_x','shoulder_y','chest']
 stats={'F846':frame,'min':{k:min(z[k]for z in win)for k in changes},'max':{k:max(z[k]for z in win)for k in changes}}
 (dest/'reach.json').write_text(json.dumps(stats,indent=2),'utf-8')
 print(dest.name,*[round(frame[k],2) for k in changes[:11]+changes[12:18]],'limits',*[round(stats['min'][k],2)for k in ('arm','ratio','lift1','lift2','joint')])
if __name__=='__main__':save(Path(sys.argv[1]))
