"""R2 • Full travelling speed after the second vocal. 60p.
The four rails are sampled in scene space, before depth of field and motion blur.
Only the illumination and the colour of the inks use the beat envelope.
"""
from vellum import *
from functools import lru_cache
import importlib
def stage4(j):
 return 'sundive' if j<7285 else 'turning' if j<7573 else 'zenith' if j<7861 else 'tipin' if j<8077 else 'ending'
@lru_cache(None)
def unit4(n):
 return importlib.import_module(n)
def shutter(j):
 return .305 if j<7285 else .322 if j<7573 else .249 if j<7861 else .283 if j<8059 else .246
def effect(j,p):
 module=unit4(stage4(j))
 module.effect(j,p)
 v=p.get('smear',(0.,0.,0.,0.))
 p['smear']=(v[0],v[1],min(.042,v[2]*.48),0.)
def strike(t):
 return unit4(stage4(math.floor(t+.5))).strike(t)
def paint(g,t):
 unit4(stage4(g.current)).paint(g,t)
