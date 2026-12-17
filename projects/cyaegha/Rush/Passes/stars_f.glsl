uniform vec2 kinds;
uniform vec4 season;
uniform vec4 moon;
uniform vec3 eye;
in vec3 axis;
in vec3 w;
in vec4 coord;
flat in vec4 attribute0;
out vec4 frag;
float stripe(float d,float width){
 float df=clamp(fwidth(d)*.637,.00013,.531);
 return sm(width+df,width-df,abs(d))*min(1.,1.19*width/df);
}
float pins(float d,float width){
 float df=clamp(fwidth(d)*.563,.00013,.5);
 float z=abs(fract(d+.5)-.5);
 return sm(width+df,width-df,z)*sm(.53,.191,df);
}
void main(){
 int id=int(kinds.x);
 float h=season.x,hit=season.y;
 float v=coord.x,s=coord.y,z=coord.z,d=coord.w;
 float a=attribute0.x,b=attribute0.y,k=attribute0.z,slice=attribute0.w;
 float e=sm(.0,.29,d)*sm(87.,24.,d);
 if(e<.001)discard;
 float phase=sm(26.,82.,h);
 float late=sm(82.,136.,h);
 vec3 core=mix(vec3(.216,.996,.838),vec3(.929,.116,.377),phase);
 vec3 rim=mix(vec3(.891,.847,.688),vec3(.976,.684,.323),phase);
 core=mix(core,vec3(.289,.927,1.),late);
 rim=mix(rim,vec3(.871,.667,.968),late);
 vec3 milk=vec3(.921,.978,1.);
 vec3 sky=vec3(.022,.024,.101);
 vec3 glint=mix(core,rim,sm(.273,.937,b));
 vec3 V=normalize(eye-w);
 vec3 N=normalize(axis);
 if(dot(N,V)<0.)N=-N;
 vec3 ref=reflect(-V,N);
 float shininess=max(0.,dot(N,V));
 float side=abs(s);
 vec3 c;
 if(id<=1){
  if(id==1&&v>.888){ if(side>1.-sm(.91,1.,v))discard; }
  if(id==0){
   // Alternating leaves on a broken meridian.
   float sound=fract(6.*v+.891*b);
   float tip=abs(2.*sound-1.);
   if(slice<.5){
    float head=abs(s+.24*tip);
    if(tip>.928||max(.0,tip-.572)*1.438+head>.986)discard;
   }else if(slice<1.5 && fract(7.*v+.11*a)<.145)discard;
  }
  float r=atan(ref.z,ref.x)+.006*h;
  float strip=sin(r*3.+.362*ref.y+.674);
  float beam=sm(.176,.049,abs(ref.y+.411*sin(.037*h+5.*r)));
  float gl=sm(.927,.972,strip)*.787+beam*.864;
  float ring=pow(max(.0,1.-shininess),2.336);
  vec3 env=mix(sky,glint,.136+.146*ref.y);
  env+=glint*(.426*gl+.283*ring+.071*hit);
  env+=milk*(.313*beam+.107*ring);
  c=env;
  if(slice<.5&&id==0){
   float tile=abs(fract(36.*v+.138)-.5)*2.;
   float etch=stripe(side*.896+tile-.671,.029);
   float pins0=pins(246.*v,.080)*sm(.11,.68,side);
   float split=pins(v*36.,.029);
   float trim=stripe(side-.787,.04)+stripe(side-.607,.017);
   if(side*.732+tile<.417)discard;
   c*=.677+.229*step(.0,s);
   c+=glint*(.65*etch+.53*trim+.271*pins0);
   c+=rim*(.617*stripe(side-.946,.013)+split*.379);
   c+=milk*(.089*gl+.35*etch+.441*stripe(side-.711,.009));
  }else if(slice<.5){
   float ribbon=stripe(side-.842,.059);
   float stud=pins(238.*v,.041)*.279;
   float trace=stripe(s-.251*sin(v*91.+3.13*k),.024);
   c+=glint*(.543*ribbon+stud+.542*trace+.097);
   c+=milk*.178*stripe(side-.947,.03);
  }else{
   c+=glint*(.366+.53*step(.2,cos(.028*h+.713*z+32.4*a)));
   c+=milk*.188;
  }
  c=mix(mix(sky,core,.064),c,e);
  c+=core*exp(-h*.119)*.337;
  frag=vec4(c,1.);
 }else if(id==2){
  float fade=sm(.0,.491,v)*sm(1.,.912,v);
  float peak=sm(.644,.991,v);
  float power=(.136+.237*hit+.971*peak)*(.76+.21*cos(12.*v+.13*h));
  c=mix(core,milk,.258+.682*peak);
  if(mod(slice,3.)<.01)c=mix(c,rim,.63);
  float strength=exp(-3.61*side)*.811+exp(-18.3*side)*1.39;
  frag=vec4(c*e*fade*power*strength,0.);
 }else{
  vec2 u=vec2(v*2.-1.,s);
  float rad=length(u);
  float star=exp(-3.67*rad)+.833*sm(.422,.001,rad);
  float sparkle=sm(.124,.001,abs(u.x*u.y)*2.899)*sm(1.,.171,rad);
  float twinkle=.853+.152*sin(.12*h+29.142*a);
  c=mix(glint,milk,.532);
  frag=vec4(e*twinkle*c*(.27+.819*slice)*(star+sparkle*pow(slice,16.)),.0);
 }
}