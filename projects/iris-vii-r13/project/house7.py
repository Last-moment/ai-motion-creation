"""From the cost of gratitude to vertigo. F258 is a temporal donor."""
import os as _os
LIFT=min(1.,max(0.,float(_os.getenv('IRIS_INK_LIFT','1'))))
from dispatch6 import *
from enamel7 import jewel,die,crown,relic
from tide7 import el,pin,azimuth
from relay import shaft,carriage,meter,waveguide
import parcels,relay
VERM='f0321d'
def news(e,t):
    # A copper image between two real columns of small type.
    dx,dy=travel(t,'news',253,.66,.21)
    import wind11
    a=times(t,232,272,6.,4.8,1.81)
    e.flood(KOBE)
    import layers
    layers.bed(e,240,t)
    if LIFT:e.flood(KOBE,.9*LIFT)
    el(e,'newspaper',1676,510+dy*.24,1289,SOOT,831,77,alpha=.534*(1.-.95*LIFT))
    for j in range(2):
        px,py=travel(t,'news',251+.67*j,.72-j*.25,3.57-j*1.18)
        ox,oy=wind11.stack(e.f,j)
        px+=ox;py+=oy
        e.box(752+px,584+py,1513,982,VERM if not j else SOOT,rot=-13+j*17)
        el(e,'newspaper',764+px,584+py,1482,VELLUM,962,-13+j*17,alpha=.77)
    rx=881+dx*.73;ry=533+dy*.458
    rx,ry=express.run(240,e.f,rx,ry)
    if e.f>258.30 and express.passage.PATH:
        rx,ry=wind11.newstrack(e.f,express.passage.K[240])
    q=single(t,(224,1.42),(240,1.19),(249,.943),(258,.878),(266,.815),(276,.448))
    r=single(t,(224,13.2),(237,7.86),(246,.86),(256,-1.1),(264,-3.28),(272,-13.21))
    e.news11=Link(rx,ry,r,q)
    with mount(e,e.news11):
        e.box(0,0,1690,1090,VELLUM)
        el(e,'newspaper',0,0,1680,SOOT,1080)
        if LIFT:
            e.box(-638,188,316,384,VELLUM,alpha=LIFT)
            e.box(657,-18,275,376,VELLUM,alpha=LIFT)
        px=25;py=38
        e.cut(px,py,910,729)
        e.im('cirrus',px+dx*.25,py+dy*.14,1343,col=KOBE,hi='ffd6d0',contrast=1.45,dots=4.71,amt=.42)
        pr(e,'bulge',px+17,py,1181,ACID,r=25*a)
        e.disk(px+43,py-41,601,VELLUM)
        e.disk(px+43,py-41,648,SOOT,stroke=2.3)
        e.disk(px+43,py-41,679,ACID,stroke=2.5)
        # At the edge of the picture the balloon physically covers the rule.
        e.uncut()
        bx=px+54+dx*.09;by=py-34+dy*.23
        relic(e,2,bx-7,by+7,664,'f0321d',ang=-7.+11.*a)
        relic(e,2,bx,by,659,SOOT,ang=-7.+11.*a,contrast=1.37)
        e.disk(bx,by,1055,SOOT,h=319,stroke=1.92,rot=-16)
        e.disk(bx,by,1097,ACID,h=335,stroke=2.14,rot=-16)
        e.im('swiftpaper',bx-221+dx*.23,by+91+dy*.118,317,212,SOOT,rot=-19)
        e.im('courier',bx-221+dx*.23,by+91+dy*.118,317,211,VELLUM,rot=-19)
        e.disk(px+309,py-161,121,ACID)
        spark(e,px+309,py-161,96,SOOT,None,-7)
        d=settle(t,251,-1253,18,17,.278,.56,'critical')
        seal(e,2,t,468+d,261,402,VERM,VELLUM,-13.+12.*a,-1,.94,.978)
        e.box(-779,219,207,129,VERM,rot=-10)
        e.im('special',-779,219,176,88,VELLUM,rot=-10)
        if rail.DETAIL:
            el(e,'staves',-321,67,1124,VERM,208,-17,alpha=.58)
            pin(e,206,-142,ACID,VELLUM,1.1)
    S=settle(t-2.14*rail.TRAIL,247,-1110,15,15,.25,.28)
    # Ticket and cut edge share a baseline. Two of the holes fall off as chaff.
    with mount(e,Link(1720,519+.17*dy+S,90,1)):
        e.box(-33,0,862,168,SOOT)
        e.box(-34,-85,882,7.,VERM)
        el(e,'perforator',-153,-15,538,ACID,84)
        txt(e,'press',215,-7,166,VELLUM,42)
        for i in range(28):
            e.disk(30*i-446,81,11,KOBE)
            e.disk(30*i-446,-83,13,KOBE)
        txt(e,'aim',-65,-124,477,VELLUM,49,minor=True)
    runner(e,t,251,1614,942,1614,124,VELLUM,ACID,2.72)
    txt(e,'morning',1706,998+.091*dy,152,ACID,53)
    ink(e,.246,.044,.017,.022,(rx+434,ry+178))
    e.pins[240]=(rx,ry)
    import layers
    layers.face(e,240,t,rx,ry)
def numbers(e,t):
    # The print run on the bill is small. The camera sees the machine and web.
    x=parcels.proofX(t);dx,dy=travel(t,'drum',277,.97,0)
    d=single(e.f,(258,191),(265,109),(272,23),(277,6),(282,-7),(286,-49),(296,-378))
    u=far(t,'drum',285,1.38,3.22)
    a=single(e.f,(249,-.41),(265,.26),(273,.45),(281,.53),(288,1.04),(307,1.73))
    e.flood(VELLUM)
    import layers
    layers.bed(e,265,t)
    e.box(1512,544,953,1695,SOOT,rot=19)
    e.cut(1512,544,937,1694,rot=19)
    el(e,'newspaper',1417+dx*.381,626+dy*.117,1670,ACID,1072,19,alpha=.681)
    e.uncut()
    # The roller bears the actual parent translation. A second reel takes the slack.
    X=x-153
    Y=494+d*.45
    X,Y=express.run(265,e.f,X,Y)
    e.disk(X-73,Y,923,KOBE)
    e.disk(X-73,Y,1019,SOOT,stroke=2.38)
    el(e,'dial360',X-73,Y,987,VERM,r=12+187*a)
    e.disk(X,Y,824,VELLUM)
    el(e,'staves',X+27,Y+10,2337,KOBE,459,-5,alpha=.835)
    if rail.DETAIL:
        e.box(239,105,371,122,VELLUM)
        el(e,'register',239,105,339,SOOT,96)
        pr(e,'ruler2',236+.11*dx,186,346,SOOT,16)
        folio(e,t,1656,145,336,2,270,SOOT,VELLUM,ACID,n=4)
        runner(e,t,269,54,813,689,635,SOOT,KOBE,1.14)
        vacancy(e,t,2,194,590,186,0,VELLUM,SOOT,VERM,0.,1)
        txt(e,'pay',297,1006,411,SOOT,32)
    # A diagonal slide print covers the last bit of emerging paper.
    e.box(X+754,Y+203,1087,261,VERM,rot=-14)
    e.box(X+742,Y+186,1117,263,VELLUM,rot=-14)
    u1=ac.second_press(e.f+5.21)
    u2=ac.second_press(e.f+4.87-1.57*rail.TRAIL)
    with mount(e,Link(X+742,Y+186,-14,1)):
        e.rect(0,0,1098,240,SOOT,stroke=2.67)
        e.cut(0,0,1092,233)
        if STRONG:
            e.im('proof',-42+.27*u1,0,408,83,SOOT)
            e.im('track2',-20+.31*u2,-85,466,27,KOBE)
            el(e,'engraved',-42+.26*u2,89,527,KOBE,21)
        el(e,'perforator',414+.29*u2,16,154,SOOT,74)
        for j in range(12):e.disk(282,j*21-108,9,SOOT)
        e.uncut()
    relic(e,0,X+5,Y+9,866,VERM,ang=-5,alpha=.687)
    relic(e,0,X,Y,864,SOOT,ang=-5,contrast=1.72)
    # The small gear lies on the axle of the woodcut.
    z=X-293;h=Y+84
    from threadtrace import rot
    tx0,ty0=rot(282,0,-14)
    e.taps['press']=[(z,h),(X+41,Y-343),(X+742+tx0,Y+186+ty0),(X+191,Y+461)]
    e.disk(z,h,169,SOOT)
    e.disk(z,h,162,ACID,stroke=2.7)
    pr(e,'etch3',z,h,152,VELLUM,r=61.-291.*a+express.passage.pinion(e.f))
    e.disk(z,h,23,VERM)
    rot=single(e.f,(253,-88),(266,-19),(275,17),(281,22),(289,114),(300,259))
    seal(e,2,t,1651-.19*u,851+.19*dy,367,ACID,VELLUM,rot,-1,.904)
    if rail.DETAIL:
        pin(e,X+41,Y-343,SOOT,VERM,.996)
        azimuth(e,t,272,X+191,Y+461,-6,.901,SOOT,VERM,1.6)
    ink(e,.173,.028,.018,.024,(X,Y))
    e.pins[265]=(X,Y)
    import layers
    layers.face(e,265,t,X,Y)
def folding(e,t):
    u=times(t,283,323,5.8,6.5,1.66)
    dx,dy=travel(t,'drum',303,1.,2.7)
    e.flood(KOBE)
    import layers
    layers.bed(e,290,t)
    e.box(1423+.421*dx,548,914,1357,SOOT)
    e.cut(1423+.421*dx,548,914,1357)
    e.im('matrix',1452+.321*dx,547+dy*.49,1064,col=VELLUM,alpha=.71)
    el(e,'newspaper',1259+.21*dx,526+.13*dy,1744,ACID,1121,-83,alpha=.878)
    for i in range(3):
        z=526+277*i+dy*.178
        e.box(1563+.367*dx+i*211,z,842,167,KOBE,rot=14)
        el(e,'edge',1452+.367*dx+i*211,z,1781,ACID,142,14)
    e.uncut()
    x0=single(e.f,(280,-577),(291,-291),(298,-141),(306,29),(311,279),(317,828),(327,1313))
    cx=932+dx*.187+x0;cy=518+.41*dy
    cx,cy=express.run(290,e.f,cx,cy)
    e.path(218,803,1434,308,1.6,ACID)
    e.box(421,510,1.7,1021,VELLUM)
    chart(e,t,7,408+.211*dx,516,691,VELLUM,SOOT,0,.9)
    v=single(t,(282,-.06),(290,.085),(298,.42),(306,.94),(312,.989),(323,1.))
    b=single(t,(286,0),(296,.06),(303,.38),(311,.902),(320,.987))
    s=single(t,(281,1437),(291,1068),(300,697),(307,526),(320,267))
    paper.folds(e,t,cx,cy,s,2-23*u,13-41*u,37-61*u,INKSET,key(258),.084+.56*sin(v*pi),b,v)

    runner(e,t,309,cx,cy,1753,99,ACID,VELLUM)
    if rail.DETAIL:
        runner(e,t,309,217,327,439,851,ACID,VELLUM,2.16)
        el(e,'register',1589,274,408,VELLUM,138,-6)
        import registration2
        if not registration2.DETAIL:folio(e,t,1688,924,231,2,292,SOOT,VELLUM,KOBE,n=3)
    e.im('post',cx-317+settle(t,307,639,16,14,.25,.56),cy+245,503,col=ACID,rot=-8)
    mill(e,t,2,343,949,481,VELLUM,ACID,301)
    ink(e,.356,.12,.021,.053,(cx,cy))
    e.pins[290]=(cx,cy)
    import layers
    layers.face(e,290,t,cx,cy)
def clock(e,t):
    x,y,r,d=shaft(t)
    u=times(t,308,356,4.05,4.67,1.2)
    a=at(t,307,362)
    ia,ib,it=ac.chair(e.f);act=ac.ACT
    x+=ia*.47*act;y+=ib*.61*act;r+=.57*ac.unwind(e.f)*act
    t2=e.f-4.2*rail.TRAIL
    r2=shaft(local(316,t2))[2]+.57*ac.unwind(t2)*act
    x-=51;y-=6
    x,y=express.run(316,e.f,x,y)
    w=312+345*(1.-a)**4+208*a**5
    e.flood(SOOT)
    import layers
    layers.bed(e,316,t)
    # A tangential belt drives a second, much larger impeller.
    h=settle(t,325,-926,21,14,.237,.58)
    z=settle(t,327,-1140,17,16,.269,.46)
    h+=.31*express.offset(316,e.f-2.68)[0]
    h+=act*ia*.485;z+=act*ac.chair(e.f-2.07*rail.TRAIL)[0]*.41
    x2=1751+.534*h-.293*(x-701);y2=351-.164*z+.623*(y-529)
    e.box(1541,505,1154,1381,KOBE,rot=18)
    e.cut(1541,505,1136,1381,rot=18)
    if express.passage.DESIGN:
        e.box(1582,584,1191,1520,SOOT,rot=18,alpha=.887)
        x2+=153;y2-=253
    e.disk(x2,y2,1274,ACID)
    relic(e,1,x2,y2,1152,SOOT,ang=-r2*.841,contrast=1.67,dots=4.,amt=.724)
    el(e,'dial360',x2,y2,1378,SOOT,r=-r2*.841)
    if express.passage.DESIGN:
        e.box(1569,212,1673,2223,SOOT,alpha=.343)
        e.disk(x2,y2,1372,ACID,stroke=2.4)
    e.uncut()
    for j in [-1,1]:
        # External tangents to two unequal driving wheels.
        D=math.hypot(x2-x,y2-y)
        phi=math.atan2(y2-y,x2-x)+j*math.acos(max(-1.,min(1.,(376-602)/max(1.,D))))
        x1,y1=x+376*cos(phi),y+376*sin(phi)
        x3,y3=x2+602*cos(phi),y2+602*sin(phi)
        thread(e,x1,y1,x3,y3,ACID,8.4)
        thread(e,x1,y1+1,x3,y3+1,SOOT,2.87)
        if rail.DETAIL:
            runner(e,t,325-j*8,x1,y1,x3,y3,VELLUM,ACID,.38+j*.36)
    e.disk(x2,y2,188,SOOT)
    e.im('mark3',x2,y2,148,col=VELLUM,rot=42.-r2*.1)
    e.disk(x2,y2,201,ACID,stroke=2.17)
    el(e,'edge',1181,719+z*.053,2682,SOOT,119,-14,alpha=.812)
    runner(e,t,327,908,873,1847,873,VELLUM,ACID)
    chart(e,t,2,x,y,w*3.14,ACID,KOBE,17,.38 if express.passage.DESIGN else .73)
    chart(e,t,6,x+12,y,617,VELLUM,KOBE,-8,.48)
    dial(e,x,y,w*2.82,VELLUM,r*.21,.79)
    for phase in (-1,1):
        if phase==1:
            with mount(e,Link(1497+h*.43,717+z*.061,-9,1)):
                e.box(3,0,498,189,SOOT)
                e.box(3,-106,498,7.62,VELLUM)
                txt(e,'wheel',-131,1,192,ACID,145)
                txt(e,'turn',97,33,253,VELLUM,57)
                pr(e,'punches',103,-48,238,ACID,25)
        e.raise_depth()
        # The foil follows the actual revolutions down the helix.
        guide0=waveguide(t,r,shaft,306,5.7*rail.TRAIL,w,.42,6.3)
        ringtype(e,x,y,w*1.14,27+43*u+it*.78*act,-21+49*u,phase=r*.603,roll=.58*r,yaw=-38+54*u,
             width=.89,wave=.72,twist=.46,cut=phase,split=.08,speed=-2.34*u,
             fore=SOOT,back=VELLUM,foil='track3',style=1,nr=4.8,holes=56,cam=4.66,wire=True,trail=guide0 if relay.REEL else None)
        if phase<0:
            e.disk(x,y,436,KOBE)
            e.im('guilloche',x,y,877,col=VELLUM,rot=r*.45)
            e.raise_depth()
            foild=dict(x=x,y=y,s=w*.74,cam=4.66,tilt=18-12*u,yaw=21-39*u,turn=16.,
                       roll=r-72,bloom=.61+.42*u,twist=.093,wave=.56,hole=.008,hue=.054)
            silver(e,foild,irid=.27,silk=.132,relief=.67,fil=ACID,particles=65,core=KOBE,hi='fff4ce')
            point=vec(x,y,w*.817,r-47)
            e.path(x,y,*point,1.68,ACID)
            paper.folds(e,t,*point,164-73*u,-31+r,31,34,INKSET,key(258),.043,.98,.98)
    e.raise_depth()
    ribbon_clock=shaft(t-3.87*rail.TRAIL)[2]+act*ac.unwind(e.f-2.71*rail.TRAIL)
    e.flower(part='swoop',x=x+556,y=y+569,s=w*.91,cam=5.55,tilt=27,yaw=3.,turn=-24,
        phase=69+ribbon_clock*.67,runs=1.8,z=.52,wave=1.34,width=.81,twist=.147,style=1,ink=VELLUM,
        rgbx=KOBE,foil='record',printx=(3.5,-1.82*u,1.75,27))
    meter(e,t,161+settle(t,322,472,15,15,.24,.45),152,191,r,VELLUM,SOOT,ACID)
    pr(e,'index2',151,442,167,ACID)
    column(e,3,93,784,61,VELLUM,373)
    el(e,'engraved',1509,974,523,VELLUM,21)
    azimuth(e,t,331,1507,1003,0,1.26,ACID,VELLUM,2.4)
    txt(e,'once',453,972,433,VELLUM,51,minor=True)
    ink(e,.27,.094,.023,.043,(x,y))
    e.taps['gear']=[(x,y),(x2,y2)]
    e.pins[316]=(x,y)
    import layers
    layers.face(e,316,t,x,y)
def punch(e,t):
    # Counter-rotating dies. Fixed rails and independent speed on the type
    # roll make the long lateral move readable in less than one second.
    xoff,yoff=travel(t,'steel',366,1.,1.5)
    import accents as ac
    xoff=ac.mix(xoff,.26*xoff+ac.push(e.f,1.56))
    b=times(t,343,384,6.,4.,2.46)
    x=1397+.197*xoff;y=521+yoff*.27
    x,y=express.run(351,e.f,x,y)
    e.flood(ACID)
    import layers
    layers.bed(e,351,t)
    # The top and bottom plates both gear into the perforated film.
    ax=307+.19*xoff+.412*express.offset(351,e.f-2.88)[0]
    e.disk(ax,319,1025,KOBE)
    e.disk(ax,316,957,VELLUM)
    e.cut(ax,316,916,kind=2)
    e.box(ax,316,917,917,SOOT)
    relic(e,0,ax+14,428+.082*yoff,906,ACID,ang=-12.+b*29,contrast=1.83)
    e.uncut()
    el(e,'dial360',ax,317,949,KOBE,r=111.*b)
    e.disk(ax,318,363,KOBE)
    e.disk(ax,318,342,VELLUM)
    pr(e,'etch2',ax,314,281,SOOT,r=-13+116*b)
    if rail.DETAIL:
        e.box(409,869,698,134,ACID)
        el(e,'register',598,869,238,SOOT,89)
        e.path(249,241,457,868,1.9,SOOT)
    txt(e,'section',242+.061*xoff,868,244,SOOT,107)
    txt(e,'limit',513+.051*xoff,751,392,KOBE,49)
    import instruments
    if rail.DETAIL and not instruments.enabled(e):pr(e,'ruler2',419+.124*xoff,978,586,SOOT,21)
    e.disk(x,y,1553,SOOT)
    e.im('rosette',x,y,1645,col=KOBE,rot=197*b)
    e.raise_depth()
    band(e,t,x,y,691,-327*b,28,-16,VELLUM,KOBE,old('keystrip'),.872)
    band(e,t,x,y,554,210*b,-18,8,ACID,SOOT,'track3',1.237)
    if LIFT:
        # Clearing belongs to the travelling gold stave, not to the
        # wheel. Two narrow shoulders keep the register marks above it.
        for breadth,amount in ((472,.29),(404,.42),(336,.816)):
            e.cut(x+4,852,1562,breadth,rot=-12)
            e.disk(x,y,1244,SOOT,alpha=LIFT*amount)
            e.uncut()
    e.disk(x,y,711,SOOT);e.disk(x,y,644,VELLUM)
    e.im('dial',x,y,816,col=SOOT,rot=113*b)
    if rail.DETAIL and layers.CHASE*layers.DRESS:
        layers.die(e,3,x,y-65,451,(SOOT,KOBE,SOOT,'fe2756'),-58+109*b,.987)
    # A strip enters, leaves a hole and passes on at full speed.
    # The rail is tangent to both rolls and pivots at the perforating die.
    with mount(e,Link(4,669,-4.65,1)):
        e.box(903,0,3166,341,VELLUM)
        e.box(903,0,3166,319,SOOT)
        for j in range(-5,18):
            u=xoff+(j-1)*352
            if u< -298 or u>2251:continue
            e.box(u-92,0,2.2,269,ACID)
            pr(e,'ruler2',u+31,116,215,KOBE,23)
            e.box(u-167,0,13,238,VELLUM)
            for i in (-1,1):
                e.disk(u-167,119*i,35,SOOT)
                e.disk(u-167,119*i,27,VELLUM,stroke=1.8)
            if u<1356:
                e.disk(u,0,216,KOBE)
                e.cut(u,0,208,kind=2)
                if j%3==0:relic(e,1,u,0,293,VELLUM,ang=-39*j+161*b)
                elif j%3==1:vignette(e,0,u,0,249,VELLUM,r=-39*j+116*b)
                else:e.im('swift',u,0,249,col=VELLUM,rot=-26)
                e.uncut()
                e.disk(u,0,166,ACID,stroke=2.87)
                if j%3==2:e.im('mark'+str((j+2)%12),u-75,17,43,col=VELLUM)
            else:
                e.disk(u,0,214,VELLUM)
                e.disk(u,0,192,SOOT,stroke=2.6)
                e.im('postno',u,0,139,col=SOOT)
                cross(e,u,0,251,KOBE,2.,-25.)
            for i in (-1,1):
                e.im('stripes',u,i*132,304,13,VELLUM)
    # The die comes *toward* the platen and stops without springing the gate.
    k=settle(t,362,439,14,17,.335,.57)
    up=wind(t,366,382,2.1)
    e.disk(1356,559+k-253*up,287,KOBE)
    seal(e,3,t,1356,559+k-253*up,266,ACID,SOOT,-27+41*b)
    e.im('code',1018+.173*xoff,770,381,32,VELLUM)
    if rail.DETAIL:el(e,'staves',x,786,1477,ACID,269,-12,alpha=.844)
    e.punch_x=xoff
    if instruments.enabled(e):instruments.perforator(e,t,xoff,ax,y,SOOT,KOBE,VELLUM,ACID)
    ink(e,.33,.031,.022,.08,(x,y))
    e.pins[351]=(x,y)
    import layers
    layers.face(e,351,t,x,y)
def shutter(e,t):
    from math import exp
    a=times(t,375,422,4.8,4.86,1.77)
    dx,dy=travel(t,'paper',395,.71,1.23)
    cx=single(t,(375,-93),(382,347),(390,599),(401,756),(414,1277),(425,2160))
    cy=454+high(t,'paper',395,.95)
    cx,cy=express.run(379,e.f,cx,cy)
    e.flood(VELLUM)
    import layers
    layers.bed(e,379,t)
    # The die cuts the opening of a measuring fan. The negative delays.
    import r4move
    pivot,level=r4move.dial(e.f)
    e.box(1037+.391*dx,level+20,2217,241,KOBE)
    e.cut(1037+.391*dx,level+20,2211,237)
    el(e,'edge',976+dx*.82,level+18,2391,SOOT,196)
    e.uncut()
    e.disk(pivot,level,729,SOOT,stroke=2.13)
    el(e,'dial360',pivot,level,781,SOOT,r=37+204*a)
    e.disk(pivot,level,509,ACID)
    e.cut(pivot,level,494,kind=2)
    e.im('eye',pivot+34,level,1382,871,SOOT,VELLUM,contrast=1.21,dots=3.6,amt=.58)
    e.im('guilloche',pivot,level,688,col=SOOT,rot=-126*a,alpha=.49)
    e.uncut()
    e.disk(pivot,level,201,SOOT)
    e.disk(pivot,level,177,KOBE)
    for j in range(5):
        a1=373*a-67+j*14
        point=vec(pivot,level,479-18*j,a1)
        e.path(pivot,level,*point,8.9 if not j else 1.62,SOOT)
        e.disk(*point,16,SOOT)
    spark(e,pivot,level,137,VELLUM)
    txt(e,'numeral',1416+dx*.085,802,241,SOOT,86)
    e.box(1416+dx*.085,857,265,2.,SOOT)
    runner(e,t,394,264,532,1845,532,SOOT,KOBE)
    tree(e,t,1141+.14*dx,814+dy*.18,312,KOBE,SOOT)
    # The punch first carries the folded wing. The hinge opens into the
    # departing direction *after* it leaves the sockets of the blue rail.
    from score import carry
    w=e.f
    s=carry(w,((369,75.,0),(375,105.,9.5),(379,186.,32.),(383,347.,41.),
               (387,461.,13.),(392,462.,-8.),(398,394.,-11.),(412,278.,-6.),(426,186.,-7.)))
    angle=carry(w,((369,-195.,0),(379,-159.,4.),(382,-133.,13.),(386,-60.,18.),
                   (390,-19.,3.),(398,-15.,-.08),(422,-18.,0.)))
    pitch=carry(w,((371,70.,0.),(381,62.,-1.),(386,31.,-7.),(392,15.,-1.),(421,-13.,-.4)))
    paper.swift(e,t,cx,cy+32,s,angle,pitch,31-23*a,('0a0911',VELLUM,'eb422b',ACID))
    if t>=390:
        c=glide(t,390,399)*(1.-wind(t,404,417,2.37))
        import registration2
        if registration2.FAULTS:
            tx.sweep(e,cx,cy,INKSET,a)
        else:tx.comb(e,t,656+dx*.223,514,1305,834,INKSET,47,3.81,1.32*a,c*.989)
        if c>.04:
            e.disk(cx,cy,414,SOOT,alpha=c)
            e.im('swift',cx,cy,331,col=VELLUM,rot=-14,alpha=c)
            band(e,t,cx,cy,201,-136*a,43,-21,SOOT,ACID,'track3',.8)
    if express.passage.JOIN:
        from margins3 import rise
        d3=1.-rise((e.f-410.58)/1.87)
        if d3>.03:spark(e,cx+101,cy-81,89*d3,ACID,KOBE)
    else:spark(e,cx+101,cy-81,89,ACID,KOBE)
    txt(e,'once',1392+.089*dx,915,481,SOOT,51)
    if express.passage.DESIGN:
        import margins3
        margins3.strip(e,t,379,SOOT,VELLUM,ACID)
    else:
        folio(e,t,371,961,497,3,389,SOOT,VELLUM,ACID,0,6)
    column(e,3,105,647,49,SOOT,333)
    ink(e,.319,.067,.019,.063,(cx,cy))
    e.pins[379]=(cx,cy)
    import layers
    layers.face(e,379,t,cx,cy)
def ribbon(e,t):
    x,y,r,d=carriage(t)
    u=(r-102)/373
    import reink
    b,p,c,g=(VELLUM,SOOT,KOBE,ACID) if not reink.side(e,e.f>=427.5) else (KOBE,VELLUM,SOOT,ACID)
    e.flood(b)
    import layers
    layers.bed(e,414,t)
    # Outside two hard horizontal edges, a sentence transcribes the spin.
    core=single(e.f,(403,1293),(414,527),(421,263),(429,198),(437,386),(450,955))
    e.box(954,531,2011,core*2+13,p)
    e.cut(954,531,2011,core*2)
    e.flood(c)
    e.im('etching',1176+.23*(x-950),532,1732,col=b,rot=-47,alpha=.322)
    el(e,'staves',1824-1775*u,537,3003,g,693,-5,alpha=.964)
    # A latent astronomical chart is hidden behind the ring, revealed by the carriage.
    xx=2012-628*u
    e.disk(xx,543,765,b)
    el(e,'dial360',xx,543,953,p,r=-r*.44)
    e.mask('swiftpaper',xx,537,829,553,rot=-23)
    e.im('cirrus',xx,539,1265,col=p,hi=g,contrast=1.6)
    e.unmask()
    e.im('swift',xx,537,829,553,p,rot=-23)
    e.uncut()
    m=974+far(t,'paper',423,.423)
    el(e,'edge',m,517,3031,b,165,0,alpha=.438)
    if rail.DETAIL:
        el(e,'edge',299+.056*(x-961),116,471,p,51)
        pr(e,'etch5',172,207,76,p,r=-47+24*u)
        pr(e,'etch3',261,207,76,p,r=31-47*u)
    if rail.DETAIL:
        azimuth(e,t,421,943,190,0,1.,p,g,1.2)
        thread(e,192,302,1698,302,p,2.,17)
        runner(e,t,430,1741,871,807,871,p,g,.78)
    e.raise_depth()
    s=548+122*u
    q=waveguide(t,r,carriage,406,5.7*rail.TRAIL,s,.32,-11.)
    for phase in (-1,1):
        e.raise_depth()
        ringtype(e,x,y,s,-37.+93*u,turn=-21+31*u,phase=36+r*.68,roll=r*1.04,yaw=27-48*u,
              width=1.29,wave=1.35,twist=.51,cut=phase,split=.03,speed=-u*1.84,
              fore=p,back=g,foil='track3',style=1,nr=5.3,holes=64,cam=4.18,wire=True,trail=q if relay.REEL else None)
        if phase<0:
            e.raise_depth()
            e.im('rosette',x,y,1002,col=p,rot=23+u*81)
            e.disk(x,y,338,p)
            e.disk(x,y,301,c)
            if express.passage.RAY and e.f<426.2:
                from continuity3 import wick
                wick(e,e.f,x,y,r,g,b)
            else:sparkle(e,x,y,249,g,342,r*.23)
            # Disassembled folds share the spindle's translation.
            for j in range(4):
                a1=r*.85+90*j
                xx,yy=vec(x,y,241+64*u,a1)
                paper.folds(e,t,xx,yy,149-34*u,r*.781+90*j,47,21,INKSET,key(258),.121,.774,.934)
    e.raise_depth()
    import instruments
    if instruments.enabled(e):
        # Two departing pieces cross the gate on separate shafts. Keep
        # overscan so neither disappears in a single visible step.
        shift=instruments.fire(e.f,435.32,1.71)
        slow=instruments.fire(e.f,436.42,2.01)
        if express.passage.DESIGN:
            import margins3
            margins3.strip(e,t,414,p,b,g)
        else:
            if shift<.995:
                folio(e,t,1635+675*shift,166,359,3,419,p,b,g,n=5)
        if slow<.995:cap(e,3,1404+1178*slow,928,861,p)
    elif e.f<436.5:
        folio(e,t,1635,166,359,3,419,p,b,g,n=5)
        cap(e,3,1404,928,861,p)
    pr(e,'swingGauge',443,940,585,p,135)
    ink(e,.29,.075,.019,.037,(x,y))
    e.taps['tape']=[(x,y),(2012-628*u,543),(x,531-core),(x,531+core)]
    e.pins[414]=(x,y)
    import layers
    layers.face(e,414,t,x,y)
def ice(e,t):
    x=1223+far(t,'constellate',452,.39);y=509+high(t,'constellate',455,.41)
    x,y=express.run(443,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,443,t)
    a=single(t,(434,-338),(445,-119),(452,-20),(458,49),(468,263),(477,1267))
    # Ice forms first on the lower border then breaks away with the rising cloud.
    xx=618+.27*a;yy=y-359
    e.box(xx,yy,827,1694,KOBE,rot=21)
    e.cut(xx,yy,805,1667,rot=21)
    el(e,'bathymetry',xx,yy,1034,ACID,r=-26,alpha=.88)
    e.im('cirrus',xx-.62*a,yy+52,1649,col=SOOT,hi=KOBE,rot=-27)
    e.uncut()
    relic(e,3,xx,yy,765,VELLUM,ang=-18+1.002*(t-450),contrast=1.57)
    relic(e,3,xx+3,yy,481,ACID,ang=12-1.061*(t-450),contrast=1.41)
    sparkle(e,xx,yy,196,VELLUM,212,-12)
    e.disk(xx,yy,835,VELLUM,stroke=2.1)
    with mount(e,Link(209,751+.39*a,0,.91)):
        txt(e,'flake',0,0,134,VELLUM,137)
        pr(e,'ruler2',6,99,226,VELLUM,32)
    if rail.DETAIL:
        pin(e,276,529,VELLUM,ACID,.73)
        el(e,'staves',897,367+.56*a,2197,ACID,513,-14)
    e.cut(x,y,879,812,rot=21)
    e.im('cirrus',x-143,y,2049,col=KOBE,hi=VELLUM,contrast=1.62,lift=-.07)
    e.im('flake',x,y,1374,col=SOOT,rot=46+.99*(t-448))
    e.uncut()
    chart(e,t,2,x,y,1181,VELLUM,SOOT,-12,.882)
    e.im('flake',x,y,572,col=VELLUM,rot=15+(t-448)*1.7)
    spark(e,x,y,119,ACID,SOOT)
    sky(e,t,41,145,VELLUM,ACID,x,y,1,op=.83,size=1.1,long=1.41)
    column(e,4,1774,369,47,ACID,425)
    if express.passage.DESIGN:
        # One exchange plate: a dark sky just wide enough for the snow address.
        # The free end of the ruler dies before the shell.
        Y=955+.094*a
        e.box(342,Y-14,545,134,'0a1940',alpha=.913)
        e.box(71,Y-14,5,134,ACID)
        runner(e,t,451,99,Y-52,542,Y-52,VELLUM,ACID,.53)
        txt(e,'winter',341,Y,477,VELLUM,40,minor=True)
        pr(e,'vernier',293,Y+36,371,ACID,12)
        pin(e,552,Y-38,VELLUM,ACID,.67)
    else:
        runner(e,t,451,81,907,1673,907,VELLUM,ACID,1.97)
        txt(e,'winter',447+.36*a,957,722,VELLUM,61,minor=True)
        mill(e,t,4,1329,975,663,VELLUM,ACID,450)
    ink(e,.17,.037,.019,.051,(x,y))
    e.pins[443]=(x,y)
    import layers
    layers.face(e,443,t,x,y)
DRAW=dict(news=news,numbers=numbers,folding=folding,clock=clock,punch=punch,shutter=shutter,ribbon=ribbon,ice=ice)

import express
