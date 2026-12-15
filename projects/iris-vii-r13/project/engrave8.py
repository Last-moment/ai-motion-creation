"""Engraver's type and path masters for the moving astrolabe.
Only needed to edit lettering or the stamps. Packaged masks are ready.
"""
from printshop import Plate, OUT, pi, cos, sin
def plot():
    d=OUT/'leo';d.mkdir(exist_ok=True)
    def cut(s,f,n,a=0,w=0):
        p=Plate(a+4,48,4)
        p.text(s,(a+4)/2,3,42,f,w=a,align=.5,track=109,weight=w)
        p.write('leo/'+n)
    for i in range(10):cut(str(i),'C','n'+str(i),27,12)
    for name,s,f,w in [
        ('leo','LEO','O',117),('route','REGULUS','T',278),('mail','PAR AVION','T',334),
        ('west','ALPHA  /  LEONIS','c',545),('east','BETA  /  LEONIS','c',515),
        ('ra','R.A.','C',153),('dec','DEC.','C',147),('reg','IX','R',64),
        ('escort','星 の 使 い','J',269),('air','空  郵','J',149),
        ('press','IRIS    /    CELESTIAL    POST','C',973),('soar','IN FLIGHT','T',338),
        ('marked','SEALED','T',238),('seal','SOLAR   POST','T',436),
        ('alpha','α','a',52),('cat','獅','J',42),('wing','翅','J',42),
        ('star','星','J',42),('post','印','J',42),('mm','MM  /  IX','C',346),
        ('path','VIA   REGULUS','L',442),('arc','ECLIPTIC','C',298),
        ('paper','折  鶴','J',158),('watch','ROYAL   MAIL','T',438)]:
        cut(s,f,name,w,9 if f in 'cTL'else 0)
    # A coronet with an angular leonine mask in the negative space.
    for kind in ('regent','letter','flight','sun'):
        p=Plate(156,156,5)
        line=lambda pts,st=4:p.poly(pts,w=st,close=False,rounded=True)
        if kind=='regent':
            line([(30,68),(19,29),(54,47),(78,14),(102,47),(137,29),(126,68),(30,68)],5.5)
            for X,Y in [(19,29),(78,14),(137,29)]:p.circ(X,Y,5.8)
            line([(35,78),(121,78)])
            line([(35,86),(49,121),(78,144),(107,121),(121,86)])
            for k in [-1,1]:
                line([(78+25*k,86),(78+14*k,94),(78+9*k,107)],5)
                line([(78+34*k,94),(78+15*k,97)])
                line([(78+32*k,112),(78+16*k,119),(78,114)])
            p.poly([(68,105),(88,105),(78,115)])
        elif kind=='letter':
            p.rect(10,32,136,92,5,7);line([(12,40),(78,87),(144,40)],5)
            for k in (-1,1):line([(78+k*66,118),(78+k*26,75)])
            p.circ(78,85,17,3);p.circ(78,85,10)
        elif kind=='flight':
            line([(8,80),(27,62),(51,98),(66,16),(88,75),(139,29),(106,92),(150,76),(87,136),(51,98),(27,76),(8,80)],5.8)
            line([(51,98),(88,75),(106,92),(87,136),(86,92),(51,98)],4)
        else:
            p.circ(78,78,43,4)
            for j in range(12):
                a=pi*j/6
                line([(78+R*cos(a),78+R*sin(a))for R in (49,(72 if j%3==0 else 61))],5)
            p.path('M78 37 Q82 72 115 78 Q82 82 78 117 Q74 82 41 78 Q74 72 78 37 Z')
        p.write('leo/'+kind)
    for k in ('az','cw','face'):
        p=Plate(700,700,2)
        for i in range(150):
            if k=='az' and (i%25 in (0,1,23,24) or (i*7)%47<4):continue
            if k=='cw' and i%15 in (1,2):continue
            if k=='face' and i%30>20:continue
            a=pi*i/75
            r=341 if k=='face' else 334
            def P(d):return (350+d*cos(a),350+d*sin(a))
            p.line(*P(r),*P(r-(20 if i%5==0 else 7)),3.0 if i%5==0 else 2.1)
            if i%10==0:p.circ(*P(304),4.2)
        if k!='face':
            p.circ(350,350,339,1.82);p.circ(350,350,294,1.57)
        if k=='cw':p.radial('REGULUS       *       IRIS     /     IX       *       REGULUS       *       IRIS     /     IX       *    ',350,350,270,0,354,h=19,ff='T',weight=12)
        p.write('leo/'+k)
if __name__=='__main__':plot()
