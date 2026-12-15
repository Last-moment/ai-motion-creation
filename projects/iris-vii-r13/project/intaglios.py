"""Cut 24 little field marks in relief for *Night Courier*.
Draw these as silhouettes first. A second plate, addressable separately,
is a luminous pin, vane, film shutter, petal, tusk or plane, as appropriate.
Use the supplied rasterisations to run without Skia.
"""
from pathlib import Path
from math import *
import skia,numpy as np
from PIL import Image
from diecut import path
HOME=Path(__file__).resolve().parent/'ink'/'stamps'
def pt(R,a,c=(0,0),s=1.):return (c[0]+R*cos(radians(a)),c[1]+s*R*sin(radians(a)))
def polygon(r,a,n,xy=(0,0)):return [pt(r,a+i*360/n,xy) for i in range(n)]
def teeth(n,a,r,r0,xy=(0,0),s=1.):
 return [pt(r if not i%2 else r0,a+i*180./n,xy,s)for i in range(2*n)]
def create(key):
 ss=4
 base=skia.Surface(120*ss,120*ss)
 top=skia.Surface(120*ss,120*ss)
 for surf in [base,top]:
    c=surf.getCanvas();c.clear(skia.ColorBLACK);c.scale(ss,ss);c.translate(60,60)
 def render(p,w=0,o=0):
    x=(base if o<1 else top).getCanvas()
    paint=skia.Paint(AntiAlias=True,Color=skia.ColorBLACK if o==-1 or o==2 else skia.ColorWHITE)
    if w:
        paint.setStyle(skia.Paint.kStroke_Style);paint.setStrokeWidth(w)
        paint.setStrokeCap(skia.Paint.kRound_Cap);paint.setStrokeJoin(skia.Paint.kRound_Join)
    x.drawPath(p,paint)
 def fill(P,o=0):render(path(P,True),0,o)
 def stroke(P,w=5,o=0,loop=False):render(path(P,loop),w,o)
 def circle(R,w=0,o=0,x=0,y=0,ratio=1.):
    v=skia.Path();v.addOval(skia.Rect.MakeLTRB(x-R,y-R*ratio,x+R,y+R*ratio));render(v,w,o)
 def arc(r,a,b,w=4,o=0,c=(0,0),h=1.):
    stroke([pt(r,a+(b-a)*i/37,c,h)for i in range(38)],w,o)
 def bar(x,y,w,h,o=0):
    fill([(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)],o)
 if key==0: # letter / diving swift
    fill([(-51,-27),(-9,-16),(46,-34),(9,8),(-4,41),(-16,6),(-47,17),(-24,-3)])
    fill([(-18,-10),(42,-32),(-9,2),(-5,23)],-1)
    fill([(-12,-5),(53,-29),(2,15)],1)
 elif key==1: # horizon
    arc(41,3,159,7);arc(41,182,342,7)
    arc(27,18,139,5);arc(27,195,327,5)
    fill(teeth(4,0,19,6));stroke([(-48,26),(46,-27)],5,1);circle(10,0,1,32,-20)
 elif key==2: # filament
    stroke([(-9,25),(-14,12,-34,7,-34,-14),(-33,-59,34,-59,35,-14),(34,9,11,12,11,25)],7)
    bar(0,34,32,6);bar(0,45,20,6)
    stroke([(-5,24),(-13,-12),(0,-4),(13,-12),(5,24)],5,1)
    fill(teeth(4,45,23,9,(0,-12)),1)
 elif key==3: # arc lamp on ribs
    for i in range(12):stroke([pt(27,i*30),pt(49 if i%3==0 else 39,i*30)],6 if i%3==0 else 5)
    circle(16,5);fill(teeth(4,0,41,6),1)
 elif key==4: # press
    arc(39,180,360,6,c=(0,-3));circle(20,6,0,0,-8)
    bar(0,21,91,7);bar(0,39,77,5)
    for x in (-22,0,22):bar(x,31,5,20)
    fill(polygon(9,45,4,(0,-8)),1);stroke([pt(11,36,(0,-8)),pt(36,36,(0,-8))],8,1)
 elif key==5: # folded newspaper
    stroke([(-41,-37),(26,-37),(26,25),(35,36),(-34,36),(-41,25)],6,0,True)
    stroke([(28,-15),(42,-15),(42,31),(35,36)],6)
    for i in range(4):bar(-19,-5+8.6*i,21,4)
    bar(9,8,17,29);bar(-8,-21,48,11,1)
 elif key==6: # Geneva stop wheel
    p=[]
    for j in range(6):
        a=60*j
        p.extend([pt(45,a-20),pt(45,a-8),pt(21,a-10),pt(21,a+10),pt(45,a+8),pt(45,a+20)])
    fill(p);circle(11,0,-1)
    stroke([pt(6,-30),pt(44,-30)],7,1);circle(9,0,1)
 elif key==7: # pinwheel
    for i in range(5):
        a=72*i
        t=[pt(10,a),(*pt(46,a+12),*pt(54,a+35),*pt(44,a+86)),pt(32,a+42)]
        fill(t)
    circle(11,4,1);arc(49,13,99,4,1)
 elif key==8: # snow crystal
    for i in range(6):
        a=60*i-30;P=pt(23,a)
        stroke([pt(7,a),pt(46,a)],5.6)
        stroke([pt(17,a-43,P),P,pt(17,a+43,P)],5.4)
    fill(polygon(20,0,6),1);circle(9,0,2)
 elif key==9: # nacre on a hinge
    stroke([(-19,35),(-47,0),(-54,-10,-52,-27,-34,-28),(-34,-41,-13,-43,-9,-35),(0,-49,18,-43,23,-34),(49,-39,54,-8,43,4),(18,35)],5.8,0,True)
    for x in (-32,-14,9,31):stroke([(0,33),(x,-23)],4)
    circle(17,0,1,0,11);circle(7,0,2,-4,6);bar(0,44,32,6)
 elif key==10: # bite
    arc(43,176,356,6);arc(42,4,170,6)
    for x in range(-2,3):
        y=-23+x*x*1.98
        fill([(x*16-8,y),(x*16+8,y),(x*16-2,y+21)])
        fill([(x*16-8,-y),(x*16+8,-y),(x*16,-y-16)],1)
 elif key==11: # jaw mark
    stroke([(-44,-18),(-3,-48,34,-9,45,-24)],6)
    stroke([(-45,23),(-1,-12,23,44,45,19)],6)
    for k in range(-2,3):
        y=5*k
        fill([(k*17-6,-24+y),(k*17+7,-22+y),(k*17-3,12+y)],1)
 elif key==12: # moth
    for sg in (-1,1):
        fill([(sg*5,-9),(sg*28,-35,sg*44,-39,sg*47,-29),(sg*52,-14,sg*31,1,sg*21,3),(sg*34,17,sg*31,41,sg*19,35),(sg*9,27)])
        circle(7,0,-1,sg*28,-15)
    stroke([(-16,-39),(0,-22),(14,-39)],4);fill([(0,-20),(7,-8),(0,45),(-7,-8)],1)
 elif key==13: # phase eclipse
    circle(39);circle(34,0,-1,15,-12);arc(46,-38,85,3.4)
    fill(teeth(4,0,20,6,(17,-8)),1)
 elif key==14: # salt flame
    fill([(-14,44),(-59,10,-14,2,-20,-32),(-5,-28,2,-17,2,-6),(22,-25,10,-49,10,-49),(61,-3,39,31,14,43),(18,24,4,7,4,7),(-6,17,-15,34,-14,44)])
    fill([(-6,43),(-17,26,8,24,4,-1),(17,23,22,37,5,43)],1)
 elif key==15: # three match heads
    for j in range(3):
        x=(j-1)*27
        stroke([(x,39),(x+5,-14)],6)
        y=-19-14*(j==1);fill([(x-6,y),(x-6,y-12,x+7,y-25,x+7,y-25),(x+20,y-4,x+15,y+5,x+4,y+11)],1)
    bar(0,45,70,5)
 elif key==16: # lion coronet
    fill([(-47,-27),(-20,0),(0,-38),(21,0),(46,-27),(33,19),(-33,19)])
    bar(0,32,68,7);fill(polygon(8,0,4),-1)
    for x,y in [(-44,-34),(44,-34),(0,-44)]:circle(6,0,1,x,y)
    fill(teeth(4,0,17,5,(0,-6)),1)
 elif key==17: # signet
    fill(teeth(14,-90,48,37));circle(31,0,-1);circle(27,4)
    fill([(-19,-10),(-5,2),(0,-17),(7,2),(18,-10),(10,13),(-11,13)],1)
 elif key==18: # crystalline
    p=[(-46,-11),(-24,-36),(24,-36),(46,-11),(0,43)]
    stroke(p,6,0,True);stroke([p[0],p[3]],5);stroke([(0,41),(-18,-10),(0,-36),(18,-10),(0,41)],5)
    fill([(-12,-5),(13,-5),(0,32)],1)
 elif key==19: # prism
    stroke(polygon(48,-90,6),7,0,True)
    for j in range(3):stroke([(0,0),pt(45,-90+j*120)],5)
    fill([(0,0),pt(47,30),pt(47,90),pt(46,150)],1)
 elif key==20: # telescope
    stroke([(-15,44),(2,9),(24,43)],6)
    fill([(-34,-3),(24,-32),(37,-6),(-24,16)])
    stroke([(30,-43),(48,-9)],8);stroke([(-49,16),(-33,9)],7)
    circle(9,5,1,5,6);fill(teeth(4,0,17,4,(-31,-21)),1)
 elif key==21: # re-entry
    stroke([(-40,28),(4,-52,45,-34,38,11),(19,36,-23,42,-36,22)],6)
    stroke([(-42,38),(41,-30)],4)
    fill(teeth(4,22,30,9),1)
 elif key==22: # spiral arms
    for j in range(3):
        P=[pt(11+35*i/24,120*j+157*i/24,s=.84)for i in range(25)]
        stroke(P,7)
    fill(teeth(4,21,19,8),1);circle(7,0,1,32,-26)
 elif key==23: # sealed envelope
    stroke([(-44,-31),(44,-31),(44,32),(-44,32)],6,0,True)
    stroke([(-43,-30),(0,6),(42,-30)],5)
    stroke([(-42,29),(-13,-2)],4);stroke([(43,30),(13,-2)],4)
    circle(16,0,1,0,3);circle(7,0,2,0,3)
 for j,s in enumerate((base,top)):
    v=s.makeImageSnapshot().toarray()[:,:,0]
    assert v.max()>242
    Image.fromarray(v).save(HOME/f'{key:02}_{j}.png')
if __name__=='__main__':
 HOME.mkdir(exist_ok=True,parents=True)
 for j in range(24):create(j)
 print('cut',len(list(HOME.glob('*.png'))))
