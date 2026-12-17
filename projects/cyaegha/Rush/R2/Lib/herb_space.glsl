uniform vec3 sun,eye;
uniform mat3 view,light;
uniform vec3 centre;
uniform float radius;
uniform vec4 lens;
uniform vec4 beat; // hit, line, build, paper
uniform sampler2D sky;
const vec3 lacquer=vec3(.406,.062,.118);
const vec3 paper=vec3(1.041,.879,.749);
const vec3 pearl=vec3(.947,.977,1.021);
const vec3 jade=vec3(.287,.867,.799);
const vec3 stripe=vec3(.013,.02,.059);
const vec3 soil=vec3(.024,.04,.111);
vec2 panorama(vec3 d){return vec2(atan(d.x,d.z)/TAU,asin(clamp(d.y,-1.,1.))/PI)+.5;}
vec3 air(vec3 d){
 d.xz=R(.00038*F-.061)*d.xz;
 vec3 c=textureLod(sky,panorama(d),1.11).rgb;
 return c;
}
vec3 lift(vec3 q){return (light*(q-centre))*vec3(1./radius,1./radius,-.0196);}
vec3 mist(vec3 d,float z){
 return mix(air(d),mix(vec3(.506,.307,.462),vec3(.233,.324,.559),sm(.0,.63,d.y)),.397);
}
