"""Instanced geometry for the physical, reflective parts of the film."""
import math
from exposures import strike
import numpy as np
from easel import gl,shader,cs,rgb
# part, subdivisions, copies. Numbers are local to the shader.
MESHES={
 'lune':(37,228,122,1),'leaflet':(38,207,102,1),'rivers':(39,350,10,2),
 'corona':(31,117,22,21),'barbs':(32,154,6,21),
 'crystal':(33,52,12,18),'atlas':(34,320,7,18),'gems':(35,9,7,250),
 'shoal':(36,315,18,8),
 'drops':(28,17,16,51),'silkline':(29,420,6,1),'dies':(30,25,54,6),
 'falls':(1,110,105,3),'standards':(2,103,92,3),'styles':(3,68,43,3),
 'filament':(4,51,9,12),'anther':(5,18,22,12),'tape':(6,440,14,1),
 'wire':(7,300,8,1),'pupil':(8,48,62,1),'shutter':(9,59,23,9),
 'spray':(25,14,14,120),'flakes':(26,24,16,58),'shards':(27,32,8,37),'drum':(23,211,21,6),'index':(24,133,18,9),'nib':(19,101,4,16),'leaf':(20,116,10,9),'budtips':(21,11,14,16),'hair':(22,109,3,16),
 'swoop':(17,578,17,1),'thread':(18,488,8,1),'pollen':(10,10,13,88),'spiral':(11,590,13,1),'rain':(12,10,13,162),
 'ring':(13,410,14,1),'leaves':(14,24,12,73),'snow':(16,12,12,159)}
def matrix(tilt,yaw,turn):
    a,b=cs(tilt);c,d=cs(yaw);e,f=cs(turn)
    # Extrinsic x, y, z rotations in the y-down artboard basis.
    return np.array([[e*c,e*d*b-f*a,e*d*a+f*b],[f*c,f*d*b+e*a,f*d*a-e*b],[-d,c*b,c*a]],'f')
class Optics:
    def __init__(self,e):
        self.e=e;self.c=c=e.gl;self.va={}
        self.p=c.program(vertex_shader=shader('form.vert'),fragment_shader=shader('foil.frag'))
        self.p['type']=2
    def mesh(self,x,y):
        key=(x,y)
        if key not in self.va:
            u,v=np.meshgrid(np.linspace(0,1,x+1),np.linspace(0,1,y+1))
            points=np.stack((u,v),axis=-1).astype('f')
            tl=(np.arange(y)[:,None]*(x+1)+np.arange(x)[None,:]).astype('u4')
            cells=np.stack([tl,tl+1,tl+x+1,tl+x+1,tl+1,tl+x+2],axis=-1).astype('u4')
            self.va[key]=self.c.vertex_array(self.p,[(self.c.buffer(points.tobytes()),'2f','grid')],self.c.buffer(cells.tobytes()),index_element_size=4)
        return self.va[key]
    def draw(self,part='flower',x=960,y=540,s=420,cam=4.2,tilt=0,yaw=0,turn=0,roll=0,
             phase=0,t=None,bloom=1,twist=.48,wave=1,hole=.04,size=1,rad=0,z=0,width=1,
             amp=0,runs=1,off=0,count=None,axle=(0.,0.,0.),cut=0,split=0,start=0,end=1,clip=(0,0,1920,1080),
             rgbx='e0e4ff',tint=0,irid=.83,relief=1,silk=.04,power=1,light=(.48,-.21),contrast=1,
             hue=.01,style=0,trail=None,foil='orbit',printx=(0,0,1.6,0),ink='080809'):
        c=self.c;p=self.p
        t=self.e.time if t is None else t
        transform=matrix(0,0,turn)@matrix(tilt,yaw,0)@matrix(0,0,roll)
        p['object'].write(transform.T.copy().tobytes())
        p['stage']=(x,y,s,cam)
        p['growth']=(bloom,twist,wave,hole)
        p['axle']=axle
        p['trim']=(size,rad,z,width)
        p['modulate']=(math.radians(phase),amp,runs,off)
        p['t']=t
        p['guideOn']=1 if trail else 0
        if trail:
            p['guide0'],p['guide1'],p['guide2'],p['guide3']=trail
        p['strike']=strike(self.e.f)
        p['pigment']=(*rgb(rgbx)[:3],tint)
        p['reflectance']=(irid,relief,silk,power)
        p['lighting']=(*light,contrast,hue)
        p['printOn']=printx;p['style']=style
        p['slicing']=(cut,split,start,end)
        p['window']=clip;p['ink']=rgb(ink)
        self.e.texture(foil).use(2)
        c.enable_only(gl.DEPTH_TEST)
        c.depth_func='<='
        parts={'flower':['falls','standards','styles'],'tos':['filament','anther']}.get(part,[part]) if isinstance(part,str) else part
        for name in parts:
            id,w,h,num=MESHES[name]
            p['part']=id;p['copies']=num if count is None else count
            self.mesh(w,h).render(gl.TRIANGLES,instances=(num if count is None else count))
            self.e.n+=1
        self.e.reset()
