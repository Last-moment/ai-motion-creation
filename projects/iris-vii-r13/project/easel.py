"""A small offline compositor. All animation coordinates are expressed
on a 1920 by 1080 artboard. y grows downwards, z towards the audience.
"""
from pathlib import Path
from functools import lru_cache
import math, os
import nulls,tape
# Scale only ornaments from the remote plate. Outlines below a device pixel,
# labels, the mesh of the bird and all silhouette masks keep their ink.
HAIRLINE=os.environ.get('IRIS_HAIRLINE','1')!='0'
DISTANT=('guilloche','sines','vii/staves','matrix','vii/edge','paperline')

import numpy as np
import moderngl as gl
from PIL import Image
ROOT=Path(__file__).resolve().parent
def shader(name):return (ROOT/'shaders'/name).read_text('utf8')
def sampletex(t):
    t.repeat_x=False;t.repeat_y=False
    t.filter=(gl.LINEAR,gl.LINEAR)
    return t
import swatches
def rgb(s):
    return read_ink(swatches.ACTIVE.get(s,s) if isinstance(s,str) else s)
@lru_cache(None)
def read_ink(s):
    if isinstance(s,str):
        s=s.strip('#')
        if len(s)==3:s=''.join(c*2 for c in s)
        s=tuple(int(s[i:i+2],16)/255. for i in range(0,len(s),2))
    if len(s)==3:s=s+(1.,)
    return s
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(rgb(a),rgb(b)))
def cs(deg):
    a=math.radians(deg)
    return (math.cos(a),math.sin(a))
def basis(a,k,l):return cs(a)+(k,l)
class Easel:
    def __init__(self,width=1920,ss=1.,ctx=None):
        self.width=width
        self.height=round(9*width/16)
        self.syms=(width,self.height)
        self.dims=(round(width*ss),round(self.height*ss))
        self.gl=c=ctx or gl.create_standalone_context(require=410)
        self.artbuf=sampletex(c.texture(self.dims,4))
        self.zbuf=c.depth_texture(self.dims)
        self.zbuf.compare_func=''
        self.zbuf.filter=(gl.NEAREST,gl.NEAREST);self.zbuf.repeat_x=self.zbuf.repeat_y=False
        self.lensed=None
        self.work=c.framebuffer([self.artbuf],self.zbuf)
        self.accum=sampletex(c.texture(self.dims,4,dtype='f2'))
        self.acc=c.framebuffer([self.accum])
        self.display=c.framebuffer([sampletex(c.texture(self.syms,4))])
        self.prog=c.program(vertex_shader=shader('quad.vert'),fragment_shader=shader('ink.frag'))
        self.prog['ART']=0;self.prog['MATTE']=1
        self.va=c.vertex_array(self.prog,[])
        self.store=c.program(vertex_shader=shader('screen.vert'),fragment_shader=shader('expose.frag'))
        self.accva=c.vertex_array(self.store,[])
        self.press=c.program(vertex_shader=shader('screen.vert'),fragment_shader=shader('press.frag'))
        self.final=c.vertex_array(self.press,[])
        self.levels={}
        self.texs={None:sampletex(c.texture((1,1),1,b'\xff'))}
        self.material={None:0}
        self.models=None
        self.cnt=0
        self.begin(0)
    def texture(self,key):
        if key not in self.texs:
            path=ROOT/'ink'/f'{key}.png'
            ink=path.is_file()
            if not ink:path=ROOT/'art'/f'{key}.png'
            with Image.open(path) as src:
                mode=1 if ink else 3 if src.mode=='RGBA' else 4 if key in ('etching','hand','courier','mane','spire') else 2
                if mode==3:
                    z=src.tobytes()
                    t=self.gl.texture(src.size,4,z,alignment=1)
                else:
                    z=src.getchannel(0).tobytes()
                    t=self.gl.texture(src.size,1,z,alignment=1)
            t.build_mipmaps()
            t.repeat_x=t.repeat_y=False
            t.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            t.anisotropy=4
            self.texs[key]=t;self.material[key]=mode
        return self.texs[key]
    def size(self,key,w=None,h=None):
        iw,ih=self.texture(key).size
        if w is None and h is None:return iw,ih
        if w is None:w=h*iw/ih
        if h is None:h=w*ih/iw
        return w,h
    def begin(self,frame,clear='0a0a0a'):
        self.work.use()
        self.work.clear(*rgb(clear))
        self.time=frame/30.;self.f=frame;self.pins={};self.taps={};self.traps=[]
        self.link=nulls.ORIGIN
        self.n=0
        self.texture(None).use(0);self.texture(None).use(1)
        self.reset()
        self.optical()
    def reset(self):
        self.prog['KEY_REVERSE']=0
        self.uncut()
        self.unmask()
        self.gl.enable_only(gl.BLEND)
        self.gl.blend_equation=gl.FUNC_ADD
        self.gl.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    def optical(self,fringe=.26,soft=0,grain=.027,radial=0.,focus=(960,540),halo=.035):
        self.lens=(fringe,soft,grain)
        self.lensb=(radial,*focus,halo)
    def invert(self):
        self.gl.enable_only(gl.BLEND)
        self.prog['KEY_REVERSE']=1
        self.gl.blend_func=gl.ONE_MINUS_DST_COLOR,gl.ONE_MINUS_SRC_COLOR,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    def plus(self):
        self.prog['KEY_REVERSE']=0
        self.gl.enable_only(gl.BLEND)
        self.gl.blend_func=gl.SRC_ALPHA,gl.ONE,gl.ONE,gl.ONE
    def cut(self,x,y,w,h=None,r=0,rot=0,kind=1,rev=False,sp=0):
        if self.link is not nulls.ORIGIN:
            x,y,w,h,rot=self.link.box(x,y,w,h if h is not None else w,rot)
            if kind!=4:r*=self.link.s
        self._window=-kind if rev else kind
        self.prog['WINDOW']=(x,y,max(.00001,w),max(.00001,w if h is None else h))
        self.prog['WINDOWR']=(*cs(rot),r,sp)
    def uncut(self):self._window=0
    def mask(self,key,x,y,w=None,h=None,rot=0,k=0,l=0,rev=False):
        w,h=self.size(key,w,h)
        if self.link is not nulls.ORIGIN:x,y,w,h,rot=self.link.box(x,y,w,h,rot)
        self.texture(key).use(1)
        self._mask=({3:2,4:3}.get(self.material[key],1))*(-1 if rev else 1)
        self.prog['MBOX']=(x,y,w,h)
        self.prog['MBASIS']=basis(rot,k,l)
    def unmask(self):self._mask=0
    def im(self,key,x,y,w=None,h=None,col='fff',hi=None,*,rot=0,k=0,l=0,alpha=1,kind=0,r=0,
           stroke=0,sp=0,src=None,crop=(0,0,1,1),contrast=1,lift=0,dots=0,amt=1,
           foil=0,phase=None,bars=0,barphase=0,wear=0.,waveink=0.,smear=0.):
        if alpha<=0:return
        if w is None or h is None:w,h=self.size(key,w,h)
        if abs(w)<.001 or abs(h)<.001:return
        if HAIRLINE:
            size=max(abs(w),abs(h))
            if key is None and size>256.:
                if kind in (1,2,3) and stroke>1.03:stroke=max(1.02,.723*stroke)
                if kind==0 and 1.04<min(abs(w),abs(h))<=5.99:
                    if abs(w)<abs(h):w=math.copysign(max(1.,abs(w)*.769),w)
                    else:h=math.copysign(max(1.,abs(h)*.769),h)
            elif (size>328. and isinstance(key,str) and src in (None,1)
                  and (key in DISTANT or key.startswith(('chase/','vii/sky_')))):
                src=11
        if self.link is not nulls.ORIGIN:
            x,y,w,h,rot=self.link.box(x,y,w,h,rot);stroke*=self.link.s
            if kind!=4:r*=self.link.s
        p=self.prog
        t=self.texture(key)
        if key is not None:t.use(0)
        p['LOW']=rgb(col)
        p['HIGH']=rgb(hi) if hi else (1.,1.,1.,1.)
        p['BOX']=(x,y,w,h)
        p['BASIS']=basis(rot,k,l)
        p['MODE']=(self.material[key] if src is None else src,kind,self._window,self._mask)
        p['CROP']=crop
        p['TRIM']=(r,stroke,sp,alpha)
        p['TONE']=(contrast,lift,dots,amt)
        p['FINISH']=(foil,self.time if phase is None else phase,bars,barphase)
        # Wear and refraction live in the ink plate's local coordinates.
        # Fine metadata, baseline pins and all independent alpha mattes stay sharp.
        p['pulp']=(tape.FX*wear*tape.GATES['wear'],tape.FX*waveink*tape.GATES['heat'],tape.FX*smear*tape.GATES['smear'],self.time)
        self.va.render(gl.TRIANGLE_STRIP,vertices=4)
        self.n+=1
    def box(self,x,y,w,h,col,**kw):
        self.im(None,x,y,w,h,col,**kw)
    def rect(self,x,y,w,h,col,*,r=0,**kw):
        self.im(None,x,y,w,h,col,kind=1,r=r,**kw)
    def disk(self,x,y,d,col,*,h=None,**kw):
        self.im(None,x,y,d,d if h is None else h,col,kind=2,**kw)
    def path(self,x,y,u,v,w,col,**kw):
        self.box((x+u)/2,(y+v)/2,math.hypot(u-x,v-y),w,col,rot=math.degrees(math.atan2(v-y,u-x)),**kw)
    def flood(self,col,alpha=1,**kw):self.im(None,960,540,2570,1600,col,alpha=alpha,**kw)
    def defocus(self,depth=0.,cam=4.2,amount=21.,radius=13.,back=.0,bloom=.58):
        if not amount:return
        if self.lensed is None:
            c=self.gl
            self.lensed=c.framebuffer([sampletex(c.texture(self.dims,4))])
            self.glass=c.program(vertex_shader=shader('screen.vert'),fragment_shader=shader('glass.frag'))
            self.glass['source']=0;self.glass['distanceMap']=1
            self.focusVA=c.vertex_array(self.glass,[])
        self.lensed.use()
        self.gl.enable_only(0)
        self.glass['optics']=(1./(1.-depth/cam),amount,radius,back)
        self.glass['bloom']=bloom
        self.artbuf.use(0);self.zbuf.use(1)
        self.focusVA.render(gl.TRIANGLES,vertices=3)
        self.texture(None).use(1)
        self.work.use()
        self.lensed.color_attachments[0].use(0)
        self.store['weight']=1.
        self.accva.render(gl.TRIANGLES,vertices=3)
        self.reset()
    def raise_depth(self):
        # Depth values are meaningful within each optical assembly.
        self.work.color_mask=(False,False,False,False)
        self.work.use()
        self.work.clear(depth=1.)
        self.work.color_mask=(True,True,True,True)
        self.work.use()
    def flower(self,**kw):
        if self.models is None:
            from construct import Optics
            self.models=Optics(self)
        if self.link is not nulls.ORIGIN:
            kw['x'],kw['y']=self.link.at(kw.get('x',960),kw.get('y',540))
            kw['s']=kw.get('s',420)*self.link.s
            kw['turn']=kw.get('turn',0)+self.link.r
        self.models.draw(**kw)
    def expose(self,fraction):
        self.acc.use()
        self.gl.enable_only(gl.BLEND);self.gl.blend_func=gl.ONE,gl.ONE
        self.artbuf.use(0)
        self.store['weight']=fraction
        self.accva.render(gl.TRIANGLES,vertices=3)
    def finish(self,buffer=False):
        import separation
        source=separation.before(self,self.accum if buffer else self.artbuf)
        self.display.use()
        self.gl.enable_only(0)
        source.use(0)
        self.press['press']=(*self.lens,round(self.f))
        self.press['kick']=self.lensb
        self.press['video'],self.press['diffuseLight']=tape.controls(self.f)
        tape.grade(self,self.f)
        self.final.render(gl.TRIANGLES,vertices=3)
        return self.display.read(components=3,alignment=1)
    def paint(self,func,frame,samples=1,shutter=.45,extra=None):
        if samples>1:
            self.acc.use();self.acc.clear(0,0,0,0)
            import emulsion
            weights=emulsion.shutter(samples)
            for i in range(samples):
                f=max(0,frame+shutter*((i+.5)/samples-.5))
                self.begin(f);func(self,f)
                if i==samples//2: central=(self.pins,self.lens,self.lensb,self.traps)
                self.expose(weights[i])
            self.f=frame;self.pins,self.lens,self.lensb,self.traps=central
        else:
            self.begin(frame);func(self,frame)
        if extra:extra(self)
        self.cnt+=1
        return self.finish(samples>1)
    def save(self,file,func,frame=0,samples=1,shutter=.45):
        data=self.paint(func,frame,samples,shutter)
        im=Image.frombytes('RGB',self.syms,data)
        file=Path(file);file.parent.mkdir(exist_ok=True,parents=True)
        im.save(file,compress_level=3)
        return im
