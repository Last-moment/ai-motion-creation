"""Draw the twelve moving inserts as four separable letterpress plates.
Run from the project folder to re-cut the supplied monochrome masks.
No external fonts, footage or raster illustrations. 400x320 local grid.
"""
from pathlib import Path
from math import *
import skia
from PIL import Image
import numpy as np
ROOT=Path(__file__).resolve().parent/'ink'/'chase'
S=3
def ray(x,y,d,a,h=1):
    a=radians(a);return (x+d*cos(a),y+d*h*sin(a))
def at(k,a=0,c=(0,0),h=1):
    return ray(c[0],c[1],k,a,h)
def xy(x,y,a=0,c=(0,0)):
    s=sin(radians(a));k=cos(radians(a))
    return (c[0]+x*k-y*s,c[1]+y*k+x*s)
def interp(a,b,q):
    return (a[0]*(1-q)+b[0]*q,a[1]*(1-q)+b[1]*q)
def path(P,close=False):
    v=skia.Path();v.moveTo(*P[0])
    for pt in P[1:]:
        if len(pt)==6:v.cubicTo(*pt)
        elif len(pt)==4:v.quadTo(*pt)
        else:v.lineTo(*pt)
    if close:v.close()
    return v
class Die:
 def __init__(self):
    self.s=[skia.Surface(400*S,320*S)for i in range(4)]
    for ss in self.s:
        c=ss.getCanvas();c.clear(skia.ColorBLACK);c.scale(S,S);c.translate(200,160)
 def save(self,name):
    for j,s in enumerate(self.s):
        img=s.makeImageSnapshot().toarray()[:,:,0]
        if not img.max():continue
        Image.fromarray(img).save(ROOT/f'{name:02d}_{j}.png',compress_level=8)
 def draw(self,n,p,w=0,cut=False):
    paint=skia.Paint(AntiAlias=True,Color=skia.ColorBLACK if cut else skia.ColorWHITE)
    if w:
        paint.setStyle(skia.Paint.kStroke_Style)
        paint.setStrokeWidth(abs(w));paint.setStrokeJoin(skia.Paint.kRound_Join)
        paint.setStrokeCap(skia.Paint.kRound_Cap if w>0 else skia.Paint.kButt_Cap)
    self.s[n].getCanvas().drawPath(p,paint)
 def ring(self,n,c,r,w=0,h=1,cut=False):
    p=skia.Path();x,y=c
    p.addOval(skia.Rect.MakeLTRB(x-r,y-r*h,x+r,y+r*h))
    self.draw(n,p,w,cut)
 def line(self,n,P,w=1.3,cut=False):self.draw(n,path(P),w,cut)
 def shape(self,n,P,w=0,cut=False):self.draw(n,path(P,True),w,cut)
 def arc(self,n,r,a,b,w=1.6,c=(0,0),h=1):
    count=max(7,round(abs(b-a)*r*.013))
    self.line(n,[at(r,a+(b-a)*j/count,c,h)for j in range(count+1)],w)
 def grad(self,n,r,a,b,m,c=(0,0),h=1,d=15):
    for i in range(m+1):
        t=a+(b-a)*i/m
        step=d*(1. if i%5==0 else .58 if i%2==0 else .37)
        self.line(n,[at(r,t,c,h),at(r+step,t,c,h)],-2.5 if i%5==0 else -1.36)
 def burst(self,n,c,r,w=0,theta=0):
    self.shape(n,[at(r if i%2==0 else r*.235,theta+i*45,c)for i in range(8)],w)
 def fine(self,n,p,spacing=5,angle=-25,width=1.12):
    c=self.s[n].getCanvas();c.save();c.clipPath(path(p,True),True);c.rotate(angle)
    for i in range(-int(244/spacing),int(244/spacing)+1):
        self.line(n,[(-264,i*spacing),(264,i*spacing)],width if i%5 else width*1.74)
    c.restore()
 def knot(self,n,c,r,w=1.32):
    self.ring(n,c,r,w)
    self.line(n,[xy(-r-6,0,0,c),xy(r+6,0,0,c)],w)
    self.line(n,[xy(0,-r-6,0,c),xy(0,r+6,0,c)],w)
def feather(p):
 # Section through the cambered airfoil with lines of flow.
 P=[(-173,71),(-119,-14,8,-92,184,-121),(76,-89,112,7,36,23),(-56,39,-102,83,-173,71)]
 p.shape(0,P);p.shape(1,P,2.1)
 for j in range(17):
    t=j/16.
    a=(-167+251*t,69-136*t+18*t*t)
    b=(-166+294*t,71-37*t-101*t*t)
    p.line(1,[a,(b[0]-17,43-128*t,*b)],2 if j%4==0 else .98)
 for j in range(13):
    v=11*j
    p.line(1,[(-178,78-4*j),(-70,-39-6*j,56,-43-6*j,168-1.72*j,-116+6*j)],1.27)
 for j in range(12):
    a=15.21*j/180
    x=-148+j*21.2;y=71-121*a
    p.line(2,[(x,y),(x+18,y+25),(x+54,y+23),(x+98,y-23)],3.1 if j%3==0 else 1.41)
 p.line(3,[(-193,113),(81,-74,189,-127)],5.1)
 p.line(3,[(-181,122),(-133,89)],1.9)
 p.grad(1,90,12,158,42,(-18,3),1,18)
 p.arc(1,85,22,148,1.4,(-18,3))
 p.burst(3,(139,-87),25)
 p.knot(1,(-93,43),12)
def filament(p):
 P=[(-165,41),(-108,45),(-64,18),(-21,61),(32,-41),(64,7),(152,-56),(175,-32),(38,66),(-67,95),(-131,76)]
 p.shape(0,P);p.fine(1,P,4.5,-48)
 for j in range(22):
    x=-137+13*j;a=-.24*x;h=74-.083*abs(x)
    p.ring(1,(x,a),26,1.65,h/26)
    if j%4==0:p.arc(3,26,45,236,4,(x,a),h/26)
 for sign in (1,-1):
    p.line(2,[(-184,41*sign+43),(-149,-86*sign+34,-73,111*sign+9,0,0),(73,-111*sign-9,149,86*sign-34,184,-41*sign-43)],3.7)
 for j in range(3):
    p.line(1,[(-181,88+j*8),(101,20+j*8),(139,-4+8*j)],1.43)
 p.burst(3,(-162,53),18)
 p.burst(3,(135,-62),41)
 p.knot(2,(166,-48),11)
def ticket(p):
 # Perforated counterfoil. Cut through the literal stock, not the visible ink only.
 P=[(-186,-64),(-173,-78),(164,-79),(184,-59),(183,69),(174,79),(-172,80),(-186,69)]
 p.shape(0,P);p.shape(1,P,3.8)
 for j in range(32):
    for s in (-1,1):
        c=(-168+j*10.79,s*79)
        p.ring(0,c,3.86,cut=True);p.ring(1,c,3.86,cut=True)
 for j in range(2):
    p.shape(1,[(-171,-65+j*5),(169,-65+j*5),(169,65-j*5),(-171,65-j*5)],1.2)
 for i in range(17):p.line(1,[(86,-72+i*8.5),(86,-67+i*8.5)],1.73)
 for i in range(25):
    y=-51+i*4.25
    p.line(2,[(-165,y),(-107,y+17*sin(i/6.),-31,y-32.,74,y)],.96)
 for j in range(3):
    ph=j*145
    P=[(113+54*cos(radians(k+ph)),56*sin(radians(k+ph))*cos(radians(k*2))) for k in range(0,360,3)]
    p.shape(1,P,1.14)
 p.knot(3,(122,0),11)
 p.ring(0,(-88,0),51)
 p.ring(1,(-88,0),50,3)
 p.arc(3,43,-89,202,6,(-88,0));p.burst(1,(-88,0),33)
 p.shape(1,[(-30,-33),(68,-33),(68,32),(-30,32)],1.82)
 p.line(3,[(-29,-32),(21,6),(68,-32)],4)
 for h in (45,53):p.line(3,[(-15,h),(69,h)],1.72)
def wheel(p):
 for i in range(3):
    x,y,r=[(-44,-7,94),(100,59,57),(93,-79,48)][i];c=(x,y)
    num=[37,23,18][i]
    P=[at(r+(5 if j%4 in(0,1)else -6),j*90/num,c) for j in range(4*num)]
    p.shape(0,P);p.ring(0,c,r*.72,cut=True);p.shape(1,P,1.68)
    p.ring(1,c,r*.84,1.1);p.ring(1,c,r*.72,2.1)
    for j in range(8):
        v=45*j+13*i
        p.line(1,[at(r*.12,v,c),at(r*.862,v+12,c)],8)
        p.line(2,[at(r*.12,v,c),at(r*.862,v+12,c)],2.42)
    p.ring(0,c,r*.283)
    p.ring(1,c,r*.263,2)
    p.ring(1,c,r*.144,3.6)
    p.burst(3,c,r*.264)
 p.arc(1,119,41,317,1.5,(-40,-5));p.grad(3,127,101,275,39,(-40,-5),1,14)
 p.line(1,[(-125,-107),(51,-107),(143,-138)],1.56)
 p.line(2,[(-141,122),(97,122),(178,49)],2.5)
def ammonite(p):
 def spiral(t):return at(16*exp(t*.00183),t+32,(-17,2),.93)
 back=[spiral(t)for t in range(50,1210,5)]
 inside=[spiral(t)for t in range(848,0,-5)]
 p.shape(0,back+inside)
 for j in range(4):
    p.line(1,[at(16*exp(t*.00183)-j*2.7,t+32,(-17,2),.93)for t in range(90,1210,4)],1.32)
 for i,t in enumerate(range(262,1215,26)):
    a,b=spiral(t),spiral(t-360)
    u,v=spiral(t-26),spiral(t-377)
    for j in range(4):
        i0=interp(a,u,j/6);i1=interp(b,v,j/6)
        p.line(2 if not j else 1,[i0,(*spiral(t-25-j*4),*spiral(t-371-j*7),*i1)],2.41 if not j else 1.07)
 for j in range(22):p.ring(1,spiral(1210-17*j),1.6+j*.07)
 for j in range(14):
    a=at(117,-28+j*2,(-16,-9))
    p.line(1,[a,(138,-67+j*7,181,56-j*2,157,-28+j*8)],1.4)
 p.ring(0,(108,54),41);p.ring(1,(108,54),41,2.1)
 p.arc(2,32,63,239,7,(108,54));p.burst(3,(124,32),26)
 p.ring(3,(-17,2),13,4.)
 p.line(1,[(-159,-39),(-83,-113),(59,-113)],1.4)
def flytrap(p):
 for s in (-1,1):
    P=[(-168,18),(-128,-132*s,38,-106*s,155,-58*s),(88,-27*s,-61,-31*s,-168,18)]
    p.shape(0,P);p.fine(1,P,4.5,36*s);p.shape(1,P,2)
    for j in range(15):
        u=j/14
        x=-130+19*j
        y=-(51-41*(u-.64)**2)*s+11-11*u
        p.shape(2,[(x,y),(x+13,y+s*5),(x+5+11*(1-u),y+s*(38-18*(u-.57)**2))])
        p.line(1,[(x,y),(x+16,y-31*s,x+7,-68*s)],1.64)
    p.line(3,[(-168,14),(-76,-105*s,71,-97*s,152,-58*s)],2.8)
    p.line(2,[(-164,19),(-73,-141*s,81,-146*s,163,-63*s)],1.51)
 p.ring(1,(-156,14),21,2)
 p.burst(3,(19,-2),24)
def eclipse(p):
 p.ring(0,(-8,0),106);p.ring(0,(33,-21),98,cut=True)
 for j in range(17):p.arc(1,106-j*2.6,79+1.7*j,271-.81*j,1.16,(-8,0))
 for j in range(9):p.arc(1,105-2*j,-8+j*.28,172-j*1.3,1.21,(29,-23))
 p.arc(3,112,124,271,4,(-7,0));p.arc(1,121,92,281,1.26,(-7,0))
 for k in range(3):
    ox=13+k*63;oy=31-33*k
    for j in (-1,1):
        v=[(ox,oy),(ox+j*9,oy-12,ox+j*34,oy-52,ox+j*27,oy-17),(ox+j*19,oy+6,ox+j*43,oy+28,ox,oy+4)]
        p.shape(2 if k==0 else 1,v,1.76 if k==1 else 0)
        p.ring(3,(ox+j*20,oy-15),4.5)
 p.line(1,[(-175,102),(167,-69)],1.66)
 p.knot(1,(-50,40),11)
 for k in range(9):p.ring(2,(-174+12*k,101-6*k),5 if not k else 2.41)
def spark(p):
 for j in range(10):
    a=j*16.-111
    x,y=at(67,a,(5,56))
    P=[(x-24,y+51),(x-77,y-39,x+37,-59,x+74,-118),(x+38,-55,x-14,y+30,x-24,y+51)]
    if j%3==0:p.shape(0,P)
    p.shape(1,P,1.4)
    p.fine(1,P,6.3,47,1.)
    if j%3==0:p.line(3,[(x-21,y+49),(x-38,y-30,x+39,-53,x+64,-101)],1.97)
 for j in range(13):
    p.line(2,[(-151,71+j*4),(-102,-17+j*11,38,108-8*j,156,1+j*5)],1.39)
 for i in range(3):
    p.burst(3,[(55,-71),(-66,-3),(10,83)][i],(28,14,37)[i])
 p.arc(1,113,157,309,1.52)
 p.grad(1,120,162,285,42)
def laurel(p):
 for side in (-1,1):
    P=[(side*9,121),(side*142,94,side*172,-43,side*79,-93)]
    p.line(1,P,4.)
    for j in range(13):
        a=-33+j*9.54
        c=(side*123*cos(radians(a)),98*sin(radians(a))+3)
        u=xy(-12*side,-7,-side*(a-21),c)
        v=xy(30*side,-37,-side*(a-21),c)
        w=xy(0,4,-side*(a-21),c)
        P=[w,(*u,*v,*v),(*xy(32*side,7,-side*(a-23),c),*w)]
        p.shape(0,P);p.shape(1,P,1.85);p.line(2,[w,v],2.16)
 P=[(-51,39),(-78,-52),(-32,-16),(0,-78),(32,-16),(78,-52),(51,39)]
 p.shape(0,P);p.shape(1,P,3.6);p.fine(2,P,4.37,20,1.68)
 for j in [0,24,48]:
    p.burst(3,(-48+j*2,24),12)
 for x,y in [(-78,-52),(0,-78),(78,-52)]:
    p.ring(1,(x,y),11,1.85);p.ring(3,(x,y),6.21)
 p.line(1,[(-51,50),(51,50)],5.5)
 p.line(2,[(-69,65),(69,65)],1.65)
 p.burst(3,(0,-19),23);p.knot(3,(0,119),15)
def prism(p):
 for x,y,r,ang in [(-81,42,79,-23),(83,37,61,16),(19,-52,90,6)]:
    low=[at(r,k*60+ang,(x,y),.86)for k in range(6)]
    top=[at(r*.52,k*60+ang+24,(x+12,y-r*.22),.83)for k in range(6)]
    p.shape(0,low);p.shape(1,low,2.8)
    for k in range(6):
        a,b,c=top[k],low[k],low[(k+1)%6]
        if k%2==1:p.shape(2,[a,b,c])
        else:p.fine(1,[a,b,c],4.61,33+k*14)
        p.line(1,[b,a,c],1.69)
    p.shape(1,top,2.91)
    p.line(3,[top[2],top[4],low[5]],4.8)
    p.line(1,[low[0],low[3]],1.65)
 p.burst(3,(-16,17),30,0,18);p.knot(2,(94,-38),21)
 p.line(2,[(-173,117),(53,-48),(159,-48)],1.87)
 p.line(1,[(-173,129),(-63,129),(163,-56)],1.7)
def vernier(p):
 c=(0,11)
 for j in range(7):
    p.arc(1,81+5*j,169-j*12,368,1.47,c)
 for j in range(3):
    p.arc(2,122+j*4,172,307,1.96,c)
 p.grad(1,122,175,350,66,c,d=22)
 p.grad(3,107,84,158,17,c,d=28)
 p.line(1,[(-183,39),(182,-43)],2.56)
 p.line(2,[(-137,98),(27,-134)],3)
 for j in range(4):
    seg=[xy(x,y,-15)for x,y in [(-147+j*63,-12-j*7.5),(-81+63*j,-12-j*7.5),(-81+63*j,12+j*7.5),(-147+63*j,12+j*7.5)]]
    p.shape(0,seg);p.shape(1,seg,2.7)
    p.fine(2,seg,4.7,-24-j*11,1.84)
    p.line(1,[interp(seg[0],seg[1],.2),interp(seg[3],seg[2],.2)],4.1)
 for j in range(3):
    r=40-6*j;p.ring(1 if j!=1 else 3,(102,-27),r,3.4,.85)
 p.burst(3,(119,-58),28);p.ring(2,(0,9),16)
 p.line(1,[(-10,11),(-86,129)],4.);p.line(1,[(8,11),(71,129)],4.)
def eddy(p):
 def v(t,s):
    u=t/360.;a=137*u
    return at(a+12,t+s,(0,0),.691)
 for j in range(4):
    k=90*j
    P=[v(t,k)for t in range(0,355,3)]+[v(t,k-63)for t in range(353,0,-3)]
    p.shape(0,P);p.fine(1,P,4,45+j*90,1.23)
    for ang in [0,-6,-21,-45]:
        p.line(1,[v(t,k+ang) for t in range(12,361,3)],2.14 if ang==0 else 1.2)
    p.line(2,[v(t,k-24)for t in range(97,352,3)],3.5)
    for j2 in range(6):p.ring(3,v(133+36*j2,k-16),2.4+j2*.33)
 p.ring(0,(0,0),34);p.ring(1,(0,0),39,3.77)
 p.burst(3,(0,0),31);p.burst(3,(136,-81),18)
 for j in range(4):
    p.line(1,[(-187,-29+7*j),(-47,-102+12*j,29,106-13*j,184,15-6*j)],1.4)
 p.arc(1,168,194,372,2.2,h=.798)
 p.grad(2,169,238,353,32,h=.798,d=16)
def main():
 ROOT.mkdir(exist_ok=True,parents=True)
 for j,fn in enumerate((feather,filament,ticket,wheel,ammonite,flytrap,eclipse,spark,laurel,prism,vernier,eddy)):
    p=Die();fn(p);p.save(j)
 print('Copper plates',len(list(ROOT.glob('*.png'))))
if __name__=='__main__':main()
