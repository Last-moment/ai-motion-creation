"""IRIS VI. Layers attached to a common stock, never a camera pulse.
The centre of the small eight-point fold is the returning point of light.
"""
from cabinet import *
import accents as ac, os
from dolly import glide as beta
from cadence import local
STRONG=os.getenv('IRIS_WORDS','1')!='0'
TEXTURE=float(os.environ.get("IRIS_NIB",1))
def txt(e,key,x,y,w,c,h=None,r=0,minor=False,**kw):
    if not STRONG and not minor:return
    e.im('vi/'+key,x,y,w,h,c,rot=r,**kw)
def linekey(t,*pairs):return single(t,*pairs)
def dye(q):return 'eb422b' if q else 'd9fb03'
def thread(e,x,y,x2,y2,c,tw=1.55,tips=0,opacity=1.):
    e.path(x,y,x2,y2,tw,c,alpha=opacity)
    if tips>0:cross(e,x,y,tips,c,tw);cross(e,x2,y2,tips,c,tw)
def mill(e,t,i,x,y,w,p,g,h=0,r=0,align=1,age=1.9):
    import instruments
    if instruments.enabled(e):return instruments.mill(e,t,i,x,y,w,p,g,h,r,align,age)
    if not rail.DETAIL:return
    # registration / picture caption, with a travelling residue on its baseline
    with mount(e,Link(x,y,r,w/464)):
        z=single(t-age*rail.TRAIL,(h-22,-449),(h-7,-107),(h,0),(h+11,19),(h+27,198),(h+38,393))
        sign=1 if align else -1
        e.box(0,0,465,1.7,p)
        e.box(-232,-11,2.,22,p)
        e.box(232,-11,2.,22,p)
        e.im('no'+str(i),-207,-23,34,25,p)
        e.im('track'+str(i),18,-23,387,24,p)
        pr(e,'ruler2',-1,13,459,p,17)
        e.cut(0,0,464,32)
        e.box(z*sign-64,0,93,6.1,g)
        e.uncut()
        cross(e,249,-4,16,g,1.8)
def signal(e,t,x,y,reach,fg,punch,age=0):
    import instruments
    if instruments.enabled(e):return instruments.signal(e,t,x,y,reach,fg,punch,age)
    if not rail.DETAIL:return
    dt=t-rail.TRAIL*age
    q=(dt*.17)%1.
    a=reach*.107
    for j in range(3):
        xx=x+j*a*.14
        e.disk(xx,y,reach*.32+j*reach*.26,fg,stroke=1.27,alpha=.41+.21*j)
    for j in range(3):
        a0=-26.13+dt*(.288+.018*j)+j*127
        x1,y1=vec(x,y,reach*.51,a0)
        x2,y2=vec(x,y,reach*(.62+j*.21),a0)
        thread(e,x1,y1,x2,y2,fg,1.22)
        e.disk(x2,y2,6.2,punch)
def spark(e,x,y,w,c,b=None,r=0,amount=1.):
    if b:e.disk(x,y,w*.878,b,alpha=amount)
    sparkle(e,x,y,w,c,w*1.15,r,alpha=amount)
    if rail.DETAIL and w>38:
        cross(e,x,y,w*1.516,c,1.27,r)
        e.disk(x,y,w*1.22,c,stroke=1.32,alpha=.675*amount)
def folio(e,t,x,y,w,i,start,ink,paper,spot,roll=0,n=3,white=0):
    import instruments
    if instruments.enabled(e):return instruments.folio(e,t,x,y,w,i,start,ink,paper,spot,roll,n,white)
    if not rail.DETAIL:return
    with mount(e,Link(x,y,roll,w/(n*103))):
        for j in range(n):
            dt=t-rail.TRAIL*(1.87*j+.43)
            z=settle(dt,start,(194 if not white else -172),14,15,.282,.39)
            X=103*(j-(n-1)*.5)
            hot=(j==round(i+max(0,t-start)//7)%n)
            a=spot if hot else paper
            e.box(X,z,102,110,a);e.rect(X,z,102,110,ink,stroke=2)
            pr(e,'etch'+str((i+j)%6),X,z-9,68,ink,64,r=round(t*.3) if hot else 0)
            pr(e,'foot'+str((i+j)%6),X,z+36,74,ink,13)
def column(e,i,x,y,w,c,h=None,r=0):
    import instruments
    if instruments.enabled(e):return instruments.column(e,i,x,y,w,c,h,r)
    if rail.DETAIL:ct(e,'v'+str(i),x,y,w,c,h or w*6.,r)
def vacancy(e,t,num,cx,cy,size,base,plate,ink,hot,shift=0,flash=0):
    import registration2
    if registration2.DETAIL and getattr(e,'fui_cue',-1) in (43,265):
        import vignettes2
        return vignettes2.negative(e,t,num,cx,cy,size,plate,ink,hot,shift)
    # A short section of the previous emblem as marginalia.
    if not rail.DETAIL:return
    with mount(e,Link(cx,cy,0,size/180)):
        e.rect(0,0,180,215,ink,stroke=2.5)
        e.box(0,-79,173,51,ink)
        e.im('no'+str(num),-52,-78,43,31,plate)
        e.im('mark'+str(num),57,-78,40,36,plate)
        e.cut(0,9,171,115)
        vignette(e,(0,1,0,7,0,2,3,4,5,7,0,7)[num],shift,7,144,ink,r=-11+.43*t)
        e.uncut()
        e.box(0,69,175,2,ink)
        pr(e,'ruler2',0,89,169,ink,31)
        if flash:sparkle(e,0,56,47,hot)
def runner(e,t,o,x,y,endX,endY,c,h,wait=0,level=1):
    import instruments
    if instruments.enabled(e):return instruments.runner(e,t,o,x,y,endX,endY,c,h,wait,level)
    # one bright point tracer / a single path, never the whole frame
    if not rail.DETAIL:return
    dt=t-rail.TRAIL*wait;dx=endX-x;dy=endY-y
    thread(e,x,y,endX,endY,c,1.2,16,.91)
    for j in range(4):
        u=at(dt-j*.58,o-13,o+19)
        u=.76*beta(u,4,7)+.24*u
        e.disk(x+u*dx,y+u*dy,(13.7-j*2.9)*level,h)
def tree(e,t,x,y,w,fg,g,alpha=1):
    if not rail.DETAIL:return
    chart(e,t,1,x,y,w,fg,g,0,alpha*.76)
    pr(e,'punches',x,y+w*.189,w*.74,fg,w*.035,alpha=alpha)
    e.box(x,y,w*1.01,1.71,fg,alpha=alpha)
    e.disk(x-3.1*w*.01,y,w*.019,g,alpha=alpha)
