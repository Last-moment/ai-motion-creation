"""Two insert movements. Coordinates use the final 1920 x 1080 aperture.

The mark is printed AFTER both exposed surfaces. Its corners can remain legible
while the underlying shutters retain their actual distance and integration.
IRIS_LAMP_D=0 or IRIS_FLIGHT_D=0 disables one passage independently.
"""
import os
from math import cos, sin, hypot, radians, pi, degrees, atan2
from station import sparkle
from passage import xy, active, K
from score import carry
from margins3 import line
from nulls import clamp
import passage

LAMP=os.environ.get('IRIS_LAMP_D','1')!='0' and active('JOIN')
FLIGHT=os.environ.get('IRIS_FLIGHT_D','1')!='0' and active('JOIN') and active('PATH')
INK='0b1a3c'
CYAN='75faf6'
IVORY='fff7d5'
GOLD='ffce47'
AQUA='085954'
RED='fa2456'

# Geometry, followed by an independent shutter. The 169 exposure always contains
# its own negative star even in the middle of the diagonal bird/lamp transfer.
EMBER=((166.35,1181,332,15,-34),(167.,1191,305,14,-42),
       (167.46,1191,296,-29,1),(168.25,1046,378,-265,168),
       (169.17,800,581,-235,224),(170.2,626,741,-87,78),
       (171.1,576,794,14,-12),(172,604,773,31,-24),
       (174,677,723,42,-28),(176,774,665,47,-31),(178,860,604,38,-28))
def mouth(v):
    x=clamp(v)
    return x*x*(3-2*x)
def thin(f,amount):
    return f+(round(f)-f)*amount
def ray(e,x,y,u,v,stroke,col,alpha=1.):
    if alpha>.003 and stroke>.05:line(e,x,y,u,v,stroke,col,alpha)
def tip(t):
    return xy(EMBER,t)
def amber(e,t):
    if not 166.48<t<178.36:return
    fade=mouth((t-166.49)/.83)*(1.-mouth((t-173.55)/4.78))
    if fade<.002:return
    f=thin(t,.887*mouth((t-166.5)/1.1)*(1-mouth((t-171.03)/2.65)))
    x,y=tip(f)
    # A tongue of yellow stock runs before the star. It already touches the new
    # image at its upper edge before the entire piece of blue paper can be seen.
    body=mouth((t-166.91)/1.61)*(1.-mouth((t-169.22)/3.47))
    if body>.004:
        first=166.99+max(0.,t-168.2)**1.27*.73
        last=min(171.11,t+1.44+.84*mouth((t-166.74)/1.18))
        if last>first:
            trail=[]
            for i in range(23):
                u=i/22.;a=first+u*(last-first)
                tx,ty=tip(a)
                s=sin(pi*u)**.65
                trail.append((tx,ty,body*(.17+.83*s),a))
            for shift,width,col,op in [(0,58,INK,.90),(0,39,GOLD,.99),(0,11,IVORY,.99),(-25,3.2,AQUA,.77),(53,3.0,CYAN,.87)]:
                for (j,k,w,a),(l,m,W,b) in zip(trail,trail[1:]):
                    q=.5*(W+w)
                    ray(e,j+shift*w*.71,k+shift*w*.705,l+shift*W*.71,m+shift*W*.705,
                        width*(.11+.89*q),col,op*min(1.,q*1.92))
            for i,(a,b,g,_) in enumerate(trail[2:-1:3]):
                if g>.2:
                    e.disk(a+9*g,b+8*g,11*g,INK,alpha=g)
    d=carry(f,((166.34,325,231),(167,513,128),(167.4,544,-4),
               (168.88,368,-108),(170.54,212,-39),(171.68,198,-6),
               (173.64,159,-28),(175.82,73,-28),(178.35,9,-11)))
    # The yellow/blue change happens in the *hole*. No all-frame flash.
    contact=mouth((f-167.3)/1.34)
    reveal=mouth((f-170.1)/1.8)
    tilt=-12.-21.4*mouth((f-167.2)/1.65)+38.6*mouth((f-169.4)/4.2)
    if contact>.02:
        # The dark etching around a pale glint separates it from the white filament.
        e.disk(x,y,d*(.64+.24*reveal),INK,alpha=fade*contact*.89)
        e.disk(x,y,d*(.66+.22*reveal),GOLD,stroke=4.28,alpha=contact*fade)
        if reveal>.03:
            D=d*(.76+.49*reveal)
            e.disk(x,y,D,CYAN,stroke=2.3,alpha=fade*reveal*.89)
            for j in range(11):
                a=radians(-103+j*10.65-53*reveal)
                u,v=cos(a),sin(a)
                ray(e,x+D*.49*u,y+D*.49*v,x+(D*.5+(21 if j%5==0 else 10))*u,
                    y+(D*.5+(21 if j%5==0 else 10))*v,3.42,IVORY,reveal*fade)
    sparkle(e,x,y,d*1.26,INK,d*1.64,tilt,alpha=fade*contact)
    sparkle(e,x,y,d*1.105,IVORY,d*1.407,tilt,alpha=fade)
    sparkle(e,x,y,d*.79,AQUA,d*.86,tilt,alpha=fade*(1.-contact))
    if contact>.002:
        sparkle(e,x,y,d*.718,GOLD,d*.911,tilt,alpha=fade*contact)
        sparkle(e,x,y,d*.375,IVORY,d*.539,tilt,alpha=fade*contact)
        e.disk(x,y,max(5,d*.069),INK,alpha=fade*contact*.93)

# Tracking continues on the far side of the matte.
import streak12
def carrier(t):
    return orbit(streak12.phase(t))
def orbit(t):
    from r4move import rostrum
    return streak12.path(t,lambda q:rostrum(q).at(*xy(K[1039],q)))
def far_bird(e,t,x,y,colors):
    # The call on the parent sheet is replaced only on the projected branch.
    from zenith7 import paper
    if not FLIGHT or e.f<1050.5:paper.swift(e,t,x,y,63,-16,3,29,colors)
def join(e,t):
    real=t; t=streak12.phase(real)
    if 1050.5<=t<1052.15:
        import zenith7
        x,y=orbit(t)
        s=63.*(1.19-.19*mouth((t-1050.5)/1.65))
        glow=mouth((t-1050.52)/1.53)
        e.disk(x,y,s*1.53,IVORY,stroke=2.8,alpha=glow*.9)
        zenith7.paper.swift(e,t,x,y,s,-12.29,3,29,(INK,'0d7265','af183e',GOLD),beat=.97)
        return
    if not 1052.15<=t<1062.44:return
    import zenith7
    # Preserve just the glint of the hinge. Resume ordinary coverage on the way out.
    snap=mouth((t-1054.34)/.65)*(1.-mouth((t-1055.88)/1.08))
    f=streak12.phase(thin(real,(.44+.457*snap)*mouth((t-1052.17)/1.29)*(1.-mouth((t-1057.61)/1.84))))
    x,y=orbit(f)
    turn=carry(f,streak12.TURN)
    scale=carry(f,streak12.SCALE)
    bank=carry(f,streak12.BANK)
    fade=1.-mouth((f-1059.83)/2.28)
    # Twin seams follow a cubic turn. The top seam is stitched through the
    # paper. At the nose the last stitches change into the facets of a grain.
    wake=mouth((t-1052.17)/1.43)*(1.-mouth((t-1058.75)/3.38))
    if wake>.01:
        points=[]
        first=1051.86+max(0.,f-1054.07)*1.01
        for i in range(39):
            u=i/38.
            prov=first+u*(min(1060.04,f)-first)
            u0,v0=orbit(prov-.04);u1,v1=orbit(prov+.04)
            a,b=orbit(prov)
            ang=atan2(v1-v0,u1-u0)
            side=sin(ang),-cos(ang)
            points.append((a,b,side[0],side[1],u))
        for j,w,c in [(-3,9.2,IVORY),(-3,3.1,INK),(23,4.0,RED),(-22,2.8,CYAN)]:
            last=None
            for a,b,X,Y,u in points:
                p=a+X*j*wake*sin(pi*u*.86),b+Y*j*wake*sin(pi*u*.86)
                if last:ray(e,*last,*p,w,c,wake*min(1,u*4.6))
                last=p
        for a,b,X,Y,u in points[3:-1:3]:
            ray(e,a+X*12.,b+Y*12.,a+X*27.,b+Y*27.,2.44,INK if a<1270 and b<520 else IVORY,wake)
    flip=mouth((f-1054.16)/1.21)
    colors=(INK,'0d7265','af183e',GOLD)if f<1053.37 else ('021635','ffffdc','ff3d59','8fffee')
    # Save one small island for the folds. Let the rest of the blue sheet
    # retain the original colour wash and error diffusion. The sixth keeper
    # may already be in use, so never displace a protected letter.
    width=scale*.62+.5
    keep=mouth((t-1052.66)/1.84)*(1.-mouth((t-1059.39)/1.88))
    if keep>.05 and len(e.traps)<6:
        e.traps.append((x,y,width*keep,width*.91*keep))
    if fade>.004:
        if 1052.33<f<1059.5:
            # One crease catches light. The old compass on the white surface
            # stays pointed at the exit until the paper edge has covered it.
            k=mouth((f-1053.25)/1.94)*(1-mouth((f-1058.09)/1.97))
            e.disk(x,y,scale*1.34,INK,alpha=k*.69*flip)
            e.disk(x,y,scale*1.38,INK,stroke=6.8,alpha=k*.79)
            e.disk(x,y,scale*1.38,IVORY,stroke=2.15,alpha=k*.89)
        zenith7.paper.swift(e,f,x,y,scale,turn,bank,29-34*flip,colors,beat=.96,fold=.03+.75*mouth((f-1056.71)/2.07),op=fade)
    k=mouth((t-1058.27)/1.26)*(1.-mouth((t-1060.54)/1.88))
    if k>.002:
        e.disk(x,y,126+k*36,RED,stroke=3.32,alpha=k*.97)
        sparkle(e,x,y,144,IVORY,164,18-11*k,alpha=k)
        sparkle(e,x,y,97,RED,104,18-11*k,alpha=k)

def print_d(e,t):
    if LAMP and 166.48<t<178.36:e.reset();amber(e,t)
    if FLIGHT and 1050.5<=t<1063.44:e.reset();join(e,t)
