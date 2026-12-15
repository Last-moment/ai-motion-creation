"""Pearls, trap, moth and the effect of a change of emulsion."""
from cabinet import *
import winter,haunt,elemental
from opticsbench import coat,moth,fireprint
import accents as ac
from dolly import glide as pulse_speed
def snow(e,t):
    winter.snow(e,t)
    chart(e,t,3,410,138,225,VELLUM,ACID,0,.95)
    guide(e,4,1486,137,281,VELLUM,SOOT)
    canon(e,t,323,903,442,ACID,SOOT,KOBE,4,0,461)
    chart(e,t,5,1545,911,373,VELLUM,ACID,0,.87)
def melt(e,t):
    # A falling strip of tiny ice particles passes between a slab of black
    # copy and a blue shell. The centre moves down before the margin.
    dx,dy=travel(t,'melt',515,.88,3.46)
    y=516+dy*.26
    x=1189+dx*.43
    b,p,c,g=(SOOT,VELLUM,KOBE,ACID)
    e.flood(b)
    chart(e,t,0,916+dx*.277,509+dy*.36,2305,c,g,-4,.83)
    e.cut(x+60,y+32,941,1257,rot=12)
    e.im('cirrus',1018+dx*.31,y,2319,col=SOOT,hi=KOBE,contrast=1.54)
    vignette(e,2,x+82,y,1176,VELLUM,r=13,contrast=1.32)
    e.uncut()
    coat(e,t,2,x+22,y,1344,1164,INKSET,t*.174-21,15,.85)
    pr(e,'escapement',x+61,y,1763,ACID,None,-35+t*.077,alpha=.62)
    k=settle(t,510,849,17,15,.29,.37)
    e.box(611+k,420+dy*.36,942,157,SOOT,rot=-7)
    ct(e,'na',609+k,414+dy*.36,935,VELLUM,287,-7)
    ax=settle(t,514,1147,19,14,.244,.43)+wind(t,518,530,2.7)*1695
    ct(e,'snow',788+ax,647+dy*.331,1279,SOOT,347,-7)
    ct(e,'snow',781+ax,640+dy*.331,1279,ACID,347,-7)
    winter.drifting(e,t,dx,dy,.65)
    winter.front(e,t)
    e.box(1795,531,115,683,VELLUM)
    ct(e,'v4',1795,531,94,SOOT)
    guide(e,4,318,136,424,VELLUM,SOOT)
    pr(e,'keystrip',518,998,714,VELLUM)
    ink(e,.22,.075,.02,.038,(x,y))
def facet(e,t):
    winter.facet(e,t)
    chart(e,t,3,407,134,317,SOOT,ACID,-5,.95)
    series(e,t,1780,571,102,KOBE,VELLUM,SOOT,[4,0,1,5],135,2,1.63,524)
    chart(e,t,4,623,977,818,KOBE,SOOT,0,.79)
def pearl(e,t):
    # Translucent faceted seal seen from above. The engraved shell and
    # its pearl use different position functions. Gravity is interrupted
    # at t=570 by the shell, after which only the pearl oscillates.
    dx,dy=travel(t,'receive',568,.923,2.19)
    u=times(t,549,598,3.94,6.9,1.44)
    b,p,c,g=(VELLUM,SOOT,KOBE,ACID) if e.f<577.5 else (SOOT,VELLUM,ACID,KOBE)
    x=967+dx*.145;y=485+.116*dy
    e.flood(b)
    chart(e,t,1,x,517,1838,c,p,1,.39)
    chart(e,t,2,x,y,1511,p,g,-12,.73)
    pr(e,'lidMesh',x,y,1634,c,None,-4+3*u,alpha=.78)
    e.disk(x,y,822,g,alpha=.73)
    coat(e,t,0,x,y,888,888,(p,b,c,g),u*1.34,8,.77)
    vignette(e,2,x+15,y+51,824,p,r=-3+7*u,contrast=1.31)
    ct(e,'melt',x-7,y+13,1614,b,612,-8)
    ct(e,'melt',x,y,1614,p,612,-8)
    e.im('flake',x,y,935,col=g,rot=21*u-19,alpha=.37)
    s=single(t,(548,115),(554,182),(563,269),(577,332),(589,518),(601,855))
    h=settle(t,570,627,19,17.8,.238,.64,'elastic')
    y1=y+h+141+69*wind(t,576,596,2.71)
    # A second illuminated rim advances on the shell's relief.
    winter.pearl(e,t,x,y1,s,2.7+u*2.22)
    coat(e,t,2,x,y1,s*.96,s*.96,(p,b,'5c72ed','ffdf8a'),t*.209,0,.92)
    e.raise_depth()
    e.flower(part='swoop',x=x-46,y=y1-35,s=412,cam=5.,tilt=12,yaw=5,turn=-17+8*u,
             phase=119+93*u,wave=.69,width=.35,twist=.113,runs=2.1,z=.32,
             style=1,rgbx=c,ink=b,foil='track4',printx=(4,-.79*u,1.43,28))
    e.raise_depth()
    chart(e,t,6,1622+dx*.104,281,196,p,g,0,.91)
    series(e,t,1739,678,103,p,b,c,[4,3,1],149,0,1.57,566,False)
    series(e,t,156,536,123,p,b,c,[1,5,0,3],134,0,2.1,554)
    edges(e,t,4,p,b,c,48,1023)
    e.box(445,204,454,118,c,rot=-7)
    e.im('dear',443,206,397,93,b,rot=-7)
    with mount(e,Link(1409,875,-6,1.)):
        e.box(0,0,594,108,b)
        e.im('grace',0,0,455,78,p)
    ink(e,.25,.068,.021,.032,(x,y1))
def frost(e,t):
    # The pearl becomes a field of lines. The powder between its teeth is
    # the *last* tiny speck of the next specimen.
    winter.frost(e,t)
    dx,dy=travel(t,'bite',602,.92,2.02)
    x=1072+dx*.19;y=523+.23*dy
    coat(e,t,0,x,y,667,667,(VELLUM,SOOT,ACID,KOBE),t*.13,2,.87,plate='specimens',crop=(.0,.5,.498,.499))
    e.disk(x,y,89,SOOT);sparkle(e,x,y,56,ACID,101)
    chart(e,t,5,537,934,815,VELLUM,ACID,0,.83)
    guide(e,4,1582,935,442,ACID,SOOT)
    pr(e,'keystrip',399,86,633,VELLUM)
def teeth(e,t):
    haunt.teeth(e,t)
    series(e,t,127,535,89,SOOT,VELLUM,ACID,[1,4,2,0],155,-6,1.3,613)
    ct(e,'v5',1817,522,84,SOOT)
    cap(e,5,851,1031,939,ACID)
def feeding(e,t):
    # A pair of jaws in place of another dial. The lit palm disappears
    # into the actual linework of the plant. The last etched frame is
    # used as the die in the negative on the other side of the cut.
    dx,dy=travel(t,'swallow',656,1.,1.62)
    m=haunt.bite(t);x=674+dx*.25;y=516+dy*.31
    e.flood(SOOT)
    chart(e,t,1,959,555,1799,VELLUM,ACID,0,.41)
    e.box(x,519,747,1115,KOBE,rot=-12)
    chart(e,t,8,x+403,y,1753,ACID,SOOT,-7,.62)
    ct(e,'bite',1461+.44*dx,529,923,KOBE,911,-8)
    e.im('mouth',802+.36*dx,533+dy*.29,2301,473,SOOT,rot=11)
    # Human hand, printed on the opposite side, with its own exposure.
    hx=1154+dx*.44;hy=591+.37*dy
    tx.veins(e,t,'hand',hx+23,hy+29,2140,1427,4,(SOOT,VELLUM,'960552','fb1369'),haunt.bite(t-1.87),.91,1.23,.77,bands=296.)
    tx.veins(e,t,'hand',hx,hy,2140,1427,4,(ACID,SOOT,VELLUM,KOBE),m,1.,.99,1.76,bands=316.)
    hue=ACID if e.f<658.5 else VELLUM
    # The plant is a single negative sliding between foreground and background.
    vignette(e,3,x-13,y+9,1012,SOOT,r=-14+14*m)
    vignette(e,3,x,y,1012,hue,r=-14+14*m,contrast=1.31)
    coat(e,t,1,x,y,1012,1012,(SOOT,hue,KOBE,ACID),m*2.6,-14+14*m,.75,'specimens',(.001,.501,.498,.498))
    e.im('sines',986,y,1546,345,VELLUM,rot=7,alpha=.83)
    e.box(1384,249,654,165,SOOT,rot=-7)
    e.im('hunger',1382,249,564,61,VELLUM,rot=-7)
    xx=1284+settle(t,655,-824,14,17,.257,.46)
    ct(e,'ghoul',xx+10,711,757,SOOT,311,-9)
    ct(e,'ghoul',xx,699,757,ACID,311,-9)
    canon(e,t,411,975,691,VELLUM,SOOT,KOBE,5,0,643)
    ct(e,'v5',1819,522,98,VELLUM)
    guide(e,5,296,122,412,ACID,SOOT)
    ink(e,.21,.065,.024,.07,(x,y))
def blank(e,t):
    haunt.blank(e,t)
    d=far(t,'swallow',677,.37,3.8)
    guide(e,5,1428+.16*d,929,433,VELLUM,SOOT,-6)
    chart(e,t,3,531+.41*d,164,374,SOOT,ACID,-12,.89)
def ghost(e,t):
    dx,dy=travel(t,'wisp',696,.98,1.99)
    u=at(t,678,723)
    x=1114+.38*dx;y=506+.14*dy
    b,p,r,g=SOOT,VELLUM,KOBE,ACID
    e.flood(b)
    # A deep-slate negative fills a cut silhouette. One witness from F664
    # survives the shutter; everything else is moving at the new date.
    e.cut(x,y,951,1318,rot=-13)
    if inkflight.WRAP and key(664) in e.texs:
        e.im(key(664),x-dx*.15,y,2527,1431,p,b,src=2,contrast=1.33)
    e.uncut()
    e.im('spire',984+.25*dx,896+dy*.63,2301,1534,r,alpha=.77)
    chart(e,t,0,983,533,2031,p,r,11,.594)
    chart(e,t,6,x,y,964,g,r,0,.64)
    e.disk(x,y,719,b)
    e.im('prior/bulge',x,y,949,col=p,rot=22*u,alpha=.83)
    e.disk(x,y,553,r)
    e.im('swiftpaper',x,y,541,col=b,rot=-31)
    k=settle(t,693,635,23,17,.261,.47)
    # A negative of the printed moth opens, not a scale cut of a photograph.
    span=677-270*u+369*wind(t,705,720,3.18)
    moth(e,t,x+k,y+103,span,-11.+u*12.,27-44*u,-22+47*u,(b,p,r,g))
    z=settle(t,694,1045,16,17,.25,.53)
    e.box(715+z,370,872,142,b,rot=-7,alpha=.89)
    ct(e,'ghost',630+z,384,1148,b,344,-7)
    ct(e,'ghost',620+z,376,1148,p,344,-7)
    e.box(363+z*.7,587,481,111,b,rot=-7)
    e.im('gone',363+z*.7,587,423,77,g,rot=-7)
    guide(e,6,302,113,448,p,b)
    chart(e,t,5,353,841,447,g,r,-3,.97)
    series(e,t,1810,452,110,p,b,g,[4,0,1,5],157,0,2.13,689,False)
    pr(e,'keystrip',1453,1014,714,p)
    leg(e,'recital',448,1008,690,p,55)
    ink(e,.21,.078,.022,.066,(x,y))
def shade(e,t):
    # Old photographic positive. Echoes come from separate positions of type.
    dx,dy=travel(t,'wisp',730,.88,1.65)
    v=times(t,706,749,4.91,3.66,.72)
    x=1121+dx*.43;y=533+.14*dy
    e.flood(VELLUM)
    chart(e,t,1,982,536,1704,KOBE,SOOT,-4,.47)
    e.box(971,540,1341,724,KOBE,rot=-6)
    e.cut(971,540,1326,708,rot=-6)
    e.im('spire',1091+.53*dx,653+.32*dy,2076,1384,SOOT)
    vignette(e,4,x,y,1236,VELLUM,r=-9)
    e.uncut()
    coat(e,t,0,x,y,633,633,(SOOT,VELLUM,KOBE,ACID),.07*t,2,.96,'specimens',(.501,.001,.498,.498))
    e.im('mark6',x,y,135,col=SOOT)
    for j in (1,-1):
        k=t-(1.92*(j+1))*rail.TRAIL
        a0=far(k,'wisp',730,1.17,1.7)
        z=848+.61*a0
        e.box(z,527+282*j,997,122,SOOT,rot=-7)
        ct(e,'ghost',z+12,539+282*j,963,SOOT,238,-7,alpha=1.)
        ct(e,'ghost',z,527+282*j,963,VELLUM,238,-7)
    e.box(491,547,301,815,SOOT,rot=-6)
    pr(e,'vert6',498,559,158,VELLUM,669,-6)
    assay(e,t,6,1740,531,219,SOOT,VELLUM,ACID,-5,1,712)
    chart(e,t,5,606,903,592,SOOT,KOBE,-5,.92)
    series(e,t,122,561,116,VELLUM,SOOT,KOBE,[2,5,1,4],147,-4,1.92,713)
    edges(e,t,6,SOOT,VELLUM,KOBE,49,1032)
    ink(e,.28,.043,.026,.057,(x,y))
def wick(e,t):
    # A last negative passes completely through the lens. No extra emoji.
    dx,dy=travel(t,'flare',752,.94,2.11)
    v=at(t,740,767);x=1038+.13*dx;y=567+.35*dy
    e.flood(SOOT)
    e.im('sines',1111+dx*.093,615+.32*dy,2454,745,ACID,alpha=.63)
    e.im('phantom',816,526+dy*.41,1681,820,KOBE,rot=-8)
    coat(e,t,1,x,y,1542,1542,(SOOT,VELLUM,KOBE,ACID),v*6.33,0,.62,'specimens',(.501,.001,.498,.498))
    moth(e,t,x,y+71,602+1092*v,-12.,22.,18.,(SOOT,VELLUM,KOBE,ACID),.84)
    tx.voices(e,t,1113,1278+.13*dy,2263,411+v*645,(SOOT,'1458aa','baffe0'),.29,.00,1.55,-.04,.23)
    ct(e,'neg',524+settle(t,748,691,12,15,.37,.31),515,630,VELLUM,661,-7)
    pr(e,'artistV',1841,574,55,ACID,309)
    canon(e,t,1383,958,615,VELLUM,SOOT,KOBE,6,0,737)
    guide(e,6,307,112,436,ACID,SOOT)
    ink(e,.27,.092,.023,.046,(x,y))
def fire(e,t):
    dx,dy=travel(t,'flare',775,.97,1.86)
    v=at(t,753,799)
    mx,my=ac.coal(e.f)
    x=1158+dx*.28+mx*.81*ac.ACT;y=592+.205*dy+my*.69*ac.ACT
    e.flood(SOOT)
    e.im('burn',813+.42*dx,433+.24*dy,1511,1033,KOBE,rot=-10)
    chart(e,t,0,x,532,2139,ACID,SOOT,-11,.78)
    e.box(x,y,768,1492,KOBE,rot=11)
    chart(e,t,2,x,y,1160,VELLUM,SOOT,7,.57)
    # Two banks of folded foil leave the centre open for the spider lilies.
    elemental.walls(e,t,1121+dx*.11,1167+.173*dy,2119,794+455*v,v,1.19,-.07)
    vignette(e,5,x+32,y-12,938,SOOT,r=-6+4*v)
    vignette(e,5,x+19,y-21,945,ACID,r=-6+4*v)
    coat(e,t,1,x+19,y-21,945,945,(SOOT,VELLUM,KOBE,ACID),t*.14,-6+4*v,.86,'specimens',(.501,.501,.498,.498))
    # First half anticipates the second, both give the flower room to move.
    s,w=ac.wall(e.f)
    k,l=ac.wall(e.f-3.2*rail.TRAIL)
    sx=ac.mix(644+.22*dx+settle(t,768,1324,18,16,.26,.501),643+.73*s)
    sy=ac.mix(483+.25*dy-127,386+.63*w)
    ax=ac.mix(818+.22*dx+settle(t,772,1253,18,14.8,.271,.51),846+.61*k)
    ay=ac.mix(483+.25*dy+141,629+.67*l)
    level=single(e.f,(750,.12),(764,.95),(772,.08),(778,.0),(782,.086),(788,.59),(795,1.12),(800,.85))
    e.box(sx,sy+53,1039,127,SOOT,rot=-9)
    ct(e,'flame',sx+8,sy+8,982,SOOT,331,-9)
    fireprint(e,t,'cab/flame',sx,sy,982,331,-9,level,('25ede8',KOBE,VELLUM))
    e.box(ax,ay+23,737,114,KOBE,rot=-9)
    ct(e,'second',ax+8,ay+9,676,SOOT,293,-9)
    fireprint(e,t,'cab/second',ax,ay,676,293,-9,level*.834,(VELLUM,KOBE,ACID))
    tx.voices(e,t,916+dx*.19,1292,2431,517+101*v,(KOBE,'119a74','8cffe4'),-.24,.27,2.31,.061,-17,.9)
    e.box(1768,377,219,481,SOOT)
    chart(e,t,7,1768,327,207,ACID,VELLUM,0,.99)
    e.im('mark7',1768,536,134,col=ACID)
    guide(e,7,311,103,472,VELLUM,SOOT)
    canon(e,t,1366,945,713,VELLUM,SOOT,KOBE,1,-2,762)
    chart(e,t,5,413,952,611,ACID,VELLUM,0,.94)
    ink(e,.25,.076,.019,.082,(x,y))
def pyre(e,t):
    elemental.pyre(e,t)
    d=high(t,'wall',808,.425,2.6)
    vignette(e,5,1442,777+d,913,VELLUM,r=-4,alpha=.92)
    chart(e,t,4,645,117+d*.25,834,SOOT,ACID,-7,.95)
    e.box(431,859+d*.36,425,123,SOOT,rot=-6)
    guide(e,7,431,859+d*.36,410,ACID,None,-6)
DRAW=dict(snow=snow,melt=melt,facet=facet,receipt=pearl,frost=frost,teeth=teeth,feeding=feeding,
          blank=blank,invisible=ghost,shade=shade,wick=wick,flames=fire,pyre=pyre)
