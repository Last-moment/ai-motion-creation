"""Local optical dates, not onset triggers.
The lens and edge map approach a moving drawing with different memories.
Per-shot named optics retain the scene cut and the adjacent negative.
"""
import math,os
from emulsion import sat,step,progress,expose,body,add_event,TAIL
from functools import lru_cache
OVERTONE=float(os.environ.get('IRIS_SPECTRUM','1'))
# Lens start → incoming, exiting, course across stock, travel, following.
# The glint is a reflection, rays and colour drag are slower reservoirs.
LENS={
   5:('skate','drop',155,-38,.453),67:('cast','bolt',-107,52,.624),
   142:('release','drop',244,-122,.413),169:('pickup','cast',164,97,.447),
   218:('knife','cast',386,-154,.418),301:('bolt','skate',-277,107,.353),
   339:('carry','release',448,136,.259),389:('slip','knife',-221,18,.573),
   449:('pickup','draw',-216,290,.456),561:('cast','pickup',213,-164,.742),
   633:('draw','knife',553,-166,.415),675:('bolt','skate',-351,104,.443),
   746:('cast','lift',264,-214,.365),810:('thrust','drop',575,-301,.524),
   885:('beam','pickup',-370,79,.72),906:('slip','cast',279,177,.622),
   972:('bolt','draw',-335,116,.418),1046:('thrust','skate',541,-286,.316),
   1126:('lift','drop',-126,61,.72)}
def lens(t,gate,dials):
    a,b,c,d,m,x,y,rx,ry,A,B,C,D=gate
    i,o,dx,dy,k=LENS[a]
    if CLEAN:
        new=LENS_PASS[a]
        if new is None:return None
        b,c,d,x,y,g,h,l=new
        A*=g;B*=h;C*=h;D*=l
        a={67:73,449:458,633:643,746:752,810:815,972:976,1046:1053}.get(a,a)
    if t<a-2.5 or t>d+5:return None
    glint=expose(t+.84,a,b-.77,b+.61,c+.61*(d-c),i,'drop',1.48,2.6,.085)
    cast=expose(t,a,b,c,d,i,o,2.14,2.6,.134)
    ray=expose(t-.84,a,b-.1,c+.8,d,'beam',o,2.,3.,.193)
    bleed=expose(t-1.71,a,b,c+.84,d,'lift',o,1.6,3.26,.248)
    if max(glint,cast,ray,bleed)<.00045:return None
    import passage
    if passage.FX and gate[0]==633:
        # A step in the camera meter must not send this stain backwards.
        # Colour leads the refracting edge. Resolve the fine type before the cut.
        cast=expose(t+.55,642.92,646.48,647.15,652.3,'thrust','pickup',1.15,1.67,.052)
        ray=expose(t,643.5,647.77,648.26,652.5,'beam','draw',1.65,2.35,.13)
        bleed=expose(t,644.65,649.10,649.57,653.23,'lift','draw',1.65,1.93,.162)
    X,Y,V,U,_=body(t-1.47)
    u=(t-a+2)/(d-a+6)
    z=progress(u,('beam','carry','thrust','knife')[m])
    base=.474 if m in (0,3) else .491
    tx=x+(X-x)*k+(z-base)*dx
    ty=y+(Y-y)*k+(z-base)*dy
    if passage.FX and gate[0]==633:
        import feather4
        tx,ty=feather4.throat_xy(t)
    rx*=.89+.246*progress(u,'draw')
    ry*=.83+.253*progress(u,'cast')
    light=(A*dials['chroma']*cast*1.17,B*dials['rays']*ray*.933,
           C*dials['glint']*glint*1.23,D*dials['bleed']*bleed*1.21)
    return (tx,ty,rx,ry),light,(m,z,t,float(dials['lines']))
# An ink incident carries the effect mask with it until the end. This
# prevents a one-frame discontinuity in the mask at 448, 449 and 936.
# centre, radius, ellipticity, offset over the pass, following, entry, exit
MAP={
 20:(900,508,808,1.44,-257,52,.42,'thrust','draw'),
 55:(1050,517,711,1.22,343,-261,.39,'cast','bolt'),
 107:(988,538,690,1.15,539,-227,.533,'draw','release'),
 151:(1054,527,625,1.36,373,-168,.48,'bolt','lift'),
 185:(1193,502,772,1.19,-113,-414,.47,'slip','cast'),
 207:(1039,539,614,1.09,366,-136,.672,'skate','pickup'),
 231:(1039,543,828,1.57,527,-194,.47,'thrust','pickup'),
 263:(1228,637,678,1.25,-225,-72,.26,'draw','release'),
 310:(1129,525,998,1.42,-437,154,.393,'lift','bolt'),
 341:(872,568,794,1.41,-337,257,.656,'bolt','knife'),
 376:(1038,517,744,1.25,589,168,.52,'knife','skate'),
 428:(964,502,808,1.09,-688,93,.667,'pickup','cast'),
 447:(577,668,738,1.,227,-328,.258,'skate','pickup'),
 509:(999,526,808,1.18,-367,331,.564,'bolt','lift'),
 579:(1072,524,828,1.44,-317,-143,.47,'release','cast'),
 634:(997,529,811,1.21,163,-66,.663,'beam','draw'),
 661:(971,537,853,1.24,551,-155,.433,'thrust','cast'),
 727:(926,533,704,1.15,-274,136,.417,'bolt','drop'),
 744:(1004,548,883,1.53,397,-533,.539,'cast','knife'),
 789:(1035,585,807,1.18,463,-229,.635,'skate','bolt'),
 888:(1067,497,695,1.04,-273,74,.757,'draw','beam'),
 939:(845,554,971,1.3,-358,126,.52,'slip','cast'),
 1005:(1215,438,719,1.15,-525,35,.426,'knife','lift'),
 1050:(932,529,938,1.51,587,-226,.495,'cast','slip'),
 1117:(930,509,726,1.16,342,90,.583,'thrust','drop')}
SORT={
 90:('release','skate',358,-237),284:('knife','pickup',283,96),
 446:('pickup','cast',-159,375),659:('skate','knife',412,-133),
 809:('thrust','draw',156,-477),1048:('cast','slip',335,-241)}
def amount(t,a,b,c,d,sort=False):
    key=a
    a,b,c,d,w=window(t,a,b,c,d,sort)
    if not w:return 0.
    if sort:
        if reg.passage.FX and key==90 and t>90.52:return 0.
        i,o,*_=SORT[key]
        return w*expose(t,a,b,c,d,i,o,1.13,3.02 if CLEAN else 3.48,.132)
    if key==376 and reg.passage.FX and t>377.86:return 0.
    i,o=MAP[key][-2:]
    return w*expose(t,a,b,c,d,i,o,1.3 if CLEAN else 2.28,3.05 if CLEAN else 4.67,.088)
def ink(t,runs):
    # Resolve the dominant map independent of render ordering.
    src=max(runs,key=lambda v:amount(t,*v[:4])*v[5])
    a,b,c,d=src[:4]
    x,y,r,asp,dx,dy,k,i,o=MAP[a]
    if CLEAN and DATES[a]:
        source=a
        a,b,c,d,_,x,y,r=DATES[source]
        dx,dy=CONTOUR[source]
        if source==185:k=.29
        elif source==428:k=.33
    X,Y,V,U,E=body(t-1.1);P,Q,_,_,_=body(t-.14)
    u=(t-a+1.3)/(d+3.05-a+1.3) if CLEAN else (t-a+2.28)/(d+4.67-a+2.28)
    z=progress(u,i)
    Y2=y+(Y-y)*k
    X2=x+(X-x)*k
    adv=(progress(u,'carry')-.48)
    return (P,Q,float(t),float(src[7])),(X2+dx*adv,Y2+dy*(z-.488),r*(.845+.251*progress(u,'skate')),asp),z
def sorted_area(t):
    marks={90:98,284:293,446:459,659:673,809:826,1048:1058}
    a=min(marks,key=lambda s:abs((s+marks[s])/2-t))
    i,o,dx,dy=SORT[a]
    if CLEAN:
        at,b,c,d,w=window(t,a,0,0,marks[a],True)
        u=(t-at+1.13)/(d-at+4.15)
    else:u=(t-a+1.)/(marks[a]-a+4.)
    x,y,*_=body(t-1.13)
    return x+dx*(progress(u,i)-.55), y+dy*(progress(u,o)-.37)
# Narrow pass of a glass strip: the interference along the sloped rail is
# re-focused at its front edge. A late silver impression sits behind it.
# start end / bearing (image space) / width / strength / incoming law
PRISMS=(
 (35,49,-34,174,.64,'cast'),(156,175,-18,178,.53,'bolt'),
 (279,294,15,151,.73,'thrust'),(394,411,0,211,.57,'skate'),
 (420,438,172,193,.73,'carry'),(490,511,-58,354,.96,'thrust'),
 (549,573,26,224,.704,'knife'),(606,623,91,142,.474,'carry'),
 (702,721,-164,222,.467,'draw'),(765,795,-76,302,.647,'slip'),
 (816,823,-42,155,.243,'cast'),(900,909,-32,171,.378,'knife'),
 (917,943,33,323,.839,'beam'),(962,978,-59,286,.924,'thrust'),
 (1015,1036,-22,316,.74,'cast'),(1074,1097,-18,277,.524,'bolt'),
 (1111,1130,101,193,.531,'drop'))
def silver(t):
    for a,d,r,w,k,law in PRISMS:
        if a<t<d:
            u=(t-a)/(d-a)
            q=progress(u,law)
            c=math.cos(math.radians(r));s=math.sin(math.radians(r))
            reach=abs(c)*916+abs(s)*533
            amp=k*OVERTONE*step(u,.013,.182)*(1-step(u,.834,.997))
            x,y,v0,v1,_=body(t-1.24)
            # Align the shortest window to the carrier at the crossing.
            z=(2*q-1)*reach+.367*((x-960.)*c+(y-540.)*s)
            return (c,s,z,w),(amp,x,y,0. if a in (487,490) else .89)
    return (1.,0.,-2193.,312.),(0.,960.,540.,1.)
def relief(t):
    return max((expose(t,a,b,c,d,'knife','skate',1.,2.,.06)for a,b,c,d in
            ((205,208,212,217),(791,795,800,811),(1121,1125,1128,1134))),default=0.)*.776

# Second optical pass. Keys on this page name the original instrument
# (not its new start). Explicit new exposure dates, independent of score.
CLEAN=float(os.environ.get('IRIS_PLACES','1'))
# position by shot: first, strike, break, withdrawal, density, X,Y,reach and
# secondary key. A None is a rejected run, kept as a controlled alternative.
DATES={
20:(19,21.6,22.1,24,.827,1017,416,668),
55:(56,58,58.68,60,.923,903,532,717),
107:None,                        # Bend was deforming a rigid wing
151:(149,151,153.57,156,.93,931,665,563),
185:None,
207:(208.6,211.,212.66,214.,.44,591,535,493),
231:None,
263:None,
310:(309,311.45,312.2,314.6,.61,1053,568,741),
341:None,                        # Keep the rim circular through the transfer
376:(375,377.63,378,379.52,.754,622,627,537),
428:(430.38,432.31,433.12,434.7,.7,1377,515,572),
447:(453.3,455.72,456.53,458.88,.729,1058,515,595),
509:(509.2,511.02,512,513.91,.772,780,493,671),
579:(583.1,585.29,586.18,589.,.877,813,548,579),
634:(632.52,635.97,637.42,639.1,.78,808,562,631),
661:(658.15,660.32,661.,662.73,.626,531,414,535),
727:None,                        # Measured veins already provide the screen
744:(743.2,747.25,748.61,752.14,.924,693,534,714),
789:(790.34,793.02,793.66,795.12,.898,962,428,829),
888:None,                        # The gold eye needs no liquefaction
939:(937.23,940.12,941.2,943.02,1.,1019,586,714),
1005:(1006.14,1008.22,1009.38,1011.45,.779,899,529,596),
1050:(1053,1055.76,1057.31,1059.42,.617,651,562,695),
1117:(1120.07,1123.32,1124.88,1126.84,.842,967,540,646)}
# Brightness sort is clocked by the time the edge leaves a physical slot.
# Sorting the same note as the ink impression obscures both.
CUTS={90:(91.09,93.4,94.72,96.5,.93),284:(285.5,288.03,289.68,292.,1.0),
 446:(444.57,448.42,450.,452.57,.866),659:(661.,664.18,665.78,670.14,.974),
 809:None,1048:None}
# Reflected light is allowed to linger only where it remains informative.
# Key, hold, release, hot centre, individual chroma, flare and falloff.
LENS_PASS={
 5:(11,12,15,990,545,.82,1.,1.),
 67:(81,84,88,1009,463,.54,.67,.66),
 142:(155,157,162,1186,528,.59,.859,.916),
 169:(175.46,178.1,182,894,518,.731,.94,.861),
 218:(223.61,225,228.32,902,465,.816,.677,.945),
 301:(310.16,312.46,318,776,509,.668,.775,.748),
 339:None,
 389:(395.6,397,399.9,910,530,.816,.816,.937),
 449:(466.1,467.9,474,1004,524,.76,.938,.611),
 561:(570.1,573,578,1016,651,.794,1.,.655),
 633:(647.54,649.13,654.5,658,469,.961,.877,1.),
 675:(684.2,685.11,689.09,1217,456,.884,.829,.894),
 746:(757.34,758.14,762.95,1329,538,.799,.887,.919),
 810:None,
 885:None,
 906:(914.62,916.27,920.35,829,542,.87,.956,.797),
 972:(982.44,984.36,988.4,1092,527,.712,.86,.683),
 1046:(1060.59,1061.94,1067.46,872,538,.846,.865,.76)}
import registration2 as reg
if CLEAN and reg.FAULTS:
    DATES.update(reg.PIGMENT);CUTS.update(reg.TIMES)
    # The 189 scan, old 266 cutter and the sorter across the lion's eye
    # were inherited a second time in this table. This is the last pass.
    for n in (185,231,263):DATES[n]=None
    DATES[207]=(208.95,211.03,211.51,213.26,.421,539,576,471)
    DATES[1050]=(1055.6,1057.68,1058.09,1060.7,.459,634,772,397)
    CUTS[809]=None
if CLEAN:
    PRISMS=(
        (154,164,-13,136,.584,'bolt'),         # edge of beak
        (276,287,166,131,.662,'cast'),         # stock through platen
        (487,504,-23,182,.719,'thrust'),       # white bird into pearl
        (564,580,21,198,.636,'knife'),         # angled band
        (754,771,-72,268,.593,'lift'),         # wing shadow into wick
        (917,934,34,231,.837,'knife'),         # refraction between two faces
        (960,974,-43,177,.66,'bolt'),          # objective cross section
        (1107,1119,-21,157,.682,'draw'))       # tip of reel closes on cover
def window(t,a,b,c,d,sort=False):
    if not CLEAN:return a,b,c,d,1.
    q=(CUTS if sort else DATES).get(a)
    if q is None:return a,b,c,d,0.
    return q[:5]
# Staged charge transfer. These intervals leave room around the dry exposure.
CONTOUR={
  20:(-286,37),55:(320,-194),151:(253,-143),185:(-164,-456),207:(520,-83),
  231:(414,-148),263:(-463,148),310:(-288,245),376:(603,169),428:(-660,159),
  447:(349,-237),509:(-427,183),579:(-431,-111),634:(-135,133),661:(484,-146),
  744:(296,-462),789:(463,-331),939:(305,-174),1005:(-551,126),1050:(573,-142),
  1117:(-436,-201)}
