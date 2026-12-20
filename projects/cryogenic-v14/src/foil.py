"""Material shader for the animated font precompositions. All lengths in 1080p pixels."""
import ctypes as ct, os, subprocess
from pathlib import Path
import numpy as np
import cv2 as cv
import skia as sk
from math import sin
root=Path(__file__).resolve().parent
so=root/'libfoil.so'
if not so.exists() or so.stat().st_mtime < (root/'foil.cpp').stat().st_mtime:
    tmp=so.with_suffix('.'+str(os.getpid())+'.tmp')
    subprocess.run(['g++','-std=c++17','-shared','-fPIC','-O3','-ffast-math',str(root/'foil.cpp'),'-o',str(tmp)],check=True)
    tmp.replace(so)
fx=ct.CDLL(str(so)).frost
fx.argtypes=[ct.c_void_p]*3+[ct.c_int]*2+[ct.c_float]*8
fx.restype=None
active=os.getenv('CRYO_FOIL','1')!='0'
# Local optical centre, cap height, time of light entry & exit, silver fraction, scatter.
recipes={
    'echo':(953,528,1670,276,9,44,.83,.76),
    'stasis':(962,139,1386,166,6,33,.91,.88),
    'zero':(953,698,1590,172,20,56,.93,1.02),
    'release':(670,324,1095,230,10,62,.87,.88),
}
def silver(im,sc,bounds,kind,t,pose=None):
    x,y,w,h=bounds
    xx,yy,width,height,t0,t1,mix,spread=recipes[kind]
    if pose:xx,yy,width,height=pose
    if kind=='zero' and not pose:yy+=max(0,19-t)*2.35
    u=(t-t0)/(t1-t0)
    sweep=-.65+1.30*(u+.047*sin(6.28318*u))
    a=np.frombuffer(im.tobytes(),dtype=np.uint8).copy().reshape(im.height(),im.width(),4)
    grey=cv.GaussianBlur(cv.extractChannel(a,3),(0,0),max(.64,1.36*sc))
    spec=np.zeros_like(grey)
    fx(a.ctypes.data,grey.ctypes.data,spec.ctypes.data,im.width(),im.height(),sc,xx-x,yy-y,width,height,sweep,t,mix)
    ink=sk.Image.fromarray(a,colorType=sk.kBGRA_8888_ColorType,alphaType=sk.kPremul_AlphaType)
    light=sk.Image.fromarray(cv.merge([spec]*4),colorType=sk.kBGRA_8888_ColorType,alphaType=sk.kPremul_AlphaType)
    return ink,light,spread

def shine(g,light,target,spread,sc):
    # Highlight-derived emission in four octaves. A high-frequency core over
    # the lettering sits inside a cooler, asymmetric streak and broad penumbra.
    P=sk.Paint
    small=sk.Surface(max(1,round(light.width()/(3*sc))),max(1,round(light.height()/(3*sc))))
    q=small.getCanvas()
    q.clear(0)
    q.drawImageRect(light,sk.Rect.MakeWH(small.width(),small.height()),g.opts6,P(Color=sk.ColorWHITE))
    lo=small.makeImageSnapshot()
    for color,sx,sy,amp in [(0x315BFF,61.,48.,.52),(0x259AFF,23.,20.,.68),(0x79D8FF,39.,2.25,.40),(0xBEDFFF,6.,6.,.65)]:
        filt=sk.ImageFilters.Blur(sx/3,sy/3,sk.TileMode.kDecal)
        wash=sk.Surface(lo.width(),lo.height())
        d=wash.getCanvas()
        d.clear(0)
        d.drawImage(lo,0,0,g.opts6,P(ImageFilter=filt,ColorFilter=sk.ColorFilters.Blend(g.C(color),sk.BlendMode.kSrcIn)))
        g.c.drawImageRect(wash.makeImageSnapshot(),target,g.opts6,P(Alphaf=min(1.,amp*spread),BlendMode=sk.BlendMode.kScreen))
