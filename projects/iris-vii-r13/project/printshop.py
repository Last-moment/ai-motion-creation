"""I R I S   /   Typesetting and hand-drawn marks for the original film.
Run once on Windows to revise these plates. Pre-rendered film-specific
plates are included, so a normal render doesn't need any system fonts.
"""
import os, math, re, json, argparse
from math import cos, sin, pi, tau
from pathlib import Path
from functools import lru_cache
import numpy as np
import skia as sk
from PIL import Image
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'ink'
OUT.mkdir(exist_ok=True)
FONTDIR=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
FONTS={'A':'arialbd.ttf','J':'YuGothB.ttc','M':'NotoSerifSC-VF.ttf','L':'arial.ttf',
       'I':'BOD_BI.TTF','R':'BOD_R.TTF','i':'BOD_I.TTF','B':'BOD_BLAR.TTF','E':'ELEPHNTI.TTF',
       'X':'impact.ttf','D':'FRAMDCN.TTF','C':'consolab.ttf','c':'consola.ttf','T':'ARIALNB.TTF',
       'a':'arialbi.ttf','O':'BOD_PSTC.TTF','N':'ARIALN.TTF'}
@lru_cache(None)
def tf(ff):
    path=FONTDIR/FONTS[ff]
    f=sk.Typeface.MakeFromFile(str(path),0)
    if not f: raise FileNotFoundError(path)
    return f
@lru_cache(None)
def font(ff):
    f=sk.Font(tf(ff),1000)
    f.setSubpixel(True);f.setLinearMetrics(True);f.setHinting(sk.FontHinting.kNone)
    return f
@lru_cache(maxsize=1600)
def typeset(s,ff='A',track=0):
    f=font(ff);g=f.textToGlyphs(s);p=sk.Path();x=0.
    if not all(g): raise ValueError((s,ff,[(s[i],a) for i,a in enumerate(g) if not a]))
    for a,w in zip(g,f.getWidths(g)):
        glyph=f.getPath(a)
        if glyph is not None:p.addPath(glyph,x,0)
        x+=w+track
    return p,p.computeTightBounds()
def paint(w=0,a=1,erase=False,rounded=False):
    kw=dict(Color=sk.ColorWHITE,AntiAlias=True,Alphaf=a)
    if w:kw.update(Style=sk.Paint.kStroke_Style,StrokeWidth=w)
    if rounded:kw.update(StrokeCap=sk.Paint.kRound_Cap,StrokeJoin=sk.Paint.kRound_Join)
    v=sk.Paint(**kw)
    if erase:v.setBlendMode(sk.BlendMode.kDstOut)
    return v
def curve(d):
    p=sk.Path();tokens=re.findall(r'[MLQZC]|[+-]?(?:\d+\.?\d*|\.\d+)',d)
    i=0
    while i<len(tokens):
        cmd=tokens[i];i+=1
        fn,n={'M':(p.moveTo,2),'L':(p.lineTo,2),'C':(p.cubicTo,6),'Q':(p.quadTo,4),'Z':(p.close,0)}[cmd]
        fn(*[float(v) for v in tokens[i:i+n]]);i+=n
    return p
def polar(cx,cy,r,theta):return (cx+r*cos(theta),cy+r*sin(theta))
def star(x,y,rx,ry=None,k=.24):
    if ry is None:ry=rx
    p=sk.Path();p.moveTo(x,y-ry)
    for i in range(4):
        a,b=polar(0,0,1,(i-1)*pi/2);c,d=polar(0,0,1,i*pi/2)
        p.cubicTo(x+k*rx*a,y+k*ry*b,x+k*rx*c,y+k*ry*d,x+c*rx,y+d*ry)
    return p.close()
class Plate:
    def __init__(self,w,h,d=1):
        self.w=w;self.h=h;self.d=d
        self.s=sk.Surface(round(w*d),round(h*d))
        self.c=c=self.s.getCanvas();c.clear(sk.ColorTRANSPARENT);c.scale(d,d)
    def saved(self,x=0,y=0,r=0,sx=1,sy=None):
        c=self.c;c.save();c.translate(x,y);c.rotate(r);c.scale(sx,sy if sy is not None else sx)
        return self
    def restore(self):self.c.restore()
    def text(self,s,x,y,h,ff='A',w=None,track=0,align=0,weight=0,stroke=0,erase=False,a=1):
        p,b=typeset(s,ff,track)
        sx=h/b.height() if w is None else w/b.width()
        c=self.c;c.save();c.translate(x-b.width()*sx*align,y);c.scale(sx,h/b.height());c.translate(-b.left(),-b.top())
        c.drawPath(p,paint(stroke,a,erase))
        if weight:c.drawPath(p,paint(weight,a,erase,True))
        c.restore()
        return b.width()*sx
    def path(self,p,w=0,**kw):self.c.drawPath(curve(p) if isinstance(p,str) else p,paint(w,**kw))
    def poly(self,ps,w=0,close=None,**kw):
        pp=sk.Path();pp.addPoly([(float(x),float(y)) for x,y in ps],(w==0) if close is None else close)
        self.c.drawPath(pp,paint(w,**kw))
    def line(self,x,y,u,v,w=1,**kw):self.c.drawLine(x,y,u,v,paint(w,**kw))
    def rect(self,x,y,w,h,st=0,r=0,**kw):self.c.drawRoundRect(sk.Rect.MakeXYWH(x,y,w,h),r,r,paint(st,**kw))
    def circ(self,x,y,r,w=0,**kw):self.c.drawCircle(x,y,r,paint(w,**kw))
    def ellipse(self,x,y,rx,ry,w=0,**kw):self.c.drawOval(sk.Rect.MakeXYWH(x-rx,y-ry,2*rx,2*ry),paint(w,**kw))
    def cross(self,x,y,r=8,w=1):
        self.line(x-r,y,x+r,y,w);self.line(x,y-r,x,y+r,w)
    def radial(self,s,cx,cy,r,start,finish,h=10,ff='C',outside=True,weight=0):
        for i,ch in enumerate(s):
            if ch==' ':continue
            phi=start+(i+.5)*(finish-start)/len(s)
            self.saved(*polar(cx,cy,r,phi),math.degrees(phi)+(90 if outside else -90))
            self.text(ch,0,-h/2,h,ff,align=.5,weight=weight)
            self.restore()
    def write(self,key):
        a=self.s.makeImageSnapshot().toarray()
        Image.fromarray(a[:,:,3]).save(OUT/(key+'.png'),compress_level=3)
# All stamps and text masters for this edition are in typesetter.py.
