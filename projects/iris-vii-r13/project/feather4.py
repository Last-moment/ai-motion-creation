"""Fold, letter and flytrap. f is continuous film time before the head trim.
Locations and one-exposure differences use 1920 x 1080 design pixels, before
the parent camera. t remains the jacket's clock only for the printed detail.
"""
from math import exp, expm1, log1p


def _in(s, tau):
    """Residual distance. Straight continuation before the matte opens."""
    return exp(-s/tau) if s >= 0. else 1.-s/tau


def _out(s, tau):
    """Sustained velocity after departure, also for the overlapping shutter."""
    return exp(s/tau) if s <= 0. else 1.+s/tau


def _run(s, tau):
    """Integral of a rising velocity approaching one pixel per frame."""
    return max(s, 0.) + tau*log1p(exp(-abs(s)/tau))


def _sweep(s, tau, coast, step, pull, end, tail):
    # Calibrate the first finite difference, not a tangent at the cut.
    initial=exp(-end/tail)
    d=(step-coast-pull*initial*expm1(1./tail)) / -expm1(-1./tau)
    if s<0.:
        return s*(coast+d/tau+pull*initial/tail)
    return coast*s+d*(1.-_in(s,tau))+pull*(_out(s-end,tail)-initial)


import wind11
def ice_xy(f):return wind11.xy(wind11.ICE,f)
def crystal_xy(f):return wind11.xy(wind11.CRYSTAL,f)
def snow_xy(f):return wind11.snow(f,_old_snow_xy)
def _old_ice_xy(f):
    s=f-443.
    return (1041.+_sweep(s,2.37,1.10,71.,142.,21.,3.32),
            1231.-_sweep(s,2.44,2.05,187.,814.,21.,2.79))


def _old_crystal_xy(f):
    # The lifted seal under the left snowflake outlives the primary plate.
    s=f-443.
    return (488.+_sweep(s,3.4,2.2,31.,108.,22.8,3.22),
            755.-_sweep(s,3.2,1.8,122.,711.,22.8,2.85))


def _old_snow_xy(f):
    s=f-460.
    lift=_run(f-491.9,1.89)
    return (741.+3.1*(f-474.)-837.*_in(s,5.68)+91.*lift,
            621.-1.63*(f-474.)+385.*_in(s,5.33)-34.*lift)


def feeding_xy(f):
    s=f-643.
    return (175.+_sweep(s,3.8,6.,160.,690.,25.,3.1),
            802.-_sweep(s,3.25,2.8,83.,269.,25.,3.7))


def hand_xy(f):
    s=f-643.
    return (742.+_sweep(s,3.92,7.,94.,747.,25.48,3.16),
            809.-_sweep(s,4.08,2.5,48.,185.,25.88,3.2))


def throat_xy(f):
    # Leave the previous exposure's lens on its old path. The new stain
    # follows the plant by 0.65 frame, not by a constant screen distance.
    if f<642.5:
        from passage import throat
        return throat(f)
    x,y=feeding_xy(f-.65)
    return .84*x+114.,.87*y+40.


def _bite(f):
    s=f-643.
    return .022+.38*(1.-_in(s,4.5))+.007*s+.19*_out(s-25.,3.6)


def _letter(f):
    v=_in(f-463.45,3.07)
    return 1531.-244.*v,863.+207.*v


def _drop(f,j):
    # The rightmost lead enters first. Every later tag stays on its own
    # side of its neighbour. The plumb bob trails the tag by 0.91 frames.
    return 133.+72.*j-187.*_in(f-465.25+1.27*j,2.52)


def _wing(f):
    size=1118.+3.12*(f-474.)-515.*_in(f-460.,7.9)+27.2*_run(f-491.,2.42)
    gather=max(0.,1.-_in(f-457.72,5.4))
    shed=min(1.,max(0.,(f-490.)/18.))
    return size,gather,shed


def _seal(f):
    # Address and jaw share this origin. They never slip relative to one another.
    s=f-643.
    return (1461.-174.*_in(s,3.37)+1.22*s+69.*_out(s-26.,4.17),
            896.+91.*_in(s,3.)-.72*s-21.*_out(s-26.,3.88))


def _chase_xy(n,f):
    if n==443:
        return 376.-93.*_in(f-443.,3.38)+32.*_out(f-466.,3.), 322.+198.*_in(f-443.,3.5)-200.*_out(f-466.,3.52)
    if n==464:
        return 521.-328.*_in(f-460.,2.77)+61.*_run(f-497.,1.81)/6., 508.+142.*_in(f-460.,3.14)-3.94*_run(f-497.,1.81)
    x,y=_seal(f)
    return x,y-181.


def _chase(e,n,x,y):
    """Keep the VII tooling, but give the die and the pinline separate drifts."""
    import layers as l
    if not l.DRESS*l.rail.DETAIL:
        return
    from math import atan2,degrees,hypot
    e.reset()
    B,P,C,H,I,_=l.inks(n)
    f=e.f
    X,Y=_chase_xy(n,f)
    X0,Y0=_chase_xy(n,f-1.24)
    lag=tuple(min(14.,max(-14.,v*.173)) for v in (X0-X,Y0-Y))
    alpha=min(1.,l.DRESS*l.CHASE)
    if n==443:
        a=1.-_in(f-442.,4.1)
        z=1.-_in(f-444.,5.3)
        if alpha:
            l.die(e,4,X,Y,511,('103d96','ffffd9',P,'8cd4ff'),-3-29*a,.94*alpha,lag,(1,3))
        l.vane(e,z,1465-176*(1.-z),741+81*(1.-z),517,-42,'fef5d8','00e6ff',B,80)
    elif n==464:
        z=1.-_in(f-460.,5.75)
        if alpha:
            l.die(e,4,X,Y,435,(C,P,I,H),-11-21*z-.21*(f-470.),alpha,lag)
        if l.LINE:
            x1,y1=X-211.,Y+109.
            x2,y2=x-190.,y-43.
            L=hypot(x2-x1,y2-y1)
            e.path(x1,y1,x2,y2,1.33,H,alpha=.82)
            l.bolt(e,x2,y2,20,H,B)
            l.sparkle(e,x1,y1,14,I)
            with l.mount(e,l.Link(x2,y2,degrees(atan2(y2-y1,x2-x1)),1.)):
                e.im('vii/edge',-.31*L,-9,min(215.,.59*L),27,H)
                e.box(-29,-2,5,14,I)
                e.box(-36,-2,5,14,H)
                e.box(-L*(.91-.623*z),0,22,6,I)
        l.pinline(e,1395.-263.*(1.-z),247.+91.*(1.-z),395,-9,P,H,z)
    else:
        z=1.-_in(f-642.1,5.7)
        if alpha:
            l.die(e,5,X,Y,414,(B,I,P,H),8.-27.*_bite(f-1.1),alpha,lag)
        l.pinline(e,357.-196.*(1.-z),165.+86.*(1.-z),445,-8,H,I,z)


def _ground(e,f):
    # Use the existing bottom print with an independently timed origin.
    import layers as l
    if not l.BACK*l.DRESS*l.rail.DETAIL:
        return
    num,x,y,w,r,a,tint,j,margin=l.GROUND[643]
    s=f-643.
    x+=margin*(_sweep(s,4.23,3.,62.,232.,26.8,3.85)-338.)
    y-=margin*(_sweep(s,4.68,1.3,23.,81.,26.3,4.17)-116.)
    w*=.96+.07*s/25.
    e.im('chase/%02d_%d'%(num,j),x,y,w,w*.8,l.inks(643)[tint],
         rot=r-8.*margin*s/25.,alpha=a*l.BACK*l.DRESS)


def _ticket_y(f,j):
    # Start below the lower edge and let the image crop reveal the speed.
    return 290.*_in(f-646.-(2-j)*1.29,1.89)


def _tickets(e,f,ink,paper,spot):
    import instruments as i, fieldwork as work
    from nulls import mount,Link
    if not i.rail.DETAIL:
        return
    i.trap(e,183,894,218,100,-2)
    def charge(t):
        return 3.26*_in(t-645.5,5.7)-1.26-1.55*_out(t-666.,2.76)
    with mount(e,Link(183,894,-2,218./309.)):
        for j in range(3):
            dy=_ticket_y(f,j)
            if dy>338.:
                continue
            x=103.*(j-1)
            if work.reg.DETAIL:
                work.ticket(e,643,f,3,j,x,dy,charge(f),648,1.,paper,ink,spot,.098*dy)
            else:
                from dispatch6 import pr
                e.box(x,dy,102,110,paper)
                e.rect(x,dy,102,110,ink,stroke=2.14)
                pr(e,'etch'+str((5+j)%6),x,dy-9,68,ink,64,r=.098*dy)
                pr(e,'foot'+str((5+j)%6),x,dy+36,74,ink,13)
        b=charge(f-.92)
        if work.reg.DETAIL:
            work.rail_end(e,643,3,b,64,ink,spot,f)
        lo,hi=max(-154.5,b*103.-43.),min(154.5,b*103.+43.)
        if hi>lo:
            e.box(.5*(lo+hi),63,hi-lo,7.31,spot)


def _trace(e,f,cx,cy,c,h):
    # Printed line, four travelling heads and a separately exposed strip.
    import instruments as i, fieldwork as work
    x,y=cx-366.,cy+259.
    def locate(v):
        return x+366.*v,y-259.*v
    def phase(delay):
        return 1.-_in(f-642.+delay,4.28)
    e.path(x,y,cx,cy,1.4,c,alpha=.68)
    fore,rear=phase(1.91),phase(-.44)
    e.path(*locate(rear),*locate(fore),4.25,h,alpha=.917)
    for u,v in ((x,y),(cx,cy)):
        e.box(u,v,2.1,17,c)
        e.box(u,v,15,1.9,c)
    for j in range(4):
        e.disk(*locate(phase(.67-.43*j)),17.7-j*3.13,h)
    lead=phase(.67)
    e.disk(*locate(lead),29.7,c,stroke=1.99)
    if i.Second.DETAIL:
        work.slip(e,643,f,x,y,366.,-259.,lead,rear,fore,c,h,1.)


def _ruler(e,f,p,g):
    import instruments as i, fieldwork as work
    from dispatch6 import pr,cross
    from nulls import mount,Link
    if not i.rail.DETAIL:
        return
    i.trap(e,1447,92,431,70.,0.)
    s=f-643.
    a=1.-_in(s+.6,4.15)
    b=1.-_in(s+.2,6.84)
    reveal=1.-_in(s+.31,2.97)
    with mount(e,Link(1447,92,0.,431./464.)):
        e.box(0,0,465,1.84,p)
        e.box(-232,-11,2.3,22,p)
        e.box(232,-11,2.3,22,p)
        e.im('no5',-207,-23,34,25,p)
        if reveal>.007:
            e.cut(-185+197.*reveal,-21,398*reveal,44)
            e.im('track5',18-189.*(1.-reveal),-23,387,24,p)
            e.uncut()
        e.cut(0,3,464,61)
        pr(e,'ruler2',268.*(.5-b),13,814,p,21)
        x0=(a-.5)*453.
        e.box(x0,0,84,6.1,g)
        e.box(x0+31,3,4.2,25,g)
        e.box((b-.5)*459.,17,34,6,g)
        e.uncut()
        cross(e,249,-4,16,g,1.8)
        if i.Second.DETAIL:
            work.mailer(e,643,f,a,b,1,p,g)


def ice(e,t):
    from house7 import (SOOT,KOBE,ACID,VELLUM,el,relic,sparkle,mount,Link,txt,
                        pr,rail,pin,chart,spark,sky,column,express,runner,mill,ink)
    f=e.f
    x,y=ice_xy(f)
    e.flood(SOOT)
    import layers
    layers.bed(e,443,t)
    # The paper, the low flake and the upper crystal have different horizons.
    a=4.3*(f-454.)-138.*_in(f-443.,3.25)+216.*_out(f-465.,3.74)
    xx,yy=crystal_xy(f)
    e.box(xx,yy,827,1694,KOBE,rot=21)
    e.cut(xx,yy,805,1667,rot=21)
    el(e,'bathymetry',xx,yy,1034,ACID,r=-26,alpha=.88)
    e.im('cirrus',xx-.62*a,yy+52,1649,col=SOOT,hi=KOBE,rot=-27)
    e.uncut()
    relic(e,3,xx,yy,765,VELLUM,ang=-18+1.002*(f-450),contrast=1.57)
    relic(e,3,xx+3,yy,481,ACID,ang=12-1.061*(f-450),contrast=1.41)
    sparkle(e,xx,yy,196,VELLUM,212,-12)
    e.disk(xx,yy,835,VELLUM,stroke=2.1)
    with mount(e,Link(209,751-.39*a,0,.91)):
        txt(e,'flake',0,0,134,VELLUM,137)
        pr(e,'ruler2',6,99,226,VELLUM,32)
    if rail.DETAIL:
        pin(e,276,529,VELLUM,ACID,.73)
        el(e,'staves',897,367-.56*a,2197,ACID,513,-14)
    e.cut(x,y,879,812,rot=21)
    e.im('cirrus',x-143,y,2049,col=KOBE,hi=VELLUM,contrast=1.62,lift=-.07)
    e.im('flake',x,y,1374,col=SOOT,rot=46+.99*(f-448))
    e.uncut()
    chart(e,t,2,x,y,1181,VELLUM,SOOT,-12,.882)
    e.im('flake',x,y,572,col=VELLUM,rot=15+(f-448)*1.7)
    spark(e,x,y,119,ACID,SOOT)
    sky(e,t,41,145,VELLUM,ACID,x,y,1,op=.83,size=1.1,long=1.41)
    column(e,4,1774,369,47,ACID,425)
    if express.passage.DESIGN:
        Y=955-.094*a
        e.box(342,Y-14,545,134,'0a1940',alpha=.913)
        e.box(71,Y-14,5,134,ACID)
        runner(e,t,451,99,Y-52,542,Y-52,VELLUM,ACID,.53)
        txt(e,'winter',341,Y,477,VELLUM,40,minor=True)
        pr(e,'vernier',293,Y+36,371,ACID,12)
        pin(e,552,Y-38,VELLUM,ACID,.67)
    else:
        runner(e,t,451,81,907,1673,907,VELLUM,ACID,1.97)
        txt(e,'winter',447+.36*a,957,722,VELLUM,61,minor=True)
        mill(e,t,4,1329,975,663,VELLUM,ACID,450)
    ink(e,.17,.037,.019,.051,(x,y))
    e.pins[443]=(x,y)
    _chase(e,443,x,y)


def snow(e,t):
    from drift7 import (DEEP,KOBE,ACID,SOOT,VELLUM,PEARL,CORN,SUN,winter,relic,
                        el,rail,tx,signal,spark,thread,azimuth,mill,STRONG,
                        mount,Link,txt,ink)
    f=e.f
    x,y=snow_xy(f)
    w,aa,snowout=_wing(f)
    s=f-460.
    dx=-119.*_in(s,7.24)+4.1*_run(f-492.,2.11)
    dy=653.*_in(s,10.05)-5.7*_run(f-491.,2.7)
    a=.66*(1.-_in(s,6.34))+.34*_out(f-503.,5.1)
    e.flood(DEEP)
    import layers
    layers.bed(e,464,t)
    r=max(24.,159.+4.35*(502.-f)+805.*_in(f-464.,7.45)-2.9*_run(f-494.,1.8))
    winter.drifting(e,f,dx,dy,.593)
    e.box(1917-r*.45,526,r,1673,KOBE,rot=22)
    e.cut(1917-r*.45,526,r-6,1673,rot=22)
    e.im('cirrus',1456+.44*dx,y,1887,col='0c2253',hi='c2e9ff',contrast=1.68)
    relic(e,3,1604-.28*r,467,1159,SOOT,ang=-22+.57*(f-470))
    e.uncut()
    el(e,'bathymetry',x-37,y-46,w*1.14,KOBE,r=24*a-32,alpha=.78)
    el(e,'staves',1067+.327*dx,y+18,2431,VELLUM,453,-16,alpha=.783)
    e.disk(x,y,w*1.418,ACID,h=w*.53,stroke=1.69,rot=-14.)
    e.disk(x,y,w*1.403,KOBE,h=w*.517,stroke=2.26,rot=-14.)
    if rail.DETAIL:
        e.disk(x-98,y+27,505,DEEP)
        el(e,'dial360',x-98,y+27,581,KOBE,r=-f*.9,alpha=.762)
        for j in range(3):
            x0=_drop(f,j)
            x2=_drop(f-.91,j)
            e.path(x0,221,x2,832,1.91,KOBE)
            import registration2
            if registration2.DETAIL:
                import vignettes2
                vignettes2.small(e,464,j,(23,6,8)[j],x0,179,56,SOOT,VELLUM,ACID)
            else:e.im('mark'+str(2+j),x0,179,56,col=ACID)
            e.disk(x2,832,16,VELLUM)
    e.im('swift',x,y,w,2*w/3,KOBE,alpha=aa*(1.-snowout))
    tx.particles(e,f,x,y,w,w*.664,(PEARL,CORN,SUN),aa,snowout,1.791,.924,.225*(1.-aa)+.061+.39*snowout,which=1)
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
    if STRONG:
        X,Y=_letter(f)
        with mount(e,Link(X,Y,-8,1)):
            e.box(0,12,543,217,DEEP)
            e.rect(0,12,533,207,VELLUM,stroke=2.22)
            el(e,'spec',-4,-55,412,ACID,36)
            txt(e,'letter',-4,28,456,VELLUM,57)
            e.im('grace',-3,87,249,32,ACID)
    ink(e,.155,.042,.019,.031,(x,y))
    e.pins[464]=(x,y)
    _chase(e,464,x,y)


def feeding(e,t):
    from drift7 import (SOOT,ACID,KOBE,VELLUM,el,rail,dial,runner,txt,
                        express,tx,vignette,coat,thread,mill,ink)
    f=e.f
    x,y=feeding_xy(f)
    hx,hy=hand_xy(f)
    s=f-643.
    m=_bite(f)
    dx=-661.+_sweep(s,3.92,12.,114.,1130.,25.,3.23)
    e.flood(SOOT)
    _ground(e,f)
    plate=563.+.72*dx
    e.box(plate,511,789,1573,KOBE,rot=13)
    e.cut(plate,511,789,1573,rot=13)
    if rail.DETAIL:
        from cabinet import ct
        ct(e,'aspects',plate+189.+89.*_in(s,5.01),y,1433,ACID,alpha=.889)
    e.uncut()
    # Veins unfurl under a glass hand.
    el(e,'staves',1023+.481*dx,437,2557,KOBE,711,-22)
    e.im('canines',1617+.27*dx,439,863,663,KOBE,rot=84)
    if express.passage.DESIGN:
        if rail.DETAIL:
            q=_in(s,3.83)
            cx,cy=1526.-132.*q,279.+76.*q
            e.disk(cx,cy,243,ACID,stroke=1.7)
            dial(e,cx,cy,229,VELLUM,51*m-29.,.67)
            _trace(e,f,cx,cy,ACID,VELLUM)
            e.im('mark5',cx,cy,119,col=VELLUM,rot=-9.)
        txt(e,'bite',1784+.1*dx,229,74,VELLUM,87)
    else:
        if rail.DETAIL:
            e.disk(1425,379,612,ACID,stroke=1.6)
            dial(e,1425,379,545,VELLUM,51*m-29.)
            el(e,'shell',1425,379,657,KOBE,r=67-43*m)
            runner(e,t,650,1111,709,1663,246,ACID,VELLUM,1.29)
            e.im('mark5',1404,385,276,col=VELLUM,rot=12.)
        txt(e,'bite',1794+.1*dx,219,101,VELLUM,114)
    tx.veins(e,f,'hand',hx+23,hy+29,2140,1427,4,(SOOT,VELLUM,'960552','fb1369'),_bite(f-1.87),.91,1.23,.77,bands=296.)
    tx.veins(e,f,'hand',hx,hy,2140,1427,4,(ACID,SOOT,VELLUM,KOBE),m,1.,.99,1.76,bands=316.)
    hue=ACID if e.f<658.5 else VELLUM
    # The plant is a single negative sliding between foreground and background.
    vignette(e,3,x-13,y+9,1137,SOOT,r=-14+14*m)
    vignette(e,3,x,y,1137,hue,r=-14+14*m,contrast=1.31)
    coat(e,f,1,x,y,1137,1137,(SOOT,hue,KOBE,ACID),m*2.6,-14+14*m,.75,'specimens',(.001,.501,.498,.498))

    # The two cyan hairlines close on the fingertip at different dates.
    for j in (-1,1):
        c=1.-_bite(f-j*1.35*rail.TRAIL)
        u0=y+j*(74+c*307)
        thread(e,x,u0,1770,u0,VELLUM,1.23,18)
    import registration2
    if express.passage.DESIGN:
        X,Y=_seal(f)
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
    _tickets(e,f,SOOT,VELLUM,ACID)
    if express.passage.DESIGN:
        _ruler(e,f,VELLUM,ACID)
    else:
        mill(e,t,5,1462,91,615,VELLUM,ACID,649)
    ink(e,.31,.062,.024,.061,(x,y))
    e.pins[643]=(x,y)
    _chase(e,643,x,y)


DRAW=dict(ice=ice,snow=snow,feeding=feeding)
