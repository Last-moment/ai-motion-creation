"""The eye in the mane passes behind the crown, the mountain and the falling seed."""
from enamel7 import jewel,die,crown,relic,solar
from tide7 import el,azimuth,pin
from dispatch6 import *
from opticsbench import coat,achene,tinder
import afterdark,elemental
from afterdark import VOID,RUBY,AZ,GOLD
def crest(e,t):
    dx,dy=travel(t,'wall',828,1.,1.38)
    u=times(t,809,845,4.3,4.1,1.21)
    e.flood(SOOT)
    import layers
    layers.bed(e,819,t)
    ox,oy=express.collet(819,e.f,t)
    w=2224
    x,y=ox-.199*w,oy+.287*w/1.5
    # A dark cut beneath a fan of cooler flame, before the vermilion stock.
    e.box(352,545,844,1327,KOBE,rot=-17)
    e.cut(372,545,877,1334,rot=-17)
    e.im('guilloche',673+dx*.421,691+.628*dy,1833,col=SOOT,rot=8.+31*u)
    e.uncut()
    tinder(e,t,1211+dx*.279,1179+.339*dy,1089,1287,1.12,(KOBE,'156fab',VELLUM),-.23,.52-.481*u)
    e.im('mane',x,y,w,w/1.5,'071229',contrast=1.796,alpha=.93)
    tx.veins(e,t,'mane',x,y,w,w/1.5,0,('bdfde9',SOOT,'f3d393','32c3ed'),
             .805-.744*u,1,1.23,.904,bands=217.)
    ox=x+.199*w;oy=y-.287*w/1.5
    e.disk(ox,oy,121,SOOT)
    spark(e,ox,oy,74,'ffd33a',SOOT,0)
    if rail.DETAIL:
        el(e,'staves',ox-521,oy,2055,SOOT,133,-15,alpha=.96)
        e.disk(ox,oy,265,ACID,stroke=2.2)
        e.disk(ox,oy,294,ACID,stroke=1.41)
        pr(e,'vernier',ox+291,oy,413,ACID,22,-17)
        for j in range(3):
            xx=ox+94+j*126
            thread(e,xx,oy+6,xx-86,oy-141,'64f5ff',1.81,8)
        azimuth(e,t,812,242,489,-69.,.932,VELLUM,KOBE,1.28)
    thread(e,887,123,ox-43,oy,'40dfec',1.31,16)
    if express.passage.DESIGN:
        import margins3
        margins3.lion(e,t)
    else:
        folio(e,t,365,953,468,7,812,SOOT,ACID,VELLUM,n=5)
    column(e,8,1807,818,43,VELLUM,257)
    ink(e,.27,.077,.022,.081,(ox,oy))
    e.pins[819]=(ox,oy)
    import layers
    layers.face(e,819,t,ox,oy)
def roar(e,t):
    dx,dy=travel(t,'mane',847,1.,1.44)
    u=times(t,825,870,5.,4.7,1.49)
    cx,cy=express.collet(835,e.f,t)
    s=single(t,(819,5681),(832,3936),(841,3319),(855,2581),(865,2393),(872,2278))
    x=cx-.199*s;y=cy+.287*s/1.5
    e.flood(ACID)
    import layers
    layers.bed(e,835,t)
    e.box(1686,538,841,1159,KOBE)
    chart(e,t,3,1674+dx*.127,499,1137,ACID,VELLUM,0,.73)
    # Yellow paper, with vermilion leaking into the trailing outline.
    e.im('mane',x+27,y+6,s,s/1.5,KOBE,contrast=1.27)
    e.im('mane',x,y,s,s/1.5,SOOT,contrast=1.49)
    tx.veins(e,t,'mane',x,y,s,s/1.5,0,(SOOT,VELLUM,'f51c0c','efb437'),.517-.504*u,.91,1.121,.73,True,bands=258.)
    d=47*s/2207
    spark(e,cx,cy,d*.863,'79f5ff',SOOT)
    signal(e,t,cx,cy,161,SOOT,ACID,1.57)
    # An engraved figure of Leo is stretched between the tear duct and the
    # lower right corner. Now the crown has a measured point to aim at.
    if rail.DETAIL:pr(e,'keystrip',1705+.083*dx,112,341,VELLUM,35)
    e.box(1764+.113*dx,859,83,363,ACID)
    column(e,8,1764+.113*dx,841,57,SOOT,298)
    a=settle(t,840,-1118,16,15,.222,.327)
    leo(e,t,cx,cy,1.03,'c9fbff',SOOT)
    if rail.DETAIL:
        xx=408+.089*dx+.571*a
        yy=796+.181*dy
        if express.passage.DESIGN:
            with mount(e,Link(xx-48,yy+78,-7,.87)):
                # A single gold address, with three teeth cut from the lower edge.
                e.box(74,21,539,131,SOOT)
                e.box(74,-38,528,3.2,ACID)
                txt(e,'lioneye',139,25,286,ACID,68)
                e.im('mark8',-102,17,91,col=ACID)
                runner(e,t,841,-157,108,246,108,ACID,'b1f8ff',1.29)
                e.box(-52,20,1.9,84,ACID)
                for j in range(3):e.disk(273+j*24,85,11,ACID)
        else:
            with mount(e,Link(xx,yy,-7,1.)):
                # A signet rides where the strands part.
                e.disk(0,0,371,SOOT)
                el(e,'dial360',0,0,385,ACID,r=23-64*u)
                solar(e,1,3,-13,166,ACID,ang=-13)
                pin(e,174,-85,'b1f8ff',ACID)
                e.box(193,153,514,99,SOOT)
                txt(e,'lioneye',166,158,309,ACID,74)
                el(e,'edge',482,-81,665,SOOT,53,-21)
                runner(e,t,841,151,0,752,-384,SOOT,'b1f8ff',1.29)
    if not express.passage.DESIGN:mill(e,t,8,1401,985,548,VELLUM,SOOT,838)
    if express.passage.DESIGN:
        # Two tiny pin marks follow the earlier medals instead of a crown repeated four times.
        import margins3
        for j in (0,1):
            m=margins3.lift((e.f-834-j*.89)/6.9)
            margins3.punch(e,128+82*j,128+dy*.38,-7,66,m,SOOT,ACID,VELLUM,16+j)
    else:
        folio(e,t,288+.244*dx,128+dy*.64,326,8,836,SOOT,ACID,VELLUM,n=4)
    ink(e,.206,.043,.019,.032,(cx,cy))
    e.pins[835]=(cx,cy)
    import layers
    layers.face(e,835,t,cx,cy)
def leo(e,t,x,y,k,c,b):
    if not rail.DETAIL:return
    points=[(0,0),(121,37),(193,-56),(259,-62),(293,5),(253,89),(98,196),(304,246),(255,321),(321,402),(388,381),(397,338)]
    for i in range(1,len(points)):
        x0,y0=points[i-1];x1,y1=points[i]
        # Nodes are anchored to the same physical point. Only the tracer is delayed.
        thread(e,x+x0*k,y+y0*k,x+x1*k,y+y1*k,c,1.87)
        e.disk(x+x1*k,y+y1*k,7 if i%3 else 14,c)
        if i%3==0:e.disk(x+x1*k,y+y1*k,29,b,stroke=2.2)
    v=((t*.0773)%1)*(len(points)-1)
    i=int(v);xx,yy=points[i];a1,a2=points[i+1]
    spark(e,x+k*lerp(xx,a1,v-i),y+k*lerp(yy,a2,v-i),26,c,b)
def king(e,t):
    # The lion has left the tiny counter of the O. A 900-unit medallion
    # and its two coronas carry the picture through the red stock.
    dx,dy=travel(t,'roar',878,.94,1.627)
    u=times(t,854,900,4.1,6.,1.86)
    from math import erfc
    dx0=settle(t,868,1338,19,16,.232,.441)
    dx0+=express.K*(28.3*erfc((e.f-872.)/5.3)-dx0)
    x=938+dx*.314+dx0;y=529+dy*.216
    x,y=express.run(864,e.f,x,y)
    r=single(e.f,(853,61),(866,5),(876,-3),(889,-14),(899,-23))
    w=single(e.f,(852,1688),(864,1154),(872,913),(881,903),(889,775),(896,554))
    e.flood(KOBE)
    import layers
    layers.bed(e,864,t)
    if rail.DETAIL:
        # Two flanks are different magnifications of the anatomy.
        e.cut(312+.19*dx,551,426,946)
        e.im('mane',614+.721*dx,546,2061,col=SOOT,rot=-12,contrast=1.44,dots=6.31,amt=.562)
        e.uncut()
        e.cut(1687+.157*dx,464,320,886)
        el(e,'sky_king',1774,408,1228,VELLUM,r=12+23*u)
        solar(e,1,1651+.234*dx,378,852,SOOT,ang=11)
        e.uncut()
        e.box(119,534,2.31,943,ACID)
        e.box(1795,475,1.53,851,ACID)
    e.disk(x,y,w*1.14,SOOT)
    el(e,'dial360',x,y,w*1.182,ACID,r=143*u-41)
    e.disk(x,y,w*.963,ACID)
    e.disk(x,y,w*.924,'e1321e',stroke=2.1)
    el(e,'sky_king',x,y,w*.901,KOBE,r=77-21*u,alpha=.66)
    e.disk(x,y,w*1.672,VELLUM,h=w*.46,stroke=1.83,rot=-13)
    e.disk(x,y,w*1.702,SOOT,h=w*.471,stroke=1.62,rot=-13)
    # Silver on vermilion, with a single cold eye.
    solar(e,0,x-11,y+41,w,VELLUM,ang=r,contrast=1.71)
    solar(e,0,x,y+31,w,SOOT,ang=r,contrast=1.47)
    # The star on the print lies just above the pupil.
    ox=x+w*(.153*cos(radians(r))+.395*sin(radians(r)))
    oy=y+31+w*(.153*sin(radians(r))-.395*cos(radians(r)))
    e.disk(ox,oy,46,SOOT)
    spark(e,ox,oy,45,'85ffff')
    Y=234+settle(e.f-2.13*rail.TRAIL,870,-935,19,14,.26,.401)
    X=1472+.293*dx
    solar(e,1,X-5,Y+4,263,SOOT,ang=17-13*u,contrast=1.53)
    solar(e,1,X,Y,260,VELLUM,ang=17-13*u,contrast=1.45)
    thread(e,X,Y+105,ox,oy,'fff5df',1.54,12)
    if rail.DETAIL:
        leo(e,t,ox,oy,1.18,'94ffff',KOBE)
        # The small upright cartouche hangs on the line of the first constellation.
        with mount(e,Link(264,819,-9,.868)):
            e.box(0,-9,489,204,SOOT)
            e.box(0,-11,472,189,KOBE)
            txt(e,'gold',0,8,229,VELLUM,87)
            txt(e,'crown',0,-70,251,ACID,25)
            pr(e,'etch5',176,4,63,ACID,r=17*u)
            pr(e,'etch5',-176,4,63,ACID,r=-17*u)
            thread(e,0,97,0,155,VELLUM,2.3)
        el(e,'engraved',316,977,433,VELLUM,17)
        azimuth(e,e.f,878,315,1011,0,1.016,ACID,SOOT)
        txt(e,'mane',1617,701,196,ACID,58,minor=True)
        folio(e,t,1624,965,272,8,861,SOOT,KOBE,ACID,n=4)
        azimuth(e,t,873,1565,858,0,1.04,ACID,'b6ffff')
        pr(e,'ruler2',296,187,341,VELLUM,42)
        leo(e,t,211,348,.293,VELLUM,SOOT)
    ink(e,.177,.041,.018,.021,(x,y))
    e.pins[864]=(ox,oy)
    import layers
    layers.face(e,864,t,ox,oy)
def pupil(e,t):
    dx,dy=travel(t,'glass',901,1.,1.47)
    e.flood(ACID)
    import layers
    layers.bed(e,894,t)
    u=times(t,889,916,5.7,4.1,1.5)
    x=951+.349*dx;y=517+.416*dy
    x,y=express.run(894,e.f,x,y)
    # The eye leaves the rim and rounds the turn after the change in scale.
    x+=express.K*(single(e.f,(890,757),(893,591),(895.14,536),(897,598),(901,989),(904,1118),(907,1227),(912,1558))-x)
    y+=express.K*(single(e.f,(890,248),(893,324),(896,389),(901,542),(905,598),(907,642),(912,825))-y)
    if express.K==1.:x,y=express.passage.on_rail(894,e.f,x,y)
    w=8511.
    e.im('mane',x-.199*w,y+.287*w/1.5,w,w/1.5,SOOT,contrast=1.48)
    e.disk(x,y,552,SOOT)
    e.im('dial',x,y,679,col=VELLUM,rot=23+111*u)
    e.im('rosette',x,y,449,col=KOBE,rot=-43*u)
    e.disk(x,y,307,'095696');e.disk(x,y,241,SOOT)
    e.im('mark9',x,y,146,col='a2ffff',rot=49*u)
    spark(e,x+49,y-41,68,'c2ffff',None,15)
    if express.passage.UI:
        runner(e,t,896,x+49,y-41,1405,239,VELLUM,'bcffff',1.8)
    else:runner(e,t,896,x+49,y-41,1585,164,VELLUM,'bcffff',1.8)
    if rail.DETAIL:
        e.disk(x,y,613,VELLUM,stroke=1.7)
        solar(e,1,x+292,y-246,161,VELLUM,ang=-17+u*7)
        el(e,'staves',x,y+1,2122,'78f9ff',129,-12,alpha=.63)
        e.box(1603,168,394,84,SOOT)
        pr(e,'etch4',1460,165,63,VELLUM)
        txt(e,'flint',1650,169,221,'caffff',61)
        azimuth(e,t,897,1622,239,0,.981,SOOT,'78f9ff')
    ink(e,.222,.054,.018,.093,(x,y))
    e.pins[894]=(x,y)
    import layers
    layers.face(e,894,t,x,y)
DRAW=dict(crest=crest,roar=roar,regal=king,pupil=pupil)
def lenscut(e,t):
    dx,dy=travel(t,'glass',925,1.,1.17)
    u=times(t,900,954,5.03,6.92,1.71)
    hx,hy,hr=ac.icecross(e.f)
    x=1039+dx*.249+hx*.794*ac.ACT;y=507+.315*dy+hy*.69*ac.ACT
    x,y=express.run(908,e.f,x,y)
    import reink
    b,p,q,g=(SOOT,VELLUM,ACID,KOBE) if not reink.side(e,e.f>=920.5) else (VELLUM,SOOT,KOBE,ACID)
    e.flood(b)
    import layers
    layers.bed(e,908,t)
    # From the left the old gold is only visible through one clear seam.
    # The crest fractures into a comb of spectral rays. The two stocks
    # register differently, leaving several small vertical creases.
    e.box(713,527,961,1732,q,rot=-23)
    e.cut(712,521,952,1721,rot=-23)
    e.im('cirrus',x+.45*dx,y+.37*dy,2247,col=KOBE,hi=VELLUM,contrast=1.46)
    vignette(e,6,x-362,y+157,1718,SOOT,r=-17+22*u,alpha=.94)
    e.uncut()
    e.box(1271,512,52,1762,p,rot=-23)
    e.box(1321,513,8,1732,g,rot=-23)
    chart(e,t,1,1035+.11*dx,539,1642,p,q,0,.492)
    el(e,'staves',x-163,y-31,2771,q,621,27,alpha=.934)
    if rail.DETAIL:
        el(e,'dial360',x-97,y,1064,g,r=31-49*u)
        runner(e,t,916,329,504,1681,166,p,q,.93)
        e.disk(x,y,1349,p,h=643,rot=14,stroke=1.89)
    coat(e,t,2,x+22,y+101,1281,1229,(p,b,'1252d9','69e5f6'),t*.21,-11,.76)
    tx.lens(e,t,x,y,1432,1198,(p,b,q,g),877,u,.272,.294,.021,68)
    # Cold ray planes are occluded by a moving cut of the previous frame.
    e.disk(x,y,883,'081841')
    el(e,'sky_light',x,y,1082,ACID,r=-62+43*u,alpha=.783)
    e.disk(x,y,964,q,stroke=2.34)
    e.disk(x,y,827,'05216a')
    e.raise_depth()
    s=single(t,(898,1476),(909,751),(923,423),(940,352),(953,273))
    paper.window(e,t,x,y,s,-8.+48*u+hr*.87*ac.ACT,37-67*u,51-87*u,INKSET,key(877),n=11,drift=-.143+.34*u,room=.967,spread=wind(e.f,928,944,2.37)*1.55*ac.ACT)
    e.raise_depth()
    coat(e,t,3,x,y,1208,1177,(b,p,q,g),2.9*u,0,.718)
    runner(e,e.f,915,x-711,y+175,x+684,y-177,q,g,2.74)
    e.im('guilloche',x,y,902,215,ACID,rot=-14,alpha=.583)
    p0=single(e.f,(906,198),(914,146),(924,78),(933,11),(945,-136))
    xx=x+441*cos(radians(p0));yy=y+428*sin(radians(p0))
    spark(e,xx,yy,69,VELLUM,ACID)
    # Cold spot varnish and solid letter are registered in the margin.
    off=ac.mix(settle(t,917,-1084,17,14,.221,.459),settle(e.f,919,-1243,18,16.8,.208,.592))
    off-=ac.ACT*wind(e.f,935,952,2.33)*1472
    tx0=391+.74*off+.031*dx
    # A fine slit of the glass passes in front of the new corner mark.
    with mount(e,Link(tx0,832,-5,1)):
        e.box(3,0,573,174,b)
        e.box(3,-91,576,4.,q)
        txt(e,'prism',-14,-23,451,p,94)
        thread(e,-278,29,281,29,p,1.6,18)
        txt(e,'cry',-187,68,121,q,49)
        txt(e,'flint',155,68,121,p,29,minor=True)
    if rail.DETAIL:
        for j in range(3):
            kx=1617+40*j;ky=513+156*j
            e.disk(kx,ky,169,q)
            e.disk(kx,ky,158,b)
            e.im('mark'+str(j+7),kx,ky,97,col=p,rot=-3.+14.*j)
            thread(e,kx-95,ky,kx-151,ky,p,1.49,7)
        azimuth(e,t,917,1569,947,0,1.12,p,q,2.2)
    folio(e,t,291+.081*dx,151,356,9,914,p,b,g,n=5)
    azimuth(e,e.f,925,384,999,0,1.2,p,q,2.15)
    column(e,9,1847,249,55,p,298)
    signal(e,t,x,y,327,p,g,1.53)
    ink(e,.232,.088,.018,.069,(x,y))
    e.taps["flare"]=[(xx,yy)]
    e.pins[908]=(x,y)
    import layers
    layers.face(e,908,t,x,y)
def lightbox(e,t):
    dx,dy=travel(t,'edge',958,.93,2.2)
    q=times(t,938,975,5.71,6.7,1.76)
    x=873+dx*.238;y=529+.29*dy
    x,y=express.run(945,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,945,t)
    # A printed coastline viewed through a faceted original negative.
    e.im('guilloche',x,y,1953,col=KOBE,rot=-13+27*q)
    tx.lens(e,t,x,y,2312,1569,INKSET,14,q,.32,.176,.027,27)
    w=single(t,(929,283),(946,685),(958,1072),(977,1917))
    paper.window(e,t,x,y,w,-23+8*q,-33+22*q,-59+63*q,INKSET,key(14),
                 n=9,drift=-.074+.32*q,room=1.)
    e.raise_depth()
    rad=single(t,(932,147),(941,297),(955,609),(966,864),(978,1471))
    e.disk(x,y,rad+44,SOOT)
    e.cut(x,y,rad,rad,kind=2)
    e.im('cirrus',x+.239*dx,y-.091*dy,1583,col='1a4972',hi=VELLUM,contrast=1.14)
    skyline(e,x-326+dx*.44,y+.235*rad+dy*.13,1856,SOOT,dots=3)
    h=single(t,(939,2),(951,67),(965,135),(979,583))
    # Carry the precise slot from the opening frame in a second exposure.
    if inkflight.WRAP and key(14) in e.texs:
        e.cut(x,y,rad*.876,h)
        e.im(key(14),x,y-rad*.043,1.26*rad,.70875*rad,VELLUM,src=7)
    e.uncut()
    e.disk(x,y,rad+24,ACID,stroke=1.6)
    dial(e,x,y,rad+72,VELLUM,62*q)
    # One optical instrument sights the original sky strip.
    xx=1589+.126*dx;yy=713+.112*dy
    solar(e,3,xx+7,yy+7,-499,SOOT,ang=-7+21*q)
    solar(e,3,xx,yy,-493,VELLUM,ang=-7+21*q)
    e.disk(xx,yy,602,ACID,stroke=1.82)
    e.disk(xx,yy,656,VELLUM,stroke=1.42)
    runner(e,t,953,x+71,y-39,xx-155,yy-106,ACID,VELLUM,1.07)
    if rail.DETAIL:
        thread(e,xx-61,yy-146,xx-61,114,VELLUM,1.4,8)
        pin(e,xx-61,114,VELLUM,ACID,.852)
        el(e,'sky_light',xx-33,144,311,ACID,r=13+q*45,alpha=.646)
    azimuth(e,t,958,375,831,0,1.16,VELLUM,ACID,1.53)
    e.box(386,916,601,78,SOOT)
    el(e,'engraved',386,911,524,VELLUM,19)
    pr(e,'ruler2',386,937,523,ACID,17)
    if rail.DETAIL:
        import registration2
        if registration2.DETAIL and rail.DETAIL:
            import vignettes2
            vignettes2.index(e,945,287+.092*dx,142,255,66,VELLUM,ACID)
        else:el(e,'watersteps',287+.092*dx,142,255,VELLUM,66)
    runner(e,t,950,119,213,716,213,VELLUM,ACID,1.77)
    ink(e,.287,.078,.023,.101,(x,y))
    e.pins[945]=(x,y)
    import layers
    layers.face(e,945,t,x,y)
def shatter(e,t):
    u=times(t,965,991,4.05,3.91,1.22)
    dx,dy=travel(t,'edge',974,1.,.41)
    e.flood(SOOT)
    import layers
    layers.bed(e,970,t)
    x=859+dx*.378;y=578+.326*dy
    x,y=express.run(970,e.f,x,y)
    el(e,'staves',x,y,2636,KOBE,991,-12,alpha=.947)
    e.disk(x,y,2029,ACID,h=521,rot=-9,stroke=2.48)
    tx.lens(e,t,x,y,2473,1677,INKSET,14,u,.68,.293,.02,71)
    e.im('dial',x,y,1289,col=ACID,rot=11+91*u)
    paper.window(e,t,x,y,684,-32+81*u,33,-21+78*u,INKSET,key(14),
                 n=9,drift=.14,room=1.,spread=at(t,968,985)**1.62*1.43,melt=at(t,975,987))
    e.raise_depth()
    size=single(t,(968,26),(972,78),(977,483),(983,1726))
    if not express.passage.RAY or e.f>=972.0:
        e.box(x,y,size,49,SOOT)
        e.box(x,y-28,size,2.1,ACID)
        e.box(x,y+28,size,2.1,ACID)
    if not express.passage.RAY or e.f>=972.72:
        spark(e,x,y,76,VELLUM,SOOT)
    runner(e,t,973,x-1137,y+181,x+1111,y-177,ACID,VELLUM,.68,1.34)
    pin(e,x+93,y-27,VELLUM,KOBE)
    txt(e,'flint',1561+dx*.14,784,248,VELLUM,68)
    folio(e,t,322,240,389,9,972,ACID,KOBE,SOOT,n=4)
    ink(e,.286,.068,.019,.117,(x,y))
    e.pins[970]=(x,y)
    import layers
    layers.face(e,970,t,x,y)
DRAW.update(split=lenscut,flight=lightbox,shards=shatter)
def reprise(e,t):
    dx,dy=travel(t,'reprise',995,.96,2.13)
    k=times(t,976,1023,4.56,4.82,1.05)
    e.flood(VELLUM)
    import layers
    layers.bed(e,982,t)
    x=1217+.196*dx;y=483+.249*dy
    x,y=express.run(982,e.f,x,y)
    h=single(e.f,(972,12),(982,39),(990,137),(998,271),(1004,363),(1012,871),(1020,1571))
    left=151+.111*dx;right=1854-.024*dx
    w=right-left;cx=(left+right)*.5
    # A reversed dark notch in the pale page; past light still travels
    # on the positive. The crossing is wider than its typographic shadow.
    e.box(cx,y,w,h,SOOT)
    e.cut(cx,y,w,h)
    if inkflight.WRAP and key(14) in e.texs:
        e.im(key(14),x+363,y-61,2051,1154,VELLUM,src=7)
    e.im('sines',1121+dx*.738,y+111,2238,545,ACID,alpha=.529)
    e.uncut()
    e.box(cx,y-.5*h-8,w,1.76,SOOT)
    e.box(cx,y+.5*h+8,w,1.76,SOOT)
    # Fine bars remain attached to a single opening.
    d=single(e.f,(973,50),(983,105),(993,281),(1002,457),(1013,1242))
    dial(e,x,y,d*1.16,SOOT,19-39.*k)
    e.disk(x,y,d,SOOT)
    coat(e,t,0,x,y,d*.983,d*.983,(SOOT,VELLUM,ACID,KOBE),-4.7*k,-6,.91,'eye',(.283,.183,.437,.653))
    e.disk(x,y,d*.847,VELLUM,stroke=2.1)
    signal(e,t,x,y,d*.63,KOBE,ACID,1.41)
    spark(e,x,y,d*.315,ACID,SOOT)
    top=y-h*.5
    rise=settle(t,988,-514,18,17,.259,.337)
    if rail.DETAIL:
        # A double exposure on the reverse of the first eye.
        xx=389+.138*dx
        el(e,'sky_air',xx,y,943,KOBE,r=24-58*k,alpha=.52)
        e.disk(xx,y,673,KOBE,stroke=1.66)
        e.disk(xx,y,617,KOBE,stroke=1.78)
        solar(e,3,xx,y-61,433,SOOT,ang=8+7*k)
        e.path(xx+127,y-164,x,y,2.11,ACID)
        el(e,'staves',942+.291*dx,y,2564,KOBE,251,-8,alpha=.809)
        azimuth(e,e.f,994,1479,811,0,1.13,SOOT,KOBE,1.74)
    txt(e,'again',914+.12*dx+.47*rise,top-113,189,SOOT,72)
    txt(e,'reprise',1585+.052*dx,top-139,337,KOBE,38)
    txt(e,'return',904+.031*dx,y+h*.5+119,417,SOOT,45)
    mill(e,t,10,525+.136*dx,965,713,SOOT,KOBE,984)
    folio(e,t,1681,946,212,10,981,SOOT,VELLUM,KOBE,n=3)
    xx,yy=lag(t,1.42)
    step=single(e.f,(976,-51),(987,129),(996,237),(1003,151),(1011,-139),(1017,-257))
    high=single(e.f,(976,106),(987,94),(998,87),(1005,122),(1014,138))
    area=single(e.f,(973,76),(986,147),(999,193),(1005,264),(1009,456),(1014,1188))
    paper.swift(e,t,xx+step,yy+high,area,-22.,38.-52*k,32,(VELLUM,ACID,'10765c',VELLUM),source=key(14),gain=.227,spec=.17)
    ink(e,.211,.051,.018,.048,(x,y))
    e.pins[982]=(x,y)
    import layers
    layers.face(e,982,t,x,y)
def departure(e,t):
    dx,dy=travel(t,'jump',1029,.98,1.25)
    x,y=lag(t,.92)
    a=times(t,1005,1048,6.,4.4,1.55)
    e.flood(KOBE)
    import layers
    layers.bed(e,1012,t)
    e.box(956,889,2153,664,SOOT,rot=-19)
    e.cut(1126,788,2653,451,rot=-19)
    e.im('cirrus',1267+.84*dx,761+.74*dy,2463,col=KOBE,hi=VELLUM,contrast=1.46)
    skyline(e,547+dx,997+.38*dy,3140,SOOT,dots=2)
    e.uncut()
    # A continuous near/far crossing. It only touches one reading edge.
    chart(e,t,3,1564+.511*dx,283+.31*dy,1043,ACID,SOOT,-19,.73)
    tr=single(e.f,(999,-1289),(1013,-380),(1023,-37),(1028,13),(1044,585))
    X=372+.417*tr
    e.disk(X,176,1061,SOOT)
    e.cut(X,176,1026,kind=2)
    e.im('cirrus',X+178+.331*dx,334,1451,col=SOOT,hi=VELLUM,contrast=1.27)
    vignette(e,0,X,216,823,ACID,r=-32*a-11)
    e.uncut()
    el(e,'dial360',X,184,1143,ACID,r=-76*a)
    runner(e,t,1022,X+57,237,1616,96,SOOT,ACID,.75)
    with mount(e,Link(388+.312*tr,785-.103*tr,-19,.274)):
        e.box(-2,0,1297,746,SOOT)
        txt(e,'exit',-201,-102,463,VELLUM,277)
        txt(e,'earth',236,-69,349,ACID,51)
        txt(e,'atm',1,183,808,VELLUM,154)
    pr(e,'artist2',1475,803,353,VELLUM,59,-19)
    u=single(t,(1004,2054),(1015,1375),(1021,941),(1029,494),(1043,101))
    bx=x-317+.135*dx;by=y+137+dy*.431
    bx,by=express.run(1012,e.f,bx,by)
    e.im('dial',bx,by,1364,1364,SOOT,rot=-63*a)
    paper.swift(e,t,bx,by,u,-15-13*a,54.-66*a,-24+57*a,(SOOT,VELLUM,ACID,'ffd758'),source=key(14),beat=.91,gain=.59,spec=.612)
    runner(e,t,1021,1076,961,1855,692,VELLUM,ACID,1.87,1.54)
    column(e,10,1819,251,54,VELLUM,357)
    azimuth(e,t,1024,1397,973,0,1.463,SOOT,ACID)
    ink(e,.212,.068,.018,.084,(bx,by))
    e.pins[1012]=(bx,by)
    import layers
    layers.face(e,1012,t,bx,by)
def remote(e,t):
    dx,dy=travel(t,'jump',1045,.94,1.76)
    x,y=pos(t);x-=142;y+=18
    import streak12
    x,y=express.run(1039,streak12.phase(e.f),x,y)
    # What seemed enormous is now a speck. Without the journey before it
    # the surrounding empty paper conveys very little information.
    e.flood(VELLUM)
    import layers
    layers.bed(e,1039,t)
    runner(e,t,1042,263,788,1579,346,SOOT,KOBE,2.11,.618)
    el(e,'sky_air',x,y,393,KOBE,r=-31+1.7*t,alpha=.781)
    e.disk(x,y,479,KOBE,stroke=1.76,h=149,rot=-18)
    e.disk(x,y,171,VELLUM)
    el(e,'staves',784,639,1366,KOBE,162,-19,alpha=.544)
    chart(e,t,1,574,634,431,KOBE,SOOT,-19,.76)
    pr(e,'vernier',526,888,366,KOBE,23)
    signal(e,t,x,y,108,SOOT,KOBE,1.67)
    spark(e,x,y,39,ACID,SOOT,-14)
    import lighting_d
    lighting_d.far_bird(e,t,x,y,(SOOT,KOBE,SOOT,ACID))
    txt(e,'glide',512,859,512,SOOT,47)
    e.im('no10',1653,252,61,46,KOBE,alpha=.69)
    thread(e,398,767,398,716,SOOT,1.5,9)
    ink(e,.128,.035,.017,.017,(x,y))
    e.pins[1039]=(x,y)
    import layers
    layers.face(e,1039,t,x,y)
DRAW.update(home=reprise,launch=departure,speck=remote)
def garden(e,t):
    # What flies past us comes off the head of one dandelion.
    d,h=travel(t,'jump',1066,.98,3.3)
    a=at(t,1052,1095)
    bx,by=ac.flown(e.f)
    x=944+.253*d+bx*.78*ac.ACT;y=562+.219*h+by*.627*ac.ACT
    x,y=express.run(1056,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,1056,t)
    e.box(743,533,969,1755,KOBE,rot=-23)
    e.cut(743,533,956,1741,rot=-23)
    e.im('cirrus',963+.36*d,458+.47*h,2405,col=VOID,hi='7143c8',contrast=1.52)
    e.uncut()
    if not express.passage.DESIGN:chart(e,t,0,985+.14*d,511,1863,KOBE,VELLUM,0,.65)
    afterdark.fieldtrip(e,ac.mix(t,e.f),x,y,a)
    # A broken abscissa of twelve drift points, a field of lifted achenes.
    el(e,'sky_seeds',x,y,998 if express.passage.DESIGN else 1167,ACID,r=-27+61*a,alpha=.228 if express.passage.DESIGN else .49)
    e.disk(x,y,1718,RUBY,h=615,stroke=3.22,rot=-15)
    if not express.passage.DESIGN:e.disk(x,y,1814,ACID,h=711,stroke=2.18,rot=-15)
    if not express.passage.DESIGN:el(e,'staves',x,y+16,2362,VELLUM,418,-15,alpha=.653)
    if rail.DETAIL:
        for j in range(12):
            h=pi*(.14+a*.641)+j*pi/6.
            r1=radians(-15.)
            xx=x+908*cos(h)*cos(r1)-357*sin(h)*sin(r1)
            yy=y+908*cos(h)*sin(r1)+357*sin(h)*cos(r1)
            e.disk(xx,yy,48,SOOT)
            e.disk(xx,yy,47,ACID,stroke=1.77)
            e.im('mark'+str(j),xx,yy,37,col=VELLUM)
            e.taps.setdefault('seed',[]).append((xx,yy))
    vignette(e,7,x+47,y+18,904,VELLUM,r=9.+5.*a,contrast=1.41)
    aim=at(e.f,1052,1097)
    achene(e,t,x,y,387 if express.passage.DESIGN else 425,aim,1.,41+107*aim,(VELLUM,ACID,RUBY),.835 if express.passage.DESIGN else .93)
    import lighting_d
    closed=lighting_d.FLIGHT and e.f<1061.64
    if express.passage.DESIGN:
        core_strength=lighting_d.mouth((e.f-1059.54)/1.85) if closed else 1.
        if core_strength>.01:e.disk(x,y,145*core_strength,SOOT)
        e.disk(x,y,134,RUBY,stroke=4.2,alpha=lighting_d.mouth((e.f-1059.94)/1.64) if closed else 1.)
    if not closed:
        spark(e,x,y,82,VELLUM,RUBY)
    else:
        op=lighting_d.mouth((e.f-1060.19)/1.44)
        if op>0:spark(e,x,y,82*op,VELLUM,RUBY,amount=op)
    # The two lines travel past each other across the diagonal of the star.
    skip=wind(t,1083,1102,2.3)
    aa,bb=ac.words(e.f)
    x1=ac.mix(1208+settle(t,1065,1681,21,17,.23,.496)-1583*skip,1175+.752*aa)
    x2=ac.mix(1317+settle(t,1069,-1251,18,18,.255,.451)+1252*skip,1288+.762*bb)
    y1=377-(x1-1208)*.173
    y2=682-(x2-1317)*.173
    if express.passage.DESIGN:
        # Title on the tangent, with a strip of empty stock around it.
        import margins3
        margins3.driveby(e,e.f,x,y,SOOT,VELLUM,RUBY)
        from streak12 import caption
        nominal=1536+.37*(x1-1198)
        label=caption(e.f,nominal)
        with mount(e,Link(label,778-.066*(x1-1198)-.119*(label-nominal),-14,1)):
            e.box(2,3,472,121,SOOT)
            e.box(2,-54,468,4,RUBY)
            txt(e,'dy',-58,-17,273,ACID,42)
            txt(e,'galaxy',76+.058*(x2-1266),24,218,VELLUM,58)
            e.box(-151,33,81,2.,ACID)
            el(e,'edge',21,73,377,ACID,22)
    else:
        with mount(e,Link(1557+.418*(x1-1198),734-.054*(x1-1198),-13,1)):
            e.box(-17,2,546,274,SOOT)
            e.box(-17,-114,539,4,RUBY)
            txt(e,'dy',-17,-49,415,ACID,70)
            txt(e,'galaxy',-26+.118*(x2-1266),56,353,VELLUM,119)
            el(e,'edge',-28,146,495,ACID,34)
    el(e,'credits',231+.03*d,163,193,VELLUM,41)
    azimuth(e,t,1068,315,237,0,1.03,ACID,RUBY,2.13)
    if e.f<1081:column(e,11,1846,747+wind(e.f,1076,1081,2.18)*654,49,VELLUM,252)
    el(e,'engraved',1301,973,478,VELLUM,18)
    azimuth(e,e.f,1069,1301,1004,0,1.128,ACID,RUBY,2.68)
    folio(e,t,276,957,384,11,1052,SOOT,ACID,RUBY,n=5)
    ink(e,.214,.073,.018,.064,(x,y))
    e.pins[1056]=(x,y)
    import layers
    layers.face(e,1056,t,x,y)
DRAW.update(beyond=garden)

import express
