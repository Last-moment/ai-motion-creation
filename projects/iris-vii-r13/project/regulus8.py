"""REGULUS / IX. The two brow ornaments, the engraved seal, and a
travelling airmail stub. Local geometry, no edit-time overlays baked into art.
t is a continuous camera sample, not the index of the post-processing frame.
"""
from math import sin,cos,pi,radians,atan2,atan,hypot,degrees,exp
from nulls import Link,mount
from station import sparkle,vec
from score import carry
from hand6 import step
GOLD='ffc451';FOIL='ffec9b';PAPER='fff2bc';JADE='70ffdd';TEAL='08453f'
INK='160e28';SHADOW='130f23';RED='b50425';CREST='e41620';EMBER='e1682f'
def window(f,a,b,c,d):return step(f,a,b)*(1.-step(f,c,d))
def die(e,name,x,y,w,c,r=0.,op=1.,h=None):
    e.im('leo/'+name,x,y,w,h,c,rot=r,alpha=op)
def wire(e,a,b,w,c,amount):
    if amount>.005 and hypot(b[0]-a[0],b[1]-a[1])>.24:e.path(*a,*b,w,c,alpha=amount)
def comet(e,x,y,w,c,a,spin=0.):
    e.box(x,y,w*.443,w*.443,c,rot=45+spin,alpha=a)
    sparkle(e,x,y,w*1.54,c,r=spin,alpha=a)
def number(e,value,x,y,width,c,op,count=3):
    # Readings refer to an actual pair of points on the screen.
    s=('%0'+str(count)+'d')%min(10**count-1,max(0,int(round(value))))
    for i,digit in enumerate(s):die(e,'n'+digit,x+(i-.5*(len(s)-1))*width,y,.86*width,c,op=op)
def arc(e,x,y,R,t1,t2,th,c,op,n,ratio=1.):
    if op<.008 or abs(t1-t2)<.01:return
    last=None
    for i in range(n+1):
        u=radians(t1+(t2-t1)*i/n)
        now=(x+R*cos(u),y+R*ratio*sin(u))
        if i:wire(e,last,now,th,c,op)
        last=now
def astrolabe(e,t,x,y,D):
    # On the reverse of the crane. The hand itself will mask every stroke.
    if D<32.:return
    k=window(t,841.,847.,896.,905.)
    take=step(t,856.9,868.2)
    if k<=.001:return
    radius=.639*D
    w=carry(t,((837,-162.,0.),(842,-105.,22.),(846,-37.,9.2),
        (853,-6.,1.71),(857,-1.,1.46),(860,32.,22.),(863,133.,31.),
        (872,245.,4.7),(889,276.,.73),(902,324.,7.2)))
    z=radius/235.
    with mount(e,Link(x,y,0.,z)):
        die(e,'face',0,0,485+24*(1.-step(t,842,848)),TEAL,-w*.48,.82*k)
        for j,(a,size) in enumerate([(186.,54.),(246.,32.),(18.,53.),(91.,31.)]):
            enter=step(t-.75*j,840.,845.)
            R=247.+35.*(1.-enter)+take*(12.+j*6.)
            b=a+w*(.88 if j%2==0 else -.381)
            p=vec(0.,0.,R,b)
            arc(e,0,0,R,b,b+size*enter,2.28 if j%2 else 4.1,TEAL if j%2 else RED,k,15)
            arc(e,0,0,R+4.7,b,b+size*enter*.74,1.2,PAPER,.87*k,11)
            e.disk(*p,10,PAPER,alpha=k)
            e.box(*p,7,7,RED,rot=b+45.,alpha=k)
            for h in range(1,6):
                a0=b+size*enter*h/5.
                wire(e,vec(0.,0.,R+9,a0),vec(0.,0.,R+11+(7 if h==5 else 3),a0),1.95,TEAL,k)
        # Axis pin follows the projected beak. Notches settle separately.
        angle=carry(t,((839,-212.,0.),(846,-147.,4.),(853,-133.,1.),(857,-132.,.3),
                       (867,-99.,6.),(882,-65.,.9),(899,-43.,3.)))
        with mount(e,Link(*vec(0,0,258.,angle),angle+90,1.)):
            radius=81.-14.*take
            e.box(2,2,radius+6,25.,SHADOW,alpha=k)
            e.box(0,0,radius,23.,CREST,alpha=k)
            die(e,'marked' if t<858 else 'soar',0,0,radius-10,PAPER,op=k)
            for s in (-1,1):
                e.box(s*(radius*.5+10),0,3,17.,TEAL,alpha=k)
                e.disk(s*(radius*.5+18),0,5,TEAL,alpha=k)
        v=window(t,844,849,863,871)
        if v>.005:
            with mount(e,Link(0,0,16.-.52*w,1.)):
                wire(e,(236,0),(286,0),1.8,TEAL,v)
                e.box(289,0,9,9,TEAL,rot=45,alpha=v)
                number(e,D,270,-13.,10.,TEAL,v)
                for j in range(4):e.box(253+j*8,7,3,5.+j*1.75,TEAL,alpha=v)
def guard(e,t,near,far,west):
    # No measuring marks or alignment guides on fur. Only the small
    # pendant between the brows catches light as the guard turns.
    dx,dy=far[0]-near[0],far[1]-near[1]
    length=hypot(dx,dy)
    C=((near[0]+far[0])*.5,(near[1]+far[1])*.5)
    if length<28 or C[0]<-150 or C[0]>2040 or C[1]>1190:return
    phase=window(t,826.9,831.4,862.25,866.1) if west else window(t,805.1,813.7,836.3,842.)
    if phase<.008:return
    sign=1. if west else -1.
    bank=degrees(atan2(dy*sign,dx*sign))
    k=length/204.
    a=step(t,826.9 if west else 805.2,834.36 if west else 817.4)
    p=phase*(.75+.16*exp(-((t-(835.6 if west else 821.3))/3.2)**2))
    with mount(e,Link(*C,bank,k)):
        y=-85.-28.*(1.-a)
        die(e,'regent' if west else 'sun',0.,y,36. if west else 29.,GOLD,
            r=(1.-a)*(-12 if west else 58),op=phase)
        e.box(0.,y+22.,5.8,5.8,FOIL,rot=45.,alpha=p)
        for side in (-1.,1.):
            sz=(1.-a)*6.+3.
            e.disk(side*24.,y+3.,sz,GOLD,alpha=p)
            e.box(side*35.,y+7.,3.8,3.8,JADE,rot=45,alpha=p)
def dispatch(e,t,x,y,flap):
    # Perforated cloth, three registers printed at different times.
    # An oblique cancellation arrives after the stub and rotates once.
    forward=t+6.36*step(t,857.4,866.)
    g=window(forward,818.5,824.,869.,878.)
    if g<.003:return
    shift=lambda f:carry(f,((814.,483.,-22.),(819.,250.,-63.),(823.,61.,-26.),
        (827.,4.,-4.7),(832.,-4.,.64),(845.,0.,.04),(863.,1.,.24),
        (869.,28.,11.6),(874.,201.,61.),(879.,571.,47.)))
    h=shift(forward);st=shift(forward-1.62)
    phase=step(t,837.2,844.6);take=step(t,856.8,863.2)
    sig=window(forward,827.,834.,868.,877.)
    accent=FOIL if t<858 else JADE
    # The strip remains on the gate. Both fine lines go with the moving plate.
    X=209.-.76*h+7.5*phase-17.*take;Y=944.+.73*st+26.*take
    rot=-3.2+.059*(st-h)+1.6*phase-4.2*take
    with mount(e,Link(X,Y,rot,1.)):
        e.box(-8,6,263,86,TEAL,alpha=.9*g)
        e.box(0,0,261,86,INK,alpha=g)
        e.box(0,0,260,84,FOIL,alpha=g)
        e.box(0,0,256,80,INK,alpha=g)
        e.box(-92,0,65,73,FOIL,alpha=g)
        die(e,'regent',-92,-6,46,INK,op=g)
        die(e,'leo',-92,22,38,RED,op=g)
        for i in range(10):e.box(-54.,i*7.7-35,1.6,3.5,FOIL,alpha=g)
        die(e,'route',16,-18,118.,FOIL,op=g)
        e.box(38,0,166,1.26,FOIL,alpha=g)
        die(e,'west',12.5,17.,109,PAPER,op=.93*g)
        # Reading the true width of the fold in projection.
        number(e,flap,95,18.,11.6,accent,g)
        e.box(104,-18,34,23,RED,alpha=g)
        die(e,'reg',103,-18,18,PAPER,op=g)
        for i in range(22):
            u=-122+i*11.6
            a=window(forward-i*.127,820.,826.,869.,877.)
            e.box(u,-48-11.*(1.-a),7.2,3.85,GOLD if i%4 else JADE,alpha=g*a)
        for j in range(4):
            a=window(forward-j*.72,824.,830.,865.,871.)
            if a<.01:continue
            X0=j*55-97
            e.box(X0,55.,47.+j*1.1,1.46,FOIL,alpha=a*.75)
            e.disk(X0-23,55,4.25,JADE if j==int(1+phase+take) else GOLD,alpha=a)
    acc=step(t,823.,832.)
    # A smaller vermilion stamp swings in and follows the first.
    M=carry(t,((820,170.,-8.),(826,42.,-34.),(829,-9.,1.2),(835,0.,.25),
               (852,0.,0.),(859,-5.,-1.5),(865,-2.,.6),(869,2.,1.4),(880,85.,20.)))
    with mount(e,Link(410.-.61*st,925.+.68*shift(forward-3.14)+M,11.4+M*.47-9.*take,.969)):
        e.box(4,8,105,116,INK,alpha=acc*g)
        e.box(0,0,106,116,CREST,alpha=acc*g)
        e.box(0,0,96,106,PAPER,alpha=acc*g)
        e.box(0,0,90,100,RED,alpha=acc*g)
        for j in range(-4,5):
            for r in [-1.,1.]:
                e.disk(j*11.75,r*57.5,5.9,INK,alpha=acc*g)
                e.disk(r*52.,j*12.25,5.9,INK,alpha=acc*g)
        # The die rolls over at departure. The perforated paper stays rigid.
        roll=carry(t,((854,0.,0.),(856.2,.125,.122),(857.57,.513,.618),(858.9,.951,.078),(862,1.,0.)))
        die(e,'letter' if roll<.5 else 'flight',0,-11.-7.*sin(roll*pi),
            65.,PAPER,r=roll*-9.,op=acc*g,h=65.*max(.07,abs(cos(roll*pi))))
        e.box(0,33.,90,27.,PAPER,alpha=acc*g)
        die(e,'air' if t<857.95 else 'paper',0,32.,52.,RED,op=acc*g)
    if sig<.002:return
    # A cancellation ring stays attached to the film gate; its inner die
    # and its date slug have different delays. Never cover the eye itself.
    swing=carry(t,((820,175,0),(827,75.,-21.),(832,-7.,-2.),(837,0.,.63),
                    (857,3.,.07),(860,-2.,-1.1),(866,-4.,.6),(884,245.,30.)))
    with mount(e,Link(502.-.43*st,941.+.52*shift(forward-3.39)+swing+28.*take,6.1-.18*swing,1.)):
        e.disk(0.,0.,119.,INK,alpha=.91*sig)
        e.disk(0.,0.,115.,GOLD,stroke=2.02,alpha=sig)
        e.disk(0.,0.,101.,FOIL,stroke=1.2,alpha=sig*.84)
        die(e,'az',0.,0.,113.,accent,r=-18.-swing*.91-(t-835.)*.581,op=sig)
        T=step(t,840.,849.)+step(t,857.,863.)
        die(e,'cat' if t<841 else 'post' if t<858 else 'wing',0.,-10.,37.,PAPER,r=-5.-7.*sin(pi*T),op=sig)
        die(e,'mail',0.,21.,69.,accent,op=sig)
        e.disk(-33.,-6.,5.,GOLD,alpha=sig)
        e.disk(33.,-6.,5.,GOLD,alpha=sig)
        for i in range(3):
            v=step(t-i*.96,832.,843.)
            a=53.
            for j in range(9):
                b=53.+v*(j+1)*7.5
                Y0=lambda d:-11+i*11+3.8*sin(.083*d+.16*(t-854.))
                wire(e,(a,Y0(a)),(b,Y0(b)),1.69,GOLD if i!=1 else FOIL,.73*v*sig)
                a=b
def pendant(e,t,anchor,scale,bank):
    # The half of a sidereal dial that hangs from the brooch.
    u=window(t,822.1,831.7,872.2,884.)
    if u<.005:return
    a=carry(t,((819,-94.,0.),(824,-58.,19.),(829,-9.,3.9),(836,1.,.4),
                 (855,-1.2,-.15),(859,-4.,-.63),(864,-8.45,.6),(874,15.,2.),(888,26.,0.)))
    z=step(t,856.,863.)
    with mount(e,Link(*anchor,bank+a*.37,scale)):
        for h,r1,r2 in [(1.,58.,74.),(-1.,71.,79.)]:
            v=window(t+(h-1.)*.9,823.,835.,868.,881.)
            tail=26.+(6.2+z)*v
            arc(e,0,0,r1,90.+h*53.,90.+h*(53.-tail*v),1.7,FOIL,.83*v,13)
            for j in range(6):
                angle=90+h*(55.-6.*j+.16*a)
                wire(e,vec(0,0,r1+2,angle),vec(0,0,r1+5+(5 if not j%3 else 0),angle),1.63,GOLD,u*v)
        # Three chains on slightly different pendulum periods.
        for j in range(3):
            A=step(t-1.1*j,824.,833.)
            pivot=-18.+j*18.
            ph=a*(.4+.17*j)+4.*sin((t-840-j*2.7)*.164)
            long=(67.+(53. if j==1 else 22.-j*5.))*A
            target=vec(pivot,34.,long,93.-(j-1)*11.+ph)
            wire(e,(pivot,29.),target,1.58 if j==1 else 1.15,GOLD,u*A*.722)
            for k in range(2,9):
                p=vec(pivot,34.,long*k/9.,93.-(j-1)*11.+ph)
                e.disk(*p,3.88 if k%3 else 5.25,JADE if k==6 and j==1 else FOIL,alpha=u*A*.95)
            if j==1:
                e.disk(*target,57,INK,alpha=u)
                e.disk(*target,56,GOLD,stroke=1.7,alpha=u)
                die(e,'az',*target,54,FOIL,op=u,r=13+a)
                die(e,'sun',*target,31,JADE if t>=858 else FOIL,op=u,r=t*.54+a)
            else:
                e.box(*target,12.,12.,FOIL,rot=45.+ph*.62,alpha=u*A)
                e.box(*target,7.5,7.5,RED,rot=45.+ph*.62,alpha=u*A)
def route(e,t,point,geometry):
    # Needle follows the bird, the smaller pin follows the needle.
    k=window(t,857.73,862.8,898.,905.)
    if k<.004:return
    x,y=point(t)
    # This module lives to the right of the direction of travel, never on the bird.
    X=carry(t,((851,2160,0),(857.4,2006,-69),(861.9,1797,-9.2),(868,1762,-2.7),
               (879,1711,-14.2),(888,1427,-37.1),(901,1198,-15.)))
    Y=carry(t,((850,845,-.6),(856,854,2.),(861,836.,-17.),(868,687.,-10.1),
               (878,674,1.3),(889,699,8.2),(905,838,4.)))
    dx,dy=X-x,Y-y
    p=step(t,857.,865.)
    if p>.003:
        lag=point(t-2.46)
        a=atan2(Y-lag[1],X-lag[0])
        first=258.+88.*step(t,870,887)
        A=(x+first*cos(a),y+first*sin(a))
        B=(X-92,Y-33.)
        elbow=(B[0]-.13*dx,B[1]-min(78,p*.214*dy))
        u=step(t,861.1,871.5)
        if u>.002:
            x0,y0=elbow
            for j in range(20):
                f=(j+1)/20.*u
                x1,y1=x0+(A[0]-x0)*f,y0+(A[1]-y0)*f
                e.disk(x1,y1,4.9 if j%4==0 else 2.7,INK,alpha=.74*k*u)
            e.disk(*A,16.,INK,stroke=2.11,alpha=k*u)
            e.disk(*A,5.,RED,alpha=k*u)
            wire(e,elbow,B,1.85,INK,k*u)
            e.box(*B,8.,8.,RED,rot=45.,alpha=k*u)
    g=window(t,857.,863.,895.,901.)
    with mount(e,Link(X,Y,-6.8+4.7*step(t,866,876),1.)):
        e.box(0,0,187.,50.,INK,alpha=.97*k)
        e.box(-67,0,43.,42.,CREST,alpha=k)
        die(e,'flight',-67,0,38,PAPER,r=(1.-p)*46.,op=k)
        die(e,'soar',24.,-7.,87.,PAPER,op=k)
        wire(e,(-36.,8.),(85.,8.),1.25,FOIL,k)
        lag=point(t-.74)
        dest=point(t-1.74)
        v=hypot(lag[0]-dest[0],lag[1]-dest[1])
        for j in range(18):
            h=1. if .5+j<v*.45 else .25
            e.box(-31.+6.42*j,16.,4.15,4.46 if j%3 else 7.,JADE,alpha=k*h)
        e.box(0.,38.,184.,21.,PAPER,alpha=g)
        die(e,'arc',-52.,38.,66.,INK,op=g)
        number(e,abs(degrees(atan2(lag[1]-dest[1],lag[0]-dest[0]))),49.,38.,10.,RED,g)
        e.disk(72,34,5.7,RED,stroke=1.5,alpha=g)

def seals(e,t,by,op):
    # Three counters on the issue tab. The selected die engraves a ring,
    # hands it forwards and shrinks back to the original cap.
    icons=('regent','letter','flight')
    dates=(826.6,840.6,857.82)
    last=None
    for j,(name,a) in enumerate(zip(icons,dates)):
        off=by(2.3+j*1.7)
        xx=82+j*47+off
        yy=228-.13*by(3.1+j)
        if xx<-28:continue
        sel=window(t,a,a+2.81,dates[j+1]-.64,dates[j+1]+2.65) if j<2 else step(t,a,a+2.8)
        progress=step(t,a,dates[j+1]+.6 if j<2 else 869.)
        yy-=3.*sel
        if last and xx-last[0]>38:
            wire(e,(last[0]+18.,last[1]),(xx-18.,yy),1.56,FOIL,op)
        last=xx,yy
        e.disk(xx,yy,35.,INK,alpha=op)
        e.disk(xx,yy,31.,FOIL,stroke=1.83,alpha=op)
        e.disk(xx,yy,29.,CREST,alpha=op*sel)
        die(e,name,xx,yy,26.,PAPER,op=op,r=-7.+.046*by(2.9+j))
        if sel>.003:
            arc(e,xx,yy,20.5,-97.,-97.+344.*progress,2.86,JADE,op*sel,20)
            e.box(*vec(xx,yy,20.5,-97.+344.*progress),6.,6.,PAPER,rot=45.,alpha=op*sel)
