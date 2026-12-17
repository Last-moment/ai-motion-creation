from world import *
from plates import *
from finale import *
from bridge import passage
F=60
NF=1813
HIT=85
def beat(j):return (j-85)/18.
def grid(*a):return [int(round(85+18*b)) for b in a]
def bars(a,b,k=4):return grid(*np.arange(a,b,k))
events=sorted(set(grid(0,4,8,12,16,20,24,27.5,28,29,30.5,31.5,32,33.5,34,35,36,38,39.5,40,41,42,43,44,45,46,47,48,50,52,54,56,58,60,62,63,64)+bars(64,96,2)))
def strike(f,s=events,d=4.):
 return max((decay(f-a,d) for a in s if -.499<=f-a<d*7.),default=0.)
class Director:
 def __init__(self,g,j):
  self.g=g;self.j=j
  self.shutter=.52
  if j>=805:self.shutter=.48
  if 373<=j<525 or 715<=j<839:self.shutter=.25
  if 588<=j<715:self.shutter=.43
  if j>=1381 and j<1525:self.shutter=.44
 def strike(self,t):
  return strike(t+.45,events,6.)
 def effect(self):
  j=self.j
  s=strike(j)
  c=.9*strike(j,[85,373,589,661,715,805,839,877,949,1021,1093,1129,1165,1201,1237,1309,1381,1453,1525,1597,1669,1741],2.57)
  vign=.36;glow=.26;ex=1.;contrast=1.055;sat=1.;inv=0.;fade=0.
  flash=0.;mask=0.;scan=0.;split=0.
  ca=1.41;grain=.047;blur=.207*c;direction=0.;cut=(0.,0.,0.,0.)
  col=(1.,.98,.93)
  if j<373:
   mask=.5*(1-sm(1,53,j))
   fade=sm(30,0,j)
   glow=.37+.13*s;contrast=1.048;sat=1.03
   ca=1.58
   flash=sm(359,374,j)**3*.79
  elif j<589:
   flash=decay(j-373,2.97)*.47
   vign=.233-.091*sm(475,559,j);glow=.077;contrast=1.08;sat=1.046
   if j>563:
    blur=.31*sm(569,590,j)**4
    ca+=sm(567,590,j)**3*5.
  elif j<661:
   vign=.251;glow=.067;contrast=1.094;sat=.88
   if j>=648:blur=.33*sm(646,662,j)**3;ca+=5*sm(655,661,j)
  elif j<839:
   vign=.33;contrast=1.059;glow=.267 if j<715 else .111
   if j<715:sat=.81
   if j>=715:sat=.91
   if 761<=j<781:ca+=2.9*sm(781,761,j)
   if j>825:blur=.18*sm(824,840,j)**3
  elif j<1093:
   vign=.16;glow=.104
   if 1057<=j<1093:glow=.041;ca=.93
  elif j<1237:
   vign=.216;glow=.088;grain=.061
   if j>=1201:
    dark=sm(1222,1237,j)**4
    vign=.281;ca=1.1+5.06*dark;blur+=.47*dark
  elif j<1381:
   vign=.253;glow=.142+.246*decay(j-1237,5.3)
   contrast=1.092;grain=.041;sat=1.057
   ca=1.337+4.1*decay(j-1237,3.)
   blur+=.35*decay(j-1237,3.)+.36*sm(1366,1382,j)**3
   flash=.471*decay(j-1237,2.)
   col=(.81,1.,.992)
   if 1309<=j<1326:ca+=2.33*decay(j-1309,3.)
  elif j<1453:
   glow=.22+.19*s if j<1417 else .105+.072*s;vign=.286;ca=1.342
   blur+=.199*sm(1439,1455,j)**3
  elif j<1525:
   vign=.245;glow=.093;contrast=1.11
   ca=1.33+4.1*sm(1516,1525,j)**2
   blur+=.209*sm(1513,1525,j)**3
  else:
   vign=.14;glow=.092
  return dict(chem=(vign,glow,ca+3.*c,grain),color=(contrast,sat,ex,inv),smear=(0.,0.,blur,direction),burn=(*col,flash),slice=(split,40.,0.,.3),fade=(fade,0.,mask,scan),slit=cut)
 def paint(self,t):
  g=self.g;j=self.j
  if j<373:spine(g,t)
  elif j<525:
   u=sat((t-373)/152.)
   g.sky(2)
   scale=1.025+.107*(1-out(u*4,3.))+.023*sin(u*5)**2
   g.card(('Ivory',j-368),w=ratio*scale,angle=.026*sin(6*u))
  elif j<589:castle(g,t)
  elif j<661:vault(g,t)
  elif j<715:ballroom(g,t)
  elif j<839:
   u=sat((t-715)/124)
   g.sky(3)
   s=1.021+.27*decay(max(0,t-714.7),6)+.077*sm(.67,1.,u)
   ang=.084*exp(-u*11)-.047*sm(.61,.98,u)
   g.card(('Vesper',j-715),w=ratio*s,angle=ang,tint=(1.03,.978,1.045),contrast=1.062,expo=1.04)
  elif j<949:relic(g,t)
  elif j<1093:portrait(g,t)
  elif j<1237:count(g,t)
  elif j<1381:drop(g,t)
  elif j<1525:passage(g,t)
  else:finish(g,t)
 def letters(self,j):
  caption(self.g,j)
  if 1237<=j<1381:logotype(self.g,float(j))
