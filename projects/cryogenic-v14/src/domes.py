"""C04 type rig. Local f=0..66; continuous time in HD screen space.
The camera itself retains the uninterrupted spin. Optical centres for type
are derived separately so the stop on the glass doesn't propagate to O.
"""
from math import sin,cos,radians
from nulls import _run,_REACH,_REACH_END,_ease
from curves import ease_at as E

def depart(f):
    # Mean delay of 12 frames; position, velocity and acceleration all
    # continuous at the two joins. The virtual end is beyond the edit.
    t=_run(f-27.,24.)/28.
    return .65*_ease(_REACH,.85*t)/_REACH_END+.35*t*t

def hold(f,a,b):
    t=min(1.,max(0.,(f-a)/(b-a)))
    return 1.-t*t*t*(10.-15.*t+6.*t*t)

def parent(f):
    # Equivalent to a 2D AE null with anchor (960,540); child spaces in px.
    travel=_run(f-12.,22.)
    z=depart(f)
    return (960.+.624*travel+12.*z,540.-.495*travel-9.*z,
            100.+.058*travel+5.6*z, .014*travel-.77*z)

def rig(f,legacy=False):
    u=f/67.
    if legacy:
        d=E('dolly',f,0,36)
        z=E('rise',f,39,67)
        l=E('lift',f,-1,38)
        v=E('rise',f,21,67)
        ctrl=(960.,540.,100.,0.)
    else:
        d=E('dolly', f-_run(f-26.,20.),0,36)
        z=depart(f)
        l=E('lift', f-_run(f-26.,24.),-1,38)
        v=E('rise',_run(f-11.,20.),0,46)
        ctrl=parent(f)
    ox=637+.51*(630-190*l+230*v-476)
    oy=610-78*l-24*u+23-55*u
    return ctrl,ox,oy,273+43*(1-d)+64*z,d,z

def world(p,x,y):
    xx,yy,sc,r=p
    a=radians(r);u=(x-960)*sc/100.;v=(y-540)*sc/100.
    return xx+cos(a)*u-sin(a)*v,yy+sin(a)*u+cos(a)*v

def sample(f,legacy=False):
    # Upper-line baseline, O, the K stem & lower cursive x-height.
    p,ox,oy,sz,d,z=rig(f,legacy)
    u=f/67.;b=E('dolly',f,-1,72)
    t=radians(-7+3.5*u+7*z)
    dx=(135+59*(1-b)-98*u-245*z)*(1+.11*z)
    dy=(5+9*u+163*z-23)*(1+.11*z)
    a=radians(-2+9*u-15*z)
    kx=(166.+153*z)*(1+.06*z);ky=-42*z*(1+.06*z)
    return [world(p,1298+105*(1-b)-74*u+108*z,263+34-68*b-182*z),
            world(p,ox,oy),world(p,ox+kx*cos(a)-ky*sin(a),oy+kx*sin(a)+ky*cos(a)),
            world(p,1104+dx*cos(t)-dy*sin(t),850+dx*sin(t)+dy*cos(t))]
