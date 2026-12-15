"""IRIS × Night Courier. Counters, type, negatives, inherited optical mechanics."""
from station import *
from timing import drive,carry_through,impulse
from nulls import attach,ORIGIN
from plates import ringtype,silver,eye,printiris
import splice
SOOT='0a0911';OIL='100d1b';VELLUM='eeeadd';KOBE='2519ef';ACID='d9fb03'
INKSET=(SOOT,VELLUM,KOBE,ACID)
AIRSET=(SOOT,VELLUM,'eb422b',ACID)
def old(k):return 'prior/'+k
def pr(e,k,x,y,w,c,h=None,r=0,**kw):e.im(old(k),x,y,w,h,c,rot=r,**kw)
def measured(t,*pairs):return drive(t,pairs)
def times(t,entry,exit,leap=3.4,leave=4.6,body=.83,power=3.8):
    return carry_through(t,entry,exit,leap,leave,power,body)
def whip(t,head,seat,tail,shoulder=.14,travel=12.):
    # Slip into contact and leave under a different acceleration.
    return single(t,(head-travel,-1.16),(head,-.58),(head+2.75,-.13),
                (head+6.125,shoulder),(seat,0.),(tail-5,.156),(tail,.92),(tail+4,1.4))
def short(t,hit,j=.92,d=13.):
    return impulse(t,(hit,),(1,.87,.66,.45,.274,.158,.074,.028,.005))*j
def slide(e,t,keys,pivot=(960,540),age=0.,gain=1.):
    x,y,r,z=motion(t-age*rail.TRAIL,keys)
    k=gain*splice.DRIFT
    return attach(*pivot,x*k,y*k,r*k,1.+z*.01*k)
def oldCap(e,t,n,k=0,c=VELLUM,g=ACID,b=SOOT):
    if not MARKS:return
    import binding as iv
    iv.header(e,t,n,c,b,g,k,at=58,sm=.88)
    e.box(961,111,1817,1.3,c,alpha=.54)
def baseband(e,t,n,y=1019,c=VELLUM,b=SOOT,g=ACID,stop=0):
    if not MARKS:return
    import binding as iv
    e.box(960,y-46,1824,1.26,c,alpha=.48)
    iv.footer(e,t,n,c,b,g,y,.92)
def crest(e,t,n,x,y,d,c,b,g,rot=0):
    if not MARKS:return
    e.disk(x,y,d,b)
    e.disk(x,y,d*.966,c,stroke=2.05);e.disk(x,y,d*.801,c,stroke=1.06)
    e.im('mark'+str(n),x,y,d*.609,col=g,rot=rot)
    e.im('dial',x,y,d*1.24,col=c,rot=-t*.29+rot)
def cells(e,t,x,y,w,c,b,g,n=0,angle=0,shift=0.):
    if not MARKS:return
    with mount(e,Link(x,y,angle,w/625)):
        for i in range(6):
            a=(i-2.5)*100;idx=(i+n)%6
            j=1.-.19*max(0.,abs(i-2.5)-1.55)
            a+=shift*(i-3.)
            e.box(a,0,98,j*87,g if i==n%6 else b)
            e.rect(a,0,99,j*88,c,stroke=1.4)
            if i==n%6:pic(e,'mark'+str(n),a,0,65,b,65)
            else:pr(e,'wafer'+str(idx),a,0,68,c,74)
def rim(e,t,n,x,y,h,c,b,g,r=0.):
    if not MARKS:return
    with mount(e,Link(x,y,r,h/800)):
        e.box(0,0,58,814,b)
        pr(e,'vert'+str(n),0,-85,42,c,362)
        e.im('mark'+str(n),0,187,48,col=g)
        pr(e,'artistV',0,313,30,c,149)
        e.rect(0,0,60,815,c,stroke=1.3)
        e.box(0,-326,57,5,g)
def edgePair(e,t,x,y,w,h,c,g,number,shift=0.):
    # Calibration plate. Glyph advance, positive frames and two little
    # coordinate rulers carry through continuous travel in the ink.
    if not MARKS:return
    for sign in (-1,1):
        u=x+sign*w*.5;v=y+sign*shift
        e.box(u,v,1.5,h,c)
        for j in range(25):
            off=(j-12)*h/24;length=17 if j%4==0 else 7.5
            e.box(u+.5*sign*length,v+off,length,1.7,c)
        pr(e,'wafer'+str((number+(sign==1))%6),u+54*sign,v-h*.38,66,c,75)
        e.im('mark'+str(number),u+54*sign,v+h*.397,62,col=g)
        e.im('code',u+48*sign,v,186,37,col=c,rot=sign*90)
def rota(e,t,x,y,d,flip,c,b,g,tilt,drift=0,rot=-11,body='record',wi=.72):
    # Simultaneous passage behind and in front of the same physical rim.
    ringtype(e,x=x,y=y,s=d,tilt=tilt,turn=rot,phase=13+.212*t,
       roll=t*.72,yaw=-13,width=wi,wave=.13,twist=.24,cut=flip,split=.0,
       speed=drift,fore=c,back=b,foil=body,style=1,nr=4.6,holes=41,cam=4.8,wire=True)
def floret(e,t,x,y,s,lift,angle,roll=0,open_=1.,n=0,g=ACID,hi='f0f5ff',base=SOOT,shard=0):
    q=dict(x=x,y=y,s=s,tilt=lift,yaw=angle,turn=-9.,roll=roll,bloom=open_,hole=.005,
           twist=.096+shard*.31,wave=.78,amp=.46*shard,light=(.12+.32*(t*.013%1.),-.294),hue=.11)
    silver(e,q,front=n,split=.08,irid=.44,silk=.22,relief=.81,fil=g,anthers=15,
           petal=1.04,pupil=.103,particles=0,lo=base,hi=hi,stamen=1.0,core=KOBE)
def band(e,t,x,y,d,spin,tilt,roll,c,b,letter,width=.86,irid=.09,depth=0.,cut=0,rad=0):
    e.flower(part='ring',s=d,x=x,y=y,turn=roll,tilt=tilt,roll=spin,phase=0,z=depth,off=depth,
      rad=rad,width=width,style=1,rgbx=b,ink=c,irid=irid,foil=letter,
      printx=(3.2,-t*.012,1.32,0),cut=cut,split=.0,light=(.18,-.24))
def envelopeEdge(e,t,x,y,d,c,r,n=0):
    e.disk(x,y,d,c,stroke=1.48);e.disk(x,y,d*1.034,c,stroke=1.3)
    dial(e,x,y,d*1.217,c,r,.81)
    e.im('mark'+str(n),*vec(x,y,d*.54,r),d*.08,col=c)
def silverlines(e,t,x,y,s,turn,phase,cut,foil='record',back=KOBE,c=VELLUM,amount=1.,wire=True,r=.88):
    z=dict(x=x,y=y,s=s,cam=4.6,tilt=6.6,yaw=9.,turn=turn,runs=r,phase=phase,wave=amount)
    e.flower(part='swoop',**z,cut=cut,width=.95,foil=foil,printx=(3.68,-t*.006,1.46,0),
             style=1,ink=c,rgbx=back,irid=.062)
    if wire:
        e.flower(part='thread',**z,cut=cut,amp=-.196,width=.91,style=1,rgbx=c)
        e.flower(part='thread',**z,cut=cut,amp=.236,width=1.09,irid=.33)
def timeBanner(e,x,y,w,n,c,b):
    e.box(x,y,w,54,b);pr(e,'chip'+str(n),x,y,w*.9,c,40)
def plateBite(e,x,y,w,h,n,c,b,a):
    e.rect(x,y,w,h,c,stroke=1.65)
    e.im('mark'+str(n),x-w*.34,y,h*.83,col=a)
    e.im('track'+str(n),x+w*.112,y,w*.64,h*.38,c)
def lock(e,t,x,y,r,c,g):
    dial(e,x,y,r*2.1,c,t*.61)
    e.disk(x,y,r*1.78,c,stroke=1.6)
    e.im('star',x,y,r*.46,r*.83,g)
    for a in (0,90,180,270):
        e.box(*vec(x,y,r*1.08,a),r*.26,1.86,c,rot=a)
def shell(e,t,x,y,d,c,b,angle=0,open_=.32):
    e.raise_depth()
    e.flower(part='shutter',s=d,x=x,y=y,turn=angle,twist=.48+open_*.48,hole=open_,irid=.32,rgbx=b,style=4,ink=c)
    e.reset()
