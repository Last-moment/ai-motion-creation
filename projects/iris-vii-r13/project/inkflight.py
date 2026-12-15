"""Printed matter. A read-only photograph of a previous timing key is
projected, bent or released as 9,216 independently phased fragments.
Preload the dependency before opening the current shutter.
"""
import os
from easel import shader,rgb,gl,sampletex
from rail import bell
EMIT=float(os.getenv('IRIS_RELEASE',1))
WRAP=float(os.getenv('IRIS_WRAP',1))
JOBS=[
 (301,324,258,0,112,63,.41,'490931','ffb2d2'),
 (1045,1076,1025,3,162,91,.41,'3d9680','d5feff')]
# Donors are deliberately well away from stamps. Each study compares
# the base render to its altered one without leaking a strike downstream.
WING=(368,371,374,377,380,383,386,389)
STACK=(14,206,258,338,485,625,701,775,877,927,995,1075)
MOUNTS=([(276,361,258),(401,456,258),(544,655,485),(674,774,664),(898,987,877),
         (933,1050,14),(1082,1135,14)]
        +[(390,428,k) for k in WING]+[(1080,1140,k) for k in STACK])
def key(n):return 'proof/%d'%n
def sources(n):
    return {s for a,b,s,*_ in JOBS if a<=n<=b and EMIT}|{s for a,b,s in MOUNTS if a<=n<=b and WRAP}
def prime(e,n,read):
    for j in sources(n):
        assert j<n,(j,n)
        name=key(j)
        if name in e.texs:continue
        pixels=read(j)
        tex=sampletex(e.gl.texture(e.syms,3,pixels,alignment=1))
        tex.build_mipmaps();tex.filter=gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR
        e.texs[name]=tex;e.material[name]=3
import registration2 as reg
def emit(e,t,aim):
    if not EMIT:return
    n=round(t)
    for a,b,source,kind,nx,ny,dose,ink,white in JOBS:
        if not a<=n<=b:continue
        if not hasattr(e,'lamps'):
            p=e.gl.program(vertex_shader=shader('inkflight.vert'),fragment_shader=shader('inkflight.frag'))
            p['paper']=3;e.lamps=p,e.gl.vertex_array(p,[])
        p,va=e.lamps
        q=max(.0,min(1.,(t-a)/(b-a)))
        p['focused']=float(reg.FAULTS)
        p['job']=(q,kind,t,EMIT*dose)
        x,y=aim(t)
        p['destination']=(x,y,*[(353,419),(551,534),(1022,598),(993,618),(882,445)][kind])
        p['matrixSize']=(nx,ny)
        p['sky']=rgb(white)[:3];p['ink']=rgb(ink)[:3]
        e.reset()
        e.texture(key(source)).use(3)
        va.render(gl.TRIANGLE_STRIP,vertices=4,instances=nx*ny)
def paper(e,t,n,x,y,s,r,tilt,yaw,bend,fold=0,fold_at=.2,back='1b1558',lit='fff2d9'):
    if not WRAP or key(n) not in e.texs:return
    e.flower(part='leaflet',x=x,y=y,cam=3.13,s=s,turn=r,tilt=tilt,yaw=yaw,
            twist=bend,wave=fold_at,off=fold,amp=.9,phase=t*9.7,foil=key(n),
            irid=.23,ink=back,rgbx=lit)
