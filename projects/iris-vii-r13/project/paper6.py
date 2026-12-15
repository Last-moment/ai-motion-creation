"""A folded paper messenger in the same camera as the palm.
Transmission through the creases is the sole interior linework. The leading
point shares the actual upper contour of the index finger before take-off.
"""
from functools import lru_cache
from math import radians,cos,sin
import numpy as np
import hand6
from score import carry
from passage import xy
from easel import shader,gl
from nulls import Link
FIRST=857.
DEPTH=2016.
def perched(t,camera):
    P=hand6.pose(t);u,v,d,r=camera(t)
    a,b=P['bones']['index'][:2]
    pin=a+.48*(b-a)
    tang=hand6.unit(np.cross(b-a,np.array([u,v,d])-pin))
    # One radius to the illuminated top of the pad.
    return pin+tang*hand6.L*hand6.DIGITS['index'][3]*.945-np.array([0.,88.,0.])
def origin(t,camera):
    # Preserve the tangent of the index pad, including its rotation.
    # The path in the finder and the distance of the folded paper from
    # the lens are independent. Reconstruct the stage point before
    # folding the wings and sampling the shutter.
    if t<=FIRST:return tuple(perched(t,camera))
    contact=perched(FIRST,camera)
    def top(f):return hand6.project(camera(f),perched(f,camera))[0]
    V=(top(FIRST+.0125)-top(FIRST-.0125))*40.
    vk=(perched(FIRST+.0125,camera)[2]-perched(FIRST-.0125,camera)[2])*40.
    X0,Y0=top(FIRST)
    z=carry(t,((FIRST,contact[2],vk),(863,contact[2]*.69+107.,31.),
      (870,334.,21.),(877,417.,3.5),(884,428.,1.4),(889,436.,2.3),
      (899,486.,12.),(908,596.,14.1),(918,639.,1.)))
    px,py=xy(((FIRST,X0,Y0,*V),(859.5,X0+2.5*V[0]-9.8,Y0+2.5*V[1]-19.7,V[0]-7.8,V[1]-15.),
              (864,1326.,275.,-14.65,-16.83),(870,1276.,226.,-4.5,-1.31),
              (876,1259.,237.,-3.52,6.2),(880,1240,279,-9.86,10.27),
              (884,1185,322,-19.42,9.1),(890,1031,362,-31,3.),
              (897,806,406,-33,12),(901,704,486,-16,30),(903,690,550,1,31),
              (906,748,606,27,-8),(908,811,584,34,-16),
              (912,900,550,14,-3),(917,951,546,9,.5)),t)
    u,v,d,r=camera(t)
    x,y=Link(u,v,-r,(d-z)/DEPTH).at(px-960,py-540)
    return x,y,z

def fold(t):
    # A keel and the two real creases. The leading wing starts first.
    w=carry(t,((834,66.,0.),(842,16.,-3.7),(848,12.,.61),(854,23.,1.4),
        (862,53.,4.7),(866,62.,0.),(875,13.,-6.1),(880,1.,.1),
        (891,37.,5.1),(897,48.,-.7),(905,10.,-3.8),(916,32.,3.)))
    return radians(w)
def geometry(t,camera):
    centre=np.array(origin(t,camera))
    yaw=radians(carry(t,((841,0.,0.),(857,0.,0.),(871,19.,1.47),(884,31.,.6),
        (895,40.,1.2),(903,53.,1.8),(911,84.,6.3),(924,157.,4.))))
    roll=radians(carry(t,((835,0.,0.),(857,0.,0.),(867,-7.,-1.),
        (878,-13.,-.28),(888,-14.,.24),(898,-4.,1.9),(909,30.,4.4),(920,87.,4.))))
    # Release comes after the flash. The paper tip cannot rotate off its
    # seat when it is still perched.
    rise=hand6.step(t,837.,847.)
    size=.12+.88*rise
    a,b,c,d=cos(yaw),sin(yaw),cos(roll),sin(roll)
    def mat(P):
        x,y,z=P
        y=(y-88.)*size+88.
        x*=size;z*=size
        u=x*a-z*b
        return centre+(u*c-y*d,u*d+y*c,x*b+z*a)
    out=[];names={}
    A=(-45.,23.,0.);B=(40.,25.,0.);C=(0.,88.,0.);R=(1.,-8.,0.)
    H=(-79.,-44.,0.)
    def tri(i,*v):
        for k,pt in enumerate(v):out.append((*mat(pt),1. if k==0 else 0.,1. if k==1 else 0.,i))
    # folded bill and a double narrow neck
    head=(-68.,-40.,0.)
    tip=(-121.,-16.,0.)
    beak=(-80.,-24.,0.)
    low=(-40.,57.,0.)
    tri(0,tip,H,beak);tri(1,H,beak,head)
    tri(2,beak,head,low);tri(3,head,A,low)
    tri(4,low,A,C)
    tri(5,C,B,(68.,37.,0.))
    tri(6,B,(125.,-30.,0.),(68.,37.,0.))
    tri(7,A,R,B)
    tri(8,A,C,B)
    names.update(contact=mat(C),crest=mat(R),beak=mat(tip),tail=mat((125.,-30.,0.)))
    for side in (-1,1):
        r=fold(t-(1.35 if side<0 else 0.))
        h=hand6.unit(np.array(B)-A)
        # Local wing plane rotated about exactly the A-B line.
        u=hand6.unit(np.cross(h,hand6.Z))
        n=hand6.Z*side
        def wing(span,height):
            return np.array(A)+h*span+height*(cos(r)*u+sin(r)*n)
        tip=wing(38. if side<0 else 130.,122. if side<0 else 114.)
        mid=wing(31. if side<0 else 65.,11.)
        j=9+3*(side>0)
        tri(j,A,tip,mid);tri(j+1,mid,tip,B);tri(j+2,mid,A,B)
        names['near' if side>0 else 'far']=mat(tip)
    return np.array(out,'f4'),names
def draw(e,t,camera):
    if not hasattr(e,'bird6'):
        p=e.gl.program(vertex_shader=shader('palm.vert'),fragment_shader=shader('crane.frag'))
        v=e.gl.buffer(reserve=6400,dynamic=True)
        vao=e.gl.vertex_array(p,[(v,'3f 3f','space','local')])
        e.bird6=(p,v,vao)
    p,v,vao=e.bird6
    u,y,d,a=camera(t)
    p['camera']=u,y,d
    p['banking']=cos(radians(a)),sin(radians(a));p['moment']=t-857.
    mesh,marks=geometry(t,camera)
    v.write(mesh.tobytes())
    e.raise_depth();e.gl.enable_only(gl.DEPTH_TEST|gl.BLEND)
    e.gl.depth_func='<='
    vao.render(gl.TRIANGLES,vertices=len(mesh))
    e.reset();e.raise_depth()
