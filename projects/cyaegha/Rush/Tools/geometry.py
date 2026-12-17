"""Geometry for the five-fold chandelier, the stair gallery, and the corolla.
Right is X, up is Y, forward is Z. The Blender writer changes axes at export.
Vertex layout: position / shading normal / material, ambient occlusion, u, v.
"""
from pathlib import Path
import numpy as np, math, random, json
from math import pi, cos, sin, sqrt
from collections import defaultdict
TAU=pi*2
cosn=np.cos; sinn=np.sin
arr=lambda a:np.asarray(a,dtype=np.float64)
def unit(a):
    return a / np.maximum(1e-10,np.linalg.norm(a,axis=-1,keepdims=True))
def rot(a,axis=2):
    b=np.eye(3);c=cos(a);s=sin(a);i=(axis+1)%3;j=(axis+2)%3
    b[i,i]=c;b[i,j]=-s;b[j,i]=s;b[j,j]=c
    return b
def trs(p=(0,0,0),s=1,r=0):
    m=np.eye(4);m[:3,3]=p
    m[:3,:3]=(r if np.ndim(r)==2 else rot(r))*arr(s)
    return m
def polar(a,d,z=0):
    return np.array([cosn(a)*d,sinn(a)*d,z+np.zeros_like(a+d)]).T
def flatface(v):
    return unit(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]))
def stack(*v):
    return np.stack(np.broadcast_arrays(*v),axis=-1)
def flatten(v):return v.reshape((-1,v.shape[-1]))
def quadfaces(n,m,step=1):
    ix=(np.arange(n-1)[:,None]*m+np.arange(m-1)[None,:]).ravel()
    return (ix[:,None]+arr([0,m,m+1,0,m+1,1])).astype('i4').reshape(-1,3)
def bez(*p,n=22):
    p=arr(p);t=np.linspace(0.,1.,n)[:,None,None];a=p[None,:,:]
    for _ in range(len(p)-1):a=a[:,:-1]*(1-t)+a[:,1:]*t
    return a[:,0,:]
class Mesh:
    def __init__(self):
        self.v=[];self.i=[];self.N=0
    def add(self,p,n,i,m=0,ao=1,u=.5,v=.5):
        attr=stack(m,ao,u,v,np.zeros(p.shape[:-1]))[...,:4]
        self.v.append(np.column_stack((flatten(p),flatten(n),flatten(attr))).astype('f4'))
        self.i.append(i.reshape(-1,3)+self.N);self.N+=p.size//3
    def done(self):
        return np.concatenate(self.v),np.concatenate(self.i).astype('i4')
    def face(self,x,m=0,ao=1,u=.5,v=.5):
        x=arr(x)
        if x.ndim==2:x=x[None,:,:]
        n,k=x.shape[:2];norm=np.broadcast_to(flatface(x)[:,None,:],x.shape)
        i=(np.arange(n)[:,None]*k+np.array([[0,j,j+1] for j in range(1,k-1)]).ravel()).reshape(-1,3)
        self.add(x,norm,i,m,ao,u,v)
    def surface(self,p,m=0,ao=1,u=.5,v=.5,norm=None,facet=False):
        n,k=p.shape[:2]
        if norm is None:norm=unit(np.cross(np.gradient(p,axis=0),np.gradient(p,axis=1)))
        if facet:
            indices=quadfaces(n,k);pp=flatten(p)[indices]
            ab=stack(m,ao,u,v,np.zeros(p.shape[:-1]))
            aa=flatten(ab)[indices]
            self.face(pp,aa[:,:,0],aa[:,:,1],aa[:,:,2],aa[:,:,3])
        else:self.add(p,norm,quadfaces(n,k),m,ao,u,v)
    def box(self,pos,size,m=0,ao=1,r=None):
        corners=arr([[-1,-1,-1],[-1,-1,1],[-1,1,1],[-1,1,-1],[1,-1,-1],[1,-1,1],[1,1,1],[1,1,-1]])*arr(size)*.5
        if r is not None:corners=corners@r.T
        faces=np.array([[0,1,2,3],[4,7,6,5],[0,4,5,1],[2,6,7,3],[0,3,7,4],[1,5,6,2]])
        self.face((arr(pos)+corners)[faces],m,ao,arr([0,0,1,1]),arr([0,1,1,0]))
    def path(self,p,r,m=0,k=7,ao=1,facet=False,tag=None):
        p=arr(p);n=len(p)
        if n<2:return
        t=unit(np.gradient(p,axis=0))
        basis=np.eye(3)[np.argmin(np.max(abs(t),axis=0))]
        b=unit(np.cross(t,basis));c=unit(np.cross(t,b))
        a=np.linspace(0,TAU,k+1)[None,:,None]
        norm=b[:,None,:]*cosn(a)+c[:,None,:]*sinn(a)
        q=p[:,None,:]+norm*arr(r).reshape(-1,1,1)
        self.surface(q,m,ao,np.linspace(0,1,n)[:,None],a[:,:,0]/TAU if tag is None else tag,norm=norm,facet=facet)
    def wheel(self,p,r,t,m=0,n=112,k=6,lo=0,hi=TAU,R=None,ao=1):
        q=polar(np.linspace(lo,hi,n+1),r)
        if R is not None:q=q@R.T
        self.path(q+arr(p),t,m,k,ao=ao)
    def lathe(self,p,profile,m=0,k=12,ao=1,R=None,facet=False,flute=0):
        z,r=arr(profile).T
        a=np.linspace(0,TAU,k+1)[None,:]
        rr=r[:,None]*(1+flute*cosn(a*k/2))
        q=stack(rr*cosn(a),z[:,None],rr*sinn(a))
        if R is not None:q=q@R.T
        self.surface(arr(p)+q,m,ao,a/TAU,np.linspace(0,1,len(z))[:,None],facet=facet)
    def gem(self,p,s,m=2,k=6,R=None,ao=1):
        # Facets cut from a double-ended pendeloque
        a=np.arange(k)*TAU/k
        rr=[.001,.67,1.,.91,.001]
        h=[-1,-.32,.14,.40,1]
        ph=arr([.15,.0,.48,0,0])[:,None]*TAU/k
        q=stack(cosn(a+ph)*arr(rr)[:,None],arr(h)[:,None],sinn(a+ph)*arr(rr)[:,None])*arr(s)
        if R is not None:q=q@R.T
        q=np.concatenate((q,q[:,:1]),axis=1)
        self.surface(q+arr(p),m,ao,np.linspace(0,1,k+1)[None,:],np.linspace(0,1,5)[:,None],facet=True)
    def pearl(self,p,s,m=1,k=10,R=None,ao=1):
        ph=np.linspace(.001,pi-.001,max(k//2+2,6))[:,None]
        a=np.linspace(0,TAU,k+1)[None,:]
        norm=stack(sinn(ph)*cosn(a),cosn(ph),sinn(ph)*sinn(a))
        q=norm*arr(s)
        if R is not None:q=q@R.T;norm=norm@R.T
        self.surface(q+arr(p),m,ao,a/TAU,ph/pi,norm=norm)
    def card(self,ps,m=12,ao=1,flip=False):
        q=arr(ps)
        self.face(q,m,ao,arr([1,1,0,0] if flip else [0,0,1,1]),arr([0,1,1,0]))
    def merge(self,mesh,xform,m=None,ao=1):
        a,b=mesh.done() if hasattr(mesh,'done') else mesh
        a=a.copy()
        a[:,:3]=a[:,:3]@xform[:3,:3].T+xform[:3,3]
        a[:,3:6]=unit(a[:,3:6]@np.linalg.inv(xform[:3,:3]))
        if m is not None:a[:,6]=m
        a[:,7]*=ao
        self.v.append(a);self.i.append(b+self.N);self.N+=len(a)
class World:
    def __init__(self,name):
        self.nodes=[];self.assets={};self.name=name
    def asset(self,name,m):
        self.assets[name]=m.done() if hasattr(m,'done') else m
    def obj(self,name,mat=None,anim='',tag=0):
        self.nodes.append((name,(np.eye(4) if mat is None else mat).tolist(),anim,tag))
    def write(self):
        disk={}
        for key,(v,i) in self.assets.items():
            disk[key+'_v']=v;disk[key+'_i']=i
            print(self.name,key,len(v),len(i),flush=True)
        np.savez('Scenes/'+self.name+'.npz',**disk)
        Path('Scenes/'+self.name+'.json').write_text(json.dumps(self.nodes),encoding='utf8')
        print('instances',len(self.nodes),'faces',sum(len(self.assets[n[0]][1]) for n in self.nodes))
# Palette slots
IRON=0;GILT=1;QUARTZ=2;ICE=3;STONE=4;SEA=5;PINK=6;PETAL=7;INK=8;TRIM=9;LEAF=10;PEARL=11;BOUGH=12;LANCET=13;FLAME=14;AURORA=15;SILK=16;TRACE=17;INLAY=18;SKY=19;MIRROR=20
