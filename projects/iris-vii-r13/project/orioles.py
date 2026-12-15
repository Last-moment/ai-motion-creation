"""I  |  Weight. A fine incision, a heavy letter, then almost no ink.
II |  Heat: lift the i from its stem. Attach typography to available light.
"""
from dispatch6 import *
from optical import *
import celestials,dispatch
def slit(e,t):
    k=e.f
    x=single(k,(-8,-428),(-1,54),(3,416),(9,592),(15,622),(18,755),(22,1240),(27,1297))
    y=single(k,(-3,692),(7,631),(15,602),(25,518))
    w=single(k,(-4,1),(0,129),(3,989),(9,1228),(14,1555),(19,1711),(26,2001))
    h=single(k,(-5,1),(2,17),(8,138),(13,178),(17,301),(20,504),(27,841))
    cx=604+w*.136
    e.flood(SOOT)
    # Sparse field. Only a very thin, measured line visits the right page.
    e.cut(cx,y,w,h)
    e.box(cx,y,w,h,KOBE)
    e.im('eye',x+35,y+36,1863,1014,SOOT,VELLUM,contrast=1.49)
    e.cut(cx+w*.366,y,.297*w,h)
    e.im('cirrus',x+684,y+18,2167,col=KOBE,hi=ACID,contrast=1.32)
    e.uncut()
    e.box(cx,y-h/2-4,w,1.43,VELLUM)
    e.box(cx,y+h/2+4,w,1.43,VELLUM)
    turn=wind(k,12,27,2.71)
    d=57+182*fall(k,-8,10,3.46)+1142*turn
    e.disk(x,y,d,SOOT)
    e.disk(x,y,d*.94,VELLUM,stroke=1.47)
    dial(e,x,y,d*1.14,ACID,13+t*1.16)
    e.cut(x,y,d*.906,kind=2)
    vignette(e,0,x,y,d*1.06,ACID,r=11+157*turn+1.84*t)
    e.uncut()
    spark(e,x,y,d*.407,ACID,SOOT)
    if rail.DETAIL:
        p=cx-w*.5
        e.box(p+118,y-h*.5-12,236,6,KOBE)
        mill(e,t,0,p+184,y+h/2+44,367,VELLUM,ACID,9)
        txt(e,'ground',cx+w*.5-302,y-h*.5-31,608,VELLUM,18,minor=True)
        thread(e,x,y-d*.55,x,y-396,ACID,1.18,10)
        thread(e,x,y+455,x,y+d*.55,ACID,1.13,13)
        for j in (0,1,2):
            u=1269+56*j+settle(k-j*1.38,6,278,18,13,.253,.33)
            pr(e,'etch'+str(j),u,y+h*.5+51,43,ACID)
    gate=single(k,(-5,137),(6,44),(13,16),(17,0),(21,-104),(28,-507))
    ct(e,'logo',366,225+gate,399,VELLUM)
    txt(e,'nadir',279,333+gate,211,'4fe8b8',39,minor=True)
    txt(e,'song',1404,906-.45*gate,776,VELLUM,63,minor=True)
    ink(e,.387,.052,.026,.021,(x,y))
def telescope(e,t):
    light=e.f>=32.5
    sheet,p,g,lim=(VELLUM,SOOT,KOBE,'007160') if light else (SOOT,VELLUM,ACID,'64ffbe')
    u=single(t,(8,-640),(18,-332),(22,-65),(28,-10),(33,29),(39,125),(47,908))
    z=single(e.f,(13,712),(20,110),(27,22),(36,-29),(42,-214),(52,-906))
    x=1330+.47*z;y=511+.072*u
    e.flood(sheet)
    e.box(1405+.41*z,490,962,878,KOBE)
    e.cut(1420+.31*z,490,1018,879)
    e.im('eye',x+27,y+7,2232,1258,SOOT,VELLUM,contrast=1.64,dots=3.78,amt=.545)
    e.box(968+.26*z,493,228,934,KOBE,alpha=.49)
    e.uncut()
    chart(e,t,5,x,y,1314,p,g,0,.44)
    e.disk(x,y,748,SOOT)
    e.cut(x,y,733,kind=2)
    e.im('cirrus',x-241+.162*u,y,1894,col=KOBE,hi='9cddd1',contrast=1.67)
    e.uncut()
    pr(e,'bulge',x,y,932,g,r=42-.52*t,alpha=.818)
    e.disk(x,y,545,SOOT,alpha=.63)
    vignette(e,0,x,y,738,VELLUM,r=-17+.584*t+.091*u,contrast=1.79)
    signal(e,t,x,y,326,VELLUM,ACID)
    e.disk(x,y,794,VELLUM,stroke=1.46)
    e.disk(x,y,777,ACID,stroke=2.2)
    spark(e,x,y,148,ACID,SOOT)
    # Three measures follow their own clock on the same left margin.
    z1=settle(t,26,1471,23,16.2,.29,.31)
    z2=settle(t-2.28*rail.TRAIL,26,920,21,16,.29,.34)
    z3=settle(t-3.65*rail.TRAIL,26,1241,19,18,.259,.41)
    dx=u*.16
    e.box(364,110,563,2.5,p)
    mill(e,t,0,320,162,473,p,g,29,age=2.44)
    column(e,0,1828,319,49,VELLUM,401)
    txt(e,'exit',465+dx+z1,407,811,g,407)
    txt(e,'earth',390+dx+z2,674,620,p,53)
    txt(e,'atm',454+dx+z3,792,772,p,152)
    e.box(438,923,698,2.62,g)
    txt(e,'atmos',336+.114*u,970,489,p,48,minor=True)
    folio(e,t,1796,981,175,0,25,p,sheet,lim,0,3)
    runner(e,t,29,827,922,1684,922,ACID,KOBE)
    cap(e,0,1243,979,789,p)
    ink(e,.26,.043,.021,.034,(x,y))
def red(e,t):
    # The x-stroke becomes the keel. Areas of plain ink survive even at macro size.
    u,v=travel(t,'wing',54,1.23)
    x=1060+u*.56;y=476+.12*v
    e.flood('ffdf78')
    e.box(1057+.52*u,779,2689,867,KOBE,rot=-37)
    txt(e,'cut',x+7,y,2651,SOOT,1177)
    if STRONG:
        e.mask('vi/cut',x+7,y,2651,1177)
        e.im('eye',966+.22*u,522,2396,1444,SOOT,VELLUM,contrast=1.6)
        e.im('sines',1224,514,1802,933,KOBE,rot=15)
        e.unmask()
    e.box(944+u*.26,523+.11*v,2844,36,SOOT,rot=-37)
    pr(e,'keystrip',972+.2*u,505,2429,ACID,24,r=-37)
    e.raise_depth()
    ph=times(t,38,68,6,5,.96)
    paper.swift(e,t,1188+.83*u,561+.53*v,531,4-32*ph,56-46*ph,24-57*ph,INKSET,beat=.823)
    runner(e,t,51,191,923,1708,102,ACID,VELLUM)
    column(e,0,147,187,48,SOOT,243)
    vacancy(e,t,0,1739,905,149,0,SOOT,VELLUM,ACID,.063*u)
    ink(e,.36,.077,.017,.054)
def palm(e,t):
    k=e.f;dx,dy=travel(t,'wing',74,.21,1.4)
    xx,yy=travel(t,'wing',76,.7,3.7)
    aa,ab=ac.arm(k)
    px=654+.186*dx+aa;py=702+.076*yy+ab
    x,y,s,r,b,yaw=ac.flight(k)
    if not ac.ACT:x,y,s,r,b,yaw=948,519,298,-16,8,10
    e.flood(VELLUM)
    sx=579+.19*xx
    e.box(sx,535,753,969,KOBE)
    e.cut(sx,538,735,949)
    e.im('cirrus',891+.16*xx,522+yy*.168,1873,col=KOBE,hi='97eac0',contrast=1.52)
    chart(e,t,0,360,561,1669,VELLUM,ACID,0,.841)
    e.uncut()
    # The orbital line continues out of the colour plate, not a medallion.
    cradle=1078+.13*xx
    e.disk(cradle,410,1376,SOOT,h=476,stroke=1.69,rot=-26)
    e.disk(cradle,410,1384,KOBE,h=484,stroke=1.1,rot=-26)
    runner(e,t,79,249,877,1751,117,SOOT,'ffc711',2.77)
    tree(e,t,405,196,407,ACID,VELLUM)
    column(e,0,136,286,46,SOOT,366)
    e.im('glove',px,py,1711,1128,VELLUM,rot=5)
    e.im('hand',px,py,1711,1128,SOOT,rot=5,contrast=1.42)
    e.im('hand',px+3,py+1,1711,1128,KOBE,rot=5,alpha=.18,dots=3.5)
    if rail.DETAIL:
        for i in range(4,0,-1):
            xp,yp,ss,zz,_,_=ac.flight(k,2.18*i)
            e.disk(xp,yp,22+i*6,KOBE,stroke=1.67,alpha=.94-i*.142)
            thread(e,xp,yp,x,y,SOOT,1.16,0,.5)
    # The bird casts a hard shadow on the green stock and leaves it behind.
    e.raise_depth()
    paper.swift(e,k,x-17,y+54+.18*(515-y),s*.966,r,b,yaw,(KOBE,KOBE,SOOT,KOBE),beat=.91,op=.55)
    e.raise_depth()
    paper.swift(e,k,x,y,s,r,b,yaw,('0b0b17',VELLUM,'eb422b',ACID),beat=.985)
    signal(e,t,x,y,71,SOOT,ACID,1.21)
    spark(e,x,y,28,ACID,SOOT)
    ax=settle(k-1.74*rail.TRAIL,71,680,17,16,.29,.34)
    with mount(e,Link(1517,789-.61*ax,0,1)):
        txt(e,'crossing',0,-70,545,SOOT,154)
        e.box(0,51,546,2.5,SOOT)
        txt(e,'ground',0,88,541,SOOT,16,minor=True)
        folio(e,t,177,162,191,0,76,SOOT,VELLUM,'ffbb39')
        pr(e,'artist2',-125,153,289,SOOT,43)
    ink(e,.218,.036,.019,.011,(x,y))
DRAW={'dawn':slit,'bell':telescope,'red':red,'palm':palm}
def departure(e,t):
    d,h=travel(t,'air',109,.93)
    x=1003-.144*d;y=536-.457*h
    advance=single(e.f,(86,-874),(97,-321),(108,0),(113,94),(120,346),(128,942),(139,1964))
    e.flood(KOBE)
    e.cut(ck:=327+.186*d,537,966,1201)
    e.im('cirrus',951+.21*d,436+.17*h,2581,col=KOBE,hi=VELLUM,contrast=1.48)
    e.uncut()
    # A distant motif barely moves while the typographic wall is swept past it.
    chart(e,t,1,1404,541+.2*h,1374,VELLUM,SOOT,0,.57)
    txt(e,'cut',1084+.87*d,514,2421,ACID,852)
    e.box(192+.87*d,524,32,1172,SOOT)
    with mount(e,Link(235+.87*d,553,90,1)):
        txt(e,'glide',0,0,718,SOOT,55,minor=True)
    z=2.1+1.09*(t-108)
    u=x+advance*.59
    def bird(x,y,c,sm=0.):
        e.im('courier',x,y,1214,816,c,rot=-32+z,contrast=1.374,smear=sm)
    bird(u-57,y+42,KOBE,8)
    e.im('swiftpaper',u,y,1214,816,VELLUM,rot=-32+z)
    bird(u,y,SOOT)
    runner(e,t,103,73,1025,1741,74,VELLUM,KOBE)
    with mount(e,Link(1544+.192*d,902,0,1)):
        mill(e,t,0,0,0,562,SOOT,VELLUM,110)
        folio(e,t,187,83,197,0,108,SOOT,VELLUM,ACID,n=3)
    spark(e,u+362,y-268,62+fall(t,115,123,2.21)*51,ACID,SOOT)
    ink(e,.41,.037,.021,.074,(x,y))
def air(e,t):
    x=945+single(t,(118,-1535),(128,-533),(133,-175),(142,-21),(146,57),(155,875),(165,2193))
    y=519-(x-927)*.246
    e.flood(VELLUM)
    dx,dy=travel(t,'air',134,.113,3.95)
    # Do not attach the world to the bird. Two thin wires create height.
    a=380+dx*.114
    e.box(551,575,615,1.4,SOOT);e.box(1064,575,405,1.5,KOBE)
    pr(e,'ruler2',602,588,668,SOOT,18)
    cross(e,a,575,20,SOOT)
    signal(e,t,a,575,73,SOOT,KOBE,3.7)
    txt(e,'glide',a+123,654,329,SOOT,31,minor=True)
    txt(e,'ground',1485,548,382,KOBE,14,minor=True)
    for j in range(6):
        u=265+j*119
        e.disk(u,519-(u-927)*.246,6.1,KOBE)
    e.path(827,544,1878,285,1.37,KOBE)
    e.disk(x,y,103,KOBE,stroke=1.48)
    paper.swift(e,t,x,y,67,-16,37,8,INKSET)
    cross(e,x+44,y-24,12,SOOT,1.47)
    ink(e,.11,.021,.017,.014)
def tip(e,t):
    x,y=travel(t,'beam',157,.48,1.5)
    a=1130+x;b=491+.61*y
    w=4423
    e.flood(ACID)
    # Edge of the next page appears as the beak's horizon.
    e.box(1744+.486*x,540,574,1133,'fff3c6')
    e.im('courier',a-.352*w,b+.28*w*2/3,w,w*2/3,SOOT,src=4,contrast=1.34)
    thread(e,66,b,1910,b,SOOT,1.97)
    e.disk(a,b,513,SOOT,stroke=1.5)
    e.disk(a,b,476,SOOT,stroke=1.2)
    dial(e,a,b,602,KOBE,61+t*.419)
    txt(e,'star',1603+.27*x,222-.45*y,459,SOOT,152)
    folio(e,t,1511+.28*x,355,257,1,156,SOOT,VELLUM,ACID,0,4)
    runner(e,t,158,a,b,1371,212,KOBE,SOOT)
    # Lens flame ignites the next cold stock.
    u=wind(t,157,171,3.36)
    e.box(a,b,2542,1.2+11*u,KOBE,rot=-12)
    sparkle(e,a,b,88+u*3150,VELLUM,131+u*4371,-12)
    sparkle(e,a,b,43+u*2274,KOBE,81+u*2634,-12)
    ink(e,.36,.071,.021,.091,(a,b))
def lamp(e,t):
    dx,dy=travel(t,'beam',178,.59,2.05)
    ab,yt=ac.shutter(e.f);k=e.f
    x=1252+.213*dx+.58*ab*ac.ACT;y=577+.21*dy+yt*.35*ac.ACT
    e.flood(KOBE)
    e.box(1231,533,713,1180,'060e1e')
    e.cut(1231,533,713,1180)
    e.im('cirrus',1068+.46*dx,559+.29*dy,2059,col='060420',hi=KOBE,contrast=1.42)
    chart(e,t,0,1012,529,2011,ACID,VELLUM,0,.634)
    e.uncut()
    u=times(t,158,198,1.73,7.12,.88)
    txt(e,'bulb',418+settle(t,173,917,17,17,.265,.37),473,768,VELLUM,819)
    # Handset vertical side-bearing for the catalogue of the lamp.
    txt(e,'lampline',406,948,645,ACID,55,minor=True)
    e.box(870,515,1.46,985,ACID)
    x0=settle(t,172,-594,14,14,.27,.44)
    vignette(e,1,x+x0,y,998,VELLUM,r=-33+14*u,contrast=1.56)
    thread(e,x+x0,y-545,x+x0,y+470,ACID,1.21)
    tree(e,t,1688,760,358,VELLUM,ACID,.84)
    e.raise_depth()
    s=ac.mix(78+239*fall(t,166,177,2.4)+844*wind(t,182,197,3.42),
        43+280*fall(k,163,177,2.13)+914*wind(k,178,195,3.34))
    floret(e,t,x+64+x0,y-94,s,4+19*u,37-64*u,15+91*u,.32+1.13*u,hi='f6ffff')
    e.raise_depth()
    mill(e,t,1,1592,927,488,VELLUM,ACID,178)
    column(e,1,1768,262,64,VELLUM,386)
    ink(e,.27,.069,.016,.078,(x,y))
def light(e,t):
    k=e.f;lit=k>=206.5
    page,bg,p,c=(VELLUM,KOBE,SOOT,ACID) if lit else (SOOT,ACID,VELLUM,KOBE)
    u=times(t,185,225,5.4,5.6,.946)
    d=far(t,'bloom',206,.8,2.1)
    af,bf=ac.shutter(k);x=1217+.122*d+af*.682*ac.ACT;y=517-.03*d+bf*.59*ac.ACT
    e.flood(page)
    # Fold slants towards the corner. Serif swash and blue sheet overlap
    # only on the last two letters. Keep the left half clear on the second pass.
    e.box(x+427,y,1051,1977,bg,rot=17)
    e.cut(x+424,y,1013,1975,rot=17)
    e.im('iris',x+194,y+54,1418,1320,SOOT,'a2e3ff',rot=-8,contrast=1.46,dots=4.71,amt=.6)
    e.uncut()
    chart(e,t,6,x+204,y+26,1132,p,bg,0,.55)
    e.raise_depth()
    floret(e,t,x+196,y-24,423+65*u,12+28*u,49-94*u,-34+102*u,1.09,g=c,hi='faffff',base=p)
    e.raise_depth()
    ao,bo=ac.lighting(k,u)
    a=ac.mix(settle(t,199,1534,21,14,.28,.4),ao)
    b=ac.mix(settle(t,201,-1432,16,15,.26,.22),bo)
    xx=711+a
    txt(e,'light',xx+10,379,1274,c,473)
    txt(e,'light',xx,368,1274,p,473)
    txt(e,'it',225+b,789,210,p,226)
    txt(e,'up',641+b,791,581,bg,333)
    # Opposite travel, no repeated black bar.
    runner(e,t,202,103,643,953,643,p,bg,1.8,1.3)
    signal(e,t,xx-245,193,66,ACID if lit else VELLUM,page)
    mill(e,t,1,343+.032*d,86,515,p,bg,199)
    folio(e,t,1598+.068*d,950,420,1,199,SOOT,VELLUM,ACID,0,5)
    txt(e,'lux',536,1012,885,p,27,minor=True)
    ray=ac.strip(k)
    if ac.ACT and 188<k<228:
        spark(e,ray,630-.32*(ray-799),49,ACID,p)
    ink(e,.285,.073,.022,.042,(x+91,y))

def passlight(e,t):
    dx,dy=travel(t,'news',230,.54,2.1)
    u=times(t,216,246,5.7,6.,1.37)
    x=628+dx*.272;y=583+dy*.42
    e.flood(SOOT)
    e.box(1551+dx*.72,527,648,798,ACID)
    e.cut(1551+dx*.72,527,642,791)
    e.im('iris',1394+.44*dx,529+dy*.12,1177,1111,SOOT,ACID,contrast=1.74,dots=4.2,amt=.61)
    e.uncut()
    txt(e,'raise',505,174+.058*dy,876,VELLUM,137)
    chart(e,t,4,613,409,803,VELLUM,ACID,0,.65)
    e.im('hand',x-22,y+234,1893,1262,VELLUM,rot=7,contrast=1.58)
    silverlines(e,t,x+277,y-97,646,-14,24+181*u,-1,'track2',ACID,SOOT,.68)
    spark(e,x+267,y-135,123+72*u,VELLUM,KOBE)
    e.raise_depth()
    silverlines(e,t,x+277,y-97,646,-14,24+181*u,1,'track2',ACID,SOOT,.61)
    runner(e,t,230,x+267,y-135,1680,390,ACID,VELLUM,1.63)
    folio(e,t,1722,956,288,1,227,VELLUM,SOOT,KOBE,0,4)
    cap(e,1,967,1015,1110,VELLUM)
    ink(e,.42,.083,.018,.072,(x+277,y-97))
DRAW.update(departure=departure,air=air,spark=tip,lamps=lamp,blaze=light,match=passlight)
