"""Read real silhouettes separately, then test the *print* on the same arcs.
Absolute frame number F throughout. P=F-9. No image files are edited.
Examples: python tests/hand_review.py rig out
          python tests/hand_review.py print out final.mp4
"""
import sys,csv,json,math
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import hand6 as H,kings4 as K,paper6 as B,regalia6 as L
import cv2
from easel import Easel
from math import pi
cv2.setNumThreads(2)
FINGERS=['index','middle','ring','little','thumb']
def store(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.suffix=='.json':path.write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n','utf8');return
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,list(data[0]));w.writeheader()
        for row in data:
            w.writerow({k:round(float(v),6) if type(v)==float or isinstance(v,np.floating) else v for k,v in row.items()})
def angle(a,b):return float(np.degrees(np.arccos(np.clip(H.unit(a)@H.unit(b),-1.,1.))))
def wrist(f):
    p=H.pose(f);cam=K.carriage(f)
    pro=lambda x:H.project(cam,x)
    hand=pro(np.vstack([p['w'],p['E'],L.cuff(f)]))
    bones={k:pro(v)for k,v in p['bones'].items()}
    return hand,bones
def inspect(f):
    p=H.pose(f);cam=K.carriage(f)
    raw=p['bones']
    hand,bones=wrist(f)
    vertex,paper=B.geometry(f,K.carriage)
    arm=H.unit(p['w']-p['E'])
    b=(p['N']@H.unit(np.asarray(cam[:3])-p['w']))
    assert np.linalg.norm(np.cross(p['D'],p['N'])-p['T'])<1.e-6
    # Check the upward palm over the whole timeline. A parallax follow can
    # pass the palm once it has completely left the film gate. Project all
    # mesh vertices, not just the wrist, before separating that case.
    assert p['N'][1]<0,(f,p['N'],b)
    mesh_x=H.project(cam,H.mesh(f)[0][:,:3])[:,0]
    if b<=0:assert mesh_x.max() < -64.,(f,b,mesh_x.max())
    length=lambda x:np.linalg.norm(x)
    row={'F':f,'P':f-9,'t':(f-9)/30,'nx':p['N'][0],'ny':p['N'][1],'nz':p['N'][2],'toLens':b,'rightmost_x':float(mesh_x.max()),'beyond_left':int(mesh_x.max()<0),
         'orthogonal':float(np.cross(p['D'],p['N'])@p['T']),
         'wrist_degrees':angle(p['D'],arm),
         'elbow_degrees':angle(arm,p['E']-H.SHOULDER),
         'upper':length(p['E']-H.SHOULDER),'lower':length(p['w']-p['E']),
         'radial_deg':np.degrees(np.arcsin(p['T']@arm)),'palmar_deg':np.degrees(np.arcsin(p['N']@arm))}
    for name,pt in zip(('wrist','elbow','cuff'),hand):row.update({name+'_x':pt[0],name+'_y':pt[1]})
    for k,pt in paper.items():
        x,y=H.project(cam,pt)[0];row[k+'_x']=x;row[k+'_y']=y
    for name in FINGERS:
        pt=raw[name]
        for j,d in enumerate(np.diff(pt,axis=0)):
            row[name+'_l'+str(j)]=length(d)/H.L
        for j,v in enumerate(p['angles'][name]):row[name+'_q'+str(j)]=v
        for j,(x,y) in enumerate(bones[name]):
            row[name+str(j)+'x']=x;row[name+str(j)+'y']=y
    row['palm_x'],row['palm_y']=hand[0]
    row['origami_x'],row['origami_y']=K.point(f)
    row['pendulum_deg']=np.degrees(np.interp(f,*L.swing()))
    return row
def separators(f):
    # Probe actual surroundings on three arcs of radius equal to the shorter
    # projected tip distance minus 0.8 pad radii. No assumed angular gap.
    base,b=wrist(f);W=base[0]
    arcs=[]
    def phase(u,r):
        p=b[u]-W;d=np.linalg.norm(p,axis=1)
        a=np.interp(r,d,np.unwrap(np.arctan2(p[:,1],p[:,0])))
        return a
    for k1,k2 in [('thumb','index'),('index','middle'),('middle','ring'),('ring','little')]:
        key=min((k1,k2),key=lambda k:np.linalg.norm(b[k][-1]-W))
        pad=20. if key=='thumb' else H.DIGITS[key][3]*.63*H.L
        radius=np.linalg.norm(b[key][-1]-W)-pad*2016./(K.carriage(f)[2]-H.pose(f)['bones'][key][-1,2])
        a=phase(k1,radius);bb=phase(k2,radius)
        # When the thumb ends inside the index knuckle, use a line to the
        # nearest point of the index. Its clear outer arc is still measurable.
        if key=='thumb' and radius<np.linalg.norm(b[k2][0]-W):
            mid=W+radius*np.array([math.cos(a),math.sin(a)])
            end=b[k2][0]
            p=np.linspace(mid,end,2*round(np.linalg.norm(mid-end))+1)
        else:
            v=np.linspace(a,bb,2*round(radius*abs(a-bb))+1)
            p=W+np.stack([radius*np.cos(v),radius*np.sin(v)],axis=-1)
        arcs.append(p)
    return arcs
def maxrun(v):
    if len(v)==0:return 0.
    i=np.flatnonzero(np.diff(np.r_[0,v.astype(int),0]))
    return int(np.max(i[1::2]-i[::2],initial=0))
def gap(mask,arc):
    x,y=np.rint(arc).astype(int).T
    if np.any((x<0)|(x>=mask.shape[1])|(y<0)|(y>=mask.shape[0])):return -1.
    m=mask[y,x]
    return .5*maxrun(~m) if m[0] and m[-1] else -1.
def masks(e,f):
    # Same depth test and projection. One instantaneous open shutter. Use
    # GPU-covered samples here and separate MP4 measurements below.
    def matte(func):
        e.begin(f);e.work.clear(0,0,0,0,depth=1.)
        func()
        buf=e.work.read(components=4,alignment=1)
        return (np.frombuffer(buf,'u1').reshape(1080,1920,4)[::-1,:,3]>=128).copy()
    h=matte(lambda:H.draw(e,f,K.carriage(f)))
    g=matte(lambda:K.sentry(e,f,False)) if f<=882 else np.zeros_like(h)
    b=matte(lambda:B.draw(e,f,K.carriage)) if f>838 else np.zeros_like(h)
    if e.gl.error!='GL_NO_ERROR':raise RuntimeError('mask error')
    coords,bones=wrist(f)
    hits=0
    for k,v in bones.items():
        x,y=np.rint(.18*v[2]+.82*v[3]).astype(int)
        if 0<=x<1920 and 0<=y<1080 and h[y,x] and not g[y,x] and not b[y,x]:hits+=1
    q=~g&h
    def dist():
        if not b.any() or not q.any():return -1.
        if (q&b).any():return 0.
        y,x=np.nonzero(h|b)
        y1,y2,x1,x2=y.min(),y.max()+1,x.min(),x.max()+1
        area=np.s_[y1:y2,x1:x2]
        dt=cv2.distanceTransform((~q[area]).astype('uint8'),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
        return float(dt[b[area]].min())
    n=cv2.connectedComponentsWithStats(h.astype('uint8'),8)[2][1:,-1]
    # Flood the empty side of the exact hand matte, inside a box padded
    # around the actual wrist and fingers. Keep true silhouette pinholes
    # distinct from open strips between digits, and from the paper's edge.
    pts=np.vstack([coords[:1],*bones.values()])
    low=np.floor(pts.min(axis=0)-39).astype(int)
    high=np.ceil(pts.max(axis=0)+39).astype(int)
    ax,ay=np.maximum(low,0);bx,by=np.minimum(high,[1920,1080])
    holes=[];web=[];enclosed=[]
    tc=.5*bones['thumb'][1]+.5*bones['index'][0]
    dx=np.linalg.norm(bones['index'][-1]-coords[0])
    if bx>ax and by>ay:
        mm=~h[ay:by,ax:bx]
        rh,rw=mm.shape
        comps=cv2.connectedComponentsWithStats(mm.astype('uint8'),connectivity=8)[2]
        for X,Y,W,HH,area in comps[1:]:
            if X>0 and Y>0 and X+W<rw and Y+HH<rh:
                enclosed.append(int(area))
                xg,yg=X+ax,Y+ay
                if math.dist((xg+W/2,yg+HH/2),tc)<dx*.25:web.append(int(area))
                if area>3:holes.append('%s,%s,%s,%s:%s'%(xg,yg,W,HH,area))
    spans=[gap(h|g|b,v)for v in separators(f)]
    return dict(F=f,P=f-9,parts_gt10=int((n>10).sum()),tips=hits,hand_px=int(h.sum()),bird_px=int(b.sum()),
        guard_hand=int((g&h).sum()),guard_bird=int((g&b).sum()),
        overlap=int((q&b).sum()),nearest_px=dist(),web_holes=sum(web),hole_points=" / ".join(holes),pinhole_area=sum(enclosed),pinhole_largest=max(enclosed,default=0),**dict(zip(('TI','IM','MR','RL'),spans)))
def rig(dest):
    rows=[inspect(f) for f in range(814,920)]
    store(dest/'skeleton.csv',rows)
    e=Easel(1920,1.)
    silhouette=[masks(e,f) for f in range(830,897)]
    store(dest/'masks.csv',silhouette)
    for a in silhouette:
        if a['F']in (836,841,844,847,850,853,857,858,859,860,861,862,864,867,871,875,881,884,888,894):print(*[a[k] for k in ['F','tips','parts_gt10','guard_hand','overlap','TI','IM','MR','RL']],round(a['nearest_px'],2),flush=True)
    dims=['upper','lower']+[k+'_l'+str(j) for k in FINGERS for j in range(3)]
    drift=max(np.ptp([r[x]for r in rows])for x in dims)
    print('drift',drift)
    assert drift<1e-6
def screen(f,img):
    # Direct decoded BGR. Coordinates in design pixels. Project onto each
    # film's pixel grid, without resampling the frame for this measurement.
    k=img.shape[1]/1920.
    locs=separators(f)
    scale=lambda xy: np.clip(np.round(np.asarray(xy)*k).astype(int),[0,0],[img.shape[1]-1,img.shape[0]-1])
    def hand(bgr):
        b,g,r=np.moveaxis(bgr,-1,0)
        return (b<95)&(g<53)&(r<106)
    out=dict(F=f,P=f-9,seconds=(f-9)/30,source=162+f/30)
    # Alpha/bone tests live in masks.csv. This test observes amber and
    # negative shapes after shutter, tape, grade, resampling and H.264.
    probes=wrist(f)[1]
    hits=0
    for name in FINGERS:
        p=probes[name]
        xy=p[3]*.68+p[2]*.32
        x,y=scale(xy)
        if 0<=xy[0]<1920 and 0<=xy[1]<1080 and hand(img[y,x]):hits+=1
    out['tip_samples']=hits
    extents=[]
    for name,arc in zip(('TI','IM','MR','RL'),locs):
        i,j=scale(arc).T
        dark=hand(img[j,i])
        valid=dark[0] and dark[-1] and np.all((arc>=[0,0])&(arc<[1920,1080]))
        units=round(.5*maxrun(~dark)*k,2)if valid else -1.
        out[name]=units;extents.append(units)
    out['min_gap_px']=min(extents)
    # Probe a small circle INSIDE the intended knuckle and the exit rays.
    # The shortest clear space between two silhouettes is also recorded,
    # separately, on the exact masks in the independent rig pass.
    ptrs=B.geometry(float(f),K.carriage)[1]
    C=H.project(K.carriage(f),ptrs['contact'])[0]
    xy=H.project(K.carriage(f),B.perched(f,K.carriage)+np.array([0.,88.,0.]))[0]
    dist=np.linalg.norm(C-xy)
    line=np.linspace(C,xy,max(3,1+int(2*dist)))
    i,j=scale(line).T
    pix=img[j,i].astype('i2')
    clear=(pix[:,1]>96)&(pix[:,2]>72)
    out['contact_span_px']=float(np.linalg.norm(C-xy)*k)
    out['contact_light_px']=float(.5*maxrun(clear)*k) if dist>1. else 0.
    v=K.fixation(float(f))
    out.update(glance_face_x=v[0],glance_face_y=v[1],phase=v[2])
    faceAngle=K.carriage(f)[3]*math.pi/180.-.3012
    a,b=math.cos(faceAngle),math.sin(faceAngle)
    for name,sgn in (('west',-1.),('east',1.)):
        x,y=K.hero(f,764.+sgn*(78. if sgn>0 else 80.75)*math.cos(.3012),264.5-sgn*(78. if sgn>0 else 80.75)*math.sin(.3012))
        fk=K.HERO[2]*K.plane(f,0).s
        cx,cy=scale([x,y]);dx=round(61*k*fk);dy=round(43*k*fk)
        if not(dx<=cx<img.shape[1]-dx and dy<=cy<img.shape[0]-dy):
            out.update({name+'_area':-1,name+'_lid':-1,name+'_mass':-1})
            continue
        patch=img[cy-dy:cy+dy,cx-dx:cx+dx].astype('i2')
        B1,G1,R1=np.moveaxis(patch,2,0)
        dy0,dx0=np.mgrid[-dy:dy,-dx:dx]
        xx=(a*dx0+b*dy0)/(k*fk);yy=(-b*dx0+a*dy0)/(k*fk)
        support=((xx*sgn-2.)/50.)**2+(yy/28.)**2<=1.
        fire=(R1>138)&(R1-B1>62)&(G1>24)&support
        out[name+'_area']=int(fire.sum())
        out[name+'_lid']=int(((R1>85)&(G1>20)&(R1-B1>20)&support).sum())
        out[name+'_mass']=round(float(R1[support].mean()),2)
    return out
def scan(dest,movie):
    import av
    movie=Path(movie)
    values=[]
    with av.open(str(movie)) as c:
        st=c.streams.video[0];st.thread_count=4
        c.seek(int(26/float(st.time_base)),stream=st)
        for fr in c.decode(st):
            f=round(fr.time*30)+9
            if f>894:break
            if f>=822:values.append(screen(f,fr.to_ndarray(format='bgr24')))
    assert len(values)==73
    store(dest/'aperture.csv',values)
    subset=[v for v in values if 844<=v['F']<=884]
    print('tips + minimum sampled background',min(v['tip_samples'] for v in subset),min(v['min_gap_px']for v in subset))
    for v in values:
        if v['F']in (827,833,834,835,836,841,845,853,857,859,861,864,869,877,881):
            print(v['F'],v['tip_samples'],*[round(v[n],1) for n in ('TI','IM','MR','RL','contact_light_px','west_area','east_area')])
if __name__=='__main__':
    if sys.argv[1]=='rig':rig(Path(sys.argv[2]))
    elif sys.argv[1]=='print':scan(Path(sys.argv[2]),Path(sys.argv[3]))
    else:raise SystemExit('Expected rig directory, or print directory path.mp4')
