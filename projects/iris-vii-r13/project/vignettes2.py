"""Details cut into existing drawings rather than a common set of corners.
Angles are in the rotated local stock. The hairlines use the parent transform.
Each small proof undergoes one mechanical displacement and one ink exposure.
"""
from math import *
from nulls import Link,mount,clamp
from fieldwork import polar,lum,icon,text,CUES,fire,kick,pulse
import swatches,rail,registration2
from score import step
def small(e,n,j,k,x,y,d,base,accent,tip,angle=0):
    i,stop,end,curve,sg=CUES[n]
    dt=(i+stop)*.5+.986*j*rail.TRAIL
    a=fire(e.f,dt,1.44)
    late=fire(e.f,dt+1.23,1.52)
    flash=sin(a*pi)
    if n==668:
        e.disk(x,y,d+14,tip)
        e.disk(x,y,d+9,base)
        icon(e,k,x,y,d*.99,a,accent,tip,angle+.19*(1-late),1.,late)
        return
    if n==464:
        e.disk(x,y,d+5.4,base)
        e.disk(x,y,d+6.,accent,stroke=1.81)
        e.box(x,220.,10,6,tip)
    if n==0:e.box(x,y+d*.58,22*a+1,3,tip,alpha=a)
    icon(e,k,x,y-5*flash,d,a,accent,tip,angle+22*(1.-late),1,late)
def negative(e,t,num,cx,cy,size,plate,ink,hot,shift):
    if not rail.DETAIL:return
    f=e.f;n=e.fui_cue
    mid=CUES[n][1]
    B,P,C,H,I,W=swatches.SET[swatches.phase(n)]
    k=fire(f,mid-.55,2.26)
    z=fire(f,mid+1.51,2.57)
    early=fire(f,mid-3.18,1.91)
    # A register ticket with a coarse image on one side and an
    # exposed fine registration rule on the other.
    with mount(e,Link(cx,cy,-2 if num==0 else 3.,size/180)):
        if n==43:ink=B;paper=H;accent=C
        else:ink=P;paper=B;accent=H
        e.box(0,0,181,216,paper,alpha=.837)
        e.rect(0,0,181,216,ink,stroke=2.67)
        e.box(-.4,-82,181,53,ink)
        e.im('no'+str(num),-53,-81,43,31,paper)
        for j in range(5):
            ct=fire(f,mid-3.18+j*.63,1.31)
            e.box(17+12*j,-87+5*ct,7.2,9+18*ct,paper)
        e.disk(-13,-79,9,accent)
        e.cut(0,7,174,120)
        q=-14+23*k
        X=q+6*sin(shift*.027)
        e.disk(X,4,102,ink,stroke=2.17)
        e.disk(X,4,93,ink)
        e.disk(X,4,78,paper)
        for j in range(13):
            a=j*13+120.*k-57
            e.path(*polar(X,4,53,a),*polar(X,4,60+j%3*2.6,a),1.94,ink)
        icon(e,1 if n==43 else 5,X,4,75,k,ink,accent,0.,1.,z)
        e.box(-74+148*z,7,2.4,124,accent)
        e.uncut()
        e.box(0,71,176,1.86,ink)
        e.box(-64,89,30,9,ink)
        text(e,(11,88),'ALTA' if num==0 else 'POST',21,ink)
        e.disk(70,87,12,accent)
        for j in (-1,1):e.box(j*90,-41+93*early,11,18,paper)
def meridian(e,n,f,x,y,r,ink,tip,ink2,start,span):
    # A fixed crescent of engraved ticks receives two needles. Angles
    # come from the chart and its paper lag, not a free loop on time.
    m=clamp(pulse(f,n,.28,'needle'));p=clamp(pulse(f,n,2.45,'paper'))
    i,t,o,g,s=CUES[n]
    op=fire(f,i-.74,1.62)
    if n!=1126:op*=1.-fire(f,o+5.27,2.04)
    if op<.003:return
    count=24 if r>180 else 17
    def pos(v,rr):return polar(x,y,rr,start+v*span)
    for j in range(count+1):
        u=j/count
        D=1.98 if j%4 else 3.71
        ext=10.16 if j%4 else 17.6
        gain=exp(-((u-m)/.098)**2)
        e.path(*pos(u,r),*pos(u,r+ext+gain*7.),D,ink,alpha=op*(.68+.32*gain))
        if j%8==0:e.disk(*pos(u,r+23.6),5.91,tip,alpha=op)
    e.path(*pos(m,r-16),*pos(m,r+27),3.1,tip,alpha=op)
    e.disk(*pos(m,r-16),14,tip,alpha=op)
    e.disk(*pos(m,r-16),6.61,ink2,alpha=op)
    e.disk(*pos(p,r+13),17.3,ink,stroke=2.2,alpha=op)
    e.path(*pos(p,r+12),*pos(p,r+21),1.91,tip,alpha=op)
def proof(e,j,x,y,b,p,g,c,ink,h):
    # The long journey comes together on the spine of the last letter.
    # Symbols on the crown are the actual travelling punches from this cut.
    k=(1,2,5,6,9,10,12,14,16,18,21,22)[j]
    f=e.f
    start=1139.07+j*.842
    a=fire(f,start,1.60)
    z=fire(f,start+1.39,1.404)
    near=sin(a*pi)
    hue='c21f52'
    D=59.+6.46*(1.-z)
    e.disk(x,y,D+6.3,b)
    e.disk(x,y,D+4.4,p,stroke=1.92)
    e.disk(x,y,D-3.5,c,stroke=1.78)
    hero=c if abs(lum(c)-lum(b))>.37 else p
    hot=ink if abs(lum(ink)-lum(b))>.374 else hue
    icon(e,k,x,y-.71,D*.857,a,hero,hot,(1.-z)*17.,1.,z)
    for t in (-1,1):
        e.disk(x+.52*t*D,y,5.6,c)
    angle=176.+156*a
    if near>.012:
        for v in range(6):e.disk(*polar(x,y,.64*D,angle+13.7*v),5.7,hue,alpha=near*(.4+.12*v))
        e.disk(x,y,D+9,hue,stroke=2.1,alpha=near)
def dial(e,n,f,x,y,b,p,h):
    m=clamp(pulse(f,n,.48,'needle'))
    q=clamp(pulse(f,n,1.66,'paper'))
    # A broken six-leaf stop. Filled sockets hold the two smaller openings.
    a=(360/6)
    with mount(e,Link(x,y,11.-58*q,1.)):
        for k in range(6):
            u=k*a
            s=polar(0,0,112.,u);t=polar(0,0,119.+7*q,u+14*m)
            e.path(*s,*t,2.03,p,alpha=.643)
            e.disk(*s,9.25,b)
            e.disk(*s,8.56,h,stroke=2.18)
        e.disk(0,0,221,p,stroke=1.51,alpha=.56)
        e.disk(*polar(0,0,108.,41+153.*q),12,h)
def counter(e,n,f,x,y,r,p,b,ink):
    # A tiny frame edge with the number of DISPLACED sprockets.
    # Caption stays put. The moving strip shows motion before the pointer.
    t=clamp(pulse(f,n,1.19,'head'))
    h=clamp(pulse(f,n,.32,'needle'))
    a,u,v,g,sg=CUES[n]
    op=fire(f,a-1.13,1.52)*(1-fire(f,v+3.44,1.66))
    if op<.003:return
    with mount(e,Link(x,y,r,.973)):
        if n in (240,351,668,744,945,1012):
            e.box(-3,1,230,41,b,alpha=(.956 if n in (945,240) else .79)*op)
            e.box(-38,3,1.98,28,p,alpha=.712*op)
        e.box(-78,2,68,35,b,alpha=.972*op)
        text(e,(-78,2),'%s%02d'%({240:'N',351:'R',592:'T',668:'G',744:'M',945:'C',1012:'R'}[n],round(24*t)),22,p,op=op)
        e.box(24,2,131.,2.7,p,alpha=op)
        for j in range(9):
            u0=-34+j*15.1
            gain=exp(-((t*8-j)*.83)**2)
            e.box(u0,8,2.53,16 if not j%2 else 11,p,alpha=op)
            e.box(u0,-9.,9.81,5.31,ink,alpha=op*(.26+.74*gain))
        u0=-34+120.8*h
        e.box(u0,0,4.32,33.4,ink,alpha=op)
        e.disk(101,1,12.2,p,alpha=op,stroke=2.12)
def etching(e,n,f,x,y,a,b,d,g):
    if not (registration2.DETAIL and rail.DETAIL):return
    B,P,C,H,I,W=swatches.SET[swatches.phase(n)]
    if n==240:
        u=74+9*a
        counter(e,n,f,1592-1.66*d-73*sin(radians(u)),475+.42*g+73*cos(radians(u)),u,P,B,H)
    elif n==316:
        meridian(e,n,f,1089+1.07*d,780+g,203,P,H,B,118,104)
    elif n==351:
        counter(e,n,f,431+g,642+.45*g,-6,B,H,C)
    elif n==443:
        meridian(e,n,f,376-.3*d,329+.5*g,191,'ffffd9','69bfff',B,-203,117)
    elif n==464:
        meridian(e,n,f,489-1.35*d,540+.28*g,166,P,H,B,38,103)
    elif n==503:
        meridian(e,n,f,1541-.7*d,501-.43*g,162.4,B,H,P,102,99)
    elif n==592:
        counter(e,n,f,548-1.51*d,454+.38*g,-6,B,P,C)
    elif n==668:
        counter(e,n,f,1442-.95*d,764+.63*g,-13,P,B,H)
    elif n==687:
        meridian(e,n,f,633-.64*d,366+.13*g,151,B,C,P,92,81)
    elif n==744:
        counter(e,n,f,1417+.79*g,991-.64*d,13,P,B,I)
    elif n==894:
        meridian(e,n,f,x,y,179,'f9d984','a3ffff',B,48,107)
        meridian(e,n,f,x,y,242,'f9d984','a3ffff',B,189,89)
        dial(e,n,f,x,y,B,P,'9feefe')
    elif n==945:
        counter(e,n,f,493-.92*d,298+.61*d,-13,P,B,H)
    elif n==982:
        meridian(e,n,f,x,y,182,C,H,P,199,72)
    elif n==1012:
        counter(e,n,f,395+.78*d,448-.7*d,-22,H,B,I)
    elif n==1093:
        meridian(e,n,f,x,y,207,P,I,B,137,138)

# The old WATER plate belonged to one nacreous shot. These blocks are
# manufactured to size, so the timing slits never stretch the lettering.
INDEX={
 221:((2,'LUX'),(3,'RAY'),(1,'ORB'),(0,'AIR')),
 503:((8,'ICE'),(9,'PEARL'),(3,'LIGHT'),(23,'POST')),
 557:((9,'NA'),(23,'MAIL'),(8,'ICE'),(11,'CUT')),
 945:((18,'GEM'),(19,'PRISM'),(20,'LENS'),(21,'SKY'))}
def index(e,n,x,y,w,h,base,lit):
    f=e.f
    B,P,C,H,I,W=swatches.SET[swatches.phase(n)]
    sg=CUES[n][-1]
    tick=CUES[n][1]
    z=clamp(pulse(f,n,.44,'needle'))
    q=clamp(pulse(f,n,2.24,'paper'))
    # On a narrow gate the locating pin replaces the type strip.
    narrow=w<325
    with mount(e,Link(x,y,0.,1.)):
        if n==557:
            # During the slide from positive to negative this backing is
            # evaluated for each of the two stocks, not from output time.
            under=P if lum(base)<.49 else B
            e.box(0,0,w+19,h+13,under,alpha=.958)
            e.rect(0,0,w+19,h+13,base,stroke=1.95)
        X=w*.5;Y=h*.5
        for j,(k,label)in enumerate(INDEX[n]):
            cx=(j-1.5)*w*.25
            dx=cx-w*.125
            fire_at=tick-3.95+1.624*(j if sg>0 else 3-j)
            v=fire(f,fire_at,1.41)
            p=fire(f,fire_at+1.16,1.39)
            d=.924*exp(-((z*3.36-.18-(j if sg>0 else 3-j))/.607)**2)
            if narrow:
                size=min(w*.187,h*.667)
                x1=cx
            else:
                x1=dx+18.
                size=34.
            y1=-.191*h
            e.box(x1,y1,size+4,size+4,lit,alpha=d*.36)
            e.rect(x1,y1,size+5,size+5,base,stroke=1.86)
            icon(e,k,x1,y1,size,v,base,lit,0,1.,p)
            if not narrow:
                size0=16.22 if len(label)>4 else 18.
                text(e,(dx+68.,y1-9),label,size0,base,sp=.633)
                e.box(dx+67,y1+9,45,2.16,base,alpha=.84)
                e.box(dx+44+v*22,y1+9,v*44+.1,4.5,lit)
            if j>0:e.box(dx,h*.324,2.65,h*.28,base)
        e.path(-X,Y*.337,X,Y*.337,1.9,base)
        s=w/32
        for j in range(33):
            b=-X+s*j
            e.box(b,Y*.62,1.92,h*(.126 if j%4 else .22),base,alpha=.92)
        e.box((z-.5)*w*sg,Y*.337,37.,5.6,lit)
        e.box((z-.5)*w*sg,Y*.575,4.38,Y*.648,lit)
        e.box((q-.5)*w*sg,Y*.973,18.8,3.76,lit)
