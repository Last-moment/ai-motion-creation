in vec2 uv;out vec4 frag;
uniform float amt;
uniform vec2 jitter;
uniform sampler2D shutters;
void main(){
 vec2 p=pt(uv)-jitter;
 float off=.583*(1.-amt)*(1.-amt);
 float y=abs(p.y)-off;
 vec2 u=uvOf(vec2(p.x,sign(p.y)*max(.0,y)));
 vec3 gate=texture(shutters,u).rgb;
 float a=sm(.021,.023,y);
 a=mix(a,1.,sm(.865,1.,amt));
 frag=vec4(gate*a,a);
}