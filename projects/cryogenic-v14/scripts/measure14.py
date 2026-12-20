"""Source controls in the renderer coordinate system and cuts on the delivery clock."""
from pathlib import Path
import numpy as np, json, csv
import domes
from score import P
from flash import EVENTS
from timeline import START
out=P/'Diagnostics'
def write(name,data):
 (out/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def series(a):
 return [round(float(i),5)for i in a]
def measure():
 shots=json.load(open(P/'edit/cues_v14.json'))
 events=[]
 for a,b in zip(shots,shots[1:]):
    t=b['in'];assert t==a['out']
    sites=[f for f in (t-1,t) if f+START in EVENTS]
    assert len(sites)==1
    f=sites[0]
    events.append(dict(f=f,cut=t,name=EVENTS[f+START][0],source=EVENTS[f+START][1],pair=a['id']+' → '+b['id'],side='入场' if f==t else '收尾'))
 assert len(events)==len(EVENTS)==12
 assert {e['f'] for e in events}=={18,49,95,162,250,298,360,416,485,559,657,752}
 write('cuts.json',events)
 xs=np.array([[domes.sample(f,legacy)for f in range(67)]for legacy in (True,False)])
 sp=np.linalg.norm(np.diff(xs,axis=1),axis=-1)
 ac=np.linalg.norm(np.diff(xs,n=2,axis=1),axis=-1)[:,32:47,:]
 stats={}
 for j,name in enumerate(('upper','O','K','domes')):
    pk=ac[:,:,j].max(axis=1)
    stats[name]=dict(old_accel=pk[0],new_accel=pk[1],min_speed=sp[1,30:49,j].min(),before=series(sp[0,37:42,j]),after=series(sp[1,37:42,j]))
    assert pk[1]<pk[0]*.24 and sp[1,30:49,j].min()>1.25
 with (out/'motion14.csv').open('w',newline='')as fp:
    wr=csv.writer(fp);wr.writerow(['F','seconds','parent_x','parent_y','scale_percent','angle_deg']+[v+'_'+s+'_'+a for v in ('V13','V14')for s in stats for a in ('x','y','step')])
    for t in range(67):
        r=[95+t,(95+t)/30,*domes.parent(t)]
        for g in range(2):
            for j in range(4):r.extend([*xs[g,t,j],sp[g,t-1,j] if t else 0])
        wr.writerow(series(r))
 j=3
 graph=dict(id='04',a=95,b=161,f=135,values=series(xs[1,:,j,0]),before=series(xs[0,:,j,0]),speed=[None]+series(sp[1,:,j]),beforeSpeed=[None]+series(sp[0,:,j]))
 write('charts.json',dict(strikes=[3,9,15,21],cuts=events,shots=[graph]))
 write('handoff.json',stats)
 print(len(events),'shots verified',stats['domes'])
if __name__=='__main__':measure()
