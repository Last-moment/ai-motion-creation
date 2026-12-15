"""One stamp strip. A 3D path sampled by length, not by curve knot."""
from dispatch6 import *
from easel import shader,gl
import numpy as np
import express
from opticsbench import achene
from enamel7 import jewel,die,crown,relic
from tide7 import el,closeup,rub,pin,azimuth
from afterdark import fieldtrip
PRESS=float(os.environ.get('IRIS_POSTBAG','1'))
def arcmap():
    chain=np.array([
      [-716,1028,-.71],[-318,918,-.73],[141,798,-.71],[494,329,-.54],
      [856,-152,-.34],[166,57,.09],[196,408,.22],
      [237,928,.43],[917,1001,.67],[1484,834,.78],
      [2092,655,.79],[1537,53,.32],[1264,205,-.22],
      [985,357,-.71],[1603,538,-.73],[2584,-133,-.39]],dtype=float)
    xx=np.linspace(0.,1.,257).reshape(-1,1)
    a=1-xx
    M=np.column_stack((a**3,3*a*a*xx,3*xx*xx*a,xx**3))
    raw=np.vstack([M@chain[j:j+4]for j in range(0,15,3)])
    cum=np.r_[0,np.linalg.norm(np.diff(raw,axis=0)*np.array([1.,1.,337]),axis=1).cumsum()]
    return np.ascontiguousarray(np.column_stack([np.interp(np.linspace(0.,cum[-1],1024),cum,f)for f in raw.T]),dtype='f4')
def ribbon(e,t,x,y,k,w,jump,top=False):
    if not PRESS:return
    if not hasattr(e,'mailroute'):
        p=e.gl.program(vertex_shader=shader('courier.vert'),fragment_shader=shader('courier.frag'))
        path=e.gl.texture((1024,1),3,arcmap(),dtype='f4')
        path.repeat_x=False;path.repeat_y=False;path.filter=(gl.LINEAR,gl.LINEAR)
        e.mailroute=p,e.gl.vertex_array(p,[]),path
        p['mail']=5;p['signet']=6;p['course']=7
    p,va,route=e.mailroute
    p['sc']=(x,y,k,w)
    p['over']=int(top)
    e.raise_depth()
    e.gl.enable_only(gl.BLEND|gl.DEPTH_TEST)
    e.gl.depth_func='<='
    route.use(7)
    for i,j in enumerate(inkflight.STACK):
        sheet=key(j)
        valid=inkflight.WRAP and sheet in e.texs
        e.texture(sheet if valid else 'no0').use(5)
        e.texture('no'+str(i)).use(6)
        p['adv']=(e.f,i,jump,float(valid))
        va.render(gl.TRIANGLE_STRIP,vertices=130)
    e.reset()
def circuit(e,t):
    b,p,g,r=SOOT,VELLUM,ACID,'eb422b'
    a=at(e.f,1085,1135)
    x,y=pos(t)
    e.flood('19082c')
    import layers
    layers.bed(e,1093,t)
    e.im('sines',1241-611*a,614,2604,927,KOBE,rot=-23,alpha=.194 if express.passage.DESIGN else .445)
    chart(e,t,1,1011,527,1561,KOBE,VELLUM,3,.674)
    el(e,'sky_post',953,523,1223,'ccafff',r=-24+81*a,alpha=.67)
    fieldtrip(e,t,964,515,a)
    # The run lifts and twists under the friction of the initial slip.
    j=single(e.f,(1076,-1.08),(1085,-.462),(1091,-.19),(1096,-.079),(1104,-.01),(1113,.061),(1120,.224),(1131,.961),(1136,1.18))
    s=single(e.f,(1080,1.673),(1092,1.269),(1104,1.044),(1110,.964),(1119,.801),(1125,.478),(1130,.082),(1138,.01))
    ribbon(e,t,943+71*(y-540)/85.,524,s,311,j)
    e.raise_depth()
    # The actual physical eye of a stamp has become the focus.
    # The wing and the particle caption pass behind the foil seal.
    u=single(e.f,(1085,.02),(1091,.29),(1097,.831),(1104,.99),(1118,1.082),(1125,1.568),(1133,2.517))
    si=single(e.f,(1083,.02),(1091,.29),(1097,.81),(1104,1.),(1117,.957),(1126,.693),(1132,.06))
    from relay7 import seat
    X,Y=seat(e.f)
    ang=single(e.f,(1087,-91),(1095,-59),(1105,17),(1113,66),(1123,211),(1141,310))
    for i in (2,1,0):
        e.im(None,X,Y,(1181+i*32)*u,(382+i*11)*u,g if i==1 else b,kind=3,rot=-6)
    if rail.DETAIL:
        import passage
        if not passage.DESIGN:e.im('guilloche',X,Y,876*u,394*u,g,rot=-6,alpha=.39)
        e.im(None,X,Y,822*u,351*u,b,kind=3,rot=-6)
    e.disk(X,Y,392*u,b)
    el(e,'shell',X,Y,429*u,g,r=ang,alpha=.71)
    e.disk(X,Y,323*u,b)
    e.disk(X,Y,316*u,r,stroke=6*u)
    dial(e,X,Y,305*u,p,ang*1.2)
    e.disk(X,Y,248*u,'382279')
    jewel(e,t,X,Y,232*u,.4+ang*.012,618.,('351665','b6fff1','9cc8ff'))
    spark(e,X,Y,111*u,p,None,ang*.38)
    with mount(e,Link(X,Y,-6,u)):
        runner(e,t,1092,-558,0,-224,0,p,r,.43)
        runner(e,t,1095,224,0,558,0,p,r,.61)
        e.im('swift',-335,0,174,col=p,rot=-14)
        spark(e,332,0,66,r)
    ribbon(e,t,943+71*(y-540)/85.,524,s,311,j,True)
    e.raise_depth()
    d=glide(e.f,1088,1101);out=at(e.f,1117,1130)
    fx=X+102+settle(t,1099,-733,17,18,.289,.366)
    fy=Y+284+single(e.f,(1083,431),(1097,0),(1116,0),(1127,-129),(1134,-206))
    if STRONG:
        e.box(fx,fy,519*si,111*si,b,rot=-6,alpha=1.-out)
        tx.particles(e,t,fx,fy,443*si,73*si,(VELLUM,ACID,'ffb443'),d,out,1.73,1.,.021,which=2,lean=-.105)
    if rail.DETAIL:
        with mount(e,Link(fx,fy,-6.,si)):
            if 1096.<e.f<1113.5:
                e.box(-10,78,419,47,b)
                el(e,'twelve',-10,78,392,g,17)
        el(e,'credits',156,986,176,p,36)
        azimuth(e,t,1108,340,937,0,1.07,g,r)
        if e.f<1118:pin(e,1752,968,g,r,.82)
    ink(e,.224,.047,.022,.059,(x,y))
    e.pins[1093]=(X,Y)
    import layers
    layers.face(e,1093,t,X,Y)
LAST=os.getenv('IRIS_END','cream')
def imprint(e,t):
    # Beyond the ink swath. The entire composition is tied to one pearl.
    a=fall(e.f,1121,1169,2.4)
    b,p,cast,g=('100c20','fff0d6','7662f5','a9ffde') if LAST=='midnight' else ('fbf2de','141436','5546bb','e9463a')
    dx,dy=travel(t,'post',1145,.93,1.87)
    from relay7 import seat
    x,y=seat(e.f)
    L=single(e.f,(1112,5468),(1125,3643),(1132,2136),(1139,1672),(1153,1458),(1176,1398))
    diam=L*.1481
    c=single(e.f,(1118,-178),(1127,-139),(1137,-67),(1147,-44),(1176,-29))
    slide=single(e.f,(1117,862),(1127,584),(1134,122),(1145,6),(1154,2.2),(1180,1.3))
    import express
    # The eye is held by its centre while the last strip closes through it.
    L+=(single(e.f,(1116,6823),(1124,4941),(1129,3067),(1135,1792),(1141,1539),(1148,1441),(1164,1418),(1187,1418))-L)*express.K
    diam=L*.1481
    slide+=(single(e.f,(1116,1172),(1124,899),(1133,104),(1145,4),(1157,1.15),(1180,1.15))-slide)*express.K
    e.flood(b)
    import layers
    layers.bed(e,1126,t)
    # One track of the folded strip straightens out in the press.
    R=1951-147*a
    e.box(x,y,R,slide,cast)
    if slide>6.5:
        e.cut(x,y,R,slide)
        e.im('cirrus',771+dx,511,2157,col=b,hi=cast,rot=-11,contrast=1.13,alpha=.95)
        el(e,'staves',x,y+22,R,p,384,-6)
        e.uncut()
    e.disk(x,y,L*.909,p,h=L*.403,stroke=1.4,rot=-8)
    e.disk(x,y,L*.918,cast,h=L*.414,stroke=1.6,rot=-8)
    # Very fine mechanical tracing turns on a different axis from the leaves.
    el(e,'sky_post',x,y,L*.626,cast,r=c,alpha=.65)
    die(e,x-6,y+5,L,p,0.)
    e.disk(x,y,diam*1.598,b)
    e.disk(x,y,diam*1.540,p,stroke=2.1)
    e.im('guilloche',x,y,diam*1.574,col=cast,rot=-c)
    dial(e,x,y,diam*1.427,p,c*1.27)
    e.disk(x,y,diam*1.201,b)
    e.disk(x,y,diam*1.038,g,stroke=2.5)
    jewel(e,t,x,y,diam,2.19+c*.012,621.,('171747','eaffee','adc8ff'))
    spark(e,x,y,diam*.443,g,None,43-43*a)
    if rail.DETAIL:
        crown(e,t,x,y,diam*.947,cast,g,27-.07*c,9)
        el(e,'staves',x-.42*L,y+44,546,p,108,-8,alpha=.67)
        # Twelve colour proofs live on a single arc, clear of the signature.
        for j in range(12):
            xx=x+L*.432*cos(radians(177+j*14.-8))
            yy=y+L*.264*sin(radians(177+j*14.-8))
            z=settle(e.f-rail.TRAIL*j*.56,1138,-355,19,21,.228,.322)
            layers.proof(e,j,xx,yy+z,b,p,g)
        # Reserve the first cell for the travelling cancellation.
        el(e,'credits',1694,179,211,p,39)
        azimuth(e,t,1138,1668,223,0,.784,p,g)
        txt(e,'camellia',1694,126,271,p,21,minor=True)
        q=settle(e.f-2.17*rail.TRAIL,1142,475,18,17,.235,.41)
        yy=916+q;xx=218
        spark(e,xx-86,yy-4,35,g)
        if STRONG:ct(e,'logo',xx+28,yy,161,p,51)
        el(e,'irisjp',xx+187,yy,71,p,38)
        runner(e,e.f,1130,101,yy+47,507,yy+47,p,g,4.3)
        el(e,'engraved',304,yy+73,412,p,17)
    z=settle(e.f-rail.TRAIL*1.12,1138,1736,22,21,.212,.43)
    with mount(e,Link(1428+.5*z,898,-7,1)):
        # One italic signature, away from the centre of the plate.
        e.box(0,5,812,93,b)
        closeup(e,'mwm',-6,-1,749,69,p)
        runner(e,e.f,1132,-428,57,409,57,p,g,2.7)
        if rail.DETAIL:el(e,'caption',258,92,287,p,43)
    ink(e,.169,.027,.021,.026,(x,y))
    e.pins[1126]=(x,y)
    import layers
    layers.face(e,1126,t,x,y)
DRAW={'returning':circuit,'starpost':imprint}
