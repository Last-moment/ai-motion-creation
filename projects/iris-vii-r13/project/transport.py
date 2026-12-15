"""Colour carry and displaced blocks on a finite 30p workprint.

This is a compositor, not a damaged movie file. Compute inverse optical
flow on the real sub-frame integrated frames of the arriving shot. Use
that motion to transport samples of the departing shot. The matte is
carried with its sample addresses, not a different tiled random mask on
each frame. At the next clean frame all history is discarded. A separate
pending negative is held for two frames before a stepped decay.

The sampler supports arbitrary ordering. Rendering one selected frame
alone visits the same short run-up as rendering it as part of the movie.
"""
from pathlib import Path
import hashlib,os
from functools import lru_cache
import numpy as np
import cv2
from PIL import Image
import tape,opticsbench
cv2.setNumThreads(1)
cv2.ocl.setUseOpenCL(False)
LEVEL=tape.dial('IRIS_MOSH')
# start frame, region, horizontal block count, vector scale, exposure.
# A held negative is rebuilt in the second half of a blue botanical plate.
WINDOWS=[
 (43,'sun',113,1.17,(.73,.48,.16)),
 (97,'screw',80,1.27,(.83,.9,.66,.61,.31,.12)),
 (239,'print',99,1.48,(.37,.91,.81,.43,.18)),
 (351,'foil',101,1.24,(.91,.81,.66,.48,.19)),
 (504,'penumbra',126,1.53,(.6,.82,.62,.34,.18)),
 (613,'lids',95,1.33,(.79,.54,.33,.13)),
 (687,'negative',76,1.22,(.91,.94,.82,.77,.61,.44,.26,.13)),
 (762,'print',89,1.32,(.84,.83,.65,.46,.19)),
 (835,'foil',118,1.46,(.68,.59,.31,.13)),
 (945,'screw',85,1.12,(.81,.65,.43,.16)),
 (1056,'nova',110,1.9,(.83,.74,.71,.56,.44,.21,.13))]
# Temporal displacement windows each have one donor. Selected cells are
# thinned before the star or the next deliberately dry frame arrives.
WINDOWS=[
 (43,'sun',113,1.19,(.675,.54,.313,.148,.047)),
 (351,'foil',106,1.27,(.874,.827,.632,.434,.267,.137,.055)),
 (504,'penumbra',131,1.38,(.548,.776,.45,.163)),
 (687,'negative',77,1.33,(.83,.957,.81,.664,.528,.363,.246,.147,.07)),
 (945,'screw',89,1.21,(.73,.661,.433,.311,.214,.121,.054))]

import registration2 as reg
if reg.FAULTS:WINDOWS=reg.HOLDS
CUES={a+j:(a,name,width,scale,env) for a,name,width,scale,env in WINDOWS for j in range(len(env))}
BANK=os.getenv('IRIS_BEFORE')
def sha(data):return hashlib.sha256(data).hexdigest()
def luminance(frame):
    reduced=cv2.resize(frame,(480,270),interpolation=cv2.INTER_AREA)
    return cv2.GaussianBlur(cv2.cvtColor(reduced,cv2.COLOR_RGB2GRAY),(3,3),.69)
def safe(x):return np.maximum(0.,np.minimum(1.,x))
def smooth(a,b,x):
    t=safe((x-a)/(b-a))
    return t*t*(3.-2.*t)
@lru_cache(12)
def mask(count,name):
    r=np.random.default_rng(0x1847+count)
    row=round(count*9/16*(1.32 if name=='lids' else 1.12))
    y,x=np.mgrid[0:row,0:count].astype(np.float32)
    x=(x+.5)/count-.5;y=(y+.5)/row-.5
    size=np.sqrt((1.74*x)**2+(1.08*y)**2)
    if name=='penumbra':
        q=smooth(.12,.025,np.abs(y-.15*np.sin(7.*x)))*smooth(-.5,-.1,x)
    elif name=='nova':
        q=smooth(.11,.033,np.abs(np.hypot(x-.12,y+.02)-.32))
    elif name=='sun':
        # Retain the disappearing circle along the upper left sky only.
        q=smooth(.59,.18,np.hypot((x+.12)*1.1,y+.17))
        q*=.21+.79*smooth(.07,.32,size)
    elif name=='negative':
        q=.21+.79*smooth(-.51,.23,.91*x+1.14*y)
        q*=smooth(.38,.27,np.abs(y+.056))
    elif name=='print':
        # The leading edge of a fragile plate drops over the right margin.
        q=smooth(-.23,.20,x-.22*y)*smooth(.48,.37,abs(y))
    elif name=='screw':
        q=smooth(.78,.36,size)*(.125+.88*smooth(.068,.33,size))*smooth(.443,.332,abs(y+.13*x))
    elif name=='foil':
        q=smooth(.84,.39,size)*smooth(.207,.334,np.hypot(x*1.19,y*1.48))*smooth(.462,.276,abs(y))
        q*=.22+.78*smooth(.036,.126,abs(y))
    else:
        # Two strips continue through the die cut. The pearl stays bright.
        q=smooth(.13,.032,np.abs(np.abs(y+.24*x)-.146))*smooth(.081,.21,size)
    large=cv2.resize(r.random((max(4,row//4),count//5),dtype=np.float32),(count,row),interpolation=cv2.INTER_LINEAR)
    noise=r.random((row,count),dtype=np.float32)*.43+large*.57
    return (q*.94+.065).astype(np.float32),noise
@lru_cache(2)
def maps(w,h):
    return np.stack(np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)),axis=-1)
def field(one,two,cols,rows):
    # Current -> previous. Match in the arriving picture, including the
    # diagonal and radial portions. The old picture supplies texture only.
    engine=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    engine.setFinestScale(1)
    engine.setVariationalRefinementIterations(4)
    flow=engine.calc(one,two,None)
    coarse=cv2.resize(flow,(cols,rows),interpolation=cv2.INTER_AREA)
    return coarse
class Bank:
    def __init__(self,dims,sample):
        self.w,self.h=dims
        self.plain=lru_cache(maxsize=12)(sample)
        self.cache={}
        self.results={}
        self.zone=None
    def image(self,n):
        return np.frombuffer(self.plain(n),np.uint8).reshape(self.h,self.w,3)
    def take(self,n):
        raw=self.plain(n)
        if n in opticsbench.CHANNEL:return opticsbench.trail(self,n)
        if LEVEL<=0 or n not in CUES:return raw
        start,name,cols,scale,env=CUES[n]
        if self.zone!=start:
            self.cache.clear()
            self.zone=start
            self.address=None
        if n not in self.cache:
            for i in range(start,n+1):
                if i not in self.cache:
                    self.cache[i]=self._step(i,start,name,cols,scale,env)
        if BANK:
            d=Path(BANK);d.mkdir(exist_ok=True,parents=True)
            Image.fromarray(self.image(n)).save(d/f'F{n:04}.png',compress_level=1)
        return self.cache[n]
    def _step(self,n,start,name,cols,scale,env):
        old=self.image(start-1);now=self.image(n)
        h,w=now.shape[:2]
        j=n-start;power=env[j]
        weight,random=mask(cols,name)
        rows=len(weight)
        if reg.FAULTS:
            weight=reg.pullback(weight,name,j,len(env))
        keep=False
        if j==0:
            # The in-point takes its motion from the departing shot.
            # Following frames take the motion of the arriving geometry.
            if keep:g1,g0=luminance(now),luminance(old)
            else:g1,g0=luminance(old),luminance(self.image(start-2))
            self.address=np.zeros((rows,cols,2),np.float32)
            self.previous=np.zeros_like(self.address)
        else:
            g1,g0=luminance(now),luminance(self.image(n-1))
        flow=field(g1,g0,cols,rows)
        motion=np.hypot(flow[:,:,0],flow[:,:,1])
        # Divide fast roll by a soft speed limit before integrating.
        v=flow*np.minimum(1.,18./np.maximum(.01,motion))[:,:,None]
        # Preserve the last vector when the new exposure is low contrast.
        sustain={'sun':.23,'penumbra':.332,'negative':.434,'screw':.236,'foil':.321}[name]
        if not j:sustain=0.
        v=(1.-sustain)*v+sustain*self.previous
        self.previous=v
        stride=.75+.66*random
        if keep:
            stride*=float(j>=2)*(1.73 if j==2 or j==5 else .38)
        df=v*(stride*scale)[:,:,None]
        # Block vectors are quantised to half-pixel units on the workprint.
        df=np.round(2*df)*.5
        lookup=maps(cols,rows)+df*np.array([cols/480,rows/270],np.float32)
        self.address=cv2.remap(self.address,lookup,None,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE)*.94+df
        disp=self.address.copy()
        disp*=np.array([w/480,h/270],np.float32)
        dist=np.hypot(disp[:,:,0],disp[:,:,1])*1920./w
        disp*=np.minimum(1.,214./np.maximum(.01,dist))[:,:,None]
        uv=cv2.resize(disp,(w,h),interpolation=cv2.INTER_NEAREST)
        source=cv2.remap(old,maps(w,h)+uv,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
        flow_energy=np.minimum(motion*.13,1.)
        if keep:
            sel=power*(weight*.76+.052)
            a=smooth(-.105,.05,sel-random*.92)*smooth(.09,.19,weight)
            # Hold the clean sheet for two complete frames. The motion
            # continues behind it and only selected blocks are disturbed.
            base=old
        else:
            sel=power*(.81*weight+.225*flow_energy*weight)
            a=smooth(-.18,.12,sel-random*.85)*smooth(.1,.36,weight)
            base=now
        a*=smooth(.0,.58,power)*(.955 if keep else .975)
        if name=='penumbra':
            import emulsion
            px,py,*_=emulsion.body(n)
            y,x=np.ogrid[:rows,:cols]
            a*=smooth(81.,199.,np.hypot(x*1920./cols-px,y*1080./rows-py))
        matte=cv2.resize(a,(w,h),interpolation=cv2.INTER_NEAREST)
        if reg.FAULTS:
            source,matte=reg.negative(name,source,base,matte,j,len(env))
        out=cv2.blendLinear(source,base,matte,1.-matte)
        if LEVEL!=1.:
            out=cv2.addWeighted(out,LEVEL,now,1.-LEVEL,0.)
        if n in CUES:
            diff=cv2.absdiff(out,now).max(axis=-1)
            self.results[n]=dict(frame=n,sec=round(n/30.,6),window=name,plate=start-1,
                     delta12=round(float((diff>12).mean()*100),5),delta_mean=round(float(diff.mean()),5),
                     old_delta12=round(float((cv2.absdiff(out,old).max(axis=-1)>12).mean()*100),5),
                     move_median_px=round(float(np.median(motion))*4,4),
                     move_p90_px=round(float(np.percentile(motion,90))*4,4),
                     rgb_before=sha(self.plain(n)),rgb=sha(out))
        return out.tobytes()
