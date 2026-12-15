"""R13, the courier's anatomical LEFT hand. A little theatre of solid shadows.
World axes x to screen right, y down, z to lens. All distances inside the
hand are model mm. Bone endpoints are in stage units after FK. Project the
same skeleton for the examiner and for the matte. No screen-space pins.
"""
from functools import lru_cache
from math import sin,cos,radians,pi,sqrt,degrees,atan2,asin
import numpy as np
from score import carry
from easel import gl,shader
L=1.407
X,Y,Z=np.eye(3)
def unit(v):
    return v/np.linalg.norm(v,axis=-1,keepdims=True).clip(1.e-10)
def step(t,l,r):
    t=max(0.,min(1.,(t-l)/(r-l)))
    return t*t*(3.-2.*t)
def bend(d,n,degrees):
    a=radians(degrees)
    return cos(a)*d+sin(a)*n
# MCP distance / displacement across palm, lengths incl. fingertip pad,
# radius at the base, coronal splay, relaxed flexion (MCP, PIP, DIP), delay.
DIGITS={
    'index' :(90., 28.4,(38.5,24.0,18.4),8.55,  7.0,(2.98,21.,13.3),0.),
    'middle':(95.,  9.8,(41.9,27.2,19.3),8.68,  1.4,(-1.54,21.46,12.8),1.36),
    'ring'  :(87.4,-10.0,(36.8,23.2,17.2),8.09, -6.49,(-10.,22.65,15.2),2.66),
    'little':(74.7,-27.45,(28.2,17.8,14.4),7.08,-17.2,(-18.2,19.1,12.75),3.87)}
# Lift in a plane parallel to the picture. Depth belongs to the articulated
# skeleton and never animates a foreshortening turn into the lens.
BACK=126.
BAND_END=BACK+69.
SHOULDER=np.array([-235.,193.,-255.])
UP_ARM=393.30;FORE_ARM=356.25; # lift B, then 95% of its two in-plane lengths
UZ=174.;FZ=100.
UPPER=sqrt(UP_ARM**2+UZ**2);LOWER=sqrt(FORE_ARM**2+FZ**2)
# After release keep the elbow below the line of support. The bird
# leaves the open hand. The camera takes the hand out through the side.
SHOULDER_KEYS=((803,-84.,.14),(816,-80.,.53),(822,-75.,1.21),
    (827,-67.2,1.94),(832,-55.1,3.13),(836,-40.2,4.25),(840,-23.73,3.56),
    (844,-12.65,2.01),(848,-6.94,.978),(853,-3.79,.375),
    (857,-2.61,.278),(863,-.61,.31),(867,.22,.09),
    (870,1.12,.312),(876,2.78,.191),(882,3.54,.073),
    (890,3.87,.021),(905,4.04,.005),(919,4.07,0.))
FORE_KEYS=((808,-48.,.2),(818,-31.,2.49),(825,-14.,2.04),
    (831,-2.19,1.95),(836,9.2,2.73),(840,21.4,3.29),
    (844,32.04,1.75),(848,35.87,.285),(854,36.19,.03),
    (858,36.44,.083),(863,36.81,.08),(866,36.72,-.131),(866.5,36.64836718750,-0.15617187500),
    (869,36.6,.06),(875,37.28,.122),(883,37.78,.014),
    (899,37.81,.002),(918,37.83,0.))
PALM_KEYS=((807,-37.,.58),(819,-25.,1.51),(826,-15.,1.08),
    (832,-9.4,1.1),(838,.16,2.23),(842,9.44,1.96),(846,14.93,.77),
    (849,16.06,.083),(853,15.84,-.067),(856,16.,.23),(861,19.1,.77),
    (866,22.23,.33),(866.5,22.37949218750,0.26726562500),
    (870,22.96,.118),(877,23.56,.024),(889,23.70,.004),(919,23.71,0.))
def plane_arm(length,z,elevation):
    a=radians(elevation)
    return np.array((length*cos(a),-length*sin(a),z))
def humerus(t):
    return plane_arm(UP_ARM,UZ,carry(t,SHOULDER_KEYS))/UPPER
def elbow(w,t):
    return SHOULDER+UPPER*humerus(t)
def traverse(t):
    return elbow(None,t)+plane_arm(FORE_ARM,FZ,carry(t,FORE_KEYS))
@lru_cache(384)
def pose(t):
    w=traverse(t);E=elbow(w,t)
    # The fingertips lag the forearm. Hold the bird on an almost level palm.
    pitch=carry(t,PALM_KEYS)
    yaw=carry(t,((805,12.,0.),(826,11.,-.17),(842,9.28,-.14),
       (853,7.47,-.18),(859,6.47,-.06),(865,7.,.18),(870,7.94,.23),
       (878,9.24,.08),(901,9.87,0.)))
    roll=carry(t,((810,42.,0),(834,36.,-.41),(842,37.15,-.26),(852,34.1,-.17),
           (857,34.3,0.),(869,37.4,.24),(882,38.95,.044),(901,39.4,.003),(918,39.45,0)))
    a,b,c=map(radians,(pitch,yaw,roll+2.8))
    D=np.array([cos(a)*cos(b),-sin(a),cos(a)*sin(b)])
    n=np.array([-sin(a)*cos(b),-cos(a),-sin(a)*sin(b)])
    r=np.array([sin(b),0.,-cos(b)])
    N=n*cos(c)-r*sin(c)  # palmar normal, lifted toward lens
    T=r*cos(c)+n*sin(c)  # radial / thumb side. D cross N = T.
    def at(d,r=0,p=0):return w+L*(D*d+T*r+N*p)
    bones={};angles={}
    for i,(name,(along,across,ls,radius,splay,neutral,lag)) in enumerate(DIGITS.items()):
        f=t-lag
        fold=1.-step(f,824.,843.)
        release=step(f,858.,870.)
        relax=.13*step(f,875.,895.)
        fan=1.-.082*fold+.03*release-.21*relax
        spread=splay*fan+((1.0,1.6,1.0,.96)[i])*step(t,847.,856.)*(1.-step(t,858.,866.))
        side=bend(D,T,spread)
        root=at(along,across,1.4+(.63 if i==0 else i**2*.288))
        pts=[root];theta=0.;joint=[]
        for j,mm in enumerate(ls):
            # More curl on the ulnar side. Extension travels from MCP to tip.
            phase=f-j*1.07
            angle=neutral[j]+(1.-step(phase,823.,844.))*(5.8,12.,7.6)[j]*(1.,.64,.33,.07)[i]
            # Weight settles under the bird, then extension ripples to the little finger.
            weight=step(phase,845.,854.)*(1.-step(phase,854.,863.))
            angle-=weight*(3.7,1.9,.8)[j]*[1.,.78,.6,.1][i]
            angle-=step(phase,856.,869.)*(4.2,9.,5.3)[j]*(1.,.77,.745,.61)[i]
            angle+=step(phase,875.,893.)*(1.62,1.38,.85)[j]
            theta+=angle;joint.append(angle)
            pts.append(pts[-1]+mm*L*bend(side,N,theta))
        bones[name]=np.vstack(pts)
        angles[name]=(spread,*joint)
    # Thumb has CMC, MCP and IP. Opposition comes from its oblique plane.
    # The metacarpal starts at the heel, never at the row of other MCPs.
    curl=1.-step(t,822.,845.)+.082*step(t,878.,897.)
    free=step(t,857.,869.)-.14*step(t,878.,897.)
    abd=51.8+5.1*free-4.2*curl
    opp=15.7+6.7*curl-2.8*free
    plane=bend(T,N,opp)
    thumb=[at(13.,18.9,3.4)]
    joint=(abd,-16.8-curl*3.,-22.-4.8*curl+2.8*free)
    angle=0.
    for al,mm in zip(joint,(36.8,28.5,22.8)):
        angle+=al
        thumb.append(thumb[-1]+L*mm*bend(D,plane,angle))
    bones['thumb']=np.vstack(thumb);angles['thumb']=(*joint,opp)
    return dict(w=w,E=E,D=D,N=N,T=T,bones=bones,angles=angles,
                seat=at(112.,33.,12.),at=at,tilt=(pitch,yaw,roll))
def project(camera,XYZ):
    u,v,d,b=camera;a=radians(b)
    pts=np.atleast_2d(XYZ)
    x,y,z=(pts-np.array([u,v,0.])).T
    sc=2016./(d-z)
    return np.stack((960.+sc*(cos(a)*x-sin(a)*y),540.+sc*(sin(a)*x+cos(a)*y)),axis=1)
# Surface builder. Rings belong to bones in world space. Only the outer
# contour is painted. No joints, construction circles or nail marks in print.
SIDE=28
@lru_cache(32)
def indexer(k,n):
    h=np.arange((k-1)*n)
    b=h+1-n*(h%n==n-1)
    return np.column_stack((h,b,h+n,b,b+n,h+n)).astype('i4').reshape(-1)
@lru_cache(32)
def arcs(n):
    a=np.arange(n)*2.*pi/n
    return np.cos(a)[None,:,None],np.sin(a)[None,:,None],a[None,:,None]
def mesh(t):
    P=pose(t);T,N,D,E,W,at=[P[k] for k in ('T','N','D','E','w','at')]
    stacks=[];faces=[];current=0
    def sweep(centres,A,B,side,material,along=None,axis=None,n=SIDE,ridges=0.):
        nonlocal current
        p=np.array(centres);k=len(p)
        if axis is None:
            axis=unit(np.vstack((p[1]-p[0],p[2:]-p[:-2],p[-1]-p[-2])))
        else:axis=np.broadcast_to(axis,p.shape)
        across=unit(side-axis*np.sum(side*axis,axis=1,keepdims=True))
        up=np.cross(across,axis)
        c,s,a=arcs(n)
        phi=np.arange(k)[:,None,None]/max(k-1,1) if along is None else np.array(along)[:,None,None]
        h=1.+ridges*np.cos(9.*a-.66*phi)
        v=p[:,None,:]+h*(np.array(A)[:,None,None]*c*across[:,None,:]+np.array(B)[:,None,None]*s*up[:,None,:])
        info=np.empty_like(v);info[:,:,0]=material
        info[:,:,1:2]=phi
        info[:,:,2:3]=c*.5+.5
        stacks.append(np.concatenate((v,info),axis=-1).reshape(-1,6))
        faces.append(current+indexer(k,n));current+=k*n
    # The loose sleeve and a tighter glove share the arm's join.
    F=unit(W-E)
    def tube(origin,d,side,values,material,ridges=0):
        shift=BACK if material==5 else 0.
        pts=[origin+d*(f-shift) for f,a,b in values]
        sweep(pts,[a for f,a,b in values],[b for f,a,b in values],side,material,
              along=[f for f,a,b in values],axis=d,n=60,ridges=ridges)
    # One swept sleeve with a continuous crown. A few sections around
    # the elbow share the two tangent frames. The elbow is allowed to flex
    # without the underarm cutting a second edge into the upper arm.
    S=unit(E-SHOULDER)
    def section(x):
        # signed distance from elbow. Blend over four finger widths.
        if x< -76.:return E+S*x
        if x> 76.:return E+F*x
        u=(x+76.)/152.
        return E+76.*(u*u*F-(1.-u)**2*S)
    profile=[
        (-UPPER-99.,  1.,  1.,  -4.),
        (-UPPER-58., 78., 75.,  -7.),
        (-UPPER-16.,113.,104., -10.),
        (-UPPER+33.,132.,120., -10.),
        (-UPPER+92.,131.,123.,  -6.),
        (-UPPER+165.,118.,114., -1.),
        (-UPPER+245.,108.,103., 3.),
        (-145.,99.,94.,8.),(-92.,97.,87.,6.),(-50.,94.,84.,3.),
        (  -4., 92., 81.,1.),( 36.,88.,77.,1.),( 74., 84., 75.,2.),
        (  96., 82., 74.,1.),( 126., 81., 72.,0.),(170.,80.,74.,0.),
        (215.,76.,69.,0.),(255.,72.,64.,0.)]
    # End at the first lip of the embroidered guard. Resample the
    # cloth as a subdivided section so the silhouette stays round in motion.
    edge=LOWER-BACK-141.
    assert 80.<edge<250.
    values=np.array([v for v in profile if v[0]<edge-14.]
        +[(edge-12.,80.,74.,0.),(edge,76.,71.,0.),(edge+7.,65.,58.,0.),(edge+8.,.5,.5,0.)])
    for _ in range(2):
        q=values
        values=np.vstack([q[:1],np.column_stack((.75*q[:-1]+.25*q[1:],.25*q[:-1]+.75*q[1:])).reshape(-1,4),q[-1:]])
    centres=[section(d)+Y*lift for d,ra,rb,lift in values]
    sweep(centres,values[:,1],values[:,2],T,3,
          along=values[:,0]-LOWER+BACK,n=60,ridges=.011)
    tube(W,F,T,[(-333,.1,.1),(-301,52,45),(-260,65,58),(-223,65,53),
        (-185,57,47),(-141,52,43),(-106,48,39),(-76,42,34),
        (-40,36.5,30),(-16,34,28),(1,35,27),(21,39,27),(37,40,26),
        (54,36,23),(70,29,20),(80,.1,.1)],4)
    tube(W,F,T,[(-159,.1,.1),(-156,78,69),(-148,83,75),(-137,84,74),
       (-119,80,71),(-104,79,68),(-86,76,65),(-75,73,62),(-66,68,57),
       (-60,66,55),(-49,58,49),(-42,53,43),(-39,.1,.1)],5)
    # Corner cutting on the palm volume only. Joint pins stay fixed.
    def pad(values):
        a=np.array(values)
        for i in range(3):
            b=np.empty((len(a)*2,5))
            b[1:-1:2]=.75*a[:-1]+.25*a[1:]
            b[2:-1:2]=.25*a[:-1]+.75*a[1:]
            b[0]=a[0];b[-1]=a[-1];a=b
        return a
    # Heel, palm, distal arch and web. Radius and height follow a soft pad.
    PADS=[(-20,0,0,.1,.1),(-10,0,0,22.9,14.9),(-2,0,0,25,16),(7,0,0,25.6,15.9),
          (21,-1.,.3,30.85,15.6),(38,-1.45,.6,36.45,14.7),(54,-.6,.4,39.65,13.4),
          (66,.3,.8,39.,12.1),(76,1.0,1.2,37.8,11.9),(83,3.1,1.6,35.,11.2),
          (92,7,2.,27.,9.5),(97,9,2,18.,8.7),(101,9,2,.1,.1)]
    PADS=pad(PADS)
    sweep([at(d,s,p) for d,s,p,a,b in PADS],
       [L*a for d,s,p,a,b in PADS],[L*b for d,s,p,a,b in PADS],T,6,axis=D,n=40)
    # The ridge of the thenar connects into the base of the thumb.
    thenar=[(0,17,3,.1,.1),(14,18,6,12,9.8),(34,21,6,19,12),
            (46,23,5,17,10),(59,23,5,14,9),(70,22,4,.1,.1)]
    thenar=pad(thenar)
    sweep([at(d,s,p) for d,s,p,a,b in thenar],
       [L*a for d,s,p,a,b in thenar],[L*b for d,s,p,a,b in thenar],T,6,axis=D)
    # Opposing surface of the thumb joins the abductor and the actual index
    # root along one continuous, closed, non-overhanging ridge. The inner
    # edge starts inside the thumb shaft and ends in the metacarpal pad.
    u=P['bones']['thumb'];q=P['bones']['index'][0]
    high=.29*u[1]+.71*u[2]
    low=.72*u[0]+.28*u[1]
    ctrl=.92*at(48.,25.2,8.9)+.08*u[1]
    arc_i=np.linspace(0.,1.,26)
    def arcq(a,p,q,r):return (1.-a)**2*p+2.*a*(1.-a)*q+a*a*r
    tops=np.vstack([arcq(i,high,ctrl,q)for i in arc_i])
    inner=np.vstack([arcq(i,low,at(42.,3.,7.),at(83.,21.,.1))for i in arc_i])
    mid=(tops+inner)*.5
    up=unit(tops-inner)
    th=unit(np.cross(up,unit(np.gradient(mid,axis=0))))
    thick=(9.4+6.75*(1.-arc_i)**.89)[:,None,None]
    c,s,arc=arcs(26)
    arc3=mid[:,None,:]+(tops-inner)[:,None,:]*.530*c+thick*th[:,None,:]*s
    material=np.zeros_like(arc3);material[:,:,0]=6.
    stacks.append(np.concatenate((arc3,material),axis=-1).reshape(-1,6))
    faces.append(current+indexer(len(arc_i),26))
    # Close both cut ends inside the joints. No gaps at grazing angles.
    for start in (current,current+(len(arc_i)-1)*26):
        fan=np.arange(1,25)+start
        faces.append(np.column_stack((np.full_like(fan,start),fan,fan+1)).astype('i4').reshape(-1))
    current+=len(arc_i)*26
    for i,(name,bones) in enumerate(P['bones'].items()):
        thumb=name=='thumb'
        r=L*(10.12 if thumb else DIGITS[name][3])
        b,m,d,tip=bones
        direc=unit(tip-d)
        base=unit(m-b)
        # Rounded ends run up to, never beyond, the skeleton's distal pin.
        cap=tip-.83*r*direc
        if thumb:
            pr=[(b-r*base,.05),(b,1.),(.51*b+.49*m,1.178),(.31*b+.69*m,1.113),(.154*b+.846*m,1.063),
                (m,1.014),(.71*m+.29*d,.847),(.26*m+.74*d,.794),(d,.764),
                (.69*d+.31*cap,.705),(cap,.568)]
            across=unit(np.cross(unit(tip-b),D))
        else:
            pr=[(b-2.15*r*base,.04),(b-.84*r*base,1.15),(b,1.066),
                (.77*b+.23*m,1.),(.27*b+.73*m,.935),(.1*b+.9*m,.945),
                (m,.915),(.82*m+.18*d,.872),(.35*m+.65*d,.816),(d,.786),
                (.56*d+.44*cap,.687),(cap,.582)]
            across=T
        # Smooth the pad profile over fixed joint centres. Each change
        # of direction still belongs to a rigid segment of the finger.
        sm=[pr[0]]
        for (p0,h0),(p1,h1),(p2,h2) in zip(pr,pr[1:],pr[2:]):
            for w in (.24,.5,.76):
                a=(1.-w)**2*.7
                b=w*w*.7
                sm.append((a*p0+(1.-a-b)*p1+b*p2,a*h0+(1.-a-b)*h1+b*h2))
        pr=sm+[pr[-1]]
        scale=pr[-1][1]
        for u in np.linspace(pi/12,pi/2,6):
            pr.append((cap+.83*r*sin(u)*direc,scale*cos(u)))
        sweep([v for v,h in pr],[r*h for v,h in pr],[r*h*(1.015 if thumb else .912)for v,h in pr],across,7+i)
    return np.concatenate(stacks).astype('f4'),np.concatenate(faces).astype('i4')
def prepare(e):
    if not hasattr(e,'palm6'):
        c=e.gl
        tex=c.texture(e.dims,4)
        tex.filter=(gl.LINEAR,gl.LINEAR);tex.repeat_x=False;tex.repeat_y=False
        buf=c.framebuffer([tex],c.depth_renderbuffer(e.dims))
        def program(v,f):return c.program(vertex_shader=shader(v),fragment_shader=shader(f))
        p=program('palm.vert','palm.frag')
        v=c.buffer(reserve=550000,dynamic=True)
        i=c.buffer(reserve=550000,dynamic=True)
        vao=c.vertex_array(p,[(v,'3f 3f','space','local')],index_buffer=i)
        b=program('screen.vert','palmInk.frag')
        b['matte']=0
        e.palm6=(tex,buf,p,v,i,vao,b,c.vertex_array(b,[]))
    return e.palm6
def draw(e,t,camera):
    tex,buf,p,v,i,vao,b,screen=prepare(e)
    u,w,d,r=camera
    p['camera']=u,w,d;p['banking']=cos(radians(r)),sin(radians(r))
    p['lamp']=t-844.
    pt,idx=mesh(t)
    v.write(pt.tobytes());i.write(idx.tobytes())
    buf.use();buf.clear(0.,0.,0.,0.,depth=1.)
    e.gl.enable_only(gl.DEPTH_TEST);e.gl.depth_func='<='
    vao.render(gl.TRIANGLES,vertices=len(idx))
    e.work.use();e.reset()
    tex.use(0)
    b['clock']=t-850.
    screen.render(gl.TRIANGLES,vertices=3)
    e.reset()
