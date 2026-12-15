"""Prismatic edition / chapter 1–2. The pinhole, armillary and bulb share a ray."""
from cabinet import *
import dispatch
from cadence import local
import accents as ac
def slit(e,t):
    # The central image and plate marks enter at different speeds.
    e.flood(SOOT)
    r=single(t,(-6,.0),(1,18),(8,145),(12,167),(18,398),(27,1118))
    x=965+settle(t,7,624,16,18,.236,.31)+far(t,'ascent',14,.087,1.7)
    k=e.f
    r=ac.mix(r,single(k,(-2,16),(3,68),(9,253),(14,342),(17,516),(21,912),(27,1381)))
    x=ac.mix(x,975.+single(k,(-3,-1490),(1,-826),(6,-169),(9,-37),(15,14),(20,33),(27,288)))
    y=536.
    hue=VELLUM if t>9 else ACID
    chart(e,t,0,979,y,1887,KOBE,KOBE,0,.58)
    e.cut(960,y,1743,r)
    e.flood(VELLUM)
    e.im('eye',x+18,y+37,2128,col=SOOT,hi=VELLUM,contrast=1.44)
    e.im('sines',x,y,1970,713,KOBE,rot=-8,alpha=.77)
    e.uncut()
    for i in (-1,1):
        u=y+i*r/2.
        e.box(960,u+i*485,2045,970,SOOT)
        e.box(960,u,1773,1.7,ACID)
        e.box(960-i*(301+6*t),u,253,9,KOBE)
        pr(e,'ruler2',960-1.1*t,u+i*26,1641,VELLUM,41,180 if i==1 else 0)
        series(e,t,77 if i<0 else 1843,y,65,VELLUM,SOOT,ACID,[0,4,2],164,delay=1.95,enter=7,box=False)
    r0=181+239*fall(t,-3,14,2.75)+wind(t,14,24,3.449)*822
    r0=ac.mix(r0,298+182*fall(k,-6,8,2.22)+wind(k,11,25,2.83)*879)
    e.disk(x,y,r0,SOOT)
    e.cut(x,y,r0-4,kind=2)
    e.im('cirrus',x+61,y,1270,col=KOBE,hi=VELLUM)
    e.im('prior/lidMesh',x,y,r0,col=ACID)
    vignette(e,0,x,y,r0*.964,SOOT,r=-13+1.37*t)
    e.uncut()
    dial(e,x,y,r0*1.14,VELLUM,t*2.77)
    e.disk(x,y,r0*.416,SOOT)
    sparkle(e,x,y,r0*.327,ACID,r0*.427)
    ct(e,'logo',264,116,377,VELLUM)
    guide(e,0,1632,945,402,ACID)
    leg(e,'lyric',419,960,683,VELLUM,58)
    ct(e,'foot',1131,109,989,hue)
    pr(e,'etch2',1774,101,74,ACID)
    ink(e,.32,.045,.018,.024,(x,y))
def observatory(e,t):
    # A negative of the moving eye hands its pupil to a brass sphere.
    dx,dy=travel(t,'ascent',29,.89,2.37)
    u=times(t,15,47,6,5,.627)
    # A stepped printing decision belongs to displayed frames, not to a kick scale.
    light=e.f>=32.5
    b,p,g,r=(VELLUM,SOOT,KOBE,ACID) if light else (SOOT,VELLUM,ACID,KOBE)
    x=977+.203*dx;y=526+.16*dy
    e.flood(b)
    e.cut(953,520,1512,761)
    e.im('eye',x+38,y+6,1801,1199,p,b,contrast=1.27,dots=4.2,amt=.51)
    e.uncut()
    e.rect(953,520,1522,769,p,stroke=1.67)
    e.rect(953,520,1553,790,p,stroke=1.18)
    chart(e,t,8,960,519,1612,p,g,0,.67)
    e.disk(x,y,757,b)
    e.cut(x,y,748,kind=2)
    e.im('cirrus',x+.44*dx,y,1873,col=KOBE,hi=p,contrast=1.32)
    e.uncut()
    e.disk(x,y,757,p,stroke=4.8)
    pr(e,'escapement',x,y,1100,p,None,-7+u*46)
    pr(e,'bulge',x,y,904,g,None,0,alpha=.88)
    e.disk(x,y,564,KOBE,alpha=.61)
    e.disk(x,y,445,SOOT)
    # Single dome printed in two very different inks at the colour turn.
    vignette(e,0,x,y,717,VELLUM,r=-17+21*u,contrast=1.31)
    e.disk(x,y,207,SOOT);sparkle(e,x,y,139,ACID,192,3*u)
    spindle(e,t,x,y,613,p,b,g,1.86,0,159,7,26,42)
    xx=settle(t,26,748,14,13,.285,.43)
    for j,(lab,x0,w) in enumerate([('exit',429,484),('earth',1425,460),('orb',1432,463)]):
        a=(xx if j==0 else -settle(t,28+j,991,15,13,.29,.41))
        yy=[573,476,603][j]+dy*.071
        hh=[201,98,114][j]
        ct(e,lab,x0+a+7,yy+7,w,SOOT,hh)
        ct(e,lab,x0+a,yy,w,ACID if not light else VELLUM,hh)
    for j,s in enumerate((-1,1)):
        e.box(956+s*845,517,116,630,r)
        if j:ct(e,'v0',1801,517,93,SOOT if light else VELLUM,604)
        else:pr(e,'artistV',111,514,68,SOOT if light else VELLUM,378)
        pr(e,'etch'+str(3+j),956+s*845,897,69,p)
    canon(e,t,381,89,547,p,b,g,0,-1,21)
    guide(e,0,1610,78,424,p,b)
    cap(e,0,554+.12*dx,986,936,p)
    pr(e,'keystrip',1486+.18*dx,987,668,p)
    ink(e,.29,.061,.022,.024,(x,y))
def departure(e,t):
    # Large maintained velocity through the plane, the central cluster travels
    # on a distinct small arc and releases the bird into the long shot.
    d,h=travel(t,'air',109,.93)
    x=1003-.14*d;y=558-.39*h
    e.flood(SOOT)
    e.im('cirrus',941+d*.17,571-h*.33,2704,col=KOBE,hi=VELLUM,contrast=1.29)
    e.cut(460+.221*d,531,1058,1668,rot=-9)
    e.im('cirrus',941+d*.17,571-h*.33,2704,col=VELLUM,hi=SOOT,contrast=1.38)
    e.uncut()
    chart(e,t,1,x*.3+743+d*.06,542,2012,VELLUM,ACID,-9,.64)
    for j in range(4):
        u=233+d*1.03+911*j;v=480+h-106*j
        if u< -700 or u>2540:continue
        with mount(e,Link(u,v,9,1.)):
            e.box(0,0,459,1149,[ACID,KOBE,SOOT,VELLUM][j])
            ink1=[SOOT,VELLUM,ACID,KOBE][j]
            pr(e,'irisX',117,48,165,ink1,772)
            pr(e,'artistV',-97,9,139,ink1,577)
            guide(e,0,0,485,411,ink1)
            pr(e,'ruler2',0,-466,383,ink1)
    e.im('prior/rays',x,y,1358,col=SOOT,rot=4.13*(t-101))
    e.disk(x,y,423,ACID)
    e.disk(x,y,381,SOOT)
    e.im('courier',x-18,y+12,1151,787,KOBE,rot=-25+.45*(t-108),contrast=1.28,smear=8)
    e.im('swiftpaper',x,y,1151,787,VELLUM,rot=-25+.45*(t-108))
    e.im('courier',x,y,1151,787,SOOT,rot=-25+.45*(t-108),contrast=1.05)
    sp=max(6.,187-6.8*(t-104))
    sparkle(e,x+339,y-295,sp,ACID,sp*1.56)
    xx=504+.051*d;yy=542-.031*d
    e.box(xx,yy,602,599,SOOT,rot=-8)
    with mount(e,Link(xx,yy,-8,1.)):
        ct(e,'exit',0,-82,531,VELLUM,218)
        ct(e,'flight',0,94,511,ACID,79)
        pr(e,'keystrip',7,206,423,VELLUM)
    cap(e,0,501,90,828,VELLUM,SOOT)
    canon(e,t,1485,974,673,ACID,SOOT,KOBE,0,0,94)
    horizon(e,t,934,862,1966,VELLUM,ACID,0,-9)
    e.box(960,866,1602,93,KOBE,rot=-9)
    e.im('track0',927+.039*d,872-.0062*d,1197,54,VELLUM,rot=-9)
    ink(e,.39,.08,.025,.042,(x,y))
def lamp(e,t):
    # Rectangular proof → oval aperture: the filament is between labels.
    dx,dy=travel(t,'beam',178,.59,2.05)
    ab,yt=ac.shutter(e.f)
    x=1177+.21*dx+ab*.61*ac.ACT;y=535+.21*dy+yt*.35*ac.ACT
    e.flood(KOBE)
    chart(e,t,1,1004+.25*dx,519+.35*dy,2029,VELLUM,SOOT,-2,.68)
    e.cut(1070+.15*dx,540,1218,793,rot=-7)
    e.im('cirrus',1068+.46*dx,506+.29*dy,2011,col='060420',hi=KOBE,contrast=1.28)
    e.uncut()
    e.rect(1070+.15*dx,540,1234,810,VELLUM,rot=-7,stroke=2.1)
    chart(e,t,0,1143,581,1643,ACID,VELLUM,0,.7)
    ct(e,'plus',341+settle(t,173,913,14,17,.252,.39),482,493,VELLUM,542)
    ct(e,'light',479+settle(t,177,982,17,13,.249,.54),752,581,ACID,221,-9)
    x0=settle(t,172,-622,14,14,.27,.44)
    spindle(e,t,x,y,573,VELLUM,KOBE,ACID,1.31,3,87,6,169,87,-1)
    vignette(e,1,x+x0,y,837,ACID,r=-18+.33*(t-178),contrast=1.47)
    e.raise_depth()
    v=times(t,157,198,1.71,7.1,.91)
    s=73+210*fall(t,166,177,2.4)+864*wind(t,182,197,3.42)
    s=ac.mix(s,42+271*fall(e.f,163,177,2.13)+870*wind(e.f,178,195,3.34))
    floret(e,t,x+59+x0,y-92,s,4+17*v,37-61*v,15+91*v,.31+1.03*v,hi='f6ffff')
    e.raise_depth()
    spindle(e,t,x,y,573,VELLUM,KOBE,ACID,1.31,3,87,6,169,87,1)
    guide(e,1,275,102,426,VELLUM,SOOT,-4)
    series(e,t,1812,490,98,VELLUM,KOBE,ACID,[2,3,5,0],172,0,1.91,169,False)
    leg(e,'description',474,1011,790,VELLUM,67)
    canon(e,t,1326,991,609,VELLUM,KOBE,ACID,1,0,168)
    ink(e,.27,.066,.018,.079,(x,y))
def light(e,t):
    # One flat chart at the edge; two strips of type intersect the photograph.
    live=e.f>=206.5
    b,p,g,c=(VELLUM,SOOT,KOBE,ACID) if live else (ACID,SOOT,KOBE,VELLUM)
    u=times(t,185,225,5.4,5.6,.946)
    d=far(t,'bloom',206,.8,2.1)
    af,bf=ac.shutter(e.f)
    x=986+.122*d+af*.682*ac.ACT;y=506-d*.03+bf*.59*ac.ACT
    e.flood(b)
    chart(e,t,1,983,539,1675,p,g,0,.42)
    chart(e,t,2,x,y,1644,g,g,-22,.7)
    vignette(e,1,x-371,y+111,862,p,r=-29,alpha=.95)
    e.disk(x,y,886,g);pr(e,'bulge',x,y,1130,p,None,-11+t*.17)
    e.disk(x,y,841,p)
    e.cut(x,y,839,kind=2)
    e.im('iris',x,y,972,912,g,VELLUM,rot=-7,contrast=1.43,dots=4.,amt=.53)
    e.uncut()
    pr(e,'escapement',x,y,1305,p,None,-t*.35)
    e.raise_depth()
    floret(e,t,x,y,372+63*u,12+23*u,46-93*u,-24+101*u,1.13,g=c,hi='faffff',base=p)
    e.raise_depth()
    off=settle(t,199,1168,18,14,.31,.51)-wind(t,212,224,3.18)*1588
    ao,bo=ac.lighting(e.f,u)
    off=ac.mix(off,ao)
    with mount(e,Link(804+off,479-.125*off,-7,1)):
        e.box(0,12,1095,178,g)
        ct(e,'light',13,14,1035,p,421)
        ct(e,'light',-1,0,1035,c,421)
    ax=settle(t-2.18*rail.TRAIL,202,-1132,18,16,.311,.441)+wind(t,216,225,2.8)*926
    ax=ac.mix(ax,bo)
    with mount(e,Link(1209+ax,670-.125*ax,-7,1)):
        e.box(7,0,578,129,p)
        ct(e,'lit',0,0,545,ACID,203)
    ray=ac.strip(e.f)
    if ac.ACT and 182<e.f<228:
        with mount(e,Link(ray,578-.123*(ray-965),-7,1.)):
            e.box(0,0,841,1.8,KOBE)
            sparkle(e,0,0,87,VELLUM,188)
            pr(e,'foot1',-179,22,206,SOOT,32)
    assay(e,t,1,194,536,250,p,b,g,0,1,189)
    series(e,t,1758,537,129,b,p,g,[1,4,5,3,0],125,9,2.01,190)
    ct(e,'v1',1585,546,61,p,560)
    edges(e,t,1,p,b,g,46,1029)
    ink(e,.26,.056,.019,.045,(x,y))
def match(e,t):
    dispatch.match(e,t)
    # The hand relinquishes the lamp before the paper enters.
    sx=settle(t,226,-470,14,15,.29,.681)
    chart(e,t,5,388,268,533,VELLUM,ACID,-9,.83)
    ct(e,'lit',1604+sx,695,465,VELLUM,246,-9)
    canon(e,t,360,953,534,ACID,SOOT,KOBE,1,-2,220)
DRAW={'dawn':slit,'bell':observatory,'departure':departure,'lamps':lamp,'blaze':light,'match':match}
