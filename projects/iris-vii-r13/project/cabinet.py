"""Original specimen engravings and small linked optical diagrams.
In each plate the unlabelled artwork is a separate ink. No generated
lettering, movie frames or plugin binaries are embedded in the engravings.
"""
from binding import *
import os
DRAWINGS=float(os.getenv('IRIS_CABINET',1.))
def ct(e,name,x,y,w,c,h=None,r=0,**kw):
    if DRAWINGS:
        e.im('cab/'+name,x,y,w,h,c,rot=r,**kw)
def leg(e,name,x,y,w,c,h=None,r=0,**kw):
    if not rail.DETAIL:return
    e.im('iii/'+name,x,y,w,h,c,rot=r,**kw)
def guide(e,num,x,y,w,c,ground=None,r=0):
    if not rail.DETAIL:return
    with mount(e,Link(x,y,r,w/474)):
        if ground:e.box(0,0,491,124,ground)
        ct(e,'id'+str(num),0,0,474,c)
def cap(e,num,x,y,w,c,b=None,r=0):
    if not rail.DETAIL:return
    if b:e.box(x,y,w*1.05,w*.065,b,rot=r)
    ct(e,'cap'+str(num),x,y,w,c,r=r)
def vignette(e,n,x,y,d,ink,bg=None,r=0,h=None,**kw):
    if not DRAWINGS:return
    key,u,v=[('celestial',0,0),('celestial',1,0),('specimens',0,0),('specimens',0,1),
             ('specimens',1,0),('specimens',1,1),('celestial',0,1),('celestial',1,1)][n]
    # Both page halves are sampled from the original negative, no resaved crops.
    uv=(u*.5+.001,v*.5+.001,.498,.498)
    e.im(key,x,y,d,h or d,ink,bg,src=4 if bg is None else 2,crop=uv,rot=r,**kw)
def assay(e,t,num,x,y,w,fg,bg,mark,tilt=0,side=1,ref=0.,scale=1.):
    if not rail.DETAIL:return
    with mount(e,Link(x,y,tilt,w/320)):
        e.box(0,0,320,642,bg);e.rect(0,0,318,640,fg,stroke=1.32)
        e.rect(0,-18,295,421,fg,stroke=1.4)
        e.box(0,-265,292,56,fg)
        e.im('track'+str(num),0,-265,278,31,bg)
        e.im('mark'+str(num),-111,-175,47,col=fg)
        e.im('no'+str(num),110,-176,38,col=fg)
        part=(0,1,0,0,2,3,4,5,7,6,0,7)[num]
        j=settle(t-rail.TRAIL*2.3,ref+7,96,12,12,.25,.34)
        e.cut(0,-18,291,417)
        if num==8:e.im('mane',j,-22,330,col=fg)
        else:vignette(e,part,j,-28,235*scale,fg,r=-5)
        e.uncut()
        e.box(0,157,276,1.35,fg)
        grad(e,0,139,246,fg)
        for i in range(3):
            u=95*(i-1);age=t-(i*1.61+1.08)*rail.TRAIL
            e.rect(u,249,96,84,fg,stroke=1.37)
            if (i+num)%3==0:e.box(u,249,93,81,mark)
            k=settle(age,ref+9,58,16,13,.261,.51)
            pr(e,'etch'+str((num+i)%6),u,249,67,bg if (i+num)%3==0 else fg,None,k*side)
        for s in (-1,1):cross(e,s*157,-319,21,fg,1.7);cross(e,s*157,319,21,fg,1.7)
def canon(e,t,x,y,w,ink,paper,spot,k=0,angle=0.,enter=None,period=1.29,size=6):
    if not rail.DETAIL:return
    with mount(e,Link(x,y,angle,w/(size*104))):
        e.rect(0,0,size*104+14,126,ink,stroke=1.3)
        z=int((t-(enter or 0))//7)
        for i in range(size):
            dt=t-i*period*rail.TRAIL
            d=0 if enter is None else settle(dt,enter,155,13,14,.226,.43)
            u=(i-(size-1)*.5)*104
            p=(i+k)%6
            bg=spot if i==(k+z)%size else paper
            fg=ink if bg==paper else paper
            e.box(u,d,101,113,bg)
            e.rect(u,d,102,115,ink,stroke=1.72)
            if i%3==1:vignette(e,(i+k)%8,u,d-8,75,fg,r=(i-.8)*3)
            else:pr(e,'etch'+str(p),u,d-6,76,fg,None,(dt-53)*.43*(1. if p%2 else -1.))
            pr(e,'foot'+str(p),u,d+43,78,fg,12)
        e.box(-size*52.,-72,87,2.9,spot);e.box(size*52.,72,87,2.9,spot)
def series(e,t,x,y,w,fg,bg,g,k,d,turn=0,delay=1.62,enter=0,box=True):
    if not rail.DETAIL:return
    with mount(e,Link(x,y,turn,w/116)):
        n=len(k)
        for i,idx in enumerate(k):
            tt=t-(i+1)*delay*rail.TRAIL
            dx,dy=trail(tt,2.6)
            mx,my=settle(tt,enter,179,14,16,.241,.38),settle(tt,enter,130,11,13,.31,.526)
            ax=(dx*.20+mx*.56);ay=(i-.5*(n-1))*d+.14*dy+my
            if box:
                e.box(ax,ay,112,112,bg);e.rect(ax,ay,112,112,fg,stroke=1.52)
                pr(e,'wafer'+str(idx%6),ax,ay,98,fg,97,0)
            else:
                e.disk(ax,ay,115,bg);e.disk(ax,ay,112,fg,stroke=1.78)
                e.disk(ax,ay,94,g,stroke=1.91)
                pr(e,'etch'+str(idx%6),ax,ay,76,fg,None,idx*.39*tt)
            if i+1<n and d>147:
                sparkle(e,0,ay+d*.5,19,g,31)
def horizon(e,t,x,y,d,ink,c,n=0,rot=0.):
    if not rail.DETAIL:return
    with mount(e,Link(x,y,rot,d/1703)):
        ii=cos(t*.027)
        e.box(0,0,1703,1.45,c)
        for sign in (-1,1):
            u=sign*752
            e.box(u,9*sign,199,1.5,c)
            pr(e,'ruler2',u-sign*101,-6,408,ink,33)
            e.disk(u-sign*321,0,19,ink,stroke=1.68)
            e.im('mark'+str(n),u+sign*72,41*sign,39,col=ink)
            pr(e,'foot'+str((n+sign)%6),u-sign*29,43*sign,133,ink,21)
            cross(e,u-12,0,20,ink)
        e.disk(ii*286,0,21,c)
def edges(e,t,n,c,p,g,up=38,dn=1034,near=94,width=1732):
    if not rail.DETAIL:return
    dx,dy=trail(t-1.96,2.844)
    cap(e,n,964+.15*dx,up,width*.56,c)
    e.box(960,up+39,width,1.4,c);e.box(960,dn-37,width,1.4,c)
    pr(e,'focusRule',near+151,up,307,c)
    pr(e,'keystrip',1920-near-180,up+2,370,c)
    ct(e,'orbital',960+.16*dx,dn,width*.62,c)
    pr(e,'chips' if False else 'punches',near+141,dn,287,c)
    leg(e,'foundrySmall',1920-near-126,dn,251,c,29)
    for y in [up+39,dn-37]:
        for x in [near,1920-near]:
            cross(e,x,y,23,c,2);e.disk(x,y,7,g)
def spindle(e,t,cx,cy,d,c,b,g,age=1.67,i=0,stop=120.,n=6,go=0,ang=0,plane=0):
    # Staggered emblems and reference marks project onto a slanted cylinder.
    # At the horizontal tangent, an emblem passes behind the shape.
    if not rail.DETAIL:return
    for j in range(n):
        dt=t-rail.TRAIL*(.6+j*age)
        ang0=radians(ang+j*(360/n)+stop*(dt-go)*.015+settle(dt,go,158,19,14,.223,.4))
        z=sin(ang0);a=cx+cos(ang0)*d;b0=cy+z*d*.545
        if plane*z<0:continue
        k=(1.+.213*z)*d*.112
        e.disk(a,b0,k,b)
        e.disk(a,b0,k*.961,g,stroke=1.7)
        pr(e,'etch'+str((i+j)%6),a,b0,.72*k,c,None,dt*.6)
        cross(e,cx+(a-cx)*1.116,cy+(b0-cy)*1.116,k*.33,g,1.5)
        if j%2:pr(e,'foot'+str((i+j)%6),a,b0+k*.744,k*1.27,c,k*.188)
def chart(e,t,i,x,y,w,ink,lit,axis=0,a=.65):
    import instruments
    if instruments.enabled(e):return instruments.chart(e,t,i,x,y,w,ink,lit,axis,a)
    if rail.DETAIL<.001:return
    typ=['wavefront','ordinates','loom','section','rack','graph','aspects','bins','selvedge'][i]
    ct(e,typ,x,y,w,ink,r=axis,alpha=a)
def prism_text(e,t,label,x,y,w,h,c,cd,angle=0,lag=2.,reach=940,entry=0,leave=0,echo=1):
    with mount(e,Link(x,y,angle,1.)):
        def off(z):
            return settle(z,entry,reach,20,13,.27,.44)-wind(z,leave-6,leave+7,2.83)*reach*1.6 if leave else settle(z,entry,reach,20,13,.27,.44)
        if echo:
            for j in range(echo,0,-1):
                u=off(t-j*lag*rail.TRAIL)
                ct(e,label,u+8*j,8*j,w,cd,h,alpha=.89/j)
        ct(e,label,off(t),0,w,c,h)
