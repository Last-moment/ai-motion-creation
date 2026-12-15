"""The burning wing opens into a mane. Once printed the entire king fits
inside the counter of one O. The eye is a tiny cold glint throughout."""
from dispatch6 import *
from opticsbench import coat,achene,tinder
import afterdark,elemental
from afterdark import VOID,RUBY,AZ,GOLD
def crest(e,t):
    dx,dy=travel(t,'wall',828,1.,1.38)
    u=times(t,809,845,4.3,4.1,1.21)
    e.flood(SOOT)
    x=779+.42*dx;y=625+.465*dy
    w=2224
    # The same root as F818 persists a few frames past the warm change.
    tinder(e,t,1464+dx*.279,1113+.339*dy,1481,1558,1.24,(KOBE,'156fab',VELLUM),-.23,.91-.67*u)
    e.box(449,545,861,1173,ACID)
    e.cut(459,545,859,1172)
    e.im('guilloche',813+dx*.421,691+.628*dy,2237,col=SOOT,rot=8.+31*u)
    e.uncut()
    tx.veins(e,t,'mane',x,y,w,w/1.5,0,(VELLUM,SOOT,'ff8821','e93805'),
             .911-.81*u,1,1.29,1.44,bands=298.)
    ox=x+.199*w;oy=y-.287*w/1.5
    spark(e,ox,oy,56,'ffd33a',SOOT,0)
    txt(e,'mane',307,252+.37*dy,507,SOOT,149)
    pr(e,'ruler2',307,342+.37*dy,507,SOOT,45)
    thread(e,887,123,ox-43,oy,'40dfec',1.31,16)
    folio(e,t,365,953,468,7,812,SOOT,ACID,VELLUM,n=5)
    column(e,8,1807,818,43,VELLUM,257)
    ink(e,.27,.077,.022,.081,(ox,oy))
def roar(e,t):
    dx,dy=travel(t,'mane',847,1.,1.44)
    u=times(t,825,870,5.,4.7,1.49)
    cx=1171+.279*dx;cy=311+.239*dy
    s=single(t,(819,5681),(832,3936),(841,3319),(855,2581),(865,2393),(872,2278))
    x=cx-.199*s;y=cy+.287*s/1.5
    e.flood(ACID)
    e.box(1686,538,841,1159,KOBE)
    chart(e,t,3,1674+dx*.127,499,1137,ACID,VELLUM,0,.73)
    # Yellow paper, with vermilion leaking into the trailing outline.
    e.im('mane',x+27,y+6,s,s/1.5,KOBE,contrast=1.27)
    e.im('mane',x,y,s,s/1.5,SOOT,contrast=1.49)
    tx.veins(e,t,'mane',x,y,s,s/1.5,0,(SOOT,VELLUM,'f51c0c','efb437'),.517-.504*u,.91,1.121,.73,True,bands=258.)
    d=47*s/2207
    spark(e,cx,cy,d*.863,'79f5ff',SOOT)
    signal(e,t,cx,cy,161,SOOT,ACID,1.57)
    # Small constellations sit at the open side of the mouth.
    txt(e,'leo',1682+.103*dx,156,362,VELLUM,113)
    e.box(1743+.173*dx,884,103,342,ACID)
    column(e,8,1743+.173*dx,884,69,SOOT,287)
    a=settle(t,840,-1118,16,15,.222,.327)
    with mount(e,Link(449+.129*dx+a,807+.311*dy,-9,1.)):
        e.box(0,0,834,266,SOOT)
        txt(e,'lioneye',-5,-23,642,ACID,151)
        mill(e,t,8,0,91,657,VELLUM,KOBE,838)
    folio(e,t,288+.244*dx,128+dy*.64,326,8,836,SOOT,ACID,VELLUM,n=4)
    ink(e,.206,.043,.019,.032,(cx,cy))
def king(e,t):
    dx,dy=travel(t,'roar',878,.94,1.627)
    u=times(t,854,900,4.1,6.,1.86)
    e.flood(KOBE)
    # Placement measured on the typeset 2866 x 1126 negative. The counter
    # is 308 units wide. The inner portrait has 15 pixels breathing room.
    dx0=settle(t,868,1309,18,15,.225,.411)
    x=959+dx*.137+dx0;y=576+dy*.183
    s=1612;g=x-(1433-1325)*s/2866
    txt(e,'gold',x+6,y+5,s,SOOT,619)
    txt(e,'gold',x,y,s,VELLUM,619)
    txt(e,'crown',956+dx*.237+settle(t,869,-847,17,13,.24,.331),183,992,ACID,94)
    b=settle(t,870,785,16,14,.264,.4)
    oy=y+b
    e.disk(g,oy,176,SOOT)
    e.disk(g,oy,156,ACID)
    e.cut(g,oy,151,151,kind=2)
    e.im('mane',g-31,oy+17,242,160,SOOT,contrast=1.3)
    e.uncut()
    e.disk(g+17,oy-29,8.1,'7affff')
    # A corona of tiny punches stays within the glyph.
    thread(e,g,oy-196,g,oy-91,ACID,1.5,9)
    thread(e,g,oy+196,g,oy+91,ACID,1.5,9)
    # No second large circle competing for attention.
    if rail.DETAIL:
        for i in range(8):
            xx,yy=vec(g,oy,86.5,45*i+31.*u)
            e.disk(xx,yy,4.6,ACID)
    mill(e,t,8,423,975,475,VELLUM,ACID,866)
    txt(e,'mane',959+.119*dx,966,227,ACID,67,minor=True)
    folio(e,t,1604,967,238,8,861,SOOT,KOBE,ACID,n=4)
    pr(e,'ruler2',298,184,239,VELLUM,47)
    pr(e,'ruler2',1621,184,239,VELLUM,47)
    ink(e,.186,.041,.018,.025,(g,oy))
def pupil(e,t):
    dx,dy=travel(t,'glass',901,1.,1.47)
    e.flood(ACID)
    u=times(t,889,916,5.7,4.1,1.5)
    x=951+.349*dx;y=517+.416*dy
    w=8511.
    e.im('mane',x-.199*w,y+.287*w/1.5,w,w/1.5,SOOT,contrast=1.48)
    e.disk(x,y,552,SOOT)
    e.im('dial',x,y,679,col=VELLUM,rot=23+111*u)
    e.im('rosette',x,y,449,col=KOBE,rot=-43*u)
    e.disk(x,y,307,'095696');e.disk(x,y,241,SOOT)
    e.im('mark9',x,y,146,col='a2ffff',rot=49*u)
    spark(e,x+49,y-41,68,'c2ffff',None,15)
    runner(e,t,896,x+49,y-41,1585,164,VELLUM,'bcffff',1.8)
    e.box(1620,164,386,97,SOOT)
    txt(e,'flint',1617,164,265,'caffff',83)
    ink(e,.222,.054,.018,.093,(x,y))
DRAW=dict(crest=crest,roar=roar,regal=king,pupil=pupil)
def lenscut(e,t):
    dx,dy=travel(t,'glass',925,1.,1.17)
    u=times(t,900,954,5.03,6.92,1.71)
    hx,hy,hr=ac.icecross(e.f)
    x=1339+dx*.203+hx*.794*ac.ACT;y=507+.315*dy+hy*.69*ac.ACT
    b,p,q,g=(SOOT,VELLUM,ACID,KOBE) if e.f<920.5 else (VELLUM,SOOT,KOBE,ACID)
    e.flood(b)
    # From the left the old gold is only visible through one clear seam.
    e.box(1506,531,537,1216,q)
    e.cut(1506,538,537,1101)
    e.im('cirrus',x+.45*dx,y+.37*dy,2023,col=KOBE,hi=ACID,contrast=1.36)
    e.uncut()
    chart(e,t,1,1035+.11*dx,539,1642,p,q,0,.492)
    coat(e,t,2,x+22,y+101,1281,1229,(p,b,'1252d9','69e5f6'),t*.21,-11,.76)
    tx.lens(e,t,x,y,1432,1198,(p,b,q,g),877,u,.47,.348,.024,79)
    e.raise_depth()
    s=single(t,(898,1476),(909,751),(923,423),(940,352),(953,273))
    paper.window(e,t,x,y,s,-8.+48*u+hr*.87*ac.ACT,37-67*u,51-87*u,INKSET,key(877),n=11,drift=-.143+.34*u,room=.967,spread=wind(e.f,928,944,2.37)*1.55*ac.ACT)
    e.raise_depth()
    coat(e,t,3,x,y,1208,1177,(b,p,q,g),2.9*u,0,.788)
    # Cold spot varnish and solid letter are registered in the margin.
    off=ac.mix(settle(t,917,-1084,17,14,.221,.459),settle(e.f,919,-1243,18,16.8,.208,.592))
    off-=ac.ACT*wind(e.f,935,952,2.33)*1472
    tx0=621+off+.075*dx
    txt(e,'prism',tx0+4,462,984,b,229)
    txt(e,'prism',tx0,458,984,p,229)
    thread(e,tx0-443,633,tx0+372,633,p,1.6,18)
    txt(e,'cry',tx0-235,760,382,q,172)
    txt(e,'flint',tx0+151,771,227,p,67,minor=True)
    folio(e,t,291+.081*dx,151,356,9,914,p,b,g,n=5)
    mill(e,t,9,489,969,736,p,q,910)
    column(e,9,1847,249,55,p,298)
    signal(e,t,x,y,327,p,g,1.53)
    ink(e,.232,.088,.018,.069,(x,y))
def lightbox(e,t):
    dx,dy=travel(t,'edge',958,.93,2.2)
    q=times(t,938,975,5.71,6.7,1.76)
    x=873+dx*.238;y=529+.29*dy
    e.flood(SOOT)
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
    txt(e,'cry',1464+.261*dx,647+.16*dy,724,SOOT,359)
    txt(e,'cry',1456+.261*dx,639+.16*dy,724,VELLUM,359)
    e.box(1437+.261*dx,390+.16*dy,418,86,SOOT)
    txt(e,'flint',1437+.261*dx,390+.16*dy,191,ACID,63)
    e.box(386,916,601,78,SOOT)
    mill(e,t,9,388,926,509,VELLUM,ACID,949)
    txt(e,'shine',466+.163*dx,138,702,VELLUM,92)
    runner(e,t,950,119,213,716,213,VELLUM,ACID,1.77)
    ink(e,.287,.078,.023,.101,(x,y))
def shatter(e,t):
    u=times(t,965,991,4.05,3.91,1.22)
    dx,dy=travel(t,'edge',974,1.,.41)
    e.flood(SOOT)
    x=859+dx*.378;y=578+.326*dy
    txt(e,'shine',x,y,2557,KOBE,339)
    tx.lens(e,t,x,y,2473,1677,INKSET,14,u,.68,.293,.02,71)
    e.im('dial',x,y,1289,col=ACID,rot=11+91*u)
    paper.window(e,t,x,y,684,-32+81*u,33,-21+78*u,INKSET,key(14),
                 n=9,drift=.14,room=1.,spread=at(t,968,985)**1.62*1.43,melt=at(t,975,987))
    e.raise_depth()
    size=single(t,(968,26),(972,78),(977,483),(983,1726))
    e.box(x,y,size,49,SOOT)
    e.box(x,y-28,size,2.1,ACID)
    e.box(x,y+28,size,2.1,ACID)
    spark(e,x,y,76,VELLUM,SOOT)
    txt(e,'flint',1542+dx*.14,788,357,VELLUM,111)
    folio(e,t,322,240,389,9,972,ACID,KOBE,SOOT,n=4)
    ink(e,.286,.068,.019,.117,(x,y))
DRAW.update(split=lenscut,flight=lightbox,shards=shatter)
def reprise(e,t):
    dx,dy=travel(t,'reprise',995,.96,2.13)
    k=times(t,976,1023,4.56,4.82,1.05)
    e.flood(VELLUM)
    x=1217+.196*dx;y=483+.249*dy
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
    txt(e,'again',652+.241*dx+rise,top-158,559,SOOT,199)
    txt(e,'reprise',1518+.141*dx,top-126,449,KOBE,71)
    txt(e,'return',785+.019*dx,y+h*.5+153,618,SOOT,67)
    mill(e,t,10,525+.136*dx,965,713,SOOT,KOBE,984)
    folio(e,t,1681,946,212,10,981,SOOT,VELLUM,KOBE,n=3)
    xx,yy=lag(t,1.42)
    paper.swift(e,t,xx-356,yy+81,155+217*k,-22.,38.-52*k,32,INKSET,source=key(14),gain=.92)
    ink(e,.211,.051,.018,.048,(x,y))
def departure(e,t):
    dx,dy=travel(t,'jump',1029,.98,1.25)
    x,y=lag(t,.92)
    a=times(t,1005,1048,6.,4.4,1.55)
    e.flood(KOBE)
    e.box(956,889,2153,664,SOOT,rot=-19)
    e.cut(1126,788,2653,451,rot=-19)
    e.im('cirrus',1267+.84*dx,761+.74*dy,2463,col=KOBE,hi=VELLUM,contrast=1.46)
    skyline(e,547+dx,997+.38*dy,3140,SOOT,dots=2)
    e.uncut()
    # A continuous near/far crossing. It only touches one reading edge.
    chart(e,t,3,1564+.511*dx,283+.31*dy,1043,ACID,SOOT,-19,.73)
    tr=single(e.f,(999,-1289),(1013,-380),(1023,-37),(1028,13),(1044,585))
    with mount(e,Link(517+tr,375-.344*tr,-19,1)):
        txt(e,'exit',0,0,959,VELLUM,466)
        txt(e,'earth',-172,310,574,ACID,61)
        txt(e,'atm',-39,488,819,VELLUM,161)
    u=single(t,(1004,2054),(1015,1375),(1021,941),(1029,494),(1043,101))
    bx=x-317+.135*dx;by=y+137+dy*.431
    e.im('dial',bx,by,1364,1364,SOOT,rot=-63*a)
    paper.swift(e,t,bx,by,u,-15-13*a,54.-66*a,-24+57*a,INKSET,source=key(14),beat=.91,gain=.974,spec=.55)
    runner(e,t,1021,1076,961,1855,692,VELLUM,ACID,1.87,1.54)
    column(e,10,1819,251,54,VELLUM,357)
    mill(e,t,10,1384,956,817,VELLUM,ACID,1012)
    ink(e,.212,.068,.018,.084,(bx,by))
def remote(e,t):
    dx,dy=travel(t,'jump',1045,.94,1.76)
    x,y=pos(t);x-=142;y+=18
    # What seemed enormous is now a speck. Without the journey before it
    # the surrounding empty paper conveys very little information.
    e.flood(VELLUM)
    runner(e,t,1042,263,788,1579,346,SOOT,KOBE,2.11,.618)
    e.disk(x,y,171,VELLUM)
    signal(e,t,x,y,108,SOOT,KOBE,1.67)
    spark(e,x,y,39,ACID,SOOT,-14)
    paper.swift(e,t,x,y,63,-16,3,29,(SOOT,KOBE,SOOT,ACID))
    txt(e,'glide',512,859,512,SOOT,47)
    e.im('no10',1653,252,76,57,KOBE)
    thread(e,398,767,398,716,SOOT,1.5,9)
    ink(e,.128,.035,.017,.017,(x,y))
DRAW.update(home=reprise,launch=departure,speck=remote)
def garden(e,t):
    # What flies past us comes off the head of one dandelion.
    d,h=travel(t,'jump',1066,.98,3.3)
    a=at(t,1052,1095)
    bx,by=ac.flown(e.f)
    x=587+.196*d+bx*.58*ac.ACT;y=562+.219*h+by*.627*ac.ACT
    e.flood(SOOT)
    e.box(1107,538,529,1168,KOBE)
    e.cut(1107,529,529,1169)
    e.im('cirrus',963+.36*d,458+.47*h,2405,col=VOID,hi='7143c8',contrast=1.52)
    e.uncut()
    chart(e,t,0,985+.14*d,511,1863,KOBE,VELLUM,0,.65)
    afterdark.fieldtrip(e,ac.mix(t,e.f),x,y,a)
    vignette(e,7,x+47,y+18,904,VELLUM,r=9.+5.*a,contrast=1.41)
    aim=at(e.f,1052,1097)
    achene(e,t,x,y,425,aim,1.,41+107*aim,(VELLUM,ACID,RUBY),.93)
    spark(e,x,y,82,VELLUM,RUBY)
    # The two lines travel past each other across the diagonal of the star.
    skip=wind(t,1083,1102,2.3)
    aa,bb=ac.words(e.f)
    x1=ac.mix(1208+settle(t,1065,1681,21,17,.23,.496)-1583*skip,1175+.752*aa)
    x2=ac.mix(1317+settle(t,1069,-1251,18,18,.255,.451)+1252*skip,1288+.762*bb)
    y1=377-(x1-1208)*.173
    y2=682-(x2-1317)*.173
    txt(e,'dy',x1+5,y1+7,1151,SOOT,211,-9)
    txt(e,'dy',x1,y1,1151,ACID,211,-9)
    txt(e,'galaxy',x2+8,y2+12,981,SOOT,333,-9)
    txt(e,'galaxy',x2,y2,981,VELLUM,333,-9)
    e.box(218+.037*d,132,310,111,KOBE)
    txt(e,'garden',218+.037*d,131,229,VELLUM,78)
    column(e,11,1846,747,49,VELLUM,252)
    mill(e,t,11,1399,967,752,VELLUM,ACID,1063)
    folio(e,t,276,957,384,11,1052,SOOT,ACID,RUBY,n=5)
    ink(e,.214,.073,.018,.064,(x,y))
def dispatches(e,t):
    # An equal space for each previous passage. They fly in from a
    # different depth, register in two strips, then collapse to one point.
    for i,j in enumerate(inkflight.STACK):
        sign=-1 if i<6 else 1
        col=i%6-2.5
        dt=t-rail.TRAIL*((i%6)*1.12+.6*(i//6))
        arrive=single(dt,(1076,-.4),(1087,.15),(1094,.837),(1101,1.021),(1107,1.),(1126,1.))
        send=wind(t+rail.TRAIL*(abs(col)*1.22+sign*.57),1112,1132,2.89)
        s=(1-send)
        x=960+(259*col+(1-arrive)*1622*sign)*s
        y=515+(282+156*(1-arrive))*sign*s
        w=(114+122*(1-arrive))*s
        if w<1 or abs(x-960)>1172:continue
        yaw=63*(1-arrive)-82*send
        r=-(1-arrive)*11+sign*5*send
        e.im('tooth0',x,y,2.135*w,1.279*w,VELLUM,rot=r)
        paper.panel(e,x,y,w,r,sign*12.57*(1.-arrive),yaw,INKSET,key(j))
        if rail.DETAIL:
            e.im('no'+str(i),x-89*s,y+93*sign*s,35*s,23*s,ACID)
            pr(e,'ruler2',x+31*s,y+93*sign*s,w*1.4,VELLUM,18*s)
def posted(e,t):
    dx,dy=travel(t,'dark',1109,.85,3.42)
    u=at(e.f,1089,1128)
    e.flood(SOOT)
    signal(e,t,959,522,632,KOBE,'622f7e',.83)
    dispatches(e,t)
    x,y=pos(t)
    s=single(e.f,(1081,.0),(1094,.801),(1103,.99),(1109,1.),(1117,1.),(1124,.83),(1136,.0))
    q=single(e.f,(1087,-1743),(1093,-873),(1101,-38),(1105,5),(1110,0),(1116,-8),(1127,597))
    e.box(954,520+q,1263,280,SOOT,alpha=.92)
    runner(e,t,1093,368,377,1552,377,ACID,VELLUM,0)
    runner(e,t,1095,1552,662,368,662,ACID,VELLUM,1.8)
    tx.particles(e,t,x,511,911*s,166*s,(VELLUM,ACID,GOLD),glide(e.f,1087,1103),
                 at(e.f,1116,1137),2.17,1.,.023,which=2,lean=0.)
    if e.f<1118.5:txt(e,'delivery',962-.69*q,961,372,ACID,63)
    txt(e,'night',960+.37*q,75,611,VELLUM,24,minor=True)
    spark(e,1704,521,58,ACID)
    spark(e,216,521,58,ACID)
    ink(e,.221,.055,.019,.031,(963,517))
DRAW.update(beyond=garden,returning=posted)
LAST=os.environ.get('IRIS_END','stock')
def autograph(e,t):
    # The first frame was still waiting for the light. Here the impression
    # comes to rest on the same centre line. The paper moves under it.
    dx,dy=travel(t,'post',1145,.93,1.87)
    a=fall(e.f,1122,1157,2.52)
    p,b,q,g=(SOOT,VELLUM,KOBE,'eb422b') if LAST=='stock' else (VELLUM,SOOT,ACID,'eb422b')
    e.flood(b)
    x=960+.162*(dx+253);y=388+.227*dy
    d=single(e.f,(1111,893),(1124,554),(1129,417),(1136,245),(1148,199),(1173,191))
    # A seed press instead of another rotating plaque.
    shade=single(e.f,(1111,937),(1125,592),(1133,96),(1138,27),(1144,3),(1158,1),(1170,1))
    wid=single(e.f,(1111,2151),(1126,1823),(1136,1472),(1154,1184),(1173,1171))
    e.box(x,y,wid,shade,p)
    if shade>6.1:
        e.cut(x,y,wid,shade)
        e.im('sines',1027+dx*.73,392,1932,649,q)
        e.im('cirrus',942+dx*.127,391,1638,col=p,hi=q,contrast=1.3,alpha=.73)
        e.uncut()
    if rail.DETAIL:
        for i in (-1,1):
            xx=x+i*wid*.5
            e.disk(xx,y,7.5,p)
            for j in range(3):
                u=fall(e.f-rail.TRAIL*(j+2),1127,1153,3.)
                e.im('mark'+str((i*3+j+12)%12),xx-i*(24+49*j)-i*83*(1-u),y-34,31,col=q)
    # Build an eight-petal iris. Counterforms in the flower separate
    # from the central folded star, all on the same engraved axis.
    e.im(None,x,y,d*3.42,d*1.57,p,kind=3)
    e.im(None,x,y,d*3.35,d*1.50,b,kind=3)
    e.cut(x,y,d*3.317,d*1.46,kind=3)
    e.im('rosette',x,y,d*3.25,col=q,rot=11*a)
    e.uncut()
    e.disk(x,y,d*1.56,b)
    e.disk(x,y,d*1.49,p,stroke=1.9)
    e.im('guilloche',x,y,d*1.408,col=q,rot=43+54*a)
    e.disk(x,y,d*1.018,q)
    spark(e,x,y,d*.489,b,p,-71+71*a)
    # Keep the title and the artist on the paper after the seal arrives.
    z=settle(e.f,1136,1613,21,19,.276,.535)
    yy=705+settle(e.f-rail.TRAIL*.92,1139,-379,21,17,.252,.33,'critical')
    yy=max(yy,y+d*.785+94)
    txt(e,'song',961+.324*z,yy,1317,p,115)
    txt(e,'camellia',959+.192*z,yy+147,432,q,37)
    head=min(127,y-.801*d-69)
    if STRONG:ct(e,'logo',954-.112*z,head,283,p,94)
    runner(e,t,1123,698,head+2,771,head+2,p,q,1.49,.61)
    runner(e,t,1125,1149,head+2,1222,head+2,p,q,1.28,.61)
    spark(e,958,947,36,g,None,29-29*a)
    ink(e,.153,.038,.017,.017,(x,y))
DRAW.update(starpost=autograph)
