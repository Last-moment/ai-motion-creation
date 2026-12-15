"""VII-R3   Addressing the margin
Specific vector devices. Coordinates in one 1920 x 1080 exposure. These
devices live in the existing scene graph; they are not an extra HUD layer.
"""
from math import sin,cos,radians,hypot,atan2,degrees,pi
from score import carry
from nulls import clamp
from dispatch6 import *
from optical import pr
from tide7 import azimuth,pin,el
from fieldwork import icon
from register3 import MAG
import passage
def rise(v):return carry(v,MAG['catch'])
def lift(v):return carry(v,MAG['lead'])
def line(e,x,y,u,v,w,color,op=1.):
    if abs(u-x)+abs(v-y)<.03:return
    e.path(x,y,u,v,w,color,alpha=op)
def punch(e,x,y,r,w,stage,ink,sky,hi,j,bright=True):
    if stage<.001:return
    d=w*(.7+.3*lift(stage))
    with mount(e,Link(x,y,r,d/100.)):
        e.disk(0,0,106,sky,alpha=stage)
        e.disk(0,0,101,ink,stroke=2.58,alpha=stage)
        e.disk(0,0,88,ink,stroke=1.59,alpha=.71*stage)
        icon(e,j,0,0,69.,stage,ink,hi,0.,stage,.39)
        if bright:
            e.box(0,-48,24,5.1,hi,alpha=stage)
            e.disk(45,12,9.8,hi,alpha=stage)

def arc(e,x,y,r,d,lo,hi,angle,col,w,op=1.,parts=23):
    if abs(lo-hi)<.73:return
    with mount(e,Link(x,y,angle,1)):
        p=None
        for i in range(parts+1):
            t=radians(lo+(hi-lo)*i/parts)
            q=(r*cos(t),d*sin(t))
            if p:line(e,*p,*q,w,col,op)
            p=q

def longitude(e,t,x,y,dx):
    # A horizon cut from two stocks. Beyond its end only the carrier and
    # a single address survive. The large field above the cable stays blank.
    f=e.f
    # The terminator rides behind the same stellar path. Its last
    # 187 pixels of drift continue after the swallow's steep approach.
    from arc7 import horizon
    a=horizon(f)
    # The plate is wider than the page. Only a crescent at left is inked.
    e.disk(-148,1119,1961,SOOT)
    e.cut(-148,1119,1937,kind=2)
    e.im('cirrus',-371+.61*a,883,2076,1349,SOOT,KOBE,rot=-14,contrast=1.67,dots=5.3,amt=.58)
    e.im('sines',-126,668,1902,519,ACID,rot=-14,alpha=.53)
    e.uncut()
    # Trim the image at the terminator: restore a clean east sky.
    e.box(max(a,0)+1504,540,3008,1884,VELLUM)
    # Preserve a curved sample of air just below the horizon.
    if a>-8:
        with mount(e,Link(a,647,0,1.)):
            e.box(-5,63,9.,756.,KOBE)
            e.box(-18,63,2.,756.,VELLUM)
            e.box(-29,163,8.,148.,ACID)
            for j in range(13):
                dy=j*41.-187
                e.box(-5,dy,10.,6.,VELLUM)
            pr(e,'ruler2',24,111,573,KOBE,21,90)
            txt(e,'ground',74,167,330,SOOT,16,90,True)
    p=rise((f-126)/8.)
    x1,y1=a,828.-a*.257
    X=1892.
    Y=828.-.257*X
    line(e,x1,y1,X,Y,1.45,KOBE,.91)
    # Three short leading hairs belong to the travelling meridian, not
    # a flash on the entire page. The long empty line stays unbroken.
    import math
    for j in range(3):
        k=carry(f-j*.83,((126,-395.,131.),(128,-94.,155.),(131,286.,95.),
            (135,475.,25.),(139,561.,31.),(143,838.,114.),(146,1379.,220.),(151,2486.,174.)))
        tail=146.+198.*(1.-rise((f-131.)/6.9))+177.*rise((f-142.)/5.)
        v=827.-k*.257-j*13.4
        if k>0 and k-tail<1930:
            c=ACID if j==1 else KOBE
            line(e,k-tail,v+.257*tail,k,v,(4.4 if j!=1 else 9.2),c,.92)
            e.box(k,v,13.,11.,c,rot=31.,alpha=.84)
    # Three very different lengths, one axis.
    arc(e,602,799,1145,246,201,328+p*16,-14,KOBE,1.49,.72,51)
    arc(e,602,799,1175,263,250,275+p*52,-14,KOBE,1.65,.68,29)
    for j in range(28):
        pos=a+85+j*42
        if pos>1853 or abs(x-pos)<95:continue
        ht=18.8 if j%5==0 else 5.2
        h=828.-pos*.257
        e.box(pos,h-ht*.5,2.,ht,SOOT,rot=-14,alpha=.87)
        if j%5==0:e.disk(pos,h-ht-10.,5.1,KOBE)
    for j in (0,1,2):
        u=rise((f-126-j*.72)/6.7)
        if u<.012:continue
        v=a-32-(2-j)*46.
        e.disk(v-6,139,39.8,KOBE,stroke=1.63,alpha=u)
        e.im('swift',v-6,139,31.,21.,SOOT,rot=-3-13*j,alpha=u)
    # Notes turn the lower rail into a scale, never a subtitle from chapter V.
    txt(e,'glide',737,898,392,SOOT,38,minor=True)
    line(e,537,859,942,859,1.62,KOBE)
    pr(e,'vernier',739,954,392,KOBE,19)
    azimuth(e,t,137,1328,728,-14.4,.682,SOOT,KOBE,2.13)
    pin(e,1153,765,KOBE,ACID,.59)
    # A small ellipse ahead of the carrier is allowed to outrun it.
    i=carry(f,((122,-171,-12),(128,-10,51),(134,126,6),(140,178,17),(144,339,55),(152,512,9)))
    e.disk(x+i*.32,y-i*.083,386,KOBE,h=137,stroke=1.59,rot=-14.4)
    el(e,'sky_air',x,y,293,KOBE,r=18+.87*t,alpha=.66)
    # The fast centre is printed with a shorter shutter than its ring.
    # Extra cyan threads follow the actual flight vector; no baked trail.
    if 137.<f<152.:
        from arc7 import FAR,xy
        pulse=clamp((f-137.)/4.)*clamp((152.-f)/4.)
        cx,cy=xy(FAR,round(f)+(f-round(f))*(1.-.726*pulse))
        for j in range(2):
            xx,yy=xy(FAR,f-1.6-j*.68)
            k,m=xy(FAR,f-.43-j*.12)
            line(e,xx,yy+13.-18.*j,k,m+13.-18.*j,3.2 if j else 1.85,
                 ACID if j else KOBE,(.82 if j else .76)*pulse)
    else:cx,cy=x,y
    e.disk(cx,cy,124,VELLUM)
    e.disk(cx,cy,117,SOOT,stroke=2.1)
    e.disk(cx,cy,99,KOBE,stroke=1.47)
    paper.swift(e,t,cx,cy,77,-16,37,8,INKSET)
    e.path(x+59,y-15,x+88,y-22,3.12,KOBE)
    e.disk(x+85,y-22,9,ACID)

def beak(e,t,a,b):
    f=e.f
    # Constellation inscribed on the dotted line beyond the tip of the beak.
    # At the edge of the clear burnt circle one metal point becomes the filament.
    for j,key in enumerate((1,0,2,3)):
        v=lift((f-153-1.02*j)/6.1);q=rise((f-163.8-.44*j)/6.2)
        x=1514+j*83-(1-v)*83+31*q
        y=b+31+38*(1-v)-171*q
        line(e,x-31,y-8,x+31,y-8,1.64,KOBE,v)
        punch(e,x,y,0,58-j*2.5,v*(1.-q),SOOT,VELLUM,KOBE,key,j==0)
    # The registration point lives on the head's drawn ink, upstream of the flash.
    q=rise((f-157.)/7.1)
    line(e,a+98,b+47,a+155+221*q,b+47,1.8,KOBE)
    e.disk(a+155+221*q,b+47,12,KOBE)
def bulb(e,t,x,y,s):
    f=e.f
    # Cold-white index scales slip onto the sample at left. A lone emissive
    # pin rides the tip of the petal. Its source line continues into the lamp.
    for j,key in enumerate((1,2,3)):
        v=rise((f-169-.91*j)/6.)
        if v<.01:continue
        X=134+j*78;Y=772-103*(1.-v)
        e.box(X,Y,69,68,SOOT,alpha=.78*v)
        e.box(X,Y+34,68,2.3,ACID,alpha=v)
        icon(e,key,X,Y,58,v,VELLUM,ACID,0.,v,.41)
    r=-.84-.52*lift((f-167.)/11.)
    dx=x+cos(r)*s*1.31;dy=y+sin(r)*s*1.29
    v=lift((f-166.7)/7.6)*(1.-rise((f-183.)/7.5))
    if v>.003:
        line(e,dx+14,dy-11,dx+99,dy-96,1.8,VELLUM,v)
        line(e,dx+99,dy-96,dx+223,dy-96,1.8,VELLUM,v)
        e.disk(dx,dy,51,'06122b',alpha=v)
        e.disk(dx,dy,49,ACID,stroke=2.9,alpha=v)
        e.disk(dx,dy,13,VELLUM,alpha=v)
        pr(e,'ruler2',dx+147,dy-104,103,ACID,13,alpha=v)
    # An etched filament without stray wording from chapter V.
    with mount(e,Link(1507,920,0,1.)):
        line(e,-167,0,178,0,1.73,VELLUM)
        for k in range(15):
            X=-141+21*k;h=6.+(12 if k%5==0 else 0.)
            e.box(X,h*.5+4,2.56,h,ACID,alpha=.78)
        e.box(-123+243*lift((f-171.)/12.),-6,16,9,ACID)
        pr(e,'etch1',-204,0,35,VELLUM)
def strip(e,t,n,ink,paper,accent):
    # Six teeth have their own rail *along* the ribbon. The unprinted centre
    # is never a target. No little panel floating in the lower left margin.
    f=e.f
    if n==379:
        for j,k in enumerate((4,5,6,7,0,1)):
            arrival=rise((f-380.6-j*1.14)/5.9)
            slide=rise((f-399.9-j*.83)/6.49)
            peel=rise((f-408.5-j*.23)/5.72)
            a=arrival*(1.-peel)
            if a<.009:continue
            X=185.+77.*j-156*(1-arrival)-46*slide
            Y=577+31*(1.-arrival)-61*slide+44.*slide*max(0,j-3)
            punch(e,X,Y,-14*(1.-arrival),61,a,ink,paper,accent,k,j<2)
            if j<3:line(e,X,Y-32,X,536-98*slide,1.59,ink,a)
    else:
        for j,k in enumerate((6,7,1,0,8)):
            arrival=rise((f-412.-.87*j)/5.3)
            depart=rise((f-431.2-.43*j)/7.)
            u=arrival*(1.-depart)
            if u<.008:continue
            X=1765.-j*76+142*(1-arrival)+204*depart
            Y=228.-25.*j-32*(1-arrival)-91*depart
            punch(e,X,Y,-18,56+j*1.1,u,ink,paper,accent,k,j==1)
            if j==0:line(e,X+27,Y+12,X+86,Y+39,2.2,ink,u)
def lion(e,t):
    # Three high-contrast stamps in decreasing size follow the line of the mane.
    for j,k in enumerate((15,14,16)):
        s=e.f-818.8-j*.91
        u=lift(s/6.6)
        v=rise((s-10.)/5.)
        x=151.+111*j-94*(1.-u)+71*v
        y=943-56*j+42*(1.-u)-129*v
        if u>.005:
            punch(e,x,y,-27,100-j*15,u*(1.-v),SOOT,ACID,'f5eea1',k,j==0)
            line(e,x+23,y+44,x+79,y+16,1.42,ACID,u*(1.-v))

def address(e,t,b,p,c,g,x,y,s,k,deep,dark):
    """A letter with two printed faces on one hinge. Correspondent and reply
    share the same address; the opposite quadrant is a continuous shell."""
    f=e.f
    x0=carry(f,((550,-481,6),(557,-33,152),(560,271,40),(564,302,1),
                 (578,311,1),(584,319,4),(589,499,86),(596,1366,92)))
    lift0=rise((f-567.8)/6.54)
    turn=rise((f-569.4)/7.41)
    # Clipped receipt. Spine lies to the left of the innermost locator.
    with mount(e,Link(x0,225.,0,1.)):
        e.box(0,0,493,274,deep)
        e.box(-221,0,3.,259,'729eff')
        e.box(-237,0,2.,246,'fae6b7')
        for j in range(8):
            e.disk(-229,-112+j*32,6.8,VELLUM)
        e.box(10,-72,423,1.92,'96befe')
        el(e,'spec',14,-104,354,'d0dffe',31)
        # One slip passes *behind* a second slip. Only the edge is bright.
        e.cut(9,-9,443,121)
        txt(e,'you',9+.019*k,-14-151*lift0,361,VELLUM,56,minor=True)
        e.box(9,133.-150*lift0,444,140,'fff6df')
        e.box(9,62.-147*lift0,444,5.,'f7c559')
        txt(e,'thank',6,-11.+134*(1.-lift0),294,deep,71)
        e.uncut()
        el(e,'ibis',-12,95,337,VELLUM,29)
        runner(e,t,568,-163,63,136,63,VELLUM,'ecbc46',1.27,.76)
        # Hanging corner; the clear edge keeps the paper joined to the rail.
        e.path(229,132,229,222,1.83,deep)
        e.path(229,220,114,220,2.05,deep)
        e.disk(112,220,17,deep)
        e.disk(112,220,8,VELLUM)
        pin(e,186,106,'eef6ff','f7cb64',.68)
    # Re-aim the old chapter scale on the tape. The card moved first.
    X=x0-28;Y=931+.078*k
    e.box(X-17,Y-3,455,99,deep)
    mill(e,t,4,X-17,Y+12,387,'eef6ff','a3c8ff',571)
    folio(e,t,X-116,804+53*(1.-turn),181,4,566,deep,'fff7d9','f4bf54',n=3)
    # A single minute registration star follows the lower lip and is allowed
    # to drift after the pearl has touched its seat.
    a=rise((f-565.)/7.7)*(1.-rise((f-581.4)/8.1))
    if a>.004:
        r=(s*.63+23.)/max(1.,s)
        u=x+s*r*.881;v=y+s*r*.483
        line(e,u,v,u+187*a,v+69*a,1.59,deep,a)
        e.disk(u,v,14,'ffee9e',alpha=a)
        e.disk(u,v,29,deep,stroke=1.76,alpha=a)
        e.disk(u+187*a,v+69*a,9,deep,alpha=a)
def driveby(e,f,x,y,ink,paper,hot):
    # Curved departure ticks, fixed to the projection rather than the page.
    u=lift((f-1062.)/9.45)*(1-rise((f-1080.)/8.5))
    if u<.005:return
    with mount(e,Link(x,y,-15,1.)):
        for j in range(24):
            q=radians(207.+1.79*j)
            X,Y=737*cos(q),359*sin(q)
            c=hot if j in (4,5,6) else paper
            a=4 if j%4 else 18
            line(e,X,Y,X+a*cos(q),Y+a*sin(q),1.93,c,.869*u)
            if j%8==0:
                e.disk(X+28*cos(q),Y+28*sin(q),11.7,hot,alpha=u)
        q=radians(207.+41.*rise((f-1063.44)/16.59))
        X,Y=737*cos(q),359*sin(q)
        e.disk(X,Y,42,ink,alpha=u);e.disk(X,Y,39,hot,stroke=2.74,alpha=u)
        e.im('swift',X,Y,29,19,paper,rot=21,alpha=u)
