#version 410 core
// Optical printing with two *live*, subframe-shutter surfaces.
uniform sampler2D outgoing,incoming;
uniform vec4 aperture;  // type/progress/phase/width
uniform vec4 leading;   // pin/normal
uniform vec3 tint;
in vec2 UV;
out vec4 result;
float h(float k){return fract(41.1853*sin(1214.314*k));}
float sat(float x){return clamp(x,0.,1.);}
void main(){
   vec2 n=leading.zw;
   vec2 xy=vec2(UV.x,1.-UV.y)*vec2(1920.,1080.);
   vec2 v=xy-leading.xy;
   float a=dot(v,n),b=dot(v,vec2(-n.y,n.x));
   float r=length(v),ang=atan(v.y,v.x);
   vec3 A=texture(outgoing,UV).rgb,B=texture(incoming,UV).rgb;
   vec3 l=vec3(.2126,.7152,.0722);
   float m=dot(A,l),p=dot(B,l);
   int mode=int(aperture.x+.5);
   float t=aperture.y;
   float ph=aperture.z;
   float f=0.,gleam=0.;
   float reach=4.*t*(1.-t);
   float fade=aperture.w;
   // Fourth proof. A and B are exposed at the same physical time. The edge
   // travels on its own plate, so it cannot drag a live subject backwards.
   if(mode>=30){
       vec2 u=vec2(UV.x,1.-UV.y);
       vec2 q=xy-vec2(960.,540.);
       float w=.005, edge=.0026, dry=0.,shadow=.09, spec=.39;
       float i=.5;
       if(mode==30){                      // the raised thumb opens into two trailing quills
           vec2 d=xy-vec2(43.,789.);
           float v=d.x*.929-d.y*.37;
           float b=d.x*.37+d.y*.929;
           i=(v+179.+.57*abs(b)+66.*sin(b*.008+v*.0015))/2560.;
           i-=.098*m+.051*p;
           i+=.027*floor(clamp(abs(b)/187.,0.,3.));
           dry=.53;
       }else if(mode==31){                 // the same flower is printed onto the blue face
           vec2 d=xy-vec2(1101.+ph*15.,507.-ph*3.7);
           float b=atan(d.y,d.x)-(.143*ph-.13);
           i=(length(d)*(1.-.119*cos(3.*b)-.059*sin(6.*b))+31.)/1598.;
           i+=.06*(p-m);
           spec=.19;shadow=.035;w=.009;edge=.0018;
       }else if(mode==32){                 // carry the copper line on the wrist
           i=(u.x+1.-u.y+.12*(1.-m))/2.05;
           i-=.067*p+.042*sin((q.x+q.y)*.004);
           dry=.42;
       }else if(mode==33){                 // the two raised corners become the news column
           float s=dot(u,vec2(.53,-.47))+.48;
           i=s+.14*(1.-abs(.36-u.x-.82*u.y))+.049*(p-m);
           float ribs=smoothstep(.73,.78,fract((q.x-.21*q.y)/104.));
           i+=.033*ribs*reach;spec=.22;dry=.61;
       }else if(mode==34){                 // dog-ear, enters at the bottom right corner
           float l=(1920.-xy.x)*.626+(1080.-xy.y)*.779;
           float h=(xy.x-1090.)*.779-(xy.y-634.)*.626;
           i=(l+95.*sin(h*.00143)-.000082*h*h+19.)/2022.;
           i+=.022*(.5-m)*reach;edge=.0041;w=.0047;shadow=.235;spec=.68;
       }else if(mode==35){                 // from the edge of the actual typescript
           vec2 d=xy-vec2(1390.+clamp(ph,-2.,2.)*76.,140.+ph*6.);
           i=(abs(d.x*.135+d.y*.99)+.189*abs(d.x-.085*d.y))/1164.;
           i+=.018*(m-p); dry=.39;
       }else if(mode==36){                 // punch holes lead, then blue stock fills both lips
           vec2 d=xy-vec2(678.-ph*58.,548.+ph*9.);
           float r=d.y+d.x*.144;
           float punch=length(vec2(mod(d.x+87.,174.)-87.,r*.87));
           float strip=(abs(r)+.067*abs(d.x)+28.)/810.;
           i=mix(punch/810.+.115+.083*abs(d.x)/1190.,strip,smoothstep(54.,174.,abs(r)));
           i+=.018*(m-p);
           edge=.0031;dry=.91;
       }else if(mode==37){                 // engraved centre to ribbon inside an eccentric dial
           vec2 d=xy-vec2(1324.+ph*18.,404.+ph*6.5);
           i=length(d*vec2(.88,1.23))/1541.;
           i+=.06*clamp(d.x*.002,-1.,1.)+.052*(.5-p);
           w=.0031;edge=.002;spec=.74;dry=.93;
       }else if(mode==38){                 // the load in the bird's wake, swept up and away
           vec2 d=xy-vec2(642.,677.);
           float a=dot(d,vec2(.907,-.42)),b=dot(d,vec2(.42,.907));
           i=(abs(b)*1.31+abs(a)*.194+max(0.,a)*.12+24.)/1442.;
           i+=.06*(1.-m)-.104*p+.024*sin(.018*b+.0049*a);
           w=.021;edge=.0049;spec=.19;dry=.45;
       }else if(mode==39){                 // opposing wing veins move out from the folded body
           vec2 d=xy-vec2(862.-66.*ph,512.+14.*ph);
           float k=abs(d.x);
           float aa=atan(d.y,k+.1);
           i=(.66*k+abs(d.y+.21*k)*1.23-55.*sin(6.*aa))/1436.;
           i-=.15*(1.-m)+.038*p;
           w=.0071;edge=.002;dry=.34;
       }else if(mode==40){                 // tongues of flame, never pull the matte back
           float x=xy.x+.18*q.y;
           i=.73*(1.-u.y)+.16*abs(u.x-.54)+.113;
           i+=.082*sin(x*.012+u.y*3.4)+.039*sin(x*.023)-.142*p;
           w=.014;edge=.0049;spec=.32;dry=.64;
       }else if(mode==41){                 // the sill of the furnace separates in three heights
           float x=u.x+.051*u.y;
           i=(1.-u.y)*.753+.152*abs(x-.55)+.1;
           i+=.108*(step(.357,x)-step(.727,x))-.148*(p+.34*m);
           w=.0059;edge=.0019;spec=.36;
       }else if(mode==42){                 // splintering palm leaf, illuminated from behind
           vec2 d=xy-vec2(1696.,1233.);
           float a=atan(-d.y,-d.x);
           float k=cos(11.*a+.19);
           i=(length(d)*(1.-.073*k-.042*pow(abs(k),5.))+24.)/2154.;
           i-=.134*p+.034*m;
           w=.008;edge=.0047;spec=.71;dry=.31;
       }else if(mode==43){                 // foil dispatch becomes the cut gem
           vec2 d=xy-vec2(971.+ph*31.,535.-ph*16.);
           vec2 z=vec2(dot(d,vec2(.937,-.35)),dot(d,vec2(.35,.937)));
           i=max(abs(z.x)*.81,abs(z.y)+.369*abs(z.x))/1351.;
           i+=.058*(1.-p)+.112*step(z.x*.48,z.y)-.042*m;
           w=.0026;edge=.0024;spec=.76;dry=.82;
       }else if(mode==44){                 // refracted reading near the leading facet
           i=(u.x+1.-u.y)*.396+.027;
           i+=.086*floor(clamp((q.y+.191*q.x+572.)/335.,0.,3.));
           i+=.044*(1.-p)-.093*m;
           w=.0036;edge=.003;dry=.59;
       }else if(mode==45){                 // thin flight path on a sheet seen from a great height
           i=(abs(q.y+.362*q.x)+.082*abs(q.x))/930.;
           i+=.028*(.5-p)+.045*(1.-m);
           w=.0047;edge=.0025;spec=.5;dry=.64;
       }else if(mode==46){                 // a point turns into an orbit
           vec2 d=xy-leading.xy;
           float r=length(vec2(d.x*.57,d.y+.35*d.x));
           i=r/1108.+.04*(1.-m)-.092*p;
           float route=length(vec2(d.x*.591,d.y+.35*d.x));
           float front=clamp((route-63.)*.008,0.,1.);
           float arc=1.-smoothstep(1.,4.8,abs(mod(route+27.,83.)-41.5));
           float clock=sin(atan(d.y+.35*d.x,d.x*.59)*113.+.8);
           float dust=pow(h(floor(d.y*.45)+73.*floor(d.x*.46)),67.);
           float fade=smoothstep(.011,.239,t)*(1.-smoothstep(.49,.78,t));
           B+=mix(vec3(.13,.27,.49),vec3(.33,.03,.35),front)*
             (arc*(.62+.38*clock)+.47*dust)*fade;
           spec=.43;dry=.95;edge=.0027;w=.0059;
       }else if(mode==48){                // individual sections of iridescent nacre
           vec2 d=xy-vec2(1290.+56.*ph,354.-ph*22.);
           float a=atan(d.y,d.x);
           // A set of printed facets lights outward. The dark stock on
           // the opposite edge is visible a little longer, like a shutter.
           float fan=.084*cos(a*6.+.157*ph)+.028*cos(a*12.+.313*ph);
           i=(abs(d.x)*.324+length(vec2(.32*d.x,d.y))*.87)/1381.+fan;
           i+=.061*(1.-p)-.054*m;
           edge=.002;spec=.47;dry=.79;w=.0091;
       }else if(mode==50){                 // moving eyepiece, concentric with the exposed print
           float r=length(v);
           float ray=atan(v.y,v.x);
           i=(r+3.2*sin(ray*12.+ph*.13)+.047*abs(v.y))/1404.;
           w=.0075; edge=.00125; dry=.24; shadow=.065; spec=.28;
       }else if(mode==51){                 // oval flash travelling from the lower ledge
           vec2 d=xy-vec2(885.+ph*11.,878.-ph*14.);
           float X=d.x*.65, Y=d.y+d.x*.36;
           i=length(vec2(X,Y))/1314.+.021*(.45-p)+.003*(.5-m);
           w=.009; edge=.0015; dry=.37; shadow=.074; spec=.225;
       }else if(mode==52){          // split the tympan along the quill, top lip first
           float u0=1920.-xy.x;
           float hinge=218.+.198*u0;
           float b0=xy.y-hinge;
           float r=sqrt(36.*36.+b0*b0)-36.;
           float lead=u0+(.49-.19*smoothstep(-22.,22.,b0))*r;
           lead-=.000107*b0*b0;
           float nick=11.*(1.-smoothstep(0.,45.,abs(b0-106.)));
           i=(lead+nick+13.)/2143.;
           i-=(.018*m+.006*p)*reach;
           w=.0025;edge=.00116;dry=.43;shadow=.18;spec=.52;
       }else if(mode==53){          // lengthwise crescent of the lower wing
           float X=xy.x-438.+ph*26.;
           float Y=1080.-xy.y;
           float arc=sqrt(94.*94.+X*X)-94.;
           float wing=Y+.214*arc+.161*X+.000132*X*X;
           i=(wing+12.)/1620.;
           i+=.004*(.76-p)*reach;
           w=.0038;edge=.0014;dry=.62;shadow=.056;spec=.297;
       }else if(mode==49){                // the slit is a physical lip; the film runs underneath
           vec2 d=xy-vec2(1001.,519.);
           float h=abs(d.y+.043*d.x);
           float x=abs(d.x);
           i=(h*.994+x*.073+x*x*.00011+4.)/687.;
           i+=.014*step(377.,x)+.07*(1.-p)-.037*m;
           w=.005;edge=.0034;spec=.658;dry=.97;
       }else{                              // final return through two displaced stamp dies
           // Follow the new reel across its lower tangent. The incoming
           // gold lip passes under the red seed until F1093.
           float pickup=smoothstep(-4.,3.,ph);
           vec2 hub=mix(vec2(870.,588.),vec2(995.,534.),pickup);
           vec2 d=xy-(mode==47 ? hub : vec2(1077.,501.));
           i=length(vec2(d.x*.62,d.y+d.x*.25))/1051.;
           float k=smoothstep(.48,.52,fract(atan(d.y,d.x)*11.3));
           i+=(.067*k-.043)*reach+.076*(1.-m)-.068*p;
           dry=.62;spec=.45;
       }
       // Map both endpoints to *closed* surfaces. Clip the field only after
       // its trajectory has finished. No zero-sample seam on cut boundaries.
       float x=clamp(i,.009,.991)-t;
       w=max(w,1.15*fwidth(x)*min(1.,.042/max(.00001,fwidth(x))));
       float blend=(1.-smoothstep(-w,w,x));
       blend=mix(0.,blend,smoothstep(0.,.082,t));
       blend=mix(blend,1.,smoothstep(.918,1.,t));
       vec3 c=mix(A,B,blend);
       float back=smoothstep(-.088,-.001,x)*(1.-blend*.91);
       back*=1.-smoothstep(.002,.014,x);
       float trim=1.-smoothstep(edge*.45,edge*1.6+min(.004,fwidth(x)),abs(x));
       trim+=dry*(1.-smoothstep(.0004,.0028,abs(x+.019)));
       c*=1.-shadow*back*reach;
       c=mix(c,tint,sat(spec*trim*reach));
       if(mode==53){
           // Brass scale printed into the leading lip, never over the flying point.
           // Its rulings slide on a delayed register; the long side stays bare.
           float hinge=xy.x-438.+ph*26.;
           float station=hinge+.00013*hinge*abs(hinge)-36.*ph;
           float div=abs(fract((station+40.)/43.)-.5)*43.;
           float major=abs(fract((station-46.)/215.)-.5)*215.;
           float wide=1.-smoothstep(.35,1.8,major);
           float bright=1.-smoothstep(.25,1.62,div);
           float h0=(1.-smoothstep(.011+.011*wide,.012+.011*wide,-x))*smoothstep(.004,.005,-x);
           float lip=1.-smoothstep(.00028,.00136,abs(x+.0032));
           float returnLine=1.-smoothstep(.00026,.00112,abs(x+.024));
           float weight=smoothstep(-516.,-296.,hinge)*(1.-smoothstep(488.,787.,hinge));
           float thin=weight*max(max(bright,wide)*h0,lip+.77*returnLine);
           c=mix(c,vec3(.029,.205,.208),(.84*thin)*sqrt(reach));
       }
       if(mode==34){
           float p=(smoothstep(-.067,-.064,x)-smoothstep(-.003,.002,x))*reach;
           float drum=clamp((x+.067)/.067,0.,1.);
           vec3 verso=mix(vec3(.51,.17,.249),vec3(.99,.853,.688),sqrt(drum));
           verso+=.065*sin(drum*3.14159)*vec3(1.,.3,.74);
           c=mix(c,verso*(.911+.089*A.r),.974*p);
       }
       result=vec4(c,1.);return;
   }

   // Both plates have their own date and transform at every shutter sample.
   // One registration line moves right to left across two lengths of stock.
   // VII/R3: a punched film on a diagonal rail becomes the blue dial.
   // The first contact is one little hole 70% of the way down the strip.
   // The two lips move independently, slide over the live incoming plate,
   // and let the perforations leave only after the centre has been read.
   if(mode==27) {
       float turn=smoothstep(.044,.67,t);
       float travel=xy.x-1356.;
       float datum=mix(669.-.08134*(xy.x-4.),389.,turn);
       float lag=abs(travel)/1550.;
       float across=xy.y-datum;
       float inside=1.-smoothstep(.02,.305,t);
       float up=1.-smoothstep(-1.5,1.5,across);
       float w=mix(1.,1.276,1.-up);
       float r1=smoothstep(.115,.947,t);
       float bend=reach*(.000121*travel*travel+.025*travel);
       float lip=9.*smoothstep(.004,.11,t)+141.*turn+(590.*w)*r1
                -bend*(.44+up*.84)-reach*57.*lag;
       float rail=abs(across)-lip;
       float edgeLag=120.*sin(.00182*travel+.19)*inside;
       float axis=abs(travel)-min(2420.,t*8480.)+edgeLag;
       float mark=max(rail,axis);
       float xs=travel+(ph+1.6)*mix(128.,89.,turn);
       float sprocket=mod(xs+27.,54.)-27.;
       vec2 hole=vec2(sprocket,rail-17.8);
       vec2 outer=abs(hole)-vec2(10.,5.);
       float punch=length(max(outer,0.))+min(max(outer.x,outer.y),0.)-2.8;
       float hy=1.-smoothstep(-.8,1.,punch);
       float stock=(1.-smoothstep(28.,31.,rail))*smoothstep(-1.,.5,rail);
       float tooth=1.-smoothstep(-1.6,1.6,mark);
       float gap=(1.-smoothstep(0.,2.,axis))*reach;
       // Only the varnished boundary takes up the colour negative. Phases
       // measured in seconds, local to the cut, not a whole-frame strobe.
       vec3 pale=vec3(.972,.931,.812);
       vec3 lap=vec3(.014,.073,.172);
       vec3 dye=vec3(.032,.223,.884);
       vec3 ochre=vec3(.994,.807,.031);
       float press=smoothstep(-1.4,-.87,ph)*(1.-smoothstep(-.32,.03,ph));
       vec3 border=mix(lap,mix(dye,ochre,step(.5,fract((ph+1.1)/3.))),.78);
       float channel=1.-smoothstep(.8,2.2,abs(rail-3.4));
       float pin=1.-smoothstep(.65,1.94,abs(rail-27.));
       float face=1.-smoothstep(3.,62.,abs(rail));
       vec2 d=vec2(-.00094,.00051)*face*reach;
       vec3 roll=vec3(texture(incoming,UV+d*2.86).r,B.g,texture(incoming,UV-d*2.12).b);
       vec3 pic=mix(A,roll,tooth*smoothstep(.004,.185,t));
       vec3 selvage=mix(border,pale,channel+pin*.59);
       selvage=mix(selvage,mix(roll,pale,.34),hy);
       pic=mix(pic,selvage,gap*stock);
       // Stuck fragment of yellow on one exposure. No screen-space noise.
       float inverse=(1.-smoothstep(9.,14.,abs(rail+23.)))*press;
       pic=mix(pic,mix(lap,ochre,1.-smoothstep(.23,.66,m)),inverse*gap);
       result=vec4(mix(pic,B,smoothstep(.867,.999,t)),1.);
       return;
   }
   // A first-order diffraction aperture in the hard shard. The line is
   // registered on the eye of the following shot. The outer arc escapes
   // early, the inner pair of leaves travel faster through the last 3 steps.
   if(mode==28){
       vec2 c=vec2(1002.+4.*ph,518.+ph);
       vec2 q=xy-c;
       float a=abs(q.x);
       float u=abs(q.y);
       float radius=49.+(t*t)*(180.+1530.*t);
       float arc=length(vec2(q.x*.671,q.y))+12.*cos(6.*atan(q.y,q.x))*(1.-t);
       float rim=radius*1.75+307.*smoothstep(.02,.52,t);
       float farLine=1.-smoothstep(.63,2.51,abs(arc-rim));
       float nearLine=1.-smoothstep(1.,3.,abs(arc-rim*.963));
       float center=24.+150.*smoothstep(.008,.204,t)+t*1434.;
       float gate=1.-smoothstep(-1.,2.,a-center);
       float split=smoothstep(.176,.966,t);
       float roll=radius*(.151+.739*t);
       float throat=24.*smoothstep(.008,.22,t)+roll;
       float tilt=abs(q.y-q.x*(.123*(1.-split))*(q.x<0.?1.:-1.));
       float wedge=mix(tilt,u,smoothstep(.05,.41,t))+.319*a*smoothstep(.14,.7,t);
       // The unbroken strip is smaller than the lens on either side.
       float slit=max(u-21.*smoothstep(.0,.21,t),a-center);
       float lens=wedge-throat+(.14*a)*reach;
       float dst=min(lens,slit);
       float feather=1.-smoothstep(-1.,1.2,dst);
       float pin=1.-smoothstep(1.,3.,abs(dst-6.));
       float lip=(1.-smoothstep(9.,17.,abs(dst-21.)))*smoothstep(.154,.391,t);
       // Translation grows with distance from the vertex, leaving the
       // registration star at the centre razor sharp throughout the cut.
       float edge=(1.-smoothstep(4.,186.,abs(dst)))*reach;
       vec2 off=q/vec2(1920.,-1080.)*(.071*edge);
       vec3 old=texture(outgoing,UV-off).rgb;
       vec3 live=vec3(texture(incoming,UV+off*.28).r,B.g,texture(incoming,UV-off*.176).b);
       vec3 pic=mix(old,live,feather*smoothstep(.007,.18,t));
       vec3 cool=vec3(.304,.996,.935),gold=vec3(1.,.853,.393);
       float quadrant=step(0.,q.x*q.y);
       vec3 line=mix(cool,gold,quadrant);
       pic=mix(pic,line,reach*max(max(farLine,nearLine*.56),max(pin,.59*lip)));
       float section=1.-smoothstep(1.2,2.7,abs(mod(atan(q.y,q.x)*27.,4.)-2.)*7.);
       float stipple=1.-smoothstep(4.,22.,abs(arc-rim+39.));
       pic=mix(pic,line,section*stipple*reach*.73);
       result=vec4(mix(pic,B,smoothstep(.887,1.,t)),1.);
       return;
   }
   if(mode>=15 && mode<20) {
       // Two registered colourways. Split the incident and delayed printing
       // along a real boundary. The geometry must not move twice.
       vec2 fp=xy/vec2(1920.,1080.);
       float energy=dot(abs(A-B),l);
       float late=ph;
       float along=0.,q=t,sh=0.,fold=0.;
       if (mode==15) {
           // A positive segment closes on each side of the rotating iris.
           float sector=cos(ang-.21);
           q=mix(t,late,.5+.5*sector);
           along=.895*length(v*vec2(.000762,.001131))-.085;
           along+=.051*cos(ang*8.+.517)+.033*cos(ang*2.-1.61);
           fold=.047;
       } else if(mode==16){
           float y=(xy.y-leading.y);
           q=mix(t,late,smoothstep(-94.,203.,y));
           float wave=.035*sin(.017*y+.47)+.016*sin(y*.087+.45);
           along=(xy.x-.217*y)/1920.+wave;
           fold=.066;
       } else if(mode==17){
           // The tape flips to the left. Paper above it peels first,
           // lower folio last. Never switch the whole plate at F428.
           float row=abs(xy.y-531.);
           float tag=smoothstep(183.,211.,row);
           float side=xy.y<531.?0.:1.;
           q=mix(t,late,mix(.59,side,tag));
           along=(1.-fp.x)*.877+.039+.00014*row;
           along+=.045*floor(mod((xy.y-531.)*.046,3.))*tag;
           fold=.035;
       } else if(mode==18){
           // Ticket passing obliquely through another sheet.
           float plane=xy.y-xy.x*.338;
           float z=fract((plane+27.)*.0156);
           along=.545+.000603*(plane-286.)+.044*abs(2.*z-1.);
           q=mix(t,late,smoothstep(.26,.81,fp.x));
           fold=.038;
       } else {
           vec2 N=vec2(.899,.438);
           float T=dot(vec2(-N.y,N.x),v);
           float slice=floor((T+1026.)/142.);
           q=mix(t,late,.5-.49*cos(1.43*slice+1.8));
           along=(dot(N,xy-vec2(960.,540.))*.000379+.5);
           along+=.073*sin(slice*1.28)+.032*cos(slice*.47);
           fold=.076;
       }
       float progress=-.167+1.353*q;
       float ridge=along-progress+(m-p)*fold*4.*q*(1.-q);
       float coverage=1.-smoothstep(-.024,.024,ridge);
       coverage*=smoothstep(.0,.049,q);
       coverage=mix(coverage,1.,smoothstep(.942,1.,q));
       float dry=smoothstep(.013,.061,q)*(1.-smoothstep(.911,.997,q));
       float drag=(1.-smoothstep(.003,.033,abs(ridge-.044)))*.443;
       float lip=1.-smoothstep(.001,.0042,abs(ridge+.007));
       vec3 print=mix(A,B,coverage);
       print=mix(print,mix(B,tint,.813),(.63*lip+drag)*dry*min(1.,energy*1.35+.056));
       result=vec4(print,1.);return;
   }
   if(mode==20) {
       // Typeplate hand-off. Beneath the roller there is one carried tab,
       // scored at the tear. Dark press ink remains by the last tooth.
       float u=xy.x-.223*xy.y;
       float d=xy.y+.235*(xy.x-955.)-573.;
       float z=d-215.+2249.*(.553-t);
       float split=mod(u+5.,41.)-20.5;
       float wavy=7.*sin(u*.034+ph)+4.*sin(u*.067-1.3*ph);
       float ridge=z+reach*(wavy+18.*(m-p)+.42*abs(split));
       float shoulder=1.-smoothstep(45.,182.,abs(ridge-59.));
       float tooth=1.-smoothstep(6.,8.,length(vec2(split,.79*(ridge-32.))));
       float k=1.-smoothstep(-2.5,2.5,ridge);
       float lip=1.-smoothstep(1.7,5.,abs(ridge+8.));
       float shadow=1.-smoothstep(1.8,42.,abs(ridge-9.));
       vec2 deck=vec2(-.032,.051)*shoulder*reach;
       vec3 bend=texture(outgoing,UV+deck).rgb;
       float f0=.28*reach*(1.-smoothstep(0.,38.,abs(ridge+27.)));
       vec3 face=mix(bend*(1.-.49*shadow*reach),B+f0,k);
       face=mix(face,tint,lip*reach*.84);
       face=mix(face,mix(B,tint,.4),tooth*reach);
       float teeth=.89*step(0.,split)*step(split,2.6)*step(12.,ridge)*step(ridge,54.);
       face=mix(face,tint,teeth*reach);
       result=vec4(face,1.);return;
   }else if(mode==21){
       // The tape itself opens the gate, starting below the roller.
       // First the perforated stock crosses, then the two halves part.
       float u=xy.x-.08133*xy.y;
       float d=xy.y+.08133*(xy.x-4.)-669.;
       float e=abs(d);
       float sig=d>0.?1.:-1.;
       float slide=mod(u+1352.*(1.-t),51.)-25.5;
       float ripple=reach*((m-p)*28.+11.*sin(u*.023+.51*ph));
       float origin=2160.-4881.*t;
       float front=origin-u+.36*max(0.,e-121.);
       float open=719.*pow(max(.0,(t-.38)/.62),1.027);
       float width=164.+open+reach*(43.*sig+ripple);
       float flange=e-width;
       float edge=max(flange,front);
       float blend=1.-smoothstep(-1.6,1.9,edge);
       float rail=1.-smoothstep(1.,3.7,abs(flange+3.));
       float hole=1.-smoothstep(6.5,8.5,length(vec2(.72*slide,flange+18.)));
       float cap=1.-smoothstep(1.,3.,abs(front));
       float shadow=reach*(1.-smoothstep(1.,27.,abs(edge)));
       vec3 a=A*(1.-.42*shadow);
       vec3 b=B;
       float trace=reach*(1.-smoothstep(9.,133.,abs(flange-54.)));
       a=mix(a,texture(outgoing,UV+vec2(trace*(-.079),trace*.024)).rgb,trace);
       float alpha=mix(blend*smoothstep(.004,.058,t),1.,smoothstep(.951,1.,t));
       vec3 gate=mix(a,b,alpha);
       gate=mix(gate,tint,reach*max(.84*rail*step(front,0.),cap*step(flange,0.)));
       gate=mix(gate,A,hole*reach*step(front,0.));
       result=vec4(gate,1.);return;
   }else if(mode==22){
       // The missing bird leaves the return address travelling towards the
       // wax. The precise contour precedes lower frequency displaced blocks.
       vec2 ray=vec2(.921,-.389);
       vec2 q=xy-vec2(973.,553.);
       float k=dot(q,ray),j=dot(q,vec2(-ray.y,ray.x));
       float leaf=abs(j+.04*k)-.196*k-182.;
       float feather=mod(j+2301.,37.);
       float wing=225.*exp(-abs(leaf+52.)*.007);
       f=k+(0.5-t)*3341.+reach*(.51*leaf-wing+27.*(m-p)+mod(floor((j+2270.)/37.),4.)*14.);
       gleam=(1.-smoothstep(.91,2.73,abs(f+13.)))*.86;
       float v=.071*reach*(1.-smoothstep(8.,194.,abs(f-17.)));
       vec2 o=ray*vec2(1.,-1.)*v;
       A.gb=mix(A.gb,texture(outgoing,UV+o).gb,.869);
       A.r=mix(A.r,texture(outgoing,UV-o*.44).r,.692);
       f-=reach*step(feather,6.)*42.;
   }else if(mode==23){
       // Flame tongue. The lens is exposed in advance through a narrow
       // summit. Independent combs at the lip stand for different wicks.
       float x=xy.x;
       float c=sin(x*.012+3.3*t)+.37*sin(x*.037-2.7*t);
       float flame=159.*c+69.*sin(.026*x+.8)+76.*h(floor(x/7.33));
       float pupil=-236.*exp(-pow(abs(x-1361.)/223.,2.));
       // Heat climbs from the dark lower bank, in the same direction as
       // the head entering above it. Pupil guides a single taller lick.
       float s=(1080.-xy.y+151.-1431.*t)+reach*(.84*flame+pupil+78.*(p-m));
       float edge=1.-smoothstep(1.,76.,abs(s+11.));
       vec2 du=vec2(.006*c,-.069*reach)*edge;
       vec3 mainFlame=texture(outgoing,UV+du).rgb;
       A=mix(A,mainFlame,.77*edge*reach);
       float mist=1.-smoothstep(5.,87.,abs(s-96.));
       B.b=mix(B.b,texture(incoming,UV-du*1.4).b,.57*mist);
       f=s;
       gleam=(1.-smoothstep(1.1,4.,abs(f-6.)))*.69;
   }else if(mode==24){
       // Crystal cleavage - mirrored facets, real outgoing image, only a
       // single moving blue fringe. It leaves the telescope rack alone.
       vec2 q=xy-vec2(1030.,515.);
       float x=q.x-.396*q.y;
       float y=q.y+.396*q.x;
       float side=y<43.?1.:-1.;
       float edge=x-(t-.5)*2966.+reach*(126.*side-abs(y)*.23+35.*(m-p));
       float lip=1.-smoothstep(0.,184.,abs(edge));
       float stripe=reach*lip*lip;
       vec2 d=vec2(.058*side,.041)*stripe;
       vec3 ca=texture(outgoing,UV-d).rgb;
       vec3 cb=texture(incoming,UV+d*.44).rgb;
       A=mix(A,vec3(ca.r,ca.g,texture(outgoing,UV+.76*d).b),stripe*.8);
       B=mix(B,vec3(texture(incoming,UV-.46*d).r,cb.gb),stripe*.844);
       f=edge;
       gleam=(1.-smoothstep(1.,3.2,abs(f+11.)))+.41*(1.-smoothstep(.74,2.,abs(f+26.)));
   }else if(mode==25){
       // The moth gives way at the trailing edge, in only one direction.
       // Shift the fine veins along the ink ray; the label stays neutral.
       vec2 u=xy-vec2(841.,493.);
       float rib=u.x-.37*u.y;
       float j=mod(u.y+.22*u.x,64.)-32.;
       float edge=rib+(t-.50)*3075.+reach*(j*1.45+36.*(m-p));
       vec2 v=vec2(.024,.006)*reach*(1.-smoothstep(27.,206.,abs(edge-36.)));
       A.r=texture(outgoing,UV+v).r;
       // Only cross the veins. Give the line of type a quiet side.
       float safe=1.-smoothstep(1134.,1276.,xy.x);
       B.b=texture(incoming,UV-v*safe).b;
       // This edge runs right to left. The gate takes NEGATIVE distance
       // as incoming. Otherwise the old address returns for 4 frames.
       f=-edge;gleam=.63*(1.-smoothstep(1.,3.4,abs(f)));
   }else if(mode==26){
       // Foil opens between two frost planes. Ice scratches ring the
       // exposed edge. Only the thin seam refracts.
       vec2 r=xy-leading.xy;
       float shard=max(.81*abs(.81*r.x+.43*r.y),1.16*abs(r.y-.31*r.x));
       float d=shard+58.*(m-p)*reach+107.-t*1477.;
       vec2 dxy=vec2(.029,.033)*reach*(1.-smoothstep(4.,111.,abs(d)));
       A.b=texture(outgoing,UV+dxy).b;B.r=texture(incoming,UV-dxy).r;
       f=d;gleam=.81*(1.-smoothstep(1.3,4.,abs(f-17.)));
   }else if(mode==6 || mode==7) {
      bool rollfilm=mode==7;
      float size=rollfilm?1080.:1920.;
      float border=rollfilm?30.:9.;
      float hfilm=border/size;
      float q=(rollfilm?1.-UV.y:UV.x)+t*(1.+hfilm);
      float z=q>=1.+hfilm?q-1.-hfilm:q;
      vec2 wUV=rollfilm?vec2(UV.x,1.-z):vec2(z,UV.y);
      vec3 ink=q<1.?texture(outgoing,wUV).rgb:texture(incoming,wUV).rgb;
      if (q>=1. && q<1.+hfilm) {
         float k=(q-1.)/hfilm;
         ink=mix(vec3(.025,.026,.054),tint,
                 (1.-smoothstep(.02,.062,abs(k-.25)))+(1.-smoothstep(.02,.062,abs(k-.75))));
         if (rollfilm && fract(UV.x*45.)<.56 && abs(.5-k)<.131) ink=tint;
      }
      result=vec4(ink,1.);return;
   }else if(mode==8) {
      // The new page hinges on a travelling vertical axis. Ray / rotating
      // plane intersection, shaded back, thin bevel, cast shadow on the page.
      vec2 pos=vec2(UV.x,1.-UV.y);
      float xh=1.08-1.16*t;
      float edge=xh+reach*.068*(pos.y-.5);
      float x=pos.x-edge;
      float tilt=1.07*reach;
      float sec=cos(tilt);
      float j=max(.18,sec+sin(tilt)*max(x,0.)*.61);
      float up=(pos.y-.5)*(1.+sin(tilt)*x*.625)+.5;
      vec2 tc=vec2(edge+x/j,1.-up);
      vec3 roll=texture(incoming,clamp(tc,0.,1.)).rgb;
      float frame=min(min(tc.x,1.-tc.x),min(tc.y,1.-tc.y));
      roll=mix(mix(tint,vec3(.021,.019,.041),.82),roll,smoothstep(-.001,.001,frame));
      roll=roll*(1.-.21*reach)+.155*reach*exp(-18.*abs(x));
      vec3 under=A*(1.-.46*reach*exp(-17.*abs(x)));
      vec3 face=mix(under,roll,smoothstep(-.0006,.0006,x));
      face=mix(face,tint,reach*(1.-smoothstep(.0004,.0023,abs(x))));
      result=vec4(face,1.);return;
   }else if(mode==9) {
      vec2 pos=xy-vec2(960.,540.);
      vec2 aa=pos-vec2(290.-488.*t,141.);
      vec2 bb=pos+vec2(-379.+640.*t,129.);
      float ga=cos(length(aa)*.067-14.*t);
      float gb=cos(length(bb)*.059+22.*t);
      f=length(pos)*.37+(ga+gb)*94.+201.-t*856.+41.*reach*(m-p);
      gleam=(1.-smoothstep(1.25,9.,abs(f+6.)))*.7;
   }else if(mode==10) {
      float k=xy.x+.41*(xy.y-533.);
      float tooth=1.-abs(fract(k/151.)-.5)*2.;
      float below=xy.y>540.?1.:-1.;
      f=562.-abs(xy.y-540.)-t*605.+reach*(153.*tooth+25.*sin(xy.x*.006));
      gleam=(1.-smoothstep(1.,5.,abs(f-3.)));
      B=texture(incoming,UV+vec2(0.,reach*below*.061)).rgb;
   }else if(mode==11) {
      // A swept slat reveals the second exposure in the first's lines.
      float x=dot(xy-vec2(960.,540.),n);
      float j=floor((b+2411.)/166.);
      float amt=.65+.32*cos(j*.68);
      float w=x+(t-.5)*2816.+reach*(amt-.5)*459.;
      f=-w+reach*85.*(m-.5);
      gleam=(1.-smoothstep(2.,8.,abs(f+87.)))*.73;
      vec2 dir=vec2(n.x,-n.y);
      A=texture(outgoing,UV+dir*(.081*t*amt)).rgb;
      B=texture(incoming,UV-dir*(.192*(1.-t)*amt)).rgb;
   }else if(mode==12) {
      float j=floor(xy.x/7.);
      float edge=xy.y+t*1570.-1314.+reach*(103.*sin(j*.036+ph)+61.*h(j)+87.*(m-p));
      f=-edge; gleam=(1.-smoothstep(.7,2.8,abs(f)));
      A=texture(outgoing,UV+vec2(0.,reach*.093*exp(-abs(f)/108.)*(.5+h(j)))).rgb;
   }else if(mode==13) {
      vec2 q=xy-vec2(960.,540.);
      float u=abs(q.x*.51+q.y*.322);
      f=u+abs(q.y)*.309+164.*reach*(p-m-.18)-t*952.;
      float disperse=reach*.052*exp(-abs(f)/87.);
      vec2 uvp=UV+vec2(disperse,.25*disperse);
      vec2 uvm=UV-vec2(disperse,.25*disperse);
      A.rb=vec2(texture(outgoing,uvp).r,texture(outgoing,uvm).b);
      B.rb=vec2(texture(incoming,uvm).r,texture(incoming,uvp).b);
      gleam=1.-smoothstep(.5,3.2,abs(f));
   }else if(mode==14) {
      vec2 s=(xy-vec2(960.,540.))*vec2(.61,1.);
      float d1=length(s-vec2(-210.+239.*t,147.));
      float d2=length(s-vec2(317.-356.*t,-195.));
      f=min(d1,d2)-t*1013.+reach*(130.*(m-.5));
      gleam=(1.-smoothstep(.2,3.8,abs(f-17.)))+.6*(1.-smoothstep(.9,2.2,abs(f+7.)));
   }else if(mode==0){
      // Rotating iris cut, perspective compensated for the off-axis pin.
      float phase=ang+ph+.64*t;
      float arcs=cos(mod(phase+.448799, .897598)-.448799);
      f=r*arcs-(t*(1625.+(.45*abs(leading.x-960.))))+reach*17.*(m-.3);
      gleam=1.-smoothstep(1.,5.,abs(f+11.));
   }else if(mode==1){
      // Travel at a bevel. Wet ink leaves a fine seam downstream.
      f=dot(xy-vec2(960.,540.),n)-(t-.5)*2550.;
      float k=.12*sin(.0127*b)+.11*sin(.046*b+ph);
      f+=reach*(157.*(m-p)+84.*k);
      gleam=1.-smoothstep(.5,3.5,abs(f-7.));
   }else if(mode==2){
      // The two 54px shutters do not arrive in the same exposure.
      float k=floor(b/54.);
      float lag=(mod(k,2.)-.5)*266.+(h(k)-.5)*155.;
      f=dot(xy-vec2(960.,540.),n)-(t-.5)*2694.+reach*(lag+125.*(p-.5));
      gleam=(1.-smoothstep(.5,1.8,abs(mod(b,54.)-1.4)))*(1.-smoothstep(9.,496.,abs(f)));
   }else if(mode==3){
      // Cut by density of the ink. Old black type is last to leave.
      f=((1.-m*.69-p*.31)*.77+.15+dot(xy-vec2(960.,540.),n)*.000096-t*1.055)*540.;
      gleam=(1.-smoothstep(.6,4.7,abs(f)))*.4;
   }else if(mode==4){
      f=abs(b+.00009*a*a*sign(b))-t*1201.+reach*(m-.54)*31.;
      gleam=1.-smoothstep(1.,2.6,abs(f+9.));
   }else{
      float k=floor(b/5.5);
      float lag=sin(b*.014+ph)*77.+(h(k)-.5)*82.;
      f=dot(xy-vec2(960.,540.),n)-(t-.5)*2616.+reach*(lag+45.*(m-p));
      gleam=1.-smoothstep(.1,1.4,abs(f));
   }
   float w=1.-smoothstep(-fade-.5,fade+.5,f);
   w*=smoothstep(.0,.028,t);w=mix(w,1.,smoothstep(.958,.9999,t));
   vec3 pic=mix(A,B,w);
   pic=mix(pic,tint,gleam*reach*.69);
   result=vec4(pic,1.);
}