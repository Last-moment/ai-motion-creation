in vec2 uv;
out vec4 frag;
uniform sampler2D hero;
uniform sampler2D gravure;
uniform sampler2D roseWindow;
uniform sampler2D knots;
uniform vec2 jitter;
uniform vec4 score0;  // age in frames, kick, beat cycle, current
uniform vec4 place;   // hero origin, width, rotation
uniform vec4 reg;     // texture pin & exposure
vec3 soot=vec3(.043,.039,.12);
vec3 lapis=vec3(.066,.14,.23);
vec3 high=vec3(.995,.911,.751);
vec3 pale=vec3(1.,.956,.862);
vec3 lychee=vec3(.937,.086,.256);
vec3 sea=vec3(.24,.962,.803);
vec3 cypress=vec3(.045,.287,.312);
vec3 carmine=vec3(.37,.013,.182);
float gray(vec3 c){return dot(c,vec3(.232,.671,.097));}
float line(float x,float w){
 float r=clamp(fwidth(x)*.527,.00026,.024);
 return sm(w+r,w-r,abs(x))*min(1.,w/(r*.69));
}
float etched(sampler2D sheet,vec2 p){
 vec2 xy=.5+p*vec2(1.,-1.);
 return texture(sheet,xy).a*sm(.5,.499,max(abs(p.x),abs(p.y)));
}
vec2 news(vec2 p,vec2 pin,vec4 a){
 return pin+R(-a.w)*(p-a.xy)*vec2(1.,-1.)/a.z;
}
vec2 global(vec2 coord){
 return place.xy+R(place.w)*((coord-reg.xy)*place.z*vec2(1.,-1.));
}
vec3 dry(vec3 orig,vec2 p,vec2 uvp,vec3 low,vec3 mid,vec3 hi,float crush){
 float l=gray(orig);
 float s=smoothstep(.101,.91,l);
 vec2 off=vec2(.00271,.0);
 vec3 grab=texture(hero,uvp+off).rgb;
 vec3 grab1=texture(hero,uvp+off.yx).rgb;
 float d=(gray(grab)-l)*.913+(gray(grab1)-l)*.333;
 float grain=(hash(floor(uvp*1587.))-.5)*.038;
 float v=clamp((l-.41)*crush+.46-1.072*d+grain,0.,1.);
 vec2 cell=R(.771)*p*(142.);
 float screen=length(fract(cell)-.5);
 float pigment=sm(.063,-.047,screen-(.102+.579*v));
 float brush=.6+.39*cos(1667.*(uvp.y-.552*uvp.x+sin(13.*uvp.x-11.*uvp.y)*.018));
 v=mix(v,pigment,.481*sm(.512,.211,abs(v-.5)));
 v+=.073*(brush-.38);
 vec3 outp=mix(low,mid,sm(.166,.53,v));
 outp=mix(outp,hi,sm(.41,.746,v));
 outp=mix(outp,low,.421*sm(.087,.42,abs(d)));
 return outp;
}
vec3 trueColor(vec3 raw,float x){
 vec3 c=raw*vec3(1.072,1.076,1.03);
 vec3 d=vec3(max(.0,c.r-.27*c.b),c.g-.16*c.b,c.b-.21*c.r);
 return mix(c,vec3(.02,.077,.089)+c*vec3(.277,.331,.382)+vec3(.91,.91,.738)*d,x);
}
float spark(vec2 p,float w){
 p=abs(p/w);
 return sm(1.09,.88,(sqrt(max(.0,p.x))+sqrt(max(.0,p.y)))*.891);
}
float foldLine(vec2 a,float theta){
 return (R(theta)*a).x;
}
void main(){
 vec2 p=pt(uv)-jitter;
 float t=score0.x,k=score0.y,j=score0.w;
 vec2 tip=global(vec2(.412,.167));
 vec2 eye=global(vec2(.719,.268));
 vec2 uvp=news(p,reg.xy,place);
 vec3 raw=texture(hero,uvp).rgb;
 float guard=sm(.5,.496,max(abs(uvp.x-.5),abs(uvp.y-.5)));
 raw*=guard;
 vec3 c;
 vec2 q=p-tip;
 float r=length(q);
 float a=atan(q.y,q.x)+t*.003;
 if(j<72.){
  float amount=sm(19.,42.,t);
  vec3 low=mix(lapis,soot,amount);
  vec3 print1=dry(raw,p,uvp,high,lychee,soot,.954);
  vec3 print2=dry(raw,p,uvp,soot,cypress,pale,1.118);
  float margin=foldLine(p,.322-.0023*t)-.923+.031*t;
  float rim=sm(1.0,.979,abs(margin)*.98);
  float f=sm(.001,-.001,margin);
  vec3 crude=mix(print2,print1,f);
  // Gate the white and deep indigo plates independently along the moving edge.
  float arc=etched(roseWindow,R(-.91+.011*t)*q/(1.11+.0045*t));
  float lace=etched(gravure,R(.11+.008*t)*q/(1.611-.0012*t));
  float paper=noise(uvp*142.);
  float washer=sm(.247,.49,r);
  float stars=line(sin(53.*a+r*.372),.072)*sm(.281,.581,r);
  vec3 opposite=mix(high,carmine,f);
  c=mix(crude,opposite,clamp(.271*washer*lace+.067*stars+.258*arc,.0,.38));
  c+=(paper-.47)*.025;
  float streak=sm(.158,.04,abs(margin));
  c=mix(c,trueColor(raw,.077),streak*.943);
  c=mix(c,mix(lychee,sea,f),max(line(margin-.099,.0021),line(margin+.087,.0017)));
  // A narrow band of silver foil opens around the fingertips.
  float h=.004+.715*sm(.0,13.,t);
  float slit=(R(.131*sm(.0,13.,t))*p).y;
  vec3 ground=mix(soot,cypress,.45*sm(.54,.0,abs(slit)));
  ground+=.327*high*etched(roseWindow,R(.28+.01*t)*p/.958);
  c=mix(ground,c,sm(h+.001,h-.001,abs(slit)));
  c+=.947*line(abs(slit)-h,.0035)*pale;
  float gleam=sm(1.,18.,t)*sm(65.,54.,t);
  float seed=etched(knots,R(-.69-.017*t)*(q-vec2(.047,.039))/(.116+.00077*t));
  c=mix(c,mix(lychee,sea,sm(26.,48.,t)),seed*.97*gleam);
  c+=mix(sea,high,.736)*spark(q-vec2(.046,.042),.023+.007*k)*.936*gleam;
  // Capture the eye in a second, much wider exposure.
  if(t>32.){
   float pull=sm(32.,49.,t);
   float axis=foldLine(p,-.196+.0021*t);
   float offset=1.094-.831*pull-.318*sm(51.,72.,t);
   float d=axis-offset;
   vec2 other=news(p,vec2(.719,.268),vec4(.573-.341*sm(41.,74.,t),.082,4.416-.018*t,.059-.0035*t));
   vec3 otherRaw=texture(hero,other).rgb;
   vec3 otherC=dry(otherRaw,p,other,carmine,lychee,high,1.261);
   otherC=mix(otherC,trueColor(otherRaw,.573),.443);
   c=mix(c,otherC,sm(0.,.002,d));
   c=mix(c,high,max(line(d,.004),line(d+.013,.0011)));
   c+=sea*line(d+.053,.002);
  }
 }else{
  float h=t-72.;
  float progress=sm(0.,70.,h);
  vec3 outline=dry(raw,p,uvp,soot,cypress,high,1.24);
  vec3 original=mix(trueColor(raw,.163),raw,.31);
  c=mix(outline,original,.37+.53*sm(-2.,37.,h));
  vec2 center=p-eye;
  float radius=length(center);
  float seal=etched(gravure,R(-.045-.007*h)*center/(.926+.014*h+.008*max(0.,h-49.)));
  c+=seal*mix(sea,high,.35)*(.081+.188*sm(41.,71.,h));
  // Two hinged exposures, cut from the same animation, travel in opposite directions.
  if(h<43.){
   vec2 axes=R(-.189+.092*progress)*p;
   float axis=axes.x;
   float x1=.237+.12*sm(.0,13.,h)+.612*sm(19.,43.,h);
   float d=abs(axis)-x1;
   float sign0=sign(axis);
   vec2 pin=sign0<.0?vec2(.31,.224):vec2(.823,.634);
   vec2 detail=news(p,pin,vec4(sign0*(x1+.231),.081-.003*h,2.415+.0167*h,-.131+.002*h));
   vec3 dye=texture(hero,detail).rgb;
   vec3 pos=sign0<.0?dry(dye,p,detail,high,lychee,soot,1.39):dry(dye,p,detail,soot,sea,high,1.094);
   c=mix(c,pos,sm(.004,.006,d));
   c=mix(c,soot,line(d,.007));
   c=mix(c,high,max(line(d-.010,.0019),line(d+.015,.00095)));
   c=mix(c,lychee,line(d+.038,.0018));
  }
  float flare=sm(23.,55.,h);
  float yd=abs(center.y-.191*center.x);
  float shimmer=(.225+.671*k)*exp(-4.69*abs(center.x))*sm(.007,.0004,yd);
  c+=sea*(shimmer+.19*exp(-58.*yd-5.*abs(center.x)))*flare;
  c+=sea*exp(-13.*radius)*flare*.417;
  float halo=line(length(center)-(.17+.008*(h-46.)),.00077);
  c+=high*halo*sm(44.,58.,h)*.498;
  float t2=sm(48.,73.,h);
  c+=sea*t2*(.399+.173*k)*spark(R(-.188)*center,.027+.106*t2);
  c+=vec3(.71,1.,.99)*.811*sm(66.,73.,h)*exp(-radius*3.1);
 }
 frag=vec4(c,1.);
}
