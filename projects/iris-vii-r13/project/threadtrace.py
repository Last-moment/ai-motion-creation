"""Object-space tracing for the folded post. Values in original x/y pixels.
All points are reconstructed from *this* subframe. Render ordering, random
access and frame skips cannot add tracking drift. Lines, data and optical
coatings are distinct passes.
"""
from math import *
from functools import lru_cache
import os
import swatches,express,emulsion
from traceface import ORDER
from score import step
from nulls import ORIGIN,Link,mount
from easel import rgb,shader,gl,sampletex
def level(k,v='1'):return max(0.,float(os.environ.get(k,v)))
TRACE=level('IRIS_TRACE')
MIX=level('IRIS_BLEND')
SCOPE=level('IRIS_TOPO')
POWER=level('IRIS_WIREWEIGHT')
WIRE=level('IRIS_WIRES')
# range, ink process, lattice type, strength, fall time, direction in degrees
# 0 multiply, 1 screen, 2 overlay, 3 difference, 4 soft light,
# 5 delayed add, 6 exclusion, 7 colour dodge. Two families can share a
# chemical process while using entirely different visual elements.
SPANS={
    0:(2,21,1,2,.64,4.,-12),22:(24,41,6,5,.64,4.,-14),
    43:(46,62,3,2,.81,3.,-33),63:(65,94,0,1,.87,4.,-27),
    97:(99,124,1,0,.51,6.,-36),153:(153,168,0,3,.59,4.,-16),
    168:(170,191,7,3,.716,5.,10),193:(195,217,4,1,.557,4.5,-27),
    221:(221,239,5,5,.688,3.,-19),240:(242,264,0,0,.514,4.,-14),
    265:(265,289,0,2,.775,3.3,-14),290:(293,312,6,4,.622,4.,17),
    316:(320,348,2,4,.741,6.,-24),351:(354,378,1,0,.44,4.,-7),
    379:(383,410,0,1,.722,4.,-5),414:(419,441,3,5,.546,4.,.0),
    443:(445,462,2,4,.67,3.,-53),464:(469,497,1,1,.65,5.,-29),
    503:(506,525,5,2,.748,3.,23),527:(529,555,6,0,.551,4.,-17),
    557:(562,589,4,4,.698,5.,21),592:(597,610,3,3,.604,3.,90),
    613:(617,642,0,2,.798,4.,9),643:(647,664,6,5,.633,5.,-13),
    668:(671,684,1,0,.707,3.,-17),715:(719,741,6,1,.577,5.,16),
    744:(746,761,2,4,.655,3.5,-49),761:(766,794,7,3,.69,5.,-26),
    796:(800,816,4,1,.653,3.,-77),819:(822,834,1,0,.416,2.,-11),
    835:(837,862,7,4,.627,4.,-11),864:(866,893,0,3,.652,4.,-7),
    894:(894,907,3,2,.538,3.,-18),908:(911,942,1,1,.88,4.,-21),
    945:(948,968,5,5,.707,4., -24),970:(971,981,6,2,.749,2.,-19),
    982:(986,1009,0,0,.594,3.,-19),1012:(1014,1037,3,1,.765,5.,-25),
    1056:(1061,1091,5,2,.723,4.,-12),1093:(1098,1124,1,0,.625,4.,7)}
WIRE_SPANS={0,22,43,63,97,168,221,265,316,379,414,464,503,557,613,715,761,819,835,864,908,945,970,1012,1056,1093}
# Film gates. Only hinges, pins and two texture reveals earn a trace.
# Outside those dates the test overlays are never drawn.
PRINTED={63:(68.,88.),265:(269.,285.),613:(620.,638.),715:(725.,737.),
         908:(918.,941.),1056:(1069.,1082.)}
MATERIAL={0,22,43,63,153,168,193,221,240,265,290,316,379,414,443,464,503,
          557,613,643,715,744,761,796,835,864,908,945,970,1012,1056,1093}
LATTICE={0,43,63,168,221,265,316,443,503,613,715,761,908,945,1056}
def wire_strength(n,f):
    if n not in PRINTED:return 0.
    lo,hi=PRINTED[n]
    return step(f,lo,lo+2.71)*(1.-step(f,hi-3.14,hi))
def begin(e,n):
    k=SPANS.get(n);f=e.f
    e.fui_cue=n
    e.track_key=n if TRACE and n in MATERIAL and k and k[0]<f<k[1] else None
    e.taps={}
def project(v,x,y,s,bank,yaw,theta,focal):
    """CPU mirror of paper.vert. Screen is Y down. Do not swap yaw axes."""
    B,Y,T=map(radians,(bank,yaw,theta))
    cb,sb=cos(B),sin(B);cy,sy=cos(Y),sin(Y);ct,st=cos(T),sin(T)
    out=[]
    for p in v:
        i,j,k=p[:3]
        j,k=j*cb-k*sb,j*sb+k*cb
        i,k=i*cy-k*sy,i*sy+k*cy
        i,j=i*ct-j*st,i*st+j*ct
        w=s*focal/max(.12,focal-k)
        out.append((x+i*w,y+j*w))
    return out
def log(e,name,points,x,y,s,turn,bank,yaw,cam):
    n=getattr(e,'track_key',None)
    if n is None:return
    if e.link is not ORIGIN:
        x,y=e.link.at(x,y);s*=e.link.s;turn+=e.link.r
    q=project(points,x,y,s,bank,yaw,turn,cam)
    e.taps[name]=q
    if getattr(e,'trace_read',None):e.trace_read(n,name,e.f,points,q,(x,y,s,bank,yaw,turn,cam))
def wing(e,pose,x,y,s,turn,bank,yaw,cam,op):
    if getattr(e,'track_key',None) not in (43,63,379,1012) or op<.8:return
    points=[pose[-1][6],pose[-1][2],pose[-1][3],pose[-1][4],pose[-1][5],
            pose[1][2],pose[1][3],pose[1][4],pose[1][5]]
    log(e,'wing',points,x,y,s,turn,bank,yaw,cam)
def optic(e,q,n,x,y,s,turn,bank,yaw,cam):
    if getattr(e,'track_key',None) not in (908,945,970):return
    # q has 7 triangles per sector. Take each actual displaced facet,
    # including the final split, never a regular polygon proxy.
    log(e,'pavilion',[q[j*21+10]for j in range(n)]+[q[j*21+1]for j in range(n)],
        x,y,s,turn,bank,yaw,cam)
def letter(e,points,x,y,s,turn,bank,yaw):
    if getattr(e,'fui_cue',None)==613:
        e.header=project(points[:2],x,y,s,bank,yaw,turn,3.75)
    if getattr(e,'track_key',None)!=613:return
    log(e,'envelope',points,x,y,s,turn,bank,yaw,3.75)
def rot(x,y,deg):
    r=radians(deg);return x*cos(r)-y*sin(r),x*sin(r)+y*cos(r)
def pin(x,y,d,a,h=None):
    return (x+cos(radians(a))*d,y+sin(radians(a))*(d if h is None else h))
def mix(a,b,u):return (a[0]+u*(b[0]-a[0]),a[1]+u*(b[1]-a[1]))
def offset(a,x,y):return a[0]+x,a[1]+y
def style(e):
    if not hasattr(e,'fibre_composite'):
        c=e.gl
        p=c.program(vertex_shader=shader('screen.vert'),fragment_shader=shader('develop.frag'))
        p['baseTex']=0;p['wireTex']=1
        e.fibre_composite=(p,c.vertex_array(p,[]),*[c.framebuffer([sampletex(c.texture(e.dims,4))])for _ in range(2)])
    return e.fibre_composite
@lru_cache(98)
def uv(ch):
    n=len(ORDER)
    return ORDER.index(ch)/n,0,1./n,1.
def text(e,xy,word,h,ink,paper=None,angle=0.,sp=.687,op=1.):
    w=h*sp;L=w*len(word)
    if not op:return
    with mount(e,Link(*xy,angle,1.)):
        if paper:e.box(-.6,0,L+15,h*1.177,paper,alpha=.935*op)
        for j,ch in enumerate(word):
            if ch==' ':continue
            e.im('chase/wire',(j+.5)*w-L*.5,0,w*1.17,h,ink,crop=uv(ch),alpha=op)
def node(e,q,s,c,b,kind=0,op=1.):
    if op<=.001:return
    x,y=q
    s*=1.113
    if kind==0:
        e.rect(x,y,s+4.45,s+4.45,b,stroke=6.64,alpha=op*.93)
        e.rect(x,y,s,s,c,stroke=3.48,alpha=op)
        e.box(x,y,6.2,6.2,c,alpha=op)
    if kind==1:
        for sg in (-1,1):
            e.path(x-s*.58,y-s*.58*sg,x+s*.58,y+s*.58*sg,5,b,alpha=op*.74)
            e.path(x-s*.61,y-s*.61*sg,x+s*.61,y+s*.61*sg,2.2,c,alpha=op)
    if kind==2:
        e.disk(x,y,s+6,b,alpha=.95*op);e.disk(x,y,s,c,stroke=2.88,alpha=op)
        e.box(x,y,s*.33,s*.33,c,alpha=op)
    if kind==3:
        e.box(x,y,s+3,s+3,b,alpha=op);e.box(x,y,s,s,c,alpha=op)
        e.path(x-s*.3,y+s*.3,x+s*.3,y-s*.3,1.87,b,alpha=op)
def stem(e,a,b,c,amt=1.,thick=1.87,op=1.,under=None):
    amt=max(0.,min(1.,amt))
    if amt<.006 or op<.004 or hypot(a[0]-b[0],a[1]-b[1])<2:return
    target=mix(a,b,amt)
    if under:e.path(*a,*target,thick+3.05,under,alpha=op*.709)
    e.path(*a,*target,thick*1.21,c,alpha=op)
def corners(e,x,y,w,h,c,b,amount,seg=23.,ticks=True,op=1.):
    # Tracking lines stay attached. Brackets pursue the boundary by
    # changing the overscan of a fixed projected frame, never its anchor.
    for i in (-1,1):
        for j in (-1,1):
            u=x+i*w*.5;v=y+j*h*.5;a=(u,v)
            for z in ((u-i*seg,v),(u,v-j*seg)):
                stem(e,a,z,c,amount,2.53,op,b)
            if ticks:
                e.box(u+i*5.9,v+j*5.9,5.4,5.4,c,alpha=op)
                e.box(u,v-j*seg*1.654,1.43,min(132,h*.216)*amount,c,alpha=.77*op)
    if ticks:
        e.box(x,y-h*.5,w*.598*amount,1.64,c,alpha=.78*op)
        e.box(x,y+h*.5,w*.673*amount,1.64,c,alpha=.78*op)
def extend(e,p,q,c,b,u=.9,h=1.5,op=1):
    # A dotted line to a measured point with a populated trailing end.
    d=hypot(q[0]-p[0],q[1]-p[1])
    if d<18:return
    stem(e,p,q,c,u,h,op,b)
    end=mix(p,q,max(0.,min(1.,u)))
    for i in range(1,5):
        s=mix(end,p,min(1.,(16+i*10)/d))
        e.box(*s,4.71,4.71,c,alpha=op)
    node(e,end,13,c,b,1,op)
def word_pair(e,p,label,ct,kk,b,h=20):
    text(e,p,label,h,ct,b)
    e.box(p[0]-.36*h*len(label)-11,p[1],6,1.18*h,kk)
def pos(p,k=0):
    if k==0:return 'X%04d'%(max(0,round(p[0])))
    return 'Y%04d'%(max(0,round(p[1])))
def ms(e,n):
    return e.pins[n]

def cage(e,n,p,a,c,b,z,rate,x,y):
    f=e.f
    if n in (43,63,379,1012):
        q=e.taps.get('wing')
        if not q:return
        anatomy=[(0,1),(1,2),(2,3),(3,4),(2,4),(4,1),(1,5),(5,0),(5,6),(6,7),(7,8),(8,5),(6,8)]
        focus=(3,4,0,7) if n in (43,63) else (3,2,7,8)
        for j,(i,h) in enumerate(anatomy):
            au=step(z,.009+(j%4)*.062,.57+.083*(j%4))
            stem(e,q[i],q[h],a if j%6 else p,au,1.75,.92 if j not in (3,10,12) else .66,b)
        for j,h in enumerate(q):
            node(e,h,18.8 if j in focus else 10.3,p if j in focus else a,b,(3 if j in (3,7) else 1) if j in focus else 2,.964)
        if n==63:
            # Upper and lower wing tip are never taken from an axis-aligned
            # proxy. Lock-on moves to the beak and the label slides clear.
            tip=q[3];tail=q[4];beak=q[0]
            end=offset(beak,221+58*(1.-z),-119-86*(1.-rate))
            extend(e,beak,end,b,a,z,2.06)
            terminal=offset(end,65,-18)
            word_pair(e,terminal,pos(q[0]),a,p,b,26)
            e.box(terminal[0],terminal[1]+22,109,2,b)
            text(e,offset(terminal,1,40),pos(q[0],1),20,b,a)
            corners(e,*tip,84+112*(1.-rate),79+86*(1.-z),p,b,z,27.,False)
            stem(e,tail,offset(tail,-172,0),a,z,1.55,1,b)
            text(e,offset(tail,-129,-19),'T.04',18,a,b)
            for j in range(4):
                h=mix(tail,q[3],(j+1)/5)
                e.box(*h,5.2,5.2,p)
        elif n==379:
            k=q[0]
            corners(e,*k,115+32*(1.-rate),114,p,b,z,27.,False)
            extend(e,q[7],offset(q[7],255,0),c,b,rate)
            word_pair(e,offset(q[7],296,17),'A.07',a,c,b)
        else:
            for j in ((0,3) if n==43 else (4,7)):
                stem(e,q[j],offset(q[j],189,0),a,rate,1.63,.89,b)
                text(e,offset(q[j],139,-19),'F.%02d'%j,21,p,b)
        return
    if n in (908,945,970):
        q=e.taps.get('pavilion')
        if not q:return
        N=len(q)//2
        for j in range(N):
            if n==945 and j%3==1:continue
            if n==970 and j%2==1:continue
            A,B,D=q[j],q[(j+1)%N],q[N+j]
            u=step(rate,.014+.053*(j%4),.581+.116*(j%4))
            stem(e,A,B,a,z,1.63,.841,b)
            stem(e,A,D,a,u,1.81,.83,b)
            if j%2==0:stem(e,D,B,p,u,1.66,.65,b)
            if j%3==1:
                stem(e,D,q[N+(j+1)%N],p,u,1.83,.82,b)
                node(e,D,12,p,b,3)
            node(e,A,15 if j%2 else 20,p if j%2 else a,b,0 if j%2 else 1)
        if n==908:
            v=e.taps['flare'][0]
            corners(e,*v,92+89*(1-z),95+92*(1-rate),a,b,rate,21,False)
            w=q[1];r=q[7]
            stem(e,r,w,p,z,2.34,.73,b)
            tag=offset(r,-201,-112)
            extend(e,r,tag,a,b,z,1.9)
            word_pair(e,offset(tag,-89,-13),'V.07/'+pos(r),p,a,b,22)
            text(e,offset(w,69,26),'V.01',20,b,p)
        if n==945:
            A=q[2];B=q[9%N]
            corners(e,*B,113,125,a,b,z,24,False)
            stem(e,A,B,a,z,1.8,.77,b)
            text(e,offset(A,-57,21),'C.02',19,b,p)
        if n==970:
            r=q[3]
            word_pair(e,offset(r,-74,31),'D.03',a,c,b,23)
        return
    if n==613:
        q=e.taps.get('envelope')
        if not q:return
        # Three corner lock. The lid is an independent hinge.
        for j,(i,k)in enumerate(((0,1),(1,2),(2,3),(3,0),(0,4),(1,4))):
            stem(e,q[i],q[k],a if j%3 else p,rate if j%2 else z,2.01,.854,b)
        for i in range(4):
            w=q[i]
            node(e,w,22,a,b,3)
            u=1 if i in (0,3) else -1
            v=(1 if i<2 else -1)
            for h in ((u*78,0),(0,v*68)):
                s=offset(w,-u*18,-v*18)
                stem(e,s,offset(s,*h),p,z,2.5,.935,b)
        v=q[4];t=q[5]
        stem(e,v,t,b,z,1.83,.73,a)
        node(e,v,34,p,b,1)
        corners(e,*v,123+75*(1.-z),110+69*(1.-rate),a,b,z,18,False)
        import registration2
        offset0=(173,47) if registration2.DETAIL else (127,31)
        word_pair(e,offset(q[0],*offset0),'F.04 / '+pos(q[4],1),a,p,b,21)
        text(e,offset(q[2],-98,-26),'P.03',23,p,b)
        return
    if n==265:
        wheel,pole,tear,end=e.taps['press']
        corners(e,*wheel,271+139*(1-rate),268+127*(1-rate),a,b,z,34,True)
        y0=offset(wheel,-189,-216)
        stem(e,wheel,y0,p,z,2.32,.92,b)
        extend(e,y0,pole,c,b,rate)
        node(e,pole,31,a,b,1)
        node(e,y0,19,a,b,0)
        node(e,wheel,16,p,b,1)
        word_pair(e,offset(y0,-71,-27),'R.02/'+pos(wheel),a,p,b,21)
        text(e,offset(wheel,12,147),'R=081',20,b,a)
        corners(e,*tear,93+65*(1-rate),225,p,b,z,21,False)
        stem(e,tear,offset(tear,-184,45),c,z,1.86,.93,b)
        node(e,tear,23,p,b,2)
        node(e,end,16,p,b,0)
        return
    if n==414:
        hub,r,lo,hi=e.taps['tape']
        z0=382+203*(1.-rate)
        corners(e,*hub,z0,z0,a,b,z,48,False)
        for k in [lo,hi]:
            node(e,k,18,p,b,0)
            extend(e,k,offset(k,-237,0),a,b,z)
        line=offset(hub,211,-218)
        text(e,line,pos(hub),23,p,b)
        stem(e,hi,r,p,rate,1.7,.77,b)
        node(e,r,19,p,b,1)
        return
    if n==316:
        A,B=e.taps['gear']
        C=offset(A,44+173*rate,272)
        for j,F in enumerate((A,C,B)):
            node(e,F,22,a,b,j)
        stem(e,A,C,p,z,2.07,.833,b);stem(e,C,B,p,rate,2.23,.83,b)
        corners(e,*B,237,244,a,b,rate,33.,True)
        word_pair(e,offset(C,85,22),pos(A),a,p,b,23)
        return
    if n in (503,557):
        dia=e.taps['pearl']
        D=dia*1.08+54*(1-rate)
        corners(e,x,y,D,D*.92,a,b,rate,51,True)
        k=pin(x,y,D*.521,-33 if n==503 else -118)
        h=offset(k,226 if n==503 else -243,-133)
        for j in (0,1,2):
            q=pin(x,y,dia*.52,-33-120*j if n==503 else -118+120*j)
            node(e,q,20,p,b,(j+1)%4)
        extend(e,k,h,a,b,z,1.87)
        word_pair(e,offset(h,-37,-22),'D%04d'%round(dia),p,a,b)
        return
    if n==1056:
        q=e.taps.get('seed')
        if not q:return
        for i,k in ((6,10),(9,7),(4,7),(2,11),(0,2),(11,8)):
            u,v=q[i],q[k]
            stem(e,u,v,p if i%2 else a,z if i%3 else rate,1.82,.83,b)
            node(e,mix(u,v,.62),14,p,b,1,.92)
            if i in (6,0,4):
                corners(e,*u,71,71,a,b,rate,16,False)
                text(e,offset(u,55,-28),'N.%02d'%i,18,a,b)
        return
    if n in (97,819,835,864):
        import swift5
        v=swift5.course(x,y,e.f) if n==97 else (x,y)
        size={97:107,819:123,835:146,864:91}[n]
        d=size+136*(1-rate)
        corners(e,*v,d,d*.79,p,b,z,24,False)
        bend=offset(v,(-1 if n!=864 else 1)*(146+58*rate),148)
        end=offset(bend,-196 if n!=864 else 151,0)
        stem(e,v,bend,a,z,1.77,.951,b);stem(e,bend,end,a,rate,2.16,.97,b)
        node(e,bend,16,p,b,3)
        text(e,offset(end,49 if n!=864 else -49,-21),pos(v),22,b,a)
        if n in (835,864):
            text(e,offset(end,49 if n!=864 else -49,23),pos(v,1),20,p,b)
            stem(e,offset(v,74,-4),offset(v,271,-4),a,z,1.72,.96,b)
        return
    if n==1093:
        d=397-198*rate
        corners(e,x,y,d,d*.727,a,b,z,30.,False)
        stem(e,(x-d*.5,y-55),(x-212,y-55),p,z,1.9,.89,b)
        word_pair(e,(x-255,y-77),'P.12',a,p,b,20)
        return
    # One probe rides a real centre. A separate carriage acts as the lead.
    # Keep the decoration concentrated on the nearest measurement.
    par={
        0:(-174,216,177),22:(-334,142,251),168:(313,-224,263),
        221:(243,-173,123),464:(248,-233,119),715:(-202,228,169),
        761:(-227,-117,139)}
    if n not in par:return
    r,h,d=par[n]
    follow=emulsion.body(e.f-2.7)
    heel=(x+.59*r,y+.59*h);u=offset(follow[:2],r,h)
    endpoint=offset(u,182*copysign(1,r),0)
    stem(e,heel,u,p,z,1.92,.904,b)
    extend(e,u,endpoint,a,b,rate)
    node(e,heel,17,a,b,0)
    node(e,u,20,p,b,1)
    if n in (22,168,464,761,221):
        corners(e,x,y,d*(1.39-.39*rate),d*.866,a,b,z,27.,False)
    k='T%04d'%round(f) if n in (0,221,464) else pos((x,y),1)
    text(e,offset(endpoint,58*copysign(1,-r),-19),k,21,b,a)
def develop(e,n):
    if getattr(e,'track_key',None)!=n or n not in e.pins:return
    lo,hi,mode,lattice,peak,r,angle=SPANS[n]
    f=e.f
    z=step(f,lo+.02,lo+min(4.38,(hi-lo)*.227))
    rate=step(f,lo+.985,lo+min(7.1,(hi-lo)*.429))
    off=1-step(f,hi-r-.32,hi)
    a=express.tide((f-lo)/(hi-lo),express.TRACK[n][1])
    wet=step(f,lo,lo+2.96)*off
    B,P,C,H,I,W=swatches.SET[swatches.phase(n)]
    if n in (43,63,265,379,557,613,864,908,1012):
        accent= {43:'faf7dc',63:'e4412d',265:'f12d56',379:'ee2554',557:'1363dd',
             613:'00eff8',864:'54ffd7',908:'ffe18f',1012:'f4e8b9'}[n]
    else:accent=I if n in (1056,1093,503) else H
    x,y=e.pins[n]
    program,vao,line,output=style(e)
    # The wire target contains premultiplied strokes. No matte may change a
    # later sheet, and no scene ever reads from its current render target.
    e.reset();line.use();line.clear(0.,0.,0.,0.)
    st=wire_strength(n,f)
    if WIRE and st>0.:
        first,last=PRINTED[n]
        z1=step(f,first+.18,first+4.23)
        z2=step(f,first+.71,first+6.12)
        if n in (63,265,613,908):cage(e,n,accent,P,C,B,z1,z2,x,y)
        elif n in (715,1056):image_track(e,n,(B,P,C,H,I,W))
    e.reset();e.gl.enable_only(0);output.use()
    e.artbuf.use(0);line.color_attachments[0].use(1)
    program['spot']=(x,y,e.f,a)
    program['dynamics']=(mode,lattice,peak*wet*MIX,wet*SCOPE*(1. if n in LATTICE else .0))
    program['dimensions']=(radians(angle),POWER*WIRE*(.79 if n in (715,1056) else 1.)*st,emulsion.vector(e.f)[4],(f-lo)/(hi-lo))
    for k,ink in zip(('pigment','lamp','keyInk','sheet'),(C,accent,B,P)):
        program[k]=rgb(ink)[:3]
    key= e.taps.get('wing',e.taps.get('pavilion',e.taps.get('envelope',e.taps.get('press',e.taps.get('seed',())))))
    # At the roll, show the leading edge. Other zones use the current
    # anchor and the arriving debris as local density gates.
    values=list(key)
    if not values:
        values=[(x,y),(x-325,y-139),(x+265,y+179),(x+486,y-173)]
    indices=[0,len(values)//3,len(values)//2,len(values)-1]
    program['vertices']=[values[j] for j in indices]
    vao.render(gl.TRIANGLES,vertices=3)
    e.gl.copy_framebuffer(e.work,output);e.work.use();e.reset()
    e.track_key=None

# Sparse, local tracking from two-way image motion on monochrome sheets.
# A track that fails correspondence is retired. Never multiply the same
# triangles over the entire frame, or move a guessed grid over the artwork.
from pathlib import Path
import json
FLOW=level('IRIS_TRACKS')
@lru_cache(1)
def measured():
    import os
    src=Path(__file__).parent/'data'/('featuretracks_R2.json' if os.getenv('IRIS_V3','1')=='0' else 'featuretracks.json')
    return {int(k):v for k,v in json.loads(src.read_text('utf8')).items()}
def track(row,t):
    # Catmull-Rom through measured positions. The two endpoints are
    # extended along their own tangent for antialiasing only.
    f=t-row['first'];pts=row['values'];L=len(pts)
    if f<0 or f>L-1:return None
    a=int(f);b=min(L-1,a+1);u=f-a
    p=pts[a];q=pts[b]
    k=pts[max(a-1,0)];m=pts[min(L-1,b+1)]
    def measure(i):
        v=(q[i]-k[i])*.5 if a else q[i]-p[i]
        w=(m[i]-p[i])*.5 if b+1<L else q[i]-p[i]
        return p[i]+(q[i]-p[i])*u*u*(3-2*u)+u*(1-u)*(v*(1-u)-w*u)
    return measure(0),measure(1)
# scheme, label vertex, target, label offsets, identifier, accent
MODES={
 22:(0,4,(228,29),'01/L','ffe458'),
 97:(2,1,(-194,-114),'A/07','ddff81'),
 168:(1,2,(-238,-74),'02.C','f9ed79'),
 193:(3,1,(151,71),'B/03','132593'),
 316:(0,5,(147,-185),'04.R','ffec53'),
 464:(1,5,(-193,-92),'F/05','ffd367'),
 643:(2,3,(-247,-112),'06.T','00ffdd'),
 715:(1,5,(-208,-4),'G.04','f7ce75'),
 761:(3,3,(-107,-137),'H/08','f4ffa2'),
 835:(0,1,(199,143),'09.L','98fcff'),
 1056:(2,10,(167,-114),'12.A','84fff2')}
def image_track(e,n,col):
    if n not in MODES or not FLOW:return
    scene=measured()[n]
    f=e.f;dur=scene['last']-scene['first']
    f0=scene['first'];dt=f-f0;at=dt/dur
    if dt<=.05 or at>=1.:return
    scheme,jtag,travel,title,tint=MODES[n]
    B,P,C,H,I,W=col
    if n in (22,168,316,464,715,761,835,1056):B='0a1122'
    ink=tint
    if n==193:ink='f4ff84'
    tracks=scene['tracks'];links=scene['links']
    vel=(.15 if n in (22,97,715) else .22)*dur
    points={};active={}
    import passage
    for j,row in enumerate(tracks):
        p=track(row,f)
        if p is None:continue
        if passage.DESIGN and n==1056 and hypot(p[0]-e.pins[n][0],p[1]-e.pins[n][1])<107:continue
        age=f-row['first'];left=len(row['values'])-1-age
        latency=((j*13+n)%11)/11.
        if j==jtag:latency=0.
        weight=step(age,latency*1.77,1.73+latency*2.44)*step(left,.05,2.13+latency*1.34)
        if weight<.013:continue
        points[j]=p;active[j]=min(1.,weight*FLOW)
    if not points:return
    for r,(j,k)in enumerate(links):
        if n==1056 and r%2==0:continue
        if n==715 and (r%3==0 or j+k==10):continue
        if j not in points or k not in points:continue
        if n==464 and (0 in (j,k) or 6 in (j,k)):continue
        if n==835 and j+k in (8,10):continue
        if scheme==0 and ((r+n)%3==0 or j%5==1):continue
        if scheme==3 and (r+n)%5<2:continue
        a,b=points[j],points[k]
        if passage.DESIGN and n==1056 and passage.ruler_gap(a,b,e.pins[n])<96:continue
        # Retire untrustworthy triangles under long shears; a segment
        # must vanish visibly before its identity changes.
        L=hypot(b[0]-a[0],b[1]-a[1])
        w=min(active[j],active[k])*step(L,21,69)*(1-step(L,416,668))
        if w<.01:continue
        slip=((r+n)%6)*.34
        pos=step(dt,1.25+slip,vel+1.13+slip)
        start=1-step(dur-dt,.23+slip*.31,vel+slip)
        if start>pos:continue
        u=mix(a,b,start);v=mix(a,b,pos)
        w0=2.5 if scheme in (0,2) else 2.05
        pigment=ink if (r+n)%3!=0 else P
        if n==835 and min(hypot(u[0]-e.pins[n][0],u[1]-e.pins[n][1]),hypot(v[0]-e.pins[n][0],v[1]-e.pins[n][1]))<65:continue
        stem(e,u,v,pigment,1.,w0,w*(.86 if scheme!=3 else .75),B)
        if scheme==1 and r%4==1:
            d=mix(u,v,.23+.53*at)
            e.box(*d,9,9,B,alpha=w)
            e.box(*d,6,6,ink,alpha=w)
    for j,a in points.items():
        w=active[j]
        if n==464 and j in (0,6):continue
        if n==835 and hypot(a[0]-e.pins[n][0],a[1]-e.pins[n][1])<42:continue
        if scheme==0 or scheme==3:
            typ=1 if j%3==0 else (0 if j%2 else 3)
        elif scheme==2:typ=1 if j%2 else 3
        else:typ=0 if j%2 else 2
        size=(27 if j==jtag else 19 if j%2==0 else 15.7)*(1.52-.52*w)
        node(e,a,size,ink if j%2 else P,B,typ,w)
        if j==jtag:
            u=step(dt,.4,vel+1.52)*step(dur-dt,0.,2.12)
            tip=(a[0]+travel[0]*(1.028-.104*at),a[1]+travel[1])
            foot=offset(tip,copysign(83.,travel[0]),0.)
            stem(e,a,tip,ink,u,2.12,w,B)
            stem(e,tip,foot,P,u,2.3,w,B)
            weight=w*step(u,.46,.98)
            if scheme in (1,2):
                corners(e,*a,82+77*(1-u),82+78*(1-u),ink,B,u,18.,False,w)
            text(e,mix(tip,offset(foot,0,-36),.5),title,20.45,ink,B,op=weight)
            if scheme==1 or n==835:
                val='%04d'%round(a[int(n==168)])
                text(e,mix(tip,offset(foot,0,33),.5),val,17.4,B,P,op=weight)
        if scheme==1 and j%4==0 and j!=jtag:
            text(e,offset(a,34,-22),'%02d'%j,17.5,P,B,op=w)
        if j%3==1 and scheme in (2,3):
            # Trail is a delayed measurement, not a translated copy.
            last=a
            for k in range(1,5):
                z=track(tracks[j],f-.96*k)
                if z is None:break
                stem(e,last,z,ink,1.,2.2,(1.-.17*k)*w)
                e.box(*z,7.-.75*k,7.-.75*k,P,alpha=w*(1.-.185*k))
                last=z
