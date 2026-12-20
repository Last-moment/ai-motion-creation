"""Separate lens, ink and paper passes at delivery resolution. Pixels in HD."""
from functools import lru_cache
from math import cos,pi,exp,sqrt
import cv2 as cv
import numpy as np
from nulls import _ease, iris

def envelope(t,stop):

    if t<0 or t>=stop:return 0.
    return 1-_ease((.104,.0,.37,1.),t/stop)

def sigma(F):
    if 21<=F<50:return 2.4*envelope(F-21,8)+2.15*exp(-((F-49.4)/2.8)**2)
    if 50<=F<95:return 3.0*envelope(F-50,11)+3.05*exp(-((F-95)/4.)**2)
    if 95<=F<162:return 3.8*envelope(F-95,12)+3.7*exp(-((F-161.8)/3.65)**2)
    if 163<=F<175:return 4.3*envelope(F-163,11)
    if 250<=F<299:return 2.85*exp(-(F-250.)/6.48)
    if 559<=F<658:return 4.7*envelope(F-559,14)+3.3*exp(-((F-657.6)/5.5)**2)
    if 658<=F<753:return 3.4*envelope(F-658,12)+2.35*exp(-((F-752)/3.9)**2)
    return 0.

@lru_cache(3)
def sheet(w,h):
    rng=np.random.default_rng(8247)
    def loom(x,y):
        return cv.resize(rng.standard_normal((y,x),dtype=np.float32),(w,h),interpolation=cv.INTER_CUBIC)
    # Visible longitudinal streaks, plate tooth and short pulp fibres.
    pulp=np.zeros((h,w),np.float32)
    for j in range(8500):
        x,y=rng.integers(0,w),rng.integers(0,h)
        l=rng.exponential(8)*w/1920; a=rng.uniform(-pi,pi)
        cv.line(pulp,(x,y),(x+round(l*cos(a)),y+round(l*cos(a-pi/2))),float(rng.uniform(-31,15)),1)
    y,x=np.ogrid[:h,:w]
    ripple=3.4*np.sin((x*.22+y)*1.27*1920/w)+1.8*np.cos((x-.3*y)*1.54*1920/w)
    return ((loom(28,15)*1.9+loom(270,164)*2.35+loom(46,820)*1.65+loom(925,585)*2.65+ripple+pulp)).astype(np.float32)

def process(a,F):
    if not (21<=F<175 or 250<=F<299 or 559<=F<753):return a
    h,w=a.shape[:2];sc=w/1920;eye=250<=F<299
    s=sigma(F)*sc
    if s>.18:
        ys,ye=(round(347*sc),round(721*sc)) if eye else (0,h)
        patch=a[ys:ye]
        # True aperture limit. The impulse cannot leak into the rails/type.
        if eye:
            speed=abs(iris(F-249.5)[0]-iris(F-250.5)[0])
            length=int(min(125.,.245*speed)*sc)//2*2+1
            smear=cv.blur(patch,(length,1)) if length>1 else patch
            blur=cv.GaussianBlur(smear,(0,0),s)
        else:
            blur=cv.GaussianBlur(patch,(0,0),s)
        amount=min(.93,.31+.32*s/sc)
        cv.addWeighted(patch,1-amount,blur,amount,0,dst=patch)
    if 162<=F<175:return a
    gray=cv.cvtColor(a,cv.COLOR_BGRA2GRAY)
    white=(F<95 or 559<=F<658)
    tooth=sheet(w,h)
    # Modulate only the extremes. Avoid a dirty veil on the character and crystal.
    if white: strength=cv.LUT(gray,np.interp(np.arange(256),[0,32,98,166,232,255],[.34,.85,.13,.10,.98,.84]).astype('float32'))
    else: strength=cv.LUT(gray,np.interp(np.arange(256),[0,24,76,155,233,255],[.06,.38,.09,.09,.88,.69]).astype('float32'))
    if eye:strength[round(285*sc):round(786*sc)]=0
    shift=(tooth*strength).round().astype(np.int16)
    b,g,r,alpha=cv.split(a)
    return cv.merge([cv.add(px,shift,dtype=cv.CV_8U) for px in (b,g,r)]+[alpha])
