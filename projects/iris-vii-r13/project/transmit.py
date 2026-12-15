"""Purpose built temporal lenses, sonic paper folds and snow type."""
from pathlib import Path
from math import *
import numpy as np
import os
from easel import ROOT,gl,shader,rgb,sampletex,cs
from inkflight import key,WING
import inkflight,rail
DIAL={k:float(os.environ.get('IRIS_'+k.upper(),1)) for k in ('weave','flock','spectrum','prism','etch','resonance')}
def particles(e,t,x,y,w,h,c,start,end,size=2.1,op=1.,scatter=0.,which=0,lean=0.,N=70000):
    if not DIAL['flock'] or op<=.001:return
    if not hasattr(e,'snow'):
        p=e.gl.program(vertex_shader=shader('snow.vert'),fragment_shader=shader('snow.frag'))
        data=np.ascontiguousarray(np.load(ROOT/'data/type.npy'))
        assert data.shape==(70000,6)
        b=e.gl.buffer(data)
        v=e.gl.vertex_array(p,[(b,'2f 2f 2f /i','letter','bird','name')])
        e.snow=p,v,b
    p,v,b=e.snow
    for k,s in zip(('paper','extra','rose'),c):p[k]=rgb(s)[:3]
    p['plate']=(x,y,w,h);p['flight']=(t*.03333,scatter,start,end);p['dims']=(size,op*DIAL['flock'],float(which),lean)
    e.reset();v.render(gl.TRIANGLE_STRIP,vertices=4,instances=N)
def voices(e,t,x,y,w,h,c,bend=.1,lean=.03,delay=1.03,angle=.0,slide=.0,op=1.,energy=1.):
    if op<.001 or not DIAL['spectrum']:return
    if not hasattr(e,'choir'):
        p=e.gl.program(vertex_shader=shader('voices.vert'),fragment_shader=shader('voices.frag'))
        b=np.ascontiguousarray(np.load(ROOT/'data/sound.npy'))
        assert b.shape==(1170,96)
        atlas=sampletex(e.gl.texture((96,1170),1,b,dtype='f4'))
        e.choir=p,e.gl.vertex_array(p,[]),atlas
        p['spect']=4
    p,v,atlas=e.choir
    p['at']=(e.f,t*.135,angle,slide)
    p['area']=(x,y,w,h*energy)
    p['fan']=(bend,lean,delay,op*DIAL['spectrum'])
    for k,s in zip(('ash','flame','tip'),c):p[k]=rgb(s)[:3]
    e.reset();e.raise_depth();e.gl.enable_only(gl.BLEND|gl.DEPTH_TEST)
    atlas.use(4)
    v.render(gl.TRIANGLE_STRIP,vertices=38,instances=384)
    e.reset()
def program(e):
    if not hasattr(e,'matter'):
        p=e.gl.program(vertex_shader=shader('quad.vert'),fragment_shader=shader('fracture.frag'))
        p['silk']=2;p['prior']=3
        e.matter=p,e.gl.vertex_array(p,[])
    return e.matter
def surface(e,t,x,y,w,h,r,c,mode,bands,phase,op,donor=None,ink=None,crop=(0.,0.,1.,1.)):
    if op<.001:return
    if donor is not None and (not inkflight.WRAP or key(donor) not in e.texs):return
    p,vao=program(e)
    p['BOX']=(x,y,w,h);p['BASIS']=(*cs(r),0.,0.)
    p['mode']=mode;p['shade']=(t,bands,phase,op);p['inertia']=crop
    for k,s in zip(('pigment','stock','glare','hue'),c):p[k]=rgb(s)[:3]
    e.texture(ink).use(2)
    e.texture(key(donor) if donor is not None else None).use(3)
    vao.render(gl.TRIANGLE_STRIP,vertices=4)
def sweep(e,x,y,c,a):
    # Carried by the same turning centre as the letter. Eight real
    # source exposures divide the shell. A wider fan is reserved for
    # the middle of the sweep, with a two-stage contraction.
    if not DIAL['weave']:return
    f=e.f
    def catch(o,j):return .5+.5*erf((f-o)*.7071067811865/j)
    enter=catch(396.71,1.83)
    tail=catch(407.535,1.551)
    gain=enter*(1-tail)
    if gain<.002:return
    z=catch(402.291,3.28)
    spread=catch(399.518,2.131)-catch(405.469,1.99)
    W=662+241*enter+483*z-431*tail
    H=566+311*spread-159*tail
    # Screen coordinates of the punch inside this moving strip.
    u=.761;v=.491
    q=x-(u-.5)*W
    r=y-(v-.5)*H
    for j,k in enumerate(WING):
        surface(e,f,q,r,W,H,0.,c,(-1,j,len(WING),2.28),42,.722*a+z*.415,
                gain*.965*DIAL['weave'],donor=k,crop=(u,v,z,spread))
def comb(e,t,x,y,w,h,c,bands=41,lean=5.,phase=0.,op=1.,slots=WING):
    if DIAL['weave']<=0:return
    for j,k in enumerate(slots):surface(e,t,x,y,w,h,0,c,(0,j,len(slots),lean),bands,phase,op*DIAL['weave'],donor=k)
def oyster(e,t,x,y,d,donor,c,phase,op=1.,dispersion=.11,dyes=1.,teeth=13.,crop=(0.,0.,1.,1.)):
    surface(e,t,x,y,d,d,0,c,(1,teeth,dyes,dispersion),0,phase,op*DIAL['prism'],donor=donor,crop=crop)
def veins(e,t,design,x,y,w,h,r,c,phase,op=1.,reach=1.,erosion=1.,reverse=False,bands=196.,crop=(0.,0.,1.,1.)):
    surface(e,t,x,y,w,h,r,c,(2,reach,erosion,-1 if reverse else 1),bands,phase,op*DIAL['etch'],ink=design,crop=crop)
def lens(e,t,x,y,w,h,c,donor,phase,op=.7,length=.49,spin=.0,bands=61):
    surface(e,t,x,y,w,h,0,c,(3,length,spin,0),bands,phase,op*DIAL['resonance'],donor=donor)
