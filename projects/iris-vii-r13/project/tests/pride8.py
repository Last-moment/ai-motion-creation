"""Check both lions against decoded frames, based on predicted socket centres.
Only the search window is rig-derived. Cyan coverage, separation and the nearest
red stamp colour are measured on the native-sized 4:4:4 review frames.
"""
from pathlib import Path
import csv,math,sys,json
import numpy as np
import cv2
cv2.setNumThreads(2);cv2.ocl.setUseOpenCL(False)
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
import kings4 as K
from hand6 import project
def lamps(t,west):
    if west:return [K.western(t,v) for v in K.WEST_EYES]
    u,v,z,w,r=K.guard(t,False)
    A=K.Link(u,v,r,w/887.)
    return [K.plane(t,z).at(*A.at(*s)) for s in ((-33.5,-19.5),(-205.5,51.5))]
def window(im,x,y,w,h):
    a,b=max(0,round(x-w)),max(0,round(y-h))
    c,d=min(1920,round(x+w)),min(1080,round(y+h))
    if c<=a or d<=b:return None
    return im[b:d,a:c],a,b
def iris(im,pt,idx,S,west):
    x,y=pt
    W,H=((.34,.226) if not idx else (.192,.144)) if west else ((.296,.322) if not idx else (.192,.159))
    a=window(im,x,y,S*W,S*H)
    if a is None:return 0,None,None,None
    patch,j,i=a
    b,g,r=np.moveaxis(patch.astype('int16'),2,0)
    row,col=np.indices(b.shape)
    support=((col+j-x)/(S*W))**2+((row+i-y)/(S*H))**2<=1.
    target=(b>=125)&(g>=90)&(b-r>71)&(g-r>51)&support
    if not np.any(target):return 0,None,None,None
    xx,yy=float(col[target].mean())+j,float(row[target].mean())+i
    clearance=None
    if west:
        low=window(im,x,y+98.,119,166.)
        p,x0,y0=low
        B,G,R=np.moveaxis(p.astype('int16'),2,0)
        red=(R>131)&(R-G>73)&(R-B>50)
        if np.any(red):
            distance=cv2.distanceTransform((~red).astype('uint8'),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
            valid=(row+i-y0>=0)&(row+i-y0<len(distance))&(col+j-x0>=0)&(col+j-x0<distance.shape[1])&target
            if np.any(valid):clearance=round(float(distance[row[valid]+i-y0,col[valid]+j-x0].min()),2)
    return int(target.sum()),round(xx,3),round(yy,3),clearance
def scan(path,dest):
    dest.mkdir(exist_ok=True,parents=True)
    data=[]
    for f in range(802,870):
        a=cv2.imdecode(np.fromfile(path/f'F{f:04d}.jpg',np.uint8),cv2.IMREAD_COLOR)
        assert a.shape[:2]==(1080,1920)
        for west in (False,True):
            if west and f<825 or not west and f>845:continue
            pair=lamps(f,west)
            d=math.dist(*pair)
            row=dict(F=f,P=f-9,seconds=round((f-9)/30,6),side='west' if west else 'east',axis=round(d,3))
            xy=[]
            for i,name in enumerate(('near','far')):
                c,x,y,gap=iris(a,pair[i],i,d,west)
                row[name+'_u'],row[name+'_v']=[round(h,4)for h in pair[i]]
                row[name+'_pixels'],row[name+'_x'],row[name+'_y'],row[name+'_red_px']=c,x,y,gap
                if c>=45:xy.append((x,y))
            row['centres_px']=round(math.dist(*xy),3) if len(xy)==2 else None
            row['lit']=len(xy)
            data.append(row)
    with (dest/'lions.csv').open('w',encoding='utf-8-sig',newline='')as h:
        w=csv.DictWriter(h,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    summary={}
    for k,l,h in [('west',829,865),('east',807,840)]:
        allrows=[x for x in data if x['side']==k]
        both=[x['F']for x in allrows if x['lit']==2]
        on=[x for x in allrows if l<=x['F']<=h]
        red=[(x[n+'_red_px'],x['F'],n)for x in on for n in ['near','far'] if x[n+'_red_px'] is not None]
        summary[k]=dict(range_F=[l,h],both=[min(both),max(both),len(both)] if both else [],
            partial=[x['F']for x in allrows if x['lit']==1],
            missed=[x['F']for x in on if x['lit']!=2],
            min_pixels=[min(x[n+'_pixels']for x in on)for n in ['near','far']],
            red_clearance=min(red)if red else None)
    summary['source']='Native-size decoded H.264 review images. Socket centres are projected priors, lit if >=45 cyan pixels per socket. Edge frames outside the test ranges may be dim.'
    (dest/'lions.json').write_text(json.dumps(summary,indent=2),'utf-8')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':scan(Path(sys.argv[1]),Path(sys.argv[2]))
