"""A margin becomes water and a line of lead becomes light."""
from dispatch6 import *
from enamel7 import jewel,die,crown,relic
from opticsbench import coat
from winter import PEARL,CORN,SUN,DEEP
import winter,mercury,press6,aurora
import os
GHOSTPLATE=float(os.getenv('IRIS_VEINS','1'))
def el(e,n,x,y,w,c,h=None,r=0,**kw):
    e.im('vii/'+n,x,y,w,h,c,rot=r,**kw)
def closeup(e,n,x,y,w,h,c,r=0,**kw):
    if STRONG:el(e,n,x,y,w,c,h,r,**kw)
def rub(e,n,x,y,w,h,front,counter,base,r=0,k=4):
    if not STRONG:return
    el(e,n,x+k,y+k*1.44,w,counter,h,r)
    el(e,n,x,y,w,front,h,r)
    e.cut(*base[:4],kind=base[4] if len(base)>4 else 2)
    el(e,n+'_cut',x,y,w,'fff7da',h,r,alpha=.942)
    el(e,n,x,y,w,counter,h,r)
    e.uncut()
def pin(e,x,y,c,g,d=1):
    import instruments
    if instruments.enabled(e):return instruments.pin(e,x,y,c,g,d)
    e.disk(x,y,26*d,c,stroke=1.64);e.disk(x,y,6.4*d,c)
    thread(e,x,y-13*d,x+24*d,y-36*d,c,1.54)
    e.box(x+48*d,y-36*d,51*d,4*d,g)
    e.box(x+76*d,y-36*d,2.7*d,13*d,c)
def azimuth(e,t,n,x,y,ang,s,c,g,age=0):
    import instruments
    if instruments.enabled(e):return instruments.azimuth(e,t,n,x,y,ang,s,c,g,age)
    if not rail.DETAIL:return
    with mount(e,Link(x,y,ang,s)):
        xx=at(t-rail.TRAIL*age,n-22,n+29)
        e.box(0,0,441,1.21,c)
        for j in range(4):
            d=53+43*(j==1)+9*(j==2)
            e.box(91-92*j,4,d,8,c,alpha=.83)
        e.cut(0,0,435,118)
        k=276-559*xx
        pr(e,'ruler2',k,20,873,c,32)
        e.box(k,-3,83,7,g)
        e.uncut()
        e.disk(-221,0,9,g);cross(e,220,0,19,c,1.55)
def highwater(e,t):
    # An uninterrupted crossing from a dark wet margin to a dry one.
    dx,dy=travel(t,'melt',515,.88,3.46)
    a=at(t,496,530)
    x=1031+dx*.52;y=486+dy*.318
    x,y=express.run(503,e.f,x,y)
    s=single(e.f,(491,388),(498,576),(503,781),(511,983),(518,1052),(527,1183),(537,1781))
    e.flood(DEEP)
    import layers
    layers.bed(e,503,t)
    u=single(e.f,(490,-1827),(504,-830),(511,-121),(516,-36),(522,88),(527,718),(538,1837))
    # A section of deep blue ink is painted under a wedge of milky stock.
    e.box(1572+.218*u,516,919,1881,'1445ae',rot=24.)
    e.cut(1571+.218*u,516,915,1872,rot=24.)
    e.im('cirrus',1545+.546*dx,y,2134,col='08183e',hi=KOBE,contrast=1.38,dots=3.9,amt=.72)
    el(e,'bulb',1644+.19*u,511,741,VELLUM,424,90,alpha=.65)
    e.uncut()
    e.box(1394+.218*u,504,38,1874,VELLUM,rot=24.)
    e.box(1371+.218*u,503,7,1871,ACID,rot=24.)
    # The view changes hands at the inner edge of a rising tide.
    e.disk(x,y,s*1.214,'163992')
    el(e,'bathymetry',x,y,1.374*s,VELLUM,r=18+31*a,alpha=.87)
    e.disk(x,y,s*1.016,'faf1cc')
    e.cut(x,y,s*.972,kind=2)
    e.box(x,y,s,s,'c4edff')
    vignette(e,2,x+.03*s,y+.069*s,s*1.265,'0c2163',r=36*a-27,contrast=1.43)
    e.uncut()
    coat(e,t,2,x+.018*s,y,1.005*s,s,(DEEP,VELLUM,'89abef',ACID),t*.137-16,19,.55)
    el(e,'shell',x,y,s*1.08,'060f43',r=31.-27*a,alpha=.968)
    # Only the pearl, the broken crystal and its orbit carry the downbeat.
    # The title is a calibration on the circumference, well off the pole.
    q=at(e.f,499,530)
    rad=single(e.f,(490,62),(501,159),(506,242),(513,319),(521,358),(527,398),(536,570))
    theta=39+117*q
    v=sin(theta*.195)
    e.disk(x,y,rad*1.53,DEEP)
    e.disk(x,y,rad*1.472,ACID,stroke=2.7)
    dial(e,x,y,rad*1.31,VELLUM,theta+.71)
    e.disk(x,y,rad*1.05,DEEP)
    jewel(e,t,x,y,rad,-2.124+.929*q,513.,('252253','ffd99c','b4edff'))
    spark(e,x+.136*rad,y-.027*rad,rad*.133,VELLUM,None,6.)
    crown(e,t,x,y,rad*.917,DEEP,KOBE,theta,11)
    # A moving capillary cuts the upper-left negative.
    el(e,'staves',1021+.412*u,y+43,2311,VELLUM,331,-18,alpha=.438)
    winter.drifting(e,t,dx,dy,.161)
    tilt=-13.
    e.disk(x,y,s*1.746,ACID,h=s*.445,stroke=2.03,rot=tilt)
    e.disk(x,y,s*1.765,VELLUM,h=s*.462,stroke=1.44,rot=tilt)
    arc=single(e.f,(491,201),(502,179),(510,117),(517,68),(524,36),(533,-79))
    i=radians(arc);j=radians(tilt)
    rx=x+.87*s*cos(i)*cos(j)-.23*s*sin(i)*sin(j);ry=y+.87*s*cos(i)*sin(j)+.23*s*sin(i)*cos(j)
    e.disk(rx,ry,103,DEEP)
    e.disk(rx,ry,95,VELLUM,stroke=2)
    jewel(e,t,rx,ry,81,2.16+.43*q,677.)
    # The six-point crystal is cut in front of the horizon. A single
    # printed facet casts its shadow just beyond the edge of the shell.
    zz=settle(t,510,1019,18,17,.31,.59)
    k=at(e.f,503,526);haze=.833+.155*k
    rx=x-s*.453+zz*.24;ry=y+s*.179+29*k
    relic(e,3,rx-7,ry+7,s*.392,DEEP,ang=theta*.61-41,alpha=.92)
    relic(e,3,rx,ry,s*.388,'ffe199',ang=theta*.61-41,alpha=haze)
    if STRONG:
        for i,kind in enumerate(('nacre','melt')):
            z=settle(t-i*2.*rail.TRAIL,507,836,19,17,.255,.548)
            tx0=(241 if not i else 1612)+z*.47
            ty0=(282 if not i else 866)+z*.08+.029*dy
            w=306 if not i else 362
            e.box(tx0+11,ty0+7,w+38,87,ACID,rot=-12)
            e.box(tx0,ty0,w+39,89,DEEP,rot=-12)
            el(e,kind,tx0,ty0-3,w,VELLUM,76,-12)
            pin(e,tx0+w*.415,ty0-85,VELLUM,ACID,.71)
    # A group hanging from one point on the margin. No generic outer frame.
    if rail.DETAIL:
        t0=t-rail.TRAIL*2.72
        y1=917+.022*dy
        e.box(277,y1,472,146,DEEP)
        azimuth(e,t,514,269,967,0,.929,ACID,KOBE,2.)
        el(e,'meltjp',269,y1-46,414,VELLUM,49)
        el(e,'lumen',269,y1+9,414,KOBE,19)
        up=settle(t0,510,-430,17,18,.235,.31)
        e.box(1624,145+up,447,137,DEEP)
        import registration2
        if registration2.DETAIL and rail.DETAIL:
            import vignettes2
            vignettes2.index(e,503,1624,145+up,392,100,VELLUM,ACID)
        else:el(e,'watersteps',1624,145+up,392,VELLUM,100)
        pin(e,1571,259,VELLUM,ACID)
        thread(e,1571,259,1727,427,VELLUM,1.46,11)
        thread(e,1727,427,1862,427,VELLUM,1.32,11)
        creditY=125+.010*dy if express.passage.UI else 114+.036*dy
        el(e,'engraved',307,creditY,395,ACID,19)
        azimuth(e,t,505,288,creditY-52 if express.passage.UI else 72,0,.747,VELLUM,ACID,.55)
    ink(e,.203,.044,.018,.047,(x,y))
    e.taps['pearl']=rad
    e.pins[503]=(x,y)
    import layers
    layers.face(e,503,t,x,y)
DRAW={'melt':highwater}

import express
