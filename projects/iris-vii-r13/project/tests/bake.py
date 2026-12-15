"""Read visible scene controls from control_read.py and bake an independent
optical carriage. Pin is measured BEFORE an aperture masks the picture. It
does not mean that every pixel moves along this path. Use one row per frame.
Usage: python tests/bake.py checks/controls.csv
"""
import sys,csv,math
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root))
import film,cadence,splice
S=list(csv.DictReader(Path(sys.argv[1]).open(encoding='utf-8-sig')))
assert len(S)==1170
U=np.array([(float(s['pin_x']),float(s['pin_y']))for s in S])
M=np.array([(float(s['x']),float(s['y']))for s in S])
def smooth(x,r):
 w=np.exp(-.5*(np.arange(-r,r+1)*2.32/r)**2)
 return np.convolve(np.pad(x,(r,r),mode='edge'),w/w.sum(),mode='valid')
d=np.zeros(len(S))
for n,end in zip(film.DATES,film.DATES[1:]+(1170,)):
    for path in (U,M):
        vec=np.gradient(path[n:end],axis=0);v=np.hypot(*vec.T)
        d[n:end]=np.maximum(d[n:end],smooth(v,2))
for i in range(1170):
 hop=splice.SCHEDULE.get(i)
 if not hop:continue
 a,early,late,mode,*_=hop
 if mode>=30:
    import r4move
    gradient=(r4move.gate(i+.13,a)-r4move.gate(i-.13,a))/.26
    mode=31
 elif a in cadence.PORTS:
    gradient=(cadence.port(i+.13,a)[1]-cadence.port(i-.13,a)[1])/.26
    mode=cadence.PORTS[a][0]
 else:
    import emulsion
    m={22:.412,63:.517,153:.429,193:.47,687:.549,835:.493}[a]
    gradient=(emulsion.through(i+.1,a,early,late,m)-emulsion.through(i-.1,a,early,late,m))/.2
 d[i]=max(d[i],abs(gradient)*{6:1929.,7:1110.,8:865.,11:716.,0:685.,14:623.,27:1004.,28:1241.}.get(mode,575.))
# Rotation affects displacement at the rim even when the hub is still.
import heliotrope4 as h,kings4,r4move
for n in range(169,221):
 radius=r4move.iris(n,0,0,313)[2]
 speed=abs(h.roll(n+.5)-h.roll(n-.5))*math.pi/180.*radius
 d[n]=max(d[n],speed*.96)
for n in range(819,908):
 subjects=(kings4.eye,kings4.point,lambda t:kings4.pupil(t,0))
 for vec in subjects:
    x,y=vec(n)
    if -333<x<2220 and -211<y<1314:
        d[n]=max(d[n],math.dist(vec(n-.5),vec(n+.5)))
# One continuous carriage spans cuts and only partly follows the in-plane pin.
d=np.maximum(d*.89,smooth(d,2))
X,Y=map(lambda v:smooth(v,6),U.T)
Z=np.column_stack((X,Y,np.gradient(X),np.gradient(Y),d))
with (root/'meter.csv').open('w',encoding='utf8',newline='')as fp:
 w=csv.writer(fp,lineterminator='\n')
 w.writerow(['carriage_x','carriage_y','vx','vy','exposure_motion'])
 w.writerows(np.round(Z,5))
print('meter.csv',len(Z),'peak gate equivalent speed',d.argmax(),round(max(d),3))
