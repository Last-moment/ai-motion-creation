"""The opening slit and twelve imprints. Atmosphere and light."""
from tide7 import el,pin,azimuth
from enamel7 import jewel,die,crown,relic
from dispatch6 import *
from optical import *
import celestials,dispatch
def slit(e,t):
    k=e.f
    x=single(k,(-8,-428),(-1,54),(3,416),(9,592),(15,622),(18,755),(22,1240),(27,1297))
    y=single(k,(-3,692),(7,631),(15,602),(25,518))
    x,y=express.run(0,e.f,x,y)
    w=single(k,(-4,1),(0,129),(3,989),(9,1228),(14,1555),(19,1711),(26,2001))
    h=single(k,(-5,1),(2,17),(8,138),(13,178),(17,301),(20,504),(27,841))
    cx=604+w*.136
    e.flood(SOOT)
    import layers
    layers.bed(e,0,t)
    d0=431+1.41*h
    e.disk(x,y,d0,KOBE,h=d0*.47,stroke=1.47,rot=-12)
    if rail.DETAIL:
        el(e,'sky_air',x,y,d0*.889,KOBE,r=14+1.3*k,alpha=.771)
        chart(e,t,0,x,y,d0*1.38,'2b966d',ACID,-12,.718)
        e.im(None,x,y,w+48,h+69,KOBE,kind=3,stroke=1.5)
        cap(e,0,x+91,y+d0*.397,511,VELLUM,r=-7)
    e.cut(cx,y,w,h)
    e.box(cx,y,w,h,KOBE)
    e.im('eye',x+35,y+36,1863,1014,SOOT,VELLUM,contrast=1.49)
    e.cut(cx+w*.366,y,.297*w,h)
    e.im('cirrus',x+684,y+18,2167,col=KOBE,hi=ACID,contrast=1.32)
    e.uncut()
    e.box(cx,y-h/2-4,w,1.43,VELLUM)
    e.box(cx,y+h/2+4,w,1.43,VELLUM)
    from motion5 import aperture
    d=aperture(e.f)
    turn=max(0.,(d-234.)/574.)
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
            import registration2
            if registration2.DETAIL:
                import vignettes2
                vignettes2.small(e,0,j,(20,1,0)[j],u,y+h*.5+51,48,SOOT,ACID,'4fe8b8')
            else:pr(e,'etch'+str(j),u,y+h*.5+51,43,ACID)
    gate=single(k,(-5,137),(6,44),(13,16),(17,0),(21,-104),(28,-507))
    px=cx-w*.5
    top=min(y-h*.5-88,y-d*.53-34)
    if STRONG:ct(e,'logo',px+120,top,232,VELLUM)
    if rail.DETAIL:
        el(e,'credits',px+121,top-70,183,'4fe8b8',34)
        thread(e,px+243,y-h*.5-67,px+391,y-h*.5-67,VELLUM,1.46,8)
        e.disk(x,y,1.24*d,ACID,stroke=1.83,h=.83*d,rot=-14)
        el(e,'mwm',1426,891-.269*gate,647,VELLUM,54,-6)
        azimuth(e,t,10,1521,957-.156*gate,-6,1.11,'4fe8b8',ACID,1.5)
        runner(e,t,12,182,203,1203,203,KOBE,ACID,.93)
        spark(e,181,204,51,ACID)
    ink(e,.387,.052,.026,.021,(x,y))
    e.pins[0]=(x,y)
    import layers
    layers.face(e,0,t,x,y)
def telescope(e,t):
    import reink
    light=reink.side(e,e.f>=32.5)
    sheet,p,g,lim=(VELLUM,SOOT,KOBE,'007160') if light else (SOOT,VELLUM,ACID,'64ffbe')
    u=single(t,(8,-640),(18,-332),(22,-65),(28,-10),(33,29),(39,125),(47,908))
    z=single(e.f,(13,712),(20,110),(27,22),(36,-29),(42,-214),(52,-906))
    x=992+.39*z;y=527+.076*u
    x,y=express.run(22,e.f,x,y)
    e.flood(sheet)
    import layers
    layers.bed(e,22,t)
    w=single(e.f,(13,564),(22,1181),(29,1598),(35,1671),(43,2288),(52,2910))
    h=single(e.f,(13,249),(21,533),(27,673),(37,721),(42,1139),(50,1675))
    e.box(962,537,w+25,h+29,KOBE)
    e.cut(962,537,w,h)
    e.im('eye',x-4,y+4,2171+453*express.K,1291+97*express.K,SOOT,VELLUM,contrast=1.23,dots=3.96,amt=.56)
    e.box(305+.18*z,529,144,914,KOBE,alpha=.764)
    e.box(1627+.33*z,531,89,923,ACID,alpha=.61)
    e.uncut()
    e.rect(962,537,w+56,h+58,p,stroke=1.86)
    chart(e,t,5,x,y,1314,p,g,0,.55)
    e.disk(x,y,804,SOOT)
    e.cut(x,y,786,kind=2)
    e.im('cirrus',x-241+.162*u,y,1894,col=KOBE,hi='9cddd1',contrast=1.6)
    e.uncut()
    pr(e,'bulge',x,y,914,g,r=42-.52*t,alpha=.818)
    e.disk(x,y,514,SOOT,alpha=.69)
    vignette(e,0,x,y,762,VELLUM,r=-17+.584*t+.091*u,contrast=1.83)
    signal(e,t,x,y,326,VELLUM,ACID)
    e.disk(x,y,815,p,stroke=1.46)
    e.disk(x,y,781,ACID,stroke=3.2)
    e.disk(x,y,1483,ACID,h=559,stroke=3.2,rot=-12.7)
    e.disk(x,y,1508,KOBE,h=564,stroke=3.2,rot=-12.7)
    e.disk(x,y,259,SOOT)
    spark(e,x,y,151,ACID,SOOT,r=-8+t*.23)
    arc=single(e.f,(17,197),(22,165),(28,107),(34,79),(39,61),(46,-72))
    j=radians(-12.7);i=radians(arc)
    u1=x+742*cos(i)*cos(j)-280*sin(i)*sin(j);v1=y+742*cos(i)*sin(j)+280*sin(i)*cos(j)
    e.disk(u1,v1,71,SOOT)
    jewel(e,t,u1,v1,59,1.34+arc*.011)
    from score import carry as tangent7
    throw=tangent7(e.f,((34,0.,0.),(37,13.,11.),(39,73.,52.),(41,299.,185.),(43,748.,232.),(47,1400.,93.)))
    if rail.DETAIL:
        crown(e,t,x,y,458,g,lim,53-t*.54,12)
        folio(e,t,326,94,260,1,24,p,sheet,lim,0,4)
        for k in range(2):
            b=510.-throw*(1. if k==0 else .62)
            e.box(306+k*1377,b,89,431,SOOT)
            el(e,'credits',306+k*1377,b,211,ACID,54,90) if k==0 else txt(e,'atmos',1683,b,389,ACID,38,r=90,minor=True)
    # Three measures follow their own clock on the same left margin.
    z1=settle(t,26,1471,23,16.2,.29,.31)
    z2=settle(t-2.28*rail.TRAIL,26,920,21,16,.29,.34)
    z3=settle(t-3.65*rail.TRAIL,26,1241,19,18,.259,.41)
    dx=u*.16
    with mount(e,Link(348+dx-.38*throw,837+.39*throw,0,.68)):
        e.box(-19,64,666,322,sheet)
        txt(e,'exit',-149+.48*z1,-20,266,g,111)
        txt(e,'earth',127+.48*z2,15,205,p,21)
        txt(e,'atm',1+.33*z3,112,505,p,83)
        e.box(3,218,609,2.98,g)
    if rail.DETAIL:el(e,'engraved',1511,105,467,p,18)
    runner(e,t,29,608,967,1246,967,p,KOBE)
    cap(e,0,1534,965,547,p)
    ink(e,.26,.043,.021,.034,(x,y))
    e.pins[22]=(x,y)
    import layers
    layers.face(e,22,t,x,y)
def red(e,t):
    # A greatly enlarged fold in the paper reveals a second negative.
    import arc7
    u,v=arc7.underlay(e.f)
    x=1060+u*.56;y=476+.12*v
    x,y=express.run(43,e.f,x,y)
    e.flood('ffdf78')
    import layers
    layers.bed(e,43,t)
    e.box(1057+.52*u,779,2893,857,KOBE,rot=-37)
    e.box(x-173,y,847,2360,SOOT,rot=37)
    e.cut(x-173,y,838,2347,rot=37)
    e.im('eye',966+.32*u,522+.24*v,2710,1637,SOOT,VELLUM,contrast=1.45)
    e.im('sines',1163+.174*u,514+.156*v,1983,1028,KOBE,rot=15)
    e.uncut()
    e.box(x+493,y,29,2412,VELLUM,rot=37)
    e.mask('swiftpaper',x,y,1836,1224,rot=-18)
    e.box(x,y,2541,1875,KOBE)
    e.im('cirrus',x+.21*u,y+.31*v,2332,col=SOOT,hi=ACID,contrast=1.53,dots=5.,amt=.62)
    e.unmask()
    e.im('swift',x,y,1836,1224,SOOT,rot=-18,alpha=.953)
    thread(e,573+.27*u,1137,1223+.27*u,-227,ACID,6)
    el(e,'staves',x,y+43,2412,VELLUM,263,-37)
    e.box(944+u*.26,523+.11*v,2844,36,SOOT,rot=-37)
    pr(e,'keystrip',972+.2*u,505,2429,ACID,24,r=-37)
    e.raise_depth()
    ph=times(t,38,68,6,5,.96)
    qx,qy=arc7.quill(e.f)
    e.extra7={'quill':(qx,qy)}
    paper.swift(e,t,qx,qy,531,4-32*ph,56-46*ph,24-57*ph,INKSET,beat=.823)
    runner(e,t,51,191,923,1708,102,ACID,VELLUM)
    column(e,0,147,187,48,SOOT,243)
    vacancy(e,t,0,1739,905,149,0,SOOT,VELLUM,ACID,.063*u)
    ink(e,.36,.077,.017,.054)
    e.pins[43]=(x,y)
    import layers
    layers.face(e,43,t,x,y)
def palm(e,t):
    k=e.f;dx,dy=travel(t,'wing',74,.21,1.4)
    xx,yy=travel(t,'wing',76,.7,3.7)
    aa,ab=ac.arm(k)
    px=654+.186*dx+aa;py=702+.076*yy+ab
    # The wrist withdraws with a delay as the bird rolls over the thumb.
    strip=express.tide((k-74.)/25.,'thrust')-express.tide(.16,'thrust')
    pull=express.tide((k-72.)/24.,'lift')-express.tide(.25,'lift')
    px-=express.K*(161.*strip+88.*pull);py+=express.K*125.*pull
    x,y,s,r,b,yaw=ac.flight(k)
    if not ac.ACT:x,y,s,r,b,yaw=948,519,298,-16,8,10
    e.flood(VELLUM)
    import layers
    layers.bed(e,63,t)
    import pane12,easel
    pane=pane12.pane(k)
    l,top,rim,base=pane['frame'];sx=(l+rim)*.5;v=(top+base)*.5
    w=rim-l;h=base-top
    mix=pane['blend']
    e.box(sx,v,w,h,KOBE)
    e.cut(sx,v+1.5,w-15,h-17)
    e.im('cirrus',*pane['cloud'],2581,col=KOBE,hi=easel.mix('97eac0',VELLUM,mix),contrast=1.52-.04*mix)
    chart(e,t,0,*pane['map'],1669,VELLUM,ACID,0,.841)
    e.uncut()
    # The slow orbit extends across both paper stocks.
    cradle,cy=pane['orbit']
    e.disk(cradle,cy,1376,SOOT,h=476,stroke=1.69,rot=-26)
    e.disk(cradle,cy,1384,KOBE,h=484,stroke=1.1,rot=-26)
    runner(e,t,79,249,877,1751,117,SOOT,'ffc711',2.77)
    tree(e,t,405,196,407,ACID,VELLUM)
    column(e,0,*pane['label'],46,SOOT,366)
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
    # A second thin cut of sky goes right through the fingertips. The plane
    # of the crossing bird is held between its shadow and the survey mark.
    e.disk(x,y,148,KOBE,h=99,stroke=1.71,rot=-19)
    with mount(e,Link(1534,811-.51*ax,0,1)):
        if rail.DETAIL:
            el(e,'sky_air',-107,-77,417,KOBE,r=-21+.21*k,alpha=.626)
            e.disk(-107,-77,176,VELLUM)
            dial(e,-107,-77,203,KOBE,1.21*k)
            e.im('swift',-107,-77,114,col=SOOT,rot=-18)
            e.path(-554,-142,279,-142,1.82,SOOT)
            e.path(-109,-293,-109,154,1.7,KOBE)
            thread(e,77,-261,77,-154,KOBE,1.72,12)
            folio(e,t,167,160,205,0,68,SOOT,VELLUM,'ffbb39',white=1)
            pr(e,'artist2',-169,154,232,SOOT,28)
        txt(e,'crossing',148,-65,248,SOOT,77)
        e.box(0,34,572,2.1,SOOT)
        txt(e,'ground',0,66,548,SOOT,16,minor=True)
    ink(e,.218,.036,.019,.011,(x,y))
    e.pins[63]=(x,y)
    import layers
    layers.face(e,63,t,x,y)
DRAW={'dawn':slit,'bell':telescope,'red':red,'palm':palm}
def departure(e,t):
    import wind11
    view=wind11.sky(e.f)
    e.sky11=view
    d,h=travel(t,'air',109,.93)
    x=1003-.144*d;y=536-.457*h
    advance=single(e.f,(86,-874),(97,-321),(108,0),(113,94),(120,346),(128,942),(139,1964))
    e.flood(KOBE)
    import layers
    with mount(e,Link((view['chart'][0]-1417)*.35,(view['chart'][1]-540)*.42,0,1)):
        layers.bed(e,97,t)
    e.cut(view['fringe'][0]-483.,537,966,1201)
    e.im('cirrus',*view['cloud'],2581,col=KOBE,hi=VELLUM,contrast=1.48)
    e.uncut()
    # The reticle and the cloud are sampled on different parts of the same move.
    chart(e,t,1,*view['chart'],1374,VELLUM,SOOT,0,.57)
    moon,alt=view['ring']
    e.disk(moon,alt,1147,ACID)
    e.cut(moon,alt,1056,kind=2)
    import easel
    from score import carry
    # The iris print trails the heavy outer rim.
    plume=carry(e.f,((91,0.,0.),(97,.71,.072),(100,.84,0.),(104,.38,-.144),(110,0.,0.)))
    back=easel.mix(SOOT,'397478',plume)
    e.im('eye',*view['eyeprint'],2331,1461,back,VELLUM,contrast=1.28,dots=5.1,amt=.71)
    e.uncut()
    e.disk(moon,alt,1025,KOBE,h=342,rot=-19,stroke=2.17)
    e.disk(moon,alt,1213,SOOT,stroke=2.31)
    e.disk(moon,alt,1291,VELLUM,stroke=1.53)
    # A rectangular cut in the wing exposes its negative ahead of the bird.
    e.cut(moon,alt+243,1417,163,rot=-21)
    e.im('swiftpaper',moon+85,alt+95,1756,1167,KOBE,rot=-27)
    e.im('courier',moon+85,alt+95,1756,1167,VELLUM,rot=-27)
    e.uncut()
    e.box(moon-311,alt+86,32,1172,SOOT)
    with mount(e,Link(moon-264,alt+115,90,1)):
        txt(e,'glide',0,0,678,SOOT,42,minor=True)
        azimuth(e,t,108,81,-54,0,1.24,SOOT,VELLUM,1.8)
    if rail.DETAIL:
        el(e,'staves',*view['staff'],2492,VELLUM,176,-29,alpha=.71)
        cross(e,236+.28*(view['fringe'][0]-800),239,37,SOOT,1.7)
        pin(e,1712+.319*(view['chart'][0]-1404),193+.319*(view['chart'][1]-541),VELLUM,ACID)
    import swift5
    u=x+advance*.59
    u,y=express.run(97,e.f,u,y)
    swift5.draw(e,u,y,e.f,SOOT,VELLUM,KOBE)
    runner(e,t,103,73,1025,1741,74,VELLUM,KOBE)
    with mount(e,Link(1544+.087*d,902,0,1)):
        mill(e,t,0,0,0,562,SOOT,VELLUM,110)
        folio(e,t,187,83,197,0,108,SOOT,VELLUM,ACID,n=3)
    spark(e,*swift5.course(u,y,e.f),41+fall(t,115,123,2.21)*44,ACID,SOOT)
    ink(e,.41,.037,.021,.074,(u,y))
    e.pins[97]=(u,y)
    import layers
    layers.face(e,97,t,u,y)
def air(e,t):
    x=945+single(t+.54*express.K*(e.f-t),(118,-1535),(128,-533),(133,-175),(142,-21),(146,57),(155,875),(165,2193))
    y=519-(x-927)*.246
    x,y=express.run(128,e.f,x,y)
    e.flood(VELLUM)
    import layers
    layers.bed(e,128,t)
    dx,dy=travel(t,'air',134,.113,3.95)
    # Do not attach the world to the bird. Two thin wires create height.
    if express.passage.DESIGN:
        import margins3
        margins3.longitude(e,t,x,y,dx)
    else:
        a=380+dx*.114+express.K*158*(express.tide((e.f-129.)/23.,'skate')-.47)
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
        # A very small celestial chart is suspended from just one point.
        if rail.DETAIL:
            el(e,'sky_air',x,y,308,KOBE,r=18+1.12*t,alpha=.75)
            e.disk(x,y,363,SOOT,h=117,stroke=1.71,rot=-14)
            e.disk(x,y,113,VELLUM)
            azimuth(e,t,137,1237,597,0,.637,SOOT,KOBE,2.35)
            el(e,'lumen',1278,661,264,KOBE,13)
            pin(e,x-83,y-54,SOOT,KOBE,.49)
        e.disk(x,y,103,KOBE,stroke=1.48)
        paper.swift(e,t,x,y,67,-16,37,8,INKSET)
        cross(e,x+44,y-24,12,SOOT,1.47)
    ink(e,.11,.021,.017,.014)
    e.pins[128]=(x,y)
    import layers
    layers.face(e,128,t,x,y)
def tip(e,t):
    x,y=travel(t,'beam',157,.48,1.5)
    a=1130+x;b=491+.61*y
    a,b=express.run(153,e.f,a,b)
    w=4423
    e.flood(ACID)
    import layers
    import arc7
    x0,y0=arc7.xy(arc7.NEAR,e.f-1.22)
    with mount(e,Link(.205*(x0-1092.),.174*(y0-399.),0.,1.)):
        layers.bed(e,153,t)
    z,turn=arc7.nearplane(e.f)
    e.extra7={'bill_estimate':Link(a,b,turn,z).at(368.,-80.)}
    # Edge of the next page appears as the beak's horizon.
    e.box(1770+.23*(x0-1092.),540,617,1611,'fff3c6')
    with mount(e,Link(a,b,turn,z)):
        e.im('courier',-.352*w,.28*w*2/3,w,w*2/3,SOOT,src=4,contrast=1.34)
    thread(e,66,b,1910,b,SOOT,1.97)
    e.disk(a,b,513,SOOT,stroke=1.5)
    e.disk(a,b,476,SOOT,stroke=1.2)
    dial(e,a,b,602*z,KOBE,61+t*.419+2.73*turn)
    if express.passage.DESIGN:txt(e,'star',1667+.07*x,158-.032*y,244,SOOT,74)
    else:txt(e,'star',1623+.16*x,248-.095*y,282,SOOT,88)
    if rail.DETAIL:
        el(e,'staves',a+635,b,1733,KOBE,234,-12,alpha=.785)
        el(e,'sky_light',a,b,813,KOBE,r=-2.17*t,alpha=.623)
        azimuth(e,t,159,1637,b+137,0,.868,SOOT,KOBE,1.48)
        pr(e,'punches',1648,b+211,325,KOBE,32)
    if express.passage.DESIGN:
        import margins3
        margins3.beak(e,t,a,b)
    else:
        folio(e,t,1667+.14*x,403,214,1,156,SOOT,VELLUM,ACID,0,4)
    runner(e,t,158,a,b,1371,212,KOBE,SOOT)
    # Lens flame ignites the next cold stock.
    u=wind(t,157,171,3.36)
    e.box(a,b,2542,1.2+11*u,KOBE,rot=-12)
    opacity=1.
    if express.passage.JOIN:
        from margins3 import lift
        opacity=1.-lift((e.f-166.7)/1.17)
    sparkle(e,a,b,88+u*3150,VELLUM,131+u*4371,-12,alpha=opacity)
    sparkle(e,a,b,43+u*2274,KOBE,81+u*2634,-12,alpha=opacity)
    ink(e,.36,.071,.021,.091,(a,b))
    e.pins[153]=(a,b)
    import layers
    layers.face(e,153,t,a,b)
def lamp(e,t):
    dx,dy=travel(t,'beam',178,.59,2.05)
    ab,yt=ac.shutter(e.f);k=e.f
    x=1032+.271*dx+.58*ab*ac.ACT;y=577+.21*dy+yt*.35*ac.ACT
    x,y=express.run(168,e.f,x,y)
    e.flood(KOBE)
    import layers
    layers.bed(e,168,t)
    # Filament to optical aperture. The colour extends into the blueprint.
    e.box(823,532,879,1640,'060e1e',rot=12)
    e.cut(823,532,866,1634,rot=12)
    e.im('cirrus',929+.46*dx,559+.29*dy,2059,col='060420',hi=KOBE,contrast=1.42)
    chart(e,t,0,923,529,2011,ACID,VELLUM,0,.634)
    e.uncut()
    u=times(t,158,198,1.73,7.12,.88)
    if rail.DETAIL:
        el(e,'staves',1022+.63*dx,438+.13*dy,2301,ACID,566,12,alpha=.863)
        if express.passage.JOIN:
            import margins3
            release=margins3.rise((e.f-168.1)/5.98)
            if release>.001:
                with mount(e,Link(213.-321*(1.-release),384,0,1.)):
                    e.box(0,0,249,593,VELLUM)
                    e.cut(0,0,238,577)
                    vignette(e,1,63-.11*dx,57,797,SOOT,r=14,contrast=1.67)
                    e.uncut()
                    e.cut(0,132,252,87);e.invert();e.box(0,132,261,111,'fff');e.reset()
                    pr(e,'foot3',-9,333,225,VELLUM,33)
        else:
            e.box(213,384,249,593,VELLUM)
            e.cut(213,384,238,577)
            vignette(e,1,276-.11*dx,441,797,SOOT,r=14,contrast=1.67)
            e.uncut()
            e.cut(213,516,252,87);e.invert();e.box(213,516,261,111,'fff');e.reset()
            pr(e,'foot3',204,717,225,VELLUM,33)
        azimuth(e,t,177,333,815,0,1.06,VELLUM,ACID)
        e.box(388,476,1.79,862,ACID)
        runner(e,t,173,192,519,766,519,ACID,VELLUM,.72)
        pin(e,1732,534,ACID,VELLUM)
        if not express.passage.DESIGN:
            folio(e,t,1519,192,278,1,172,SOOT,VELLUM,ACID)
    txt(e,'bulb',258+settle(t,173,917,17,17,.265,.37),932,110,VELLUM,117)
    txt(e,'lampline',529,933,373,ACID,34,minor=True)
    x0=express.passage.lamp(e.f,settle(t,172,-594,14,14,.27,.44))
    vignette(e,1,x+x0,y,998,VELLUM,r=-33+14*u,contrast=1.56)
    thread(e,x+x0,y-545,x+x0,y+470,ACID,1.21)
    tree(e,t,1688,760,358,VELLUM,ACID,.84)
    e.raise_depth()
    s=ac.mix(78+239*fall(t,166,177,2.4)+844*wind(t,182,197,3.42),
        43+280*fall(k,163,177,2.13)+914*wind(k,178,195,3.34))
    import r4move
    xx,yy,s=r4move.iris(e.f,x+x0+64,y-94,s)
    x=xx-64-x0;y=yy+94
    floret(e,t,x+64+x0,y-94,s,4+19*u,37-64*u,15+91*u,.32+1.13*u,hi='f6ffff')
    e.raise_depth()
    if express.passage.DESIGN:
        if rail.DETAIL:
            import margins3
            margins3.bulb(e,t,x+x0+64,y-94,s)
    else:
        if rail.DETAIL:el(e,'lumen',1529,929,392,VELLUM,24)
    column(e,1,1768,262,64,VELLUM,386)
    ink(e,.27,.069,.016,.078,(x,y))
    e.pins[168]=(x+x0+64,y-94)
    import layers
    layers.face(e,168,t,x+x0+64,y-94)
def light(e,t):
    import reink
    k=e.f;lit=reink.side(e,k>=206.5)
    page,bg,p,c=(VELLUM,KOBE,SOOT,ACID) if lit else (SOOT,ACID,VELLUM,KOBE)
    u=times(t,185,225,5.4,5.6,.946)
    d=far(t,'bloom',206,.8,2.1)
    af,bf=ac.shutter(k);x=1217+.122*d+af*.682*ac.ACT;y=517-.03*d+bf*.59*ac.ACT
    e.flood(page)
    import layers
    layers.bed(e,193,t)
    x-=401
    x,y=express.run(193,e.f,x,y)
    import r4move
    xx,yy,iris_span=r4move.iris(e.f,x+196,y-24,423+65*u)
    x=xx-196;y=yy+24
    # A flower splits a paper engraving into two differently exposed halves.
    e.box(x-488,y,713,1712,bg,rot=-20)
    e.cut(x-490,y,696,1712,rot=-20)
    vignette(e,1,x-614,y,1331,SOOT,r=21,contrast=1.4,dots=5.2,amt=.58)
    el(e,'staves',x-611,y,1317,page,383,27)
    e.uncut()
    e.box(x+427,y,1051,1977,bg,rot=17)
    e.cut(x+424,y,1013,1975,rot=17)
    e.im('iris',x+194,y+54,1418,1320,SOOT,'a2e3ff',rot=-8,contrast=1.46,dots=4.71,amt=.6)
    e.uncut()
    layers.spectrum(e,x,y)
    chart(e,t,6,x+204,y+26,1132,p,bg,0,.244 if express.passage.DESIGN else .55)
    e.raise_depth()
    floret(e,t,x+196,y-24,iris_span,12+28*u,49-94*u,-34+102*u,1.09,g=c,hi='faffff',base=p)
    e.raise_depth()
    ao,bo=ac.lighting(k,u)
    a=ac.mix(settle(t,199,1534,21,14,.28,.4),ao)
    b=ac.mix(settle(t,201,-1432,16,15,.26,.22),bo)
    xx=357+a
    if rail.DETAIL:
        e.disk(x+196,y-24,1111,p,h=578,stroke=2.18,rot=15)
        e.disk(x+196,y-24,1142,p,h=614,stroke=1.67,rot=15)
        e.im('guilloche',x+196,y-24,954,col=p,rot=-18+33*u,alpha=.169 if express.passage.DESIGN else .439)
        if express.passage.DESIGN:
            # One narrow slice in place of a second full specimen.
            cx=1739+.097*b
            e.box(cx,270,113,361,page)
            e.cut(cx,270,96,347)
            e.im('iris',cx+92,277,492,527,SOOT,bg,rot=-25+41*u,contrast=1.17)
            e.uncut()
            pr(e,'etch4',cx,493,48,p,r=-4)
            e.path(cx-78,96,cx-78,436,2.21,p,alpha=.706)
        else:
            for i in range(3):
                cx=1555+i*91+.19*b
                e.box(cx,266,92,364,page)
                e.cut(cx,266,77,342)
                e.im('iris',cx+118-96*i,277,492,527,SOOT,bg,rot=-25+41*u,contrast=1.43)
                e.uncut()
                pr(e,'etch'+str(3+i),cx,495,61,p,r=-4)
    # Lettering courses along the shade of the bulb. The filament pierces it.
    with mount(e,Link(xx,651,-17,1)):
        e.disk(0,-7,613,'071943',h=194,stroke=2.3)
        e.im(None,-7,0,687,242,'071943',kind=3)
        e.im(None,0,-4,611,201,ACID,kind=3,stroke=1.67)
        txt(e,'light',-56,-16,245,VELLUM,93)
        txt(e,'it',109,-22,42,VELLUM,42)
        txt(e,'up',124,22,117,ACID,59)
        pin(e,176,33,VELLUM,ACID,.66)
        runner(e,t,202,-351,0,-167,0,p,bg,1.8,.79)
        thread(e,277,0,765,0,ACID,2.32)
        spark(e,298,0,32,ACID)
    signal(e,t,xx-143,229,66,ACID if lit else VELLUM,page)
    e.box(331,83,546,91,SOOT,alpha=.91)
    el(e,'engraved',331,74,476,VELLUM,19)
    azimuth(e,t,207,339,101,0,1.031,ACID,VELLUM,2.51)
    folio(e,t,1598+.068*d,950,420,1,199,SOOT,VELLUM,ACID,0,5)
    txt(e,'lux',343,997,518,VELLUM,17,minor=True)
    ray=ac.strip(k)
    if ac.ACT and 188<k<228:
        spark(e,ray,630-.32*(ray-799),49,ACID,p)
    ink(e,.285,.073,.022,.042,(x+91,y))
    e.pins[193]=(x+196,y-24)
    import layers
    layers.face(e,193,t,x+196,y-24)

def passlight(e,t):
    dx,dy=travel(t,'news',230,.54,2.1)
    u=times(t,216,246,5.7,6.,1.37)
    x=628+dx*.272;y=583+dy*.42
    x,y=express.run(221,e.f,x,y)
    e.flood(SOOT)
    import layers
    layers.bed(e,221,t)
    e.box(1551+dx*.72,527,648,798,ACID)
    e.cut(1551+dx*.72,527,642,791)
    e.im('iris',1394+.44*dx,529+dy*.12,1177,1111,SOOT,ACID,contrast=1.74,dots=4.2,amt=.61)
    e.uncut()
    pr(e,'etch4',143,116+.049*dy,86,VELLUM,r=101*u)
    import registration2
    if registration2.DETAIL and rail.DETAIL:
        import vignettes2
        vignettes2.index(e,221,361,117+.049*dy,302,68,VELLUM,ACID)
    else:el(e,'watersteps',361,117+.049*dy,302,ACID,68)
    if rail.DETAIL:
        e.box(328,186,497,2.3,ACID)
        el(e,'engraved',316,214,466,VELLUM,18)
        el(e,'sky_light',x+268,y-128,776,ACID,r=17+61*u,alpha=.893)
        thread(e,x+268,y-128,x+448,y+334,ACID,1.79,18)
        azimuth(e,t,224,1038,893,-14,1.36,VELLUM,KOBE,2.75)
    chart(e,t,4,613,409,803,VELLUM,ACID,0,.65)
    e.im('hand',x-22,y+234,1893,1262,VELLUM,rot=7,contrast=1.58)
    silverlines(e,t,x+277,y-97,646,-14,24+181*u,-1,'vii/edge',ACID,SOOT,.68)
    spark(e,x+267,y-135,123+72*u,VELLUM,KOBE)
    if express.passage.JOIN:
        import continuity3
        continuity3.register(e,e.f,x,y)
    e.raise_depth()
    silverlines(e,t,x+277,y-97,646,-14,24+181*u,1,'vii/edge',ACID,SOOT,.61)
    runner(e,t,230,x+267,y-135,1680,390,ACID,VELLUM,1.63)
    folio(e,t,1722,956,288,1,227,VELLUM,SOOT,KOBE,0,4)
    cap(e,1,967,1015,1110,VELLUM)
    ink(e,.42,.083,.018,.072,(x+277,y-97))
    e.pins[221]=(x,y)
    import layers
    layers.face(e,221,t,x,y)
DRAW.update(departure=departure,air=air,spark=tip,lamps=lamp,blaze=light,match=passlight)

import express
