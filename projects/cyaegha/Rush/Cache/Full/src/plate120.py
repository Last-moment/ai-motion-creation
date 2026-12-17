from layerflow import *
import moderngl as gl
from collections import OrderedDict
GLSL="""#version 430
layout(local_size_x=16,local_size_y=16) in;
layout(binding=21) uniform sampler2D first;
layout(binding=22) uniform sampler2D second;
layout(binding=23) uniform sampler2D motion;
layout(rgba8,binding=5) writeonly uniform image2D dest;
uniform float f;
vec4 field(vec2 x){return textureLod(motion,clamp(x,0.,1.),0.);}
void main(){
 ivec2 xy=ivec2(gl_GlobalInvocationID.xy);
 ivec2 wh=imageSize(dest);if(any(greaterThanEqual(xy,wh)))return;
 vec2 uv=(vec2(xy)+.5)/vec2(wh);
 vec2 grid=vec2(textureSize(motion,0));
 vec4 v=field(uv);
 float u=1.-f;
 vec2 x=uv-u*f*v.xy+f*f*v.zw;
 vec2 y=uv-u*f*v.zw+u*u*v.xy;
 for (int i=0;i<3;i++){
   x=mix(x,uv-f*field(x).xy,.83);
   y=mix(y,uv-u*field(y).zw,.83);
 }
 vec2 F=field(x).xy;
 vec2 B=field(y).zw;
 float cx=length((F+field(x+F).zw)*grid);
 float cy=length((B+field(y+B).xy)*grid);
 float amount=.38+.044*max(length(F*grid),length(B*grid));
 float qa=1./(1.+cx/amount);
 float qb=1./(1.+cy/amount);
 vec4 a=textureLod(first,x,0.);
 vec4 b=textureLod(second,y,0.);
 // Use the exposed side of an occlusion. Resist double edges on thin tracery.
 float err=length((a-b)*vec4(.42,.56,.33,1.));
 float cert=smoothstep(.038,.24,err);
 float ax=u*(qa+.052)*mix(1.,u*u,cert);
 float bx=f*(qb+.052)*mix(1.,f*f,cert);
 vec4 vout=mix(a,b,bx/max(.0001,ax+bx));
 imageStore(dest,xy,vout);
}
"""
class Sampler:
 def __init__(self,g,base_get):
  self.g=g;self.c=g.c;self.get=base_get
  self.keys={}
  for path in qc.glob('*_keys.json'):
   rows=json.loads(path.read_text())
   for j,pairs in rows.items():
    d={}
    for k,v in pairs:d.setdefault(k,[]).append(int(v+.5))
    self.keys[int(j)]=d
  self.mark=();self.slots={};self.cache=OrderedDict()
  self.program=None
 def sizeGrey(self,texture):
  m=1 if texture.width>=1240 else 0
  w,h=texture.width//(2**m),texture.height//(2**m)
  data=np.frombuffer(texture.read(level=m),np.uint8).reshape(h,w,texture.components)
  if w>1110:
   w0=952;h0=round(h/w*w0)
   data=cv.resize(data,(w0,h0),interpolation=cv.INTER_AREA)
  y=cv.cvtColor(data,cv.COLOR_RGB2GRAY)
  if texture.components==4:
   # Premultiplied strokes and their matte both contribute to tracking.
   y=cv.addWeighted(y,.69,data[:,:,3],.31,0.)
  return y
 def motion(self,k,i,A,B):
  key=(k,i)
  if key in self.cache:
   self.cache.move_to_end(key);return self.cache[key]
  path=file(k,i)
  if path.exists():f=np.load(path)
  else:
   f=estimate(self.sizeGrey(A),self.sizeGrey(B))
   write(k,i,f)
  if len(self.cache)>9:
   _,tx=self.cache.popitem(last=False);tx.release()
  T=self.c.texture((f.shape[1],f.shape[0]),4,f.tobytes(),dtype='f2')
  T.filter=(gl.LINEAR,gl.LINEAR);T.repeat_x=T.repeat_y=False
  self.cache[key]=T
  return T
 def fetch(self,key,j,sub):
  k,t=key
  if sub==0. or (k=='Azure' and j<3829):return self.get(key)
  frame=(j,sub)
  if frame!=self.mark:
   self.mark=frame
   for tex in self.slots.values():tex.release()
   self.slots.clear()
  i=int(float(t)+.5)
  ix=(k,i)
  if ix in self.slots:return self.slots[ix]
  peers=self.keys.get(j+(1 if sub>0 else -1),{}).get(k,())
  cand=[z for z in peers if abs(i-z)<=2]
  if len(cand)!=1 or i==cand[0]:return self.get(key)
  move=cand[0]-i
  l=i if move>0 else i-1
  if l<0:return self.get(key)
  a=self.get((k,l));b=self.get((k,l+1))
  if a is b:return a
  v=self.motion(k,l,a,b)
  x=self.c.texture(a.size,4,dtype='f1')
  x.repeat_x=x.repeat_y=False
  if self.program is None:self.program=self.c.compute_shader(GLSL)
  a.use(21);b.use(22);v.use(23);x.bind_to_image(5,read=False,write=True)
  self.program['f'].value=i-l+move*abs(sub)
  self.program.run((a.width+15)//16,(a.height+15)//16,1)
  self.c.memory_barrier()
  x.build_mipmaps();x.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
  self.slots[ix]=x
  return x
