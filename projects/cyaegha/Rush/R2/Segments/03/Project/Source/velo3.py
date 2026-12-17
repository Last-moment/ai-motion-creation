"""Rush • second 'Here we go' and the drum roll. Absolute 60fps frames.
Frames 5845 to 6996, inclusive. The accents regulate glints and print colour only.
"""
from vellum import *
import v3figure, v3bloom, v3vault, v3lamp
def shutter(j):
 return .315
def strike(t):
 h=t-5845.+.45
 n=9. if 6852.55<=t<6924.55 else 18.
 return exp(-(h%n)*.219)
def effect(j,p):
 pulse=strike(j)
 crest=hit(j,5845,4.47)
 iris=hit(j,5989,4.)
 shift=hit(j,6079,4.)
 gild=hit(j,6925,6.7)
 p.update(chem=(.174,.121+.081*crest+.056*pulse,1.137+.189*pulse,.042),color=(1.044,1.074,1.011,0.),
  burn=(.91,.977,.99,.162*crest+.071*iris+.091*shift+.045*gild),
  smear=(.081,.05,.031*crest+.029*iris,.0))
def paint(g,t):
 j=g.current
 if j<6133:v3figure.paint(g,t)
 elif j<6421:v3bloom.paint(g,t)
 elif j<6709:v3vault.paint(g,t)
 else:v3lamp.paint(g,t)
