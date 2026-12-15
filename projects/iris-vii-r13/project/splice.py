"""Independent gates for live shots. Both exposures keep moving while a
shape or an ink channel hands the picture across. No retiming of audio.
"""
from math import *
import os
from nulls import motion,ORIGIN,attach,clamp
from timing import carry_through,drive
from score import fr
from easel import gl,rgb,shader,sampletex
import rail,cadence
MIX=float(os.environ.get('IRIS_HANDOFF',1))
DRIFT=float(os.environ.get('IRIS_ROSTRUM',1))
# Frame of the incoming shot, lead-in, residual time, type, normal, edge, ink.
# Apertures open in different directions at different rates.
HOPS=[
 (22,6,9,0,4,7,'daff0f'),(43,4,6,2,14,1.7,'f5f3dd'),
 (63,8,8,1,-28,17,'d3ff06'),(97,4,9,5,-19,3,'e0ecff'),
 (128,4,4,4,2,3,'f1f1e8'),(153,10,6,0,0,8,'2518eb'),
 (168,6,9,3,-62,11,'efffc8'),(193,10,12,0,11,7,'d2ef08'),
 (221,4,7,2,-14,2,'0b0b14'),(240,9,8,1,-77,6,'ef4018'),
 (265,6,6,4,0,4,'1222ec'),(290,10,9,2,-15,3,'0d0b33'),
 (316,6,8,0,0,4,'fff3da'),(351,5,9,1,50,5,'e3ff1b'),
 (379,5,8,5,-5,3,'e1fcff'),(414,6,10,2,74,2,'2007c4'),
 (443,5,7,3,92,9,'95e7ff'),(464,8,11,5,81,14,'e6fffb'),
 (503,5,8,3,0,8,'d3f4ff'),(527,7,8,0,33,7,'fbd4ff'),
 (557,9,7,1,65,9,'e6ffff'),(592,5,10,0,0,9,'171121'),
 (613,4,7,4,1,7,'e8fc10'),(643,5,6,5,190,8,'1253ff'),
 (668,7,10,3,11,7,'dff0d3'),(687,8,9,5,-31,5,'8bd2fe'),
 (715,5,6,2,-10,6,'acf0ff'),(744,6,8,1,-79,11,'fb3c09'),
 (761,8,9,5,-87,7,'ffb53e'),(796,7,7,4,9,2,'ffe03a'),
 (819,5,6,3,37,11,'fc9d27'),(835,10,9,1,22,6,'ffe99b'),
 (864,6,8,4,2,4,'0c0b21'),(894,6,5,0,8,4,'e2ff2f'),
 (908,5,9,3,15,17,'b7f4ff'),(945,7,10,2,-15,3,'e1fff4'),
 (970,4,5,1,-47,4,'fffedf'),(982,6,9,0,27,8,'c1fef1'),
 (1012,6,7,1,4,4,'c5ff21'),(1039,8,6,3,0,7,'eef3dd'),
 (1056,5,10,4,-9,4,'fffed4'),(1093,8,8,5,65,3,'e0f8ff'),
 (1126,10,12,0,22,7,'f1fd4f')]
# A few clean hard splices deliberately survive.
SKIP={128,265,379,527,643,796,894,970,1039}
if cadence.PAN and cadence.passage.SEAM:SKIP.discard(379)
def carriers():
    return [(a,*cadence.PORTS[a][1:3],k,r,f,d) if cadence.PAN and a in cadence.PORTS else (a,u,v,k,r,f,d) for a,u,v,k,r,f,d in HOPS]
SCHEDULE={n:hop for hop in carriers() if hop[0] not in SKIP for n in range(hop[0]-hop[1],hop[0]+hop[2]+1)}
import r4move
SCHEDULE=r4move.schedule(SCHEDULE)
def get_deck(e):
    if not hasattr(e,'deck'):
        p=e.gl.program(vertex_shader=shader('screen.vert'),fragment_shader=shader('splice.frag'))
        p['outgoing']=2;p['incoming']=3
        e.deck=(p,e.gl.vertex_array(p,[]),*[e.gl.framebuffer([sampletex(e.gl.texture(e.dims,4))],e.zbuf) for i in range(2)])
    return e.deck
def gate(t,a,u,v,kind):
    # Shared overscan, steep middle pass, time left to settle after the matte
    # has covered the previous type. Long entrance with a faster finish.
    t0=a-u;t1=a+v
    peak=(.36,.48,.47,.59,.42,.51)[kind]
    return clamp(motion(t,((t0,0.),(a-.63*u,.066),(a-.18*u,peak*.647),(a+.15*v,peak+(1.-peak)*.37),(a+.56*v,.915),(t1,1.)))[0])
def pose(t,a,early):
    # Extend the outgoing motion as much as four frames past the cut.
    # Never extrapolate a held value at the cost of a shutter pop.
    dt=t-a
    if early and dt>0:return a+3.9*(1.-exp(-dt/3.9))
    if not early and dt<0:return a-3.1*(1.-exp(dt/3.1))
    return t
def draw(e,t,fn,table):
    hop=SCHEDULE.get(fr(t))
    if not hop or not MIX or fn(hop[0]) not in table or fn(hop[0]-1) not in table:
        table[fn(fr(t))](e,t);return
    a,u,v,kind,roll,soft,ink=hop
    mode=kind
    if kind>=30:k=r4move.gate(t,a)
    elif cadence.PAN and a in cadence.PORTS:mode,k=cadence.port(t,a)
    else:
        import emulsion
        k=emulsion.gate(t,a,u,v,kind,{22:.412,63:.517,153:.429,193:.47,687:.549,835:.493}.get(a,.47),gate(t,a,u,v,kind))
    if k<.00005 or k>.99995:
        table[fn(a-1 if k<.5 else a)](e,t);return
    p,vao,A,B=get_deck(e);work=e.work;buf=e.artbuf
    levels=[]
    for j,fb in enumerate((A,B)):
        e.work=fb;e.artbuf=fb.color_attachments[0]
        e.link=ORIGIN;e.reset();fb.use();fb.clear(0,0,0,1)
        e.optical()
        table[fn(a-1+j)](e,pose(t,a,j==0))
        levels.append((e.lens,e.lensb))
    e.work,e.artbuf=work,buf
    e.lens,e.lensb=[tuple(c+(d-c)*k for c,d in zip(x,y)) for x,y in zip(*levels)]
    e.reset();work.use();e.gl.enable_only(0)
    A.color_attachments[0].use(2);B.color_attachments[0].use(3)
    cx,cy=rail.lag(t,1.64)
    if a in (22,153,193,316,527,592,894,982,1126):cx,cy=origin(a,t,cx,cy)
    if a==1056:
        import streak12
        cx,cy=streak12.xy(streak12.STITCH,streak12.phase(t))
    if a==464:
        import wind11
        cx,cy=wind11.xy(wind11.CUT,t)
    p['leading']=(cx,cy,cos(radians(roll)),sin(radians(roll)))
    import registration2
    if mode<30:mode=registration2.cut(a,mode)
    phase=t-a if mode>=30 or mode in (27,28) else .18+roll*.13+.017*t
    p['aperture']=(mode,k,phase,soft)
    p['tint']=rgb(ink)[:3]
    vao.render(gl.TRIANGLES,vertices=3)
    e.reset();e.raise_depth()
def origin(a,t,x,y):
    if a==22:return r4move.xy(r4move.K[0],t)
    return {153:(1126,498),193:(1112,494),316:(933,521),527:(962,549),592:(1128,528),894:(1052,493),982:(678,395),1126:(970,485)}.get(a,(x,y))
