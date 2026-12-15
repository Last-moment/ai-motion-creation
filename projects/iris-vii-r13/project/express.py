"""IRIS VII · R | timing in exposure frames. Distances in 1920 gate pixels.
The flat artwork, the aperture and the free ends have separate positions.
An envelope represents velocity (integrated below), never layer opacity.
"""
from math import erf,sqrt,exp,pi,sin,cos
from functools import lru_cache
import os,passage
K=max(0.,min(1.8,float(os.getenv('IRIS_ROUTE',1.))))
SLEW=max(0.,min(1.,float(os.getenv('IRIS_RIDE',1.))))
# Each law integrates a positive, continuous speed. A Maxwellian shoulder
# can extend past either cut. It is not a zero-velocity position key.
# name : drift, (centre as fraction of duration, sigma, height)
LAWS={
 'skate':(.44,(-.028,.144,3.72),(.93,.167,4.18)),
 'bolt':(.425,(.038,.097,4.82),(1.015,.113,6.22)),
 'cast':(.89,(-.03,.136,1.84),(.87,.124,5.38)),
 'pickup':(.575,(.053,.126,5.87),(.83,.159,1.93)),
 'slip':(.282,(.31,.161,4.76),(.993,.092,1.23)),
 'thrust':(.59,(.13,.17,.59),(.762,.108,3.76),(.955,.155,1.37)),
 'lift':(.53,(.057,.152,1.71),(.561,.155,3.1)),
 'beam':(.633,(.471,.153,2.58),(1.028,.111,2.35)),
 'release':(.182,(.33,.120,1.45),(.982,.183,5.05)),
 'drop':(.29,(.163,.159,4.8),(.398,.264,.36)),
 'carry':(.94,(-.04,.241,.92),(.922,.179,.86)),
 'knife':(.491,(.026,.154,1.27),(.597,.098,3.84),(.995,.099,1.82)),
 'draw':(.286,(.054,.178,5.2),(.939,.178,2.16)),
 'orb':(.28,(.248,.091,2.69),(.641,.138,1.43),(.986,.113,2.74))}
def _area(u,law):
    base,*peaks=LAWS[law]
    return base*u+sum(z*r*1.2533141373155*erf((u-q)*.70710678118655/r) for q,r,z in peaks)
NORM={k:(_area(0,k),1./(_area(1,k)-_area(0,k)))for k in LAWS}
def tide(u,law):
    a,m=NORM[law]
    return (_area(u,law)-a)*m
def v(u,law):
    base,*peaks=LAWS[law]
    return (base+sum(z*exp(-.5*((u-q)/r)**2)for q,r,z in peaks))*NORM[law][1]
# Shot entry, exit. Displacement at entry and exit is ADDITIVE to the
# actual object carriage. Y is allowed to brake later than X. A zero on
# one axis is intentional; it can be the point of registration.
TRACK={
 0:(22,'slip',39,36,155,-49,1.4),
 22:(43,'bolt',316,-41,-339,61,1.83),
 43:(63,'cast',173,-112,-218,110,1.28),
 63:(97,'pickup',-236,73,143,-52,1.98),
 97:(128,'cast',-205,112,275,-102,1.4),
 128:(153,'skate',-193,47,391,-96,0.),
 153:(168,'release',-104,141,77,-208,1.08),
 168:(193,'slip',-207,161,242,-96,2.52),
 193:(221,'bolt',-56,184,432,-144,2.68),
 221:(240,'thrust',-263,114,364,-162,1.43),
 240:(265,'draw',-84,206,132,-139,1.28),
 265:(290,'lift',0.,92,0.,-208,1.75),
 290:(316,'knife',-161,106,235,-226,1.95),
 316:(351,'pickup',295,89,-167,-138,1.37),
 351:(379,'cast',225,-131,-373,74,2.2),
 379:(414,'beam',-168,-62,291,77,2.84),
 414:(443,'carry',0,0,0,0,0),
 443:(464,'bolt',-159,102,215,-161,1.75),
 464:(503,'cast',-231,76,266,-128,1.46),
 503:(527,'draw',255,82,-286,132,1.4),
 527:(557,'beam',-143,-153,234,101,2.3),
 557:(592,'skate',376,68,-456,113,2.62),
 592:(613,'thrust',-217,140,182,-154,2.44),
 613:(643,'orb',-390,137,301,-157,2.49),
 643:(668,'draw',-271,128,288,-109,1.12),
 668:(687,'thrust',-247,118,238,-79,1.9),
 687:(715,'skate',450,-117,-372,133,2.11),
 715:(744,'pickup',306,-92,-169,73,1.6),
 744:(761,'knife',112,161,-121,-177,2.31),
 761:(796,'skate',-193,-12,171,-61,2.18),
 796:(819,'knife',-301,249,227,-95,1.86),
 819:(835,'pickup',-94,136,183,97,1.32),
 835:(864,'cast',67,-51,-254,138,2.36),
 864:(894,'skate',277,-114,-337,78,1.41),
 894:(908,'slip',-256,-124,152,96,1.02),
 908:(945,'carry',-182,88,143,-112,2.37),
 945:(970,'beam',-319,104,398,-163,1.96),
 970:(982,'thrust',-139,-98,232,176,1.41),
 982:(1012,'skate',269,149,-431,-212,2.03),
 1012:(1039,'cast',-432,208,368,-334,2.2),
 1039:(1056,'carry',-978,300,301,-179,.33),
 1056:(1093,'bolt',-413,119,601,-109,2.41),
 1093:(1126,'draw',-245,96,28,-47,1.86),
 1126:(1170,'drop',0,0,0,0,1.7)}
# Y carries the late component; normalise at its own asymptotes rather than
# forcing its velocity to vanish on the same frame as X.
@lru_cache(32768)
def offset(start,t):
    end,law,x0,y0,x1,y1,lag=TRACK[start]
    u=(t-start)/(end-start)
    a=tide(u,law)
    b=tide(u-lag/(end-start),law)
    return (x0+(x1-x0)*a)*K,(y0+(y1-y0)*b)*K
def run(s,t,x,y,tail=0.,gain=1.):
    u,v=offset(s,t-tail)
    xx,yy=x+u*gain,y+v*gain
    if not tail and gain==1. and K==1. and s!=894:
        return passage.on_rail(s,t,xx,yy)
    return xx,yy
# A small part of the old rostrum speed remains under the new time law.
# This clock only drives props, gates stay on the absolute score.
def ride(s,t,old):
    if not SLEW:return old
    e,g=TRACK[s][:2]
    blend={0:.34,43:.31,63:.41,97:.35,128:.47,193:.43,240:.48,265:0.,290:.39,316:.32,351:.45,379:.25,414:.69,443:.46,503:.33,557:.69,687:.51,761:.26,835:.41,864:.35,908:.24,1012:.34,1093:.31,1126:.6}.get(s,.54)
    # Both moving sheets remain live while under the moving matte.
    feel={128:'carry',153:'skate',168:'carry',316:'beam',414:'carry',503:'carry',687:'carry',835:'carry',1039:'skate'}.get(s,g)
    goal=s+(e-s)*tide((t-s)/(e-s),feel)
    return old+SLEW*blend*(goal-old)
def ribbon(t,origin):
    # Pan left through a 2,600-pixel pitch. Hold registration at the centre,
    # release the rotary scale a few exposures later. The ribbon driver
    # and every bend of the mesh query the same function.
    if not K:return origin
    u=(t-411)/35.
    a=.36*tide(u,'skate')+.64*tide((t-413)/32.,'beam')
    b=.47*tide(u,'skate')+.53*tide((t-415)/31.,'lift')
    s=.67*tide((t-413)/33.,'knife')+.33*tide(u,'carry')
    goal=(2214-2703*a,225+642*b,62+491*s,.24*s)
    return tuple(x+(y-x)*K for x,y in zip(origin,goal))
def seal(t,old):
    if K==0:return old
    # Single flight into the pearl. Ease only the impact, then leave
    # room for the corner cancellation. No horizontal rebound before it.
    def sig(q,a):return .5+.5*erf((t-q)*.70710678/a)
    # Continue on a shallow diagonal then brake to the actual centre.
    # The keys use distinct arrival times, the ink keeps travelling.
    x=282+483*sig(1093.5,3.65)+167*sig(1104.,6.9)+34*sig(1119.,6.3)-7*sig(1137,3.9)
    y=816-217*sig(1093.,3.15)-129*sig(1104.6,7.63)+49*sig(1131.3,4.28)
    return tuple(p+K*(q-p)for p,q in zip(old,(x,y)))
def paperbird(k,row,lag=0.):
    if not K:return row
    x,y,s,r,b,w=row
    ax,ay=offset(63,k-lag)
    # A folded wing does not translate like its projected shadow.
    # Drive the turn late; keep the palm point and subsequent departure.
    u=.5+.5*erf(.199*(k-lag-84.55))
    x+=ax-73*K+118*K*u
    y+=ay+38*K-97*K*u
    q=k-lag
    late=.5+.5*erf((q-80.55)/3.4)
    x+=K*68*(late-.29);y-=K*53*(late-.29)
    return x,y,s*(1.+.037*K*(u-.42)),r+K*(4.8-13.15*late+2.9*u),b+K*8.3*(late-.29),w
def star(t,xx,yy,s,name):
    # The burning mote and the animal's eye are the same point of light
    # across the exposure. Outside the eye run, let the violet lens take over.
    if not K:return xx,yy,s
    from score import step
    if name=='paper':
        a=step(t,313,324)*(1-step(t,343,354))
        dx,dy=offset(316,t)
        return xx+dx*a,yy+dy*a,s
    if name!='post' or not 737<t<904:return xx,yy,s
    dx=dy=0.
    for n,g in ((744,.82),(761,.94),(796,.63),(819,1.),(835,1.),(864,.75),(894,1.)):
        stop=TRACK[n][0]
        k=step(t,n-3,n+3)*(1.-step(t,stop-3,stop+3))
        if k<=0:continue
        a,b=offset(n,t)
        dx+=k*g*a;dy+=k*g*b
    xx+=dx;yy+=dy
    # From the mane onwards the relief has a real luminous centre.
    # Fuse there, release the duplicate head and let the original motif carry.
    if t>811:
        f=step(t,811,819)
        x0,y0=socket(819,t)
        if t>828:
            x1,y1=socket(835,t)
            m=step(t,828,836)
            x0+=m*(x1-x0);y0+=m*(y1-y0)
        xx+=f*(x0-xx);yy+=f*(y0-yy)
        s*=1.-step(t,822,826)
    return xx,yy,s

def collet(n,frame,t):
    """The eye is one hinge shared by the engraving and the travelling ember."""
    from dolly import travel
    if n==819:
        dx,dy=travel(t,'wall',828,1.,1.38)
        return run(n,frame,811+.37*dx+.199*2224,591+.41*dy-.287*2224/1.5)
    if n==835:
        dx,dy=travel(t,'mane',847,1.,1.44)
        return run(n,frame,1171+.279*dx,311+.239*dy)
    raise ValueError(n)
def socket(n,t):
    from cadence import local
    return collet(n,t,local(n,t))
