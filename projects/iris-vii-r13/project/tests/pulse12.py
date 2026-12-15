"""IRIS VII. Shutter centre and actual picture are tested separately.
Usage: python tests/pulse12.py . ../review [../pose] [extra_stills_directory]
The ink test compares the two sides of the actual sleeve cap after projection.
"""
import csv,math,sys
from pathlib import Path
import numpy as np,cv2
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
import film,splice,cadence,express,wings7,r4move,lighting_d
import hand6 as H, kings4 as K
if (root/'pane12.py').is_file(): import pane12
else:pane12=None
out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
pose=Path(sys.argv[3]) if len(sys.argv)>3 else out
extra=Path(sys.argv[4]) if len(sys.argv)>4 else out/'实帧'
def image(f):
    for base in [out/'实帧',extra]:
        p=base/f'F{f:04d}.jpg'
        if p.is_file():
            a=cv2.imdecode(np.fromfile(p,dtype=np.uint8),cv2.IMREAD_COLOR)
            if a.shape==(1080,1920,3):return a
    raise ValueError(f)
def rounded(v):return '' if v is None else round(float(v),5)
def pane(f):
    if pane12:return pane12.pane(f)['frame']
    t=cadence.local(63,splice.pose(f,63,False))
    xx,yy=wings7.travel(t,'wing',76,.7,3.7)
    F=express.tide((f-63.4)/34.,'lift')
    sx=579+.19*xx+express.K*232*(F-.565)
    return sx-376.5,50.5,sx+376.5,1019.5
def border(proj,guess):
    # First strong transition into solid cyan. Require a white margin
    # followed by extended print. Interpolate half-coverage between samples.
    u=max(2,round(guess)-90);v=min(len(proj)-12,round(guess)+91)
    valid=[i for i in range(u,v) if proj[i-1]<.5<=proj[i] and np.median(proj[i:i+11])>.75]
    if not valid:return None
    j=min(valid,key=lambda n:abs(n-guess))
    return j-.5+(.5-proj[j-1])/(proj[j]-proj[j-1])
def corner(f):
    left,top,r,d=pane(f)
    b,g,a=cv2.split(image(f).astype(np.int16))
    green=(g-a>31)&(g>64)&(b-a>20)
    col=green[231:446,:].mean(axis=0)
    row=green[:,436:777].mean(axis=1)
    return border(col,left),border(row,top)
def dark(f):
    b,g,r=cv2.split(image(f).astype(np.int16))
    return ((b-r>14)&(r<100)&(g<114)).mean()*100
def dist(a,b):
    return None if any(v is None for v in (a[0],a[1],b[0],b[1]))else math.dist(a[:2],b[:2])
def marker(f):
    return tuple(lighting_d.carrier(f))
def save(name,rows):
    with (out/name).open('w',newline='',encoding='utf-8-sig')as z:
        c=csv.DictWriter(z,fieldnames=list(rows[0]))
        c.writeheader();c.writerows(rows)
curve=[]
for k,lo,hi,get in [('frame',68,85,pane),('carrier',1045,1068,marker)]:
    prior=[None,None]
    for f in range(lo,hi+1):
        a=get(f);old=get(f-1)
        gate=r4move.gate(f,1056) if k=='carrier' else None
        pct=dark(f) if k=='carrier' else None
        at=corner(f) if k=='frame' else [None,None]
        curve.append(dict(F=f,P=f-9,at_s=rounded((f-9)/30),item=k,x=rounded(a[0]),y=rounded(a[1]),
           right=rounded(a[2] if k=='frame'else None),bottom=rounded(a[3]if k=='frame'else None),
           speed=rounded(dist(a,old)),iris_key=rounded(gate),dark_blue_pct=rounded(pct),
           seen_x=rounded(at[0]),seen_y=rounded(at[1]),seen_speed=rounded(dist(at,prior))))
        prior=at
save('pulse.csv',curve)
if not (pose/'reach.csv').is_file():sys.exit()
# Find the leftmost opaque mesh in native coordinates. Restrict to the
# quiet area of the garment, below the chain and above the armpit. Reject
# any illuminated points incl. decorative lines and the foreground guard.
with (pose/'reach.csv').open(encoding='utf-8-sig')as z:readings={int(s['F']):s for s in csv.DictReader(z)}
rows=[]
for f in range(838,863):
    a=image(f);t=readings[f];tx=float(t['shoulder_x']);ty=float(t['shoulder_y'])
    pts,idx=H.mesh(f)
    v=H.project(K.carriage(f),pts[:,:3])
    ids=np.asarray(idx).reshape(-1,3)
    mask=np.zeros((1080,1920),np.uint8)
    # Measurements require only the outer boundary of the proximal sleeve.
    near=v[ids[pts[ids[:,0],3]==3]]
    for tri in np.rint(near).astype(np.int32):
        if tri[:,0].min()<tx+99:cv2.fillConvexPoly(mask,tri,1)
    left=[];right=[];xx=[];yy=[]
    for y in range(round(ty+9),round(ty+92),1):
        l=np.flatnonzero(mask[y])
        if len(l)==0:continue
        x=l[0]
        if x<20 or x>tx+85:continue
        a0=a[y,x-16:x-5,::-1];a1=a[y,x+5:x+16,::-1]
        if max(np.percentile(a0,93),np.percentile(a1,93))>61:continue
        if min(np.median(a0[:,0]),np.median(a1[:,0]))<21:continue
        left.append(a0);right.append(a1);xx.append(x);yy.append(y)
    if len(left)<19:continue
    A=np.mean(left,axis=(0,1));B=np.mean(right,axis=(0,1))
    D=A-B
    rows.append(dict(F=f,P=f-9,rows=len(left),x_from=min(xx),x_to=max(xx),y_from=min(yy),y_to=max(yy),
        outer_red=rounded(A[0]),inner_red=rounded(B[0]),dR=rounded(D[0]),dG=rounded(D[1]),dB=rounded(D[2]),
        euclidean=rounded(np.linalg.norm(D)),luma=rounded(np.dot(D,[.2126,.7152,.0722]))))
if rows:save('join.csv',rows)
print('Projection',len(curve),'sleeve',len(rows),'median delta',np.median([r['euclidean'] for r in rows])if rows else None)
