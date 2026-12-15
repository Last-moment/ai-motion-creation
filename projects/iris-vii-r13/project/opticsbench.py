"""A few deliberately local, scene-dependent processes.
Differentiate a surface to make caustics. Displace *time* only in the
bounds of travelling ink. No call to a host app or a commercial plugin.
"""
from math import *
import numpy as np
import cv2,os
from easel import shader,gl,rgb
from nulls import motion,clamp
import rail
DIAL={s:float(os.environ.get('IRIS_'+s.upper(),1)) for s in ['rings','copper','water','scatter','history','splitclock','wings']}
def coat(e,t,i,x,y,w,h,c,phase=0,ang=0,op=1,plate='cirrus',crop=(0,0,1,1)):
    op*=DIAL[('rings','copper','water','scatter')[i]]
    if op<.001:return
    if not hasattr(e,'drypoint'):
        p=e.gl.program(vertex_shader=shader('quad.vert'),fragment_shader=shader('drypoint.frag'))
        e.drypoint=(p,e.gl.vertex_array(p,[]));p['specimen']=5
    p,vao=e.drypoint
    p['BOX']=(x,y,w,h)
    p['BASIS']=(cos(radians(ang)),sin(radians(ang)),0.,0.)
    p['style']=(i,phase,t/30.,op)
    p['bounds']=crop
    for k,s in zip(('soot','stock','foil','light'),c):p[k]=rgb(s)[:3]
    e.texture(plate).use(5)
    e.reset();vao.render(gl.TRIANGLE_STRIP,vertices=4)
WING=((-15,0.),(0,18.),(4,1.),(8,54.),(11.8,8.),(15.9,-21.),(19.,5.),(27.5,27.),(34,-6.),(40,21.),(55,56.),(61,-7.),(68,24.),(75,67.),(95,25.))
def wing(t,side):
    base=t-684-rail.TRAIL*(.48+.36*side)
    return motion(base,WING)[0]
def moth(e,t,x,y,s,r,bank,yaw,colors,op=1):
    """Two articulated spars per side plus a separate thorax.
    A central spine is rigid, occlusion and changing normals are geometric.
    The thorax prints in the remaining band of the master."""
    import paperwork as paper
    if op<.001 or DIAL['wings']<=.001:return
    tris=[]
    # Local x,y range -1..1 corresponds to the engraved upper right quadrant.
    def uv(a,b):return .75+a*.2495,.25+b*.249
    def cell(coords,k):
        pairs=[uv(a,b) for a,b,q in coords];verts=[q for a,b,q in coords]
        for i,j,l in [(0,1,2),(0,2,3)]:
            paper.tri(tris,verts[i],verts[j],verts[l],k,[pairs[i],pairs[j],pairs[l]])
    body=.048
    cell([(a,b,(a,b,.033)) for a,b in [(-body,-1),(body,-1),(body,1),(-body,1)]],17)
    for side in [-1,1]:
        root=radians(wing(t,side));back=radians(wing(t-2.12*rail.TRAIL,side))
        sweep=sin(root)*.027
        # Each spar has constant developed length. The hind wing lags at a
        # real hinge on the trailing half of the plane, with a moving normal.
        def spot(a,v):
            w=max(0.,a-body)
            isback=v>(.04-.33*a)
            b=max(0.,v-(.04-.33*a))
            ar=(back-root)*.75
            z=b*sin(ar)
            return side*a,v,(side*(body+w*cos(root)-z*sin(root)),v+b*(cos(ar)-1.)+sweep*w,.028+w*sin(root)+z*cos(root))
        for p,q in [(body,.44),(.44,1.)]:
            a=.04-.33*p;b=.04-.33*q
            cell([spot(p,-1.),spot(q,-1.),spot(q,b),spot(p,a)],17)
            cell([spot(p,a),spot(q,b),spot(q,1.),spot(p,1.)],18)
    paper.show(e,tris,x,y,s,r,bank,yaw,colors,op*DIAL['wings'],design='specimens',cam=3.9)
# Pairs defining short bounded histories. Donors include no optical strike.
# Windows do not overlap the block carrier. Use a different clock per colour
# in one, a luminance-driven gate for three ages in another.
DATES=[(116,122,'splitclock',(1145,485,665,441)),(362,368,'history',(870,516,853,227)),
       (423,431,'splitclock',(1064,493,816,394)),(546,551,'history',(1007,503,586,472)),
       (696,703,'history',(1053,507,610,417)),(801,808,'splitclock',(542,542,513,431)),
       (952,960,'history',(701,564,756,458))]
CHANNEL={k:(a,b,s,box) for a,b,s,box in DATES for k in range(a,b+1)}
def trail(bank,n):
    if n not in CHANNEL:return bank.plain(n)
    a,b,key,box=CHANNEL[n];amp=DIAL[key]
    if amp<=.001:return bank.plain(n)
    pos=(n-a+.45)/(b-a+.95)
    dx,dy,r,h=box
    I=bank.image(n)
    from exposures import NOTES
    def donor(j):
        m=n-j
        while m in NOTES:m-=1
        return bank.image(m)
    h0,w=I.shape[:2]
    xx=(np.arange(w,dtype='f4')*(1920/w)-dx)/r
    yy=(np.arange(h0,dtype='f4')*(1080/h0)-dy)/h
    rr=yy[:,None]**2+xx[None,:]**2
    matte=np.clip((1.06-rr)*3.2,0,1)*sin(pos*pi)**.88
    p=cv2.cvtColor(I,cv2.COLOR_RGB2GRAY)
    if key=='splitclock':
        # Compare with the PREVIOUS physical exposures. Flat fields remain clear.
        R,G,B=donor(2),I,donor(1)
        high=cv2.absdiff(p,cv2.cvtColor(R,cv2.COLOR_RGB2GRAY))
        matte*=np.clip((high.astype('f4')-7)*.014,0.,1.)*amp*.657
        # Protect the moving hub. A delayed exposure is permitted at its rim,
        # and almost none replaces the little star on the actual axle.
        if a==423:
            import emulsion
            cx,cy,*_=emulsion.body(n)
            rho=(xx[None,:]*r+dx-cx)**2+(yy[:,None]*h+dy-cy)**2
            matte*=.57*(.116+.884*np.clip((rho-205**2)/(359**2-205**2),0.,1.))
        alt=cv2.merge((R[:,:,0],G[:,:,1],B[:,:,2]))
    else:
        # Address determined by the ink, not by a displacement in XY.
        past=[donor(i) for i in (1,2,4)]
        smooth=cv2.GaussianBlur(p,(0,0),max(1.5,w/362.))
        k=np.clip(((smooth.astype('f4')/255.)*.86+rr*.23+pos*.32)*2.2,0,1.999)
        alt=cv2.blendLinear(past[0],past[1],np.maximum(1.-k,0),np.minimum(1.,k))
        s=np.maximum(k-1.,0.)
        alt=cv2.blendLinear(alt,past[2],1.-s,s)
        matte*=amp*.87
    matte=matte.astype('f4')
    return cv2.blendLinear(alt,I,matte,1.-matte).tobytes()

DIAL.update({s:float(os.getenv('IRIS_'+s.upper(),1)) for s in ['seeds','thermal']})
def achene(e,t,x,y,r,a,w,v,cl,op=1.):
    if DIAL['seeds']<=.001:return
    if not hasattr(e,'seeds'):
        p=e.gl.program(vertex_shader=shader('scales.vert'),fragment_shader=shader('scales.frag'))
        e.seeds=(p,e.gl.vertex_array(p,[]))
    p,va=e.seeds
    p['origin']=(x,y,r,0.)
    p['flight']=(a,v,op*DIAL['seeds'],t/30.)
    for n,c in zip(('paper','notice','hot'),cl):p[n]=rgb(c)[:3]
    e.reset();va.render(gl.TRIANGLE_STRIP,vertices=4,instances=872)
def fireprint(e,t,key,x,y,w,h,deg,level,c,op=1):
    if op<.001:return
    if not hasattr(e,'thermal'):
        p=e.gl.program(vertex_shader=shader('quad.vert'),fragment_shader=shader('thermal.frag'))
        from easel import ROOT,sampletex
        b=np.ascontiguousarray(np.load(ROOT/'data/sound.npy'))
        assert b.shape==(1170,96)
        atlas=sampletex(e.gl.texture((96,1170),1,b,dtype='f4'))
        e.thermal=(p,e.gl.vertex_array(p,[]),atlas)
        p['die']=6;p['frequency']=7
    p,va,atlas=e.thermal
    for k,s in zip(('hot','surface','light'),c):p[k]=rgb(s)[:3]
    z=radians(deg)
    p['BOX']=(x+sin(z)*h*.316,y-cos(z)*h*.316,w,h*1.83)
    p['BASIS']=(cos(z),sin(z),0,0)
    p['flight']=(e.f,(t-769)*.128,level*DIAL['thermal'],op)
    atlas.use(7);e.texture(key).use(6)
    e.reset();va.render(gl.TRIANGLE_STRIP,vertices=4)

DIAL['flames']=float(os.environ.get('IRIS_FLAMES',1))
def tinder(e,t,x,y,w,h,u,c,lean=.04,op=1.):
    if DIAL['flames']*u*op<.002:return
    if not hasattr(e,'ember'):
        p=e.gl.program(vertex_shader=shader('ember.vert'),fragment_shader=shader('ember.frag'))
        from easel import ROOT,sampletex
        b=np.ascontiguousarray(np.load(ROOT/'data/sound.npy'))
        atlas=sampletex(e.gl.texture((96,1170),1,b,dtype='f4'))
        e.ember=(p,e.gl.vertex_array(p,[]),atlas)
        p['spect']=7
    p,va,atlas=e.ember
    for k,s in zip(('oxide','celadon','porcelain'),c):p[k]=rgb(s)[:3]
    p['pos']=(x,y,w,h)
    p['clock0']=(t,u,DIAL['flames']*op,lean)
    atlas.use(7)
    e.reset();va.render(gl.TRIANGLE_STRIP,vertices=114,instances=63)
