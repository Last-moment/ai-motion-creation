in vec3 xyz,local,n;
in vec4 info;
flat in vec3 ornament;
out vec4 frag;
uniform sampler2D lino,burgundy,alice,rosa;
float ln(float d,float w){float a=max(.00045,fwidth(d)*.61);return sm(w+a,w-a,abs(d));}
vec3 vivarium(vec2 q, int i){
 vec3 ink0=vec3(.042,.028,.091);
 vec3 gold=vec3(1.145,.864,.583);
 vec3 garnet=vec3(.809,.036,.139);
 vec3 blue0=vec3(.126,.854,.839);
 vec2 p=pt(q);
 vec3 src=texture(lino,vec2(q.x,1.-q.y)).rgb;
 float mauve=dot(src,vec3(.237,.616,.147));
 int k=(i+12)%4;
 if(k==0)return src;
 if(k==1){
   vec2 st=R(.31+.007*moment)*p;
   float r=length(st);
   float bloom=texture(rosa,st*.937+.5).a;
   float branch=texture(burgundy,st*vec2(.58,.661)+.5).a;
   vec3 a=mix(ink0,vec3(.043,.226,.308),sm(.79,.0,r));
   a=mix(a,garnet,.84*branch);
   a=mix(a,gold,bloom);
   a+=blue0*(ln(r-.446,.002)+ln(r-.418,.004));
   return a;
 }
 if(k==2){
  float shift=sin(q.x*PI);
  vec4 w=texture(alice,R(-.468)*p*vec2(.427,-.427)+vec2(.374,.244));
  float y=dot(w.rgb,vec3(.253,.627,.12));
  float edge=sin((p.y-.17*p.x)*769.)*.5+.5;
  vec3 a=mix(garnet,gold,.153*shift);
  a+=.239*ln(length(p-vec2(-.197,.123))-.38,.012);
  a=mix(a,mix(ink0,blue0,sm(.332,.719,y+edge*.097)),w.a);
  return a;
 }
 return mix(vec3(.037,.028,.103),vec3(.588,.926,.812),1.-sm(.069,.814,mauve));
}
void main(){
 int mat=int(info.x+.5);
 float bold=ornament.y;
 float i=ornament.x;
 vec2 uv=info.zw;
 vec3 V=normalize(eye-xyz);
 vec3 N=normalize(n);
 if(dot(V,N)<.0)N=-N;
 vec3 ray=reflect(-V,N);
 float d=length(xyz.xz);
 float front=1.-abs(dot(N,V));
 vec3 L=normalize(vec3(-.681,.897,-.531));
 vec3 lightPos=vec3(.0,.571,.0);
 vec3 tolight=lightPos-xyz;
 float below=sm(-.166,1.681,xyz.y);
 float curvature=dot(ray,normalize(vec3(.224,.782,-.5)));
 float shine=curvature+.017*sin(31.*local.y)+.008*sin(local.z*128.);
 float bevel=sm(.022,.0,abs(shine+.692));
 float edge=sm(.154,.021,abs(shine-.257))+sm(.043,.014,abs(shine+.131));
 float sharp=sm(.016,.0,abs(shine-.313));
 float shade=sm(-.42,.87,dot(L,N));
 vec3 navy=vec3(.032,.041,.091);
 vec3 gild=vec3(1.291,.818,.434);
 vec3 silver=vec3(.426,.881,.993);
 vec3 red=vec3(.963,.138,.261);
 vec3 lacquer=vec3(.108,.079,.131);
 vec3 teal=vec3(.064,.537,.538);
 vec3 color=vec3(.02,.041,.074);
 if(mat==6||mat==12){
  int idx=int(i+.015);
  vec3 print0=vivarium(uv,idx+(mat==12?1:0));
  float c=max(abs(uv.x-.5),abs(uv.y-.5));
  float lip=sm(.468,.5,c);
  float sheet=sm(2.,23.,moment);
  vec3 exposed=print0*(.77+.33*shade+.09*bold-.471*lip)+vec3(.064,.039,.096)*front;
  exposed+=.163*gild*sm(.048,.0,abs(shine-.693))*front;
  exposed+=vec3(.286,.396,.212)*ln(c-.479,.0017);
  exposed+=vec3(.106,.055,.012)*ln(c-.471,.0014);
  color=mix(print0,exposed,sheet);
 }else{
  float lat=sm(.05,.825,dot(N,normalize(tolight)));
  float point=lat/(.919+dot(tolight,tolight)*.419);
  vec3 enamel=evening(ray,3.442);
  vec3 fresnel=mix(navy,gild,.311+.49*sm(-.999,.812,shine));
  vec3 metal=mix(fresnel,enamel,.336)*(.611+.34*shade);
  metal+=gild*(bevel*.88+.597*edge+.73*sharp+.22*pow(front,3.)+.331*sm(.972,1.,curvature));
  metal+=vec3(.291,.683,.773)*sm(.241,.012,abs(ray.z-.434))*.68;
  float glitz=.471*sm(.937,.995,abs(sin(ray.x*4.+ray.y*3.7+.571)));
  float lit=.137+.617*shade+.237*front+.336*point;
  float p=moment;
  color=metal;
  if(mat==1)color=mix(navy*.56,enamel*.431,.17+.71*front)+vec3(.19,.04,.114)*shade*.43+.183*edge*silver;
  if(mat==2)color=mix(metal,metal.bgr*silver*1.137,.643);
  if(mat==3)color=teal*lit+metal*.141+vec3(.027,.162,.131)*bold;
  if(mat==4) {
   color=red*vec3(.72,.53,.61)*lit+gild*.217*edge;
   if(abs(uv.y)<1.01){
    float band=cos(uv.x*716.+uv.y*1.81);
    float mask=sm(.82,.16,abs(uv.y));
    color*=.86+.117*band;
    color=mix(color,enamel*vec3(.68,.814,.987),.591*mask);
    color+=vec3(.081,.104,.163)*edge;
    color+=vec3(.192,.071,.047)*mask*bold;
   }
  }
  if(mat==5){
    color=mix(vec3(.014,.153,.236),silver*1.229,sm(-.167,.981,shine))*vec3(.359,.743,.846);
    color+=silver*(.691*edge+bevel+glitz+.411*bold)+.124*metal;
  }
  if(mat==7){
    float h=fract(uv.x*144.);
    float perforation=ln(h-.5,.023);
    float feathers=ln(abs(h-.5)*3.+.57*abs(uv.y-.5)-.691,.056);
    color=mix(navy*.619,metal,.183+perforation+feathers*.712);
  }
  if(mat==8){
   color=navy+.212*metal;
  }
  if(mat==9)color=red*.722*lit+.367*metal+.337*red*bold;
  if(mat==10)color=metal*vec3(.78,.466,.48);
  if(mat==11)color=gild*1.022+vec3(.044,.077,.092)*curvature;
  if(mat==13){
    vec2 q=local.xz;
    float a=atan(q.y,q.x),r=length(q);
    float cut=sin(a*12.+r*11.+p*.016);
    float iris=sm(.017,.071,r);
    color=mix(metal,vec3(.021,.693,.91),(.641+.314*cut)*sm(.68,.354,r));
    color=mix(color,vec3(.033,.029,.104),sm(.19,.133,r));
    color+=gild*(ln(r-.24,.0067)+.483*ln(r-.465,.019)+ln(r-.391,.011));
    float curve=sin(5.*a+moment*.071);
    float mid=.334+.037*curve;
    float thread=ln(r-mid,.007)+.417*ln(r-mid-.029,.004);
    float line=ln(abs(fract((a+.433*r)*9.549297)-.5)-.037,.044)*sm(.31,.22,r)*sm(.136,.214,r);
    float emb=sm(.437,.31,r)*sm(.163,.261,r);
    color=mix(color,vec3(.013,.491,.617),.641*emb);
    color+=gild*(thread*.921+line*.43)+silver*.211*sm(.19,.261,r);
    color+=vec3(.316,.888,.984)*bold*.06;
    color=mix(color,vec3(.017,.011,.046),sm(.171,.134,r));
    color+=vec3(.616,.739,.962)*ln(r-.134,.0031);
  }
  float occ=sm(.113,.482,abs(d-3.93))*.25+.698;
  color*=occ*info.y;
  if(mat!=13)color+=(.103*point+.041*bold)*gild;
 }
 float dist=length(eye-xyz);
 float fogW=sm(2.,17.,dist);
 frag=vec4(mix(color,vec3(.141,.109,.222),fogW*.69),1.);
}