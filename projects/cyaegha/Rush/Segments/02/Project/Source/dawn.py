"""Cyaegha · the spell between the disappearance of the kick and its return."""
from vernal import *
def shutter(j):
 if j<3652:return .476
 if j<3829:return .532
 if j<3973:return .299
 return .437
def effect(j,p):
 drop=hit(j,3541,11.73)
 breath=sm(3789.,3829.,j)**4
 jolt=hit(j,3829,5.7)
 pulse=decay((j-3577)%72,6.43)*float(3577<=j<4117)
 if j<3973:
  p.update(chem=(.153,.116+.061*drop+.047*pulse,1.079+1.549*breath+1.042*jolt,.037),
     color=(1.045,1.013,.987,0.),smear=(-.254,.137,.077*drop+.117*breath+.088*jolt,0.),
     burn=(.937,.951,1.,.759*drop+.104*breath+.131*jolt))
 else:
  hit0=hit(j,3973,5.71);kick=hit(j,4117,7.27)
  hit1=hit(j,4153,4.32)+hit(j,4189,4.52)+hit(j,4225,3.69)
  pre=sm(4092.,4117.,j)**3*(j<4117)
  p.update(chem=(.168,.131+.064*pulse+.153*kick,1.014+1.379*hit1+2.49*kick+1.5*pre,.041),
    color=(1.091,1.109,.967,0.),smear=(-.031,.083,.126*hit0+.12*pre+.336*kick+.092*hit1,0.),
    burn=(.955,.963,1.,.141*hit0+.255*pre+.333*kick))
def skyExposure(g,j):
 # First part of the sky is seen far behind the character, then the camera passes the window.
 n=201
 if getattr(g,'azCount',0)==0:
  g.get(('Azure',0))
  g.azCount=int(g.clip['Azure'].n)
 n=g.azCount
 if j<3829:
  f=(j-3541.)*(n-144.)/288.
  k=int(max(f,0.));A=('Azure',k);B=('Azure',k+1)
  return A,B,f-k
 else:
  a=int(n-144+j-3829);return ('Azure',a),None,0.
def floatScene(g,t):
 j=g.current
 h=t-3541;u=slip(3541,3829,t)
 release=out(h/105,4.1)
 actorIn=sm(3629.,3693.,t)
 face=sm(3651.,3693.,t)
 vel=sm(3734.,3829.,t)
 expose=sm(3781.,3829.,t)**2
 x=-.038+.098*release+.068*u-.228*expose
 y=.021+.056*math.sin(3.7*u)-.048*vel
 a=-.193+.268*release+.11*u-.211*expose
 bend=sm(3790.,3829.,t)**1.74
 x=mix(x,.023,bend);y=mix(y,.02,bend);a=mix(a,.128,bend)
 blur=3.81+.714*release+.751*face-5.14*expose
 skyA,skyB,blend=skyExposure(g,j)
 lens=mix(1.75-.367*u+.353*expose,1.371,bend)
 grade=mx((1.011,.462+.316*u,.157+.133*u,.56),(1.,.19,.047,.069),bend)
 air(g,skyA,mix(blur,.317,bend),(x,y,lens,a),grade,alt=skyB,amt=blend)
 motes(g,t,3541,.799)
 # An uncut focus pull: the near corolla crosses the lifted hand in projection.
 if j>=3632:
  elapsed=t-3632
  get=('Motion/Saya1',12+j-3632)
  ease=sm(3632.,3703.,t)
  glide=slip(3685.,3829.,t)
  leave=sm(3795.,3828.,t)**2
  ax=1.874-1.697*out(ease,2.)-.176*glide-.468*leave
  ay=.051+.038*ease-.126*glide-1.153*leave
  ang=-.103+.217*ease-.241*glide-.231*leave
  z=1.947+.283*(1.-ease)-.286*glide+1.017*glide**3+1.463*leave
  focus(g,ax+.066,ay-.178,z*.873,'544276',.277*actorIn)
  sunlit(g,get,ax,ay,z,ang,(.600,.329),1.027,3.5*(1.-face)**1.6,2.014*glide,sm(3632,3664,t))
 if j<3728:
  var=sm(3611.,3718.,t)
  bx=.015-.263*release-.213*sm(3580.,3635.,t)-1.094*var**2
  by=-.006+.131*sin(h*.039)-.132*release+.883*var**1.8
  s=2.081-1.246*release-.321*sm(3598.,3685.,t)+.762*var**3
  rx=-.091+.563*release-.841*sm(3601,3697,t)
  ry=.157+.31*release+.874*var-.198*sin(h*.038)
  rz=-.338-.723*release+.431*sin(h*.028)-1.63*var
  dof=.049+.023*(1.-release)+.182*face
  blossom(g,t,(bx,by),s,rz,(rx,ry),.873+.096*release,dof,-.173-.743*face,1.057,.142*face,3)
 motes(g,t,3541,.746,1.)
 if j>3720:
  # Sunlight takes over the same direction she is looking.
  p=sm(3721,3831,t)
  focus(g,-.468-.171*expose,.421-.195*expose,1.226+.47*p,'ffdec2',.193*p*(1.-bend))
def soar(g,t):
 j=g.current;u=slip(3829,3973,t)
 P=1.-out(u*2.4,4.4)
 r=.128*P-.117*sin(u*4.16)+.052*u**5
 z=1.122+.249*P+.156*math.sin(u*3.)**2+.212*u**6
 skyA,skyB,m=skyExposure(g,j)
 air(g,skyA,.317,(.023-.051*u,.02+.027*u,z,r),(1.,.19,.047,.069))
 motes(g,t,3541,.731)
 motes(g,t,3541,.746*(1.-sm(3829.,3856.,t)),1.)
 if j>3891:
  g.scatter(t-3891,-.158,.086,.046+2.136*out(slip(3891.,3981.,t),3.),.847*u,.684,.791,1,118,618)
def paint(g,t):
 j=g.current
 if j<3829:floatScene(g,t)
 elif j<3973:soar(g,t)
 else:unfold(g,t)

from tracery import baluster
def unfold(g,t):
 j=g.current
 h=t-3973.;d=t-4117.
 u=sat(h/144.)
 v=sat(d/144.)
 clear=sm(3973.,3997.,t)
 kick=hit(t,4117.,7.66)
 inrush=sm(4093.,4117.,t)**2*(j<4117)
 beat=hit(t,4153,7.22)+hit(t,4189,6.99)+hit(t,4225,7.4)
 if j<4117:
  # Eye-line from the aerial to the hair ornament, the glance and the filigree on the hand.
  x=curve(h,(0,.243,.004),(34,.416,.0016),(75,.48,.00089),(105,.505,-.00015),(144,.483,.0))
  y=curve(h,(0,.618,-.006),(35,.231,-.0013),(84,.2125,.0004),(107,.232,.0016),(144,.387,.00061))
  z=curve(h,(0,3.823,.028),(38,5.55,.028),(92,5.376,-.013),(115,5.42,.027),(144,7.154,.061))
  a=curve(h,(0,-.147,.002),(43,.14,.003),(103,.061,-.0061),(144,-.263,-.006))
 else:
  # A large pull back, followed by a measured advance in three smaller phrases.
  release=1.-exp(-max(0.,d)/6.332)
  x=mix(.483,.473+.062*sin(v*5.21+.158),release)
  y=mix(.387,.484-.124*v-.024*sin(v*6.283),release)
  z=mix(7.154,1.978+.104*v+.231*v**2+.398*v**6,release)+.061*beat
  a=mix(-.263,-.087+.111*sin(v*5.49+.631)+.169*v,release)
  a+=.013*beat
 dx=(.889*abs(cos(a))+.5*abs(sin(a)))/z+.0027
 dy=(.889*abs(sin(a))+.5*abs(cos(a)))*1.72727273/z+.0027
 x=max(dx,min(1.-dx,x));y=max(dy,min(1.-dy,y))
 phot=1.005-.071*sm(4011.,4080.,t)+.048*v+.029*beat
 lod=max(.01,math.log2(3648./(g.h*z))-.336)
 motion=(('tableau',('Motion/Echo',j-3973+132)),('window','Rosin/Lace'),('horizon',('Azure',191)))
 screen(g,'tableau',tex=motion,expanse=(x,y,z,a),
  exposure=(phot,.813*kick+.237*inrush+.167*beat,.574,lod),
  prism=(.701,.12+.146*beat,-.784+.722*u+.929*v,.574+.218*beat),
  sun=(-.372+.289*u+.578*v+(.151*sin(v*12.56-.51) if j>=4117 else 0.),.173+.679*inrush+.491*kick+.613*beat,.817,clear))
 if j<3999:
  g.scatter(t-3891,-.158,.086,.046+2.136*out(slip(3891.,3981.,t),3.),.847+.009*(t-3973),.684,.791*(1.-clear),1,118,618)
 motes(g,t,3973,.617)
 baluster(g,t)
 if j>4116:
  g.scatter(d,-.026,.063,.014+1.994*out(d/85.,4.7)+.417*v,.085+.91*v,.713,.693,0,257,37)
  for f,sg in ((4153.,1.),(4225.,-1.)):
   n=t-f
   if -.5<=n<62.:
    w=slip(f,f+62.,t)
    g.scatter(n,.628*sg,-.311*sg,.121+2.087*out(w,2.1),-.6+sg*.612*w,.742,.737*(1.-w)*sm(-.5,2.,n),1,83,39+int(f))
 motes(g,t,3973,.491,1.)
