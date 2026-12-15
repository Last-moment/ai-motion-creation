"""Frame checks for IRIS R11. Read the actual decoded print stills.
Geometry is a search prior only. Missing features are left empty.
The straight line gives x at y=540. Gold band points are independently
fitted with a circle. A red label and the glint on the ice use chroma.
"""
import cv2,numpy as np,math,csv,sys
from pathlib import Path
cv2.setNumThreads(2);cv2.ocl.setUseOpenCL(False)
src,track,out=map(Path,sys.argv[1:4])
add=Path(sys.argv[4])if len(sys.argv)>4 else src
rows=list(csv.DictReader(track.read_text('utf-8-sig').splitlines()))
observed=[];last=None
def get(f):
 p=src/f'F{f:04d}.jpg'
 if not p.exists():p=add/p.name
 a=cv2.imdecode(np.frombuffer(p.read_bytes(),np.uint8),1)
 assert a.shape==(1080,1920,3)
 return a
def follow(a,k,x,y):
 if k=='slash':
    # Over a broad range of rows, find strong descending transitions out
    # of the yellow stock. Subpixel interpolation of half contrast on
    # each scanline, median inliers of the dominant line at 37 degrees.
    yy=np.arange(92,831,2)[:,None]
    xx=np.rint(x+math.tan(math.radians(37))*(540-yy)).astype('i4')+np.arange(-167,168)[None,:]
    valid=((xx>=0)&(xx<1920)).all(1)
    yy,xx=yy[valid],xx[valid]
    if not len(xx):return
    b,g,r=np.moveaxis(a[yy,xx].astype('f4'),-1,0)
    strength=cv2.GaussianBlur(.63*r+.24*g-.62*b,(15,1),5.)
    grad=strength[:,:58*-1]-strength[:,58:]
    t=grad.argmax(1);j=np.arange(len(t))
    ok=(strength[j,t]>94)&(strength[j,t+58]<72)&(grad[j,t]>74)
    if ok.sum()<20:return
    # Restrict to the transition, not later dips in the iris engraving.
    l=np.where((strength[j[:,None],t[:,None]+np.arange(59)[None,:]]>67),1,0).sum(1)
    vals=xx[j,t+l]+math.tan(math.radians(37))*(yy[:,0]-540)
    data=vals[ok]
    freq=np.histogram(data,np.arange(x-205,x+207,2.))[0]
    peak=np.convolve(freq,np.ones(13),mode='same').argmax()*2+x-204
    good=data[np.abs(data-peak)<20]
    if len(good)<20 or len(good)<.27*len(data):return
    u=np.median(good)
    return u,540.,len(good),np.median(np.abs(good-u))
 elif k=='ring':
    # Fixed step along each ray, fit the centres of observed pigment bands.
    theta=np.arange(360)*np.pi/180
    rad=np.arange(467,641)
    xx=np.rint(x+np.cos(theta)[:,None]*rad).astype('i4')
    yy=np.rint(y+np.sin(theta)[:,None]*rad).astype('i4')
    valid=((xx>=0)&(xx<1920)&(yy>=0)&(yy<1080)).all(1)
    xx=xx[valid];yy=yy[valid]
    if not len(xx):return
    b,g,r=np.moveaxis(a[yy,xx].astype('f4'),-1,0)
    mask=np.maximum(0,np.minimum(np.minimum(r-143,g-115),np.minimum(r-b-42,g-b-15)))
    cnt=(mask>0).sum(1);good=(cnt>=14)&(cnt<105)&(mask.sum(1)>447)
    def cog(x):return (mask[good]*x[good]).sum(1)/mask[good].sum(1)
    u,v=cog(xx),cog(yy)
    for i in range(3):
        if len(u)<53 or np.ptp(u)<414 or np.ptp(v)<377:return
        X,Y,C=np.linalg.lstsq(np.stack((2*u,2*v,np.ones_like(u)),axis=1),u*u+v*v,rcond=None)[0]
        r=math.sqrt(C+X*X+Y*Y)
        error=np.abs(np.hypot(u-X,v-Y)-r)
        if i<2:u,v=u[error<11],v[error<11]
    if 528.<r<578.:return X,Y,len(u),np.median(error)
 elif k in ['ice','special']:
    w,h=(43,43) if k=='ice'else (119,95)
    px,py=round(x),round(y)
    if px<w or py<h or px>=1920-w or py>=1080-h:return
    b,g,r=np.moveaxis(a[py-h:py+h+1,px-w:px+w+1].astype('f4'),-1,0)
    if k=='ice':mask=np.maximum(0,np.minimum(np.minimum(r-b-29.,g-b-21.),np.minimum(r-105.,g-91.)))
    else:mask=np.maximum(0,np.minimum(np.minimum(r-134.,r-g-83.),r-b-50.))
    m=cv2.moments(mask);n=int((mask>0).sum())
    if m['m00']<500 or n<(53 if k=='ice' else 2200):return
    u=px-w+m['m10']/m['m00'];v=py-h+m['m01']/m['m00']
    return u,v,n,''
windows={'slash':(41,46),'ring':(101,114),'special':(255,267),'ice':(444,462)}
for row in rows:
 k=row['anchor'];f=int(row['F'])
 if k not in windows or not windows[k][0]<=f<=windows[k][1]:continue
 if last!=f:im=get(f);last=f
 x,y=float(row['x']),float(row['y'])
 z=follow(im,k,x,y)
 item=dict(F=f,P=f-9,anchor=k,prior_x=x,prior_y=y,found_x='',found_y='',distance='',support=0,spread='',status='unresolved')
 if z is not None:
    u,v,n,error=z;d=round(math.hypot(u-x,v-y),3)
    item.update(found_x=round(float(u),3),found_y=round(float(v),3),distance=d,support=n,
        spread=round(float(error),3) if error!='' else '',status='review'if d>({'slash':32.,'special':16.}.get(k,18.))else'measured')
 observed.append(item)
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('w',newline='',encoding='utf-8-sig')as fp:
 t=csv.DictWriter(fp,list(observed[0]));t.writeheader();t.writerows(observed)
for name in windows:
 print(name,','.join(str(x['F'])+'='+str(x['distance'])for x in observed if x['anchor']==name))
