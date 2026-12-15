"""The letter is eaten along the ink before its missing shape comes back.
This chapter trades the positive printing plates for the exposed paper."""
from optical import *
import inlay as deco
from dolly import travel,far,high,settle,decay,parent,feather
UV='ef248d';PLASMA='fe72ae';BRINE='b8f4ed';FOG='7894a8';HUSH='1b314a'
def teeth(e,t):
    dx,dy=travel(t,'bite',622,.95,1.42)
    a=times(t,608,649,4.73,6.,1.4)
    x=951+.39*dx;y=561+.14*dy
    e.flood(KOBE)
    e.im('rosette',x,538+dy*.72,2105,col=SOOT,rot=21*a)
    e.im('glyphs',746,487+dy,2190,col=SOOT,rot=18)
    e.disk(x,y,1158,SOOT)
    e.im('guilloche',x,y,1520,col=ACID,rot=27*a)
    e.im('seal5',x,y,945,col=KOBE,rot=-15-65*a)
    # The tongue bearing a light trace of the earlier number is withdrawn
    # by a spring with critical damping. The outside of the letter does
    # not share the velocity of its hinge.
    s=single(t,(606,1496),(615,973),(625,689),(638,551),(652,452))
    q=single(t,(607,.69),(619,.48),(625,.24),(631,.07),(636,.028),(648,.019))
    z=settle(t,628,.69,19,17,.264,.51,'critical')
    paper.envelope(e,t,x,y+82,s,-7+8*a,-24+25*a,11-21*a,INKSET,lid=q,wing=.98-.12*(1.-a),tongue=max(0.,-z),source=key(485),seal=.83*a)
    # The dental plates retract from the previous shot and bite down once.
    ht=single(t,(609,638),(614,445),(620,178),(629,79),(636,212),(643,513),(650,604))
    for j in (-1,1):
        b=single(t-1.4*(j+1),(610,44),(622,0),(633,-31),(641,8))
        e.box(960,540+j*561,2166,212,SOOT)
        e.im('canines',934+j*(40+b),540+j*(459-ht*.47),2177,ht,VELLUM,rot=180 if j==1 else 0)
        e.im('stripes',964,540+j*451,1752,19,ACID)
    x1=settle(t,622,984,18,17,.29,.47)
    e.im('mouth',950+x1,483+x1*.064,1391,399,SOOT,rot=-5)
    e.im('mouth',935+x1,471+x1*.064,1391,399,KOBE,rot=-5)
    e.im('mouth',925+x1,464+x1*.064,1391,399,ACID,rot=-5)
    e.box(1134,741,752,111,SOOT,rot=-5)
    e.im('hunger',1135,742,627,71,VELLUM,rot=-5)
    pr(e,'spine',324,50,479,VELLUM)
    pr(e,'chip5',1617,1034,440,ACID)
    e.im('no5',1738,47,74,col=VELLUM)
    ink(e,.21,.045,.022,.055,(x,y))
def bite(t):return single(t,(637,-.23),(643,.018),(649,.25),(659,.52),(664,.646),(673,.906),(681,1.2))
def feeding(e,t):
    # The negative is a different print of the SAME hand, eating through
    # its actual engraved lines. No image is displaced in the margins.
    dx,dy=travel(t,'swallow',657,1.0,1.25)
    u=times(t,640,676,3.6,4.1,1.1)
    x=535+dx*.18;y=504+.18*dy
    e.flood(KOBE)
    e.im('mouth',724+.62*dx,580+.54*dy,2797,1247,'6f0b3c',rot=7)
    e.im('dial',x,y,1317,col=ACID,rot=-68*u)
    deco.musicgrid(e,t,x+297,534+.4*dy,2251,VELLUM,SOOT,-5,.62)
    e.disk(x,y,802,SOOT)
    e.im('rosette',x,y,893,col=PLASMA,rot=-47*u)
    e.disk(x,y,655,SOOT)
    e.im('mark5',x,y,413,col=ACID)
    e.im('sines',1285+dx*.53,430+.44*dy,1891,col=SOOT,rot=8)
    # Leave a narrow contact shadow around the bleeding ink, not a clone
    # of the hand. Its time follows the gate with 2.16f latency.
    hx=698+dx*.28;hy=568+.345*dy
    tx.veins(e,t,'hand',hx+22,hy+25,2328,1552,-3,(SOOT,VELLUM,'960552',PLASMA),
              bite(t-2.16),.92,1.28,.78,bands=322.)
    tx.veins(e,t,'hand',hx,hy,2328,1552,-3,(VELLUM,SOOT,ACID,UV),
              bite(t),1.,1.08,1.7,bands=338.)
    e.box(1509,251,632,251,SOOT,rot=8)
    e.im('gone',1512,189,539,77,VELLUM,rot=8)
    e.im('code',1493,298,554,102,ACID,rot=8)
    deco.ribbonIV(e,454,944,737,133,VELLUM,SOOT,ACID,t,5)
    pr(e,'artistV',1832,755,55,VELLUM,305)
    ink(e,.36,.044,.028,.088,(hx,hy))
def swiftposition(t):
    # The center of this cut-out remains on a shared rail even while
    # travelling through the perforated matte at F687.
    cx,cy=lag(t,1.83)
    x=single(t,(662,-354),(672,466),(683,727),(688,792),(696,912),(708,1114),(723,1563),(738,2591))
    s=single(t,(660,1850),(669,1402),(682,948),(692,700),(699,547),(714,261),(727,83))
    r=single(t,(656,-6),(675,-11),(698,-18),(721,-24))
    return .65*x+.35*cx,cy*.326+441,s,r
def blank(e,t):
    dx,dy=travel(t,'swallow',678,1.,1.21)
    e.flood(SOOT)
    e.im('cirrus',909+.54*dx,562+.34*dy,2374,col='37062c',hi=KOBE,contrast=1.67)
    e.im('track5',1022+dx,719+dy,1985,783,UV,rot=-5)
    x,y,s,r=swiftposition(t)
    e.im('dial',x,y,s*1.52,col=ACID,rot=-33+.11*t)
    e.im('swiftpaper',x,y,s*1.044,col=VELLUM,rot=r)
    e.im('courier',x,y,s*1.04,col=SOOT,rot=r,contrast=1.29)
    # Commutator holes remove the engraving. The black die on the next
    # exposure uses precisely the same curvilinear silhouette.
    e.mask('swiftpaper',x,y,s,rot=r)
    q=single(t,(662,-.25),(670,.105),(679,.661),(686,1.06),(697,1.42))
    e.cut(x+s*(q-1.5),y,s*2.06,s*1.38,rot=13.)
    e.flood(SOOT)
    e.im('glyphs',x-.22*dx,y+dy*.124,1090,col=KOBE,rot=-12)
    e.im('canines',x-384+q*586,y-135,1272,430,ACID,rot=68)
    e.reset()
    d=settle(t,677,-755,15,17,.313,.54)
    e.box(1518+d,460,544,806,VELLUM,rot=5)
    e.im('seal5',1512+d,326,456,col=SOOT,rot=-14)
    e.im('mark5',1512+d,326,279,col=KOBE)
    e.im('cancel',1486+d,592,504,118,KOBE,rot=-8)
    e.im('code',1483+d,733,407,109,SOOT,rot=5)
    e.im('no5',138,159,164,133,ACID)
    pr(e,'keystrip',1419,994,866,VELLUM)
    ink(e,.31,.072,.024,.082,(x,y))
def invisible(e,t):
    dx,dy=travel(t,'wisp',701,1.,1.97)
    u=times(t,680,726,4.3,6.22,1.67)
    e.flood(SOOT)
    e.im('cirrus',1141+dx*.53,343+dy,2604,col=SOOT,hi=FOG,lift=-.1,contrast=1.3)
    deco.musicgrid(e,t,955+.3*dx,512+.27*dy,1878,VELLUM,KOBE,-12,.51)
    e.im('spire',902+.61*dx,663+.39*dy,2605,1736,VELLUM,contrast=1.1,alpha=.58)
    # The address is missing. Two faint shadows repeat a wing position
    # from different times, then the surviving die punches out the city.
    for j in (2,1,0):
        x,y,s,r=swiftposition(t-2.45*j*rail.TRAIL)
        if j:
            e.im('swiftpaper',x,y,s,col=VELLUM if j==1 else KOBE,rot=r,alpha=.33)
        else:
            e.im('swiftpaper',x,y,s*1.048,col=VELLUM,rot=r)
            e.im('swiftpaper',x,y,s,col=SOOT,rot=r)
            if inkflight.WRAP and key(664) in e.texs:
                e.mask('swiftpaper',x,y,s,rot=r)
                e.im(key(664),x-dx*.15,y,s*1.61,1.076*s,SOOT,hi=VELLUM,src=2,alpha=.38,contrast=1.41)
                e.unmask()
    e.im('dial',x,y,1.09*s,col=VELLUM,rot=-15-70*u)
    e.disk(x,y,s*.745,VELLUM,stroke=1.7)
    sparkle(e,x+.22*s,y-.205*s,44,ACID,104)
    sky(e,t,199,164,VELLUM,ACID,.61*dx,dy,size=.96,op=.71)
    ay=settle(t,695,633,18,16,.26,.53,'critical')
    # The outside type lives on a clear, protected ink register.
    e.im('ghost',554,296+ay,923,307,SOOT,rot=-8)
    e.im('ghost',547,289+ay,923,307,VELLUM,rot=-8)
    e.box(1515,751,572,164,SOOT,rot=-8)
    e.im('gone',1515,750,491,81,ACID,rot=-8)
    e.box(960,1032,1924,105,SOOT)
    baseband(e,t,6,1032,VELLUM,SOOT,ACID,702)
    pr(e,'artistV',1836,338,58,VELLUM,274)
    ink(e,.25,.104,.026,.073,(x,y))
def shade(e,t):
    # Phantom cancellation. Carbon copies follow the moving embossing die
    # at intervals of 2.85f, retaining the original envelope perspective.
    dx,dy=travel(t,'wisp',730,1.,2.89)
    e.flood(VELLUM)
    e.im('record',981+dx*.071,529+dy*.88,2959,111,SOOT,rot=87)
    deco.musicgrid(e,t,976+.21*dx,547+.54*dy,2123,KOBE,KOBE,-7,.69)
    e.im('ghost',924+dx*.54,497,2122,699,KOBE,rot=-13,alpha=.64)
    def pose(t):
        u,v=travel(t,'wisp',729,.78)
        return 1203+u*.441,521+v*.223,8.-.195*(t-728)
    for copies in (4,3,2,1,0):
        bx,by,roll=pose(t-copies*2.85*rail.TRAIL)
        if copies:
            e.im('tooth2',bx,by,689,884,KOBE,rot=roll,alpha=.48-.08*copies)
            e.im('seal5',bx,by,626,col=SOOT,rot=roll,alpha=.56-.098*copies)
        else:
            stamp(e,None,2,bx,by,689,884,VELLUM,SOOT,roll)
            with mount(e,Link(bx,by,roll,1.)):
                e.cut(0,-68,553,606)
                e.im('cirrus',0,0,1351,col=SOOT,hi=ACID,contrast=1.61)
                e.im('spire',69,85,981,col=VELLUM,contrast=1.53)
                e.im('swiftpaper',-71,19,471,col=SOOT,rot=-22)
                e.uncut()
                e.im('postno',-183,-319,176,col=VELLUM)
                e.im('seal5',0,3,581,col=VELLUM,rot=-13)
                e.im('phantom',1,309,317,139,VELLUM)
    q=single(t,(712,1196),(719,1277),(728,1224),(735,1213),(749,967))
    e.im('sines',q-412,533,1419,409,SOOT,rot=-9)
    e.im('seal5',q,529,558,col=SOOT,rot=-9)
    e.im('mark6',q,505,315,col=SOOT,rot=-9)
    e.box(296,188,509,182,SOOT)
    e.im('ghost',296,177,428,137,VELLUM)
    e.im('glyphs',1567,965,518,142,SOOT)
    pr(e,'artistV',85,714,52,SOOT,263)
    ink(e,.27,.069,.017,.059,(q,529))
def wick(e,t):
    u=times(t,737,770,4.6,5.4,1.3)
    dx,dy=travel(t,'flare',755,1.,1.25)
    e.flood(SOOT)
    e.im('ghost',1129+dx*.58,580+dy*.623,3117,1132,KOBE,rot=-11)
    e.im('sines',919+dx,343+dy*.83,2418,1127,VELLUM,rot=-11,alpha=.75)
    e.im('seal5',1266+dx*.44,532+dy*.31,1216,col=VELLUM,rot=-11+42*u)
    e.im('mark6',1266+dx*.44,532+dy*.31,737,col=ACID)
    e.disk(1266+dx*.44,532+dy*.31,558,SOOT)
    e.im('mark6',1266+dx*.44,532+dy*.31,418,col='a5eeea')
    tx.voices(e,t,1138+dx*.12,1388+dy*.19,1981,288+633*u,(SOOT,'128b94','97ffe2'),.34,.01,1.27,-.02,.068)
    e.im('phantom',453,448+dy*.35,792,382,SOOT,rot=-12)
    e.im('phantom',441,436+dy*.35,792,382,ACID,rot=-12)
    e.im('mark6',1482,169,103,col=VELLUM)
    e.im('track6',1691,169,262,77,VELLUM)
    oldCap(e,t,6,749)
    ink(e,.27,.057,.018,.085,(1263,699))
DRAW=dict(teeth=teeth,feeding=feeding,blank=blank,invisible=invisible,shade=shade,wick=wick)
