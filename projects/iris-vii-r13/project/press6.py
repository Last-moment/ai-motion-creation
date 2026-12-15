"""From the cost of gratitude to vertigo. F258 is a temporal donor."""
from dispatch6 import *
from relay import shaft,carriage,meter,waveguide
import parcels,relay
VERM='f0321d'
def news(e,t):
    # On a tabloid the small text belongs in columns. Huge right index, split ink.
    dx,dy=travel(t,'news',253,.66,.21)
    a=times(t,232,272,6.,4.8,1.81)
    e.flood(KOBE)
    e.im('glyphs',1893,384+dy*.77,1231,col=SOOT,rot=90)
    for j in range(2):
        px,py=travel(t,'news',251+.67*j,.72-j*.25,3.57-j*1.18)
        e.box(752+px,584+py,1513,982,VERM if not j else SOOT,rot=-13+j*17)
        e.im('journal',764+px,584+py,1482,col=VELLUM,rot=-13+j*17,alpha=.51)
    rx=798+dx*.61;ry=524+dy*.472
    q=single(t,(224,1.42),(240,1.19),(249,.857),(258,.811),(266,.763),(276,.448))
    r=single(t,(224,13.2),(237,7.86),(246,.86),(256,-1.1),(264,-3.28),(272,-13.21))
    with mount(e,Link(rx,ry,r,q)):
        e.box(0,0,1690,1090,VELLUM)
        e.im('journal',0,0,1680,col=SOOT)
        px=485;py=185
        e.cut(px,py,550,442)
        e.im('cirrus',px+dx*.25,py+dy*.14,1261,col=KOBE,hi=VELLUM,contrast=1.38)
        e.im('courier',px-69+dx*.17,py+93+dy*.18,912,609,SOOT,rot=3,contrast=1.32,dots=5)
        e.uncut()
        e.disk(px+51,py-37,155,ACID)
        dial(e,px+51,py-37,279,SOOT,-52*a)
        sparkle(e,px+51,py-37,139,SOOT,185)
        # The ruby cancellation grows out of the lid, not a scale hit.
        d=settle(t,251,-1183,18,17,.278,.56,'critical')
        seal(e,2,t,512+d,215,504,VERM,VELLUM,-13.+12.*a,-1,.92,.9)
        e.box(-837,202,147,103,VERM,rot=-10)
        e.im('special',-837,202,127,82,VELLUM,rot=-10)


    S=settle(t-2.14*rail.TRAIL,247,-1110,15,15,.25,.28)
    with mount(e,Link(1698,501+.17*dy+S,90,1)):
        txt(e,'press',-29,47,721,ACID,174)
        e.box(-23,-68,794,3,VELLUM)
        txt(e,'aim',-22,-122,674,VELLUM,95,minor=True)
    e.box(1527+.27*dx,505,1.74,861,VELLUM)
    txt(e,'morning',1684,969+.091*dy,239,ACID,92)
    ink(e,.246,.044,.017,.022,(rx+434,ry+178))
def numbers(e,t):
    # At 30fps the live whole number has a stable horizontal baseline.
    # The second register lags the main type. The seal departs to the right first.
    x=parcels.proofX(t);dx,dy=travel(t,'drum',277,.97,0)
    d=single(e.f,(258,191),(265,109),(272,23),(277,6),(282,-7),(286,-49),(296,-378))
    u=far(t,'drum',285,1.38,3.22)
    e.flood(VELLUM)
    e.box(960,472,2000,501,SOOT)
    e.cut(960,883,1977,319)
    e.im('journal',1057+.44*u,524+.33*dy,2198,col=KOBE)
    e.uncut()
    txt(e,'press',289+.18*dx,129,434,SOOT,68)
    e.box(498,123,2.,136,KOBE)
    e.im('track2',996+.072*dx,123,862,61,KOBE)
    pr(e,'vernier',900+.153*dx,177,987,SOOT,27)
    e.im('proof',x,469+d*.45,1666,364,ACID)
    thread(e,69,259,1855,259,VELLUM,1.36,8)
    thread(e,69,686,1855,686,VELLUM,1.36,8)
    u1=ac.second_press(e.f+5.21)
    u2=ac.second_press(e.f+4.87-1.57*rail.TRAIL)
    e.box(606+u1,882,1082,179,KOBE)
    e.cut(606+u1,882,1069,171)
    txt(e,'pay',606+u2,886,946,VELLUM,86)
    e.uncut()
    e.box(1690+d,879,663,231,VELLUM)
    rot=single(e.f,(253,-88),(266,-19),(275,17),(281,22),(289,114),(300,259))
    seal(e,2,t,1611-.19*u,897+.19*dy,353,VERM,VELLUM,rot,-1,.92)
    folio(e,t,1664,127,331,2,270,SOOT,VELLUM,ACID,n=4)
    ink(e,.17,.026,.018,.022,(x,473))
def folding(e,t):
    u=times(t,283,323,5.8,6.5,1.66)
    dx,dy=travel(t,'drum',303,1.,2.7)
    e.flood(KOBE)
    e.box(1423+.421*dx,548,914,1357,SOOT)
    e.cut(1423+.421*dx,548,914,1357)
    e.im('matrix',1452+.321*dx,547+dy*.49,1064,col=VELLUM,alpha=.71)
    for i in range(3):
        e.im('proof',1259+.415*dx+i*211,239+273*i+dy*.21,1421,271,ACID)
    e.uncut()
    x0=single(e.f,(280,-577),(291,-291),(298,-141),(306,29),(311,279),(317,828),(327,1313))
    cx=932+dx*.187+x0;cy=518+.41*dy
    e.path(218,803,1434,308,1.6,ACID)
    e.box(421,510,1.7,1021,VELLUM)
    chart(e,t,7,408+.211*dx,516,691,VELLUM,SOOT,0,.9)
    v=single(t,(282,-.06),(290,.085),(298,.42),(306,.94),(312,.989),(323,1.))
    b=single(t,(286,0),(296,.06),(303,.38),(311,.902),(320,.987))
    s=single(t,(281,1437),(291,1068),(300,697),(307,526),(320,267))
    paper.folds(e,t,cx,cy,s,2-23*u,13-41*u,37-61*u,INKSET,key(258),.084+.56*sin(v*pi),b,v)

    runner(e,t,309,cx,cy,1753,99,ACID,VELLUM)
    e.im('post',cx-317+settle(t,307,639,16,14,.25,.56),cy+245,503,col=ACID,rot=-8)
    mill(e,t,2,343,949,481,VELLUM,ACID,301)
    ink(e,.356,.12,.021,.053,(cx,cy))
def clock(e,t):
    x,y,r,d=shaft(t)
    u=times(t,308,356,4.05,4.67,1.2)
    a=at(t,307,362)
    ia,ib,it=ac.chair(e.f);act=ac.ACT
    x+=ia*.47*act;y+=ib*.61*act;r+=.57*ac.unwind(e.f)*act
    x-=181;y-=36
    w=312+345*(1.-a)**4+208*a**5
    e.flood(SOOT)
    e.box(1447,452,1077,905,KOBE)
    runner(e,t,327,908,873,1847,873,VELLUM,ACID)
    chart(e,t,2,x,y,w*3.14,ACID,KOBE,17,.73)
    chart(e,t,6,x+12,y,617,VELLUM,KOBE,-8,.48)
    dial(e,x,y,w*2.82,VELLUM,r*.21,.79)
    for phase in (-1,1):
        if phase==1:
            h=settle(t,325,-926,21,14,.237,.58)
            z=settle(t,327,-1140,17,16,.269,.46)
            h+=act*ia*.485;z+=act*ac.chair(e.f-2.07*rail.TRAIL)[0]*.41
            txt(e,'wheel',1379+h*.87,384,823,ACID,531)
            txt(e,'turn',1376+z,745,871,VELLUM,218)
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
    mill(e,t,3,1509,975,646,VELLUM,ACID,327)
    txt(e,'once',453,972,433,VELLUM,51,minor=True)
    ink(e,.27,.094,.023,.043,(x,y))
def punch(e,t):
    # Counter-rotating dies. Fixed rails and independent speed on the type
    # roll make the long lateral move readable in less than one second.
    xoff,yoff=travel(t,'steel',366,1.,1.5)
    import accents as ac
    xoff=ac.mix(xoff,.26*xoff+ac.push(e.f,1.56))
    b=times(t,343,384,6.,4.,2.46)
    x=1397+.197*xoff;y=521+yoff*.27
    e.flood(ACID)
    txt(e,'section',458+.17*xoff,279,716,SOOT,321)
    txt(e,'limit',410+.044*xoff,901,647,KOBE,96)
    mill(e,t,3,427+.124*xoff,999,664,SOOT,KOBE,361)
    e.disk(x,y,1553,SOOT)
    e.im('rosette',x,y,1645,col=KOBE,rot=197*b)
    e.raise_depth()
    band(e,t,x,y,691,-327*b,28,-16,VELLUM,KOBE,old('keystrip'),.872)
    band(e,t,x,y,554,210*b,-18,8,ACID,SOOT,'track3',1.237)
    e.disk(x,y,711,SOOT);e.disk(x,y,644,VELLUM)
    e.im('dial',x,y,816,col=SOOT,rot=113*b)
    # A strip enters, leaves a hole and passes on at full speed.
    with mount(e,Link(0,562,.0,1)):
        e.box(903,0,3166,341,VELLUM)
        e.box(903,0,3166,319,SOOT)
        for j in range(-5,18):
            u=xoff+(j-1)*352
            if u< -298 or u>2251:continue
            e.rect(u,0,348,278,VELLUM,stroke=1.5)
            if u<1356:
                e.disk(u,0,216,KOBE)
                e.im('mark'+str((j+2)%12),u,0,183,col=VELLUM)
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
    e.im('code',532+.21*xoff,765,898,62,SOOT)
    ink(e,.33,.031,.022,.08,(x,y))
def shutter(e,t):
    a=times(t,375,422,4.8,4.86,1.77)
    dx,dy=travel(t,'paper',395,.71,1.23)
    cx=single(t,(375,-93),(382,347),(390,599),(401,756),(414,1277),(425,2160))
    cy=454+high(t,'paper',395,.95)
    e.flood(VELLUM)
    e.box(1024+dx*.41,389,1774,246,KOBE)
    e.cut(1024+dx*.41,389,1774,246)
    e.im('record',976+dx*.76,387,2259,266,SOOT)
    e.uncut()
    txt(e,'numeral',1416+dx*.085,704,713,SOOT,261)
    runner(e,t,394,264,532,1845,532,SOOT,KOBE)
    tree(e,t,1141+.14*dx,814+dy*.18,312,KOBE,SOOT)
    s=single(t,(373,1324),(383,691),(395,397),(412,278),(423,196))
    paper.swift(e,t,cx,cy+32,s,-9-9*a,35-48*a,31-23*a,('0a0911',VELLUM,'eb422b',ACID))
    if t>=390:
        c=glide(t,390,399)*(1.-wind(t,404,417,2.37))
        tx.comb(e,t,656+dx*.223,514,1305,834,INKSET,47,3.81,1.32*a,c*.989)
        if c>.04:
            e.disk(cx,cy,414,SOOT,alpha=c)
            e.im('swift',cx,cy,331,col=VELLUM,rot=-14,alpha=c)
            band(e,t,cx,cy,201,-136*a,43,-21,SOOT,ACID,'track3',.8)
    spark(e,cx+101,cy-81,89,ACID,KOBE)
    txt(e,'once',1518+.15*dx,904,640,SOOT,66)
    folio(e,t,371,961,497,3,389,SOOT,VELLUM,ACID,0,6)
    column(e,3,105,647,49,SOOT,333)
    ink(e,.319,.067,.019,.063,(cx,cy))
def ribbon(e,t):
    x,y,r,d=carriage(t)
    u=(r-102)/373
    b,p,c,g=(VELLUM,SOOT,KOBE,ACID) if e.f<427.5 else (KOBE,VELLUM,SOOT,ACID)
    e.flood(b)
    # Outside two hard horizontal edges, a sentence transcribes the spin.
    core=single(e.f,(403,1293),(414,527),(421,263),(429,198),(437,386),(450,955))
    e.box(954,531,2011,core*2+13,p)
    e.cut(954,531,2011,core*2)
    e.flood(c)
    e.im('etching',1176+.23*(x-950),532,1732,col=b,rot=-47,alpha=.322)
    e.im('spina',1881-1765*u,568,2056,947,b,rot=0,alpha=.316)
    e.uncut()
    m=974+far(t,'paper',423,.423)
    txt(e,'turn',m+5,520,1771,SOOT,372)
    txt(e,'turn',m,514,1771,g,372)
    txt(e,'limit',538+.116*(x-961),141,838,p,115)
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
            sparkle(e,x,y,249,g,342,r*.23)
            # Disassembled folds share the spindle's translation.
            for j in range(4):
                a1=r*.85+90*j
                xx,yy=vec(x,y,241+64*u,a1)
                paper.folds(e,t,xx,yy,149-34*u,r*.781+90*j,47,21,INKSET,key(258),.121,.774,.934)
    e.raise_depth()
    if e.f<436.5:
        folio(e,t,1635,166,359,3,419,p,b,g,n=5)
        cap(e,3,1404,928,861,p)
    pr(e,'swingGauge',443,940,677,p,90)
    ink(e,.29,.075,.019,.037,(x,y))
def ice(e,t):
    x=1223+far(t,'constellate',452,.39);y=509+high(t,'constellate',455,.41)
    e.flood(SOOT)
    a=single(t,(434,-338),(445,-119),(452,-20),(458,49),(468,263),(477,1267))
    txt(e,'flake',416+.54*a,510,721,KOBE,769)
    e.cut(x,y,879,812,rot=0)
    e.im('cirrus',x-143,y,2049,col=KOBE,hi=VELLUM,contrast=1.62,lift=-.07)
    e.im('flake',x,y,1374,col=SOOT,rot=46+.99*(t-448))
    e.uncut()
    chart(e,t,2,x,y,1181,VELLUM,SOOT,-12,.882)
    e.im('flake',x,y,572,col=VELLUM,rot=15+(t-448)*1.7)
    spark(e,x,y,119,ACID,SOOT)
    sky(e,t,41,145,VELLUM,ACID,x,y,1,op=.83,size=1.1,long=1.41)
    column(e,4,1774,369,47,ACID,425)
    runner(e,t,451,81,907,1673,907,VELLUM,ACID,1.97)
    txt(e,'winter',447+.36*a,957,722,VELLUM,61,minor=True)
    mill(e,t,4,1329,975,663,VELLUM,ACID,450)
    ink(e,.17,.037,.019,.051,(x,y))
DRAW=dict(news=news,numbers=numbers,folding=folding,clock=clock,punch=punch,shutter=shutter,ribbon=ribbon,ice=ice)
