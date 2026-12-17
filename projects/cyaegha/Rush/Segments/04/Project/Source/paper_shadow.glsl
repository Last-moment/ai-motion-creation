in vec2 uv;in vec2 xy;
out vec4 frag;
uniform vec4 shade;
void main(){
 vec2 p=abs(uv-.5);
 float d=mix(max(p.x,p.y),length(p),shade.x);
 float a=sm(shade.w+.115,shade.w+.018,d)*.51+.456*sm(shade.w+.026,shade.w-.013,d);
 a*=shade.y;
 vec3 c=vec3(.006,.006,.021)*shade.z;
 frag=vec4(c*a,a);
}