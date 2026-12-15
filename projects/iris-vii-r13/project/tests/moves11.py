"""IRIS. Native 1920x1080 coordinates in source F; P=F-9.
Use one project per process. Record shutter centre positions including occluded
ones. Velocity is displacement since the prior exposure, not optical flow.
Gate is transition progress, not area coverage or opacity.
"""
from pathlib import Path
import csv,sys,math
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
import film,arc7,r4move,passage,splice,cadence,wings7,feather4,express,house7
from nulls import Link
current=(root/'wind11.py').exists()
if current:import wind11
def prior(f):
    t=cadence.local(97,splice.pose(f,97,False))
    d,h=wings7.travel(t,'air',109,.93)
    x=471+.886*d
    end,law,*_=express.TRACK[97]
    u=(f-97)/(end-97)
    a=express.tide(u-.073,law);b=express.tide(u-.148,'carry')
    return dict(ring=(x,438),eyeprint=(x+256,432),stem=(x-311,524),
        cloud=(951+.21*d,436+.17*h),fringe=(810+.186*d,537),
        chart=(1404,541+.2*h),staff=(986+.33*d,497),
        die=(432-(a-.39)*216,827-.43*(b-.38)*145))
def sheet(f,x,y):
    t=cadence.local(240,splice.pose(f,265,True))
    q=house7.single(t,(224,1.42),(240,1.19),(249,.943),(258,.878),(266,.815),(276,.448))
    r=house7.single(t,(224,13.2),(237,7.86),(246,.86),(256,-1.1),(264,-3.28),(272,-13.21))
    return Link(x,y,r,q).at(-779,219)
out=[]; prev={}
def put(k,anchor,xy,gate):
    x,y=xy
    px,py=prev.get(anchor,(x,y))
    dx,dy=x-px,y-py
    record=dict(shot=k,anchor=anchor,F=f,P=f-9,time=round((f-9)/30,9),x=x,y=y,dx=dx,dy=dy,
        speed=math.hypot(dx,dy),deg=math.degrees(math.atan2(dy,dx)),
        inside=int(0<=x<1920 and 0<=y<1080),gate=gate,exposure=film.shutter_angle(f))
    if anchor in prev:out.append({i:round(v,6)if isinstance(v,float)else v for i,v in record.items()})
    prev[anchor]=xy
def rail(k):return passage.xy(r4move.K[k],f)
for f in range(29,72):
    g=r4move.gate(f,43)
    put(22,'star',rail(22),g)
    x,y=rail(43)
    put(43,'fold',(x,y),g)
    put(43,'quill',arc7.quill(f),g)
    put(43,'paper',arc7.underlay(f),g)
    # Left edge of the 838 px mask, sampled at the centre scanline.
    t=math.radians(37)
    put(43,'slash',(x-173-419/math.cos(t)-math.tan(t)*(540-y),540),g)
for f in range(89,128):
    g=r4move.gate(f,97)
    for k,xy in (wind11.sky(f) if current else prior(f)).items():put(97,k,xy,g)
    put(97,'swift',rail(97),g)
for f in range(127,169):
    g=r4move.gate(f,153)
    put(128,'speck',rail(128),g);put(128,'horizon',(arc7.horizon(f),0),g)
    put(153,'eye',rail(153),g)
for f in range(246,291):
    g=r4move.gate(f,265)
    page=wind11.newstrack(f,r4move.K[240]) if current else rail(240)
    put(240,'page',page,g)
    put(240,'special',sheet(f,*page),g)
    put(265,'platen',arc7.press(f)[:2],g)
for f in range(436,491):
    g=cadence.port(f,443 if f<456 else 464)[1]
    put(443,'ice',feather4.ice_xy(f),g)
    put(443,'crystal',feather4.crystal_xy(f),g)
    put(464,'snow',feather4.snow_xy(f),g)
    if f>=455:put(464,'aperture',wind11.xy(wind11.CUT,f)if current else(806.,481.),g)
dest=Path(sys.argv[2]);dest.parent.mkdir(exist_ok=True,parents=True)
with dest.open('w',encoding='utf-8-sig',newline='')as h:
    d=csv.DictWriter(h,list(out[0]));d.writeheader();d.writerows(out)
print(dest.name,len(out))
