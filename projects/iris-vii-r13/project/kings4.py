"""The emerald despatch. Frames 798–917, with no cut between guards and crane.
The sun and title are behind three separately placed reliefs. The letter
unfolds around its own hinges and passes the observer inside the crystal.
Camera and stage are both in gate units, with positive z toward the lens.
"""
from math import cos,sin,pi,radians,degrees,exp,atan2,hypot
from functools import lru_cache
from easel import shader,gl
from station import sparkle,poly,field,vec,corner,ink
from score import carry
from passage import xy
from nulls import Link,mount,attach,clamp
import numpy as np
import hand6,paper6,regalia6,regulus8
HERO=(-369.0, 84.0, 0.944)
F=2016.
GOLD='ffc434';LIGHT='fff2ae';INDIGO='192522';JET='180d13'
RUBY='c32019';TEAL='71fcf4';BARK='432515'
def ease(t,a,b):
    r=clamp((t-a)/(b-a))
    return r*r*(3.-2.*r)
# Camera centre in world coordinates at the plane of the messenger.
# A running entrance is followed by only one long arc of approach.
CAM=((804,696,977,16,-43),(811,728,569,-12,-63),
     (816,578,293,-54,-49),(820,316,128,-66,-29),
     (824,103,61,-39,-8.4),(829,-11,36,-12,-3.2),
     (835,-48,23,-2,-1.3),(844,-46,13,1.6,-1.3),
     (852,-18,3,6,-1.8),(858,48,-21,17,-5.3),
     (864,182,-67,25,-9),(871,334,-119,17,-5),
     (880,438,-153,8,-2.1),(890,536,-165,14,-1.2),
     (897,646,-169,16.1,-.3),(904,763,-170,18,-.7),
     (910,883,-179,22,-2.2),(919,1093,-210,25,-4))
RANGE=((804,919,16),(811,1139,56),(816,1490,83),(820,1811,68),
       (826,2077,23),(835,2185,6),(845,2208,0),(853,2193,-4.1),
       (861,2104,-21),(868,1928,-27),(876,1740,-21),
       (883,1573,-25),(892,1382,-15),(902,1230,-18),
       (910,1043,-27),(919,859,-13))
BANK=((804,-7.,.26),(814,-4.,.361),(824,-.74,.191),
      (836,.49,.032),(850,.76,.04),(860,1.61,.177),(875,4.28,.139),
      (888,5.43,.048),(902,6.27,.128),(919,10.71,.284))
@lru_cache(256)
def carriage(t):
    u,v=xy(CAM,t)
    # Move the shoulder behind the foreground wipe before we reveal it.
    u-=carry(t,((810,0.,0.),(816,103.,27.),(819,154.,0.),
        (824,57.,-22.2),(829,1.7,-1.8),(832,0.,0.))) if t<832. else 0.
    # The runner is still offering the palm. Pan with the freed paper,
    # with no second articulation in the elbow or drop in stage space.
    u+=carry(t,((866.5,0.,0.),(870.,3.8,2.8),(875.,49.,15.5),
        (880.,143.,20.6),(885.,253.,23.5),(890.,376.,26.),
        (895.,517.,29.),(900.,655.,25.8),(907.,804.,16.),(920.,948.,6.)))
    v+=carry(t,((866.5,0.,0.),(869,12.,6.),(873,31.6,3.4),(879,43.7,.91),
        (885,46.,.026),(896,45.1,-.111),(919,42.6,-.06)))
    return u,v,carry(t,RANGE),carry(t,BANK)
def plane(t,z,delta=0):
    x,y,d,r=carriage(t-delta)
    q=F/(d-z)
    ax,ay=Link(0,0,r,q).at(x,y)
    return Link(960.-ax,540.-ay,r,q)
def eye(t):
    return hero(t,694.535,293.178)
def hero(t,xx,yy):
    x,y,s=HERO
    return plane(t,0).at(x+(xx-768)*s,y+(yy-512)*s)
# The sentinel casts a single shadow across flame and sunlight. It begins as
# an extreme close-up. Track from the gate, then release to the moving camera.
CROSS=((797,3430,1860,-192,-134),(802,2455,1194,-181,-129),
       (805,1941,867,-156,-95),(808,1520,624,-122,-66),
       (812,1171,464,-45,-11),(814,1134,469,5,13),
       (819,1320,611,51,33),(824,1548,746,35,16),(830,1660,789,8,2))
SIGHT=((797,2477,-43),(805,2060,-61),(810,1746,-65),
       (815,1448,-51),(821,1191,-31),(827,1071,-9),(832,1045,-3))
CANT=((797,-9,.44),(809,-3.,.56),(817,.53,.26),(829,1.5,.05))
def guard(t,west):
    if west:
        x,y=xy(((804,-981,386,5,3),(817,-863,422,12,0),
                (826,-721,401,16,-3.1),(835,-637,380,5,-1.3),
                (846,-611,372,1,-.4),(855,-604,371,.2,.0),
                (864,-603,391,.4,6),(893,-596,572,.1,6)),t)
        # A three-quarter face. Keep the bridge and both sockets together
        # through the reveal. The group leaves as a single foreground mass.
        lift=carry(t,((812,-84.,0.),(827,-32.,3.9),(840,3.,1.6),
                (853,21.,1.4),(859,63.,11.),(865,134.,9.),(878,146.,.2)))
        drop=ease(t,825.,840.)*(1.-ease(t,854.,866.))
        return x+lift-95.0*drop,y-104+64*ease(t,828,855)+13.*drop,418.,850.,-9.4+5.3*ease(t,821,855)
    x,y=xy(((804,992,261,-16,3),(816,796,298,-7,-2.4),(824,774,272,-.5,-2.6),
            (833,769,255,-.6,-.7),(844,763,251,-.57,.45),
            (854,764,279,1.5,7.7),(861,789,393,5.4,24),(870,874,693,10,33),
            (880,973,954,9,20),(919,1270,1741,8,20)),t)
    z=512.
    # Put the top of the mane below the sleeve before the feather opens.
    x+=carry(t,((818,0.,0.),(829,28.,4.2),(837,134.,16.),(842,207.,12.4),(849,259.,3.96),
              (857,283.,8.),(872,363.,2.1),(890,397.,0.)))
    y+=carry(t,((818,0.,0.),(829,33.,6.8),(837,169.,25.),(843,344.,21.),
              (851,449.,7.),(858,465.,-2.),(872,377.,-3.3),(890,353.,0.)))
    world=(x-216.,y-94.,z,895.,2.7-3.26*ease(t,817,856)+8.94*ease(t,858,874))
    if t>=831.:return world
    u,v,d,roll=carriage(t)
    s=(d-z)/F
    X,Y=xy(CROSS,t)
    begin=(*Link(u,v,-roll,s).at(X-960,Y-540),z,carry(t,SIGHT)*s,carry(t,CANT)-roll)
    v=ease(t,822.,831.)
    return tuple(a+(b-a)*v for a,b in zip(begin,world))

WEST_EYES=((658.,409.),(899.,414.))
def western(t,xy):
    x,y,z,d,a=guard(t,True)
    u,v=Link(x,y,a,d/1254.).at(xy[0]-627.,xy[1]-627.)
    return plane(t,z).at(u,v)

def pupil(t,west):
    if west:return western(t,WEST_EYES[0])
    x,y,z,d,a=guard(t,west)
    s=Link(x,y,a,d/887.)
    u,v=s.at(-33.5,-19.5)
    return plane(t,z).at(u,v)

def sentry(e,t,west=False):
    if t<798. or t>882.:return
    u,v,z,w,r=guard(t,west)
    if v-w*.5>1301:return
    relief(e,t,'guardian_west' if west else 'eclipse_guard',2 if west else 3,u,v,z,w,r)
    if west:
        amber=[western(t,pair) for pair in WEST_EYES]
    else:
        A=Link(u,v,r,w/887.)
        amber=[plane(t,z).at(*A.at(*s))for s in ((-33.5,-19.5),(-205.5,51.5))]
    regulus8.guard(e,t,*amber,west)
    a=exp(-((t-(834 if west else 818.5))/2.5)**2)
    if west:
        glint(e,t,*western(t,WEST_EYES[0]),.153*a,.766)
        glint(e,t,*western(t,WEST_EYES[1]),.078*exp(-((t-835.)/2.65)**2),.55)
    else:glint(e,t,*pupil(t,False),.42*a,1.29)

def letter(t):
    return paper6.origin(t,carriage)
def point(t):
    x,y,z=letter(t);return plane(t,z).at(x,y)
def fixation(t):
    # Eye travel and head cant are solved separately. The motion starts under
    # the closing lids and ends before the picture in the hand is fully open.
    f=t-1.9
    px,py,pz=letter(f)
    x,y,s=HERO
    camX,camY,d,bank=carriage(f)
    dx=camX+(px-camX)*d/(d-pz)-(x-4.*s)
    dy=camY+(py-camY)*d/(d-pz)-(y-247.5*s)
    side=ease(t,833.67,839.62)
    a=atan2(dy,dx)+.3012
    return (1.-side)*(-.67)+side*13.82*cos(a), (1.-side)*.45+side*(9.76*sin(a)-1.86),side
def prepare(e):
    if not hasattr(e,'assembly4'):
        p=e.gl.program(vertex_shader=shader('sanctum.vert'),fragment_shader=shader('sanctum.frag'))
        p['surface']=0
        v=e.gl.buffer(reserve=24*96,dynamic=True)
        vao=e.gl.vertex_array(p,[(v,'3f 2f 1f','space','paper','sheen')])
        b=e.gl.program(vertex_shader=shader('screen.vert'),fragment_shader=shader('savanna.frag'))
        e.assembly4=(p,v,vao,b,e.gl.vertex_array(b,[]))
    return e.assembly4
def expose(e,t,key,role,vertices):
    p,v,vao,*_=prepare(e)
    u,w,d,ang=carriage(t)
    p['camera']=u,w,d
    p['banking']=cos(radians(ang)),sin(radians(ang))
    p['role']=role
    p['glance']=fixation(t) if role==0 else (0.,0.,0.)
    p['light']=(t-844,ease(t,852,869),-950.+(t-824.)*54.,.71)
    a=np.asarray(vertices,dtype='f4')
    v.write(a.tobytes())
    e.texture(key).use(0)
    vao.render(gl.TRIANGLES,vertices=len(a))
def relief(e,t,key,role,x,y,z,w,r,aspect=1.):
    s=Link(x,y,r,w)
    a=[(*s.at(u-.5,(v-.5)*aspect),z,u,v,1.) for u,v in ((0,0),(1,0),(0,1),(1,0),(1,1),(0,1))]
    if role==0:
        def seam(u,v):
            return (*s.at(u-.5,(v-.5)*aspect),z,u,v if v<=.729 else .729+(v-.729)*.41125,1.)
        a=[seam(*coord) for top,bottom in ((0.,.729),(.729,1.37)) for coord in
           ((0.,top),(1.,top),(0.,bottom),(1.,top),(1.,bottom),(0.,bottom))]
    expose(e,t,key,role,a)
# Foliage and gold particles carry the virtual depth of the camera. All
# distance units are the same as the 3D projection, also for the seal.
def crown(e,t):
    d=plane(t,-466.)
    u,v=d.at(-15.,-349.)
    p,vbo,vao,b,sky=prepare(e)
    b['sun']=u,v,d.s,1.
    b['wind']=(d.x*.27-231,d.y*.27-176,(t-811)*.044,exp(-((t-825)/5.3)**2))
    e.gl.enable_only(0);sky.render(gl.TRIANGLES,vertices=3);e.reset()
    with mount(e,d):
        e.disk(-13,-269,1352,'fff3a5',stroke=1.96,alpha=.72)
        e.disk(-13,-269,1336,'6f5016',stroke=1.48,alpha=.83)
        e.im('vii/sky_king',-13,-269,1316,col='b54208',rot=-26+(t-836)*.397,alpha=.405)
        for i in range(37):
            a=(i-1)*360/37+(.32 if i%2 else .46)*(t-823.)
            p1=vec(-13,-269,679,a);p2=vec(-13,-269,697+(i*13%85),a)
            e.path(*p1,*p2,1.62 if i%2 else 1.18,LIGHT,alpha=.65)
            if i%6==0:sparkle(e,*p2,21,LIGHT,r=a)
    # Two narrow pennants along the jungle's edge. Their trailing foil
    # stays behind the figures and the moving letter.
    d=plane(t,-314.)
    h=carry(t,((808,1262,-178),(818,227,-49),(827,38,-8),(840,0,-.9),(851,-14,-2),
               (862,-126,-21),(873,-494,-36),(900,-1388,-39)))
    with mount(e,d):
        for side in [-1,1]:
            with mount(e,Link(side*(1010.+.07*h+156.*ease(t,828,849)),-114.+.21*h,-side*15.,1.)):
                e.box(0,0,93.,1713,'af1d0b',alpha=.918)
                e.box(39*side,0,6.,1713,'f45126')
                e.box(-32*side,0,1.83,1713,LIGHT)
                e.im('stripes',-16*side,-82+1.24*h,1514,12,'ffbf40',rot=90.,alpha=.84)
                for i in range(9):
                    j=116*i-600+h*.37
                    e.disk(1,j,51,LIGHT,stroke=1.67,alpha=.73)
                    e.im('vii/sky_king',1,j,42,col=LIGHT,rot=i*14.-t*.67,alpha=.93)
                for i in range(3):
                    e.box(side*(68+14*i),h+118.,1.57,836.-37*i,LIGHT,alpha=.57)
    # circular engraving comes into focus behind the folded letter
    dx,dy=point(t)
    g=ease(t,832,860)
    q=plane(t,-86)
    B=q.at(612.,-244.)
    glow=ease(t,836.,850.)
    if glow<.003:return
    R=q.s*(273.+181.*g+224.*ease(t,872,902))*glow
    xx,yy=B[0]+(dx-B[0])*.86,B[1]+(dy-B[1])*.86
    e.disk(xx,yy,1.37*R,'ffdf63',alpha=.196+.36*g)
    e.disk(xx,yy,1.09*R,'0d4d42',alpha=.396+.52*g)
    e.disk(xx,yy,.964*R,'69f8d6',alpha=.754+.21*g)
    e.disk(xx,yy,.91*R,'ffffb0',alpha=.51+.23*g)
    e.disk(xx,yy,.891*R,'ffef93',stroke=1.9,alpha=.87)
    e.disk(xx,yy,1.16*R,'fff67d',stroke=2.31)
    e.disk(xx,yy,1.28*R,INDIGO,stroke=1.55)
    e.im('vii/sky_king',xx,yy,1.247*R,col=LIGHT,rot=83-(t-830.)*1.75)
    e.im('guilloche',xx,yy,R*.95,col='125a48',rot=.312*t,alpha=.389)
    for i in range(5):
        a=-91.3+i*72.+.879*(t-837.)
        p=vec(xx,yy,R*.63,a)
        e.disk(*p,12.3*q.s,LIGHT)
        e.disk(*p,7.5*q.s,RUBY)
    regulus8.astrolabe(e,t,xx,yy,R)
    if g>=.001:
        a=-54.-76.*ease(t,862,892)
        for i in range(3):
            r1=R*(.656+.046*i)
            k=vec(xx,yy,r1,a)
            e.path(*k,*vec(xx,yy,r1+61+24*i,a-5.2),1.82,LIGHT,alpha=g)
            e.disk(*k,7.3,TEAL,alpha=g)
def glint(e,t,x,y,a,k=1.):
    if a<.003:return
    e.plus()
    e.im(None,x,y,k*161,k*161,'81501a','000000',src=5,kind=2,contrast=1.92,alpha=a)
    e.im('star',x,y,131*k,131*k,LIGHT,rot=28+1.16*(t-819),alpha=a)
    e.box(x,y,346*k,2.4,LIGHT,rot=-12.1,alpha=.763*a)
    e.reset()
def motes(e,t,front):
    # Let the lids and contact silhouette read as cut paper. A stray front
    # sparkle can otherwise look like a pierced finger or a second highlight.
    if front:
        X0,Y0=hero(t,764.,264.5)
        Z0=plane(t,0.).s
        hand=hand6.pose(t)
        m=hand6.project(carriage(t),np.vstack([hand['w'],*[b[-1] for b in hand['bones'].values()]]))
        mx,my=m.mean(axis=0)
        width,height=max(146.,float(np.ptp(m[:,0]))*.73),max(91.,float(np.ptp(m[:,1]))*.87)
    for j in range(42 if front else 58):
        z=(238+(j*143%489)) if front else (-471+(j*183)%421)
        x=(j*899+116*front)%2393-1081
        y=(j*157)%1749-663
        base=(t-866)*(.22+.17*(j%7))+j*113
        X=x+58*sin(.01*base)+.8*(t-851)
        Y=y-4.3*(t-851)+21*sin(.097*base)
        d=plane(t,z)
        u,v=d.at(X,Y)
        if -51<u<1980 and -51<v<1130:
            f=clamp(.37+.6*sin(.078*base+.034*t))
            if front:
                f*=ease(hypot((u-X0)/195.,(v-Y0)/121.)/Z0,.81,1.25)
                f*=ease(hypot((u-mx)/width,(v-my)/height),1.01,1.47)
                if f<.001:continue
            w=d.s*(1.2+(j*116)%9)
            if front and j%4==0 and w>4.:
                e.box(u,v,w*1.612,w*.51,LIGHT,rot=base*.95,alpha=f*.91)
            else:
                e.disk(u,v,w,'fff1a7',alpha=f*.9)
            if j%9==0:sparkle(e,u,v,3.8*w,'f2ffde',r=base*.58,alpha=f)
# The chain links and marker are anchored on two different planes.
def chain(e,t):
    base=plane(t,0.)
    b=hero(t,764.,498.)
    top=point(t-3.2)
    for j in range(4):
        delay=j*1.45
        g=ease(t-delay,837,843)*(1.-ease(t-delay,848,857))
        if g<=.002:continue
        x,y=point(t-2.2*delay)
        a=.12+.12*j
        p=((1.-a)*b[0]+a*x,(1.-a)*b[1]+a*y)
        k=17.2 if j==0 else 7.8
        e.box(*p,k,k,'edcc4a',rot=45.,alpha=g)
        e.box(*p,k*.44,k*.44,TEAL,rot=45.,alpha=g)
        e.path(p[0]+12,p[1]-4,p[0]+56,p[1]-17,1.41,LIGHT,alpha=g*.651)
    q=ease(t,864,871)*(1.-ease(t,896,903))
    if q>.001:
        A=point(t)
        for i in (0,1,2):
            prev=(top[0]+i*11,top[1])
            for j in range(1,16):
                h=j/15.
                end=point(t-i*.57-(1.-h)*2.8)
                V=(top[0]*(1-h)+end[0]*h+(i*19+23)*sin(pi*h)+i*9,top[1]*(1-h)+end[1]*h-88.*sin(pi*h))
                e.path(*prev,*V,1.51 if i else 3.6,TEAL if i else LIGHT,alpha=q*.901)
                prev=V
def ticket(e,t):
    op=ease(t,817,827)*(1.-ease(t,865,875))
    if op<.002:return
    # A small, screen-registered cancellation. Hinged caps and serial marks
    # continue to come to rest while the courier looks out of the plate.
    def by(r):
        g=t-r
        return carry(g,((814,-831,0),(819,-421,128),(823,-65,47),(829,-8,4),
                        (837,0,.2),(854,2,.1),(863,44,14),(869,292,92),(879,1295,74)))
    x=245+by(0);y=117.+.39*by(3.4)
    with mount(e,Link(x,119.-.174*by(2.1),-4.3,.70)):
        e.box(5,5,472,119,JET,alpha=.92*op)
        e.box(0,0,472,119,RUBY,alpha=op)
        field(e,0,0,460,109,LIGHT,19,2.2,op)
        e.box(-165,0,113,99,LIGHT,alpha=op)
        e.im('vii/sky_king',-165,0,101,col=INDIGO,rot=by(1)*.4+t*.5,alpha=op)
        sparkle(e,-165,0,56,RUBY,r=9,alpha=op)
        e.im('kingLine',54,-16,298,col='fff4b5',alpha=op)
        e.path(-98,6,209,6,1.8,LIGHT,alpha=op)
        e.im('kingJP',-18,29,135,col=LIGHT,alpha=op)
        e.im('code',147,28,113,21,'f1ab27',alpha=op)
        for i in range(12):
            u=-220+i*38.7
            e.box(u,70+by(3+i*.089)*.42,22,4,LIGHT,alpha=op)
    regulus8.seals(e,t,by,op)
def courier(e,t):
    t=e.f
    crown(e,t)
    motes(e,t,False)
    relief(e,t,'eclipse_hero',0,HERO[0],HERO[1],0.,1536*HERO[2],0.,2./3.)
    s=plane(t,0.)
    x,y=hero(t,0.,0.)
    hand6.draw(e,t,carriage(t))
    regalia6.cloak(e,t,Link(x,y,s.r,s.s*HERO[2]))
    regalia6.fringe(e,t,carriage(t))
    filigree(e,t)
    regulus8.pendant(e,t,hero(t,764.,498.),s.s*HERO[2],s.r)
    chain(e,t)
    if t>838.:paper6.draw(e,t,carriage)
    q=.83*exp(-((t-860.5)/1.93)**2)
    glint(e,t,*hero(t,764.,498.),q,.94)
    # A single cyan split on the crease. Its position follows the bird for
    # the duration of the shutter and it never fills the screen.
    x,y=point(t)
    glint(e,t,x-44,y+21,.53*exp(-((t-876)/2.)**2),.96)
    if int(t+.5)==896:
        e.disk(x,y,373,TEAL,stroke=2.6)
        e.im('star',x+41,y-26,236,113,LIGHT,rot=-16.)
        e.im('stripes',x+33,y+14,727,11,TEAL,rot=-16.)
    sentry(e,t,True)
    motes(e,t,True)
    ticket(e,t)
    if 818.<t<879.:
        P=paper6.geometry(t,carriage)[1]
        l,h=hand6.project(carriage(t),np.array([P['far'],P['near']]))
        regulus8.dispatch(e,t,x,y,hypot(*(l-h)))
    if 852.<t<906.:regulus8.route(e,t,point,paper6.geometry)
    u,v=eye(t)
    a=ease(t,849,875)
    p=(u*(1.-a)+x*a,v*(1.-a)+y*a)
    e.pins[819]=p
    ink(e,.19,.056,.018,.034,p)

def filigree(e,t):
    s=plane(t,0.)
    x,y=hero(t,698.,194.)
    glint(e,t,x,y,.397*exp(-((t-841.64)/2.25)**2),.64)
