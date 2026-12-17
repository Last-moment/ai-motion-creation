"""Sky, the unbound journal and a portrait that lives in the grain of its paper."""
from vellum import *
def shutter(j):return .388 if j<6634 else .491 if j<6654 else .311
def strike(t):
 h=t-6421.+.466
 share=(h%72.)//18.
 e=exp(-max(.0,h%18.)/5.497)
 if t>=6692.5:return max(.0,hit(t,6693.,4.183))
 return e*(1. if share==1 else .74 if share==0 else .617)
def effect(j,p):
 h=j-6421
 kick=strike(j)*sm(2.,14.,h)
 first=hit(j,6439,5.219)+hit(j,6511,4.906)+hit(j,6583,5.001)
 last=hit(j,6655,4.504)+hit(j,6693,5.61)
 p.update(chem=(.137,.103+.036*kick+.061*last,1.061+.986*kick+.843*first+.713*last,.047),
   color=(1.038,1.035,1.012,0.),smear=(.012,.018,.039*kick+.071*first+.118*last,0.),
   burn=(.963,.879,.853,.049*first+.081*last))
def vault(g,t):
 j=g.current;h=t-6421.;n=j-6421
 idx=n+4+round(2.*sm(38.,57.,n)+2.*sm(110.,136.,n)+2.*sm(164.,181.,n))
 idx=min(242,idx)
 # Turn into the book stack, bank out of the shadow, right the horizon at the paper's edge.
 a=curve(h,(0,-.063,-.006),(12,-.132,.008),(29,.093,.009),(59,.138,-.004),(91,-.167,-.008),(116,-.221,.004),
    (144,.006,.009),(159,.193,.012),(180,.286,-.01),(207,.063,-.006),(219,.019,-.002),(229,.0,.0))
 x=curve(h,(0,.5,.0),(34,.5,.0),(57,.543,.001),(95,.454,.0),(119,.492,.0012),(147,.507,.001),(169,.528,.0),(193,.479,-.002),(220,.481,.001),(228,.491,.001))
 y=.5+.037*sin(.059*h-.34)*sm(7.,42.,h)*sm(211.,165.,h)
 z=curve(h,(0,.348,.056),(11,1.154,.027),(18,1.431,.08),(24,1.588,-.029),(36,1.342,.007),(56,1.617,.0),
      (82,1.31,-.008),(92,1.433,.013),(104,1.568,.007),(122,1.469,-.008),(144,1.292,.0),(164,1.756,.0),
      (180,1.589,.0),(199,1.39,-.007),(217,1.112,-.009),(230,1.065,.0))
 if h>7.:
  scale=max(1.017*(abs(cos(a))+ratio*abs(sin(a)))/(.999-2.*abs(y-.5)),1.016*(abs(cos(a))+.5625*abs(sin(a)))/(.999-2.*abs(x-.5)))
  z=max(z,mix(z,scale,sm(7.,13.,h)))
 w=sm(16.,34.,h)*sm(219.,176.,h)
 if j<6442:
  import aviary as co
  if not hasattr(g,'_aviary'):g._aviary=co.Arbor(g)
  l=g._aviary
  e,target,r,fl,fp,pupil=co.track(288.0)
  v=co.pathView(e,target,288.,r-.007*h)
  g.c.enable_only(0)
  uniforms(l.sky,view=matrix(v),eye=tuple(e),sun=tuple(co.SUN),stage=(1.,1.,1.,1.),now=288.+h,lens=(fl-.006*h,*g.jitter,0.))
  l.frame.render(vertices=3)
 screen(g,'librarium',over=j<6442,tex=(('tower',('Local/Scriptorium',idx)),),h=h,lens=(x,y,z,a),
        emulsion=(.112+.73*sm(12.,.0,h),w,g.a,1.+.082*w+.023*g.a+.113*sm(224.,228.,h)))
 if 6443<j<6632:
  phase=(h-24.)*.032
  m=sm(24.,46.,h)*sm(211.,178.,h)
  g.scatter(h,.013,.011,.743+.4*sin(phase*.57),-.137+phase,.623,.617*m,0,89,1597)
  p=mount(g,'flight5','slips_f','slips_v')
  g.c.enable_only(gl.DEPTH_TEST|gl.BLEND);g.c.blend_func=gl.ONE,gl.ONE_MINUS_SRC_ALPHA
  uniforms(p,scene=(.0,h-19.,a*1.871+phase,.831),opacity=.983*m,jitter=g.jitter,iris=arr(g.pupil)*.024)
  g.rect['flight5'].render(vertices=6*16*13,instances=72)
 if j<6644:motes(g,t,6421,.991*sm(.0,33.,h)*sm(224.,192.,h),.76)
def paint(g,t):
 if g.current<=6657:vault(g,t)
 if g.current>=6644:writing(g,t)
def writing(g,t):
 h=t-6655.
 j=g.current
 sl=sm(-10.,.13,h)
 k=sm(35.3,38.43,h)
 x=curve(h,(-12,-1.154,.113),(-3,-.317,.058),(0,-.165,.042),(11,.063,.008),(31,.079,-.002),(36,.057,-.005),(43,.026,-.004),(54,.025,-.005))
 y=curve(h,(-12,.11,-.012),(0,-.065,-.013),(8,-.046,.006),(24,.001,.0011),(36,.014,.001),(54,.009,-.003))
 z=curve(h,(-12,2.211,-.011),(0,1.832,-.064),(11,1.267,-.026),(25,.971,-.004),(34,.941,-.001),(38,.997,.012),(54,1.204,.025))
 a=curve(h,(-12,.251,-.011),(0,.231,-.016),(11,.062,-.011),(25,-.043,-.004),(37,-.079,-.001),(54,.071,.017))
 printed=sm(-7.,8.,h)
 actor=('Motion/Saya1',max(0,int(j-6642))+52)
 screen(g,'intaglio6',tex=(('figure',actor),('floret','Refrain/etch'),('orbit5','Refrain/garland'),
    ('lattice','Local/folioStem'),('branch','Local/folioVein'),('kanji','Press/sayaJP')),over=True,
    place=(x,y,z,a),drive=(h,sl,k,printed))
 if h>0.:
  motes(g,t,6655,sm(2.,12.,h)*.714,.53)
  for i in range(7):
   u=(h-i*5.16)/32.
   if .0<u<1.:
    f=(-1 if i%2==0 else 1)
    xa=f*(.391+.426*u+.168*cos(i*4.729)+.206*u*u)
    if f<0.:xa-=.324*sm(.02,.3,u)
    ya=f*(.692-1.227*u)
    tepal(g,(xa,ya),.057+.093*u*u,(1.61*u+i,.767*cos(u*4.522+i),-i+3.141*u),
     u*3.1,i+.923,.926,1.082,.071,sm(1.,.771,u),.19,.237,2.17,2)