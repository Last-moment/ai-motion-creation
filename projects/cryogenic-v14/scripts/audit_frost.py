"""Check independent blend responses on a fixed photographic ramp, excluding source motion."""
from pathlib import Path
import cv2 as cv
import numpy as np
import json, rime
import skia as sk
cv.setNumThreads(1)
root=Path(__file__).resolve().parents[1]
# Same synthetic ramp and lettering test swatch at each exposure.
W,H=768,432
a=np.full((H,W,4),255,np.uint8)
for k in range(3):a[:,:,k]=np.linspace(26+k*10,190+k*8,W,dtype=np.uint8)
p=sk.Surface(650,85)
p.getCanvas().clear(0)
p.getCanvas().drawRect(sk.Rect.MakeXYWH(27,13,591,55),sk.Paint(Color=sk.ColorSetRGB(169,205,238)))
letters=p.makeImageSnapshot()
raw=np.frombuffer(letters.tobytes(),np.uint8).reshape(85,650,4)
rows=[]
for f in range(73):
    u=f/72.
    b=rime.develop(a,(953,698,1588,172),.98,u)
    im=rime.face(letters,.4,(145,599,1625,212.5),1920,u)
    k=np.frombuffer(im.tobytes(),np.uint8).reshape(85,650,4)
    assert np.array_equal(a[:,:,3],b[:,:,3]) and np.array_equal(raw[:,:,3],k[:,:,3])
    diff=cv.absdiff(a,b)
    ink=cv.absdiff(raw,k)
    rows.append(dict(frame=f+486,glass=round(float(diff[:,:,:3].mean()),4),type=round(float(ink[:,:,:3].mean()),4),correlation=round(float(np.corrcoef(a[:,:,1].flatten(),b[:,:,1].flatten())[0,1]),6)))
for key in ['glass','type']:
    d=np.array([r[key] for r in rows])
    assert d[0]==0 and d[-1]>1 and d.min()>=0
    assert np.diff(d).min()>-.02
    print(key, d[::12],min(np.diff(d)))
print('minimum correlation on full ramp',min(r['correlation'] for r in rows))
# Test transmission directly using the same crystal over two different underprints.
low,high=[rime.develop(np.full_like(a,v),(953,698,1588,172),.98,1.)[:,:,:3] for v in (30,220)]
print('underprint code contrast p0, p01, median',np.percentile(cv.absdiff(low,high),[0,1,50]))
assert (high>low).all()
(root/'Diagnostics/Frost.json').write_text(json.dumps(dict(test='Fixed ramp and swatch, separate shader passes, before grading. RGB MAE in 8-bit code values. Alpha remains unchanged.',samples=rows),indent=2)+'\n')
