"""V–VIII. Quiet space becomes the missing letter. The crease returns as fire."""
from dispatch6 import *
from opticsbench import coat,moth,fireprint,tinder
from dolly import glide as pulse_speed
import haunt,winter,elemental
from winter import PEARL,CORN,SUN,DEEP
def snow(e,t):
    dx,dy=travel(t,'constellate',480,.82,2.)
    x=966+.36*dx;y=524+dy*.50
    a=times(t,455,509,4.8,4.7,1.19)
    e.flood(DEEP)
    # A waterfall on the right becomes a thin rod as 70,000 clusters.
    r=single(e.f,(450,1686),(464,1135),(474,283),(481,139),(493,77),(501,279),(510,886))
    e.cut(1921-r*.5,542,r,1160)
    e.im('cirrus',957+.46*dx,581+dy*.48,2779,col=SOOT,hi=KOBE,contrast=1.39)
    e.im('flake',1758,429,1287,col=ACID,rot=26*a)
    e.uncut()
    e.box(1920-r,541,3.11,1121,VELLUM)
    winter.drifting(e,t,dx,dy,.56)
    # Keep the centre quiet until the particles settle.
    w=single(t,(451,266),(467,925),(478,1659),(489,1751),(500,1560),(514,673))
    e.cut(960,550,w,523)
    e.flood(DEEP)
    e.im('guilloche',x,y,1582,col=KOBE,alpha=.176,rot=13.*a)
    e.uncut()
    if rail.DETAIL:
        for j in range(2):
            y0=307+j*485
            e.rect(950,y0,w,2.,CORN,stroke=1.18,alpha=.832)
            cross(e,949+w*.5,y0,24,ACID)
        e.box(347,198,437,4,ACID)
        pr(e,'keystrip',344,238,433,VELLUM,38)
        vacancy(e,t,4,1607,139,144,0,DEEP,VELLUM,ACID,.038*dy)
        mill(e,t,4,414,904,581,VELLUM,ACID,476)
    winter.front(e,t)
    y1=109+settle(t,473,572,20,14,.257,.573,'critical')
    txt(e,'letter',536,y1,792,ACID,113)
    txt(e,'you',1213,y1+108,537,VELLUM,97)
    e.im('grace',1393,922+settle(t,477,-345,21,19,.283,.38),599,89,VELLUM)
    ink(e,.155,.042,.019,.031,(952,520))
def melt(e,t):
    dx,dy=travel(t,'melt',515,.88,3.46)
    y=523+dy*.26;x=1363+dx*.49
    e.flood(DEEP)
    x+=194
    e.box(x+199,y,1098,1369,KOBE,rot=16)
    e.cut(x+93,y+64,938,1225,rot=16)
    e.im('cirrus',1061+dx*.31,y,2515,col=SOOT,hi=KOBE,contrast=1.46)
    vignette(e,2,x+109,y,1183,VELLUM,r=13,contrast=1.58)
    e.uncut()
    coat(e,t,2,x+12,y,1144,1164,INKSET,t*.174-21,15,.692)
    chart(e,t,2,x+31,y,931,VELLUM,ACID,-37,.854)
    # The lettering has a stable reading edge. The shell can break
    # over it until the last fold passes, then the ink takes the front.
    a=settle(t,509,829,14.3,16.4,.303,.33)-wind(e.f,521,533,2.94)*1489
    b=settle(t-1.65*rail.TRAIL,510,1459,16.2,15,.267,.364)-wind(e.f,519,532,3.22)*1938
    winter.drifting(e,t,dx,dy,.27);winter.front(e,t)
    x1=620+a;x2=646+b;h1=369+.113*dy;h2=643+.154*dy
    txt(e,'nacre',x1+6,h1+5,1092,DEEP,227)
    txt(e,'nacre',x1,h1,1092,VELLUM,224)
    txt(e,'snow',x2+6,h2+7,1135,DEEP,260)
    txt(e,'snow',x2,h2,1134,ACID,256)
    folio(e,t,268,162,364,4,508,VELLUM,DEEP,KOBE,n=4)
    txt(e,'winter',436,868+.029*dy,697,'d7e5ff',86,minor=True)
    cap(e,4,546,991,918,VELLUM)
    ink(e,.242,.051,.018,.042,(x,y))
def facet(e,t):
    dx,dy=travel(t,'melt',536,.57,1.4)
    u=times(t,520,567,4.73,6.07,1.71)
    e.flood(VELLUM)
    # The tall strip moves across the frost, leaving its right edge exposed.
    a=single(e.f,(516,1088),(526,542),(535,71),(541,-43),(549,-182),(558,-916),(566,-1247))
    X=488+.41*a
    e.box(X,528,741,1169,SOOT)
    e.cut(X,538,720,1170)
    e.im('cirrus',859+dx*.43,530+dy*.432,2401,col=DEEP,hi='2d69c1',contrast=1.51)
    column(e,4,X-147,481,114,VELLUM,753)
    e.uncut()
    e.im('guilloche',881,519+dy*.228,1291,col=KOBE,rot=17*u,alpha=.69)
    x=848+dx*.22;y=541+.22*dy
    txt(e,'flake',1510+a*.27,424,602,SOOT,735)
    chart(e,t,3,1534+a*.31,825,431,KOBE,SOOT,0,.83)
    e.box(1536,975,556,2.3,SOOT)
    txt(e,'one',1521-.084*a,915,537,SOOT,86,minor=True)
    aa,bb,cc=ac.ice(e.f)
    fold=single(t,(524,-.092),(532,.059),(540,.122),(550,.419),(561,.91),(567,1.06))
    s=single(t,(522,1480),(533,787),(541,570),(551,522),(567,236))
    x+=ac.ACT*aa*.793;y+=ac.ACT*bb*.641
    paper.snowgear(e,t,x,y,s,61-82*u,-22+46*u,4+53*u+cc*ac.ACT,INKSET,fold)
    e.disk(x,y,129,SOOT);sparkle(e,x,y,77,ACID,148)

    folio(e,t,359,967,355,4,531,VELLUM,SOOT,KOBE,n=4)
    ink(e,.216,.085,.018,.044,(x,y))
def pearl(e,t):
    dx,dy=travel(t,'receive',568,.923,2.19)
    u=times(t,549,598,3.94,6.9,1.44)
    b,p,c,g=(VELLUM,SOOT,KOBE,ACID) if e.f<577.5 else (SOOT,VELLUM,ACID,KOBE)
    x=1376+.129*dx;y=448+.116*dy
    e.flood(b)
    # An uneven pair, letter / specimen. Depth of the leading ring is small.
    k=single(t,(550,-2063),(561,-302),(569,-32),(575,7),(582,61),(588,258),(605,2149))
    e.box(1462+.181*k,548,722,830,g)
    e.cut(1462+.181*k,548,718,825)
    coat(e,t,0,x,y,1062,1062,(p,b,c,g),u*1.34,8,.675)
    e.uncut()
    pr(e,'lidMesh',x,y,1244,c,None,7+21*u,alpha=.72)
    chart(e,t,5,x+58,y,1145,p,g,0,.581)
    vignette(e,2,x,y+61,835,p,r=-8+13*u,contrast=1.51)
    txt(e,'you',327+.212*k,259,467,p,87,minor=True)
    txt(e,'thank',453+.1*k,478,758,p,224)
    txt(e,'one',338+.163*k,710,474,p,88)
    runner(e,t,571,95,642,1282,642,c,p)
    txt(e,'pay',422+.208*k,813,643,c,52,minor=True)
    mill(e,t,4,341,926,473,p,c,571)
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

    e.im('mark4',1638,886+.29*dy,99,col=p)
    folio(e,t,1017,955,265,4,566,p,b,c,n=3)
    ink(e,.26,.064,.021,.035,(x,y1))
def frost(e,t):
    dx,dy=travel(t,'bite',602,.93,1.97)
    a=times(t,586,621,4.9,5.6,1.12)
    e.flood(DEEP)
    x=1191+dx*.19;y=524+.23*dy
    winter.pearl(e,t,x,y,2324,2.65+1.24*a,False)
    e.box(954,y,2002,449,SOOT)
    txt(e,'winter',495+.068*dx,y+10,786,VELLUM,117)
    coat(e,t,0,x,y,571,571,(VELLUM,SOOT,ACID,KOBE),t*.19,6,.91,plate='specimens',crop=(.0,.5,.498,.499))
    e.disk(x,y,186,SOOT)
    spark(e,x,y,132,ACID)
    w=single(t,(587,18),(598,85),(605,379),(614,681),(624,764))
    # The two banks leave a slit of clear paper through to the next image.
    for j in (-1,1):
        v=538+j*(618-w*.114)+.19*dy
        e.box(960,v,2120,318,SOOT)
        e.im('canines',937+47*j+129*a,v-j*(142+w*.466),2173,w,'f0f9ff',rot=180 if j==1 else 0)
    column(e,4,1672,512,55,VELLUM,312)
    runner(e,t,601,121,328,1781,328,ACID,VELLUM)
    ink(e,.244,.062,.017,.046,(x,y))
DRAW=dict(snow=snow,melt=melt,facet=facet,receipt=pearl,frost=frost)
def teeth(e,t):
    dx,dy=travel(t,'bite',622,.95,1.42)
    a=times(t,608,649,4.73,6.,1.4)
    x=1041+.39*dx;y=494+.14*dy
    e.flood(KOBE)
    e.im('glyphs',861,489+.68*dy,1822,col=SOOT)
    e.box(968,535,2094,512,'741344')
    txt(e,'letterbox',1711,704,842,ACID,87,90)
    s=single(t,(606,1496),(615,973),(625,689),(638,551),(652,452))
    q=single(t,(607,.69),(619,.48),(625,.24),(631,.07),(636,.028),(648,.019))
    z=settle(t,628,.69,19,17,.264,.51,'critical')
    paper.envelope(e,t,x,y+82,s,-7+8*a,-24+25*a,11-21*a,INKSET,lid=q,wing=.98-.12*(1.-a),tongue=max(0.,-z),source=key(485),seal=.83*a)

    z=settle(t,621,1248,15,15,.312,.52)
    x1=951+z+.133*dx
    jaw=single(e.f,(604,237),(613,355),(621,161),(627,119),(635,209),(642,416),(650,631))
    txt(e,'ghoul',x1+11,537,1763,SOOT,539)
    txt(e,'ghoul',x1,520,1763,ACID,539)
    if STRONG:
        e.mask('vi/ghoul',x1,520,1763,539)
        e.im('journal',964+.173*dx,527+.273*dy,1824,col=SOOT,alpha=.256)
        e.unmask()
    # Closing opaque teeth progressively steal the letters' reading space.
    for i in [-1,1]:
        r=single(e.f-1.6*(1+i),(604,-67),(618,23),(631,-55),(641,117))
        h=jaw+22*i
        cy=542+i*(472-h*.37)
        e.box(960,542+i*542,2161,182,SOOT)
        e.im('canines',974-73*i+r,cy,2491,h,VELLUM,rot=180 if i>0 else 0)
        pr(e,'keystrip',948-r*i,542+i*464,1754,KOBE,17)
    e.box(943,843,758,77,SOOT)
    e.im('hunger',946,840,654,53,VELLUM)
    folio(e,t,276,199,277,5,615,VELLUM,SOOT,KOBE,n=4)
    ink(e,.264,.071,.017,.081,(x,y))
def feeding(e,t):
    dx,dy=travel(t,'swallow',656,1.,1.62)
    m=haunt.bite(t)
    x=707+dx*.25;y=517+.293*dy
    e.flood(SOOT)
    e.box(x-189,511,789,1573,KOBE,rot=13)
    e.cut(x-189,511,789,1573,rot=13)
    chart(e,t,6,x,y,1433,ACID,KOBE,0,.889)
    e.uncut()
    txt(e,'bite',1453+.31*dx,492,718,KOBE,798)
    hx=1154+dx*.44;hy=591+.37*dy
    tx.veins(e,t,'hand',hx+23,hy+29,2140,1427,4,(SOOT,VELLUM,'960552','fb1369'),haunt.bite(t-1.87),.91,1.23,.77,bands=296.)
    tx.veins(e,t,'hand',hx,hy,2140,1427,4,(ACID,SOOT,VELLUM,KOBE),m,1.,.99,1.76,bands=316.)
    hue=ACID if e.f<658.5 else VELLUM
    # The plant is a single negative sliding between foreground and background.
    vignette(e,3,x-13,y+9,1137,SOOT,r=-14+14*m)
    vignette(e,3,x,y,1137,hue,r=-14+14*m,contrast=1.31)
    coat(e,t,1,x,y,1137,1137,(SOOT,hue,KOBE,ACID),m*2.6,-14+14*m,.75,'specimens',(.001,.501,.498,.498))

    # The two cyan hairlines close on the fingertip at different dates.
    for j in (-1,1):
        c=1.-haunt.bite(t-j*1.35*rail.TRAIL)
        u0=y+j*(74+c*307)
        thread(e,x,u0,1770,u0,VELLUM,1.23,18)
    txt(e,'letterbox',1443+.211*dx,941,710,VELLUM,102,minor=True)
    folio(e,t,183,894,218,5,648,SOOT,VELLUM,ACID,-2,3)
    mill(e,t,5,1462,91,615,VELLUM,ACID,649)
    ink(e,.31,.062,.024,.061,(x,y))
def blank(e,t):
    dx,dy=travel(t,'swallow',678,1.,1.21)
    e.flood(SOOT)
    w=single(e.f,(660,2471),(668,2106),(675,1427),(680,1092),(685,347),(691,0))
    cx=1066+.16*dx
    e.box(cx,539,w,981,KOBE)
    e.cut(cx,543,w,950)
    e.im('cirrus',909+.54*dx,562+.34*dy,2344,col='350721',hi=KOBE,contrast=1.78)
    txt(e,'ghoul',982+dx*.183,530,2271,ACID,727)
    e.uncut()
    a=single(e.f,(657,-718),(667,-171),(674,81),(682,196),(687,215),(697,238))
    X=801+a;Y=539-.122*a
    S=single(e.f,(663,1526),(672,1251),(682,783),(688,689),(697,648))
    e.im('swiftpaper',X,Y,S,col=VELLUM,rot=-23)
    e.im('courier',X,Y,S,col=SOOT,rot=-23,contrast=1.41)
    e.mask('swiftpaper',X,Y,S,rot=-23)
    q=single(e.f,(662,-.25),(670,.088),(679,.681),(684,.997),(689,1.47))
    e.cut(X+S*(q-1.49),Y,S*2.,S*1.68,rot=-12.)
    e.flood(VELLUM)
    e.im('canines',X-S*.86+q*S,Y-113,S*.81,553,KOBE,rot=87.5)
    e.reset()
    for i in (-1,1):
        p=979+i*w/2
        thread(e,p,43,p,1029,ACID,2.35,16)
        e.box(p,568,29,61,VELLUM)
    if e.f<683.5:
        mill(e,t,5,443,987,604,SOOT,VELLUM,674)
        txt(e,'letterbox',1516+.14*dx,168,542,VELLUM,76,minor=True)
    ink(e,.244,.067,.017,.041,(X,Y))
def ghost(e,t):
    dx,dy=travel(t,'wisp',696,.98,1.99)
    u=at(t,678,723)
    k=e.f
    x=1015+.193*dx;y=495+.112*dy
    e.flood(VELLUM)
    # In the void left by a swallow, one short trace of the other side.
    w=single(k,(681,1081),(687,548),(695,159),(700,69),(707,31),(715,9),(722,0))
    e.cut(x,y,w,557)
    if inkflight.WRAP and key(664) in e.texs:
        e.im(key(664),x-dx*.15,y,2257,1331,SOOT,VELLUM,src=2,contrast=1.11)
    e.uncut()
    e.im('swiftpaper',x,y,651,col=VELLUM,rot=-23)
    z=single(k,(683,0),(691,.07),(695,.81),(700,.89),(704,.66),(711,.44),(716,.12),(721,0))
    # White paper precedes the body. Keep the original jointed wings.
    span=single(k,(680,471),(691,341),(699,205),(703,194),(710,274),(717,689),(727,1150))
    moth(e,t,x,y,span,8.-13.*u,21-30*u,-21+32*u,(VELLUM,SOOT,KOBE,ACID),z)
    if rail.DETAIL:
        length=single(k,(683,888),(691,633),(698,249),(708,131),(720,63))
        for i in(-1,1):
            e.box(x+i*(216+length*.45),y,length,1.39,KOBE)
            cross(e,x+i*(216+length),y,20,KOBE,1.29)
        e.disk(x,y,19,SOOT)
        spark(e,x,y,13,ACID)
    txt(e,'sound',x,706+.09*dy,337,SOOT,14,minor=True)
    # The negative word is almost gone, the last stroke outlives its ink.
    s0=single(k,(682,.26),(689,.55),(695,.277),(701,.19),(710,.39),(717,.88))
    txt(e,'trace',967+.21*dx,492,1662,KOBE,491,alpha=s0)
    ink(e,.119,.033,.017,.025,(x,y))
def shade(e,t):
    dx,dy=travel(t,'wisp',730,.88,1.65)
    v=times(t,706,749,4.91,3.66,.72)
    x=554+.235*dx;y=539+.18*dy
    e.flood(SOOT)
    w=single(e.f,(707,218),(717,451),(724,623),(732,694),(739,916),(748,1941))
    e.cut(x,y,w,1061)
    e.im('spire',934+.26*dx,744+.41*dy,2247,1498,KOBE)
    vignette(e,4,x,y,1366,VELLUM,r=-6.1)
    e.uncut()
    e.box(x+w*.5,y,2.,1081,VELLUM)
    coat(e,t,0,x,y,549,549,(SOOT,VELLUM,KOBE,ACID),.071*t,2,.851,'specimens',(.501,.001,.498,.498))
    for i in (2,1,0):
        a=far(t-i*2.67*rail.TRAIL,'wisp',730,.683,1.56)
        z=1093+.694*a
        if i==0:
            pos0=single(e.f,(706,2823),(713,2234),(718,1573),(723,1148),(726,1103),(734,1047),(738,922),(742,484),(749,-673))
            z=ac.mix(z,pos0)
        if not i:
            txt(e,'ghost',z+4,581,1434,SOOT,435)
            txt(e,'ghost',z-4,572,1433,SOOT,437)
        txt(e,'trace' if i else 'ghost',z,577-91*i,1425,ACID if i else VELLUM,429,alpha=1.-.226*i)
    e.box(197,617,139,468,VELLUM)
    pr(e,'vert6',199,618,98,SOOT,394)
    txt(e,'empty',1467+.17*dx,891,619,VELLUM,61)
    mill(e,t,6,1526,149,531,ACID,VELLUM,721)
    ink(e,.277,.045,.018,.048,(x,y))
def wick(e,t):
    dx,dy=travel(t,'flare',752,.94,2.11)
    v=at(t,740,767);x=545+.297*dx;y=497+.22*dy
    e.flood(SOOT)
    e.box(605,536,1121,1059,KOBE)
    e.cut(602,535,1116,1053)
    e.im('sines',1096+dx*.093,615+.32*dy,2466,746,ACID,alpha=.73)
    e.uncut()
    coat(e,t,1,x,y,1734,1734,(SOOT,VELLUM,KOBE,ACID),v*6.33,0,.571,'specimens',(.501,.001,.498,.498))
    moth(e,t,x-388*v,y+45,708+1438*v,-12.,22.,18.,(SOOT,VELLUM,KOBE,ACID),.854)
    txt(e,'silence',1486+.16*dx,551,581,VELLUM,139)
    tx.voices(e,t,934,1269+.13*dy,2167,469+v*625,(SOOT,'1458aa','baffe0'),.21,.01,1.57,-.07,.26)
    thread(e,1184,52,1184,1024,ACID,1.38,12)
    u=at(t,752,766)
    tinder(e,t,1184,959,407,837,u,(KOBE,'31d5ae',VELLUM),.053,.923)
    spark(e,1184,922-666*v,36+49*v,'68ffbf')
    txt(e,'note',1509,706,534,'d8f4fa',28,minor=True)
    ink(e,.295,.074,.021,.044,(x,y))
DRAW.update(teeth=teeth,feeding=feeding,blank=blank,invisible=ghost,shade=shade,wick=wick)
def fire(e,t):
    dx,dy=travel(t,'flare',775,.97,1.86)
    v=at(t,753,799)
    mx,my=ac.coal(e.f)
    x=1338+dx*.28+mx*.81*ac.ACT;y=583+.205*dy+my*.69*ac.ACT
    e.flood(SOOT)
    e.box(1439,533,574,1317,KOBE)
    # Leading heat spine from the preceding wing tip.
    e.box(1186,517,4,1103,ACID)
    chart(e,t,0,x,566,1181,ACID,SOOT,0,.784)
    elemental.walls(e,t,1489+dx*.11,1234+.173*dy,1011,477+501*v,v,1.21,-.08)
    u=single(e.f,(750,.013),(759,.193),(766,.714),(776,1.045),(785,1.28),(795,1.43))
    tinder(e,t,1262+156*v,1063+dy*.134,773+412*v,963+305*v,u,(KOBE,'12ffba',VELLUM),.072,.942)
    vignette(e,5,x+32,y-12,919,SOOT,r=-6+4*v)
    vignette(e,5,x+19,y-21,932,ACID,r=-6+4*v)
    coat(e,t,1,x+19,y-21,932,932,(SOOT,VELLUM,KOBE,ACID),t*.14,-6+4*v,.78,'specimens',(.501,.501,.498,.498))
    # The baseline of each word rises towards the preceding one. At the
    # crest, the type itself becomes a set of contracting vapour columns.
    a,w=ac.wall(e.f);k,l=ac.wall(e.f-3.24*rail.TRAIL)
    sx=ac.mix(611+.18*dx,591+.195*a)
    sy=ac.mix(318+.1*dy,314+1.13*w-.149*a)
    ax=ac.mix(574+.137*dx,569+.166*k)
    ay=ac.mix(714+.25*dy,689+1.39*l-.14*k)
    level=single(e.f,(750,.13),(764,.89),(772,.041),(778,.0),(782,.086),(788,.574),(795,1.04),(800,.88))
    if STRONG:
        txt(e,'flame',sx+5,sy+6,1016,KOBE,373)
        fireprint(e,t,'vi/flame',sx,sy,1016,373,0,level,('1cefc7',KOBE,VELLUM))
        txt(e,'wall',ax+6,ay+5,942,KOBE,414)
        fireprint(e,t,'vi/wall',ax,ay,942,414,0,level*.83,(VELLUM,KOBE,ACID))
    tx.voices(e,t,1281+dx*.19,1392,1826,367+259*v,(KOBE,'119a74','8cffe4'),-.24,.27,2.31,.061,-17,.926)
    e.box(418,992,701,66,SOOT)
    txt(e,'heatline',422,992,637,ACID,44,minor=True)
    mill(e,t,7,426,81,673,VELLUM,ACID,768)
    column(e,7,1818,784,57,VELLUM,357)
    ink(e,.252,.074,.021,.076,(x,y))
def pyre(e,t):
    dx,dy=travel(t,'wall',806,.92,.82)
    v=times(t,790,828,5.6,4.4,1.27)
    e.flood(ACID)
    x=946+.34*dx;y=467+.52*dy
    e.im('matrix',1501+dx*.68,459+dy*.63,753,col=KOBE)
    txt(e,'wall',x,y,1887,SOOT,852)
    if STRONG:
        e.mask('vi/wall',x,y,1887,852)
        e.im('cirrus',1058+dx,637+dy*.799,2139,col=SOOT,hi=KOBE,contrast=1.83)
        txt(e,'heat',x,511+.48*dy,1934,ACID,348)
        e.unmask()
    elemental.walls(e,t,1086,1291+dy*.216,1931,655+471*v,v,1.11,-.027,1.13)
    tinder(e,t,1489,1102,1389,1258+451*v,1.22,(SOOT,KOBE,VELLUM),-.23,.868)
    vignette(e,5,1633+.223*dx,799+.274*dy,824,VELLUM,r=6-13*v,alpha=.964)
    txt(e,'fire',524+.157*dx,804+.284*dy,656,SOOT,202)
    folio(e,t,1741,143,215,7,799,SOOT,ACID,VELLUM,n=3)
    ink(e,.238,.069,.023,.056,(1121,582))
DRAW.update(flames=fire,pyre=pyre)
