uniform vec3 eye,solar,origin;
uniform mat3 view,light;
uniform vec4 lens,notes;
uniform float now;
const vec3 snow=vec3(1.,.981,.942),amber=vec3(1.,.813,.587),brine=vec3(.349,.756,.752);
float power(float x, float n) {return pow(max(0.,x),n);}
float twirl(vec2 p) {
 float r=0.,s=.513;
 for(int i=0;i<5;i++){
  r+=noise(p)*s;s*=.491;
  p=mat2(1.629,1.195,-1.195,1.629)*p+vec2(-13.07,7.921);
 }
 return r;
}
vec3 skyColor(vec3 d){
 float l=max(0.,dot(solar,d));
 vec3 mid=mix(vec3(.851,.936,.997),vec3(.113,.701,.791),sm(.021,.632,d.y));
 mid=mix(mid,vec3(.027,.341,.617),sm(.274,1.,d.y));
 mid=mix(mid,vec3(.447,.565,.848),sm(-.067,-.781,d.y));
 mid+=vec3(1.,.81,.619)*(.134*exp(-sq(d.y*7.31))+.412*power(l,6.)+.76*power(l,32.));
 return mid;
}
