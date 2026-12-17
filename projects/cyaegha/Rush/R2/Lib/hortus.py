"""F4621—5268. Fly through the bud, tracing a silk thread that runs from flower to print."""
from vellum import *
import hortus_stage as model
from collections import defaultdict
import grove,folio
from functools import lru_cache
ORIGIN=4693.
SUN=unit(arr([-.38,.67,.842]))
def strike(t):
 h=t-ORIGIN
 if h<0:return max(hit(t,4621,5.),hit(t,4657,4.1)*.731,hit(t,4675,4.)*.7)
 q=max(decay((h+.42)%72.,6.8),.58*decay((h+.42)%18.,4.9))
 if 288.<=h<504.:q=max(q,.626*decay((h+.42)%9.,2.7))
 return max(q,hit(h,504,5.),hit(h,540,5.1))
def shutter(j):return .316 if j<4693 else .353 if j<4981 else .356
def effect(j,p):
 u=j-4693.
 if j<4654:return grove.effect(j,p)
 k=strike(j)
 ending=sm(5236.,5269.,j)
 tint=sm(4651.,4716.,j)
 wave=hit(j,4693,6.22)
 p.update(chem=(.148,.113+.079*k,1.017+.712*k,.036),
  color=(1.033,1.037,1.018,.0),smear=(.017,.0,.043*k+.059*wave,.0),
  burn=(.981,.863,.751,.034*k+.057*wave))
 if j<4716:
  q=p.copy();grove.effect(j,q)
  for a in ('chem','color','smear','burn'):p[a]=mx(q[a],p[a],tint)
 if ending:
  q=p.copy();folio.effect(5269,q)
  for a in ('chem','color','smear','burn'):p[a]=mx(p[a],q[a],ending)
def printPortrait(h,f,place):
 # The drawing is printed on a wind-bent fabric, hung across the path, not distorted in screen space.
 E,V,L,D=model.optics(h)
 p=E+V.T@arr((place[0]*f/L,place[1]*f/L,f))
 return p,V.T
@lru_cache(None)
def loose():
 rng=np.random.default_rng(3517932)
 x=rng.random((2841,13))
 u=x*2.-1.
 h=751.*x[:,0]-74.
 t=h*.133
 pos=np.stack([model.route(dt) for dt in h])
 a=x[:,1]*TAU
 r=.564+7.81*x[:,2]**1.43
 pos[:,0]+=cosn(a)*r;pos[:,1]+=sinn(a)*r
 tags=u[:,8].copy()
 w=.015+.164*x[:,9]**4
 w+=(x[:,9]>.967)*.131
 return pos,w,x,u
def instances(P,S,phi,theta,psi,var):
 n=len(P)
 m=np.zeros((n,4,4),np.float32)
 a=cosn(phi);b=sinn(phi);c=cosn(theta);d=sinn(theta);e=cosn(psi);f=sinn(psi)
 m[:,0,0]=a*c;m[:,1,0]=b*c;m[:,2,0]=-d
 m[:,0,1]=a*d*f-b*e;m[:,1,1]=b*d*f+a*e;m[:,2,1]=c*f
 m[:,0,2]=a*d*e+b*f;m[:,1,2]=b*d*e-a*f;m[:,2,2]=c*e
 if S.ndim==1:m[:,:3,:3]*=S[:,None,None]
 else:m[:,:3,:3]*=S[:,None,:]
 m[:,:3,3]=P;m[:,3,:3]=var;m[:,3,3]=1.
 return m
def gust(h,E,V,f):
 pos,w,x,u=loose()
 use=(pos[:,2]>E[2]-8.)&(pos[:,2]<E[2]+34.)
 x=x[use];q=u[use];w=w[use];P=pos[use].copy()
 wt=h*.01
 theta=wt*2.13+q[:,5]*6.73
 phase=theta+.827*cosn(theta+q[:,4])
 P[:,0]+=.65*cosn(theta)+.871*sinn(phase)*q[:,4];P[:,1]+=1.028*sinn(phase+q[:,7])
 P[:,2]+=.314*cosn(wt+q[:,1]*4.)+.424*cosn(theta*.561)
 w*=np.minimum(1.,np.maximum(.0,(619.-h)*.012))
 varnish=stack(x[:,1],.39*q[:,4],x[:,8])
 parts={}
 k=x[:,6]<.214
 parts['pearl']=instances(P[k],w[k]*.73,theta[k],q[k,4],x[k,2],varnish[k])
 k=~k
 parts['petal']=instances(P[k],w[k],phase[k]*1.26+q[k,1]*7.,theta[k]+q[k,2]*3.,1.81*theta[k]+q[k,7],varnish[k])
 # Two curling tracks of paper turn over with the roll and run toward the final red image.
 j=np.arange(138)
 a=2.399963*j
 t=(j-2)*1.891+304.
 D=6.216-2.014*np.cos(.041*t)+1.738*cosn(a)
 ang=.056*t+.014*(h-t)+np.where(j%2==1,pi,.0)+.146*cosn(a)
 px=np.stack([np.interp(t,XYZ[0],u)for u in XYZ[1].T],axis=-1)
 px+=stack(D*cosn(ang),D*sinn(ang),.326*sinn(ang))
 c=.72+.166*sinn(a)
 r=.63+.242*cosn(a)+.27*sinn(a*4.56)
 w=.212+.233*c
 parts['flutter2']=instances(px,stack(c*r,r,r),ang+.137*sinn(a),a+.023*h,.73*sinn(ang+wt),stack(a,.869*cosn(a),.74+.16*cosn(a*2.11)))
 return parts
XYZ=(np.arange(722.),np.stack([model.route(f)for f in range(722)]))
@lru_cache(None)
def gallery():
 portraits=defaultdict(list)
 for t,f,x,y,S,k,roll,tilt in [

   (264.,4.78,-.064,-.028,5.97,1.68,-.049,-.13),
   (347.,7.29,.463,.107,4.358,4.717,-.337,.217),
   (421.,7.61,-.573,.239,4.539,1.391,.44,-.627)]:
  p,V=printPortrait(t,f,(x,y))
  Q=V@rz(roll)@ry(tilt)
  alpha=1 if t in [264.,475.] else -1
  panel='portrait' if alpha>0 else 'flag'
  portraits[panel].append(model.note(trs(p,(S*.714,S,S),Q),k,.41*alpha,.272 if alpha>0 else .592))
 return {k:np.stack(v)for k,v in portraits.items()}
class Garden:
 def __init__(self,g):
  c=g.c
  self.tmp=g.buffer(depth=True)
  base=load('common')+'\n'+load('herb_space')+'\n'
  self.pan=c.program(vertex_shader=base+load('full'),fragment_shader=base+load('herb_pan'))
  self.env=c.program(vertex_shader=base+load('full'),fragment_shader=base+load('herb_env'))
  self.tri=c.vertex_array(self.env,[])
  self.w=c.program(vertex_shader=base+load('herb_v'),fragment_shader=base+load('herb_f'))
  self.s=c.program(vertex_shader=base+'#define DEPTH\n'+load('herb_v'),fragment_shader=base+'void main(){}')
  self.tex=c.texture((2560,1280),4,dtype='f2')
  self.tex.repeat_x=True;self.tex.repeat_y=False
  self.sun=SUN
  self.panorama=c.framebuffer([self.tex])
  self.panorama.use()
  c.enable_only(0);uniforms(self.pan,sun=SUN)
  c.vertex_array(self.pan,[]).render(vertices=3)
  self.tex.build_mipmaps();self.tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
  self.depth=c.depth_texture((2048,2048))
  self.depth.repeat_x=self.depth.repeat_y=False
  self.lamp=c.framebuffer(depth_attachment=self.depth)
  self.stamp=-1;self.parts={}
  self.fixed=model.stencils()
  # The distant margins are kept open for the blue horizon.
  self.fixed['small']=model.quilt()
  self.fixed.update(gallery())
  store=model.bundle()
  for k,(v,idx) in store.items():
   verts=c.buffer(v.tobytes());indices=c.buffer(idx.tobytes())
   for tag in ([k,'flutter2'] if k=='flutter' else [k]):
    poses=c.buffer(reserve=64*4096,dynamic=True)
    vao=c.vertex_array(self.w,[(verts,'3f 3f 4f','vert','norm','meta'),(poses,'16f/i','pose')],indices)
    dep=c.vertex_array(self.s,[(verts,'3f 12x 4f','vert','meta'),(poses,'16f/i','pose')],indices)
    self.parts[tag]=(vao,dep,poses)
  g.main.use()
 def place(self,k,v):
  self.parts[k][2].write(np.asarray(v,dtype='f4').transpose(0,2,1).tobytes())
 def rebuild(self,g,h,E,V,f):
  # One wind sample at centre of shutter for cast shadows. Geometry has continuous shutter samples.
  self.counts={}
  for k,m in self.fixed.items():
   size=np.linalg.norm(m[:,:3,0],axis=1)
   M=(m[:,:3,3]-E)@V.T
   lim=1.9
   if k in ('twig','sprig','fan'):lim=5.1
   if k in ('floss','carve','veil'):lim=21.
   W=lim*size+1.1
   keep=(M[:,2]>-W)&(M[:,2]<(29.+W if lim>4. else 63.+W))
   keep&=(abs(M[:,0])<np.maximum(.0,M[:,2])*2.47+W)&(abs(M[:,1])<np.maximum(.0,M[:,2])*1.741+W)
   if k in ('twig','sprig','fan'):keep&=M[:,2]<31.
   out=m[keep]
   if len(out):
    self.place(k,out)
    self.counts[k]=len(out)
  self.stamp=g.current
 def inside(self,g,t):
  h=t-ORIGIN
  E,V,f,d=model.optics(h)
  c=g.c
  fresh=g.current!=self.stamp
  if fresh:self.rebuild(g,h,E,V,f)
  L=sm(211.,328.,h);B=sm(331.,560.,h)
  stop=.039+.011*L-.038*sm(484.,552.,h)
  pupil=arr(g.pupil)*stop
  eye=E+V[:2].T@pupil
  dxy=arr(g.jitter)+pupil*f/d
  kw=dict(res=g.res,F=h,view=matrix(V),light=matrix(camera((0.,0.,0.),SUN)),radius=17.2,
          centre=E+V[2]*7.714,eye=eye,sun=SUN,lens=(f,*dxy,.0),beat=(g.a,L,B,sm(418.,514.,h)),
          sky=1,caster=0)
  if fresh:
   self.lamp.use()
   self.lamp.clear(depth=1.)
   c.enable_only(gl.DEPTH_TEST)
   uniforms(self.s,**kw)
   for k,n in self.counts.items():
    if k in ('back','small','flutter','floss'):continue
    self.parts[k][1].render(instances=n)
  self.depth.use(0)
  self.tex.use(1)
  g.main.use()
  c.enable_only(0)
  uniforms(self.env,**kw);self.tri.render(vertices=3)
  c.enable_only(gl.DEPTH_TEST)
  u=tuple([('cameo',('Motion/Saya1',max(0,min(239,g.current-4838)))),('figure',('Motion/Saya4',max(0,g.current-5152))),
       ('flora','field'),('frame7','Local/folioPlate'),('sig','Local/folioVein'),('bud','Local/folioBloom'),
       ('stem','Local/folioStem'),('spine','Refrain/garland')])
  for j,(key,tag) in enumerate(u,2):
   if key not in self.w:continue
   g.get(tag).use(j)
   kw[key]=j
  uniforms(self.w,**kw)
  for k,n in self.counts.items():
   self.parts[k][0].render(instances=n)
  for k,m in gust(h,E,V,f).items():
   self.place(k,m)
   self.parts[k][0].render(instances=len(m))
def entrance(g,t,C):
 # Pull the five petals apart. In the aperture the garden becomes visible.
 grove.plate(g,t)
 H=t-4621.
 u=slip(4616.,4693.,t)
 q=mount(g,'first_iris','garnet5_f','hortus_v')
 g.c.enable_only(gl.DEPTH_TEST)
 k=sm(4612.,4659.,t)
 z=curve(H,(-12.,.018,.001),(4.,.137,.013),(18.,.367,.016),(37.,.761,.018),(54.,1.187,.042),(72.,2.231,.039))
 x=curve(H,(-12.,.351,-.003),(2.,.206,-.009),(17.,.074,-.008),(36.,-.094,-.0013),(57.,-.016,.0016),(72.,.004,.001))
 y=curve(H,(-12.,.27,-.004),(1.,.149,-.002),(21.,.038,-.005),(46.,-.031,.0),(72.,.003,.0))
 lean=(.96-.803*k,-.649+.671*k,.3+.673*k,.019*H)
 a=-.758+.966*u-.153*sin(u*6.8)
 pupil=arr(g.pupil)*(.572*sm(4642.,4613.,t)+.024)
 uniforms(q,place=(x,y,z,a),lean=lean,outward=sm(31.,82.,H),
     sensor=(*pupil,*g.jitter),focal=-.069,polish=(.742+.303*k,.142*(1.-k),.0,.0))
 if H>=23.:
  old=g.main
  g.main=C.tmp;g.main.use();g.main.clear()
  C.inside(g,t)
  g.main=old;g.main.use()
  screen(g,'pistil',tex=(('springs',C.tmp.color_attachments[0]),),over=True,
       spread=(sm(23.,67.,H),H,x,y))
 g.c.enable_only(gl.DEPTH_TEST)
 for part,n,m,l in [(0,58,33,5),(1,16,9,5),(2,28,14,1),(3,13,6,30),(4,7,6,30),(5,6,5,88)]:
  if part>=2 and H>62.:continue
  uniforms(q,loD=(n,m,part,13.6))
  g.rect['first_iris'].render(vertices=6*n*m,instances=l)
 motes(g,t,4405,.643*sm(4691.,4660.,t),1.)
def dock(g,t):
 # The last page takes the exact pose and colours of F5269, down to the plate offset.
 h=t-5269.
 if h< -169.:return
 u=sat(1.+h/169.)
 a=curve(h,(-169.,1.61,-.021),(-114.,.722,-.013),(-73.,-.144,-.019),(-35.,-.352,.011),(-12.,.034,.012),(.0,.16,.002))
 b=curve(h,(-169.,-.392,.003),(-92.,.057,.003),(-41.,.047,-.0015),(-17.,-.028,.001),(.0,.03,.0))
 w=curve(h,(-169.,.123,.0017),(-114.,.345,.0037),(-75.,.649,.011),(-44.,.853,.003),(-17.,1.22,.03),(-6.,2.263,.148),(.0,3.17,.036))
 angle=curve(h,(-169.,-1.629,.029),(-120.,.19,.034),(-91.,.52,-.007),(-37.,-.281,-.006),(-4.,-.043,.016),(.0,.0,.0))
 rx0=curve(h,(-169.,.77,.054),(-107.,2.311,-.026),(-73.,.11,-.029),(-50.,-.39,-.003),(.0,.0,0.))
 v=.44*sin(u*6.283+.147)*sm(1.,.771,u)
 curl=1.34*sin(u*9.97)*sm(1.,.776,u)
 key=('Motion/Saya4',max(0,g.current-5152))
 folio.sheet(g,key,(a,b,w),(angle,rx0,v,curl),(*folio.EYE4,1.514,.0),xy=(.001,.0),
       colors=folio.CR,shift=(.0,.0),rel=.641,living=.139,
       sweep=-.41,phase=-1.25,axis=.321,shadow=.377)
def paint(g,t):
 if not hasattr(g,'_hortGarden'):g._hortGarden=Garden(g)
 C=g._hortGarden
 if g.current<4693:entrance(g,t,C)
 else:
  C.inside(g,t)
  motes(g,t,4693,.38*sm(532.,418.,t-4693))
  dock(g,t)
