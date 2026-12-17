"""New sets for the fast cut. Dimensions in metres. X right, Y up, +Z forward.
The perianth is a fivefold chrome leaf structure with interrupted brass inlay.
"""
from geometry import *
import os
home=Path(__file__).resolve().parents[1]
os.chdir(home)
AZURE=40;NICKEL=41;LACQUER=42;CYAN=43;BONE=44;GOLD=45;SAKURA=46;RED=47;ENAMEL=48;EMIT=49;VEIN=50;MARBLE=51
rng=random.Random(731)
def lin(a=0,b=1,n=65):return np.linspace(a,b,n)
def cyl(a,r,z):return stack(cosn(a)*r,sinn(a)*r,z)
def ribbon(m,curve,width,t,material,trim,ao=1.,rib=True,side=0.0):
    # A rounded bevel follows both banks, with optional recesses.
    P=arr(curve);N=len(P)
    L=unit(np.gradient(P,axis=0))
    A=unit(np.cross(L,[0.123,0.087,1.]))
    V=unit(np.cross(A,L))
    t=np.broadcast_to(arr(t),(N,))[:,None]
    W=A*cosn(t)+V*sinn(t);U=V*cosn(t)-A*sinn(t)
    y=arr([-1,-.987,-.947,-.91,-.86,-.81,-.47,-.12,0,.12,.47,.81,.86,.91,.947,.987,1])[None,:]
    w=np.broadcast_to(arr(width),(N,))[:,None]
    z=.08*(1.-y**2)+.045*np.exp(-np.abs(y)*11)-.085*(np.abs(y)**26)+.012*np.sin(y*12.)
    surf=P[:,None,:]+W[:,None,:]*((y+side)*w)[:,:,None]+U[:,None,:]*(z*w)[:,:,None]
    x=lin(n=N)[:,None]
    m.surface(surf,material,ao,x,y*.5+.5)
    for j in [0,-1]:
        m.path(surf[:,j],np.maximum(.0002,.021*w.ravel()),trim,5)
    if rib:
        for j in [3,8,-4]:m.path(surf[:,j],np.maximum(.0001,.01*w.ravel()),GOLD if j==8 else LACQUER,4)
def petal(q,model):
    # A long self-folded edge in the shape of Saya's cape.
    x=lin(n=73)
    for k in range(5):
        a=k*TAU/5
        z=.44*sinn(1.53*pi*x)+.96*x+.34*cosn(3*x+.4); r=1.08+.66*x+2.57*x*x
        angle=a+.11+1.49*x-.46*sinn(5*x)
        if model==1:
            z=1.99*x-.41*cosn(4*x);r=1.38+2.3*x-.71*sinn(pi*x);angle=a+.36-1.45*x+.12*sinn(6*x)
        ph=angle+.19
        for z0,sign in [(.0,1),(.21,-1)]:
            m=.55 if sign==1 else .21
            radius=r+z0+.03*sinn(x*2*pi)
            C=cyl(angle-.19*z0,radius,z+z0)
            w=(.002+m*(sinn(pi*x)**.83)*(.45+.84*x))
            ribbon(q,C,w,.37+.59*sinn(4*x+1)+x*1.75+sign*1.68,NICKEL if sign==1 else LACQUER,EMIT if sign==-1 else NICKEL,1,sign==1)
        A=cyl(ph,r*.91+.32+.22*sinn(5*x),z-.15)
        q.path(A,.026*sinn(x*pi)+.005,GOLD,7)
        for j in range(6,69,4):
            q.pearl(A[j],.019+.024*sin(j*pi/72),(CYAN if j%8==2 else BONE),7)
        for j in range(5):
            a0=a+j*.16
            t=lin(n=30)
            tr=cyl(a0+.51*t,1.63+1.1*t+.82*t*t,z0-1.2+.73*t+.4*sin(a0))
            q.path(tr,.006 if j else .021,VEIN if j else AZURE,5)
            q.gem(tr[-1],(.032,.38,.033),NICKEL,6,rot(a0+.51-1.57))
def jewel(q):
    x=lin(n=95)
    for j in range(5):
        a=j*TAU/5.
        for inset in [0.,.10]:
            t=lin(0,TAU,81);r=2.55-1.45*cosn(t)
            ang=a+(.444-inset)*sinn(t)+.47*(1-cosn(t))
            path=cyl(ang,r,.52*sinn(2*t)+.45*cosn(t)+inset*3.)
            q.path(path,.045 if inset==0 else .013,NICKEL if inset==0 else GOLD,8)
        t=lin(0,1,95)
        P=cyl(a+.63*t+.18*sinn(t*pi),.95+2.71*t,.19*sinn(4*t)+.54*t+.28)
        ribbon(q,P,.32*sinn(pi*t)**.68+.001,.64+sinn(4*t)*1.16,SAKURA,GOLD)
        for tooth in range(25):
            k=a+tooth*TAU/125;long=tooth%5==0
            q.box(cyl(k,1.135,.1),(.166 if long else .062,.019,.024),GOLD if long else NICKEL,.91,rot(k))
    for r,z,w,mat in [(1.05,0,.018,GOLD),(.858,.13,.019,EMIT),(.94,.17,.046,NICKEL),(1.26,.23,.022,AZURE),(1.39,.5,.024,LACQUER),(1.386,.53,.011,NICKEL),(4.1,.48,.05,NICKEL),(4.29,.6,.009,EMIT)]:
        q.wheel((0,0,z),r,w,mat,176,7)
def rails(q):
    # tangent flow through the helices, 10.8 m per module
    x=lin(n=61);z=10.8*x
    for j in range(11):
        a=j*TAU/11
        r=3.22+.91*sin(a*3)+.34*sinn(2*pi*x+2*a)
        angle=a-.09*sinn(2*pi*x+a)+TAU/11*x
        P=cyl(angle,r,z);Q=cyl(angle+.022,r+.038,z)
        q.path(P,.032,NICKEL,6);q.path(Q,.017,LACQUER,5)
        for k in range(2):
            lo=(j*7+k*6)%11;high=min(lo+rng.randint(2,6),11)
            q.path(cyl(angle-.027,r-.048,z)[lo*5:high*5+1],.009,CYAN if j%4!=0 else RED,5)
        for k in range(6):
            n=rng.randint(2,58)
            q.box(P[n],(.014,.23 if k%3==0 else .082,.064),EMIT if k%3==0 else GOLD,.95,rot(a))
    for k in range(14):
        a=k*TAU/14+.12
        z=rng.uniform(.6,10.2); r=rng.uniform(1.89,4.33)
        P=cyl(a+.065*x+.13*sinn(x*4),r+.11*cosn(x*5),z+3*x)
        q.path(P,.006,VEIN,4)
        q.gem(P[22],(.019,.025,.23),SAKURA,5,rot(a))
def frond(q):
    # Glossy tangential blades for foreground occlusion, one direction.
    for j in range(8):
        x=lin(n=69)
        a=rng.uniform(-.48,.24)+.04*j
        A=1.32*x+.24*sinn(4*x)+a
        P=cyl(A,1.84+(.31+.091*j)*sinn(5*x+.2*j)+.15*j,4*x+.28*j+.47*cosn(4*x+.3*j))
        ribbon(q,P,(.062+.16*rng.random())*sinn(pi*x)**.77+.0001,.56+j*.29+1.01*x,[AZURE,LACQUER,NICKEL,NICKEL,SAKURA,LACQUER,GOLD,NICKEL][j],NICKEL,1.,j%2==0)
def fresco(q):
    # a broken four-lancet flying buttress with fine cast-iron tracery
    for side in [-1.,1.]:
        x=side*2.56
        for r,h,z,s in [(.21,6.2,0,0),(.082,6.24,-.18,.16),(.098,6.21,-.19,-.15)]:
            q.lathe((x+s,0,z),[(-7.,r*1.15),(-1.21,r),(-.77,r),(-.71,r*1.35),(-.63,r*1.35),(-.61,r),(-.57,r),(-.52,r*1.43),(-.46,r*1.42),(-.37,r),(.0,r)],MARBLE,12,flute=.058)
        q.box((x,-.12,.0),(.64,.12,.66),NICKEL)
        q.box((x,-.45,.0),(.62,.044,.61),GOLD)
        q.box((x,.06,.0),(.5,.17,.68),LACQUER)
        q.lathe((x,0,0),[(.12,.26),(.3,.31),(.33,.24),(2.78,.14),(3,.18),(3.26,.14),(4.6,.001)],MARBLE,8,facet=True)
        for j in range(4):
            a=pi*.5*j
            q.gem((x+.32*sin(a),.62,.3*cos(a)),(.081,.69,.081),NICKEL,5)
        x=lin(n=33);cx=2.56-.81*x**2-1.75*x**3;cy=2.91*x+.47*sinn(x*pi)
        for k in range(6):
            pts=stack(side*(cx*(1+.018*k)),cy+k*.112,[0,-.14,-.04,.03,-.01,.0][k])
            q.path(pts,[.127,.042,.11,.081,.058,.037][k],[MARBLE,GOLD,LACQUER,MARBLE,NICKEL,EMIT][k],8)
        for i in range(1,6):
            lo=i/6.*2.56
            P=stack(side*(2.56-lo*x**2),.11+.61*x+.73*sqrt(lo)*x,0)
            q.path(P,.028,AZURE,5)
        t=lin(0,TAU,32)
        for j in range(3):
            u=side*(2.15-.47*j);v=2.65+.38*j
            q.wheel((u,v,.0),.18,.026,NICKEL,36,6)
        for h in [2.7,2.89,3.04,3.18]:q.path(stack(x*side*2.56,h,.23),.021,AZURE,6)
def steps(q):
    for j in range(27):
        t=(j+.5)/27;a=t*pi*.86
        R=rot(-a,1)
        for y,w,h,col in [(-.152,1.48,.266,MARBLE),(-.037,1.54,.058,BONE),(-.084,1.58,.026,GOLD)]:
            q.box((4.74*cos(a),t*3.67+y,4.74*sin(a)),(w,h,.49),col,.82+.15*sin(a),R)
        x=5.46*cos(a);y=5.46*sin(a)
        if (j%2==0):
            q.lathe((x,t*3.67,y),[(-.34,.014),(0,.082),(.14,.083),(.21,.039),(.4,.03),(.56,.057),(.75,.021),(.82,.07),(.85,.074),(.92,.047),(1.44,.001)],NICKEL,8)
    t=lin(n=86)
    for y,z,s in [(.10,5.46,.023),(.83,5.46,.05),(.87,5.44,.011),(-.14,4.,.02),(-.29,4.14,.074),(-.36,5.36,.074)]:
        q.path(stack(z*cosn(t*pi*.86),t*3.67+y,z*sinn(t*pi*.86)),s,GOLD if y>.85 else AZURE,7)
def build():
    out={}
    for key,fn in [('sepals',lambda q:petal(q,0)),('blades',lambda q:petal(q,1)),('axis',jewel),('loom',rails),('quills',frond),('court',fresco),('flight',steps)]:
        q=Mesh();fn(q)
        out[key+'_v'],out[key+'_i']=q.done()
        print(key,len(out[key+'_i']),flush=True)
    np.savez('Scenes/Garden.npz',**out)
if __name__=='__main__':build()
