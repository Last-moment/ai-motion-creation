"""IRIS VII — the last impression. Two print layouts from the starpost scene.
Recompose at source, then read a complete print window from the GL framebuffer.
No source frame, font download, soundtrack or music video is read here.
"""
from pathlib import Path
from math import sin,cos,radians
import argparse,hashlib,json
from PIL import Image
import film,swatches,layers,relay7
from easel import Easel,ROOT,gl
from nulls import mount,Link
from post7 import el,ct,closeup,ink,runner,azimuth,txt,dial,spark,die,crown,jewel
from dataclasses import dataclass

@dataclass(frozen=True)
class Plate:
    window:int
    centre_y:float
    span:float
    arc_x:float
    arc_y:float
    stamp:tuple
    credit:tuple
    mark:tuple
    signature:tuple
    scale:tuple
    icon:float
    pearl:float
    paper:float
    @property
    def left(self):return (1920-self.window)/2

# The units are those of the drawing board. Neither plate stretches the artwork.
PRINTS={
 '16x9':Plate(1920,516,1448,622,384,(176,161,1.02),(1669,155,.99),
              (216,916,1.),(1425,897,-6.4,1.015),(745,973,.93),1.06,1.054,.49),
 '4x3':Plate(1440,510,1252,541,335,(372,138,.874),(1498,127,.86),
             (406,917,.856),(1230,911,-6.,.900),(763,976,.65),.944,1.12,.52),
}
def group(source,target):
    x,y=source;a,b,k=target
    return Link(a-k*x,b-k*y,0,k)
def stock(e,plate):
    with Image.open(ROOT/'art'/'stock.png')as f:
        assert f.mode=='RGB'
        texture=e.gl.texture(f.size,3,f.tobytes(),alignment=1)
    texture.repeat_x=texture.repeat_y=False
    texture.build_mipmaps()
    texture.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
    e.texs['@stock']=texture;e.material['@stock']=7
    e.im('@stock',960,540,plate.window,1080,alpha=plate.paper)
def letterpress(e,t,plate):
    p='16143c';b='fbf2de';violet='5447a9';g='e74039'
    x=960;y=plate.centre_y;L=plate.span
    e.flood(b);stock(e,plate)
    with mount(e,group((948,518),(960,y,L/1448))):
        layers.bed(e,1126,t)
    # Long sight line through the bird, open at either end.
    e.box(x,y,plate.window-122,1.25,violet,alpha=.78)
    for m in (-1,1):
        X=x+m*(.5*plate.window-64)
        e.path(X,y-6,X,y+6,1.26,p)
        e.disk(X,y,4.75,g)
    e.disk(x,y,L*.909,p,h=L*.403,stroke=1.46,rot=-8)
    e.disk(x,y,L*.918,violet,h=L*.414,stroke=1.68,rot=-8)
    el(e,'sky_post',x,y,L*.624,violet,r=-31,alpha=.55)
    die(e,x-6,y+5,L,p,0.)
    D=L*.1481*plate.pearl
    e.disk(x,y,D*1.597,b)
    e.disk(x,y,D*1.540,p,stroke=2.15)
    e.im('guilloche',x,y,D*1.574,col=violet,rot=31)
    dial(e,x,y,D*1.427,p,-39.37)
    e.disk(x,y,D*1.201,b)
    e.disk(x,y,D*1.038,g,stroke=2.75)
    jewel(e,t,x,y,D,1.818,621.,('171747','eaffee','adc8ff'))
    spark(e,x,y,D*.443,g,None,0)
    crown(e,t,x,y,D*.947,violet,g,29.17,9)
    compact=plate.window==1440
    tail=.304 if compact else .353
    el(e,'staves',x-(.2255+tail*.5)*L,y+43,L*tail,p,.068*L,-8,alpha=.65)
    for j in range(12):
        a=radians(169+j*14.)
        xx=x+plate.arc_x*cos(a);yy=y+plate.arc_y*sin(a)
        with mount(e,group((xx,yy),(xx,yy,plate.icon))):
            layers.proof(e,j,xx,yy,b,p,g)
    with mount(e,group((211,184),plate.stamp)):
        relay7.delivery(e,t)
    cx,cy,ck=plate.credit
    el(e,'credits',cx,cy+14*ck,223*ck,p,42*ck)
    azimuth(e,t,1138,cx-9*ck,cy+64*ck,0,.784*ck,p,g)
    txt(e,'camellia',cx,cy-39*ck,271*ck,p,21*ck,minor=True)
    with mount(e,group((218,916),plate.mark)):
        spark(e,132,912,35,g)
        ct(e,'logo',246,916,161,p,51)
        el(e,'irisjp',405,916,71,p,38)
        runner(e,e.f,1130,101,963,507,963,p,g,4.3)
        el(e,'engraved',304,989,412,p,17)
    sx,sy,ss=plate.scale
    with mount(e,Link(sx,sy,0,ss)):
        if compact:
            # Short scale, no second row of unreadable type at thumbnail scale.
            e.box(0,0,242,2.7,p)
            for j in range(-4,5):
                e.box(j*30,0,2.8,29 if not j%2 else 16,p)
            e.disk(-120,0,21,p,stroke=2.4)
            e.disk(120,0,15,g)
            e.box(45,-2,18,41,g,rot=23)
            e.box(45,-2,4,36,p,rot=23)
        else:
            layers.pinline(e,0,0,297,0,p,'c21f52',1.,.87)
    with mount(e,Link(*plate.signature)):
        closeup(e,'mwm',-6,-1,756,70,p)
        runner(e,e.f,1132,-428,57,409,57,p,g,2.7)
        el(e,'caption',258,92,287,p,43)
    ink(e,.095,.013,.015,.018,(x,y))
    e.pins[1126]=(x,y)
    e.reset()
def print_one(ratio,folder,height=2160,ss=2.0):
    if height<270 or height%36:raise ValueError('Use a height divisible by 36, such as 540, 1080 or 2160.')
    plate=PRINTS[ratio]
    k=height/1080
    width=round(plate.window*k)
    folder.mkdir(parents=True,exist_ok=True)
    e=Easel(round(1920*k),ss)
    swatches.ACTIVE=swatches.BOOK[swatches.phase(1126)]
    e.paint(lambda canvas,time:letterpress(canvas,time,plate),1169,1,0.)
    pixels=e.display.read(viewport=(round(plate.left*k),0,width,height),components=3,alignment=1)
    if e.gl.error!='GL_NO_ERROR':raise RuntimeError('OpenGL draw failed.')
    path=folder/f'IRIS-VII-R13-{ratio}.png'
    proof=Image.frombytes('RGB',(width,height),pixels)
    proof.save(path,compress_level=8)
    if height<=1080:
        proof.save(path.with_suffix('.jpg'),quality=94,subsampling=0,optimize=True)
    print(ratio,width,height,path.name,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser(description='Print the two covers from the F1169 scene.')
    ap.add_argument('--ratio',choices=['both',*PRINTS],default='both')
    ap.add_argument('--out',type=Path,default=ROOT.parent.parent/'IRIS_R13_PRINTS')
    ap.add_argument('--height',type=int,default=2160)
    ap.add_argument('--scale',type=float,default=2.0)
    args=ap.parse_args()
    for ratio in (PRINTS if args.ratio=='both'else [args.ratio]):
        print_one(ratio,args.out,args.height,args.scale)
