// Projected daylight across the printed pigment. All landmarks travel with the animated plate.
in vec2 uv;uniform vec2 jitter;
out vec4 frag;
uniform sampler2D tableau,window,horizon;
uniform vec4 expanse;
uniform vec4 exposure;
uniform vec4 prism;
uniform vec4 sun;
float rim(float value,float w,float k){
 return (1.-sm(w-k,w+k,abs(value)))*min(1.,w/k);
}
void main(){
 vec2 p=pt(uv)-jitter;
 vec2 raw=(R(-expanse.w)*p);
 vec2 tc=expanse.xy+raw*vec2(1.,-1.72727273)/expanse.z;
 
 float z=exposure.y;
 vec3 picture=textureLod(tableau,tc,exposure.w).rgb;
 float luma=dot(picture,vec3(.256,.633,.111));
 vec3 c=mix(vec3(luma),picture,1.152);
 c=(c-.47)*(1.04+exposure.z*.086)+.47;
 vec2 q=(tc-vec2(.483,.387))*vec2(1.,.579);
 float d=length(q);
 float a=atan(q.y,q.x);
 // Anisotropic colour travels with the gesture, bounded by the highlights in the source.
 float glint=dot(q,vec2(.751,.666));
 float sheen=exp(-sq((glint-sun.x)*22.8));
 float foil=sm(.405,.932,luma)*sheen;
 c+=foil*sun.y*vec3(.25,.207,.153);
 c+=vec3(.008,.002,.035)*(1.-luma);
 c*=exposure.x;
 vec3 bl=mix(vec3(.313,.271,.696),vec3(.987,.758,.812),.58+.422*sin(3.061*a));
 c+=.08*bl*sm(.64,.09,luma);
 float periphery=sm(.064,.194,d-.011*sin(5.*a+prism.z));
 if(z>.001){
  float strength=prism.x;
  vec2 delta=q*vec2(1.,1.72727273);
  float k=hash(gl_FragCoord.xy);
  vec3 rays=vec3(0.);
  for(int i=0;i<17;i++){
    float s=(float(i)+k)/17.;
    vec2 v=tc-delta*s*strength;
    vec3 b=textureLod(tableau,v,.21+s).rgb;
    b=max(b-vec3(.663,.64,.585),vec3(0.));
    rays+=b*mix(vec3(.954,.581,.832),vec3(.319,.847,1.124),s);
  }
  c+=rays*(z*.274)*sm(.003,.113,d);
  c+=z*(vec3(.71,1.,1.03)*.27*exp(-sq(d*14.))+vec3(.6,.829,.977)*.094*exp(-sq(glint*32.)));
 }
 // Embossed pattern projected by a window, leaving the principal planes of the face clear.
 vec2 slide=vec2(.5,.5)+R(.7+prism.z)*q*vec2(1.117,1.84);
 float g=textureLod(window,slide,1.24).a*(1.-sm(.375,.488,max(abs(slide.x-.5),abs(slide.y-.5))));
 c=mix(c,c*vec3(.771,.721,.906),g*periphery*prism.w*.532);
 c+=vec3(.183,.119,.291)*periphery*prism.y*(.321+.732*sheen);
 float edge=sm(.089,.481,length(p*vec2(.688,.977)));
 float tick=sm(.08,.26,d)*exp(-sq((dot(q,vec2(.632,-.775))-sun.x)*13.6));
 c+=vec3(.129,.201,.272)*tick*sun.y*sm(.135,.713,luma);
 float fine=sm(.21,.58,d)*.16*edge*sun.z;
 c=mix(c,vec3(.424,.454,.751),fine);
 if(sun.w<.999){
  vec2 ss=(R(-.151-.117*sun.w)*vec2(p.x+.029,p.y-.047))*vec2(.5625,-1.)/(1.339+.264*sun.w)+.5;
  vec3 cloud=textureLod(horizon,ss,.37+2.84*sun.w).rgb;
  float d=sun.w*1.981-.468-.369*p.x-.239*p.y+.051*noise(7.*p);
  float k=sm(.0,.994,d);
  cloud=mix(cloud,vec3(0.574,.596,.810),.046)+vec3(.024,.021,.044);
  c=mix(cloud,c,k)+vec3(.124,.094,.083)*4.*k*(1.-k);
 }
 frag=vec4(c,1.);
}