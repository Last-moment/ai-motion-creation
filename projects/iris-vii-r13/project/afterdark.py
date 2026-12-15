"""Nine optical fields. The readout of the instrument becomes the postmark."""
from optical import *
from dolly import travel,far,high,settle,decay,parent,feather
VOID='090818';GLASS='3466ac';RUBY='ff4270';GOLD='ffd15d';AZ='58dbff'
def split(e,t):
    # The previous portrait stays in the actual optical facets. The plate
    # on the outside travels parallax left to right while the gem turns.
    dx,dy=travel(t,'glass',925,1.,1.17)
    q=times(t,900,954,5.,6.9,1.21)
    e.flood(SOOT)
    e.im('cirrus',824+dx*.45,507+dy*.38,2713,col=SOOT,hi=KOBE,contrast=1.32,alpha=.77)
    iv.litho(e,'chartsIV',1036+dx*.34,517+dy*.17,1798,VELLUM,14,.79)
    iv.litho(e,'globeIV',927+dx*.54,536+dy*.34,1533,ACID,-21,.78)
    x=913+.263*dx;y=464+.18*dy
    e.im('rosette',x,y,1395,col=ACID,rot=21*q)
    e.disk(x,y,944,SOOT)
    tx.lens(e,t,x,y,1634,1464,(SOOT,VELLUM,KOBE,ACID),877,q,.39,.21,.013,53)
    e.im('dial',x,y,1071,col=VELLUM,rot=-36*q)
    e.im('seal6',x,y,921,col=KOBE,rot=66*q)
    e.raise_depth()
    rota(e,t,x,y,558,-1,VELLUM,KOBE,ACID,44+34*q,-q,18,'track9',.91)
    s=single(t,(899,1298),(908,704),(923,414),(940,392),(952,286))
    paper.window(e,t,x,y,s,-8.+45*q,34-58*q,49-84*q,INKSET,key(877),
                 n=11,drift=-.153+.32*q,room=.95)
    e.raise_depth()
    rota(e,t,x,y,558,1,VELLUM,KOBE,ACID,44+34*q,-q,18,'track9',.91)
    e.disk(x,y,s*2.065,ACID,stroke=1.61)
    # The display is its own gate moving *against* the crystals.
    y1=792+settle(t,919,-599,18,14,.271,.49,'critical')
    cut=wind(t,935,951,2.67)
    e.box(924-1126*cut,y1,1472,329,SOOT,rot=-5)
    e.im('frozen',923-1133*cut,y1-3,1387,281,VELLUM,rot=-5)
    e.im('glass',942-1157*cut,y1+223,759,44,ACID)
    rim(e,t,9,145,505,771,VELLUM,SOOT,ACID)
    e.im('mark9',1714,232,152,col=ACID)
    pr(e,'keystrip',1453,91,714,VELLUM)
    ink(e,.314,.107,.021,.088,(x,y))
def flight(e,t):
    # Look into the reverse side of the stone. F014 of the opening sky
    # appears first inside the cut, then through the last crystal sheet.
    dx,dy=travel(t,'edge',958,.93,2.2)
    q=times(t,938,975,5.71,6.7,1.76)
    x=724+dx*.36;y=486+.27*dy
    e.flood(KOBE)
    e.im('guilloche',x,y,2115,col=ACID,rot=-13+27*q)
    e.im('frozen',1165+dx*.74,563+dy*.673,2329,651,ACID,rot=-11,alpha=.43)
    e.im('rosette',x,y,1699,col=VELLUM,rot=13+25*q)
    tx.lens(e,t,x,y,2373,1671,INKSET,14,q,.32,.176,.027,27)
    w=single(t,(933,471),(946,886),(958,1211),(977,1886))
    paper.window(e,t,x,y,w,-26+11*q,-33+14*q,-59+63*q,INKSET,key(14),
                 n=9,drift=-.074+.32*q,room=1.)
    # A photographic city interrupts the front lens. Ink and lens share
    # a boundary but retain different focal planes.
    e.disk(x,y,701,SOOT)
    e.cut(x,y,664,664,kind=2)
    e.im('cirrus',x+.239*dx,y-.091*dy,1583,col='1a4972',hi=VELLUM,contrast=1.18)
    skyline(e,x-326+dx*.44,y+136+dy*.13,1856,SOOT,dots=3)
    e.uncut()
    dial(e,x,y,732,ACID,62*q)
    e.disk(x,y,715,VELLUM,stroke=2.6)
    e.disk(x,y,623,SOOT,stroke=1.57)
    e.im('mark9',x,y-198,153,col=SOOT,rot=-24+61*q)
    e.box(1436+.074*dx,458,649,337,SOOT,rot=-9)
    e.im('crystal',1436+.074*dx,458,518,243,VELLUM,rot=-9)
    e.box(1517,918,698,128,SOOT)
    pr(e,'chip9',1520,918,542,VELLUM)
    sky(e,t,477,71,ACID,VELLUM,dx*.39,dy*.89,size=1.21)
    ink(e,.34,.092,.026,.129,(x,y))
def shards(e,t):
    # A twelve frame break, preserving velocities of the separated facets.
    u=times(t,965,991,4.05,3.91,1.22)
    dx,dy=travel(t,'edge',974,1.,.41)
    e.flood(SOOT)
    e.im('glass',912+dx,548,2091,201,KOBE,rot=-9)
    x=571+dx*.312;y=518+.31*dy
    tx.lens(e,t,x,y,2611,1677,INKSET,14,u,.68,.293,.02,71)
    e.im('dial',x,y,1289,col=ACID,rot=11+91*u)
    paper.window(e,t,x,y,564,-32+81*u,33,-21+78*u,INKSET,key(14),
                 n=9,drift=.14,room=1.,spread=at(t,969,985)**1.62*1.41,melt=at(t,975,987))
    e.disk(x,y,142,SOOT);sparkle(e,x,y,94,VELLUM,169)
    cells(e,t,1421,878,642,VELLUM,SOOT,ACID,9)
    ink(e,.31,.073,.018,.131,(x,y))
def home(e,t):
    # Same landmarks as the first 22 frames, now looked at from above.
    dx,dy=travel(t,'reprise',994,.93,1.62)
    a=times(t,975,1020,3.6,4.85,1.84)
    x=671+.31*dx;y=364+.186*dy
    e.flood(SOOT)
    e.im('cirrus',970+dx*.23,569+dy*.16,2787,col='0f2c2d',hi=KOBE,contrast=1.1)
    e.im('guilloche',x,y,1354,col=VELLUM,rot=-9.-32*a)
    e.disk(x,y,833,VELLUM)
    e.cut(x,y,805,805,kind=2)
    e.im('eye',x+5,y+3,1537,col=VELLUM,hi=SOOT,contrast=1.28,src=2)
    e.uncut()
    e.disk(x,y,318,SOOT)
    dial(e,x,y,928,SOOT,25+81*a)
    e.im('star',x,y,133,258,ACID)
    sky(e,t,5,132,VELLUM,ACID,dx*.31,dy*.29,size=1.34,op=.88)
    skyline(e,529+.81*dx,697+.43*dy,2983,VELLUM,op=.88)
    skyline(e,1034+1.018*dx,817+.79*dy,3172,SOOT,op=.98)
    # The repeated utterance cuts like a typewriter carriage, no recoil.
    u=settle(t,991,-821,18,17,.324,.54,'critical')
    e.box(1397+u,303,856,344,SOOT,rot=-7)
    e.im('second',1392+u,266,743,147,VELLUM,rot=-7)
    e.im('back',1419+u,399,529,73,ACID,rot=-7)
    e.box(1464,898,693,128,SOOT)
    e.im('track10',1466,899,637,51,ACID)
    pr(e,'artistV',92,337,58,ACID,329)
    # The glint and the wing pass behind the caption on separate planes.
    xx,yy=lag(t,1.43)
    paper.swift(e,t,xx-194,yy+104,241+228*a,-19+3*a,46-72*a,18,INKSET,source=key(14),gain=.93)
    ink(e,.27,.093,.02,.07,(x,y))
def launch(e,t):
    dx,dy=travel(t,'jump',1029,.98,1.25)
    x,y=lag(t,.92)
    a=times(t,1005,1048,6.,4.4,1.55)
    e.flood(VELLUM)
    iv.litho(e,'chartsIV',911+dx*.29,537+dy*.38,2045,SOOT,-7,.91)
    iv.litho(e,'globeIV',1162+dx*.53,476+dy*.3,1707,KOBE,-11,.81)
    e.im('track10',912+dx*.914,494+dy*.223,2872,475,KOBE,rot=-11)
    e.disk(1290+dx*.41,487+dy*.592,1002,SOOT)
    e.im('rosette',1290+dx*.41,487+dy*.592,1123,col=KOBE,rot=11*a)
    # Perforation and long sweep described by the 3D paper wing. Close on
    # the near wing first and part company with it from the far end.
    u=single(t,(1004,2102),(1015,1432),(1021,938),(1029,526),(1043,172))
    bx=x-327+.14*dx;by=y+144+dy*.459
    e.im('dial',bx,by,1240,col=SOOT,rot=-91*a)
    paper.swift(e,t,bx,by,u,-15-13*a,54.-66*a,-24+57*a,INKSET,
                source=key(14),beat=.91,gain=.97,spec=.55)
    e.box(384,863,584,201,SOOT,rot=-6)
    e.im('back',383,834,464,93,VELLUM,rot=-6)
    e.im('track10',396,922,477,43,ACID,rot=-6)
    e.im('arrival',1664,877,271,165,SOOT,rot=-8)
    e.box(1741,181,176,214,SOOT)
    e.im('mark10',1742,149,131,col=ACID)
    e.im('no10',1743,247,87,col=VELLUM)
    ink(e,.24,.081,.023,.11,(bx,by))
def speck(e,t):
    # The suddenly empty shot is the answer to F128. In this shot the
    # smallest object is the key, so nothing else enters its white reserve.
    dx,dy=travel(t,'jump',1045,.94,1.76)
    q=times(t,1036,1063,4.8,6.1,1.12)
    x,y=pos(t)
    e.flood(SOOT)
    sky(e,t,513,311,VELLUM,ACID,dx*.67,dy*.83,1.,op=.92,size=.91,long=.62)
    e.path(-60,772,1983,281,2.05,ACID)
    e.im('measure',878+dx*.11,618+dy*.21,1712,col=ACID,rot=-13.494)
    e.im('dial',x,y,322,col=KOBE,rot=-41*q)
    e.disk(x,y,236,SOOT);e.disk(x,y,236,VELLUM,stroke=1.8)
    sparkle(e,x,y,102,ACID,211)
    paper.swift(e,t,x,y,87,-16,3,29,AIRSET)
    e.im('day',432,816,596,57,ACID,rot=-13.49)
    e.im('no10',140,119,117,83,VELLUM)
    pr(e,'artistV',1842,781,41,VELLUM,216)
    ink(e,.31,.077,.021,.046,(x,y))
import binding as iv
def fieldtrip(e,t,cx,cy,p):
    # One traversal of a volume. Each paper fleck crosses the plane once.
    # The trails are evaluated at a second time on the same projection.
    start=single(t,(1048,-.18),(1055,.029),(1067,.36),(1088,1.21),(1102,1.41))
    for j,(a,b,s,v) in enumerate(stars(635,589)):
        z=1.45+b*.94-start
        if z<.081:continue
        x=(a-.5)*2117;y=(v-.5)*1171
        u=cx+x/z;w=cy+y/z
        if u<-240 or u>2160 or w<-130 or w>1210:continue
        span=.027+.11*s
        r=degrees(atan2(y,x))
        d=min(51,(.7+9.4*s*s)/z)
        ink=VELLUM if v<.49 else AZ if v>.81 else RUBY if s>.51 else GOLD
        e.path(cx+x/(z+span),cy+y/(z+span),u,w,max(1.,.16*d),ink,alpha=.43)
        if j%13==7:e.im('mark'+str(j%12),u,w,d*3.5,col=ink,rot=r)
        elif j%4==3:sparkle(e,u,w,d*.9,ink,d*2.13,r+90)
        else:e.disk(u,w,d*.66,ink)
def beyond(e,t):
    a=times(t,1049,1104,6.2,7.1,1.31)
    x,y=lag(t,.64)
    e.flood(VOID)
    dx,dy=travel(t,'jump',1066,.95,3.17)
    e.im('cirrus',1051+dx*.46,549+dy*.67,2659,col=VOID,hi='312563',contrast=1.61)
    iv.litho(e,'chartsIV',853+dx*.59,538,2260,VELLUM,0,.45)
    iv.litho(e,'globeIV',x,y,1908,KOBE,-9.+14*a,.96)
    e.im('guilloche',x,y,1267,col=ACID,rot=-9+31*a,alpha=.57)
    e.disk(x,y,813,SOOT)
    iv.litho(e,'fibres',x,y,911,ACID,37*a,.83)
    e.disk(x,y,717,KOBE,stroke=3.4)
    iv.litho(e,'escapement',x,y,848,GOLD,-47*a)
    fieldtrip(e,t,x,y,a)
    e.raise_depth()
    ringtype(e,x,y,521,tilt=61,turn=-12,phase=71*a,roll=17+49*a,yaw=4,
             width=.77,wave=.16,twist=.29,fore=SOOT,back=ACID,
             foil='record',style=1,nr=4.6,holes=41,cam=4.9,wire=True)
    starSize=single(t,(1049,79),(1057,151),(1079,199),(1089,87),(1099,51))
    iv.astrolabe(e,t,x,y,starSize,VELLUM,KOBE,RUBY,43*a)
    sparkle(e,x,y,795,VELLUM,28,-9)
    sparkle(e,x,y,38,VELLUM,356,-9)
    # Ink words separate along their baselines while the star crosses both.
    skip=wind(t,1083,1104,2.31)
    x1=874+settle(t,1066,1578,22,15,.285,.463)-1169*skip
    x2=1036+settle(t,1069,-1339,21,17,.288,.541,'critical')+1273*skip
    edgeword(e,old('dys'),x1,258-(x1-874)*.12,1432,223,ACID,SOOT,-7,8)
    edgeword(e,'galaxy',x2,747-(x2-1036)*.12,1112,333,VELLUM,SOOT,-7,11)
    iv.litho(e,'vert11',1798,473,72,GOLD,h=579)
    iv.micro(e,11,1743,132,211,VELLUM,SOOT)
    iv.litho(e,'chip11',334,992,429,VELLUM)
    iv.grad(e,1472,974,721,ACID)
    ink(e,.384,.091,.023,.173,(x,y))
def vestige(e,t):
    # A box of loose miniature contact prints, each painted with a unique
    # frame from the 12 chapters. Position and deflection share the same
    # continuous falling curve. Only the paper hinges can recede.
    groups=[]
    for i,k in enumerate(inkflight.STACK):
        j=(i*5)%12;col=j%4;row=j//4
        delay=1.16*i
        dt=t-delay
        start=1066
        z=single(dt,(1062,2.1),(1073,1.87),(1088,1.36),(1097,.89),(1111,.613),(1129,.141),(1138,.09))
        wid=min(929,185./max(.2,z))
        u=single(dt,(1067,0.),(1082,.18),(1096,.571),(1114,1.16),(1129,2.1))
        x=955+(col-1.5)*405/z+(u-.654)*292
        y=532+(row-1)*317/z+104-268*u
        q=single(dt,(1071,75.),(1086,49.),(1096,20.),(1105,-8.),(1120,-46.),(1132,-74.))
        # Slight offset is carried by the tilt, not an oscillating camera.
        turn=(4.7-row*3.1)+(col-2)*2.-9*u
        groups.append((z,x,y,wid,turn,q,k,i))
    for z,x,y,w,turn,q,k,i in sorted(groups,reverse=True):
        if abs(x-960)>1080+w*1.5 or abs(y-540)>697+w*1.3:continue
        e.im('tooth0',x,y,w*2.16,w*1.27,VELLUM,rot=turn,alpha=.81)
        paper.panel(e,x,y,w,turn,.28*q,q*(-1 if i%2 else 1),INKSET,key(k))
def returning(e,t):
    # The plates are motion, the central sum is readable type on a dark
    # roundel. These are the actual grains from the snow source.
    dx,dy=travel(t,'dark',1109,.85,3.42)
    a=times(t,1083,1135,3.5,5.,1.31)
    e.flood(SOOT)
    iv.litho(e,'globeIV',939+dx*.55,602+dy*.411,1815,ACID,-11,.67)
    iv.litho(e,'dotsky',916+dx*.72,579+dy*.44,2213,VELLUM,-11,.86)
    vestige(e,t)
    x,y=pos(t)
    w=single(t,(1080,114),(1092,486),(1103,978),(1115,1127),(1132,1514))
    e.disk(x,y,w*.73,SOOT)
    e.im('guilloche',x,y,w*.918,col=KOBE,rot=14+61*a)
    e.disk(x,y,w*.677,SOOT)
    e.im('seal7',x,y,w*.673,col=ACID,rot=16-22*a)
    e.im('dial',x,y,w*.758,col=VELLUM,rot=54-71*a)
    iv.litho(e,'bulge',x,y,w*1.214,VELLUM,0,.46,h=w*.538)
    e.im(None,x,y-13,974,317,SOOT,kind=3)
    e.im(None,x,y-13,949,308,ACID,kind=3,stroke=1.4)
    tx.particles(e,t,x,y-13,761,159,(VELLUM,ACID,GOLD),glide(t,1085,1104),
                 at(t,1116,1137),1.81,.99,.041,which=2,lean=-.021)
    e.im('receipt',x,y+.187*w,348,71,RUBY,rot=-8)
    iv.pathmarks(e,t,x,y+.19*w,w,ACID,1,-8)
    e.box(960,57,1922,118,VOID)
    iv.header(e,t,11,VELLUM,SOOT,ACID,1107,at=59,sm=.92)
    ink(e,.26,.068,.021,.057,(x,y))
def starpost(e,t):
    # The engraved side proofs of III retire as the eye ultimately
    # becomes a star postmark; the new logotype belongs to the courier.
    a=times(t,1118,1175,5.8,1.7,1.07)
    u=fall(t,1119,1156,2.67)
    dx,dy=travel(t,'post',1145,.93,1.87)
    x=962+.13*dx;y=494+.19*dy
    e.flood(VOID)
    iv.litho(e,'chartsIV',953+.44*dx,542+.7*dy,2051,VELLUM,0,.46)
    iv.litho(e,'globeIV',x,y,1541,KOBE,-17+17*a,.88)
    for j in (-1,1):
        jx=x+j*(709+263*(1.-u))
        e.im('etching',jx,485+246*j,512,col=VELLUM,rot=-37+92*(j+1)+6*a,contrast=1.54)
        iv.litho(e,'rays',jx,469-j*93,396,ACID,12*j+35*a,.54)
    # An engraved silver iris under the seal. Top and bottom contact sheets
    # complete their travel a few frames after the new lettering.
    d=single(t,(1119,711),(1127,513),(1136,362),(1148,315),(1175,303))
    e.disk(x,y,d*2.21,KOBE)
    iv.litho(e,'fibres',x,y,2.129*d,VELLUM,13*a)
    iv.litho(e,'escapement',x,y,2.84*d,GOLD,-24*a)
    iv.litho(e,'bulge',x,y,1530,VELLUM,-4.+3.7*u,.83,h=704)
    e.raise_depth()
    floret(e,t,x,y,d*.934,24.-19*a,-19+21*a,37*a,.78+.24*u,g=ACID)
    e.raise_depth()
    ringtype(e,x,y,1.42*d,62+6*a,turn=-13,roll=59*a,phase=3.,fore=SOOT,back=ACID,
             width=.56,nr=3.,speed=-.12*a,holes=21,wire=True)
    # The mail flies into the final mark rather than being faded out.
    hx,hy=pos(t);hw=single(t,(1114,437),(1121,358),(1135,147),(1146,119),(1174,103))
    paper.swift(e,t,hx-13,hy-21,hw,-12,11-7*u,2,('160925',VELLUM,RUBY,GOLD),beat=.71)
    ax=960+settle(t,1137,1066,22,17,.244,.569)
    ay=518+settle(t,1139,-307,20,18,.248,.53,'critical')
    edgeword(e,'cab/logo',ax,ay,1178,409,ACID,SOOT,-5,12)
    fy=settle(t,1141,-262,21,17,.273,.39,'critical')
    e.box(956,890+fy,1159,131,VOID)
    e.im('song',955,883+fy,1081,104,VELLUM)
    iv.litho(e,'artist4',962,995+fy,197,GOLD)
    top=82+settle(t,1137,138,15,16,.264,.44)
    e.im('jTitle',960,top,379,73,VELLUM)
    for sg in (-1,1):
        e.path(960+sg*224,top,960+sg*622,top,1.54,VELLUM)
        sparkle(e,960+sg*307,top,33,GOLD,24)
        iv.litho(e,'measureIV',960+sg*642,988+fy,556,ACID,180 if sg<0 else 0)
        iv.group(e,t,3 if sg>0 else 0,960+sg*837,506,93,181,VELLUM,VOID,3,1.71,0.,1132+sg*1.36)
    e.box(202,117,201,101,VOID,rot=-8)
    e.im('post',202,117,192,col=ACID,rot=-8)
    e.im('cab/folio',1706,148,297,44,VELLUM)
    ink(e,.19,.037,.022,.021,(x,y))
DRAW=dict(split=split,flight=flight,shards=shards,home=home,launch=launch,
          speck=speck,beyond=beyond,returning=returning,starpost=starpost)
