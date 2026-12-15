"""R5, Along the wing. Time is absolute 30 Hz. Distances and velocities are
measured on the design aperture. The nine discarded exposures remain in score
time so artwork, shutter integration and source audio have the same clock.
"""
from score import carry
from passage import xy
from nulls import attach, Link

# The ink lens and its window have a single physical centre, even during
# double exposure. Only one turn, away from the new centre, over 12 frames.
LENS=((0,61,702,135,-13),(5,487,664,43,-6),(9,596,642,16,-5),
      (13,673,615,26,-10),(16,779,573,47,-16),(19,937,527,57,-13),
      (22,1082,498,35,-6),(24,1131,491,15,-1),(26,1145,492,0,2.1),
      (30,1098,509,-21,4.9),(35,981,536,-18,3.4),(38,914,546,-34,3.6),
      (41,746,560,-74,6),(43,586,575,-77,8),(47,303,609,-64,9))

def aperture(t):
    return carry(t,((-4,118,0),(5,215,5),(10,248,10),(14,329,36),
                    (17,492,69),(20,705,55),(22,786,23),(25,808,0)))

FLIGHT=((90,-1127,1551,178,-87),(94,-392,1187,188,-93),
        (97,193,899,194,-96),(100,666,664,113,-55),
        (104,912,546,30,-15),(109,1019,493,17,-8.2),
        (112,1073,469,21,-8.4),(116,1197,426,41,-13),
        (121,1441,354,67,-18),(124,1700,286,109,-29),(128,2255,139,162,-43))
# Carry the glint out of the little drawing, up into the engraving.
import arc7
LENS=tuple(x for x in LENS if x[0]<30)+arc7.GLASS
DISTANCE=arc7.FAR
LIFT=arc7.NEAR
TRACKS={0:LENS,22:LENS,43:arc7.BLADE,97:FLIGHT,128:DISTANCE,153:LIFT}
GATES={22:(8,8,50,'f7e6ab',.41,.09,.22),43:(5,9,52,'ffe6ab',.63,.085,.33),
       153:(19,9,53,'ffd464',.64,.06,.23),265:(9,14,34,'fde3aa',.43,.079,.38)}
CURVES={
 22:((14,0,0),(17,.079,.042),(20,.243,.075),(22,.418,.102),
     (25,.763,.101),(28,.97,.032),(30,1,0)),
 43:arc7.EDGE,
 153:arc7.LIP,265:arc7.PAPER}

def inverse(a):
    l=Link(0.,0.,-a.r,1./a.s)
    return Link(*l.at(-a.x,-a.y),l.r,l.s)

# Fly diagonally across the bed of an optical printer. Camera and subject have
# independent tracks. Local coordinates are solved from the desired screen pin,
# so a deepening dolly cannot push the bird off the edge of the mask.
CARRIAGE=((657,159,-111,-5.8,3.3),(664,112,-82,-8,5.5),
          (669,70,-53,-10,7.5),(675,-26,9,-23,12),
          (680,-157,67,-25,10.4),(685,-261,106,-17,6),
          (690,-328,129,-10.,3.1),(696,-359,140,-2.25,.71),
          (703,-369,143,-2,.43),(714,-395,147,-3,.46),(725,-442,154,-5,1))
ROLL=((657,-7.3,.17),(669,-3.9,.48),(676,1.56,.914),(681,5.51,.60),
      (686,7.69,.37),(693,9.41,.159),(703,10.31,.039),(723,11.15,.065))
DOLLY=((657,.963,.003),(667,1.013,.006),(673,1.081,.019),
       (679,1.24,.029),(683,1.337,.019),(689,1.427,.010),
       (697,1.472,.0031),(708,1.493,.0014),(723,1.514,.0015))
def stage(t,depth=1.):
    dx,dy=xy(CARRIAGE,t)
    return attach(960,540,dx*depth,dy*depth,carry(t,ROLL),carry(t,DOLLY)**depth)
def rack(t,n,depth=1.):
    cam=stage(t,depth)
    return cam if n==668 else cam.over(inverse(stage(704,depth)))
def relief(t,n,depth):
    return inverse(rack(t,n)).over(rack(t,n,depth))

# In the turn the two live sheets share a tangent. The solid body travels
# right and up, banks, then descends on the paper as the moth takes the pin.
FLYBY=((659,-660,961,108,-32),(665,-51,786,91,-26),
       (670,386,668,81,-20),(675,777,562,76,-22),
       (680,1104,461,54,-21),(684,1281,362,33,-26),
       (686,1330,315,15,-18),(687.35,1340,298,0,-6.5),
       (689,1320,301,-23,10),(692,1226,365,-31,23),
       (696,1142,433,-11.5,10),(700,1122,456,-2,3.5),
       (703,1112,465,-6,3),(706,1079,478,-21,6),
       (709,927,517,-89,20),(712,562,594,-132,26),(715,253,658,-95,19))
def watch(n,t):
    return xy(FLYBY,t)
def localpin(n,t):
    return inverse(rack(t,n)).at(*watch(n,t))
def plumage(t):
    return carry(t,((657,1397,-20),(668,1160,-28),(674,965,-34),
                    (680,789,-19),(685,739,-6),(697,717,0)))
def incidence(t):
    return carry(t,((657,-20,.5),(667,-10,1.),(675,-6,-.17),
                    (681,-9,-.71),(688,-16,-1.4),(698,-23,0)))
