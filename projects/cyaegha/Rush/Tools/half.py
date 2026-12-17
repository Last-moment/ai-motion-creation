"""Cyaegha / USAO   •   Rush. R04 continues the approved R03 edit from the first unsupplied frame."""
import cut03,score,run,publish
from frame import *
import importlib
IN,OUT=1813,4261
SHOTS=[[1813,1885,"Sleeve","唱片从封面滑出"],[1885,1957,"Needle","刻槽与银边"],[1957,2101,"Goblet","空杯失重"],[2101,2245,"Proof","回忆的偏差"],[2245,2389,"Counter","瞳孔与日蚀"],[2389,2533,"Belvedere","琴键天井"],[2533,2677,"Solstice","反引力旋梯"],[2677,2821,"Opera","失重的观众席"],[2821,2965,"Curtain","幕间的咲弥"],[2965,3037,"Question","翻页 · 疑问"],[3037,3109,"Touch","翻页 · 指尖"],[3109,3181,"Floret","翻页 · 眼花"],[3181,3253,"Flight","翻页 · 失重"],[3253,3469,"Archive","记忆的转轴"],[3469,3541,"Unspool","抽出光带"],[3541,3685,"Suspension","失去重力的花"],[3685,3829,"Upturn","咲弥仰望"],[3829,3973,"Cloud","云间残影"],[3973,4117,"Wind","拂过断阶"],[4117,4261,"Aurora","重拍 · 光中的回忆"]]
# Module boundaries are score positions, independent of sampling and export chunking.
CUES=[(1957,'lacquer',.421),(2389,'paradox',.41),(2677,'belvedere',.37),
      (2965,'proscenium',.438),(3253,'refrain',.415),(3541,'cinema',.403),(4261,'dawn',.45)]
BASE=score.Director
class Reel(BASE):
 def __init__(self,g,j):
  super().__init__(g,j)
  if j<IN:return
  if j>=OUT:raise IndexError(j)
  _,m,self.shutter=next(q for q in CUES if j<q[0])
  self.artist=importlib.import_module(m)
  if hasattr(self.artist,'shutter'):self.shutter=self.artist.shutter(j)
 def strike(self,t):
  if self.j<IN:return super().strike(t)
  if 3541<=t<4117:
   return .17*decay(max(0,t-3541),8.)+.38*decay((t-3577+.45)%72.,5.8)
  ph=(t-1813+.45)%36.
  return max(decay(ph,5.53),decay(ph-18.,4.58)*(.66 if t<4117 else .9))
 def effect(self):
  j=self.j
  if j<IN:return super().effect()
  phase=(j-IN)%36
  down=decay(phase,4.41)
  hit=decay((j-IN)%72,3.101)
  if 3541<=j<4117:down=0.;hit=.41*decay(j-3541,9.)
  opts=dict(chem=(.202,.103+.043*down,1.22+1.46*hit,.045),
       color=(1.072,1.041,.987,0.),smear=(0.,0.,.096*hit,0.),
       burn=(.937,.976,1.,0.),slice=(0.,58.,.0,.0),fade=(.0,.0,.0,.0),slit=(.0,.0,.0,.0))
  if hasattr(self.artist,'effect'):self.artist.effect(j,opts)
  return opts
 def paint(self,t):
  if self.j<IN:return super().paint(t)
  self.artist.paint(self.g,t)
 def letters(self,j):
  if j<IN:return super().letters(j)
  if hasattr(self.artist,'crisp'):self.artist.crisp(self.g,j)
score.Director=Reel
if __name__=='__main__':run.batch()
