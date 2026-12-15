"""New ruled instruments associated to the different stars and plants."""
from copperplate import *
def drawings():
    titles={
      'air':('ORBITS   /   HORIZON    .    EARTHSHINE    .    DAWN', 'BELOW THE SKY    /    01    .    WINDOW    /    ALTITUDE'),
      'light':('LIGHT POST    /    A RIBBON IN AIR    .    02', 'LUMINOUS FLUX   .   RAYS  +  THREADS    /    MORNING'),
      'ghost':('GHOST    /    MOON MOTH     .     HIND WING   /   07','NO ONE AT THIS ADDRESS    .    RETURN FLIGHT'),
      'king':('IX    /    REGULUS     .    LEO    .   COR LEONIS','THE    KING    OF    LIONS   /   STAR   ATLAS'),
      'seeds':('RING OF DRIFTING SEEDS    /    GALAXY    .    12','DYS  .  CONTROLLED   /   DISTANT    MAIL    /   STARLIGHT'),
      'post':('MAGICAL,  VERY   MAGICAL   WORLD       .       IRIS', 'TWELVE   IMPRESSIONS      /     CAMELLIA     .    IRIS')
    }
    for i,(n,caption) in enumerate(titles.items()):
        p=Plate(1200,1200,1.64);X=Y=600
        u=7+i
        spokes=[96,72,47,120,156,108][i];F=2.65+.096*i
        for j in range(2):
            start=pi*j+.12
            p.radial(caption[j],X,Y,515,start,start+F,18.5,'C',True,6)
            orbit(p,X,Y,489,489,start,start+F,1.93)
            p.circ(*polar(X,Y,514,start-.054),9.5,2.)
        for r in [579,565,467]:p.circ(X,Y,r,1.42)
        for j in range(spokes):
            a=tau*j/spokes
            p.line(*polar(X,Y,564,a),*polar(X,Y,531+(j%4)*6,a),3.34 if j%4==0 else 1.62)
            if j%6==0:
                z=polar(X,Y,444,a)
                if i in (3,5):p.path(star(*z,12,17))
                else:p.circ(*z,8.4,1.91)
        if i==0:
            for j in range(21):
                p.ellipse(X,Y,394,394*(j+1)/21,1.38)
            p.poly([polar(X,Y,383,k*tau/5-pi/2)for k in range(5)],2.1,True)
            for j in (0,1):p.line(41,594+j*17,1157,594+j*17,1.6)
        elif i==1:
            for j in range(19):
                p.saved(X,Y,j*180/19)
                p.ellipse(0,0,71,402,2.12)
                p.restore()
        elif i==2:
            for j in range(2):
                p.saved(X,Y,j*180+20)
                for k in range(12):p.ellipse(0,-183,152-k*7,229-k*13,1.46)
                p.restore()
        elif i==3:
            for j in range(12):
                p.saved(X,Y,j*30)
                p.path('M -76 -385 Q 0 -269 76 -385 Q 59 -216 0 -196 Q -59 -216 -76 -385',1.7)
                p.path(star(0,-372,27,41))
                p.restore()
        elif i==4:
            for j in range(32):
                p.poly([polar(X,Y,144+264*f,tau*(j/32.+.25*f**1.12))for f in np.linspace(0,1,86)],1.72)
        elif i==5:
            for j in range(24):
                p.saved(X,Y,j*15)
                p.rect(-7,-433,14,86,1.7)
                p.circ(0,-312,11)
                p.restore()
        save(p,'sky_'+n)
if __name__=='__main__':drawings()
