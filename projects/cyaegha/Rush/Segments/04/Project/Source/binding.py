"""Two last movements. Five petals open over the seal. The record slips back into its sleeve."""
from vellum import *
import end_sculpt as model
import afterprint as ap
from collections import defaultdict
def strike(t):
 return max(hit(t,f,d)*v for f,d,v in ((8077,4.,.73),(8095,4.7,.86),(8104,3.2,.81),(8113,3.2,.93),(8122,4.4,1.),
        (8140,3.8,.91),(8149,5.47,1.13),(8162,11.,.29),(8209,16.,.142),(8305,28.,.081)))
def shutter(j):
 return .247 if 8082<=j<=8094 else (.201 if 8148<=j<=8155 else .336 if j<8155 else .472)
def effect(j,p):
 k=strike(j)
 final=hit(j,8149,5.1)
 phase=sm(8125.,8176.,j)
 p.update(chem=(.17,.118+.094*k,.671+.474*k+.607*final,.032-.011*phase),
  color=(1.024,1.047-.042*phase,1.017,.0),
  burn=(.992,.871,.832,.031*k+.134*final),
  smear=(.0,.0,.041*k+.026*final,0.),
  fade=(sm(8385.,8519.,j),0.,.0,.0))
def burst(g,t):
 h=t-8077.
 x,y,size,angle,pitch,yaw=ap.silentPose(t)
 size+=.314*sm(3.,17.,h)
 angle+=.315*sm(1.,16.,h)
 pr=mount(g,'scatterBloom','binding_f','binding_v')
 g.c.enable_only(gl.DEPTH_TEST)
 eye=arr(g.pupil)*.018
 uniforms(pr,place=(x,y,size,angle),lean=(pitch,yaw,.91,(t-8059.)*.036),timeSinceStrike=h-2.,
        sensor=(*eye,*g.jitter),focal=-.168,polish=(1.033+.146*g.a,.0,g.a,.0))
 for kind,X,Y,n in [(0,52,36,5),(1,19,9,5),(2,21,13,1),(3,13,6,32),(4,8,7,32),(5,7,5,89)]:
  if h>17 and kind in [2,3]:continue
  uniforms(pr,loD=(float(X),float(Y),float(kind),3.))
  g.rect['scatterBloom'].render(vertices=6*X*Y,instances=n)
def trajectory(h):
 # Optical track and sleeve separation are animated separately.
 w=curve(h,(-1.,1.306,.031),(10.,1.641,.019),(17.,1.978,.061),(27.,2.643,.112),(32.,2.949,.028),
     (36.,2.857,-.075),(45.,1.372,-.064),(52.,1.184,.011),(63.,1.689,.06),
     (71.,2.943,.015),(72.,2.961,-.004),(74.,2.946,-.036),(79.,1.762,-.211),(86.,1.216,-.036),
     (95.,1.021,-.011),(120.,.909,-.0017),(181.,.873,-.00023),(313.,.852,-.00018),(450.,.83,-.00021))
 a=curve(h,(0.,.087,.022),(18.,.362,.019),(26.,.611,.073),(37.,1.369,.052),
     (46.,1.493,-.049),(58.,.122,-.113),(63.,-.224,-.014),(72.,-.087,.002),(74.,-.085,.0021),(83.,.02,.0043),
     (111.,.064,.0002),(169.,.009,-.00029),(264.,-.0011,.000001),(438.,0.,0.))
 u=curve(h,(0.,.027,.001),(18.,-.086,-.014),(29.,-.213,.002),(37.,-.107,.021),
     (52.,.089,.003),(65.,-.031,-.009),(72.,-.072,.001),(95.,-.044,.0008),(172.,-.004,.0002),(237.,.0,.0))
 v=curve(h,(0.,-.081,.001),(20.,.026,.008),(32.,.177,.008),(45.,.161,-.014),(61.,-.09,-.008),
     (71.,-.051,.004),(111.,.012,-.0001),(198.,.0,.0))
 spin=curve(h,(0.,.357,.069),(18.,1.827,.086),(27.,2.964,.19),(36.,4.517,.184),(45.,5.827,.15),
     (57.,7.177,.074),(63.,7.651,.094),(76.,8.682,.047),(96.,9.224,.014),(136.,9.478,.003),(181.,9.523,.0))
 dx=curve(h,(-1.,.0,.0),(10.,-.011,-.001),(18.,.057,.016),(29.,.438,.061),
     (36.,.762,.011),(46.,.171,-.046),(53.,-.171,-.039),(63.,-.204,-.014),
     (72.,-.347,-.006),(74.,-.351,-.002),(80.,-.48,.004),(95.,-.343,.006),(116.,-.26,.002),(140.,-.158,.005),(177.,-.019,.0012),(201.,0.,.0))
 dy=curve(h,(0.,.0,.0),(18.,.017,.006),(27.,.173,.016),(36.,.017,-.057),
     (45.,-.211,-.002),(55.,-.048,.029),(63.,.081,-.017),(72.,-.611,.002),
     (74.,-.607,.009),(81.,-.134,.031),(94.,-.043,.003),(120.,.001,.00035),(150.,.0,.0),(211.,.0,.0))
 gap=curve(h,(0.,1.56,.0),(43.,1.46,-.017),(54.,1.126,-.017),(61.,1.003,-.018),(67.,.767,-.067),
     (72.,.461,-.006),(74.,.454,-.002),(81.,.424,.004),(95.,.514,.002),(119.,.469,-.005),(159.,.089,-.005),
     (185.,.011,-.00071),(201.,.0,.0))
 gapx,gapy=shift(a,(gap*w,.0))
 end=sm(95.,188.,h)
 cx=(dx+gapx)*(1.-end)
 cy=(dy+gapy)*(1.-end)
 return ((dx,dy),(cx,cy),w,a,(u,v),spin)
def plant(parts,h):
 def place(tag,M,extra=0.,dye=0.,wave=0.):
  M[3,:3]=(extra,dye,wave)
  parts[tag].append(M)
 place('garden',trs())
 place('brace',trs((0.,0.,0.),1.,.018+h*.00058+.29*exp(-h/77.)))
 for s in [-1,1]:
  for i,(x,y,z,k,r,p,dye) in enumerate([
   (.627,.406,-.087,.129,-.18,.78,.17),(.703,.314,-.086,.072,.62,.23,.0),
   (.574,.473,-.073,.071,-.47,-.52,.69),(.569,.19,-.086,.042,.47,.71,-.41),
   (.891,.088,-.17,.143,-.23,.27,-.57),(.822,.15,-.097,.067,.667,.82,-.32),
   (.766,-.357,-.14,.189,.448,.444,.66),(.597,-.363,-.119,.092,-.527,.427,.162),
   (.837,-.213,-.123,.062,-.461,.574,-.32),(.889,-.38,-.043,.063,.17,.08,.37),
   (.69,-.524,-.121,.072,.08,.41,.14),(.961,-.243,-.079,.112,.46,.579,.34),
   (.96,.253,-.221,.152,.118,-.333,.73),(.541,-.489,-.101,.115,-.21,.297,.27),
   (.949,.436,-.108,.071,.444,.321,.18)]):
   ph=i*1.589+s*4.794
   light=.023*sin(ph+.021*h)+.23*sin(ph+.073*h)*exp(-h/71.)
   X,Y=(s*x+.013*sin(i+1.),s*y+.027*cos(i*1.487))
   R=rz(ph+light)@rx(r+light)@ry(s*p)
   place('flower',trs((X,Y,z),k,R),i,dye+.158*sin(i+s),ph)
   for j in range(3):
    angle=ph+j*2.39996+.28
    R=rz(angle)@rx(-.36+light*1.61)@ry(.14*sin(ph+j))
    place('leaf',trs((X,Y,z+.091),k*(1.492+.131*sin(angle)),R),i,dye,ph)
 for k in range(24):
  a=k*pi/12.+.103+h*.00019
  w=.831+.037*cos(a*12.+h*.006)
  place('bud',trs((cos(a)*w,sin(a)*w,.08),.078,rz(a-.39)))
class Cabinet:
 def __init__(self,g):
  self.fbo=g.buffer(depth=True)
  c=g.c
  base=load('common')+'\n'+load('end_light')+'\n'
  self.w=c.program(vertex_shader=base+load('end_v'),fragment_shader=base+load('end_f'))
  self.s=c.program(vertex_shader=base+load('end_s'),fragment_shader=base+'void main(){}')
  self.depth=c.depth_texture((2048,2048))
  self.depth.repeat_x=self.depth.repeat_y=False
  self.shadow=c.framebuffer(depth_attachment=self.depth)
  self.items={}
  for k,(v,f) in model.collection().items():
   vb=c.buffer(v.tobytes());ib=c.buffer(f.tobytes())
   inst=c.buffer(reserve=12288,dynamic=True)
   vao=c.vertex_array(self.w,[(vb,'3f 3f 4f','vert','norm','meta'),(inst,'16f/i','pose')],ib)
   dp=c.vertex_array(self.s,[(vb,'3f 28x','vert'),(inst,'16f/i','pose')],ib)
   self.items[k]=vao,inst,dp
  self.stamp=-1
 def draw(self,g,h,cam,tilt,sweep):
  parts=defaultdict(list)
  plant(parts,h)
  c=g.c
  for k,items in parts.items():
   vao,poses,dp=self.items[k]
   poses.write(np.asarray(items,dtype='f4').transpose(0,2,1).tobytes())
  c.enable_only(gl.DEPTH_TEST)
  if self.stamp!=g.current:
   self.shadow.use()
   self.shadow.clear()
   for k,items in parts.items():self.items[k][2].render(instances=len(items))
   self.stamp=g.current
   g.main.use()
  self.depth.use(0)
  pupil=arr(g.pupil)*(.014+.012*sm(2.,1.,cam[2]))
  uniforms(self.w,cam=cam,rays=(*g.jitter,*pupil),tilt=tilt,song=(h,sweep,g.a,1.),key=(-.79+.111*sin(.027*h),.69,-1.),canopy=0)
  for k,items in parts.items():self.items[k][0].render(instances=len(items))
def paper(g,x,y,w,a,tilt,rounded):
 size=1.353*w
 surface(g,'paper_shadow',x+.018*w,y-.035*w,size,size,a,tilt,shade=(float(rounded),.992,1.,.364 if rounded else .392))
def close(g,t,C):
 h=t-8077.
 (x,y),(cx,cy),w,a,tilt,spin=trajectory(h)
 u=sm(39.,89.,h)
 L=min(1.,.731+sm(1.,21.,h)*.269)
 sweep=curve(h,(0.,-.483,-.02),(32.,-.782,.014),(70.,.51,.047),(84.,.774,-.016),(126.,-.106,-.014),
           (168.,-.728,-.016),(239.,-.919,.001),(389.,-.781,.002))
 A=(mix(x,cx,u),mix(y,cy,u),w,a)
 screen(g,'codafloor',tex=(('cloth','field'),),cam=A,tone4=(L,sweep,0.,h))
 C.draw(g,h,A,tilt,sweep)
 if h<177.:
  paper(g,x,y,.971*w,a,tilt,True)
  shine=.883-.336*sin(h*.074)+.153*cos(.049*h)-a
  surface(g,'lacquer',x,y,w*.973,w*.973,a,tilt,tex=(('stamp','Rosin/Label'),('lace','Rosin/Lace'),('region','field')),
         vinyl=(spin,shine,.975,.616-.217*sin(.043*h)),printP=(.087,g.a,.0,.0))
 paper(g,cx,cy,w,a,tilt,False)
 surface(g,'sleeve4',cx,cy,1.198*w,1.198*w,a,tilt,
    tex=(('jacket','Jacket'),),satin=(a,sweep,1.,h),border=(0.,0.,.73,1.))
 if h<188.:
  g.scatter(h,x*.37,y*.11,.22+1.55*out(h/188.,2.),-.26+.014*h,.448,.667*sm(0.,11.,h)*sm(188.,77.,h),0,129,172)
def paint(g,t):
 h=t-8077.
 if not hasattr(g,'_finale'):g._finale=Cabinet(g)
 C=g._finale
 if h<21.:
  ap.quiet(g,t,petal=False)
  old=g.main
  g.main=C.fbo
  g.main.use()
  g.main.clear()
  close(g,t,C)
  g.main=old
  old.use()
  screen(g,'end_over',tex=(('over4',C.fbo.color_attachments[0]),),over=True,
    amount=(sm(1.,21.,h),h,1.,1.))
 else:
  close(g,t,C)
 if h<27.:
  old=g.main
  g.main=C.fbo
  g.main.use()
  g.main.clear()
  burst(g,t)
  g.main=old
  old.use()
  screen(g,'end_over',tex=(('over4',C.fbo.color_attachments[0]),),over=True,amount=(1.,h,.0,sm(27.,18.,h)))
 motes(g,t,8077,.51*sm(0.,21.,h)*sm(418.,311.,h),.66)
