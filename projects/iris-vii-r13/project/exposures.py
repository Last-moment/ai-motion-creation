"""Isolated impressions for IRIS VII-R. Current shot pins come from the actual
geometry and are evaluated for each sub-exposure. Object time is untouched.
"""
import os
ENABLED=os.getenv('IRIS_STRIKES','on').lower() not in ('0','off','false')
SAMPLE=None
EDIT=[
    (17,16,0,"针孔漏光","让星尖刚碰到狭缝时漏一次金墨，把原来盖满瞳孔的负片收成月牙。"),
    (57,54,43,"折锋","翼角从暗面越过淡纸，借折口露出另一面。"),
    (93,90,63,"升空留线","纸燕仍在版内时划过三道斜向的压线，过版前给它两格干净的飞离。"),
    (124,0,97,"撤去齿孔方块","燕子已快出画，单独闪出的粉方块抢走离场方向。"),
    (0,134,128,"经线校准","在小燕身后亮起一串带孔导线，维持远处的大块空纸。"),
    (162,164,153,"喙尖放电","眼里有一颗星，三根从喙尖飞出的金线给灯丝接电。"),
    (187,184,168,"焊点开孔","花心膨胀前沿金属肋片压印，保留中孔。"),
    (232,229,221,"套印试样","试纸先滑入指间，短暂露出平行的双色暗边。"),
    (262,262,240,"加印号外","报纸即将冲出版边，右下角斜击一记小戳。"),
    (301,302,290,"对折透光","十字线落在活动折页上，下一格由缝口收掉。"),
    (345,341,316,"滚轮试印","轮径在变，针口沿左轮心落下，第二轮照常转。"),
    (372,367,351,"连孔","计数尺经过套准线后，四道针孔在上压片的纸齿处合上。"),
    (406,0,379,"撤去狭缝错版","狭缝已经跨过徽章。保留白燕连续显影，撤去第二次切条。"),
    (438,436,414,"抽版","黄星向左离场，沿黄带右侧掀起一道燕翼，让出星心。"),
    (511,508,503,"融雪分针","珠母在下落中掠过两块纵向棱镜，避开最亮的珠心。"),
    (552,546,527,"冰叶背筋","雪叶从慢转进入甩出前露金色背面。"),
    (582,581,557,"侧逆光","珠子刚离开壳面，在其右上方拉一枚细长的光刺。"),
    (606,603,592,"失齿","先在下缘留下错齿，保留上排闭合的余地。"),
    (640,642,613,"合齿","切到吞食前的最后一格，信下沿先被牙印切开。"),
    (660,0,643,"撤去掌心白线","手心有张口动作，前一个咬合只隔十二帧，撤去手背反印。"),
    (682,680,668,"镂空飞燕","保留完整负形的一格，随后让暗部吞掉机身。"),
    (711,705,687,"翅脉漏印","退信戳会挡住小蛾，只在翅膀后沿留两笔孔痕。"),
    (740,0,715,"撤去重复戳","影子已经在同一处接力，避免把路标重复盖到前翼。"),
    (757,754,744,"冷焰先导","一束细光交给焰心，沿上升方向留出空隙。"),
    (792,788,761,"灰烬蚀网","主体掠过后，在下方的深墨里亮出网屏。"),
    (815,0,796,"撤去竖切","火焰里已有纵向印痕，下一镜的剖线更值得保留。"),
    (831,0,819,"撤去银鬃剖面","鬃毛已从火焰移印出来，保留这一段的细丝与颜色。"),
    (938,934,908,"解理","取晶面真正掠过时刻，沿三条不同的解理线曝光。"),
    (969,976,970,"碎晶轮廓","先见石块飞散，再露成片的薄边，避免挡住上一镜望远镜。"),
    (1009,1004,982,"返照","镜筒和瞳孔对齐之后，短暂翻起一小片冷色。"),
    (1035,1034,1012,"拉成一线","折翼脱离杆面，窄线衔接稍后极远景的下降引线。"),
    (1087,1084,1056,"银心刻网","沿星系椭圆切出局部青色经线，留住内侧白星。"),
    (1119,1118,1093,"套孔","落进信口之后只让印齿吃到朱红的外缘。"),
    (0,1138,1126,"压痕","珠心已经稳定，邮戳外侧留下最后一道压痕，片尾不再闪。"),
]
NOTES={n:(title,reason)for old,n,s,title,reason in EDIT if n}
SOURCE={n:s for old,n,s,title,reason in EDIT if n}
def strike(f):return 0
def invert(e,mask,x,y,w,h,r=0,op=.94):
    e.invert()
    e.im(mask,x,y,w,h,'fff',rot=r,alpha=op)
    e.reset()
def bands(e,x,y,w,h,gaps,angle,tint):
    from nulls import Link,mount
    with mount(e,Link(x,y,angle,1)):
        for v,d in gaps:
            e.invert();e.box(0,v,w,d,'fff',alpha=.73);e.reset()
            e.box(0,v-d*.5,w,h,tint)
def stamp(e,t,n):
    from station import sparkle,seal,dial,poly,vec
    from binding import litho
    from swatches import SET,phase
    from math import sin,cos,radians
    from nulls import Link,mount
    base,lite,col,flash,ink,fog=SET[phase(n)]
    x,y=e.pins[SOURCE[n]]
    e.reset()
    if n==16:
        e.cut(x+155,y-41,387,597,rot=18)
        e.invert();e.disk(x,y,649,'fff',stroke=99);e.reset()
        e.disk(x,y,696,flash,stroke=4)
        sparkle(e,x+271,y-146,105,lite,413,18)
    elif n==54:
        e.cut(x-106,y,1231,536,rot=-32.)
        invert(e,'swiftpaper',x-31,y+7,1416,961,-19,.82)
        litho(e,'measureIV',x+92,y-98,1254,flash,-31)
    elif n==90:
        bands(e,x-713,y+406,1774,3.7,[(-96,72),(0,16),(37,33)],-28.,flash)
        e.path(x-1279,y+704,x-71,y+4,3.18,lite)
    elif n==134:
        for j in range(1,21):
            k=23*j+12;d=14 if j%5 else 30
            e.disk(x-k,y+k*.246,d,col if j%5 else base,stroke=3.1)
        e.path(x-470,y+102,x+316,y-91,3.8,ink)
        sparkle(e,x+301,y-74,96,base,29,-14)
    elif n==164:
        # The brightest point is on the beak. The eye remains readable.
        with mount(e,Link(x+342,y-95,-6.72,1.)):
            for j in (-1,0,1):
                L=(301,394,365)[j+1]
                e.invert();e.path(0,3*j,L,16*j,5 if j else 15,'fff');e.reset()
                e.path(0,0,L+47,18*j,3.7,flash)
                for i in range(5):
                    h=53+i*57
                    e.disk(h,h/L*16*j,6+i*1.1,'fffbe7',stroke=2.3)
            e.disk(0,0,187,'116e63',stroke=3.9)
            e.disk(0,0,162,lite,stroke=4.44)
            sparkle(e,0,0,236,'fffaec',81,0)
            e.invert();e.disk(0,0,112,'fff',stroke=7.33);e.reset()
    elif n==184:
        e.cut(x,y,247,kind=2,rev=True)
        e.invert();e.disk(x,y,551,'fff',stroke=138);e.reset()
        litho(e,'etch3',x,y,393,lite,15)
        e.disk(x,y,514,flash,stroke=8)
        e.im('rosette',x,y,784,col=flash,rot=-24)
    elif n==229:
        import layers
        # The blue line becomes a perforation, and the new ink slips in.
        with mount(e,Link(x+529,y-224,-21,1.)):
            e.invert();e.box(-76,-4,1221,61,'fff');e.reset()
            for k in range(17):e.disk(-571+k*66,-6,37 if k%5==0 else 18,'ff447b',stroke=4.6)
            e.im('vii/edge',-84,53,991,46,'ff4084')
            layers.die(e,2,341,0,562,('2b0d33','ffc5e1','ffabb9','de2778'),0.,.946)
    elif n==262:
        # Registered on the newspaper rather than the projection gate.
        xx,yy=x+465,y+197
        invert(e,'tooth0',xx,yy,465,252,-14,.52)
        seal(e,2,t,xx,yy,427,ink,base,-14,-1,1.,.974)
    elif n==302:
        bands(e,x,y,1421,4,((0,64),(46,6)),-11,flash)
        bands(e,x,y,957,4,((0,54),),79,lite)
        litho(e,'focusRule',x,y,556,lite,-11)
    elif n==341:
        e.cut(x,y,595,595,kind=2,rev=True)
        e.invert();e.disk(x,y,785,'fff',alpha=.83);e.reset()
        e.im('dial',x,y,914,col=flash,rot=33)
        e.im('rosette',x,y,759,col=lite,rot=-21,dots=13,amt=.86)
    elif n==367:
        with mount(e,Link(4,669,-4.65,1)):
            # Blades centred on the tooth positions, not on the wheel.
            d=getattr(e,'punch_x',0)
            d=(d+176)%352-176
            for j in range(1,5):
                u=d+j*352
                e.invert();e.box(u,-155,118,231,'fff');e.reset()
                e.disk(u,-137,105,flash)
                e.im('mark'+str(j+1),u,-137,88,col=base)
                dial(e,u,-137,147,ink,11*j)
                e.path(u,-284,u,-203,4,lite)
    elif n==436:
        # Leave the travelling star itself uncovered.
        with mount(e,Link(x+334,y-38,-15,1.)):
            for j,d in ((-49,13),(7,59),(69,7)):
                e.invert();e.box(611,j,1181,d,'fff');e.reset()
                e.path(8,j-d*.5,1251,j-d*.5,3.3,flash)
            e.cut(568,-71,561,697,rot=25)
            invert(e,'swiftpaper',561,-51,1164,762,-6)
            e.im('swift',512,-59,593,396,flash,rot=-6,alpha=.897)
    elif n==508:
        for j,d in enumerate((-391,-248,364)):
            k=x+d;v=y+173-j*126
            e.invert();e.box(k,v,63+23*j,737,'fff',rot=12);e.reset()
            litho(e,'vernier',k,v,614,flash,102)
            sparkle(e,k,v,32,flash,714,12)
    elif n==546:
        e.im('flake',x+4,y-3,955,col=flash,rot=14)
        invert(e,'flake',x,y,984,984,14,.83)
    elif n==581:
        q=x+165;h=y-98
        e.invert();poly(e,q,h,467,4,'fff',45,386);e.reset()
        sparkle(e,q,h,409,lite,816,17)
        sparkle(e,q,h,811,flash,41,17)
    elif n in (603,642):
        for j in ((1,)if n==603 else (-1,1)):
            xv=x+j*31
            invert(e,'canines',xv,540+j*328,1386,184,180 if j==1 else 0,.77)
            e.im('canines',xv,540+j*343,1383,112,ink,rot=180 if j==1 else 0)
    elif n==680:
        import motion5
        rig=motion5.rack(e.f,668)
        w=motion5.plumage(e.f)*rig.s
        a=motion5.incidence(e.f)+rig.r
        invert(e,'swiftpaper',x,y,w,w*2/3,a)
        e.im('courier',x,y,w,col=flash,rot=a,alpha=.53)
    elif n==705:
        # Negative contours flank the moth, but do not touch its body.
        for side in [-1,1]:
            e.im('vii/edge',x+side*328,y+26,349,57,col=base,rot=side*29)
            e.disk(x+side*332,y+32,61,col,stroke=6.2)
            sparkle(e,x+side*332,y+34,38,ink,73,36)
            for k in range(6):
                e.disk(x+side*(389+k*31),y+54+9*k,7+2*k,col)
    elif n==754:
        for j in range(5):
            u=x+371+j*61
            h=410+192*cos(j*4.+.3)
            e.invert();e.box(u,y,35,h,'fff',rot=13);e.reset()
            sparkle(e,u,y-51,19,flash,h*1.42,13)
    elif n==788:
        # Only the flaring tips of the scroll survive in the press flash.
        for j in range(7):
            X=x-711+131*j
            h=(253,431,718,496,681,373,243)[j]
            e.cut(X,902-.43*h,73+7*j,h,kind=3,rot=19-4*j)
            e.invert();e.im('cirrus',969,629,2181,1261,base,'fff',rot=8,dots=11,amt=1);e.reset()
            sparkle(e,X-14,889-.68*h,26,flash,.59*h,19-4*j)
    elif n==851:
        e.invert();e.disk(x,y,381,'fff',stroke=38);e.reset()
        e.disk(x,y,396,'a0ffff',stroke=4)
        e.disk(x,y,432,flash,h=149,stroke=3.9,rot=-8)
        sparkle(e,x-65,y+3,473,lite,43,-8)
    elif n==890:
        # Give the heat to the cutting planes, not the centre of the eye.
        for j in range(6):
            a=60*j-17
            X,Y=vec(x,y,119,a);U,V=vec(x,y,119,a+60)
            e.path(X,Y,U,V,24 if j in (0,1,4) else 6,'104db9')
            e.path(*vec(x,y,139,a),*vec(x,y,139,a+60),4,'a0ffff')
            if j%2:poly(e,*vec(x,y,159,a),51,3,'a0ffff',a+8)
        e.disk(x,y,132,'d3ffff',stroke=3.2)
        sparkle(e,x+61,y-43,229,'a3f6ff',23,-22)
    elif n==934:
        for r,L,W in ((12,227,31),(112,347,44),(168,452,19)):
            X,Y=vec(x,y,103,r)
            U,V=vec(x,y,L,r)
            e.invert();e.path(X,Y,U,V,W,'fff');e.reset()
            e.path(*vec(x,y,55,r),*vec(x,y,L+43,r),4.5,flash)
            for i in range(3):
                P=vec(x,y,L-33-i*62,r)
                poly(e,*P,42-6*i,3,flash,r-43)
            sparkle(e,U,V,107,flash,21,r-4)
    elif n==976:
        for j in range(8):
            r=45*j-16; X,Y=vec(x,y,336,r)
            e.invert();poly(e,X,Y,241,3,'fff',r+17);e.reset()
            sparkle(e,X,Y,466,flash,31,r-21)
    elif n==1004:
        e.cut(x,y,325,325,kind=2,rev=True)
        e.invert();e.im(None,x,y,757,494,'fff',kind=3,rot=-9);e.reset()
        for d in (409,514,739):
            e.disk(x,y,d,'74e6d1',stroke=6 if d==514 else 3,rot=-13)
        for j in range(19):
            a=j*13-112
            e.path(*vec(x,y,255,a),*vec(x,y,316 if j%3 else 371,a),3.31,lite)
    elif n==1034:
        bands(e,x-116,y+96,1791,4.2,((-117,65),(-36,17),(64,38)),-21,flash)
        e.path(x-746,y+385,x+824,y-221,6.8,ink)
    elif n==1084:
        e.cut(x,y,1877,226,rot=-19)
        e.invert();litho(e,'globeIV',x,y,1613,'fff',14);e.reset()
        e.im('stripes',x-51,y+147,1235,59,flash,rot=-19)
    elif n==1118:
        bands(e,x+15,y-11,1741,5,((-327,22),(-276,11),(248,23)),-9,'ffd059')
        dial(e,x,y,469,'fff5b9',37)
        e.disk(x,y,423,'ff4a27',stroke=7.)
        for i in range(16):
            ax,ay=vec(x,y,211.,-5+22.5*i)
            bx,by=vec(x,y,261. if i%4==0 else 238.,-5+22.5*i)
            e.path(ax,ay,bx,by,7.34,'ff511f')
    elif n==1138:
        e.cut(x,y,1263,468,rot=-11)
        e.invert();e.disk(x,y,563,'fff',stroke=25);e.reset()
        for i in range(23):
            a=360*i/23-12.
            u,v=vec(x,y,298,a)
            e.box(u,v,32 if i%4 else 73,5,'ec4125',rot=a)
        e.disk(x,y,643,'4033b5',stroke=3.8)
    else:raise ValueError(n)
    e.reset()
