"""Vector negatives specific to the twelve light studies in IRIS V.
Already shipped as alpha plates. Re-run only when editing copy or diagrams.
"""
from typesetter import Plate,OUT,line,star,pict,taper
from math import *
from printshop import polar
from random import Random
titles=['Exit This Earth’s Atomosphere','Light it up','Newspapers for magicians','Spin Eternally','Nacreous Snowmelt','GHOUL','GHOST','Flamewall','The King Of Lions','Crystallized','Exit This Earth’s Atomosphere','Dyscontrolled Galaxy']
systems=['CELESTIAL SPHERE','TUNGSTEN LAMP','TYPE IN RELIEF','TWISTING STRIP','ARAGONITE','DIONAEA','NOCTURNAL MOTH','LYCORIS RADIATA','PANTHERA LEO','ROCK CRYSTAL','OPTICAL RETURN','STELLAR DRIFT']
japanese=['天球儀','白熱電球','活版印刷','回転体','真珠層','捕虫葉','夜行性','彼岸花','獅子座','水晶体','再突入','星の種']
nos=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
starts=[0,168,240,316,464,613,687,761,835,908,982,1056,1170]
def labels():
    for i,(en,jp,tag,orb) in enumerate(zip(systems,japanese,titles,nos)):
        p=Plate(474,109,2.3)
        p.rect(1,1,472,107,1.4)
        p.rect(7,6,94,97,1.6)
        p.text(orb,55,14,44,'R',w=52 if len(orb)<3 else 78,align=.5)
        p.line(7,68,102,68,1.5)
        p.text(f'N° {i+1:02d}',55,77,16,'C',w=66,align=.5)
        p.text(en,115,12,23,'D',w=min(len(en)*17,256),track=21)
        p.text(jp,458,14,20,'M',w=81,align=1,weight=5)
        p.line(101,46,473,46,1.7)
        p.text(tag,115,57,20,'I',w=min(343,max(112,len(tag)*13.6)))
        p.text(f'IRIS   /   {starts[i]:04d}    —    {starts[i+1]-1:04d}   /   30',115,86,13,'C',w=291)
        p.path(star(451,90,9,12))
        p.write('cab/id'+str(i))
        p=Plate(1370,61,2.)
        p.text('かめりあ',9,11,32,'M',w=166,track=73,weight=6)
        p.text('magical, very magical world',214,6,45,'I',w=635,track=1,weight=3)
        p.line(195,4,195,53,1.84)
        p.line(871,4,871,53,1.84)
        p.text(orb,892,10,30,'R',w=66)
        p.path(star(992,25,13,19))
        p.text(en,1034,14,24,'D',w=314,track=82)
        p.write('cab/cap'+str(i))
        p=Plate(97,658,2.4)
        p.rect(2,2,93,654,2);p.line(4,90,95,90,1.7);p.line(4,532,95,532,1.7)
        pict(p,i,48,46,62)
        for j,g in enumerate(jp):p.text(g,48,310+(j-(len(jp)-1)/2)*103-37,74,'M',w=72,weight=6,align=.5)
        p.text(f'{i+1:02d}',48,567,44,'R',w=67,align=.5)
        p.write('cab/v'+str(i))
    for key,tx,w,h,f,tr,wt in [
        ('exit','Exit',1250,420,'E',-47,1),('earth','This Earth’s',1150,237,'I',-47,4),('orb','Atomosphere',1370,245,'I',-36,4),
        ('light','Light',1140,503,'I',-50,11),('lit','it up',740,304,'i',-48,2),
        ('spin','Spin',1320,615,'E',-29,3),('et','Eternally',1450,341,'I',-53,2),
        ('na','Nacreous',1210,370,'i',-18,3),('snow','Snowmelt',1420,351,'I',-28,6),
        ('ghoul','Ghoul',1450,555,'E',-24,10),('ghost','GHOST',1530,429,'I',-42,10),
        ('wall','FLAMEWALL',1720,396,'X',-7,2),('flame','Flame',1150,337,'i',-26,4),('second','wall',804,341,'I',-30,8),
        ('lions','Lions',1390,497,'E',-47,0),('liontop','The King Of',1254,260,'i',-14,0),
        ('cry','Crystallized',1592,360,'I',-35,4),('gal','Galaxy',1295,431,'E',-39,0),('dys','Dyscontrolled',1770,321,'I',-33,7),
        ('see','透過',870,432,'M',26,8),('re','再突入',1152,483,'M',10,5),
        ('plus','光',561,558,'M',0,5),('neg','陰',563,569,'M',0,5),
        ('bite','喰',543,533,'M',0,8),('ash','燃焼',1010,515,'M',0,5),('melt','融雪',1030,490,'M',0,4),
        ('hour','00',545,501,'R',-38,6),('foot','OPTICAL IMPRESSIONS   /   STUDIES OF LIGHT AND AFTERIMAGE',1534,32,'C',42,0),
        ('folio','虹彩　 光学図譜',1011,142,'M',31,5),('field','Field notes',1376,322,'i',-1,0),
        ('orbital','PRISMATIC EDITION      ·      JAPAN      /      MAGICAL, VERY MAGICAL WORLD',1422,30,'C',67,0),
        ('night','星を配る日',1582,289,'M',48,4),('w','WORLD',1852,603,'X',2,3),
        ('flight','大気圏離脱',1122,188,'M',68,7),('recall','R E P R I S E',1058,171,'D',37,0),
        ('temp','INVERTED IMAGE',916,107,'D',43,0)]:
        line('cab/'+key,tx,w,h,f,tr,wt,1.85)
    # A hand-drawn knot through the stem of the iris / split I.
    p=Plate(1616,536,2)
    p.saved(231,21);p.c.skew(-.293,0)
    p.text('IRIS',0,0,410,'B',w=1330,track=4)
    p.restore()
    taper(p,[(325,216),(556,96),(937,144),(992,336),(1052,544),(1499,538),(1584,260)], [2,4,3,83,104,40,2])
    p.path(star(1227,334,60,109),erase=True)
    p.write('cab/logo')
def drawings():
    # Optics: a pair of intersecting wavefronts focuses into a diffraction slit.
    p=Plate(1944,911,1.8);rand=Random(162)
    for i in range(38):
        off=(i-18.5)/18.5
        pts=[]
        for j in range(158):
            a=j/157;x=20+a*1904
            y=455+off*370*cos(2.7*a-.33)+94*sin(3*pi*a+off*1.94)
            pts.append((x,y))
        p.poly(pts,2.18 if i%8==0 else 1.05)
    for i in range(9):
        x=139+i*202;p.line(x,127,x,778,1)
        for k in (109,792):
            p.circ(x,k,5,1.3)
            p.text(chr(65+i),x,k-38 if k==109 else k+12,16,'R',align=.5)
    p.write('cab/wavefront')
    # Discrete broken-line position / velocity dial, dimensioned like a moving map.
    p=Plate(1740,817,1.65)
    for y in (24,789):
        p.line(22,y,1718,y,1.65)
        for i in range(132):
            x=28+12.8*i;L=[24,7,11,7,11,16,11,7,11,7][i%10]*(1 if y<100 else -1)
            p.line(x,y,x,y+L,1.36)
            if i%10==0:p.text(f'{i:03}',x,y+L+(8 if y<100 else -18),11,'C',align=.5)
    for i in range(16):
        p.line(31+112*i,81,31+112*i,755,1.04,a=.65)
        for j in range(7):p.cross(31+i*112,88+109*j,4.8)
    for j in range(7):p.line(31,88+109*j,1712,88+109*j,.8,a=.77)
    for i in range(4):
        pts=[(31+x*21,401+267*cos(.067*x+i*1.39)*cos(.053*x+i*.711)+32*i) for x in range(81)]
        p.poly(pts,1.46)
        for j in range(4,81,10):
            x,y=pts[j];p.circ(x,y,6,1.4);p.circ(x,y,2.7)
            p.text(str(j+i),x+14,y-20,13,'C')
    p.write('cab/ordinates')
    p=Plate(1230,1180,2)
    for i in range(55):
        s=i/54
        p.saved(615,590,-26+72*s);p.ellipse(0,0,555-225*s,123+318*s,1.3 if i%7 else 2.2);p.restore()
    for z in range(19):
        theta=z*2*pi/19;p.circ(*polar(615,590,487+38*sin(theta*3),theta),7+4*sin(theta*3),1.47)
    p.write('cab/loom')
    p=Plate(456,243,3)
    for j in range(9):
        p.ellipse(189,109,167,91-j*10,1.7)
        p.ellipse(189,109,167-j*19,91,1.5)
    p.line(10,108,448,108,1.63);p.line(188,7,188,233,1.65)
    p.poly([(82,161),(281,62),(401,62)],2.7)
    for j,(x,y) in enumerate([(82,161),(281,62),(401,62)]):
        p.circ(x,y,10,1.85);p.text(chr(65+j),x+9,y-31,16,'I')
    p.text('PHASE',372,174,16,'C',w=68);p.text('+ / −',377,200,15,'C',w=61)
    p.write('cab/section')
    # Six sharply different specimen hatching patterns and tapered shutters.
    p=Plate(1776,192,1.65)
    p.line(4,33,1771,33,1.3);p.line(4,159,1771,159,1.3)
    for i in range(19):
        x=78+90*i
        for j in range(4):
            s=j*.08+.7
            p.saved(x,96,(i-9)*2);p.ellipse(0,0,41*s,58*s,1.22);p.restore()
        p.text(f'{i:02}',x,6,14,'C',align=.5)
        p.circ(x,96,7+(i%6)*2,1.61)
        p.cross(x,173,5,1.)
    p.write('cab/rack')
    p=Plate(941,263,2.5)
    for i in range(86):
        a=7+i*10.89;y=115+73*(sin(i*.327)+sin(i*.026))*.59
        p.line(a,201,a,y,1.3);p.line(a,4,a,22 if i%5 else 32,1.35)
        if i%7==0:
            p.circ(a,y,6.1,1.23);p.line(a,y,a,y-24,1.14);p.text(f'{i:02}',a-5,223,16,'C')
    p.line(5,201,935,201,2.);p.write('cab/graph')
    p=Plate(490,640,2.4)
    p.circ(245,291,217,1.8)
    for i in range(12):
        l=2*pi*i/12
        p.line(245,291,*polar(245,291,225,l),1.37)
        p.circ(*polar(245,291,152,l),65,1.03)
        p.text(str(i+1),*polar(245,282,237,l),19,'R',align=.5)
    for j in (3,4,6,12):p.poly([polar(245,291,217,2*pi*i/j) for i in range(j)],1.53,close=True)
    p.line(27,562,463,562,1.5)
    p.text('A   /   REFERENCE CIRCLE',245,587,21,'C',w=375,align=.5)
    p.write('cab/aspects')
    # Printed division table. The figures name real bins of the score analysis.
    p=Plate(464,504,2.4)
    p.line(9,7,455,7,2.)
    p.text('Hz',20,24,20,'I',w=41)
    p.text('SPECTRUM  ·  96',440,21,20,'C',w=189,align=1)
    for n in range(12):
        y=59+n*36
        p.line(9,y,455,y,1.22)
        p.text(f'{n*8+1:02d}',18,y+8,17,'C',w=24)
        for j in range(8):
            x=67+19*j
            p.rect(x,y+8,13,18 if j%2==0 else 12,1.35 if j%3 else 0)
        p.text(f'{35*(16650/35)**(n/12):.1f}',329,y+8,16,'C',align=1)
        p.text(f'{35*(16650/35)**((n+1)/12):.1f}',445,y+8,16,'C',align=1)
    p.line(9,491,455,491,2.)
    p.write('cab/bins')
    # Half a banknote, the two sides are not mirrored in projection.
    p=Plate(1920,1040,1.55)
    for i in range(7):
        y0=50+i*14
        p.poly([(13+1894*j/512,y0+55*sin(j*.041-i*.466)+6*cos(j*.36+i*.833)) for j in range(513)],1.86 if i==0 else 1.12)
        p.poly([(13+1894*j/512,1040-y0-66*sin(j*.032-i*.73)) for j in range(513)],1.2)
    for side in [1,-1]:
        p.saved(960,520,0,side,1)
        for i in range(21):
            p.poly([(908-116*sin(3*pi*j/256+i*.13),-481+j*3.77) for j in range(257)],1.52)
        p.restore()
    p.write('cab/selvedge')
if __name__=='__main__':
    (OUT/'cab').mkdir(exist_ok=True);labels();drawings()
