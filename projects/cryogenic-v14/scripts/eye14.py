"""Sample the C06 image planes, then independently inspect the encoded aperture."""
import json,csv,sys,os
from pathlib import Path
import cv2 as cv,numpy as np
from movement import iris,iris_sky,strip_x,EYE_RECT
from curves import ease_at as E
from score import P
from emulsion import sigma
from PIL import Image
cv.setNumThreads(1)
OUT=P/'Diagnostics'
L=Image.open(P/'art/layers/blue.png').size;B=Image.open(P/'art/daybreak.png').size
frames=range(250,299)
def save(name,obj):
 (OUT/name).write_text(json.dumps(obj,indent=1,ensure_ascii=False)+'\n')
def layout(f,j):
 t=f
 dx,w,y=iris(t);ax=955+dx+strip_x(j,f,E('brake',f,-1,23));ay=534+y+j*8
 x0,y0,bw=iris_sky(ax,ay,w,f)
 wf=w*1.025;fx=ax-.5435*wf;fy=ay-.256*wf
 top=534+j*231-(16 if j else 187);bottom=1068+2*j*231-top
 def margins(x,y,r,size):
    return [-x,x+r-1920,top-y,y+r*size[1]/size[0]-bottom]
 return margins(fx,fy,wf,L),margins(x0,y0,bw,B)
def speed(t):
 x,y=iris(t-.0001)[0],iris(t+.0001)[0];return (x-y)/.0002
def old_iris(f):
 return iris(f)[0]  # C06 unchanged since V13
def curves():
 m=np.array([[layout(f,j) for j in (-1,0,1)] for f in np.arange(0,48.001,.125)])
 minima=m.min(axis=(0,1));print('Margins',minima)
 assert np.all(minima>7)
 verts=np.array([955+iris(i)[0] for i in range(49)])
 prior=np.array([955+old_iris(i) for i in range(49)])
 from flash import EVENTS
 assert [n-26 for n in EVENTS if 121<=n<188]==[95]
 assert np.all(np.diff(verts,n=2)>0) and np.all(np.diff([speed(i/8.) for i in range(385)])<0)
 assert np.all(np.diff(verts)<-3.35) and EYE_RECT==(0,347,1920,374)
 assert np.isclose(prior[0],1491.0) and np.isclose(prior[48],640.2)
 def series(a):return [round(float(x),5) for x in a]
 z=dict(id='06',a=250,b=298,f=259,values=series(verts),before=series(prior),speed=[None]+series(-np.diff(verts)),beforeSpeed=[None]+series(-np.diff(prior)))
 save('eye.json',dict(strikes=[3,9,15,21],shots=[z]))
 with (OUT/'eye14.csv').open('w',newline='') as fp:
    wr=csv.writer(fp);wr.writerow(['F','seconds','V13_x','V14_x','V14_px_per_frame','px_width','eye_y','sigma','min_actor_X_padding','min_sky_X_padding'])
    for f in range(49):
        wr.writerow([250+f,*series([(250+f)/30,prior[f],verts[f],speed(f),iris(f)[1],534+iris(f)[2],sigma(250+f),m[8*f,:,0,:2].min(),m[8*f,:,1,:2].min()])])
 u=8.62*30-250
 v0=(old_iris(u-.0001)-old_iris(u+.0001))*5000
 v1=speed(u)
 r=dict(time=8.62,nearest_f=259,speed_old=v0,speed_new=v1,first_step=verts[0]-verts[1],last_step=verts[-2]-verts[-1],peak_velocity=speed(0),extra_accelerations=0,old_travel=float(np.ptp(prior)),travel=float(np.ptp(verts)),percent_reduction=100*(1-np.ptp(verts)/np.ptp(prior)),old_offset=old_iris(u),offset=iris(u)[0],aperture=EYE_RECT,actor_padding=series(minima[0]),sky_padding=series(minima[1]),steps=385,strips=3)
 save('tracking.json',r);print(r)
def pixels(file,offset=0):
 cap=cv.VideoCapture(str(file));cap.set(cv.CAP_PROP_POS_FRAMES,250-offset)
 obs=[]
 for F in frames:
    ok,a=cap.read();assert ok
    gray=cv.cvtColor(a,cv.COLOR_BGR2GRAY)
    for y0,y1 in [(287,319),(347,721),(749,781)]:
        patch=gray[y0+3:y1-3]
        for side,s in [('left',patch),('right',patch[:,::-1])]:
            swatch=s[:,:6];inner=s[:,8:19]
            obs.append([F,y0,side,round(float(swatch.mean()),2),round(float((swatch<=12).mean()),4),round(float(inner.mean()),2),round(float(swatch.std()),3)])
 cap.release()
 with (OUT/('edges-'+file.stem+'.csv')).open('w',newline='') as fp:
    wr=csv.writer(fp);wr.writerow(['frame','strip_top','side','mean','dark_fraction','inner_mean','std']);wr.writerows(obs)
 print(file.name,len(obs),min(obs,key=lambda k:k[3]),max(obs,key=lambda k:k[4]),min(obs,key=lambda k:k[6]))
 assert len(obs)==294 and max(k[4] for k in obs)<.90
if __name__=='__main__':
 curves()
 for f in sys.argv[1:]:pixels(Path(f),225 if Path(f).name=='eye14.mp4' else 0)
