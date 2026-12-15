"""Original cuts for the films, dispatches, rack and gauge.
The news text and datelines below are fictional elements of the story.
No external newspaper clippings or images of a typeface are used.
"""
from copperplate import *
def bandstrip():
    p=Plate(2432,195,1.43)
    # Perforations, pin, edge bearing, six jobs of the press.
    for i in range(76):
        for side in (6,176):
            p.rect(i*32+3,side,24,13,0,2)
    for v in (23,28,166,171):
        p.rect(0,v,2433,1.75)
    for i in range(8):
        x=i*304
        p.line(x,29,x,167,3.6)
        p.text('0'+str(i+1),x+6,38,24,'C',w=38)
        p.text('+',x+14,127,20,'C')
        p.saved(x+157,97,22.5*i)
        for j in range(5):
            p.ellipse(0,0,57-j*5,57-j*10,2.37)
        p.path(star(0,0,33,59))
        p.restore()
        p.rect(x+241,42,47,106,1.78)
        for j in range(6):
            p.rect(x+246,48+16*j,17+24*((i+j)%3==0),5)
    save(p,'edge')
def dispatch():
    p=Plate(1680,1080,1.92)
    p.rect(13,14,1654,1052,3.4)
    p.rect(21,21,1638,1038,1.56)
    for pos,w in [(50,2),(55,2),(146,4),(154,1.78),(189,2),(970,2),(978,4)]:
        p.line(32,pos,1648,pos,w)
    p.text('IRIS       /       CITY     EDITION',65,30,12,'C',w=314)
    p.text('THE     FIRST      PRINT     OF      THE      DAY',684,30,12,'C',w=319)
    p.text('DELIVERY   BY   AIR     +     SEA',1303,30,12,'C',w=315)
    p.text('The Midnight Post',438,69,58,'B',w=804,track=-5)
    for x in [364,1316]:
        for r in (32,27,12):p.circ(x,101,r,2.7 if r==27 else 1.7)
        for j in range(8):
            p.line(*polar(x,101,14,tau*j/8),*polar(x,101,22,tau*j/8),3.17)
        p.cross(x,101,6,2.78)
    p.text('魔法使いの新聞',68,84,31,'M',w=230,weight=24)
    p.text('星 の 朝 刊',1405,84,33,'M',w=186,weight=27)
    p.text('MORNING     |     NO. 03      /       PATENT  FLYING  MACHINES      +      COLOUR   PLATES',58,164,16,'C',w=693)
    p.text('ILLUSTRATED   RECORD      ·       SPECIAL   POSTAGE       /       STAMP     ENCLOSED',903,164,16,'C',w=699)
    p.rect(400,201,931,752,3.3)
    p.rect(405,207,921,741,1.5)
    p.line(1347,204,1347,949,1.4);p.line(383,204,383,949,1.64)
    p.text('Newspapers',43,219,56,'B',w=319,track=-16)
    p.text('for magicians',44,286,54,'I',w=317,track=-12,weight=16)
    p.line(44,357,362,357,3.6);p.line(44,364,362,364,1.)
    p.text('Letters rise before dawn.',51,379,27,'i',w=303)
    p.text('A small report',1363,218,39,'B',w=262)
    p.text('from above',1365,265,38,'I',w=249)
    p.line(1364,326,1627,326,2.8)
    article="""Just before the first light, the rolling press by the river started up on its own. A sudden flight of swallows lifted the sheets from the open window. In the square, a child unfolded the sky. There was a globe of thin paper where the street lamps had been. Even the sea was drawn in ink. On the back of each sheet, in a corner the size of a grain of salt, a tiny hand had written an address. It was the address of the reader. The postmaster insisted on the weight of the light. We had no reason to doubt him. When the last parcel sailed by, every window in the city had turned blue.""".split()
    def column(x,y,w,rows,size,first):
        n=first
        for j in range(rows):
            s=[]
            while True:
                word=article[n%len(article)]
                if len(' '.join(s+[word]))>int(w/(size*.525)) and s:break
                n+=1;s.append(word)
                if word.endswith('.') and len(s)>=3:break
            s=' '.join(s)
            p.text(s,x,y+j*size*1.47,size,'R',w=min(w,size*len(s)*.592))
        return n
    m=column(49,425,303,21,15.92,0)
    column(1366,343,262,15,16.41,m)
    p.rect(1367,724,262,219,2.3)
    p.text('THE WEATHER',1385,742,21,'C',w=226)
    p.text('Variable starlight',1387,904,23,'I',w=222)
    p.circ(1498,832,54,1.71)
    p.path(star(1498,832,28,49));p.ellipse(1498,832,89,31,1.3)
    for x in (45,1416):
        for i in range(16):p.rect(x+13*i,995,7,35-12*(i%3==2))
    p.text('SPECIAL   THANKS       ·       60+3+10k       ·       LIMITED    ISSUE     /     A   RUN   OF   STARS',279,997,28,'C',w=1109)
    save(p,'newspaper')
def pressbits():
    p=Plate(1324,398,1.88)
    for x in [4,1318]:p.line(x,0,x,396,2.5)
    for y in [12,18,128,310,381,392]:p.line(15,y,1309,y,2.53)
    p.text('THE   FIRST   RUN   OF   THE   MORNING',34,39,56,'B',w=848)
    p.text('EXPRESS',939,44,47,'X',w=337,track=21)
    for i in range(23):
        x=34+56*i
        for j in range(3):p.circ(x,182+j*42,16,2.83 if (j+i)%3 else 0)
        p.text('%02d'%i,x-16,333,25,'C',w=32)
    save(p,'register')
    p=Plate(911,338,2.)
    for i in range(64):
        x=8+14.1*i
        p.line(x,0,x,196-(i%3)*32-24*sin(i/5.2),4.1 if i%3==1 else 8.3)
    p.line(7,247,898,247,2.)
    p.text('NEWSPAPERS    FOR    MAGICIANS   +   IRIS',18,272,45,'C',w=863)
    save(p,'perforator')
    p=Plate(1080,1080,1.8)
    for j in range(360):
        a=tau*j/360.
        r=514 if not j%10 else 531
        p.line(*polar(540,540,485 if not j%10 else 422 if not j%30 else 454,a),*polar(540,540,r,a),6 if j%10==0 else 2.4)
        if j%15==0:
            p.saved(*polar(540,540,390,a),j+90)
            p.text('%03d'%j,-30,-10,21,'C',w=60)
            p.restore()
    for j in [335,357,438,445,526]:p.circ(540,540,j,3.38 if j%2 else 1.64)
    for j in range(12):
        p.saved(540,540,j*30)
        p.path('M -22 -351 L 0 -294 L 22 -351 Z')
        p.rect(-4,-272,8,74)
        p.restore()
    save(p,'dial360')
def run():
    (OUT/'vii').mkdir(exist_ok=True)
    bandstrip();dispatch();pressbits()
if __name__=='__main__':run()
