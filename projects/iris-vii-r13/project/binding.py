"""Small engraved parts preserved from IRIS IV. The tick marks, point-
registers and ruled image boxes settle independently of the picture plane.
These marks go on the separate press stocks, before optical recombination.
"""
from optical import *
from dolly import travel,far,high,settle
def litho(e,k,x,y,w,c,r=0,op=1.,h=None):
    if rail.DETAIL>.0001:pr(e,k,x,y,w,c,h,r,alpha=op*rail.DETAIL)
def micro(e,n,x,y,w,c,b=None,r=0,op=1.):
    if rail.DETAIL<=.001:return
    if b:e.box(x,y,w+17,.222*w+6,b,rot=r,alpha=op)
    litho(e,'micro'+str(n%12),x,y,w,c,r,op)
def grad(e,x,y,w,c,r=0.,op=1.):
    litho(e,'vernier',x,y,w,c,r,op)
def etched(e,i,x,y,w,c,b,r=0.):
    if w<=1 or rail.DETAIL<.001:return
    e.disk(x,y,w,b);e.disk(x,y,w*.958,c,stroke=max(1.52,w*.0189))
    litho(e,'etch'+str(i%6),x,y,w*.735,c,r)
def group(e,t,i,x,y,w,d,c,b,n=4,lat=2.11,r=0.,enter=None,ink=None):
    # Group, rather than an array of separately keyframed floating badges.
    # The upper and lower glyph use the same rail at different dates.
    if rail.DETAIL<.001:return
    for j in range(n):
        dt=t-j*lat*rail.TRAIL;dx,dy=trail(dt,3.73);shift=(j-(n-1)*.5)*d
        u,v=vec(x,y,shift,90+r)
        z=w
        if enter is not None:
            z*=fall(dt,enter,enter+12,2.36)
            u+=settle(dt,enter+8,133,13,15,.243,.29)
        etched(e,i+j,u+dx*.129,v+dy*.237,z,ink if ink and j==i%n else c,b,-.59*dt if j%2 else 0)
def header(e,t,i,ink,paper,g,ref=0,at=76,sm=1.):
    if rail.DETAIL<.001:return
    dx,dy=trail(t-3*rail.TRAIL,3.73)
    v=at+.09*dy
    e.box(291,v,427*sm,78*sm,paper)
    litho(e,'chip'+str(i),291,v,419*sm,ink)
    grad(e,1033+.16*dx,v-12,883*sm,ink)
    litho(e,'turnStory',1706+.26*dx,v,253*sm,ink)
    sparkle(e,1860,v,26,g,51)
def footer(e,t,i,ink,paper,g,y=990,sm=1.):
    if rail.DETAIL<.001:return
    xx,yy=trail(t-rail.TRAIL*1.97,3.73)
    litho(e,'nameIV',512+.082*xx,y,810*sm,ink)
    litho(e,'punches',1435+.158*xx,y,821*sm,ink)
    x=988+.117*xx
    e.disk(x,y,62,paper);e.disk(x,y,54,g,stroke=2.13)
    e.disk(x,y,47,g,stroke=1.52)
    sparkle(e,x,y,29,g,36,r=t*.17)
def astrolabe(e,t,x,y,s,c,d,p,off,opacity=1):
    # Three linked registrations: reticule, turned edge and point of light.
    dx,dy=trail(t,1.55*rail.TRAIL)
    litho(e,'escapement',x-dx*.32,y-dy*.32,s*2.78,c,off-39,.86*opacity)
    e.disk(x,y,2*s+5,c,alpha=opacity);e.disk(x,y,2*s,d,alpha=opacity)
    litho(e,'fibres',x,y,s*1.93,c,-off*.61,.86*opacity)
    e.disk(x,y,1.01*s,c,alpha=opacity)
    sparkle(e,x,y,s*.92,p,s*.94,r=off*.21,alpha=opacity)
def terminus(e,t,x,y,w,c,b,g,n=0):
    if rail.DETAIL<.001:return
    with mount(e,Link(x,y,0,w/740)):
        litho(e,'focusRule',-247,0,240,c)
        litho(e,'keystrip',116,0,463,c)
        e.box(-99,0,1.62,57,c)
        sparkle(e,-77,0,24,g,40)
def pathmarks(e,t,x,y,d,c,sign=1,l=0.):
    if rail.DETAIL<.001:return
    with mount(e,Link(x,y,l,d/1920)):
        dx,dy=trail(t,3.65*rail.TRAIL)
        for i in (-1,1):
            k=sign*i
            e.box(k*776,0,316,1.76,c,alpha=.89)
            e.box(k*776,-5,316,.8,c,alpha=.77)
            e.box(k*(712+dx*.23),0,19,9,c)
            sparkle(e,k*612,0,16,c,29)
            e.disk(k*510,0,17,c,stroke=1.51)
def tangent(e,t,k,x,y,w,c,p,g,r=0.,underside=False):
    if rail.DETAIL<.001:return
    with mount(e,Link(x,y,r,w/857)):
        if underside:e.box(0,0,881,104,p)
        grad(e,-26,-22,764,c)
        e.im('mark'+str(k),398,0,75,col=g)
        e.im('track'+str(k),-138,29,536,38,c)
        e.im('no'+str(k),303,27,62,41,c)
        e.box(207,29,93,1.56,c)
def ribbonIV(e,x,y,w,h,c,b,g,t,k,r=0):
    if rail.DETAIL<.001:return
    with mount(e,Link(x,y,r,1)):
        e.box(0,0,w+4,h+5,b)
        e.cut(0,0,w-8,h-32)
        z=(t*.038+k*.2)%1.
        for j in range(-4,5):
            u=(j-z)*h*1.34
            if abs(u)>w*.54+h:continue
            sc=(k+j-floor(t*.038+k*.2))%5
            if sc==0:e.im('cirrus',u,0,h*1.29,h-18,c,b,dots=4.1,contrast=1.54)
            if sc in (1,2):
                e.box(u,0,h*1.29,h-18,c)
                litho(e,'etch'+str((j+k)%6),u,0,h*.74,b)
            if sc==3:e.im('eye',u,0,h*1.29,h-17,b,g,dots=4,contrast=1.46)
            if sc==4:
                e.box(u,0,h*1.29,h-15,g)
                e.im('post',u,0,h*1.18,col=b)
        e.uncut()
        for j in [-1,1]:
            e.box(0,j*(h*.5-8),w-24,2,c)
            litho(e,'fence',0,j*(h*.5-7),w-25,c,h=13)
