"""One tangent from a distant bird to the pixel at the middle of a flower.
The wake and the paper crease both sample the projected flight. Angles use
degrees. Visible size, depth bank and the iris matte have separate kinetics.
"""
from score import carry
from passage import xy
from math import hypot
# Lead straight into the turnaround. The near petal is visible for two exposures.
DISTANT=((1033,-411,1015,101,-39),(1039,188,780,101,-39),
         (1042,505,659,103,-40),(1046,849,524,67,-26),
         (1048,962,479,47,-18),(1050,1061,441,60,-24),
         (1051.5,1175,395,97,-38),(1053,1377,317,177,-62),
         (1056,2015,95,225,-81),(1064,3783,-543,213,-74))
# On each transfer the crease, its printed wake, and the star that it
# carries share one clock. Catch up in flight, not by repeating a frame.
def phase(f):
    a=max(0.,min(1.,(f-1050.5)/3.5))
    return f-a*a*(3.-2.*a)
# Only local artwork keys change here. The rostrum, matte and exit still
# use the original D timings. Keep a shallow incoming slope on the seeds.
GARDEN=((1049,-1269,1388,135,-56),(1055,-438,1105,146,-59),
       (1058,9,919,151,-69),(1059.5,226,811,140,-76),
       (1061.,432,710,118,-56),(1063.,625,632,83,-26),
       (1064.5,733,604,60,-13),(1066.5,811,588,22,-4.9),
       (1069,844,581,8,-3.6),(1077,868,551,4,-4),
       (1082,892,533,6.,-3.8),(1085,923,518,18.,-7.3),
       (1087,980,492,42.,-19.),(1089,1104,438,81.,-37.),
       (1091,1304,338,118.,-62.),(1093,1572,185,149.,-91.),
       (1095,1887,-8,161.,-96.),(1102,3014,-680,161.,-96.))
# The edge gains speed only as the camera rounds the fold on F1056.
OPEN=((1048,0.,0.),(1051,.004,.004),(1053,.031,.029),
      (1054.5,.132,.125),(1055.5,.338,.288),(1056.12,.533,.321),
      (1057.,.778,.204),(1058.,.918,.079),(1059.5,.98,.018),
      (1061,.997,.004),(1063,1.,0.))
# The return lip overtakes the departing seed at the change of lens.
RETURN=((1082,0.,0.),(1086,.004,.003),(1088,.013,.008),
        (1089.5,.037,.026),(1091,.124,.102),(1092,.271,.193),
        (1093,.501,.247),(1094,.729,.188),(1095.5,.912,.066),
        (1098,.987,.011),(1103,1.,0.))
STITCH=((1048,1296,384,39,-16),(1052,1421,335,23,-9),
        (1053.4,1454,324,16,-1),(1054.66,1446,342,-35,24),
        (1056,1295,426,-196,88),(1058,902,544,-135,30),
        (1061,740,588,-18,4),(1065,718,591,0,0))
def path(f,point):
    a=1052.15
    b=1060.0
    if f<=a:return point(f)
    if f>=b:return xy(GARDEN,f+1.)
    x,y=point(a);x0,y0=point(a-.001)
    return xy(((a,x,y,(x-x0)*1000,(y-y0)*1000),
     (1053.,1584.,285.,172.,-4.),(1054.,1711.,404.,12.,249.),
     (1055.,1563.,702.,-292.,272.),(1056.,1258.,861.,-321.,74.),
     (1057.,927.,899.,-331.,1.),(1058.,620.,871.,-262.,-55.),
     (1059.,422.,793.,-114.,-86.),(1059.52,399.,746.,0.,-78.),
     (b,432.,710.,118.,-56.)),f)
TURN=((1052.,-12.29,0),(1053.,-1,30),(1054.,72,88),
      (1055.,132,39),(1056.,163,23),(1057.8,184,8),(1060.13,206,10),(1062.78,229,3))
SCALE=((1052.15,63,0),(1053.,97,76),(1054.,189,81),
       (1055.24,235.,4.),(1055.92,222.,-42.),(1057.64,113.,-77.),
       (1059.14,43.,-21.),(1060.54,19.,-15.),(1062.26,1.,0.))
BANK=((1052.,3,1),(1053.66,-14,-1.3),(1055.05,-5,16),
      (1057.18,24,7),(1059.57,38,0),(1062.73,24,1))

# The folio follows the trailing edge. Hold the lower right clear for the
# paper's two largest poses. Land on the original drift without a brake.
def caption(f,original):
    if f>=1072.:return original
    c=carry(f,((1048,2490.,-6.),(1056.,2291.,-74.),
        (1058.,2027.,-176.),(1060.,1735.,-106.),
        (1062.,1592.,-44.),(1065.,1522.,-12.),
        (1068.,1501.,-3.8),(1072.,1496.,-.3)))
    t=max(0.,min(1.,(f-1066.)/6.))
    return c+(original-c)*(t*t*(3.-2.*t))
