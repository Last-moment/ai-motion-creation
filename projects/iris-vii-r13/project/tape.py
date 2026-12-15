"""Native 30p finish. World time is measured in output frames here.
No encoded video or feedback enters the optical controls. Timings are
chosen around individual changes of material rather than copied from BPM.
"""
import os
from nulls import motion
def dial(k,x=1.):return max(0.,min(2.8,float(os.getenv(k,str(x)))))
PRINT=dial('IRIS_GRADE')
VHS=dial('IRIS_TAPE',.569)
FX=dial('IRIS_FX')
GATES={
  'shafts':dial('IRIS_SHAFTS'),'air':dial('IRIS_DIFFUSION'),
  'wear':dial('IRIS_ETCH'),'smear':dial('IRIS_VECTOR'),
  'heat':dial('IRIS_HEAT')}
# The plate is rocked about a slightly unstable edge on the reel.
# A horizontal RF kink only travels as far as the lower border on a few pulls.
AMT=((0,.41),(25,.85),(31,.42),(45,.82),(61,.28),(79,.31),(98,.91),(124,.55),
     (134,.26),(165,.91),(180,.31),(206,.23),(221,.93),(240,.61),(257,.27),(269,.63),
     (288,.66),(315,.78),(331,.42),(351,.92),(371,.29),(380,.48),(412,.57),(430,.47),
     (449,1.04),(479,.31),(491,.32),(513,.69),(535,.22),(558,.35),(606,.96),(623,.49),
     (642,.91),(664,.95),(677,.55),(688,.82),(709,.66),(729,.71),(756,.98),(775,.41),
     (799,.74),(818,.93),(844,.46),(873,.33),(897,.69),(909,.68),(921,.33),
     (951,.41),(971,.83),(984,.65),(996,.34),(1010,.84),(1031,.23),(1047,.26),
     (1058,1.08),(1075,.64),(1092,.44),(1126,.85),(1148,.28),(1170,.18))
KINK=((5.,.63,4.,.94,1),(44.,.15,5.,.75,-1),(96.,.66,6.,.81,-1),
      (164.,.6,6.,.88,1),(234.,.84,5.,.72,-1),(317.,.68,7.,.94,1),
      (361.,.43,5.,.52,-1),(414.,.16,6.,.76,1),(505.,.72,6.,.87,-1),
      (592.,.74,4.,.81,1),(641.,.25,5.,.51,1),(667.,.79,6.,1.14,-1),
      (714.,.68,7.,.88,1),(750.,.23,7.,.72,1),(815.,.48,5.,.87,-1),
      (908.,.41,5.,.74,-1),(976.,.59,7.,.94,1),(1013.,.51,4.,.89,-1),
      (1057.,.33,5.,.87,1),(1115.,.76,12.,1.05,-1),(1127.,.21,5.,.65,1))
if float(os.getenv('IRIS_PLACES','1')):
    KINK=tuple((i,h,r,g*.764,sg)for i,h,r,g,sg in KINK if i in (44,361,667,1013,1115))
SHAFTS=((0,.0,.03),(19,.06,.11),(36,.22,.12),(47,0.,.07),(75,.02,.04),
        (89,.03,.08),(100,.42,.26),(127,.14,.18),(133,.02,.08),(154,.08,.12),
        (168,.73,.59),(178,.29,.31),(192,.48,.21),(201,.015,.035),(217,.03,.09),
        (238,.25,.14),(248,.02,.02),(298,.01,.03),(315,.37,.22),(345,.11,.11),
        (372,.0,.05),(406,.07,.13),(434,.016,.06),(455,.33,.27),(473,.28,.17),
        (483,.059,.11),(503,.44,.24),(537,.07,.14),(568,.0,.06),(593,.28,.27),
        (610,.22,.14),(617,.0,.08),(641,.01,.04),(681,.33,.12),(709,.041,.044),
        (749,.35,.21),(760,.41,.25),(785,.03,.15),(815,.18,.13),(833,.26,.35),
        (842,.09,.08),(873,.0,.06),(905,.28,.26),(919,.08,.13),(953,.04,.13),
        (971,.32,.3),(984,.11,.13),(997,.0,.04),(1027,.09,.1),(1043,.0,.03),
        (1057,.61,.54),(1075,.16,.18),(1106,.13,.19),(1126,.32,.13),(1141,.03,.07),(1170,.0,.045))
def controls(n):
    import emulsion as em
    amt=motion(n,AMT)[0]*VHS
    if em.TAIL:
        # A long lived colour undercharge, not a periodic gate wobble.
        T=em.add_event(n,((21,1.45,4.96,.27),(97,2.66,3.3,.33),(185,1.4,3.6,.25),
           (238,1.5,3.9,.22),(345,3.2,4.6,.35),(425,1.74,3.86,.14),(506,1.44,6.8,.52),
           (590,3.4,5.5,.25),(688,2.7,5.6,.396),(750,3.9,3.8,.37),(816,1.9,6.3,.37),
           (892,2.38,2.76,.19),(976,1.7,5.2,.24),(1055,2.9,5.6,.41),(1121,3.2,3.5,.22)))
        amt=min(1.22*VHS,amt+T*VHS*.76)
    kink=0.;line=.0
    for i,h,r,g,sg in KINK:
        b=(n-i)/r
        if abs(b)<1.:
            kink=g*(1.-b*b)**2*sg
            line=h+.204*(em.progress((b+1.)*.5,'lift' if sg>0 else 'cast')-.5) if em.TAIL else h+.097*b
            break
    rays,bloom=motion(n,SHAFTS)
    if em.TAIL:
        ray0=motion(n+.83,SHAFTS)[0]
        g1=motion(n-1.81,SHAFTS)[1];g2=motion(n-3.23,SHAFTS)[1]
        rays=.17*rays+.83*ray0
        bloom=.24*bloom+.57*g1+.19*g2
    return (amt,PRINT,kink,line),(rays*FX*GATES['shafts'],bloom*FX*GATES['air'],FX,VHS)

# Three separable stages. Shadow key, paper white and the surviving spark
# are chosen per musical passage. Ivory is allowed to stay warm when the
# printing ink turns blue. Optical spread is always downstream of the key.
SURFACE=dial('IRIS_SURFACE')
GRAIN=dial('IRIS_GRAIN')
DYE=dial('IRIS_DYE')
MICA=dial('IRIS_MICA')
STOCKS=(
 ('041a20','fff0ce','ffe394',1.06,.96,1.04), # pale green and wax
 ('040d24','e6f6ff','a0e9ff',1.093,.93,.94),
 ('240e23','ffe7c7','ffac87',1.032,1.16,1.061),
 ('0d0c1a','fff3d6','ffb548',1.037,.925,1.113),
 ('061334','eef6ff','ffddb4',1.073,.859,1.107),
 ('20091f','ffebe7','ff78a2',1.057,1.164,.978),
 ('0a162c','fff1cc','e7ceaf',.974,1.135,.976),
 ('071330','ecffe4','83ffe1',1.072,.883,1.062),
 ('210c13','ffebc2','ffb356',1.072,1.038,1.108),
 ('050b22','edfaff','9cdeff',1.079,.927,1.128),
 ('001c1d','fff0cf','ffce83',1.047,.98,1.076),
 ('170f2e','fff3d9','ff8c9b',1.03,1.041,1.081))
from functools import lru_cache
@lru_cache(128)
def values96(c):
    return tuple(int(c[i:i+2],16)/255. for i in (0,2,4))
def stock(n):
    import swatches,emulsion as em
    i,j,q=swatches.finish(n)
    a,b=STOCKS[i],STOCKS[j]
    def mix(x,y):return x+(y-x)*q
    z=[tuple(mix(x,y) for x,y in zip(values96(a[k]),values96(b[k]))) for k in (0,1,2)]
    sat,gr,curve=[mix(a[k],b[k]) for k in range(3,6)]
    # Quiet sheets take less moving noise. Fixed tooth is retained.
    fade=1.-.29*em.step(n,1126,1157)
    dose=em.add_event(n,((52,3,6,.15),(187,3,7,.091),(239,4,8,.17),(352,3,6,.08),
        (448,2,6,.235),(507,4,6,.136),(640,5,8,.119),(687,2,8,.17),(829,4,9,.13),
        (979,3,5,.164),(1056,5,11,.22),(1128,2,6,.18)))
    return (*z,(SURFACE*PRINT*DYE,sat,gr*GRAIN*SURFACE*fade*(1.+dose),curve),
         (SURFACE*MICA*PRINT, dose,min(1.,em.vector(n)[4]/153.),SURFACE))
def grade(e,t):
    p=e.press
    for k,row in zip(('deepKey','fibreWhite','rebound','stock','glace'),stock(t)):
        p[k]=row
