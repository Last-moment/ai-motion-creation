"""Cyaegha / The Ginkgo House, F6997–7284 @ 60 Hz.
A pass through the dining gallery and an accelerating mechanical sun sail.
All motions, focus distances and lighting are evaluated in the same space.
"""
from harvest_form import *
from frame import matrix,camera,gl,uniforms,load,sm,sat,mix,out,curve,decay,exp
from collections import defaultdict
import random
START,END=6997,7285
# frame, camera, target, bank, focal ratio, iris
RAIL=np.array([
 (0.,-.38,.849,-19.6, -1.73,1.231,-15.01, .0,.791,.007),
 (9.,-.369,.836,-18.076, -1.673,1.411,-14.118, .161,.773,.018),
 (18.,-.344,.81,-16.933, -1.483,1.643,-13.566, .356,.81,.036),
 (31.,-.017,1.101,-14.637, -1.167,1.648,-13.18, .537,.692,.034),
 (37.,.389,1.052,-13.622, -.171,1.487,-11.923, .609,.501,.027),
 (45.,.604,.726,-11.811, .981,1.498,-8.663, .323,.57,.023),
 (54.,.697,.555,-10.281, 1.369,1.46,-8.166, -.152,.644,.032),
 (64.,.179,.599,-8.876, 1.069,1.369,-7.314, -.357,.603,.026),
 (72.,-.309,.954,-7.421, -.296,1.524,-4.804, -.583,.519,.031),
 (81.,.033,1.492,-5.432, -.751,1.709,-2.337, -.821,.59,.029),
 (90.,.751,1.738,-4.016, -.628,1.907,-2.331, -.967,.663,.027),
 (98.,1.118,1.344,-2.414, -.473,1.817,-.948, -.824,.523,.031),
 (108.,.543,1.138,-.276, -.507,2.617,4.955, -.638,.497,.057),
 (119.,-.264,1.581,1.937, .24,3.11,8.15, -.364,.578,.071),
 (126.,-.573,2.186,4.201, .178,3.58,9.121, -.027,.707,.048),
 (136.,-.572,3.01,6.896, .228,3.497,8.884, .477,.821,.038),
 (144.,-.189,3.476,7.877, .182,3.484,8.793, .721,.962,.024),
 (151.,.758,3.678,6.866, .165,3.827,8.893, .517,.769,.047),
 (162.,2.546,4.083,4.684, .029,4.716,9.174, .179,.722,.059),
 (176.,3.277,6.479,1.647, -.097,5.361,9.156, -.109,.767,.073),
 (189.,1.647,6.896,.762, -.29,5.678,9.067, -.036,.857,.071),
 (198.,-1.414,7.114,1.24, .167,6.178,8.978, .154,.834,.071),
 (208.,-3.287,7.604,2.634, .883,6.323,8.881, .406,.829,.057),
 (216.,-3.881,8.42,4.373, .274,6.941,8.85, .584,.691,.053),
 (225.,-3.689,9.319,6.543, -.851,7.821,8.928, .471,.559,.036),
 (234.,-2.944,10.398,8.143, -1.784,9.771,10.417, .161,.461,.034),
 (243.,-.081,10.833,10.65, 1.927,11.591,15.576, -.109,.527,.069),
 (252.,3.672,10.813,12.294, 4.318,11.016,17.201, -.229,.578,.073),
 (265.,8.197,10.447,14.83, 8.653,10.897,20.419, -.096,.601,.077),
 (275.,11.949,10.831,16.143, 12.324,11.696,22.288, .04,.624,.091),
 (288.,15.881,11.306,17.388, 17.117,12.503,23.497, .014,.644,.108)
])
def rail(u):
 k=min(len(RAIL)-1,max(1,int(np.searchsorted(RAIL[:,0],u))))
 i,j=max(0,k-2),min(len(RAIL)-1,k+1)
 h=RAIL[k,0]-RAIL[k-1,0]
 a=(u-RAIL[k-1,0])/h
 p=RAIL[:,1:]
 v=(p[k]-p[i])/(RAIL[k,0]-RAIL[i,0])
 w=(p[j]-p[k-1])/(RAIL[j,0]-RAIL[k-1,0])
 return p[k-1]+(p[k]-p[k-1])*a*a*(3.-2.*a)+h*a*(1.-a)*((1.-a)*v-a*w)
def pose(u):
 v=rail(u)
 E=v[:3];T=v[3:6];bank,f,stop=v[6:]
 focus=np.linalg.norm(T-E)
 if u>232.:
  focus+=sm(232.,262.,u)*3.64
  stop*=1.-.627*sm(232.,251.,u)
 return E,T,bank,f,focus,stop
def strike(t):
 u=t-START
 return max(exp(-((u+.47)%18.)/4.47),.371*exp(-((u+8.58)%18.)/2.117))
def shutter(j):
 u=j-START
 return .312 if u<119 else .367 if u<231 else .36
def effect(j,p):
 u=j-START
 pulse=strike(j)
 d=lambda k,w:exp(-abs(u-k)/w)
 punch=d(18,4.)+.766*d(90.,4.)+d(144.,6.)+.86*d(198.,4.7)+.82*d(234.,5.4)+.684*d(126.,3.6)+.799*d(162.,3.96)+.543*d(270.,3.7)
 start=sm(0.,12.,u);end=sm(261.,287.,u)
 blur=.009*pulse+.012*punch+.038*d(103.,6.)+.039*d(40.,5.1)+.059*d(236.,6.4)+.003*end
 p.update(chem=(.161-.052*end,.126+.031*pulse+.062*punch,.885+.917*punch+.049*pulse,.042),
   color=(1.064,1.053,1.016+.015*pulse,0.),
   smear=(-.058,.042,blur*start,0.),
   burn=(.972,.789,.611,(.011*pulse+.031*punch)*start))
def ray(A,B,r=1.):
 a=arr(A);b=arr(B)
 w=unit(b-a);v=unit(np.cross(w,X+Z*.288));t=unit(np.cross(v,w))
 return trs(a,(r,np.linalg.norm(b-a),r),np.stack((v,w,t)).T)
def tag(m,life=0.,rank=0.,wave=0.):
 m[3,:3]=(life,rank,wave)
 return m
def court():
 fixed=defaultdict(list)
 add=lambda name,M:fixed[name].append(M)
 rnd=random.Random(1946)
 add('orchard',tag(trs((1.347,-4.917,9.817),1.114,.0),.921))
 add('orchard',tag(trs((35.87,-4.917,23.96),1.114,.0),.921))
 # Terraced dining gallery. Top ridgelines carry three candelabra at the turns.
 for i,z in enumerate([-16.,-10.3,-4.6,-.45]):
  for sn in (-1.,1.):
   add('column',trs((4.277*sn,-2.666,z),1.,ry(sn*.65)))
   if i!=3:add('cornice',trs((4.36*sn,-2.611,z+2.85),(.921,1.,1.),ry(pi*.5)))
  add('vault',trs((0.,1.186,z),1.,0.))
 for sn in (-1.,1.):
  for w in (-1.66,-7.32,-13.053):
   add('gallery',trs((5.638*sn,-5.578,w),(.921,1.,1.),ry(-sn*pi*.5)))
  for z in (-13.,0.,13.):
   add('spire',trs((8.674*sn,-4.783,z),1.37 if z==0. else 1.09,ry(.57)))
 # Pavilions, hanging walkways and onion roofs at different heights.
 for n,(x,y,z,r,count,a) in enumerate([
   (-18.3,-1.2,14.,1.7,2,.681),(18.8,-3.91,16.5,1.54,2,-.65),
   (-7.23,-3.13,24.83,1.43,3,.143),(13.9,-4.83,29.6,1.38,2,-.33),
   (27.6,.11,27.37,1.48,3,-.88),(-28.3,.47,31.,1.35,2,.51),
   (.0,-5.617,10.88,1.04,2,.0),(9.881,-2.066,21.91,.972,2,-.491)
 ]):
  M=ry(a)
  P=lambda dx,dy,dz:arr((x,y,z))+M@(arr((dx,dy,dz))*r)
  for j in range(count):
   q=(j-.5*(count-1))*6.231
   add('gallery',trs(P(q,0.,0.),r,M))
   add('cornice',trs(P(q,.672,-2.191),r,M))
  for side in (-1.,1.):
   p=count*3.117+.52
   add('observatory' if (n%3==1 and side<.0) or (n%3==0 and side>.0) else 'spire',trs(P(side*p,.0,.59),r*(.884+.336*rnd.random()),M@ry(.671)))
 for n in range(100):
  theta=TAU*.571*rnd.random()-.74
  r=rnd.uniform(25.,82.)
  p=(r*sin(theta),rnd.uniform(-16.,4.173),r*cos(theta)+10.)
  s=rnd.uniform(.511,1.969)
  typ='palace' if n%3==1 else 'observatory' if n%9==0 else 'vista'
  sc=s*rnd.uniform(.762,1.571)
  add(typ,trs(p,(s,sc,s),ry(theta+.761)))
  if typ=='palace':
   add('vista',trs(arr(p)+arr((2.917*sc,.0,1.847*s)),(.86*s,.762*sc,.86*s),ry(theta-.192)))
 # Align the western spire's garnet with the lens of the setting sun.
 # On the last strong accent (F7267) it refracts light through the rooftop.
 western=fixed['spire'][9]
 gem=western[:3,:3]@(Y*8.694)+western[:3,3]
 eye=pose(270.)[0]
 western[:3,3]+=eye+RAY*((gem[2]-eye[2])/RAY[2])-gem
 # Sun flecks carry the viewer between the active light garden and its distant repeats.
 for n,p in enumerate([(-12,4.7,16.9),(13.5,2.,19.4),(29.5,8.3,23.8),(8.5,4.67,37.1),(-7.,4.61,39.7),(-25.,5.2,27.6)]):
  M=ry(.38*sin(n*3.776))@rz(-.17+.327*cos(n*3.712))
  add('marker',tag(trs(p,.89+.458*sin(3.276*n),M),.373,n,.5))
 for n,q in enumerate([[-5.7,6.571,11.08],[.2,5.9,19.12],[8.49,7.14,18.41],[18.732,6.771,26.437],[23.8,8.94,18.731]]):
  if n<4:
   x,y,z=q; xx,yy,zz=[(.2,5.9,19.12),(8.49,7.14,18.41),(18.732,6.771,26.437),(23.8,8.94,18.731)][n]
   a,b=arr(q),arr((xx,yy,zz))
   d=unit(b-a);v=unit(np.cross(Y,d));h=np.cross(d,v)
   add('wire',tag(trs(a,np.linalg.norm(b-a),np.stack([v,h,d]).T),.48,n*.393))
 return fixed
