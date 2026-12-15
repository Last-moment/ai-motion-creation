"""Check the held palm, hinge and star in the final print.
    python tests/release13.py <project> <report_folder> <release.mp4>
Engineering frame F=9 is release P=0. Take the native 30 Hz presentation
timestamp, not the first frame returned by a decimal time seek. Coordinates
called projected are not pixel tracking. Masks use the decoded native RGB.
"""
from pathlib import Path
import csv,sys,json,math
import av
import numpy as np
NAME=Path(__file__).resolve().parents[1]
base,out,movie=map(lambda k:Path(k).resolve(),sys.argv[1:4])
sys.path[:0]=[str(base),str(NAME)]
import film,hand6 as h,kings4 as k,paper6 as paper,r4move as motion
import streak12 as streak,lighting_d as lamp,accents,passage
from score import carry
out.mkdir(parents=True,exist_ok=True)
def dump(name,data):
    with (out/name).open('w',newline='',encoding='utf-8-sig')as dst:
        w=csv.DictWriter(dst,fieldnames=list(data[0]))
        w.writeheader()
        for row in data:
            w.writerow({key: round(float(x),6) if isinstance(x,(float,np.floating)) else x for key,x in row.items()})
def frames(first,last):
    with av.open(str(movie))as stream:
        v=stream.streams.video[0]
        assert v.average_rate==30 and (v.width,v.height)==(1920,1080)
        v.thread_count=3
        stream.seek(int((first-9)/30/v.time_base),stream=v)
        count=first
        for t in stream.decode(v):
            n=t.pts*v.time_base*30
            assert n.denominator==1
            f=int(n)+9
            if f<first:continue
            if f>last:break
            assert count==f
            yield f,dict(F=f,P=int(n),time_s=float(n/30),pts=t.pts),t.to_ndarray(format='bgr24')
            count+=1
        assert count==last+1,count
def line_scan(img,W,E):
    # Dark interior -> exterior in both directions across the narrow wrist.
    # Reject cropped arms, articulated jewellery, and uncovered background.
    v=(W-E)/np.linalg.norm(W-E)
    centre=W-v*16.
    normal=np.array([-v[1],v[0]])
    offsets=np.arange(-138,139)
    Q=np.rint(centre+offsets[:,None]*normal).astype(int)
    if np.any(Q<0) or (Q[:,0]>=1920).any() or (Q[:,1]>=1080).any():return (None,)*3
    b,g,r=img[Q[:,1],Q[:,0]].astype('int16').T
    dark=((r<99)&(g<70)&(b<113)).astype(int)
    inside=np.convolve(dark,np.ones(5,int),mode='same')>2
    lo=np.where((offsets<0)&(~inside))[0];hi=np.where((offsets>0)&(~inside))[0]
    if not inside[138] or not len(lo) or not len(hi):return (None,)*3
    i,j=lo[-1],hi[0]
    if not 30<j-i<167:return (None,)*3
    point=centre+(offsets[i]+offsets[j])*.5*normal
    return point[0],point[1],j-i-1
def tri(f):
    cam=k.carriage(f);p=h.pose(f)
    C=h.project(cam,[h.SHOULDER,p['E'],p['w'],p['bones']['middle'][-1]])
    return p,cam,C
def arm_track():
    table=[]
    for f,row,img in frames(853,905):
        p,cam,(S,E,W,T)=tri(f)
        G=h.project(cam,h.mesh(f)[0][:,:3])
        B=k.point(f);xx,yy,span=line_scan(img,W,E)
        dv=(W-S);projection=E[1]-S[1]-dv[1]*(E[0]-S[0])/dv[0] if dv[0]>0.01 else None
        ang=float(np.degrees(np.arctan2(E[1]-W[1],W[0]-E[0])))
        row.update(model_y=p['w'][1],upper=carry(f,h.SHOULDER_KEYS),fore=carry(f,h.FORE_KEYS),camera_x=cam[0],camera_y=cam[1],
           projected_x=W[0],projected_y=W[1],rightmost=G[:,0].max(),top=G[:,1].min(),px_tip=T[0],py_tip=T[1],
           elbow_depth=projection,projected_fore=ang,beak_base_x=B[0],beak_base_y=B[1],
           scan_x=xx,scan_y=yy,width=span,scan='cropped' if span is None else 'ok',
           palm_ny=p['N'][1],to_lens=p['N']@h.unit(np.array(cam[:3])-p['w']))
        table.append(row)
    dump('support.csv',table)
def red(img,q,radius=50):
    x,y=np.rint(q).astype(int)
    u,v=max(0,x-radius),max(0,y-radius)
    if x+radius<=0 or y+radius<=0 or u>=1920 or v>=1080:return 0,None,None
    cut=img[v:y+radius+1,u:x+radius+1].astype('int16')
    b,g,r=np.moveaxis(cut,-1,0)
    iy,ix=np.nonzero((r>159)&(r-g>75)&(r-b>27)&(b-g>6))
    ix+=u;iy+=v
    ok=(ix-q[0])**2+(iy-q[1])**2<=radius**2
    if ok.sum()<56:return int(ok.sum()),None,None
    return int(ok.sum()),np.median(ix[ok]),np.median(iy[ok])
def label(f):
    a,_=accents.words(f)
    return streak.caption(f,1536+.37*(1175+.752*a-1198.))
def star_track():
    table=[]
    for f,row,img in frames(1047,1100):
        orb=lambda z:passage.xy(streak.GARDEN,z)
        petal=orb(f)
        pivot=lamp.carrier(f)
        b,g,r=np.moveaxis(img,-1,0)
        bright=(r>182)&(g>181)&(b>132)&(g>=b)
        area=bright.mean()*100
        rcount,x,y=red(img,petal)
        draw=1056 if f<=1076 else 1093
        phase=getattr(streak,'phase',lambda t:t)(f)
        centre=passage.xy(streak.STITCH,phase) if f<=1066 else (None,None)
        row.update(shot=film.shot(f),iris_1056=motion.gate(f,1056),iris_1093=motion.gate(f,1093),
           pivot_x=pivot[0],pivot_y=pivot[1],pivot_step=math.dist(lamp.carrier(f-1),pivot),
           field_x=petal[0],field_y=petal[1],field_step=math.dist(orb(f-1),petal),
           rim_x=centre[0],rim_y=centre[1],label_x=label(f),label_dx=label(f)-label(f-1),
           ivory=area,crimson_count=rcount,ink_x=x,ink_y=y,
           visible='colour' if x is not None else 'no_sample')
        table.append(row)
    dump('hinge.csv',table)
if __name__=='__main__':
    arm_track()
    star_track()
    print('F0853–0905 + F1047–1100 checked against 30 Hz PTS',movie.name)
