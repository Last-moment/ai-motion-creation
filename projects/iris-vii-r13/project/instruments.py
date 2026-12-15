"""Clockwork for the printed interface. Every datum lives on its own
registration pin. The paper date is not rounded to the nearest beat.
All timings are in physical 30p exposures; the rail writes home first.
"""
import os,math
from math import *
from nulls import mount,Link,clamp
import rail,express
from score import step
import registration2 as Second
ENABLE=float(os.getenv('IRIS_UI','1.'))
INTENSITY=float(os.getenv('IRIS_KEY_FORCE','1.'))
# sheet : first punch, actual reading/catch, release, drive, sign.
# Not equally spaced. The blanks and final impression have a true landing.
CUES={
 0:(1,10,16,'thrust',1),22:(23,28,36,'bolt',-1),43:(44,51,59,'cast',1),
 63:(66,77,85,'draw',1),97:(100,110,119,'pickup',1),128:(128,136,147,'carry',1),
 153:(153,159,163,'release',1),168:(170,177,185,'knife',-1),
 193:(195,203,214,'lift',1),221:(221,227,233,'cast',1),
 240:(243,251,259,'draw',-1),265:(266,274,282,'slip',1),290:(291,302,309,'bolt',-1),
 316:(319,328,341,'orb',1),351:(353,362,370,'cast',-1),
 379:(379,388,402,'beam',1),414:(417,425,435,'carry',-1),443:(445,451,458,'thrust',1),
 464:(467,479,492,'skate',1),503:(506,512,522,'draw',-1),
 527:(529,537,547,'knife',1),557:(559,571,582,'beam',-1),592:(593,600,605,'release',1),
 613:(614,625,636,'orb',1),643:(645,653,662,'release',-1),668:(669,674,680,'cast',1),
 687:(689,697,706,'drop',-1),715:(717,724,737,'pickup',-1),744:(745,751,756,'carry',-1),
 761:(763,773,786,'skate',1),796:(796,805,813,'knife',1),819:(819,824,830,'cast',1),
 835:(839,846,857,'thrust',-1),864:(866,875,885,'draw',-1),894:(894,900,905,'bolt',1),
 908:(911,919,935,'carry',1),945:(947,955,963,'slip',-1),970:(970,975,979,'bolt',-1),
 982:(984,993,1004,'pickup',1),1012:(1012,1022,1030,'thrust',1),
 1039:(1039,1046,1050,'draw',1),1056:(1059,1068,1084,'lift',1),
 1093:(1096,1107,1117,'cast',1),1126:(1132,1141,1154,'drop',1)}
# The cursor and the return path of the graduated strip have separate
# velocity functions. Coordinates are unbounded for covered edges.
import passage,register3
def cue(e):
    return getattr(e,'fui_cue',None)
def enabled(e):return ENABLE and cue(e) in CUES
def fire(f,c,d=2.):
    return .5+.5*erf((f-c)*.7071067811865/d)
def kick(f,c,w=2.47):
    q=(f-c)/w
    return q*exp(-.5*q*q)
def pull(f,start,end,law):
    return express.tide((f-start)/max(.01,end-start),law)
def pulse(f,n,phase=0.,key='head'):
    i,t,o,g,s=CUES[n]
    # Three independent servos. Launch begins before the visible edge.
    # The stagger is always less than a complete flight across the sheet.
    T=f-phase*rail.TRAIL
    if passage.UI and n in register3.READ:return register3.value(T,n,key)
    a=(n+i)*.5-1.01
    b=express.TRACK[n][0]+1.49
    if n==1126:
        a=1129.27;b=1153.61
        if key=='paper':a+=3.34;b+=2.5
        return fire(T,(a+b)*.5-1.51,4.53)
    if key=='needle':
        # A rapid traverse and a later catch. The parked tip can overlap
        # the end of the scale by a small amount only on elastic shots.
        late='pickup' if g in ('skate','bolt','orb') else g
        u=pull(T,a-1.8,b-1.,late)
        v=fire(T,t-.23,.19*(o-i)+.33)
        return .419*u+.581*v
    if key=='paper':
        # Slip under a stationary aperture. Broad high-speed shoulder
        # exactly as the leading tip has reached the target.
        u=pull(T,a,b,g)
        w=fire(T,t+1.72,max(1.7,.146*(o-i)))
        return .574*u+.426*w
    u=pull(T,a,b,g)
    v=fire(T,t-1.42,max(1.92,(t-i)*.377))
    return .46*u+.54*v
def panel(f,n,j,count,start,white):
    i,t,o,law,s=CUES[n]
    rank=j if s==1 else count-1-j
    scale=min(1.,(t-i)/(count*1.93))
    lag=(.07+rank*(1.28 if count<=4 else .94))*rail.TRAIL*scale
    st=f-lag
    first=i+.212*(start-i)
    contact=fire(st,first+.68,1.94)
    if passage.UI and n in register3.READ:
        applied=register3.issue(f,n,first,rank,scale*rail.TRAIL)
        if applied is not None:contact=applied
    # A small oscillation belongs to an individual spring pin. Never
    # displace the entire folio by the sum of its pins.
    spring=n in (22,63,168,265,379,527,613,761,835,908,1056)
    bounce=kick(st,first+4.46,1.77)*24.6 if spring else 0.
    sg=-1 if white else 1
    pos=(1-contact)*(286 if count>3 else 251)-bounce
    # The last few strokes slide towards the next scene. For hard cuts
    # the stationary label remains where it can still be read.
    release=0. if n in (97,240,351,503,613,761,864,945,1012) else fire(f+lag*.6,express.TRACK[n][0]+1.62,2.22)
    lateral=-s*(47*(1-contact)+INTENSITY*(178*release))
    return lateral,sg*(pos-71*release),contact
def cursor(f,n,count,offset=0.):
    i,t,o,law,s=CUES[n]
    # Length expressed in icon pitches. The window slides continuously
    # past the intervening tiles and rests on the chosen one.
    if passage.UI and n in register3.READ:return register3.carriage(f,n,count,offset,s,o)
    q=(count-1)*.5
    end=(int(offset)+2)%count-q
    start=(-q-.73)*s
    middle=end if abs(end-start)>1.25 else .5*(count-1)*s
    t0=t-(t-i)*.28
    mat=fire(f,t0,1.54+.063*(t-i))
    z=start+(middle-start)*mat
    if n in (22,63,193,265,316,379,527,643,761,864,908,1056):
        z+=s*.163*kick(f,t0+3.1,1.26)
    return z+((q+1.29)*s-middle)*fire(f,o+2.93,1.92+.05*(o-t))
def folio(e,t,x,y,w,i,start,ink,paper,spot,roll=0,n=3,white=0):
    from dispatch6 import pr
    if not rail.DETAIL:return
    h=cue(e);f=e.f
    sign=CUES[h][-1]
    import fieldwork as work
    trap(e,x,y,w,w*1.38/n if work.reg.DETAIL else w*1.28/n,roll)
    with mount(e,Link(x,y,roll,w/(n*103))):
        idx=cursor(f,h,n,i)
        for j in range(n):
            dx,dy,op=panel(f,h,j,n,start,white)
            X=103*(j-(n-1)*.5)+dx
            y0=dy
            if op<.003:continue
            a=step(op,.005,.43)
            if work.reg.DETAIL and h in work.MAIL and len(work.MAIL[h])==n:
                angle=(1-op)*(-52)*sign+13.*kick(f,CUES[h][1]+.84*j,1.44)
                work.ticket(e,h,f,n,j,X,y0,idx,start,a,paper,ink,spot,angle)
                continue
            e.box(X,y0,102,110,paper,alpha=a)
            # A shared strip passes continuously under all apertures.
            K=103.*idx
            left=max(X-51,K-51);right=min(X+51,K+51)
            if right>left:e.box(.5*(left+right),y0,right-left,110,spot,alpha=a)
            e.rect(X,y0,102,110,ink,stroke=2.14,alpha=a)
            angle=(1-op)*(-52)*sign+13.*kick(f,CUES[h][1]+.84*j,1.44)
            pr(e,'etch'+str((i+j)%6),X,y0-9,68,ink,64,r=angle,alpha=a)
            pr(e,'foot'+str((i+j)%6),X,y0+36,74,ink,13,alpha=a)
        # Short under-rail carries the delayed swept colour. No blinking.
        b=cursor(f-.92*rail.TRAIL,h,n,i)
        low=max(-n*51.5,b*103-43);high=min(n*51.5,b*103+43)
        if work.reg.DETAIL and h in work.MAIL:work.rail_end(e,h,n,b,64,ink,spot,f)
        if high>low:e.box((high+low)/2,63,high-low,7.31,spot)
def runner(e,t,o,x,y,endX,endY,c,h,wait=0,level=1):
    if not rail.DETAIL:return
    n=cue(e);i,g,u,law,s=CUES[n];f=e.f
    dx=endX-x;dy=endY-y
    base=(wait-.68)*.737+max(-2.14,min(2.35,(o-g)*.234))
    if s<0:x=endX;y=endY;dx=-dx;dy=-dy
    def locate(v):return x+v*dx,y+v*dy
    lead=clamp(pulse(f,n,base))
    # Thread is an already printed fine rule plus the developing stroke.
    e.path(x,y,x+dx,y+dy,1.4,c,alpha=.68)
    Q=clamp(pulse(f,n,base-2.86))
    W=clamp(pulse(f,n,base+1.92,'paper'))
    e.path(*locate(W),*locate(Q),4.25*level,h,alpha=.917)
    for v in (0.,1.):
        bx,by=locate(v);e.box(bx,by,2.1,17,c)
        e.box(bx,by,15,1.9,c)
    for j in range(4):
        k=clamp(pulse(f,n,base+j*.687))
        e.disk(*locate(k),(17.7-j*3.13)*level,h)
    X,Y=locate(lead)
    e.disk(X,Y,29.7*level,c,stroke=1.99*level)
    if Second.DETAIL:
        import fieldwork
        fieldwork.slip(e,n,f,x,y,dx,dy,lead,W,Q,c,h,level)
def azimuth(e,t,n,x,y,ang,s,c,g,age=0):
    if not rail.DETAIL:return
    from dispatch6 import pr,cross
    q=cue(e);i,T,o,l,sg=CUES[q]
    phase=age*.91+max(-2.76,min(2.86,(n-T)*.31))
    k=clamp(pulse(e.f,q,phase,'needle'))
    p=pulse(e.f,q,phase+1.96,'paper')
    j=clamp(pulse(e.f,q,phase+.59,'head'))
    # Never expose the unprinted end of a rule.
    trap(e,x,y,444*s,44*s,ang)
    with mount(e,Link(x,y,ang,s)):
        L=(-1 if sg<0 else 1)*216
        e.box(0,0,441,1.67,c)
        for h in range(4):
            d=41+39*(h==1)+13*(h==2)
            e.box(91-92*h,6,d,7.3,c,alpha=.71)
        e.cut(0,0,435,117)
        pos=sg*383*(.5-p)
        pr(e,'ruler2',pos,21,929,c,32)
        length=max(24.,min(123.,37+abs(k-j)*263.))
        v=(2.*k-1.)*L
        e.box(v,-3,length,7.27,g)
        e.box(v+sg*(length*.5-5),-2,6,27,g)
        e.box((2*j-1)*L,-1,2.56,18,c)
        e.uncut()
        e.disk(-221,0,10,g);cross(e,220,0,19,c,1.75)
        if Second.DETAIL:
            import fieldwork
            fieldwork.vernier(e,q,e.f,k,p,sg,c,g,444,s)

def mill(e,t,i,x,y,w,p,g,h=0,r=0,align=1,age=1.9):
    from dispatch6 import pr,cross
    if not rail.DETAIL:return
    n=cue(e);f=e.f
    A,T,O,law,dir=CUES[n]
    dir*=1 if align else -1
    dt=age+max(-1.8,min(2.51,(h-T)*.136))
    a=clamp(pulse(f,n,dt,'needle'))
    b=pulse(f,n,dt+1.46,'paper')
    reveal=fire(f,A+dt-.58,2.1)
    trap(e,x,y,w,w*.163,r)
    with mount(e,Link(x,y,r,w/464)):
        e.box(0,0,465,1.84,p)
        e.box(-232,-11,2.3,22,p);e.box(232,-11,2.3,22,p)
        e.im('no'+str(i),-207,-23,34,25,p)
        if reveal>.007:
            e.cut(-185+197.*reveal, -21,398*reveal,44)
            e.im('track'+str(i),18-dir*189*(1-reveal),-23,387,24,p)
            e.uncut()
        e.cut(0,3,464,61)
        pr(e,'ruler2',dir*268*(.5-b),13,814,p,21)
        x0=dir*(a-.5)*453.
        e.box(x0,0,84,6.1,g)
        e.box(x0+dir*31,3,4.2,25,g)
        e.box(dir*(b-.5)*459,17,34,6,g)
        e.uncut()
        cross(e,249,-4,16,g,1.8)
        if Second.DETAIL:
            import fieldwork
            fieldwork.mailer(e,n,e.f,a,b,dir,p,g)
def signal(e,t,x,y,reach,fg,punch,age=0):
    from dispatch6 import vec
    if not rail.DETAIL:return
    n=cue(e);i,T,o,k,dir=CUES[n]
    f=e.f-age*rail.TRAIL
    for j in range(3):
        moment=f-.95*j*rail.TRAIL
        a=pulse(moment,n,0,'needle')
        b=pulse(moment,n,1.54,'head')
        inside=fire(moment,i+.29,2.31)
        outer=1-fire(moment,o+2.37,2.37) if n not in (128,687,1039,1126) else 1.
        dist=(1-inside)*1.21+.58*(1.-outer)
        dia=reach*(.34+j*.253+dist*.735)
        e.disk(x,y,dia,fg,stroke=1.83,alpha=(.48+.19*j)*(.47+.53*inside))
        heading=dir*(-122.+164*a)+j*120
        start=vec(x,y,reach*(.42+.43*dist),heading)
        end=vec(x,y,reach*(.61+j*.209+dist+abs(a-b)*.53),heading)
        e.path(*start,*end,2.,fg)
        e.disk(*end,8.88+j,punch)
        if j==1:
            other=vec(x,y,reach*(.83+dist),dir*(-122.+164*b)+j*120)
            e.disk(*other,17,fg,stroke=1.76)
            if Second.DETAIL:
                import fieldwork
                fieldwork.sight(e,n,moment,x,y,reach,fg,punch,dir,heading,dist)
def column(e,i,x,y,w,c,h=None,r=0):
    from cabinet import ct
    if not rail.DETAIL:return
    n=cue(e);I,M,L,K,S=CUES[n]
    H=h or w*6.
    trap(e,x,y,w,H,r)
    exposed=fire(e.f,I+.68,1.93)
    if exposed<.002:return
    with mount(e,Link(x,y,r,1.)):
        v=e._window
        if not v:e.cut(0,(exposed-1)*.51*H*S,w+4,H*exposed+1)
        ct(e,'v'+str(i),0,-S*(1.-exposed)*.26*H,w,c,H,alpha=.65+.35*exposed)
        if not v:e.uncut()
        if .018<exposed<.996:e.box(0,(exposed-.5)*H*S,w+4,3.7,c,alpha=sin(pi*exposed))
def pin(e,x,y,c,g,d=1):
    if not rail.DETAIL:return
    n=cue(e);i,t,o,law,sg=CUES[n]
    v=fire(e.f,i+1.05,1.83)
    k=fire(e.f,i+2.41,1.76)
    v0=fire(e.f,i-.21,1.4)
    if passage.UI and n in register3.READ:v,k,v0=register3.tap(e.f,n,i)
    if n==1126:v=k=v0=1.
    e.disk(x,y,(44-18*v0)*d,c,stroke=1.87,alpha=.53+.47*v0)
    e.disk(x,y,7.4*d,c,alpha=v0)
    e.path(x,y-13*d,x+24*v*d,y-13*d-23*d*v,1.84,c)
    e.box(x+(24+24*k)*d,y-36*d,51*d*k,4.62*d,g)
    e.box(x+(24+52*k)*d,y-36*d,2.86*d,13.*d*k,c)
    if Second.DETAIL:
        import fieldwork
        fieldwork.head(e,n,x,y,c,g,d)
def chart(e,t,i,x,y,w,ink,lit,axis=0,a=.65):
    from cabinet import ct
    if not rail.DETAIL:return
    typ=['wavefront','ordinates','loom','section','rack','graph','aspects','bins','selvedge'][i]
    n=cue(e);start,h,o,key,sg=CUES[n]
    u=pulse(e.f,n,2.12,'paper')
    k=(u-.51)*w*.153*sg
    with mount(e,Link(x,y,axis,1.)):
        ct(e,typ,k,0,w,ink,alpha=a)
        if e._window or n not in (0,63,168,193,316,527,761,908,1012):return
        # Only the passing arc is varnished, so the drawing never flickers.
        at=(pulse(e.f,n,1.31,'needle')-.5)*w*1.36*sg
        e.cut(at,0,w*.083,w*1.91,rot=18)
        ct(e,typ,k,0,w,lit,alpha=a*.91)
        e.uncut()

def trap(e,x,y,w,h,angle=0):
    """Reserve a softly feathered mark for a moving reader. Follow the
    camera when the paper is transported across the splice."""
    if not hasattr(e,'traps'):return
    q=cue(e)
    x,y,w,h,a=e.link.box(x,y,w,h,angle)
    import cadence,splice
    k=splice.SCHEDULE.get(int(e.f+.5))
    if k and k[0] in cadence.PORTS and cadence.PAN:
        mode,u=cadence.port(e.f,k[0])
        if mode==6:x+=(1.-u)*1929 if q==k[0] else -u*1929
        if mode==7:y+=(1.-u)*1110 if q==k[0] else -u*1110
    c=abs(cos(radians(a)));s=abs(sin(radians(a)))
    u=(c*w+s*h)*.5;v=(s*w+c*h)*.5
    if x+u<0 or y+v<0 or x-u>1920 or y-v>1080:return
    key=tuple(round(z,2)for z in (x,y,u,v))
    if key not in e.traps:e.traps.append(key)

def perforator(e,t,xoff,ax,y,letter,navy,ivory,yellow):
    """Advance the small register by the real feed of the ribbon.
    The counter index coasts on a second, spring-loaded shaft.
    """
    if not rail.DETAIL:return
    from dispatch6 import pr
    s=e.f
    a=clamp(pulse(s,351,.48,'needle'))
    follow=pulse(s,351,2.71,'paper')
    # The distance between printed perforations is 352 design px.
    # The ticks underneath the stationary split are gear reduced 4:1.
    p=79+(1.-a)*537
    k=79+(1.-follow)*537
    with mount(e,Link(62,980,0,1)):
        e.path(48,-2,671,-2,2.25,letter)
        e.cut(356,21,612,86)
        dx=xoff*.25%88
        for j in range(-2,10):
            X=j*88+dx
            e.box(X,19,2,28,letter)
            e.disk(X,42,6.38,navy,stroke=2.26)
            for i in range(1,8):
                e.box(X+11*i,11,1.78,16 if i==4 else 9,letter,alpha=.873)
        e.uncut()
        for j in (48,670):
            e.box(j,-4,4,21,navy)
            e.box(j,27,7,5,navy)
        e.box(p,-4,44,8.66,navy)
        e.box(p,-9,5,28,navy)
        e.box(k,38,32,6.18,letter)
        e.box(k,24,3,25,letter)
        if Second.DETAIL:
            import fieldwork
            fieldwork.hinge(e,s,p,k,letter,navy)
        for j in range(5):
            q=fire(s,358.+1.45*j,1.03)
            op=q*(1-fire(s,371.91+j*.53,1.29))
            W=590-j*74
            e.box(W,-26,61,9,letter,alpha=.25)
            e.box(W-30+30*op,-26,60*op+.01,9,navy,alpha=q)
    # An interruption to the perimeter, driven with the top roll. The
    # second ivory stud waits for the lifting foot to have made contact.
    with mount(e,Link(4,669,-4.65,1)):
        for sg in (-1,1):
            tip=363.57 if sg==1 else 364.71
            v=fire(s,tip,1.31)-fire(s,371.13+.87*sg,1.69)
            if v<.004:continue
            x=1345+sg*(222-61*v)
            e.box(x,-212+32*v,88,23,letter,alpha=v)
            e.box(x,-212+32*v,74,9,yellow,alpha=v)
            e.box(x,-197+32*v,5,62,ivory,alpha=v)
            e.disk(x,-169+32*v,39,yellow,alpha=v,stroke=2.6)
