"""Arm contour check for the lamp carrier. All joint coordinates are projected
through the same camera as the final shot, before lens and stock effects.
The cuff contour in the movie is measured separately on the native stills.
"""
from pathlib import Path
import sys,csv,json,math
import numpy as np,cv2
cv2.setNumThreads(2)
cv2.ocl.setUseOpenCL(False)
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root))
import hand6 as H,kings4 as K
def solve(frame):
    P=H.pose(frame)
    a,c,d=H.SHOULDER,P['E'],P['w']
    p=P['bones']['middle'][0]
    screen=H.project(K.carriage(frame),[a,c,d,p])
    S,E,W,M=screen
    A=E-S;B=W-E
    width=W[0]-S[0]
    row={'F':frame,'P':frame-9,'s':round((frame-9)/30,6)}
    for (x,y),k in zip(screen,['shoulder','elbow','wrist','knuckle']):
        row[k+'_x']=x;row[k+'_y']=y
    row.update(arm_out=A[0],arm_lift=-A[1],fore_out=B[0],fore_lift=-B[1],heel_lift=W[1]-M[1],
        bow=E[1]-S[1]-A[0]*(W[1]-S[1])/width if abs(width)>.01 else 0,
        whole=math.degrees(math.atan2(S[1]-W[1],width)),
        front=math.degrees(math.atan2(-B[1],B[0])),wrist=math.degrees(math.acos(float(np.clip(H.unit(d-c)@P['D'],-1,1)))))
    return {k:round(float(v),5)if isinstance(v,(float,np.floating))else v for k,v in row.items()}
def gate(root,row):
    # The cuff and carpal bone no longer fit into the same 200 px sample.
    # Search two independent regions in the decoded 1:1 frame. Only the
    # centres are projected. All y-values are found in the actual pixels.
    f=row['F']
    im=cv2.imdecode(np.fromfile(root/f'F{f:04d}.jpg',np.uint8),cv2.IMREAD_COLOR)
    assert im.shape[:2]==(1080,1920)
    pose=H.pose(f); hand=pose['w'];axis=H.unit(hand-pose['E'])
    band=H.project(K.carriage(f),hand-axis*H.BAND_END)[0]
    for key,(cx,cy),left,right in [('cuff',band,-51,47),('heel',(row['wrist_x'],row['wrist_y']),-64,13)]:
        cx=int(round(cx));cy=int(round(cy))
        a=left-28;b=right+28
        ox=cx+a;oy=cy-119
        blue,green,red=np.moveaxis(im[oy:cy+28,ox:cx+b].astype('float32'),2,0)
        ink=((red<95)&(green<46)&(blue<102)&(green<red*.78+18)&(blue>red*.28)).astype('uint8')
        ink=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,np.ones((6,11),'uint8'))
        contour=np.argmax(cv2.blur(ink.astype('float32'),(3,6))>.505,axis=0)
        contour=cv2.medianBlur(contour.astype('uint8')[None,:],13).reshape(-1).astype(int)+oy
        ok=(contour>oy+9)&(contour<cy-8)
        inner=np.arange(left-a,right-a)
        inner=inner[ok[inner]&ok[inner-17]&ok[inner+17]]
        # Lower than both neighbours in the image = local notch. Lags ±17.
        v=contour[inner]-np.maximum(contour[inner-17],contour[inner+17])
        row[key+'_notch']=max(0.,float(max(v))) if v.size else None
        row[key+'_tested']=len(inner)
        row[key+'_x0']=cx
        for x in [-40,-26,-13,0,12]:
            row[key+'_y'+str(x)]=int(contour[x-a])if ok[x-a]else None
    return row

def write(path,rows):
    with path.open('w',encoding='utf-8-sig',newline='')as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
if __name__=='__main__':
    dest=Path(sys.argv[2]).resolve()
    dest.mkdir(exist_ok=True,parents=True)
    a=[solve(f)for f in range(822,897)]
    write(dest/'arm.csv',a)
    ref=[row for row in a if 828<=row['F']<=879]
    summ={k:[min(p[k]for p in ref),max(p[k]for p in ref)]for k in ('arm_out','arm_lift','fore_out','fore_lift','bow','whole','wrist')}
    summ['window_F']=[828,879]
    summ['count']=len(ref)
    summ['rising_outward']=[row['F']for row in ref if all(row[k]>0 for k in ('arm_out','arm_lift','fore_out','fore_lift'))]
    summ['F840']=a[18]
    if len(sys.argv)>3:
        sample=[gate(Path(sys.argv[3]),dict(row))for row in ref if 834<=row['F']<=865]
        write(dest/'seam.csv',sample)
        for key in ['cuff_notch','heel_notch']:
            summ[key]=[z[key] for z in sample if z[key] is not None]
    (dest/'arm.json').write_text(json.dumps(summ,ensure_ascii=False,indent=2)+'\n','utf8')
    print(len(ref),'samples',len(summ['rising_outward']),'outwards and upwards')
    print({k:summ[k]for k in ('arm_out','arm_lift','fore_lift','bow','whole','wrist')})
    for key in ('cuff_notch','heel_notch'):
        if summ.get(key):print(key,len(summ[key]),'median',np.median(summ[key]),'max',max(summ[key]))
