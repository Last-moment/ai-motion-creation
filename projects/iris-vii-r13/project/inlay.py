"""Sighting lines, etched charts and groups set by chapter.
Positions borrow the same scale and spacing as the original IRIS IV plates.
The transparent drawing goes behind the image; the labels arrive afterwards.
"""
from binding import *
def rangefinder(e,t,x,y,r,p,g,z=0,alpha=1):
    if rail.DETAIL<.001:return
    dx,dy=trail(t-1.75,4.18)
    litho(e,'escapement',x+dx*.163,y+dy*.102,r*2.39,p,z-t*.038,alpha)
    for j in (29,135,198,297):
        a,b=vec(x,y,r*1.17,j+z)
        u,v=vec(x,y,r*1.28,j+z)
        e.path(a,b,u,v,1.4,g,alpha=alpha)
        e.disk(u,v,11,g,stroke=1.02,alpha=alpha)
def musicgrid(e,t,x,y,w,ink,g,ang=0.,a=.6):
    if rail.DETAIL<=.001:return
    du,dv=trail(t-1.82,4.2)
    litho(e,'chartsIV',x+du*.23,y+dv*.23,w,ink,ang,a)
    litho(e,'globeIV',x,y,w*.768,g,ang-9.+t*.026,a*.91)
def settype(e,t,n):
    if n in range(0,1170):return
    if (464<=n<1039 or n==1056) or n in (0,22,97,168,193,221,240,265,290,316,351,379,414,443):return
    # Short shots with full-field effects share only a clean registration.
    if rail.DETAIL<.001:return
    e.reset()
    dx,dy=trail(t-1.72*rail.TRAIL,3.73)
    c=VELLUM;p=SOOT;g=ACID
    if n==0:
        grad(e,949+.14*dx,100,651,c,0.,.79)
        micro(e,0,1666,917,216,c,None,0.,.96)
        litho(e,'punches',917+.18*dx,983,558,g)
    elif n==22:
        litho(e,'nameIV',543+.06*dx,164,618,VELLUM)
        grad(e,465+.09*dx,793,492,VELLUM,0,.93)
    elif n==43:
        grad(e,1221+.141*dx,94,931,VELLUM,-6)
        litho(e,'micro0',1645+.14*dx,932+.21*dy,286,g,-9)
    elif n==63:
        # Two parallel dials and small enclosed vanes, on the IV pitch.
        litho(e,'measureIV',380+.19*dx,538,402,c)
        litho(e,'punches',973,168,533,c,0,.91)
    elif n==97:
        grad(e,1388+.23*dx,88,754,ACID,-2.,.83)
        micro(e,0,1578+.05*dx,229,254,VELLUM,SOOT,-9.)
    elif n==128:
        grad(e,917+.18*dx,145,627,p,0,.86)
        micro(e,0,1651,938,273,p)
    elif n==153:
        litho(e,'punches',996+.18*dx,1032,544,g)
        grad(e,1438+.06*dx,118,604,p,0,.84)
    elif n==168:
        litho(e,'chip1',1456+.148*dx,951+.155*dy,440,p)
        grad(e,456+.23*dx,114,682,c,0,.93)
    elif n==193:
        # The accordion label has the same colour as the adjoining box.
        litho(e,'measureIV',415+.08*dx,198,407,p,-7,.97)
    elif n==221:
        group(e,t,3,1823,559,69,105,c,p,3,1.94,enter=215)
        grad(e,488+.11*dx,592,564,c,-8,.89)
        litho(e,'chip1',1546,129,465,g)
    elif n==240:
        # A newspaper already has multiple levels. Only the edge gets ink.
        litho(e,'punches',47,518+dy*.38,722,c,-90.)
    elif n==265:
        micro(e,2,216+.18*dx,127,266,c,p,-5.)
    elif n==290:
        litho(e,'vert2',210,525+.19*dy,52,c,h=434)
    elif n==316:
        litho(e,'punches',833+.138*dx,1025,944,c)
        grad(e,1588+.12*dx,153,505,g)
    elif n==351:
        micro(e,3,1538+.071*dx,124,269,p,VELLUM,-8)
        litho(e,'measureIV',475,848+.22*dy,514,c,-7.)
    elif n==379:
        group(e,t,0,1815,476,68,107,p,c,3,2.11,enter=377)
    elif n==414:
        micro(e,3,1546+.14*dx,148,237,c,p)
        grad(e,712+.1*dx,955,878,c)
    elif n==443:
        litho(e,'punches',1404+dx*.14,85,774,c)
        micro(e,4,1654,718+.2*dy,228,c,p)
    elif n==464:
        grad(e,402,231,427,g)
        grad(e,1518,842,427,g,180)
        litho(e,'punches',510+.09*dx,914,462,c)
        micro(e,4,1546,939,218,c,p)
    elif n==503:
        micro(e,4,1667,134+.13*dy,236,c,p)
        litho(e,'punches',508+.2*dx,957+.17*dy,756,c)
    elif n==527:
        grad(e,466+.089*dx,96,642,SOOT,-5)
        group(e,t,2,1820,547,59,91,c,p,4,2.23,enter=521)
    elif n==557:
        # Keep the hand, salutation and trailing letters uncovered.
        grad(e,965+.11*dx,63,719,c,0,.86)
        group(e,t,1,107,423,64,80,VELLUM,SOOT,3,2.05,enter=552)
        micro(e,4,1624,139,248,VELLUM,SOOT)
    elif n==592:
        litho(e,'punches',494+.22*dx,60,721,c)
        litho(e,'measureIV',1446+.12*dx,1029,746,ACID)
    elif n==613:
        grad(e,1007+.17*dx,42,687,c)
        litho(e,'punches',543+.134*dx,1035,752,c)
    elif n==643:
        grad(e,676+.13*dx,99,799,c)
        micro(e,5,1437,901,261,c,p)
    elif n==668:
        grad(e,753+.168*dx,98,556,VELLUM)
        micro(e,5,286,930,254,c,p)
    elif n==687:
        grad(e,1060+.177*dx,79,864,c)
        litho(e,'micro6',310,105,273,c)
        group(e,t,1,112,716,60,92,c,p,4,1.91,enter=683)
    elif n==715:
        grad(e,375+.157*dx,338,530,p)
        litho(e,'measureIV',441+.29*dx,1001,632,KOBE)
    elif n==744:
        micro(e,6,218,927+.09*dy,261,c,p)
        litho(e,'punches',1507+.069*dx,975,608,c)
    elif n==761:
        grad(e,559+.13*dx,93,809,ACID)
        micro(e,7,1423,133,246,c,p)
    elif n==796:
        litho(e,'chip7',402,111,434,p)
        litho(e,'vernier',999+.21*dx,112,566,p)
    elif n==819:
        litho(e,'punches',1468+.101*dx,106,626,c,-4)
    elif n==835:
        micro(e,8,193,134,254,c,p)
        grad(e,1124+.21*dx,943,597,p,-8,.87)
    elif n==864:
        grad(e,516+.21*dx,115,729,p,-8,.92)
        group(e,t,2,1829,889,68,93,c,p,3,2.1,enter=862)
    elif n==894:
        grad(e,528+.094*dx,82,752,p)
    elif n==908:
        litho(e,'chip9',448,101,402,c)
        group(e,t,1,1818,624,64,92,c,p,4,1.67,enter=907)
    elif n==945:
        micro(e,9,1578+.075*dx,162,242,c,p,-9)
        litho(e,'measureIV',403+.17*dx,983,603,c)
    elif n==970:
        litho(e,'punches',506,135,712,c)
    elif n==982:
        grad(e,754+.09*dx,86,736,c)
        micro(e,0,269,918,248,c,p)
        litho(e,'punches',1503+.18*dx,991,693,c)
    elif n==1012:
        grad(e,1267+.18*dx,957,559,p)
        litho(e,'chip10',513,104,468,p)
    elif n==1039:
        micro(e,0,301,944,229,c)
        grad(e,1203+.07*dx,951,606,c)
    elif n==1056:
        litho(e,'punches',973+.18*dx,996,517,VELLUM)
