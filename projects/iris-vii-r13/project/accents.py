"""Continuous long moves inside shots. The parent never repairs a kick
with an abrupt global movement. Magnifications here belong to the object.
Positions are given in 1920-wide display units at 30 fps.
"""
import os
from math import *
import rail
from nulls import motion,clamp
from dolly import glide,settle
from score import wind,fall,at
ACT=float(os.getenv('IRIS_BALLISTICS',1.))
def mix(a,b):return a+(b-a)*ACT
def member(t,points,lag=0):
    return motion(t-rail.TRAIL*lag,points)
# y rises only once. Take off, cut across the iris, hold the wing
# aligned with "atmosphere", accelerate out. Coordinates of the keel.
FLIGHT=((53,99,786,63,-48,61,2),(62,447,709,129,-36,52,6),
        (68,768,613,231,-27,26,17),(72,970,467,314,-19,11,21),
        (77,1047,411,349,-10,6,12),(83,1113,387,369,-8,0,0),
        (87,1238,322,401,-13,-12,-14),(91,1544,113,498,-24,-28,-26),
        (94,2013,-244,595,-31,-31,-38),(102,3520,-1128,883,-39,-34,-48))
def flight(t,lag=0):
    from express import paperbird
    return paperbird(t,member(t,FLIGHT,lag),lag*rail.TRAIL)
def arm(t):
    return member(t,((52,-828,539),(64,-306,116),(71,-115,43),(78,-48,65),(85,-15,137),
                     (92,126,461),(99,268,936)),2.41)
def strip(t):
    # A unilateral 3124 px traversal with a moving spot at the elbow,
    # held by the lower edge of the next plate.
    q=(t-174)/51
    return -528+3124*(.194*q+.458*glide(q,3,7)+.348*glide(q,10,2))
def lighting(t,u):
    # The three marks enter a little more than six display frames apart.
    # The second catches the first as the type is cut by the right edge.
    off=member(t,((182,-2230),(190,-1522),(194,-551),(198,-131),(204,4),
                (211,63),(216,279),(221,1239),(226,2667)))[0]
    second=member(t,((184,2561),(193,1578),(197,692),(201,197),(205,43),
                (212,-81),(218,-426),(223,-1162),(230,-2561)),.79)[0]
    return off,second
def shutter(t):
    return member(t,((179,-534,185),(194,-198,90),(200,-29,21),(204,7,-2),
                  (212,69,-68),(217,167,-168),(224,448,-493)),2.5)
def second_press(t):
    return member(t,((256,-1149),(267,-913),(271,-797),(275,-411),(277,-184),
                     (279,-55),(282,-4),(286,187),(290,1008),(295,2248)),1.6)[0]
def chair(t):
    return member(t,((305,1163,-152,153),(314,521,-18,79),(320,233,78,49),
                    (327,72,107,24),(335,-46,48,-22),(341,-156,-75,-47),
                    (346,-386,-151,-57),(355,-1040,-232,-71)))
def unwind(t):
    return member(t,((308,-339),(316,-195),(323,-104),(329,-72),(338,-7),
                    (345,177),(352,341),(366,483)),2.75)[0]
def push(t,lag=0):
    # Three or four printed character pitches, then a clean step out of frame.
    return member(t,((341,2131),(353,1169),(361,338),(368,0),(373,-274),
                   (378,-1278),(384,-3199)),lag)[0]
def ice(t):
    return member(t,((518,-1281,-241,-46),(525,-814,-166,-18),(531,-191,-78,18),
              (535,-58,-53,31),(542,37,13,69),(548,184,72,171),(553,412,263,243),
              (559,1084,802,287),(566,1786,1261,302)))
def wall(t):
    return member(t,((742,-1971,518),(758,-1426,318),(765,-541,166),
                     (770,-137,69),(775,-25,22),(781,86,-2),(785,217,-67),
                     (791,601,-301),(795,1524,-764),(803,3082,-1297)))
def coal(t):
    return member(t,((746,-191,1228),(758,-143,855),(767,-93,381),(773,-46,109),
                 (780,-14,-7),(785,74,-113),(791,227,-457),(801,433,-1357)),1.25)
def icecross(t):
    return member(t,((897,-816,628,11),(906,-451,301,24),(914,-132,118,58),
                     (921,-57,69,87),(929,23,-15,126),(934,155,-106,168),
                     (938,384,-184,213),(945,1056,-419,263),(957,2116,-664,312)),1.26)
def words(t):
    return member(t,((1044,-2590,1741),(1054,-1586,1281),(1060,-632,573),
             (1065,-158,299),(1071,-31,39),(1078,77,-88),(1083,261,-282),
             (1089,882,-799),(1095,2367,-2332)))
def flown(t):
    return member(t,((1046,-864,100),(1059,-437,68),(1067,-126,33),(1076,-21,2),
            (1082,97,-79),(1087,218,-261),(1094,666,-864),(1109,1351,-1439)),1.84)
