"""V–VIII. Quiet space becomes the missing letter. The crease returns as fire."""
import os as _os
LIFT=min(1.,max(0.,float(_os.getenv('IRIS_INK_LIFT','1'))))
from dispatch6 import *
from enamel7 import jewel,die,crown,relic,solar
from tide7 import el,pin,azimuth
from opticsbench import coat,moth,fireprint,tinder
from dolly import glide as pulse_speed
import haunt,winter,elemental
from winter import PEARL,CORN,SUN,DEEP
def snow(e,t):
    dx,dy=travel(t,'constellate',480,.82,2.)
    x=966+.36*dx;y=524+dy*.50
    a=times(t,455,509,4.8,4.7,1.19)
    e.flood(DEEP)
    import layers
    layers.bed(e,464,t)
    # Each grain now has a place on a living contour. The numeral is a
    # single small imprint in the corner, underneath the counterfoil.
    r=single(e.f,(450,1636),(464,1135),(474,518),(484,366),(493,269),(501,179),(510,31))
    winter.drifting(e,t,dx,dy,.593)
    x=single(e.f,(454,-318),(464,621),(476,871),(485,990),(491,1053),(501,1366),(513,2274))
    y=532-.31*(x-960)+dy*.213
    x,y=express.run(464,e.f,x,y)
    w=single(e.f,(451,681),(466,756),(474,1092),(481,1181),(490,1251),(496,1374),(509,2004))
    e.box(1917-r*.45,526,r,1673,KOBE,rot=22)
    e.cut(1917-r*.45,526,r-6,1673,rot=22)
    e.im('cirrus',1456+.44*dx,y,1887,col='0c2253',hi='c2e9ff',contrast=1.68)
    relic(e,3,1604-.28*r,467,1159,SOOT,ang=-22+.57*(t-470))
    e.uncut()
    el(e,'bathymetry',x-37,y-46,w*1.14,KOBE,r=24*a-32,alpha=.78)
    el(e,'staves',1067+.327*dx,y+18,2431,VELLUM,453,-16,alpha=.783)
    e.disk(x,y,w*1.418,ACID,h=w*.53,stroke=1.69,rot=-14.)
    e.disk(x,y,w*1.403,KOBE,h=w*.517,stroke=2.26,rot=-14.)
    if rail.DETAIL:
        e.disk(x-98,y+27,505,DEEP)
        el(e,'dial360',x-98,y+27,581,KOBE,r=-t*.9,alpha=.762)
        for j in range(3):
            x0=133+j*72+settle(e.f-j*1.67,470,-357,21,14,.25,.36)
            x2=x0+.23*dx
            e.path(x0,221,x2,832,1.91,KOBE)
            import registration2
            if registration2.DETAIL:
                import vignettes2
                vignettes2.small(e,464,j,(23,6,8)[j],x0,179,56,SOOT,VELLUM,ACID)
            else:e.im('mark'+str(2+j),x0,179,56,col=ACID)
            e.disk(x2,832,16,VELLUM)
    aa=fall(e.f,458,479,2.02)
    snowout=at(e.f,490,508)
    e.im('swift',x,y,w,2*w/3,KOBE,alpha=aa*(1.-snowout))
    tx.particles(e,t,x,y,w,w*.664,(PEARL,CORN,SUN),aa,snowout,1.791,.924,.225*(1.-aa)+.061+.39*snowout,which=1)
    # Ink and warm light are on different exposures. The small shoulder
    # stamp passes where the bird will be, while the loose particles slip off.
    e.im('courier',x,y,w,2*w/3,DEEP,alpha=aa*.589*(1.-snowout),contrast=1.53,dots=3.71,amt=.61)
    if rail.DETAIL:
        kx=x+w*.377
        ky=y-w*.168
        signal(e,t,kx,ky,143,ACID,VELLUM,2.11)
        spark(e,kx,ky,71,ACID,DEEP)
        thread(e,390,951,1652,153,VELLUM,1.45,8,.73)
        azimuth(e,e.f,472,451,967,0,1.104,VELLUM,ACID,1.71)
        e.box(455,922,517,57,DEEP,alpha=.96)
        el(e,'engraved',455,922,456,VELLUM,21)
        mill(e,t,4,498,103,629,VELLUM,ACID,473)
        e.im('mark4',119,958,92,col=ACID)
        e.disk(119,958,114,VELLUM,stroke=2.1)
    z=settle(e.f-1.43*rail.TRAIL,472,661,20,19,.271,.36)
    if STRONG:
        with mount(e,Link(1531+z,863,-8,1)):
            e.box(0,12,543,217,DEEP)
            e.rect(0,12,533,207,VELLUM,stroke=2.22)
            el(e,'spec',-4,-55,412,ACID,36)
            txt(e,'letter',-4,28,456,VELLUM,57)
            e.im('grace',-3,87,249,32,ACID)
    ink(e,.155,.042,.019,.031,(x,y))
    e.pins[464]=(x,y)
    import layers
    layers.face(e,464,t,x,y)
DRAW=dict(snow=snow)
def facet(e,t):
    dx,dy=travel(t,'melt',536,.57,1.4)
    u=times(t,520,567,4.73,6.07,1.71)
    e.flood(VELLUM)
    import layers
    layers.bed(e,527,t)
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
    x,y=express.run(527,e.f,x,y)
    # Individual wire facets keep a trace of the previous tide line.
    e.disk(x+176,468,1417,KOBE,h=476,stroke=2.13,rot=-22)
    e.disk(x+176,468,1463,SOOT,h=501,stroke=1.72,rot=-22)
    if rail.DETAIL:
        runner(e,t,532,1063,235,1841,235,SOOT,KOBE)
        e.box(1541,469,2.,836,KOBE)
        for k in range(3):
            xx=1374+154*k+.311*a;yy=527+73*k+settle(t-k*1.69,535,-482,17,15,.235,.271)
            d=232-k*41
            e.disk(xx,yy,d+14,SOOT,stroke=1.32)
            relic(e,3,xx,yy,d,KOBE,ang=k*15+u*42.)
            spark(e,xx,yy,29,SOOT)
            thread(e,xx,yy-21,xx,243,KOBE,1.57,14)
        chart(e,t,3,1599+a*.21,863,381,KOBE,SOOT,0,.92)
        azimuth(e,t,536,1517,975,0,1.24,SOOT,KOBE)
        el(e,'spec',1509,316,335,KOBE,25)
    e.box(1553,127,581,155,VELLUM,alpha=.945)
    txt(e,'flake',1371+a*.12,135,91,SOOT,124)
    txt(e,'one',1651-.084*a,142,327,SOOT,53,minor=True)
    aa,bb,cc=ac.ice(e.f)
    fold=single(t,(524,-.092),(532,.059),(540,.122),(550,.419),(561,.91),(567,1.06))
    s=single(t,(522,1480),(533,787),(541,570),(551,522),(567,236))
    x+=ac.ACT*aa*.793;y+=ac.ACT*bb*.641
    paper.snowgear(e,t,x,y,s,61-82*u,-22+46*u,4+53*u+cc*ac.ACT,INKSET,fold)
    e.disk(x,y,129,SOOT);sparkle(e,x,y,77,ACID,148)

    folio(e,t,359,967,355,4,531,VELLUM,SOOT,KOBE,n=4)
    ink(e,.216,.085,.018,.044,(x,y))
    e.pins[527]=(x,y)
    import layers
    layers.face(e,527,t,x,y)
def pearl(e,t):
    dx,dy=travel(t,'receive',568,.923,2.19)
    u=times(t,549,598,3.94,6.9,1.44)
    import reink
    b,p,c,g=(VELLUM,SOOT,KOBE,ACID) if not reink.side(e,e.f>=577.5) else (SOOT,VELLUM,ACID,KOBE)
    x=1031+.258*dx;y=395+.249*dy
    x,y=express.run(557,e.f,x,y)
    e.flood(b)
    import layers
    layers.bed(e,557,t)
    # A sharply folded envelope is torn open along the top edge of the bevel.
    k=single(t,(550,-2063),(561,-302),(569,-32),(575,7),(582,61),(588,258),(605,2149))
    e.box(x-173,y-275,2333,1013,SOOT,rot=-18)
    e.cut(x-173,y-275,2316,995,rot=-18)
    el(e,'newspaper',x+.4*k,y+94,1995,KOBE,1274,-18)
    e.im('cirrus',x,y+157,2066,col='1e4381',hi='cce6ff',alpha=.64,rot=-18)
    e.uncut()
    e.box(x-171,y-273,1702,759,KOBE,rot=-18)
    # The imprint from the previous bird appears inside the shell.
    coat(e,t,0,x,y,1126,1126,(p,b,c,g),u*1.34,8,.675)
    pr(e,'lidMesh',x,y,1439,p,None,7+21*u,alpha=.82)
    chart(e,t,5,x+58,y,1627,p,g,0,.631)
    vignette(e,2,x-31,y+88,1141,DEEP,r=-7+15*u,contrast=1.68)
    vignette(e,2,x-19,y+83,1111,'fbf5df',r=-7+15*u,contrast=1.38)
    if LIFT:
        e.cut(x-11,y+46,1060,1003,kind=2,rev=True)
        e.flood(b,.914*LIFT)
        if b==VELLUM:
            # A blue fold tangent to a narrow second impression. The
            # line rides the *same* key as the shell, including its exit.
            e.box(x-140,y-174,2810,1368,'2e61a3',rot=-18,alpha=.786*LIFT)
            e.disk(x-5,y+59,1068,'163473',h=1015,alpha=.85*LIFT)
            e.disk(x-4,y+56,1092,'fbf5df',h=1043,stroke=2.1,alpha=.80*LIFT)
        e.uncut()
        e.cut(x-11,y+46,1060,1003,kind=2)
        e.disk(x-11,y+46,1060,b,h=1003,alpha=(.035 if b==VELLUM else .19)*LIFT)
        e.uncut()
    thread(e,-351,361,949,870,p,3.42)
    thread(e,949,870,2224,13,p,3.42)
    thread(e,975,883,2201,58,c,1.81)
    e.box(461,593,2218,117,DEEP,rot=21)
    e.box(461,593,2218,103,ACID,rot=21)
    zFeed=express.K*746*(.51-express.tide((e.f-558.71)/34.,'beam'))
    el(e,'edge',419+k*.419+zFeed,575+zFeed*.383864,2844,DEEP,89,21)
    if express.passage.DESIGN:
        # Small scale on the same incline as the incoming strip.
        if rail.DETAIL:
            with mount(e,Link(1517,182,21,1.)):
                e.box(0,0,353,92,DEEP,alpha=.93)
                azimuth(e,e.f,567,-5,-18,0,.68,'f3eee4','85b3ff',1.83)
                pr(e,'vernier',-29,23,251,'fac75d',14)
                e.box(146,21,19,8,VELLUM)
            e.im('swift',x-519+.226*zFeed,y-89+.086*zFeed,259,col=VELLUM,rot=-18)
            runner(e,t,569,x-650,y-14,x-233,y-246,ACID,VELLUM)
    else:
        if rail.DETAIL:
            pin(e,1749,311,p,c,.971)
            import registration2
            if registration2.DETAIL and rail.DETAIL:
                import vignettes2
                vignettes2.index(e,557,1545,202,429,88,p,c)
            else:el(e,'watersteps',1545,202,429,p,88)
            azimuth(e,e.f,567,1482,279,0,.786,p,g,1.83)
            e.im('swift',x-519+.226*zFeed,y-89+.086*zFeed,296,col=VELLUM,rot=-18)
            runner(e,t,569,x-650,y-14,x-233,y-246,ACID,VELLUM)
            e.box(293,182,541,232,DEEP)
            el(e,'spec',263,107,383,ACID,36)
            txt(e,'you',283+.117*k,164,407,VELLUM,64,minor=True)
            el(e,'ibis',273,246,393,VELLUM,32)

        e.box(1621,969,517,91,b)
        mill(e,t,4,1621,987,416,p,c,571)
    s=single(t,(548,115),(554,182),(563,269),(577,332),(589,518),(601,855))
    h=settle(t,570,627,19,17.8,.238,.64,'elastic')
    y1=y+h+141+69*wind(t,576,596,2.71)
    # A second illuminated rim advances on the shell's relief.
    winter.pearl(e,t,x,y1,s,2.7+u*2.22)
    coat(e,t,2,x,y1,s*.96,s*.96,(p,b,'5c72ed','ffdf8a'),t*.209,0,.92)
    e.raise_depth()
    e.flower(part='swoop',x=x-46,y=y1-35-(s*.53 if express.passage.DESIGN else 0.),s=343 if express.passage.DESIGN else 412,cam=5.,tilt=12,yaw=5,turn=-17+8*u,
             phase=119+93*u,wave=.69,width=.35,twist=.113,runs=2.1,z=.32,
             style=1,rgbx=c,ink=b,foil='track4',printx=(4,-.79*u,1.43,28))
    e.raise_depth()

    if express.passage.DESIGN:
        import margins3
        margins3.address(e,t,b,p,c,g,x,y1,s,k,DEEP,SOOT)
    else:
        with mount(e,Link(287+.058*k,873,-7,.84)):
            e.box(0,22,611,248,DEEP)
            e.box(-9,21,587,239,b)
            txt(e,'thank',0,-14,393,p,108)
            runner(e,t,571,-331,86,257,86,p,c)
            txt(e,'pay',-59,113,359,p,28,minor=True)
        shift=express.K*(express.tide((e.f-561.38)/32.,'cast')-.43)
        e.im('mark4',1647+174*shift,741+.221*dy-97*shift,114,col=p)
        el(e,'dial360',1647+174*shift,741+.221*dy-97*shift,259,p,r=41+121*u+148*shift)
        folio(e,t,839,968,225,4,566,p,b,c,n=3)
    ink(e,.26,.064,.021,.035,(x,y1))
    e.taps['pearl']=s
    e.pins[557]=(x,y1)
    import layers
    layers.face(e,557,t,x,y1)
def frost(e,t):
    dx,dy=travel(t,'bite',602,.93,1.97)
    a=times(t,586,621,4.9,5.6,1.12)
    e.flood(DEEP)
    import layers
    layers.bed(e,592,t)
    x=1191+dx*.19;y=524+.23*dy
    x,y=express.run(592,e.f,x,y)
    winter.pearl(e,t,x,y,2324,2.65+1.24*a,False)
    e.box(954,y,2002,449,SOOT)
    # Counter teeth leave a gap whose shape is transferred to the flytrap.
    if rail.DETAIL:
        el(e,'staves',491+.37*dx,y,2227,VELLUM,428,7,alpha=.75)
        pr(e,'ruler2',454,y+108,772,KOBE,21)
        el(e,'perforator',287,y-96,339,ACID,88)
        vignette(e,3,722,y+61,556,VELLUM,r=133.-43.*a)
        pin(e,414,y-109,VELLUM,ACID,.833)
    txt(e,'winter',326+.068*dx,y+37,447,VELLUM,67)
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
    e.pins[592]=(x,y)
    import layers
    layers.face(e,592,t,x,y)
DRAW.update(facet=facet,receipt=pearl,frost=frost)
def teeth(e,t):
    dx,dy=travel(t,'bite',622,.95,1.42)
    a=times(t,608,649,4.73,6.,1.4)
    x=1041+.39*dx;y=494+.14*dy
    x,y=express.run(613,e.f,x,y)
    e.flood(KOBE)
    import layers
    layers.bed(e,613,t)
    el(e,'newspaper',861,489+.68*dy,1834,SOOT,1184,-7,alpha=.72)
    e.box(968,535,2094,512,'741344')
    # A flytrap opens behind the message. Two offset combs are the teeth.
    e.im('guilloche',x-129,y,1564,col=KOBE,rot=-22+66*a)
    e.disk(x,y,1384,SOOT,h=641,stroke=2.4,rot=13)
    vignette(e,3,x-178,y+67,1748,ACID,r=24*a-41,contrast=1.69)
    e.im('sines',1321+.55*dx,y,1618,419,VELLUM,rot=19,alpha=.36)
    if rail.DETAIL:el(e,'engraved',1818,639,413,ACID,24,90)
    s=single(t,(606,1496),(615,973),(625,689),(638,551),(652,452))
    q=single(t,(607,.69),(619,.48),(625,.24),(631,.07),(636,.028),(648,.019))
    z=settle(t,628,.69,19,17,.264,.51,'critical')
    paper.envelope(e,t,x,y+82,s,-7+8*a,-24+25*a,11-21*a,INKSET,lid=q,wing=.98-.12*(1.-a),tongue=max(0.,-z),source=key(485),seal=.83*a)

    z=settle(t,621,1248,15,15,.312,.52)
    x1=951+z+.133*dx
    jaw=single(e.f,(604,237),(613,355),(621,161),(627,119),(635,209),(642,416),(650,631))
    # Jaw-shaped cut, registered with the envelope and NOT with a word.
    with mount(e,Link(1497+.289*z,695+.132*dy,-13,.731)):
        e.box(0,0,553,291,SOOT)
        e.box(0,-132,559,7,KOBE)
        if rail.DETAIL:
            el(e,'perforator',91,87,292,ACID,61)
            pr(e,'etch5',-182,79,106,VELLUM,r=t*1.16)
        txt(e,'ghoul',-6,-44,407,ACID,109)
        for j in range(8):
            e.disk(-267,124-j*34,21,KOBE)
    if rail.DETAIL:
        el(e,'staves',x1-321,564,2057,KOBE,387,12,alpha=.692)
        runner(e,t,620,195,569,948,283,ACID,VELLUM,1.82)
        pin(e,1365,321,ACID,VELLUM,.83)
        pr(e,'ruler2',1444,228,529,VELLUM,28)
        azimuth(e,t,625,343,852,-3,1.06,ACID,KOBE)
    for i in [-1,1]:
        if rail.DETAIL:
            tooth=single(e.f,(603,-361),(617,-103),(631,36),(648,517))
            e.im('canines',431+i*tooth,530+413*i,1451,jaw*.847,ACID,rot=180 if i>0 else 0)
        r=single(e.f-1.6*(1+i),(604,-67),(618,23),(631,-55),(641,117))
        h=jaw+22*i
        cy=542+i*(472-h*.37)
        e.box(960,542+i*542,2161,182,SOOT)
        e.im('canines',974-73*i+r,cy,2491,h,VELLUM,rot=180 if i>0 else 0)
        pr(e,'keystrip',948-r*i,542+i*464,1754,KOBE,17)
    e.disk(x-21,y+146,163,SOOT)
    e.disk(x-21,y+146,142,ACID,stroke=3.54)
    pr(e,'etch0',x-21,y+146,119,VELLUM,r=t*.79)
    e.im('hunger',846,811,319,32,SOOT,rot=-4)
    import registration2
    if registration2.DETAIL:
        import fieldwork
        hx,hy,tilt=fieldwork.header(*e.header)
        folio(e,t,hx,hy,236,5,615,VELLUM,SOOT,KOBE,roll=tilt,n=4)
    else:folio(e,t,276,199,277,5,615,VELLUM,SOOT,KOBE,n=4)
    ink(e,.264,.071,.017,.081,(x,y))
    e.pins[613]=(x,y)
    import layers
    layers.face(e,613,t,x,y)
def feeding(e,t):
    dx,dy=travel(t,'swallow',656,1.,1.62)
    m=haunt.bite(t)
    x=707+dx*.25;y=517+.293*dy
    x,y=express.run(643,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,643,t)
    e.box(x-189,511,789,1573,KOBE,rot=13)
    e.cut(x-189,511,789,1573,rot=13)
    chart(e,t,6,x,y,1433,ACID,KOBE,0,.889)
    e.uncut()
    # Veins unfurl under a glass hand.
    el(e,'staves',1023+.481*dx,437,2557,KOBE,711,-22)
    e.im('canines',1617+.27*dx,439,863,663,KOBE,rot=84)
    if express.passage.DESIGN:
        # The large duplicate medallion is reduced to the head of the jaw.
        if rail.DETAIL:
            e.disk(1526,279,243,ACID,stroke=1.7)
            dial(e,1526,279,229,VELLUM,51*m-29.,.67)
            runner(e,t,650,1160,538,1526,279,ACID,VELLUM,1.29)
            e.im('mark5',1526,279,119,col=VELLUM,rot=-9.)
        txt(e,'bite',1784+.1*dx,229,74,VELLUM,87)
    else:
        if rail.DETAIL:
            e.disk(1425,379,612,ACID,stroke=1.6)
            dial(e,1425,379,545,VELLUM,51*m-29.)
            el(e,'shell',1425,379,657,KOBE,r=67-43*m)
            runner(e,t,650,1111,709,1663,246,ACID,VELLUM,1.29)
            e.im('mark5',1404,385,276,col=VELLUM,r=12.)
        txt(e,'bite',1794+.1*dx,219,101,VELLUM,114)
    hx=1154+dx*.44;hy=591+.37*dy
    hx,hy=express.run(643,e.f,hx,hy,2.68,.53)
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
    import registration2
    if express.passage.DESIGN:
        a0=(e.f-643.)/25.
        X=1482-.51*(express.tide(a0-.073,'draw')-.39)*216
        Y=883+.21*(express.tide(a0-.148,'carry')-.38)*145
        e.box(X,Y,384,58,SOOT,alpha=.962)
        e.box(X-194,Y,5,58,ACID)
        e.box(X+194,Y,2,58,VELLUM)
        txt(e,'letterbox',X,Y,351,VELLUM,45,minor=True)
    else:
        if registration2.DETAIL and rail.DETAIL:
            # Ink reserve printed with the address. Keep the moving music
            # staff out of its counters, even before the blue hand leaves.
            X=1543+.082*dx
            e.box(X,941,490,73,SOOT,alpha=.926)
            e.box(X-251,941,7,73,ACID)
            e.box(X+251,941,3,73,VELLUM)
        txt(e,'letterbox',1543+.082*dx,941,463,VELLUM,61,minor=True)
    folio(e,t,183,894,218,5,648,SOOT,VELLUM,ACID,-2,3)
    mill(e,t,5,1447,92,431,VELLUM,ACID,649) if express.passage.DESIGN else mill(e,t,5,1462,91,615,VELLUM,ACID,649)
    ink(e,.31,.062,.024,.061,(x,y))
    e.pins[643]=(x,y)
    import layers
    layers.face(e,643,t,x,y)
def blank(e,t):
    dx,dy=travel(t,'swallow',678,1.,1.21)
    e.flood(SOOT)
    import layers
    import motion5
    from nulls import mount
    with mount(e,motion5.relief(e.f,668,.59)):layers.bed(e,668,t)
    w=single(e.f,(660,2471),(668,2106),(675,1427),(680,1092),(685,347),(691,0))
    cx=1066+.16*dx
    e.box(cx,539,w,981,KOBE)
    e.cut(cx,543,w,950)
    e.im('cirrus',909+.54*dx,562+.34*dy,2344,col='350721',hi=KOBE,contrast=1.78)
    # An unprinted flight at a 2-frame remove lies along the red edge.
    el(e,'edge',1007+dx*.683,537,2594,ACID,331,-16)
    e.im('swiftpaper',841+.57*dx,543,1781,col=SOOT,rot=-11)
    e.im('courier',841+.57*dx,543,1781,col=KOBE,rot=-11,dots=5,amt=.87)
    e.uncut()
    a=single(e.f,(657,-718),(667,-171),(674,81),(682,196),(687,215),(697,238))
    X=801+a;Y=539-.122*a
    X,Y=motion5.localpin(668,e.f)
    S=motion5.plumage(e.f)
    angle=motion5.incidence(e.f)
    e.im('swiftpaper',X,Y,S,col=VELLUM,rot=angle)
    e.im('courier',X,Y,S,col=SOOT,rot=angle,contrast=1.41)
    e.mask('swiftpaper',X,Y,S,rot=angle)
    q=single(e.f,(662,-.25),(670,.088),(679,.681),(684,.997),(689,1.47))
    e.cut(X+S*(q-1.49),Y,S*2.,S*1.68,rot=-12.)
    e.flood(VELLUM)
    e.im('canines',X-S*.86+q*S,Y-113,S*.81,553,KOBE,rot=87.5)
    e.reset()
    for i in (-1,1):
        p=cx+i*w/2
        thread(e,p,43,p,1029,ACID,2.35,16)
        e.box(p,568,29,61,VELLUM)
        if rail.DETAIL:
            pr(e,'ruler2',p+i*27,524,793,VELLUM,31,90)
            for l in range(3):
                import registration2
                if registration2.DETAIL:
                    import vignettes2
                    vignettes2.small(e,668,l,((23,10,11) if i<0 else (12,11,0))[l],p-i*41,914-72*l,41,ACID,SOOT,'960552')
                else:
                    e.disk(p-i*41,914-72*l,49,ACID)
                    e.im('mark'+str(3+l),p-i*41,914-72*l,37,col=SOOT)
            crown(e,t,X,Y,403,VELLUM,KOBE,17-11*q,8) if i==1 else None
    if e.f<683.5:
        mill(e,t,5,443,987,604,SOOT,VELLUM,674)
        el(e,'register',1646+.14*dx,134,294,ACID,87)
    ink(e,.244,.067,.017,.041,(X,Y))
    e.pins[668]=(X,Y)
    import layers
    far=motion5.relief(e.f,668,1.29)
    with mount(e,far):layers.face(e,668,t,*motion5.inverse(far).at(X,Y))
def ghost(e,t):
    dx,dy=travel(t,'wisp',696,.98,1.99)
    u=at(t,678,723)
    k=e.f
    x=1015+.193*dx;y=495+.112*dy
    import motion5
    from nulls import mount
    x,y=motion5.localpin(687,e.f)
    e.box(960,540,4512,2940,VELLUM)
    import layers
    with mount(e,motion5.relief(e.f,687,.56)):layers.bed(e,687,t)
    # In the void left by a swallow, one short trace of the other side.
    w=single(k,(681,1051),(687,654),(691,458),(695,211),(700,66),(707,11),(715,0),(722,0))
    # Crop a travelling oval behind the breast. The negative peels from its
    # moving centre; no rectangular strip can outlive the white silhouette.
    if inkflight.WRAP and key(664) in e.texs and w>3.:
        j=single(k,(681,-16),(686,-13),(692,6),(699,36),(710,46))
        e.cut(x,y,w,.63*w,rot=j,kind=2)
        e.im(key(664),x-dx*.15,y,2257,1331,SOOT,VELLUM,src=2,contrast=1.11,alpha=.74)
        e.uncut()
    w=single(k,(681,1314),(686,1132),(689,926),(692,735),(697,540),(705,280),(716,96))
    b=single(k,(681,-1.5),(686,-5),(689,-11),(695,-19),(702,-26))
    e.im('swiftpaper',x,y,w,col=VELLUM,rot=b)
    z=single(k,(683,0),(688,.037),(691,.39),(694,.813),(700,.89),(704,.66),(711,.44),(716,.12),(721,0))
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
    # The register is almost gone. Only a cut outline and a faint arc remain.
    s0=single(k,(682,.76),(689,.45),(696,.286),(701,.164),(710,.39),(717,.88))
    el(e,'sky_ghost',x,y,833,KOBE,r=-11-74*u,alpha=s0)
    e.disk(x,y,1391,KOBE,h=265,stroke=1.39,rot=-8.1,alpha=.79)
    e.disk(x,y,1411,KOBE,h=287,stroke=1.43,rot=-8.1,alpha=.59)
    if rail.DETAIL:
        pr(e,'ruler2',476,563,379,SOOT,18)
        el(e,'credits',1444,449,114,SOOT,24)
        e.im('swift',x-513,y+64,85,col=KOBE,rot=-17)
        cross(e,330,597,24,SOOT,1.74)
        e.im('mark6',1531,437,39,col=SOOT)
        e.disk(1531,437,57,KOBE,stroke=1.34)
        pin(e,x+51,y-122,KOBE,SOOT,.76)
        thread(e,x,y-156,x,y-411,KOBE,1.28,16)
    txt(e,'trace',1429,545,307,KOBE,76,alpha=min(1.,s0*2.18))
    ink(e,.119,.033,.017,.025,(x,y))
    e.pins[687]=(x,y)
    import layers
    near=motion5.relief(e.f,687,1.43)
    with mount(e,near):layers.face(e,687,t,*motion5.inverse(near).at(x,y))
def shade(e,t):
    dx,dy=travel(t,'wisp',730,.88,1.65)
    v=times(t,706,749,4.91,3.66,.72)
    x=554+.235*dx;y=539+.18*dy
    x,y=express.run(715,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,715,t)
    w=single(e.f,(707,218),(717,451),(724,623),(732,694),(739,916),(748,1941))
    e.cut(x,y,w,1061)
    e.im('spire',934+.26*dx,744+.41*dy,2247,1498,KOBE)
    vignette(e,4,x,y,1366,VELLUM,r=-6.1,alpha=.354)
    e.uncut()
    e.box(x+w*.5,y,2.,1081,KOBE)
    coat(e,t,0,x,y,549,549,(SOOT,VELLUM,KOBE,ACID),.071*t,2,.851,'specimens',(.501,.001,.498,.498))
    pos0=single(e.f,(706,2823),(713,2234),(718,1573),(723,1148),(726,1103),(734,1047),(738,922),(742,484),(749,-673))
    # The wings and their long shadow are a single mechanical system.
    xx=ac.mix(1004+.517*dx,pos0);yy=492+.18*dy
    xx,yy=express.run(715,e.f,xx,yy,1.76,.592)
    el(e,'edge',1019+.437*dx,yy+11,2523,KOBE,197,7)
    e.im('guilloche',xx,yy,1247,col=ACID,rot=-39*v,alpha=.423)
    e.disk(xx,yy,1173,KOBE,stroke=2.1)
    e.disk(xx,yy,1361,ACID,h=553,stroke=1.97,rot=-18)
    for j in (2,1,0):
        zz=far(t-j*1.81*rail.TRAIL,'wisp',730,.71,1.34)
        u0=xx+68*j+.15*zz
        optical=(SOOT,VELLUM,KOBE,ACID) if not j else (SOOT,KOBE,ACID,KOBE)
        e.raise_depth()
        moth(e,t-j*2.24*rail.TRAIL,u0,yy+19*j,593-j*17,16-29*v+6*j,24-49*v,14-39*v,optical,.91 if not j else .45-.138*j)
        e.raise_depth()
    if rail.DETAIL:
        runner(e,t,724,461,888,1788,203,VELLUM,ACID)
        el(e,'staves',xx-28,yy+53,2074,ACID,251,9,alpha=.534)
        e.disk(xx,yy,73,VELLUM,stroke=2.43)
        spark(e,xx,yy,31,VELLUM,SOOT)
        folio(e,t,381,181,225,6,719,VELLUM,SOOT,KOBE,0,3)
        azimuth(e,t,731,1538,951,0,1.27,VELLUM,KOBE,1.92)
    txt(e,'ghost',1687-.067*pos0,787,325,VELLUM,97)
    e.box(197,617,139,468,VELLUM)
    pr(e,'vert6',199,618,98,SOOT,394)
    txt(e,'empty',1629+.023*dx,891,314,VELLUM,36)
    el(e,'engraved',1617,83,413,ACID,16)
    azimuth(e,t,724,1616,114,0,.86,VELLUM,KOBE)
    ink(e,.277,.045,.018,.048,(x,y))
    e.pins[715]=(xx,yy)
    import layers
    layers.face(e,715,t,xx,yy)
def wick(e,t):
    dx,dy=travel(t,'flare',752,.94,2.11)
    v=at(t,740,767);x=545+.297*dx;y=497+.22*dy
    x,y=express.run(744,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,744,t)
    e.box(605,536,1121,1059,KOBE)
    e.cut(602,535,1116,1053)
    e.im('sines',1096+dx*.093,615+.32*dy,2466,746,ACID,alpha=.73)
    e.uncut()
    coat(e,t,1,x,y,1734,1734,(SOOT,VELLUM,KOBE,ACID),v*6.33,0,.571,'specimens',(.501,.001,.498,.498))
    moth(e,t,x-388*v,y+45,708+1438*v,-12.,22.,18.,(SOOT,VELLUM,KOBE,ACID),.854)
    el(e,'staves',1335,482,1484,ACID,497,61,alpha=.657)
    el(e,'dial360',1256,287,681,KOBE,r=-78*v)
    pr(e,'etch5',1734,824,129,KOBE,r=26,alpha=.65)
    runner(e,t,744,1639,205,1184,663,ACID,VELLUM,1.17)
    e.box(1549,601,496,166,SOOT)
    txt(e,'silence',1537+.059*dx,585,389,VELLUM,92)
    tx.voices(e,t,934,1269+.13*dy,2167,469+v*625,(SOOT,'1458aa','baffe0'),.21,.01,1.57,-.07,.26)
    thread(e,1184,52,1184,1024,ACID,1.38,12)
    u=at(t,752,766)
    tinder(e,t,1184,959,407,837,u,(KOBE,'31d5ae',VELLUM),.053,.923)

    txt(e,'note',1547,666,428,'d8f4fa',28,minor=True)
    ink(e,.295,.074,.021,.044,(x,y))
    e.pins[744]=(x,y)
    import layers
    layers.face(e,744,t,x,y)
DRAW.update(teeth=teeth,feeding=feeding,blank=blank,invisible=ghost,shade=shade,wick=wick)
def fire(e,t):
    dx,dy=travel(t,'flare',775,.97,1.86)
    v=at(t,753,799)
    mx,my=ac.coal(e.f)
    x=1081+dx*.287+mx*.889*ac.ACT;y=478+.231*dy+my*(.52+.234*at(e.f,760,773))*ac.ACT
    x,y=express.run(761,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,761,t)
    # The furnace damper and the wicks travel on different rails.
    damp=express.tide((e.f-764.)/34.,'knife')-.48
    damper=1084+express.K*346*damp
    e.box(damper,533,1019,1622,KOBE,rot=12)
    e.cut(damper,533,1008,1617,rot=12)
    vignette(e,5,988+dx*.117,665+dy*.267,1578,SOOT,r=-23,contrast=1.74)
    e.uncut()
    # A monumental plant grows out of the bank of flame strips sampled in the music.
    e.box(1186,517,4,1103,ACID)
    chart(e,t,0,x,566,1381,ACID,SOOT,0,.836)
    el(e,'staves',773+.114*dx,525+.149*dy,2143,ACID,498,-41,alpha=.512)
    elemental.walls(e,t,1248+dx*.11,1234+.182*dy,1157,477+527*v,v,1.21,-.08)
    u=single(e.f,(750,.013),(759,.193),(766,.714),(776,1.045),(785,1.28),(795,1.43))
    tinder(e,t,972+234*v,1061+dy*.132,1017+397*v,947+373*v,u,(KOBE,'13eda9',VELLUM),.058,.998)
    # The same thin incandescent profile carries into the mane at frame 819.
    r=-11+7*v
    solar(e,2,x-9,y+14,936,SOOT,ang=r,contrast=1.47)
    solar(e,2,x,y,921,VELLUM,ang=r,contrast=1.34)
    coat(e,t,1,x,y,917,995,(SOOT,VELLUM,KOBE,ACID),t*.14,r,.68,'solstice',(.004,.468,.491,.529))
    if rail.DETAIL:
        e.disk(x+10,y+75,1274,ACID,h=407,stroke=1.96,rot=-22.)
        el(e,'staves',x,y+172,1264,VELLUM,214,-22,alpha=.71)
        folio(e,t,1614,163,239,7,769,VELLUM,SOOT,KOBE,0,3)
        for j in range(3):
            a1=-1.745+j*.431
            xx=1521+122*j;yy=531-53*j
            e.disk(xx,yy,96,VELLUM,stroke=2.1)
            e.im('mark'+str(j+6),xx,yy,74,col='53ffcf',rot=t*.38)
            thread(e,xx,yy-51,xx,265,'c5fff7',1.47,9)

    a,w=ac.wall(e.f);k,l=ac.wall(e.f-3.24*rail.TRAIL)
    sx=ac.mix(611+.18*dx,591+.195*a)
    sy=ac.mix(318+.1*dy,314+1.13*w-.149*a)
    ax=ac.mix(574+.137*dx,569+.166*k)
    ay=ac.mix(714+.25*dy,689+1.39*l-.14*k)
    level=single(e.f,(750,.13),(764,.89),(772,.041),(778,.0),(782,.086),(788,.574),(795,1.04),(800,.88))
    # A section of the fire is held on the left. At the entry and exit the
    # two anchors separate along the real wall travel. Tiny printing stays on it.
    sx-=297;sy=sn=753+.49*w-.23*a;ax-=275;ay=sn+98+.178*(l-w)
    if rail.DETAIL:
        e.box(288+.132*a,437+.2*w,401,416,'0b243a',rot=-5)
        e.cut(288+.132*a,437+.2*w,393,401,rot=-5)
        vignette(e,5,244+.22*a,502+.54*w,684,ACID,r=-9+18*v)
        e.uncut()
        el(e,'staves',512+.165*a,552+.196*w,1197,ACID,319,-19)
        e.disk(327+.11*a,392+.07*w,451,VELLUM,stroke=1.83)
        e.disk(327+.11*a,392+.07*w,415,VELLUM,stroke=1.38)
        runner(e,t,767,332+.12*a,381+.19*w,x,y+169,VELLUM,ACID,.51)
        pin(e,381+.11*a,307+.17*w,VELLUM,KOBE,.943)
    if STRONG:
        e.box(sx,sy,285,85,'06132b',rot=-5)
        fireprint(e,t,'vi/flame',sx,sy,232,67,-5,level,('1cefc7',KOBE,VELLUM))
        e.box(ax,ay,256,81,'06132b',rot=-5)
        fireprint(e,t,'vi/wall',ax,ay,208,72,-5,level*.83,(VELLUM,KOBE,ACID))
    tx.voices(e,t,1281+dx*.19,1392,1826,367+259*v,(KOBE,'119a74','8cffe4'),-.24,.27,2.31,.061,-17,.926)
    e.box(437,995,603,61,SOOT)
    txt(e,'heatline',438,992,536,ACID,36,minor=True)
    el(e,'engraved',344,73,524,VELLUM,21)
    azimuth(e,t,777,346,107,0,1.18,ACID,VELLUM,.39)
    column(e,7,1818,784,57,VELLUM,357)
    ink(e,.252,.074,.021,.076,(x,y))
    e.pins[761]=(x,y)
    import layers
    layers.face(e,761,t,x,y)
def pyre(e,t):
    dx,dy=travel(t,'wall',806,.92,.82)
    v=times(t,790,828,5.6,4.4,1.27)
    e.flood(ACID)
    import layers
    layers.bed(e,796,t)
    x=946+.34*dx;y=467+.52*dy
    x,y=express.run(796,e.f,x,y)
    e.im('matrix',1501+dx*.68,459+dy*.63,753,col=KOBE)
    # Magnified petal. A slice alternates the negative and positive exposure.
    e.box(622,527,1264,1674,SOOT,rot=-21)
    e.cut(625,527,1248,1681,rot=-21)
    solar(e,2,x-231,y+217,1738,KOBE,ang=-18,contrast=1.61)
    e.im('cirrus',1058+dx,639+dy*.799,2242,col=SOOT,hi=KOBE,contrast=1.87,alpha=.28)
    e.uncut()
    solar(e,2,x-231,y+217,1738,VELLUM,ang=-18,contrast=1.62,dots=7.4,amt=.86,alpha=.82)
    e.cut(x-344,y,441,1766,rot=-21)
    e.invert();e.box(922,544,2858,1766,'fff');e.reset()
    el(e,'staves',x,y-71,2311,SOOT,469,-33,alpha=.934)
    azimuth(e,t,808,231,378,-74,1.13,ACID,VELLUM)
    wisp=express.K*(express.tide((e.f-797.)/22.,'beam')-.51)
    smoke=express.K*(express.tide((e.f-799.12)/22.,'pickup')-.59)
    elemental.walls(e,t,1086+457*smoke,1291+dy*.216-262*smoke,1931,655+471*v,v,1.11,-.027,1.13)
    tinder(e,t,1489+367*wisp,1102-231*wisp,1389,1258+451*v,1.22,(SOOT,KOBE,VELLUM),-.23,.868)
    vignette(e,5,1633+.223*dx,799+.274*dy,824,VELLUM,r=6-13*v,alpha=.964)
    if rail.DETAIL:el(e,'dial360',437+.157*dx,914+.284*dy,264,ACID,r=84+134*v,alpha=.687)
    if rail.DETAIL:
        for k in (0,1,2):
            e.im('mark'+str(k+5),177,751+77*k,62,col=VELLUM)
        runner(e,t,802,197,693,1256,199,VELLUM,KOBE,1.25)
    folio(e,t,1741,143,215,7,799,SOOT,ACID,VELLUM,n=3)
    ink(e,.238,.069,.023,.056,(1121,582))
    e.pins[796]=(x,y)
    import layers
    layers.face(e,796,t,x,y)
DRAW.update(flames=fire,pyre=pyre)

import express
