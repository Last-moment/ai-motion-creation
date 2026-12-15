"""A thank-you caught in a snowflake. The hand returns at a different scale."""
from optical import *
import inlay as deco
from dolly import travel,far,high,settle,decay,parent,feather
CORN='93befc';SUN='ffcf77';DEEP='090f2d';PEARL='fffbec'
def drifting(e,t,dx,dy,q=1.):
    # Snow near the lens drifts at 2.64 times the speed of the rear layer.
    for j in (0,1):
        k=(.466,1.23)[j]
        for i,(a,b,z,v) in enumerate(stars(754+j,52)):
            x=-94+(a*2211+dx*k*.48+31*v)%2110
            y=-114+(b*1458+dy*k+17*z)%1312
            d=(14+z*z*93)*k
            if i%3==1:e.im('flake',x,y,d,col=PEARL if a>.28 else CORN,rot=t*(.16+v)+i*103,alpha=(.66-.24*z)*q)
            elif i%3==2:e.disk(x,y,1.+.12*d,ACID,h=1.+.17*d,alpha=.72*q)
            else:sparkle(e,x,y,d*.37,PEARL,d*.72,alpha=.74*q)
def front(e,t):
    start=glide(t,458,478)
    end=at(t,496,527)
    x=949+far(t,'constellate',489,.13)
    y=591+.081*high(t,'constellate',487)+high(t,'melt',498,.091)
    op=fall(t,456,466,1.94)*(1.-wind(t,515,531,2.3))
    tx.particles(e,t,x,y,1539,447,(PEARL,CORN,SUN),start,end,2.32,op,.064*(1.-start)+.025+.11*end)
def snow(e,t):
    # The guide slit travels away. All digits keep their own grain until it
    # is time for the *same* points to fall past the paper.
    dx,dy=travel(t,'constellate',480,.82,2.)
    x=966+.36*dx;y=524+dy*.50
    a=times(t,455,509,4.8,4.7,1.19)
    e.flood(DEEP)
    e.im('cirrus',987+dx,588+dy*.42,2334,col=DEEP,hi=KOBE,contrast=1.28,lift=-.09,alpha=.75)
    deco.litho(e,'chartsIV',930+dx*.4,539+dy*.5,1893,ACID,-8,.57)
    e.im('flake',x,y,1916,col=ACID,alpha=.29,rot=35.-23*a)
    e.im('guilloche',x,y,1510,col=VELLUM,alpha=.47,rot=25*a)
    drifting(e,t,dx,dy)
    # A dark belt isolates small snow grains from the distant hand.
    e.box(960,539,1924,562,DEEP)
    e.im('dial',x,y,1602,col=KOBE,rot=63*a,alpha=.61)
    e.im('rosette',x,y,988,col=KOBE,rot=-21*a,alpha=.42)
    e.box(960,274,1818,1.7,VELLUM)
    e.box(960,805,1818,1.7,VELLUM)
    for sign in [-1,1]:
        e.box(960+sign*829,538,2,500,ACID)
        pr(e,'optics',960+sign*880,538+sign*.034*dy,67,VELLUM,471)
    front(e,t)
    y1=149+settle(t,473,513,17,19,.271,.51,'critical')
    e.box(960,y1,723,139,DEEP)
    e.im('many',960,y1-27,625,47,ACID)
    e.im('grace',960,y1+37,303,55,PEARL)
    e.im('mark4',215,153+dy*.16,131,col=ACID,rot=11*a)
    pr(e,'wafer4',1705,143+dy*.24,102,VELLUM,126)
    ny=919+settle(t,476,-379,18,18,.268,.5,'elastic')
    e.box(950,ny,846,146,DEEP)
    e.im('nacreJP',953,ny-13,544,68,VELLUM)
    e.im('track4',953,ny+45,442,28,ACID)
    e.im('flight',238,1023,363,26,VELLUM)
    pr(e,'artistV',1770,940,42,ACID,207)
    ink(e,.18,.049,.018,.038,(952,520))
def melt(e,t):
    dx,dy=travel(t,'melt',515,.91,3.74)
    take=times(t,495,535,3.4,5.4,1.08)
    e.flood(DEEP)
    e.im('cirrus',1050+dx*.29,481+dy*.46,2543,col='18244c',hi=KOBE,contrast=1.47)
    e.im('rosette',1094+dx*.55,569+dy*.46,1826,col=ACID,rot=-21+31*take,alpha=.57)
    e.im('flake',1423+dx*.64,528+dy*.47,1353,col=VELLUM,rot=-44+61*take,alpha=.44)
    # The number loses its base as the word underneath is exposed.
    x=1095+.27*dx;y=424+dy*.41
    e.box(x,y,1578,563,DEEP,rot=-10)
    e.im('nacre',x-216,y-139,993,192,ACID,rot=-10)
    e.im('snow',x+26,y+70,1436,345,VELLUM,rot=-10)
    deco.litho(e,'dotsky',1112+dx*.47,533+dy*.46,2392,VELLUM,-8,.71)
    drifting(e,t,dx,dy,.88)
    front(e,t)
    cells(e,t,422,119,666,VELLUM,SOOT,ACID,4)
    ink(e,.23,.097,.02,.07,(945,614))
def facet(e,t):
    # Countershot in white. This six-armed relief closes like a parasol.
    dx,dy=travel(t,'melt',536,.57,1.4)
    u=times(t,520,567,4.73,6.07,1.71)
    e.flood(VELLUM)
    e.im('guilloche',982,530+dy*.42,1845,col=KOBE,rot=21*u,alpha=.51)
    e.im('rosette',982,530+dy*.13,1410,col=SOOT,rot=-18*u,alpha=.53)
    e.box(952,541,1799,603,SOOT,rot=-5)
    e.cut(952,541,1799,594,rot=-5)
    e.im('cirrus',955+dx*.43,530+dy*.432,2303,col=DEEP,hi='2d69c1',contrast=1.51)
    e.im('snow',962+dx*.92,461+dy*.6,2064,516,CORN,rot=-5,alpha=.77)
    e.uncut()
    x=1036+dx*.48;y=511+.22*dy
    dial(e,x,y,1088,SOOT,28-65*u)
    e.disk(x,y,843,DEEP)
    e.im('seal4',x,y,828,col=ACID,rot=42*u)
    import accents as ac
    aa,bb,cc=ac.ice(e.f)
    fold=single(t,(524,-.092),(532,.059),(540,.122),(550,.419),(561,.91),(567,1.06))
    s=single(t,(522,1480),(533,787),(541,570),(551,522),(567,236))
    x+=ac.ACT*aa*.793;y+=ac.ACT*bb*.641
    paper.snowgear(e,t,x,y,s,61-82*u,-22+46*u,4+53*u+cc*ac.ACT,INKSET,fold)
    e.disk(x,y,129,SOOT);sparkle(e,x,y,77,ACID,148)
    pr(e,'artistV',113,520,62,VELLUM,348)
    e.box(431,853,594,162,SOOT,rot=-5)
    e.im('nacreJP',429,853,507,83,ACID,rot=-5)
    e.im('no4',1733,171,182,133,KOBE)
    pr(e,'chip4',1586,967,525,SOOT)
    ink(e,.24,.09,.019,.042,(x,y))
def pearl(e,t,x,y,d,p,detail=True):
    # The 70,000 plate is refracted inside the nacre rather than dissolved.
    e.disk(x,y,d*1.034,DEEP)
    tx.oyster(e,t,x,y,d,485,('152967','eff8ff','94cbff','ffdf84'),p,
        dispersion=.053,dyes=.922,teeth=9.,crop=(.111,.209,.793,.591))
    e.disk(x,y,d*1.019,VELLUM,stroke=2.56)
    if detail:
        sparkle(e,x+d*.246,y-d*.32,d*.153,PEARL,d*.216)
        cross(e,x+d*.246,y-d*.32,d*.111,PEARL,1.61,43.)
def receipt(e,t):
    dx,dy=travel(t,'receive',570,.98,1.7)
    q=times(t,549,601,5.6,4.1,1.67)
    e.flood(SOOT)
    deco.litho(e,'chartsIV',773+dx*.31,638+dy*.33,2082,VELLUM,-6,.71)
    e.cut(987,534,1555,884)
    e.im('cirrus',914+dx*.23,572+dy*.55,2214,col='21254a',hi=KOBE,contrast=1.71)
    e.uncut()
    x=1091+dx*.092;y=426+dy*.159
    e.im('guilloche',x,y,1178,col=VELLUM,rot=49*q)
    deco.rangefinder(e,t,x,y,370,ICE,ACID,14,.88)
    e.disk(x,y,733,DEEP)
    e.im('seal4',x,y,701,col=ACID,rot=31*q)
    e.im('flake',x,y,814,col=ICE,rot=33*q)
    hp=settle(t,566,911,21,17,.266,.48,'critical')
    palmX=712+.15*dx+hp;palmY=751+dy*.22
    e.im('glove',palmX,palmY,1595,1063,VELLUM,rot=3)
    e.im('hand',palmX,palmY,1595,1063,SOOT,rot=3,dots=3,contrast=1.08)
    # This local contact responds to the velocity of the falling stone.
    s=single(t,(548,155),(559,308),(567,394),(579,517),(589,602),(601,861))
    d=settle(t,570,484,19,18,.23,.63,'elastic')
    y+=d
    e.raise_depth()
    rota(e,t,x,y,s*.71,-1,ACID,SOOT,KOBE,48+19*q,q,14,'track4',.91)
    pearl(e,t,x,y,s,1.29+1.89*q)
    e.raise_depth()
    rota(e,t,x,y,s*.71,1,ACID,SOOT,KOBE,48+19*q,q,14,'track4',.91)
    e.box(319,186,453,178,SOOT)
    e.im('dear',318,183,393,102,ACID)
    e.box(1471,889,546,127,DEEP,rot=-7)
    e.im('grace',1471,889,487,99,VELLUM,rot=-7)
    e.box(1814,549,72,761,SOOT)
    pr(e,'vert4',1813,496,52,VELLUM,526)
    e.im('mark4',1813,829,61,col=ACID)
    pr(e,'keystrip',1486,1010,719,VELLUM)
    ink(e,.27,.113,.018,.045,(x,y))
def frost(e,t):
    dx,dy=travel(t,'bite',602,.93,1.97)
    a=times(t,586,621,4.9,5.6,1.12)
    e.flood(DEEP)
    x=1071+dx*.19;y=523+.23*dy
    pearl(e,t,x,y,2031,2.65+1.24*a,False)
    e.im('guilloche',x,y,1540,col=VELLUM,rot=-8+28*a,alpha=.77)
    e.disk(x,y,687,DEEP)
    e.im('flake',x,y,636,col=ACID,rot=33*a)
    dial(e,x,y,821,SOOT,-46*a)
    w=single(t,(587,72),(598,109),(605,411),(614,657),(620,675))
    # The serration is the perforation of the stamp in the next shot.
    for j in (-1,1):
        v=538+j*(612-w*.11)+.19*dy
        e.box(960,v,2120,311,SOOT)
        e.im('canines',934+44*j+156*a,v-j*(147+w*.47),2230,w,'f0f9ff',rot=180 if j==1 else 0)
    e.box(327,552,533,127,DEEP,rot=-8)
    e.im('nacre',322,547,479,94,VELLUM,rot=-8)
    pr(e,'artistV',1812,509,50,VELLUM,261)
    ink(e,.26,.077,.016,.053,(x,y))
DRAW=dict(snow=snow,melt=melt,facet=facet,receipt=receipt,frost=frost)
