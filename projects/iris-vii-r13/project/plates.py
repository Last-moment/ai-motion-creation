"""Reusable pieces of the print and the optical assembly."""
from timing import *
from easel import mix,rgb
# Inks. No pure white burn across the entire stage.
BONE='f2f1e9'
INK='0b0b0d'
BLACK='050509'
BLUE='2012ed'
NIGHT='0e0c61'
ACID='c8fd04'
ICE='d4e6fa'
LILAC='c9bdff'
FUCHSIA='ff4f94'
SOFT='e0e4e2'
def star(e,x,y,w,col,h=None,**kw):
    e.im('star',x,y,w,h or w,col,**kw)
def label(e,k,x,y,w,col,align=.5,**kw):
    e.im(k,x+(.5-align)*w,y,w,col=col,**kw)
def pos(x,y,s,a):
    t=math.radians(a)
    return x+s*cos(t),y+s*sin(t)
def fleck(e,x,y,d,col,a=0,thin=False):
    e.disk(x,y,d,col,stroke=max(1,d*.027))
    star(e,x,y,d*(.58 if thin else .9),col,rot=a)
def eye(e,x,y,w,lo=INK,hi=BONE,**kw):
    # Anchor the design on the pupil in the actual source plate.
    e.im('eye',x+.0013*w,y+.01172*w,w,col=lo,hi=hi,**kw)
def printiris(e,x,y,w,lo=INK,hi=BONE,rot=0,**kw):
    # Anchor the photographic plate on the stamen.
    a=math.radians(rot)
    u=.042*w;v=-.045*w
    e.im('iris',x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),w,col=lo,hi=hi,rot=rot,**kw)
def silver(e,q,front=0,split=.26,irid=.36,silk=.18,relief=.69,fil=ACID,
           anthers=15,petal=1.04,pupil=.119,particles=0,style=0,lo=INK,hi='e0e4ff',
           stamen=1,core='3030ce',parts='flower',particle_size=1):
    q=dict(q,cut=front,split=split)
    e.flower(**q,part=parts,width=petal,irid=irid,silk=silk,relief=relief,style=style,ink=lo,rgbx=hi)
    if pupil:
        e.flower(**q,part='pupil',size=pupil,z=pupil*.85,rgbx=core,tint=.71,irid=irid)
    if anthers:
        e.flower(**q,part='filament',count=anthers,width=1.34*stamen,tint=.58,rgbx=fil,irid=.34)
        e.flower(**q,part='anther',count=anthers,width=1.05*stamen,style=1,rgbx=fil)
    if particles:
        e.flower(**q,part='pollen',count=particles,width=particle_size,amp=.39,irid=irid,silk=silk*.7)
def word(e,x,y,w,col=ACID,depth=0,rot=0,**kw):
    if depth:e.im('titIV',x+3*depth,y+6*depth,w,col=INK,rot=rot,**kw)
    e.im('titIV',x,y,w,col=col,rot=rot,**kw)
    e.im('titWire',x,y,w,col=col,rot=rot,**kw)
def ringtype(e,x,y,s,tilt,turn,phase=0,roll=0,yaw=0,width=.9,wave=.65,twist=.74,
             z=0,cut=0,split=.26,speed=0,fore=INK,back=BONE,foil='orbit',style=1,
             nr=3,holes=28,cam=4.2,wire=False,**kw):
    q=dict(x=x,y=y,s=s,tilt=tilt,turn=turn,phase=phase,roll=roll,yaw=yaw,twist=twist,
           z=z,wave=wave,cam=cam,cut=cut,split=split)
    e.flower(**q,part='tape',width=width,style=style,rgbx=back,ink=fore,printx=(nr,speed,1.49,holes),foil=foil,**kw)
    if wire:e.flower(**q,part='wire',width=1.,style=1,rgbx=back,rad=.095*width)
def cropink(e,key,x,y,w,h,cut,col,**kw):
    e.cut(*cut);e.im(key,x,y,w,h,col,**kw);e.uncut()
