"""The membrane of a memory is a negative. Three offsets are precisely 72 frames apart."""
from acrylic import *
class Recorder:
 def __init__(self,g):
  c=g.c
  root=Path('Art/Emulsion')
  config=json.loads((root/'index.json').read_text('utf8'))
  self.atlas=c.texture_array((config['width'],config['height'],config['count']),3,(root/'Memory.rgb').read_bytes(),alignment=1)
  self.atlas.repeat_x=self.atlas.repeat_y=False
  self.atlas.build_mipmaps();self.atlas.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
  self.atlas.anisotropy=4.
  self.mark=g.get('cya')
  self.p=mount(g,'memory4','memory4_f','memory4_v')
  self.vao=g.rect['memory4']
  uniforms(self.p,im=0,typeface=1,res=g.res)
 def draw(self,g,t):
  h=t-3253.;u=h/288
  seg=min(3,(g.current-3253)//72)
  T=h-seg*72
  v=sat(T/72.)
  d=sm(0.,6.,h)
  transition=sm(3476.,3542.,t)
  hot=hit(t,3271,4.4)+hit(t,3343,4.4)+hit(t,3415,4.4)+hit(t,3505,3.5)+hit(t,3514,3.2)
  slide=sm(65.,79.,T)+sm(-6.,6.,T)
  x=curve(h,(0,.0,-.044),(14,-.333,.019),(24,.0,.015),(41,.213,.018),(61,.389,-.01),
        (74,-.083,-.035),(83,-.178,.02),(92,.045,.004),(109,.091,.013),(137,.396,.018),
        (151,.136,-.047),(163,-.024,-.006),(185,-.042,.017),(203,.413,-.003),(218,-.116,-.039),
        (231,-.227,.01),(252,-.011,.002),(264,.022,-.003),(288,0.,.000))
  y=curve(h,(0,-.72,.04),(18,-.031,.015),(39,.109,.002),(51,.06,-.012),(70,-.512,-.007),
    (90,-.084,.02),(107,.031,.014),(124,.136,.007),(146,.492,-.002),(162,.066,-.018),(173,-.014,-.005),
    (196,-.217,-.001),(216,-.476,.057),(235,.063,.0),(251,.019,-.002),(266,-.047,.002),(288,0.,0.))
  # Match a hard advance on the perforations with each short vocal.
  phase=curve(h,(0,-2.663,.099),(11,-.59,.111),(18,.0,.022),(28,.078,.008),(38,1.,.049),(51,1.42,.119),
     (70,3.1,.137),(80,4.453,.081),(90,5.,.014),(100,5.113,.022),(112,6.062,.037),(126,6.833,.127),
     (143,9.231,.034),(154,9.026,-.011),(162,9.,.002),(172,9.088,.038),(181,10.,.054),(202,11.62,.128),
     (218,14.321,.211),(231,16.7,.081),(244,17.821,.104),(252,18.,.012),(261,17.051,-.066),(274,16.034,-.004),(288,16.,0.))
  dist=curve(h,(0,7.67,-.528),(12,2.641,-.207),(18,1.131,-.035),(29,1.391,.019),
     (36,1.876,.204),(66,4.61,-.19),(80,1.813,-.09),(90,1.21,-.017),(104,1.39,.022),(123,2.057,.122),
     (141,4.289,-.61),(153,1.708,-.101),(162,1.092,.006),(179,1.195,.011),(207,4.851,.081),
     (219,5.883,-.241),(236,2.518,-.169),(252,1.131,-.01),(261,1.331,-.037),(274,1.046,-.061),(288,.439,-.043))
  theta=curve(h,(0,-1.756,.071),(20,.072,.026),(34,.242,.009),(58,.878,.052),(72,1.573,-.026),(91,-.108,-.026),
          (118,-.392,-.003),(142,-1.11,.032),(162,.147,.031),(178,.414,.008),(215,1.418,.073),
          (235,3.442,.132),(252,5.827,.05),(270,6.143,.006),(288,6.31,.027))
  yaw=.41*cos(.044*h+.97)+.158*sin(.104*h+.51)-.156*transition
  pitch=.281*sin(h*.083+.261)
  radius=2.369+.612*cos(h*.047)
  bend=.818+.309*sin(h*.055+.24)
  focal=.824+.058*cos(h*.061)
  key=sm(49.,85.,h)-sm(133.,160.,h)+sm(216.,268.,h)
  shade=sm(262.,289.,h)**2
  back=mx(mx((.015,.039,.072),(.211,.028,.077),key),(.441,.696,.697),shade)
  pupil=(.011+.023*sm(1.7,4.4,dist))*arr(g.pupil)
  s0=math.cos((h+13)*math.pi/36.)
  g.c.enable_only(gl.DEPTH_TEST)
  self.atlas.use(0);self.mark.use(1)
  uniforms(self.p,rail=(dist,phase,h,hot),pose=(theta,yaw,pitch,dist),feel=(radius,bend,.0,0.),centre=(x,y,focal,transition),jitter=(*g.jitter,*pupil),light=(s0*2.66,hot,.0 if seg==3 else .256*hot,.918-.141*transition),pigment=(1.-key,.486*hot,0.,.0),drive=(.216*shade,1.,.0,1.),back=back)
  self.vao.render(vertices=416*5*6,instances=15)
def shutter(j):return .37 if j<3469 else .402
def effect(j,p):
 t=j-3253
 start=sm(0.,9.,t)
 kick=hit(j,3253,4.)+hit(j,3325,5.)+hit(j,3397,4.)+hit(j,3469,5.)
 main=hit(j,3271,3.67)+hit(j,3343,3.67)+hit(j,3415,3.67)
 flare=hit(j,3505,3.29)+hit(j,3514,3.17)
 end=sm(3527.,3542.,j)**2
 s=hit(j,3289,2.91)+hit(j,3361,2.91)+hit(j,3433,2.91)
 p.update(chem=(.283,.142+.119*main+.18*end,1.261+1.326*main+2.32*s+2.78*end,.049),
   color=(1.084,1.116,1.,.0),smear=(.0,.0,.101*kick+.079*main+.115*s+.182*end,0.),
   burn=(.916,.974,1.,.057*main+.089*flare+.844*end),
   fade=(.854*(1.-start),.012,.0,.0))
def paint(g,t):
 if not hasattr(g,'negatives'):g.negatives=Recorder(g)
 h=t-3253.;u=h/288.
 s=sm(3493.,3541.,t)
 r=curve(h,(0,-.371,.003),(89,-.17,.001),(162,.174,.001),(270,.011,-.003),(288,.0,.0))
 g.sky(5,(r,.13))
 # Counterweight, enough glints to define the black between lengths of film.
 for n in [-1.,1.]:
  x=.497*n+.147*cos(.038*h*n)
  y=.34*n+.111*sin(.021*h+.79*n)
  focus(g,x,y,1.634,'205273' if n>0 else '681032',.417)
  g.card('Rosin/Lace',x,y,1.381+.97*sin(.031*h+.162*n),angle=-n*u*2.73,fx=2,hi='955f47' if n>0 else '126468',alpha=.337)
 glyph(g,'dust',.047,.031,1.996,.55-u,W,.763)
 g.negatives.draw(g,t)
 g.scatter(h*.88,-.028,.068,.234+1.627*out(u*10.,4),-.521+u*1.17,.392,.593,1,88,963)
 if h>212.:
  g.scatter(h-216.,-.14,.01,.17+1.222*out(s),-.7*s,.801,.619,1,119,728)
