"""The turning rose. Metalwork in local coordinates. X runs along the barrel.
Each boss is fixed to the drum at its own mechanical phase. No hidden piano roll.
"""
from frame import Mesh,arr,cosn,sinn,unit,rz,ry,rx,trs,stack,bez,pi,cos,sin,TAU,sm
import numpy as np
from math import atan2,exp
from functools import lru_cache
# material slots
INK,AU,GOLD,LAKE,CRIMSON,TEAL,MOTHER,EGG,DRUM,REED,TIP,RUBY,EMERALD,SILK,INSET,WRAP,SILVER,VELVET,MEMORY,FOIL,DAWN,SPARK=range(22)
PITCH=.147
LANES=27
NOTE_A=([0,27,54,63,72,99,126,135,144,171,198,207,216,243,261,270,279],
    [5,10,0,5,1,4,7,9,10,14,19,21,23,24,16,19,10])
NOTE_B=(list(range(288,504,9)),[24,23,21,20,19,19-1,17,16,16-1,14,13,12,11,10,9,8,7,6,5,4,8,12,16,20])
NOTE_C=([504,522,540,558],[22,18,13,4])
# ordered by release angle; harmonies supplement the melody
def score():
 pins=[]
 for beats,lanes in [NOTE_A,NOTE_B,NOTE_C]:
  for t,i in zip(beats,lanes):
   pins.append((t,i,1.))
   if t in (0,54,99,144,198,216,243,288,342,378,432,468,486,504,540):
    pins.append((t,(i+12)%27,.78))
    pins.append((t,(i+19)%27,.58))
   if t in (27,72,126,171,261,279,315,396,450,477,495,522,558):
    pins.append((t,(i+9)%27,.73))
 # A quieter counterline on the offbeat. It also casts tiny moving latch shadows.
 used={k:[t for t,j,v in pins if j==k] for k in range(27)}
 for j in range(64):
  t=j*9.
  for shift in (0,1):
   i=(7*j+shift*11+int(sin(j)*4.3))%27
   if any(min(abs(b-t),576.-abs(b-t))<36. for b in used[i]):continue
   used[i].append(t);pins.append((t,i,.087 if j%2 else .201))
 return sorted(pins)
REL=score()
def xpos(i):return (i-13.)*PITCH
def phase(t):
 # Smoothly accelerating while retaining one complete turn in the shot
 a=t/576.
 return TAU*(.71*a+.29*a*a)
def instances():
 return [(xpos(i),.264-phase(t),t,i,gain) for t,i,gain in REL]
Y_TO_Z=rx(pi*.5)
Y_TO_X=rz(-pi*.5)
X=arr([1.,0.,0.])
Z=arr([0.,0.,1.])
O=arr([0.,0.,0.])
HINGE=arr([0.,2.667,1.811])
RADIUS=1.116
SIZE=4.12
def rod(m,pos,length,r,mat,d=Y_TO_Z,k=36):
 # revolved with two polished bevels
 b=min(.14*r,length*.29)
 p=length/2
 m.lathe(pos,[(-p,.0001),(-p,r-b),(-p+b,r),(.999*p-b,r),(p,r-b),(p,.0001)],mat,k,R=d)
def gear(m,p,rad,teeth,h,mat=AU,hub=.65,face=1):
 # Properly pierced wheels, with a rolled edge at each end of the gear teeth
 x=np.array([.0,.097,.218,.294,.666,.733,.87,1.])
 a=np.unique((np.arange(teeth)[:,None]+x)*TAU/teeth)
 f=np.minimum((a*teeth/TAU)%1.,1.-((a*teeth/TAU)%1.))
 r=rad*(1.+(np.clip((f-.078)/.196,0.,1.)-.5)*min(.132,4.9/teeth))
 q=rad*hub;hh=h*.5
 bev=min(.012,h*.21)
 u=stack(cosn(a),sinn(a),0.)
 def loop(r,z):
  return u*arr(r).reshape(-1,1)+Z*z
 bands=[loop(q,-hh),loop(r-bev,-hh),loop(r,-hh+bev),loop(r,hh-bev),loop(r-bev,hh),loop(q,hh),loop(q-bev,hh-bev),loop(q-bev,-hh+bev),loop(q,-hh)]
 for i in range(len(bands)-1):
  m.surface(np.stack([bands[i],bands[i+1]])+p,GOLD if i in [1,3,5] else mat,ao=.78 if i==7 else .98,facet=True)
 for sn in (-1.,1.):
  m.wheel(Z*sn*(hh+.002)+p,rad*(.685 if hub<=.66 else hub+.027),bev*.73,GOLD,n=teeth*3,k=4)
 for n in range(7):
  angle=n*TAU/7
  turn=rz(angle)
  delta=arr([q*.53,0.,0.])
  m.box(turn@delta+p,[q*.93,rad*.081,h*.69],mat,r=turn@rz(.092))
  if rad>.33:
   m.path((turn@arr([[q*.09,-.02,hh*.77],[q*.5,.0,hh*.77],[q*.92,.03,hh*.77]]).T).T+p,.009,GOLD,k=4)
   m.pearl(p+turn@arr([rad*.813,0.,-.508*h]),(.023,.023,.009),INK,7)
 rod(m,p,h*1.08,rad*.221,mat,k=26)
 rod(m,p,h*1.26,rad*.143,INK,k=24)
 rod(m,p,h*1.48,rad*.077,GOLD,k=18)
def bolt(m,p,r,m0=SILVER):
 q=arr(p)
 rod(m,q,r*.426,r,m0,k=20)
 m.box(q-Z*r*.231,[r*1.45,r*.163,r*.017],INK,r=rz(.57+11.*p[0]))
def petal(m,mat=INSET):
 # Rolled porcelain, its gold lip and ribs. Local +X runs toward the petal edge.
 u=np.linspace(-1.,1.,19)[None,:]
 v=np.linspace(.001,1.,21)[:,None]
 def surface(v,u):
  x=.061+v*(.953-.324*abs(u)**2.51+.042*cosn(3.8*u))
  y=u*(.055+.417*(np.sin(v*2.117)**.88)+.113*v)
  z=-.025-.163*v-.044*sin(.0)-.115*u*u*v-.043*sinn(v*5.8)+.037*cosn(u*4.7)*v+.083*v**6
  return stack(x,y,z)
 a=surface(v,u)
 m.surface(a,mat,.637+.346*v,u*.5+.5,v)
 m.surface(a+Z*.019,LAKE,.71+.28*v,u*.5+.5,v)
 for e in (a[:,0],a[:,-1],a[-1]):
  edge=e.copy()
  m.path(edge,.0147,GOLD,6)
 for h in (-.9,-.7,.7,.9):
  vals=np.linspace(.063,.972,18)
  m.path(surface(vals,h)+Z*(-.003),.0058 if abs(h)>.75 else .0037,GOLD,4)
 m.path(surface(np.linspace(.17,.701,11),.0)-Z*.008,.006,GOLD,5)
 for h in (-1.,1.):
  j=np.linspace(.121,.936,25)
  m.path(surface(j,h*.59*sinn((j-.121)*4.012))-Z*.007,.006,AU,5)
  m.pearl(surface(.671,.396*h)-Z*.012,.022,MOTHER,8)
 m.gem(surface(.714,.0)-Z*.019,(.112,.057,.043),RUBY,8,R=Y_TO_X)
def emblem(m):
 # Side-mounted cloisonné flower sitting proud of the wind-up key
 gear(m,O,1.331,65,.159,AU,.706)
 rod(m,O-Z*.046,.092,1.149,LAKE,k=112)
 rod(m,O-Z*.105,.038,1.11,WRAP,k=94)
 m.wheel(-Z*.114,1.064,.022,GOLD,n=83)
 item=Mesh();petal(item,FOIL);piece=item.done()
 for i in range(5):
  a=.29+TAU*i/5.
  m.merge(piece,trs(-Z*.126,.782,rz(a)))
  p=rz(a+.628)@arr([.943,0.,-.136])
  m.gem(p,(.047,.119,.057),EMERALD,9,R=rz(a+.628+pi*.5))
  for h in (-1.,1.):
   vec=rz(a)@arr([.944*cos(.197),h*.944*sin(.197),-.131])
   bolt(m,vec,.032,GOLD)
 # Pistils, emerald pivot and gold inlay
 rod(m,-Z*.212,.212,.178,AU,k=42)
 for i in range(18):
  a=TAU*i/18
  m.pearl((.194*cos(a),.194*sin(a),-.314),(.017,.017,.024),MOTHER,7)
 m.gem((0.,0.,-.321),(.162,.128,.157),EMERALD,12,R=Y_TO_Z)
def cylinder(m):
 m.lathe(O,[(-2.163,.008),(-2.163,1.036),(-2.076,1.129),(2.076,1.129),(2.163,1.036),(2.163,.008)],DRUM,140,R=Y_TO_X)
 for sn in (-1,1):
  p=X*sn*2.116
  rod(m,p,.188,1.148,LAKE,Y_TO_X,120)
  m.wheel(p-X*sn*.077,1.157,.019,GOLD,n=128,R=ry(pi*.5))
  m.wheel(p,1.149,.012,GOLD,n=128,R=ry(pi*.5))
  rod(m,p+X*sn*.154,.118,1.205,AU,Y_TO_X,112)
  m.wheel(p+X*sn*.198,1.196,.018,GOLD,n=118,R=ry(pi*.5))
  for i in range(38):
   a=TAU*i/38
   m.gem(p+arr([.188*sn,1.205*sin(a),1.205*cos(a)]),(.031,.061,.049),RUBY if i%2 else GOLD,6,R=rx(-a))
 for k in range(0,28):
  p=(k-13.5)*PITCH
  m.wheel(X*p,1.131,.0058 if k%7 else .011,GOLD if k%7 else INK,n=112,k=4,R=ry(pi*.5))
def peg(m):
 m.lathe(O,[(.0,.038),(.008,.048),(.021,.038),(.029,.025),(.109,.021),(.116,.017),(.118,.001)],AU,10,R=rx(-pi*.5))
 m.wheel((0,0,-.012),.032,.008,GOLD,n=13,k=4)
 m.pearl((0.,0.,-.114),(.018,.018,.008),TIP,8)
def finger(m):
 # Rest position: from z=-3.061 to -1.18. Rotated at its root.
 profile=arr([(.0,.42),(.029,.543),(.11,.544),(.176,.523),(.34,.466),(.541,.399),(.75,.365),(.91,.369),(.961,.429),(.997,.439),(1.,.31)])
 kk=profile[:,0]
 for i in range(4):
  w=profile[:,1]*PITCH
  z=kk*1.88
  th=.032-.016*kk
  a=stack(w,th,z)
  b=stack(-w,th,z)
  v=np.stack((a,b,b-stack(0.,2*th,0.),a-stack(0.,2*th,0.),a),axis=0)
  m.surface(v[i:i+2],REED if i%2==0 else AU,ao=.81+.182*kk,u=kk,v=np.array([[.0],[1.]]))
 for s in (-1.,1.):
  m.path(stack(s*.96*w,th,z),.0047,GOLD,k=4)
 m.box((0.,0.,1.871),(.109,.038,.018),AU)
 # inset teardrop
 m.gem((.0,.027,1.598),(.024,.015,.091),TIP,8)
 m.box((0.,.035,.21),(.128,.049,.43),GOLD)
 m.lathe((0.,.056,.228),[(0.,.04),(.015,.048),(.03,.029),(.032,.001)],INK,12)
 m.box((.0,.089,.228),(.067,.004,.011),SILVER)
def curl(m,p,s,ang,mir=1,mat=GOLD,r=.022):
 rot=rz(ang)
 a=np.linspace(0.,7.81,28)
 k=np.exp(-a*.254)
 q=stack(k*cosn(a),k*sinn(a)*mir,-.027*a)
 m.path(q@rot.T*s+arr(p),r*arr(np.linspace(1.07,.5,len(a))),mat,k=6)
 m.pearl((q@rot.T*s+arr(p))[-1],r*1.39,RUBY,8)
def housing(m):
 m.box((0.,-1.716,-.36),(8.622,.341,6.186),INK)
 m.box((0.,-1.55,-.39),(8.47,.139,6.029),VELVET)
 for sn in (-1.,1.):
  m.box((4.17*sn,-1.41,-.36),(.253,.581,6.07),LAKE)
  m.box((4.17*sn,-1.129,-.36),(.265,.032,6.044),GOLD)
  m.box((0.,-1.438,-.36+sn*2.974),(8.579,.552,.127),CRIMSON)
  m.box((0.,-1.146,-.36+sn*2.974),(8.568,.031,.133),AU)
  m.box((0.,-1.437,-.36+sn*3.047),(8.579,.212,.024),LAKE)
  # Bearing pedestals, brass and enamel
  p=arr((sn*2.14,0.,0.))
  m.box(p+arr([0.,-1.357,.0]),(.367,.198,3.36),SILVER)
  for i in (-1.,1.):
   m.lathe(p+arr((.0,-1.501,1.302*i)),[(0.,.056),(.019,.114),(.085,.144),(.242,.148),(.292,.172),(.356,.048),(.399,.001)],AU,24)
   m.gem(p+arr([0.,-1.137,i*1.302]),(.131,.181,.131),RUBY,10)
  p=arr((sn*2.454,-1.225,-3.06))
  m.lathe(p,[(0.,.19),(.059,.241),(.117,.182),(.18,.078),(.911,.079),(.949,.145),(.969,.191),(1.031,.169),(1.076,.126),(1.218,.098),(1.421,.051),(1.477,.0001)],AU,18)
  m.gem(p+arr([0.,1.362,0.]),(.146,.201,.146),EMERALD,8)
  m.box((sn*2.455,-1.305,-3.061),(.453,.397,.513),LAKE)
 m.box((0.,-.067,-2.913),(4.921,.118,.423),INK)
 m.box((0.,-.094,-3.129),(4.805,.054,.047),GOLD)
 m.box((0.,-.122,-2.73),(4.856,.068,.117),AU)
 for i in range(-7,8):
  x=i*.295
  m.path(arr([(x,-.26,-2.773),(x,-1.043,-2.773)]),.031,GOLD,8)
  m.gem((x,-.582,-2.793),(.078,.193,.084),RUBY if i%2 else TEAL,6)
 m.box((0.,-.696,-2.787),(4.902,1.143,.267),LAKE)
 # end-signature and fillets
 for y in [-.177,-.227,-1.081,-1.156]:
  m.path(arr([[-2.455,y,-2.946],[2.455,y,-2.946]]),.018,GOLD,9)
 for k in range(-4,5):
  x=k*.48
  for sn in (-1.,1.):
   curl(m,[x+sn*.226,-.653,-2.959],.21,.418 if sn==1 else pi+.418,1,AU,.012)
  m.gem((x,-.54,-3.002),(.105,.211,.039),RUBY if k%2 else EMERALD,8)
def lid(m):
 # A framed velvet interior with decorative columns, acanthus and hammered brass.
 p=HINGE
 m.box((0.,1.653,2.408),(8.557,6.149,.252),INK)
 m.box((0.,1.64,2.274),(8.18,5.858,.042),VELVET)
 for sn in (-1.,1.):
  m.box((4.121*sn,1.624,2.246),(.172,6.09,.204),AU)
  m.box((3.873*sn,1.64,2.179),(.201,5.97,.071),LAKE)
  for x in (3.741,3.806,3.944,4.014,4.19):
   m.path(arr([[x*sn,-1.376,2.123],[x*sn,4.62,2.123]]),.037 if x==4.19 else .016,GOLD)
  for j in range(8):
   y=.682*j-.674
   m.gem((3.872*sn,y,2.117),(.062,.181,.038),RUBY,8)
  for t in (-1.,1.):
   x=sn*(3.082+.32*t)
   m.lathe((x,-1.145,1.936),[(0.,.187),(.079,.183),(.136,.101),(1.614,.056),(1.702,.131),(1.763,.087),(1.81,.131),(1.856,.079),(4.538,.054),(4.595,.11),(4.648,.203),(4.72,.09),(5.36,.067),(5.527,.001)],AU,18)
   m.gem([x,3.696,1.936],[.147,.29,.147],EMERALD)
   m.pearl([x,.989,1.936],.143,RUBY)
  def b(x,y,z=2.169):return arr((sn*x,y,z))
  for shift in (.0,.062,.227):
   m.path(bez(b(.02,4.224-shift*.53),b(1.673,4.377-shift),b(1.867+shift,3.936),b(2.893+shift,.887),n=35),.026 if shift<.06 else .012,AU)
   m.path(bez(b(3.78-.51*shift,4.296-shift),b(1.856,4.24-shift),b(2.8674,1.643+shift),b(.26,.383+shift),n=35),.023 if shift>.213 else .016,GOLD)
  for x,y,s,a in [(2.401,3.57,.416,2.87),(1.998,2.986,.417,.927),(2.337,2.339,.239,.197),(1.919,1.923,.319,2.91),(1.523,4.121,.288,.323),(.984,4.303,.247,1.)]:
   curl(m,b(x,y,2.069),s,a if sn==1 else pi-a,sn,AU,.027)
  for x,y,h in [(2.336,3.574,.163),(2.141,2.311,.316),(1.605,1.555,.174),(1.232,4.033,.119),(2.84,2.893,.241)]:
   m.gem(b(x,y,1.97),[h*.53,h,h*.38],RUBY,8,R=rz(-.413*sn))
 for h in [4.531,4.587,4.67,-1.236]:
  m.path(arr([[-4.237,h,2.082],[4.237,h,2.082]]),.029,AU,9)
 # A five-point clasp and studded bezel, offset from the mirror hinges
 rod(m,p+Z*.226,.372,1.273,LAKE,k=116)
 m.wheel(p+Z*.055,1.248,.052,AU,n=114,k=10)
 m.wheel(p+Z*.027,1.159,.022,GOLD,n=114,k=7)
 for i in range(31):
  b=TAU*i/31
  a=rz(b)@arr([1.192,0.,.032])+p
  m.pearl(a,.037,GOLD if i%3 else MOTHER,8)
 for i in range(5):
  a=i*TAU/5.+.314
  q=rz(a)
  m.gem(p+q@arr((1.346,0.,.076)),(.121,.167,.143),RUBY,8,R=rz(a+pi*.5))
  for sn in (-1.,1.):
   b=np.linspace(.0,1.,18)
   lines=stack(1.164+.226*sinn(pi*b),.109*sn+.467*sn*b,.052+.018*sinn(pi*b))
   m.path(lines@q.T+p,.018,GOLD)
def facade(m):
 # A full five-petal articulated lid. Adjacent rims meet at the inner edge.
 a=np.linspace(-pi/5,pi/5,27)[None,:]
 v=np.linspace(.001,1.,27)[:,None]
 def arc(x,z,da):
  r=(1.221-.034*(da/.631)**4)*x
  return stack(r*cosn(da),r*sinn(da),z-.017-.054*cosn(3.*da)*x-.082*x*(1.-x))
 grid=arc(v,-.044,a)
 m.surface(grid,WRAP,.71+.262*v,a*.795+.5,v)
 m.surface(grid+Z*.041,LAKE,.749+.177*v,a*.795+.5,v)
 for w in (grid[:,0],grid[:,-1],grid[-1]):
  m.path(w,.012,AU,6)
 pet=Mesh();petal(pet,INSET)
 m.merge(pet,trs(arr((.049,.0,-.095)),(.977,.82,.729)))
 for s in (-1.,1.):
  m.gem((.94,.527*s,-.141),(.053,.163,.047),EMERALD,8,R=rz(s*1.48))
  m.pearl((.861,.493*s,-.202),.037,MOTHER,8)
 m.gem((.207,0.,-.244),(.092,.211,.134),RUBY,7,R=Y_TO_X)
 m.lathe((1.183,0.,-.045),[(-.128,.042),(-.11,.064),(-.063,.051),(.066,.051),(.112,.069),(.136,.043)],GOLD,16)
def portrait(m):
 # Actual projection is evaluated in the fragment shader for full alpha and halftone precision.
 rod(m,HINGE+Z*.022,.047,1.154,MEMORY,k=128)
def key(m):
 rod(m,arr([0.,0.,0.]),.192,1.124,WRAP,k=93)
 for i in range(7):
  b=TAU*i/7.;q=rz(b)
  s=rz(b+pi/7.)
  m.gem(s@arr([.609,.0,-.114]),(.117,.191,.078),EMERALD if i%2 else RUBY,9,R=s@Y_TO_X)
  for h in (-1.,1.):
   k=np.linspace(0.,1.,21)
   arc=stack(.212+.641*k,.117*h*sinn(pi*k)**.91,.0)
   m.path(arc@s.T-Z*.123,.0095,GOLD,6)
   m.pearl(s@arr([.411,h*.058,-.139]),.021,MOTHER,8)
  m.gem(q@arr([.933,.0,-.263]),(.052,.092,.043),EMERALD if i%2 else RUBY,8,R=q@Y_TO_X)
 gear(m,arr([0.,.0,-.196]),1.171,54,.131,AU,.732)
 rod(m,arr([0.,0.,-.311]),.067,.264,AU,k=33)
 m.wheel([.0,.0,-.341],.223,.012,GOLD,n=28)
 for j in range(10):
  m.pearl(rz(j*TAU/10.)@arr([.202,0.,-.351]),.024,GOLD,8)
 m.gem([.0,.0,-.36],(.174,.112,.174),EMERALD,12,R=Y_TO_Z)
def pinion(big):
 m=Mesh()
 gear(m,O,.684 if big else .381,31 if big else 17,.108,AU if big else SILVER,.732)
 return m
def bell(m):
 m.lathe(O,[(.0,.0001),(.0,.055),(.02,.075),(.083,.066),(.894,.056),(.919,.07),(.932,.07),(.944,.023),(1.,.039),(1.052,.018)],GOLD,17)
 m.gem([0.,1.082,0.],(.048,.081,.048),EMERALD,7)
def dust(m):
 m.face([[-.5,.0,.0],[.0,.93,.0],[.5,.0,.0],[0.,-.94,.0]],SPARK)
def rose(m):
 a=np.linspace(-1,1,8)[None,:]
 y=np.linspace(.0,1.,9)[:,None]
 r=.25+.38*sinn(y*2.241)
 f=stack(r*a,y+.32*a*a*(.37-y),.191*a*a+.276*y*y+.096*y*a)
 m.surface(f,DAWN,1.,a*.5+.5,y)

def flute(m):
 # Pendants in the velvet canopy surrounding the instrument
 m.lathe(O,[(0.,.002),(.023,.056),(.062,.077),(.128,.044),(.178,.011),(1.032,.014),(1.083,.046),(1.127,.028),(1.161,.052),(1.213,.012),(2.93,.019),(3.008,.034),(3.03,.132),(3.083,.127),(3.116,.083),(3.22,.118),(6.52,.114),(6.54,.101),(6.57,.0)],3,9)
 for y,s in [(.054,.069),(.134,.033),(1.158,.041),(3.049,.129),(3.193,.119),(3.242,.114)]:
  m.wheel([0.,y,.0],s,.013,GOLD if y>2. else AU,n=10,k=4,R=rx(pi*.5))
 m.gem([0.,.247,0.],(.073,.171,.073),EMERALD,6)
 m.pearl([0.,1.247,0.],.061,MOTHER,7)
def arcade(m):
 # Curled balcony and tapestries at the outer circumference.
 m.lathe((0.,2.,0.),[(-5.3,11.8),(-4.63,10.38),(-4.34,10.22),(-3.92,10.26),(-2.43,10.536),(2.79,10.41),(4.68,10.387),(5.17,10.044),(5.612,8.93)],LAKE,118,flute=.043)
 m.lathe((0.,-3.51,0.),[(.0,.01),(.074,10.23),(.127,10.29)],INK,91)
 for h,s in [(-3.07,8.21),(-2.83,8.01),(-2.76,8.06),(-2.68,8.1),(-2.322,8.2),(-1.344,8.238),(5.69,8.645),(5.939,8.53),(6.238,8.787),(6.439,9.12),(6.83,9.34)]:
  m.wheel([0.,h,.0],s,.034 if h<5. else .068,AU,n=97,k=5,R=rx(pi*.5))
 for i in range(32):
  a=i*TAU/32.
  q=ry(-a)
  at=lambda x,y,z:q@arr((x,y,z))
  t=at(8.167,-2.56,0.)
  m.lathe(t,[(0.,.39),(.177,.38),(.243,.307),(.879,.191),(1.009,.247),(1.263,.114),(7.973,.118),(8.119,.323),(8.39,.432)],INK,9)
  m.lathe(t,[(.234,.322),(.253,.359),(.338,.342),(1.285,.127),(1.317,.282),(1.399,.071)],AU,7)
  lines=bez(at(8.151,1.113,0.),at(8.15,4.723,.041),at(8.114,5.377,.224),at(8.061,5.638,.802),n=17)
  m.path(lines,.034,AU,5)
  m.path(lines+.071*at(.0,0.,1.),.013,GOLD,4)
  m.path(bez(at(8.151,1.113,0.),at(8.15,4.723,-.041),at(8.114,5.377,-.224),at(8.061,5.638,-.802),n=17),.034,AU,5)
  m.gem(at(7.833,3.71,0.),(.116,.269,.116),RUBY,7)
  m.box(at(9.26,1.229,0.),(.221,5.563,1.047),VELVET,r=q)

@lru_cache(maxsize=1)
def library():
 data={}
 for name,method in [('flute',flute),('arcade',arcade),('housing',housing),('lid',lid),('case',facade),('drum',cylinder),('emblem',emblem),('key',key),('pin',peg),('reed',finger),('bell',bell),('portrait',portrait),('rose',rose),('dust',dust)]:
  m=Mesh();method(m)
  data[name]=m.done()
 for i in [0,1]:
  data['gear'+str(i)]=pinion(i).done()
 return data
if __name__=='__main__':
 z=library()
 for k,(a,b) in z.items():print(k,len(a),len(b))
