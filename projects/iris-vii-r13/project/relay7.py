"""Tiny courier of the night. Paper changes hands on the projection
plane only during a splice. All the mechanical folds remain in their
own perspective and on the local clocks used by the individual leaves.
"""
from dispatch6 import *
from tide7 import el
from enamel7 import solar
from math import sin,cos,radians,hypot,atan2,degrees
PASS=float(os.getenv('IRIS_TRANSFER',1))
PATH={
 'post':[(728,739,839,0.),(734,839,730,.23),(740,1162,559,.69),
     (744,1201,541,.84),(749,1197,655,1.),(753,1186,642,.89),(757,1183,554,.79),
     (761,1173,469,.7),(765,1131,570,.81),(770,1071,709,.9),
     (775,1068,723,.89),(782,1074,533,.803),(788,1170,346,.76),
     (792,1263,145,1.09),(796,1344,93,1.18),(801,1530,177,1.),
     (807,1668,341,.78),(812,1647,412,.81),(818,1481,393,.884),
     (823,1308,312,.864),(827,1244,256,.831),(831,1293,237,.813),
     (835,1356,278,.703),(838,1320,293,.681),(842,1182,310,.583),
     (846,1109,319,.47),(850,1078,322,.459),(854,1051,325,.456),
     (858,1030,328,.453),(862,1006,331,.461),(865,1039,316,.49),
     (869,1057,182,.51),(876,1067,181,.589),(880,1142,185,.679),
     (885,1429,194,.854),(889,1461,227,.896),(891,1381,287,.841),
     (895,928,428,.467),(898,853,481,.19),(903,903,502,0.)],
 'paper':[(279,1475,588,.0),(283,1554,553,.64),(288,1715,491,.89),
     (295,1570,516,1.),(302,1218,593,.917),(308,841,664,1.1),
     (316,819,612,.78),(323,738,517,.627),(333,577,556,.761),
     (342,455,555,.79),(350,427,537,.617),(358,615,504,0.)]}
def point(t,name='post'):
    pairs=PATH[name]
    from express import star
    x,y,s=star(t,*(single(t,*[(f[0],f[j]) for f in pairs])for j in (1,2,3)),name)
    if name=='post' and 802.<t<821.:
        import kings4
        # Between flame and eclipse the disappearing seal enters the iris.
        a,b=kings4.pupil(t,False)
        w=kings4.ease(t,802.,808.)*(1.-kings4.ease(t,812.,821.))
        x+=w*(a-x)*(.165+.835*kings4.ease(t,805.,808.))
        y+=w*(b-y)*(.557+.443*kings4.ease(t,805.,808.))
    return x,y,s
def letter(e,x,y,w,ang,b,g,p,cl=1.,tips=True):
    if w<=2.:return
    with mount(e,Link(x,y,ang,w/108)):
        e.box(0,0,119,81,b)
        e.box(0,0,106,68,p)
        e.path(-52,-32,0,4,6.1,b)
        e.path(52,-32,0,4,6.1,b)
        e.path(-52,31,-15,0,3.7,b)
        e.path(52,31,15,0,3.7,b)
        e.disk(0,1,28,g)
        if tips:
            e.disk(0,1,166,g,stroke=2.6)
            e.disk(0,1,157,p,stroke=1.73)
            for i in (-1,1):
                e.path(0,i*72,0,i*96,2.8,p)
                e.path(i*73,0,i*96,0,2.8,p)
def paperclip(e,t):
    if not (279.<t<358.) or not PASS:return
    x,y,s=point(t,'paper')
    r=single(t,(279,-14),(292,-12),(304,-8),(309,-1),(316,11),(326,25),(333,19),(349,-6),(359,-8))
    # The tail of the bill is drawn out ahead of the film. No new traverse or
    # head shake at the original joins. A short changing edge becomes the belt.
    op=fall(t,280,289,2.)*(1.-at(t,318,334))
    k=single(t,(276,81),(284,426),(291,895),(298,1232),(307,2237),(315,1941),(325,1244),(342,453))
    if op>0:
        e.cut(998,542,2132,1120)
        with mount(e,Link(x,y,r,1)):
            base=VELLUM if t<316 else 'ffda03'
            dark='210d28' if t<316 else '0d0c18'
            e.box(k/2-24,5,k,119,dark,alpha=op)
            e.box(k/2-24,0,k,102,base,alpha=op)
            el(e,'edge',k/2+17,0,k+82,dark,101,alpha=op)
        e.uncut()
    if s>.03:
        letter(e,x,y,s*135,r,SOOT,'ea2859' if t<316 else 'f52859',VELLUM)
        if rail.DETAIL:
            for j in (1,2,3):
                xx,yy,ss=point(t-j*1.19*rail.TRAIL,'paper')
                e.disk(xx+91+j*36,yy-24,9.45*s,SOOT)
def lantern(e,t):
    if not (729.<t<821.) or not PASS:return
    x,y,s=point(t)
    g=max(0.,min(1.,(809.3-t)/4.22))
    s*=g*g*(3.-2.*g)
    if s<=.003:return
    k=single(t,(731,-35),(748,-13),(758,1),(779,23),(793,4),(810,43),(831,-6),(857,13),(874,-27),(889,11),(903,2))
    # Light burns around a folded square, then the four-point seal remains.
    c1='f9eed3' if t<756 else 'aaffdd' if t<828 else '80f4ff'
    c2='152142' if t<815 else '190d11'
    if rail.DETAIL:
        # Four fine trails sampled at past times. Ruled marks converge
        # at the same seal. They are released when the lion opens its eye.
        for j in range(4):
            a1=1.28**j
            xx,yy,ss=point(t-1.24*a1*rail.TRAIL)
            for count in range(1,6):
                xx2,yy2,ss=point(t-(1.24+.68*count)*a1*rail.TRAIL)
                offset=j*2.81
                if hypot(xx2-xx,yy2-yy)>=.57:
                    e.path(xx,yy+offset,xx2,yy2+offset,1.57 if j else 4.9,c1 if j<2 else '43cfde',alpha=(1.-.172*count)*s*.85)
                xx=xx2;yy=yy2
    if s>.04:
        e.disk(x,y,114*s,c2)
        e.disk(x,y,105*s,c1,stroke=2.2)
        e.disk(x,y,126*s,c1,stroke=1.1)
        if t<754.2:
            letter(e,x,y,71*s,k,c2,'f45764',c1,tips=False)
        else:
            spark(e,x,y,89*s,c1,None,k)
            e.disk(x,y,10*s,'fb5578')
def seat(t):
    x=single(t,(1082,209.),(1093,681),(1101,869),(1113,978),(1121,1048),(1127,982),(1132,924))
    y=single(t,(1084,924.),(1094,599.),(1107,510.),(1120,447.),(1127,525.),(1130,587.))
    if t>1121.:
        dx,dy=travel(local(1126,t),'post',1145,.93,1.87)
        u=at(t,1121,1134)
        ease=u*u*(3.-2.*u)
        x+=ease*(956+.237*(dx+253)-x)
        y+=ease*(515+.212*dy-y)
    from express import seal
    return seal(t,(x,y))
def delivery(e,t):
    if t<1093:return
    # A physical fold unfolds over the pearl and leaves a small print.
    # Keep the print in screen space while the last eye changes stock.
    x0,y0=seat(t)
    off=single(t,(1091,-712),(1097,-455),(1103,-317),(1107,-234),(1111,-47),(1114,2),(1117,0),(1126,0))
    lift=single(t,(1091,100),(1097,-57),(1103,21),(1107,61),(1110,23),(1114,-2),(1117,0),(1126,0))
    x=x0+off;y=y0+lift
    end=single(t,(1120,0),(1126,0),(1129,.016),(1133,.434),(1138,.975),(1140,1.028),(1145,1.002),(1152,1.))
    x+=(211.-x)*end;y+=(184.-y)*end-111.*sin(end*3.1415926)
    k=single(t,(1092,-42),(1106,-12),(1112,7),(1115,-4),(1122,-6),(1130,-7),(1136,-21),(1145,-9),(1155,-10))
    d=single(t,(1093,0.),(1099,51),(1105,94),(1111,118),(1116,132),(1119,151),(1122,136),(1129,183),(1136,114),(1141,86),(1146,92),(1157,91))
    if d<1:return
    b,p,g='1a123d','fff3cc','ce233b'
    op=fall(t,1110,1115,1.7)
    if op>0:
        e.disk(x,y,d*1.568,b,alpha=op)
        e.disk(x,y,d*1.517,g,alpha=op)
        e.disk(x,y,d*1.364,p,stroke=d*.027,alpha=op)
        with mount(e,Link(x,y,k,d/108.)):
            for j in range(26):
                a=radians(j*360/26.)
                e.disk(80*cos(a),80*sin(a),3.5,p,alpha=op)
    if rail.DETAIL and t>1131.:
        u=fall(t,1131,1145,3.21)
        with mount(e,Link(x,y,-9.,1)):
            for j in (-1,0,1):
                xx=59.;yy=2+j*9
                for m in range(1,28):
                    z=m/27*u
                    xx2=59+226*z;yy2=2+9*j+6.1*sin(z*13.34)
                    e.path(xx,yy,xx2,yy2,1.96,b)
                    xx,yy=xx2,yy2
            dy=settle(t,1134,-230,15,13,.244,.483)
            if STRONG:el(e,'toyou',190,-41+dy,184,b,46,alpha=u)
            el(e,'postnote',180,39+dy,208,g,20,alpha=u)
    letter(e,x,y,d*.864,k,b,g,p,tips=False)
    spark(e,x,y,d*.31,'fffece',None,k)
    if rail.DETAIL and op>.95:
        with mount(e,Link(x,y,k,d/108.)):
            e.disk(42,23,34,b)
            e.disk(42,23,30,'8affe2')
            e.path(34,23,41,29,3.9,b)
            e.path(41,29,51,16,3.9,b)

def layer(e,t):
    if PASS:
        e.reset()
        if 279<t<358:paperclip(e,t)
        if 729<t<903:lantern(e,t)
        if t>1093:delivery(e,t)
