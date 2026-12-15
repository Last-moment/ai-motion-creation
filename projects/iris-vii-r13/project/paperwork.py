"""A hinged courier, envelope and transparent-cut poster. Every paper
plane is resolved in three dimensions at the instant the shutter opens.
The tail receives an older root, with the distance increasing to its tip.
"""
import os
from math import *
from functools import lru_cache
import numpy as np
from easel import gl,shader,rgb
import rail,inkflight,dolly
from nulls import motion
DIAL={k:float(os.environ.get('IRIS_'+k.upper(),1)) for k in ('origami','winglag')}
# Base elevation at the humeral joint. Choose individual attacks and rests;
# no sine-loop animation. The times between strokes shorten on take-off.
STROKE=((-8,-10),(0,8),(5,58),(11,-27),(19,33),(26,48),(40,3),(46,-19),(57,41),
 (63,61),(69,66),(74,47),(78,-13),(82,-27),(89,30),(92,56),(96,12),
 (100,-38),(107,28),(112,48),(118,-19),(124,35),(136,-25),(149,41),(155,3),
 (167,-32),(177,48),(186,14),(191,-24),(208,31),(219,46),(229,-20),(244,51),
 (253,29),(266,-4),(285,-1),(297,0),(304,-32),(311,53),(322,-21),(328,17),
 (338,53),(345,-17),(353,-19),(361,48),(371,63),(377,-17),(382,-42),
 (388,3),(395,53),(402,39),(411,-22),(418,-36),(426,46),(434,-26),(448,58),
 (464,14),(500,42),(527,-11),(558,28),(570,36),(582,-28),(596,43),(611,-23),
 (668,53),(681,-12),(693,28),(702,-27),(718,48),(732,-20),(747,-21),(759,45),
 (809,-29),(829,36),(849,-27),(869,47),(913,38),(946,52),(957,-17),(972,41),
 (979,54),(989,-8),(1002,39),(1010,-31),(1019,31),(1025,54),(1032,-24),(1043,37),
 (1050,-27),(1066,16),(1076,34),(1088,-20),(1098,46),(1108,-23),(1123,38),
 (1128,-32),(1140,47),(1149,12),(1154,-6),(1167,24),(1175,32))
def lift(t):return motion(t,STROKE)[0]
def attach(e):
    if not hasattr(e,'folds'):
        p=e.gl.program(vertex_shader=shader('paper.vert'),fragment_shader=shader('paper.frag'))
        p['fibres']=2;p['postcard']=3
        b=e.gl.buffer(reserve=240000,dynamic=True)
        v=e.gl.vertex_array(p,[(b,'3f 2f 1f','point','printed','ink')])
        e.folds=p,b,v
    return e.folds
def show(e,verts,x,y,s,turn,bank,yaw,colors,op=1,source=None,gain=.9,spec=.7,cam=3.75,uv=(1.,1.,0.),design='colophon'):
    if op<.005 or s<.01:return
    p,b,v=attach(e)
    x,y=e.link.at(x,y);s*=e.link.s;turn+=e.link.r
    array=np.asarray(verts,dtype='f4')
    b.write(array)
    p['box']=(x,y,s,cam)
    p['orientation']=(radians(bank),radians(yaw),radians(turn))
    q=source is not None and inkflight.WRAP and (source in e.texs or not source.startswith('proof/'))
    p['control']=(min(1.,float(gain*inkflight.WRAP)) if q else 0.,op,e.f/30,spec)
    p['lens']=uv
    p['cold']=1 if source==inkflight.key(877) else 0
    for k,c in zip(('dark','lit','vermilion','gold'),colors):p[k]=rgb(c)[:3]
    e.raise_depth()
    e.gl.enable_only(gl.BLEND|gl.DEPTH_TEST)
    e.gl.depth_func='<='
    e.texture(design).use(2);e.texture(source if q else None).use(3)
    v.render(gl.TRIANGLES,vertices=len(array));e.reset()
def tri(L,A,B,C,k,uv=None):
    if uv is None:uv=[(.51+.45*x,.5+.444*y) for x,y,z in (A,B,C)]
    L.extend([(*a,*u,k) for a,u in zip((A,B,C),uv)])
def patch(L,a,b,c,d,k,other=None):
    tri(L,a,b,c,k);tri(L,a,c,d,k if other is None else other)
def wing_geometry(t,fold=0,beat=1,printed=False):
    # Co-ordinates in an unfolded wing. 1 unit = distance from keel to
    # outer quill. Shoulder and wrist have separate slit times.
    q=[];pose={}
    follow=rail.TRAIL*DIAL['winglag']
    for sign in (-1,1):
        left=sign<0
        offset=(.345 if left else 0)*follow
        t0=t-offset
        root=lift(t0)*beat;wrist=(lift(t0-2.15*follow)+dolly.feather(t0-2.15*follow))*beat
        al=radians(root*(1.-fold)+78*fold)
        wa=radians((wrist*1.21-11)*(1.-fold)+123*fold)
        # A shoulder hinge through x on the left and right flanks.
        ax=.274;ay=.071;az=.042
        def inner(x,r,z=0):
            return x,sign*(ay+r*cos(al)-z*sin(al)),az+r*sin(al)+z*cos(al)
        def primary(x,r,tip=0):
            # Distal quills fan out and respond to a slightly older wrist.
            _,wy,wz=inner(0,.454)
            angle=wa+radians(tip)
            return x,wy+sign*r*cos(angle),wz+r*sin(angle)
        A=inner(ax,0);B=inner(-.276,0)
        C=inner(.068,.454);D=inner(-.329,.454)
        E=inner(-.028,.26,.054);F=inner(-.336,.235,-.03)
        G=inner(-.184,.454)
        s=10 if printed else (2 if left else 0)
        tri(q,A,B,E,s);tri(q,B,F,E,3 if left else 8)
        tri(q,F,D,E,4);tri(q,E,D,G,6 if left else 2)
        tri(q,E,G,C,s);tri(q,A,E,C,5 if left else 2)
        H=primary(-.302,.361,2)
        I=primary(-.765,.625)
        J=primary(-.502,.363,-12)
        # A long swept, scythe-shaped leading edge and four independent
        # trailing folds. Triple the radius at the elbow for a real ridge.
        tri(q,C,G,H,s);tri(q,H,G,J,1 if left else 2)
        tri(q,G,D,J,10 if printed else 8)
        tri(q,I,H,J,11 if printed else (2 if left else 1))
        tri(q,I,H,primary(-.48,.436,2),5)
        pts=[J]
        for j in range(4):
            b=radians(.7*(lift(t0-(2.6+.62*j)*follow)-wrist))
            k=primary(-.60+.024*j,.33-.065*j,-14-5*j+degrees(b))
            L=primary(-.49+.023*j,.238-.062*j,-11-4*j+degrees(b))
            tri(q,D,pts[-1],k,3 if j%2 else 8)
            tri(q,D,k,L,2 if j%2 else 1);pts.append(L)
        # Rudder fork. Each subsequent triangle uses 0.76 frame more delay.
        prev1=(-.25,sign*.058,.04);prev2=(-.31,sign*.14,.015)
        for j in range(1,10):
            u=j/9;h=radians(lift(t0-follow*(1.+.81*j)))
            width=.095*(1.-u)**.9
            y=(.085+.229*u+.097*u**2+.029*sin(h))*(1.-.57*fold)
            z=.027+.17*u**2*sin(h)-u*.14-.09*u**1.8
            offset=-.26-.843*u
            p1=(offset,sign*(y-width*.42),z);p2=(offset-.052*(1.-u),sign*(y+width*.58),z-.02*(1.-u))
            patch(q,prev1,prev2,p2,p1,1 if left else 2,4 if left else 3)
            prev1,prev2=p1,p2
        # Long central keel and a contrasting triangular bib.
        O=(.318,0.,.145);P=(-.363,0.,.068);U=(-.28,0.,-.066);V=(.375,0.,-.078)
        tri(q,B,A,O,1);tri(q,B,P,O,2 if not left else 7)
        tri(q,B,U,V,8);tri(q,B,A,V,0);tri(q,P,B,U,1)
        # Head: faceted cap, pale cheek, almost black eye, pointed beak.
        W=(.493,sign*.108,.086);K=(.518,0.,.17);L=(.606,0.,.122)
        T=(.567,sign*.058,.068);R=(.704,0.,.068)
        tri(q,O,A,W,1);tri(q,A,V,W,6 if not left else 3)
        tri(q,O,W,K,1);tri(q,K,W,L,7);tri(q,W,T,L,0)
        tri(q,W,T,V,2);tri(q,T,L,R,5);tri(q,T,(.535,0.,.002),R,3)
        tri(q,V,T,(.535,0.,.002),1)
        def iris(u,v,q0):
            a,b,c=[K,W,L]
            return tuple(a[h]*u+b[h]*v+c[h]*(1.-u-v)+q0*(0,sign*.62,.79)[h] for h in range(3))
        tri(q,iris(.76,.21,.003),iris(.26,.63,.003),iris(.20,.16,.003),9)
        tri(q,iris(.62,.25,.006),iris(.32,.5,.006),iris(.32,.20,.006),1)
        pose[sign]=(root,wrist,A,C,I,prev1,R)
    return q,pose
PALETTE=('13132b','fffaed','ff3917','ffcf33')
def swift(e,t,x,y,s,turn=0.,bank=0.,yaw=0.,colors=PALETTE,beat=1.,fold=0.,
          op=1.,source=None,gain=.85,spec=.62,cam=3.62):
    if s<.5 or not DIAL['origami']:return
    q,pose=wing_geometry(t,fold,beat,source is not None)
    import threadtrace
    threadtrace.wing(e,pose,x,y,s,turn,bank,yaw,cam,op)
    show(e,q,x,y,s,turn,bank,yaw,colors,op,source,gain,spec,cam,design='code')

def uvstamp(L,A,B,C,k=10):
    tri(L,A[:3],B[:3],C[:3],k,[A[3:],B[3:],C[3:]])
def uvpanel(L,A,B,C,D,k=10,j=None):
    uvstamp(L,A,B,C,k);uvstamp(L,A,C,D,k if j is None else j)
def folds(e,t,x,y,s,r,pitch,yaw,c,source,bend,flap,side,op=1,spec=.36,gain=1):
    # Envelope with horizontal gate folds and two independently delayed flaps.
    q=[]
    # actual gate folded from wide newspaper - end texture is not re-projected
    def at(i,j):
        u=i/12;v=j/8;x=u*2.-1.;y=(v-.5)*1.125
        a=side*(1 if x<0 else .91)*pi
        b=(flap if y<0 else flap*.82)*pi
        w=max(0,abs(x)-.5)
        z=w*sin(a);x=copysign(min(.5,abs(x))+w*cos(a),x)
        d=max(0,abs(y)-.28125)
        y=copysign(min(.28125,abs(y))+d*cos(b),y)
        z+=d*sin(b)
        # Bending around the cylinder conserves paper length
        if abs(bend)>.001:x,z=(sin(x*bend)/bend+z*sin(x*bend),z*cos(x*bend)+(1-cos(x*bend))/bend)
        return x,y,z,u,v
    g=[[at(i,j) for i in range(13)] for j in range(9)]
    for i in range(12):
        for j in range(8):
            uvpanel(q,g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i],10)
    show(e,q,x,y,s,r,pitch,yaw,c,op,source,gain,spec)
def envelope(e,t,x,y,s,r,pitch,yaw,c,lid=0,wing=.93,tongue=.0,source=None,op=1,seal=.0):
    q=[]
    a=(-1.,-.574,0.);b=(1.,-.574,0.);d=(-1.,.574,0.);g=(1.,.574,0.)
    patch(q,a,b,g,d,1)
    # lid rotates away from sealing plane and reveals inner negative.
    l=lid*pi
    tip=(.0,-.574+.849*cos(l),.028+.849*sin(l))
    tri(q,a,b,tip,2)
    tri(q,(-.926,-.565,.012),(.926,-.565,.012),(.0,-.574+.75*cos(l),.045+.75*sin(l)),6)
    # lifted card
    high=-.481-tongue*1.13
    def paper(u,v):
        return -.86+1.72*u,high+.972*v,.016+.01*sin(v*pi),u,v
    if source:uvpanel(q,paper(0,0),paper(1,0),paper(1,1),paper(0,1))
    else:patch(q,paper(0,0)[:3],paper(1,0)[:3],paper(1,1)[:3],paper(0,1)[:3],0)
    for j in (-1,1):
        x0=j*(1.-.97*cos((1.-wing)*pi))
        k=(-abs(1.-wing)*1.926+1)*pi
        p=(x0,.04,.022+.9*sin(pi*(1.-wing)))
        tri(q,(j,-.574,.003),(j,.574,.003),p,8 if j==-1 else 0)
        tri(q,(j,-.574,.005),p,(j,-.469,.005),5 if j==-1 else 2)
    tri(q,(-1,.574,.02),(1,.574,.02),(0,-.15,.049),0)
    tri(q,(-1,.574,.021),(.928,.574,.021),(-.089,-.011,.05),8)
    if seal:
        for n in range(32):
            def at(i):
                a=tau*i/32
                return .156*seal*cos(a),.03+.156*seal*sin(a),.052
            tri(q,at(n),at(n+1),(0,.03,.056),2)
    import threadtrace
    threadtrace.letter(e,(a,b,g,d,tip,(0,.03,.056)),x,y,s,r,pitch,yaw)
    show(e,q,x,y,s,r,pitch,yaw,c,op,source,.97,.43,design='vii/newspaper')
def window(e,t,x,y,s,turn,bank,yaw,c,source,n=12,op=1,drift=0,room=.96,spread=.0,melt=.0):
    # An irregular faceted gem. A print on each facet is optically reoriented
    # by its plane. Distinct screen-space sampling on opposite sides of each seam.
    q=[]
    def facet(a,b,d,idx,body=False):
        A=np.array(a);normal=np.cross(np.array(b)-A,np.array(d)-A)
        normal/=max(.001,np.linalg.norm(normal))
        if normal[2]<0:normal=-normal
        sh=spread*(.53+.46*sin(idx*2.77))
        disp=normal*sh+np.array([.18*cos(idx),.26*sin(idx*.52),.18*sin(idx*1.3)])*spread
        disp[1]+=melt*melt*(.4+.68*sin(idx*.521))
        def refract(tp):
            u,v,w=tp
            du=(u*.409+normal[0]*.247+normal[1]*.073)
            dv=(v*.403+normal[1]*.278+normal[0]*.047)
            sc=.865+.125*cos(idx*.62)
            return (*(np.array(tp)+disp),.5+du*sc+drift,.5+dv*sc+.083*drift)
        uvstamp(q,refract(a),refract(b),refract(d),10 if idx%6 or body else 11)
    def ring(j,depth,r,ph=0):
        f=tau*(j+ph)/n
        return (cos(f)*r,sin(f)*r,depth)
    for k in range(n):
        x1=ring(k,.48,.431);x2=ring(k+1,.48,.431)
        b=ring(k,.12,.857,.22);b2=ring(k+1,.12,.857,.22)
        v=ring(k,.0,1.00);v2=ring(k+1,.0,1.00)
        facet((0,0,.48),x1,x2,k,True)
        facet(x1,b,x2,k+3);facet(x2,b,b2,k+17)
        facet(b,v,b2,k+28);facet(b2,v,v2,k+41)
        facet(v,(0,0,-.79),v2,k+59)
        tri(q,x1,x2,(x2[0]*1.019,x2[1]*1.019,x2[2]+.004),5)
    import threadtrace
    threadtrace.optic(e,q,n,x,y,s,turn,bank,yaw,3.82)
    show(e,q,x,y,s,turn,bank,yaw,c,op,source,room,2.2,cam=3.82)
def panel(e,x,y,s,turn,bank,yaw,c,source,op=1,aspect=.5625):
    q=[]
    def corner(a,b):return 2*a-1,aspect*(2*b-1),0.,a,b
    uvpanel(q,corner(0,0),corner(1,0),corner(1,1),corner(0,1))
    show(e,q,x,y,s,turn,bank,yaw,c,op,source,.98,.35,cam=3.9)
def snowgear(e,t,x,y,s,bank,yaw,roll,c,fold,source=None):
    """Six cut and creased ice leaves. Distinct distal joints and tapered
    lateral shoots swing on the midribs. The camera never rolls with them."""
    q=[]
    def mount(a,r,z,w=0):
        return (r*cos(a)-w*sin(a),r*sin(a)+w*cos(a),z)
    def leaf(a,b,width,peak,j):
        vx=b[0]-a[0];vy=b[1]-a[1];mag=hypot(vx,vy)+.00001
        m=tuple(a[k]*.59+b[k]*.41 for k in range(3))
        left=(m[0]+vy/mag*width,m[1]-vx/mag*width,m[2])
        right=(m[0]-vy/mag*width,m[1]+vx/mag*width,m[2])
        nose=(m[0],m[1],m[2]+peak)
        tri(q,a,nose,right,3+j%2);tri(q,b,nose,right,7)
        tri(q,a,nose,left,2);tri(q,b,nose,left,1 if j%2 else 6)
        def ice(p):return (*p,.5+.42*p[0],.5+.52*p[1])
        if source:
            uvstamp(q,ice(left),ice(a),ice(right),10)
            uvstamp(q,ice(left),ice(b),ice(right),10)
    for k in range(6):
        alpha=tau*k/6
        tilt=radians((6+k%2*9)+(88-7*k%3)*fold)
        tip=tilt*1.64
        root=mount(alpha,.026,.04)
        knee=mount(alpha,.21+.24*cos(tilt),.24*sin(tilt))
        end=mount(alpha,.21+.24*cos(tilt)+.53*cos(tip),.24*sin(tilt)+.53*sin(tip))
        leaf(root,knee,.09,.076,k)
        leaf(knee,end,.075,.064,k+1)
        for j in (-1,1):
            for i in range(4):
                u=i*.209+.242;theta=alpha+j*(.84+.064*i)
                start=mount(alpha,min(.21,u)+max(.0,min(.24,u-.21))*cos(tilt)+max(.0,u-.45)*cos(tip),max(0,min(.24,u-.21))*sin(tilt)+max(0,u-.45)*sin(tip))
                lng=(.276-i*.058);rn=(.7-i*.214)*sin(tip)
                end=tuple(p+v for p,v in zip(start,mount(theta,lng*cos(.72*tip),lng*sin(.72*tip)+.059*rn)))
                leaf(start,end,.044-i*.004,.026,i)
    show(e,q,x,y,s,roll,bank,yaw,c,source=source,gain=.69,spec=1.9,cam=4.76)
