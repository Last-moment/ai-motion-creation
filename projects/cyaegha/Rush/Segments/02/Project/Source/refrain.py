"""Cyaegha | The four leaves. 2965:3253 (60 Hz).
The eye, the hand, the bloom and the fall share one moving registration mark.
The concertina is projected from curved paper, with live per-leaf inks.
Assets: Art/Refrain/*.png. Regeneration is optional (engrave.cjs, Node + sharp).
No dependency on patched choose() or shared material state.
"""
from frame import gl,load,uniforms,vcol,sm,sat,mix,shift
from math import exp,sin,cos,pi
START,END=2965,3253
N='0c0d20';D='071a26';V='510e2c';K='10333c';R='e52e49';C='ff6d65'
J='51ffdb';T='2cb9b2';W='fff1d6';P='ffb499';G='18535c';F='080916'
EY=(.3366,.0872); BL=(.2903,.1038); HAND=(.519,.447)
E2=(.396,.149);B2=(.3528,.141)
_verts="""
uniform vec4 geo,spin;
uniform vec2 jitter;
out vec2 uv;
out vec2 plane;
out float diffuse;
void main(){
  uv=vec2(float(gl_VertexID/2)*(1./48.),float(gl_VertexID%2));
  vec2 p=(uv-.5)*geo.zw; plane=p;
  float phi=(uv.x-.5)*spin.z;
  float t=phi*.5;
  float r=abs(t)>.0001 ? p.x*sin(t)/t : p.x;
  vec2 xz=r*vec2(cos(spin.y+t),sin(spin.y+t));
  vec2 yz=R(spin.w)*vec2(-p.y,xz.y);
  float w=max(.17,1.+yz.y*.53);
  vec2 clip=R(spin.x)*vec2(xz.x,yz.x)+(geo.xy+jitter)*w;
  gl_Position=vec4(clip*vec2(1.125,2.),0.,w);
  diffuse=cos(spin.y+phi)*cos(spin.w);
}"""
_frag="""
uniform sampler2D photo,lacewing;
uniform vec4 media; // ref, scale relative to page height, local angle
uniform vec4 geo;
uniform vec3 stock,inkA,inkB,spotInk;
uniform vec4 art; // retouch / foreground ink / page detail / coverage
uniform vec4 press; // reg / posX / posY / curling light
in vec2 uv;
in vec2 plane;
in float diffuse;
out vec4 result;
float dots(vec2 co,float lum,float repeatN){
  vec2 q=R(.55)*co*repeatN;
  float d=length(fract(q)-.5);
  float a=clamp(.5*repeatN/res.y,.035,.21);
  return 1.-sm(-a,a,d-.637*sqrt(max(0.,lum*.85)));
}
void main(){
  vec2 p=pt(gl_FragCoord.xy/res);
  vec2 l=plane/geo.w;
  float edge=min(geo.z*(.5-abs(uv.x-.5)),geo.w*(.5-abs(uv.y-.5)))/geo.w;
  float aa=max(1.e-5,fwidth(edge)*.53);
  float f=pow(clamp(1.-abs(diffuse),0.,1.),.74);
  vec2 q=R(media.w)*(l-press.yz)/media.z+media.xy;
  vec4 raw=texture(photo,q);
  if(max(abs(q.x-.5),abs(q.y-.5))>.5)raw=vec4(0.);
  vec3 src=raw.rgb/max(raw.a,.004);
  float L=dot(src,vec3(.271,.615,.114));
  float lum=sm(.221,1.011,L);
  float h=mix(lum,dots(p,lum,151.),.84*sm(.005,.376,lum)*sm(1.,.54,lum));
  vec3 paper=stock;
  vec2 central=l-press.yz*.42;
  vec2 under=R(press.w*.54)*central*.85+.5;
  vec4 tk=texture(lacewing,under);
  float border=sm(.026+aa,.026-aa,edge)*sm(.022-aa,.022+aa,edge);
  float wash=sm(.31,.68,length(l*vec2(.85,1.)));
  float diagram=tk.a*sm(.5,.489,max(abs(under.x-.5),abs(under.y-.5)));
  float stipple=dots(p,.23,.86*106.);
  paper=mix(paper,inkB,.16*stipple*wash);
  paper=mix(paper,spotInk,diagram*.93*art.z);
  // Soft registration offset from the neighbouring roller.
  vec2 underco=q+vec2(.010,.0037)*press.x/media.z;
  float back=texture(photo,underco).a;
  paper=mix(paper,spotInk,.94*back*sm(.504,.499,max(abs(underco.x-.5),abs(underco.y-.5))));
  vec3 printCol=mix(inkA,inkB,clamp(h,0.,1.));
  printCol=mix(printCol,max(vec3(.0),(src-.42)*1.22+.428),art.x);
  vec3 c=mix(paper,printCol,art.y*raw.a);
  float C=sm(.004-aa,.004+aa,edge);
  c=mix(c,inkA,(1.-C)*art.z);
  c=mix(c,spotInk,art.z*max(border,sm(.014+aa,.014-aa,edge)*C));
  float rim=sm(.0025+aa,.0025-aa,edge);
  c=mix(c,inkB,rim*.76);
  float gloss=sm(.176,.004,abs(plane.x/geo.z+.29*press.w-.32));
  c*=1.-.63*f-.092*(1.-diffuse);
  c*=.96+.062*sm(-.15,.233,l.x+.32*l.y);
  c+=.082*gloss * art.z * mix(inkB,vec3(.92),.39);
  c+=.084*gloss*f;
  if(diffuse<0.)c=mix(c,mix(stock,spotInk,diagram+.22),.51);
  result=vec4(c*art.w,art.w);
}"""
def film(g,img,x,y,w,h,a=0,spin=0,curl=0,pitch=0,ref=EY,scale=3.2,roll=0,
         inks=(V,N,W,C),offset=(0.,0.),life=0.,edge=1.,alpha=1.,phase=1.,reg=1.):
 if min(w,h,alpha)<.0001:return
 key='refrainLeaf'
 if key not in g.pr:
  src=load('common')+'\n'
  pr=g.c.program(vertex_shader=src+_verts,fragment_shader=src+_frag)
  g.pr[key]=pr;g.rect[key]=g.c.vertex_array(pr,[])
  uniforms(pr,res=g.res,photo=0,lacewing=1)
 pr=g.pr[key]
 g.get(img).use(0);g.get('Refrain/garland').use(1)
 uniforms(pr,geo=(x,y,w,h),spin=(a,spin,curl,pitch),media=(*ref,scale,roll),jitter=g.jitter,
          stock=vcol(inks[0]),inkA=vcol(inks[1]),inkB=vcol(inks[2]),spotInk=vcol(inks[3]),
          art=(life,1.,edge,alpha),press=(reg,*offset,phase))
 g.c.enable_only(gl.BLEND);g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
 g.rect[key].render(mode=gl.TRIANGLE_STRIP,vertices=98)
def mark(g,n,x,y,w,a,c,alpha=1.,h=None,**kw):
 g.card('Refrain/'+n,x,y,w,h,angle=a,alpha=alpha,fx=2,hi=c,**kw)
def bar(g,x,y,L,a,c,h=.002,alpha=1.):
 g.solid(c,x=x,y=y,w=L,h=h,angle=a,alpha=alpha)
def ground(g,col):bar(g,0,0,2.,0,col,1.08)
def spark(g,x,y,w,a,c):
 g.card('Press/star',x,y,w,w*1.56,angle=a,fx=2,hi=c)
def bloom(g,x,y,w,a,ink,lines=None):
 mark(g,'bloom',x,y,w,a,ink)
 if lines:
  mark(g,'etch',x,y,w*.966,a+.024,lines,.64)
  spark(g,x,y,w*.051,a,lines)
def fast(f,n=5):return exp(-max(0.,f)/n)
def vec(r,a,x=0,y=0):return (x+r*cos(a),y+r*sin(a))
def fan(g,x,y,w,a,first,second,b=1.):
 # Four overprinted leaves and a hairline echo.
 mark(g,'garland',x,y,w,a,first,b)
 mark(g,'wisp',x,y,w*1.63,a*.48,second,.93*b,h=w)
 mark(g,'wisp',x,y,w*1.39,a*.48+3.14159,second,.76*b,h=w*.84)
 for n in [-1,1]:
  u,v=vec(w*.473*n,a+.427,x,y)
  spark(g,u,v,.039*w,a,second)
def cuts(g,turn,pos,c1,c2,u=1.):
 # Pair of hard tangents, crossed at the next cut.
 for s,d,col in ((-1,.008,c1),(1,.023,c1),(1,.036,c2)):
  x,y=vec(pos+d*s,turn)
  bar(g,x,y,3.,turn+pi*.5,col,.0015*u if d!=.023 else .005*u)
def live(g,source,num,xy):
 # Source framing is native, one frame per output frame even at large scale.
 k=1.056 if source==2 else .817
 z=(.0,.00054) if source==2 else (.0907,.091)
 return ('Motion/Saya'+str(source),num),(xy[0]*k+z[0],xy[1]*k+z[1]),k
def portrait(g,key,x,y,scale,angle,ref,low,high,reg,full=.2,off=.01,blade=(0.,-2.,2.,.001),dot=114.,alpha=1.):
 kw=dict(angle=angle,ref=ref,blade=blade)
 if off:
  g.card(key,x-off,y-off*.46,scale,fx=2,hi=reg,alpha=alpha,**kw)
 g.card(key,x,y,scale,fx=3,lo=low,hi=high,aux=(1.-full,0.,0.,0.),contrast=1.095,sat=1.175,
        pat=(.676,.391,dot*1.23,.619),alpha=alpha,**kw)
def flowerTrail(g,x,y,a,radius,t,ink,lines,seed):
 # The old print flecks travel in a curved wake. All spurts originate at the eye or fingertip.
 for i in range(12):
  v=((i+seed)*.61803399+t*.018)%1.
  strength=sm(0.,.24,v)*sm(1.,.76,v)
  theta=a+2.40*i+1.04*v+.4*sin(seed+i)
  X,Y=vec(radius*(.31+.84*v),theta,x,y)
  z=(.014+.043*(.5+.5*sin(i*4.57)))*strength
  if abs(X-x)+abs(Y-y)>.27 and .001<z and -.96<X<.96 and -.6<Y<.6:
   if i%3==0:bloom(g,X,Y,z*1.8,theta+v,ink)
   else:spark(g,X,Y,z*.76,theta,lines if i%2 else ink)
def sweep(g,h,a,col,second,sign=1):
 if h<0. or h>17.:return
 for i in (2,1,0):
  v=sat((h-i*1.5)/14.)
  d=sign*(-1.18+2.41*v)
  x,y=vec(d,a)
  bar(g,x,y,2.45,a+pi*.5,[col,second,col][i],[.089,.308,.016][i]*sin(v*pi))
  if i==1:cuts(g,a,d+.138*sign*sin(v*pi),col,second,.84)

def enquiry(g,h):
 # Wine to coral. The question is set against her undecipherable eye.
 k=fast(h,4.8);v=sat(h/72.);s=sm(9.,25.,h);strike=fast(h-18.,4.4)
 drift=sm(30.,50.,h); zip=sm(58.,74.,h)**2
 ground(g,F)
 a=.135+.12*v-.338*k-.311*drift-.265*zip
 x=.007-.21*v+.074*drift
 y=-.046+.093*v
 # A moving engraving on the black leaf.
 fan(g,.095-.15*v,y,1.465+.31*k+.54*v,.37-.43*v+.38*k,V,R)
 for si in [-1,1]:
  d=si*(.663+.091*k-.137*v)
  X,Y=vec(d,.16)
  mark(g,'bloom',X,Y,.721+.199*v,-.33*v,V,.73)
  mark(g,'etch',X,Y,.72+.199*v,-.33*v,R,.7)
 if h<18.5:
  d=sm(-1.,11.,h)
  j=sm(11.,20.,h)
  tilt=-.226+.131*d-.128*j
  z=.917+.57*k+1.34*j*j
  pos=.45*k-.07*d+.117*j
  # Open the initial folio from a near edge-on view.
  for n in (3,2,1,0):
   p=sm(n*1.3,10.+n*1.2,h)
   ang=tilt+.116*n*p
   off=.093*n*(1.-j)
   X,Y=vec(off,tilt+.96,pos,-.049)
   colors=[(R,N,W,C),(N,V,R,W),(P,N,C,R),(V,D,R,C)][n]
   film(g,'stand',X,Y,1.64*z,.567*z,ang,
        -.08-1.13*(1.-p)-.37*j+.03*n,-.292-.76*(1.-p),-.21+.17*d,EY,6.43,-.231,
        colors,(-.349+.312*k-.06*d+.573*j**1.61,.0),.0,.92,phase=h*.074)
  mark(g,'hook',pos+.537+.517*j,.014,.781*z,tilt-.063,W,.947)
  mark(g,'spur',pos+.401,-.069,.843*z,tilt+.13,J,h=.45*z)
  cuts(g,tilt+.5*pi,.371*z,R,C)
  if h<11:sweep(g,h+6.,-.37,F,R)
  return
 # Aim the apex of five turning leaves toward the pupil. A single mint dot identifies it.
 kick=fast(h-19.,6.4)
 turn=sm(49.,68.,h)
 aperture=.42+.581*kick-.192*drift+.149*turn
 for n in (-2,2,-1,1):
  ang=a-.187*n-.21*n*strike+.291*n*turn
  X,Y=vec(n*aperture,.136-.143*drift,x,y)
  X+=.51*n*zip;Y+=.07*abs(n)
  colors=[(R,V,C,F),(P,V,R,N),(V,N,C,W),(F,V,R,C)][n%4]
  film(g,'stand',X,Y,.813,.977,ang,(.15+turn*.376)*n-.23+.69*kick,-.52*n,-.08*n,
       [BL,EY,BL,HAND][n%4],3.14+abs(n)*.43,.18*n,colors,(-.04*n,-.114),phase=v*n*3,alpha=.88-.153*drift)
 key,ref,scale=live(g,4,g.current-2965+95,EY)
 u=sat((h-20.)/52.)
 start=fast(h-20.,4.7)
 bulk=fast(h-36.,5.) if h>35.5 else 0.
 push=.45*sm(18.,36.,h)
 w=(6.63+2.11*start-push+1.083*u-3.755*drift+.546*bulk+2.943*zip)/scale
 x=.135+.114*kick+.117*u-.071*drift-.511*zip+.061*turn
 y=.018+.064*drift+.098*zip-.047*u+.079*turn
 ang=a-.24-.375*kick+.401*drift+.119*bulk+.14*sin(u*3.95)
 limit=1.16+.032*sin(v*7.)
 blade=(-a,-limit,limit,.001)
 # Keep her face readable as the pages pass under the main ink.
 g.card('pixel',x,y,1.492,1.86,fx=11,hi=F,alpha=.627*drift)
 portrait(g,key,x,y,w,ang,ref,N,W,R,.233+.652*drift,.014+.024*start,blade)
 iris=.81+.52*kick-.41*drift+.32*bulk
 mark(g,'wisp',x-.132,y+.134,iris*1.69,a+.06,J,.87,h=iris*.77)
 mark(g,'wisp',x+.272,y-.21,iris*1.97,a+.04,C,.93,h=iris*.57)
 spark(g,x+.017,y+.024,.024+.069*start+.037*bulk,ang,J)
 if h>32:
  show=sm(32.,40.,h)*(1.-zip)
  mark(g,'hook',-.59-.41*(1.-show)+.115*u,-.022,.713+.14*bulk,a-.09,J,.91*show)
  mark(g,'spur',-.457,-.119,.75+.44*bulk,a+.121,W,show,h=.47)
  flowerTrail(g,x,y,.18,.63+.25*bulk,h,W,C,9)
 if 28<h<46:
  v0=sat((h-28.)/16.)
  X,Y=vec(-1.11+2.22*v0,a+1.39)
  film(g,'stand',X,Y,2.293,.251*sin(pi*v0),a-.18,
       -.36+.73*v0,.93-1.43*v0,.26-.479*v0,HAND,15.11,-.103,(R,V,C,W),(.03,.058),phase=v0*2.91)
  X,Y=vec(-1.19+2.22*v0,a+1.39)
  bar(g,X,Y,2.6,a-.182,R,.021*sin(pi*v0))
 if h>60:sweep(g,h-60.,a-.291,C,V,-1)
def reach(g,h):
 # A snapped change in direction. The only clean spot of scarlet is caught by her glove.
 k=fast(h,4.4);v=sat(h/72.)
 p=sm(4.,24.,h);q=sm(30.,49.,h);r=sm(52.,73.,h)
 ink=V if h<18.5 else K
 ground(g, W if h>=18.5 else R)
 a=-.226-.149*k+.34*v+.116*q-.476*r*r
 # Etched petals continue across the turned page.
 side=1.38-.36*p+.51*q
 mark(g,'etch',.644+.147*k+.1*v,.023,side,a-.19,V if h<18.5 else T,.574)
 mark(g,'garland',-.417-.123*v,.083,1.581+.39*k,-.4+.43*v,C if h<18.5 else 'efbbaa',.85)
 if h<18.5:
  tilt=sm(12.,19.,h)
  pivot=.217*k+.059-.112*v
  for n in (-2,2,-1,1,0):
   pos=.41*n*(1.-.146*p)
   x,y=vec(pos,a,pivot,0)
   x+=.38*k
   colors=[(N,V,W,C),(V,D,C,P),(W,V,P,N),(N,V,C,R),(R,N,P,W)][n]
   film(g,'stand',x,y,.431+.11*(n==0),1.57,
        a+.089*n*k,.42*n-.35*k+1.34*tilt,-.54*n*.28-.46*k,.15,
        HAND if abs(n)!=2 else EY,2.93 if abs(n)!=2 else 3.19,
        .256*n+.16-.149*p,colors,(-n*.073+.118*k,.046+.09*n),phase=h/14.)
  spark(g,pivot+.05,.063,.05+k*.11,.16,J)
  mark(g,'spur',pivot-.207,-.104,.94,a,J,h=.625)
  if h<7.:sweep(g,h+12.,-.41,C,V,-1)
  return
 # A dark line along the ribbon leads directly to the open hand.
 impulse=fast(h-19.,4.)
 b=fast(h-36.,4.7) if h>35.5 else 0.
 dx=-.011+.194*impulse-.218*q+.58*r*r
 dy=-.102+.071*impulse+.104*q-.156*r*r
 ang=.169-.145*v+.184*impulse-.241*q+.751*r*r
 z=7.13+1.85*impulse-1.01*p-1.442*q+.827*b+3.8*r**3
 # The crossing is a second registered ink pass behind the hand.
 for i in (1,-1):
  d=i*(.367-.032*q+.125*impulse-.127*r*r)
  x,y=vec(d,a+.5*pi)
  bar(g,x,y,2.76,a,ink,.021)
  cuts(g,a+pi/2,d,ink,T)
 # The physical glove ends at (941,809). Crop the cape into a long sharp leaf.
 phi=-a-pi*.5
 edge=.279+.119*impulse+.038*p-.04*q-.135*r*r
 blade=(phi,-edge,edge,.0014)
 bar(g,0,0,2.67,a,K,edge*2.+.018)
 g.card('stand',dx,dy,z,angle=ang,ref=HAND,fx=1,lo='061e2c',hi='d2ffea',blade=blade,pat=(.766,.27,135.,.575))
 g.card('stand',dx,dy,z,angle=ang,ref=HAND,tint='ecfff4',blade=blade,alpha=.16+.17*q,contrast=1.168)
 # Make the fingertip the moving world origin for the caught bloom.
 x,y=shift(ang,((.5216-HAND[0])*z,(HAND[1]-.4495)*z));x+=dx;y+=dy
 ax,ay=vec(.085+.184*impulse+.286*q-.489*r*r,-.46+.2*q+.51*r,x,y)
 sz=.178+.141*impulse+.251*q+.158*b+.416*r*r
 spin=-.22+v*1.72
 if h>=54.:
  X,Y=meet(g,h-72.)
  bind=sm(59.,72.,h)
  ax=mix(ax,X,bind*sm(57.,72.,h))
  ay=mix(ay,Y,bind)+.073*sin(bind*pi)
  # The hand lets the colour go before the page turns.
  ax-=.312*sin(bind*pi)
  sz=mix(sz,.774,bind)
 if h>31:
  mark(g,'wisp',ax+.067,ay+.087,sz*3.2,.099+v*.11,R,.83*sm(31.,37.,h)*sm(70.,64.,h),h=sz*2.2)
 caught(g,ax,ay,sz,.34+q*.7+r*r*.47,W if h>65 else D,spin,sm(32.,40.,h)*.82)
 mark(g,'spur',ax-.122,ay-.039,.592+.42*b,-.031+.042*v,W,h=.27)
 flowerTrail(g,ax,ay,-.414,.69+.21*b+1.14*r,h,R,G,5)
def meet(g,h):
 # At the join the ink has the same on-screen bearing on both sides of the cut.
 k=fast(h,5.9);v=sat(h/72.);p=sm(2.,18.7,h)
 u=sm(-18.,.0,h);s=sm(-13.,.0,h)
 a=-.337+.553*p-.193*v+1.06*(1.-u)
 key,ref,sc=live(g,2,18+g.current-3109,E2)
 if h>=-.42:
  for n in (-1,1):
   colors=(V,N,P,R) if n==1 else (J,K,W,R)
   film(g,key,.611*n,.08,.977,1.074,.14*n-.24,
        .31*n-.37*k,.926*n,.049,ref,3.59+v,-.096-.37*n,colors,(-.137,-.081),phase=.252*h)
 elif h> -16.:
  film(g,key,1.64-1.215*s,.215-.304*s,.912,1.54,.541-.899*s,
       1.41-1.815*s,.647+.09*s,-.177,ref,2.67,-.12,(C,N,W,R),(.067,-.084),phase=s*3)
 X=.102*k+1.74*(1.-u);Y=.026+.081*(1.-s)
 w=1.01+.28*p;height=1.211+.339*(1.-u)
 yaw=-.42-.716*k-.254*p-.08*(1.-s)
 fold=-.56-.131*p+1.8*(1.-s)
 pitch=.11-.347*(1.-u)
 scale=3.5+1.23*p
 film(g,key,X,Y,w,height,a,yaw,fold,pitch,ref,scale,.13,(V,F,J,C),(.0,.054),phase=v+u)
 # Project the position of her veil through the same curl as the printed sheet.
 bx,by=shift(-.13,((B2[0]-E2[0])*sc*scale,(B2[1]-E2[1])*sc*scale))
 bx*=height;by=(by+.054)*height
 arg=.5*bx*fold/w;rad=bx*sin(arg)/arg if abs(arg)>.0001 else bx
 xx=rad*cos(yaw+arg);zz=rad*sin(yaw+arg)
 yy,zz=shift(pitch,(-by,zz));xx,yy=shift(a,(xx,yy))
 return (X+xx/(1.+.53*zz),Y+yy/(1.+.53*zz))
def caught(g,x,y,size,a,key,spin,vis):
 # The red print is always in front of the page which it lands upon.
 bloom(g,x-.004,y-.006,size*1.082,a,F)
 bloom(g,x,y,size,a,R,P)
 mark(g,'garland',x,y,size*1.52,spin,key,vis)
def blind(g,h):
 # The bloom seems to find her before she can touch it.
 k=fast(h,4.9);v=sat(h/72.)
 p=sm(2.,19.,h);q=sm(31.,48.,h);r=sm(52.,74.,h)
 a=-.337+.553*p-.193*v+.192*q-.68*r*r
 ground(g,N)
 fan(g,-.23+.174*v,0.,1.18+.47*k+1.5*q,a*.7+.36,T,K,.71)
 key,ref,sc=live(g,2,18+g.current-3109,E2)
 if h<18.5:
  x,y=meet(g,h)
  sl=.013+.289*k+.476*(1.-p)
  caught(g,x,y,sl,1.51+p+.76*(1.-k),W,1.5-p-k*.43+.43,.72-.17*p)
  mark(g,'spur',x-.122,y-.039,.592*(1.-p),.021+.41*p,W,h=.27)
  return
 hit=fast(h-19.,5.3)
 press=fast(h-36.,4.) if h>=36. else 0.
 x=.13-.059*v-.19*hit-.271*q+.32*r
 y=.026+.09*hit-.052*q+.136*r
 z=(6.86-1.12*v+1.631*hit-3.21*q+.58*press+2.31*r*r)/sc
 ang=.04+.039*p-.183*hit-.253*q-.329*r+.211*sin(8*v)
 # five leaves echo the petal rotation, each an independent exposure.
 angle=a-.19-.47*v
 rad=.261+.16*hit+.049*v+.146*press-.096*r
 for i in range(5):
  turn=sm(49.+i*1.4,61.+i*1.4,h)
  spin=angle+2*pi*i/5+.807*turn
  X,Y=vec(rad+.066*abs(i-2),spin,x-.042,y)
  col=[(C,V,N,W),(P,V,R,N),(D,K,J,W),(V,V,R,W),(J,N,T,F)][i]
  film(g,key,X,Y,.48+.119*q,.899+.19*press,spin-pi*.5-.234,
       .474+.645*r+.131*hit+.859*turn,.881-.731*q,.12-.16*q-.337*turn,
       ref,2.404+.96*v,spin+.173,col,(.0,.075+.016*v),.0,1.,.72+.21*press,phase=spin)
 core=.278+.084*hit+.517*q+.087*press+.327*r
 # A pair of tangent slits widens from the eye into the whole pose.
 aa=-.089+.14*v+.114*q+.326*r
 if q<1.:
  bar(g,0,0,2.78,aa,D,core*1.98,1.-q)
  for s in (-1,1):cuts(g,aa+.5*pi,core*s,J,R)
 blade=(-aa-.5*pi,-core,core,.001)
 g.card('pixel',x,y,1.643,1.42,fx=11,hi='080a1b',alpha=.721*q)
 portrait(g,key,x,y,z,ang,ref,D,W,J,.347+.51*q,.011+.026*hit,blade,129.)
 # A red blossom is printed once, in register with her flower, then peeled loose.
 rx,ry=shift(ang,((B2[0]-E2[0])*sc*z,(E2[1]-B2[1])*sc*z))
 pos=(x+rx,y+ry)
 size=.053*sc*z+.04*hit
 fade=sm(37.,29.,h)
 if fade>.001:
  mark(g,'wisp',pos[0]-.043,pos[1]+.081,size*1.91,-.122+.73*v,R,fade,h=size*.4)
  spark(g,pos[0],pos[1],size*.096*fade,ang,R)
 mark(g,'wisp',pos[0]-.01,pos[1]+.163,.73+.46*hit+.51*press,ang-.075,R,.91,h=.359)
 mark(g,'spur',pos[0]-.05,pos[1]-.032,.456+.36*press,ang,J,.855,h=.15)
 if h>35:
  mark(g,'wisp',x+.076,y-.32,1.51+.56*press,-.191-.64*q,J,.947,h=.99)
  flowerTrail(g,x,y,.271,.61+.25*press,h,W,C,1)
 if h>56.:
  # Three tear-lines pivot around the eye.
  for i in range(3):
   turn=-.45+i*.881+.37*r
   d=(.982-.94*r)*(-1 if i==1 else 1)
   X,Y=vec(d,turn)
   bar(g,X,Y,2.7,turn+pi/2,[J,R,F][i],r**3*(.02+.073*i))
   if i==2:
    cuts(g,turn,d+.078*r,J,T,r)
    mark(g,'spur',X-.126,Y-.032,.787*r,turn+pi/2-.046,W,.93*r,h=.431*r)
def falling(g,h):
 # Release. Pull out through six shutters and leave a single tiny proof in the dark.
 k=fast(h,4.8);v=sat(h/72.)
 p=sm(0.,18.,h);q=sm(33.,53.,h);r=sm(52.,72.,h)
 key,ref,sc=live(g,2,18+g.current-3109,E2)
 ground(g,F)
 a=.113-.79*k-.323*p+.628*q-.611*r*r
 if h<18.5:
  # A curved concertina collapses in alternating directions.
  u=sm(7.,20.,h)
  for i in (-3,3,-2,2,-1,1,0):
   direction=(-1.)**i
   xx=i*(.287-.148*u)
   x,y=vec(xx,a)
   colors=[(K,N,W,J),(R,N,P,W),(N,F,T,J)][i%3]
   film(g,key,x,y,.374+.176*u,1.44+.26*k,
        a-.043*i,.58*direction*(.8+.61*k)+.67*u,-.406*direction,.154*k,
        ref,2.098+.29*i+2.05*u,.209*i+.111,colors,(.101*i,.048-.13*p),
        .33 if i==0 else 0.,1.,phase=i+v)
  mark(g,'garland',0,.0,1.26+.69*k-.35*u,a-.62*p,P,.224)
  mark(g,'spur',-.227,.013,1.316+.4*k,a+.056,J,h=.724)
  return
 hit=fast(h-19.,5.7)
 press=fast(h-36.,5.1) if h>35.5 else 0.
 z=1.686+.91*hit-.369*v-.346*q+.164*press-1.026*r*r
 tilt=-.317-.229*hit+.641*q+.77*r**1.5
 x=-.066-.078*hit-.133*q+.191*r*r
 y=.199-.144*hit+.107*q-.316*r*r
 px=.045+.067*hit-.086*v;py=.012-.03*v
 if r<.968:
  fan(g,px,py,z*1.017,1.06*a+.324*v,T,R,.375*(1.-r))
  # A crown behind the pose, turning edge on as she falls.
  for j in range(7):
   tiltA=2*pi*j/7+.312+a-.63*q
   rad=.478+.121*hit+.047*press+.154*q+.864*r*r
   X,Y=vec(rad,tiltA,px,py)
   col=[(K,D,T,J),(N,F,T,J),(N,K,W,T),(D,N,T,R)][j%4]
   film(g,key,X,Y,.37+.11*hit+.075*q,.673+.27*hit+.117*press,
        tiltA+pi*.5+.245+.193*q,.271+.42*hit+.858*r,.69-.45*press,-.346,
        ref,2.12+.79*v,.13*j,col,(0.,.043),.0,1.,.821*(1.-r),phase=tiltA)
  # A cyan lunar disk behind the protagonist.
  rad=.401+.17*hit+.061*q-.473*r*r
  if rad>.012:
   g.card('pixel',px,py,2*rad,2*rad,fx=4,tint=K,aux=(1.,0.,0.,0.))
   mark(g,'garland',px,py,1.97*rad,1.24-a,W,.422)
  flowerTrail(g,px,py,a,.622+.52*press+1.41*r,h,C,J,4)
  for i in (0,1,2):
   A=a+.942+2.28*i+.212*v
   radius=(.45+.064*hit+.195*press+.12*i+.773*r)
   X,Y=vec(radius,A,px,py)
   if abs(Y)<.69 and abs(X)<1.1:
    bloom(g,X,Y,[.093,.201,.128][i]*(1.+.67*press+.37*hit),A+v,R,P)
 if z>.02:
  portrait(g,key,x,y,z/sc,tilt,ref,K,W,J,.967-.391*r,.008+.018*hit,alpha=1.-r**5)
 if r<.961:
  mark(g,'wisp',px,py+.058,2.181+.717*hit-.735*r,a-.225,J,(.728-.184*q)*(1.-r),h=.984)
  mark(g,'wisp',px,py-.086,1.51+.38*press,a+.216+pi,W,.487*(1.-r),h=.63)
 if h>53:
  # The last register mark is left behind as the leaves recede.
  anchor=sm(53.,62.,h)
  z=.011+.193*(1.-r)
  mark(g,'garland',px,py,z*1.76,a+.54,J,anchor*(1.-r))
  spark(g,px,py,.093*anchor*sm(73.,65.,h),a,J)
  bar(g,px,py,1.87*(1.-r),a*.21,J,.0014,anchor*sm(73.,67.,h))
def paint(g,t):
 block=max(0,min(3,(g.current-START)//72))
 h=t-(START+72*block)
 (enquiry,reach,blind,falling)[block](g,h)
def effect(j,params):
 b,h=divmod(j-START,72)
 hit=fast(h,3.)+.79*fast(h-19,2.7)*(h>=19)+.47*fast(h-36,2.2)*(h>=36)
 spin=sm(65.,73.,h)**3 if b!=3 else 0.
 # Preserve the sharp screen texture when the shutter lands.
 params.update(chem=(.131,.081,.78+2.12*hit+2.43*spin,.06),
               color=(1.035,1.061,1.016,0.),
               smear=(.014,.021,.137*hit+.136*spin,0.),
               burn=(1.,.96,.81,0.),slice=(0.,40.,0.,.3),
               fade=(0.,0.,0.,0.),slit=(0.,0.,0.,0.))
 return params
