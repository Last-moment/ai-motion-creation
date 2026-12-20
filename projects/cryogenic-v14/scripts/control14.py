"""Export the V14 camera rig."""
from pathlib import Path
import json,sys,csv,shutil,os
P=Path(__file__).resolve().parents[1];sys.path.insert(0,str(P/'src'))
import movement as m
from emulsion import sigma
from reel import landing,pull
from camera import path
from math import sin
from camera import smooth
from curves import ease_at as E
from PIL import Image
dst=P/'output/Control'
dst.mkdir(exist_ok=True,parents=True)
data=json.loads((P/'edit/stage.json').read_text())
cuts=data['cuts']
def plate(key):
    src=P/'art'/('layers' if key in ['plunge','stride','blue'] else '')/(key+'.png')
    assert src.is_file()
    return list(Image.open(src).size)
srcs={key:plate(key) for key in ['abyss','plunge','firmament','stride','blue','daybreak']}
s=next(x for x in json.loads((P/'output/Cels/Parts/positions.json').read_text()) if x['id']=='plunge')
for part in s['cuts']:assert (P/'output/Cels/Parts'/part['asset']).is_file()
piv={'plunge':[.497,.128],'abyss':[.5,.1],'stride':[.723,.975],'reflection':[.723,.975],'firmament':[.72,.32],'blue':[.5435,.256],'daybreak':[.5,.332]}
plans=[]
def group(id,title,st,n):
    return dict(id=id,name=title,start=st,count=n,bands=[])
def layer(key,raw):
    src='stride' if key=='reflection' else key
    w=srcs[src][0];px,py=[f*w for f in piv[key]]
    chan=[[round(x+px*sx/100,5),round(y+py*sy/100,5),sx,sy,op,bl] for x,y,sx,sy,op,bl in raw]
    for a,b in zip(chan,raw):
        assert abs(a[0]-a[2]*px/100-b[0])<.0001 and abs(a[1]-a[3]*py/100-b[1])<.0001
    return dict(id=key,src=src,pivot=[px,py],keys=chan)
def iris(j):
    sky=[];blue=[]
    for f in range(49):
        off,w,y=m.iris(f);d=E('brake',f,-1,23)
        ax=955+off+m.strip_x(j,f,d);ay=534+y+j*8
        bx,by,bw=m.iris_sky(ax,ay,w,f)
        sky.append([bx,by,bw/20.48,bw/20.48,100,0])
        wf=w*1.025
        blue.append([ax-.5435*wf,ay-.256*wf,wf/20.48,wf/20.48,100,0])
    # Additional 1080p optical blur, AE radius in layer pixels.
    if not j:
        for samples in (sky,blue):
            for i,row in enumerate(samples):row[5]=round(200*sigma(250+i)/row[2],5)
    return [layer('daybreak',sky),layer('blue',blue)]
for k,name in [('05','Gravity'),('06','Paralyzed'),('08','Ice 08-09'),('10','Cryogenic')]:
    if k=='06':
        g=group(k,name,250,49)
        for j in [0,-1,1]:
            h=16 if j else 187;cy=534+231*j
            g['bands'].append(dict(name=['Eye','Lower','Upper'][j],opacity=52 if j else 100,crop=[[0,cy-h,1920,cy+h]],planes=iris(j)))
    else:
        shot=cuts[k];n=shot['stop']-shot['start'];g=group(k,name,shot['start'],n)
        masks=[]
        for f in range(n):
            v=E('open',f,70,113) if k=='08' else 1-E('open',f,2,26)
            x=190*v+167*E('rise',f,99,125) if k=='08' else 288*v
            y=204*v if k=='08' else 220*v
            masks.append([round(c,5) for c in [x,y,1920-x,1080-y]])
        ls=[layer(o['id'],o['keys']) for o in shot['layers'] if not o['sequence']]
        if k=='05':
            for item in ls:
                for i,row in enumerate(item['keys']):row[5]=round(row[5]+200*sigma(162+i)/row[2],5)
        g['bands'].append(dict(name='View' ,opacity=100,crop=[] if k=='05' else masks,planes=ls))
    plans.append(g)
def guide(i):
    x,y,r=path(76+i)[:3]
    d=landing(i);b=pull(i+.15);u=i/45
    x1=(87*(1-d)-55*u+425*b)*1.12
    y1=(-80*(1-d)+23*u-177*b)*1.12
    return [[x,y], [100*r/500]*2, [x1,y1], [100*(1+1.12*(.14*(1-d)+.21*b))]*2, -5.6-4.1*u-3.6*b*1.12]
import domes
def letters(i):
    control,*_=domes.rig(i);cx,cy,scale,bank=control
    # Localize the optical centres under the animated type null.
    from math import radians,cos,sin
    a=radians(bank)
    def local(pt):
        x=(pt[0]-cx)*100/scale;y=(pt[1]-cy)*100/scale
        return [x*cos(a)+y*sin(a),y*cos(a)-x*sin(a)]
    return [[cx,cy],[scale,scale],bank]+list(map(local,domes.sample(i)))
plan={'domes':[letters(i) for i in range(67)],'carrier' :[guide(i) for i in range(45)],'frames':874,'rate':30,'cels':s['cuts'],'groups':plans}
(dst/'tracks.json').write_text(json.dumps(plan,indent=1,ensure_ascii=False))
code=(P/'scripts/Control.jsx.in').read_text().replace('/*__TRACKS__*/',json.dumps(plan,ensure_ascii=True,separators=(',',':')))
(dst/'Control.jsx').write_text(code)
with (dst/'nulls.csv').open('w',newline='') as fp:
    writer=csv.writer(fp);writer.writerow(['cut','band','id','V14_frame','local','anchor_x','anchor_y','pos_x','pos_y','sx_percent','sy_percent','opacity','soft_px_approx'])
    for g in plans:
        for b in g['bands']:
            for a in b['planes']:
                for f,v in enumerate(a['keys']):writer.writerow([g['id'],b['name'],a['id'],g['start']+f,f,*a['pivot'],*v])
