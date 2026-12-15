"""Small, reusable plates and field instruments. All geometry in display units."""
from math import *
import math,os
from functools import lru_cache
from random import Random
from easel import rgb,mix
from score import at,lerp,glide,fall,wind,snap,fr
from nulls import motion,Link,mount,clamp,FOLLOW
import rail,inkflight,paperwork as paper, transmit as tx
from rail import rail as pos,lag,trail,bell,lens
from inkflight import key
from edition import MARKS
from separation import PALETTES
BLACK='100e1b';WINE='300e28';NIGHT='101d2e';INK='0b2c36';COBALT='2221d2';TEAL='05666c'
PAPER='fff8df';BONE='f2efdf';MIST='e2f3ed';SALT='f6fbfa';GILT='ffc94c';HOT='fa3c12';CHERRY='df2036'
ICE='b6ffff';APRICOT='ffd69a';LILAC='bbabff';AZURE='338efa';LIME='dcff5c';ROSE='ff91d5';EMERALD='58f2ae';PLUM='311644'
AIR=(NIGHT,PAPER,HOT,GILT)
FOIL=(BLACK,'f4ffe8',COBALT,ICE)
FIRE=(WINE,PAPER,'f92d0f','ffc133')
SNOW=('111245',SALT,'34d5f8','ffa1ca')
def keyed(t,*keys):return motion(t,keys)
def single(t,*keys):return lens(t,keys)
def diam(x,y,d,r=0.):return Link(x,y,r,d)
def shift(t,start,bias=0.,level=1.):
    a,b=lag(t,bias);c,d=pos(start);return (a-c)*level,(b-d)*level
def ink(e,fx=.36,air=.05,noise=.022,d=.03,center=(960,540),soft=0):
    e.optical(fringe=fx,soft=soft,grain=noise,radial=d,focus=center,halo=air)
def vec(x,y,d,r):
    a=radians(r);return x+d*cos(a),y+d*sin(a)
def sparkle(e,x,y,d,c,h=None,r=0,**kw):
    e.im('star',x,y,d,d if h is None else h,col=c,rot=r,**kw)
def cross(e,x,y,d,c,th=1.5,r=0):
    e.box(x,y,d,th,c,rot=r);e.box(x,y,th,d,c,rot=r)
def poly(e,x,y,d,k,c,r=0,h=None,**kw):
    e.im(None,x,y,d,h or d,c,rot=r,kind=4,r=k,**kw)
def corner(e,x,y,s,c,sg=1):
    e.box(x+s*.5*sg,y,s,1.5,c)
    e.box(x,y+s*.5*sg,1.5,s,c)
def field(e,x,y,w,h,c,k=29,u=1.,op=1.):
    for i in (-1,1):
        for j in (-1,1):
            a=x+i*.5*w;b=y+j*.5*h
            e.box(a-k*.5*i,b,k,u,c,alpha=op)
            e.box(a,b-k*.5*j,u,k,c,alpha=op)
def negative(e,x,y,w,h,r=0):
    e.cut(x,y,w,h,rot=r);e.invert();e.flood('fff');e.reset()
def hush(e,x,y,w,h,c,r=0):
    e.box(x,y,w,h,c,rot=r)
    e.im('measure',x,y,w*.95,col=PAPER,rot=r)
def pic(e,k,x,y,w,c,h=None,r=0,**kw):e.im(k,x,y,w,h,c,rot=r,**kw)
def edgeword(e,k,x,y,w,h,c,b,r=0,d=8,foil=0,**kw):
    pic(e,k,x+d,y+d*.72,w,b,h,r,**kw);pic(e,k,x,y,w,c,h,r,foil=foil,**kw)
def vert(e,k,x,y,h,c,r=-90,**kw):
    e.im(k,x,y,h,col=c,rot=r,**kw)
def dial(e,x,y,s,c,r=0,alpha=1.):e.im('dial',x,y,s,col=c,rot=r,alpha=alpha)
def seal(e,n,t,x,y,s,c,p,r=0,sg=1,op=1,trail=0):
    # A pair of straight cancellation lines is optically aligned with the rim.
    if s<1 or op<.0001:return
    if trail:
        e.im('sines',x+sg*trail*s*.78,y,1.5*s,s*.668,c,rot=r,alpha=op)
    e.im('seal'+str(n),x,y,s,col=c,rot=r,alpha=op)
    e.im('mark'+str({0:0,1:1,2:2,3:3,4:4,5:6,6:8,7:11}[n]),x,y-.056*s,.434*s,.386*s,c,rot=r,alpha=op)
    e.im('postno',x,y+.214*s,.25*s,.08*s,c,rot=r,alpha=op)
def stamp(e,n,shape,x,y,w,h,c,b,r=0,corners=True,fill=True):
    if w<2 or h<2:return
    with mount(e,Link(x,y,r,1)):
        if fill:e.im('tooth'+str(shape),0,0,w,h,col=b)
        e.rect(0,0,w*.884,h*.9,c,stroke=max(.9,min(w,h)*.007))
        if corners:
            e.rect(0,0,w*.841,h*.858,c,stroke=max(.8,min(w,h)*.0033))
        if n is not None:
            e.im('mark'+str(n),0,-.045*h,min(w,h)*.55,col=c)
            e.im('track'+str(n),0,.33*h,min(.72*w,.05*w*e.texture('track'+str(n)).size[0]/55),.062*h,col=c)
def postal(e,t,n,x,y,w,c,p,a,vert=False):
    if not MARKS:return
    with mount(e,Link(x,y,90 if vert else 0,w/880)):
        e.rect(0,0,880,102,c,stroke=2.1)
        e.box(-392,0,94,102,c)
        e.im('no'+str(n),-392,0,66,48,p)
        e.im('mark'+str(n),-285,0,73,col=c)
        e.path(-236,-51,-236,51,2,c)
        e.im('track'+str(n),-19,-16,min(382,e.texture('track'+str(n)).size[0]*.34),31,c)
        e.im('record',-19,22,381,14,c)
        e.box(219,0,40,102,a)
        e.im('code',333,-2,165,61,c)
        for i in range(3):e.disk(218,i*23-23,11,p)
def counter(e,t,x,y,w,c,a,index,stroke=True):
    if not MARKS:return
    z=w/12.
    if stroke:e.rect(x,y,w+4,.95*z,c,stroke=1.5)
    for i in range(12):
        off=x+(i-5.5)*z
        if i==index:e.rect(off,y,z,.95*z,a)
        if i and i!=index:e.box(off-z*.5,y,1.6,z*.66,c,alpha=.6)
        e.im('mark'+str(i),off,y,z*(.77 if i==index else .67),col=c)
def crosshair(e,t,x,y,d,c,b,k=0):
    if not MARKS:return
    e.disk(x,y,d,c,stroke=1.4)
    e.disk(x,y,d*.79,c,stroke=.86)
    for j in range(4):
        r=j*90+k;u,v=vec(x,y,d*.52,r)
        e.box(u,v,d*.24,1.88,c,rot=r)
    cross(e,x,y,min(21,d*.39),b,2)
def sidebar(e,t,n,x,y,h,c,b,a,mark=True,angle=0):
    if not MARKS:return
    with mount(e,Link(x,y,angle,h/725)):
        e.box(0,0,61,725,b)
        e.im('no'+str(n),0,-313,47,61,c)
        e.box(0,-257,60,9,a)
        e.im('measure',0,-69,349,37,c,rot=90)
        e.im('jp'+str(n),0,171,84,35,c,rot=90)
        for j in range(3):
            e.rect(0,244+j*45,29,29,c,stroke=2)
            if j==n%3:e.im('star',0,244+j*45,24,col=a)
def hair(e,t,x,y,w,c,a,s=1.):
    if not MARKS:return
    e.box(x,y,w,1.5,c)
    e.im('measure',x,y+4*w/1212,w,col=c,alpha=.8)
    for j in (-1,1):
        cross(e,x+j*w*.5,y,w*.023,c,1.45);e.disk(x+j*w*.38,y,6*s,c)
    e.box(x+w*(.49-(t*.005%1.)),y,4*s,22*s,a)
def bend(e,x,y,y1,w,r,c,a,op=1.):
    e.path(x,y,x+w*r,y1,1.5,c,alpha=op);e.path(x+w*r,y1,x+w,y1,1.5,c,alpha=op)
    e.disk(x,y,7,a,alpha=op);e.rect(x+w,y1,9,9,c,alpha=op)
@lru_cache(None)
def stars(seed,N):
    rnd=Random(seed)
    return [(rnd.random(),rnd.random(),rnd.random()**4,rnd.random()) for _ in range(N)]
def sky(e,t,seed,count,c,b,dx=0,dy=0,zoom=1,centre=(960,540),op=1,size=1.,long=1.):
    if op<=.001:return
    x0,y0=centre
    for i,(a,v,s,j) in enumerate(stars(seed,count)):
        z=(.4+1.45*j)
        x=x0+((a*2200-1113)*zoom+dx*z)
        y=y0+((v*1364-682)*zoom+dy*z)
        if not -72<x<1992 or not -125<y<1205:continue
        k=size*(2+s*8)*z
        alpha=op*(.58+.41*cos(j*35+t*.054))
        if s>.45:sparkle(e,x,y,k*1.41,c if j>.33 else b,k*2.27*long,alpha=alpha)
        else:e.disk(x,y,k,c if a>.25 else b,h=k*long,alpha=alpha)
def windlines(e,t,source,axis,color,accent,start=0,end=1,count=28,slant=0,scale=1.):
    # A ruled path, placed on the same plane as the motion. No mirrored bounce.
    if not MARKS:return
    for u,v,j,k in stars(source,count):
        a=max(start,u);y=axis+(v-.5)*1048;w=(9+171*j)*scale
        x=((a*2340+(t*11.2*(.83+1.2*k)))%2340)-214
        e.box(x,y+slant*(x-960),w,1+j*2.1,color if k<.74 else accent,rot=degrees(atan(slant)),alpha=.34+.66*k)
def pathfield(e,t,x,y,dx,dy,c,b,scale=1.,ang=0):
    # Four strings and one stamped date travel with the glider.
    if not MARKS:return
    for i in range(5):
        d=i*7.*scale
        e.path(x+dx,y+dy+d,x,y+d,1.5*scale,c if i!=2 else b)
    e.im('flight',x+dx*.674,y+dy*.674-scale*21,308*scale,col=c,rot=ang)
def pole(e,t,x,y,w,c,a,h=60):
    e.path(x-w/2,y,x+w/2,y,1.5,c)
    for j in range(18):
        xp=x+w*(j/17.-.5)
        e.box(xp,y,2,h if j%4==0 else h*.5,c)
    xp=x+w*(.5-(.005*t)%1)
    e.rect(xp,y,w*.034,h,a,stroke=3)
def skyline(e,x,y,w,p,b=None,op=1.,dots=0,r=0):
    e.im('spire',x,y,w,w*941/1672,p,b,rot=r,src=2 if b else 4,contrast=1.12,lift=-.019,dots=dots,amt=.84,alpha=op)
def airmark(e,t,x,y,s,r,c,b,op=1):
    with mount(e,Link(x,y,r,s/400.)):
        e.im('airtag',0,0,397,179,c,alpha=op)
        sparkle(e,181,-65,52,b,77,alpha=op)
def guard(e):e.reset()
def transit(e,t,k,start,stop,x,y,dx,dy,d,c,accent):
    if fr(t)<start or fr(t)>stop:return
    q=at(t,start,stop);z=(q**1.6+.61*q)*.621
    e.path(x,y,x+dx*z,y+dy*z,1.23,c)
    a=x+dx*z;b=y+dy*z;crosshair(e,t,a,b,d,c,accent)
    e.im('mark'+str(k),a,b,d*.52,col=c)
