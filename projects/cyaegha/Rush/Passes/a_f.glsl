flat in vec4 obj;
in vec3 world;
in vec3 N;
in vec2 tx;
in float depth;
uniform vec3 eye;
uniform vec4 optic;
uniform vec4 music;
uniform vec3 inks[8];
out vec4 frag;
float pin(float x,float w){
 float fw=clamp(fwidth(x)*.568,.00013,.911);
 return sm(w+fw,w-fw,abs(x))*min(1.,1.36*w/fw);
}
float repeatline(float x,float w){
 float fw=clamp(fwidth(x)*.492,.0001,.491);
 return sm(w+fw,w-fw,abs(fract(x+.5)-.5))*sm(.509,.315,fw);
}
float window(vec2 o){
 o.x=abs(o.x);
 return max(o.x-.236,max(abs(o.y-.41)-.35,o.y-.881+.842*o.x+.6*o.x*o.x));
}
void main(){
 int id=int(obj.x+.5);
 int mat=int(obj.y+.5);
 vec3 tint=inks[mat],black=inks[1],cream=inks[4],light=inks[5],red=inks[2],stroke=inks[3],shade=inks[6],cool=inks[7];
 float f=optic.x,q=music.x;
 float a=obj.z,b=obj.w;
 float u=tx.x,v=tx.y;
 float side=abs(u-.5)*2.;
 vec3 n=normalize(N);
 vec3 V=normalize(eye-world);
 if(dot(V,n)<0.)n=-n;
 float face=clamp(dot(n,V),0.,1.);
 float shade1=.5+.5*dot(n,normalize(vec3(.312,.8,-.44)));
 vec3 c=tint;
 if(id==14){
  vec2 t=vec2(u*3.79,v);vec2 cell=fract(t)-.5;
  float x=abs(abs(cell.x)+abs(cell.y)-.382);
  float d=abs(.63*u-.137);
  float edge=pin(x,.011);
  c=mix(black,shade,.524*sm(.72,.13,u));
  c=mix(c,red,.387*sm(.272,.207,u));
  c=mix(c,stroke,.537*edge+.59*pin(d,.006)+.46*pin(d-.013,.001));
  c=mix(c,cream,.37*pin(abs(v-.5)-.488,.007));
  c=mix(c,inks[0],sm(18.,135.,depth));
 }else if(id==15){
  vec2 p=vec2(u-.5,(v-.371)*2.91);float a1=atan(p.y,p.x);
  float w=length(p)-.197-.044*cos(5.*a1);
  c=mix(tint,shade,.153+.327*sin(v*5.+f*.18));
  c=mix(c,cream,.812*max(max(pin(w,.013),pin(w-.078,.006)),pin(side-.872,.035)));
  c=mix(c,cream,.383*pin(length(p)-.067,.034));
 }else if(id==16){
  c=mix(tint,cream,.261*step(.49,u));
 }else if(id<6){
  vec3 k=mix(black,tint,.184+.754*shade1);
  float hatch=repeatline(5.45*(world.y-.47*world.z),.055);
  c=mix(k,red,.251*shade1);
  if(id==0){
   float edge=pin(side-.978,.021);
   vec2 plant=vec2((u-.5)*3.+.5,v*8.77+.681);
   vec2 cell=fract(plant)-vec2(.5,0.);
   float lancet=window(cell);
   float w=sm(.009,-.009,lancet);
   float hit=step(.53,hash(vec2(floor(plant)+a)));
   float fen=sm(.38,.091,fwidth(plant.x))*sm(.417,.072,fwidth(plant.y));
   float brace=pin(side-.948,.021)+pin(side-.871,.009);
   float ridge=repeatline(plant.y+.041,.021);
   c=mix(c,black,.637*w*fen);
   c=mix(c,mix(stroke,cream,.73*hit),w*fen*(.43+.478*hit));
   c=mix(c,stroke,.56*pin(lancet-.029,.012)*fen);
   c=mix(c,black,hatch*.194);
   c=mix(c,cream,min(1.,.223*brace+.092*ridge+.679*edge));
  }else if(id==1){
   float str=repeatline(v*9.+.13*side,.042)+repeatline(u*4.,.018);
   c=mix(c,shade,.32*step(.63,a));
   c=mix(c,cream,.318*str+.536*pin(side-.982,.013));
   c=mix(c,cream,.63*sm(.97,.997,v));
  }else if(id==2){
   c=mix(black,tint,.547+.398*shade1);
   c=mix(c,cream,.231+.313*q);
  }else if(id==3){
   c=mix(red,stroke,.273*step(.49,u)+.213*shade1);
   c=mix(c,cream,pin(side-.852,.044)*.776);
  }else if(id==4){
   c=mix(c,shade,.211);c=mix(c,cream,.454*pin(side-.947,.042));
  }else{
   float glaze=repeatline(v*128.,.083)*sm(.132,.37,side);
   c=mix(black,shade,.316*step(u,.5));
   c=mix(c,cream,min(1.,.267*glaze+.861*pin(side-.776,.024)+.71*pin(side-.958,.042)));
  }
  float fog=sm(32.,228.,depth);
  c=mix(c,mix(inks[0],cream,.526),fog*.896);
  c+=stroke*.064*exp(-.0042*depth)*q;
 }else if(id<10){
  // Staggered routed lines and small panes of light. There is open space between the two facades.
  float k=.5+.5*sin(.147*world.z+.224*f+26.*a);
  float b1=.5+.5*cos(world.z*.53+a*9.91+.1291*f);
  float energy=.91+.192*q;
  vec3 lead=mix(red,stroke,sm(.37,.79,a));
  if(a<.189)lead=mix(cool,light,.547+.28*k);
  if(id==6){
    float edge=pin(side-.94,.029)+pin(side-.771,.026);
    float cond=repeatline(v*19.+.27*u,.029)*sm(.98,.67,side);
    float pulse=sm(.741,.891,sin(v*21.-.17*f+31.*a));
    float run=sm(.53,.84,b1)*sm(.23,.61,k);
    float trace=abs(u-.49+.189*clamp((v-.444)*12.,-1.,1.));
    float bus=pin(trace,.026)+pin(trace-.141,.026)*step(.37,v);
    float socket=sm(.011,.0,length((tx-vec2(.414,.251))*vec2(.129,1.))-.012);
    float stencil=repeatline(u*4.,.041)*step(.25,k);
    c=mix(black,tint,.097);
    c+=lead*(.066+.344*run+.102*pulse+.038*shade1);
    c+=lead*(edge*.493+cond*.426+bus*(.529+1.011*k)+stencil*.493);
    c+=mix(lead,cream,.491)*(bus*(.39+.672*pulse)+socket+.035*run)*energy;
    c+=cream*.217*edge*run;
  }else if(id==7){
    float str=sm(.148,.036,abs(u-.53));
    c=mix(tint,lead,.481)*(.315+.731*k);
    c+=lead*(.192+.49*str+.188*b1);
    if(b>2.3)c*=.34+.38*k;
    else c+=cream*(.044+.28*str)*k;
  }else{
    float d=side+abs(2.*v-1.);
    if(d>1.&&b<2.5)discard;
    c=mix(lead,cream,.179+.557*k);
    c+=cream*.37*pin(d-.76,.061);
  }
  c*=energy;
  c=mix(c,inks[0],sm(29.,252.,depth)*.949);
 }else{
  vec3 D=reflect(-V,n);
  float ray=atan(D.z,D.x);
  float h=f-432.;
  float E=pow(max(.0,1.-face),2.776);
  float skylight=sm(-.56,.766,D.y);
  float horizon=sm(.12,.053,abs(D.y+.239*sin(4.632*ray+h*.023)));
  float stripe=sin(4.8*ray+.013*h+.922*D.y);
  float narrow=abs(D.y-.653*cos(2.693*ray+.033*h));
  float softbox=sm(.78,.827,stripe)*sm(-.73,.079,D.y);
  float mirrored=sm(.226,.169,narrow)+.17*sm(.332,.024,narrow);
  float dark=sm(-.286,-.326,D.y-.241*sin(ray*6.74+h*.018));
  float hot=sm(.947,.978,dot(D,normalize(vec3(-.58,.46*sin(h*.061)+.13,.67))));
  vec3 env=mix(black,cool,.094+.78*skylight);
  env=mix(env,shade,.618*dark);
  env=mix(env,stroke,.547*horizon);
  env=mix(env,cream,.84*softbox);
  env+=mix(cream,light,.47)*mirrored*.664;
  env+=cream*hot*.818;
  vec3 enamel=mix(vec3(.513),tint,.643);
  c=env*(.163+.724*enamel)+tint*(.063+.148*shade1);
  if(id==10){
   float stripe0=pin(side-.842,.011)+pin(side-.94,.024);
   float row=repeatline(v*160.,.067)*sm(.282,.38,side);
   float lid=pin(side-.204-.128*cos(91.47*v),.011);
   float lace=repeatline(v*56.+.32*cos(6.2832*u),.053);
   float loop=abs(fract(v*32.)-.5)*2.;
   float z=side*.69+loop;
   float edge=pin(z-.376,.016);
   if(mat==1 && z<.32)discard;
   c=mix(c,tint*vec3(.38,.33,.43),.29*step(.517,side));
   c=mix(c,cream,min(1.,.61*stripe0+.313*row+.573*lid+.349*edge+.069*lace));
   c+=light*.192*pin(side-.684,.014);
   c+=cream*.134*sm(.971,.999,side);
  }else if(id==11){
   c=mix(env,cream,.13+.153*q);
  }else if(id==12){
   c=mix(tint,env,.574)+tint*.12;
  }else{
   c=mix(light,env,.56)+cream*.114;
  }
  c=mix(c,cream,.346*E);
  c=mix(c,inks[0],.943*sm(19.,87.,depth));
 }
 frag=vec4(c,1.);
}