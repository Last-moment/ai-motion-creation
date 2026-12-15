"""The paper is the intermediary between the eye and the flying machine.
Frame units, measured from the beginning of the sound extract.
"""
from optical import *
import inlay as deco
from dolly import travel,far,high,settle,decay,parent,feather
VERM='f0321d'
INDIGO='101341'
def news(e,t):
    # The glint on a fingernail becomes a printer's register. The direction
    # already established by the previous shot takes us into the broadsheet.
    a=times(t,232,272,6.,4.8,1.81)
    dx,dy=travel(t,'news',253,.66,.21)
    e.flood(KOBE)
    e.im('glyphs',240+dx*.21,697+dy*.63,1477,col=VELLUM,rot=90)
    e.im('matrix',1750+dx,642+dy,715,col=SOOT,rot=3)
    # Two unprinted pages precede the front page, with separate parallax.
    for i in (0,1):
        px,py=travel(t,'news',251+.67*i,.72-i*.25,2.67-i*1.)
        e.box(984+px,571+py,1682,1153,SOOT if i==0 else VERM,rot=-8+i*10)
        pic(e,'journal',984+px,571+py,1628,VELLUM,1094,-8+i*10,alpha=.69)
    rx=948+dx*.61;ry=546+dy*.38
    q=single(t,(235,1.27),(242,1.08),(250,.954),(266,.895))
    r=single(t,(233,-8.9),(245,-4.1),(256,-1.5),(271,.36))
    with mount(e,Link(rx,ry,r,q)):
        e.box(0,0,1690,1090,VELLUM)
        e.im('journal',0,0,1680,col=SOOT)
        px=485;py=185
        e.cut(px,py,550,442)
        e.im('cirrus',px+dx*.25,py+dy*.14,1261,col=KOBE,hi=VELLUM,contrast=1.38)
        e.im('courier',px-69+dx*.17,py+93+dy*.18,912,609,SOOT,rot=3,contrast=1.32,dots=5)
        e.uncut()
        e.disk(px+51,py-37,195,ACID)
        dial(e,px+51,py-37,279,SOOT,-52*a)
        sparkle(e,px+51,py-37,139,SOOT,185)
        # The ruby cancellation grows out of the lid, not a scale hit.
        d=settle(t,251,-901,18,17,.278,.56,'critical')
        seal(e,2,t,433+d,163,592,VERM,VELLUM,-13.+12.*a,-1,.92,.9)
        e.box(-837,202,147,103,VERM,rot=-10)
        e.im('special',-837,202,127,82,VELLUM,rot=-10)

    e.box(1853,517,73,648,SOOT)
    pr(e,'artistV',1853,409,41,VELLUM,264)
    e.im('mark2',1853,597,51,col=ACID)
    e.im('no2',1853,720,57,col=VELLUM)
    ink(e,.22,.039,.017,.046,(rx+px,ry+py))
def proofX(t):
    from express import K,tide
    old=960+settle(t,271.823,1435,15.21,15.8,.267,.364)
    # Accumulate travel through the entry cut, roll through contact,
    # absorb the hit and pull the now-free spindle out past the feeder.
    new=968+settle(t,272.3,2010,15.1,16.7,.296,.448)+428*tide((t-278)/13.,'release')
    return old+K*(new-old)
def numbers(e,t):
    # One stroke for 60+3+10k. The total is never summed. Separate delayed
    # paper catches at the margins, maintaining a stationary number to read.
    dx,dy=travel(t,'drum',277,.97,0)
    z=times(t,263,304,4.4,6.,1.31)
    e.flood(VELLUM)
    e.im('journal',918+dx,610+dy,3057,col=SOOT,rot=-5)
    e.box(955,546,2445,661,SOOT,rot=-5)
    x=proofX(t);y=542-.087*(x-960)
    with mount(e,Link(x,y,-5.,1.)):
        e.im('proof',0,4,1588,342,ACID)
        e.box(0,-196,1724,1.64,VELLUM)
        e.box(0,207,1724,1.64,VELLUM)
        e.im('paperline',-404,-254+settle(t,276,169,16,14,.28,.42),652,53,VELLUM)
        e.im('track2',429,-252,740,51,VELLUM)
        e.im('colophon',-536,270,616,78,VELLUM)
        e.im('glyphs',466,267,655,96,VELLUM)
    # The perforated track takes the original in the other direction.
    u=far(t,'drum',285,1.38,3.22)
    e.im('code',1654+u*.56,960,799,118,KOBE,rot=-5)
    e.im('stripes',373+u,948,1542,105,VERM,rot=-5)
    e.box(112,523,87,529,KOBE)
    pr(e,'vert2',112,523,57,ACID,451)
    seal(e,2,t,1785+u*.17,165,312,VERM,SOOT,-21-29*z,1,.92)
    ink(e,.11,.036,.02,.04,(x,y))
def folding(e,t):
    # Re-project the earlier printed journal onto 192 hinged triangles.
    u=times(t,283,323,5.8,6.5,1.66)
    dx,dy=travel(t,'drum',303,1.,2.7)
    e.flood(KOBE)
    for i in (-1,0,1):
        pic(e,'proof',914+dx+i*1654,535+dy,1635,ACID,469,-4)
    e.im('matrix',193+dx*.45,625+dy*.45,701,col=VELLUM,alpha=.6)
    e.im('guilloche',945,497,1652,col=SOOT,rot=-25*u,alpha=.59)
    cx=986+dx*.188;cy=534+.46*dy
    e.disk(cx,cy,866,SOOT)
    dial(e,cx,cy,1104,VELLUM,19.-105.*u)
    e.disk(cx,cy,912,ACID,stroke=3.1)
    v=single(t,(282,-.06),(290,.085),(298,.42),(306,.94),(312,.989),(323,1.))
    b=single(t,(286,0),(296,.06),(303,.38),(311,.902),(320,.987))
    s=single(t,(281,1537),(291,1068),(300,780),(307,670),(320,267))
    paper.folds(e,t,cx,cy,s,2-23*u,13-41*u,37-61*u,INKSET,key(258),.084+.56*sin(v*pi),b,v)
    e.im('post',cx+330+settle(t,307,630,16,14,.25,.56),cy+214,436,col=ACID,rot=-11)
    e.box(960,44,1920,93,SOOT)
    e.box(960,1031,1920,102,SOOT)
    oldCap(e,t,2,302,VELLUM,ACID);baseband(e,t,2,1032,VELLUM,SOOT,ACID,311)
    edgePair(e,t,970,539,1591,666,VELLUM,ACID,2,dx*.091)
    ink(e,.38,.104,.021,.09,(cx,cy))
def clock(e,t):
    # The escapement accelerates on its own axis. The camera stays level.
    a=times(t,310,360,4.9,6.7,1.32,4.7)
    dx,dy=travel(t,'steel',334,.94,1.66)
    e.flood(SOOT)
    deco.musicgrid(e,t,955+dx*.25,535+dy*.22,1838,VELLUM,KOBE,-11,.72)
    pic(e,'matrix',-42+dx*.39,717+dy*.34,831,VELLUM,r=-11,alpha=.61)
    e.im('orbit',969,524,2050,col=KOBE,rot=17*a,alpha=.59)
    u=single(t,(309,1046),(316,949),(330,816),(344,624),(355,503))
    cy=513+dy*.106
    e.disk(u,cy,877,VELLUM)
    e.im('guilloche',u,cy,1161,col=SOOT,rot=110*a)
    e.disk(u,cy,780,SOOT)
    e.im('rosette',u,cy,777,col=KOBE,rot=-194*a)
    dial(e,u,cy,1125,ACID,-361*a)
    e.raise_depth()
    band(e,t,u,cy,429,454*a,19,-7,SOOT,ACID,'track3',.92)
    band(e,t,u,cy,373,315*a,-33,18,VELLUM,KOBE,old('nameIV'),.85)
    e.raise_depth()
    shell(e,t,u,cy,300,SOOT,'eeeae4',237*a,.29+.32*a)
    e.disk(u,cy,233,KOBE);e.disk(u,cy,195,SOOT)
    e.im('mark3',u,cy,148,col=ACID,rot=94*a)
    # Engraved needle and the folded object leave the centre and describe
    # the same circle, while the reading line remains horizontal.
    point=vec(u,cy,306,264*a+113)
    e.path(u,cy,*point,3.2,ACID)
    paper.folds(e,t,*point,210-80*a,-21+258*a,21,36,INKSET,key(258),.044,.975,.96)
    e.disk(u,cy,24,VELLUM)
    h=settle(t,326,-956,21,17,.301,.43,'critical')
    z=settle(t,329,-786,16,15,.287,.55)
    e.box(1386+h,452,841,453,KOBE,rot=-8)
    edgeword(e,'spina',1359+h,386,783,315,VELLUM,SOOT,-8,9)
    edgeword(e,'eternal',1432+z,606,748,202,ACID,SOOT,-8,7)
    deco.ribbonIV(e,1489+dx*.107,830+dy*.11,704,137,VELLUM,SOOT,KOBE,t,3,-8)
    deco.litho(e,'measureIV',1522,952,560,VELLUM,-8)
    pr(e,'artistV',115,378,63,VELLUM,315)
    oldCap(e,t,3,328)
    ink(e,.35,.083,.024,.08,(u,cy))
def punch(e,t):
    # Counter-rotating dies. Fixed rails and independent speed on the type
    # roll make the long lateral move readable in less than one second.
    xoff,yoff=travel(t,'steel',366,1.,1.5)
    import accents as ac
    xoff=ac.mix(xoff,.26*xoff+ac.push(e.f,1.56))
    b=times(t,343,384,6.,4.,2.46)
    x=515+.143*xoff;y=472+yoff*.27
    e.flood(ACID)
    deco.litho(e,'chartsIV',1024+xoff*.65,421+yoff*.86,2013,SOOT,-8,.94)
    e.im('track3',1647+xoff*.71,847,1841,146,SOOT,rot=-8)
    e.disk(x,y,1609,SOOT)
    e.im('rosette',x,y,1645,col=KOBE,rot=197*b)
    e.raise_depth()
    band(e,t,x,y,691,-327*b,28,-16,VELLUM,KOBE,old('keystrip'),.872)
    band(e,t,x,y,554,210*b,-18,8,ACID,SOOT,'track3',1.237)
    e.disk(x,y,711,SOOT);e.disk(x,y,644,VELLUM)
    e.im('dial',x,y,816,col=SOOT,rot=113*b)
    # A strip enters, leaves a hole and passes on at full speed.
    with mount(e,Link(0,y+52,-7,1)):
        e.box(903,0,3166,341,VELLUM)
        e.box(903,0,3166,319,SOOT)
        for j in range(-5,18):
            u=xoff+(j-1)*352
            if u< -298 or u>2251:continue
            e.rect(u,0,348,278,VELLUM,stroke=1.5)
            if u<517:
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
    e.disk(517,454+k-253*up,287,KOBE)
    seal(e,3,t,517,454+k-253*up,266,ACID,SOOT,-27+41*b)
    pr(e,'rollKanji',1525+settle(t,364,-672,18,14,.303,.45),691,519,KOBE,291,-7)
    e.box(1813,282,104,543,SOOT)
    pr(e,'artistV',1813,276,72,ACID,374)
    e.box(960,1033,1920,96,SOOT)
    baseband(e,t,3,1034,VELLUM,SOOT,ACID,367)
    ink(e,.33,.031,.022,.08,(x,y))
def shutter(e,t):
    # First eight actual exposures are captured BEFORE turning on the
    # lenticular comb. Each strip carries a different time, not a channel copy.
    a=times(t,375,422,4.8,4.86,1.77)
    dx,dy=travel(t,'paper',395,.71,1.23)
    cx=single(t,(375,193),(382,474),(390,849),(401,1206),(415,1453),(425,1560))
    cy=417+high(t,'paper',395,.95)
    e.flood(VELLUM)
    e.im('record',1013+dx*.23,848,1760,42,SOOT)
    e.im('guilloche',cx,cy,1445,col=KOBE,rot=14+56*a,alpha=.65)
    e.im('orbit',cx,cy,1244,col=SOOT,rot=-18+11*a)
    e.disk(cx,cy,721,SOOT)
    e.cut(cx,cy,704,704,kind=2)
    e.im('cirrus',cx+dx*.21,cy,1672,col=KOBE,hi=VELLUM,contrast=1.81)
    e.uncut()
    e.disk(cx,cy,492,SOOT)
    dial(e,cx,cy,763,ACID,117*a)
    s=single(t,(373,1330),(383,861),(395,481),(412,315),(423,286))
    paper.swift(e,t,cx-119,cy+102,s,-9-9*a,35-48*a,31-23*a,AIRSET)
    # The weave reaches its full width in eight frames, then withdraws
    # behind one real wing. A pulse of light instead of a camera jolt.
    if t>=390:
        c=glide(t,390,399)*(1.-wind(t,404,417,2.37))
        tx.comb(e,t,951,491,1994,978,INKSET,57,4.5,1.31*a,c*.982)
        if c>.04:
            e.disk(cx,cy,551,SOOT,alpha=c)
            e.im('swift',cx,cy,445,col=VELLUM,rot=-14,alpha=c)
            band(e,t,cx,cy,233,-136*a,43,-21,SOOT,ACID,'track3',.8)
    e.im('star',cx+134,cy-73,83,184,ACID)
    e.box(960,53,1930,109,SOOT)
    oldCap(e,t,3,391)
    e.box(960,999,1940,163,VELLUM)
    e.box(960,926,1820,1.9,SOOT)
    pr(e,'swingGauge',401,1001,702,SOOT,111)
    e.im('eternal',1269+dx*.21,998,743,152,KOBE,rot=-2)
    e.im('mark3',1780,1008,112,col=SOOT)
    ink(e,.33,.083,.019,.071,(cx,cy))
def ribbon(e,t):
    # Through the slot into a macro view. Front and back runs share the
    # same parametric strip, offset by the thickness of the foil.
    a=times(t,408,454,5.8,4.8,2.06)
    dx,dy=travel(t,'paper',425,.79,1.7)
    e.flood(SOOT)
    e.im('spina',1053+dx*.68,547+dy*.65,2731,1172,KOBE)
    e.cut(960,541,1920,618)
    e.im('cirrus',1085+dx*.22,538,2679,col='09074d',hi=KOBE,contrast=1.61)
    e.im('eternal',981+dx*.38,512,1906,479,VELLUM)
    e.uncut()
    x=1280+dx*.53;y=454+dy
    d=single(t,(408,977),(421,748),(433,580),(441,457),(453,248))
    r=-21-193*a
    e.raise_depth()
    silverlines(e,t,x,y,d,-18,r,-1,'record',ACID,SOOT,1.09,True,1.036)
    shell(e,t,x,y,d*.512,ACID,SOOT,-119*a,.25+.52*a)
    e.disk(x,y,d*.416,SOOT);e.im('post',x,y,d*.424,col=ACID)
    paper.swift(e,t,x-d*.61,y+d*.29,261,-26,12,31,AIRSET)
    e.raise_depth()
    silverlines(e,t,x,y,d,-18,r,1,'record',ACID,SOOT,1.09,True,1.036)
    pr(e,'keystrip',426,141,743,VELLUM)
    pr(e,'optics',1825,504,81,VELLUM,726)
    pr(e,'chip3',1519,978,552,VELLUM)
    e.im('no3',115,937,116,col=ACID)
    ink(e,.32,.106,.024,.081,(x,y))
def ice(e,t):
    # A falling film of ink develops a crystalline edge. The last letter
    # and the next swarm coexist across the same seam.
    a=times(t,438,470,3.7,4.9,1.7)
    dx,dy=travel(t,'constellate',455,.86,2.6)
    x=1114+dx*.39;y=534+.083*dy
    e.flood(KOBE)
    e.im('cirrus',910+dx,545+dy*.29,2489,col='170e46',hi='9893fe',contrast=1.62,lift=-.13)
    deco.rangefinder(e,t,x,y,414,VELLUM,ACID,23,.85)
    e.im('flake',x,y,1723,col=SOOT,rot=-21-17*a)
    e.im('flake',x,y,1582,col=VELLUM,rot=-21-17*a,alpha=.76)
    e.im('dial',x,y,1243,col=ICE,rot=-25-44*a)
    e.disk(x,y,672,SOOT)
    e.disk(x,y,722,ACID,stroke=1.86)
    e.raise_depth()
    band(e,t,x,y,408,-95-84*a,36.,-19,ICE,KOBE,'track3',.94)
    e.disk(x,y,421,VELLUM)
    e.im('flake',x,y,393,col=KOBE,rot=23-23*a)
    sparkle(e,x,y,118,SOOT,257)
    sky(e,t,55,206,VELLUM,ACID,dx,dy*.58,1,op=.93,size=1.44,long=1.7)
    e.box(316,568+dy*.26,312,872,SOOT)
    pr(e,'vert4',288,478+dy*.26,134,VELLUM,573)
    e.im('no4',288,894+dy*.26,117,col=ACID)
    e.im('nacreJP',1406,911+dy*.62,756,99,ICE,rot=-9)
    ink(e,.24,.122,.023,.073,(x,y))
DRAW=dict(news=news,numbers=numbers,folding=folding,clock=clock,punch=punch,
          shutter=shutter,ribbon=ribbon,ice=ice)
