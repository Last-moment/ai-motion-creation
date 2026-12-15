"""Optical dolly. A local clock for each printed plane, continuous in time.
No resampled output frames. The camera and attached cutouts see the entire
shutter. Take the integral of a strictly positive speed including a floor.
The sound, ink shutters, single-exposure plates and spectrum stay on their
original clock. No global head-shake or periodic scale is used here.
"""
import os
from math import exp,pi,sin,cos
from dolly import glide
from nulls import clamp
RATE=float(os.getenv('IRIS_RAMPS',1.))
PAN=float(os.getenv('IRIS_SURGE',1.))
# First sample, next sample, amounts spent on exponential arrival,
# launch, interior rush and the two integer shape exponents for the rush.
# Units are a fraction of the full path. They sum to less than one.
CURVES={
0:(22,.04,.39,.31,4,2),22:(43,.31,.27,.04,1,4),
43:(63,.14,.08,.63,2,5),63:(97,.089,.17,.35,6,2),
97:(128,.032,.066,.69,4,5),128:(153,.32,.55,0,2,2),
153:(168,.046,.36,.25,5,2),168:(193,.18,.23,.42,2,6),
193:(221,.21,.18,.27,3,2),221:(240,.04,.41,.39,6,3),
240:(265,.27,.53,.02,2,2),265:(290,0.,0.,0.,2,2),
290:(316,.07,.12,.57,4,3),316:(351,.201,.19,.31,5,3),
351:(379,.023,.031,.68,3,8),379:(414,.098,.22,.472,4,3),
414:(443,.056,.07,.67,5,7),443:(464,.13,.49,.02,1,2),
464:(503,.07,.41,.10,2,8),503:(527,.06,.136,.61,2,5),
527:(557,.32,.35,.043,2,2),557:(592,.068,.36,.38,3,7),
592:(613,.46,.06,.22,4,1),613:(643,.091,.13,.47,8,4),
643:(668,.33,.44,.005,2,1),668:(687,.057,.083,.588,4,2),
687:(715,.12,.41,.23,1,5),715:(744,.085,.025,.71,3,4),
744:(761,.08,.51,.144,3,5),761:(796,.084,.174,.54,4,2),
796:(819,.02,.11,.677,7,4),819:(835,.35,.32,.02,1,1),
835:(864,.24,.17,.33,1,6),864:(894,.18,.26,.24,4,5),
894:(908,.1,.35,.13,3,2),908:(945,.136,.14,.33,4,5),
945:(970,.43,.38,.01,6,5),970:(982,.05,.07,.49,3,3),
982:(1012,.176,.31,.30,3,6),1012:(1039,.056,.15,.601,5,2),
1039:(1056,.18,.6,.0,2,3),1056:(1093,.183,.14,.43,3,5),
1093:(1126,.027,.09,.65,4,3),1126:(1170,.193,.0,.565,2,11)}
def local(s,t):
    end,arrive,leave,rush,a,b=CURVES[s]
    if RATE==0:return t
    d=end-s;u=(t-s)/d
    v=clamp(u);p=6.2 if s in (63,128,193,240,379,687,864,945,1039,1056) else 4.75
    q=5.6 if s in (63,128,193,240,379,687,864,945,1039,1056) else 4.38
    if s==1126:p=3.87
    f=(1.-arrive-leave-rush)*u+arrive*(1.-(1.-v)**p)+leave*v**q+rush*glide(v,a,b)
    # A soft overscan beyond the two end knots, derivative matched.
    extent=4./d
    if u<0:f+=arrive*p*extent*(exp(u/extent)-1.)
    if u>1:f+=leave*q*extent*(1.-exp((1.-u)/extent))
    from express import ride
    return ride(s,t,t+RATE*d*(f-u))
def burst(t,centre,early,late,left=.29,rate0=.045):
    """Monotone split-power gate with unequal ramp lengths, a continuous
    central slope and long tails. A concentration ratio, not an input BPM."""
    if t<=centre-early:return .0
    if t>=centre+late:return 1.
    speed=(1.-rate0)*2.77/(early+late)
    m=clamp(left,.18,.82);v=clamp((t-centre+early)/(early+late))
    if t<=centre:z=m*((t-centre+early)/early)**max(1.2,speed*early/m)
    else:z=1.-(1.-m)*(1.-(t-centre)/late)**max(1.2,speed*late/(1.-m))
    return (1.-rate0)*z+rate0*v
# Custom carriers transport BOTH live shots across the same edge.
# 6 quick tracking pan, 7 film vertical, 8 sheet folded in perspective,
# 9 interference fronts, 10 toothed shadow, 11 optical rail, 12 fibre lift,
# 13 diffraction gate, 14 arcing cut with two counterweights.
PORTS={
 43:(8,5,7,.59),97:(6,6,7,.52),168:(11,6,9,.41),221:(8,5,7,.33),
 240:(7,8,6,.60),290:(12,9,7,.44),316:(14,7,8,.45),351:(9,6,8,.41),
 414:(6,6,8,.58),443:(12,4,8,.39),464:(13,8,10,.49),
 503:(11,6,6,.55),557:(9,10,8,.39),592:(10,6,10,.46),
 613:(12,4,7,.41),668:(8,6,9,.52),715:(7,6,6,.53),
 744:(13,7,7,.48),761:(11,8,9,.37),819:(12,5,6,.44),
 864:(8,6,8,.53),908:(14,6,10,.47),945:(13,7,9,.61),
 982:(11,7,7,.36),1012:(10,6,8,.37),1056:(6,4,10,.53),
 1093:(7,8,8,.54),1126:(14,6,10,.48)}
import passage
if passage.SEAM:
    PORTS.update({379:(27,7,7,.571),982:(28,7,7,.592)})
# F1039 is a clean cut. Correct its predecessor's slope for that single
# cut instead of compensating it with a global push-in.
def port(t,a):
    if a in (443,464):
        import wind11
        return PORTS[a][0],clamp(wind11.carry(t,wind11.FREEZE if a==443 else wind11.THAW))
    mode,u,v,m=PORTS[a]
    if passage.SEAM and a in passage.SEAMS:return mode,passage.sew(t,a)
    if a in (97,240,414,715,1056,1093):
        # Analytical camera velocity goes to zero outside the shutter,
        # peaks inside it. These are non-oscillatory full-length moves.
        z=(t-a+u)/(u+v)
        curve={97:(4,5),240:(4,3),414:(4,6),715:(3,3),1056:(2,6),1093:(5,5)}[a]
        z=glide(z,*curve)
    else:z=burst(t,a,u,v,m,0.)
    import emulsion
    return mode,clamp(emulsion.gate(t,a,u,v,mode,m,z))
