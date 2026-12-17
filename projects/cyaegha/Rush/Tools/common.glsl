#version 430
#define PI 3.141592653589793
#define TAU 6.283185307179586
uniform float F,mode,amp,accent;
uniform vec2 res;
uniform vec4 params;
float sm(float a,float b,float x){float k=clamp((x-a)/(b-a),0.,1.);return k*k*(3.-2.*k);}
float sq(float a){return a*a;}
float maxc(vec3 c){return max(c.x,max(c.y,c.z));}
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float hash(vec2 p){
 vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
 p3+=dot(p3,p3.yzx+33.33);return fract((p3.x+p3.y)*p3.z);
}
float noise(vec2 p){vec2 q=floor(p),a=fract(p);a=a*a*(3.-2.*a);
 return mix(mix(hash(q),hash(q+vec2(1,0)),a.x),mix(hash(q+vec2(0,1)),hash(q+1.),a.x),a.y);}
vec3 ecru=vec3(1.,.917,.829),peach=vec3(1.,.415,.414),rose=vec3(.93,.055,.129),mud=vec3(.032,.021,.062),mint=vec3(.234,.956,.856),ice=vec3(.68,.88,1.),cyan=vec3(.04,.69,1.),ink=vec3(.014,.013,.042);
vec2 pt(vec2 uv){return (uv-.5)*vec2(16./9.,1.);}
vec2 uvOf(vec2 p){return p*vec2(9./16.,1.)+.5;}
vec3 shoulder(vec3 x){
 x=max(x,0.);vec3 d=max(x-.72,0.);
 return min(x,vec3(.72))+.28*d/(d+.28);
}
