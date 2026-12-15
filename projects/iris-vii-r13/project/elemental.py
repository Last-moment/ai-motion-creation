"""The fire is minted against the green of Tera I/O. A separate gold ink
takes over when each pleat arrives at one strand in the lion's mane."""
from optical import *
import inlay as deco
from dolly import travel,far,high,settle,decay,parent,feather
MINT='60ffbd';VIRID='17db9a';PELAGIC='07295c';NIGHTBLUE='07102a'
RED='ce2716';WHEAT='f9ebba';PITCH='1a0e08';CAST='543619';GILT='ffd152'
def walls(e,t,x,y,w,h,a,heel=.91,incline=-.06,power=1.):
    tx.voices(e,t,x+27,y-33,w,h*1.13,('050a17','0e5394','0cd1d1'),-.25,.054,heel*1.53,incline,-64,1.,power)
    tx.voices(e,t,x,y,w,h,(NIGHTBLUE,VIRID,'ebffd9'),.289+.13*a,-.094,heel,incline,-49,1.,power)
def flames(e,t):
    # First frame lets the previous stamp bleed around the fire. Through
    # the slits of the stencil the image is allowed to climb full height.
    dx,dy=travel(t,'flare',775,.98,2.)
    q=times(t,754,803,7.,5.8,1.75)
    e.flood(SOOT)
    deco.litho(e,'chartsIV',999+dx*.51,416+dy*.51,2214,VELLUM,-12,.65)
    e.im('guilloche',1199,632+.56*dy,1928,col='19b690',rot=19*q,alpha=.5)
    e.im('burn',433+dx*.26,461+dy*.32,839,512,KOBE,rot=-6)
    e.disk(1274,654+.18*dy,1045,SOOT)
    dial(e,1274,655+.18*dy,1421,ACID,21*q)
    x=single(t,(749,1406),(766,1164),(781,994),(792,937),(805,822))
    y=single(t,(747,1447),(761,1255),(772,1168),(786,1089),(801,931))
    walls(e,t,x,y,2220,907+296*q,q,1.31,-.103)
    # A physical label behind a second thin flame, protecting the descender.
    vx=settle(t,769,1108,18,18,.261,.56,'critical')
    cx=696+vx+.41*dx;cy=379+.28*dy+vx*-.13
    e.box(cx,cy,1296,301,SOOT,rot=-7)
    e.im('sfire',cx,cy+9,1209,233,VELLUM,rot=-7)
    e.box(cx,cy+189,1189,14,ACID,rot=-7)
    e.im('no7',1728,157,180,133,ACID)
    pr(e,'artistV',1834,448,45,VELLUM,242)
    tx.voices(e,t,917+dx*.201,1293,2299,693,(KOBE,'109674',MINT),-.231,.21,2.13,.103,-21,.83)
    e.box(960,1031,1924,101,SOOT)
    pr(e,'keystrip',458,1028,736,VELLUM)
    pr(e,'chip7',1571,1027,479,ACID)
    ink(e,.28,.088,.025,.106,(1182,543))
def pyre(e,t):
    dx,dy=travel(t,'wall',806,.87,.766)
    u=times(t,790,828,5.6,4.4,1.27)
    e.flood(ACID)
    e.im('matrix',846+dx*.89,430+.43*dy,1960,col=SOOT,rot=-10)
    e.im('guilloche',1367+dx*.91,483+.41*dy,1312,col=KOBE,rot=13*u)
    # Extreme detail of four letters rising in a single long throw.
    x=947+.318*dx;y=494+dy*.51
    edgeword(e,'wall',x+24,y+19,1824,799,KOBE,SOOT,-6,17)
    e.im('wall',x,y,1824,799,SOOT,rot=-6)
    e.mask('wall',x,y,1824,799,rot=-6)
    e.im('cirrus',1058+dx,637+dy*.799,2139,col=SOOT,hi=KOBE,contrast=1.83)
    e.im('colophon',x,430+dy*.68,2239,271,VELLUM,rot=-6,alpha=.67)
    e.unmask()
    walls(e,t,991,1297+dy*.212,2124,573+481*u,u,1.13,-.021,.97)
    e.box(1495,250+.095*dy,626,181,SOOT,rot=-6)
    e.im('sfire',1494,249+.095*dy,566,119,ACID,rot=-6)
    e.box(119,460,101,643,SOOT)
    e.im('mark7',119,219,86,col=ACID)
    pr(e,'vert7',119,493,61,VELLUM,387)
    e.im('no7',119,708,65,48,ACID)
    e.im('record',956,1001+dy*.17,1498,54,VELLUM,rot=-6)
    ink(e,.24,.065,.02,.065,(1021,583))
def crestFire(e,t):
    dx,dy=travel(t,'wall',828,1.,1.38)
    u=at(t,813,843)
    e.flood(SOOT)
    e.im('sfire',833+dx*.29,471+dy*.82,2476,589,'055267',rot=-9)
    e.im('rosette',1111,572+dy*.14,1862,col=ACID,alpha=.43)
    x=781+dx*.42;y=656+dy*.46
    w=2224
    # The leading edge propagates against local line normals. Once open,
    # horizontal slices collapse into the original fine copperplate hatch.
    tx.veins(e,t,'mane',x,y,w,w/1.5,0,(VELLUM,SOOT,'ffa132','fc290d'),
             .91-.8*u,1,1.29,1.44,bands=298.)
    tx.voices(e,t,702+dx*.21,1230+dy*.14,2061,902-419*u,(SOOT,'11766d',ACID),-.22,.17,1.276,.113,-56)
    ox=x+.199*w;oy=y-.287*w/1.5
    e.disk(ox,oy,61,'f9a92c')
    sparkle(e,ox,oy,45,SOOT,92)
    pr(e,'artistV',1806,568,65,VELLUM,419)
    e.im('burn',238,185,345,182,ACID)
    ink(e,.31,.087,.025,.109,(1083,364))
def lionpose(t):
    # The eye stays in register, while the nose and strands cross the gate
    # at different speeds. This is one sustained withdrawal, not a scale loop.
    dx,dy=travel(t,'mane',847,1.,1.44)
    s=single(t,(821,4310),(833,3138),(844,2299),(853,1892),(868,1646),(875,1588))
    tx=1091+.205*dx;ty=267+.182*dy
    x=tx-.199*s;y=ty+.287*s/1.5
    return x,y,s,tx,ty
def roar(e,t):
    dx,dy=travel(t,'mane',847,1.,.38)
    x,y,s,eyeX,eyeY=lionpose(t)
    u=times(t,825,870,5.,4.7,1.49)
    e.flood(KOBE)
    deco.musicgrid(e,t,998+.49*dx,512+.36*dy,2071,CAST,VELLUM,-11,.86)
    e.im('guilloche',eyeX,eyeY+71,1465,col=VELLUM,rot=14.+27*u,alpha=.53)
    e.im('mark8',384+dx*.59,201+dy*.33,939,col=GILT,rot=18.)
    # Keep the mane on a warm paper reserve with a dark cut line.
    e.disk(x+128,y-5,1518,ACID)
    e.im('mane',x+21,y+19,s,s/1.5,WHEAT,contrast=1.28)
    e.im('mane',x,y,s,s/1.5,SOOT,contrast=1.38)
    # Missing tips become active trails only in the wake.
    tx.veins(e,t,'mane',x,y,s,s/1.5,0,(SOOT,VELLUM,RED,GILT),.531-.51*u,.92,1.147,.71,True,bands=259.)
    d=46*s/2090
    e.disk(eyeX,eyeY,d,SOOT)
    e.disk(eyeX,eyeY,d*.66,'83fbff')
    sparkle(e,eyeX,eyeY,.35*d,VELLUM,d*1.34)
    dial(e,eyeX,eyeY,287,VELLUM,-21.-74*u,.85)
    deco.rangefinder(e,t,eyeX,eyeY,112,SOOT,ACID,-17,.81)
    e.box(1743,534,274,829,SOOT,rot=5)
    seal(e,6,t,1765,273,212,ACID,SOOT,5)
    pr(e,'vert8',1738,570,98,VELLUM,362,5)
    pr(e,'artistV',1719,843,42,ACID,187,5)
    e.box(497,865,884,131,SOOT,rot=-8)
    e.im('kingLine',493,861,779,84,VELLUM,rot=-8)
    e.im('mark8',1464,965,123,col=VELLUM)
    ink(e,.28,.034,.027,.04,(eyeX,eyeY))
def regal(e,t):
    # With the king's seal the instrument is seen all at once.
    dx,dy=travel(t,'roar',879,.98,1.26)
    u=times(t,855,900,4.3,6.2,1.78)
    e.flood(VELLUM)
    e.im('matrix',1298+.48*dx,533+.536*dy,924,col='8a7945')
    deco.litho(e,'chartsIV',751+dx*.37,512+dy*.53,1973,SOOT,-9,.83)
    e.im('rosette',1045+.26*dx,488,1785,col=KOBE,rot=16*u,alpha=.6)
    # Postage and typography rotate about separate ink jigs.
    x=1269+.191*dx;y=532+.22*dy
    tilt=-7+4*u
    with mount(e,Link(x,y,tilt,.903)):
        stamp(e,None,2,0,0,987,1015,ACID,SOOT,0)
        e.cut(0,-31,812,785)
        e.disk(0,-21,1148,ACID)
        e.im('guilloche',-11,0,1109,col=KOBE,rot=67*u)
        e.im('mane',-222,1,1258,839,SOOT,contrast=1.52)
        e.im('mane',-222,1,1258,839,KOBE,alpha=.24,dots=4)
        e.uncut()
        e.im('kingJP',6,386,444,78,VELLUM)
        e.im('postno',300,-310,176,col=KOBE)
        e.disk(25,-238,22,'aaf7ff')
    e.im('sines',1371,700,832,193,KOBE,rot=-17,alpha=.92)
    e.im('seal6',1594,680+dy*.086,568,col=KOBE,rot=-22+14*u)
    z=settle(t,871,1199,18,19,.255,.416,'critical')
    d=settle(t,874,881,19,17,.302,.61)
    e.box(565+z,342,1014,285,SOOT,rot=-8)
    e.im('king',479+z,359,747,212,VELLUM,rot=-8)
    e.im('of',932+z,285,144,125,ACID,rot=-8)
    edgeword(e,'lion',541+d,609,979,325,KOBE,SOOT,-8,9)
    pr(e,'chip8',343,870,463,SOOT)
    deco.litho(e,'tickerIV',401,967,577,SOOT)
    e.box(1841,455,92,548,SOOT)
    pr(e,'artistV',1841,464,56,ACID,337)
    ink(e,.224,.036,.02,.06,(1076,353))
def pupil(e,t):
    dx,dy=travel(t,'glass',901,1.,1.47)
    e.flood(ACID)
    u=times(t,888,920,5.7,5.,1.5)
    x=928+.71*dx;y=522+.41*dy
    w=7413.
    e.im('mane',x-.199*w,y+.287*w/1.5,w,w/1.5,SOOT,contrast=1.46)
    e.disk(x,y,487,SOOT)
    e.im('dial',x,y,635,col=VELLUM,rot=23+111*u)
    e.im('rosette',x,y,529,col=KOBE,rot=-52*u)
    e.disk(x,y,293,'095696');e.disk(x,y,211,SOOT)
    e.im('mark9',x,y,178,col='abffff',rot=31*u)
    e.im('star',x+45,y-57,138,339,VELLUM)
    e.box(365,979,633,119,SOOT)
    pr(e,'chip8',368,980,572,VELLUM)
    e.box(1638,166,409,137,SOOT,rot=-9)
    e.im('glass',1638,166,362,32,ACID,rot=-9)
    ink(e,.226,.075,.02,.122,(x,y))
DRAW=dict(flames=flames,pyre=pyre,crest=crestFire,roar=roar,regal=regal,pupil=pupil)
