"""VII. Transits and refraction in the paper planes."""
from dispatch6 import *
from easel import shader,gl,rgb
import opticsbench
def option(k):return float(os.getenv('IRIS_'+k.upper(),1))
opticsbench.DIAL.update(opalescence=option('opalescence'),engraving=option('engraving'))
def jewel(e,t,x,y,d,inc,depth=468,pigments=(SOOT,ACID,VELLUM),op=1):
    if op<=.001 or not opticsbench.DIAL['opalescence']:return
    if not hasattr(e,'opal'):
        p=e.gl.program(vertex_shader=shader('quad.vert'),fragment_shader=shader('opal.frag'))
        p['env']=6
        e.opal=p,e.gl.vertex_array(p,[])
    p,vao=e.opal
    for a,s in zip(('cobalt','warm','sky'),pigments):p[a]=rgb(s)[:3]
    p['BOX']=(x,y,d,d);p['BASIS']=(1.,0.,0.,0.)
    p['surface']=(t*.07,inc,depth,op)
    e.texture('cirrus').use(6)
    e.reset();vao.render(gl.TRIANGLE_STRIP,vertices=4)
def relic(e,n,x,y,w,c,p=None,ang=0,**kw):
    uv=[(.005,.006,.486,.457),(.510,.003,.485,.465),(.014,.471,.472,.527),(.505,.470,.490,.528)][n]
    e.im('apparatus',x,y,w,abs(w)*uv[3]/uv[2],c,p,src=4 if p is None else 2,crop=uv,rot=ang,**kw)
def crown(e,t,x,y,d,c,p,v,n=8):
    if not rail.DETAIL:return
    for j in range(n):
        a=360*j/n+v
        xx,yy=vec(x,y,d,a)
        xx2,yy2=vec(x,y,d+33,a)
        e.path(xx,yy,xx2,yy2,1.48,c)
        if j%3==2:
            e.disk(xx2,yy2,13,c,stroke=1.8)
            e.disk(xx2,yy2,7,p)
        else:pr(e,'etch'+str(j%6),xx2,yy2,27,c,r=-12+j*18.)
def die(e,x,y,w,c,r=0,op=1):
    if opticsbench.DIAL['engraving']:
        e.im('postal',x,y,w,w*.5,c,rot=r,src=4,alpha=op,contrast=1.234)
def solar(e,n,x,y,w,c,p=None,ang=0,**kw):
    uv=[(.003,.003,.491,.464),(.504,.003,.493,.461),(.004,.468,.491,.529),(.51,.474,.49,.525)][n]
    e.im('solstice',x,y,w,abs(w)*uv[3]/uv[2],c,p,src=4 if p is None else 2,crop=uv,rot=ang,**kw)
