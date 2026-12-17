uniform mat3 view,lightFrame;
uniform vec3 eye,sun,pivot,heart;
uniform vec4 lens;
uniform float pulse,spill,dusk,extent;
uniform sampler2D sky;
const vec3 antique=vec3(.993,.676,.319);
const vec3 bright=vec3(1.29,.998,.683);
const vec3 cobalt=vec3(.033,.067,.166);
const vec3 malachite=vec3(.016,.337,.364);
const vec3 carmine=vec3(.751,.077,.138);
const vec3 hemlock=vec3(.027,.023,.076);
float sat(float x){return clamp(x,0.,1.);}
vec2 polarUV(vec3 d){return vec2(.5+atan(d.x,d.z)/TAU,.5+asin(clamp(d.y,-1.,1.))/PI);}
vec3 atlas(vec3 d,float s){
 return textureLod(sky,polarUV(d),s).rgb;
}
vec3 silver(vec3 d){
 float gap=max(.0,dot(d,sun));
 float warm=pow(gap,8.);
 float v=d.y;
 vec3 glow=mix(vec3(.472,.341,.432),vec3(.969,.611,.461),warm);
 vec3 tint=mix(vec3(.141,.179,.322),glow,sm(-.67,.032,v));
 vec3 c=mix(tint,vec3(.205,.291,.511),sm(.071,.514,v));
 c=mix(c,cobalt,sm(.437,.977,v));
 return c+bright*(.251*pow(gap,27.)+.244*pow(gap,148.));
}
float band(float x,float b,float w){return sm(w,w*.33,abs(x-b));}
vec3 env(vec3 d){
 float e=d.y+.043*sin(7.4*d.x+3.8*d.z);
 float t=pow(max(dot(sun,d),0.),17.);
 vec3 c=atlas(d,3.46);
 c=mix(c,vec3(.018,.034,.091),.69*sm(.04,-.43,e));
 c+=vec3(.943,.558,.312)*band(e,-.239,.037);
 c+=vec3(.747,.493,.382)*band(e,.189,.038);
 c+=vec3(.967,.849,.527)*band(e,.704,.079);
 c*=1.-.74*band(e,.038,.024);
 c*=1.-.53*band(d.x+sin(d.y*4.83)*.119,-.56,.104);
 c+=vec3(.067,.379,.432)*band(d.z+.118*d.y,.561,.113);
 return c+bright*t*.413;
}

// At the aperture, forward scatter falls away as the shutters separate.
vec3 aperture(vec3 c, vec2 screen) {
 if(F<11.){
  vec2 p=pt(screen);
  float m=sm(9.,1.,F);
  float t=exp(-sq(p.x*1.327));
  vec3 veil=mix(vec3(1.07,.49,.236),vec3(2.33,1.331,.62),t);
  float scatter=exp(-sq(p.y/(.053+.023*F)));
  c=mix(c,veil,m*scatter);
 }
 return c;
}
