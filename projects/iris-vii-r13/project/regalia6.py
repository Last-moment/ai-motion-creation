"""Foil pinholes in the shadow puppets. All lengths in the plane of
their parent. The charm hangs from the lower wrist band, not from a finger.
"""
from math import cos,sin,sqrt,radians,pi,exp
import numpy as np
from functools import lru_cache
from nulls import Link,mount
from station import sparkle,vec
from hand6 import pose,unit,project,step,BACK
AMBER='f7ac37';GILT='ffdf6d';MINT='73fce9';SHADOW='140b1e';BRONZE='ab5516'
def cubic(a,b,c,d,t):
    s=1.-t
    return tuple(s**3*i+3*s*s*t*j+3*s*t*t*k+t*t*t*m for i,j,k,m in zip(a,b,c,d))
def row(e,points,n=24,c=GILT,width=1.74,amount=.67,beads=None,a=0.,b=1.):
    prev=cubic(*points,a)
    for j in range(1,n+1):
        v=a+(b-a)*j/n
        p=cubic(*points,v)
        if width:e.path(*prev,*p,width,c,alpha=amount)
        if beads and (j+1)%beads[0]==0:
            d=beads[1]
            e.disk(*p,d*(1.53 if j%3==0 else 1.),c,alpha=amount)
        prev=p
def pendant(e,x,y,k,roll,a=.85):
    with mount(e,Link(x,y,roll,k)):
        e.box(0,0,29.,29.,SHADOW,rot=45.)
        e.box(0,0,19.,19.,AMBER,rot=45.,alpha=a)
        e.box(0,0,14.,14.,SHADOW,rot=45.)
        sparkle(e,0,0,13,MINT,h=20.,r=0.,alpha=a)
def cloak(e,t,screen):
    # Negative crescents kept short: no facial features or painted costume.
    with mount(e,screen):
        opening=step(t,818.,832.)
        for i in (0,1):
            arc=((482.,163.+14.*i),(524.,186.+21.*i),(626.,230.+12.*i),(697.,195.))
            if i:arc=((695.,194.),(787.,181.),(856.,129.),(914.,81.))
            row(e,arc,n=27,c=AMBER,width=1.43,amount=.63*opening,beads=(3,4.6))
            row(e,arc,n=17,c=GILT,width=2.1,amount=.75*opening,a=.12+.54*step(t-i*2,822,852),b=.31+.55*step(t-i*2,822,852))
        # Single suspended ring seen between cut locks of hair.
        op=.61+.13*sin(.18*(t-838))
        with mount(e,Link(993,189,-15.-11.*step(t,837,856)+6.*step(t,860,883),1.)):
            e.disk(0,0,12.,GILT)
            e.disk(0,0,7.,SHADOW)
            e.disk(0,48.,49.,AMBER,h=99.,stroke=2.,alpha=op)
            e.disk(0,48.,42.,GILT,h=91.,stroke=1.14,alpha=.51)
            e.disk(0,97.,7.5,MINT,alpha=op)
            e.box(0.,109.,6.7,6.7,AMBER,rot=45,alpha=.82)
        def pin(v):
            a=radians(-93.+v*360./10.-.037*(t-844.))
            r=44. if v%2==0 else 18.
            return 764.+r*cos(a),498.+r*sin(a)
        # A single lapel star, no interior rendering of the chest.
        for i in range(10):
            e.path(*pin(i),*pin(i+1),2.08,GILT,alpha=.91)
            if i%2==0:e.disk(*pin(i),4.9,GILT)
        e.disk(764.,498.,23.,AMBER,stroke=1.85)
        e.box(764.,498.,10.8,10.8,MINT,rot=45)
        row(e,((741,493),(682,480),(560,464),(473,539)),n=24,c=AMBER,width=1.41,beads=(3,4.),amount=.66)
        row(e,((740,501),(670,502),(560,497),(458,581)),n=23,c=GILT,width=1.83,beads=(3,5.3),amount=.61)
        row(e,((470,539),(462,545),(461,549),(458,551)),n=7,c=AMBER,width=1.81,amount=.67)
        row(e,((772,488),(822,465),(901,445),(949,460)),n=16,c=GILT,width=1.58,amount=.55,beads=(3,4.7))
        # The moving chains are now set in regulus8.pendant.
        # short crescent on the upturned hem
        row(e,((220.,308.),(259.,359.),(228.,439.),(296.,456.)),n=25,c=BRONZE,width=1.83,amount=.72)
        row(e,((174.,244.),(260.,309.),(258.,381.),(284.,397.)),n=25,c=AMBER,width=1.67,beads=(4,4.9),amount=.77)
def cuff(t):
    P=pose(t);F=unit(P['w']-P['E'])
    N=unit(-np.array([0.,1.,0.])+F*F[1])
    cross=np.cross(N,F)
    return P['w']-F*(BACK+75.)-N*48.-cross*7.8
@lru_cache(2)
def swing():
    # Semi-implicit integration at 240 Hz. The balance trails the wrist.
    # Drive from acceleration of the attachment in the vertical plane, with
    # damping. Same sample under temporal oversampling in any rendering order.
    clock=np.arange(802.,929.01,.125)
    v=np.array([cuff(t) for t in clock])
    accel=np.gradient(np.gradient(v,axis=0),axis=0)*64.
    theta=-.12;omega=0.
    angles=[]
    for dx,dy,dz in accel:
        push=-dx*cos(theta)-(6.1-dy)*sin(theta)
        omega+=(push/123.-omega*.172)/8.
        theta+=omega/8.
        angles.append(theta)
    return clock,np.array(angles)
def fringe(e,t,camera):
    th=np.interp(t,*swing())
    pin=cuff(t)
    line=np.array([sin(th),cos(th),.09])
    def on(d):
        q=pin+line*d
        return tuple(project(camera,q)[0])
    x,y=on(0);u,v=on(99.)
    k=2016./(camera[2]-pin[2])
    if y>1150 or x<-130:return
    e.path(x,y,u,v,6.4*k,SHADOW)
    e.path(x,y,u,v,1.98*k,AMBER)
    for j in range(1,6):
        p=on(15.*j)
        e.disk(*p,9.4*k,SHADOW)
        e.disk(*p,k*(4.91 if j%2 else 3.16),GILT)
    pendant(e,u,v,k*1.11,camera[3]-th*180./pi)
