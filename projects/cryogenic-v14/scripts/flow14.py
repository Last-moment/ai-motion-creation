"""Check the final pupil carry at 1080p with forward-backward LK, no stabilizer."""
import json,cv2 as cv,numpy as np
from movement import iris
from score import P
cv.setNumThreads(1)
def verify(name):
 cap=cv.VideoCapture(str(P/'output'/name));cap.set(cv.CAP_PROP_POS_FRAMES,259)
 rows=[]
 for F in range(259,289):
    ok,bgr=cap.read();assert ok
    current=cv.cvtColor(bgr,cv.COLOR_BGR2GRAY)
    if F>259:
        # Reject the rail itself and specular highlights. Compare robust
        # translation of surviving points against a pupil-centred similarity.
        x,y=955+prev[0],534+prev[2]
        mask=np.zeros_like(current)
        cv.ellipse(mask,(round(x),round(y)),(210,109),0,0,360,255,-1)
        points=cv.goodFeaturesToTrack(prior,250,.003,7,mask=mask,blockSize=5)
        args={'winSize':(27,27),'maxLevel':3}
        forward,a,_=cv.calcOpticalFlowPyrLK(prior,current,points,None,**args)
        backward,b,_=cv.calcOpticalFlowPyrLK(current,prior,forward,None,**args)
        ok=(a.flatten()>0)&(b.flatten()>0)&(np.linalg.norm((backward-points)[:,0],axis=1)<.75)
        assert ok.sum()>=7,(F,ok.sum())
        start=points[ok,0,:];stop=forward[ok,0,:]
        next=iris(F-250)
        target=np.array([next[0]-prev[0],next[2]-prev[2]])
        delta=stop-start-(start-[x,y])*(next[1]/prev[1]-1)
        measure=np.median(delta,axis=0)
        rows.append(dict(previous=stamp,F=F,accepted=int(ok.sum()),x=round(float(measure[0]),3),dx=round(float(target[0]),3),dy=round(float(measure[1]),3),error=round(float(np.linalg.norm(measure-target)),3)))
    stamp=F;prior=current;prev=iris(F-250)
 cap.release()
 good=[i for i in rows if i['x']<0]
 print(name,len(good),len(rows),rows[7],max(a['error'] for a in rows))
 assert len(good)==len(rows)==29 and max(row['error'] for row in rows)<1.5
 return dict(bridged_inserts=[],algorithm='LK forward-backward <0.75 px on pupil ROI, no frame interpolation',data=rows)
if __name__=='__main__':
 for name in ['Cryogenic_sync.mp4','film.mp4']:
    if (P/'output'/name).is_file():
        t=verify(name)
        (P/'Diagnostics'/('flow-'+name[:-4]+'.json')).write_text(json.dumps(t,indent=2)+'\n')
