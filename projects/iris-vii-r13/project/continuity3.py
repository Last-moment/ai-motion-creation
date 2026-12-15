"""Four cuts, four different continuities: incident light, ink, a cable, a cut stone.
Motion is indexed by exposure, including the overscan of each living sheet.
The three protected replicas are reprinted in front of the travelling sliver.
"""
from math import sin,cos,pi,atan2,hypot,degrees
from score import carry
from passage import xy
from register3 import MAG
from station import sparkle
from nulls import clamp
from functools import lru_cache
from swatches import SET
from margins3 import lift,rise,line
import passage

# Yellow bird's pupil to the silver point at the heart of the blue flower.
AMBER=((165,1160,375,12,-18),(167,1191,305,18,-45),(167.4,1192,297,-25,5),
       (168.34,1059,362,-238,146),(169.3,783,580,-264,260),
       (170.24,601,767,-103,98),(170.92,575,795,12,-13),
       (172,604,773,31,-24),(174,677,723,42,-28),(176,776,664,51,-31))
# Die and new tape make a single low arc. This light moves west throughout.
THREAD=((409,1286,512,-29,17),(411,1172,544,-109,15),(412,1014,557,-183,13),
        (413,824,584,-173,41),(414,688,633,-103,53),(415,597,685,-85,46),
        (416,504,721,-101,25),(417,419,730,-73,-7),(418,362,711,-40,-19),
        (420,322,683,-10,-7),(422,296,671,-16,-6))
# Stone transported in depth across the cut. Only the colour plate changes.
STONE=((939,1306,161,7,3),(947,1367,210,7,5),(961,1489,254,9,2),
       (965,1518,264,2,2),(967,1512,275,-19,9),(968.42,1430,314,-136,71),
       (969.48,1150,471,-411,232),(970.34,792,677,-349,193),(971.4,525,798,-141,53),
       (973,423,821,-19,-1),(977,388,798,-6,-8),(982,351,737,-11,-19),(987,265,582,-21,-38))
def jewel(s,f):
    # Short shutter for the travelling print only. Its centre retains
    # the actual keyed position. The die and the paper still expose fully.
    if 967.5<f<972.5:
        strength=rise((f-967.42)/1.67)*(1.-rise((f-970.9)/1.57))
        f+=(round(f)-f)*.876*strength
    x,y=xy(STONE,f)
    w=carry(f,((939,376,8),(949,449,4),(965,483,1.3),(968,474,-14),
               (969.8,351,1),(972.4,594,71),(976,651,5),(987,733,14)))
    angle=carry(f,((939,-23,1.),(958,-9,1.1),(966,3,1.7),(969,11,1.),(971,-17,-16.),(978,-43,-2.1),(987,-71,-3.)))
    return x,y,w,angle

def flash(e,t):
    if not 166.49<t<175.15:return
    x,y=xy(AMBER,t)
    # Half a stop of warm paper survives under cold cyan. The second point
    # is the deep cutout at the centre, not a global exposure change.
    f=lift((t-166.49)/.97)*(1.-rise((t-171.7)/3.42))
    if f<.001:return
    s=carry(t,((166.,267,187),(167,508,176),(167.46,550,-23),
               (168.53,306,-205),(170,147,-69),(171.63,58,-18),(175.,17,-15)))
    warm=1.-rise((t-167.6)/2.34)
    gain=rise((t-167.3)/1.26)*(1.-rise((t-170.)/3.16))
    if gain>.01:
        for j in range(3):
            last=None
            for k in range(11):
                u=k*.1; X,Y=xy(AMBER,t-u*(1.51+j*.146))
                P=(X+u*(j-1)*43,Y+u*(j-1)*60)
                if last:line(e,*last,*P,(5.7 if j==1 else 2.4)*(1.-u*.64),('ffdd79','fff6df','99fafe')[j],gain*(1.-u*.74))
                last=P
    r=-12+29.5*rise((t-167.)/4.23)
    sparkle(e,x,y,s*1.12,'fef5de',s*1.406,r,alpha=f)
    sparkle(e,x,y,s*.79,'084942',s*.86,r,alpha=warm*f)
    sparkle(e,x,y,s*.631,'79ffff',s*.79,r,alpha=(1.-warm)*f)
    if gain>.002:e.disk(x,y,17,'001b41',alpha=gain)

def register(e,t,x,y):
    if not passage.FX or not 230.1<t<239.71:return
    # A few punctures from the one-frame magenta ticket appear along its
    # old slope. Before a new full card returns, printed colour has arrived.
    for j in range(6):
        q=rise((t-230.03-j*.39)/3.83)*(1.-rise((t-234.2-j*.175)/4.42))
        if q<.003:continue
        u=66+j*44
        h=rise((t-231.-.1*j)/6.4)
        X=x+267+u-224*h;Y=y-135-u*.378+91*h
        e.disk(X,Y,18 if j in (0,4)else 9,'ff577f',stroke=2.71 if j in (0,4) else 0.,alpha=q)
        e.box(X,Y+29,34 if j<5 else 11,3.5,'ffcd67' if j<3 else 'fc5892',rot=-21,alpha=q)
    a=rise((t-232.)/3.71)*(1.-rise((t-235.92)/3.18))
    if a>.01:
        e.box(x+218,y-91,147,16,'ff588f',rot=-21,alpha=.79*a)
        e.box(x+218,y-103,147,2.8,'f0e77d',rot=-21,alpha=a)

def chase(e,t):
    if not 410.04<t<421.9:return
    x,y=xy(THREAD,t)
    u=rise((t-410.)/2.1)*(1.-rise((t-417.)/4.87))
    if u<.003:return
    # It takes six frames to slip the cable under the spindle. Neither the
    # amber light nor the perforations go backwards against the travelling stock.
    age=rise((t-410.42)/5.7)
    for j in (0,1):
        last=None
        for i in range(25):
            Z=i/24.;h=Z*(1.31+5.48*age)
            a=x+243*h
            b=y+(132+13*j)*sin(pi*Z)*age-256.*Z*Z*age-10*j
            if last:line(e,*last,a,b,3.3 if not j else 1.87,'fbd44e' if not j else 'fff9da',u*(1.-Z*.76))
            last=a,b
            if not j and 0<i<19 and i%4==0:
                e.disk(a,b,13,'ffeb89',stroke=2.45,alpha=u*.97)
    d=62+56.*sin(pi*age)
    if passage.RAY:
        u*=1.-rise((t-416.74)/2.32)
        if u<.002:return
    e.disk(x,y,d*.82,'103b97',alpha=u)
    sparkle(e,x,y,d,'fff09b',d*.92,-7,alpha=u)
    e.disk(x,y,d*1.42,'fdd956',stroke=2.,alpha=.906*u)
    e.disk(x,y,13,'fbfff1',alpha=u)

def preserve(e,t):
    if not 921.64<t<940.1:return
    a=rise((t-921.64)/2.56)*(1.-rise((t-937.74)/2.36))
    if a<.001:return
    p,b,q,g=SET[9][:4]
    for j in range(3):
        x,y=1617+40*j,513+156*j
        e.disk(x,y,169,q,alpha=a)
        e.disk(x,y,158,b,alpha=a)
        e.im('mark'+str(j+7),x,y,97,col=p,rot=-3.+14.*j,alpha=a)
        # Only the radius, feathered before the final stock. No rectangular patch.
        e.traps.insert(0,(x,y,81.,81.))
def prismatic(e,t):
    # The engraved telescope sends its old axial ray into the fracture.
    if not 966.03<t<974.1:return
    a=lift((t-966.35)/2.51)*(1.-rise((t-970.)/3.91))
    if a<.003:return
    b=rise((t-966.6)/3.87)
    x,y=xy(STONE,t)
    u,v=xy(passage.K[970],max(970,t))
    X=x+(u-x)*b;Y=y+(v-y)*b
    if passage.RAY:
        if t>=968.06:
            X,Y=ray(t)
            b=rise((t-968.04)/1.64)
            line(e,x,y,X,Y,2.06,'ffefb0',a*b)
            line(e,x+2,y+8,X-4,Y+8,1.6,'64def8',a*b)
            if t<972.72: refract(e,t,X,Y)
        elif t>966.55:
            line(e,x,y,X,Y,1.8,'ffefb0',a*rise((968.06-t)/.89))
    else:
        line(e,x,y,X,Y,2.06,'ffefb0',a)
        line(e,x+2,y+8,X-4,Y+8,1.53,'64def8',a)
        e.disk(X,Y,36,'021d31',alpha=.93*a)
        sparkle(e,X,Y,59,'f2faf9',52,-27.,alpha=a)
    L=rise((t-968.4)/3.36)
    if L>.001:
        # The last facet rolls out into the new drawing's arc.
        e.disk(1493,229,473+215*L,'8ddbdd',h=371-199*L,stroke=2.41,rot=-17-19*L,alpha=a*(1.-L*.34))
        e.disk(1493,229,447+198*L,'f5fbda',h=348-201*L,stroke=1.64,rot=-17-19*L,alpha=a*(1.-L*.45))
def overprint(e,t):
    if not passage.JOIN:return
    if 166<t<176 or 410<t<422 or 921<t<941 or 966<t<975:
        e.reset()
        if t<176:
            import lighting_d
            if not lighting_d.LAMP:flash(e,t)
        elif t<422:chase(e,t)
        elif t<941:preserve(e,t)
        else:prismatic(e,t)
    if passage.RAY and passage.FX and 229.49<t<235.25 and 221 in e.pins:
        e.reset()
        corner(e,t,*e.pins[221])
    if passage.RAY and 417.49<t<424.21:
        e.reset()
        pulse(e,t)

# The thread reaches the gear bed. A WHITE lead runs along the departing
# ribbon, then the four-point die develops. The two stars never compete.
LEAD=((417.5,389,727,18,32),(418.3,467,770,227,59),(419.44,847,800,401,-52),
      (420.6,1294,655,342,-147),(421.35,1510,530,198,-173),
      (422.,1617,427,93,-101),(422.55,1621,401,-57,9),(424.,1493,420,-93,13))
def wick(e,f,x,y,r,g,b):
    stage=carry(f,((414.,.0,0.),(421.26,.0,0.),(422.03,.106,.42),
        (423.18,.873,.366),(424.12,1.064,0.),(426.2,1.,0.)))
    if stage>.001:
        sparkle(e,x,y,249*stage,g,342*stage,r*.23)
    marked=rise((f-414.9)/3.5)*(1.-rise((f-422.43)/2.11))
    if marked>0.001:
        e.disk(x,y,101+84*stage,'fcffcf',stroke=2.4,alpha=.68*marked)
        for j in range(4):
            a=.023*r+j*pi*.5
            e.box(x+53*cos(a),y+53*sin(a),23,2.8,g,rot=degrees(a),alpha=marked)
def pulse(e,t):
    a=rise((t-417.47)/1.03)*(1.-rise((t-422.58)/1.6))
    if a<.004:return
    tip=round(t)+.082*(t-round(t))
    X,Y=xy(LEAD,tip)
    for j in [-1,0,1]:
        prev=X,Y
        for k in range(1,18):
            p=k/17
            T=max(417.5,tip-p*(1.36+.12*j))
            x,y=xy(LEAD,T)
            now=x,y+j*19.*p
            line(e,*prev,*now,(6.1 if j==0 else 2.1)*(1.-p*.64),('fffcd4' if not j else ('8affed' if j>0 else 'f3b310')),a*(1.-p*.83))
            prev=now
    e.disk(X,Y,66,'0d2058',alpha=.98*a)
    e.disk(X,Y,46,'ffe250',alpha=a)
    e.disk(X,Y,23,'fffdeb',alpha=a)
    e.disk(X,Y,86,'fffad0',stroke=3.4,alpha=a)

RAY=((968.06,1158,388,29,-10),(968.76,1160,393,-67,52),
     (969.32,1082,446,-219,109),(970.,810,586,-368,172),
     (970.99,494,709,-251,77),(971.59,398,740,-4,0),
     (972,433,722,146,-49))
def ray(t):
    if t>=972.:return xy(passage.K[970],t)
    return xy(RAY,t)
def refract(e,t,x,y):
    h=lift((t-968.14)/1.01)
    if h<.002:return
    f=round(t)+.235*(t-round(t))
    x,y=ray(f)
    hue=rise((t-969.32)/2.96)
    size=carry(t,((968.05,52,14),(969.67,95,0),(971.3,66,0),(972.72,76,0)))
    a=rise((t-969.12)/1.018)
    if a>.003:
        prev=x,y
        for i in range(1,17):
            v=i/16
            p=ray(max(968.06,f-.93*v))
            line(e,*prev,*p,3.4*(1.-v*.67),'feeb9c',a*(1.-v*.76)*(1.-hue))
            prev=p
    e.disk(x,y,size*.878,'05132d',alpha=h)
    sparkle(e,x,y,size,'ffe785',size*1.15,alpha=h)
    if hue>.001:
        sparkle(e,x,y,size,'fff9e6',size*1.15,alpha=h*hue)
    e.disk(x,y,size*1.22,'fff9e7',stroke=1.77,alpha=h*.75)
    e.box(x,y,size*1.52,1.55,'fff9e6',alpha=h*(.22+.78*hue))
    e.box(x,y,1.55,size*1.52,'fff9e6',alpha=h*(.22+.78*hue))

def corner(e,t,x,y):
    # Exposure 229 alone shows the full letter. The cut nameplate leaves
    # the upper-right torn edge in the same register for a few frames.
    from nulls import Link,mount
    from layers import die
    q=carry(t,((229.48,.0,.35),(230.22,.31,.31),(232.44,.765,.143),(235.21,1.,0.)))
    a=1.-rise((t-231.29)/3.94)
    if a<.002:return
    dx=76*q+44*q*q;dy=-38*q-72*q*q
    with mount(e,Link(x+529+dx,y-224+dy,-21+4*q,1.-.182*q)):
        w=362*(1.-q)+23
        v=592-.5*w
        H=193-137*q
        e.cut(v,-48*q,w,H)
        die(e,2,341,0,562,('291136','ffecb2','ffb0cf','f23b78'),0.,.86*a)
        e.uncut()
        e.box(v,-47*q-H*.5,w,4,'ff7ba2',alpha=a)
        e.box(v+w*.5,-47*q,2,H,'ffcc83',alpha=a)
        for j in range(6):
            e.disk(v+w*.5-j*29-17,-47*q+H*.5+13,9.7,'ff97a7',alpha=a*(1.-j*.107))
