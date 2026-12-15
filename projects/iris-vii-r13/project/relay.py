"""Active proof, rotating line of type, a camera travelling along the film edge."""
from cabinet import *
import parcels,accents as ac
from nulls import waveguide
from cadence import local
from dolly import glide as canonstep
REEL=float(os.getenv('IRIS_RIBBON',1.))
def news(e,t):
    parcels.news(e,t)
    d=far(t,'news',254,.437,1.95)
    series(e,t,71+d*.13,532,73,VELLUM,SOOT,ACID,[0,2,3,4,5,1],142,-4,1.82,240,False)
def numbers(e,t):
    parcels.numbers(e,t)
    # Ink test: this row is a velocity witness, never obscures the digits.
    dx,dy=travel(t,'drum',277,.77,2.16)
    bx=ac.second_press(e.f)
    if ac.ACT:
        with mount(e,Link(489+bx,908-.088*bx,-5.,1.)):
            e.box(0,0,608,101,KOBE)
            pr(e,'keystrip',0,0,513,VELLUM,62)
    chart(e,t,4,1041+.42*dx,141+.17*dy,876,ACID,VELLUM,-5,.93)
def folding(e,t):
    parcels.folding(e,t)
    d=far(t,'drum',301,.518,2.67)
    k=settle(t,297,460,15,15,.271,.516)
    e.box(260+k,284,311,241,SOOT,rot=-4)
    chart(e,t,3,260+k,265,282,VELLUM,ACID,-4,.94)
    grad(e,255+k,362,291,ACID,-4)
    guide(e,2,1597-.09*d,493,389,VELLUM,SOOT,-5)
    canon(e,t,391+.18*d,863,542,VELLUM,SOOT,KOBE,2,0,288)
    cross(e,1514+.13*d,827,47,ACID,2.,-9)
def shaft(t):
    # A monotone, variable-pitch flywheel. It moves all the way through
    # the low-velocity stretch, then launches out of the frame.
    u=at(t,307,362)
    rot=73.+339*(1.-(1.-u)**3.63)+221*u**6.+1.66*(t-320)
    x=1146-1167*(1.-(1.-u)**2.9)*.5+511*wind(t,328,360,2.26)
    y=517-122*(1.-u)**3+165*u**3
    size=329+387*(1.-u)**4+219*u**5
    return x,y,rot,.043*sin(pi*u)
def meter(e,t,x,y,w,a,c,b,h):
    if not rail.DETAIL:return
    with mount(e,Link(x,y,0,w/244)):
        e.box(0,0,258,301,b)
        e.rect(0,0,249,294,c,stroke=1.16)
        pr(e,'swingGauge',0,-32,232,c,153)
        k=int(a)%360
        for i,d in enumerate(f'{k:03d}'):e.im('d'+d,(i-1)*54,-30,48,79,h)
        e.disk(95,-67,9,h,stroke=2.2)
        e.box(-106+211*(a%360)/360,43,8,32,h)
        for i in range(8):e.box(-95+27*i,74,23,13,h if (k//5)&(1<<i) else c)
        e.im('track3',0,112,216,26,c)
def clock(e,t):
    x,y,r,d=shaft(t)
    u=times(t,308,356,4.05,4.67,1.2)
    a=at(t,307,362)
    ia,ib,it=ac.chair(e.f);act=ac.ACT
    x+=ia*.47*act;y+=ib*.61*act;r+=.57*ac.unwind(e.f)*act
    w=336+380*(1.-a)**4+194*a**5
    e.flood(SOOT)
    chart(e,t,0,x+316,512,2386,VELLUM,KOBE,-6,.6)
    e.cut(954,522,2150,293+423*(1.-a)**3,rot=-9)
    e.im('cirrus',1047+far(t,'steel',334,.4),519,2597,col=SOOT,hi=KOBE,contrast=1.54,lift=-.033)
    e.im('track3',898+far(t,'steel',337,1.1),514,2113,205,VELLUM,rot=-9,alpha=.235,smear=17)
    e.uncut()
    chart(e,t,2,x,y,w*3.14,ACID,KOBE,17,.73)
    chart(e,t,6,x+324,y,778,KOBE,KOBE,-6,.92)
    dial(e,x,y,w*2.82,VELLUM,r*.21,.79)
    for phase in (-1,1):
        if phase==1:
            h=settle(t,325,-926,21,14,.237,.58)
            z=settle(t,327,-1140,17,16,.269,.46)
            h+=act*ia*.485;z+=act*ac.chair(e.f-2.07*rail.TRAIL)[0]*.41
            e.box(1348+h,498,819,103,KOBE,rot=-9)
            ct(e,'spin',1281+h+10,416,806,SOOT,389,-9)
            ct(e,'spin',1281+h,408,806,VELLUM,389,-9)
            ct(e,'et',1323+z+7,632,916,SOOT,237,-9)
            ct(e,'et',1323+z,622,916,ACID,237,-9)
        e.raise_depth()
        # The foil follows the actual revolutions down the helix.
        guide0=waveguide(t,r,shaft,306,5.7*rail.TRAIL,w,.42,6.3)
        ringtype(e,x,y,w*1.14,27+43*u+it*.78*act,-21+49*u,phase=r*.603,roll=.58*r,yaw=-38+54*u,
             width=.89,wave=.72,twist=.46,cut=phase,split=.08,speed=-2.34*u,
             fore=SOOT,back=VELLUM,foil='track3',style=1,nr=4.8,holes=56,cam=4.66,wire=True,trail=guide0 if REEL else None)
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
    e.flower(part='swoop',x=x+474,y=y+482,s=w*1.11,cam=5.55,tilt=27,yaw=3.,turn=-24,
        phase=69+ribbon_clock*.67,runs=1.8,z=.52,wave=1.34,width=.81,twist=.147,style=1,ink=VELLUM,
        rgbx=KOBE,foil='record',printx=(3.5,-1.82*u,1.75,27))
    meter(e,t,185+settle(t,321,472,15,15,.24,.45),382,216,r,VELLUM,SOOT,ACID)
    pr(e,'index2',182,692,188,ACID)
    guide(e,3,273,114,396,VELLUM,SOOT)
    canon(e,t,1514,124,587,VELLUM,SOOT,KOBE,3,0,317)
    leg(e,'recital',318,991,522,VELLUM)
    ct(e,'v3',1831,761,60,VELLUM,419)
    ink(e,.27,.094,.023,.043,(x,y))
def punch(e,t):
    parcels.punch(e,t)
    # Type specimen and four different cell registers in the top margin.
    x=far(t,'steel',361,.68,3.3)
    ct(e,'rack',1208+.34*x,78,977,SOOT,101,-7,alpha=.78)
def shutter(e,t):
    parcels.shutter(e,t)
    dx=far(t,'paper',399,.27,2.5)
    ct(e,'v3',132+dx*.061,512,82,SOOT,549)
    guide(e,3,1568+dx*.22,814,357,SOOT,VELLUM)
    chart(e,t,5,431+dx*.15,758,518,SOOT,KOBE,-5,.94)
def carriage(t):
    u=at(t,407,448)
    k=.112*u+.41*(1-(1-u)**3.45)+.391*canonstep(u,5,5)+.087*u**3
    from express import ribbon
    return ribbon(t,(2267-2391*k,238+580*k,102+373*k,.24*k))
def ribbon(e,t):
    x,y,r,d=carriage(t)
    u=(r-102)/373
    b,p,c,g=(VELLUM,SOOT,KOBE,ACID) if e.f<427.5 else (KOBE,VELLUM,SOOT,ACID)
    e.flood(b)
    chart(e,t,1,1028+.23*(x-980),525,1688,p,g,0,.63)
    e.box(960,531,1916,661,p,rot=-6)
    e.cut(960,531,1916,651,rot=-6)
    e.flood(b)
    e.im('etching',1176+.23*(x-950),532,1369,col=p,rot=-52)
    e.im('spina',1881-1765*u,568,2056,947,c,rot=-6)
    e.uncut()
    ct(e,'et',837+far(t,'paper',423,.68),548,1905,p,506,-6)
    e.raise_depth()
    s=548+122*u
    q=waveguide(t,r,carriage,406,5.7*rail.TRAIL,s,.32,-11.)
    for phase in (-1,1):
        e.raise_depth()
        ringtype(e,x,y,s,-37.+93*u,turn=-21+31*u,phase=36+r*.68,roll=r*1.04,yaw=27-48*u,
              width=1.29,wave=1.35,twist=.51,cut=phase,split=.03,speed=-u*1.84,
              fore=p,back=g,foil='track3',style=1,nr=5.3,holes=64,cam=4.18,wire=True,trail=q if REEL else None)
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
        ct(e,'graph',309,144,415,p,105)
        series(e,t,1812,516,83,b,p,g,[2,3,4,5],154,0,1.53,410)
    guide(e,3,1611,110,383,p,b)
    canon(e,t,439,975,571,p,b,g,3,5,413)
    cap(e,3,1356,997,866,p,b)
    ink(e,.29,.075,.019,.037,(x,y))
def ice(e,t):
    # The printed diagram is retained, but in a completely different scale.
    x=913+far(t,'constellate',451,.38);y=589+high(t,'constellate',453,.34)
    e.flood(SOOT)
    chart(e,t,8,944,528,1899,VELLUM,KOBE,0,.53)
    ct(e,'melt',761,493,1451,KOBE,724)
    e.cut(x,y,1137,1393,rot=-13)
    e.im('cirrus',x,y,2049,col=KOBE,hi=VELLUM,contrast=1.57,lift=-.09)
    e.uncut()
    e.im('flake',x,y,1294,col=SOOT,rot=53+.8*(t-448))
    chart(e,t,2,x,y,1203,VELLUM,SOOT,-12,.93)
    e.disk(x,y,566,VELLUM)
    e.im('flake',x,y,505,col=KOBE,rot=33+(t-448)*1.7)
    sparkle(e,x,y,91,ACID,159)
    skyline(e,x+234,861+high(t,'constellate',453,.13),1464,SOOT)
    sky(e,t,41,145,VELLUM,ACID,x,y,1,op=.88,size=1.14,long=2.51)
    e.box(289,461,233,677,KOBE)
    pr(e,'vert4',289,463,139,VELLUM,599)
    guide(e,3,285,932,406,VELLUM,SOOT)
    series(e,t,1775,514,103,VELLUM,SOOT,ACID,[2,4,1,3,5],154,-2,1.36,444,False)
    ink(e,.12,.047,.019,.054,(x,y))
DRAW=dict(news=news,numbers=numbers,folding=folding,clock=clock,punch=punch,shutter=shutter,ribbon=ribbon,ice=ice)
