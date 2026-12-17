// Three-channel ink plates under a raking light. Red is foil, green is the spot and blue is the key.
in vec2 st;
in vec3 normal;
in float depth;
out vec4 result;
uniform sampler2D atlas,photo,etch;
uniform vec4 position;
uniform vec4 sight;   // image centre, relative width, roll
uniform vec4 reg;     // translation, response, retouch
uniform vec4 process; // offset X Y, reveal sweep, edge relief
uniform vec4 form;    // paper 0, botanical 1, shadow 2, reverse 3 / opacity / shine / grime
uniform vec3 paper,deep,spot,light;
float paperNoise(vec2 p) {
 float a=noise(83.*p+411.3);
 float b=noise(527.*p);
 return .47*(a-.5)+.53*(b-.5);
}
vec4 readPhoto(vec2 q){
 vec4 raw=texture(photo,q);
 return raw*sm(.501,.499,max(abs(q.x-.5),abs(q.y-.5)));
}
float printline(vec2 c,float level){
 float angle=.654;
 vec2 z=R(angle)*(c*155.);
 float width=clamp(.56*length(fwidth(z)),.06,.316);
 float r=length(fract(z)-.5);
 float halftone=sm(width,-width,r-.644*sqrt(level));
 float t=mix(level,halftone,.79*sm(.008,.301,level)*sm(1.,.69,level));
 float vein=(.5+.5*sin((c.x*.76+c.y*1.23)*1611.));
 return mix(t,sq(level)*(.82+.332*vein),.177);
}
void main(){
 vec4 pigment=texture(atlas,st);
 float cov=pigment.a*form.y;
 if(cov<.0005)discard;
 vec2 q=(st-.5)*vec2(position.z/position.w,1.);
 vec2 p=pt(gl_FragCoord.xy/res);
 if(form.x>1.5&&form.x<2.5){
  result=vec4(vec3(.023,.012,.042)*cov,cov);return;
 }
 vec3 shade=pigment.rgb/max(.001,pigment.a);
 vec3 n=normalize(normal);
 float lumaN=.53*n.x-.31*n.y+.411*n.z;
 float rise=.902+min(.163,max(-.417,.302*(lumaN-.23)));
 float shine=dot(n,vec3(.72,.364,.041))+.926*q.x-.603*q.y-.49*form.z;
 float gleam=exp(-sq(shine*6.5));
 float i=clamp(.526+.47*sin(2.41*shine+q.x*.3),0.,1.);
 float coarse=paperNoise(q);
 float ridge=(.83+.22*sin(17.8*shine+4.*coarse));
 vec3 brass=mix(vec3(.516,.252,.178),vec3(1.237,.962,.636),i)*ridge+vec3(1.,1.,.936)*(gleam*.83);
 vec3 art=paper;
 float edge=max(abs(q.x)*1.4,abs(q.y));
 float face=sm(.524,.489,edge);
 if(form.x<.5||form.x>2.5){
  vec2 spiral=R(form.z*.145)*q*.98+.5;
  vec4 graphic=texture(etch,spiral);
  float line=graphic.r*sm(.499,.482,max(abs(spiral.x-.5),abs(spiral.y-.5)));
  art*=.89+.096*sin(q.x+1.2*q.y+.6);
  art=mix(art,brass,.37*line);
  if(form.x<.5){
   vec2 tc=sight.xy+R(sight.w)*(q-reg.xy)/sight.z;
   vec4 raw=readPhoto(tc);
   vec3 src=raw.rgb/max(raw.a,.003);
   vec4 bleed=readPhoto(tc+R(sight.w)*process.xy/sight.z);
   vec3 second=bleed.rgb/max(bleed.a,.004);
   float L=dot(src,vec3(.253,.618,.129));
   float Lb=dot(second,vec3(.253,.618,.129));
   float darkness=sm(.84,.13,Lb)*bleed.a;
   float touch=sm(.121,.954,L);
   float lit=printline(p,touch);
   // Cobalt and red pass through each other as the upper acetate comes into registration.
   vec3 dotprint=mix(deep,light,lit);
   float flash=sq(sm(.18,0.,abs(q.y+.322*q.x-process.z)));
   art=mix(art,spot,.92*bleed.a);
   vec3 image=mix(dotprint,src*vec3(1.116,1.093,1.024)-.032,reg.w);
   image=mix(image,spot,reg.z*darkness*sm(.273,.884,L));
   image=mix(image,light,.074*flash);
   art=mix(art,image,raw.a);
   float vein=sm(.013,.0,abs(q.y+.322*q.x-process.z));
   art+=brass*.134*vein*darkness;
   float clear=sm(.427,.46,edge)*.915;
   art=mix(art,mix(paper,spot,.054),clear);
  }else if(form.x<3.5){
   vec2 petal=R(-.052*form.z)*q*2.21+.5;
   vec4 bloom=texture(photo,petal);
   bloom*=sm(.502,.498,max(abs(petal.x-.5),abs(petal.y-.5)));
   art=mix(art,deep,.83*bloom.b);
   art=mix(art,spot,.96*bloom.g);
   art=mix(art,brass,bloom.r);
  }
 }
 art=mix(art,deep,shade.b);
 art=mix(art,spot*(.94+.23*gleam),shade.g);
 art=mix(art,brass,shade.r);
 art*=rise*(.95+.059*sm(.33,-.18,q.y))*(.85+.15*abs(n.z));
 art*=1.+form.w*coarse;
 art+=vec3(.968,.852,.643)*(.038*gleam+.017*sq(n.x));
 float glint=sm(.003,.0,abs(shine+.183));
 art+=.18*glint*shade.r;
 result=vec4(cov*art,cov);
}