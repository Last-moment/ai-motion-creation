"""IRIS VII. Copper drawings, written as paths at plate resolution.
Neither a previous layout nor a raster proof is needed to rebuild the ink.
The imported font outlines are used for these exact words only."""
from printshop import *
from typesetter import taper,line
from random import Random
FONTS.update({'Gill':'GILLUBCD.TTF','ty':'GOTHICB.TTF','cu':'GARAMDI.TTF','dz':'FRAMDCN.TTF','it':'BOD_I.TTF','bo':'BOD_BI.TTF','times':'timesi.ttf','bold':'ariblk.ttf','font':'GOTHIC.TTF','script':'BOD_PSTC.TTF'})
def save(p,k):
    p.write('vii/'+k)
    if k in ('nacre','melt','iris','thank','mwm'):
        import cv2
        a=p.s.makeImageSnapshot().toarray()[:,:,3].copy()
        rad=round(8.3*p.d)
        b=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rad+1,2*rad+1)))
        Image.fromarray(b).save(OUT/('vii/'+k+'_cut.png'),compress_level=3)
def ch(k,s,w,h,f='C',tr=0,wt=0,st=0,d=1.92):
    line('vii/'+k,s,w,h,f,tr,wt,d,st)
def sweep(p,c,w):
    # Pressure at the two tips is nearly zero.
    taper(p,[tuple(c[i:i+2]) for i in range(0,len(c),2)],w)
def orbit(p,x,y,r,s,f,g,w=1.,n=128):
    p.poly([(x+r*cos(t),y+s*sin(t))for t in np.linspace(f,g,n)],w)
def boxtext(p,s,x,y,w,h,f='C',tr=0):
    p.text(s,x,y,h,f,w=w,track=tr)
def queen():
    # The hairline joining N and a travels past the last s. The small
    # cross is engraved into an exposed terminal instead of on the margin.
    p=Plate(1460,428,2.37)
    p.text('N',43,69,287,'bo',w=368,weight=10)
    p.text('acreous',409,143,215,'it',w=967,track=10,weight=22)
    sweep(p,[0,379,190,384,334,357,406,232,529,18,919,74,1162,26],[0,1.4,27,15,6.2,1.8,0])
    sweep(p,[1097,356,1251,391,1403,335,1413,243],[.4,1.3,13,.1])
    p.path(star(1394,183,36,52));p.path(star(524,85,14,17))
    p.rect(34,113,397,3.21,erase=True)
    p.line(163,370,1083,370,1.8)
    save(p,'nacre')
    p=Plate(1435,454,2.49)
    p.text('S',48,62,312,'R',w=211,weight=7)
    p.text('now',274,169,205,'i',w=469,track=8,weight=21)
    p.text('melt',764,79,293,'bo',w=604,track=4,weight=1)
    sweep(p,[24,411,196,443,368,364,432,243,552,16,1061,87,1346,23],[0,7,12,18,4,2,0])
    sweep(p,[712,365,902,492,1378,426,1409,238],[.2,2,18,.3])
    p.path(star(731,109,27,34));p.path(star(1388,177,21,37))
    p.rect(729,245,657,4.2,erase=True)
    save(p,'melt')
    ch('meltjp','真珠色の雪解け',1186,121,'M',171,14)
    ch('bulb','雪解',728,377,'M',124,0,4)
    ch('lumen','LUMINOUS   /   V.     THE MELTING POINT',1031,49,'T',83)
    ch('spec','V   ·   NACRE    /    70,000',720,62,'C',29)
    ch('ibis','一粒の光、七万の手紙。',855,73,'M',71,19)
    ch('thank','Thank you',1356,355,'I',-16,9)
    ch('credits','かめりあ',693,117,'M',152,19)
    ch('caption','星を配る日',830,148,'M',76,29)
    ch('mwm','magical, very magical world',1751,141,'bo',-13,5)
    ch('engraved','CAMELLIA     +     MAGICAL, VERY MAGICAL WORLD',1449,53,'T',74)
    ch('toyou','あなたへ。',622,131,'M',61,25)
    ch('postnote','DELIVERED    /    F. 12',834,72,'ty',75)
    ch('irisjp','虹 彩',649,305,'M',113,6)
    ch('twelve','XII    /    CELESTIAL POST    ·    DELIVERED',1156,51,'T',54)
def globe():
    p=Plate(1250,1250,1.8);R=Random(137)
    x=y=625
    for r,w in [(568,1.5),(561,2.2),(491,1.65),(469,1),(460,1.91),(435,1.4),(323,1.6)]:p.circ(x,y,r,w)
    for j in range(4):
        a=j*pi/2+.061
        orbit(p,x,y,507,507,a,a+1.41,1.27)
        p.radial(('NACRE  .  EX LIBRIS   /   07 00 00   /   FROZEN TYPE    ','PHASE   2   /    02 58  /   540  .  INSIDE A SHELL   ','V   /   WATER   .   COLLECTED MAIL     /    SNOWMELT    ','REFLECTING PORTS    .    CAMELLIA      /    LIGHT POST   ')[j],x,y,533,a,a+1.44,15.6,'C',True)
        p.saved(*polar(x,y,589,a),math.degrees(a))
        p.line(-26,0,14,0,2);p.cross(0,0,11,2);p.restore()
        for i in range(89):
            phi=a+1.426*i/88
            p.line(*polar(x,y,483,phi),*polar(x,y,449-(i%11==0)*28,phi),3.7 if i%11==0 else .982)
    for i in range(18):
        a=tau*i/18
        p.circ(*polar(x,y,396,a),17,1.3)
        p.circ(*polar(x,y,396,a),10,1.1)
        if i%3==1:p.path(star(*polar(x,y,396,a),14))
        else:p.cross(*polar(x,y,396,a),6,1.57)
    for i in range(3):
        p.line(*polar(x,y,299,i*tau/3-.5),*polar(x,y,299,(i+1)*tau/3-.5),1.29)
        p.circ(*polar(x,y,299,i*tau/3-.5),47,1.47)
    p.rect(111,625,1012,1.45)
    save(p,'bathymetry')
    p=Plate(1350,1350,1.86)
    # Outboard onion layers, curved radial etching. Two outside teeth of
    # the shell stay recognisable when the inside goes photographic.
    def nac(t,r,ox=0.,oy=0.):
        h=1.+.074*sin(t*9.+1.62*r)+.066*cos(3*t+3.5*r)+.031*sin(t*19.-r*4)
        th=t+.113*sin(r*5.+2*t)
        return (675+ox+r*520*h*cos(th),641+oy+r*518*h*sin(th)+r*r*74+104*(1-r))
    for j in range(98):
        u=j/97;f=.674+.334*u
        f+=.022*sin(tau*u)
        p.poly([nac(t,f,3.3*sin(t*6+f*28.),-6*cos(t*5+f*23.))for t in np.linspace(0,tau,370)],.69+1.45*(cos(17*u)**4))
    for k in range(201):
        if k%7==0:continue
        a=k*tau/201
        p.poly([nac(a+f*.1,f)for f in np.linspace(.313+.046*sin(13*a),.711,25)],.8+(k%23==1)*2.14)
    for j in range(8):
        p.poly([nac(t,.277+j*.011) for t in np.linspace(0,tau,144)],1.3)
    save(p,'shell')
def scorelines():
    p=Plate(1860,558,1.81);rng=Random(1451)
    for j in range(57):
        h=j/56.
        p.poly([(x,273+132*sin(4.44*x/1880.+.99*h)+43*sin(12*x/1671-2.6*h)+94*(h-.5)+12*h*sin(x/27)) for x in np.linspace(9,1851,191)],.92+(j%14==0)*2.7)
    for i in range(11):
        k=83+i*159;h=311+143*sin(k*.003813)
        p.line(k,52,k,h,1.66);p.circ(k,h,8,2)
        p.text('%02d'%i,k+8,53,17,'C',w=23)
        p.cross(k,52,6,2)
    save(p,'staves')
    p=Plate(1176,297,2.1)
    for k in range(56):
        x=8+k*21
        p.line(x,184,x,184+(76 if k%10==0 else 44 if k%5==0 else 17),2.5)
        if k%5==0:p.text('%03d'%(5*k),x+8,226,19,'C',w=49)
    for i in range(4):p.rect(7,131+11*i,1157,1.4)
    names=['WATER','ICE','NACRE','LIGHT']
    for j,k in enumerate(names):
        x=7+288*j
        p.rect(x,16,114,98,1.83)
        p.circ(x+57,65,42,1.48)
        for i in range(8):
            if j==0:p.ellipse(x+57,65,38,39*(i+1)/8,1.38)
            if j==1:p.line(x+57,65,*polar(x+57,65,41,tau*i/8),2.9)
            if j==2:p.ellipse(x+57+4*i,65,39-4*i,37,1.37)
            if j==3:p.saved(x+57,65,i*22.5);p.ellipse(0,0,10,42,1.47);p.restore()
        p.text(k,x+133,34,29,'T',w=131)
        p.text(('%02d'%j)+' / 04',x+133,79,16,'C',w=107)
    save(p,'watersteps')
def run():
    (OUT/'vii').mkdir(exist_ok=True)
    queen();globe();scorelines()
if __name__=='__main__':run()
