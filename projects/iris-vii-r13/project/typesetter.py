"""Original letterpress, engraved stamp, seven column broadsheet, proofs.
Text outlines map to local typefaces only when rebuilding the masks.
Units here are layout units, NOT font sizes. Main lines use tight bounds.
"""
from printshop import *
from random import Random
def taper(p,coords,width,step=24):
    # A pen under changing pressure. Use the two analytic tangents at each
    # cubic knot. A continuous outline is drawn, not a line of circular dots.
    left=[];right=[]
    for i in range((len(coords)-1)//3):
        a,b,c,d=[np.array(q,dtype=float) for q in coords[3*i:3*i+4]]
        w0,w1,w2,w3=width[3*i:3*i+4]
        for n in range(step+1):
            u=n/step;v=1-u;z=v**3*a+3*v*v*u*b+3*v*u*u*c+u**3*d
            h=(b-a)*v*v+2*u*v*(c-b)+u*u*(d-c)
            r=(w0*v**3+3*w1*v*v*u+3*w2*v*u*u+w3*u**3)*.5
            norm=np.array([-h[1],h[0]])/max(.0001,np.linalg.norm(h))*r
            left.append(z+norm);right.append(z-norm)
    p.poly(left+right[::-1])
def line(key,s,w,h,ff='I',track=0,weight=0,scale=1.7,stroke=0):
    pad=int(max(5,h*.071))
    p=Plate(w+2*pad,h+2*pad,min(scale,3810/(w+2*pad)))
    p.text(s,pad,pad,h,ff,w=w,track=track,weight=weight,stroke=stroke)
    p.write(key)
def postname():
    # One continuous "Post" monogram with a comet-shaped return stroke.
    p=Plate(1140,564,2.8)
    p.saved(32,36)
    taper(p,[(3,284),(119,178),(222,0),(407,7),(612,16),(491,274),(222,199)],
          [2,7,18,13,61,112,2])
    taper(p,[(341,19),(218,87),(241,499),(53,425),(12,404),(82,308),(231,354),(523,431),(834,533),(1052,341)],
          [1,133,118,14,9,4,8,26,73,3])
    p.circ(60,406,20)
    p.saved(498,161,0);p.c.skew(-.315,0)
    p.text('ost',0,-42,216,'R',w=494,track=-49,weight=21)
    p.restore()
    taper(p,[(847,159),(938,135),(1041,182),(1065,86)],[14,31,22,1])
    taper(p,[(905,319),(957,308),(1027,258),(1062,235)],[17,32,10,1])
    p.path(star(1012,63,48,61));p.restore();p.write('post')
    p=Plate(1810,637,1.95)
    # Irregular stencil, supported by wide ink traps at the two terminals.
    p.text('MAGICAL',17,30,568,'X',w=1754,track=-31)
    p.saved(30,557,-9)
    for j in range(3):p.rect(-100,j*15,2100,6,erase=True)
    p.restore()
    p.path(star(770,297,83,141),erase=True)
    p.write('stencil')
    p=Plate(1864,510,1.95)
    p.text('magical,',10,16,399,'E',w=1738,track=-59)
    taper(p,[(19,395),(446,141),(1444,655),(1846,186)],[2,4,80,1])
    p.path(star(1772,105,74,87))
    p.write('magic')
    p=Plate(1990,508,1.8)
    p.text('world',95,11,409,'I',w=1800,track=-41,weight=12)
    taper(p,[(1,302),(490,700),(1787,237),(1943,413),(2031,516),(1691,462),(1499,374)],
        [2,52,8,6,6,12,2])
    p.write('world')
    p=Plate(1488,438,2.45)
    p.text('70',8,14,384,'O',w=495,track=-20)
    p.text('000',611,14,384,'O',w=862,track=-14)
    p.path('M 567 263 C 556 313 541 338 489 354 C 549 359 565 369 535 433 C 604 368 610 351 567 263 Z')
    p.write('thanks')
    p=Plate(1650,326,2)
    p.text('GHOST',16,11,300,'B',w=1614,track=-40)
    for j in [3,5,19,21,23,41,43,47,48,57]:p.rect(0,j*5+3,1650,2,erase=True)
    p.write('soul')
    p=Plate(1650,395,2)
    p.text('FLAME',19,10,351,'X',w=1612,track=-38)
    for i in range(16):
        k=21+i*105
        p.poly([(k,427),(k+13,114-(i%4)*35),(k+20,399)],erase=True)
    p.write('torch')
def letters():
    # Plate captions with designed line length, weight and kerning.
    for a in [
     ('opening','Night Courier',1052,174,'I',-14),('jTitle','星を配る日',1088,185,'M',34,20),
     ('song','magical, very magical world',1340,118,'i',-9,17),
     ('very','very',730,353,'I',-30),('author','かめりあ',510,113,'M',36,23),
     ('record','CAMELLIA     /     MAGICAL, VERY MAGICAL WORLD',1090,38,'T',63),
     ('prologue','星を配る日     /     かめりあ',774,46,'J',83),
     ('air','PAR AVION',778,128,'a',67),('mail','AIR  MAIL',713,98,'X',130),
     ('exit','EXIT',1476,452,'X',-39),('outer',"This Earth's",1190,205,'I',-18),
     ('orbitWord','Atomosphere',1530,226,'E',-32),
     ('trail','フライト・レコーダー',635,55,'M',68,19),('arrival','到着',215,110,'J',26),
     ('sunday','The Midnight',1166,150,'i',-9,11),
     ('clearance','DELIVER BY FIRST LIGHT',706,50,'C',99),('flight','FLIGHT  01   //   02:42   >   03:21',864,35,'C',32),
     ('nightpost','夜間飛行',634,133,'M',67,16),('district','天文台前　星間郵便局',595,52,'M',74,23),
     ('light','Light',1148,508,'I',-63),('itup','it up',912,369,'I',-27),
     ('photon','一番星',422,124,'M',120,14),('first','THE FIRST STAR',996,82,'N',175,30),
     ('special','号外',347,197,'M',36,28),('newsword','Newspapers',1718,319,'B',-52),
     ('forMagicians','for magicians',1454,217,'i',-25,11),
     ('proof','60+3+10k',1264,230,'B',-48),('paperline','魔術師のための新聞',933,75,'J',115),
     ('letter','Letter',1190,296,'R',-29),('spina','SPIN',1401,513,'X',-26),
     ('eternal','Eternally',1410,313,'I',-26),('loop','RETURN TO SENDER',745,43,'T',105),
     ('sixty','60',570,403,'B',-31),('three','3',303,403,'B'),('ten','10k',770,403,'B',-32),
     ('snow','Snowmelt',1590,354,'I',-29),('nacre','Nacreous',1254,196,'i',-24,11),
     ('nacreJP','真珠母の雪解け',806,97,'M',33,17),('many','SEVENTY THOUSAND',1194,74,'T',163),
     ('dear','Dear listener,',1174,232,'i',-21,15),('grace','ありがとう',579,100,'M',150,18),
     ('mouth','GHOUL',1642,406,'X',-25),('hunger','食べられた手紙',729,86,'M',90,43),
     ('ghost','Ghost',1313,346,'i',-30,9),('phantom','残像',466,221,'M',54,17),
     ('gone','ADDRESS UNKNOWN',891,95,'D',44),('cancel','UNCLAIMED',825,144,'X',53),
     ('wall','WALL',1500,591,'X',-32),('sfire','Flamewall',1433,224,'I',-39),
     ('burn','消印',305,130,'M',18,26),('lion','LIONS',1452,417,'B',-36),
     ('king','The King',1234,306,'I',-24),('of','of',284,217,'i',-29,17),
     ('kingJP','百獣の王',612,108,'M',22,18),('kingLine','THE  KING  OF  LIONS',1100,95,'T',63),
     ('frozen','Crystallized',1854,369,'i',-35,16),('crystal','結晶',682,318,'M',15,25),
     ('glass','LIGHT THROUGH A LETTER',960,57,'N',140,20),
     ('second','REPRISE',972,121,'X',38),('back','もう一度、空へ',878,122,'M',21,18),
     ('error','Dyscontrolled',1700,241,'a',-56),('galaxy','Galaxy',1530,431,'I',-31),
     ('galaxyJP','銀河へ',536,112,'M',121,20),('destination','POSTAGE PAID',720,89,'D',93),
     ('receipt','DELIVERED',691,132,'X',33),('station','星間郵便',594,134,'J',170),
     ('postno','195',495,219,'O',-39),('day','EARTH    TO    ORBIT',828,66,'T',87),
     ('toyou','For you.',1035,270,'I',-21),('spaced','M A G I C A L ,    V E R Y    M A G I C A L    W O R L D',1601,39,'T',47),
    ]:line(*a)
    for i in range(12):line('no'+str(i),str(i+1).zfill(2),256,202,'O',-15)
    for i in range(10):line('d'+str(i),str(i),120,211,'X')
    for i,s in enumerate(["EXIT THIS EARTH'S ATOMOSPHERE","LIGHT IT UP","NEWSPAPERS FOR MAGICIANS","SPIN ETERNALLY","NACREOUS SNOWMELT","GHOUL","GHOST","FLAMEWALL","THE KING OF LIONS","CRYSTALLIZED","EXIT THIS EARTH'S ATOMOSPHERE","DYSCONTROLLED GALAXY"]):
        line('track'+str(i),s,min(1110,41*len(s)),46,'D',80)
    for i,s in enumerate(['飛行','点灯','号外','回転','融雪','飢餓','幽霊','炎壁','獅子','結晶','帰還','銀河']):
        line('jp'+str(i),s,221,103,'M',41,31)

def pict(p,i,x,y,d,erase=False):
    opts=dict(erase=erase);p.saved(x,y,0,d/100)
    def pl(points,w=0):p.poly(points,w,**opts)
    def st(a,b,r,h=None):p.path(star(a,b,r,h),**opts)
    def dr(a,b,r,w=0):p.circ(a,b,r,w,**opts)
    def ln(a,b,c,d,w=3):p.line(a,b,c,d,w,**opts)
    def ellipse(x,y,d,h,w=0):p.ellipse(x,y,d,h,w,**opts)
    if i in (0,10):
        p.saved(0,0,-18 if i==0 else 18)
        dr(0,0,32,3.7)
        ellipse(0,0,52,13,3)
        st(3,-5,16,25)
        dr(-45,-6,5);dr(41,-32,4.1);p.restore()
    if i==1:
        st(0,0,36,50);dr(0,0,32,2.4)
        for j in range(8):
            a=pi*j/4;ln(36*cos(a),36*sin(a),47*cos(a),47*sin(a))
    if i==2:
        p.rect(-42,-33,84,66,3.6,**opts);pl([(-42,-32),(0,4),(42,-32)],4)
        pl([(-40,31),(-11,-5)],3);pl([(40,31),(11,-5)],3);st(0,7,12)
    if i==3:
        for j in range(7):
            p.saved(0,0,j*360/7)
            p.path('M 7 0 Q 40 -4 20 -42 Q 52 -5 7 0 Z',**opts)
            p.restore()
        dr(0,0,6)
    if i==4:
        for j in range(6):
            p.saved(0,0,j*60)
            ln(0,0,0,-46);pl([(-13,-32),(0,-23),(13,-32)],3.3);p.restore()
        dr(0,0,12,3.3)
    if i==5:
        for j in range(4):
            x=-37+19*j
            pl([(x,-24),(x+9,3),(x+17,-24)])
            pl([(x,24),(x+9,-3),(x+17,24)])
        ellipse(0,0,47,34,3)
    if i==6:
        p.path('M -37 30 L -37 0 C -37 -62 37 -62 37 0 L 37 30 L 17 18 L 0 36 L -17 18 Z',3.5,**opts)
        ellipse(-11,-4,5,11);ellipse(11,-4,5,11)
    if i==7:
        p.path('M -2 47 Q -45 40 -23 -15 Q -17 2 -14 -1 Q 7 -27 5 -49 Q 63 22 7 47 Q 23 18 4 -4 Q 5 6 -2 47 Z',**opts)
    if i==8:
        pl([(-44,-24),(-17,5),(0,-39),(17,5),(44,-24),(33,26),(-33,26)])
        ln(-32,35,32,35,4.5)
        for j in (-1,0,1):dr(45*j,-31 if j else -45,4)
    if i==9:
        pl([(-44,-13),(-24,-34),(24,-34),(44,-13),(0,41),(-44,-13)],3.5)
        ln(-44,-13,44,-13);pl([(-24,-34),(-14,-13),(0,40),(14,-13),(24,-34)],3)
        pl([(-15,-13),(0,-33),(15,-13)],3)
    if i==11:
        st(0,0,39,49);st(34,-25,9,14);st(-34,25,9,14);ellipse(0,0,47,15,2.5)
    p.restore()
def marks():
    for i in range(12):
        p=Plate(112,112,3);pict(p,i,56,56,104);p.write('mark'+str(i))
    p=Plate(128,128,4);p.path(star(64,64,63,63,.175));p.write('star')
    p=Plate(490,262,3)
    p.path('M 2 168 L 175 143 L 62 6 Q 218 56 270 87 L 300 115 L 347 91 Q 416 43 486 66 L 437 83 Q 422 130 314 157 L 199 254 L 213 168 L 39 242 L 137 174 Z')
    p.poly([(74,11),(216,162),(303,115),(364,110),(305,124),(217,168),(297,162),(211,173),(197,152),(137,155),(175,143)],erase=True)
    p.circ(420,73,5,erase=True);p.write('swift')
    for i,s in enumerate(('NIGHT COURIER       *       EARTH  /  ORBIT       *       POSTAGE PAID       *       ',
                   "SERVICE PAR AVION     +     MAGICAL, VERY MAGICAL WORLD     +     CAMELLIA     +     ",
                   "NEWS  *  60+3+10K  *  LIMITED EDITION  *  THE MIDNIGHT POST  *  THANK YOU  *  ",
                   'SPIN   /   ETERNALLY   O   NIGHT   /   COURIER   O   195 BPM   O   ',
                   'THANK YOU    +    70,000    +    NACREOUS SNOWMELT    +    70,000    +    ',
                   'LOST    +    ADDRESS UNKNOWN    +    RETURN TO SENDER    +    UNCLAIMED    +    ',
                   'LIONS    /    POSTMARK    /    ONE GOLD CROWN    /    REGISTERED    /    ',
                   'DYSCONTROLLED GALAXY   +   EXPRESS DELIVERY   +   AT THE END OF THE NIGHT   +   ')):
        p=Plate(614,614,2)
        p.radial(s,307,307,257,-pi/2,pi*1.5,22,'T',True,6)
        for r,w in [(296,3.5),(285,1.6),(232,1.9),(224,4.2)]:p.circ(307,307,r,w)
        for j in range(128):
            a=pi*j/64;d=214 if j%8 else 205;p.line(*polar(307,307,d,a),*polar(307,307,219,a),1.7)
        p.write('seal'+str(i))
    p=Plate(970,462,2)
    for i in range(4):
        p.poly([(j,i*37+154+39*sin(j*.016)) for j in range(20,946,3)],3.5)
    p.write('sines')
    p=Plate(1500,1500,1.7)
    for j in range(220):
        a=tau*j/220;lo=674 if j%5 else 631
        p.line(*polar(750,750,lo,a),*polar(750,750,744,a),2.4 if j%5 else 5)
        if j%10==0:
            p.saved(*polar(750,750,594,a),math.degrees(a)+90)
            p.text(str(j).zfill(3),0,-13,27,'C',align=.5);p.restore()
    p.circ(750,750,557,2);p.circ(750,750,725,3);p.write('dial')
    p=Plate(1490,370,2)
    for j in range(8):
        p.saved(87+j*188,190)
        p.rect(-81,-142,162,284,3)
        p.circ(0,-57,68,3);pict(p,(9+j)%12,0,-57,93)
        p.line(-81,36,81,36,3);p.text(str(j+5).zfill(2),0,51,76,'X',align=.5,track=27)
        p.restore()
    p.write('orbit')
    p=Plate(502,116,3)
    for j in range(90):
        d=((j*6397+117)%348)%6
        p.rect(2+j*5.55,4,1.7 if d<4 else 3.8,82 if j%9 else 105)
    p.text('195    162   201   1170',267,91,21,'C',w=301,align=.5)
    p.write('code')
    p=Plate(1400,90,1.8)
    for j in range(20):p.poly([(-42+j*72,5),(2+j*72,5),(44+j*72,85),(0+j*72,85)])
    p.write('stripes')
    p=Plate(1212,150,2)
    for j in range(180):
        x=j*6.74+3
        p.rect(x,25,1.75,25 if j%10 else 69)
        if j%10==0:p.text(str(j).zfill(3),x+7,73,17,'C')
    p.line(2,22,1210,22,1.6);p.line(2,108,1210,108,1.6);p.write('measure')
    for j,(w,h,nx,ny) in enumerate([(1014,1296,18,23),(1428,891,32,20),(1256,1256,27,27),(1552,332,37,8)]):
        p=Plate(w,h,2)
        p.rect(0,0,w,h)
        for k in range(nx):
            for y in (0,h):p.circ((k+.5)*w/nx,y,w/nx*.301,erase=True)
        for k in range(ny):
            for x in (0,w):p.circ(x,(k+.5)*h/ny,h/ny*.301,erase=True)
        p.write('tooth'+str(j))
    # Thin, static lines printed on the paper. Dynamic details and type
    # travel independently, at separate lags.
    p=Plate(1752,185,1.75)
    for i in range(12):
        x=2+i*146
        p.rect(x,2,140,178,2);pict(p,i,x+70,70,92)
        p.line(x,130,x+140,130,2)
        p.text('%02d   %s'%(i+1,['AIR','LUX','VOL','RPM','ICE','BTE','NEG','HOT','REX','GEM','AIR','SKY'][i]),x+70,144,19,'C',align=.5)
    p.write('belt')
    p=Plate(756,122,2)
    p.text('NIGHT COURIER     /     EXTRA SERVICE',1,0,22,'T',w=746,track=127)
    p.line(1,34,748,34,2)
    p.text('195 BPM     44.1 kHz     02:42.00 – 03:21.00      30p',2,48,18,'C',w=744)
    p.text('EARTH OBSERVATORY    ——    CELESTIAL LETTER DIVISION',2,84,19,'D',w=743,track=77)
    p.write('colophon')
    p=Plate(480,210,2.3)
    p.rect(4,5,472,200,7,r=8);p.rect(17,18,446,174,2)
    p.text('BY  AIR  MAIL',240,32,64,'a',align=.5,w=395)
    p.text('PAR    AVION',240,111,58,'a',align=.5,w=357)
    p.write('airtag')

def journal():
    p=Plate(1680,1080,2)
    # All newspaper columns are original text for the letter flight.
    p.rect(18,18,1644,1044,3.7);p.rect(32,32,1616,1016,1.8)
    p.text('夜間郵便局',70,57,34,'M',w=243,track=48,weight=14)
    p.text('THE  MIDNIGHT  POST',840,50,39,'T',w=616,track=132,align=.5)
    p.text('EXTRA   /   NO. 03     +     195',1605,61,24,'C',w=367,align=1)
    for y in (108,115,405,413,470,987):p.line(49,y,1630,y,1.9 if y in (108,413) else 3.6)
    p.text('Newspapers',843,129,255,'B',w=1540,track=-42,align=.5)
    p.text('MAGICAL, VERY MAGICAL WORLD',66,429,26,'T',track=93)
    p.text('THANKS TO YOU',845,429,26,'i',align=.5,weight=18)
    p.text('A   NIGHT   FLIGHT    /   CAMELLIA',1607,431,23,'C',align=1)
    p.text('for magicians',61,488,153,'i',w=925,track=-21,weight=12)
    p.rect(1032,487,585,475,3);p.rect(1043,498,563,453,1.5)
    p.line(61,651,992,651,3)
    pieces=[
      ('A letter at dusk',["Before the last train, an envelope","was placed beside the clock in the","city observatory. It had no name","on the front. Inside it, a small","paper bird was waiting to fly.","The ink was still a little warm.","In a minute it would be a star."]),
      ('The last delivery',["Every window facing east was lit","by the time the messenger rose.","A line of red paper lay behind it.","Far below, the press continued","to turn, printing the pale image","of a sky on the back of a letter.","We could see both at once."]),
      ('Across the sky',["At the very edge of the air a new","address appeared in gold. It was","the name of each listener. Some","read it in the light of a crystal.","Others found it in the snow. We","have brought your letter back.","Please write again tomorrow."])]
    for j,(title,body) in enumerate(pieces):
        x=61+j*315
        p.text(title,x,683,34,'I',w=289)
        if j:p.line(x-13,671,x-13,970,1.6)
        for i,s in enumerate(body):p.text(s,x,739+31*i,18,'R',w=289 if i!=6 else 250,weight=6)
    p.text('星を配る日    /    かめりあ',60,1004,27,'J',w=442)
    p.text('NIGHT   COURIER        +        REGISTERED    AIR    MAIL        +        162  /  201',1611,1006,24,'T',w=1021,align=1)
    p.write('journal')
    p=Plate(1890,1050,1.8)
    p.rect(5,5,1880,1040,6)
    p.rect(22,22,1846,1005,2)
    p.line(916,110,916,974,2.1)
    for j in range(4):
        y=465+j*143
        p.line(1000,y,1776,y,3);p.line(1077,y+9,1774,y+9,1)
    p.text('POST CARD',981,88,87,'R',w=477,track=137,weight=17)
    p.text('CARTE  POSTALE',982,204,27,'L',w=417,track=212)
    p.text('TO  THE  LAST  WINDOW',997,390,37,'C',w=484)
    p.text('POSTE RESTANTE     +     03:21     /     195 BPM',1002,965,21,'T',w=747,track=79)
    p.text('FROM THE OBSERVATORY',67,949,36,'I',w=716)
    p.write('card')
    p=Plate(1168,1168,1.75)
    for i in range(12):
        p.saved(584,584,i*30)
        p.path('M 0 -572 C 208 -481 84 -202 0 -10 C -59 -112 -86 -400 0 -572 Z',3.2)
        for j in range(5):
            p.path('M 0 -515 Q '+str(93-14*j)+' -301 0 -66',1.9)
        p.restore()
    p.write('rosette')
    p=Plate(1260,1260,1.5)
    for n in range(1,20):
        pts=[]
        for j in range(1200):
            a=tau*j/1200;r=275+12*n+91*cos(11*a+n*.19)+14*sin(27*a+n*.27)
            pts.append(polar(630,630,r,a))
        p.poly(pts,1.68,True)
    p.write('guilloche')
    p=Plate(1260,1260,1.65)
    for j in range(6):
        p.saved(630,630,j*60)
        p.poly([(0,0),(-16,-537),(0,-598),(16,-537)],0)
        for k,y in enumerate([130,207,313,394,475]):
            for a in (-1,1):
                h=127 if k<4 else 60
                p.saved(0,-y,54*a)
                p.poly([(0,23),(15,-33),(0,-h),(-19,-33)])
                if k<4:
                    p.poly([(-12,-70),(-48,-106),(-8,-86)])
                    p.poly([(12,-70),(48,-106),(8,-86)])
                p.restore()
        p.restore()
    p.path(star(630,630,75,75),erase=True);p.write('flake')
    p=Plate(1890,470,1.9)
    for j in range(13):
        x=10+144*j;h=384+44*cos(j*2.4)
        p.path('M %s 5 Q %s 100 %s %s Q %s 85 %s 5 Z'%(x,x+55,x+84,h,x+98,x+142))
    p.write('canines')
    p=Plate(1400,400,2)
    for j in range(7):
        for i in range(2):
            x=23+j*198;y=i*199+7;p.rect(x,y,171,177,3)
            pict(p,(i*7+j)%12,x+85,y+76,110);p.text('NC %03d'%(i*7+j),x+85,y+144,18,'C',align=.5)
    p.write('glyphs')
    p=Plate(742,698,2)
    for n in range(18):
        y=11+n*38
        p.rect(55+(n%4)*21,y,667-(n%4)*21,2)
        p.text('%03d'%(155+17*n),7,y,19,'C')
        for i in range(17):
            if (i*7+n*31)%11<4:p.rect(33+i*38,y,12,15)
    p.write('matrix')
if __name__=='__main__':
    postname();letters();marks();journal()
    print(len(list(OUT.glob('*.png'))),'ink plates')
