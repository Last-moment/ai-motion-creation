"""One physical pane shared between the typography and the camera plane."""
from pathlib import Path
import os,ctypes as ct,subprocess,skia as sk,cv2 as cv,numpy as np
here=Path(__file__).resolve().parent
so=here/'librime.so'
if not so.exists() or so.stat().st_mtime < (here/'rime.cpp').stat().st_mtime:
 tmp=so.with_suffix('.'+str(os.getpid())+'.tmp')
 subprocess.run(['g++','-std=c++17','-shared','-fPIC','-O3','-ffast-math',str(here/'rime.cpp'),'-o',str(tmp)],check=True)
 tmp.replace(so)
lib=ct.CDLL(str(so))
lib.letter.argtypes=[ct.c_void_p]*2+[ct.c_int]*6+[ct.c_float]
lib.letter.restype=None
lib.glass.argtypes=[ct.c_void_p]+[ct.c_int]*2+[ct.c_float]*6
lib.glass.restype=None
active=os.getenv('CRYO_RIME','1')!='0'
def face(im,sc,bounds,span,age=1.):
 if not active:return im
 x,y,_,_=bounds
 a=np.frombuffer(im.tobytes(),np.uint8).reshape(im.height(),im.width(),4).copy()
 blur=cv.GaussianBlur(cv.extractChannel(a,3),(0,0),2.3*sc)
 lib.letter(a.ctypes.data,blur.ctypes.data,im.width(),im.height(),round(span*sc),round(1080*sc),round(x*sc),round(y*sc),age)
 return sk.Image.fromarray(a,colorType=sk.kBGRA_8888_ColorType,alphaType=sk.kPremul_AlphaType)
def develop(a,pose,opacity=.94,age=1.):
 if not active or opacity<=0:return a
 out=a.copy()
 lib.glass(out.ctypes.data,out.shape[1],out.shape[0],opacity,*pose,age)
 return out
