"""Two independent key-art layouts in the film compositor. From project planes and 3-D poses.
Run from the project with PYTHONPATH=src. Coordinates here are typography points at H=1080.
"""
import film as g, rime
import depthstage as depth
from math import sin,cos,radians,pi
from pathlib import Path
import skia as sk
from argparse import ArgumentParser
import random
import time
ink,ice,silver,ruby=0x08122f,0x84e4ff,0xf3ffff,0xc40040

def orbit(x,y,r):
    # A tilted orbit: project cold-side meridians through the wing.
    g.ring(x,y,r,r,0,ink,.39,1.,291,37)
    g.ring(x,y,r-7,r-7,0,ink,.46,1.2,125,103)
    g.ring(x,y,r+8,r+8,0,0x2d5de2,.8,2.5,26,109)
    g.ring(x,y,r*1.37,r*.47,-32,ink,.38,1.2,348,53)
    for j in range(90):
        t=j*pi/45.
        if .03<t<.59 or 2.90<t<4.05 or t>5.8:continue
        d=r+(10 if j%5==0 else 5)
        g.line(x+r*cos(t),y+r*sin(t),x+d*cos(t),y+d*sin(t),ink,.58,1.5 if j%5==0 else .9)
    for a,size in [(66,5.5),(145,6),(245,3.7),(298,3.3)]:
        t=radians(a)
        g.circle(x+r*cos(t),y+r*sin(t),size,ruby if a==145 else ink,.99)
    g.spark(x+cos(-pi/4)*r,y+sin(-pi/4)*r,r*.12,0x123083,.73,11)

def make(narrow,scale):
    W=1440 if narrow else 1920
    surf=sk.Surface(round(W*scale),round(1080*scale))
    g.ratio=scale
    g.n=544 if narrow else 548
    g.r,g.f,g.u,g.k=g.where(g.n)
    g.tm=g.n/30
    g.p=g.pulse(g.n)
    g.X,g.Y=g.path(g.n)[:2]
    g.img=None
    c=g.c=surf.getCanvas()
    c.clear(g.C(ink))
    c.scale(scale,scale)
    # Re-register the iris and prism independently. Left margin of the face
    # is transparent. The backlight has room to continue behind the wing.
    if narrow:
        ex,ey,fw=927,300,2280
        bx,by,br=301,372,174
        cx,cy,cw,ch=717,795,1235,155
    else:
        ex,ey,fw=1258,277,2370
        bx,by,br=405,351,207
        cx,cy,cw,ch=957,779,1635,180
    depth.focus(g,'daybreak',bx-.193*2460,by-.33*2460,2460,.39,6,(.89,1.01,1.08))
    g.grad(bx,by,693,0xefffff,.84,484,True)
    depth.render(g,'blue',ex-.5435*fw,ey-.256*fw,fw,1,0,(1.02,1.015,1.04))
    g.grad(ex-18,ey,145,0x3dceff,.22,69,True)
    g.snow(silver,.75,1.4)
    g.flare(ex-11,ey,54,silver,.61)
    orbit(bx,by,br*1.29)
    depth.lepidopteron(g,bx,by,br,-.52 if narrow else -.64,-.39,.57 if narrow else .44,1,.074)
    g.flare(bx,by,99,silver,.7)
    g.veil((0,468),(0,901),0x00133d,.95)
    g.veil((0,576),(0,1042),0x010416,.96)
    g.grad(cx,cy+36,1058,0x07123b,.72,232)
    g.grad(cx-174,cy+8,420,0x1562d7,.34,258,True)
    g.spline((-14,cy+105),[(W*.21,cy+218,W*.56,cy-240,W+25,cy-139)],ruby,3.25,.82)
    # Align the frost lattice on the type and the foreground pane.
    g.f=35 if narrow else 31
    with g.isolate((-21,cy-271,W+42,562),'vellum',.32,.84,1.6,0,frost_width=W):
        xo=g.wordmark(cx,cy,cw,silver,41,h=ch)
    g.flare(xo,cy,75,silver,.84)
    g.starlet(xo,cy,32,silver,.98)
    # Fine parallel bearing marks at the baseline, and supporting optical credits.
    yy=cy+(161 if narrow else 180)
    aw=798 if narrow else 928
    g.text("CAMELLIA",W/2-.315*aw,yy,31,"B",silver,.34*aw,.99,180)
    g.spark(W/2-.092*aw,yy,15,ice,.97)
    g.text("feat.",W/2+.01*aw,yy,34,"E",ice,.112*aw,.99)
    g.text("PETRA GURIN",W/2+.296*aw,yy,30,"L",silver,.381*aw,.99,121)
    for i in (-1,1):
        g.line(W/2+i*(aw*.5+40),yy,cx+i*cw*.50,yy,ice,.6,1.15)
        g.spark(W/2+i*(aw*.5+29),yy,8,ice,.87)
    mark=cy-147
    g.grad(cx,mark,365,0x04183b,.65,64)
    g.text('絶対零度',cx,mark,32,'J',silver,268,.99,698)
    for i in (-1,1):
        g.line(cx+i*154,mark,cx+i*269,mark,silver,.85,1)
        g.spark(cx+i*285,mark,10.9,ruby,1)
    g.snow(ice,.52,2.05)
    # Optical grade at final pixel size. The renderer indexes film by width.
    px=g.optics.matrix(surf.makeImageSnapshot())
    px=rime.develop(px,(cx,cy,cw,ch),.98)
    out=g.optics.apply(px,g.n,center=(ex*1920/W,ey*1920/W),params=dict(grain=1.38,chrome=.72,edge_defocus=.045),pulse=.41,shot=g.r)
    return g.optics.img(out)
if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--proof',type=Path)
    args=ap.parse_args()
    for narrow,label in [(False,'16x9'),(True,'4x3')]:
        render=make(narrow,1 if args.proof else 2)
        if args.proof:
            s=sk.Surface(render.width()//2,render.height()//2)
            s.getCanvas().drawImageRect(render,sk.Rect.MakeWH(s.width(),s.height()),g.opts6)
            s.makeImageSnapshot().save(str(args.proof/('cover-'+label+'.jpg')),sk.kJPEG,96)
        else:
            filepath=g.P/'output'/('Cryogenic_'+label+'.png')
            render.save(str(filepath),sk.kPNG,100)
            if not narrow:render.save(str(g.P/'output'/'Poster.jpg'),sk.kJPEG,96)
        print(label,render.width(),render.height(),flush=True)
