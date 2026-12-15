"""Local reading mechanisms. Times are measured in 30 Hz display periods.
The needle, paper and fiducial can exchange the lead. Only the detent can recoil.
"""
from math import erf
from score import carry
# Motor: curve, contact frame, drive length, relative needle time, stock lag.
# No phase is selected by frame number or modulo.
READ={
 0:('lead',7.6,9.7,-.76,2.9),22:('pass',31.4,12.,1.94,3.1),
 43:('relay',50.,9.3,1.65,.87),63:('catch',77.1,10.,1.2,3.6),
 97:('pass',112.7,18.2,2.9,-1.3),128:('catch',137.1,7.3,-2.7,3.8),
 153:('relay',158.8,7.7,.65,1.61),168:('lead',175.78,10.4,-1.9,3.5),
 193:('pin',202.6,11.3,1.78,2.67),221:('pass',233.9,14.2,-2.1,2.96),
 240:('catch',249.8,9.8,1.36,3.44),265:('pin',273.4,10.,-.74,1.66),
 290:('pass',305.5,15.,1.2,1.21),316:('relay',327.,11.5,-1.76,3.85),
 351:('pin',364.,11.,2.66,3.23),379:('catch',390.4,9.2,-.35,-2.14),
 414:('pass',431.,18.3,-1.25,2.04),443:('pin',451.1,7.6,.28,1.43),
 464:('pass',485.,18.,1.6,2.83),503:('catch',512.,6.2,-.4,1.63),
 527:('relay',537.,9.2,3.2,3.63),557:('pin',569.,11.9,1.47,2.67),
 592:('lead',599.,9.19,-.64,3.9),613:('pass',631.,15.49,-.68,2.96),
 643:('relay',653.,8.56,.44,2.7),668:('pin',675.,8.03,1.77,1.25),
 687:('lead',696.,9.69,-.3,4.1),715:('catch',724.5,8.13,1.47,2.1),
 744:('pass',755.3,11.3,1.39,.6),761:('pin',772.1,8.91,.75,3.74),
 796:('lead',805.,10.43,-1.5,1.72),819:('relay',824.2,7.4,.28,1.3),
 835:('catch',846.,9.78,.25,3.29),864:('pass',881.3,13.8,-.5,.56),
 894:('catch',899.9,5.7,-1.27,1.97),908:('pin',918.2,10.74,2.8,3.08),
 945:('relay',954.7,10.1,2.32,2.11),970:('pin',975.2,6.78,-.8,.74),
 982:('pass',999.4,16.6,-1.45,4.1),1012:('catch',1021.7,11.6,3.3,2.8),
 1039:('lead',1046.7,9.2,-1.54,.93),1056:('relay',1069.2,12.,2.5,4.5),
 1093:('lead',1106.4,14.96,-2.8,5.)}
# Local speed with respect to the stroke. The extra tiny notch belongs to a
# cog, not to the camera. Catch and relay have different periods of repose.
MAG={
 'lead':((-.26,0,0),(-.05,.062,.74),(.18,.64,2.),(.39,.874,.41),(.78,.973,.19),(1.,1.,0.)),
 'catch':((-.17,0,0),(.14,.049,.25),(.47,.191,.94),(.67,.807,1.71),(.84,.968,.34),(1.,1.,0.)),
 'pin':((-.16,0.,0.),(.04,.025,.32),(.39,.388,1.81),(.59,.843,1.64),(.82,.991,.12),(1.,1.,0.)),
 'relay':((-.12,0.,0.),(.1,.121,1.47),(.34,.475,.163),(.53,.49,.174),(.74,.879,1.35),(1.,1.,0.)),
 'pass':((-.5,0.,0.),(.01,.177,.92),(.28,.493,.64),(.69,.627,.34),(.936,.899,1.73),(1.25,1.179,.37)),
 'paper':((-.32,-.09,0.),(.01,.056,.52),(.37,.313,1.08),(.81,.914,.62),(1.16,1.013,.11),(1.47,1.026,0.))}
def value(time,s,kind):
    mode,goal,d,needle,paper=READ[s]
    if kind=='paper':
        u=1.+(time-goal-paper)/(d*1.17)
        return carry(u,MAG['paper'])
    if kind=='needle':
        lag=needle;dur=d*(.764 if needle>0 else .927)
        mode={'pass':'pin','catch':'relay','pin':'lead','relay':'catch','lead':'pin'}[mode]
    else:lag=0.;dur=d
    u=1.+(time-goal-lag)/dur
    return carry(u,MAG[mode])
def carriage(f,s,N,offset,sg,stop):
    mode,g,d,lag,_=READ[s]
    q=.5*(N-1)
    goal=(int(offset)+2)%N-q
    entry=(-q-.73)*sg
    if abs(goal-entry)<1.25:entry=-entry
    # Some tickets are indexed by a read-back from the opposite edge.
    when=g+min(1.6,lag*.632)
    u=1.+(f-when)/(d*.81)
    u0=carry(u,MAG['relay' if mode=='pass' else mode])
    if mode=='pin':u0+=carry(u,((.84,0.,0.),(1.035,.047,0.),(1.36,0.,0.)))
    off=.5+.5*erf((f-max(stop+2.78,when+4.25))/.98)
    return entry+(goal-entry)*u0+((q+1.36)*sg-goal)*off
def issue(f,s,t,rank,scale):
    mode,g,d,lag,paper=READ[s]
    sign=1 if mode in ('lead','pin','pass') else -1
    if mode in ('catch','relay'):
        # Tighter letters on high-speed strokes. Stagger seen only on the edge.
        delay=(rank*.83+.093*rank**2)*scale
        return carry((f-t+2.61-delay)/5.46,MAG['catch' if mode=='relay' else 'pin'])
    return None
def tap(f,s,i):
    mode,g,d,lag,paper=READ[s]
    origin=(.36*i+.64*g-.21*d) if mode in ('relay','pass') else i+1.21
    def mark(z,w,k):return carry((f-origin-z)/w+.54,MAG[k])
    return mark(.48,5.15,'catch'),mark(1.83,6.9,'pin'),mark(-.52,4.27,'lead')
