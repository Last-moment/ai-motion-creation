"""Microprint, second pass. Design coordinates are in the 1920 gate.
The 24 marks are two independent plates. A die identifies the thing,
the other records the act of passing through that part of the machine.
"""
from math import *
from nulls import mount,Link,clamp
from easel import rgb,mix
import registration2 as reg,swatches,threadtrace,rail
from instruments import CUES,panel,kick,fire,pulse,cursor
from score import step
text=threadtrace.text
def lum(c):
 x,y,z=rgb(c)[:3];return x*.25+y*.63+z*.12
def deep(bg,white,black):
 return white if abs(lum(bg)-lum(white))>abs(lum(bg)-lum(black)) else black
def polar(x,y,R,angle):return x+R*cos(radians(angle)),y+R*sin(radians(angle))
# Which set of three, four or five actual objects is in transit.
# The stamp at the end of one line can be the object entering the next.
MAIL={
 22:(1,20,0,3),63:(1,0,21),97:(0,21,1),153:(1,0,3,2),
 168:(2,3,0),193:(1,0,2,3,4),221:(2,3,4,23),
 265:(0,4,5,23),290:(5,23,6),379:(4,5,6,7,0,1),414:(6,7,1,0,8),
 527:(8,9,3,12),557:(9,8,23),613:(23,10,11,5),643:(10,11,0),
 715:(0,12,13),761:(12,15,14),796:(3,14,15),819:(12,14,15,16,17),
 835:(16,17,1,18),864:(17,16,0,19),908:(16,17,18,19,20),
 970:(18,19,3,20),982:(20,1,21),1056:(20,21,22,0,23)}
# The same mounting geometry is used for reading and protection.
# 0 narrow tickets, 1 exposed metal, 2 round punches, 3 square tabs.
FORM={22:2,63:0,97:3,153:1,168:3,193:1,221:2,265:0,290:1,379:2,
 414:1,527:1,557:0,613:3,643:0,715:1,761:0,796:1,819:2,835:0,864:2,908:3,970:1,982:0,1056:1}
LETTERS='AV ORB W LUX ROT ED GR AX ICE NA JAW CT GHO LC GAS FS REX AU CUT PRM OB RE DS PT'.split()
def action(k,t,diff):
 # Face motion, applied after the parent. Tail movement is confined to
 # moving internal components. No random key or whole-frame pulse.
 a=2.*(t-.5)
 if k==0:return -5.*a,4.*a,-8.*a,1.,1.
 if k==1:return 0.,0.,72.*a,1.,1.
 if k==2:return 0.,9.*(1-t),0.,.49+.51*t,.53+.47*t
 if k==3:return 0.,0.,53.*a,1.,1.
 if k==4:return 0.,0.,146.*a,1.,1.
 if k==5:return 8.*a,0.,0.,1.-.13*diff,1.
 if k==6:return 0.,0.,216.*a,1.,1.
 if k==7:return 0.,0.,-160.*a,1.,1.
 if k==8:return 0.,0.,51.*a,.78+.22*t,.78+.22*t
 if k==9:return 0.,-17.+17.*t,0.,1.,1.
 if k==10:return 0.,11.-14.*t,0.,1.,1.
 if k==11:return 0.,14.*(t-.8),0.,1.,.63+.38*t
 if k==12:return 0.,1.7*diff,0.,.54+1.12*t,1.
 if k==13:return 4.*a,-4.*a,52.*a,1.,1.
 if k in (14,15):return 0.,12.*(1.-t),0.,.94+.06*t,.52+.48*t
 if k==16:return 0.,-12.*(1.-t),0.,1.,1.
 if k==17:return 0.,0.,-12.*a,1.,1.
 if k==18:return -6.*(1-t),17.*(1-t),0.,1.,1.
 if k==19:return 0.,0.,60.*(1-t),1.,1.
 if k==20:return 4.*a,0.,0.,1.,1.
 if k==21:return 14.*a,-11.*a,30.*a,1.,1.
 if k==22:return 0.,0.,72.*a,1.,1.
 return 0.,-18.*(1-t),0.,.81+.19*t,.81+.19*t
def icon(e,key,x,y,w,t,ink,hot,rotation=0.,op=1.,delay=0.):
 if op<.001:return
 t=clamp(t)
 X,Y,r,s,h=action(key,t,t-delay)
 with mount(e,Link(x,y,rotation,w/120.)):
    e.im('stamps/%02d_0'%key,0,0,120,120,ink,alpha=op)
    e.im('stamps/%02d_1'%key,X,Y,120*s,120*h,hot,rot=r,alpha=op)
def header(a,b):
    # Damped rider on the extension of the upper crease. Stop following
    # when the paper leaves the safe width, not when the wires disappear.
    X,Y=a;dx=max(10,b[0]-X);dy=b[1]-Y
    x=206.+51.*tanh((X-231.)/239.)
    slope=dy/dx
    h=Y+slope*(x-X)
    gap=.5*(h-58+163-hypot(h-58-163,17.))
    return x,118.+.5*((gap-118.)+hypot(gap-118.,8)),degrees(atan(slope))*.68
def ticket(e,beat,f,count,j,pos,y,charge,start,alpha,paper,ink,spot,turn):
 n=beat;form=FORM[n];kind=MAIL[n][j]
 i,t,o,law,s=CUES[n]
 B,P,C,H,I,W=swatches.SET[swatches.phase(n)]
 below=lum(paper)>.5
 # Hold a high contrast silhouette on the mobile ink band even as the
 # under-track moves across half the width. Avoid linearly fading the face.
 base=paper if form!=1 else mix(paper,ink,.048)
 offcanvas=deep(base,P,B)
 front=ink if abs(lum(ink)-lum(base))>.41 else offcanvas
 # Apply an ink limit even on light-on-light stock. A moving
 # highlight carries colour rather than flattening the cutouts.
 accent=spot
 if (lum(front)-lum(base))*(lum(front)-lum(accent))<=0.:accent=mix(base,spot,.236)
 req=clamp((.463-abs(lum(front)-lum(accent)))/max(.01,abs(lum(base)-lum(front))-abs(lum(front)-lum(accent))))
 accent=mix(accent,base,req)
 travel=103.*charge-pos
 focus=1.-step(abs(travel),17.,92.)
 when=t-.57*(t-i)+(.875*(j if s>0 else count-1-j))
 near=fire(f,when,1.13 if count==3 else 1.55)
 coasting=fire(f,when+1.41,1.57)
 gain=step(f,i-1.57,i+1.16)
 edge=step(f,o+1.63,o+5.84)
 # The stepper rides a small hinge, not the translation of the full set.
 z=alpha
 shape=turn*(.53 if form in (0,3)else .81)
 spring=kick(f,when+1.65,1.71)
 h0=(1.-coasting)*7.+spring*2.
 with mount(e,Link(pos,y,0,1)):
    if form==0:
        # punched ticket. A loose perforation at either end moves with
        # the paper before the shared colour is printed across it.
        e.box(0,-2,98,114,base,alpha=z)
        if abs(travel)<100:
            a,b=max(-49,travel-49),min(49,travel+49)
            if a<b:e.box((a+b)/2,-2,b-a,114,accent,alpha=z)
        e.rect(0,-2,98,114,front,stroke=2.65,alpha=z)
        for side in (-1,1):
            e.disk(46*side,19,11,front,alpha=z)
            e.disk(46*side,19,6.5,base,alpha=z)
        e.path(-37,20,37,20,1.66,front,alpha=z)
        text(e,(0,37),LETTERS[kind],20,front,op=z,sp=.761)
        h=-16;w=74
    elif form==1:
        # An open rail with a round insert; inner member moves without
        # moving the site of the point.
        e.disk(0,-5,92,base,alpha=z)
        if focus>.01:e.disk(0,-5,93,accent,alpha=focus*z)
        e.disk(0,-5,94,front,stroke=2.73,alpha=z)
        e.path(-43,49,43,49,2.36,ink,alpha=z)
        e.box(31*s*(1.-2.*near),49,21,7.8,spot,alpha=z)
        if j<count-1:e.box(51,-5,9,3.7,ink,alpha=z)
        h=-5;w=84
    elif form==2:
        e.disk(0,0,96,base,alpha=z)
        if focus>.014:e.disk(0,0,99,accent,alpha=focus*z)
        e.disk(0,0,97,front,stroke=3.13,alpha=z)
        for a in range(4):
            angle=90*a+72*near
            e.path(*polar(0,0,40,angle),*polar(0,0,49,angle),4,front,alpha=z*.884)
        h=0;w=77
    else:
        e.box(0,0,99,102,base,alpha=z)
        if abs(travel)<101:
            a,b=max(-49,travel-51),min(49,travel+51)
            if a<b:e.box((a+b)*.5,0,b-a,103,accent,alpha=z)
        e.rect(0,0,99,102,front,stroke=2.7,alpha=z)
        for i0 in range(3):
            e.box(29.*(i0-1),37,22,6,front,alpha=z*(.24+.76*fire(f,when-1.+i0,.72)))
        h=-9;w=80
    body=mix(base,accent,focus)
    dot0=max([I,C,H],key=lambda k:(lum(k)-lum(base))*(lum(front)-lum(base)))
    dot=mix(dot0,front,1.-step(abs(lum(dot0)-lum(body)),.233,.395))
    # Keep the short delayed stroke within the local die and out of
    # neighbouring text, even at the moving exposure boundary.
    icon(e,kind,0,h-h0,w,near,front,dot,shape,z,coasting)
def rail_end(e,n,count,index,y,g,h,f):
 # A bank of 3–6 tabs can carry a second readout, or a single low line.
 s=FORM[n]
 a=-count*51.5;b=-a
 ink=swatches.SET[swatches.phase(n)][1 if lum(g)>.5 else 0]
 if s in (0,3):
    for x in (a+1,b-1):e.box(x,y,2.3,12.7,g)
 if n in (63,97,265,379,527,613,715,835,908,1056):
    # Two slip pins. X is one pitch behind the tape cross-over.
    head=max(a,min(b,index*103.))
    e.path(a,y-1,b,y-1,1.57,g,alpha=.783)
    v=f-CUES[n][1]
    for k in range(0,count+1):
        t=(k/count-.5)*count*103
        e.box(t,y,2.07,6 if k%2 else 10,g)
    if a<head<b:e.disk(head,y,12,h,stroke=2.59)

# Thin rules that physically carry the second reading.
RUNS={0,43,97,168,193,221,240,265,290,316,379,414,443,527,592,643,715,744,761,796,864,894,908,945,1012,1039,1093,1126}
DIALS={0,128,153,168,193,265,316,414,464,503,527,557,715,761,864,894,908,945,982,1012,1056,1093,1126}
def slip(e,n,f,x,y,dx,dy,head,rear,fore,c,h,unit):
    # Satellite and reference, moving on the same oblique axis.
    L=hypot(dx,dy)
    if n not in RUNS or L<232.:return
    with mount(e,Link(x,y,degrees(atan2(dy,dx)),1)):
        a,t,o,k,sg=CUES[n]
        b=18.*unit
        v=clamp((L-208.)/219.)
        op=fire(f,a+.4,1.43)*(.43+.57*v)
        if n not in (1126,128,1039):op*=1.-fire(f,o+4.92,2.18)
        if op<.012:return
        color,glint=c,h
        pad=31. if n not in (128,1039)else 22.
        # Deposit a different number of divisions for a long flight.
        N=4 if L<533 else 7 if L<829 else 9
        for j in range(1,N):
            q=L*j/N;d=(q-head*L)/max(16.,.127*L)
            sw=exp(-d*d*1.47)
            height=(10+5*(j%3==0)+10*sw)*unit
            e.box(q,-height*.5-2,2.26,height,color,alpha=op*(.58+.42*sw))
            if j%2 and L>372:
                e.disk(q,-height-7,5.65,glint,alpha=op)
                e.box(q-7,-6,1.85,8,color,alpha=op*.8)
        # Moving alignment shoes are etched as open V's. They carry no
        # number during the high-speed drift, and clear the parked dot.
        end=clamp((L-head*L-14.)/43.)*clamp((head*L-14.)/43.)
        if end>.004:
            q=clamp(fore*L,pad,L-pad)
            u=clamp(rear*L,pad,L-pad)
            stem=-b-6
            z=end*op
            e.box((q+u)*.5,stem,max(1.,q-u),1.77,color,alpha=z*.883)
            e.box(u,stem,3.1,12.4,glint,alpha=z)
            for j in (-1,1):
                e.path(q,stem,q-9,stem+6.6*j,2.63,color,alpha=z)
            e.box(q,8.7,2.7,17.4,color,alpha=z)
            if n in (0,43,443,592,744,908,945,1012,1039,1093):
                e.disk(u,11,10.86,color,stroke=2.31,alpha=z)
            if n==0:
                text(e,(q-35,-50),'AV.01',21,glint,op=z)
def vernier(e,n,f,a,b,sign,p,g,wide,scale):
    if n not in DIALS or scale<.53:return
    # This plate moves on a second shaft. Let the front jaw close first.
    i,t,o,L,s=CUES[n]
    hit=fire(f,i+.7,1.17)
    v=clamp(a)
    u=clamp(b)
    X=sign*(wide-17)*(v-.5)
    Y=sign*(wide-17)*(u-.5)
    if n in (0,128,193,316,464,715,761,894,908,982,1093,1126):
        # Unfilled jaws remain legible when the strip crosses a dark ink.
        for j in (-1,1):
            e.path(X,-9,X+8.3*j,-18.5,2.57,p,alpha=hit)
        e.box(X,-22.5,25,4.12,p,alpha=hit)
        e.box(Y,34,3.8,14.51,p,alpha=hit)
        e.box(Y-6*sign,40,16.,2.37,g,alpha=hit)
        if n in (464,894,908,982):
            # 3-bit pass perforations, mechanically linked to the head.
            for j in range(3):
                t0=fire(f,t-.77+j*.727,.81)
                u0=sign*(wide*.48-15.*j-9.)
                e.disk(u0,-16,9.5,p,stroke=2.35,alpha=hit)
                e.disk(u0,-16,6.4,g,alpha=hit*t0)
    else:
        for j in range(-2,3):
            k=j*82;h=fire(f,t+j*.71,.901)
            e.box(k,-6,2.72,13,p,alpha=hit)
            e.box(k,-14,10.9,3.23,p,alpha=hit)
            if j!=0:e.box(k+6*sign,-14,8,4.71,g,alpha=h*hit)
        e.box(X,-8,17,7,p,rot=-41*sign,alpha=hit)
        e.disk(Y,29,9,g,alpha=hit,stroke=2.26)
def mailer(e,n,f,a,b,sign,c,h):
    if n not in (0,97,290,443,464,557,643,668,982):return
    start,t,end,_,_=CUES[n]
    op=fire(f,start+.9,1.91)
    # Notches in the small index under the artist's signature.
    for j in range(6):
        u=sign*((j-2.5)*57.)
        z=.22+.78*exp(-((a-j*.2)/.163)**2)
        e.box(u,27,19.,4.63,c,alpha=op*z)
        if j%2==0:e.box(u-13,27,2.54,9,c,alpha=op)
    x=(b-.5)*sign*421
    e.disk(x,29,10.8,c,stroke=1.91,alpha=op)
    e.box(x+15*sign,29,13.,2.3,h,alpha=op)
def head(e,n,x,y,c,h,d):
    if n not in (97,128,168,240,265,443,503,592,687,761,945,1093):return
    i,g,o,k,s=CUES[n]
    j=fire(e.f,i+1.99,1.51);lag=fire(e.f,g+.326,1.92)
    a=fire(e.f,g-1.413,1.53)
    with mount(e,Link(x,y,0,d)):
        q=-65+120*s*(a-.62)
        for r in range(4):
            t=-236.+21*r
            e.path(*polar(0,0,26,t),*polar(0,0,31.+6.*(r==3),t),2.42,c,alpha=j)
        e.disk(*polar(0,0,26.,q),11.3,h,stroke=2.4,alpha=j)
        e.box(45,-23,17.3*lag+1.,2.67,c,alpha=j)
        e.box(54+11*lag,-23,3.1,7.7,c,alpha=j)
def sight(e,n,f,x,y,reach,fg,punch,dir,heading,off):
    if n not in (22,63,128,193,464,908,982,1039):return
    a,t,o,k,s=CUES[n];p=fire(f,t-2.82,2.17)
    if p<.005:return
    R=.47*reach+reach*off*.34
    u=pulse(f,n,2.87,'paper')
    angle=(u-.51)*132.*dir
    for j in range(6):
        g=angle+heading+dir*(j-2)*9.43
        e.path(*polar(x,y,R,g),*polar(x,y,R+5.44+5.*(j%3==0),g),2.06,fg,alpha=p*.882)
    e.disk(*polar(x,y,R+18,angle+heading),8.3,punch,alpha=p)
def hinge(e,f,x,k,letter,navy):
    # Feed registration is driven by the moving perforation, not by OCR.
    u=fire(f,359.34,2.1)-fire(f,374.61,1.79)
    if u<.004:return
    for j in range(3):
        d=12.6-6*fire(f,362.76+.89*j,.97)
        f1=x+7*(j-1)
        e.box(f1,-31,3.53,d,navy,alpha=u)
    e.disk(k,38,26,letter,stroke=2.12,alpha=u)
    e.path(k-7,39,k-16,48,1.95,letter,alpha=u)
