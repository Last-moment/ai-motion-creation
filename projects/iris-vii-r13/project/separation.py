"""Exposure-specific plate separation and brightness sorting. Simulations
implemented for this film. No third party AE plugin required.
"""
import os, math,lenses,glass
from functools import lru_cache
from easel import shader,gl,rgb,sampletex
from rail import rail,bell
from nulls import motion
import numpy as np
import cv2
def level(k):
    return float(os.getenv('IRIS_'+k.upper(),'1'))
PROCESS=level('PRINTFX')
DIAL={k:level(k) for k in ('dot','error','reed','hatch','scan','arc','sort')}
# Ink colours are defined on paper before the common print and VHS pass.
import swatches
PALETTES=[s[:3] for s in swatches.SET]
POINTS=swatches.POINTS
phase=swatches.phase
RUNS=[
 (3,5,6,10,'error',.36,1,1),
 (20,22,23,28,'scan',.12,-2,1),
 (40,43,45,50,'hatch',.61,1,0),
 (55,58,59,63,'dot',.82,1,0),
 (88,93,95,99,'scan',.5,1,1),
 (107,111,112,117,'arc',.46,1,0),
 (125,128,129,134,'error',.42,-1,0),
 (151,153,155,159,'dot',.32,1,0),
 (161,166,168,173,'reed',.55,1,1),
 (185,190,191,194,'scan',.74,-2,0),
 (207,210,211,214,'dot',.67,1,0),
 (231,234,236,240,'arc',.93,1,0),
 (263,265,267,271,'hatch',.62,1,0),
 (284,287,289,292,'scan',.57,-1,1),
 (310,314,316,320,'error',.67,1,1),
 (341,345,347,353,'arc',.446,1,1),
 (357,361,362,366,'dot',.57,-1,0),
 (376,380,381,385,'hatch',.61,-2,0),
 (406,411,413,416,'scan',.72,-1,0),
 (428,429,430,433,'reed',.36,1,0),
 (447,451,452,458,'error',.49,2,0),
 (498,503,505,509,'dot',.56,-1,1),
 (509,510,511,514,'reed',.627,1,0),
 (547,551,552,557,'arc',.63,1,0),
 (579,583,584,590,'hatch',.51,1,1),
 (602,607,608,616,'error',.69,1,0),
 (634,640,642,647,'dot',.78,-1,0),
 (661,664,666,671,'scan',.79,1,0),
 (682,686,689,695,'arc',.72,1,0),
 (711,715,718,722,'reed',.6,1,0),
 (727,729,730,736,'hatch',.397,1,0),
 (744,750,753,758,'scan',.76,-2,0),
 (760,765,766,773,'error',.56,1,0),
 (789,794,795,800,'dot',.87,-1,1),
 (813,818,819,825,'scan',.73,-2,1),
 (829,833,834,838,'hatch',.68,1,1),
 (855,860,862,867,'dot',.81,1,0),
 (888,891,892,894,'arc',.235,1,1),
 (902,906,908,913,'scan',.9,1,0),
 (939,944,948,954,'reed',.84,-1,1),
 (966,970,972,976,'error',.77,-2,0),
 (980,983,984,989,'scan',.62,2,1),
 (1005,1008,1010,1013,'hatch',.72,1,0),
 (1031,1036,1038,1043,'arc',.95,1,0),
 (1050,1054,1056,1062,'error',.64,1,0),
 (1087,1093,1094,1099,'scan',.73,1,0),
 (1117,1126,1128,1133,'dot',.45,1,0)]
SORTS=[
 (41,44,45,49,-2,17,227,510,.75),
 (90,94,95,98,1,14,233,412,.73),
 (158,164,167,171,-1,18,232,370,.59),
 (230,237,239,242,1,29,243,419,.9),
 (284,288,290,293,2,9,242,377,.88),
 (343,347,350,354,-1,23,238,299,.81),
 (410,413,414,418,1,19,235,241,.76),
 (446,450,452,459,-2,10,221,340,.65),
 (501,506,510,515,2,23,234,321,.78),
 (590,595,597,602,2,37,222,372,.9),
 (659,664,667,673,-1,34,229,288,.83),
 (707,711,713,717,-1,47,229,517,.87),
 (748,754,757,763,-2,22,236,343,.81),
 (777,781,783,789,-2,18,234,316,.72),
 (809,817,819,826,-2,12,234,484,.93),
 (830,834,835,841,-2,26,225,365,.78),
 (960,965,967,972,1,16,233,292,.68),
 (1008,1011,1012,1016,-1,32,234,334,.61),
 (1048,1052,1055,1058,-2,9,250,470,.71),
 (1116,1121,1125,1130,-2,13,227,320,.82)]
RUNS=[k for k in RUNS if k[0] in (20,55,107,151,185,207,231,263,310,341,376,428,447,509,579,634,661,727,744,789,888,939,1005,1050,1117)]
SORTS=[k for k in SORTS if k[0] in (90,284,446,659,1048)]
# Each screen is given a landing pad and a delayed release. V does not apply
# sorting, displacement or diffusion to an unqualified flattened frame.
def env(n,a,b,c,d,attack=2.,release=4.):
    ta=a-attack;td=d+release
    if n<=ta or n>=td:return 0.
    return max(.0,min(1.,motion(n,((ta,.0),(a,.083),(b,.987),(c,1.),(d,.21),(td,0.)))[0]))
def recipe(n):
    out=dict(dot=0.,error=0.,reed=0.,hatch=0.,scan=0.,arc=0.)
    strength=0.;sign=1.;guard=0.
    for a,b,c,d,k,r,g,shield in RUNS:
        # The line still exists as it gets translucent; don't retract it.
        scale=glass.amount(n,a,b,c,d) if glass.TAIL else env(n,a,b,c,d)
        value=PROCESS*DIAL[k]*r*scale
        if value<=.001:continue
        out[k]=max(out[k],min(1.,value))
        if value>strength:sign,guard,strength=g,shield,value
    return out,sign,guard
def frame_mask(n):
    # centre, radius, anisotropy. Effects have fixed territories when the
    # compositor places type or a lock-up over them.
    if 0<=n<=38:return (982,521,818,1.6)
    if 52<n<65:return (1035,501,700,1.24)
    if 101<=n<128:return (1110,561,514,1.12)
    if 128<=n<152:return (1160,487,590,1.51)
    if 148<=n<192:return (1143,487,710,1.17)
    if 192<=n<=222:return (1094,516,565,1.18)
    if 240<=n<=279:return (1378,549,547,.89)
    if 361<=n<=409:return (1002,484,678,1.13)
    if 449<=n<=491:return (446,707,540,1.)
    if 524<=n<=580:return (884,546,640,1.25)
    if 617<=n<=680:return (819,556,752,1.12)
    if 681<=n<=739:return (942,536,631,1.15)
    if 782<=n<=814:return (844,845,840,1.42)
    if 850<=n<=894:return (1171,451,630,1.04)
    if 936<=n<957:return (631,544,721,1.3)
    if 978<=n<=1035:return (1275,436,641,1.13)
    return (*rail(n),1226,.85)
def before(e,texture):
    n=int(round(e.f))
    z,sg,guard=recipe(n)
    maps=lenses.state(n)
    gls,pxy=glass.silver(n)
    if max(z.values())<.001 and not maps and pxy[0]<.0001:return texture
    if not hasattr(e,'separator'):
        pg=e.gl.program(vertex_shader=shader('screen.vert'),fragment_shader=shader('separation.frag'))
        pg['exposure']=0
        f=e.gl.framebuffer([sampletex(e.gl.texture(e.dims,4))])
        e.separator=pg,e.gl.vertex_array(pg,[]),f
    p,va,f=e.separator
    p['layers']=len(maps)
    p['protectors']=(e.traps+[(-1800.,-1600.,3.,3.)]*6)[:6]
    assert len(maps)<=2
    padded=maps+[((0.,0.,1.,1.),(0.,0.,0.,0.),(0.,0.,0.,0.))]*(2-len(maps))
    for j,name in enumerate(('lensPlace','lensWeights','lensMode')):p[name]=[row[j] for row in padded]
    p['gain']=(z['dot'],z['error'],z['reed'],z['hatch'])
    # Keep the halftone screen tied to the print. Increasing pitch by key
    # had made the dots walk on captions instead of printing into them.
    pitch=(12.33 if n<126 or n>=1115 else 15.21 if n<299 or 781<=n<815 else 10.69) if glass.TAIL else 7.9+8.9*z['dot']
    p['fader']=(z['scan'],sg,z['arc'],pitch)
    x,y=rail(n)
    # The reference is a reference point on the moving edge, not the
    # centre of the upright 1920 wide output.
    p['anchor']=(x,y,float(n),float(guard))
    p['registers']=frame_mask(n)
    p['relief']=.71 if 202<=n<=217 or 793<=n<=809 or 1124<=n<=1131 else 0.
    p['slit']=gls;p['impression']=(pxy[0]*PROCESS,*pxy[1:])
    p['develop']=.5
    if glass.TAIL:
        (ux,uy,fn,_),bounds,moment=glass.ink(n,RUNS)
        p['anchor']=(ux,uy,fn,float(guard));p['registers']=bounds
        p['develop']=moment if max(z.values())>.001 else .5
        p['relief']=glass.relief(n)
    i,j,mu=swatches.finish(n)
    for k,c,d in zip(('black','white','third'),PALETTES[i],PALETTES[j]):
        p[k]=tuple(x+mu*(y-x) for x,y in zip(rgb(c)[:3],rgb(d)[:3]))
    e.gl.enable_only(0)
    f.use();texture.use(0);va.render(gl.TRIANGLES,vertices=3)
    return f.color_attachments[0]
def sorting(n):
    if PROCESS*DIAL['sort']<.001:return None
    for a,b,c,d,sg,lo,hi,run,weight in SORTS:
        k=glass.amount(n,a,b,c,d,True) if glass.TAIL else env(n,a,b,c,d,1.,3.)
        if k>.0001:return sg,lo,hi,run,min(1.,k*PROCESS*DIAL['sort']*weight),n
def rank(a,sg,lo,hi,run,amount,n):
    # Stable sort within independent brightness intervals. Short holes
    # are bridged before the sort, long ones preserve the original pixels.
    m=a.transpose(1,0,2) if abs(sg)==2 else a
    height,width=m.shape[:2]
    y=cv2.cvtColor(m,cv2.COLOR_RGB2GRAY)
    k=max(3,round(16*a.shape[1]/1920.)|1)
    mask=cv2.morphologyEx(cv2.inRange(y,lo,hi),cv2.MORPH_CLOSE,np.ones((1,k),np.uint8))
    z=mask>0
    col=np.arange(width,dtype=np.int32)[None,:]
    row=np.arange(height,dtype=np.int32)[:,None]
    # Consecutive lines have correlated break positions. Real colours
    # are permuted by luminance, never a synthetic stripe animation.
    stop=np.maximum.accumulate(np.where(z,0,col+1),axis=1)
    brk=(~z)|((col-stop+row//13*7)%max(8,round(run*a.shape[1]/1920))==0)
    brk[:,0]=True
    label=np.cumsum(brk,axis=1,dtype=np.int32)
    keys=(label*512+np.where(z,1+(y if sg>0 else 255-y).astype(np.int32),0))
    idx=np.argsort(keys,axis=1,kind='stable')
    result=m[row,idx]
    # Intersect the tonal range with a matte that travels on the rail.
    # Colour permutation remains independent of the adaptive mix.
    x,y=glass.sorted_area(n) if glass.TAIL else rail(n-1.73)
    if abs(sg)==2:X,Y=row*1920./height,col*1080./width
    else:X,Y=col*1920./width,row*1080./height
    if 745<=n<845:dist=np.abs(.25*(X-x)+Y-755.)/585.
    else:dist=np.hypot(X-x,Y-y*.974)/889.
    v=(1.-np.clip((dist-.53)/.58,0,1)).astype('f4')
    if 279<=n<358 or 729<=n<903:
        # Preserve one small fold in a foreground cel while the liquid
        # edge below it is still sorted in uninterrupted intervals.
        from relay7 import point
        xx,yy,size=point(n,'paper' if n<358 else 'post')
        a0=np.clip((np.hypot(X-xx,Y-yy)-size*(72 if n<358 else 45.))/(24+size*48),0,1)
        v*=a0
    import registration2 as reg
    if reg.FAULTS:
        v=reg.pigment(X,Y,n)
        if 794<=n<850 or reg.passage.FX and (279<=n<358 or 729<=n<903):v*=a0
    alpha=(amount*v*v*(3-2*v))[:,:,None]
    blend=(m+alpha*(result.astype('f4')-m)).round().clip(0,255).astype('u1')
    return np.ascontiguousarray(blend.transpose(1,0,2) if abs(sg)==2 else blend)
def after(raw,dims,n):
    r=sorting(n)
    if r is None:return raw
    a=np.frombuffer(raw,dtype=np.uint8).reshape(dims[1],dims[0],3)
    return rank(a,*r).tobytes()
