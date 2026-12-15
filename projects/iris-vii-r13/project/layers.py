"""Copper figures inside each live sheet of the VII-R mailer.
Sky charts sit on the lower plate. Workings sit under the subject.
Counters, cuts and their needles land last. Retain a region with no writing.
"""
from math import *
import os
import express, rail, swatches
from nulls import Link,mount
from dolly import settle
from score import at,wind,step
from station import sparkle
DRESS=float(os.getenv('IRIS_PARCELS','1'))
BACK=float(os.getenv('IRIS_BED','1'))
CHASE=float(os.getenv('IRIS_TOOLS','1'))
LINE=float(os.getenv('IRIS_GRAVURE','1'))
def inks(n):return swatches.SET[swatches.phase(n)]
def die(e,num,x,y,w,col,r=0.,a=1.,late=(0.,0.),select=(0,1,2,3),metal=.16):
    # Draw all four masks at their real scale. Only the running register
    # and highlight receive the delay of the crank. Do not smear the keys.
    dx,dy=late
    for j in select:
        if not col[j]:continue
        z=(0.,.043,.715,1.)[j]
        e.im('chase/%02d_%d'%(num,j),x+dx*z,y+dy*z,w,w*.8,col[j],rot=r+z*dx*.018,
             alpha=a,foil=metal if j==3 else .028,phase=e.f*.016+x*.000117)
def bolt(e,x,y,d,c,b,shine=True):
    e.disk(x,y,d,b)
    e.disk(x,y,.86*d,c,stroke=max(1.15,d*.084))
    e.disk(x,y,.39*d,c)
    if shine:e.disk(x-.17*d,y-.14*d,.163*d,'fcf6dc')
def hinge(e,x,y,c,p,w=192,r=0):
    with mount(e,Link(x,y,r,w/192)):
        e.path(-112,14,-19,14,1.83,c)
        e.path(-19,14,3,-8,1.83,c)
        e.path(3,-8,114,-8,1.83,c)
        e.box(64,-4,83,2,c)
        for j in range(3):
            e.disk(-76+j*13,5,7,p if j==2 else c)
        e.im('vii/register',53,11,99,21,c)
        bolt(e,116,-8,14.7,c,p,False)
def pinline(e,x,y,w,r,c,p,phase=0,fat=1.):
    # A Vernier engraved over one moving length of wire.
    with mount(e,Link(x,y,r,1)):
        e.box(0,0,w,1.74*fat,c)
        e.box(-.34*w,4,w*.32,1.34*fat,c)
        e.im('vii/edge',w*.148,-4,w*.703,42,c,alpha=.91)
        e.box(0,-13,w*.49,1.18,c)
        for i in range(9):
            q=w*(i-4)/8
            e.box(q,5,2.*fat,14 if i%2 else 21,c)
        a=(phase-.5)*w*.62
        e.box(a,-3,17,32,p,rot=23)
        e.box(a+1,-3,4,24,c,rot=23)
        e.disk(-w*.5,0,12,c,stroke=1.5)
        e.disk(w*.5,0,9,p)
        e.disk(w*.5+9,0,5,p)
def filigree(e,f,x,y,w,c,p,a,angle=0,squash=.24):
    with mount(e,Link(x,y,angle,w/360.)):
        for j in range(3):
            e.disk(0,0,357+j*4,c,h=squash*(351+11*j),stroke=1.74 if j==0 else 1.41,
              rot=(j-1)*6.5,alpha=a*[1.,.449,.81][j])
        for j in range(2):
            h=radians(f*4.7+153*j);u=cos(h)*179;v=sin(h)*172*squash
            e.disk(u,v,21 if j==0 else 12,p,alpha=a)
            e.disk(u,v,31 if j==0 else 21,c,stroke=1.87,alpha=a)
# Broad wet layer. Window clips are kept inside each scene and can never
# paint across its neighbour during a travelling transition.
# (item, reference X/Y, print width, angle, development, tint index, mask, drift gain)
GROUND={
 0:(0,1482,467,1087,4,.45,4,1,.81),22:(0,1522,552,1208,77,.43,3,1,.66),
 43:(0,306,726,1317,14,.59,2,1,1.4),63:(0,1212,414,1301,1,.29,2,1,.77),
 97:(0,1221,874,1793,4,.47,1,1,.56),128:(0,505,568,569,13,.31,2,1,.1),
 153:(1,584,334,891,-21,.32,2,1,.91),168:(1,1518,802,843,-43,.42,1,1,.61),
 193:(1,762,619,2212,46,.61,2,1,.77),221:(1,1217,409,1651,7,.53,3,1,.82),
 240:(2,1269,596,1629,61,.77,1,1,1.),265:(2,471,554,1356,-46,.38,2,1,.54),
 290:(2,1014,709,1354,-15,.6,1,2,1.43),316:(3,508,329,1117,-18,.57,2,1,.77),
 351:(3,841,362,1518,11,.54,0,1,.93),379:(3,909,647,991,-23,.21,2,1,.94),
 414:(3,1150,489,1278,-39,.234,0,1,.17),443:(4,324,355,933,-16,.69,3,1,.93),
 464:(4,499,494,1343,-12,.68,2,1,.8),503:(4,1683,351,922,-14,.71,1,1,.58),
 527:(4,1317,537,1164,-16,.61,2,1,.43),557:(4,1334,624,1248,-13,.356,2,1,.79),
 592:(5,715,524,1293,-12,.34,1,1,1.),
 613:(5,746,702,1836,-18,.68,0,1,1.38),643:(5,1164,739,1294,15,.67,1,1,1.07),
 668:(5,1063,529,1627,12,.6,2,2,.68),687:(6,933,509,779,-7,.26,2,1,.337),
 715:(6,1314,589,1288,6,.48,1,1,.67),744:(7,1506,717,1101,-27,.7,3,1,.85),
 761:(7,1087,579,1853,-12,.63,1,1,.86),796:(7,693,471,1637,101,.772,2,1,.81),
 819:(8,709,545,1556,17,.433,3,1,.7),
 835:(8,1561,497,1088,-21,.51,0,1,.71),864:(8,981,507,1767,-8,.355,1,1,.8),
 894:(9,549,518,1174,17,.85,2,1,.59),
 908:(9,1024,644,1609,23,.65,2,2,.86),945:(9,1046,421,1518,7,.56,3,1,.84),
 970:(9,1129,512,1071,22,.52,1,1,.73),982:(10,383,509,1056,-16,.293,2,1,.85),
 1012:(10,1528,338,1869,48,.72,0,1,.79),1039:(10,542,672,644,-4,.37,2,1,.093),
 1056:(11,1194,514,1541,7,.64,3,1,.89),1093:(11,923,526,1492,13,.37,1,1,.24),
 1126:(11,939,518,1316,-8,.181,2,1,.0)}
def bed(e,n,t):
    if not BACK*DRESS*rail.DETAIL:return
    num,x,y,w,r,a,tint,j,margin=GROUND[n]
    live=e.f
    end=express.TRACK[n][0]
    u=(live-n)/(end-n)
    dx,dy=express.offset(n,live-2.9)
    drift=margin*(942*(express.tide(u-.165,'carry')-.354))
    x+=dx*margin*.59+.32*drift
    y+=dy*margin*.51-.12*drift
    w*=.96+.07*u
    c=inks(n)[tint]
    e.im('chase/%02d_%d'%(num,j),x,y,w,w*.8,c,rot=r-8*margin*u,alpha=a*BACK*DRESS)
    if n in (128,687,1039,1126):return
    # A second, narrow print exposes the accumulated register error.
    if n in (0,43,63,97,168,221,265,290,379,464,503,527,613,715,864,945,982,1056):
        e.cut(x-.24*w,y,w*.134,w*.971,rot=r+24)
        e.im('chase/%02d_2'%num,x+13,y-4,w*1.13,w*.904,c,rot=r-3,alpha=.62*a*DRESS)
        e.uncut()

# A punched half sheet, a dark tearing edge and numbered pinholes, all printed
# with respect to the ticket, not the centre of the frame.
def tab(e,x,y,w,r,b,c,h,k=2):
    with mount(e,Link(x,y,r,w/377)):
        e.box(-2,8,380,132,'060816',alpha=.44)
        e.box(0,0,375,128,b)
        e.box(-133,0,104,121,c)
        e.im('vii/register',52,-40,237,35,c)
        e.box(64,-7,209,3,c)
        for j in range(9):e.disk(-49+j*26,42,9,c)
        e.box(55,8,225,2,c)
        e.box(-72,0,2,122,h)
        if k==2:
            e.disk(-132,0,78,b,stroke=2.64)
            sparkle(e,-132,0,61,h)
        else:die(e,k,-132,0,113,(b,b,h,h),0,1)
        for j in range(3):e.box(129+12*j,10,6,38,h,rot=12)
def vane(e,f,x,y,w,r,c,p,b,span=60,tilt=0):
    with mount(e,Link(x,y,r,w/490)):
        e.box(0,0,490,1.4,c)
        for j in range(14):
            u=j/13;ww=max(1,span*sin(pi*u)**.605)
            q=87*(u-.5)+tilt
            e.box(-244+443*u,0,2.42 if j%5==0 else 1.64,ww,c,rot=q)
            if j%3==0:
                e.disk(-244+443*u+.5*ww*sin(radians(q)),-.5*ww*cos(radians(q)),8,p)
        e.im('vii/edge',-82,span*.57,338,38,c,alpha=.85)
        bolt(e,238,0,32,c,b)
        e.box(226,-24,42,4,p)
        e.box(223,22,49,2,c)
        xx=392*max(.0,min(1.,f))-212
        e.box(xx,0,7,span+25,p,rot=17)
def face(e,n,t,x,y):
    if not DRESS*rail.DETAIL:return
    e.reset()
    B,P,C,H,I,W=inks(n)
    K=(C,P,I,H)
    f=e.f;end,law,*_=express.TRACK[n]
    u=(f-n)/(end-n)
    # A freely moving key, two separated filaments and a second carriage
    # approaching its peg on a short ballistic curve.
    a=express.tide(u-.073,law)
    b=express.tide(u-.148,'carry')
    d=(a-.39)*216
    g=(b-.38)*145
    now=express.offset(n,f);before=express.offset(n,f-1.557)
    late=tuple(max(-15,min(15,.164*(j-i))) for i,j in zip(now,before))
    z=express.tide(u-.013,'knife')
    def fig(k,x0,y0,w,col=K,r=0.,q=1.,idx=(0,1,2,3)):
        if CHASE:die(e,k,x0,y0,w,col,r,min(1,q*DRESS*CHASE),late,idx)
    def route(x1,y1,x2,y2,c,p,b,q=1.):
        if not LINE:return
        angle=degrees(atan2(y2-y1,x2-x1))
        length=hypot(x2-x1,y2-y1)
        e.path(x1,y1,x2,y2,1.33,c,alpha=.82*q)
        bolt(e,x2,y2,20*q,c,b)
        sparkle(e,x1,y1,14*q,p)
        with mount(e,Link(x2,y2,angle,1.)):
            e.im('vii/edge',-.31*length,-9,min(215,.59*length),27,c,alpha=q)
            e.box(-29,-2,5,14,p)
            e.box(-36,-2,5,14,c)
            e.box(-length*(.91-.623*z),0,22,6,p)
    if n==0:
        # The aircraft nose locates the first hole in the new sky.
        X=1512-2.23*d;Y=261+.24*g
        route(1216-d,357+g*.49,X+154,Y-70,I,H,B,.88)
        fig(0,X,Y,387,(C,P,I,H),-4+7*a)
        pinline(e,468+g,877,422,-8,C,H,z)
        filigree(e,f,x,y,797,I,H,.78,-21,.42)
    elif n==22:
        X=1441+.376*d;Y=744-.31*g
        filigree(e,f,X-60,Y,374,B,H,.94,-22,.33)
        fig(0,X,Y,277,(B,P,C,H),3-.75*g/11)
        hinge(e,504-d,179,H,C,297,-5)
    elif n==43:
        X=1558+g;Y=199-.7*d
        vane(e,z,X,Y,505,-48,B,P,H,80,15)
        fig(0,237+1.2*g,915-.81*d,465,(B,H,I,P),-12,.97,(1,2,3))
    elif n==63:
        import pane12
        stamp=pane12.pane(f-.54)
        ox,oy=stamp['frame'][:2]
        X=522+1.56*g+.82*(ox-221);Y=399-.79*d+.53*(oy-66)
        fig(0,X,Y,425,(C,P,I,H),5-12*b)
        route(X-147,Y+99,X+221,Y-133,P,H,C)
        pinline(e,1418+.89*d,265-.36*g,367,-29,C,B,z)
        e.im('vii/register',282,861+.6*g,239,43,B,rot=-42)
    elif n==97:
        import wind11
        X,Y=wind11.xy(wind11.PRINT,f)
        fig(0,X,Y,626,(B,P,I,H),22-14*b,.89,(0,1,2,3))
        hinge(e,X-48,Y+128,P,H,357,-8)
        vane(e,z,1533+d,338-.4*g,411,-32,I,H,C,57)
    elif n in (128,1039):
        if n==128 and express.passage.DESIGN:return
        # On the extreme wide leave paper entirely bare above the cable.
        s=1 if n==128 else -1
        X=(1559 if s==1 else 458)+s*.62*d;Y=(525 if s==1 else 653)-.32*g
        fig(0 if s==1 else 10,X,Y,209,(B,C,C,B),-3 if s==1 else -10,.95)
        pinline(e,X-33,Y+68,259,-8*s,C,B,a,.83)
        filigree(e,f,x,y,432,C,B,.82,-23,.41)
    elif n==153:
        fig(1,809-1.25*d,314+.42*g,552,(B,C,C,B),23,.94)
        route(488-1.3*d,272,887-g,232,C,B,P)
        pinline(e,1530+g,872-.5*d,346,-5,C,B,z)
    elif n==168:
        X=1546-.93*d;Y=681+.25*g
        fig(1,X,Y,467,(B,I,P,H),-11*b)
        route(X-215,Y+164,X+228,Y-125,H,P,C)
        hinge(e,488+1.37*d,168,I,B,302,8)
    elif n==193:
        Y=744+.26*g
        fig(1,424+d*1.24,Y,561 if express.passage.DESIGN else 618,(C,H,P,H),-15,.41 if express.passage.DESIGN else .93,(1,2,3))
        pinline(e,1495-g,767-.54*d,359,11,B,H,a)
        filigree(e,f,x,y,712,B,H,.68,32,.42)
    elif n==221:
        X=482-1.38*g;Y=649-.17*d
        fig(1,X,Y,413,(B,H,I,P),-14*a)
        vane(e,z,1532-.82*d,388-.38*g,434,-15,B,P,H)
        route(1260+.4*g,824,1556+.76*d,745,H,P,C)
    elif n==240:
        # The first perforated document threads through today’s news.
        X=1592-1.66*d;Y=475+.42*g
        fig(2,X,Y,562,(B,P,H,I),74+9*a)
        tab(e,341+.94*d,821-.51*d,323,-24,C,P,H)
    elif n==265:
        X=535+1.3*d;Y=828-.54*d
        fig(2,X,Y,472,(C,P,B,H),-15-7*b)
        hinge(e,X-154,Y+78,B,I,288,-15)
        vane(e,z,1516-g,223,405,16,P,H,B,69)
    elif n==290:
        X=1521+.334*d;Y=854-1.19*d
        tab(e,X+84+g,Y+39,451,-7,B,P,H)
        fig(2,X,Y,452,(C,P,H,B),-21+12*b)
        import registration2
        if registration2.DETAIL:
            from dispatch6 import folio
            # The ticket rides the live right-hand flap. Leave its first
            # tooth overlapping the stamp so it appears crimped at the root.
            cx=X+238+.32*g;cy=Y+68-.12*g
            with mount(e,Link(cx,cy,-7,1)):
                e.box(0,3,238,103,B)
                e.box(0,-46,221,2,I)
                e.box(-115,0,3,98,H)
            folio(e,t,cx,cy,208,2,292,P,B,H,roll=-7,n=3)
        pinline(e,372-1.76*g,144,478,-8,C,B,a)
    elif n==316:
        X=1089+1.07*d;Y=780+g
        if express.passage.DESIGN:X-=184;Y+=8
        fig(3,X,Y,313 if express.passage.DESIGN else 482,(B,P,H,I),-7+68*b)
        vane(e,z,1364-.77*g,107,439,-4,H,P,B,48)
        route(257,803-.66*d,442+.62*d,839,P,H,B)
    elif n==351:
        # Sighted inside the empty plate as the printed belt runs past.
        pinline(e,508+g,698+.45*g,361,-6,H,P,a)
        hinge(e,1445-1.12*d,900,P,H,328,-9)
    elif n==379:
        X=1404-.69*g;Y=766+.45*d
        fig(3,960+d,824-.36*g,369,(P,B,C,I),-7+61*b)
        route(836+.59*d,948,1259-.46*g,703,B,C,P)
        vane(e,a,331-1.32*d,145,430,-5,B,I,P,79)
    elif n==414:
        # At F427 the star stays unmasked. The left rail is its witness.
        import instruments
        # Clear the left before the travelling star crosses the escapement.
        pull=instruments.fire(f,434.28,1.91)
        X=384-1.1*d-145*pull;Y=659-.23*g-397*pull
        fig(3,X,Y,339,(B,P,H,I),-11-89*a)
        pinline(e,X-41,Y+166,312,-5,B,I,z)
        route(1123-g,226-.16*d,1368-g*.5,129,B,C,P)
    elif n==443:
        X=376-.3*d;Y=329+.5*g
        fig(4,X,Y,511,('103d96','ffffd9',P,'8cd4ff'),-3-29*b,.94,(1,3))
        vane(e,z,1485-1.57*d,741+.59*g,517,-42,'fef5d8','00e6ff',B,80)
    elif n==464:
        X=489-1.35*d;Y=540+.28*g
        fig(4,X,Y,435,K,-11-27*b)
        route(X-211,Y+109,x-190,y-43,H,I,B)
        pinline(e,1371-d,256-.3*g,395,-9,P,H,z)
    elif n==503:
        X=1541-.7*d;Y=501-.43*g
        fig(4,X,Y,430,(B,P,H,C),-22*a,.99,(1,2,3))
        filigree(e,f,X,Y,413,P,H,.74,-35,.47)
        vane(e,z,354-1.39*g,672-.28*d,415,-28,P,H,B,61)
    elif n==527:
        X=1440-.73*d;Y=402+.322*g
        fig(4,X,Y,423,(C,B,P,H),13-17*b)
        route(X-164,Y+92,1717-g,608-.48*d,B,C,P)
        hinge(e,424+1.35*d,806,P,H,338,-10)
    elif n==557:
        X=1541-.8*d;Y=446-.18*g
        if not express.passage.DESIGN:filigree(e,f,X,Y,381,B,H,.93,-26,.47)
        if express.passage.DESIGN:tab(e,584-.87*d,389-.74*g,293,-13,B,P,H,4)
        else:tab(e,563-1.23*d,366-.87*g,409,-13,B,P,H,4)
        if not express.passage.DESIGN:vane(e,z,1423+.79*g,798+.21*d,401,19,B,H,C,51)
    elif n==592:
        # Pearl cut into two notched rows. It is already the mouth.
        X=430-1.51*d;Y=288+.38*g
        fig(5,X,Y,518,(B,C,C,B),3-.69*g/10,.94,(1,2,3))
        pinline(e,X+99,Y+102,295,-6,C,B,z)
        vane(e,a,1499+g,710-.56*d,368,0,P,H,C,59)
    elif n==613:
        X=487+1.33*d;Y=687-.43*d
        fig(5,X,Y,385,(B,C,P,H),-6+28*b,.99)
        route(X+93,Y+24,x-47,y+67,C,I,P)
        tab(e,1456-g,275+.26*d,354,-18,B,P,H,5)
        e.disk(x,y,232,B,stroke=2.24)
        e.disk(x,y,212,H,stroke=1.6)
    elif n==643:
        X=1514-.79*d;Y=816+.31*g
        if express.passage.DESIGN:X=1482-.51*d;Y=773+.21*g
        fig(5,X,Y-71,414,(B,I,P,H),8-27*b)
        pinline(e,332+g,184-.42*d,445,-8,H,I,z)
    elif n==668:
        X=552+.46*g;Y=794-.55*d
        fig(5,X,Y,525,(B,H,I,P),-6-23*a,.93,(1,2,3))
        vane(e,z,1428-.95*d,674+.63*g,394,-13,P,H,B,75)
        hinge(e,612+1.3*g,189,P,H,314,-13)
    elif n==687:
        # Here the ground and paths fall away. Small notches lead to a
        # quiet moth held at the intersection rather than a title card.
        X=633-.64*d;Y=366+.13*g
        fig(6,X,Y,395,(C,B,C,B),-9+6*b)
        route(X-142,Y+153,x-187,y-63,C,B,P,.7)
        pinline(e,1321+.43*d,747-.2*g,394,-7,C,B,b,.83)
    elif n==715:
        X=553-.69*d;Y=788-.37*d
        fig(6,X,Y,409,(C,P,H,I),-6-9*b)
        route(X-168,Y+112,720-.43*g,672-.45*d,P,I,B)
        filigree(e,f,1337+.61*d,329+.26*g,644,H,P,.72,-39,.32)
    elif n==744:
        X=1395-d;Y=312-.4*g
        fig(6,X,Y,475,(C,P,H,I),21-16*b)
        vane(e,a,1396+.79*g,914-.64*d,473,13,H,P,C)
    elif n==761:
        X=1528-.87*d;Y=725+.48*g
        fig(7,X,Y,558,(C,P,I,H),14-9*a)
        route(X-192,Y+153,X+119,Y-167,P,H,B)
        pinline(e,684-1.14*d,226-.33*d,462,-19,I,P,z)
    elif n==796:
        X=424+.82*d;Y=537-.59*d
        fig(7,X,Y,671,(C,P,B,H),-21+17*b)
        vane(e,z,1396+.77*g,817-.17*d,560,-46,P,B,H,86)
        hinge(e,X-11,Y+231,B,P,398,-25)
    elif n==819:
        X=395+1.36*g;Y=605-.37*d
        fig(7,X,Y,583,(C,I,P,H),-10*a,.94)
        hinge(e,681+.56*d,798-.27*g,H,P,391,-9)
        route(273+.44*g,293,789+.75*d,157,P,H,B)
    elif n==835:
        X=641-.68*d;Y=400-.24*g
        fig(8,X,Y,514,(B,P,H,I),-13+9*b)
        if not express.passage.DESIGN:vane(e,a,1496+g,689-.39*d,496,-18,H,B,C,65)
    elif n==864:
        X=1521+.67*g;Y=345-.93*d
        # A rim carried by the counterweight rather than a second crown.
        filigree(e,f,X+73,Y+43,376,H,I,.83,-49,.327)
        bolt(e,X+153,Y+21,24,H,B)
        route(X-115,Y+134,X+263,Y+82,H,P,B)
        pinline(e,365-1.21*d,478+.58*g,377,-18,H,P,a)
    elif n==894:
        # No new colour change inside the lion until the light breaks.
        X=418-1.28*d;Y=806+.64*g
        fig(8,X,Y,477,(B,B,H,B),6-.55*g/6)
        hinge(e,X+213,Y-54,B,P,327,-8)
        vane(e,z,1481-.66*g,726-.6*d,539,-31,B,H,C,69)
    elif n==908:
        X=398+.67*g;Y=476-.43*d
        fig(9,X,Y,415,(B,P,H,I),11-27*a)
        filigree(e,f,X,Y,465,H,P,.86,-52,.53)
        pinline(e,1528-.59*d,281-.17*g,365,-15,B,C,a)
    elif n==945:
        X=1415+.67*d;Y=247+.31*g
        if express.passage.JOIN:
            from continuity3 import jewel
            X,Y,w9,turn9=jewel(n,f)
            fig(9,X,Y,w9,(C,H,P,H),turn9)
            vane(e,a,1517+.093*d,269+.19*g,332,-18,P,H,B,62)
        else:
            fig(9,X,Y,463,(C,H,P,H),-16+26*b)
            vane(e,a,X+98,Y+89,341,-18,P,H,B,62)
        tab(e,433-.92*d,302+.61*d,353,-13,B,P,H,9)
        route(316-g,801,619-d,786+.14*d,H,P,B)
    elif n==970:
        X=528+1.44*d;Y=797-.43*d
        if express.passage.JOIN:
            from continuity3 import jewel
            X,Y,w9,turn9=jewel(n,f)
            fig(9,X,Y,w9,(C,P,I,H),turn9,.94,(1,2,3))
        else:fig(9,X,Y,646,(C,P,I,H),-13-56*b,.94,(1,2,3))
        filigree(e,f,1375+.4*g,324+.26*d,591,H,P,.94,-37,.36)
        hinge(e,1491+g,311+.42*d,P,H,338,-37)
    elif n==982:
        X=402+.58*d;Y=560-.31*g
        fig(10,X,Y,473,(B,I,P,H),-4-9*a)
        pinline(e,1143-.73*d,177-.36*g,391,0,B,C,z)
        route(517-g,344,894+.46*d,305,B,H,P)
    elif n==1012:
        X=1490-.78*d;Y=697-.25*g
        fig(10,X,Y,697,(B,H,P,I),7-23*a)
        vane(e,z,359+.78*d,358-.7*d,475,-22,H,I,C,75)
    elif n==1056:
        X=448-.84*d;Y=401+.23*g
        fig(11,X,Y,377 if express.passage.DESIGN else 523,(B,P,I,H),14+51*b,.81 if express.passage.DESIGN else 1.)
        route(X+44,Y+128,x-153,y+116,H,I,C)
        if not express.passage.DESIGN:vane(e,a,1522-.88*g,244+.37*d,477,-21,P,H,C,64)
    elif n==1093:
        # Return by two routes. Marks disappear into the iris instead of
        # regenerating in a new compositing space on the final cut.
        q=express.tide(u,'drop');gain=1.-step(u,.592,1.01)
        for k in range(6):
            v=f-n-k*1.37
            if v<0:continue
            R=exp(-v*.096)
            ax=x+(-1 if k%2 else 1)*(297+R*669)
            ay=y+(-1 if k%2 else 1)*(197-R*498)
            m=1+k*2
            fig(m,ax,ay,182+R*138,inks(swatches.POINTS[m])[2:3]+(P,inks(swatches.POINTS[m])[4],H),(-1)**k*R*49,gain*step(v,0,4))
        pinline(e,585+.94*g,277+.21*g,391,-13,H,I,z)
        filigree(e,f,x,y,714,I,P,.87,-21,.38)
    elif n==1126:
        # The 12 coloured cancellation plates now replace the 12 flat marks
        # on the crown itself. A single rail finishes the drawing.
        u0=step(f,1126,1149)
        pinline(e,748-377*(1-u0),979,297,0,B,'c21f52',u0,.83)
    import vignettes2
    vignettes2.etching(e,n,f,x,y,a,b,d,g)
    e.reset()
def proof(e,j,xx,yy,b,p,g):
    if not CHASE*DRESS:
        e.disk(xx,yy,44,b)
        e.disk(xx,yy,42,p,stroke=1.69)
        e.im('mark'+str(j),xx,yy,31,col=g if j==11 else p,rot=j*14-75)
        return
    _,_,c,h,i,_=inks(swatches.POINTS[j])
    import registration2
    if registration2.DETAIL:
        import vignettes2
        return vignettes2.proof(e,j,xx,yy,b,p,g,c,i,h)
    z=step(e.f-j*.61,1133,1148)
    d=63.-7.*z
    e.disk(xx,yy,d+6,b)
    e.disk(xx,yy,d+3,p,stroke=1.65)
    e.disk(xx,yy,d-2,c,stroke=1.52)
    die(e,j,xx,yy,d*.877,(c,p,c,'c21f52'),15*(1-z)+j-6,1.)
    e.disk(xx+.51*d,yy,6,c)
    e.disk(xx-.51*d,yy,6,p)

def spectrum(e,x,y):
    # A glowing bulb hands a volumetric corolla to the next shot. The
    # broken section of a filament remains visible across the mounting hole.
    if not rail.DETAIL*DRESS or e.f>=207:return
    z=express.tide((e.f-184)/23.,'beam')
    a=(1.-step(e.f,199.,207.))*step(e.f,180.,187.)
    X=1224+394*(z-.341)
    Y=469-534*(z-.341)
    with mount(e,Link(X,Y,-13.+5.*z,1.)):
        e.disk(0,0,923,'0754bd',h=646,stroke=2.71,alpha=.877*a)
        e.disk(0,0,943,'124686',h=647,stroke=1.39,alpha=.647*a)
        e.path(-533,104,494,-132,3.71,'16439c',alpha=.86*a)
        e.im('chase/01_1',0,0,1066,809,'03478a',rot=-7,alpha=.976*a)
        e.im('chase/01_2',-14+62*z,2,1066,809,'fffdf4',rot=-7,alpha=.98*a)
        e.im('chase/01_3',-21+87*z,6,1066,809,'0e2068',rot=-7,alpha=.95*a)
        for j in range(6):
            q=-217+75*j
            e.box(q,159-q*.257,13,99 if j==0 else 66,'0e4391',rot=-9,alpha=a)
        e.im('vii/edge',59,241,669,46,'004695',alpha=.983*a)
        e.disk(339,-122,146,'123c81',stroke=3,alpha=a)
        sparkle(e,339,-122,97,'fffed4',alpha=a)
