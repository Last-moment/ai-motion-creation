in vec2 uv;
uniform sampler2D springs;
uniform vec4 spread;
out vec4 frag;
void main(){
 vec2 q=pt(uv)-spread.zw;
 float t=spread.x;
 float a=atan(q.y,q.x);
 float r=length(q);
 float k=.431*sin(a*5.-.714+.037*spread.y)+.107*sin(a*13.+.821);
 float d=smoothstep(.0,1.,t);
 float blend=sm(.069,.716,t);
 float w=r+.147*k+.218*noise(q*4.68)+.037*noise(q*61.);
 float cut=sm(2.13*d+.121,2.13*d-.211,w)*sm(.0,.237,t);
 vec2 v=.5+(uv-.5)*(.762+.238*t);
 vec3 c=texture(springs,v).rgb*mix(vec3(.251,.146,.293),vec3(1.),sm(.0,.956,t));
 c+=vec3(.341,.106,.172)*exp(-44.*sq(w-d*2.11))*sm(.21,.751,t);
 frag=vec4(c*cut,cut);
}