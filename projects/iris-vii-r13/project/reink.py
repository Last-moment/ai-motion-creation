"""Two simultaneous printings on the *same* moving block.
A second camera never has to be aligned against the first. The two sheets
see identical physical time, optics and every folio. Arrival by distance,
not by an all-frame change of key colour.
"""
import os,math
from emulsion import through
from easel import gl
from nulls import ORIGIN
from score import fr
from splice import get_deck,SCHEDULE
import swatches,express
ON=os.environ.get('IRIS_REINK','1')!='0'
# start, last sample, press mode, printed sheet, velocity type, secondary lag
ROLL={33:(31,38,15,22,'draw',1.38),
      207:(205,214,16,193,'lift',1.65),
      428:(423,433,17,414,'carry',2.17),
      578:(574,585,18,557,'beam',1.74),
      921:(918,928,19,908,'lift',1.64)}
TABLE={n:a for a,(s,d,*_)in ROLL.items()for n in range(s,d+1)}
for n in TABLE:
    if n in SCHEDULE:
        j,h,k,*_=SCHEDULE[n]
        assert n==j-h or n==j+k
def side(e,original):
    if not ON:return original
    if getattr(e,'register_side',None) is not None:return bool(e.register_side)
    k=TABLE.get(fr(e.f))
    return original if not k else e.f>=k-.5
def amount(a,t):
    start,d,mode,n,gap,h=ROLL[a]
    total=d-start
    # Delays are measured on the same clock. The returning edge reaches
    # one only at the specified end. No history texture or random seek.
    u=(t-start)/(total-.82*h)
    v=(t-start-h)/(total-h)
    k='beam' if a==428 else 'skate' if a==921 else 'carry'
    q=lambda z,g:express.tide(max(0.,min(1.,z)),g)
    return q(u,gap),q(v,k)
def draw(e,t,painter):
    if not ON:return False
    i=fr(t);a=TABLE.get(i)
    if a is None:return False
    start,d,mode,n,g,h=ROLL[a]
    k,b=amount(a,t)
    if k<=0. or b>=1.:return False
    p,vao,A,B=get_deck(e);work=e.work;buf=e.artbuf
    levels=[]
    try:
        for j,fb in enumerate((A,B)):
            e.work=fb;e.artbuf=fb.color_attachments[0]
            e.link=ORIGIN;e.reset();fb.use();fb.clear(0,0,0,1)
            e.register_side=j
            e.optical()
            painter(e,t)
            levels.append((e.lens,e.lensb))
    finally:
        e.work,e.artbuf=work,buf
        e.register_side=None
        e.reset();work.use()
    x,y=e.pins[n]
    mu=.5*(k+b)
    e.lens,e.lensb=[tuple(u+(v-u)*mu for u,v in zip(l,r))for l,r in zip(*levels)]
    e.gl.enable_only(0)
    A.color_attachments[0].use(2);B.color_attachments[0].use(3)
    p['leading']=(x,y,1.,0.)
    p['aperture']=(mode,k,b,t)
    from easel import rgb
    p['tint']=rgb(swatches.SET[swatches.phase(n)][3])[:3]
    vao.render(gl.TRIANGLES,vertices=3)
    e.reset();e.raise_depth()
    return True
