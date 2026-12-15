"""R7 • projected pupil centres on the drawing plane and checks on the actual
decoder output.  Local tests are not face recognition or a blind assessment.
Use the same frame number F and pixel-centre convention as the picture pass.
"""
import sys, math
from pathlib import Path
import cv2,numpy as np
from hand_review import H, K, store
def pins(f):
    tx,ty,mix=K.fixation(f);ct=math.cos(.3012);st=math.sin(.3012)
    blink=K.ease(f,831.2,833.94)-K.ease(f,835.18,840.02)
    wake=K.ease(f,859.,866.)-K.ease(f,869.,881.)
    op=(1.-blink)*(.884+.074*mix+.039*wake)
    bx,by=K.point(f)
    def pin(x,y):
        return K.hero(f,764.+ct*x+st*y,264.5-st*x+ct*y)
    r=dict(F=f,P=f-9,seconds=(f-9)/30,opening=op,glance_u=tx,glance_v=ty,bird_x=bx,bird_y=by)
    for side,sgn,inner,outer in [('west',-1,37.5,124.),('east',1,33.5,122.5)]:
        base=sgn*(inner+outer)*.5
        x=tx-sgn*(2.31-.92*mix)
        y=-4.28+ty-sgn*.11*tx
        px,py=pin(x+base,y)
        u=(abs(x+base)-inner)/(outer-inner)
        curve=4.*u*(1.-u)
        chord=(9.-.63*(sgn>0))*(1.-u)+(-11.4+.46*(sgn>0))*u
        top=chord+curve*(8.45*(1.-op)-17.85*(1.+.16*(1.-2.*u))*op)
        lower=chord+curve*(8.45*(1.-op)+12.76*(.72+.73*u)*op)
        r.update({side+'_'+k:v for k,v in [('x',px),('y',py),('u',x),('v',y),('h',lower-top),('in_slit',int(top<=y<=lower and op>.088))]})
    return r
def darkness(row,f,frame):
    k=frame.shape[1]/1920.
    phi=math.radians(K.carriage(f)[3])-.3012
    c=math.cos(phi);s=math.sin(phi);z=k*K.HERO[2]*K.plane(f,0).s
    for side in ('west','east'):
        x=row[side+'_x']*k;y=row[side+'_y']*k
        p,q=round(x),round(y)
        if min(p,q,frame.shape[1]-p,frame.shape[0]-q)<25*z:
            row[side+'_dip']=row[side+'_dark']=-1
            continue
        a=int(math.ceil(z*18.));yy,xx=np.mgrid[q-a:q+a,p-a:p+a]
        u=(c*(xx+.5-x)+s*(yy+.5-y))/z
        v=(-s*(xx+.5-x)+c*(yy+.5-y))/z
        area=(u/2.95)**2+(v/6.75)**2<=1.
        flank=(abs(u)>7.1)&(abs(u)<12.1)&(abs(v)<4.)
        red=frame[yy,xx,2].astype(float)
        row[side+'_dip']=float(np.median(red[flank])-np.median(red[area]))
        row[side+'_dark']=round(float(np.mean(red[area]<117)),4)
    return row
def collect(dest,movie=None):
    data={f:pins(f)for f in range(821,894)}
    if movie is not None:
        if movie.is_dir():
            for f,row in data.items():
                im=movie/('IRIS_F%04d.png'%f)
                if not im.is_file():continue
                darkness(row,f,cv2.imdecode(np.frombuffer(im.read_bytes(),np.uint8),1))
            data={k:v for k,v in data.items()if 'west_dip'in v}
        else:
            import av
            with av.open(str(movie))as v:
                st=v.streams.video[0];st.thread_count=4
                v.seek(int(26/float(st.time_base)),stream=st)
                for frame in v.decode(st):
                    f=round(frame.time*30)+9
                    if f>893:break
                    if f in data:darkness(data[f],f,frame.to_ndarray(format='bgr24'))
            assert all('west_dip'in row for row in data.values())
    store(dest/'gaze.csv',list(data.values()))
    for f,row in data.items():
        if f in (830,833,835,837,841,844,850,853,857,861,871,879):
            print(f,*[round(float(row[q]),2)for q in ('opening','west_h','east_h','west_u','east_u','west_v','east_v','west_dip','east_dip')if q in row])
if __name__=='__main__':collect(Path(sys.argv[1]),Path(sys.argv[2])if len(sys.argv)>2 else None)
