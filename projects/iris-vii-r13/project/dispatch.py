"""A new negative. Camera is a single long direction on each set.
The sky, engraved foreground, focus registers and ribbon have different ages.
"""
from optical import *
import accents as ac
import inlay as deco
from dolly import travel,far,high,settle,decay,parent,feather
def dawn(e,t):
    # Lunar observatory. Keep the first sky in the narrow opening of an
    # eye. The star is a scalar time marker, independent of the big shutter.
    X,Y=travel(t,'ascent',12,.64,1.7)
    dx,dy=travel(t,'ascent',15,.226,.62)
    u=times(t,-5,29,5.0,2.8,1.3)
    x=1042+.79*dx;y=521+.18*dy
    e.flood(SOOT)
    deco.musicgrid(e,t,1028+.19*X,485+Y*.138,1781,VELLUM,KOBE,-5,.34)
    h=measured(t,(-5,19,-2.4),(3,167,'='),(7,229,(3.8,1.2,3.1,1.4)),(16,489,2.4),(26,1027))
    l=measured(t,(-4,1051,-2.5),(5,1500,'='),(16,1652,3.2),(26,2111))
    e.cut(960,526,l,h)
    e.flood(VELLUM)
    e.im('cirrus',1111+.3*X,605+.16*Y,2596,col=KOBE,hi=VELLUM,contrast=1.29)
    skyline(e,933+.81*X,746+.46*Y,2870,SOOT)
    e.disk(x,y,558,KOBE)
    e.cut(x,y,546,546,kind=2)
    # Restore the longer horizontal gate over the projected pupil.
    e.im('eye',x+3,y+12,1096,732,VELLUM,SOOT,src=2,contrast=1.34)
    e.uncut()
    e.box(960,526-h*.5-604,2340,1208,SOOT);e.box(960,526+h*.5+604,2340,1208,SOOT)
    for j in (-1,1):
        q=526+.5*j*h
        e.box(961,q,l+54,1.6,ACID)
        e.box(1004+j*472+dx*.26,q,l*.128,8,ACID)
        e.box(997-j*519+dx*.21,q,l*.068,6,KOBE)
    # The leading side of the body crosses the outer ruler, occluding it.
    dial(e,x,y,546+113*u,ACID,15+48*u,.84)
    e.disk(x,y,246,SOOT)
    e.disk(x,y,176,ACID,stroke=1.3)
    sparkle(e,x,y,93,ACID,149)
    with mount(e,Link(0,0)):
        for i in (-1,1):
            p=960+i*min(892,l*.5+64)
            crest(e,t,0,p,526,86,VELLUM,SOOT,ACID)
    pr(e,'ruler2',932+dx*.44,499-h*.5,l*.79,VELLUM)
    pr(e,'keystrip',929+dx*.3,618+h*.5,735,VELLUM)
    pr(e,'nameIV',966+dx,414-h*.5,639,VELLUM)
    pr(e,'iris_logo',219,96,245,KOBE)
    pr(e,'vert0',1777,180,26,ACID,212)
    e.im('prologue',364,971,489,col=ACID)
    pr(e,'chip0',1554,994,458,VELLUM)
    pp,qq=travel(t,'ascent',11,-.86)
    paper.swift(e,t,768+pp,570+qq*.42,98+74*u,-18,19,4,INKSET)
    ink(e,.28,.065,.021,.04,(x,y))
def bellTower(e,t):
    # Tower and eye, held on the same two axes. Beyond the rim the
    # foreground calibration plate flies right through the entire view.
    dx,dy=travel(t,'ascent',28,.71,2.6)
    x=1044+.27*dx;y=519+.32*dy
    a=times(t,16,47,4.36,4.8,.79)
    e.flood(VELLUM)
    e.cut(952,508,1670,761)
    e.im('eye',x+2,y+29,2359,1572,SOOT,VELLUM,contrast=1.26,dots=4.1,amt=.34)
    e.uncut()
    e.cut(x,y,712,712,kind=2)
    e.flood(KOBE)
    e.im('cirrus',x+256+.36*dx,y,1796,col=SOOT,hi=KOBE,contrast=1.37)
    skyline(e,x-286+dx*.73,y+111+dy*.63,1623,VELLUM)
    e.uncut()
    e.disk(x,y,725,SOOT,stroke=11)
    e.disk(x,y,803,SOOT,stroke=1.4)
    e.im('rosette',x,y,885,col=SOOT,alpha=.55)
    dial(e,x,y,857,SOOT,16+39*a)
    # Sharp metallic mechanism against a quieter moving photographic plate.
    e.raise_depth();band(e,t,x,y,362,7+87*a,8.,-8.,SOOT,ACID,old('nameIV'),1.08)
    e.disk(x,y,203,SOOT)
    sparkle(e,x,y,81,ACID,146,8)
    e.disk(x,y,216,ACID,stroke=1.6)
    # one-way pointer, tiny motion-matched elastic overshoot
    r=-25.+settle(t,29,175,15,13,.251,.52)+31*wind(t,33,46,2.4)
    e.path(x,y,*vec(x,y,329,r),3,ACID)
    sparkle(e,*vec(x,y,319,r),53,VELLUM,87)
    e.path(85,962,x-78,y+74,2,KOBE)
    u=settle(t,27,933,13,14,.31,.34)
    pr(e,'riseJ',493+u,502,627,VELLUM,276)
    pr(e,'riseJ',486+u,495,627,KOBE,276)
    e.box(461+u,718,499,71,VELLUM)
    e.im('track0',461+u,718,468,42,SOOT)
    oldCap(e,t,0,24,SOOT,KOBE,VELLUM)
    rim(e,t,0,1752,511,667,ACID,SOOT,KOBE)
    baseband(e,t,0,1004,SOOT,VELLUM,KOBE,28)
    v=far(t,'ascent',35,1.39,2.7)
    deco.micro(e,0,1346+.38*v,876,272,ACID,SOOT)
    ink(e,.37,.048,.024,.071,(x,y))
def red(e,t):
    # Through printed type at the scale of a building. The foreground
    # rail covers 1.6 screens, the clipping window is not zoomed.
    u,v=travel(t,'wing',55,1.13)
    d,g=travel(t,'wing',55,.73,3.5)
    e.flood(KOBE)
    e.im('exit',t*0+827+.38*u,470+.09*v,2059,1083,VELLUM,rot=-9)
    e.mask('exit',827+.38*u,470+.09*v,2059,1083,rot=-9)
    e.im('eye',996+d*.32,487+v*.125,2149,col=SOOT,hi=VELLUM,contrast=1.63)
    e.unmask()
    e.im('courier',1347+.54*d,394+.56*g,1807,col=SOOT,rot=-17,dots=-4,amt=.86)
    e.im('prior/nameIV',1225+d,341+g,563,col=ACID,rot=-9)
    ph=times(t,38,69,6,5,.86)
    silverlines(e,t,865+.22*d,528+.36*g,450,-9,-73+221*ph,-1,old('spine'),SOOT,ACID,.68)
    paper.swift(e,t,1194+.83*u,606+v*.73,552,4-32*ph,47-39*ph,29-54*ph,INKSET,beat=.81)
    e.raise_depth()
    silverlines(e,t,865+.22*d,528+.36*g,450,-9,-73+221*ph,1,old('spine'),SOOT,ACID,.68)
    cells(e,t,449+u*.25,950,566,VELLUM,SOOT,ACID)
    pr(e,'artistV',1769,587,67,SALT,329)
    pr(e,'colV',99,318,49,VELLUM,356)
    ink(e,.33,.054,.022,.064)
def palm(e,t):
    # Luminous paper aperture, flying origami and time-lagged engraving.
    # Steady horizon; no camera pulse, only the paper wing can spring.
    dx,dy=travel(t,'wing',74,.21,1.4)
    xx,yy=travel(t,'wing',76,.7,3.7)
    x=1112+.52*dx;y=508+.27*dy
    entry=settle(t,73,552,21,19,.266,.29,'critical')
    takeoff=wind(t,78,101,2.66)
    u=times(t,56,101,3.72,4.61,1.35)
    e.flood(SOOT)
    e.im('cirrus',1117+xx*.198,612+yy*.56,2511,col=SOOT,hi='37333d',contrast=1.54)
    e.cut(958,528,1614,797)
    e.im('cirrus',1067+xx*.44,429+yy*.39,2350,col=KOBE,hi=VELLUM,contrast=1.36,lift=-.07)
    e.uncut()
    e.im('guilloche',x,y,1263,col='070510',alpha=.74)
    deco.musicgrid(e,t,1118+.17*xx,528+yy*.19,1870,VELLUM,SOOT,-7,.47)
    e.disk(x,y,756,KOBE);e.disk(x,y,729,SOOT)
    e.cut(x,y,715,715,kind=2)
    e.im('eye',x+7+xx*.09,y+14,1635,col=SOOT,hi=VELLUM,contrast=1.13,alpha=.93)
    e.uncut()
    e.disk(x,y,452,KOBE,alpha=.69)
    from cabinet import chart,cap,canon,guide
    chart(e,t,2,x,y,1436,VELLUM,ACID,-15,.641)
    chart(e,t,6,x+19,y-7,433,VELLUM,ACID,-1,.91)
    dial(e,x,y,852,ACID,36+79*u,.97)
    e.disk(x,y,711,VELLUM,stroke=1.5)
    # A previous cream engraving appears as a local paper cut, now mounted
    # on the dark instrument. Keep the fingernail gap open.
    aa,ab=ac.arm(e.f)
    palmX=609+entry+.34*dx-175*takeoff;palmY=743+yy*.135+257*takeoff
    palmX=ac.mix(palmX,658+.187*dx+aa)
    palmY=ac.mix(palmY,684+.071*yy+ab)
    e.im('glove',palmX,palmY,1637,1091,BONE,rot=6)
    e.im('hand',palmX,palmY,1637,1091,SOOT,rot=6,contrast=1.16)
    e.im('hand',palmX+3,palmY+2,1637,1091,KOBE,rot=6,alpha=.21,dots=4)
    e.raise_depth();rota(e,t,x,y,482,-1,ACID,SOOT,KOBE,54-16*u,-u*1.2,-16,old('nameIV'),.62)
    # Do not let the receiving palm drag the entire composition.
    offset=settle(t,71,319,17,14,.306,.46)
    ax=1007+offset-170+u*385+takeoff*664;ay=464+yy*.15-431*takeoff
    b,yaw,z=keyed(t,(55,28,17,0),(73,18,9,-12),(85,-2,-21,-18),(101,29,-36,-26))
    ax,ay,scale,z,b,yaw=tuple(ac.mix(aa,bb)for aa,bb in zip((ax,ay,296+86*u,z,b,yaw),ac.flight(e.f)))
    # Hinges use their own clock. Three imprints of the tip keep the vector
    # across the moment at which the engraved sleeve falls out of frame.
    if 68<e.f<94 and ac.ACT:
        for i in (3,2,1):
            xp,yp,ss,r,_,_=ac.flight(e.f,2.38*i)
            e.disk(xp,yp,31+i*11,VELLUM,stroke=1.6,alpha=.84-i*.13)
            e.path(xp,yp,ax,ay,1.57,ACID,alpha=.67-i*.13)
    paper.swift(e,ac.mix(t,e.f),ax,ay,scale,z,b,yaw,('0b0b17',VELLUM,'f24b1b',ACID),beat=.98)
    e.raise_depth();rota(e,t,x,y,482,1,ACID,SOOT,KOBE,54-16*u,-u*1.2,-16,old('nameIV'),.62)
    # FUI is mounted on the margin, with the far scale at a different age.
    oldCap(e,t,0,76,VELLUM,ACID)
    e.box(220,1014,437,82,SOOT)
    baseband(e,t,0,1012,VELLUM,SOOT,ACID,76)
    edgePair(e,t,959,530,1697,746,VELLUM,ACID,0,.06*dy)
    a=settle(t,74,689,14,14,.299,.42)
    e.box(380+a,331,427,317,SOOT)
    pr(e,'outerKanji',380+a,314,366,ACID,131)
    pr(e,'chip0',381+a,428,345,VELLUM,46)
    e.box(1554-.16*dx,742,212,104,SOOT,rot=-9)
    e.im('airtag',1554-.16*dx,742,206,86,col=ACID,rot=-9)
    rim(e,t,0,1682,540,634,VELLUM,SOOT,ACID)
    canon(e,t,432+.11*dx,604,481,ACID,SOOT,VELLUM,0,-7,68)
    e.box(300+dx*.07,805+yy*.135,328,142,KOBE,rot=-11)
    e.im('post',304+dx*.07,803+yy*.135,284,126,col=VELLUM,rot=-11)
    ink(e,.31,.072,.022,.051,(x,y))

def departure(e,t):
    # 62f lateral fly-by. The pre-focus frame overtakes the subject.
    a=times(t,90,132,4.7,4.1,1.16)
    dx,dy=travel(t,'air',109,.93)
    e.flood(SOOT)
    e.im('cirrus',941+dx*.17,601-dy*.33,2712,col='080715',hi='303356')
    sky(e,t,125,132,ICE,VELLUM,dx*.074,dy*.04)
    for i in range(4):
        c=(ACID,KOBE,VELLUM,SOOT)[i]
        x0=233+dx*1.03+i*911;y0=480+dy-106*i
        e.box(x0,y0,491,832,c,rot=9)
        e.im('prior/artistV',x0-118,y0,148,col=SOOT if i%2==0 else VELLUM,rot=9)
        pr(e,'irisX',x0+39,y0,147,SOOT if i%2==0 else VELLUM,704,9)
    x=1003-.14*dx;y=478-.56*dy
    deco.musicgrid(e,t,x+dx*.12,y,1920,VELLUM,ACID,-12,.61)
    e.disk(x,y,852,SOOT)
    e.im('dial',x,y,972,col=ACID,rot=37*a)
    e.im('swiftpaper',x-18,y-7,1143,779,KOBE,rot=-15+9*a)
    e.im('courier',x,y,1143,779,VELLUM,rot=-15+9*a,contrast=1.09,smear=9*(1.-a))
    e.box(955,873,2281,87,KOBE,rot=-9)
    e.im('track0',927+.4*dx,878-.069*dx,1143,55,VELLUM,rot=-9)
    deco.group(e,t,0,101,461,79,112,VELLUM,SOOT,4,2.)
    e.box(380,86,626,117,SOOT)
    e.im('colophon',383,83,589,col=VELLUM)
    e.im('belt',1561,976,540,col=VELLUM)
    tail=bell(t,91,97,99,109)
    paper.swift(e,t,x-144,y+57,344,-15,16,13,AIRSET,op=tail)
    ink(e,.45,.123,.027,.08,(x,y))
def air(e,t):
    # Extremely far. Preserve the path after the shutter goes quiet.
    x=936+single(t,(120,-1162),(128,-351),(135,-62),(144,59),(153,574),(160,1161))
    y=521-(x-960)*.253
    e.flood(VELLUM)
    dx,dy=travel(t,'air',134,.112,3.9)
    w=733.
    e.path(-10,y+(x+10)*.253,1940,y-(1940-x)*.253,1.36,KOBE)
    e.box(958,542,1642,1.37,SOOT)
    pr(e,'ruler2',954,544,1128,SOOT,40)
    e.disk(961+dx*.65,519,189,SOOT)
    e.im('seal0',961+dx*.65,519,322,col=KOBE,rot=-13+dy*.41)
    e.cut(961+dx*.65,519,189,189,kind=2)
    e.im('eye',962+dx*.69,526,w*.601,col=VELLUM,hi=SOOT,contrast=1.42);e.uncut()
    e.im('star',961+dx*.65,519,59,73,ACID)
    paper.swift(e,t,x,y-31,56,-14,35,8,AIRSET)
    for k in (-1,1):
        xx=959+k*528+dx*1.7
        crosshair(e,t,xx,541,62,SOOT,KOBE)
        pic(e,'no0',xx,594,32,SOOT,24)
    pr(e,'vert0',1375+dx,247,24,SOOT,193)
    pic(e,'track0',953+dx,693,490,KOBE,32)
    pic(e,'jTitle',963+dx*.6,759,245,SOOT,39)
    pr(e,'nameIV',956,966,378,SOOT)
    ink(e,.21,.021,.017,.014)
def spark(e,t):
    x,y=travel(t,'beam',157,.48,1.5)
    xx=1082+x;yy=524+.61*y
    w=4014
    e.flood(ACID)
    e.im('courier',xx-.345*w,yy+.28*w*2/3,w,w*2/3,SOOT,src=4,contrast=1.23)
    e.disk(xx,yy,251,ACID,stroke=2.6)
    e.disk(xx,yy,476,SOOT,stroke=1.5)
    dial(e,xx,yy,647,KOBE,37+t*.451)
    e.box(392,265-y*.37,594,234,KOBE)
    pic(e,'photon',392,250-y*.37,493,VELLUM,142)
    e.im('prior/ruler2',392,369-y*.37,525,col=VELLUM)
    e.box(960,1040,1920,91,SOOT)
    pr(e,'spine',349,1034,548,VELLUM)
    pr(e,'chip1',1600,1038,480,ACID)
    a=wind(t,157,171,3.14)
    e.box(xx,yy,2658,1.2+13*a,KOBE,rot=-12)
    sparkle(e,xx,yy,50+a*3450,PAPER,121+a*4652,-12)
    sparkle(e,xx,yy,31+a*1981,KOBE,71+a*2543,-12)
    ink(e,.33,.086,.025,.093,(xx,yy))
def lamps(e,t):
    a=times(t,161,204,5,3.8,1.51)
    dx,dy=travel(t,'beam',180,.83,1.56)
    x=1169+dx*.21;y=497+.32*dy
    e.flood(SOOT)
    e.im('cirrus',1089+.37*dx,497+.29*dy,2611,col=KOBE,hi=VELLUM,contrast=1.39)
    e.cut(1145,537,610,1908)
    e.im('cirrus',1089+.37*dx,497+.29*dy,2611,col=VELLUM,hi=SOOT,contrast=1.37)
    e.uncut()
    sky(e,t,17,89,SOOT,KOBE,dx*.24,dy,1.,op=.96)
    deco.rangefinder(e,t,x,y,458,SOOT,ACID,9,.89)
    deco.litho(e,'bulge',x,y,1542,SOOT,-12,.72)
    e.disk(x,y,851,SOOT)
    e.disk(x,y,907,VELLUM,stroke=1.6)
    e.disk(x,y,893,SOOT,stroke=2.1)
    e.im('guilloche',x,y,901,col=ACID,rot=22*a)
    # Opening a real metallic iris reveals the next object.
    s=single(t,(159,24),(168,139),(176,301),(182,362),(189,392),(201,565))
    k=settle(t,184,66,21,16,.216,.58)
    floret(e,t,x,y,s,43.-a*33,25-51*a,8+k+31*a,.39+.67*a)
    e.raise_depth()
    band(e,t,x,y,442,7+78*a,19,-7,SOOT,ACID,old('nameIV'),.87)
    d=settle(t,177,786,16,18,.255,.61,'critical')
    e.box(412+d,507,550,594,SOOT,rot=-8)
    e.im('mark1',411+d,501,543,col=KOBE)
    pr(e,'lightKanji',409+d,498,507,VELLUM,236)
    pr(e,'prism',472+d,737,425,ACID,112,-8)
    pr(e,'poemV',1838,545,41,SOOT,492)
    pr(e,'keystrip',471,978,653,SOOT)
    e.im('no1',1536,109,117,79,ACID)
    e.im('measure',1597,186,231,col=SOOT)
    ink(e,.27,.144,.023,.057,(x,y))
def blaze(e,t):
    # One sealed stamp behind the apparatus. Silver carries through the cut;
    # the type and chip arrive on different velocities.
    dx,dy=travel(t,'bloom',204,.8,1.)
    e.flood(VELLUM)
    e.im('matrix',2232+dx,460,1352,col=SOOT,rot=-7,alpha=.46)
    x=1065+dx*.33;y=495+.11*dy
    e.im('tooth1',x,y,1355,907,KOBE,rot=-9)
    e.cut(x,y,1249,807,rot=-9)
    e.im('cirrus',x+45,y,1491,col='100d65',hi=KOBE,contrast=1.4)
    e.im('courier',x+85,y,1229,831,VELLUM,rot=-2,alpha=.61)
    e.uncut()
    e.im('seal1',x-361,y-124,778,778,SOOT,rot=-12+(t-204)*.17,alpha=.65)
    e.im('sines',x-757,y-95,1186,581,SOOT,rot=-12,alpha=.79)
    a=times(t,183,229,3.8,4.9,1.44)
    e.im('guilloche',x,y,945,col=VELLUM,alpha=.71)
    e.disk(x,y,833,SOOT)
    floret(e,t,x,y,365+104*a,23-24*a,-28+37*a,47+66*a,1.04)
    e.raise_depth();band(e,t,x,y,442,-13+65*a,19,-7,SOOT,ACID,old('nameIV'),1.03)
    # One word breaks the circle. Its leading edge travels 1,700 px.
    ax=settle(t,199,1776,21,17,.266,.437)+high(t,'bloom',206,.062,2.3)
    bx=settle(t,203,651,15,13,.319,.49)
    left=wind(t,213,230,2.23)*1250
    edgeword(e,old('lightLamp'),878+ax-left,468,1138,320,ACID,SOOT,-5,10)
    edgeword(e,'itup',1373+bx-left*.77,667,557,189,VELLUM,SOOT,-5,9)
    e.box(104,465,115,490,SOOT)
    pr(e,'artistV',103,465,75,ACID,389)
    e.box(305+.26*dx,827,317,148,VELLUM,rot=-9)
    e.im('airtag',305+.26*dx,827,299,133,col=KOBE,rot=-9)
    e.im('postno',1557+dx*.33,767+dy*.11,204,81,VELLUM,rot=-9)
    e.box(1811,541,142,797,VELLUM)
    pr(e,'optics',1811,548,91,SOOT,746)
    e.box(960,61,1920,122,VELLUM)
    e.box(960,1022,1920,115,VELLUM)
    oldCap(e,t,1,204,SOOT,KOBE,VELLUM);baseband(e,t,1,1018,SOOT,VELLUM,KOBE,201)
    ink(e,.23,.081,.022,.04,(x,y))
def match(e,t):
    dt=t-221
    dx,dy=travel(t,'news',230,.54,2.1)
    u=times(t,216,246,5.7,6.,1.37)
    e.flood(SOOT)
    e.im('prior/iris_logo',609,162+dy*.19,842,col=KOBE,alpha=.78)
    deco.musicgrid(e,t,1117,567+dy*.08,1735,VELLUM,KOBE,11,.47)
    e.im('hand',697,778+dy*.47,2131,1421,VELLUM,rot=7,contrast=1.35)
    silverlines(e,t,873+dx*.49,486+dy*.23,588,-14,14+174*u,-1,'track2',ACID,SOOT,.64)
    e.disk(1198,396+dy*.19,539,KOBE)
    e.im('mark1',1198,396+dy*.19,403,col=ACID)
    dial(e,1198,396+dy*.19,754,VELLUM,t*.41)
    e.raise_depth()
    silverlines(e,t,873+dx*.49,486+dy*.23,588,-14,14+174*u,1,'track2',ACID,SOOT,.64)
    e.im('track1',352,454+dy*.83,527,58,VELLUM)
    e.im('jp1',1679,886,184,97,KOBE)
    pr(e,'keystrip',1436,982,780,VELLUM)
    ink(e,.37,.087,.022,.11,(1198,396))
DRAW={'dawn':dawn,'bell':bellTower,'red':red,'palm':palm,'departure':departure,
      'air':air,'spark':spark,'lamps':lamps,'blaze':blaze,'match':match}
